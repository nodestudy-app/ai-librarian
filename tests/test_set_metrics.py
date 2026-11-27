"""Set-level metrics (decision 0005). A multi_hop question expects BOTH pages of two adjacent
sections; `page_rr` is satisfied by the first passage on either, and with a tolerance of one a
chunk on page i covers i+1 as well. These tests pin the blindness and the metric that removes it,
and the Vendi score that says how many distinct passages a sent list really holds."""

import math

from ai_librarian.eval.metrics import RetrievalItem, aggregate, covered_pages, per_item, set_rank, vendi_score
from ai_librarian.experiment import derive_questions, generate_skeleton, oracle_micro_documents, render_document
from ai_librarian.librarian import build_catalogue, select


def _item(**kw):
    base = dict(id="m", question="q", expect_file="doc.md", expect_pages=(3, 4), page_tolerance=1, all_pages=True)
    base.update(kw)
    return RetrievalItem(**base)


def _chunk(page, text="t", file="doc.md"):
    return {"file": file, "page": page, "text": text}


def test_page_rr_cannot_tell_one_page_from_two_and_coverage_can():
    it = _item()
    one = [_chunk(3, "a")]
    both = [_chunk(3, "a"), _chunk(4, "b")]
    r1, r2 = per_item(it, one), per_item(it, both)
    assert r1["page_rr"] == 1.0 and r2["page_rr"] == 1.0, "the top-1 metric scores the two lists alike"
    assert r1["coverage"] == 0.5 and r1["set_hit"] is False and r1["set_rr"] == 0.0
    assert r2["coverage"] == 1.0 and r2["set_hit"] is True and r2["set_rank"] == 1 and r2["set_rr"] == 0.5
    assert covered_pages(it, one) == {3} and set_rank(it, one) is None


def test_tolerance_does_not_leak_into_coverage():
    # page 5 is within tolerance 1 of expected page 4, so page_rank counts it; coverage does not.
    it = _item()
    r = per_item(it, [_chunk(3), _chunk(5)])
    assert r["page_rr"] == 1.0 and r["coverage"] == 0.5


def test_a_multi_page_micro_document_covers_the_set_in_one_passage():
    it = _item()
    unit = [{"file": "doc.md", "page": 3, "pages": [3, 4], "text": "both sections"}]
    r = per_item(it, unit)
    assert r["coverage"] == 1.0 and r["set_rank"] == 0 and r["set_rr"] == 1.0


def test_the_wrong_file_covers_nothing_and_any_of_items_have_no_set_metrics():
    it = _item()
    assert covered_pages(it, [_chunk(3, file="other.md"), _chunk(4, file="other.md")]) == set()
    any_of = per_item(_item(all_pages=False), [_chunk(3)])
    assert any_of["coverage"] is None and any_of["set_rr"] is None and any_of["page_rr"] == 1.0


def test_vendi_counts_distinct_passages():
    assert vendi_score([]) is None and vendi_score(["só um"]) == 1.0
    assert vendi_score(["a mesma frase inteira"] * 4) == 1.0
    disjoint = vendi_score(["alpha beta", "gamma delta", "epsilon zeta"])
    assert math.isclose(disjoint, 3.0, abs_tol=1e-3)
    mixed = vendi_score(["derivada regra cadeia", "derivada regra cadeia exemplo", "integral por partes"])
    assert 1.0 < mixed < 3.0


def test_aggregate_carries_the_set_keys_beside_the_mirror():
    it = _item()
    rows = [per_item(it, [_chunk(3, "alpha beta"), _chunk(4, "gamma delta")]), per_item(it, [_chunk(3, "alpha beta")]),
            per_item(_item(id="f", expect_pages=(2,), all_pages=False), [_chunk(2, "epsilon zeta")])]
    agg = aggregate(rows, top_k=5)
    assert agg["n_set_items"] == 2 and agg["set_coverage"] == 0.75 and agg["set_hit_rate"] == 0.5
    assert agg["set_mrr"] == 0.25 and agg["page_mrr"] == 1.0
    assert agg["mean_vendi"] == round((2.0 + 1.0 + 1.0) / 3, 4)


def test_the_oracle_catalogue_is_scored_as_a_set_on_multi_hop_items():
    """End to end on the synthetic corpus: multi_hop questions load as all_pages items, arm B's
    passages carry their `pages`, and the set metrics say something the top-1 ones cannot. The
    lexical floor is recorded, not hidden: set_mrr can only be at or below page_mrr."""
    docs = [render_document(generate_skeleton(doc_id=f"d{i}", seed=7 + i, density="dense", pages=4)) for i in range(4)]
    catalogue = build_catalogue((d.file, md) for d in docs for md in oracle_micro_documents(d))
    rows = []
    for d in docs:
        for q in derive_questions(d):
            if q.kind != "multi_hop":
                continue
            it = RetrievalItem(id=q.id, question=q.text, expect_file=q.expect_file, expect_pages=q.expect_pages,
                               page_tolerance=0, kind=q.kind, all_pages=True)
            rows.append(per_item(it, select(it.question, catalogue, top_k=5)))
    assert rows, "the corpus derives multi_hop questions"
    agg = aggregate(rows, top_k=5)
    assert agg["n_set_items"] == len(rows)
    assert agg["set_mrr"] <= agg["page_mrr"]
    assert all(r["vendi"] is not None for r in rows if r["got"])
