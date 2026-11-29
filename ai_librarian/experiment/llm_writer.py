"""The LLM writer and the factual consistency filter (decision 0010).

The writer turns one skeleton section into prose in the skeleton's language: every declared fact
stated, no further proposition added, the section's structure request (a derivation, a table, a
list) honoured. It returns UNITS: one per prose sentence, one per list item, one per table and one
per display equation, and the page keeps them as markdown (`synthetic.join_units`). A section whose
structure is missing is asked once more, and whether it was finally honoured is reported.

Rule 2 of decision 0010 (no proposition beyond the declared facts) is checked, not trusted. ONE content specification
(`ALLOWED`, `FORBIDDEN`, `content_spec`) says what a page may contain, and the prompts that write, check and repair a page
are built from it. When the writer has a `checker` (the filter's model, of another family), each finished page goes to it with
the facts and it labels every sentence `fact:<k>`, `link` or `new` (`RULE2_PROMPT`, one strict line per sentence); a page
passes when no sentence is `new` and every fact has a `fact:<k>` sentence. A `new` sentence is removed or rewritten alone
(`REPAIR_PROMPT`, the writer's model) and the page is checked again, up to twice; a page that does not state every fact is
written again once; a document is excluded only when a page does not recover. The raw replies are kept per page.

The filter is the proposal's (Dados). Each question derived from a declared fact is asked the way a
student would ask it, answered by the filter model from ONLY its source fragment, and kept only when
that answer is fully deducible from the fragment and agrees with the fact. Rejections are reported
per topic, because a topic whose facts keep failing is a bank problem, not a writer problem.

Every call goes to an OpenAI-compatible chat endpoint at temperature 0 and through the disk cache,
keyed by endpoint, model and the exact request. A rerun with the same cache reproduces the corpus
byte for byte without the provider; when a provider cannot reproduce itself, the rendered corpus
and its cache ARE the artefact the paper cites, with the manifest naming seed, bank hash, models,
prompt hashes and date.
"""

from __future__ import annotations

import hashlib
import inspect
import ipaddress
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.parse
import uuid
import weakref
from collections import Counter, defaultdict
from dataclasses import replace

from ..retrieval.cache import DiskCache, cache_key
from ..retrieval.providers import ProviderError, _key, _post_json
from .skeleton import Section
from .synthetic import DEFAULT_MULTI_HOP_RULE, Document, Question, derive_questions, unit_kind

LANGUAGE = {"pt": "Brazilian Portuguese", "en": "English"}

# The content specification: ONE place that says what a page may and may not contain (decision 0010, rule 2). The prompt
# that writes the page, the one that labels its sentences and the one that repairs a sentence are all built from it, so
# the writer is asked for exactly what the checker looks for.
ALLOWED = (
    "a restatement of a given fact in other words;",
    "the formal notation of the fact itself (its own symbols and formula);",
    "a derivation step that follows only from the given facts;",
    "a connecting or framing sentence (a transition, a summary, a pointer to the next fact) that carries no new content;",
    "an evaluative framing sentence that adds nothing checkable (\"X é fundamental para a análise\", \"this concept is central to "
    "the study\"): the check labels it link and never fails a page for it, but the writer should use it sparingly.",
)
FORBIDDEN = (
    "a fact that is not given (a historical remark and a statement about another topic are facts that are not given);",
    "the definition of a term that no given fact defines;",
    "an example with numbers (any number, case, figure or named object that is not in a fact);",
    "another law, theorem, property or result, even a well-known neighbouring one;",
    "an application or a consequence the facts do not state;",
    "a sentence that is not in {language}, or that speaks to the reader about the task or these instructions.",
)


def content_spec(language: str) -> str:
    """The specification as the prompts print it."""
    return ("Content specification:\nAllowed:\n" + "\n".join(f"- {x}" for x in ALLOWED)
            + "\nNot allowed (a sentence with any of these is new):\n"
            + "\n".join(f"- {x.format(language=language)}" for x in FORBIDDEN))


WRITE_PROMPT = """You are writing one section of a study document in {language}, the kind of text a student reads in a course handout.

Section title: {title}
Facts this section must state, all of them, each completely and correctly:
{facts}

Structure: {structure}

{spec}

Rules:
1. Write only the body of the section, entirely in {language} (no word of any other language): no heading, no title line, no preface, no note to the reader, no mention of these instructions.
2. State every fact above, each in at least one sentence of its own, and write nothing the content specification does not allow. Nothing may contradict a fact.
3. One sentence per line. Leave a blank line between paragraphs and around a table, a list or a display equation.
4. Inline mathematics goes between single dollar signs; display mathematics between $$ on lines of their own.
5. About {words} words in all ({per_fact} for each of the {n_facts} facts): develop each fact only with what the specification allows (restating it, its notation, derivation steps that follow from the facts, connecting sentences). If that does not reach the length, stop sooner: never pad with anything the specification does not allow."""

# The structure is one of the proposal's three controlled variables, so each request names the one
# block kind the section carries and rules out the others: a table page that also displays an
# equation would count as a derivation page too (3 of 17 structured sections did, 2026-09-28).
STRUCTURE_REQUEST = {
    "prose": "plain expository prose, with no table, no list and no display equation (formulas stay inline).",
    "derivation": "a short derivation or worked argument: the steps in prose and at least one display equation, between $$ on lines of their own; no table and no list.",
    "table": "one markdown table (a header row, the separator row and at least two data rows) that organises what the facts say, with prose around it; no list and no display equation (formulas stay inline).",
    "list": "one markdown list of '- ' items with the key points, with prose around it; no table and no display equation (formulas stay inline).",
}

ASK_AGAIN = {
    "prose": "The section must be plain prose, with no table, no list and no display equation; keep formulas inline. Rewrite it following every rule.",
    "derivation": "The section must contain a derivation with at least one display equation between $$ on lines of their own, and no table and no list. Rewrite it following every rule.",
    "table": "The section must contain one markdown table (a header row, the separator row and at least two data rows, each line starting with |) and no list and no display equation; keep formulas inline. Rewrite it following every rule.",
    "list": "The section must contain one markdown list of at least two '- ' items and no table and no display equation; keep formulas inline. Rewrite it following every rule.",
}

RULE2_PROMPT = """You label the sentences of one section of a study document in {language} against the facts it was written from.

Facts the section was written from:
{facts}

{spec}

<section>
{page}
</section>

Label every sentence of the section above (each starts with its number in square brackets) with exactly one label:
fact:<k>  the sentence states, restates, gives the notation of, or develops the fact numbered k in the list above (a derivation step that follows only from the given facts takes the number of the fact it develops; a sentence that states several facts lists them: fact:1,3);
link      the sentence only connects, frames, summarises or evaluates in general terms (\"X is central to the study\"), and carries no checkable content beyond the facts;
new       the sentence carries something the specification does not allow.

Deciding between link and new: a sentence that only praises, situates or sums up a fact or the topic (it is central, fundamental, essential, a pillar, a cornerstone, it goes beyond a simple definition, recognising it matters in theory and practice) is link. Label it new only when you can name the specific checkable claim it adds: a fact, term, example, law, result or application that is not in the facts above.
Examples of link: "O conceito de esperança ocupa um lugar central na teoria da probabilidade." / "This is a central result in real analysis." / "Essas propriedades orientam a aplicação prática em análises de dados."
Examples of new: "A covariância mede como duas variáveis se movem juntas." (a definition not given) / "By the central limit theorem the sample mean is approximately normal." (another theorem)

Reply with one line per sentence, in order, in exactly this format and nothing else:
<number> | fact:<k>
<number> | link
<number> | new | "<the sentence, copied exactly>\""""

