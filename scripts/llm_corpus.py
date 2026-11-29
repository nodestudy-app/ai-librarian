"""The v1 corpus by the LLM writer, pt and en (decisions 0010, 0012, 0015): long pages, cache, manifest, filter.

The first LLM corpus (2026-09-28) wrote pages of about 1,300 characters, shorter than the 2,000-character
chunk arm C cuts, so a fixed chunk never split an idea and the S1 satellite had nothing to learn from. Every
section is now asked for words in proportion to its facts (`--words-per-fact`, default 120; the `--out` mode keeps a fixed
`--page-words`, default 500, about 3,200 characters, 1.6 chunks), so a page spans two chunks and the fixed cut lands inside it. Nothing else is reimplemented: this script drives
`corpus --writer llm` (`ai_librarian.cli.cmd_corpus`: LLMWriter, consistency_filter with the `unique-topics`
multi-hop rule of decision 0015, SQLite cache, manifest) once per language.

    python scripts/llm_corpus.py --out <dir> --n 40 --writer-model M --dry-run
    python scripts/llm_corpus.py --out <dir> --limit 5 --writer-model M --prices prices.json --max-usd 2 ...

A model set (configs/llm_models/<name>.toml: one model per role, with its server, checkpoint and family) runs in
separate, resumable stages instead, one directory each under runs/llm/<set>/<seed>/ (skeletons and the fact bank are
shared, under runs/llm/_shared/<seed>/, since no model decides them):

    python scripts/llm_corpus.py --model-set opcao1 --limit 5                   # write -> filter -> review
    python scripts/llm_corpus.py --model-set opcao1 --stage write               # or one stage at a time
    python scripts/llm_corpus.py --model-set outro --reuse-write runs/llm/opcao1/20260915   # only the filter changes
    python scripts/llm_corpus.py --model-set opcao1 --sequential                # one GPU: all of write, then all of filter

Rule 2 of decision 0010 (the writer states no proposition beyond the page's facts) is checked in the write stage of a
model set against ONE content specification (`ai_librarian.experiment.llm_writer.content_spec`), from which the prompts
that write, check and repair a page are built. The filter's model, of another family, labels every sentence of a page
`fact:<k>`, `link` or `new` (one strict line per sentence); a page passes when no sentence is `new` and every fact has a
`fact:<k>` sentence. A `new` sentence is removed or rewritten alone by the writer's model and the page is checked again, up
to twice; a page that does not state every fact is written again once; a document leaves the corpus only when a page does
not recover, named with the reason in the write and filter manifests. The raw replies, the labels and the repair history are
in `write/<language>/sections.json` and the filter report. The old `--out` mode does not check (it runs through
`ai_librarian.cli`). `--rule2-fail-share` sets the share of pages the estimate assumes have a `new` sentence at the first check.
`scripts/llm_rule2_calibrate.py` measures the verifier against a hand-labelled sample.

Each stage writes a manifest with the hash of the configuration of the roles that produced it and of its inputs; a
stage whose hashes did not change is skipped (`--force` redoes it), and the SQLite cache makes a redone stage free
for every call already made.

`--dry-run` calls no provider and reads no key. It renders the REAL prompts (the writer's and the filter's own
code, with a canned reply in place of the model, so the page the filter reads is as long as the writer is asked
for) and prints calls and input and output tokens per document and in total, split into the writer (sections
and questions, the writer model) and the filter (answers and verdicts). Tokens are characters over a ratio
(`--chars-per-token`): the real tokenizers are the providers', so it is an estimate, not a count.
A run that is not a dry run refuses to start without `--prices` (a JSON file, {model: {"input_usd_per_mtok": x,
"output_usd_per_mtok": y}}) and `--max-usd`, aborts when the estimate passes the ceiling, and stops mid-run
when the tokens actually billed (priced at the dearer of the two models) pass it. The cache is not optional:
a stopped run resumes from it for free, and `--limit N` (1 to 5) generates the first N documents of each
language, which are the same documents the full run starts with.

Metrics of fact on a corpus by another writer do not apply (decision 0016); this script writes the corpus, it
does not score it.
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import importlib.util
import json
import os
import queue
import re
import shutil
import sys
import threading
import time
import tomllib
import urllib.parse
from collections import defaultdict
from pathlib import Path
from types import SimpleNamespace

from ai_librarian import cli
from ai_librarian.experiment import (TOPIC_BANK, boundary_labels, derive_questions, generate_skeleton,
                                     render_document)
from ai_librarian.experiment.llm_writer import (LANGUAGE, MULTI_HOP_PROMPT, QUESTION_PROMPT, QUESTION_TOKENS, AgyChat, ChatModel, CodexChat,
                                                LLMWriter, consistency_filter, filter_report, is_local_url,
                                                prompts_sha256, rule2_summary)
from ai_librarian.experiment.skeleton import Skeleton, bank_sha256, load_topic_bank, parse_facts_per_page
from ai_librarian.experiment.synthetic import DEFAULT_MULTI_HOP_RULE, StoredWriter, join_units
from ai_librarian.retrieval.cache import DiskCache
from ai_librarian.retrieval.config import RetrievalConfig

SEED = 20260915
PAGE_WORDS = 500                       # about 6.5 characters a word, heading included (the --out mode's fixed page length)
WORDS_PER_FACT = 120                   # the model-set run asks for this many words for each fact of a page
CHUNK_SIZE = RetrievalConfig().chunk_size
# Assumed characters per token, input and output, by language: the providers' tokenizers are not here.
CHARS_PER_TOKEN = {"pt": 3.5, "en": 4.0}
CHARS_PER_WORD = 6.5
FILLER = {"pt": "o resultado segue da definição e se aplica a cada caso considerado no texto".split(),
          "en": "the result follows from the definition and applies to every case considered in the text".split()}
BLOCK = {"table": "| caso | valor |\n|---|---|\n| a | 1 |\n| b | 2 |", "list": "- primeiro ponto\n- segundo ponto",
         "derivation": "$$\nx = y\n$$"}
ROLES = ("writer:sections", "writer:questions", "filter:answers", "filter:verdicts")
CANNED = {"question": 120, "answer": 200, "verdict": 6, "insufficient": 12}   # reply characters
# What the estimate assumes of rule 2: the share of pages the check fails the first time (they cost a rewrite and a
# second check). The open model broke the rule on 32 of 40 pages under the old prompt; the new prompt has no measure yet.
RULE2_FAIL_SHARE = 0.3


def chunks_per_page(page_chars: int, size: int = CHUNK_SIZE, overlap: int = 300) -> int:
    """How many fixed chunks a page of `page_chars` characters is cut into, the splitter's stride aside."""
    return 1 if page_chars <= size else 1 + -(-(page_chars - size) // (size - overlap))


# --- the estimate ---------------------------------------------------------------------------------

def _page_units(prompt: str) -> list[str]:
    """The units of the numbered page between <section> tags, as the check and the repair prompts print it."""
    page = prompt.split("<section>\n", 1)[1].split("\n</section>", 1)[0]
    return [u.strip() for u in re.split(r"(?m)^\[\d+\] ", page)[1:]]


class EstimatingChat(ChatModel):
    """A ChatModel that never reaches a provider: it records each request's characters by role and
    answers with a canned reply shaped like the real one (the section body at the target length, a
    question, an answer that exists only when the fragment holds the question's facts, ACCEPT; for rule 2 a label per
    sentence, and a one-line repair)."""

    def __init__(self, model: str, ledger: dict, *, page_words: int | None = None, rule2_share: float = RULE2_FAIL_SHARE,
                 shared: dict | None = None):
        super().__init__(model, cache=None)
        self.ledger, self.page_words = ledger, page_words
        self.questions: dict[str, list[str]] = {}
        # the checker and the writer's repair share which pages the check failed and which a repair already fixed
        self.shared = shared if shared is not None else {"failed": set(), "repaired": set()}
        self.rule2_share, self._owed = rule2_share, 0.0

    def _book(self, role: str, text_in: str, text_out: str) -> None:
        row = self.ledger[(self.model, role)]
        row["calls"] += 1
        row["chars_in"] += len(text_in)
        row["chars_out"] += len(text_out)

    def complete(self, messages: list[dict], *, max_tokens: int) -> str:
        text_in = "".join(m["content"] for m in messages)
        first, last = messages[0]["content"], messages[-1]["content"]
        if first.startswith("You label the sentences"):           # rule 2: a page gets one `new` sentence by share, once
            units = _page_units(first)
            head = first.split("<section>", 1)[0].split("Facts the section was written from:", 1)[1]
            facts = re.findall(r"^(\d+)\. (.+)$", head, re.M)
            page = tuple(units)
            first_check = page not in self.shared["failed"] and page not in self.shared["repaired"]
            self._owed += self.rule2_share if first_check else 0
            fail = first_check and self._owed >= 1
            if fail:
                self._owed -= 1
                self.shared["failed"].add(page)
            lines = []
            for n, u in enumerate(units, start=1):
                k = next((k for k, f in facts if u in f or f in u), None)
                label = f"fact:{k}" if k else "link"
                lines.append(f'{n} | new | "{u}"' if fail and n == len(units) else f"{n} | {label}")
            reply = "\n".join(lines)
            self._book("filter:rule2", text_in, reply)
            return reply
        if first.startswith("You repair one section"):           # one line per sentence to fix: remove it
            units = _page_units(first)
            wanted = [int(n) for n in re.findall(r'^(\d+)\. "', first.split("Sentences to repair", 1)[1], re.M)]
            self.shared["repaired"].add(tuple(u for n, u in enumerate(units, start=1) if n not in wanted))
            reply = "\n".join(f"{n} | REMOVE" for n in wanted)
            self._book("writer:rule2", text_in, reply)
            return reply
        if first.startswith("You are writing one section"):
            lang = "pt" if "Brazilian Portuguese" in first else "en"
            facts = re.findall(r"^\d+\. (.+)$", first.split("Structure:", 1)[0], re.M)
            structure = re.search(r"^Structure: (.+)$", first, re.M).group(1)
            kind = next((k for k, v in (("table", "one markdown table"), ("list", "one markdown list"),
                                        ("derivation", "a short derivation")) if structure.startswith(v)), None)
            body = "\n".join(facts) + ("\n\n" + BLOCK[kind] if kind else "")
            words = int(re.search(r"(?:About|At least) (\d+) words", first).group(1))
            filler, i = [], 0
            while len(body) + sum(len(w) + 1 for w in filler) < words * CHARS_PER_WORD:
                filler.append(FILLER[lang][i % len(FILLER[lang])])
                i += 1
                if i % 12 == 0:
                    filler[-1] += ".\n"
            body += "\n\n" + " ".join(filler).strip() + "."
            self._book("writer:sections", text_in, body)
            return body
        if "Write one question" in last:
            tag = f"Q{len(self.questions):06d}"
            self.questions[tag] = [f for f in self.facts_in(last)]
            reply = tag.ljust(CANNED["question"], "?")
            self._book("writer:questions", text_in, reply)
            return reply
        if last.startswith("Answer the question using only"):
            fragment = last.split("<text>\n", 1)[1].split("\n</text>", 1)[0]
            tag = re.search(r"Question: (Q\d{6})", last).group(1)
            known = all(f in fragment for f in self.questions[tag])
            reply = "r" * CANNED["answer"] if known else "INSUFFICIENT"
            self._book("filter:answers", text_in, reply)
            return reply
        self._book("filter:verdicts", text_in, "ACCEPT")
        return "ACCEPT"

    facts_pool: set = set()

    def facts_in(self, prompt: str) -> list[str]:
        return [f for f in self.facts_pool if f in prompt]


def _fpp(facts_per_page) -> dict:
    """generate_skeleton's keyword for the facts-per-page draw, only when one was asked for (its default is the old draw)."""
    return {"facts_per_page": tuple(facts_per_page)} if facts_per_page else {}


def _doc_plan(language: str, n: int, seed: int, pages: int, bank) -> list[tuple[str, str, int]]:
    """(doc id, density, skeleton seed) for the first n documents, as `cmd_corpus` numbers them."""
    return [(f"synth_{language}_mixed_{seed}_{i:03d}", "dense" if i % 2 == 0 else "shallow", seed * 1000 + i)
            for i in range(n)]


def estimate(*, languages, n: int, seed: int, pages: int, bank, page_words: int | None = None, writer_model: str,
             filter_model: str, chars_per_token=CHARS_PER_TOKEN, reasoning_overhead: int = 0,
             multi_hop: str = DEFAULT_MULTI_HOP_RULE, rule2: bool = False, rule2_share: float = RULE2_FAIL_SHARE,
             words_per_fact: int | None = None, facts_per_page: tuple[int, ...] | None = None) -> dict:
    """Calls and tokens of a run with nothing sent: the real prompts of `LLMWriter` and `consistency_filter`
    over the skeletons the run will use. Returns per language, per document and in total, by role. With `words_per_fact`
    a page is asked for that many words for each of its facts (the model-set run), otherwise for `page_words`. With `rule2`
    the filter's model also checks every page, and `rule2_share` of the pages have one `new` sentence at the first check:
    the writer's model repairs it and the filter's checks again (the model-set run does this; the old `--out` mode does not)."""
    ledger_all = defaultdict(lambda: defaultdict(int))
    per_doc = []
    for language in languages:
        for doc_id, density, sk_seed in _doc_plan(language, n, seed, pages, bank):
            ledger = defaultdict(lambda: defaultdict(int))
            sk = generate_skeleton(doc_id=doc_id, seed=sk_seed, language=language, density=density, pages=pages,
                                   bank=bank, **_fpp(facts_per_page))
            shared = {"failed": set(), "repaired": set()}
            writer_chat = EstimatingChat(writer_model, ledger, page_words=page_words, shared=shared)
            filter_chat = EstimatingChat(filter_model, ledger, page_words=page_words, rule2_share=rule2_share, shared=shared)
            writer_chat.facts_pool = filter_chat.facts_pool = {f.text for s in sk.sections for f in s.facts}
            doc = render_document(sk, LLMWriter(writer_chat, words=None if words_per_fact else page_words,
                                                words_per_fact=words_per_fact, checker=filter_chat if rule2 else None))
            filter_chat.questions = writer_chat.questions       # one question table: the asker is the writer model
            consistency_filter(doc, asker=writer_chat, answerer=filter_chat, multi_hop=multi_hop)
            row = {"doc": doc_id, "language": language, "page_chars": [len(f"## {p.title}\n\n{p.text}") for p in doc.pages]}
            for key, v in ledger.items():
                cpt = chars_per_token[language]
                model, role = key
                t_in = v["chars_in"] / cpt
                t_out = v["chars_out"] / cpt + reasoning_overhead * v["calls"]
                row[f"{role}@{model}"] = {"calls": v["calls"], "in": round(t_in), "out": round(t_out)}
                tot = ledger_all[(model, role)]
                tot["calls"] += v["calls"]; tot["in"] += t_in; tot["out"] += t_out
            per_doc.append(row)
    total = {f"{role}@{model}": {k: round(v) for k, v in row.items()} for (model, role), row in ledger_all.items()}
    return {"docs": per_doc, "total": total, "n": n, "languages": list(languages), "page_words": page_words,
            "words_per_fact": words_per_fact, "rule2_share": rule2_share if rule2 else None}


def group_totals(est: dict) -> dict:
    """{"writer": {model: calls/in/out}, "filter": ...}: the writer's sections and questions together (both
    are the writer model), the filter's answers and verdicts together."""
    groups: dict[str, dict] = defaultdict(lambda: defaultdict(lambda: defaultdict(int)))
    for key, row in est["total"].items():
        role, model = key.split("@", 1)
        for k in ("calls", "in", "out"):
            groups[role.split(":")[0]][model][k] += row[k]
    return {g: {m: dict(v) for m, v in models.items()} for g, models in groups.items()}


def load_prices(path: str) -> dict[str, dict]:
    prices = json.loads(Path(path).read_text(encoding="utf-8"))
    for model, p in prices.items():
        if not all(isinstance(p.get(k), (int, float)) and p[k] >= 0 for k in ("input_usd_per_mtok", "output_usd_per_mtok")):
            raise ValueError(f"price table: {model} needs input_usd_per_mtok and output_usd_per_mtok")
    return prices


def usd(tokens_in: float, tokens_out: float, price: dict) -> float:
    return (tokens_in * price["input_usd_per_mtok"] + tokens_out * price["output_usd_per_mtok"]) / 1e6


def estimate_usd(est: dict, prices: dict) -> float:
    total = 0.0
    for key, row in est["total"].items():
        model = key.split("@", 1)[1]
        if model not in prices:
            raise KeyError(f"the price table has no entry for {model}")
        total += usd(row["in"], row["out"], prices[model])
    return total


def calibration_note(manifest_path: str | None) -> str:
    """Whether a test manifest's token usage can calibrate the ratios. `usage` counts only the calls the final
    run sent live, so with cached calls it covers part of the corpus and cannot be matched to characters."""
    if not manifest_path:
        return "no --calibrate manifest: token ratios are assumed, not measured"
    usage = json.loads(Path(manifest_path).read_text(encoding="utf-8")).get("llm", {}).get("usage", {})
    notes = [f"{role}: {u.get('calls', 0)} live + {u.get('cached', 0)} cached calls, {u.get('prompt_tokens', 0)} in / "
             f"{u.get('completion_tokens', 0)} out"
             + (" (partial: cached calls carry no usage, so it cannot calibrate)" if u.get("cached") else "")
             for role, u in usage.items()]
    return "test manifest usage: " + "; ".join(notes)


def print_estimate(est: dict, prices: dict | None, header: str) -> None:
    print(header)
    print(f"  documents: {est['n']} per language x {len(est['languages'])} ({', '.join(est['languages'])}); "
          + (f"{est['words_per_fact']} words per fact" if est.get("words_per_fact") else f"{est['page_words']} words a page"))
    if est.get("rule2_share") is not None:
        print(f"  rule 2: the filter's model labels every page's sentences; {est['rule2_share']:.0%} of the pages are assumed to "
              "have a new sentence at the first check (one repair by the writer's model and a second check each; a page written "
              "again, or an excluded document, is not modelled)")
    chars = [c for d in est["docs"] for c in d["page_chars"]]
    print(f"  target page, in the canned body the filter reads: {min(chars)}-{max(chars)} chars "
          f"(chunk {CHUNK_SIZE}; {chunks_per_page(min(chars))}-{chunks_per_page(max(chars))} chunks a page)")
    print("  per document (mean):")
    for g, models in group_totals(est).items():
        for m, v in models.items():
            docs = est["n"] * len(est["languages"])
            print(f"    {g:7s} {m}: {v['calls'] / docs:6.1f} calls  {v['in'] / docs:8.0f} in  {v['out'] / docs:7.0f} out tokens")
    print("  total:")
    grand = defaultdict(float)
    for g, models in group_totals(est).items():
        for m, v in models.items():
            line = f"    {g:7s} {m}: {v['calls']:6d} calls  {v['in']:9d} in  {v['out']:8d} out tokens"
            if prices and m in prices:
                cost = usd(v["in"], v["out"], prices[m])
                grand["usd"] += cost
                line += f"  ~${cost:.2f}"
            print(line)
            grand["calls"] += v["calls"]; grand["in"] += v["in"]; grand["out"] += v["out"]
    print(f"    all     : {int(grand['calls']):6d} calls  {int(grand['in']):9d} in  {int(grand['out']):8d} out tokens"
          + (f"  ~${grand['usd']:.2f}" if prices else ""))


# --- the run --------------------------------------------------------------------------------------

class BudgetExceeded(RuntimeError):
    pass


def guarded_cache(max_usd: float, price: dict, spent: dict):
    """A DiskCache that adds up what each live chat call billed (the tokens the provider reported, at the dearer
    of the two models' prices) and stops the run when the sum passes the ceiling. The call that crossed it is
    already stored, so a rerun with a larger ceiling does not pay for it again."""
    class Guarded(DiskCache):
        def put_json(self, space, key, value):
            super().put_json(space, key, value)
            if space == "chat":
                spent["usd"] += usd(value.get("prompt_tokens") or 0, value.get("completion_tokens") or 0, price)
                if spent["usd"] > max_usd:
                    raise BudgetExceeded(f"billed tokens priced at ${spent['usd']:.2f}, over --max-usd {max_usd}")
    return Guarded


def page_stats(corpus: Path) -> dict:
    sizes = []
    for md in sorted((corpus / "docs").glob("*.md")):
        sizes += [len(p) for p in re.split(r"(?m)^(?=## )", md.read_text(encoding="utf-8")) if p.strip()]
    sizes.sort()
    if not sizes:                                    # every document left out by rule 2
        return {"pages": 0, "min": None, "median": None, "max": None, "chunk_size": CHUNK_SIZE, "pages_not_above_chunk": 0}
    return {"pages": len(sizes), "min": sizes[0], "median": sizes[len(sizes) // 2], "max": sizes[-1],
            "chunk_size": CHUNK_SIZE, "pages_not_above_chunk": sum(s <= CHUNK_SIZE for s in sizes)}


PROVIDER_PREFIX = "openai-compat:"


def parse_model_spec(spec: str | None) -> tuple[str | None, str | None]:
    """(model, base_url) from `openai-compat:<model>@<base_url>`, e.g. `openai-compat:google/gemma-4-31b-it@http://lab7:8000/v1`
    (the OpenAI-compatible server the arm D context model already accepts: vLLM, Ollama). A plain name is (name, None):
    the model of the endpoint given by --llm-base-url, OpenAI's by default."""
    if spec is None or not spec.startswith(PROVIDER_PREFIX):
        return spec, None
    model, sep, base_url = spec[len(PROVIDER_PREFIX):].partition("@")
    if not (model and sep and base_url.startswith(("http://", "https://"))):
        raise ValueError(f"expected {PROVIDER_PREFIX}<model>@<base_url> (a http(s) URL), got {spec!r}")
    return model, base_url.rstrip("/")


def revising_chat(revisions: dict, created: list):
    """A stand-in for `cli.ChatModel` that gives each model the revision of the checkpoint it is served from and keeps
    the instances, so the run can read their live-call log (seconds and tokens) once `cmd_corpus` is done."""
    def make(model, **kw):
        chat = ChatModel(model, revision=revisions.get(model), **kw)
        created.append(chat)
        return chat
    return make


def local_report(created: list, wall_seconds: float, revisions: dict, roles: list | None = None,
                 hosts: dict | None = None) -> dict:
    """What a local run costs instead of dollars: wall-clock time, input and output tokens of every live call, and the
    mean throughput (output tokens over the seconds the live calls took; over the wall-clock time too). With one chat
    for both roles the filter's calls are counted under "writer"."""
    roles = roles or ["writer", "filter"][:len(created)]
    hosts = hosts or {}                      # role -> lab host name (the `gpu` field); the URL stays in the local cache key
    calls, totals = [], {}
    for role, chat in zip(roles, created):
        calls += [{"role": role, **c} for c in chat.call_log]
        secs = sum(c["seconds"] for c in chat.call_log)
        out = sum(c["completion_tokens"] for c in chat.call_log)
        totals[role] = {"model": chat.model, "revision": revisions.get(chat.model), "host": hosts.get(role),
                        "live_calls": len(chat.call_log), "cached_calls": chat.usage["cached"], "seconds": round(secs, 3),
                        "prompt_tokens": sum(c["prompt_tokens"] for c in chat.call_log), "completion_tokens": out,
                        "tokens_per_s": round(out / secs, 2) if secs else None}
    secs = sum(c["seconds"] for c in calls)
    out = sum(c["completion_tokens"] for c in calls)
    return {"wall_seconds": round(wall_seconds, 3), "by_role": totals, "live_calls": len(calls),
            "prompt_tokens": sum(c["prompt_tokens"] for c in calls), "completion_tokens": out,
            "mean_tokens_per_s": round(out / secs, 2) if secs else None,
            "wall_tokens_per_s": round(out / wall_seconds, 2) if wall_seconds and out else None, "calls": calls}


def corpus_args(a, language: str, out: Path, n: int, *, writer_model, filter_model, llm_base_url, filter_base_url,
                llm_seed) -> argparse.Namespace:
    return argparse.Namespace(
        out=str(out), n=n, seed=a.seed, language=language, density="mixed", pages=a.pages, bank=a.bank,
        facts_per_page=a.facts_per_page,
        multi_hop_rule=DEFAULT_MULTI_HOP_RULE, writer="llm", writer_model=writer_model, llm_base_url=llm_base_url,
        llm_key_env=a.llm_key_env, llm_token_field=a.llm_token_field, llm_seed=llm_seed, llm_effort=a.llm_effort,
        filter_model=filter_model, filter_effort=a.filter_effort, filter_base_url=filter_base_url,
        filter_key_env=a.filter_key_env, cache=a.cache, no_cache=False, page_words=a.page_words)


# --- model sets: one .toml per set of models, one role each -----------------------------------------

CONFIG_DIR = Path(__file__).resolve().parents[1] / "configs" / "llm_models"
ROLES = ("writer", "filter", "generator", "judge", "context")
USED = {"write": ("writer", "filter"), "filter": ("writer", "filter")}   # the write stage's rule 2 check is the filter's model; the filter stage also asks the questions, the writer's
PROVIDERS = ("vllm", "ollama", "openai-compat", "agy", "codex")
CLI_PROVIDERS = ("agy", "codex")      # a local CLI on the user's own subscription: no server, no key, no price
LOCAL_PROVIDERS = ("vllm", "ollama")
PENDING = "TODO"
HASHED = ("provider", "model", "revision", "quantization", "temperature", "seed", "effort", "max_model_len",
          "token_field")           # what changes the text a model writes; its host, key and GPU do not
DEFAULTS = {"temperature": 0, "seed": None, "effort": None, "quantization": None, "revision": None, "max_model_len": None,
            "token_field": "max_completion_tokens", "key_env": None, "hf_id": None, "gpu": None,
            "gpu_memory_utilization": None, "tensor_parallel_size": None, "extra_args": ()}


class ModelSetError(ValueError):
    pass


def _sha(obj) -> str:
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True).encode("utf-8")).hexdigest()


