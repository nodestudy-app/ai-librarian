"""The smallest detectable effect of the phase 2a comparisons, from the per-document variance of the recorded runs.

    python scripts/power_2a.py [<results dir> ...] [--sizes 40 80 120 200] [--json PATH]

With no argument it reads the two corpora of 2026-11-27 whose documents are independent of each other
(`2026-11-27-corpus-regra-multi-hop`, c2, and `2026-11-27-corpus-segunda-semente`, c3); c1 has the same documents as
c2 and is left out of the pooled estimate, though it can be named on the command line.

For every pair of the pre-registration (B against C and against F, under the oracle with the lexical selector, under
S0, S1 and S2 with the lexical selector, and under the oracle with the satellite as selector) and every metric
(`fact_rr`, `fact_set_rr`, `contained_rr`, `fact_hit`), it reads the per-item rows of the two reports, sums the
differences per document and estimates the standard error of the mean difference as the cluster bootstrap of
decision 0016 sees it: the mean is a ratio (sum of differences over number of items in the resampled documents), so
its variance is the linearised one,

    SE^2 = J/(J-1) * sum_j (T_j - theta * n_j)^2 / (sum_j n_j)^2

with T_j the sum of the differences of document j, n_j its number of items and J the number of documents that have
items for that metric. The per-document variance scales as 1/J, so with N documents in the corpus the standard
error is SE * sqrt(J / (p * N)), where p = J / documents is the share of documents that carry the metric (below 1
only for `fact_set_rr`, whose items exist only where a multi-hop question was made).

The smallest detectable effect at 80% power and two-sided alpha is (z_{1-alpha/2} + z_{0.8}) * SE_N. It is printed for
alpha 0.05 and for alpha 0.05/16 (Bonferroni over the sixteen confirmatory cells, the worst case of Holm). The
recorded 95% half-width ((high - low) / 2 of `e2/comparisons.jsonl` or `e1/e1.json`) is printed beside
1.96 * SE as a check that the linearised error reads the same as the bootstrap. A second table adds the
between-corpus variance of the corpora read (method of moments, floored at zero) as if the N documents came in N / 40
catalogues of 40, which is what the document bootstrap alone does not see: every arm retrieves from the whole corpus,
so the other documents of a catalogue are part of each item's difficulty. Nothing is resampled here, nothing is run,
and only the stdlib is used.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "experiment" / "results"
DEFAULT_DIRS = ("2026-11-27-corpus-regra-multi-hop", "2026-11-27-corpus-segunda-semente")
METRICS = ("fact_rr", "fact_set_rr", "contained_rr", "fact_hit")
CONFIRMATORY_CELLS = 16                  # B-C and B-F x {oracle, S0, S1, S2} x {lexical, satellite selector}
CATALOGUE = 40                           # documents per corpus: N documents are N / 40 catalogues of the same size
Z = NormalDist().inv_cdf


def pairs(root: Path) -> list[tuple[str, str, Path, Path]]:
    """(cell, control, B report, control report) for the cells recorded so far."""
    out = []
    for other in ("C", "F"):
        out.append(("oracle/lexical", other, root / "e1" / "B.json", root / "e1" / f"{other}.json"))
    for s in ("s0", "s1", "s2"):
        for other in ("C", "F"):
            out.append((f"{s}/lexical", other, root / "e2_budget" / f"B_{s}.json",
                        root / "e2_budget" / f"{other}_{s}.json"))
    for other in ("C", "F"):
        out.append(("oracle/satellite", other, root / "e1_laya" / "B.json", root / "e1_laya" / f"{other}.json"))
    return out


def per_item(path: Path, metric: str) -> dict[str, float]:
    source = "fact_rr" if metric == "fact_hit" else metric
    out = {}
    for r in json.loads(path.read_text(encoding="utf-8"))["rows"]:
        v = r.get(source)
        if v is None:
            continue
        out[r["item_id"]] = (1.0 if float(v) > 0 else 0.0) if metric == "fact_hit" else float(v)
    return out


def document_of(item_id: str) -> str:
    return item_id.split(":", 1)[0]


def documents_in(path: Path) -> int:
    return len({document_of(r["item_id"]) for r in json.loads(path.read_text(encoding="utf-8"))["rows"]})


def clusters(a: dict[str, float], b: dict[str, float]) -> dict[str, tuple[float, int]]:
    if list(a) != list(b):
        raise ValueError("the two reports do not score the same items in the same order")
    by_doc: dict[str, list[float]] = {}
    for item in a:
        by_doc.setdefault(document_of(item), []).append(a[item] - b[item])
    return {d: (sum(v), len(v)) for d, v in by_doc.items()}


def linearised(cl: dict[str, tuple[float, int]]) -> tuple[float, float, int, float]:
    """(theta, SE, J, mean items per document) of the ratio mean over the documents in `cl`."""
    t = [x for x, _ in cl.values()]
    n = [k for _, k in cl.values()]
    j, total = len(cl), sum(n)
    theta = sum(t) / total
    resid = sum((tj - theta * nj) ** 2 for tj, nj in zip(t, n))
    se = math.sqrt(j / (j - 1) * resid) / total if j > 1 else float("nan")
    return theta, se, j, total / j


def recorded_half_width(root: Path, cell: str, other: str, metric: str) -> float | None:
    if cell == "oracle/lexical":
        if metric == "fact_hit":
            label = f"ANALYZE B_oracle vs {other}_oracle fact_hit"
        else:
            e1 = json.loads((root / "e1" / "e1.json").read_text(encoding="utf-8"))
            for c in e1.get("comparisons", []):
                if c["a"] == "B" and c["b"] == other and c["metric"] == metric:
                    return (c["high"] - c["low"]) / 2
            return None
    elif cell == "oracle/satellite":
        label = f"ANALYZE B_laya vs {other}_laya {metric}"
    else:
        s = cell.split("/")[0]
        label = f"ANALYZE B_{s} vs {other}_{s} {metric}"
    path = root / "e2" / "comparisons.jsonl"
    if not path.is_file():
        return None
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if row["label"] == label:
            return (row["difference"]["high"] - row["difference"]["low"]) / 2
    return None


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("results", nargs="*", type=Path)
    ap.add_argument("--sizes", nargs="+", type=int, default=[40, 80, 120, 200])
    ap.add_argument("--power", type=float, default=0.8)
    ap.add_argument("--json", type=Path, help="also write every row as JSON")
    a = ap.parse_args(argv)
    dirs = a.results or [RESULTS / d for d in DEFAULT_DIRS]
    k_single = Z(0.975) + Z(a.power)
    k_multi = Z(1 - 0.025 / CONFIRMATORY_CELLS) + Z(a.power)

    rows = []
    for cell, other, pa, pb in pairs(dirs[0]):
        for metric in METRICS:
            pooled: dict[str, tuple[float, int]] = {}
            n_docs = 0
            per_corpus = []
            for root in dirs:
                ra, rb = root / pa.relative_to(dirs[0]), root / pb.relative_to(dirs[0])
                cl = clusters(per_item(ra, metric), per_item(rb, metric))
                if len(cl) < 2:
                    continue
                docs = documents_in(ra)
                n_docs += docs
                theta, se, j, _ = linearised(cl)
                per_corpus.append({"corpus": root.name, "theta": theta, "se": se, "J": j, "documents": docs,
                                   "recorded_half_width": recorded_half_width(root, cell, other, metric)})
                pooled.update({f"{root.name}/{d}": v for d, v in cl.items()})
            theta, se, j, mean_items = linearised(pooled)
            share = j / n_docs
            sd_doc = se * math.sqrt(j)            # per-document SD of the mean difference, in items-weighted units
            mde = {n: k_single * sd_doc / math.sqrt(share * n) for n in a.sizes}
            mde_multi = {n: k_multi * sd_doc / math.sqrt(share * n) for n in a.sizes}
            het = None
            if len(per_corpus) == 2:
                c0, c1 = per_corpus
                het = (c0["theta"] - c1["theta"]) / math.sqrt(c0["se"] ** 2 + c1["se"] ** 2)
            # Between-corpus variance by the method of moments (observed spread of the corpus means minus what the
            # within-corpus errors explain), floored at zero. With two corpora it is a rough number, not an estimate
            # to rely on; it is here to show how much the MDE moves if catalogues of 40 documents differ.
            tau2 = 0.0
            if len(per_corpus) >= 2:
                thetas = [c["theta"] for c in per_corpus]
                mean_t = sum(thetas) / len(thetas)
                spread = sum((t - mean_t) ** 2 for t in thetas) / (len(thetas) - 1)
                tau2 = max(0.0, spread - sum(c["se"] ** 2 for c in per_corpus) / len(per_corpus))
            mde_re = {n: k_single * math.sqrt(sd_doc ** 2 / (share * n) + tau2 / (n / CATALOGUE)) for n in a.sizes}
            rows.append({"cell": cell, "control": other, "metric": metric, "theta": theta, "se_pooled": se,
                         "documents": n_docs, "J": j, "share": share, "items_per_document": mean_items,
                         "sd_document": sd_doc, "mde": mde, "mde_bonferroni16": mde_multi,
                         "between_corpora_z": het, "tau2": tau2, "mde_with_corpus_variance": mde_re,
                         "per_corpus": per_corpus})

    print(f"corpora: {', '.join(d.name for d in dirs)}; 80% power, two-sided alpha 0.05 "
          f"(and 0.05/{CONFIRMATORY_CELLS} in brackets); MDE by number of documents")
    head = "| cell | B - | metric | diff (pooled) | 1.96 SE vs recorded half-width per corpus | z c2-c3 | " + \
        " | ".join(f"MDE N={n}" for n in a.sizes) + " |"
    print(head)
    print("|" + "---|" * (6 + len(a.sizes)))
    for r in rows:
        chk = "; ".join(f"{1.96 * c['se']:.3f}/{c['recorded_half_width']:.3f}" if c["recorded_half_width"] is not None
                        else f"{1.96 * c['se']:.3f}/-" for c in r["per_corpus"])
        het = f"{r['between_corpora_z']:+.2f}" if r["between_corpora_z"] is not None else "-"
        mdes = " | ".join(f"{r['mde'][n]:.3f} [{r['mde_bonferroni16'][n]:.3f}]" for n in a.sizes)
        print(f"| {r['cell']} | {r['control']} | {r['metric']} | {r['theta']:+.4f} | {chk} | {het} | {mdes} |")
    print()
    print("with the between-corpus variance of the two corpora added (N / 40 catalogues of 40 documents), alpha 0.05")
    print("| cell | B - | metric | tau | " + " | ".join(f"MDE N={n}" for n in a.sizes) + " |")
    print("|" + "---|" * (4 + len(a.sizes)))
    for r in rows:
        if r["metric"] in ("fact_rr", "fact_set_rr"):
            mdes = " | ".join(f"{r['mde_with_corpus_variance'][n]:.3f}" for n in a.sizes)
            print(f"| {r['cell']} | {r['control']} | {r['metric']} | {math.sqrt(r['tau2']):.3f} | {mdes} |")
    if a.json:
        a.json.write_text(json.dumps(rows, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
