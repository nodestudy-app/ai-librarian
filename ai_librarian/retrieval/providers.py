"""The three model-backed steps of the pipeline, each behind a small interface with a no-model
stand-in, a hosted implementation over plain HTTP, an open-weight implementation, and a cache.

  embedder        text -> vector. Hosted: OpenAI `text-embedding-3-small`, the deployed system's
                  embedder. Open: any sentence-transformers checkpoint. No-model: feature hashing.
  reranker        (query, passages) -> relevance per passage. Hosted: Cohere `rerank-v3.5`, the
                  deployed system's cross-encoder. Open: any sentence-transformers CrossEncoder.
                  No-model: word overlap.
  contextualizer  (document, chunk) -> one situating line for arm D. Hosted: any OpenAI-compatible
                  chat endpoint (a local vLLM or Ollama server included). No-model: the chunk's
                  section heading.

The no-model stand-ins exist so the whole pipeline runs in the test suite with zero calls and zero
downloads; a number measured with one of them is a smoke test, never a result. Hosted calls go
through `urllib` so the package keeps no dependency; the open-weight ones import their library only
when built. Every implementation has a `name` that goes into the report, and the research never
degrades on a failed call the way the product does for availability: a call that still fails after
its retries raises, because a silent fallback would mix two arms in one number.
"""

from __future__ import annotations

import base64
import hashlib
import json
import math
import os
import re
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from array import array
from typing import Protocol, Sequence

from .cache import DiskCache, cache_key


class ProviderError(RuntimeError):
    pass


def _post_json(url: str, payload: dict, *, api_key: str, timeout: float, retries: int = 4) -> dict:
    body = json.dumps(payload).encode("utf-8")
    delay = 1.0

    class NoRedirect(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *_a, **_k):      # a 30x is an error: the key never follows it to another host
            return None
    opener = urllib.request.build_opener(NoRedirect)
    for attempt in range(retries + 1):
        req = urllib.request.Request(url, data=body, method="POST", headers={
            "Authorization": f"Bearer {api_key}", "Content-Type": "application/json"})
        try:
            with opener.open(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            detail = exc.read().decode("utf-8", "replace")[:300]
            if 300 <= exc.code < 400:
                raise ProviderError(f"{url} answered {exc.code}: the redirect was refused on purpose (the key is never sent "
                                    "to another host); point base_url at the final address") from exc
            if exc.code in (408, 409, 429) or exc.code >= 500:
                if attempt < retries:
                    time.sleep(delay)
                    delay *= 2
                    continue
            raise ProviderError(f"{url} answered {exc.code}: {detail}") from exc
        except (urllib.error.URLError, TimeoutError) as exc:
            if attempt < retries:
                time.sleep(delay)
                delay *= 2
                continue
            raise ProviderError(f"{url} unreachable: {exc}") from exc
    raise ProviderError(f"{url}: retries exhausted")


OPENAI_BASE_URL = "https://api.openai.com/v1"


def _endpoint_tag(base_url: str) -> str:
    """"" for OpenAI's own endpoint, `~host` for any other. The cache is keyed by a provider's name, so two servers that answer
    to the same model id (a local vLLM and a hosted one, both "model") would otherwise share their answers and the report
    could not tell them apart."""
    if base_url.rstrip("/") == OPENAI_BASE_URL:
        return ""
    netloc = urllib.parse.urlparse(base_url).netloc
    return f"~{netloc or base_url}"


def _key(env: str) -> str:
    value = os.environ.get(env, "").strip()
    if not value:
        raise ProviderError(f"{env} is not set")
    return value


def _fold(text: str) -> str:
    text = unicodedata.normalize("NFKD", text or "").casefold()
    return "".join(c for c in text if not unicodedata.combining(c))


_WORD = re.compile(r"\w+", re.UNICODE)


# --- embedders ------------------------------------------------------------------------------------

class Embedder(Protocol):
    name: str

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]: ...

    def embed_query(self, text: str) -> list[float]: ...


class HashingEmbedder:
    """Feature hashing of folded words and word bigrams, each with a signed weight drawn from its
    hash so two different texts rarely tie, L2-normalised. Deterministic, stdlib-only and
    meaningless as a model: it exists to run the pipeline with no provider."""

    def __init__(self, dim: int = 256):
        self.dim = dim
        self.name = f"hashing-{dim}"

    def _vector(self, text: str) -> list[float]:
        words = _WORD.findall(_fold(text))
        v = [0.0] * self.dim
        for feature in words + [a + " " + b for a, b in zip(words, words[1:])]:
            h = int.from_bytes(hashlib.blake2b(feature.encode("utf-8"), digest_size=8).digest(), "big")
            weight = 0.5 + ((h >> 8) % 1021) / 1021.0
            v[h % self.dim] += weight if (h >> 32) & 1 else -weight
        norm = math.sqrt(sum(x * x for x in v)) or 1.0
        return [x / norm for x in v]

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
        return [self._vector(t) for t in texts]

    def embed_query(self, text: str) -> list[float]:
        return self._vector(text)


