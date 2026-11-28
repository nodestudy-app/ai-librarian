"""The statistics of the confirmatory analysis of phase 2a (`docs/fase-2/preregistro-2a.md`, sections 6, 7 and 8.1).

Nothing here changes `ai_librarian.eval.analysis` (the recorded reports depend on `paired_bootstrap`); this module adds
what the pre-registration needs beyond it, all of it on numpy:

  boot_distribution   the bootstrap of a ratio of sums (mean of the per-question differences) resampling documents
                      within each corpus ("stratified", the pre-registered scheme) or corpora first and documents next
                      ("two_stage", a sensitivity). The resampling weights depend only on the strata sizes, the number
                      of resamples and the seed, so two calls with the same arguments see the same resamples: a curve's
                      points, computed in different calls, still come from one resample.
  summarise           point, 95% interval, 90% interval, two-sided p (floor 1/n_boot), the two one-sided p of TOST
  holm                Holm's step-down adjustment
  random_effects      DerSimonian-Laird with the Hartung-Knapp interval (k - 1 degrees of freedom), tau and I^2
  curve_band          the simultaneous max-t band of a curve over one resample, the intersection-union p of crossing
                      zero, and the crossing's position (linear in log2 of the axis) with its percentile interval

The percentile convention is the one of `analysis._percentiles` (index int(alpha * (n - 1)) of the sorted values), so an
interval here and one there differ only by the resampling.
"""

from __future__ import annotations

import math
from statistics import NormalDist

import numpy as np

SEED = 20260915
N_CONFIRMATORY = 50_000
N_OTHER = 10_000
DELTA = 0.05
CHUNK = 5_000


# --------------------------------------------------------------------------------------------- the bootstrap

def boot_distribution(S: np.ndarray, N: np.ndarray, sizes: list[int], *, n_boot: int, seed: int = SEED,
                      scheme: str = "stratified") -> np.ndarray:
    """`(n_boot, E)` resampled means. `S` and `N` are `(D, E)`: per document (rows, corpus after corpus, `sizes[c]` of
    them in corpus c) the sum of the differences and the number of questions, for each of E estimands. A resample
    draws, in every corpus, as many documents as it has, with replacement, and returns sum(S drawn) / sum(N drawn);
    NaN when no question was drawn. Resamples are made `CHUNK` at a time from one generator, so the first 10 000 of a
    50 000 run are the 10 000 run."""
    S = np.asarray(S, dtype=float).reshape(len(S), -1)
    N = np.asarray(N, dtype=float).reshape(len(N), -1)
    if S.shape != N.shape or S.shape[0] != sum(sizes):
        raise ValueError("S and N must be (documents, estimands) and the sizes must add up to the documents")
    rng = np.random.default_rng(seed)
    out = np.empty((n_boot, S.shape[1]))
    done = 0
    k = len(sizes)
    while done < n_boot:
        m = min(CHUNK, n_boot - done)
        if scheme == "stratified":
            W = np.concatenate([rng.multinomial(d, np.full(d, 1.0 / d), size=m) for d in sizes], axis=1)
        elif scheme == "two_stage":
            drawn = rng.multinomial(k, np.full(k, 1.0 / k), size=m)             # how many times each corpus came up
            W = np.concatenate([rng.multinomial(drawn[:, c] * d, np.full(d, 1.0 / d))   # that many resamples of it
                                for c, d in enumerate(sizes)], axis=1)
        else:
            raise ValueError(f"unknown scheme {scheme!r}")
        num, den = W @ S, W @ N
        with np.errstate(divide="ignore", invalid="ignore"):
            out[done:done + m] = np.where(den > 0, num / np.where(den > 0, den, 1.0), np.nan)
        done += m
    return out


