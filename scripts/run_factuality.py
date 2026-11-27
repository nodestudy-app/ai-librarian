"""The factuality half of E1 (decision 0011, decision 0012 question d): does the generator, reading only what
an arm sends, answer the question with the declared fact?

Each arm's passages come from `arm --passages <arm>.jsonl`, in the directory given. For each item the answerer
reads only those passages and answers; the judge, the same prompts as the consistency filter of decision 0010
(`_judge`), compares that answer with the declared fact of the question (both facts for a multi-hop one). An item
scores 1 when the verdict is ACCEPT and 0 otherwise, INSUFFICIENT included.

    python scripts/run_factuality.py <corpus dir> --passages <dir> --out <dir> --model <id>
        [--base-url URL] [--key-env OPENAI_API_KEY] [--effort E] [--seed S] [--cache PATH] [--margin 0.02]

The hypothesis of E1 at tolerated quality is that B loses at most 2 percentage points of factuality against A+
while sending fewer tokens. It holds when the lower end of the 95% interval of B − A+ is above −margin. The
comparisons at fixed budget (B − C, B − F) are reported beside it. On a template corpus each fact is one sentence
of the page, so the number reads mostly as "did the fact reach the context", not as the quality of the prose.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
from pathlib import Path

from ai_librarian.cli import _code_commit
from ai_librarian.eval import document_of, paired_bootstrap
from ai_librarian.experiment.corpus import load_corpus_documents
from ai_librarian.experiment.llm_writer import ChatModel, _judge
from ai_librarian.retrieval.cache import DiskCache

ARMS = ("B", "F", "A", "A+", "C", "D")
COMPARISONS = (("B", "A+", "qualidade tolerada"), ("B", "C", "orçamento fixo"), ("B", "F", "orçamento fixo"))
# What every report of this repository names about the corpus it read (README.md, Reproducibility): the same keys `arm` copies
# from the corpus manifest into its own report.
WORKLOAD_KEYS = ("seed", "n", "writer", "bank_sha256", "density", "language")


def workload(corpus: Path) -> dict:
    path = corpus / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {"corpus": str(corpus), **{k: manifest[k] for k in WORKLOAD_KEYS if k in manifest}}


def _file_name(arm: str) -> str:
    return "A_plus.jsonl" if arm == "A+" else f"{arm}.jsonl"


def load_passages(path: Path) -> dict[str, list[dict]]:
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            out[d["item_id"]] = d["passages"]
    return out


def load_items(corpus: Path) -> list[dict]:
    """The questions with the text of their declared facts, in the order of `questions.jsonl`."""
    facts = {f.id: f.text for d in load_corpus_documents(corpus) for s in d.skeleton.sections for f in s.facts}
    items = []
    for line in (corpus / "questions.jsonl").read_text(encoding="utf-8").splitlines():
        if line.strip():
            q = json.loads(line)
            items.append({"id": q["id"], "kind": q.get("kind"), "question": q["question"],
                          "reference": " ".join(facts[i] for i in q["fact_id"].split("+"))})
    return items


def fragment(passages: list[dict]) -> str:
    return "\n\n".join(f"## {p.get('file')}, p. {p.get('page')}\n\n{p.get('text') or ''}" for p in passages)


def score_arm(chat, items: list[dict], passages: dict[str, list[dict]], workers: int = 1) -> list[dict]:
    for it in items:
        if passages.get(it["id"]) is None:
            raise SystemExit(f"no passages for {it['id']}: rerun the arm with --passages")

    def one(it: dict) -> dict:
        sent = passages[it["id"]]
        answer, verdict = _judge(chat, fragment(sent), it["question"], it["reference"])
        return {"item_id": it["id"], "kind": it["kind"], "verdict": verdict, "factual": int(verdict == "ACCEPT"),
                "sent_words": sum(len((p.get("text") or "").split()) for p in sent), "answer": answer}

    if workers <= 1:
        return [one(it) for it in items]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=workers) as pool:       # results come back in item order
        return list(pool.map(one, items))


def compare(rows: dict[str, list[dict]], *, seed: int, n_boot: int, margin: float) -> list[dict]:
    out = []
    for left, right, reading in COMPARISONS:
        if left not in rows or right not in rows:
            continue
        a = {r["item_id"]: r["factual"] for r in rows[left]}
        b = {r["item_id"]: r["factual"] for r in rows[right]}
        ids = [i for i in a if i in b]
        # documents are the resampling unit (decision 0016); the item-level interval is kept beside it
        res = paired_bootstrap([a[i] for i in ids], [b[i] for i in ids], seed=seed, n_boot=n_boot,
                               groups=[document_of(i) for i in ids])
        by_item = paired_bootstrap([a[i] for i in ids], [b[i] for i in ids], seed=seed, n_boot=n_boot)
        row = {"a": left, "b": right, "reading": reading, "n": len(ids), "unit": "document",
               "documents": len({document_of(i) for i in ids}), "difference": round(res.point, 4),
               "low": round(res.low, 4), "high": round(res.high, 4),
               "by_item": {"low": round(by_item.low, 4), "high": round(by_item.high, 4)}}
        if right == "A+":
            row["within_margin"] = res.low > -margin
        out.append(row)
    return out


def summary(rows: dict[str, list[dict]]) -> dict[str, dict]:
    out = {}
    for arm, rs in rows.items():
        verdicts: dict[str, int] = {}
        for r in rs:
            verdicts[r["verdict"]] = verdicts.get(r["verdict"], 0) + 1
        out[arm] = {"n": len(rs), "factuality": round(statistics.fmean(r["factual"] for r in rs), 4),
                    "mean_sent_words": round(statistics.fmean(r["sent_words"] for r in rs), 1),
                    "verdicts": dict(sorted(verdicts.items()))}
    if "A+" in out and "B" in out and out["B"]["mean_sent_words"]:
        out["B"]["compression_vs_A+"] = round(out["A+"]["mean_sent_words"] / out["B"]["mean_sent_words"], 2)
    return out


def table(agg: dict[str, dict], comparisons: list[dict], margin: float) -> str:
    lines = ["| braço | n | factualidade | palavras enviadas | veredictos |", "|---|---|---|---|---|"]
    for arm in ARMS:
        if arm in agg:
            g = agg[arm]
            v = ", ".join(f"{k} {n}" for k, n in g["verdicts"].items())
            lines.append(f"| {arm} | {g['n']} | {g['factuality']:.4f} | {g['mean_sent_words']} | {v} |")
    lines += ["", "| comparação | leitura | n | diferença | IC 95% | dentro da margem |", "|---|---|---|---|---|---|"]
    for c in comparisons:
        within = "" if "within_margin" not in c else ("sim" if c["within_margin"] else "não")
        lines.append(f"| {c['a']} − {c['b']} | {c['reading']} | {c['n']} | {c['difference']:+.4f} "
                     f"| [{c['low']:+.4f}; {c['high']:+.4f}] | {within} |")
    if "compression_vs_A+" in agg.get("B", {}):
        lines += ["", f"A+ envia {agg['B']['compression_vs_A+']} vezes as palavras de B; a margem é {margin:.2f}."]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("corpus", type=Path)
    p.add_argument("--passages", type=Path, required=True, help="the directory with <arm>.jsonl from arm --passages")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--model", required=True, help="the answerer and judge; part of the result, so no default")
    p.add_argument("--base-url"); p.add_argument("--key-env", default="OPENAI_API_KEY")
    p.add_argument("--token-field", default="max_completion_tokens")
    p.add_argument("--effort"); p.add_argument("--seed", type=int)
    p.add_argument("--cache", default="runs/cache/factuality.sqlite3"); p.add_argument("--no-cache", action="store_true")
    p.add_argument("--arms", default=",".join(ARMS))
    p.add_argument("--workers", type=int, default=1, help="questions judged at once (the result does not depend on it)")
    p.add_argument("--margin", type=float, default=0.02)
    p.add_argument("--boot-seed", type=int, default=20260915); p.add_argument("--n-boot", type=int, default=10000)
    a = p.parse_args(argv)
    chat = ChatModel(a.model, base_url=a.base_url, api_key_env=a.key_env, token_field=a.token_field,
                     seed=a.seed, effort=a.effort, cache=None if a.no_cache else DiskCache(a.cache))
    return run(a, chat)


def run(a: argparse.Namespace, chat) -> int:
    items = load_items(a.corpus)
    rows, scored = {}, {}
    for arm in [x.strip() for x in a.arms.split(",") if x.strip()]:
        path = a.passages / _file_name(arm)
        if not path.exists():
            print(f"{arm}: {path} not found, skipped")
            continue
        rows[arm] = score_arm(chat, items, load_passages(path), workers=getattr(a, "workers", 1))
        # the same sha256 the arm's report records under `passages`, which ties this score to that run
        scored[arm] = hashlib.sha256(path.read_bytes()).hexdigest()
    agg = summary(rows)
    comparisons = compare(rows, seed=a.boot_seed, n_boot=a.n_boot, margin=a.margin)
    a.out.mkdir(parents=True, exist_ok=True)
    result = {"model": getattr(chat, "name", str(chat)), "model_seed": getattr(a, "seed", None),
              "workload": workload(a.corpus), "code_commit": _code_commit(), "passages": scored,
              "margin": a.margin, "boot_seed": a.boot_seed, "n_boot": a.n_boot, "aggregates": agg,
              "comparisons": comparisons}
    (a.out / "factuality.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    (a.out / "factuality_rows.jsonl").write_text(
        "\n".join(json.dumps({"arm": arm, **r}, ensure_ascii=False) for arm, rs in rows.items() for r in rs) + "\n",
        encoding="utf-8")
    md = table(agg, comparisons, a.margin)
    (a.out / "factuality.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
