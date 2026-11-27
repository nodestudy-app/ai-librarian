"""One selector over two units: B and F differ only in the unit of retrieval (decision 0007). No model."""

import json

import pytest

from ai_librarian import cli
from ai_librarian.experiment.oracle import MicroDocument
from ai_librarian.librarian import build_catalogue, select
from ai_librarian.librarian.selector import (CANDIDATE_K, LayaSelector, LexicalSelector, chunk_catalogue, make_selector,
                                             select_with)
from ai_librarian.retrieval import load_arms


def _catalogue():
    mds = [MicroDocument(id=f"m{i}", topic="topic", title=f"variance part {i}", text=f"Variance text number {i}. More.",
                         fact_ids=(), pages=(i + 1,)) for i in range(4)]
    return build_catalogue(((f"f{i}.md", md) for i, md in enumerate(mds)), language="en")


class _Reversing:
    name = "reversing"

    def describe(self):
        return {"name": self.name}

    def scores(self, question, passages):
        return [float(i) for i in range(len(passages))]            # the floor's last candidate first


def test_the_lexical_selector_is_the_floor_itself():
    cat = _catalogue()
    assert [p["file"] for p in select_with(LexicalSelector(), "variance", cat)] == [p["file"] for p in select("variance", cat, top_k=CANDIDATE_K)]


def test_a_selector_reorders_the_candidates_and_cannot_add_one():
    cat = _catalogue()
    floor = [p["file"] for p in select("variance", cat, top_k=CANDIDATE_K)]
    assert [p["file"] for p in select_with(_Reversing(), "variance", cat)] == floor[::-1]
    assert select_with(_Reversing(), "nothing matches this", cat) == []


def test_the_laya_selector_asks_one_question_per_candidate_with_both_texts_in_the_state():
    class Model:
        backbone, revision = "laya", "abc"

        def margins_of_states(self, states):
            self.states = states
            return [0.0, 2.0][:len(states)]

    model = Model()
    sel = LayaSelector(model=model)
    assert sel.scores("what?", [{"text": "first  passage"}, {"text": "second"}]) == [0.0, 2.0]
    assert model.states[0] == "Question: what?\nPassage: first passage"
    assert sel.describe() == {"name": "laya", "question": "noul_answers_en", "backbone": "laya", "revision": "abc"}


def test_a_reranker_orders_the_same_candidates_and_a_passage_it_did_not_score_goes_last():
    class Partial:
        name = "partial"

        def scores(self, question, documents):
            return {1: 5.0, 0: 1.0}

    sel = make_selector("overlap")
    assert sel.describe() == {"name": "overlap"} and len(sel.scores("variance", [{"text": "variance"}, {"text": "x"}])) == 2
    from ai_librarian.librarian.selector import RerankerSelector
    got = RerankerSelector(Partial()).scores("q", [{"text": "a"}, {"text": "b"}, {"text": "c"}])
    assert got[:2] == [1.0, 5.0] and got[2] == float("-inf")


def test_an_unknown_selector_is_refused():
    with pytest.raises(ValueError, match="unknown selector"):
        make_selector("menu")


def test_a_chunk_entry_points_at_its_page_and_carries_the_line_a_micro_document_has():
    cfg = load_arms()["F"].config
    cat = chunk_catalogue({"a.md": "## One\n\nFirst sentence here. Second.\n\n## Two\n\nOther text."}, cfg, language="en")
    assert [e.pages for e in cat.entries] == [(1,), (2,)]
    assert cat.entries[0].topic == "One" and cat.entries[0].summary.startswith("One. ")
    assert all(e.tokens > 0 for e in cat.entries)


def test_arm_f_is_arm_a_chunking_under_b_budget():
    arms = load_arms()
    f, a = arms["F"], arms["A"]
    assert f.path == "fixed_unit" and f.budget_from == "B" and f.top_k is None
    assert (f.config.chunk_size, f.config.chunk_overlap) == (a.config.chunk_size, a.config.chunk_overlap)


@pytest.fixture
def corpus(tmp_path):
    out = tmp_path / "c"
    assert cli.main(["corpus", "--out", str(out), "--n", "4", "--seed", "7", "--pages", "4"]) == 0
    return out


def _arm(corpus, arm, *extra):
    report = corpus / f"{arm}.json"
    code = cli.main(["arm", "--arm", arm, "--corpus", str(corpus), "--report", str(report), *extra])
    return code, json.loads(report.read_text(encoding="utf-8")) if code == 0 else None


def test_b_and_f_run_in_order_keep_the_budget_and_compare_item_by_item(corpus, capsys):
    code, b = _arm(corpus, "B")
    assert code == 0 and b["selector"] == {"name": "lexical"}
    code, f = _arm(corpus, "F")
    assert code == 0 and f["selector"] == {"name": "lexical"} and f["chunk_size"] == 2000
    budget = {r["item_id"]: r["sent_tokens"] for r in b["rows"]}
    for row, b_row in zip(f["rows"], b["rows"]):
        assert row["item_id"] == b_row["item_id"]
        assert row["k"] <= 1 or row["sent_tokens"] <= budget[row["item_id"]]     # one chunk is the floor, as in C
    assert any(r["k"] > 1 for r in f["rows"])
    # F says which B run its budget came from, because the next B run in the directory overwrites the file
    assert f["budget_run"] == {"segmenter": "oracle", "selector": {"name": "lexical"}, "items": len(b["rows"])}
    for metric in ("page_rr", "set_rr"):
        assert cli.main(["analyze", "--report", str(corpus / "B.json"), "--against", str(corpus / "F.json"),
                         "--metric", metric, "--n-boot", "50"]) == 0


def test_f_needs_b_and_refuses_another_selector(corpus, capsys, monkeypatch):
    with pytest.raises(SystemExit, match="run arm B"):
        _arm(corpus, "F")
    assert _arm(corpus, "B")[0] == 0
    monkeypatch.setattr(cli, "make_selector", lambda spec: _Reversing())
    code, _ = _arm(corpus, "F", "--selector", "other")
    assert code == 2 and "under B's selector" in capsys.readouterr().err


def test_f_runs_on_the_instrument_with_b_top_k(tmp_path):
    report = tmp_path / "F.json"
    assert cli.main(["arm", "--arm", "F", "--instrument", "--report", str(report)]) == 0
    rep = json.loads(report.read_text(encoding="utf-8"))
    assert len(rep["rows"]) == 26 and rep["selector"] == {"name": "lexical"}