def point_estimates(S: np.ndarray, N: np.ndarray) -> np.ndarray:
    S = np.asarray(S, dtype=float).reshape(len(S), -1)
    N = np.asarray(N, dtype=float).reshape(len(N), -1)
    den = N.sum(axis=0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(den > 0, S.sum(axis=0) / np.where(den > 0, den, 1.0), np.nan)


def _index(n: int, level: float) -> tuple[int, int]:
    alpha = (1 - level) / 2
    return int(alpha * (n - 1)), int((1 - alpha) * (n - 1))


def summarise(col: np.ndarray, point: float, *, delta: float = DELTA) -> dict:
    """What one estimand's resamples say: 95% and 90% percentile intervals, the standard deviation, the two-sided p of
    zero (2 * min(P*(d <= 0), P*(d >= 0)), never below 1/n) and the TOST p (the larger one-sided p against -delta and
    +delta, never below 1/n).

    `p_ni` is the one-sided p of non-inferiority, H0: difference <= -delta against H1: difference > -delta. It is the
    lower half of TOST in the same percentile convention as the other p: P*(d <= -delta), never below 1/n (the
    shift form, P*(d* - d_hat >= d_hat + delta), agrees with it when the resamples are symmetric about the point). No
    factor 2: the test is one-sided."""
    col = np.asarray(col, dtype=float)
    col = col[~np.isnan(col)]
    n = len(col)
    if n == 0:
        return {"point": None, "n_valid": 0}
    s = np.sort(col)
    lo, hi = _index(n, 0.95)
    lo9, hi9 = _index(n, 0.90)
    floor = 1.0 / n
    p = min(1.0, max(floor, 2 * min(float(np.mean(col <= 0)), float(np.mean(col >= 0)))))
    p_lo = float(np.mean(col <= -delta))          # evidence against "the difference is at most -delta"
    p_hi = float(np.mean(col >= delta))           # evidence against "the difference is at least +delta"
    return {"point": float(point), "low": float(s[lo]), "high": float(s[hi]), "low90": float(s[lo9]),
            "high90": float(s[hi9]), "sd": float(col.std(ddof=1)) if n > 1 else 0.0, "p": p,
            "p_tost": min(1.0, max(floor, max(p_lo, p_hi))), "p_ni": min(1.0, max(floor, p_lo)),
            "n_boot": n, "n_valid": n}


def summaries(S: np.ndarray, N: np.ndarray, sizes: list[int], *, n_boot: int, seed: int = SEED, scheme: str = "stratified",
              delta: float = DELTA, batch: int = 128) -> list[dict]:
    """`summarise` for every column of S and N, the columns taken `batch` at a time (the resamples are the same in
    every batch, so the columns stay on one resample)."""
    S = np.asarray(S, dtype=float).reshape(len(S), -1)
    N = np.asarray(N, dtype=float).reshape(len(N), -1)
    points = point_estimates(S, N)
    out = []
    for a in range(0, S.shape[1], batch):
        dist = boot_distribution(S[:, a:a + batch], N[:, a:a + batch], sizes, n_boot=n_boot, seed=seed, scheme=scheme)
        out += [summarise(dist[:, j], points[a + j], delta=delta) for j in range(dist.shape[1])]
    return out


def holm(ps: list[float]) -> list[float]:
    """Holm's adjusted p, in the order given."""
    m = len(ps)
    order = sorted(range(m), key=lambda i: ps[i])
    adjusted, running = [0.0] * m, 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * ps[i]))
        adjusted[i] = running
    return adjusted


def minimum_detectable(sd: float, *, alpha: float = 0.05, power: float = 0.80) -> float:
    """The smallest true effect a two-sided test at `alpha` detects with `power` when the standard error is `sd`."""
    z = NormalDist().inv_cdf
    return (z(1 - alpha / 2) + z(power)) * sd


def equivalence_margin_needed(sd: float, *, alpha: float = 0.05, power: float = 0.80) -> float:
    """The smallest margin delta for which TOST at `alpha` (two one-sided tests, the 90% interval at 0.05) declares
    equivalence with probability `power` when the true difference is zero: (z_{1-alpha} + z_{1-(1-power)/2}) * sd.
    A cell whose value exceeds delta has no power for equivalence (pre-registration, section 7)."""
    z = NormalDist().inv_cdf
    return (z(1 - alpha) + z(1 - (1 - power) / 2)) * sd


def noninferiority_margin_needed(sd: float, *, alpha: float = 0.05, power: float = 0.80) -> float:
    """The smallest margin delta for which the one-sided non-inferiority test at `alpha` declares non-inferiority with
    probability `power` when the true difference is zero: (z_{1-alpha} + z_{power}) * sd. A cell whose value exceeds
    delta has no power for non-inferiority."""
    z = NormalDist().inv_cdf
    return (z(1 - alpha) + z(power)) * sd


# ------------------------------------------------------------------- Student's t, for the Hartung-Knapp interval

def _betacf(a: float, b: float, x: float) -> float:
    tiny, qab, qap, qam = 1e-300, a + b, a + 1.0, a - 1.0
    c, d = 1.0, 1.0 - qab * x / qap
    d = 1.0 / (d if abs(d) > tiny else tiny)
    h = d
    for m in range(1, 400):
        m2 = 2 * m
        aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1.0 + aa * d
        d = 1.0 / (d if abs(d) > tiny else tiny)
        c = 1.0 + aa / c
        c = c if abs(c) > tiny else tiny
        delta = d * c
        h *= delta
        if abs(delta - 1.0) < 1e-14:
            break
    return h


