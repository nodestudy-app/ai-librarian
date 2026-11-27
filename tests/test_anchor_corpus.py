"""A retrieval anchor exported as a corpus: the page numbers survive, and the arms read it unchanged.

NO DOWNLOAD. Hand-made samples in the shape of each release, three items each, as in `test_anchor_loaders`.
"""

import json

import pytest

from ai_librarian import cli
from ai_librarian.eval import anchors
from ai_librarian.experiment.anchor_corpus import export_anchor_corpus
from ai_librarian.experiment.corpus import load_corpus_documents
from ai_librarian.retrieval.chunking import split_sections

_QASPER = {"1801.00001": {"title": "A paper", "full_text": [
    {"section_name": "Introduction", "paragraphs": ["We introduce the task.", "It is hard."]},
    {"section_name": "", "paragraphs": []},                                  # no name, no text: it keeps its page
    {"section_name": "Method", "paragraphs": ["# not a heading", "```", "We train a\nmodel."]},
    {"section_name": "Results", "paragraphs": ["It scores 42."]},
], "qas": [
    {"question": "What do they train?", "question_id": "q1", "answers": [{"answer": {"evidence": ["We train a\nmodel."]}}]},
    {"question": "Task and score?", "question_id": "q2", "answers": [
        {"answer": {"evidence": ["We introduce the task."]}}, {"answer": {"evidence": ["It scores 42."]}}]},
    {"question": "How hard?", "question_id": "q3", "answers": [{"answer": {"evidence": ["It is hard."]}}]},
]}, "1801.00002": {"title": "Nobody asks", "full_text": [
    {"section_name": "Only", "paragraphs": ["A distractor paragraph."]}], "qas": []}}

_MULTIHOP = [
    {"query": "Who raised and who hired?", "question_type": "inference_query", "evidence_list": [
        {"title": "Acme raises a round", "fact": "x"}, {"title": "Acme hires a CFO", "fact": "y"}]},
    {"query": "What launched?", "question_type": "comparison_query", "evidence_list": [{"title": "Launch A", "fact": "z"}]},
    {"query": "Cites an absent article", "question_type": "inference_query", "evidence_list": [{"title": "Gone", "fact": "w"}]},
]
_ARTICLES = [
    {"title": "Acme raises a round", "body": "Acme raised ten million.\n\nInvestors were happy."},
    {"title": "Acme hires a CFO", "body": "Acme hired a chief financial officer."},
    {"title": "Launch A", "body": "A launched in March."},
    {"title": "Launch A", "body": "A repeated row of the same title."},
    {"title": "Unrelated", "body": "A distractor article."},
]


@pytest.fixture
def released(tmp_path, monkeypatch):
    monkeypatch.setattr(anchors, "ANCHORS_DIR", tmp_path / "anchors")
    q = tmp_path / "anchors" / "qasper"
    q.mkdir(parents=True)
    (q / "qasper-train-v0.3.json").write_text(json.dumps(_QASPER), encoding="utf-8")
    (q / "qasper-dev-v0.3.json").write_text("{}", encoding="utf-8")
    m = tmp_path / "anchors" / "multihop_rag"
    m.mkdir()
    (m / "MultiHopRAG.json").write_text(json.dumps(_MULTIHOP), encoding="utf-8")
    (m / "corpus.json").write_text(json.dumps(_ARTICLES), encoding="utf-8")
    return tmp_path


def _questions(out):
    return [json.loads(x) for x in (out / "questions.jsonl").read_text(encoding="utf-8").splitlines()]


def test_a_page_on_disk_is_the_section_the_item_expects(released):
    out = released / "c"
    export_anchor_corpus("qasper", out)
    md = (out / "docs" / "1801.00001.md").read_text(encoding="utf-8")
    assert [h for h, _ in split_sections(md)] == ["Introduction", "Section 2", "Method", "Results"]
    by_id = {q["id"]: q for q in _questions(out)}
    assert by_id["qasper-q1"]["expect_pages"] == [3] and by_id["qasper-q1"]["expect_file"] == "1801.00001.md"
    assert by_id["qasper-q2"]["expect_pages"] == [1, 4] and by_id["qasper-q2"]["all_pages"] is True


def test_the_uncited_paper_is_a_distractor_unless_the_export_is_a_shape_check(released):
    export_anchor_corpus("qasper", released / "all")
    assert (released / "all" / "docs" / "1801.00002.md").exists()
    export_anchor_corpus("qasper", released / "few", limit=2)
    assert not (released / "few" / "docs" / "1801.00002.md").exists()
    assert len(_questions(released / "few")) == 2


def test_the_documents_read_back_with_the_text_the_run_wrote(released):
    out = released / "c"
    export_anchor_corpus("qasper", out)
    for doc in load_corpus_documents(out):
        assert doc.markdown() == (out / "docs" / doc.file).read_text(encoding="utf-8")
    labels = json.loads((out / "oracle_labels.json").read_text(encoding="utf-8"))["1801.00001.md"]
    assert sum(labels) == 3                                                  # four sections, three boundaries


def test_a_multihop_item_points_at_article_files_and_loses_nothing_silently(released):
    out = released / "m"
    manifest = export_anchor_corpus("multihop_rag", out)
    rows = _questions(out)
    assert len(rows) == 2 and rows[0]["all_pages"] is True and len(rows[0]["expect_units"]) == 2
    for file, page in rows[0]["expect_units"]:
        assert page is None and (out / "docs" / file).exists()
    assert manifest["dropped"] == {"repeated_article_titles": 1, "items_citing_an_article_not_in_corpus": 1}
    assert manifest["n"] == 4                                                # the distractor article included
    assert cli._load_questions(out / "questions.jsonl")[0].expect_units == tuple((f, None) for f, _ in rows[0]["expect_units"])


def test_the_manifest_pins_the_release_and_the_cli_writes_it(released):
    out = released / "c"
    assert cli.main(["anchors", "--name", "qasper", "--out", str(out)]) == 0
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["writer"] == "anchor:qasper" and "CC BY" in manifest["licence_note"] and "Dasigi" in manifest["citation"]
    assert len(manifest["release_files"]["qasper-train-v0.3.json"]) == 64    # the sha256 of the file read
    assert cli.main(["anchors", "--out", str(out)]) == 2                     # one anchor at a time


def test_a_segmentation_only_anchor_is_refused(released):
    assert cli.main(["anchors", "--name", "wiki50", "--out", str(released / "w")]) == 4


@pytest.mark.parametrize("name", ["qasper", "multihop_rag"])
def test_the_arms_run_on_the_export_unchanged(released, name):
    out = released / "c"
    export_anchor_corpus(name, out)
    for arm in ("B", "A"):
        report = out / f"{arm}.json"
        assert cli.main(["arm", "--arm", arm, "--corpus", str(out), "--report", str(report), "--embedder", "hashing", "--no-cache"]) == 0
        data = json.loads(report.read_text(encoding="utf-8"))
        assert data["workload"]["anchor"] == name and data["workload"]["release_files"] and data["rows"]