REPAIR_PROMPT = """You repair one section of a study document in {language}: some sentences of it carry something the content specification does not allow, and only those sentences are to change.

Facts the section was written from:
{facts}

{spec}

<section>
{page}
</section>

Sentences to repair (numbers as in the section above):
{targets}

For each of these sentences, and for no other, choose one:
- remove it, when nothing the facts state depends on it;
- rewrite it, using only the facts, so that it is allowed (one or more sentences, in {language}).
Reply with one line per sentence, in exactly this format and nothing else:
<number> | REMOVE
<number> | REWRITE | <the new sentence(s)>"""

REDO_NOTE = """

Note: an earlier attempt at this section was rejected.{missing}{added}
State every fact, each in a sentence of its own, and write nothing the content specification does not allow."""

PASS, FAIL = "PASS", "FAIL"
REPAIR_ATTEMPTS = 2        # repairs of a page's `new` sentences, each followed by a new check
REDO_ATTEMPTS = 1          # the page written again from scratch when a fact is not covered
RULE2_PROCEDURE = ("a verifier labels every sentence of a page fact:<k>, link or new against the facts; a page passes when no "
                   f"sentence is new and every fact has a fact:<k> sentence; a new sentence is removed or rewritten alone and the page "
                   f"is checked again, up to {REPAIR_ATTEMPTS} times; a page whose coverage fails is written again once; a page "
                   "that does not recover excludes its document")

QUESTION_PROMPT = """A study document in {language} states this fact in its section "{title}":
{fact}

Write one question a student studying this material would ask, whose complete answer is this fact. Ask it in {language} and in your own words: keep the technical terms a student would know, but do not copy the fact's sentence.
Use only what the fact says: do not bring in a concept, a field or a theory the fact does not mention (do not add "in measure theory" to a definition the fact gives without it). Do not ask "why" (por que) unless the fact itself states a reason.
Reply with the question only: no language label, no heading, no introduction, no "Specifically:", no quotation marks, no explanation after it."""

MULTI_HOP_PROMPT = """A study document in {language} states these two facts, in two different sections:
"{title_a}": {fact_a}
"{title_b}": {fact_b}

Write one question a student would ask whose complete answer needs BOTH facts. The two facts may have nothing to do with each other: do not invent a connection, an application or a relation between them. Ask for the two facts in two parts, as one question (for example "What is ..., and what is ...?"). Ask it in {language} and in your own words, using only what the facts say: no concept the facts do not mention, and no "why" (por que) unless a fact states a reason.
Reply with the question only: no language label, no heading, no introduction, no "Specifically:", no "Break this into two parts:", no quotation marks, no explanation after it."""

INSUFFICIENT = "INSUFFICIENT"

ANSWER_PROMPT = """Answer the question using only the text below. Do not use anything you know that the text does not say. If the text does not contain everything needed for a complete answer, reply with exactly """ + INSUFFICIENT + """. If the answer to the question is a fact the text states, answer with that fact, even when the question asks for a reason that the text does not detail.

<text>
{fragment}
</text>

Question: {question}"""

VERDICTS = ("ACCEPT", "NOT_DEDUCIBLE", "INCOMPLETE", "CONTRADICTS")

VERDICT_PROMPT = """You check whether an answer is fully deducible from a text.

<text>
{fragment}
</text>

Question: {question}
Answer: {answer}
Reference fact: {fact}

Reply with one word:
ACCEPT if the answer follows entirely from the text (nothing in it goes beyond what the text states or directly implies), answers the question completely, and agrees with the reference fact;
NOT_DEDUCIBLE if the answer needs anything the text does not state or directly imply;
INCOMPLETE if it leaves part of the question unanswered;
CONTRADICTS if the answer or the text disagrees with the reference fact."""

# Caps, not budgets: a model that stops at one fails the call rather than leaving a truncated page.
# A thinking model's hidden reasoning counts against the cap (gemini-3.8-flash at effort "none"
# still spent 476 of 500 tokens thinking before a 20-token question, 2026-09-28), so they are wide.
WRITE_TOKENS, QUESTION_TOKENS, ANSWER_TOKENS, VERDICT_TOKENS, RULE2_TOKENS, REPAIR_TOKENS = 8000, 2000, 3000, 2000, 3000, 3000


def _sha(*parts) -> str:
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


# The filter's procedure, hashed with its prompts: a change to what it asks of which pages is a new filter.
FILTER_PROCEDURE = "answer from the expected pages, then from each other page of the topic (answered elsewhere)"


def _extraction_source() -> str:
    """The source of the question extractor, hashed with the question prompts: any change to how a reply becomes a
    question is a new question stage."""
    return "\n".join([inspect.getsource(extract_question), inspect.getsource(_plain),
                      _LANG_LABEL.pattern, _LANG_PREFIX.pattern, _ITEM.pattern, _LABEL.pattern, _QUOTES])


def _rule2_source() -> str:
    """The source of the label parser and of the page judgement, hashed with the check's prompt: any change to how a
    reply becomes a label or a label becomes a verdict is a new check."""
    return "\n".join([inspect.getsource(parse_labels), inspect.getsource(judge_labels), inspect.getsource(_numbered_page),
                      _R2_LINE.pattern, _R2_CLEAN.pattern])


def _repair_source() -> str:
    return "\n".join([inspect.getsource(parse_repair), inspect.getsource(apply_repair), _R2_REPAIR.pattern])


def _spec_parts() -> tuple:
    return ALLOWED, FORBIDDEN


def prompts_sha256() -> dict[str, str]:
    """What the manifest records, so a corpus names the exact instructions that wrote it. The content specification is in
    all three prompts built from it (write, rule2, repair), so a change to it is a new corpus at every one of them."""
    return {"write": _sha(WRITE_PROMPT, STRUCTURE_REQUEST, ASK_AGAIN, REDO_NOTE, _spec_parts()),
            "rule2": _sha(RULE2_PROMPT, RULE2_PROCEDURE, _spec_parts(), _rule2_source()),
            "repair": _sha(REPAIR_PROMPT, REPAIR_ATTEMPTS, REDO_ATTEMPTS, _spec_parts(), _repair_source()),
            "question": _sha(QUESTION_PROMPT, MULTI_HOP_PROMPT, _extraction_source()),
            "filter": _sha(ANSWER_PROMPT, VERDICT_PROMPT, FILTER_PROCEDURE)}


_PRIVATE = tuple(ipaddress.ip_network(n) for n in ("10.0.0.0/8", "172.16.0.0/12", "192.168.0.0/16", "fc00::/7"))
_METADATA = tuple(ipaddress.ip_address(a) for a in ("169.254.169.254", "169.254.170.2", "fd00:ec2::254"))
_NUMERIC_HOST = re.compile(r"(?:0x[0-9a-f]+|\d+)(?:\.(?:0x[0-9a-f]+|\d+))*")


