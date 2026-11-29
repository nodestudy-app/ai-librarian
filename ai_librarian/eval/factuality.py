"""Factuality of the answers (item 2b.5, docs/fase-2/factualidade-desenho.md): a generator reads only what an arm sent
and answers; a judge of ANOTHER family compares the answer with the declared fact.

No provider is named here. The generator and the judge are objects with `complete(messages, *, max_tokens) -> str`
(`ChatModel`, `AgyChat`, `CodexChat`, or a fake in a test), wrapped by `Role`, which

  * caches every reply by CONTENT: the role, the model, its revision, the effort, the version of the prompt and the exact
    prompt (so another checkpoint under the same model id, or another prompt, never replays an old reply);
  * counts live calls against a ceiling (a cached reply is free and does not count);
  * keeps the raw reply.

The prompts are those of the consistency filter of decision 0010 (`ANSWER_PROMPT`, `VERDICT_PROMPT`), unchanged: the
rubric is their verdict mapped to a label (`RUBRIC`). A two-axis prompt is a pending decision, not done here.

The deterministic anchor exists only on a template corpus, where each fact is one sentence of its page, word for word:
`sufficient` (the context carries the fact; every fact of a multi-hop) and `answer_has_fact` (the normalised fact sentence is
in the answer). They label the judge's verdicts without a model (`validate_judge`).
"""

from __future__ import annotations

import json
import math
import statistics
from collections import Counter
from pathlib import Path

from ..experiment.budget import approx_tokens
from ..experiment.corpus import load_corpus_documents
from ..experiment.llm_writer import (ANSWER_PROMPT, ANSWER_TOKENS, INSUFFICIENT, VERDICT_PROMPT, VERDICT_TOKENS, VERDICTS,
                                     _first_word, _sha)
from ..retrieval.cache import DiskCache, cache_key
from .analysis import document_of, paired_bootstrap
from .metrics import _plain

# verdict of decision 0010 -> label of the rubric (design, "Rubrica"). The primary score is 1 only for `correto`.
RUBRIC = {"ACCEPT": "correto", "INCOMPLETE": "parcial", "CONTRADICTS": "incorreto", "NOT_DEDUCIBLE": "nao_sustentado",
          INSUFFICIENT: "sem_resposta"}
FAILED = "falha"                       # a technical failure (provider error, cut, unparsable verdict after one retry)
LABELS = ("correto", "parcial", "incorreto", "nao_sustentado", "sem_resposta", FAILED)
READINGS = {                           # name -> score of each label; `falha` is out of every mean
    "principal": {"correto": 1.0},
    "sensibilidade": {"correto": 1.0, "parcial": 0.5},                  # partial credit 0.5
    "sem_sustentacao": {"correto": 1.0, "nao_sustentado": 1.0},         # right even when the text does not support it
}
RETRY_SUFFIX = "\n\nReply with exactly one of these four words and nothing else: " + ", ".join(VERDICTS) + "."
PROMPT_VERSION = _sha("factuality-1", ANSWER_PROMPT, VERDICT_PROMPT, RETRY_SUFFIX, ANSWER_TOKENS, VERDICT_TOKENS, RUBRIC)

# What the design's estimate adds to the context of each call (tokens): instructions, question, header per passage, answer, fact.
ENVELOPE = {"answer_prompt": 65, "verdict_prompt": 170, "question": 30, "header": 12, "answer": 60, "fact": 35}
CONTROLS = ("ideal", "other-topic", "empty")
CONTROL_EXPECTED = {"ideal": "correto", "other-topic": "not correto", "empty": "not correto"}


class CallCeiling(RuntimeError):
    """The live-call ceiling of the run was reached; the cache holds everything done so far."""


class Role:
    """One model in one role (`generator` or `judge`), behind a content cache and a call ceiling."""

    def __init__(self, role: str, chat, *, model: str | None = None, revision: str | None = None, effort: str | None = None,
                 cache: DiskCache | None = None, budget: "Budget | None" = None):
        self.role, self.chat, self.cache, self.budget = role, chat, cache, budget
        self.model = model or getattr(chat, "model", None) or getattr(chat, "name", str(chat))
        self.revision, self.effort = revision, effort or getattr(chat, "effort", None)
        self.live, self.cached = 0, 0

    def key(self, prompt: str, attempt: int) -> str:
        return cache_key("factuality", self.role, self.model, self.revision, self.effort, PROMPT_VERSION, attempt, prompt)

    def ask(self, prompt: str, max_tokens: int, attempt: int = 0) -> str:
        key = self.key(prompt, attempt)
        hit = self.cache.get_json("factuality", key) if self.cache is not None else None
        if hit is not None:
            self.cached += 1
            return hit["content"]
        if self.budget is not None:
            self.budget.spend(self.role)
        content = self.chat.complete([{"role": "user", "content": prompt}], max_tokens=max_tokens)
        self.live += 1
        if self.cache is not None:
            self.cache.put_json("factuality", key, {"content": content})
        return content


