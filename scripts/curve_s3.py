"""The S3 data curve of decision 0021: AUROC, F1 and pooled Pk of S3 by training size N and anchor, per seed and as the
mean over seeds, and S3 - S1 and S3 - S0 paired by article, with two intervals.

    python scripts/curve_s3.py DIR [--out-dir OUT] [--map map.json] [--main-n 32] [--n-boot 10000] [--seed 20260915]
                               [--s1-name s1] [--s0-name s0]

Report names, as in `experiment/results/2026-11-20-ancoras-publicas/` (all written with `satellite eval --save-scores`):
    s0_<anchor>.json, s1_<anchor>.json              the comparators, one per anchor (wiki50, choi, qasper, wiki727k...)
    s3_n<N>_s<SEED>_<anchor>.json                   S3 trained on N articles with seed SEED (the 0021 grid)
    s3_n<N>_<anchor>.json                           the same with one run per point (phase 1: no seed in the name; seed "-")
    s3_<anchor>.json                                the phase-1 main point, read as size --main-n (ignored without it)
If the names follow no pattern, `--map` takes {"s3": [{"n":8,"seed":20260915,"anchor":"choi","report":"p.json"}, ...],
"s0": {"choi": "p.json"}, "s1": {...}}, paths relative to the map file.

Intervals, for AUROC (pooled over the windows of the articles drawn, so it is recomputed on each resample):
  (a) per seed: the paired bootstrap over articles of `ai_librarian.segmenter.compare` (same draw of indices, same
      percentile convention), S3 of that seed minus the comparator on the same articles;
  (b) two levels, for the mean over seeds: each resample draws the seeds with replacement and, for each drawn seed, the
      evaluation articles with replacement, recomputes the S3 metric and the comparator's on those articles, and averages
      the differences. n_boot resamples, 95% percentile interval. With one seed the second level degenerates into (a).
F1 and the pooled Pk are points only (per seed and the mean).
"""

from __future__ import annotations

import argparse
import json
import random
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from ai_librarian.segmenter.compare import metric_on  # noqa: E402

REFERENCE_0012 = {"choi": 0.18, "qasper": 0.10}     # S3 - S1 in AUROC at 128 articles (decision 0012)
_S3_SEED = re.compile(r"^s3_n(\d+)_s(\d+)_(.+)\.json$")
_S3_PLAIN = re.compile(r"^s3_n(\d+)_(.+)\.json$")


def auroc_arrays(margins: np.ndarray, labels: np.ndarray) -> float:
    """AUROC with ties counted half (the rank form); ValueError if one class is missing, as `calibration.auroc`."""
    pos = labels == 1
    n_pos = int(pos.sum())
    n_neg = len(labels) - n_pos
    if n_pos == 0 or n_neg == 0:
        raise ValueError("AUROC needs both classes")
    _, inv, counts = np.unique(margins, return_inverse=True, return_counts=True)
    ends = np.cumsum(counts)
    avg_rank = ends - (counts - 1) / 2.0
    ranks = avg_rank[inv]
    return float((ranks[pos].sum() - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg))


class Panel:
    """One report's scores as per-article arrays, to resample by article index."""

    def __init__(self, report: dict):
        if "scores" not in report:
            raise ValueError("a report without per-article scores: rerun `satellite eval` with --save-scores")
        self.report = report
        self.docs = [d["doc"] for d in report["scores"]]
        self.m = [np.asarray(d["margins"], dtype=float) for d in report["scores"]]
        self.y = [np.asarray(d["labels"], dtype=int) for d in report["scores"]]

    def auroc_on(self, idx) -> float:
        return auroc_arrays(np.concatenate([self.m[i] for i in idx]), np.concatenate([self.y[i] for i in idx]))

    def points(self) -> dict:
        s, t, g = self.report["scores"], self.report["temperature"], self.report["threshold"]
        return {k: metric_on(s, k, t, g) for k in ("auroc", "f1", "pk_pooled")}


def _pct(values: list[float]) -> tuple[float, float]:
    v = sorted(values)
    return v[int(0.025 * len(v))], v[min(len(v) - 1, int(0.975 * len(v)))]