def is_local_url(base_url: str) -> bool:
    """A server on this machine or this network: loopback, an RFC 1918 (or unique-local) address, a link-local address,
    a `.local`/`.lan`/`.internal`/`.localhost` name, or a bare host name such as `lab7`. A host made only of numbers or
    hex (`134744072`, `0x08080808`, which the OS reads as a public IPv4 address), the unspecified address and the
    documentation ranges are NOT local."""
    parsed = urllib.parse.urlparse(base_url)
    host = (parsed.hostname or "").lower()
    if not host or "@" in parsed.netloc or host.startswith("metadata"):    # no user:pass@host; no metadata.* name
        return False
    try:
        ip = ipaddress.ip_address(host.split("%")[0])               # a zone id (fe80::1%eth0) is not part of the address
    except ValueError:
        if _NUMERIC_HOST.fullmatch(host):
            return False
        return "." not in host or host.endswith((".local", ".lan", ".localhost", ".internal"))
    if getattr(ip, "ipv4_mapped", None):
        ip = ip.ipv4_mapped
    if ip in _METADATA:                                              # compared as addresses, not as text
        return False
    return ip.is_loopback or ip.is_link_local or any(ip in net for net in _PRIVATE if net.version == ip.version)


class ChatModel:
    """One model behind an OpenAI-compatible chat endpoint (OpenAI's by default; a local vLLM or
    Ollama server, or a provider's compatibility endpoint, by `base_url`), always at temperature 0.
    `revision` (the hash of the checkpoint a local server serves) is not sent: it joins the cache key, so
    another checkpoint under the same model id never replays an old answer. A local `base_url` needs no key.
    Every answer is cached under the endpoint, the model, the revision and the exact request, so a replay never
    reaches the provider. The key is read from the environment at call time and never stored."""

    def __init__(self, model: str, *, base_url: str | None = None, api_key_env: str | None = None,
                 token_field: str = "max_completion_tokens", seed: int | None = None, effort: str | None = None,
                 timeout: float = 120.0, cache: DiskCache | None = None, revision: str | None = None):
        self.model, self.token_field, self.seed, self.effort = model, token_field, seed, effort
        self.revision = revision
        self.timeout, self.cache = timeout, cache
        self.base_url = (base_url or os.environ.get("OPENAI_BASE_URL") or "https://api.openai.com/v1").rstrip("/")
        self.key_explicit = api_key_env is not None      # a local server gets a key only when one was asked for
        self.api_key_env = api_key_env or "OPENAI_API_KEY"
        # the effort is part of the name: a thinking model at another effort writes another corpus
        self.name = f"chat:{model}" + (f"@{effort}" if effort else "")
        self.usage: Counter = Counter()
        self.fingerprints: set[str] = set()
        self._lock = threading.Lock()   # the corpus may write several documents at once
        self.call_log: list[dict] = []        # live calls only: seconds, prompt and completion tokens

    @property
    def local(self) -> bool:
        return is_local_url(self.base_url)

    def _api_key(self) -> str:
        if self.local:
            # never the default (paid) key over http to a local host
            return (os.environ.get(self.api_key_env, "").strip() if self.key_explicit else "") or "EMPTY"
        return _key(self.api_key_env)

    def complete(self, messages: list[dict], *, max_tokens: int) -> str:
        payload = {"model": self.model, "messages": messages, "temperature": 0, self.token_field: max_tokens}
        if self.seed is not None:
            payload["seed"] = self.seed
        if self.effort:
            payload["reasoning_effort"] = self.effort
        key = cache_key(self.base_url, payload, self.revision) if self.revision else cache_key(self.base_url, payload)
        hit = self.cache.get_json("chat", key) if self.cache is not None else None
        if hit is None:
            started = time.perf_counter()
            out = _post_json(f"{self.base_url}/chat/completions", payload, api_key=self._api_key(),
                             timeout=self.timeout)
            seconds = time.perf_counter() - started
            choice = (out.get("choices") or [{}])[0]
            content = ((choice.get("message") or {}).get("content") or "").strip()
            if choice.get("finish_reason") == "length":
                raise ProviderError(f"{self.name} stopped at the {max_tokens}-token cap")
            if not content:
                raise ProviderError(f"{self.name} returned no text")
            usage = out.get("usage") or {}
            hit = {"content": content, "fingerprint": out.get("system_fingerprint"),
                   "prompt_tokens": usage.get("prompt_tokens") or 0,
                   "completion_tokens": usage.get("completion_tokens") or 0}
            if self.cache is not None:
                self.cache.put_json("chat", key, hit)
            with self._lock:
                self.usage["calls"] += 1
                self.call_log.append({"seconds": round(seconds, 4), "prompt_tokens": hit["prompt_tokens"],
                                      "completion_tokens": hit["completion_tokens"]})
                self.usage["prompt_tokens"] += hit["prompt_tokens"]
                self.usage["completion_tokens"] += hit["completion_tokens"]
        else:
            with self._lock:
                self.usage["cached"] += 1
        if hit.get("fingerprint"):
            with self._lock:
                self.fingerprints.add(hit["fingerprint"])
        return hit["content"]


class AgyError(ProviderError):
    """A call of the `agy` CLI failed (exit code, status, timeout, no text); the cause is in the message."""


class AgyFatalError(AgyError):
    """Quota, authentication or a tool-permission request: retrying cannot help, the run stops and reports it."""


_AGY_FATAL = re.compile(r"quota|rate.?limit|resource.?exhausted|too many requests|\b429\b|unauthori[sz]ed|not (?:logged|signed) in|"
                        r"log ?in required|authenticat|credential|permission|approval|\b40[13]\b", re.I)


def agy_command() -> list[str]:
    """The `agy` executable: $AGY_BIN, or the one on PATH."""
    found = os.environ.get("AGY_BIN") or shutil.which("agy")
    if not found:
        raise AgyError("the agy CLI is not on PATH (set AGY_BIN to its path)")
    return [found]


def _remove_dir(path: str) -> None:
    """Remove a temporary directory, trying a few times: on Windows the CLI (or a helper it started) may still hold it."""
    for _ in range(5):
        shutil.rmtree(path, ignore_errors=True)
        if not os.path.exists(path):
            return
        time.sleep(0.5)


def _run_and_reap(argv: list[str], prompt: str, timeout: float, cwd: str, env: dict) -> subprocess.CompletedProcess:
    """Run the CLI, wait for it to exit, and on a timeout kill it with its children (so nothing keeps `cwd` open)."""
    proc = subprocess.Popen(argv, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
                            encoding="utf-8", cwd=cwd, env=env)
    try:
        out, err = proc.communicate(prompt, timeout=timeout)
    except BaseException:
        if sys.platform == "win32":
            subprocess.run(["taskkill", "/F", "/T", "/PID", str(proc.pid)], capture_output=True)
        proc.kill()
        proc.communicate()
        raise
    return subprocess.CompletedProcess(argv, proc.returncode, out, err)