def role_is_local(role: dict) -> bool:
    """Decided by where the server is, never by the provider's name: a `vllm` role pointed at api.openai.com is a paid one.
    The exception is a CLI provider (`agy`, `codex`), on the user's own subscription: no key, no price, no ceiling here."""
    return role["provider"] in CLI_PROVIDERS or is_local_url(role["base_url"])


def check_role_url(where: str, role: dict) -> None:
    if role["provider"] in LOCAL_PROVIDERS and not is_local_url(role["base_url"]):
        raise ModelSetError(f"{where}: provider {role['provider']!r} is a local server but base_url "
                            f"{role['base_url']!r} is not on this machine or network")


def _family_key(text: str) -> str:
    """Lower case, without digits, dots and separators: `Qwen3.8` -> `qwen`."""
    return re.sub(r"[\d.\-_ ]+", "", text.lower())


FAMILY_NAMES = {"qwen": ("qwen",), "mistral": ("mistral", "ministral", "mixtral"), "gemma": ("gemma",),
                "gemini": ("gemini",), "llama": ("llama",), "deepseek": ("deepseek",), "phi": ("phi",),
                "olmo": ("olmo",), "openai": ("openai", "gpt"), "claude": ("claude",)}                    # the closed set: a family outside it is refused, not guessed