def per_seed_interval(a: Panel, b: Panel, n_boot: int, seed: int) -> dict:
    """The interval of `segmenter.compare` (AUROC), the same index draws; a resample with one class is skipped."""
    n, rng, diffs = len(a.docs), random.Random(seed), []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        try:
            diffs.append(a.auroc_on(idx) - b.auroc_on(idx))
        except ValueError:
            continue
    if not diffs:
        raise ValueError("no resample could be scored")
    low, high = _pct(diffs)
    return {"low": round(low, 4), "high": round(high, 4), "excludes_zero": low > 0 or high < 0, "n_boot": len(diffs)}


def two_level_interval(s3: list[Panel], cmp: Panel, n_boot: int, seed: int) -> dict:
    """Mean over seeds of S3 - comparator, resampling the seeds and then the articles inside each drawn seed."""
    n, k, rng, diffs = len(cmp.docs), len(s3), np.random.default_rng(seed), []
    for _ in range(n_boot):
        try:
            tot = 0.0
            for _j in range(k):
                p = s3[int(rng.integers(k))]
                idx = rng.integers(n, size=n)
                tot += p.auroc_on(idx) - cmp.auroc_on(idx)
        except ValueError:
            continue
        diffs.append(tot / k)
    if not diffs:
        raise ValueError("no resample could be scored")
    low, high = _pct(diffs)
    return {"low": round(low, 4), "high": round(high, 4), "excludes_zero": low > 0 or high < 0, "n_boot": len(diffs),
            "seed": seed, "level": 0.95, "seeds": k}


def discover(directory: Path, main_n: int | None = None, s0_name: str = "s0", s1_name: str = "s1") -> dict:
    """{"s3": {(anchor, n): {seed: path}}, "s0": {anchor: path}, "s1": {anchor: path}} from the file names."""
    out: dict = {"s3": {}, "s0": {}, "s1": {}}
    for p in sorted(directory.glob("*.json")):
        name = p.name
        if name.endswith("_manifest.json"):
            continue
        for key, tag in (("s0", s0_name), ("s1", s1_name)):
            m = re.match(rf"^{re.escape(tag)}_(.+)\.json$", name)
            if m:
                out[key][m.group(1)] = p
        m = _S3_SEED.match(name)
        if m:
            out["s3"].setdefault((m.group(3), int(m.group(1))), {})[m.group(2)] = p
            continue
        m = _S3_PLAIN.match(name)
        if m:
            out["s3"].setdefault((m.group(2), int(m.group(1))), {})["-"] = p
            continue
        m = re.match(r"^s3_(?!n\d)(.+)\.json$", name)
        if m and main_n is not None:
            out["s3"].setdefault((m.group(1), main_n), {})["-"] = p
    return out


def from_map(path: Path) -> dict:
    spec = json.loads(path.read_text(encoding="utf-8"))
    base = path.parent
    out: dict = {"s3": {}, "s0": {}, "s1": {}}
    for e in spec["s3"]:
        out["s3"].setdefault((e["anchor"], int(e["n"])), {})[str(e.get("seed", "-"))] = base / e["report"]
    for key in ("s0", "s1"):
        out[key] = {a: base / r for a, r in spec.get(key, {}).items()}
    return out


def _load(path: Path) -> Panel:
    return Panel(json.loads(Path(path).read_text(encoding="utf-8")))