class AgyChat(ChatModel):
    """One model behind the local `agy` CLI (the user's own subscription): no key, no price, and no control of the
    temperature or the seed (the manifest says so). Each call runs `agy --model M --output-format json --sandbox
    --disable-slash-commands` with the prompt on the standard input (the CLI reads it from there when it is not a
    terminal; `-p` takes the prompt as its own value, so it is not used), in an empty temporary directory outside
    the repository, with a timeout and a few attempts. The answer is the `response` field of the JSON. A quota,
    authentication or tool-permission message is not retried: `AgyFatalError`. `--dangerously-skip-permissions` is
    never passed. Answers are cached like any other model's, keyed by provider, model and the exact request."""

    provider = "agy"
    temperature_controllable = seed_controllable = False

    def __init__(self, model: str, *, command: list[str] | None = None, timeout: float = 300.0, attempts: int = 3,
                 backoff: float = 5.0, cache: DiskCache | None = None):
        super().__init__(model, base_url="agy://local", timeout=timeout, cache=cache)
        self.name = f"agy:{model}"
        self.command, self.attempts, self.backoff = command, attempts, backoff
        self.workdir = tempfile.mkdtemp(prefix="agy-empty-")             # an empty working directory: nothing to read or edit
        weakref.finalize(self, _remove_dir, self.workdir)                # a directory the CLI still holds never aborts a run
        self._version: str | None = None

    @property
    def local(self) -> bool:
        return True

    def _cmd(self) -> list[str]:
        return self.command or agy_command()

    def version(self) -> str:
        """`agy --version` (cached), or "unknown"."""
        if self._version is None:
            try:
                out = subprocess.run([*self._cmd(), "--version"], capture_output=True, text=True, encoding="utf-8",
                                     timeout=60, cwd=self.workdir, stdin=subprocess.DEVNULL).stdout.strip()
            except (OSError, subprocess.SubprocessError, AgyError):
                out = ""
            self._version = out.splitlines()[0].strip() if out else "unknown"
        return self._version

    def _run_once(self, prompt: str) -> dict:
        argv = [*self._cmd(), "--model", self.model, "--output-format", "json", "--sandbox", "--disable-slash-commands"]
        env = {k: v for k, v in os.environ.items() if not k.upper().endswith("_API_KEY")}   # the subscription, never a paid key
        try:
            proc = _run_and_reap(argv, prompt, self.timeout, self.workdir, env)
        except subprocess.TimeoutExpired as e:
            raise AgyError(f"{self.name} timed out after {self.timeout:.0f} s") from e
        except OSError as e:
            raise AgyError(f"{self.name}: could not run the agy CLI ({e.__class__.__name__})") from e
        try:
            data = json.loads(proc.stdout)
        except ValueError:
            data = None
        status = (data or {}).get("status") if isinstance(data, dict) else None
        detail = (proc.stderr.strip() or proc.stdout.strip())[:300]
        if proc.returncode != 0 or status != "SUCCESS":
            msg = f"{self.name} failed (exit {proc.returncode}, status {status}): {detail}"
            raise (AgyFatalError if _AGY_FATAL.search(f"{status} {detail}") else AgyError)(msg)
        text = str(data.get("response") or "").strip()
        if not text:
            raise AgyError(f"{self.name} returned no text")
        return {"text": text, "usage": data.get("usage") or {}, "turns": data.get("num_turns"),
                "seconds": data.get("duration_seconds")}

    def complete(self, messages: list[dict], *, max_tokens: int) -> str:
        payload = {"model": self.model, "messages": messages, "max_tokens": max_tokens}      # no temperature, no seed
        return self._complete_cached(payload, messages, "agy")

    def _complete_cached(self, payload: dict, messages: list[dict], provider: str) -> str:
        key = cache_key(provider, payload)
        hit = self.cache.get_json("chat", key) if self.cache is not None else None
        if hit is None:
            prompt = "\n\n".join(m["content"] if m.get("role") in (None, "user") else f"[{m['role']}]\n{m['content']}"
                                  for m in messages)
            started = time.perf_counter()
            for attempt in range(1, self.attempts + 1):
                try:
                    out = self._run_once(prompt)
                    break
                except AgyFatalError:     # (CodexFatalError is one)
                    raise
                except AgyError:
                    if attempt == self.attempts:
                        raise
                    time.sleep(self.backoff * attempt)
            seconds = time.perf_counter() - started
            usage = out["usage"]
            hit = {"content": out["text"], "fingerprint": None, "prompt_tokens": usage.get("input_tokens") or 0,
                   "completion_tokens": (usage.get("output_tokens") or 0) + (usage.get("thinking_tokens") or 0)}
            if self.cache is not None:
                self.cache.put_json("chat", key, hit)
            self.usage["calls"] += 1
            self.call_log.append({"seconds": round(seconds, 4), "prompt_tokens": hit["prompt_tokens"],
                                  "completion_tokens": hit["completion_tokens"], "turns": out["turns"]})
            self.usage["prompt_tokens"] += hit["prompt_tokens"]
            self.usage["completion_tokens"] += hit["completion_tokens"]
        else:
            self.usage["cached"] += 1
        return hit["content"]


class CodexError(AgyError):
    """A call of the `codex` CLI failed (exit code, turn failure, timeout, no text); the cause is in the message."""


class CodexFatalError(CodexError, AgyFatalError):
    """Quota, authentication or a model the account cannot use: retrying cannot help, the run stops and reports it."""


_CODEX_FATAL = re.compile(r"quota|usage limit|rate.?limit|resource.?exhausted|too many requests|429|unauthori[sz]ed|"
                          r"not (?:logged|signed) in|log ?in|authenticat|credential|not supported|not available|"
                          r"does not exist|access|40[13]", re.I)


def codex_command() -> list[str]:
    """The `codex` executable: $CODEX_BIN, or the one on PATH (`codex.cmd` on Windows)."""
    found = os.environ.get("CODEX_BIN") or shutil.which("codex")
    if not found:
        raise CodexError("the codex CLI is not on PATH (set CODEX_BIN to its path)")
    return [found]


