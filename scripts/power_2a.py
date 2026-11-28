"""The smallest detectable effect of the phase 2a comparisons, from the per-document variance of the pilot runs.

    python scripts/power_2a.py [--base DIR DIR] [--refit DIR DIR] [--sizes 40 80 120 200] [--json PATH]

The pilot is the two corpora whose documents are independent of each other, c2 and c3 (c1 has the documents of c2 and
is left out). `--base` gives the reports of the oracle and of S0, by default the ones of 2026-11-27
(`2026-11-27-corpus-regra-multi-hop` for c2, `2026-11-27-corpus-segunda-semente` for c3). `--refit` gives the reports
of S1 and S2, by default the ones rerun with the refitted checkpoints of decision 0018
(`2026-11-28-piloto-checkpoints-reajustados/c2` and `/c3`). Passing the base directories as `--refit` reproduces the
numbers of the checkpoints of 2026-11-20.

The cells are the twelve confirmatory ones of the pre-registration, {B - C, B - F} x {oracle, S0, S2} x {lexical
selector, satellite selector}, plus S1 with the lexical selector as a descriptive row. S0 and S2 with the satellite as
selector never ran, so those four cells are printed as having no pilot. The metrics read the question kind the
pre-registration fixes: `fact_rr` and `contained_rr` on the factual questions only, `fact_set_rr` on the multi-hop
ones only, plus `fact_rr` on every question (the sensitivity reading) and `fact_hit` on the factual ones
(descriptive).

For every cell and metric it sums the paired differences per document and estimates the standard error of the mean
difference as the cluster bootstrap of decision 0016 sees it: the mean is a ratio (sum of differences over number of
items in the resampled documents), so its variance is the linearised one,

    SE^2 = J/(J-1) * sum_j (T_j - theta * n_j)^2 / (sum_j n_j)^2

with T_j the sum of the differences of document j, n_j its number of items and J the number of documents that have
items for that metric. The per-document variance scales as 1/J, so with N documents the standard error is
SE * sqrt(J / (p * N)), where p = J / documents is the share of documents that carry the metric (below 1 only for
`fact_set_rr`).

Two kinds of test. B - C in `fact_rr` on the factual questions is a one-sided non-inferiority test (H0: B - C <= -delta,
decision 0017, Q21: C scores 1.000 on every factual question of the template, so B cannot be above it); its smallest
detectable distance from -delta at 80% power is (z_0.95 + z_0.8) * SE_N, and (z_{1-0.05/12} + z_0.8) * SE_N in the
worst case of Holm. Every other cell is two-sided: (z_0.975 + z_0.8) * SE_N, and (z_{1-0.025/12} + z_0.8) * SE_N in
the worst case of Holm. The power flag of a cell is the one of its reading: for the non-inferiority cells, whether
(z_0.95 + z_0.8) * SE_N <= delta (a true difference of zero is declared non-inferior with 80% probability; also in the
worst case of Holm); for the others, the equivalence criterion of section 7, (z_0.95 + z_0.9) * SE_N <= delta, and
(z_{1-0.05/m} + z_0.9) * SE_N in the worst case of Holm, m the two-sided cells of the family over which TOST's Holm
runs: 3.92 * SE_N with m = 12, 3.68 * SE_N with the m = 6 cells of B - F in fact_rr.

The recorded 95% half-width ((high - low) / 2 of `e2/comparisons.jsonl` or `e1/e1.json`) is printed beside 1.96 * SE
where it reads the same questions (`fact_set_rr` and `fact_rr` on every question), as a check that the linearised
error reads the same as the bootstrap. A second table adds the between-corpus variance of the two corpora (method of
moments, floored at zero) as if the N documents came in N / 40 catalogues of 40, which the document bootstrap alone
does not see. A ceiling check prints the share of factual questions on which C scores 1 in each pilot report. Nothing
is resampled, nothing is run, and only the stdlib is used.
"""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
from statistics import NormalDist

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "experiment" / "results"
BASE_DIRS = ("2026-11-27-corpus-regra-multi-hop", "2026-11-27-corpus-segunda-semente")
REFIT_DIRS = ("2026-11-28-piloto-checkpoints-reajustados/c2", "2026-11-28-piloto-checkpoints-reajustados/c3")
# name -> (field of the report row, question kinds read, role)
METRICS = {
    "fact_rr": ("fact_rr", ("factual",), "confirmatory"),
    "contained_rr": ("contained_rr", ("factual",), "confirmatory"),
    "fact_set_rr": ("fact_set_rr", ("multi_hop",), "confirmatory"),
    "fact_rr_all": ("fact_rr", None, "sensitivity"),
    "fact_hit": ("fact_rr", ("factual",), "descriptive"),
}
NONINFERIORITY = {("C", "fact_rr")}      # (control, metric) read as one-sided non-inferiority (decision 0017, Q21)
FAMILY = 12                              # cells per Holm family
DELTA = 0.05
CATALOGUE = 40                           # documents per corpus: N documents are N / 40 catalogues of the same size
Z = NormalDist().inv_cdf
PHI = NormalDist().cdf