FAMILY_OF = {alias: fam for fam, names in FAMILY_NAMES.items() for alias in names}


def canonical_family(where: str, family: str) -> str:
    fam = FAMILY_OF.get(_family_key(family))
    if not fam:
        raise ModelSetError(f"{where}: family {family!r} is not one of {sorted(FAMILY_NAMES)} (aliases "
                            "ministral, mixtral -> mistral)")
    return fam


def families_of(*names) -> set[str]:
    """The families whose name (or alias) is a word of the given model or checkpoint names: `cyankiwi/Qwen3.8-27B-AWQ` -> {qwen}."""
    found = set()
    for name in names:
        for token in re.split(r"[^a-z]+", str(name or "").lower()):
            found |= {FAMILY_OF[a] for a in FAMILY_OF if token.startswith(a)}     # `qwencoder` is qwen
    return found


def check_family(where: str, role: dict) -> None:
    role["family"] = canonical_family(where, role["family"])
    named = [role.get("hf_id"), role.get("model")]
    if any(x == PENDING for x in named):
        return
    if role["family"] in families_of(*named):
        role["family_declared"] = False           # (the name carries the family too)
    elif role["provider"] in CLI_PROVIDERS:       # a CLI model id (`luna`) may not carry its family: the .toml declares it
        role["family_declared"] = True            # and the manifest says so: declared, not inferred
    else:
        raise ModelSetError(f"{where}: family {role['family']!r} appears neither in hf_id {role.get('hf_id')!r} nor in "
                            f"model {role.get('model')!r}: a wrong family would defeat decision 0010")


def role_families(role: dict) -> set[str]:
    return {role["family"]} | (set() if PENDING in (role.get("hf_id"), role.get("model"))
                               else families_of(role.get("hf_id"), role.get("model")))


def check_userinfo(where: str, url: str) -> None:
    if "@" in urllib.parse.urlparse(url).netloc:
        raise ModelSetError(f"{where}: base_url must not carry user:password@ (got {url!r})")


def check_revision(where: str, role: dict) -> None:
    if role["provider"] not in CLI_PROVIDERS and role_is_local(role) and not role["revision"]:
        raise ModelSetError(f"{where}: a local server needs `revision` (the hash of the checkpoint it serves): it is "
                            "part of the cache key and of the corpus")


def _role(set_name: str, name: str, raw: dict) -> dict:
    where = f"{set_name}.{name}"
    unknown = set(raw) - set(DEFAULTS) - {"provider", "model", "base_url", "family"}
    if unknown:
        raise ModelSetError(f"{where}: unknown field(s) {sorted(unknown)}")
    role = {**DEFAULTS, **raw, "role": name}
    if role.get("provider") in CLI_PROVIDERS:  # the CLI has no server: a name of its own keeps two roles apart
        role["base_url"] = f"{role['provider']}://{role.get('model')}"
    for key in ("provider", "base_url", "family"):
        if not isinstance(role.get(key), str) or not role[key].strip():
            raise ModelSetError(f"{where}: `{key}` is required")
    if role["provider"] not in PROVIDERS:
        raise ModelSetError(f"{where}: provider {role['provider']!r} is not one of {PROVIDERS}")
    if role["provider"] not in CLI_PROVIDERS and not str(role["base_url"]).startswith(("http://", "https://")):
        raise ModelSetError(f"{where}: base_url must be a http(s) URL, got {role['base_url']!r}")
    check_userinfo(where, role["base_url"])
    role["base_url"] = role["base_url"].rstrip("/")
    role["model"] = role.get("model") or role["hf_id"]
    if not role["model"]:
        raise ModelSetError(f"{where}: `model` (the name the server answers to) or `hf_id` is required")
    if role["temperature"] != 0:
        raise ModelSetError(f"{where}: temperature must be 0 (every call of the pipeline is greedy)")
    role["family"] = role["family"].strip().lower()
    check_role_url(where, role)
    check_family(where, role)
    check_revision(where, role)
    role["extra_args"] = tuple(role["extra_args"])
    return role


def load_model_set(ref: str) -> dict:
    """A model set from `configs/llm_models/<ref>.toml` (or a path to a .toml): {name, path, description, roles}. Every
    role present is validated; the writer and the filter are required, and must be of different families (decision
    0010, a model does not grade what its own family wrote), as must be the generator and the judge."""
    path = Path(ref) if ref.endswith(".toml") or Path(ref).is_file() else CONFIG_DIR / f"{ref}.toml"
    if not path.is_file():
        raise ModelSetError(f"no model set {ref!r}: {path} does not exist")
    raw = tomllib.loads(path.read_text(encoding="utf-8"))
    name = raw.get("name") or path.stem
    unknown = set(raw) - set(ROLES) - {"name", "description"}
    if unknown:
        raise ModelSetError(f"{name}: unknown table(s) {sorted(unknown)}; the roles are {ROLES}")
    roles = {r: _role(name, r, raw[r]) for r in ROLES if r in raw}
    for need in ("writer", "filter"):
        if need not in roles:
            raise ModelSetError(f"{name}: the [{need}] role is required")
    for a, b in (("writer", "filter"), ("generator", "judge")):
        if a in roles and b in roles and role_families(roles[a]) & role_families(roles[b]):
            shared = sorted(role_families(roles[a]) & role_families(roles[b]))
            raise ModelSetError(f"{name}: {a} and {b} are both of family {shared[0]!r}; they must differ "
                                "(decision 0010)")
    ms = {"name": name, "path": str(path), "description": raw.get("description", ""), "roles": roles}
    check_shared_servers(ms)
    return ms