class CodexChat(AgyChat):
    """One model behind the local `codex` CLI (the user's own ChatGPT subscription): no key, no price, no control of the
    temperature or the seed. Each call runs `codex exec -m M -s read-only --skip-git-repo-check --ephemeral --color never
    --json -o FILE -` with the prompt on the standard input, in an empty temporary directory outside the repository, with a
    timeout and a few attempts. The answer is the last message the agent wrote (the `-o` file; the `--json` events carry
    the usage and any failure). A quota, authentication or unsupported-model message is `CodexFatalError`, not retried.
    Never `--dangerously-bypass-approvals-and-sandbox`. Cached by provider, model and the exact request."""

    provider = "codex"

    def __init__(self, model: str, **kw):
        super().__init__(model, **kw)
        self.name = f"codex:{model}"
        self.base_url = "codex://local"

    def _cmd(self) -> list[str]:
        return self.command or codex_command()

    def _run_once(self, prompt: str) -> dict:
        outfile = os.path.join(self.workdir, f"last-{uuid.uuid4().hex}.txt")
        argv = [*self._cmd(), "exec", "-m", self.model, "-s", "read-only", "--skip-git-repo-check", "--ephemeral",
                "--color", "never", "--json", "-o", outfile, "-"]
        env = {k: v for k, v in os.environ.items() if not k.upper().endswith("_API_KEY")}   # the subscription, never a paid key
        try:
            proc = _run_and_reap(argv, prompt, self.timeout, self.workdir, env)
        except subprocess.TimeoutExpired as e:
            raise CodexError(f"{self.name} timed out after {self.timeout:.0f} s") from e
        except OSError as e:
            raise CodexError(f"{self.name}: could not run the codex CLI ({e.__class__.__name__})") from e
        failure, usage, message = "", {}, ""
        for line in proc.stdout.splitlines():
            try:
                ev = json.loads(line)
            except ValueError:
                continue
            if not isinstance(ev, dict):
                continue
            kind = ev.get("type")
            if kind == "turn.failed":
                failure = str((ev.get("error") or {}).get("message") or "turn failed")
            elif kind == "error" and not failure:
                failure = str(ev.get("message") or "error")
            elif kind == "turn.completed":
                usage = ev.get("usage") or {}
            elif kind == "item.completed" and (ev.get("item") or {}).get("type") == "agent_message":
                message = str(ev["item"].get("text") or "")
        text = ""
        try:
            with open(outfile, encoding="utf-8") as f:
                text = f.read().strip()
        except OSError:
            pass
        text = text or message.strip()
        if proc.returncode != 0 or failure:
            detail = (failure or proc.stderr.strip() or proc.stdout.strip())[:300]
            msg = f"{self.name} failed (exit {proc.returncode}): {detail}"
            raise (CodexFatalError if _CODEX_FATAL.search(detail) else CodexError)(msg)
        if not text:
            raise CodexError(f"{self.name} returned no text")
        return {"text": text, "turns": 1, "seconds": None,
                "usage": {"input_tokens": usage.get("input_tokens"),
                          "output_tokens": usage.get("output_tokens"),
                          "thinking_tokens": usage.get("reasoning_output_tokens")}}

    def complete(self, messages: list[dict], *, max_tokens: int) -> str:
        payload = {"model": self.model, "messages": messages, "max_tokens": max_tokens}      # no temperature, no seed
        return self._complete_cached(payload, messages, "codex")


# --- units ----------------------------------------------------------------------------------------

_DROPPED = re.compile(r"^(?:#{1,6}(?:\s|$)|```|[-=*_]{3,}$)")
_SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[\"'“«(]?[A-ZÀ-ÖØ-Þ])")
_ABBREVIATION = re.compile(r"\b(?:e\.g|i\.e|etc|cf|vs|fig|eq|ex|p\.ex|sr|sra|dr|dra|prof|aprox|obs|n[oº])\.$", re.I)


def split_sentences(line: str) -> list[str]:
    """The safety net under "one sentence per line": a line holding two sentences is cut at a
    sentence end followed by a capital, never after a common abbreviation."""
    out: list[str] = []
    for piece in _SENTENCE_END.split(line.strip()):
        if out and _ABBREVIATION.search(out[-1]):
            out[-1] = f"{out[-1]} {piece}"
        elif piece:
            out.append(piece)
    return out


def split_units(body: str) -> tuple[list[str], int]:
    """(units, dropped line count) from a model's markdown. A heading line is dropped, not kept:
    the product's ingester opens a page at every ATX heading, so one `#` inside a section would
    shift every page number after it. Code fences and horizontal rules go with it."""
    lines = [line.strip() for line in body.strip().splitlines()]
    units: list[str] = []
    dropped, i = 0, 0
    while i < len(lines):
        line = lines[i]
        if not line:
            i += 1
        elif _DROPPED.match(line):
            dropped += 1
            i += 1
        elif line.startswith("|"):
            start = i
            while i < len(lines) and lines[i].startswith("|"):
                i += 1
            units.append("\n".join(lines[start:i]))
        elif line.startswith("$$") or line.startswith("\\["):
            opener, close = ("$$", "$$") if line.startswith("$$") else ("\\[", "\\]")
            start, i = i, i + 1
            if not line[len(opener):].endswith(close):       # the equation runs past its first line
                while i < len(lines) and not lines[i].endswith(close):
                    i += 1
                i = min(i + 1, len(lines))
            units.append("\n".join(x for x in lines[start:i] if x))
        elif unit_kind(line) == "item":
            units.append(line)
            i += 1
        else:
            units.extend(split_sentences(line))
            i += 1
    return units, dropped


def structure_found(units: list[str], structure: str) -> bool:
    """The requested block is there and no other kind of block is."""
    kinds = Counter(unit_kind(u) for u in units)
    blocks = set(kinds) - {"sentence"}
    tables = [u for u in units if unit_kind(u) == "table"]
    return {"prose": not blocks,
            "derivation": blocks == {"equation"},
            "table": blocks == {"table"} and any(len(t.splitlines()) >= 3 for t in tables),
            "list": blocks == {"item"} and kinds["item"] >= 2}[structure]


# --- rule 2: the labels of the check --------------------------------------------------------------

_R2_CLEAN = re.compile(r"[*`]|^[\s>#+•-]+")                       # markdown emphasis, code ticks, bullets and quotes in front of a line
_R2_LINE = re.compile(r"^\[?\s*(\d+)\s*\]?\s*[|:.)–—-]*\s*"
                      r"(?:(fact)\s*[:=]\s*(\d+(?:\s*[,+/&]\s*\d+)*)|(link)|(new))\b[\s|:–—-]*(.*)$", re.I)
_R2_REPAIR = re.compile(r"^\[?\s*(\d+)\s*\]?\s*[|:.)–—-]*\s*(remove|delete|rewrite)\b[\s|:–—-]*(.*)$", re.I)


def _numbered_page(units: list[str]) -> str:
    """The page as the check reads it: every unit under its number in square brackets."""
    return "\n".join(f"[{n}] {u}" for n, u in enumerate(units, start=1))


def _facts_text(section: Section) -> str:
    return "\n".join(f"{k}. {f.text}" for k, f in enumerate(section.facts, start=1))


def parse_labels(reply: str, n_units: int, n_facts: int) -> dict:
    """{"parsed": bool, "labels": [one per unit: {"n", "label": fact|link|new, "facts": [k], "quote", "unlabeled"}]} from the
    check's reply. A line is `<n> | fact:<k>`, `<n> | link` or `<n> | new | "<quote>"`, with markdown, a bullet, `1.` for
    `1 |` or a bracketed number around it; `fact:1,3` is two facts. The first line of a unit counts. A unit with no readable
    label (or a fact number outside the list) is `new` with `unlabeled` True: a page is not trusted on a sentence nobody
    labelled. A reply with no readable label at all is `parsed` False."""
    found: dict[int, dict] = {}
    for raw in reply.splitlines():
        m = _R2_LINE.match(_R2_CLEAN.sub("", raw.strip()).strip())
        if not m or not 1 <= int(m.group(1)) <= n_units or int(m.group(1)) in found:
            continue
        n, label = int(m.group(1)), "fact" if m.group(2) else ("link" if m.group(4) else "new")
        ks = [int(x) for x in re.findall(r"\d+", m.group(3) or "") if 1 <= int(x) <= n_facts]
        if label == "fact" and not ks:
            continue
        found[n] = {"n": n, "label": label, "facts": sorted(set(ks)), "quote": m.group(6).strip(_QUOTES).strip() or None,
                    "unlabeled": False}
    labels = [found.get(n) or {"n": n, "label": "new", "facts": [], "quote": None, "unlabeled": True}
              for n in range(1, n_units + 1)]
    return {"parsed": bool(found), "labels": labels}