class Budget:
    """The ceiling on live calls, over both roles."""

    def __init__(self, max_calls: int | None):
        self.max_calls, self.spent = max_calls, Counter()

    def spend(self, role: str) -> None:
        if self.max_calls is not None and sum(self.spent.values()) >= self.max_calls:
            raise CallCeiling(f"the ceiling of {self.max_calls} live calls was reached")
        self.spent[role] += 1


def _fatal(exc: Exception) -> bool:
    """A quota, authentication or permission failure of a CLI provider stops the run; it is not a failure of one item."""
    from ..experiment.llm_writer import AgyFatalError
    return isinstance(exc, (AgyFatalError, CallCeiling))


def answer(generator: Role, fragment: str, question: str) -> tuple[str | None, str | None]:
    """(raw reply, error). A provider failure is retried once; a fatal one is raised."""
    prompt = ANSWER_PROMPT.format(fragment=fragment, question=question)
    error = None
    for attempt in (0, 1):
        try:
            return generator.ask(prompt, ANSWER_TOKENS, attempt), None
        except Exception as exc:          # a cut, an empty reply, a timeout: counted per arm, never silent
            if _fatal(exc):
                raise
            error = f"{type(exc).__name__}: {exc}"[:300]
    return None, error


def judge(judge_role: Role, fragment: str, question: str, reply: str, reference: str) -> tuple[str, str | None, str | None, int]:
    """(verdict, raw reply, error, attempts); an unparsable verdict is asked again once with a stricter instruction."""
    prompt = VERDICT_PROMPT.format(fragment=fragment, question=question, answer=reply, fact=reference)
    raw, error = None, None
    for attempt in (0, 1):
        try:
            raw = judge_role.ask(prompt + (RETRY_SUFFIX if attempt else ""), VERDICT_TOKENS, attempt)
        except Exception as exc:
            if _fatal(exc):
                raise
            error = f"{type(exc).__name__}: {exc}"[:300]
            continue
        said = _first_word(raw)
        if said in VERDICTS:
            return said, raw, None, attempt + 1
        error = "UNPARSED"
    return "UNPARSED", raw, error, 2


def grade(generator: Role, judge_role: Role, passages: list[dict], item: dict) -> dict:
    """One item read from `passages` (possibly none): the generator answers, and the judge, unless it said INSUFFICIENT."""
    fragment = fragment_of(passages)
    raw_answer, error = answer(generator, fragment, item["question"])
    base = {"item_id": item["id"], "kind": item["kind"], "document": document_of(item["id"]), "raw_answer": raw_answer,
            "raw_verdict": None, "attempts": 0, "error": error}
    if raw_answer is None:
        return {**base, "label": FAILED, "verdict": "GENERATOR_FAILED", "answer": None}
    reply = raw_answer.strip()
    if _first_word(reply) == INSUFFICIENT:
        return {**base, "label": RUBRIC[INSUFFICIENT], "verdict": INSUFFICIENT, "answer": reply}
    verdict, raw, error, attempts = judge(judge_role, fragment, item["question"], reply, item["reference"])
    label = RUBRIC.get(verdict, FAILED)
    return {**base, "label": label, "verdict": verdict, "answer": reply, "raw_verdict": raw, "attempts": attempts,
            "error": error if label == FAILED else None}


def fragment_of(passages: list[dict]) -> str:
    return "\n\n".join(f"## {p.get('file')}, p. {p.get('page')}\n\n{p.get('text') or ''}" for p in passages)


def score(label: str, reading: str = "principal") -> float | None:
    """The score of a label under a reading; None for a failure (it leaves the mean and is counted apart)."""
    return None if label == FAILED else READINGS[reading].get(label, 0.0)


# --- the items and the deterministic anchor ----------------------------------------------------------

