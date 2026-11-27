"""The metric functions must agree with the reference system's harness on the shapes that matter: a miss,
a file hit on the wrong page, a near page, an on-target page, and the aggregate keys."""

from ai_librarian.eval import RetrievalItem, aggregate, file_rank, page_grade, page_rank
from ai_librarian.eval.metrics import per_item


def _item(**kw):
    base = dict(id="i", question="q", expect_file="analise_real.md", expect_pages=(3,), page_tolerance=0)
    base.update(kw)
    return RetrievalItem(**base)


def test_ranks_and_grades():
    it = _item()
    passages = [{"file": "quimica_geral.md", "page": 3}, {"file": "analise_real.md", "page": 7},
                {"file": "Analise_Real.md", "page": 3}]
    assert file_rank(it, passages) == 1               # casefolded file match, first occurrence
    assert page_rank(it, passages) == 2               # the on-target page is ranked third
    assert [page_grade(it, p) for p in passages] == [0, 1, 3]
    assert page_grade(it, {"file": "analise_real.md", "page": 5}) == 2      # two pages off: NEAR slack
    assert page_grade(it, {"file": "analise_real.md", "page": 6}) == 1      # three off: right book, wrong place


def test_per_item_and_aggregate_keys_match_the_backend():
    it = _item()
    row = per_item(it, [{"file": "analise_real.md", "page": 3}])
    assert row["rr"] == 1.0 and row["page_rr"] == 1.0 and row["page_grade"] == 3
    miss = per_item(it, [{"file": "other.md", "page": 1}])
    assert miss["rr"] == 0.0 and miss["page_rr"] == 0.0 and miss["hit"] is False
    agg = aggregate([row, miss], top_k=5)
    backend_keys = {"n", "top_k", "hit_rate", "mrr", "n_with_pages", "page_hit_rate", "page_near_rate",
                    "mean_page_grade", "page_mrr"}
    assert backend_keys <= set(agg), "the backend's keys are the mirror; they must all be here"
    # This repo's extension (decision 0005): the set-valued keys sit BESIDE the mirror, never in
    # place of it, and on one-page items they read as "no such item" rather than as a number.
    assert set(agg) - backend_keys == {"contained_mrr", "mean_sent_tokens", "n_set_items", "set_coverage", "set_hit_rate", "set_mrr", "mean_vendi",
                                         "n_with_facts", "fact_mrr", "fact_set_coverage", "fact_set_mrr"}
    assert agg["n_set_items"] == 0 and agg["set_mrr"] is None and agg["mean_vendi"] is None
    assert agg["hit_rate"] == 0.5 and agg["page_mrr"] == 0.5 and agg["mean_page_grade"] == 0.5


def test_file_level_item_has_no_page_metrics():
    it = _item(expect_pages=())
    row = per_item(it, [{"file": "analise_real.md", "page": None}])
    assert row["page_hit"] is None and row["page_rr"] is None and row["page_grade"] == 1


def test_contained_rr_reads_every_page_of_a_passage_and_page_rr_stays_the_mirror():
    """Decision 0013: a merged passage holding the expected page is a miss for the mirror and a hit beside it."""
    it = _item()
    expected = it.expect_pages[0]
    merged = {"file": "analise_real.md", "page": expected - 1, "pages": [expected - 1, expected]}
    row = per_item(it, [{"file": "other.md", "page": expected}, merged])
    assert row["page_rr"] == 0.0 and row["contained_rr"] == 0.5
    plain = per_item(it, [{"file": "analise_real.md", "page": expected}])
    assert plain["page_rr"] == plain["contained_rr"] == 1.0            # one page per passage: the two agree
    wrong = per_item(it, [{"file": "analise_real.md", "page": expected + 5, "pages": [expected + 5, expected + 6]}])
    assert wrong["contained_rr"] == 0.0
    assert aggregate([row, plain, wrong], top_k=5)["contained_mrr"] == 0.5
