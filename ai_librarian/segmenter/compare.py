"""Is one satellite better than another on the same articles? A paired bootstrap over documents.

Two evaluation reports written with `satellite eval --save-scores` hold each article's margins and
reference labels. The articles are resampled with replacement, the same articles for both satellites
(the pairing), and the metric is recomputed over each resample: pooled over all the resample's
windows for AUROC, pooled Pk and boundary F1, because those are not means of per-document numbers.
The interval is the 2.5th and 97.5th percentile of the difference, with the seed and the number of
resamples in the output, the way `eval.analysis.paired_bootstrap` does it for retrieval.

Standard library only.
"""

from __future__ import annotations

import random
from typing import Sequence

from ..eval.calibration import auroc, probabilities
from ..eval.segmentation import boundary_f1, pk_parts, pooled_pk

METRICS = ("auroc", "pk_pooled", "f1")


def _hyp(margins: Sequence[float], temperature: float, threshold: float) -> list[int]:
    return [1 if p >= threshold else 0 for p in probabilities(margins, temperature)]


def metric_on(docs: Sequence[dict], metric: str, temperature: float, threshold: float) -> float:
    """`docs` are report `scores` entries; the metric pooled over them."""
    if metric == "auroc":
        return auroc([m for d in docs for m in d["margins"]], [y for d in docs for y in d["labels"]])
    hyps = [_hyp(d["margins"], temperature, threshold) for d in docs]
    refs = [d["labels"] for d in docs]
    if metric == "pk_pooled":
        return pooled_pk(pk_parts(r, h) for r, h in zip(refs, hyps))
    if metric == "f1":
        tp = fp = fn = 0
        for r, h in zip(refs, hyps):
            s = boundary_f1(r, h)
            tp, fp, fn = tp + s.tp, fp + s.fp, fn + s.fn
        return 2 * tp / (2 * tp + fp + fn) if 2 * tp + fp + fn else 0.0
    raise ValueError(f"unknown metric {metric}; have {METRICS}")


def _model_of(report: dict) -> str | None:
    """`backbone@revision` of the checkpoint a report was written from: two reports can share the name of the signal
    they stand beside (Jev's is s0's counterpart), and a comparison that named only the signal would read s0 against s0."""
    manifest = report.get("manifest") or {}
    return f"{manifest['backbone']}@{manifest.get('revision')}" if manifest.get("backbone") else None


def _scores(report: dict) -> list[dict]:
    if "scores" not in report:
        raise ValueError("this report has no per-article scores: rerun `satellite eval` with --save-scores")
    return report["scores"]


def compare(report_a: dict, report_b: dict, metric: str, n_boot: int = 2000, seed: int = 20260915) -> dict:
    """A minus B on `metric`, over the articles both reports scored (in the same order)."""
    a, b = _scores(report_a), _scores(report_b)
    if [d["doc"] for d in a] != [d["doc"] for d in b]:
        raise ValueError("the two reports do not score the same articles in the same order; a paired interval needs that")
    ta, ga = report_a["temperature"], report_a["threshold"]
    tb, gb = report_b["temperature"], report_b["threshold"]
    point_a, point_b = metric_on(a, metric, ta, ga), metric_on(b, metric, tb, gb)
    rng = random.Random(seed)
    n, diffs = len(a), []
    for _ in range(n_boot):
        idx = [rng.randrange(n) for _ in range(n)]
        try:
            diffs.append(metric_on([a[i] for i in idx], metric, ta, ga) - metric_on([b[i] for i in idx], metric, tb, gb))
        except ValueError:                       # a resample with no window to pool, or one class only: skipped
            continue
    if not diffs:
        raise ValueError("no resample could be scored")
    diffs.sort()
    low, high = diffs[int(0.025 * len(diffs))], diffs[min(len(diffs) - 1, int(0.975 * len(diffs)))]
    return {"metric": metric, "a": report_a.get("segmenter"), "b": report_b.get("segmenter"),
            "a_model": _model_of(report_a), "b_model": _model_of(report_b),
            "point_a": round(point_a, 4), "point_b": round(point_b, 4), "difference": round(point_a - point_b, 4),
            "low": round(low, 4), "high": round(high, 4), "excludes_zero": low > 0 or high < 0,
            "articles": n, "n_boot": len(diffs), "seed": seed, "level": 0.95}