# (cell, confirmatory, which pilot directories, B report, control report pattern); None = no pilot
CELLS = (
    ("oracle/lexical", True, "base", "e1/B.json", "e1/{}.json"),
    ("oracle/satellite", True, "base", "e1_laya/B.json", "e1_laya/{}.json"),
    ("s0/lexical", True, "base", "e2_budget/B_s0.json", "e2_budget/{}_s0.json"),
    ("s0/satellite", True, None, None, None),
    ("s2/lexical", True, "refit", "e2_budget/B_s2.json", "e2_budget/{}_s2.json"),
    ("s2/satellite", True, None, None, None),
    ("s1/lexical", False, "refit", "e2_budget/B_s1.json", "e2_budget/{}_s1.json"),
)


def load_rows(path: Path) -> list[dict]:
    return json.loads(path.read_text(encoding="utf-8"))["rows"]


def per_item(rows: list[dict], metric: str) -> dict[str, float]:
    field, kinds, _ = METRICS[metric]
    out = {}
    for r in rows:
        if kinds is not None and r.get("kind") not in kinds:
            continue
        v = r.get(field)
        if v is None:
            continue
        out[r["item_id"]] = (1.0 if float(v) > 0 else 0.0) if metric == "fact_hit" else float(v)
    return out


def document_of(item_id: str) -> str:
    return item_id.split(":", 1)[0]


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
    """The recorded 95% half-width, only where it reads the same questions as `metric`."""
    if metric not in ("fact_set_rr", "fact_rr_all"):
        return None
    field = METRICS[metric][0]
    if cell == "oracle/lexical":
        e1 = root / "e1" / "e1.json"
        if not e1.is_file():
            return None
        for c in json.loads(e1.read_text(encoding="utf-8")).get("comparisons", []):
            if c["a"] == "B" and c["b"] == other and c["metric"] == field:
                return (c["high"] - c["low"]) / 2
        return None
    seg = cell.split("/")[0]
    label = f"ANALYZE B_laya vs {other}_laya {field}" if cell == "oracle/satellite" else \
        f"ANALYZE B_{seg} vs {other}_{seg} {field}"
    path = root / "e2" / "comparisons.jsonl"
    if not path.is_file():
        return None
    for line in path.read_text(encoding="utf-8").splitlines():
        row = json.loads(line)
        if row["label"] == label:
            return (row["difference"]["high"] - row["difference"]["low"]) / 2
    return None


