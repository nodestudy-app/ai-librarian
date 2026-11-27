"""The provider layer and the pieces of the pipeline the product goldens do not reach: the cache
pays each call once, the hosted clients parse what the APIs send, a failure is never a silent
fallback, and two arms live in one process. No network: the HTTP call is replaced."""

from __future__ import annotations

import base64
from array import array

import pytest

from ai_librarian.retrieval import Index, Pipeline, RetrievalConfig, load_arms
from ai_librarian.retrieval import providers
from ai_librarian.retrieval.cache import DiskCache
from ai_librarian.retrieval.chunking import CONTEXT_SEPARATOR, Page, chunk_document, served_text
from ai_librarian.retrieval.providers import (CachedEmbedder, CohereReranker, HashingEmbedder, OpenAIEmbedder,
                                              OverlapReranker, SectionContextualizer, make_contextualizer,
                                              make_embedder, make_reranker)
from ai_librarian.eval import load_fixture_texts


class _Counting:
    name = "counting"

    def __init__(self):
        self.inner, self.calls = HashingEmbedder(32), 0

    def embed_documents(self, texts):
        self.calls += len(texts)
        return self.inner.embed_documents(texts)

    def embed_query(self, text):
        self.calls += 1
        return self.inner.embed_query(text)


def test_the_cache_pays_each_text_once_and_returns_the_same_vectors(tmp_path):
    inner = _Counting()
    cached = CachedEmbedder(inner, DiskCache(tmp_path / "c.sqlite3"))
    first = cached.embed_documents(["a b", "c d", "a b"])
    again = CachedEmbedder(inner, DiskCache(tmp_path / "c.sqlite3")).embed_documents(["c d", "a b"])
    assert inner.calls == 3 and again == [first[1], first[0]]
    assert cached.embed_query("a b") == cached.embed_query("a b") and inner.calls == 4


def test_openai_vectors_are_decoded_as_the_official_client_decodes_them(monkeypatch):
    sent = []

    def fake(url, payload, **_):
        sent.append(payload)
        rows = [{"index": i, "embedding": base64.b64encode(array("f", [i + 0.5, -1.25]).tobytes()).decode()}
                for i in range(len(payload["input"]))]
        return {"data": list(reversed(rows))}

    monkeypatch.setattr(providers, "_post_json", fake)
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    emb = OpenAIEmbedder(batch_size=2)
    assert emb.embed_documents(["x", "y", "z"]) == [[0.5, -1.25], [1.5, -1.25], [0.5, -1.25]]
    assert [len(p["input"]) for p in sent] == [2, 1] and sent[0]["encoding_format"] == "base64"


def test_a_missing_key_or_an_empty_rerank_raises_instead_of_falling_back(monkeypatch):
    monkeypatch.delenv("COHERE_API_KEY", raising=False)
    with pytest.raises(providers.ProviderError, match="COHERE_API_KEY"):
        CohereReranker().scores("q", ["a", "b"])
    monkeypatch.setenv("COHERE_API_KEY", "not-a-real-key")
    monkeypatch.setattr(providers, "_post_json", lambda *a, **k: {"results": [
        {"index": 1, "relevance_score": 1.7}, {"index": 1, "relevance_score": 0.1}, {"index": 9, "relevance_score": 0.5}]})
    assert CohereReranker().scores("q", ["a", "b"]) == {1: 1.0}
    monkeypatch.setattr(providers, "_post_json", lambda *a, **k: {"results": []})
    with pytest.raises(providers.ProviderError):
        CohereReranker().scores("q", ["a", "b"])


def test_specs_name_the_provider_they_build():
    assert make_embedder("hashing-64").name == "hashing-64"
    assert make_embedder("openai:text-embedding-3-large").name == "openai:text-embedding-3-large"
    assert make_reranker("overlap").name == "overlap" and make_reranker("cohere:rerank-v3.5").name == "cohere:rerank-v3.5"
    assert make_contextualizer("section").name == "section"
    chat = make_contextualizer("some-model", base_url="http://localhost:8000/v1", effort="minimal")
    assert chat.name.startswith("chat:some-model@minimal~localhost:8000#") and chat.base_url == "http://localhost:8000/v1"
    with pytest.raises(ValueError):
        make_embedder("word2vec")


def test_only_a_short_one_line_head_before_the_separator_is_taken_for_a_context():
    assert served_text("contexto curto" + CONTEXT_SEPARATOR + "texto", 220) == "texto"
    assert served_text("x" * 221 + CONTEXT_SEPARATOR + "texto", 220).startswith("x")
    assert served_text("linha um\nlinha dois" + CONTEXT_SEPARATOR + "texto", 220).startswith("linha um")


def test_a_failed_context_call_fails_the_ingest_and_the_ceiling_skips_a_long_document():
    cfg = RetrievalConfig(contextual=True, chunk_size=200, chunk_overlap=50, context_max_chunks_per_doc=2)
    pages = [Page("d.md", 1, " ".join(["palavra"] * 150))]

    def broken(document, chunk):
        raise RuntimeError("provider down")

    with pytest.raises(RuntimeError, match="provider down"):
        chunk_document(pages, cfg.but(context_max_chunks_per_doc=400), contextualize=broken)
    chunks = chunk_document(pages, cfg, contextualize=broken)          # over the ceiling: never called
    assert len(chunks) > 2 and all(c.context is None and c.indexed == c.text for c in chunks)


def test_two_arms_run_side_by_side_in_one_process():
    arms, docs, emb = load_arms(), load_fixture_texts(), HashingEmbedder(256)
    a = Pipeline(Index.build(docs, arms["A"].config, emb), emb)
    plus = Pipeline(Index.build(docs, arms["A+"].config, emb), emb, OverlapReranker())
    d = Pipeline(Index.build(docs, arms["D"].config, emb, SectionContextualizer()), emb)
    q = "o que é a variância de uma soma de variáveis independentes?"
    results = [a.search(q, 5), plus.search(q, 5), d.search(q, 5)]
    assert all(results) and results[0] != results[1]
    assert a.search(q, 5) == results[0]          # nothing leaks between the three


def test_an_endpoint_other_than_openais_is_part_of_the_provider_name_so_two_servers_do_not_share_a_cache():
    hosted = make_contextualizer("model")
    local = make_contextualizer("model", base_url="http://localhost:8000/v1")
    other = make_contextualizer("model", base_url="http://gpu-box:9000/v1")
    assert len({hosted.name, local.name, other.name}) == 3 and "~" not in hosted.name
    assert OpenAIEmbedder("m", base_url="http://localhost:8000/v1").name == "openai:m~localhost:8000"
    assert OpenAIEmbedder("m").name == "openai:m"                       # the default keeps the name every earlier report carries


def test_an_empty_context_is_not_cached_so_a_rerun_asks_again(tmp_path):
    from ai_librarian.retrieval.cache import DiskCache
    from ai_librarian.retrieval.providers import CachedContextualizer

    class Flaky:
        name = "flaky"

        def __init__(self):
            self.answers = [None, "um contexto"]
            self.calls = 0

        def context(self, document, chunk):
            self.calls += 1
            return self.answers.pop(0)

    inner = Flaky()
    cached = CachedContextualizer(inner, DiskCache(tmp_path / "c.sqlite3"))
    assert cached.context("doc", "chunk") is None
    assert cached.context("doc", "chunk") == "um contexto" and inner.calls == 2      # the empty answer was asked again
    assert cached.context("doc", "chunk") == "um contexto" and inner.calls == 2      # the real one is replayed from the cache
