"""Segmentation quality against the oracle: the E2 metrics.

pk          Beeferman, Berger & Lafferty (1999): probability that two sentences k apart are wrongly
            classified as same-/different-segment. Lower is better; k defaults to half the mean
            reference segment length, the convention Koshorek et al. (2018) report under.
window_diff Pevzner & Hearst (2002): the fraction of windows where the boundary COUNT differs;
            penalises near-misses less than pk and never rewards under-segmentation.
boundary_f1 precision / recall / F1 over boundary positions with a tolerance (0 = exact).

All three take label sequences: one int per sentence boundary, 1 = a segment starts after it, the
shape `experiment.oracle.boundary_labels` produces and a segmenter must output.

pk_parts and pooled_pk are the two numbers `pk` divides, per document, and the corpus Pk the way
Koshorek et al.'s evaluation script (accuracy.py) aggregates it: wrong windows summed over windows
summed, and not the mean of per-document Pk.
"""

from __future__ import annotations

from collections.abc import Iterable
from dataclasses import dataclass


def boundaries_from_labels(labels: list[int]) -> list[int]:
    return [i for i, b in enumerate(labels) if b]


def _segment_ids(labels: list[int]) -> list[int]:
    """Segment id per SENTENCE (len(labels)+1 sentences)."""
    ids = [0]
    for b in labels:
        ids.append(ids[-1] + (1 if b else 0))
    return ids


def _default_k(ref: list[int]) -> int:
    """Half the mean reference segment length, in sentences, at least 1.

    `round` is Python's: a mean half-length of exactly x.5 goes to the EVEN neighbour (2.5 -> 2, 3.5 -> 4),
    not up. Another implementation that rounds half up gets a window one sentence wider on those documents
    and a slightly different Pk, so a number compared with another tool's is compared with `k` passed in."""
    n_sent = len(ref) + 1
    n_seg = sum(ref) + 1
    return max(1, round(n_sent / n_seg / 2))


def pk_parts(ref: list[int], hyp: list[int], k: int | None = None) -> tuple[int, int]:
    """(wrong windows, windows) for ONE document: the two numbers `pk` divides.

    A document with no pair to compare, a single sentence or one no longer than the window, is
    (0, 0), which adds nothing when pooled.
    """
    if len(ref) != len(hyp):
        raise ValueError("ref and hyp must have the same number of boundaries")
    if not ref:
        return 0, 0
    k = k or _default_k(ref)
    r, h = _segment_ids(ref), _segment_ids(hyp)
    n = len(r)
    if n <= k:
        return 0, 0
    wrong = sum(1 for i in range(n - k) if (r[i] == r[i + k]) != (h[i] == h[i + k]))
    return wrong, n - k


def pk(ref: list[int], hyp: list[int], k: int | None = None) -> float:
    wrong, total = pk_parts(ref, hyp, k)
    return wrong / total if total else 0.0


def pooled_pk(parts: Iterable[tuple[int, int]]) -> float:
    """Pk over a corpus: the sum of wrong windows over the sum of windows, from `pk_parts` per document.

    This is how Koshorek et al.'s accuracy.py aggregates (it weights each document's Pk by its
    window count), so it is the one that compares with their Table 2. A mean of per-document Pk
    lets a four-sentence stub count as much as a two-hundred-sentence article.

    RAISES when no document had a window: a corpus scored 0.0 because nothing could be compared
    reads as a segmenter with no errors, the failure the anchor loaders refuse for the same reason.
    """
    wrong = total = 0
    for w, t in parts:
        wrong += w
        total += t
    if not total:
        raise ValueError("no window to pool: every document was no longer than its window, or there were none")
    return wrong / total


def window_diff(ref: list[int], hyp: list[int], k: int | None = None) -> float:
    if len(ref) != len(hyp):
        raise ValueError("ref and hyp must have the same number of boundaries")
    if not ref:
        return 0.0
    k = k or _default_k(ref)
    n = len(ref)
    if n < k:
        return float(sum(ref) != sum(hyp))
    wrong = sum(1 for i in range(n - k + 1) if sum(ref[i:i + k]) != sum(hyp[i:i + k]))
    return wrong / (n - k + 1)


@dataclass(frozen=True)
class BoundaryScore:
    precision: float
    recall: float
    f1: float
    tp: int
    fp: int
    fn: int


def boundary_f1(ref: list[int], hyp: list[int], tolerance: int = 0) -> BoundaryScore:
    if len(ref) != len(hyp):
        raise ValueError("ref and hyp must have the same number of boundaries")
    ref_pos = boundaries_from_labels(ref)
    hyp_pos = boundaries_from_labels(hyp)
    unmatched = list(ref_pos)
    tp = 0
    for h in hyp_pos:
        match = next((r for r in unmatched if abs(r - h) <= tolerance), None)
        if match is not None:
            unmatched.remove(match)
            tp += 1
    fp = len(hyp_pos) - tp
    fn = len(ref_pos) - tp
    precision = tp / (tp + fp) if tp + fp else (1.0 if not ref_pos else 0.0)
    recall = tp / (tp + fn) if tp + fn else 1.0
    f1 = (2 * precision * recall / (precision + recall)) if precision + recall else 0.0
    return BoundaryScore(precision, recall, f1, tp, fp, fn)
