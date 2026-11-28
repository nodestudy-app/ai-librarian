"""The v1 corpus by the LLM writer, pt and en (decisions 0010, 0012, 0015): long pages, cache, manifest, filter.

The first LLM corpus (2026-09-28) wrote pages of about 1,300 characters, shorter than the 2,000-character
chunk arm C cuts, so a fixed chunk never split an idea and the S1 satellite had nothing to learn from. Every
section is now asked for `--page-words` words (default 500, about 3,200 characters, 1.6 chunks), so a page
spans two chunks and the fixed cut lands inside it. Nothing else is reimplemented: this script drives
`corpus --writer llm` (`ai_librarian.cli.cmd_corpus`: LLMWriter, consistency_filter with the `unique-topics`
multi-hop rule of decision 0015, SQLite cache, manifest) once per language.

    python scripts/llm_corpus.py --out <dir> --n 40 --writer-model M --dry-run
    python scripts/llm_corpus.py --out <dir> --limit 5 --writer-model M --prices prices.json --max-usd 2 ...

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
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

from ai_librarian import cli
from ai_librarian.experiment import TOPIC_BANK, generate_skeleton, render_document
from ai_librarian.experiment.llm_writer import ChatModel, LLMWriter, consistency_filter
from ai_librarian.experiment.skeleton import bank_sha256, load_topic_bank
from ai_librarian.experiment.synthetic import DEFAULT_MULTI_HOP_RULE
from ai_librarian.retrieval.cache import DiskCache
from ai_librarian.retrieval.config import RetrievalConfig

SEED = 20260915
PAGE_WORDS = 500                       # about 6.5 characters a word, heading included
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


def chunks_per_page(page_chars: int, size: int = CHUNK_SIZE, overlap: int = 300) -> int:
    """How many fixed chunks a page of `page_chars` characters is cut into, the splitter's stride aside."""
    return 1 if page_chars <= size else 1 + -(-(page_chars - size) // (size - overlap))


# --- the estimate ---------------------------------------------------------------------------------

class EstimatingChat(ChatModel):
    """A ChatModel that never reaches a provider: it records each request's characters by role and
    answers with a canned reply shaped like the real one (the section body at the target length, a
    question, an answer that exists only when the fragment holds the question's facts, ACCEPT)."""

    def __init__(self, model: str, ledger: dict, *, page_words: int):
        super().__init__(model, cache=None)
        self.ledger, self.page_words = ledger, page_words
        self.questions: dict[str, list[str]] = {}

    def _book(self, role: str, text_in: str, text_out: str) -> None:
        row = self.ledger[(self.model, role)]
        row["calls"] += 1
        row["chars_in"] += len(text_in)
        row["chars_out"] += len(text_out)

    def complete(self, messages: list[dict], *, max_tokens: int) -> str:
        text_in = "".join(m["content"] for m in messages)
        first, last = messages[0]["content"], messages[-1]["content"]
        if first.startswith("You are writing one section"):
            lang = "pt" if "Brazilian Portuguese" in first else "en"
            facts = re.findall(r"^\d+\. (.+)$", first, re.M)
            structure = re.search(r"^Structure: (.+)$", first, re.M).group(1)
            kind = next((k for k, v in (("table", "one markdown table"), ("list", "one markdown list"),
                                        ("derivation", "a short derivation")) if structure.startswith(v)), None)
            body = "\n".join(facts) + ("\n\n" + BLOCK[kind] if kind else "")
            words = int(re.search(r"About (\d+) words", first).group(1))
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


def _doc_plan(language: str, n: int, seed: int, pages: int, bank) -> list[tuple[str, str, int]]:
    """(doc id, density, skeleton seed) for the first n documents, as `cmd_corpus` numbers them."""
    return [(f"synth_{language}_mixed_{seed}_{i:03d}", "dense" if i % 2 == 0 else "shallow", seed * 1000 + i)
            for i in range(n)]


def estimate(*, languages, n: int, seed: int, pages: int, bank, page_words: int, writer_model: str,
             filter_model: str, chars_per_token=CHARS_PER_TOKEN, reasoning_overhead: int = 0,
             multi_hop: str = DEFAULT_MULTI_HOP_RULE) -> dict:
    """Calls and tokens of a run with nothing sent: the real prompts of `LLMWriter` and `consistency_filter`
    over the skeletons the run will use. Returns per language, per document and in total, by role."""
    ledger_all = defaultdict(lambda: defaultdict(int))
    per_doc = []
    for language in languages:
        for doc_id, density, sk_seed in _doc_plan(language, n, seed, pages, bank):
            ledger = defaultdict(lambda: defaultdict(int))
            sk = generate_skeleton(doc_id=doc_id, seed=sk_seed, language=language, density=density, pages=pages,
                                   bank=bank)
            writer_chat = EstimatingChat(writer_model, ledger, page_words=page_words)
            filter_chat = EstimatingChat(filter_model, ledger, page_words=page_words)
            writer_chat.facts_pool = filter_chat.facts_pool = {f.text for s in sk.sections for f in s.facts}
            doc = render_document(sk, LLMWriter(writer_chat, words=page_words))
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
    return {"docs": per_doc, "total": total, "n": n, "languages": list(languages), "page_words": page_words}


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
          f"{est['page_words']} words a page")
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
    return {"pages": len(sizes), "min": sizes[0], "median": sizes[len(sizes) // 2], "max": sizes[-1],
            "chunk_size": CHUNK_SIZE, "pages_not_above_chunk": sum(s <= CHUNK_SIZE for s in sizes)}


def corpus_args(a, language: str, out: Path, n: int) -> argparse.Namespace:
    return argparse.Namespace(
        out=str(out), n=n, seed=a.seed, language=language, density="mixed", pages=a.pages, bank=a.bank,
        multi_hop_rule=DEFAULT_MULTI_HOP_RULE, writer="llm", writer_model=a.writer_model, llm_base_url=a.llm_base_url,
        llm_key_env=a.llm_key_env, llm_token_field=a.llm_token_field, llm_seed=a.llm_seed, llm_effort=a.llm_effort,
        filter_model=a.filter_model, filter_effort=a.filter_effort, filter_base_url=a.filter_base_url,
        filter_key_env=a.filter_key_env, cache=a.cache, no_cache=False, page_words=a.page_words)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--out", required=True, help="writes <out>/pt and <out>/en")
    ap.add_argument("--languages", nargs="+", choices=("pt", "en"), default=["pt", "en"])
    ap.add_argument("--n", type=int, default=40, help="documents per language (default 40)")
    ap.add_argument("--limit", type=int, help="a test run of the first N (1 to 5) documents per language, for manual review")
    ap.add_argument("--seed", type=int, default=SEED)
    ap.add_argument("--pages", type=int, default=4)
    ap.add_argument("--page-words", type=int, default=PAGE_WORDS)
    ap.add_argument("--bank", help="a fact bank JSON (default: the built-in bank, 6 topics of 4 facts, which decision 0012 "
                                   "calls too small for the main corpus)")
    ap.add_argument("--writer-model", help="the chat model that writes prose and questions (no default)")
    ap.add_argument("--filter-model", help="the model that answers and judges (default: the writer model)")
    ap.add_argument("--llm-base-url"); ap.add_argument("--llm-key-env", default="OPENAI_API_KEY")
    ap.add_argument("--llm-token-field", default="max_completion_tokens"); ap.add_argument("--llm-seed", type=int)
    ap.add_argument("--llm-effort"); ap.add_argument("--filter-effort"); ap.add_argument("--filter-base-url")
    ap.add_argument("--filter-key-env")
    ap.add_argument("--cache", default="runs/cache/llm_corpus_v1.sqlite3")
    ap.add_argument("--dry-run", action="store_true", help="call no provider: print the estimate and stop")
    ap.add_argument("--prices", help="JSON {model: {input_usd_per_mtok, output_usd_per_mtok}}")
    ap.add_argument("--max-usd", type=float, help="the ceiling a run must stay under")
    ap.add_argument("--chars-per-token", nargs=2, type=float, metavar=("PT", "EN"),
                    help=f"assumed characters per token (default {CHARS_PER_TOKEN['pt']} {CHARS_PER_TOKEN['en']})")
    ap.add_argument("--reasoning-overhead", type=int, default=0,
                    help="hidden reasoning tokens added to every call's output (gemini-3.8-flash at effort none still "
                         "spent 476 of 500 on a 20-token question)")
    ap.add_argument("--calibrate", help="a test corpus's manifest.json, to report what its usage can calibrate")
    a = ap.parse_args(argv)

    n = a.n
    if a.limit is not None:
        if not 1 <= a.limit <= 5:
            ap.error("--limit is a test run of 1 to 5 documents")
        n = a.limit
    if not a.writer_model and not a.dry_run:
        ap.error("--writer-model is required: the model is part of the corpus, so there is no default")
    writer_model = a.writer_model or "<writer-model>"
    filter_model = a.filter_model or writer_model
    bank = load_topic_bank(a.bank) if a.bank else TOPIC_BANK
    cpt = dict(zip(("pt", "en"), a.chars_per_token)) if a.chars_per_token else CHARS_PER_TOKEN
    prices = load_prices(a.prices) if a.prices else None

    est = estimate(languages=a.languages, n=n, seed=a.seed, pages=a.pages, bank=bank, page_words=a.page_words,
                   writer_model=writer_model, filter_model=filter_model, chars_per_token=cpt,
                   reasoning_overhead=a.reasoning_overhead)
    if a.dry_run:
        print_estimate(est, prices, "dry run: no provider called, no key read")
        print("  " + calibration_note(a.calibrate))
        print("  assumed: characters per token "
              f"pt {cpt['pt']} en {cpt['en']}; a canned reply per call; every factual question accepted at the first "
              "answer (so the filter also reads each other page of its topic); one call per section (no second ask)")
        return 0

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

    price_cap = {k: max(prices[m][k] for m in (writer_model, filter_model)) for k in ("input_usd_per_mtok", "output_usd_per_mtok")}
    spent = {"usd": 0.0}
    out = Path(a.out)
    real_cache = cli.DiskCache
    cli.DiskCache = guarded_cache(a.max_usd, price_cap, spent)
    try:
        for language in a.languages:
            cli.cmd_corpus(corpus_args(a, language, out / language, n))
            manifest_path = out / language / "manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["v1"] = {
                "script": "scripts/llm_corpus.py", "limit": a.limit, "page_words": a.page_words,
                "chunk_size": CHUNK_SIZE, "page_chars": page_stats(out / language),
                "estimate_usd": round(projected, 4), "max_usd": a.max_usd, "billed_usd_upper_bound": round(spent["usd"], 4),
                "prices_sha256": hashlib.sha256(Path(a.prices).read_bytes()).hexdigest(),
                "bank": a.bank or "built-in", "bank_sha256": bank_sha256(bank)}
            manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
            print(f"{language}: pages {manifest['v1']['page_chars']}")
    except BudgetExceeded as e:
        print(f"stopped: {e}; the cache keeps what was paid for", file=sys.stderr)
        return 3
    finally:
        cli.DiskCache = real_cache
    return 0


if __name__ == "__main__":
    sys.exit(main())
