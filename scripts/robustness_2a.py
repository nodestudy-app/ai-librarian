"""How far B minus C and B minus F hold along the grid of `scripts/sweep_2a.py`, and where each difference crosses zero.

Exploratory. This script is not the confirmatory analysis of phase 2a: the simultaneous band, the intersection-union p
of crossing zero and the crossing's position with its interval are those of `scripts/confirm_2a.py`
(`ai_librarian/analysis/stats2a.py`, `curve_band`; pre-registration, section 8.1, Q20). The crossing here follows an
older rule (the first sign change of each curve, a point exactly zero is its own crossing, pointwise intervals, one
corpus per series) and its numbers do not replace or decide anything confirmatory.

    python scripts/robustness_2a.py runs/sweep_2a/grid.json [--variant standard|truncate|fill]
        [--metrics fact_rr,contained_rr,fact_hit] [--seeds 20260915,20261121] [--n-boot 10000] [--out <work>/robustness_2a.json]

For each series of the grid (the boundary threshold under one segmenter, or B's top_k under one selector), each
comparison (B minus C, B minus F), each metric and each seed, it records at every point of the series the mean
difference with its 95% interval resampling documents (decision 0016) and, beside it, the interval resampling
questions, both through `paired_bootstrap` as `scripts/record_comparisons.py` does. The curve is the point estimates in
the order of the series' axis.

The crossing of zero is where that curve changes sign, placed by linear interpolation between the two grid points on
either side (a point that is exactly zero is its own crossing, unless the whole curve is zero); a curve that never changes sign has none, and the
record says on which side it stays. Its interval comes from the same document bootstrap run over the whole series at
once: each resample draws documents once and recomputes every point of the curve from them, so the points stay
correlated as they are in the data, and the crossing is located again in each resample. The interval is the 2.5% and
97.5% percentiles of the crossings of the resamples that have one; `share_with_crossing` says what fraction that is, and
below one the interval is conditional and has to be read with it. Every number is computed under each seed and the
record puts the seeds side by side (the project's 20260915 and the check seed 20261121), with the largest gap between
their interval ends and whether they agree on which intervals exclude zero.

A report that is missing is named and refuses the run, unless `--allow-missing` drops its cell; two reports of one cell
that do not score the same items in the same order are refused, as `analyze` refuses them.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

_SPEC = importlib.util.spec_from_file_location("record_comparisons", ROOT / "scripts" / "record_comparisons.py")
record_comparisons = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(record_comparisons)

from ai_librarian.eval import document_of, paired_bootstrap  # noqa: E402
from ai_librarian.eval.analysis import _percentiles  # noqa: E402

SEED = record_comparisons.SEED                  # 20260915
CHECK_SEED = 20261121
METRICS = ("fact_rr", "contained_rr", "fact_hit")
COMPARISONS = (("B-C", "C"), ("B-F", "F"))


def crossing(xs: list[float], ds: list[float]) -> float | None:
    """Where the curve (xs ascending, ds the differences) first changes sign, by linear interpolation between the two
    points around the change; a point that is exactly zero is its own crossing. None when the curve never changes sign."""
    if not any(ds):
        return None                                                   # identically zero: no side to cross from
    for i, d in enumerate(ds):
        if d == 0:
            return float(xs[i])
        if i + 1 < len(ds) and d * ds[i + 1] < 0:
            return xs[i] + (xs[i + 1] - xs[i]) * d / (d - ds[i + 1])
    return None


def side(ds: list[float]) -> str:
    """Which side of zero a curve without a crossing stays on."""
    return "zero" if not any(ds) else "above" if all(d > 0 for d in ds) else "below" if all(d < 0 for d in ds) else "mixed"


def crossing_bootstrap(xs: list[float], diffs: list[list[float]], docs: list[str], *, seed: int, n_boot: int,
                       level: float = 0.95) -> dict:
    """The crossing of the whole curve, resampling documents. `diffs[j]` is the per-question differences at point j."""
    order = sorted(set(docs))
    index = {d: i for i, d in enumerate(order)}
    count = [0] * len(order)
    for d in docs:
        count[index[d]] += 1
    sums = []
    for col in diffs:
        s = [0.0] * len(order)
        for d, v in zip(docs, col):
            s[index[d]] += v
        sums.append(s)
    rng = random.Random(seed)
    found = []
    for _ in range(n_boot):
        picked = rng.choices(range(len(order)), k=len(order))
        total = sum(count[p] for p in picked)
        x = crossing(xs, [sum(s[p] for p in picked) / total for s in sums])
        if x is not None:
            found.append(x)
    point = crossing(xs, [sum(c) / len(c) for c in diffs])
    out = {"point": point, "share_with_crossing": len(found) / n_boot, "n_boot": n_boot, "seed": seed, "clusters": len(order),
           "low": None, "high": None}
    if found:
        out["low"], out["high"] = _percentiles(found, level)
    return out


def _axis(cell: dict) -> float | None:
    """Schema 2 (`scripts/sweep_2a.py`): the cut-rate multiple `r` of a granularity cell, `top_k` of a selector cell. Older
    grids: `threshold` of a granularity cell. The oracle has none and is no point of a curve."""
    if cell.get("block") == "selector":
        return cell.get("top_k")
    return cell["r"] if cell.get("r") is not None else cell.get("threshold")


def _series_key(cell: dict) -> tuple:
    """One series per corpus (schema 2 names it), segmenter and selector along the granularity axis; per corpus and
    selector along top_k."""
    corpus = (cell["corpus_name"],) if cell.get("corpus_name") else ()
    return (*corpus, "selector", cell["selector"]) if cell.get("block") == "selector" else (
        *corpus, "granularity", cell["segmenter"], cell["selector"])


def load_series(grid: dict, variant: str = "standard", allow_missing: bool = False) -> list[dict]:
    """The grid's cells grouped into series, each ordered by its axis: `{key, axis, points: [{cell, x, reports}]}`.
    The oracle cell of the granularity block has no threshold and belongs to no series (it is the reference, not a point)."""
    suffix = "" if variant == "standard" else f"_{variant}"
    missing, groups = [], {}
    for cell in grid["cells"]:
        x = _axis(cell)
        if x is None:
            continue
        reports = {r["name"]: Path(r["report"]) for r in cell["runs"]}
        wanted = {"B": reports.get("B"), "C": reports.get(f"C{suffix}"), "F": reports.get(f"F{suffix}")}
        if None in wanted.values():
            continue                                                 # this cell has no such budget variant
        absent = [str(p) for p in wanted.values() if not p.is_file()]
        if absent:
            missing += absent
            continue
        groups.setdefault(_series_key(cell), []).append({"cell": cell["id"], "x": float(x), "reports": wanted,
                                                                    "axis": "top_k" if cell.get("block") == "selector" else
                                                                    "r" if cell.get("r") is not None else "threshold"})
    if missing and not allow_missing:
        raise FileNotFoundError(f"{len(missing)} report(s) missing: {missing[:3]}")
    series = []
    for key, points in groups.items():
        points.sort(key=lambda p: p["x"])
        series.append({"key": list(key), "axis": points[0]["axis"], "points": points})
    return series


def _scores(series: dict, other: str, metric: str) -> tuple[list[str], list[list[float]], list[list[float]]]:
    """Item ids, and per point the scores of B and of `other`; every report must score the same items in the same order."""
    ids, bs, os_ = None, [], []
    for p in series["points"]:
        ids_b, sb = record_comparisons.scores(p["reports"]["B"], metric)
        ids_o, so = record_comparisons.scores(p["reports"][other], metric)
        if ids_b != ids_o or (ids is not None and ids_b != ids):
            raise ValueError(f"{p['cell']}: B and {other} do not score the same items in the same order on {metric}")
        ids = ids_b
        bs.append(sb)
        os_.append(so)
    return ids or [], bs, os_


def curve(series: dict, other: str, metric: str, *, seed: int, n_boot: int) -> dict:
    ids, bs, os_ = _scores(series, other, metric)
    docs = [document_of(i) for i in ids]
    points, diffs = [], []
    for p, sb, so in zip(series["points"], bs, os_):
        by_doc = paired_bootstrap(sb, so, seed=seed, n_boot=n_boot, groups=docs)
        by_item = paired_bootstrap(sb, so, seed=seed, n_boot=n_boot)
        diffs.append([x - y for x, y in zip(sb, so)])
        points.append({"cell": p["cell"], "x": p["x"], "difference": by_doc.point,
                       "by_document": {"low": by_doc.low, "high": by_doc.high, "clusters": by_doc.clusters},
                       "by_item": {"low": by_item.low, "high": by_item.high},
                       "excludes_zero_by_document": by_doc.excludes_zero(), "excludes_zero_by_item": by_item.excludes_zero()})
    xs = [p["x"] for p in points]
    ds = [p["difference"] for p in points]
    cross = crossing_bootstrap(xs, diffs, docs, seed=seed, n_boot=n_boot) if len(points) > 1 else None
    return {"points": points, "crossing": cross, "side_without_crossing": side(ds) if crossing(xs, ds) is None else None}


def seed_check(by_seed: dict[int, dict]) -> dict:
    """The largest gap between two seeds' interval ends and crossings, and whether they agree on which intervals exclude zero."""
    seeds = sorted(by_seed)
    if len(seeds) < 2:
        return {"seeds": seeds}
    a, b = by_seed[seeds[0]], by_seed[seeds[1]]
    gap, agree, cross_gap = 0.0, True, 0.0
    for pa, pb in zip(a["points"], b["points"]):
        for unit in ("by_document", "by_item"):
            gap = max(gap, abs(pa[unit]["low"] - pb[unit]["low"]), abs(pa[unit]["high"] - pb[unit]["high"]))
        agree &= (pa["excludes_zero_by_document"] == pb["excludes_zero_by_document"]
                  and pa["excludes_zero_by_item"] == pb["excludes_zero_by_item"])
    ca, cb = a["crossing"], b["crossing"]
    if ca and cb:
        for end in ("low", "high"):
            if ca[end] is not None and cb[end] is not None:
                cross_gap = max(cross_gap, abs(ca[end] - cb[end]))
    return {"seeds": seeds, "max_interval_end_gap": round(gap, 6), "same_intervals_exclude_zero": agree,
            "max_crossing_interval_gap": round(cross_gap, 6)}