def check_shared_servers(ms: dict) -> None:
    """Two roles on one base_url are one server: they must name the same checkpoint (id and revision)."""
    seen: dict[str, tuple] = {}
    for r, role in ms["roles"].items():
        if pending_fields(role):
            continue
        what = (role["hf_id"] or role["model"], role["revision"], role["model"])
        url = role["base_url"].lower()
        if url in seen and seen[url][1] != what:
            raise ModelSetError(f"{ms['name']}: {seen[url][0]} and {r} share the server {role['base_url']} but name "
                                f"different checkpoints ({seen[url][1][:2]} vs {what[:2]}): one server serves one model")
        seen.setdefault(url, (r, what))


def override_base_urls(ms: dict, writer: str | None, filt: str | None) -> None:
    """`--writer-base-url` / `--filter-base-url`: point a role at another address (an IP, when the lab name does not resolve).
    The address goes into the cache key path as ever and into no manifest."""
    for r, url in (("writer", writer), ("filter", filt)):
        if not url:
            continue
        if not url.startswith(("http://", "https://")):
            raise ModelSetError(f"--{r}-base-url must be a http(s) URL, got {url!r}")
        ms["roles"][r]["base_url"] = url.rstrip("/")
        check_userinfo(f"{ms['name']}.{r}", url)
        check_role_url(f"{ms['name']}.{r}", ms["roles"][r])
        check_revision(f"{ms['name']}.{r}", ms["roles"][r])      # a role made local by the override needs its revision
    check_shared_servers(ms)


def pending_fields(role: dict) -> list[str]:
    return [k for k, v in role.items() if v == PENDING and not (k == "model" and role.get("hf_id") == PENDING)]


def ensure_ready(ms: dict, roles: tuple[str, ...]) -> None:
    bad = {r: pending_fields(ms["roles"][r]) for r in roles}
    bad = {r: f for r, f in bad.items() if f}
    if bad:
        raise ModelSetError(f"{ms['name']}: still {PENDING} in " + "; ".join(f"{r}: {', '.join(f)}" for r, f in bad.items())
                            + f" ({ms['path']})")


def role_hash(role: dict) -> str:
    """A paid role's endpoint is part of what it is (another base_url is another provider); a local one's is not."""
    return _sha({**{k: role.get(k) for k in HASHED}, **({} if role_is_local(role) else {"base_url": role["base_url"]})})


def public_role(role: dict, keys: tuple) -> dict:
    """What a manifest says of a role: no address (the repo and the corpus may be published), the lab host's name instead."""
    out = {**{k: role[k] for k in keys}, "host": role["gpu"]}
    if role["provider"] in CLI_PROVIDERS:    # no key, no price; the CLI controls neither the temperature nor the seed
        out.update(provider=role["provider"], cli_version=make_chat(role, None).version(), temperature_controllable=False,
                   seed_controllable=False, date=datetime.datetime.now(datetime.timezone.utc).date().isoformat())
        out["family_declared"] = True            # a CLI role's family is the .toml's declaration ...
        out["family_in_model_name"] = not role.get("family_declared")   # ... and says whether the model id also carries it
        out.pop("seed", None)
    return out


def make_chat(role: dict, cache) -> ChatModel:
    if role["provider"] == "agy":
        return AgyChat(role["model"], cache=cache)
    if role["provider"] == "codex":
        return CodexChat(role["model"], cache=cache)
    return ChatModel(role["model"], base_url=role["base_url"], api_key_env=role.get("key_env"), token_field=role["token_field"],
                     seed=role["seed"], effort=role["effort"], cache=cache, revision=role["revision"])


def _read(path: Path):
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else None


def _sibling(name: str):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


# --- the stages ------------------------------------------------------------------------------------