def judge_labels(labels: list[dict], units: list[str], n_facts: int, parsed: bool = True) -> dict:
    """The page judged by its labels: PASS when no sentence is `new` and every fact has at least one `fact:<k>` sentence.
    {"verdict", "new": [{"n", "quote" (as the checker quoted it), "text" (the unit), "unlabeled"}], "propositions": [the
    texts of the new units], "covered": [k], "missing": [k]}. A page nobody could read has every fact missing."""
    new = [{"n": x["n"], "quote": x["quote"], "text": units[x["n"] - 1], "unlabeled": x["unlabeled"]}
           for x in labels if x["label"] == "new"]
    covered = sorted({k for x in labels if x["label"] == "fact" for k in x["facts"]})
    missing = [k for k in range(1, n_facts + 1) if k not in covered] if parsed else list(range(1, n_facts + 1))
    return {"verdict": PASS if parsed and not new and not missing else FAIL, "new": new,
            "propositions": [x["text"] for x in new], "covered": covered, "missing": missing}


def check_page(checker: ChatModel, language: str, facts: list[str], units: list[str]) -> dict:
    """One call of the verifier on a page: the labels, the judgement and the raw reply (no call for an empty page)."""
    if not units:
        return {"parsed": True, "labels": [], "raw": "", "units": [], **judge_labels([], [], len(facts))}
    prompt = RULE2_PROMPT.format(language=LANGUAGE[language], facts="\n".join(f"{k}. {t}" for k, t in enumerate(facts, start=1)),
                                 spec=content_spec(LANGUAGE[language]), page=_numbered_page(units))
    reply = checker.complete([{"role": "user", "content": prompt}], max_tokens=RULE2_TOKENS)
    read = parse_labels(reply, len(units), len(facts))
    return {**read, **judge_labels(read["labels"], units, len(facts), read["parsed"]), "raw": reply, "units": list(units)}


def parse_repair(reply: str, wanted: list[int]) -> dict[int, str | None]:
    """{n: None (remove) | the new text} for each wanted sentence number. A sentence the reply does not mention, or rewrites
    to nothing, is removed: removing a sentence the check called new cannot add a proposition."""
    out: dict[int, str | None] = {}
    for raw in reply.splitlines():
        m = _R2_REPAIR.match(_R2_CLEAN.sub("", raw.strip()).strip())
        if m and int(m.group(1)) in wanted and int(m.group(1)) not in out:
            out[int(m.group(1))] = (m.group(3).strip(_QUOTES).strip() or None) if m.group(2).lower() == "rewrite" else None
    return {n: out.get(n) for n in wanted}


def apply_repair(units: list[str], edits: dict[int, str | None]) -> list[str]:
    """The page with only the edited sentences changed: removed, or replaced by the sentences of the new text."""
    out: list[str] = []
    for n, unit in enumerate(units, start=1):
        if n not in edits:
            out.append(unit)
        elif edits[n]:
            out += split_units(edits[n])[0]
    return out


def rule2_summary(sections: dict) -> dict | None:
    """What the pages say of rule 2, or None when no page was checked (a corpus written without the check)."""
    checked = [(sid, s["rule2"]) for sid, s in sections.items() if s.get("rule2")]
    if not checked:
        return None
    first_fail = [c for _, c in checked if c["checks"][0]["verdict"] == FAIL]
    return {"pages_checked": len(checked), "pass_first_time": len(checked) - len(first_fail),
            "failed_first_time": len(first_fail), "rewritten": sum(c["rewritten"] for _, c in checked),
            "repaired": sum(bool(c.get("repair_attempts")) for _, c in checked),
            "redone": sum(bool(c.get("redone")) for _, c in checked),
            "passed_after_rewrite": sum(1 for c in first_fail if not c["excluded"]),
            "excluded_pages": sorted(sid for sid, c in checked if c["excluded"]),
            "excluded_documents": sorted({sid.split(":")[0] for sid, c in checked if c["excluded"]})}


# --- the writer -----------------------------------------------------------------------------------

WRITER, CHECKER = "writer", "checker"