def analyse(grid: dict, *, variant: str = "standard", metrics=METRICS, seeds=(SEED, CHECK_SEED), n_boot: int = 10_000,
            allow_missing: bool = False) -> dict:
    out = {"variant": variant, "metrics": list(metrics), "seeds": list(seeds), "n_boot": n_boot, "series": []}
    for s in load_series(grid, variant, allow_missing):
        entry = {"key": s["key"], "axis": s["axis"], "comparisons": {}}
        for name, other in COMPARISONS:
            entry["comparisons"][name] = {}
            for metric in metrics:
                by_seed = {seed: curve(s, other, metric, seed=seed, n_boot=n_boot) for seed in seeds}
                entry["comparisons"][name][metric] = {"by_seed": {str(k): v for k, v in by_seed.items()},
                                                      "seed_check": seed_check(by_seed)}
        out["series"].append(entry)
    return out


def render(result: dict, seed: int | None = None) -> str:
    """A text table of the curves under one seed (the first by default)."""
    seed = seed if seed is not None else result["seeds"][0]
    lines = []
    for s in result["series"]:
        for name, per_metric in s["comparisons"].items():
            for metric, rec in per_metric.items():
                c = rec["by_seed"][str(seed)]
                lines.append(f"{'/'.join(map(str, s['key']))}  {name}  {metric}  (seed {seed}, {s['axis']})")
                for p in c["points"]:
                    d, i = p["by_document"], p["by_item"]
                    lines.append(f"  {p['x']:>6g}  {p['difference']:+.4f}  doc [{d['low']:+.4f}, {d['high']:+.4f}]"
                                 f"  item [{i['low']:+.4f}, {i['high']:+.4f}]  {'*' if p['excludes_zero_by_document'] else ' '}")
                x = c["crossing"]
                if x is None:
                    lines.append("  crossing: a single point")
                elif x["point"] is None:
                    lines.append(f"  crossing: none, the curve stays {c['side_without_crossing']} zero"
                                 f" (a crossing in {x['share_with_crossing']:.0%} of resamples)")
                else:
                    lines.append(f"  crossing: {x['point']:.4g}, 95% [{x['low']:.4g}, {x['high']:.4g}]"
                                 f" in {x['share_with_crossing']:.0%} of resamples")
                lines.append(f"  seeds {rec['seed_check'].get('seeds')}: {json.dumps({k: v for k, v in rec['seed_check'].items() if k != 'seeds'})}")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("grid", type=Path, help="the manifest scripts/sweep_2a.py wrote (grid.json)")
    ap.add_argument("--variant", choices=("standard", "truncate", "fill"), default="standard",
                    help="which budget rule C and F ran under: the default whole chunks, or an exact-budget mode")
    ap.add_argument("--metrics", default=",".join(METRICS))
    ap.add_argument("--seeds", default=f"{SEED},{CHECK_SEED}")
    ap.add_argument("--n-boot", type=int, default=10_000)
    ap.add_argument("--allow-missing", action="store_true", help="drop a cell whose reports are not all there")
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    grid = json.loads(a.grid.read_text(encoding="utf-8"))
    result = analyse(grid, variant=a.variant, metrics=tuple(a.metrics.split(",")),
                     seeds=tuple(int(x) for x in a.seeds.split(",")), n_boot=a.n_boot, allow_missing=a.allow_missing)
    out = a.out or a.grid.parent / f"robustness_2a_{a.variant}.json"
    out.write_text(json.dumps(result, indent=1) + "\n", encoding="utf-8")
    print(render(result))
    print(f"{len(result['series'])} series -> {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