def _put(path: Path, text: str) -> None:
    """Write `text` unless the file already holds it, through a rename: parts of one run start together and all call
    `shared_skeletons`, and none may read another's half-written file."""
    if path.is_file() and path.read_text(encoding="utf-8") == text:
        return
    tmp = path.with_name(f"{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def shared_skeletons(shared: Path, languages, n: int, seed: int, pages: int, bank, facts_per_page=None) -> dict[str, list[tuple[str, Skeleton]]]:
    """The skeletons of the first n documents per language, under `shared`: nothing in them depends on a model, so
    every model set reads the same files. A skeleton already there must be the one the bank and the code produce now."""
    meta = {"seed": seed, "pages": pages, "bank_sha256": bank_sha256(bank),
            **({"facts_per_page": list(facts_per_page)} if facts_per_page else {})}
    shared.mkdir(parents=True, exist_ok=True)
    old = _read(shared / "shared.json")
    if old and old != meta:
        raise ModelSetError(f"{shared}: built with {old}, this run has {meta}: another bank or page count is another "
                            "corpus, give it another --runs-dir")
    _put(shared / "shared.json", json.dumps(meta, indent=1))
    _put(shared / "bank.json", json.dumps(bank, ensure_ascii=False, indent=1, sort_keys=True))
    out = {}
    for language in languages:
        out[language] = []
        (shared / "skeletons" / language).mkdir(parents=True, exist_ok=True)
        for doc_id, density, sk_seed in _doc_plan(language, n, seed, pages, bank):
            sk = generate_skeleton(doc_id=doc_id, seed=sk_seed, language=language, density=density, pages=pages, bank=bank,
                                   **_fpp(facts_per_page))
            path = shared / "skeletons" / language / f"{doc_id}.json"
            if path.exists() and path.read_text(encoding="utf-8") != sk.to_json():
                raise ModelSetError(f"{path} differs from the skeleton generated now (the bank or the generator changed)")
            _put(path, sk.to_json())
            out[language].append((doc_id, sk))
    return out


class RunCtx(SimpleNamespace):
    """What every stage reads: the set, the run directories, the corpus parameters, the shared cache."""

    @property
    def W(self):
        return self.ms["roles"]["writer"]

    @property
    def F(self):
        return self.ms["roles"]["filter"]

    def sk_sha(self, language):
        return _sha([sk.to_json() for _, sk in self.sks[language]])

    def write_config(self):
        p = prompts_sha256()
        return _sha({"writer": role_hash(self.W), "prompts": p["write"], "words_per_fact": self.words_per_fact,
                     "rule2": p["rule2"], "repair": p["repair"], "rule2_checker": role_hash(self.F)})

    def filter_config(self):
        p = prompts_sha256()
        return _sha({"asker": role_hash(self.W), "filter": role_hash(self.F), "question": p["question"],
                     "filter_prompts": p["filter"], "multi_hop": self.multi_hop})


def part_info(rc, language, per_doc: dict | None = None) -> dict:
    """`{"part": ...}` for the manifest of a part (`--docs i/n`): which documents it holds and, for the filter, how many
    questions and report items each made, so `--merge-parts` can put them back in document order; {} for a whole run."""
    if not rc.part:
        return {}
    i, n = rc.part
    return {"part": {"i": i, "of": n, "docs": [d for d, _ in rc.sks[language]],
                     **({"per_doc": per_doc} if per_doc is not None else {})}}


def write_is_fresh(rc, language) -> bool:
    m = _read(rc.run / "write" / language / "manifest.json")
    return bool(m) and not rc.force and m["config_hash"] == rc.write_config() and m["inputs_sha256"] == rc.sk_sha(language) \
        and m["n"] == rc.n


def excluded_docs(write_dir: Path) -> list[str]:
    """The ids of the documents a write stage left out of the corpus (rule 2 failed twice); none for a write made
    without the check."""
    return sorted({e["doc"] for e in ((_read(write_dir / "manifest.json") or {}).get("rule2") or {}).get("excluded", [])})


def load_docs(rc, language, write_dir: Path, writer_name: str) -> list:
    units = {}
    for doc_id, _ in rc.sks[language]:
        units.update(json.loads((write_dir / "units" / f"{doc_id}.json").read_text(encoding="utf-8")))
    left_out = set(excluded_docs(write_dir))
    return [render_document(sk, StoredWriter(units, writer_name)) for doc_id, sk in rc.sks[language] if doc_id not in left_out]


def rule2_excluded(writer, doc, units: dict) -> list[dict]:
    """The pages of `doc` that did not recover (a `new` sentence still there after two repairs, or a fact not stated after
    the page was written again): why, and the text the check last read."""
    out = []
    for section in doc.skeleton.sections:
        r2 = (writer.sections.get(section.id) or {}).get("rule2")
        if r2 and r2["excluded"]:
            out.append({"doc": doc.skeleton.doc_id, "section": section.id, "title": section.title,
                        "reason": f"rule 2: {r2.get('reason') or 'the page did not recover'}",
                        "propositions": r2["final_propositions"], "first_propositions": r2["propositions"],
                        "missing_facts": r2.get("final_missing") or [], "history": r2["history"],
                        "page": join_units(units[section.id])})
    return out


def write_stage(rc, language):
    """Skeleton to text, one document at a time (a generator, so the filter can start on the first while the writer
    model is still on the second), each page labelled against rule 2 by the filter's model, a `new` sentence repaired
    (twice at most) and a page missing a fact written again once. A document with a page that does not recover is written to `docs/` and `units/` for the record, named in the
    manifest and not yielded: it is not in the corpus. With `--sequential` the whole language is written in phases
    (every draft, every check, every repair, every re-check, one model at a time) so one GPU serves one model at a time. The manifest
    is written when the last document is, naming the role's config hash."""
    wdir = rc.run / "write" / language
    if wdir.exists():
        shutil.rmtree(wdir)
    (wdir / "docs").mkdir(parents=True)
    (wdir / "units").mkdir()
    chat, checker = make_chat(rc.W, rc.cache), make_chat(rc.F, rc.cache)
    writer = LLMWriter(chat, words_per_fact=rc.words_per_fact, checker=checker)
    stored = None
    started = time.perf_counter()
    if rc.sequential:
        stored = StoredWriter(writer.write_batch([(s, language) for _, sk in rc.sks[language] for s in sk.sections]),
                              writer.name)
    excluded = []
    for doc_id, sk in rc.sks[language]:
        doc = render_document(sk, stored or writer)
        units = {p.section_id: list(p.sentences) for p in doc.pages}
        (wdir / "docs" / doc.file).write_text(doc.markdown(), encoding="utf-8")
        (wdir / "units" / f"{doc_id}.json").write_text(json.dumps(units, ensure_ascii=False, indent=0), encoding="utf-8")
        out = rule2_excluded(writer, doc, units)
        excluded += out
        if not out:
            yield doc
    wall = time.perf_counter() - started
    (wdir / "sections.json").write_text(json.dumps(writer.sections, ensure_ascii=False, indent=1), encoding="utf-8")
    revs = {chat.model: rc.W["revision"], checker.model: rc.F["revision"]}
    (wdir / "manifest.json").write_text(json.dumps({
        "stage": "write", "set": rc.ms["name"], "language": language, "n": rc.n, "writer": writer.name,
        **part_info(rc, language),
        "role": public_role(rc.W, ("model", "revision", "quantization", "family", "seed", "effort")),
        "role_sha256": role_hash(rc.W), "config_hash": rc.write_config(), "inputs_sha256": rc.sk_sha(language),
        "output_sha256": units_sha(rc, language, wdir),
        "words_per_fact": rc.words_per_fact, "pages": rc.pages, "prompts_sha256": prompts_sha256()["write"],
        **({"facts_per_page": list(rc.facts_per_page)} if rc.facts_per_page else {}),
        "rule2": {"checker": public_role(rc.F, ("model", "revision", "quantization", "family", "seed", "effort")),
                  "checker_sha256": role_hash(rc.F), "prompts_sha256": prompts_sha256()["rule2"],
                  "repair_prompts_sha256": prompts_sha256()["repair"],
                  "summary": rule2_summary(writer.sections), "excluded": excluded},
        "date": datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
        "report": local_report([chat, checker], wall, revs, ["writer", "rule2"], {"writer": rc.W["gpu"], "rule2": rc.F["gpu"]})},
        ensure_ascii=False, indent=1), encoding="utf-8")


def _question_prompt(doc, q, facts):
    pairs = [facts[i] for i in q.fact_id.split("+")]
    language = LANGUAGE[doc.skeleton.language]
    if len(pairs) == 1:
        (s, f), = pairs
        return QUESTION_PROMPT.format(language=language, title=s.title, fact=f.text)
    (sa, fa), (sb, fb) = pairs
    return MULTI_HOP_PROMPT.format(language=language, title_a=sa.title, fact_a=fa.text, title_b=sb.title, fact_b=fb.text)


def ask_all_questions(doc, asker: ChatModel, multi_hop: str) -> None:
    """Put every question of `doc` in the cache, calling only the asker (the writer's model). With one GPU the
    writer's model is loaded for the whole of `write` and these calls, and the filter's for the judging after them:
    `consistency_filter` then finds each question cached and calls only the answerer."""
    facts = {f.id: (s, f) for s in doc.skeleton.sections for f in s.facts}
    for q in derive_questions(doc, multi_hop):
        asker.complete([{"role": "user", "content": _question_prompt(doc, q, facts)}], max_tokens=QUESTION_TOKENS)


class FilterJob:
    def __init__(self, rc):
        self.asker, self.answerer = make_chat(rc.W, rc.cache), make_chat(rc.F, rc.cache)
        self.started = time.perf_counter()


def filter_source(rc, language):
    """(write dir, its manifest) the filter of this run reads: `--reuse-write`'s, or this run's own."""
    base = rc.reuse if rc.reuse else rc.run / "write"
    return base / language, _read(base / language / "manifest.json")


def units_sha(rc, language, wdir: Path) -> str:
    """Hash of the units a write directory holds NOW, recomputed: a manifest's own `output_sha256` is never trusted."""
    return _sha([_read(wdir / "units" / f"{d}.json") for d, _ in rc.sks[language]])


def filter_inputs_sha(rc, language, wdir: Path) -> str:
    return _sha({"write_output": units_sha(rc, language, wdir), "skeletons": rc.sk_sha(language), "n": rc.n,
                 **({"excluded": excluded_docs(wdir)} if excluded_docs(wdir) else {})})


def check_reuse(rc, language, wdir: Path, wm: dict) -> None:
    """A reused write must be of this run's skeletons, size and page length, and its units must be the ones it says."""
    for key, want in (("inputs_sha256", rc.sk_sha(language)), ("n", rc.n), ("pages", rc.pages),
                      ("words_per_fact", rc.words_per_fact)):
        if wm.get(key) != want:
            raise ModelSetError(f"--reuse-write {wdir}: {key} is {wm.get(key)!r}, this run needs {want!r}: it is "
                                "another corpus")
    if units_sha(rc, language, wdir) != wm.get("output_sha256"):
        raise ModelSetError(f"--reuse-write {wdir}: units/ no longer hash to the manifest's output_sha256 (edited or "
                            "incomplete)")


def filter_is_fresh(rc, language) -> bool:
    wdir, wm = filter_source(rc, language)
    m = _read(rc.run / "filter" / language / "manifest.json")
    return bool(m and wm) and not rc.force and m["config_hash"] == rc.filter_config() \
        and m["inputs_sha256"] == filter_inputs_sha(rc, language, wdir)


def check_families(rc, wm) -> None:
    written = {wm["role"]["family"]} | families_of(wm["role"]["model"])
    if written & role_families(rc.F):
        raise ModelSetError(f"the pages were written by a {wm['role']['family']!r} model ({wm['role']['model']}) and the "
                            f"filter {rc.F['model']} is of the same family: decision 0010 asks for different ones")


def filter_stage(rc, language, docs, job: FilterJob):
    """Questions and verdicts over `docs` (any iterable, a list or the writer's stream), into filter/<language>/, a
    complete corpus directory (docs, skeletons, questions, oracle labels, filter report, manifest)."""
    fdir = rc.run / "filter" / language
    if fdir.exists():
        shutil.rmtree(fdir)
    for sub in ("docs", "skeletons", "units"):
        (fdir / sub).mkdir(parents=True)
    questions, labels, checked, entries = [], {}, [], []
    per_doc = {}
    for doc in docs:
        (fdir / "docs" / doc.file).write_text(doc.markdown(), encoding="utf-8")
        (fdir / "skeletons" / f"{doc.skeleton.doc_id}.json").write_text(doc.skeleton.to_json(), encoding="utf-8")
        (fdir / "units" / f"{doc.skeleton.doc_id}.json").write_text(
            json.dumps({p.section_id: list(p.sentences) for p in doc.pages}, ensure_ascii=False, indent=0), encoding="utf-8")
        labels[doc.file] = boundary_labels(doc)
        kept, rows = consistency_filter(doc, asker=job.asker, answerer=job.answerer, multi_hop=rc.multi_hop)
        checked += rows
        per_doc[doc.file] = {"questions": len(kept), "items": len(rows)}
        for q in kept:
            questions.append({"id": q.id, "question": q.text, "expect_file": q.expect_file, "expect_pages": list(q.expect_pages),
                              "page_tolerance": 0, "kind": q.kind, "fact_id": q.fact_id, "all_pages": q.kind == "multi_hop"})
        entries.append({"file": doc.file, "pages": len(doc.pages), "topics": doc.skeleton.topics,
                        "density": doc.skeleton.density, "sentences": len(doc.sentences)})
    wall = time.perf_counter() - job.started
    wdir, wm = filter_source(rc, language)                     # read now: a streamed write has finished by here
    sections = _read(wdir / "sections.json") or {}
    report = filter_report(checked, writer=SimpleNamespace(name=wm["writer"], sections=sections), asker=job.asker,
                           answerer=job.answerer)
    (fdir / "questions.jsonl").write_text("\n".join(json.dumps(q, ensure_ascii=False) for q in questions) + "\n",
                                          encoding="utf-8")
    (fdir / "oracle_labels.json").write_text(json.dumps(labels, indent=0), encoding="utf-8")
    (fdir / "filter_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    revs = {rc.W["model"]: rc.W["revision"], rc.F["model"]: rc.F["revision"]}
    now = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    (fdir / "manifest.json").write_text(json.dumps({
        "stage": "filter", "set": rc.ms["name"], "seed": rc.seed, "n": rc.n, "language": language, "density": "mixed",
        **part_info(rc, language, per_doc),
        "pages": rc.pages, "words_per_fact": rc.words_per_fact, "writer": wm["writer"], "bank_sha256": bank_sha256(rc.bank),
        **({"facts_per_page": list(rc.facts_per_page)} if rc.facts_per_page else {}),
        "multi_hop_rule": rc.multi_hop, "docs": entries,
        "rule2": {"excluded": (wm.get("rule2") or {}).get("excluded", []), "summary": report.get("rule2"),
                  "checker": (wm.get("rule2") or {}).get("checker"), "prompts_sha256": (wm.get("rule2") or {}).get("prompts_sha256")},
        "config_hash": rc.filter_config(), "inputs_sha256": filter_inputs_sha(rc, language, wdir),
        "write": {"dir": str(wdir), "set": wm["set"], "config_hash": wm["config_hash"], "role": wm["role"],
                  "output_sha256": wm["output_sha256"], "report": wm["report"]},
        "roles": {"asker": public_role(rc.W, ("model", "revision", "family")),
                  "filter": public_role(rc.F, ("model", "revision", "quantization", "family", "seed", "effort")),
                  "filter_sha256": role_hash(rc.F)},
        "llm": {"writer_model": wm["role"]["model"], "writer_revision": wm["role"]["revision"],
                "filter_model": rc.F["model"], "filter_revision": rc.F["revision"],
                "hosts": sorted({str(rc.W["gpu"]), str(rc.F["gpu"])}), "temperature": 0, "seed": rc.F["seed"],
                "prompts_sha256": prompts_sha256(), "date": now,
                "system_fingerprints": sorted(job.asker.fingerprints | job.answerer.fingerprints),
                "usage": {"asker": dict(sorted(job.asker.usage.items())), "filter": dict(sorted(job.answerer.usage.items()))},
                "cache": rc.cache.stats(), "filter": report["overall"]},
        "v1": {"script": "scripts/llm_corpus.py", "words_per_fact": rc.words_per_fact, "chunk_size": CHUNK_SIZE,
               "page_chars": page_stats(fdir), "bank_sha256": bank_sha256(rc.bank),
               "report": local_report([job.asker, job.answerer], wall, revs, ["asker", "filter"],
                                         {"asker": rc.W["gpu"], "filter": rc.F["gpu"]}),
               "billed_usd_upper_bound": round(rc.spent["usd"], 4) if rc.spent else None}},
        ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{language}: filter {report['overall']['accepted']} of {report['overall']['questions']} questions kept -> {fdir}")


def stream(gen):
    """Run a generator in a thread and yield what it makes: two models, two servers, at the same time."""
    q: queue.Queue = queue.Queue(maxsize=2)
    done = object()

    def pump():
        try:
            for item in gen:
                q.put(item)
            q.put(done)
        except BaseException as e:               # handed to the consumer
            q.put(e)
    t = threading.Thread(target=pump, daemon=True)
    t.start()
    while True:
        item = q.get()
        if item is done:
            break
        if isinstance(item, BaseException):
            raise item
        yield item
    t.join()


def _tree_sha(base: Path) -> dict:
    """Manifest, filter report and the bytes of docs/ and skeletons/ of one corpus folder."""
    out = {}
    for rel in ("manifest.json", "filter_report.json"):
        if (base / rel).is_file():
            out[rel] = hashlib.sha256((base / rel).read_bytes()).hexdigest()
    for sub in ("docs", "skeletons"):
        for f in sorted((base / sub).rglob("*")) if (base / sub).is_dir() else []:
            if f.is_file():
                out[f"{sub}/{f.relative_to(base / sub).as_posix()}"] = hashlib.sha256(f.read_bytes()).hexdigest()
    return out


def compare_manifest_sha(compare, languages) -> str | None:
    """The hash of the compared corpus: manifest, filter report, docs and skeletons, of the folder or of each language folder."""
    if not compare:
        return None
    base = Path(compare)
    if not base.is_dir():
        raise ModelSetError(f"--compare {compare}: no such folder")
    found = {"": _tree_sha(base)}
    for lang in languages:
        if (base / lang).is_dir():
            found[lang] = _tree_sha(base / lang)
    return _sha(found)


def review_stage(rc, languages) -> None:
    rdir = rc.run / "review"
    filters = {lang: _read(rc.run / "filter" / lang / "manifest.json") for lang in languages}
    if not all(filters.values()):
        raise ModelSetError("review needs the filter stage first (no filter/<language>/manifest.json)")
    compare_sha = compare_manifest_sha(rc.compare, languages)
    key = _sha({"filters": {l: [m["config_hash"], m["inputs_sha256"], m["n"]] for l, m in filters.items()},
                "compare": compare_sha})
    old = _read(rdir / "manifest.json")
    if old and old["key"] == key and not rc.force:
        print(f"review: up to date ({rdir})")
        return
    rp = _sibling("llm_review_packet")
    rdir.mkdir(parents=True, exist_ok=True)
    packets = rp.language_packets(rc.run / "filter", Path(rc.compare) if rc.compare else None)
    for language in languages:
        (rdir / f"REVIEW_{language}.md").write_text(packets[language], encoding="utf-8")
        print(f"review: {rdir / f'REVIEW_{language}.md'}")
    (rdir / "manifest.json").write_text(json.dumps({"stage": "review", "set": rc.ms["name"], "key": key,
                                                   "languages": list(languages), "compare": rc.compare,
                                                   "compare_sha256": compare_sha}, indent=1),
                                        encoding="utf-8")


# --- parts: one language split among several processes (`--docs i/n`) and put back (`--merge-parts n`) ----------

def parse_docs_arg(text: str) -> tuple[int, int]:
    m = re.fullmatch(r"(\d+)/(\d+)", text.strip())
    if not m or not 1 <= int(m.group(1)) <= int(m.group(2)):
        raise ValueError(f"--docs {text!r}: write i/n with 1 <= i <= n (e.g. 2/3)")
    return int(m.group(1)), int(m.group(2))


def part_docs(items: list, i: int, n: int) -> list:
    """Part i of n: the items whose index d has d mod n == i-1 (a round robin, so every part has early and late documents)."""
    return [x for d, x in enumerate(items) if d % n == i - 1]


def part_run(run: Path, i: int, n: int) -> Path:
    return run / "parts" / f"part-{i}-of-{n}"


_SUMMED = ("live_calls", "cached_calls", "seconds", "prompt_tokens", "completion_tokens")


def _sum_reports(reports: list[dict]) -> dict:
    """The `local_report`s of the parts as one: counts add up, the wall-clock time is the slowest part's (they ran
    together), throughput is recomputed; each part's own report stays in the manifest's `parts`."""
    by_role: dict = {}
    for r in reports:
        for role, t in r["by_role"].items():
            b = by_role.setdefault(role, {**t, **{k: 0 for k in _SUMMED}})
            for k in _SUMMED:
                b[k] += t[k]
    for b in by_role.values():
        b["seconds"] = round(b["seconds"], 3)
        b["tokens_per_s"] = round(b["completion_tokens"] / b["seconds"], 2) if b["seconds"] else None
    calls = [c for r in reports for c in r["calls"]]
    secs, out = sum(c["seconds"] for c in calls), sum(c["completion_tokens"] for c in calls)
    wall = max(r["wall_seconds"] for r in reports)
    return {"wall_seconds": wall, "wall_seconds_by_part": [r["wall_seconds"] for r in reports], "by_role": by_role,
            "live_calls": len(calls), "prompt_tokens": sum(c["prompt_tokens"] for c in calls), "completion_tokens": out,
            "mean_tokens_per_s": round(out / secs, 2) if secs else None,
            "wall_tokens_per_s": round(out / wall, 2) if wall and out else None, "calls": calls}


def _sum_counts(dicts: list[dict]) -> dict:
    out: dict = {}
    for d in dicts:
        for k, v in d.items():
            out[k] = out.get(k, 0) + v
    return dict(sorted(out.items()))


def _file_sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _no_overlap(what: str, seen: dict, keys, part: str) -> None:
    for k in keys:
        if k in seen:
            raise ModelSetError(f"--merge-parts: {what} {k!r} is in {seen[k]} and in {part}")
        seen[k] = part


def _load_part(rc, language: str, order: list, i: int, n: int) -> dict:
    base = part_run(rc.run, i, n)
    tag = f"part-{i}-of-{n}"
    wd, fd = base / "write" / language, base / "filter" / language
    wm, fm = _read(wd / "manifest.json"), _read(fd / "manifest.json")
    if not wm or not fm:
        raise ModelSetError(f"--merge-parts: {language}: {tag} has no write/filter manifest under {base} (not finished)")
    want = part_docs(order, i, n)
    for kind, m in (("write", wm), ("filter", fm)):
        if (m.get("part") or {}).get("i") != i or m["part"].get("of") != n or m["part"].get("docs") != want:
            raise ModelSetError(f"--merge-parts: {language}: the {kind} manifest of {tag} is not part {i} of {n} of these documents")
    if wm["config_hash"] != rc.write_config() or fm["config_hash"] != rc.filter_config():
        raise ModelSetError(f"--merge-parts: {language}: {tag} was made with another configuration (models, prompts or "
                            "words per fact)")
    if wm["inputs_sha256"] != _sha([sk.to_json() for d, sk in rc.sks[language] if d in want]):
        raise ModelSetError(f"--merge-parts: {language}: {tag} was written from other skeletons")
    missing = [d for d in want if not (wd / "units" / f"{d}.json").is_file()]
    if missing:
        raise ModelSetError(f"--merge-parts: {language}: {tag} lacks the units of {missing}")
    if _sha([_read(wd / "units" / f"{d}.json") for d in want]) != wm["output_sha256"] \
            or fm["write"]["output_sha256"] != wm["output_sha256"]:
        raise ModelSetError(f"--merge-parts: {language}: the units of {tag} no longer hash to its manifest")
    kept = [d for d in want if d not in set(excluded_docs(wd))]
    if [e["file"] for e in fm["docs"]] != [f"{d}.md" for d in kept]:
        raise ModelSetError(f"--merge-parts: {language}: the filter of {tag} did not cover its documents")
    return {"i": i, "tag": tag, "wd": wd, "fd": fd, "wm": wm, "fm": fm, "docs": want, "kept": kept}


def merge_language(rc, language: str, n: int) -> None:
    """Put the n parts of one language into `write/<language>` and `filter/<language>` of the run, the layout of a run
    without parts. Refused when a part is missing or stale (another configuration), a document is missing or in two
    parts, or a part's units are not the ones its manifest hashes."""
    order = [d for d, _ in rc.sks[language]]
    parts, claimed = [], {}
    for i in range(1, n + 1):
        p = _load_part(rc, language, order, i, n)
        _no_overlap("document", claimed, p["docs"], p["tag"])
        parts.append(p)
    absent = [d for d in order if d not in claimed]
    if absent:
        raise ModelSetError(f"--merge-parts: {language}: no part holds {absent}")
    sections: dict = {}
    for p in parts:
        part_sections = _read(p["wd"] / "sections.json") or {}
        _no_overlap("section", sections, part_sections, p["tag"])
        sections.update(part_sections)
    sections = {sid: s for d in order for sid, s in sections.items() if sid.split(":")[0] == d}
    by_doc = {d: p for p in parts for d in p["docs"]}

    wdir = rc.run / "write" / language                                 # write/<language>
    if wdir.exists():
        shutil.rmtree(wdir)
    for sub in ("docs", "units"):
        (wdir / sub).mkdir(parents=True)
    for d in order:
        shutil.copyfile(by_doc[d]["wd"] / "docs" / f"{d}.md", wdir / "docs" / f"{d}.md")
        shutil.copyfile(by_doc[d]["wd"] / "units" / f"{d}.json", wdir / "units" / f"{d}.json")
    (wdir / "sections.json").write_text(json.dumps(sections, ensure_ascii=False, indent=1), encoding="utf-8")
    w0 = parts[0]["wm"]
    excluded = [e for d in order for e in by_doc[d]["wm"]["rule2"]["excluded"] if e["doc"] == d]
    wman = {**{k: v for k, v in w0.items() if k not in ("part", "report")},
            "n": rc.n, "inputs_sha256": rc.sk_sha(language), "output_sha256": units_sha(rc, language, wdir),
            "rule2": {**w0["rule2"], "summary": rule2_summary(sections), "excluded": excluded},
            "date": max(p["wm"]["date"] for p in parts),
            "report": _sum_reports([p["wm"]["report"] for p in parts]),
            "parts": [{"part": p["tag"], "docs": p["docs"], "manifest_sha256": _file_sha(p["wd"] / "manifest.json"),
                       "report": p["wm"]["report"]} for p in parts]}
    (wdir / "manifest.json").write_text(json.dumps(wman, ensure_ascii=False, indent=1), encoding="utf-8")

    fdir = rc.run / "filter" / language                                # filter/<language>
    if fdir.exists():
        shutil.rmtree(fdir)
    for sub in ("docs", "skeletons", "units"):
        (fdir / sub).mkdir(parents=True)
    entries, questions, items, labels = [], [], [], {}
    cursors = {p["i"]: {"q": 0, "i": 0} for p in parts}
    qlines = {p["i"]: [x for x in (p["fd"] / "questions.jsonl").read_text(encoding="utf-8").splitlines() if x] for p in parts}
    reports = {p["i"]: _read(p["fd"] / "filter_report.json") for p in parts}
    labels_of = {p["i"]: _read(p["fd"] / "oracle_labels.json") for p in parts}
    for d in order:
        p = by_doc[d]
        if d not in p["kept"]:
            continue
        f = f"{d}.md"
        for sub, name in (("docs", f), ("skeletons", f"{d}.json"), ("units", f"{d}.json")):
            shutil.copyfile(p["fd"] / sub / name, fdir / sub / name)
        counts, c = p["fm"]["part"]["per_doc"][f], cursors[p["i"]]
        questions += qlines[p["i"]][c["q"]:c["q"] + counts["questions"]]
        items += reports[p["i"]]["items"][c["i"]:c["i"] + counts["items"]]
        c["q"] += counts["questions"]
        c["i"] += counts["items"]
        labels[f] = labels_of[p["i"]][f]
        entries.append(next(e for e in p["fm"]["docs"] if e["file"] == f))
    r0 = reports[1]
    for p in parts:
        c = cursors[p["i"]]
        if c["q"] != len(qlines[p["i"]]) or c["i"] != len(reports[p["i"]]["items"]):
            raise ModelSetError(f"--merge-parts: {language}: the questions or report items of {p['tag']} do not add up to "
                                "its per-document counts")
        if any(reports[p["i"]][k] != r0[k] for k in ("writer", "question_model", "filter_model", "prompts_sha256")):
            raise ModelSetError(f"--merge-parts: {language}: {p['tag']} was filtered by other models or prompts")
    report = filter_report(items, writer=SimpleNamespace(name=r0["writer"], sections=sections),
                           asker=SimpleNamespace(name=r0["question_model"]), answerer=SimpleNamespace(name=r0["filter_model"]))
    (fdir / "questions.jsonl").write_text("\n".join(questions) + "\n", encoding="utf-8")
    (fdir / "oracle_labels.json").write_text(json.dumps(labels, indent=0), encoding="utf-8")
    (fdir / "filter_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    f0 = parts[0]["fm"]
    llm = {**f0["llm"],
           "system_fingerprints": sorted({x for p in parts for x in p["fm"]["llm"]["system_fingerprints"]}),
           "usage": {r: _sum_counts([p["fm"]["llm"]["usage"][r] for p in parts]) for r in ("asker", "filter")},
           "cache": [p["fm"]["llm"]["cache"] for p in parts], "filter": report["overall"],
           "date": max(p["fm"]["llm"]["date"] for p in parts)}
    v1 = {**f0["v1"], "page_chars": page_stats(fdir), "report": _sum_reports([p["fm"]["v1"]["report"] for p in parts])}
    fman = {**{k: v for k, v in f0.items() if k != "part"},
            "n": rc.n, "docs": entries, "rule2": {**f0["rule2"], "excluded": excluded, "summary": report.get("rule2")},
            "inputs_sha256": filter_inputs_sha(rc, language, wdir),
            "write": {**f0["write"], "dir": str(wdir), "output_sha256": wman["output_sha256"], "report": wman["report"]},
            "llm": llm, "v1": v1,
            "parts": [{"part": p["tag"], "docs": p["docs"], "manifest_sha256": _file_sha(p["fd"] / "manifest.json"),
                       "write_manifest_sha256": _file_sha(p["wd"] / "manifest.json"),
                       "filter_report_sha256": _file_sha(p["fd"] / "filter_report.json")} for p in parts]}
    (fdir / "manifest.json").write_text(json.dumps(fman, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"{language}: merged {n} parts -> {wdir} and {fdir} ({report['overall']['accepted']} of "
          f"{report['overall']['questions']} questions kept)")


def merge_parts(rc, n: int) -> None:
    """`--merge-parts n`: every language of the run, then the review (as `--stage` asks); no provider is called."""
    for language in rc.languages:
        merge_language(rc, language, n)
    if rc.stage in ("review", "all"):
        review_stage(rc, rc.languages)


def run_set(rc) -> None:
    """write -> filter -> review for the languages of `rc`, skipping every stage whose hashes did not change."""
    L = rc.languages
    do_write = rc.stage in ("write", "all") and not rc.reuse
    do_filter = rc.stage in ("filter", "all")
    streamed: set = set()
    if rc.reuse:
        for language in L:
            _, wm = filter_source(rc, language)
            if not wm:
                raise ModelSetError(f"--reuse-write {rc.reuse}: no {language}/manifest.json there")
            check_families(rc, wm)
            check_reuse(rc, language, rc.reuse / language, wm)
    if do_write:
        for language in L:
            if write_is_fresh(rc, language):
                print(f"{language}: write is up to date ({rc.run / 'write' / language})")
            elif rc.stage == "all" and not rc.sequential:
                job = FilterJob(rc)
                filter_stage(rc, language, stream(write_stage(rc, language)), job)    # writer and filter at once
                streamed.add(language)
            else:
                for _ in write_stage(rc, language):
                    pass
                print(f"{language}: write -> {rc.run / 'write' / language}")
    if do_filter:
        todo = [lang for lang in L if lang not in streamed]
        for language in todo:
            if not rc.reuse and not write_is_fresh(rc, language):
                raise ModelSetError(f"{language}: no up-to-date write stage in {rc.run / 'write'}; run --stage write first")
        pending = []
        for language in todo:
            if filter_is_fresh(rc, language):
                print(f"{language}: filter is up to date ({rc.run / 'filter' / language})")
            else:
                pending.append(language)
        jobs, loaded = {}, {}
        for language in pending:
            wdir, wm = filter_source(rc, language)
            loaded[language] = load_docs(rc, language, wdir, wm["writer"])
            jobs[language] = FilterJob(rc)
            if rc.sequential:                    # every question first (the writer's model), every verdict after
                for doc in loaded[language]:
                    ask_all_questions(doc, jobs[language].asker, rc.multi_hop)
        for language in pending:
            filter_stage(rc, language, loaded[language], jobs[language])
    if rc.stage in ("review", "all") and not rc.part:        # a part has no review: the merged run does
        review_stage(rc, L)


def stage_status(rc) -> list[str]:
    lines = []
    for language in rc.languages:
        w = "reused from " + str(rc.reuse) if rc.reuse else ("up to date" if write_is_fresh(rc, language) else "to run")
        _, wm = filter_source(rc, language)
        f = "up to date" if wm and filter_is_fresh(rc, language) else "to run"
        lines.append(f"  {language}: write {w}; filter {f}")
    return lines


def main_set(a, ap, n: int) -> int:
    if a.out or a.writer_model or a.filter_model or a.writer_revision or a.filter_revision or a.llm_base_url:
        ap.error("--model-set takes the models, servers and revisions from the .toml: drop --out, --writer-model, "
                 "--filter-model and the revisions (the run goes to --runs-dir/<set>/<seed>)")
    try:
        ms = load_model_set(a.model_set)
        override_base_urls(ms, a.writer_base_url, a.filter_base_url)
        for r, effort in (("writer", a.llm_effort), ("filter", a.filter_effort)):
            if effort:                              # over the .toml's: it is hashed and written to the manifest like the field
                ms["roles"][r]["effort"] = effort
    except ModelSetError as e:
        ap.error(str(e))
    W, F = ms["roles"]["writer"], ms["roles"]["filter"]
    bank = load_topic_bank(a.bank) if a.bank else TOPIC_BANK
    try:
        fpp = parse_facts_per_page(a.facts_per_page) if a.facts_per_page else None
    except ValueError as e:
        ap.error(str(e))
    cpt = dict(zip(("pt", "en"), a.chars_per_token)) if a.chars_per_token else CHARS_PER_TOKEN
    prices = load_prices(a.prices) if a.prices else None
    runs = Path(a.runs_dir)
    if a.compare and not Path(a.compare).is_dir():
        ap.error(f"--compare {a.compare}: no such folder")
    try:
        sks = shared_skeletons(runs / "_shared" / str(a.seed), a.languages, n, a.seed, a.pages, bank, fpp)
    except ModelSetError as e:
        ap.error(str(e))
    part = None
    if a.docs:
        try:
            part = parse_docs_arg(a.docs)
        except ValueError as e:
            ap.error(str(e))
        if a.merge_parts or a.stage == "review" or a.reuse_write:
            ap.error("--docs runs the write and filter of one part: not with --merge-parts, --stage review or --reuse-write")
    if a.merge_parts is not None and a.merge_parts < 1:
        ap.error("--merge-parts takes the number of parts (1 or more)")
    reuse = Path(a.reuse_write) if a.reuse_write else None
    if reuse and (reuse / "write").is_dir():
        reuse = reuse / "write"
    run = runs / ms["name"] / str(a.seed)
    full_sks = sks
    if part:                                  # this process: its documents only, in its own folders under the run
        sks = {lang: part_docs(docs, *part) for lang, docs in sks.items()}
        if not all(sks.values()):
            ap.error(f"--docs {a.docs}: a part with no document ({n} documents)")
    rc = RunCtx(ms=ms, run=part_run(run, *part) if part else run, part=part, seed=a.seed,
                n=len(next(iter(sks.values()))) if part else n, pages=a.pages, words_per_fact=a.words_per_fact,
                facts_per_page=fpp, bank=bank, languages=list(a.languages), sks=sks, multi_hop=DEFAULT_MULTI_HOP_RULE, stage=a.stage,
                reuse=reuse, sequential=a.sequential, force=a.force, compare=a.compare, cache=None, spent=None)
    if a.merge_parts:
        rc.sks = full_sks
        rc.n = n
        try:
            merge_parts(rc, a.merge_parts)
        except ModelSetError as e:
            print(f"error: {e}", file=sys.stderr)
            return 2
        return 0
    est = estimate(languages=a.languages, n=n, seed=a.seed, pages=a.pages, bank=bank, words_per_fact=a.words_per_fact, facts_per_page=fpp,
                   writer_model=W["model"], filter_model=F["model"], chars_per_token=cpt,
                   reasoning_overhead=a.reasoning_overhead, rule2=True, rule2_share=a.rule2_fail_share)
    if a.dry_run:
        print_estimate(est, prices, f"dry run of model set {ms['name']}: no provider called, no key read")
        print(f"  writer {W['model']} ({W['family']}) at {W['base_url']}; filter {F['model']} ({F['family']}) at {F['base_url']}")
        print("  stages, against what is on disk now:")
        print("\n".join(stage_status(rc)))
        for r in ("writer", "filter"):
            if pending_fields(ms["roles"][r]):
                print(f"  NOT READY: {r} still has {PENDING} in {', '.join(pending_fields(ms['roles'][r]))}")
        return 0
    try:
        ensure_ready(ms, USED["write" if a.stage == "write" else "filter"])
        local = role_is_local(W) and role_is_local(F)
        cache_cls = DiskCache
        if not local:
            if not a.prices or a.max_usd is None:
                print("refusing to call a provider without --prices and --max-usd", file=sys.stderr)
                return 2
            missing = {m for m in (W["model"], F["model"]) if m not in prices}
            if missing:
                print(f"the price table has no entry for {sorted(missing)}", file=sys.stderr)
                return 2
            projected = estimate_usd(est, prices)
            print_estimate(est, prices, "estimate before the run")
            if projected > a.max_usd:
                print(f"abort: the estimate ${projected:.2f} passes --max-usd {a.max_usd}; nothing was sent", file=sys.stderr)
                return 3
            rc.spent = {"usd": 0.0}
            cache_cls = guarded_cache(a.max_usd, {k: max(prices[m][k] for m in (W["model"], F["model"]))
                                                  for k in ("input_usd_per_mtok", "output_usd_per_mtok")}, rc.spent)
        else:
            print_estimate(est, None, "estimate before the run (local servers: no price, no ceiling)")
        if W["base_url"] == F["base_url"] and not a.sequential:
            print("note: writer and filter share one server; with one GPU use --sequential", file=sys.stderr)
        rc.cache = cache_cls(a.cache)
        run_set(rc)
    except ModelSetError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    except BudgetExceeded as e:
        print(f"stopped: {e}; the cache keeps what was paid for", file=sys.stderr)
        return 3
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", help="writes <out>/pt and <out>/en (not with --model-set)")
    ap.add_argument("--model-set", help="a model set: configs/llm_models/<name>.toml or a path; runs write, filter and "
                    "review as separate resumable stages under --runs-dir/<set>/<seed>/")
    ap.add_argument("--runs-dir", default="runs/llm"); ap.add_argument("--stage", choices=("write", "filter", "review", "all"),
                                                                       default="all")
    ap.add_argument("--reuse-write", metavar="DIR", help="the run directory (runs/llm/<other-set>/<seed>) whose write "
                    "stage this set's filter reads instead of writing its own")
    ap.add_argument("--sequential", action="store_true", help="one GPU: all of write, then every question, then every "
                    "verdict, never two models at once (default: writer and filter at the same time, on their own servers)")
    ap.add_argument("--docs", metavar="i/n", help="with --model-set: write and filter only the documents whose index d (0 to N-1) has "
                    "d mod n == i-1, into <run>/parts/part-i-of-n/ (one --cache per part); then --merge-parts n")
    ap.add_argument("--merge-parts", type=int, metavar="n", help="with --model-set: put the n parts of each language into write/ and "
                    "filter/ of the run (no provider called; it also writes the review unless --stage is write or filter)")
    ap.add_argument("--force", action="store_true", help="redo stages whose configuration and inputs did not change")
    ap.add_argument("--compare", help="a corpus to put beside each review packet (default: none)")
    ap.add_argument("--languages", nargs="+", choices=("pt", "en"), default=["pt", "en"])
    ap.add_argument("--n", type=int, default=40, help="documents per language (default 40)")
    ap.add_argument("--limit", type=int, help="a test run of the first N (1 to 5) documents per language, for manual review")
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--pages", type=int, default=4)
    ap.add_argument("--page-words", type=int, default=None, help=f"the --out mode's page length in words (default {PAGE_WORDS}); "
                    "a model set asks for --words-per-fact instead")
    ap.add_argument("--words-per-fact", type=int, default=WORDS_PER_FACT, help="a model set asks for this many words for each fact "
                    f"of a page, developing it only with what the content specification allows (default {WORDS_PER_FACT})")
    ap.add_argument("--facts-per-page", help="the facts one page declares, drawn from these comma-separated numbers (e.g. 3,4; "
                    "default: the generator's own draw); goes into the shared stage's hash and the manifests")
    ap.add_argument("--bank", help="a fact bank JSON (default: the built-in bank, 6 topics of 4 facts, which decision 0012 "
                                   "calls too small for the main corpus)")
    ap.add_argument("--writer-model", help="the chat model that writes prose and questions (no default); a plain name, or "
                    "openai-compat:<model>@<base_url> for a local vLLM server (no key, no price)")
    ap.add_argument("--filter-model", help="the model that answers and judges (default: the writer model); same syntax")
    ap.add_argument("--writer-revision", help="the hash of the checkpoint the writer server serves (required for "
                    "openai-compat:; goes into the cache key and the manifest)")
    ap.add_argument("--filter-revision", help="the same for the filter model (default: the writer's, if the model is the same)")
    ap.add_argument("--llm-base-url"); ap.add_argument("--llm-key-env")
    ap.add_argument("--llm-token-field", default="max_completion_tokens"); ap.add_argument("--llm-seed", type=int)
    ap.add_argument("--llm-effort", "--writer-effort", dest="llm_effort", help="the writer's effort; with --model-set it overrides the .toml's")
    ap.add_argument("--filter-effort", help="the filter's effort; with --model-set it overrides the .toml's"); ap.add_argument("--filter-base-url", help="the filter's server (see --writer-base-url)")
    ap.add_argument("--filter-key-env")
    ap.add_argument("--writer-base-url", help="the writer's server, over the .toml's (a model set) or --llm-base-url "
                    "(the --out mode); it goes into the cache key and into no manifest")
    ap.add_argument("--allow-same-filter", action="store_true", help="--out mode: let the filter be the writer's own model "
                    "(decision 0010 asks for another family); recorded in the manifest")
    ap.add_argument("--cache", default="runs/cache/llm_corpus_v1.sqlite3")
    ap.add_argument("--dry-run", action="store_true", help="call no provider: print the estimate and stop")
    ap.add_argument("--prices", help="JSON {model: {input_usd_per_mtok, output_usd_per_mtok}} (not needed with local servers)")
    ap.add_argument("--max-usd", type=float, help="the ceiling a run must stay under (not needed with local servers)")
    ap.add_argument("--chars-per-token", nargs=2, type=float, metavar=("PT", "EN"),
                    help=f"assumed characters per token (default {CHARS_PER_TOKEN['pt']} {CHARS_PER_TOKEN['en']})")
    ap.add_argument("--reasoning-overhead", type=int, default=0,
                    help="hidden reasoning tokens added to every call's output (gemini-3.8-flash at effort none still "
                         "spent 476 of 500 on a 20-token question)")
    ap.add_argument("--rule2-fail-share", type=float, default=RULE2_FAIL_SHARE, help="the estimate's assumption: the share of "
                    f"pages with a new sentence at the first check, repaired once (default {RULE2_FAIL_SHARE}; model sets only)")
    ap.add_argument("--calibrate", help="a test corpus's manifest.json, to report what its usage can calibrate")
    a = ap.parse_args(argv)

    if a.model_set and a.page_words is not None:
        ap.error("--page-words is the --out mode's page length: a model set asks for --words-per-fact")
    if a.words_per_fact < 1:
        ap.error("--words-per-fact must be at least 1")
    a.page_words = a.page_words or PAGE_WORDS
    n = a.n
    if a.limit is not None:
        if not 1 <= a.limit <= 5:
            ap.error("--limit is a test run of 1 to 5 documents")
        n = a.limit
    if a.model_set:
        return main_set(a, ap, n)
    if not a.out:
        ap.error("--out is required (or --model-set)")
    if not a.writer_model and not a.dry_run:
        ap.error("--writer-model is required: the model is part of the corpus, so there is no default")
    try:
        writer_model, writer_base = parse_model_spec(a.writer_model)
        filter_model, filter_base = parse_model_spec(a.filter_model)
    except ValueError as e:
        ap.error(str(e))
    writer_model = writer_model or "<writer-model>"
    llm_base_url = writer_base or a.writer_base_url or a.llm_base_url
    filter_base_url = filter_base or a.filter_base_url
    other = filter_model or writer_model
    same_filter = other.lower() == writer_model.lower() or not families_of(writer_model) or not families_of(other) \
        or bool(families_of(writer_model) & families_of(other))       # no inferable family: only the flag lets it pass
    if not a.dry_run and same_filter and not a.allow_same_filter:
        ap.error("--filter-model must be another model, of another and inferable family, than the writer (decision 0010: a model does "
                 "not grade what its own family wrote); pass --allow-same-filter to accept the same one, which the manifest records")
    filter_model_arg = filter_model                   # None: `cmd_corpus` reuses the writer's chat for the filter
    filter_model = filter_model or writer_model
    eff_filter_base = filter_base_url or llm_base_url
    local = bool(llm_base_url and eff_filter_base and is_local_url(llm_base_url) and is_local_url(eff_filter_base))
    explicit = (a.writer_model or "").startswith(PROVIDER_PREFIX) or (a.filter_model or "").startswith(PROVIDER_PREFIX)
    revisions = {writer_model: a.writer_revision}
    if a.filter_revision or filter_model not in revisions:
        revisions[filter_model] = a.filter_revision or a.writer_revision
    if explicit and not a.dry_run and not all(revisions.get(m) for m in (writer_model, filter_model)):
        ap.error("openai-compat: needs --writer-revision (and --filter-revision for another model): the hash of the "
                 "served checkpoint is part of the corpus")
    llm_seed = a.llm_seed if a.llm_seed is not None else (SEED if explicit else None)
    bank = load_topic_bank(a.bank) if a.bank else TOPIC_BANK
    cpt = dict(zip(("pt", "en"), a.chars_per_token)) if a.chars_per_token else CHARS_PER_TOKEN
    prices = load_prices(a.prices) if a.prices else None

    est = estimate(languages=a.languages, n=n, seed=a.seed, pages=a.pages, bank=bank, page_words=a.page_words,
                   writer_model=writer_model, filter_model=filter_model, chars_per_token=cpt,
                   reasoning_overhead=a.reasoning_overhead,
                   facts_per_page=parse_facts_per_page(a.facts_per_page) if a.facts_per_page else None)
    if a.dry_run:
        print_estimate(est, prices, "dry run: no provider called, no key read")
        print("  " + calibration_note(a.calibrate))
        print("  assumed: characters per token "
              f"pt {cpt['pt']} en {cpt['en']}; a canned reply per call; every factual question accepted at the first "
              "answer (so the filter also reads each other page of its topic); one call per section (no second ask)")
        return 0

    projected, spent, price_cap = None, {"usd": 0.0}, None
    if local:
        print_estimate(est, None, "estimate before the run (local server: no price, no ceiling; the manifest records "
                                  "wall-clock time, tokens per call and throughput)")
    else:
        if not a.prices or a.max_usd is None:
            print("refusing to call a provider without --prices and --max-usd", file=sys.stderr)
            return 2
        missing = {m for m in (writer_model, filter_model) if m not in prices}
        if missing:
            print(f"the price table has no entry for {sorted(missing)}", file=sys.stderr)
            return 2
        projected = estimate_usd(est, prices)
        print_estimate(est, prices, "estimate before the run")
        if projected > a.max_usd:
            print(f"abort: the estimate ${projected:.2f} passes --max-usd {a.max_usd}; nothing was sent", file=sys.stderr)
            return 3
        price_cap = {k: max(prices[m][k] for m in (writer_model, filter_model))
                     for k in ("input_usd_per_mtok", "output_usd_per_mtok")}

    out = Path(a.out)
    created: list = []
    real_cache, real_chat = cli.DiskCache, cli.ChatModel
    if not local:
        cli.DiskCache = guarded_cache(a.max_usd, price_cap, spent)
    cli.ChatModel = revising_chat(revisions, created)
    try:
        for language in a.languages:
            created.clear()
            started = time.perf_counter()
            cli.cmd_corpus(corpus_args(a, language, out / language, n, writer_model=writer_model,
                                       filter_model=filter_model_arg, llm_base_url=llm_base_url,
                                       filter_base_url=filter_base_url, llm_seed=llm_seed))
            wall = time.perf_counter() - started
            manifest_path = out / language / "manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["llm"]["writer_revision"] = revisions.get(writer_model)
            manifest["llm"]["filter_revision"] = revisions.get(filter_model)
            manifest["v1"] = {
                "script": "scripts/llm_corpus.py", "limit": a.limit, "page_words": a.page_words,
                "chunk_size": CHUNK_SIZE, "page_chars": page_stats(out / language),
                "bank": a.bank or "built-in", "bank_sha256": bank_sha256(bank), "facts_per_page": a.facts_per_page,
                "allow_same_filter": bool(a.allow_same_filter and same_filter)}
            if local:
                manifest["v1"]["local"] = local_report(created, wall, revisions)
            else:
                manifest["v1"].update({
                    "estimate_usd": round(projected, 4), "max_usd": a.max_usd,
                    "billed_usd_upper_bound": round(spent["usd"], 4),
                    "prices_sha256": hashlib.sha256(Path(a.prices).read_bytes()).hexdigest()})
            manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"{language}: pages {manifest['v1']['page_chars']}")
            if local:
                loc = manifest["v1"]["local"]
                print(f"{language}: {loc['wall_seconds']}s wall, {loc['live_calls']} live calls, {loc['prompt_tokens']} in / "
                      f"{loc['completion_tokens']} out tokens, {loc['mean_tokens_per_s']} tokens/s")
    except BudgetExceeded as e:
        print(f"stopped: {e}; the cache keeps what was paid for", file=sys.stderr)
        return 3
    finally:
        cli.DiskCache, cli.ChatModel = real_cache, real_chat
    return 0


if __name__ == "__main__":
    sys.exit(main())