class LLMWriter:
    """One chat call per section, one more when the structure request is missing, and with a `checker` one check call
    per page; a page with `new` sentences gets one repair call (the writer's model, those sentences only) and a new check,
    up to `REPAIR_ATTEMPTS` times, and a page that does not state every fact is written again once. What each section
    got is kept in `sections` for the filter report."""

    def __init__(self, chat: ChatModel, *, words: int | None = None, words_per_fact: int | None = None,
                 checker: ChatModel | None = None):
        """`words_per_fact`: the length asked of a page is this many words for each fact it states (the long-page corpus,
        `scripts/llm_corpus.py --words-per-fact`); `words`: one fixed length for every section (the `--out` mode); with
        neither, the first corpus's 80 + 60 per fact, which writes pages shorter than a chunk.
        `checker`: the model that checks rule 2 (the filter's, of another family); None writes the page unchecked."""
        self.chat = chat
        self.words, self.words_per_fact = words, words_per_fact
        self.checker = checker
        revision = f"[{chat.revision[:12]}]" if getattr(chat, "revision", None) else ""
        self.name = f"llm:{chat.name.removeprefix('chat:')}{revision}#{prompts_sha256()['write'][:12]}"
        self.sections: dict[str, dict] = {}
        self._units: dict[str, list[str]] = {}

    # the steps are generators that yield the model the NEXT call goes to: one page runs them to the end
    # (`write_section`), and `write_batch` advances every page one model at a time

    def _ask_structure(self, state: dict, section: Section):
        if not structure_found(state["units"], section.structure):
            state["messages"] += [{"role": "assistant", "content": state["body"]},
                                  {"role": "user", "content": ASK_AGAIN[section.structure]}]
            yield WRITER
            state["body"] = self.chat.complete(state["messages"], max_tokens=WRITE_TOKENS)
            state["units"], state["dropped"] = split_units(state["body"])
            state["asks"] += 1

    def _draft(self, state: dict, section: Section, language: str, note: str = ""):
        n = len(section.facts)
        words = self.words or (self.words_per_fact or 0) * n or 80 + 60 * n
        prompt = WRITE_PROMPT.format(language=LANGUAGE[language], title=section.title, facts=_facts_text(section),
                                     structure=STRUCTURE_REQUEST[section.structure], words=words,
                                     per_fact=round(words / n), n_facts=n, spec=content_spec(LANGUAGE[language])) + note
        state["messages"] = [{"role": "user", "content": prompt}]
        yield WRITER
        state["body"] = self.chat.complete(state["messages"], max_tokens=WRITE_TOKENS)
        state["units"], state["dropped"] = split_units(state["body"])
        state["asks"] += 1
        yield from self._ask_structure(state, section)
        state["structure_lost"] = False

    def _repair(self, state: dict, section: Section, language: str, check: dict):
        targets = "\n".join(f'{x["n"]}. "{x["text"]}"' for x in check["new"])
        prompt = REPAIR_PROMPT.format(language=LANGUAGE[language], facts=_facts_text(section), spec=content_spec(LANGUAGE[language]),
                                      page=_numbered_page(state["units"]), targets=targets)
        yield WRITER
        reply = self.chat.complete([{"role": "user", "content": prompt}], max_tokens=REPAIR_TOKENS)
        edits = parse_repair(reply, [x["n"] for x in check["new"]])
        state["units"] = apply_repair(state["units"], edits)
        state["structure_lost"] = not structure_found(state["units"], section.structure)
        state["history"].append({"event": "repair", "attempt": state["repairs"],
                                 "sentences": [{"n": x["n"], "text": x["text"],
                                                "action": "rewrite" if edits[x["n"]] else "remove",
                                                "replacement": edits[x["n"]]} for x in check["new"]], "raw": reply})

    def _steps(self, section: Section, language: str):
        state = {"messages": [], "body": "", "units": [], "dropped": 0, "asks": 0, "checks": [], "history": [], "repairs": 0,
                 "redone": False, "structure_lost": False, "reason": None}
        yield from self._draft(state, section, language)
        if self.checker is not None:
            facts = [f.text for f in section.facts]
            while True:
                yield CHECKER
                check = check_page(self.checker, language, facts, state["units"])
                state["checks"].append(check)
                state["history"].append({"event": "check", "verdict": check["verdict"], "new": [x["n"] for x in check["new"]],
                                         "missing": check["missing"], "parsed": check["parsed"]})
                lost = state["structure_lost"]
                if check["verdict"] == PASS and not (lost and not state["redone"]):
                    break
                if (check["missing"] or not check["parsed"] or lost) and not state["redone"]:
                    state["redone"] = True
                    why = "unreadable check" if not check["parsed"] else "coverage" if check["missing"] else "structure lost"
                    state["history"].append({"event": "redo", "reason": why, "missing": check["missing"]})
                    missing = (f" It did not state: fact(s) {', '.join(map(str, check['missing']))}."
                               if check["parsed"] and check["missing"] else "")
                    added = (" It added these sentences, which must not come back: "
                             + " | ".join(f'"{x["text"]}"' for x in check["new"]) + ".") if check["new"] else ""
                    state["repairs"] = 0
                    yield from self._draft(state, section, language, REDO_NOTE.format(missing=missing, added=added))
                    continue
                if check["missing"] or not check["parsed"]:
                    state["reason"] = ("the check could not be read" if not check["parsed"] else
                                       f"fact(s) {', '.join(map(str, check['missing']))} not stated") + " after the page was written again"
                    break
                if not check["new"]:
                    break                     # (a page that passes but lost its structure after the redo is kept, not honoured)
                if state["repairs"] >= REPAIR_ATTEMPTS:
                    state["reason"] = f"{len(check['new'])} sentence(s) beyond the facts still after {REPAIR_ATTEMPTS} repair(s)"
                    break
                state["repairs"] += 1
                yield from self._repair(state, section, language, check)
        self._close(section, state)

    def _close(self, section: Section, state: dict) -> None:
        excluded = bool(state["checks"]) and state["checks"][-1]["verdict"] == FAIL
        if not state["units"] and not excluded:
            raise ProviderError(f"{self.chat.name} wrote nothing usable for {section.id}")
        record = {"topic": section.topic, "structure": section.structure, "asks": state["asks"],
                  "honoured": structure_found(state["units"], section.structure),
                  "units": len(state["units"]), "dropped_lines": state["dropped"]}
        if state["checks"]:
            first, last = state["checks"][0], state["checks"][-1]
            record["rule2"] = {"verdict": first["verdict"], "propositions": first["propositions"], "missing": first["missing"],
                               "rewritten": bool(state["repairs"] or state["redone"]), "repair_attempts": state["repairs"],
                               "redone": state["redone"], "final_verdict": last["verdict"],
                               "final_propositions": last["propositions"], "final_missing": last["missing"],
                               "excluded": excluded, "reason": state["reason"] if excluded else None,
                               "checks": state["checks"], "history": state["history"]}
        self.sections[section.id] = record
        self._units[section.id] = state["units"]

    def write_section(self, section: Section, language: str) -> list[str]:
        for _ in self._steps(section, language):
            pass
        return self._units[section.id]

    def write_batch(self, items: list[tuple[Section, str]]) -> dict[str, list[str]]:
        """The same pages as `write_section`, one model at a time: every page advances through its next writer calls, then
        through its next checks, and so on until all are done, so one GPU serves one model at a time. The calls are the same,
        so the cache serves either order."""
        gens = {s.id: self._steps(s, lang) for s, lang in items}
        pending = {sid: next(g, None) for sid, g in gens.items()}
        while any(pending.values()):
            for kind in (WRITER, CHECKER):
                for sid in [x for x, k in pending.items() if k == kind]:
                    pending[sid] = next(gens[sid], None)
        return {s.id: self._units[s.id] for s, _ in items}


# --- the consistency filter -----------------------------------------------------------------------

_LABEL = re.compile(r"^(?:question|pergunta)\s*:\s*", re.I)
_LANG = r"(?:em\s+portugu[eê]s|in\s+english|portugu[eê]s|english)(?:\s*\([^)]*\)|\s+brasileiro)?"
_LANG_LABEL = re.compile(rf"^{_LANG}\W*$", re.I)                       # a line that is only the label
_LANG_PREFIX = re.compile(rf"^{_LANG}\s*:\s*", re.I)                  # the label in front of the question
_ITEM = re.compile(r"^(?:\(?\d+[.)]|\(?[a-z][.)])\s+", re.I)          # "1. " or "a) " in front of a part
_QUOTES = " \"“”«»`"


def _plain(line: str) -> str:
    """One line without markdown emphasis, heading, quote, bullet and list marks, without a leading label and
    without surrounding quotes."""
    line = re.sub(r"^\s*(?:#{1,6}\s+|>\s*|[-+]\s+)", "", line.strip())
    for _ in range(3):                                      # emphasis nested in emphasis: **"... *term* ..."**
        line = re.sub(r"(\*{1,3})(?=\S)(.+?)(?<=\S)\1", r"\2", line)
    line = line.replace("**", "").strip(_QUOTES)
    line = _LANG_PREFIX.sub("", _LABEL.sub("", line)).strip(_QUOTES)
    return _ITEM.sub("", line).strip(_QUOTES).strip()


def extract_question(text: str, multi_hop: bool = False) -> str:
    """The question in a model's reply, or "" (NO_QUESTION) when no text is left. Models open with a language label
    ("**Em português (Brasil):**", "**In English:**", alone or in front of the question) or an introduction, trail
    "Specifically:" or follow the question with an explanation. A label in front of the question is stripped and a line
    that is only a label, or ends in ":" with no "?", is dropped; text after the last "?" of a line is cut when it holds
    no "?" itself. A factual reply is the first line ending in "?" (the first line left when none does); a multi-hop
    reply is the first block of consecutive lines ending in "?", joined, so its parts stay together."""
    rows, paragraph, opens = [], 0, False        # (paragraph, line): parts of one question share a paragraph, and a
    for raw in text.strip().splitlines():        # line ending in ":" ("Break this into two parts:") opens the next one
        if not raw.strip():
            paragraph += 0 if opens else 1
            continue
        line = _plain(raw)
        opens = line.endswith(":")
        if line and not _LANG_LABEL.match(line):
            line = line[:line.rindex("?") + 1] if "?" in line else line
            if "?" in line or not line.endswith(":"):
                rows.append((paragraph, line))
    lines = [x for _, x in rows]
    marked = [i for i, x in enumerate(lines) if x.endswith("?")]
    if not marked:
        return lines[0] if lines else ""
    if not multi_hop:
        return lines[marked[0]]
    end = marked[0]
    while end + 1 < len(lines) and lines[end + 1].endswith("?") and rows[end + 1][0] == rows[marked[0]][0]:
        end += 1
    return " ".join(lines[marked[0]:end + 1])


