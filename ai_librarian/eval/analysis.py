"""Significance by bootstrap at 95%, seeds and n fixed since the proposal.

Two shapes, and the second is the one the arms need:
  bootstrap_ci     the CI of one arm's mean over per-item scores
  paired_bootstrap the CI of the DIFFERENCE between two arms scored on the same items, resampling
                   items (not scores) so the pairing survives; the interval excluding zero is the
                   claim "arm X beats arm Y on this instrument", nothing more

Percentile intervals over a plain resample, stdlib `random` only, so the same seed reproduces the
same interval on any machine. A report that quotes an interval must quote seed, n and n_boot beside
it; `BootstrapResult` carries all three for that reason.
"""

from __future__ import annotations

import random
import statistics
from dataclasses import dataclass, asdict
from typing import Sequence

DEFAULT_SEED = 20260915          # the proposal's date; change it and every interval is a new run
DEFAULT_N_BOOT = 10_000


@dataclass(frozen=True)
class BootstrapResult:
    point: float
    low: float
    high: float
    n: int
    n_boot: int
    seed: int
    level: float
    clusters: int | None = None     # how many groups were resampled, when the resampling unit was a group

    def excludes_zero(self) -> bool:
        return self.low > 0 or self.high < 0

    def as_dict(self) -> dict:
        d = asdict(self)
        if d["clusters"] is None:       # an item-level interval reads as it did before decision 0016
            del d["clusters"]
        return d


def _percentiles(values: list[float], level: float) -> tuple[float, float]:
    values = sorted(values)
    alpha = (1 - level) / 2
    lo_i = int(alpha * (len(values) - 1))
    hi_i = int((1 - alpha) * (len(values) - 1))
    return values[lo_i], values[hi_i]


def bootstrap_ci(scores: Sequence[float], *, seed: int = DEFAULT_SEED, n_boot: int = DEFAULT_N_BOOT,
                 level: float = 0.95) -> BootstrapResult:
    if not scores:
        raise ValueError("no scores")
    rng = random.Random(seed)
    n = len(scores)
    means = [statistics.fmean(rng.choices(scores, k=n)) for _ in range(n_boot)]
    lo, hi = _percentiles(means, level)
    return BootstrapResult(statistics.fmean(scores), lo, hi, n, n_boot, seed, level)


def paired_bootstrap(a: Sequence[float], b: Sequence[float], *, seed: int = DEFAULT_SEED,
                     n_boot: int = DEFAULT_N_BOOT, level: float = 0.95,
                     groups: Sequence[str] | None = None) -> BootstrapResult:
    """CI of mean(a - b); a and b are aligned per item.

    Without `groups` the resampling unit is the item. With `groups` (one label per item, the document a question was
    derived from) it is the group: each resample draws as many groups as there are, with replacement, and averages
    the differences of every item they hold. Questions from one document share its pages, so they are not
    independent, and resampling them one by one makes the interval narrower than the data allow (decision 0016)."""
    if len(a) != len(b) or not a:
        raise ValueError("a and b must be non-empty and aligned per item")
    diffs = [x - y for x, y in zip(a, b)]
    rng = random.Random(seed)
    n = len(diffs)
    if groups is None:
        means = [statistics.fmean(rng.choices(diffs, k=n)) for _ in range(n_boot)]
        lo, hi = _percentiles(means, level)
        return BootstrapResult(statistics.fmean(diffs), lo, hi, n, n_boot, seed, level)
    if len(groups) != n:
        raise ValueError("groups must name one group per item")
    by_group: dict[str, list[float]] = {}
    for g, d in zip(groups, diffs):
        by_group.setdefault(g, []).append(d)
    clusters = [by_group[g] for g in sorted(by_group)]
    means = []
    for _ in range(n_boot):
        picked = rng.choices(clusters, k=len(clusters))
        means.append(sum(sum(c) for c in picked) / sum(len(c) for c in picked))
    lo, hi = _percentiles(means, level)
    return BootstrapResult(statistics.fmean(diffs), lo, hi, n, n_boot, seed, level, clusters=len(clusters))


def document_of(item_id: str) -> str:
    """The document a synthetic-corpus question was derived from: its id up to the first colon
    (`synth_pt_mixed_20260915_000:s03:f1:q` is a question of `synth_pt_mixed_20260915_000`)."""
    return item_id.split(":", 1)[0]
