"""Pk and WindowDiff at their known values; boundary F1 with and without tolerance."""

import pytest

from ai_librarian.eval import boundary_f1, pk, pk_parts, pooled_pk, window_diff


def test_perfect_hypothesis_scores_zero_error_and_full_f1():
    ref = [0, 0, 1, 0, 0, 1, 0, 0]
    assert pk(ref, ref) == 0.0
    assert window_diff(ref, ref) == 0.0
    s = boundary_f1(ref, ref)
    assert (s.precision, s.recall, s.f1) == (1.0, 1.0, 1.0)


def test_no_boundaries_predicted_is_worst_recall_not_a_crash():
    ref = [0, 1, 0, 0, 1, 0]
    hyp = [0] * len(ref)
    s = boundary_f1(ref, hyp)
    assert s.recall == 0.0 and s.tp == 0 and s.fn == 2
    assert pk(ref, hyp) > 0 and window_diff(ref, hyp) > 0


def test_near_miss_is_forgiven_by_tolerance_and_by_window_diff_less_than_pk():
    ref = [0, 0, 1, 0, 0, 0, 1, 0, 0]
    hyp = [0, 1, 0, 0, 0, 0, 0, 1, 0]       # both boundaries off by one
    assert boundary_f1(ref, hyp, tolerance=0).f1 == 0.0
    assert boundary_f1(ref, hyp, tolerance=1).f1 == 1.0
    assert window_diff(ref, hyp, k=2) <= pk(ref, hyp, k=2) + 1e-9


def test_pk_hand_computed():
    # 5 sentences, ref boundary after sentence 2; hyp says no boundary. k=1: pairs (0,1)(1,2)(2,3)(3,4);
    # ref says (1,2) differ; hyp says all same -> 1 wrong of 4.
    assert pk([0, 1, 0, 0], [0, 0, 0, 0], k=1) == pytest.approx(0.25)


def test_length_mismatch_is_an_error():
    with pytest.raises(ValueError):
        pk([0, 1], [0, 1, 0])


# Koshorek et al. report one Pk per corpus. Their evaluation script (accuracy.py) weights each
# document's Pk by its number of windows, which is the sum of wrong windows over the sum of windows.

_FOUR_SEGMENTS = [0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0]     # 20 sentences


def test_pk_parts_are_the_two_numbers_pk_divides():
    ref = _FOUR_SEGMENTS
    hyp = [0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 0]
    wrong, total = pk_parts(ref, hyp, k=2)
    assert total == 18, "twenty sentences and a window of two leave eighteen windows"
    assert 0 < wrong < total
    assert wrong / total == pytest.approx(pk(ref, hyp, k=2))


def test_a_document_with_no_window_contributes_nothing():
    assert pk_parts([], []) == (0, 0), "one sentence has no pair to compare"
    assert pk_parts([0, 1], [0, 1], k=5) == (0, 0), "a document no longer than the window has none"


def test_pk_parts_refuse_a_length_mismatch_like_pk():
    with pytest.raises(ValueError):
        pk_parts([0, 1], [0, 1, 0])


def test_pooled_pk_weights_each_document_by_its_windows():
    """A mean of per-document Pk lets a four-sentence stub count as much as a twenty-sentence
    article, and that is not the number the paper's Table 2 reports."""
    stub_ref, stub_hyp = [0, 1, 0], [1, 0, 1]
    article = pk_parts(_FOUR_SEGMENTS, _FOUR_SEGMENTS, k=2)
    stub = pk_parts(stub_ref, stub_hyp, k=1)
    assert article == (0, 18) and stub == (3, 3)
    assert pooled_pk([article, stub]) == pytest.approx(3 / 21)
    mean_of_documents = (pk(_FOUR_SEGMENTS, _FOUR_SEGMENTS, k=2) + pk(stub_ref, stub_hyp, k=1)) / 2
    assert mean_of_documents == pytest.approx(0.5), "the two aggregations genuinely differ here"


def test_pooling_ignores_documents_without_windows():
    assert pooled_pk([(0, 18), (0, 0), (3, 3)]) == pytest.approx(3 / 21)


def test_pooling_nothing_is_an_error_and_not_a_perfect_score():
    """An empty evaluation set scored 0.0 would read as a segmenter with no errors, which is the
    silent failure the anchor loaders refuse for the same reason."""
    with pytest.raises(ValueError, match="no window"):
        pooled_pk([])
    with pytest.raises(ValueError, match="no window"):
        pooled_pk([(0, 0), (0, 0)])


def test_the_default_window_rounds_half_to_even_and_a_passed_k_overrides_it():
    """Half the mean segment length of exactly x.5 goes to the even k (2.5 to 2, 3.5 to 4), as Python's
    `round` does; a tool that rounds half up uses 3 and 4 and reads another Pk, hence the explicit `k`."""
    from ai_librarian.eval.segmentation import _default_k

    ten_sentences_two_segments = [0] * 4 + [1] + [0] * 4          # 10 sentences, 2 segments: 5 / 2 = 2.5
    fourteen_sentences_two_segments = [0] * 6 + [1] + [0] * 6     # 14 sentences, 2 segments: 7 / 2 = 3.5
    assert _default_k(ten_sentences_two_segments) == 2
    assert _default_k(fourteen_sentences_two_segments) == 4
    hyp = [0] * len(ten_sentences_two_segments)
    assert pk_parts(ten_sentences_two_segments, hyp, k=3) != pk_parts(ten_sentences_two_segments, hyp)