class OpenAIEmbedder:
    """The OpenAI embeddings endpoint, asked for base64 float32 exactly as the official client asks,
    batched under both of its request limits (array length, and a byte count that bounds tokens)."""

    MAX_BYTES_PER_REQUEST = 250_000

    def __init__(self, model: str = "text-embedding-3-small", *, base_url: str | None = None,
                 api_key_env: str = "OPENAI_API_KEY", timeout: float = 30.0, batch_size: int = 1000):
        self.model, self.timeout, self.batch_size = model, timeout, batch_size
        self.base_url = (base_url or os.environ.get("OPENAI_BASE_URL") or OPENAI_BASE_URL).rstrip("/")
        self.api_key_env = api_key_env
        self.name = f"openai:{model}{_endpoint_tag(self.base_url)}"

    def _batches(self, texts: Sequence[str]):
        batch: list[str] = []
        size = 0
        for t in texts:
            n = len(t.encode("utf-8"))
            if batch and (len(batch) >= self.batch_size or size + n > self.MAX_BYTES_PER_REQUEST):
                yield batch
                batch, size = [], 0
            batch.append(t)
            size += n
        if batch:
            yield batch

    def _create(self, texts: list[str]) -> list[list[float]]:
        out = _post_json(f"{self.base_url}/embeddings",
                         {"model": self.model, "input": texts, "encoding_format": "base64"},
                         api_key=_key(self.api_key_env), timeout=self.timeout)
        rows = sorted(out.get("data") or [], key=lambda d: d["index"])
        if len(rows) != len(texts):
            raise ProviderError(f"{self.name}: {len(rows)} vectors for {len(texts)} inputs")
        return [array("f", base64.b64decode(r["embedding"])).tolist() for r in rows]

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
        vectors: list[list[float]] = []
        for batch in self._batches(texts):
            vectors.extend(self._create(batch))
        return vectors

    def embed_query(self, text: str) -> list[float]:
        return self._create([text])[0]


class SentenceTransformerEmbedder:
    """An open-weight embedder from the Hugging Face hub, pinned by revision. Some checkpoints
    expect a prefix per role (E5: "query: " / "passage: "); pass them, they are part of the name."""

    def __init__(self, model_id: str, *, revision: str | None = None, query_prefix: str = "",
                 document_prefix: str = "", device: str | None = None):
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError as exc:  # pragma: no cover - optional dependency
            raise ProviderError("pip install sentence-transformers to use an open-weight embedder") from exc
        self._model = SentenceTransformer(model_id, revision=revision, device=device)
        self.query_prefix, self.document_prefix = query_prefix, document_prefix
        self.name = f"st:{model_id}@{revision or 'main'}" + (f"[{query_prefix!r},{document_prefix!r}]"
                                                              if query_prefix or document_prefix else "")

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
        vectors = self._model.encode([self.document_prefix + t for t in texts], normalize_embeddings=True)
        return [list(map(float, v)) for v in vectors]

    def embed_query(self, text: str) -> list[float]:
        return list(map(float, self._model.encode([self.query_prefix + text], normalize_embeddings=True)[0]))


class CachedEmbedder:
    def __init__(self, inner: Embedder, cache: DiskCache):
        self.inner, self.cache, self.name = inner, cache, inner.name

    def _space(self, role: str) -> str:
        return f"embed:{self.inner.name}:{role}"

    def embed_documents(self, texts: Sequence[str]) -> list[list[float]]:
        space = self._space("document")
        keys = [cache_key(t) for t in texts]
        found = [self.cache.get(space, k) for k in keys]
        missing = [i for i, v in enumerate(found) if v is None]
        if missing:
            fresh = self.inner.embed_documents([texts[i] for i in missing])
            for i, vec in zip(missing, fresh):
                found[i] = array("d", vec).tobytes()
                self.cache.put(space, keys[i], found[i])
        return [array("d", raw).tolist() for raw in found]

    def embed_query(self, text: str) -> list[float]:
        space, key = self._space("query"), cache_key(text)
        raw = self.cache.get(space, key)
        if raw is None:
            raw = array("d", self.inner.embed_query(text)).tobytes()
            self.cache.put(space, key, raw)
        return array("d", raw).tolist()


