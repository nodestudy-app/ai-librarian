"""E1 on one corpus, every arm with the same providers, in one command and one table.

Runs B first, because C and F take its budget, then F, A, A+, C and D, and writes each report plus `e1.json`,
`e1.md` and `e1.tex` (the same two tables as booktabs rows, for the report to include). A report that exists is
kept, so a stopped run resumes; a report written under other providers or another selector is refused rather
than mixed into the table.

    python scripts/run_e1.py <corpus dir> --out <dir> --embedder <spec> --reranker <spec> --context-model <spec>
        [--selector lexical] [--segmenter oracle] [--checkpoint <dir>] [--cache PATH] [--passages <dir>] [--n-boot 10000]

The comparisons are the two questions of decision 0011 and they are not mixed. At a fixed budget, B against C
and F, which send the tokens B sent. At tolerated quality, B against A+, which sends what it sends, so its row is
read with the tokens beside it (decision 0013). D is listed apart until the authors decide whether it takes B's
budget (decision 0012, question c).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from ai_librarian import cli
from ai_librarian.eval import document_of, paired_bootstrap

ARMS = ("B", "F", "A", "A+", "C", "D")
# fact_rr and fact_set_rr are the readings of decision 0016; the page metrics stay beside them, as recorded before
METRICS = ("fact_rr", "fact_set_rr", "contained_rr", "page_rr", "set_rr")
COMPARISONS = (("B", "C", "orçamento fixo"), ("B", "F", "orçamento fixo"),
               ("B", "A+", "qualidade tolerada, ler com os tokens"), ("B", "D", "orçamentos diferentes (0012, c)"))


def _report_name(arm: str) -> str:
    return "A_plus.json" if arm == "A+" else f"{arm}.json"


def _argv(arm: str, a: argparse.Namespace, report: Path) -> list[str]:
    argv = ["arm", "--arm", arm, "--corpus", str(a.corpus), "--report", str(report)]
    if arm in ("B", "F"):
        argv += ["--selector", a.selector]
    if arm == "B":
        argv += ["--segmenter", a.segmenter] + (["--checkpoint", a.checkpoint] if a.checkpoint else [])
    if arm not in ("B", "F"):
        argv += ["--embedder", a.embedder, "--reranker", a.reranker, "--context-model", a.context_model]
    if a.cache:
        argv += ["--cache", a.cache]
    if a.passages:
        argv += ["--passages", str(a.passages / (_report_name(arm)[:-5] + ".jsonl"))]
    return argv


def _check_same_run(arm: str, report: dict, a: argparse.Namespace) -> None:
    """A kept report has to be the one this command would have written: the selector of B and F, B's segmenter,
    and every provider the arm used (embedder, reranker, context model)."""
    if arm in ("B", "F") and not _selector_matches(a.selector, report.get("selector") or {}):
        raise SystemExit(f"{arm}: the report on disk ran under {report.get('selector')}, not {a.selector}")
    if arm == "B" and report.get("segmenter") != a.segmenter:
        raise SystemExit(f"B: the report on disk ran under {report.get('segmenter')}, not {a.segmenter}")
    providers = report.get("providers") or {}
    for key, asked in (("embedder", a.embedder), ("reranker", a.reranker), ("contextualizer", a.context_model)):
        used = providers.get(key)
        if used and asked not in used:        # an arm that does not use a provider records none
            raise SystemExit(f"{arm}: the report on disk used {used} as {key}, not {asked}")


def _selector_matches(spec: str, described: dict) -> bool:
    """Whether a report's `selector` is what `--selector spec` would have written. The model's revision and the
    question are part of the selector, so another one is another result."""
    name = described.get("name", "")
    kind, _, rest = spec.partition(":")
    if kind == "laya":
        return name == "laya" and described.get("question") == (rest or "noul_answers_en")
    if kind == "ce":
        return name == spec or (spec.count("@") == 0 and name == f"{spec}@main")    # no revision asked: the hub's main
    return name == spec


def _scores(report: dict, metric: str) -> dict[str, float]:
    return {r["item_id"]: float(r[metric]) for r in report["rows"] if r.get(metric) is not None}


def compare(reports: dict[str, dict], seed: int, n_boot: int, unit: str = "document") -> list[dict]:
    """The paired comparisons, with the interval resampling `unit`: "document" (decision 0016) or "item", which is
    how the runs of 2026-11-20 and 2026-11-21 were recorded and what reproduces their tables."""
    if unit not in ("document", "item"):
        raise ValueError(f"unit is document or item, not {unit!r}")
    out = []
    for left, right, reading in COMPARISONS:
        for metric in METRICS:
            a, b = _scores(reports[left], metric), _scores(reports[right], metric)
            ids = [i for i in a if i in b]
            if not ids:
                continue
            # The interval resamples documents (decision 0016); the item-level one is kept beside it for comparison.
            res = paired_bootstrap([a[i] for i in ids], [b[i] for i in ids], seed=seed, n_boot=n_boot,
                                   groups=[document_of(i) for i in ids] if unit == "document" else None)
            by_item = paired_bootstrap([a[i] for i in ids], [b[i] for i in ids], seed=seed, n_boot=n_boot)
            out.append({"a": left, "b": right, "reading": reading, "metric": metric, "n": len(ids),
                        "documents": res.clusters, "difference": round(res.point, 4), "low": round(res.low, 4),
                        "high": round(res.high, 4), "excludes_zero": res.excludes_zero(),
                        "item_low": round(by_item.low, 4), "item_high": round(by_item.high, 4)})
    return out


def table(reports: dict[str, dict], comparisons: list[dict]) -> str:
    keys = ("contained_mrr", "page_mrr", "set_coverage", "set_mrr", "mean_vendi", "mean_sent_tokens")
    lines = ["| braço | " + " | ".join(f"`{k}`" for k in keys) + " |", "|---|" + "---|" * len(keys)]
    for arm in ARMS:
        agg = reports[arm]["aggregate"]
        lines.append(f"| {arm} | " + " | ".join("" if agg.get(k) is None else str(agg[k]) for k in keys) + " |")
    lines += ["", "| comparação | leitura | métrica | n | diferença | IC 95% |", "|---|---|---|---|---|---|"]
    for c in comparisons:
        lines.append(f"| {c['a']} − {c['b']} | {c['reading']} | `{c['metric']}` | {c['n']} | {c['difference']:+.4f} "
                     f"| [{c['low']:+.4f}; {c['high']:+.4f}] |")
    return "\n".join(lines) + "\n"


_TEX_KEYS = ("contained_mrr", "page_mrr", "set_coverage", "set_mrr", "mean_vendi", "mean_sent_tokens")
_TEX_DIGITS = {"mean_sent_tokens": 1}      # tokens are a mean of counts; every other column is a rate or a score


def _tex_escape(text: str) -> str:
    return text.replace("\\", r"\textbackslash{}").replace("_", r"\_").replace("%", r"\%").replace("&", r"\&")


def _tex_number(value, signed: bool = False, digits: int = 4) -> str:
    """A number as the text prints it: a fixed number of decimals, so a column lines up (0,1090 and not 0,109), a
    decimal comma, the minus sign as a minus, no minus on a zero, and nothing for a missing one."""
    if value is None:
        return ""
    value = round(float(value), digits) + 0.0      # + 0.0 turns the -0.0 of a rounded tiny negative into 0.0
    text = f"{value:+.{digits}f}" if signed else f"{value:.{digits}f}"
    return text.replace("-", "$-$").replace(".", ",")


def latex_tables(reports: dict[str, dict], comparisons: list[dict]) -> str:
    """The two tables of `table`, as booktabs rows the report includes, so no number of the text is typed by hand.
    A difference whose interval leaves zero out is in bold, the same reading `excludes_zero` gives in `e1.json`."""
    head = " & ".join(rf"\texttt{{{_tex_escape(k)}}}" for k in _TEX_KEYS)
    rows = [rf"{arm} & " + " & ".join(_tex_number(reports[arm]["aggregate"].get(k), digits=_TEX_DIGITS.get(k, 4))
                                      for k in _TEX_KEYS) + r" \\"
            for arm in ARMS]
    first = "\\begin{tabular}{l" + "r" * len(_TEX_KEYS) + "}\n\\toprule\n" + rf"braço & {head} \\" + "\n\\midrule\n" \
        + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n"
    lines = []
    for c in comparisons:
        diff = _tex_number(c["difference"], signed=True)
        interval = f"[{_tex_number(c['low'], signed=True)}; {_tex_number(c['high'], signed=True)}]"
        if c["excludes_zero"]:
            diff = rf"\textbf{{{diff}}}"
        lines.append(rf"{c['a']} $-$ {c['b']} & {_tex_escape(c['reading'])} & \texttt{{{_tex_escape(c['metric'])}}} "
                     rf"& {c['n']} & {diff} & {interval} \\")
    second = "\\begin{tabular}{llllrl}\n\\toprule\n" + r"comparação & leitura & métrica & $n$ & diferença & IC 95\% \\" \
        + "\n\\midrule\n" + "\n".join(lines) + "\n\\bottomrule\n\\end{tabular}\n"
    return "% generated by scripts/run_e1.py; do not edit by hand\n" + first + "\n" + second


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--embedder", required=True)
    ap.add_argument("--reranker", required=True)
    ap.add_argument("--context-model", required=True)
    ap.add_argument("--selector", default="lexical")
    ap.add_argument("--segmenter", default="oracle")
    ap.add_argument("--checkpoint")
    ap.add_argument("--cache")
    ap.add_argument("--passages", type=Path, help="also write each arm's passages here, for scripts/run_factuality.py")
    ap.add_argument("--seed", type=int, default=20260915)
    ap.add_argument("--n-boot", type=int, default=10_000)
    a = ap.parse_args(argv)
    a.out.mkdir(parents=True, exist_ok=True)
    reports = {}
    for arm in ARMS:
        path = a.out / _report_name(arm)
        if not path.exists():
            code = cli.main(_argv(arm, a, path))
            if code != 0:
                print(f"arm {arm} failed with exit {code}; the reports so far are kept")
                return code
        reports[arm] = json.loads(path.read_text(encoding="utf-8"))
        _check_same_run(arm, reports[arm], a)
    comparisons = compare(reports, a.seed, a.n_boot)
    summary = {"corpus": str(a.corpus), "workload": reports["B"]["workload"], "selector": reports["B"].get("selector"),
               "segmenter": reports["B"].get("segmenter"), "providers": reports["A"].get("providers"),
               "aggregates": {arm: reports[arm]["aggregate"] for arm in ARMS}, "comparisons": comparisons,
               "seed": a.seed, "n_boot": a.n_boot}
    (a.out / "e1.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
    (a.out / "e1.md").write_text(table(reports, comparisons), encoding="utf-8")
    (a.out / "e1.tex").write_text(latex_tables(reports, comparisons), encoding="utf-8")
    print(f"e1: {len(reports)} arms -> {a.out / 'e1.md'}")     # a console may not encode the table's signs
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