def load_items(corpus: Path) -> list[dict]:
    """The questions with the text of their declared facts, in the order of `questions.jsonl`."""
    docs = load_corpus_documents(corpus)
    facts = {f.id: f.text for d in docs for s in d.skeleton.sections for f in s.facts}
    items = []
    for line in (Path(corpus) / "questions.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            q = json.loads(line)
            ids = q["fact_id"].split("+")
            items.append({"id": q["id"], "kind": q.get("kind"), "question": q["question"], "fact_ids": ids,
                          "facts": [facts[i] for i in ids], "reference": " ".join(facts[i] for i in ids),
                          "expect_file": q.get("expect_file"), "expect_pages": list(q.get("expect_pages") or ())})
    return items


def is_template(corpus: Path) -> bool:
    """The anchor holds only where the writer put each fact in its page word for word (decision 0016)."""
    path = Path(corpus) / "manifest.json"
    writer = json.loads(path.read_text(encoding="utf-8")).get("writer") if path.exists() else None
    return str(writer or "template").startswith("template")


def carried(item: dict, passages: list[dict]) -> list[bool]:
    return [any(_plain(f) in _plain(p.get("text") or "") for p in passages) for f in item["facts"]]


def sufficient(item: dict, passages: list[dict]) -> int:
    """1 when the context carries the fact (every fact of a multi-hop question), word for word."""
    return int(all(carried(item, passages)))


def answer_has_fact(item: dict, reply: str | None) -> int:
    return int(bool(reply) and all(_plain(f) in _plain(reply) for f in item["facts"]))


def fact_rr(item: dict, passages: list[dict]) -> float:
    """Reciprocal rank of the first passage carrying a declared fact (0 when none), the template's fact_rr."""
    for i, p in enumerate(passages):
        if any(_plain(f) in _plain(p.get("text") or "") for f in item["facts"]):
            return 1 / (i + 1)
    return 0.0


def annotate(row: dict, item: dict, passages: list[dict], *, anchored: bool, sent_tokens: int | None = None) -> dict:
    row["n_passages"] = len(passages)
    row["sent_tokens"] = sent_tokens if sent_tokens is not None else sum(approx_tokens(p.get("text") or "") for p in passages)
    if anchored:
        row["sufficient"] = sufficient(item, passages)
        row["answer_has_fact"] = answer_has_fact(item, row.get("answer"))
        row["fact_rr"] = round(fact_rr(item, passages), 4)
    return row


# --- the controls -----------------------------------------------------------------------------------

def _pages(corpus: Path) -> tuple[dict, list]:
    """({(file, page number): (topic, text)}, the document files in order) of the corpus."""
    docs = load_corpus_documents(corpus)
    topic_of = {s.id: s.topic for d in docs for s in d.skeleton.sections}
    out = {(d.file, p.number): (topic_of.get(p.section_id), p.text) for d in docs for p in d.pages}
    return out, [d.file for d in docs]


def _passage(file: str, page: int, text: str) -> dict:
    return {"file": file, "page": page, "text": text}


def build_controls(corpus: Path, items: list[dict], which=CONTROLS) -> dict[str, dict[str, list[dict]]]:
    """context name -> item id -> passages. `ideal`: the expected pages; `other-topic` (factual items only): the first page,
    from the document after the item's own and on, whose topic is another and which does not carry the fact; `empty`: nothing
    (the closed book, which measures the model's own knowledge and the echo of a question that holds its fact)."""
    pages, files = _pages(corpus)
    out: dict[str, dict[str, list[dict]]] = {}
    if "ideal" in which:
        out["ideal"] = {it["id"]: [_passage(it["expect_file"], n, pages[(it["expect_file"], n)][1])
                                   for n in it["expect_pages"]] for it in items}
    if "other-topic" in which:
        ctx = {}
        for it in items:
            if it["kind"] != "factual":
                continue
            own = pages[(it["expect_file"], it["expect_pages"][0])][0]
            start = files.index(it["expect_file"])
            for f in files[start:] + files[:start]:
                found = next(((k, topic, text) for (file, k), (topic, text) in pages.items()
                              if file == f and topic != own and not all(carried(it, [{"text": text}]))), None)
                if found:
                    ctx[it["id"]] = [_passage(f, found[0], found[2])]
                    break
        out["other-topic"] = ctx
    if "empty" in which:
        out["empty"] = {it["id"]: [] for it in items}
    return out


# --- estimate ---------------------------------------------------------------------------------------

def estimate_context(n_items: int, mean_tokens: float, mean_passages: float) -> dict:
    """Upper bound for one context: two calls an item (the judge is skipped when the generator says INSUFFICIENT)."""
    e = ENVELOPE
    frag = mean_tokens + e["header"] * mean_passages
    gen_in = e["answer_prompt"] + e["question"] + frag
    judge_in = e["verdict_prompt"] + e["question"] + e["answer"] + e["fact"] + frag
    return {"items": n_items, "max_calls": 2 * n_items, "input_tokens": round(n_items * (gen_in + judge_in)),
            "mean_sent_tokens": round(mean_tokens, 1)}


def estimate(contexts: dict[str, dict[str, list[dict]]], items: list[dict]) -> dict:
    by_id = {it["id"]: it for it in items}
    out = {}
    for name, ctx in contexts.items():
        toks = [sum(approx_tokens(p.get("text") or "") for p in ps) for ps in ctx.values()]
        out[name] = estimate_context(len(ctx), statistics.fmean(toks) if toks else 0.0,
                                     statistics.fmean(len(ps) for ps in ctx.values()) if ctx else 0.0)
        assert all(i in by_id for i in ctx)
    out["total"] = {"max_calls": sum(v["max_calls"] for v in out.values()),
                    "input_tokens": sum(v["input_tokens"] for v in out.values())}
    return out


# --- statistics -------------------------------------------------------------------------------------

def wilson(k: int, n: int, z: float = 1.96) -> tuple[float, float]:
    if n == 0:
        return (0.0, 1.0)
    p = k / n
    d = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / d
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (max(0.0, centre - half), min(1.0, centre + half))


def _rate(k: int, n: int) -> dict:
    lo, hi = wilson(k, n)
    return {"k": k, "n": n, "rate": round(k / n, 4) if n else None, "low": round(lo, 4), "high": round(hi, 4)}


def judge_errors(rows: list[dict]) -> dict:
    """The judge against the anchor, over rows of one context. `false_accept`: no sufficient context and yet `correto`.
    `false_reject`: sufficient context and the answer holds the fact, and yet not `correto`. Rows the judge never saw
    (INSUFFICIENT, failures) are left out of `judge_*` and kept in the pipeline rate."""
    rows = [r for r in rows if "sufficient" in r and r["label"] != FAILED]
    judged = [r for r in rows if r["verdict"] != INSUFFICIENT]
    no_ctx = [r for r in rows if not r["sufficient"]]
    full = [r for r in judged if r["sufficient"] and r["answer_has_fact"]]
    fa = sum(r["label"] == "correto" for r in no_ctx)
    fr = sum(r["label"] != "correto" for r in full)
    confusion: dict[str, dict[str, int]] = {}
    for r in rows:
        cls = "contexto_insuficiente" if not r["sufficient"] else ("suficiente_com_fato" if r["answer_has_fact"] else "suficiente_sem_fato")
        confusion.setdefault(cls, {}).setdefault(r["label"], 0)
        confusion[cls][r["label"]] += 1
    judged_no_ctx = [r for r in judged if not r["sufficient"]]
    wrong = sum(r["label"] == "correto" for r in judged_no_ctx) + fr
    return {"false_accept_pipeline": _rate(fa, len(no_ctx)),
            "false_accept_judge": _rate(sum(r["label"] == "correto" for r in judged_no_ctx), len(judged_no_ctx)),
            "false_reject": _rate(fr, len(full)),
            "concordance": _rate(len(full) - fr, len(full)),
            "judge_error": _rate(wrong, len(judged_no_ctx) + len(full)),
            "confusion": {k: dict(sorted(v.items())) for k, v in sorted(confusion.items())}}


# The criterion the design PROPOSES (the user fixes it before the real run; these are not decided).
CRITERION = {"false_accept_max": 0.02, "false_accept_upper": 0.05, "concordance_min": 0.95, "arm_error_spread_max": 0.02}


def validate_judge(rows_by_context: dict[str, list[dict]], arms: list[str]) -> dict:
    """The judge's errors in total and per context, and the proposed criterion (a template corpus only)."""
    per = {c: judge_errors(rs) for c, rs in rows_by_context.items() if any("sufficient" in r for r in rs)}
    if not per:
        return {}
    all_rows = [r for rs in rows_by_context.values() for r in rs]
    total = judge_errors(all_rows)
    arm_err = [per[a]["judge_error"]["rate"] for a in arms if a in per and per[a]["judge_error"]["rate"] is not None]
    spread = round(max(arm_err) - min(arm_err), 4) if len(arm_err) > 1 else None
    fa, co = total["false_accept_pipeline"], total["concordance"]
    checks = {"false_accept": fa["rate"] is not None and fa["rate"] <= CRITERION["false_accept_max"]
                              and fa["high"] < CRITERION["false_accept_upper"],
              "concordance": co["rate"] is not None and co["rate"] >= CRITERION["concordance_min"],
              "arm_spread": spread is None or spread < CRITERION["arm_error_spread_max"]}
    return {"criterion_proposed": CRITERION, "total": total, "per_context": per, "arm_error_spread": spread,
            "checks": checks, "passes": all(checks.values())}


def summary(rows: list[dict]) -> dict:
    """One context: the labels, the failures counted apart, and the score under each reading (failures out of the mean)."""
    ok = [r for r in rows if r["label"] != FAILED]
    out = {"n": len(rows), "n_scored": len(ok), "failures": len(rows) - len(ok),
           "labels": dict(sorted(Counter(r["label"] for r in rows).items())),
           "mean_sent_tokens": round(statistics.fmean(r["sent_tokens"] for r in rows), 1) if rows else None}
    for reading in READINGS:
        out[reading] = round(statistics.fmean(score(r["label"], reading) for r in ok), 4) if ok else None
    for kind in ("factual", "multi_hop"):
        part = [r for r in ok if r["kind"] == kind]
        out[f"principal_{kind}"] = round(statistics.fmean(score(r["label"]) for r in part), 4) if part else None
        out[f"n_{kind}"] = sum(r["kind"] == kind for r in rows)
    return out


def compare(rows: dict[str, list[dict]], pairs, *, seed: int, n_boot: int, margin: float) -> list[dict]:
    """Paired differences by item, for each (left, right, reading name), over all items and factual / multi-hop apart, under
    every reading of `READINGS`. `low`/`high`: the 95% interval resampling DOCUMENTS (decision 0016); `q_low`/`q_high`
    beside them resample questions. An item that failed in either arm is out of that pair and counted in `dropped`."""
    out = []
    for left, right, note in pairs:
        if left not in rows or right not in rows:
            continue
        a = {r["item_id"]: r for r in rows[left]}
        b = {r["item_id"]: r for r in rows[right]}
        for subset in ("all", "factual", "multi_hop"):
            ids = [i for i in a if i in b and (subset == "all" or a[i]["kind"] == subset)]
            ok = [i for i in ids if a[i]["label"] != FAILED and b[i]["label"] != FAILED]
            if not ok:
                continue
            groups = [document_of(i) for i in ok]
            for reading in READINGS:
                x = [score(a[i]["label"], reading) for i in ok]
                y = [score(b[i]["label"], reading) for i in ok]
                by_doc = paired_bootstrap(x, y, seed=seed, n_boot=n_boot, groups=groups)
                by_q = paired_bootstrap(x, y, seed=seed, n_boot=n_boot)
                row = {"a": left, "b": right, "note": note, "subset": subset, "reading": reading, "n": len(ok),
                       "documents": by_doc.clusters, "dropped": len(ids) - len(ok), "difference": round(by_doc.point, 4),
                       "low": round(by_doc.low, 4), "high": round(by_doc.high, 4),
                       "q_low": round(by_q.low, 4), "q_high": round(by_q.high, 4)}
                if right == "A+" and subset == "all" and reading == "principal":
                    row["margin"] = margin
                    row["within_margin"] = by_doc.low > -margin
                out.append(row)
    return out


def _band(rr: float) -> str:
    return "1" if rr >= 1 else "1/2" if rr >= 0.5 else "1/3" if rr >= 1 / 3 - 1e-9 else "<=1/4" if rr > 0 else "0"


def by_position(rows: list[dict]) -> dict:
    """DESCRIPTIVE (design, corte 1): P(correto) by band of `fact_rr`, factual items, failures out."""
    out = {}
    for name in ("1", "1/2", "1/3", "<=1/4", "0"):
        part = [r for r in rows if r["kind"] == "factual" and r["label"] != FAILED and "fact_rr" in r
                and _band(r["fact_rr"]) == name]
        out[name] = {"n": len(part), "correto": round(statistics.fmean(r["label"] == "correto" for r in part), 4) if part else None}
    return out


def decompose(left: list[dict], right: list[dict]) -> dict:
    """DESCRIPTIVE (design, corte 3): the mean difference of `principal` split into the items where only one arm delivers the
    fact (delivery) and those where both do (position and dilution, the blind spot of decision 0013)."""
    a = {r["item_id"]: r for r in left}
    b = {r["item_id"]: r for r in right}
    ids = [i for i in a if i in b and a[i]["label"] != FAILED and b[i]["label"] != FAILED and "sufficient" in a[i]]
    n = len(ids) or 1
    parts = {"only_left": 0.0, "only_right": 0.0, "both": 0.0, "neither": 0.0}
    counts = dict.fromkeys(parts, 0)
    for i in ids:
        key = ("both" if a[i]["sufficient"] and b[i]["sufficient"] else "only_left" if a[i]["sufficient"]
               else "only_right" if b[i]["sufficient"] else "neither")
        parts[key] += (score(a[i]["label"]) - score(b[i]["label"])) / n
        counts[key] += 1
    return {"n": len(ids), "contribution": {k: round(v, 4) for k, v in parts.items()}, "items": counts}