def _first_word(text: str) -> str:
    m = re.match(r"[A-Za-z_]+", text.strip().lstrip("*`\"'“ "))
    return m.group(0).upper() if m else ""


def _judge_raw(answerer: ChatModel, fragment: str, question: str, reference: str) -> tuple[str, str, str, str]:
    """(answer, verdict, raw answer, raw verdict reply) of the answerer reading only `fragment`; the raw verdict
    reply is "" when the answer was INSUFFICIENT and no verdict was asked."""
    raw_answer = answerer.complete([{"role": "user", "content": ANSWER_PROMPT.format(
        fragment=fragment, question=question)}], max_tokens=ANSWER_TOKENS)
    answer = raw_answer.strip()
    if _first_word(answer) == INSUFFICIENT:
        return answer, INSUFFICIENT, raw_answer, ""
    raw_verdict = answerer.complete([{"role": "user", "content": VERDICT_PROMPT.format(
        fragment=fragment, question=question, answer=answer, fact=reference)}], max_tokens=VERDICT_TOKENS)
    said = _first_word(raw_verdict)
    return answer, said if said in VERDICTS else "UNPARSED", raw_answer, raw_verdict


def _judge(answerer: ChatModel, fragment: str, question: str, reference: str) -> tuple[str, str]:
    """(answer, verdict) of the answerer reading only `fragment`."""
    return _judge_raw(answerer, fragment, question, reference)[:2]


def _fragment(page) -> str:
    return f"## {page.title}\n\n{page.text}"


def consistency_filter(doc: Document, *, asker: ChatModel, answerer: ChatModel,
                       multi_hop: str = DEFAULT_MULTI_HOP_RULE) -> tuple[list[Question], list[dict]]:
    """(kept questions, one row per question asked). The ids, kinds, fact ids and expected pages are
    the template path's (`derive_questions`); the asker writes the question from the declared fact
    alone, the answerer answers it from the expected pages alone, and the answerer's verdict keeps
    it only when that answer is fully deducible from those pages and agrees with the fact.

    A kept factual question is then asked of every other page of its topic in the document. One
    that answers it too makes `expect_pages` short by a page, so the question is dropped as
    ANSWERED_ELSEWHERE: a partial-pressure derivation that displays the ideal gas law answers the
    gas-law question two pages before it (the 2026-09-28 test run, once in each language)."""
    language = LANGUAGE[doc.skeleton.language]
    facts = {f.id: (s, f) for s in doc.skeleton.sections for f in s.facts}
    pages = {p.number: p for p in doc.pages}
    topic_of = {p.number: s.topic for p, s in zip(doc.pages, doc.skeleton.sections, strict=True)}
    kept: list[Question] = []
    rows: list[dict] = []
    for q in derive_questions(doc, multi_hop):
        pairs = [facts[i] for i in q.fact_id.split("+")]
        if len(pairs) == 1:
            (s, f), = pairs
            prompt = QUESTION_PROMPT.format(language=language, title=s.title, fact=f.text)
        else:
            (sa, fa), (sb, fb) = pairs
            prompt = MULTI_HOP_PROMPT.format(language=language, title_a=sa.title, fact_a=fa.text,
                                             title_b=sb.title, fact_b=fb.text)
        question_raw = asker.complete([{"role": "user", "content": prompt}], max_tokens=QUESTION_TOKENS)
        question = extract_question(question_raw, multi_hop=len(pairs) > 1)
        reference = " ".join(f.text for _, f in pairs)
        answer, verdict, elsewhere, answer_raw, verdict_raw = "", "NO_QUESTION", [], "", ""
        if question:
            answer, verdict, answer_raw, verdict_raw = _judge_raw(
                answerer, "\n\n".join(_fragment(pages[n]) for n in q.expect_pages), question, reference)
        judge_verdict = verdict
        if verdict == "ACCEPT" and q.kind == "factual":
            for n, page in pages.items():
                if n not in q.expect_pages and topic_of[n] == pairs[0][0].topic:
                    if _judge(answerer, _fragment(page), question, reference)[1] == "ACCEPT":
                        elsewhere.append(n)
            if elsewhere:
                verdict = "ANSWERED_ELSEWHERE"
        rows.append({"id": q.id, "kind": q.kind, "topic": "+".join(dict.fromkeys(s.topic for s, _ in pairs)),
                     "fact_id": q.fact_id, "fact": reference, "pages": list(q.expect_pages),
                     "question": question, "answer": answer, "verdict": verdict, "accepted": verdict == "ACCEPT",
                     "answered_elsewhere_by": elsewhere,
                     # as the models said it, to calibrate the filter: the asker's reply, the answerer's reply, the
                     # verdict reply (empty when the answer was INSUFFICIENT) and the verdict before the elsewhere check
                     "question_raw": question_raw, "answer_raw": answer_raw, "verdict_raw": verdict_raw,
                     "judge_verdict": judge_verdict})
        if verdict == "ACCEPT":
            kept.append(replace(q, text=question))
    return kept, rows


def _tally(rows: list[dict]) -> dict:
    verdicts = Counter(r["verdict"] for r in rows)
    n, accepted = len(rows), verdicts.get("ACCEPT", 0)
    return {"questions": n, "accepted": accepted, "rejected": n - accepted,
            "rejection_rate": round((n - accepted) / n, 4) if n else None,
            "verdicts": dict(sorted(verdicts.items()))}


def filter_report(rows: list[dict], *, writer: LLMWriter, asker: ChatModel, answerer: ChatModel) -> dict:
    """`filter_report.json`. Per topic counts the factual items only: a multi-hop item belongs to
    two topics, so it is counted under its kind instead of being charged to either."""
    by_topic: dict[str, list] = defaultdict(list)
    by_kind: dict[str, list] = defaultdict(list)
    for r in rows:
        by_kind[r["kind"]].append(r)
        if r["kind"] == "factual":
            by_topic[r["topic"]].append(r)
    structure: dict[str, Counter] = defaultdict(Counter)
    for s in writer.sections.values():
        c = structure[s["structure"]]
        c["sections"] += 1
        c["honoured"] += int(s["honoured"])
        c["asked_twice"] += int(s["asks"] > 1)
    return {"writer": writer.name, "question_model": asker.name, "filter_model": answerer.name,
            "prompts_sha256": prompts_sha256(), "overall": _tally(rows),
            "by_topic": {t: _tally(v) for t, v in sorted(by_topic.items())},
            "by_kind": {k: _tally(v) for k, v in sorted(by_kind.items())},
            "structure": {k: dict(v) for k, v in sorted(structure.items())},
            "rule2": rule2_summary(writer.sections), "sections": writer.sections, "items": rows}
