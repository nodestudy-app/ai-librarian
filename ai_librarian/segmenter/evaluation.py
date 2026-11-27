"""How far a satellite is from the reference segmentation: the E2 numbers, the same for every signal.

Per document the segmenter's boundary decisions are scored against the reference labels (the oracle's
for a synthetic corpus, the headings' for an anchor): Pk and WindowDiff, lower is better, as a mean over
documents and Pk also pooled over windows the way Koshorek et al.'s own evaluation aggregates it
(`eval.segmentation.pooled_pk`, the one that compares with their Table 2); boundary precision, recall
and F1 at exact positions, pooled; and, over every candidate boundary, the calibrated p(boundary)
scored for ranking (AUROC) and calibration (ECE, NLL, Brier), before and after the temperature.

Decision 0011 asks that every segmentation number say what it is a number of, so each report carries
the window unit, the heading level and reading it was loaded at, the threshold and temperature, and
both floors: "never split", and a seeded random segmentation with the corpus's own boundary rate.
Pk and boundary F1 are different rulers and are never compared with each other.

Torch-free: it only needs a `SatelliteSegmenter`, whose scorer may be anything with `margins`.
"""

from __future__ import annotations

import random
from typing import Sequence

from ..eval.anchors import SegmentedDocument
from ..eval.calibration import auroc, binary_ece, brier, nll, probabilities
from ..eval.segmentation import boundary_f1, pk, pk_parts, pooled_pk, window_diff
from ..experiment.oracle import boundary_labels
from ..experiment.synthetic import Document
from .satellite import SatelliteSegmenter

RANDOM_FLOOR_SEED = 20260915
RANDOM_FLOOR_DRAWS = 10


def _mean(xs: Sequence[float]) -> float:
    return sum(xs) / len(xs) if xs else float("nan")


def _pooled(refs: Sequence[list[int]], hyps: Sequence[list[int]]) -> float | None:
    try:
        return round(pooled_pk(pk_parts(r, h) for r, h in zip(refs, hyps)), 4)
    except ValueError:                       # no document was longer than its window: nothing to pool
        return None


def score_labels(refs: Sequence[list[int]], hyps: Sequence[list[int]]) -> dict:
    """Pk (mean over documents, and pooled over windows) and WindowDiff, boundary P/R/F1 pooled."""
    tp = fp = fn = 0
    for r, h in zip(refs, hyps):
        s = boundary_f1(r, h)
        tp, fp, fn = tp + s.tp, fp + s.fp, fn + s.fn
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {"pk": round(_mean([pk(r, h) for r, h in zip(refs, hyps)]), 4),
            "pk_pooled": _pooled(refs, hyps),
            "window_diff": round(_mean([window_diff(r, h) for r, h in zip(refs, hyps)]), 4),
            "precision": round(precision, 4), "recall": round(recall, 4), "f1": round(f1, 4),
            "true_boundaries": sum(sum(r) for r in refs), "predicted_boundaries": sum(sum(h) for h in hyps)}


def random_floor(refs: Sequence[list[int]], seed: int = RANDOM_FLOOR_SEED, draws: int = RANDOM_FLOOR_DRAWS) -> dict:
    """A random segmentation with the corpus's own boundary rate, averaged over seeded draws: the
    floor a segmenter that learned nothing but "how often does a topic change" would reach."""
    total = sum(len(r) for r in refs)
    rate = sum(sum(r) for r in refs) / total if total else 0.0
    rng = random.Random(seed)
    scores = [score_labels(refs, [[1 if rng.random() < rate else 0 for _ in r] for r in refs]) for _ in range(draws)]
    keys = ("pk", "window_diff", "precision", "recall", "f1")
    out = {k: round(_mean([s[k] for s in scores]), 4) for k in keys}
    pooled = [s["pk_pooled"] for s in scores if s["pk_pooled"] is not None]
    out["pk_pooled"] = round(_mean(pooled), 4) if pooled else None
    out.update({"boundary_rate": round(rate, 4), "draws": draws, "seed": seed})
    return out


def _evaluate(segmenter: SatelliteSegmenter,
              items: Sequence[tuple[str, Sequence[str], list[int], str | None]], describe: dict,
              keep_scores: bool = False) -> dict:
    manifest = segmenter.manifest
    refs, hyps, groups, scores = [], [], [], []
    margins_all: list[float] = []
    labels_all: list[int] = []
    for doc_id, sentences, ref, group in items:
        margins = segmenter.margins(sentences)
        if keep_scores:
            scores.append({"doc": doc_id, "margins": [round(m, 4) for m in margins], "labels": list(ref)})
        probs = probabilities(margins, manifest.temperature)
        refs.append(ref)
        hyps.append([1 if p >= manifest.threshold else 0 for p in probs])
        groups.append(group)
        margins_all.extend(margins)
        labels_all.extend(ref)
    cal = probabilities(margins_all, manifest.temperature)
    raw = probabilities(margins_all, 1.0)
    by_group = {g: score_labels([r for r, x in zip(refs, groups) if x == g], [h for h, x in zip(hyps, groups) if x == g])
                for g in sorted({x for x in groups if x is not None})}
    return {
        "segmenter": segmenter.name,
        **describe,
        "n_docs": len(items),
        "n_candidate_boundaries": len(labels_all),
        "threshold": manifest.threshold,
        "temperature": manifest.temperature,
        **score_labels(refs, hyps),
        "auroc": round(auroc(margins_all, labels_all), 4),
        "calibration": {"ece": round(binary_ece(cal, labels_all), 4),
                        "ece_uncalibrated": round(binary_ece(raw, labels_all), 4),
                        "nll": round(nll(cal, labels_all), 4),
                        "nll_uncalibrated": round(nll(raw, labels_all), 4),
                        "brier": round(brier(cal, labels_all), 4)},
        "by_density": by_group,
        "never_split": score_labels(refs, [[0] * len(r) for r in refs]),
        "random_floor": random_floor(refs),
        **({"scores": scores} if keep_scores else {}),
    }


def evaluate(segmenter: SatelliteSegmenter, docs: Sequence[Document], keep_scores: bool = False) -> dict:
    """A synthetic corpus, scored against the oracle's boundary labels."""
    items = [(d.skeleton.doc_id, d.sentences, boundary_labels(d), d.skeleton.density) for d in docs]
    return _evaluate(segmenter, items, {"reference": "oracle (skeleton)", "window_unit": "sentence",
                                        "heading_level": None, "reading": None}, keep_scores)


def evaluate_segmented(segmenter: SatelliteSegmenter, docs: Sequence[SegmentedDocument], *, anchor: str,
                       unit: str = "sentence", reading: dict | None = None, keep_scores: bool = False) -> dict:
    """An anchor (Wiki-727K, WIKI-50, Choi, QASPER), scored against its own headings. `reading` is the
    `load_anchor` request the documents were loaded with (heading level, preface, special lines): two Pk
    over the same release compare only when they were read the same way (decision 0011)."""
    items = [(d.doc_id, list(d.units), list(d.labels), None) for d in docs]
    return _evaluate(segmenter, items, {"reference": f"headings of {anchor}", "anchor": anchor, "window_unit": unit,
                                        "heading_level": (reading or {}).get("max_level"), "reading": reading},
                     keep_scores)
