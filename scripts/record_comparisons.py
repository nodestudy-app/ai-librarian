"""The paired retrieval comparisons of E2 and of the satellite selector, written as one JSON line each.

    python scripts/record_comparisons.py <results dir> [--out <results dir>/e2/comparisons.jsonl] [--n-boot 10000]

`<results dir>` has the layout of `experiment/results/<run>/`: `e1/B.json` (arm B under the oracle with the lexical
selector), `e2_budget/{B,F,C}_{s0,s1,s2}.json` (B under each segmenter, with F and C at the tokens that B sent) and
`e1_laya/{B,F,C}.json` (B, F and C with the satellite as selector). It reads them and writes what
`python -m ai_librarian analyze --report A --against B --metric M` prints for each pair, one row per pair and metric,
with the pair in `label` (the same labels `scripts/report_tables.py` looks up). A pair whose reports do not score the
same items in the same order is refused, as `analyze` refuses it, and a report that is missing is named, not skipped.
The AUROC differences between signals are a segmentation measure and come from `satellite compare`, not from here.

`fact_hit` is the delivered reading of decision 0016: 1 when the first trecho that carries the fact exists at all
(`fact_rr` above zero), 0 when none of the sent text carries it, with no credit for how early it comes. It is derived
from `fact_rr`, so a report from before the fact metrics has none and its rows are left out, and it is also recorded for
the oracle pairs (B against C and F at the tokens of E1's run), which the rank metrics read from `e1/e1.json`.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

SEED = 20260915
DELIVERED = "fact_hit"                   # fact_rr above zero: the fact reached the reader, whatever its position
UNDER_ORACLE_E1 = "arm B against C and F under the oracle"
UNDER_ORACLE = "arm B under a satellite against arm B under the oracle"
AT_BUDGET = "arm B against C and F at B's own budget"
SELECTOR = "arm B with the satellite as selector, against C and F at B's budget and against B with the lexical selector"


def pairs(root: Path) -> list[tuple[str, str, str, Path, Path, tuple[str, ...]]]:
    """(kind, a name, b name, a report, b report, metrics) in the order the report lists them."""
    out = []
    for s in ("s0", "s1", "s2"):
        out.append((UNDER_ORACLE, f"B_{s}", "B_oracle", root / "e2_budget" / f"B_{s}.json", root / "e1" / "B.json",
                    ("fact_rr", "fact_set_rr", "contained_rr", "set_rr", DELIVERED)))
    for s in ("s0", "s1", "s2"):
        for other in ("C", "F"):
            out.append((AT_BUDGET, f"B_{s}", f"{other}_{s}", root / "e2_budget" / f"B_{s}.json",
                        root / "e2_budget" / f"{other}_{s}.json",
                        ("fact_rr", "fact_set_rr", "contained_rr", "set_rr", DELIVERED)))
    for other in ("C", "F"):
        out.append((SELECTOR, "B_laya", f"{other}_laya", root / "e1_laya" / "B.json", root / "e1_laya" / f"{other}.json",
                    ("fact_rr", "fact_set_rr", "contained_rr", "page_rr", "set_rr", DELIVERED)))
    out.append((SELECTOR, "B_laya", "B_lexical", root / "e1_laya" / "B.json", root / "e1" / "B.json",
                ("fact_rr", "fact_set_rr", "contained_rr", "set_rr", DELIVERED)))
    for other in ("F", "C"):
        out.append((UNDER_ORACLE_E1, "B_oracle", f"{other}_oracle", root / "e1" / "B.json", root / "e1" / f"{other}.json",
                    (DELIVERED,)))
    return out


def scores(path: Path, metric: str) -> tuple[list[str], list[float]]:
    """(item ids, scores) of the items that carry `metric`; `fact_hit` is read from `fact_rr` (1 when it is above zero)."""
    source = "fact_rr" if metric == DELIVERED else metric
    rows = [r for r in json.loads(path.read_text(encoding="utf-8"))["rows"] if r.get(source) is not None]
    return [r["item_id"] for r in rows], [(1.0 if float(r[source]) > 0 else 0.0) if metric == DELIVERED else float(r[source])
                                           for r in rows]


def record(root: Path, n_boot: int = 10_000, seed: int = SEED, unit: str = "document") -> list[dict]:
    """The comparisons of the results under `root`. `unit` is the bootstrap's resampling unit: "document" (decision
    0016), or "item", the way the runs of 2026-11-20 and 2026-11-21 were recorded."""
    from ai_librarian.eval import document_of, paired_bootstrap

    missing = sorted({str(p) for _, _, _, a, b, _ in pairs(root) for p in (a, b) if not p.is_file()})
    if missing:
        raise FileNotFoundError(f"{len(missing)} report(s) missing under {root}: {missing[:3]}")
    rows = []
    for kind, a_name, b_name, a_path, b_path, metrics in pairs(root):
        for metric in metrics:
            ids_a, sa = scores(a_path, metric)
            ids_b, sb = scores(b_path, metric)
            if not ids_a and not ids_b:     # a metric neither report carries (the fact metrics, before decision 0016)
                continue
            if ids_a != ids_b:
                raise ValueError(f"{a_name} and {b_name} do not score the same items in the same order on {metric}")
            # Documents are the resampling unit (decision 0016); the item-level interval is kept beside it.
            res = paired_bootstrap(sa, sb, seed=seed, n_boot=n_boot,
                                   groups=[document_of(i) for i in ids_a] if unit == "document" else None)
            row = {"kind": kind, "label": f"ANALYZE {a_name} vs {b_name} {metric}", "metric": metric,
                   "difference": res.as_dict(), "excludes_zero": res.excludes_zero()}
            if unit == "document":
                by_item = paired_bootstrap(sa, sb, seed=seed, n_boot=n_boot)
                row["by_item"] = {"low": by_item.low, "high": by_item.high}
            rows.append(row)
    return rows


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results", type=Path)
    ap.add_argument("--out", type=Path)
    ap.add_argument("--n-boot", type=int, default=10_000)
    ap.add_argument("--unit", choices=("document", "item"), default="document",
                    help="the resampling unit (decision 0016); item reproduces the runs of 2026-11-20 and 2026-11-21")
    a = ap.parse_args(argv)
    rows = record(a.results, n_boot=a.n_boot, unit=a.unit)
    out = a.out or a.results / "e2" / "comparisons.jsonl"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
    print(f"{len(rows)} comparisons -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
