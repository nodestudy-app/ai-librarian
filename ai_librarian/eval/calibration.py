"""Calibration of the satellite's boundary probability: the E2 metric the proposal asks for.

The satellite answers a binary question per sentence boundary, so its output is one number,
p(boundary). Its logit margin m = logit(boundary) - logit(no boundary) is the unit everything here
works in: a single temperature T rescales it (p = sigmoid(m / T)), which is temperature scaling for
a two-option softmax. Laya ships uncalibrated (temperature 1.0 in its config, and its own write-up
says to refit on your data), so T is fitted on a development corpus and reported next to the ECE
before and after, never on the corpus the score is reported on.

Pure standard library, like the rest of `eval/`.
"""

from __future__ import annotations

import math
from typing import Sequence


def sigmoid(x: float) -> float:
    if x >= 0:
        return 1.0 / (1.0 + math.exp(-x))
    e = math.exp(x)
    return e / (1.0 + e)


def probabilities(margins: Sequence[float], temperature: float = 1.0) -> list[float]:
    if temperature <= 0:
        raise ValueError(f"temperature must be positive, got {temperature}")
    return [sigmoid(m / temperature) for m in margins]


def binary_ece(probs: Sequence[float], labels: Sequence[int], bins: int = 15) -> float:
    """Expected calibration error of p(boundary): equal-width bins on the predicted probability, the
    gap between each bin's mean prediction and its observed boundary frequency, weighted by bin size."""
    if len(probs) != len(labels):
        raise ValueError("probs and labels must have the same length")
    n = len(probs)
    if n == 0:
        return float("nan")
    total = [0] * bins
    p_sum = [0.0] * bins
    y_sum = [0] * bins
    for p, y in zip(probs, labels):
        b = min(bins - 1, int(p * bins))
        total[b] += 1
        p_sum[b] += p
        y_sum[b] += 1 if y else 0
    return sum(abs(p_sum[b] / total[b] - y_sum[b] / total[b]) * total[b] / n
               for b in range(bins) if total[b])


def nll(probs: Sequence[float], labels: Sequence[int], eps: float = 1e-12) -> float:
    if not probs:
        return float("nan")
    return -sum(math.log(max(eps, p if y else 1.0 - p)) for p, y in zip(probs, labels)) / len(probs)


def brier(probs: Sequence[float], labels: Sequence[int]) -> float:
    if not probs:
        return float("nan")
    return sum((p - (1 if y else 0)) ** 2 for p, y in zip(probs, labels)) / len(probs)


def fit_temperature(margins: Sequence[float], labels: Sequence[int],
                    lo: float = 0.05, hi: float = 50.0, iters: int = 80) -> float:
    """The T that minimises NLL of sigmoid(margin / T): the objective is convex in 1/T, so a
    golden-section search over log T finds it. Needs both classes; otherwise T = 1 (nothing to fit).

    The search is confined to [lo, hi]. When the margins separate the classes perfectly the NLL keeps
    falling as T shrinks, there is no interior optimum, and the answer is the lower bound (about `lo`):
    a very confident model on a development set that has nothing left to teach it, which the manifest
    shows as a tiny temperature next to an ECE near zero."""
    if len(margins) != len(labels):
        raise ValueError("margins and labels must have the same length")
    if len({1 if y else 0 for y in labels}) < 2:
        return 1.0

    def loss(log_t: float) -> float:
        return nll(probabilities(margins, math.exp(log_t)), labels)

    a, b = math.log(lo), math.log(hi)
    g = (math.sqrt(5.0) - 1.0) / 2.0
    c, d = b - g * (b - a), a + g * (b - a)
    fc, fd = loss(c), loss(d)
    for _ in range(iters):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - g * (b - a)
            fc = loss(c)
        else:
            a, c, fc = c, d, fd
            d = a + g * (b - a)
            fd = loss(d)
    return math.exp((a + b) / 2.0)


def auroc(scores: Sequence[float], labels: Sequence[int]) -> float:
    """Probability that a random boundary outscores a random non-boundary (ties count half)."""
    if len(scores) != len(labels):
        raise ValueError("scores and labels must have the same length")
    pos = [s for s, y in zip(scores, labels) if y]
    neg = [s for s, y in zip(scores, labels) if not y]
    if not pos or not neg:
        return float("nan")
    order = sorted(range(len(scores)), key=lambda i: scores[i])
    ranks = [0.0] * len(scores)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and scores[order[j + 1]] == scores[order[i]]:
            j += 1
        for t in range(i, j + 1):
            ranks[order[t]] = (i + j + 2) / 2.0
        i = j + 1
    rank_sum = sum(r for r, y in zip(ranks, labels) if y)
    return (rank_sum - len(pos) * (len(pos) + 1) / 2.0) / (len(pos) * len(neg))


def best_f1_threshold(probs: Sequence[float], labels: Sequence[int]) -> float:
    """The probability cut-off that maximises boundary F1 (exact positions), chosen on a development
    set: the granularity of the segmentation is this threshold, not a retrain (decision 0007)."""
    if not any(labels):
        return 1.0
    ranked = sorted(zip(probs, labels), key=lambda t: -t[0])
    total_pos = sum(1 for _, y in ranked if y)
    best_f1, best_cut, tp = -1.0, 0.5, 0
    for k, (p, y) in enumerate(ranked, start=1):
        tp += 1 if y else 0
        if k < len(ranked) and ranked[k][0] == p:
            continue                       # only cut between distinct probabilities
        f1 = 2 * tp / (k + total_pos)
        if f1 > best_f1:
            best_f1 = f1
            nxt = ranked[k][0] if k < len(ranked) else 0.0
            best_cut = (p + nxt) / 2.0
    return best_cut
