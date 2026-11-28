"""The LLM writer and the factual consistency filter (decision 0010).

The writer turns one skeleton section into prose in the skeleton's language: every declared fact
stated, no further proposition added, the section's structure request (a derivation, a table, a
list) honoured. It returns UNITS: one per prose sentence, one per list item, one per table and one
per display equation, and the page keeps them as markdown (`synthetic.join_units`). A section whose
structure is missing is asked once more, and whether it was finally honoured is reported.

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
import time
import urllib.parse
from collections import Counter, defaultdict
from dataclasses import replace

from ..retrieval.cache import DiskCache, cache_key
from ..retrieval.providers import ProviderError, _key, _post_json
from .skeleton import Section
from .synthetic import DEFAULT_MULTI_HOP_RULE, Document, Question, derive_questions, unit_kind

LANGUAGE = {"pt": "Brazilian Portuguese", "en": "English"}

WRITE_PROMPT = """You are writing one section of a study document in {language}, the kind of text a student reads in a course handout.

Section title: {title}
Facts this section must state, all of them, each completely and correctly:
{facts}

Structure: {structure}

Rules:
1. Write only the body of the section, in {language}: no heading, no title line, no preface, no note to the reader.
2. State every fact above. Explain and connect them, but state no other proposition about the subject: no further definition, theorem, property, worked example or historical remark. Nothing may contradict a fact. Connecting prose that is not a new proposition is allowed and welcome: transitions, a restatement of the same fact in other words, context that states no new fact.
3. One sentence per line. Leave a blank line between paragraphs and around a table, a list or a display equation.
4. Inline mathematics goes between single dollar signs; display mathematics between $$ on lines of their own.
5. At least {words} words and at most {max_words} words."""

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
WRITE_TOKENS, QUESTION_TOKENS, ANSWER_TOKENS, VERDICT_TOKENS = 8000, 2000, 3000, 2000


def _sha(*parts) -> str:
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


# The filter's procedure, hashed with its prompts: a change to what it asks of which pages is a new filter.
FILTER_PROCEDURE = "answer from the expected pages, then from each other page of the topic (answered elsewhere)"


def _extraction_source() -> str:
    """The source of the question extractor, hashed with the question prompts: any change to how a reply becomes a
    question is a new question stage."""
    return "\n".join([inspect.getsource(extract_question), inspect.getsource(_plain),
                      _LANG_LABEL.pattern, _LANG_PREFIX.pattern, _ITEM.pattern, _LABEL.pattern, _QUOTES])


def prompts_sha256() -> dict[str, str]:
    """What the manifest records, so a corpus names the exact instructions that wrote it."""
    return {"write": _sha(WRITE_PROMPT, STRUCTURE_REQUEST, ASK_AGAIN),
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
            self.usage["calls"] += 1
            self.call_log.append({"seconds": round(seconds, 4), "prompt_tokens": hit["prompt_tokens"],
                                  "completion_tokens": hit["completion_tokens"]})
            self.usage["prompt_tokens"] += hit["prompt_tokens"]
            self.usage["completion_tokens"] += hit["completion_tokens"]
        else:
            self.usage["cached"] += 1
        if hit.get("fingerprint"):
            self.fingerprints.add(hit["fingerprint"])
        return hit["content"]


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


# --- the writer -----------------------------------------------------------------------------------

class LLMWriter:
    """One chat call per section, and one more when the structure request is missing. What each
    section got is kept in `sections` for the filter report."""

    def __init__(self, chat: ChatModel, *, words: int | None = None):
        """`words`: one fixed length target per section (the long-page corpus, `scripts/llm_corpus.py`);
        None keeps the first corpus's 80 + 60 per fact, which writes pages shorter than a chunk."""
        self.chat = chat
        self.words = words
        revision = f"[{chat.revision[:12]}]" if getattr(chat, "revision", None) else ""
        self.name = f"llm:{chat.name.removeprefix('chat:')}{revision}#{prompts_sha256()['write'][:12]}"
        self.sections: dict[str, dict] = {}

    def write_section(self, section: Section, language: str) -> list[str]:
        words = self.words or 80 + 60 * len(section.facts)
        facts = "\n".join(f"{k}. {f.text}" for k, f in enumerate(section.facts, start=1))
        prompt = WRITE_PROMPT.format(language=LANGUAGE[language], title=section.title, facts=facts,
                                     structure=STRUCTURE_REQUEST[section.structure],
                                     words=words, max_words=words * 3 // 2)
        messages = [{"role": "user", "content": prompt}]
        body = self.chat.complete(messages, max_tokens=WRITE_TOKENS)
        units, dropped = split_units(body)
        asks = 1
        if not structure_found(units, section.structure):
            messages += [{"role": "assistant", "content": body},
                         {"role": "user", "content": ASK_AGAIN[section.structure]}]
            body = self.chat.complete(messages, max_tokens=WRITE_TOKENS)
            units, dropped = split_units(body)
            asks = 2
        if not units:
            raise ProviderError(f"{self.chat.name} wrote nothing usable for {section.id}")
        self.sections[section.id] = {"topic": section.topic, "structure": section.structure, "asks": asks,
                                     "honoured": structure_found(units, section.structure),
                                     "units": len(units), "dropped_lines": dropped}
        return units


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
            "sections": writer.sections, "items": rows}