# --- rerankers ------------------------------------------------------------------------------------

class Reranker(Protocol):
    name: str

    def scores(self, query: str, documents: Sequence[str]) -> dict[int, float]: ...


class OverlapReranker:
    """Share of the query's words found in the passage. No model; a stand-in, never a result."""

    name = "overlap"

    def scores(self, query: str, documents: Sequence[str]) -> dict[int, float]:
        q = set(_WORD.findall(_fold(query)))
        return {i: round(len(q & set(_WORD.findall(_fold(d)))) / (len(q) or 1), 6) for i, d in enumerate(documents)}


class CohereReranker:
    """A rerank endpoint of the Cohere shape (POST {model, query, documents, top_n} ->
    {results: [{index, relevance_score}]}), which is also Jina's. Scores clamped to [0, 1]."""

    def __init__(self, model: str = "rerank-v3.5", *, url: str = "https://api.cohere.com/v2/rerank",
                 api_key_env: str = "COHERE_API_KEY", timeout: float = 30.0):
        self.model, self.url, self.api_key_env, self.timeout = model, url, api_key_env, timeout
        self.name = f"cohere:{model}"

    def scores(self, query: str, documents: Sequence[str]) -> dict[int, float]:
        out = _post_json(self.url, {"model": self.model, "query": query, "documents": list(documents),
                                    "top_n": len(documents)},
                         api_key=_key(self.api_key_env), timeout=self.timeout)
        scores: dict[int, float] = {}
        for r in out.get("results", []):
            idx, sc = r.get("index"), r.get("relevance_score")
            if isinstance(idx, int) and 0 <= idx < len(documents) and idx not in scores and sc is not None:
                scores[idx] = max(0.0, min(1.0, float(sc)))
        if not scores:
            raise ProviderError(f"{self.name} returned no scores")
        return scores


class CrossEncoderReranker:
    """An open-weight cross-encoder (e.g. a multilingual BGE reranker), pinned by revision. The
    logit goes through a sigmoid so its scale matches the hosted reranker's; the order is the same."""

    def __init__(self, model_id: str, *, revision: str | None = None, device: str | None = None):
        try:
            from sentence_transformers import CrossEncoder
        except ImportError as exc:  # pragma: no cover - optional dependency
            raise ProviderError("pip install sentence-transformers to use an open-weight reranker") from exc
        self._model = CrossEncoder(model_id, revision=revision, device=device)
        self.name = f"ce:{model_id}@{revision or 'main'}"

    def scores(self, query: str, documents: Sequence[str]) -> dict[int, float]:
        logits = self._model.predict([(query, d) for d in documents])
        return {i: 1.0 / (1.0 + math.exp(-float(x))) for i, x in enumerate(logits)}


class CachedReranker:
    def __init__(self, inner: Reranker, cache: DiskCache):
        self.inner, self.cache, self.name = inner, cache, inner.name

    def scores(self, query: str, documents: Sequence[str]) -> dict[int, float]:
        limit = getattr(getattr(self.inner, "_model", None), "max_seq_length", None)   # the cut changes the score
        space = f"rerank:{self.inner.name}" + (f":max{int(limit)}" if limit else "")
        key = cache_key(query, list(documents))
        hit = self.cache.get_json(space, key)
        if hit is None:
            hit = {str(i): s for i, s in self.inner.scores(query, documents).items()}
            self.cache.put_json(space, key, hit)
        return {int(i): float(s) for i, s in hit.items()}


# --- contextualizers ------------------------------------------------------------------------------

#: The prompt Anthropic published with Contextual Retrieval (Anthropic, "Introducing Contextual
#: Retrieval", 2024), with one sentence added so the context is written in the document's language:
#: without it a pt-BR chunk can receive an English context, which the BM25 leg cannot match against a
#: pt-BR question. Changing a word here changes arm D; its hash goes into every report.
CONTEXT_PROMPT = (
    "<document>\n{document}\n</document>\n"
    "Here is the chunk we want to situate within the whole document\n"
    "<chunk>\n{chunk}\n</chunk>\n"
    "Please give a short succinct context to situate this chunk within the overall document for the "
    "purposes of improving search retrieval of the chunk. Write it in the same language as the "
    "document. Answer only with the succinct context and nothing else."
)


def prompt_sha256() -> str:
    return hashlib.sha256(CONTEXT_PROMPT.encode("utf-8")).hexdigest()