def _betai(a: float, b: float, x: float) -> float:
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    front = math.exp(math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log1p(-x))
    if x < (a + 1.0) / (a + b + 2.0):
        return front * _betacf(a, b, x) / a
    return 1.0 - front * _betacf(b, a, 1.0 - x) / b


def t_cdf(x: float, df: float) -> float:
    tail = 0.5 * _betai(df / 2.0, 0.5, df / (df + x * x))
    return 1.0 - tail if x > 0 else tail


def t_ppf(p: float, df: float) -> float:
    lo, hi = -1e7, 1e7
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if t_cdf(mid, df) < p else (lo, mid)
    return (lo + hi) / 2


# --------------------------------------------------------------------------------------------- meta-analysis

def linearised_variance(S: np.ndarray, N: np.ndarray) -> tuple[float, float, int] | None:
    """(mean, variance of the mean, documents) of one corpus' ratio of sums as the document bootstrap sees it:
    J / (J - 1) * sum_j (S_j - theta * N_j)^2 / (sum_j N_j)^2, over the J documents that have questions."""
    keep = np.asarray(N) > 0
    j = int(keep.sum())
    if j < 2:
        return None
    s, n = np.asarray(S, dtype=float)[keep], np.asarray(N, dtype=float)[keep]
    theta = s.sum() / n.sum()
    return float(theta), float(j / (j - 1) * np.sum((s - theta * n) ** 2) / n.sum() ** 2), j


def random_effects(theta: list[float], var: list[float], *, level: float = 0.95, tau2: float | None = None) -> dict | None:
    """DerSimonian-Laird random effects over the corpora's means, with the Hartung-Knapp interval (variance
    sum w*_i (theta_i - mu)^2 / ((k - 1) sum w*_i), Student's t with k - 1 degrees of freedom). tau is the square root
    of the between-corpora variance, I^2 the share of Cochran's Q beyond its degrees of freedom. `tau2` replaces the
    DerSimonian-Laird estimate by a given one (used by the tests to check the weighting and the Hartung-Knapp step
    against a published fit with another estimator); `se` is the usual random-effects standard error, 1 / sqrt(sum w*),
    and `se_hk` the Hartung-Knapp one."""
    k = len(theta)
    if k < 2:
        return None
    var = [max(v, 1e-12) for v in var]
    w = [1.0 / v for v in var]
    sw = sum(w)
    fixed = sum(wi * t for wi, t in zip(w, theta)) / sw
    q = sum(wi * (t - fixed) ** 2 for wi, t in zip(w, theta))
    c = sw - sum(wi * wi for wi in w) / sw
    if tau2 is None:
        tau2 = max(0.0, (q - (k - 1)) / c) if c > 0 else 0.0
    ws = [1.0 / (v + tau2) for v in var]
    mu = sum(wi * t for wi, t in zip(ws, theta)) / sum(ws)
    hk_var = sum(wi * (t - mu) ** 2 for wi, t in zip(ws, theta)) / ((k - 1) * sum(ws))
    half = t_ppf(1 - (1 - level) / 2, k - 1) * math.sqrt(hk_var)
    if hk_var > 0:
        p = 2 * (1 - t_cdf(abs(mu) / math.sqrt(hk_var), k - 1))
    else:
        p = 1.0 if mu == 0 else 0.0
    return {"k": k, "mu": mu, "low": mu - half, "high": mu + half, "p": min(1.0, max(0.0, p)), "df": k - 1,
            "se": math.sqrt(1.0 / sum(ws)), "se_hk": math.sqrt(hk_var), "fixed": fixed,
            "tau": math.sqrt(tau2), "tau2": tau2, "q": q, "i2": max(0.0, (q - (k - 1)) / q) if q > 0 else 0.0}


# ----------------------------------------------------------------------------------------- curves and crossings

def crossings(xs: list[float], d: np.ndarray) -> list[tuple[int, float]]:
    """The sign changes of a curve (xs ascending, differences `d`): `(direction, position)` where direction is +1 for
    positive-then-negative and -1 for negative-then-positive, the position linear between the two points around it."""
    out = []
    for i in range(len(d) - 1):
        if d[i] * d[i + 1] < 0:
            out.append((1 if d[i] > 0 else -1, xs[i] + (xs[i + 1] - xs[i]) * d[i] / (d[i] - d[i + 1])))
    return out


