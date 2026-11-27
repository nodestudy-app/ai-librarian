"""The multi-hop label audit: a question that names two topics has a competing page when either topic sits elsewhere."""

import importlib.util
import json
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location("multi_hop_labels", Path(__file__).resolve().parents[1] / "scripts" / "multi_hop_labels.py")
multi_hop_labels = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(multi_hop_labels)

from ai_librarian.experiment.skeleton import generate_skeleton
from ai_librarian.experiment.synthetic import derive_questions, render_document


def test_a_page_with_a_named_topic_that_is_not_expected_competes():
    # pages:            1    2    3    4
    topics = ["A", "B", "A", "C"]
    assert multi_hop_labels.competing_pages(topics, [1, 2]) == [3]       # A is on page 3 as well
    assert multi_hop_labels.competing_pages(topics, [2, 3]) == [1]
    assert multi_hop_labels.competing_pages(topics, [3, 4]) == [1]       # C is only on page 4, A is also on page 1


def test_distinct_topics_leave_nothing_competing():
    assert multi_hop_labels.competing_pages(["A", "B", "C", "D"], [2, 3]) == []


def test_the_audit_counts_competing_questions_and_topic_pairs_asked_twice():
    questions = [
        {"id": "f1", "kind": "factual", "expect_file": "d.md", "expect_pages": [1]},
        {"id": "m1", "kind": "multi_hop", "expect_file": "d.md", "expect_pages": [1, 2]},
        {"id": "m2", "kind": "multi_hop", "expect_file": "d.md", "expect_pages": [2, 3]},     # the same pair A,B read the other way
        {"id": "m3", "kind": "multi_hop", "expect_file": "e.md", "expect_pages": [1, 2]},
    ]
    report = multi_hop_labels.audit(questions, {"d.md": ["A", "B", "A"], "e.md": ["X", "Y"]})
    assert report["multi_hop"] == 3 and report["factual"] == 1
    assert report["with_competing_page"] == 2 and report["rate"] == 0.6667
    assert report["topic_pairs_asked_twice_in_a_document"] == 1


def test_a_real_generated_document_agrees_with_the_audit(tmp_path):
    """The generator's own output, written the way `corpus` writes it, read back by the audit."""
    (tmp_path / "skeletons").mkdir()
    rows = []
    for i in range(6):
        sk = generate_skeleton(doc_id=f"d{i}", seed=100 + i, language="en", density="dense", pages=6)
        doc = render_document(sk)
        (tmp_path / "skeletons" / f"d{i}.json").write_text(sk.to_json(), encoding="utf-8")
        rows += [{"id": q.id, "kind": q.kind, "expect_file": q.expect_file, "expect_pages": list(q.expect_pages)}
                 for q in derive_questions(doc)]
    (tmp_path / "questions.jsonl").write_text("\n".join(json.dumps(r) for r in rows) + "\n", encoding="utf-8")
    questions, topics = multi_hop_labels.load(tmp_path)
    report = multi_hop_labels.audit(questions, topics)
    assert report["multi_hop"] == sum(1 for r in rows if r["kind"] == "multi_hop") > 0
    assert report["with_competing_page"] <= report["multi_hop"]
    assert report["factual"] == sum(1 for r in rows if r["kind"] == "factual")


def test_a_corpus_without_the_skeleton_of_a_multi_hop_file_is_refused(tmp_path):
    (tmp_path / "skeletons").mkdir()
    (tmp_path / "questions.jsonl").write_text(
        json.dumps({"id": "m", "kind": "multi_hop", "expect_file": "gone.md", "expect_pages": [1, 2]}) + "\n", encoding="utf-8")
    try:
        multi_hop_labels.load(tmp_path)
    except ValueError as exc:
        assert "gone.md" in str(exc)
    else:
        raise AssertionError("a missing skeleton must be refused")


def _docs(n=40, pages=6):
    return [render_document(generate_skeleton(doc_id=f"d{i}", seed=500 + i, language="en", density="dense", pages=pages))
            for i in range(n)]


def test_the_default_rule_asks_a_multi_hop_question_only_when_its_two_topics_sit_on_no_other_page():
    kept = 0
    for doc in _docs():
        topics = [s.topic for s in doc.skeleton.sections]
        for q in derive_questions(doc):
            if q.kind == "multi_hop":
                kept += 1
                assert multi_hop_labels.competing_pages(topics, q.expect_pages) == []
    assert kept > 0                                                    # the rule narrows the set, it does not empty it


def test_the_adjacent_rule_is_the_first_corpus_and_does_have_competing_pages():
    competing = 0
    for doc in _docs():
        topics = [s.topic for s in doc.skeleton.sections]
        competing += sum(1 for q in derive_questions(doc, "adjacent")
                         if q.kind == "multi_hop" and multi_hop_labels.competing_pages(topics, q.expect_pages))
    assert competing > 0


def test_only_the_multi_hop_questions_depend_on_the_rule():
    for doc in _docs(10):
        factual = [[q for q in derive_questions(doc, rule) if q.kind == "factual"] for rule in ("unique-topics", "adjacent")]
        assert factual[0] == factual[1]
        narrow = {q.id for q in derive_questions(doc, "unique-topics") if q.kind == "multi_hop"}
        assert narrow <= {q.id for q in derive_questions(doc, "adjacent") if q.kind == "multi_hop"}


def test_an_unknown_rule_is_refused():
    try:
        derive_questions(_docs(1)[0], "nearest")
    except ValueError as exc:
        assert "unknown multi-hop rule" in str(exc)
    else:
        raise AssertionError("an unknown rule must be refused")


def test_the_corpus_command_records_its_rule_and_the_default_leaves_no_competing_page(tmp_path):
    from ai_librarian import cli

    for rule, expect_competing in (("unique-topics", False), ("adjacent", True)):
        out = tmp_path / rule
        argv = ["corpus", "--out", str(out), "--n", "30", "--seed", "11", "--pages", "6", "--density", "dense"]
        assert cli.main(argv + ["--multi-hop-rule", rule]) == 0
        assert json.loads((out / "manifest.json").read_text(encoding="utf-8"))["multi_hop_rule"] == rule
        report = multi_hop_labels.audit(*multi_hop_labels.load(out))
        assert (report["with_competing_page"] > 0) is expect_competing
        assert report["multi_hop"] > 0