def analyse(found: dict, n_boot: int = 10000, seed: int = 20260915) -> dict:
    anchors: dict = {}
    for (anchor, n), seeds in sorted(found["s3"].items()):
        panels = {s: _load(p) for s, p in sorted(seeds.items())}
        pts = {s: p.points() for s, p in panels.items()}
        row = {"n": n, "seeds": list(panels), "per_seed": {s: {k: round(v, 4) for k, v in pt.items()} for s, pt in pts.items()},
               "mean": {k: round(sum(pt[k] for pt in pts.values()) / len(pts), 4) for k in ("auroc", "f1", "pk_pooled")}}
        for key in ("s1", "s0"):
            if anchor not in found[key]:
                continue
            cmp = _load(found[key][anchor])
            for s, p in panels.items():
                if p.docs != cmp.docs:
                    raise ValueError(f"S3 (n={n}, seed {s}) and {key} on {anchor} do not score the same articles in the same order")
            cp = cmp.points()
            row[key] = {"point": {k: round(v, 4) for k, v in cp.items()},
                        "difference": {k: round(row["mean"][k] - cp[k], 4) for k in cp},
                        "per_seed": {s: {"difference": round(pts[s]["auroc"] - cp["auroc"], 4),
                                         **per_seed_interval(panels[s], cmp, n_boot, seed)} for s in panels},
                        "two_level": two_level_interval(list(panels.values()), cmp, n_boot, seed)}
        anchors.setdefault(anchor, []).append(row)
    return {"decision": "0021", "metric": "auroc", "n_boot": n_boot, "seed": seed, "level": 0.95,
            "reference_0012": {"s3_minus_s1_auroc_at_128": REFERENCE_0012}, "anchors": anchors}


def markdown(result: dict) -> str:
    ref = result["reference_0012"]["s3_minus_s1_auroc_at_128"]
    lines = ["# Curva de S3 (decisão 0021)", "",
             f"AUROC; diferenças pareadas por artigo; intervalo de dois níveis (sementes e artigos) de 95% com {result['n_boot']} "
             f"reamostras, semente {result['seed']}. Referência da 0012 em 128 artigos: S3 − S1 = +{ref['choi']:.2f} no Choi e "
             f"+{ref['qasper']:.2f} no QASPER.", ""]
    for anchor, rows in result["anchors"].items():
        r12 = ref.get(anchor)
        lines += [f"## {anchor}" + (f" (0012: +{r12:.2f})" if r12 is not None else ""), "",
                  "| N | sementes | AUROC S3 (média; por semente) | F1 | Pk | S1 | S3 − S1 (média) [dois níveis] | por semente (menor..maior) | S0 | S3 − S0 (média) [dois níveis] |",
                  "|---|---|---|---|---|---|---|---|---|---|"]
        for r in rows:
            per = "; ".join(f"{v['auroc']:.3f}" for v in r["per_seed"].values())
            cells = []
            for key in ("s1", "s0"):
                c = r.get(key)
                if not c:
                    cells += ["", ""] + ([""] if key == "s1" else [])
                    continue
                t = c["two_level"]
                ps = c["per_seed"].values()
                rng_txt = f"{min(v['low'] for v in ps):+.3f}..{max(v['high'] for v in ps):+.3f}"
                d = f"{c['difference']['auroc']:+.3f} [{t['low']:+.3f}, {t['high']:+.3f}]"
                cells += [f"{c['point']['auroc']:.3f}", d] + ([rng_txt] if key == "s1" else [])
            lines.append(f"| {r['n']} | {len(r['seeds'])} | {r['mean']['auroc']:.3f} ({per}) | {r['mean']['f1']:.3f} | "
                         f"{r['mean']['pk_pooled']:.3f} | " + " | ".join(cells) + " |")
        lines.append("")
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("directory", type=Path)
    ap.add_argument("--out-dir", type=Path, default=None)
    ap.add_argument("--map", type=Path, default=None)
    ap.add_argument("--main-n", type=int, default=None, help="size of the unnumbered s3_<anchor>.json (phase 1: 32)")
    ap.add_argument("--n-boot", type=int, default=10000)
    ap.add_argument("--seed", type=int, default=20260915)
    ap.add_argument("--s0-name", default="s0")
    ap.add_argument("--s1-name", default="s1")
    a = ap.parse_args(argv)
    found = from_map(a.map) if a.map else discover(a.directory, a.main_n, a.s0_name, a.s1_name)
    result = analyse(found, a.n_boot, a.seed)
    out = a.out_dir or a.directory
    out.mkdir(parents=True, exist_ok=True)
    (out / "curve_s3.json").write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    (out / "curve_s3.md").write_text(markdown(result), encoding="utf-8")
    print(f"wrote {out / 'curve_s3.json'} and {out / 'curve_s3.md'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