def curve_band(dist: np.ndarray, point: np.ndarray, xs: list[float], *, level: float = 0.95, log_axis: bool = True) -> dict:
    """The curve whose points are the columns of `dist` (all from one resample) and whose estimates are `point`.

    Band: with s_k the resampled standard deviation of point k, M_b = max_k |d*_kb - d_k| / s_k and c its `level`
    quantile (one-sided in M, which already takes both signs through the absolute value, pre-registration 8.1): index
    n - ceil(alpha n) of the sorted M_b, alpha = 1 - level, the smallest value with fewer than alpha n resamples above
    it; the band is d_k +- c s_k. Its p is the intersection-union one: the larger of the two one-sided p, each the share
    of resamples with M_b at or above the largest standardised estimate of that sign, never below 1 / n. The curve
    crosses zero when both one-sided p are below alpha; with that index this is the same as the band lying wholly
    above zero at one point and wholly below at another (the band excludes zero at k exactly when c is below
    |d_k| / s_k), except for rounding when |d_k| / s_k equals c, where the p decides. Crossing positions are linear in log2 of the axis when `log_axis`
    and the axis is positive; each crossing of the point estimates gets the interval, percentile 2.5 to 97.5, of the
    same-direction crossing in the resamples, where a resample without one counts as lying beyond the grid's end on the
    side its curve points to (an infinite value, so the interval is open on that side when it is more than 2.5% of them)."""
    dist = np.asarray(dist, dtype=float)
    dist = dist[~np.isnan(dist).any(axis=1)]
    point = np.asarray(point, dtype=float)
    n, K = dist.shape
    sd = np.maximum(dist.std(axis=0, ddof=1), 1e-12)
    M = (np.abs(dist - point) / sd).max(axis=1)
    alpha = round(1.0 - level, 12)
    c = float(np.sort(M)[min(n - 1, max(0, n - math.ceil(alpha * n - 1e-9)))])
    lo, hi = point - c * sd, point + c * sd
    t_pos = float(np.max(point / sd)) if np.any(point > 0) else None
    t_neg = float(np.max(-point / sd)) if np.any(point < 0) else None
    floor = 1.0 / n
    p_pos = max(floor, float(np.mean(M >= t_pos))) if t_pos is not None else 1.0
    p_neg = max(floor, float(np.mean(M >= t_neg))) if t_neg is not None else 1.0
    log = log_axis and all(x > 0 for x in xs)
    pos_x = [math.log2(x) for x in xs] if log else [float(x) for x in xs]
    back = (lambda v: 2.0 ** v) if log else (lambda v: v)
    out = {"n_boot": n, "c": c, "band": [{"x": xs[k], "low": float(lo[k]), "high": float(hi[k]), "sd": float(sd[k])}
                                        for k in range(K)],
           "p_pos": p_pos, "p_neg": p_neg, "p": min(1.0, max(p_pos, p_neg)),
           "crosses": bool(p_pos < alpha and p_neg < alpha), "axis": "log2" if log else "linear"}
    # crossings of the resamples, per transition
    prod = dist[:, :-1] * dist[:, 1:]
    changed = prod < 0
    with np.errstate(divide="ignore", invalid="ignore"):
        frac = dist[:, :-1] / (dist[:, :-1] - dist[:, 1:])
    gap = np.array(pos_x[1:]) - np.array(pos_x[:-1])
    where = np.array(pos_x[:-1]) + gap * frac
    direction = np.where(dist[:, :-1] > 0, 1, -1)
    out["share_without_crossing"] = float(np.mean(~changed.any(axis=1)))
    found, seen = [], {1: 0, -1: 0}
    for dirn, x_point in crossings(pos_x, point):
        order = seen[dirn]
        seen[dirn] += 1
        hit = changed & (direction == dirn)
        rank = np.cumsum(hit, axis=1)
        pick = hit & (rank == order + 1)
        has = pick.any(axis=1)
        value = np.where(has, where[np.arange(n), np.argmax(pick, axis=1)], np.nan)
        # no such crossing: the curve ended beyond the grid on the side it points to
        first = dist[:, 0]
        left = (first <= 0) if dirn == 1 else (first >= 0)
        value = np.where(has, value, np.where(left, -np.inf, np.inf))
        s = np.sort(value)
        a, b = _index(n, 0.95)
        low, high = float(s[a]), float(s[b])
        found.append({"direction": "positive_to_negative" if dirn == 1 else "negative_to_positive",
                      "position": back(x_point), "low": None if math.isinf(low) else back(low),
                      "high": None if math.isinf(high) else back(high), "low_open": math.isinf(low),
                      "high_open": math.isinf(high), "share_found": float(np.mean(has)),
                      "share_beyond_low": float(np.mean(~has & left)), "share_beyond_high": float(np.mean(~has & ~left))})
    out["crossings"] = found
    return out