def factors(other: str, metric: str, power: float) -> dict[str, float]:
    if (other, metric) in NONINFERIORITY:
        return {"test": "noninferiority", "k": Z(0.95) + Z(power), "k_holm": Z(1 - 0.05 / FAMILY) + Z(power),
                "k_flag": Z(0.95) + Z(power), "k_flag_holm": Z(1 - 0.05 / FAMILY) + Z(power)}
    # TOST's Holm runs over the two-sided cells of the family only (pre-registration, section 7): the 6 of B - F in
    # fact_rr, where the other 6 are non-inferiority cells to which equivalence does not apply; 12 elsewhere
    tost_family = FAMILY - FAMILY // 2 * sum(1 for _, m in NONINFERIORITY if m == metric)
    return {"test": "two-sided", "k": Z(0.975) + Z(power), "k_holm": Z(1 - 0.025 / FAMILY) + Z(power),
            "k_flag": Z(0.95) + Z(0.9), "k_flag_holm": Z(1 - 0.05 / tost_family) + Z(0.9)}


def analyse(base: list[Path], refit: list[Path], sizes: list[int], power: float) -> list[dict]:
    rows = []
    for cell, confirmatory, which, b_rel, other_rel in CELLS:
        for other in ("C", "F"):
            for metric in METRICS:
                f = factors(other, metric, power)
                row = {"cell": cell, "control": other, "metric": metric, "role": METRICS[metric][2],
                       "confirmatory": confirmatory and METRICS[metric][2] == "confirmatory", **f}
                if which is None:
                    row["pilot"] = False
                    rows.append(row)
                    continue
                dirs = base if which == "base" else refit
                pooled: dict[str, tuple[float, int]] = {}
                n_docs = 0
                per_corpus = []
                for root in dirs:
                    rb = load_rows(root / b_rel)
                    ro = load_rows(root / other_rel.format(other))
                    cl = clusters(per_item(rb, metric), per_item(ro, metric))
                    if len(cl) < 2:
                        continue
                    docs = len({document_of(r["item_id"]) for r in rb})
                    n_docs += docs
                    theta, se, j, _ = linearised(cl)
                    per_corpus.append({"corpus": str(root.relative_to(RESULTS)) if root.is_relative_to(RESULTS)
                                       else str(root), "theta": theta, "se": se, "J": j, "documents": docs,
                                       "recorded_half_width": recorded_half_width(root, cell, other, metric)})
                    pooled.update({f"{root}/{d}": v for d, v in cl.items()})
                theta, se, j, mean_items = linearised(pooled)
                share = j / n_docs
                sd_doc = se * math.sqrt(j)
                se_n = {n: sd_doc / math.sqrt(share * n) for n in sizes}
                het = None
                if len(per_corpus) == 2 and per_corpus[0]["se"] + per_corpus[1]["se"] > 0:
                    c0, c1 = per_corpus
                    het = (c0["theta"] - c1["theta"]) / math.sqrt(c0["se"] ** 2 + c1["se"] ** 2)
                # Between-corpus variance by the method of moments, floored at zero. With two corpora it is a rough
                # number; it is here to show how much the MDE moves if catalogues of 40 documents differ.
                tau2 = 0.0
                if len(per_corpus) >= 2:
                    thetas = [c["theta"] for c in per_corpus]
                    mean_t = sum(thetas) / len(thetas)
                    spread = sum((t - mean_t) ** 2 for t in thetas) / (len(thetas) - 1)
                    tau2 = max(0.0, spread - sum(c["se"] ** 2 for c in per_corpus) / len(per_corpus))
                se_re = {n: math.sqrt(sd_doc ** 2 / (share * n) + tau2 / (n / CATALOGUE)) for n in sizes}
                row.update({
                    "pilot": True, "theta": theta, "se_pooled": se, "documents": n_docs, "J": j, "share": share,
                    "items_per_document": mean_items, "sd_document": sd_doc, "se_n": se_n,
                    "mde": {n: f["k"] * se_n[n] for n in sizes},
                    "mde_holm": {n: f["k_holm"] * se_n[n] for n in sizes},
                    "flag": {n: f["k_flag"] * se_n[n] for n in sizes},
                    "flag_holm": {n: f["k_flag_holm"] * se_n[n] for n in sizes},
                    "between_corpora_z": het, "tau2": tau2,
                    "mde_with_corpus_variance": {n: f["k"] * se_re[n] for n in sizes},
                    "mde_holm_with_corpus_variance": {n: f["k_holm"] * se_re[n] for n in sizes},
                    "per_corpus": per_corpus,
                })
                if f["test"] == "noninferiority":
                    # power to declare non-inferiority if the true difference is the pilot one
                    row["power_at_pilot"] = {n: PHI((theta + DELTA) / se_n[n] - Z(0.95)) for n in sizes}
                rows.append(row)
    return rows


