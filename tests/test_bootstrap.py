"""Seeded, reproducible, and honest about what it can claim."""

import pytest

from ai_librarian.eval import bootstrap_ci, paired_bootstrap


def test_same_seed_same_interval_and_point_is_the_mean():
    s = [1.0, 0.5, 0.0, 1.0, 0.33, 1.0, 0.5]
    a = bootstrap_ci(s, seed=1, n_boot=2000)
    b = bootstrap_ci(s, seed=1, n_boot=2000)
    assert a == b
    assert a.point == pytest.approx(sum(s) / len(s))
    assert a.low <= a.point <= a.high
    assert a.n == len(s) and a.n_boot == 2000 and a.seed == 1


def test_paired_interval_excludes_zero_only_for_a_consistent_gain():
    base = [0.5] * 30
    better = [0.9] * 30
    noisy = [0.5 + (0.4 if i % 2 else -0.4) for i in range(30)]
    assert paired_bootstrap(better, base, n_boot=2000).excludes_zero()
    assert not paired_bootstrap(noisy, base, n_boot=2000).excludes_zero()


def test_empty_or_misaligned_input_is_refused():
    with pytest.raises(ValueError):
        bootstrap_ci([])
    with pytest.raises(ValueError):
        paired_bootstrap([1.0, 0.0], [1.0])
