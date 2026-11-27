"""Calibration of the satellite's boundary probability: ECE, temperature, threshold, AUROC."""

import math
import random

import pytest

from ai_librarian.eval.calibration import (auroc, best_f1_threshold, binary_ece, brier, fit_temperature,
                                           nll, probabilities, sigmoid)


def _draw(n, true_temperature, seed):
    """Margins whose labels were drawn from sigmoid(margin / true_temperature): calibrated at
    that temperature by construction."""
    rng = random.Random(seed)
    margins = [rng.gauss(0.0, 3.0) for _ in range(n)]
    labels = [1 if rng.random() < sigmoid(m / true_temperature) else 0 for m in margins]
    return margins, labels


def test_sigmoid_is_stable_at_the_extremes():
    assert sigmoid(0) == 0.5
    assert sigmoid(-1000) == 0.0 and sigmoid(1000) == 1.0
    assert probabilities([0.0, 2.0], 2.0) == [0.5, sigmoid(1.0)]
    with pytest.raises(ValueError):
        probabilities([1.0], 0.0)


def test_ece_is_zero_for_a_perfectly_calibrated_bin_and_large_for_a_confident_wrong_one():
    assert binary_ece([0.5] * 10, [1] * 5 + [0] * 5) == 0.0
    assert binary_ece([0.99] * 10, [0] * 10) == pytest.approx(0.99)
    assert math.isnan(binary_ece([], []))
    with pytest.raises(ValueError):
        binary_ece([0.5], [1, 0])


def test_temperature_recovers_the_one_the_labels_were_drawn_at():
    margins, labels = _draw(20_000, true_temperature=4.0, seed=3)
    t = fit_temperature(margins, labels)
    assert t == pytest.approx(4.0, rel=0.1)
    # and scaling by it beats the raw (T = 1) probabilities on every calibration score
    raw, fitted = probabilities(margins, 1.0), probabilities(margins, t)
    assert binary_ece(fitted, labels) < binary_ece(raw, labels)
    assert nll(fitted, labels) < nll(raw, labels)
    assert brier(fitted, labels) < brier(raw, labels)


def test_temperature_is_one_when_there_is_nothing_to_fit():
    assert fit_temperature([1.0, 2.0], [1, 1]) == 1.0
    assert fit_temperature([], []) == 1.0


def test_auroc_counts_ties_half_and_handles_a_single_class():
    assert auroc([0.1, 0.9], [0, 1]) == 1.0
    assert auroc([0.9, 0.1], [0, 1]) == 0.0
    assert auroc([0.5, 0.5], [0, 1]) == 0.5
    assert auroc([0.1, 0.4, 0.35, 0.8], [0, 0, 1, 1]) == 0.75
    assert math.isnan(auroc([0.1, 0.2], [0, 0]))


def test_best_f1_threshold_cuts_between_the_classes():
    probs = [0.9, 0.8, 0.7, 0.3, 0.2, 0.1]
    assert 0.3 < best_f1_threshold(probs, [1, 1, 1, 0, 0, 0]) < 0.7
    # a threshold that keeps one false positive to catch the last true boundary wins when it raises F1
    t = best_f1_threshold([0.9, 0.6, 0.5, 0.1], [1, 0, 1, 0])
    assert 0.1 < t < 0.5
    assert best_f1_threshold([0.2, 0.1], [0, 0]) == 1.0      # nothing to find: never cut


def test_a_perfectly_separated_set_has_no_interior_temperature_and_lands_on_the_lower_bound():
    """The NLL keeps falling as T shrinks when the margins already split the classes, so the search
    stops at its floor: the documented behaviour, not a failure to converge."""
    margins = [-3.0, -2.0, -1.0, 1.0, 2.0, 3.0]
    labels = [0, 0, 0, 1, 1, 1]
    t = fit_temperature(margins, labels, lo=0.05, hi=50.0)
    assert 0.05 <= t < 0.06