def ceiling(base: list[Path], refit: list[Path]) -> list[tuple[str, str, int, int, int]]:
    """(report, metric, factual questions, of which C scores 1, of which C scores below 1)."""
    out = []
    for _cell, _, which, _, other_rel in CELLS:
        if which is None:
            continue
        for root in (base if which == "base" else refit):
            rows = [r for r in load_rows(root / other_rel.format("C")) if r.get("kind") == "factual"]
            for metric in ("fact_rr", "contained_rr"):
                v = [float(r[metric]) for r in rows if r.get(metric) is not None]
                out.append((f"{root.name}/{other_rel.format('C')}", metric, len(v), sum(x == 1.0 for x in v),
                            sum(x < 1.0 for x in v)))
    return out


def median(xs: list[float]) -> float:
    s = sorted(xs)
    m = len(s) // 2
    return s[m] if len(s) % 2 else (s[m - 1] + s[m]) / 2


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--base", nargs=2, type=Path, default=[RESULTS / d for d in BASE_DIRS],
                    help="c2 and c3 reports of the oracle and of S0")
    ap.add_argument("--refit", nargs=2, type=Path, default=[RESULTS / d for d in REFIT_DIRS],
                    help="c2 and c3 reports of S1 and S2")
    ap.add_argument("--sizes", nargs="+", type=int, default=[40, 80, 120, 200])
    ap.add_argument("--power", type=float, default=0.8)
    ap.add_argument("--json", type=Path, help="also write every row as JSON")
    a = ap.parse_args(argv)
    rows = analyse(list(a.base), list(a.refit), a.sizes, a.power)

    print("ceiling check: C on the factual questions")
    print("| report | metric | questions | C = 1 | C < 1 |")
    print("|---|---|---|---|---|")
    for rep, metric, n, top, below in ceiling(list(a.base), list(a.refit)):
        print(f"| {rep} | {metric} | {n} | {top} | {below} |")
    print()

    print(f"base: {', '.join(p.name for p in a.base)}; refit (S1, S2): {', '.join(str(p) for p in a.refit)}")
    print(f"80% power; two-sided alpha 0.05 (and 0.05/{FAMILY} in brackets), or one-sided 0.05 (0.05/{FAMILY}) for "
          "the non-inferiority cells (NI); MDE by number of documents")
    head = "| cell | B - | metric | test | diff (pooled) | 1.96 SE / recorded half-width per corpus | z c2-c3 | " + \
        " | ".join(f"MDE N={n}" for n in a.sizes) + " |"
    print(head)
    print("|" + "---|" * (7 + len(a.sizes)))
    for r in rows:
        test = "NI" if r["test"] == "noninferiority" else "2s"
        cell = r["cell"] + ("" if r["cell"] != "s1/lexical" else " (descr.)")
        if not r["pilot"]:
            print(f"| {cell} | {r['control']} | {r['metric']} | {test} | no pilot | - | - | " +
                  " | ".join("-" for _ in a.sizes) + " |")
            continue
        chk = "; ".join(f"{1.96 * c['se']:.3f}/{c['recorded_half_width']:.3f}" if c["recorded_half_width"] is not None
                        else f"{1.96 * c['se']:.3f}/-" for c in r["per_corpus"])
        het = f"{r['between_corpora_z']:+.2f}" if r["between_corpora_z"] is not None else "-"
        mdes = " | ".join(f"{r['mde'][n]:.3f} [{r['mde_holm'][n]:.3f}]" for n in a.sizes)
        print(f"| {cell} | {r['control']} | {r['metric']} | {test} | {r['theta']:+.4f} | {chk} | {het} | {mdes} |")
    print()

    print(f"power flag of the confirmatory cells (delta {DELTA}): NI cells k * SE_N with k = z_0.95 + z_0.8 "
          f"(Holm worst z_(1-0.05/{FAMILY}) + z_0.8); two-sided cells equivalence (z_0.95 + z_0.9) * SE_N "
          f"(Holm worst z_(1-0.05/m) + z_0.9, m = 6 in fact_rr, {FAMILY} elsewhere); '*' marks a value above delta (no power)")
    print("| cell | B - | metric | test | " + " | ".join(f"N={n} [Holm]" for n in a.sizes) +
          " | power at the pilot difference (NI), N=" + "/".join(str(n) for n in a.sizes) + " |")
    print("|" + "---|" * (5 + len(a.sizes)))
    for r in rows:
        if not r["confirmatory"] or not r["pilot"]:
            continue
        test = "NI" if r["test"] == "noninferiority" else "2s"
        mark = lambda v: f"{v:.3f}{'*' if v > DELTA else ''}"  # noqa: E731
        flags = " | ".join(f"{mark(r['flag'][n])} [{mark(r['flag_holm'][n])}]" for n in a.sizes)
        pw = "/".join(f"{r['power_at_pilot'][n]:.2f}" for n in a.sizes) if "power_at_pilot" in r else "-"
        print(f"| {r['cell']} | {r['control']} | {r['metric']} | {test} | {flags} | {pw} |")
    print()

    print("summary over the measured confirmatory cells: median (min to max) of the MDE; Holm worst case in brackets")
    print("| metric | test | cells | " + " | ".join(f"N={n}" for n in a.sizes) + " |")
    print("|" + "---|" * (3 + len(a.sizes)))
    for metric in METRICS:
        for test in ("two-sided", "noninferiority"):
            sel = [r for r in rows if r["metric"] == metric and r["test"] == test and r["pilot"]
                   and (r["confirmatory"] or (r["role"] == "sensitivity" and r["cell"] != "s1/lexical"))]
            if not sel:
                continue
            cells = " | ".join(
                f"{median([r['mde'][n] for r in sel]):.3f} ({min(r['mde'][n] for r in sel):.3f} to "
                f"{max(r['mde'][n] for r in sel):.3f}) [{median([r['mde_holm'][n] for r in sel]):.3f}, max "
                f"{max(r['mde_holm'][n] for r in sel):.3f}]" for n in a.sizes)
            print(f"| {metric} | {'NI' if test == 'noninferiority' else '2s'} | {len(sel)} | {cells} |")
    print()

    print("with the between-corpus variance of the two corpora added (N / 40 catalogues of 40 documents); "
          "Holm worst case in brackets")
    print("| cell | B - | metric | test | tau | " + " | ".join(f"MDE N={n}" for n in a.sizes) + " |")
    print("|" + "---|" * (5 + len(a.sizes)))
    for r in rows:
        if r["pilot"] and r["metric"] in ("fact_rr", "contained_rr", "fact_set_rr"):
            test = "NI" if r["test"] == "noninferiority" else "2s"
            mdes = " | ".join(f"{r['mde_with_corpus_variance'][n]:.3f} [{r['mde_holm_with_corpus_variance'][n]:.3f}]"
                              for n in a.sizes)
            print(f"| {r['cell']} | {r['control']} | {r['metric']} | {test} | {math.sqrt(r['tau2']):.3f} | {mdes} |")
    if a.json:
        a.json.write_text(json.dumps(rows, indent=1, default=str), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