class Contextualizer(Protocol):
    name: str

    def context(self, document: str, chunk: str) -> str | None: ...


class SectionContextualizer:
    """The document's first line and the chunk's first line. No model; a stand-in, never a result."""

    name = "section"

    def context(self, document: str, chunk: str) -> str | None:
        first = (document.strip().splitlines() or [""])[0].lstrip("# ").strip()
        own = (chunk.strip().splitlines() or [""])[0].lstrip("# ").strip()
        return f"{first}: {own}" if first and own else (first or own or None)


class ChatContextualizer:
    """One chat completion per chunk against an OpenAI-compatible endpoint. The model is always
    named explicitly: arm D has no default model, because the context model is part of the arm."""

    def __init__(self, model: str, *, base_url: str | None = None, api_key_env: str = "OPENAI_API_KEY",
                 max_tokens: int = 160, reasoning_effort: str | None = None, timeout: float = 60.0,
                 token_field: str = "max_completion_tokens"):
        self.model, self.max_tokens, self.reasoning_effort, self.timeout = model, max_tokens, reasoning_effort, timeout
        self.token_field = token_field      # "max_tokens" for servers that predate the newer name
        self.base_url = (base_url or os.environ.get("OPENAI_BASE_URL") or OPENAI_BASE_URL).rstrip("/")
        self.api_key_env = api_key_env
        self.name = (f"chat:{model}" + (f"@{reasoning_effort}" if reasoning_effort else "") + _endpoint_tag(self.base_url)
                     + f"#{prompt_sha256()[:12]}")

    def context(self, document: str, chunk: str) -> str | None:
        payload = {"model": self.model, self.token_field: self.max_tokens,
                   "messages": [{"role": "user", "content": CONTEXT_PROMPT.format(document=document, chunk=chunk)}]}
        if self.reasoning_effort:
            payload["reasoning_effort"] = self.reasoning_effort
        out = _post_json(f"{self.base_url}/chat/completions", payload, api_key=_key(self.api_key_env),
                         timeout=self.timeout)
        choices = out.get("choices") or []
        if not choices:
            raise ProviderError(f"{self.name} returned no choices")
        return (choices[0].get("message") or {}).get("content") or None


class CachedContextualizer:
    def __init__(self, inner: Contextualizer, cache: DiskCache):
        self.inner, self.cache, self.name = inner, cache, inner.name

    def context(self, document: str, chunk: str) -> str | None:
        space, key = f"context:{self.inner.name}", cache_key(document, chunk)
        hit = self.cache.get_json(space, key)
        if hit is None:
            context = self.inner.context(document, chunk)
            if context is None:         # an empty answer is not stored: a rerun asks again instead of replaying "no context" for good
                return None
            hit = {"context": context}
            self.cache.put_json(space, key, hit)
        return hit["context"]


# --- specs ----------------------------------------------------------------------------------------
# A provider is named on the command line by a short spec, and the same spec rebuilds it.

def _model_and_revision(spec: str) -> tuple[str, str | None]:
    model, _, revision = spec.partition("@")
    return model, revision or None


def make_embedder(spec: str) -> Embedder:
    """`openai:<model>` | `st:<hub id>[@revision]` | `hashing[-<dim>]`"""
    kind, _, rest = spec.partition(":")
    if kind == "openai":
        return OpenAIEmbedder(rest or "text-embedding-3-small")
    if kind == "st":
        model, revision = _model_and_revision(rest)
        return SentenceTransformerEmbedder(model, revision=revision)
    if spec.startswith("hashing"):
        return HashingEmbedder(int(spec.split("-", 1)[1]) if "-" in spec else 256)
    raise ValueError(f"unknown embedder {spec!r}")


def make_reranker(spec: str) -> Reranker:
    """`cohere:<model>` | `ce:<hub id>[@revision]` | `overlap`"""
    kind, _, rest = spec.partition(":")
    if kind == "cohere":
        return CohereReranker(rest or "rerank-v3.5")
    if kind == "ce":
        model, revision = _model_and_revision(rest)
        return CrossEncoderReranker(model, revision=revision)
    if spec == "overlap":
        return OverlapReranker()
    raise ValueError(f"unknown reranker {spec!r}")


def make_contextualizer(spec: str, *, base_url: str | None = None, effort: str | None = None,
                        token_field: str = "max_completion_tokens") -> Contextualizer:
    """`section` | `<chat model>` served at `base_url` (OpenAI's by default)"""
    if spec == "section":
        return SectionContextualizer()
    return ChatContextualizer(spec, base_url=base_url, reasoning_effort=effort, token_field=token_field)
