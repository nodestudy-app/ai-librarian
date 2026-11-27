"""The public-dataset loaders, against fixtures shaped like the real releases.

NO DOWNLOAD, NO NETWORK. Each test writes a miniature release into a tmp directory in the shape the
real one ships, points `ANCHORS_DIR` at it, and reads it back. That is what makes these runnable on
a fresh checkout — and it is also the only honest way to test a loader whose input nobody may
redistribute.

WHAT THE FIXTURES ARE COPIED FROM, so a reader can check them: MultiHop-RAG's `MultiHopRAG.json` is
a list of `{query, answer, question_type, evidence_list:[{title, ..., fact}]}`; QASPER's release is
a dict keyed by arXiv id with `full_text:[{section_name, paragraphs}]` and `qas:[{question,
question_id, answers:[{answer:{evidence:[...]}}]}]`; the segmentation releases ship one document per
file with a separator LINE opening each segment. If a release changes shape, these fixtures are
where to update it — and the loader will fail loudly on a real download rather than silently, which
is what the `load_anchor` refusals are for.
"""

import json

import pytest

from ai_librarian.eval import anchors
from ai_librarian.eval.anchors import ANCHORS, SegmentedDocument, load_anchor, status, summarise
from ai_librarian.eval.metrics import per_item
from ai_librarian.eval.segmentation import pk, window_diff


@pytest.fixture
def anchor_dir(tmp_path, monkeypatch):
    monkeypatch.setattr(anchors, "ANCHORS_DIR", tmp_path)
    return tmp_path


# --- the registry ------------------------------------------------------------------------------

def test_every_anchor_declares_a_licence_a_source_and_what_it_supplies():
    """A dataset with no licence note in the registry is one nobody can decide about at release
    time, which is the decision this repository has to be able to make before it goes public."""
    for name, anchor in ANCHORS.items():
        assert anchor.licence_note.strip(), name
        assert anchor.homepage.startswith("https://"), name
        assert anchor.citation.strip(), name
        assert anchor.files, name
        assert set(anchor.kinds) <= {"retrieval", "segmentation"} and anchor.kinds, name


def test_an_absent_anchor_says_how_to_get_it_rather_than_returning_nothing(anchor_dir):
    """An empty list would read as 'this dataset has no items'. The error names the homepage and
    the licence, which is what the person running it actually needs."""
    with pytest.raises(FileNotFoundError, match="not vendored|licence|Anchors are not vendored"):
        load_anchor("qasper", "retrieval")


def test_status_reports_absence_without_downloading_anything(anchor_dir):
    st = status("multihop_rag")
    assert st["complete"] is False and set(st["files"]) == set(ANCHORS["multihop_rag"].files)


# --- MultiHop-RAG: the cross-document set ------------------------------------------------------

def _write_multihop(base):
    d = base / "multihop_rag"
    d.mkdir(parents=True)
    (d / "MultiHopRAG.json").write_text(json.dumps([
        {"query": "Which company did both articles report on?", "answer": "Acme",
         "question_type": "inference_query",
         "evidence_list": [
             {"title": "Acme raises a round", "source": "TechCrunch", "fact": "Acme raised $10M"},
             {"title": "Acme hires a CFO", "source": "Reuters", "fact": "Acme hired a CFO"},
         ]},
        # A null_query WITH evidence attached. The `evidence_list` is what makes this fixture
        # worth anything: an unanswerable row carrying no evidence is already dropped by the
        # empty-titles branch, so a fixture written that way proves the null_query filter while
        # never reaching it — measured, 2026-09-18: deleting the filter left every test green.
        {"query": "Unanswerable", "answer": "Insufficient information", "question_type": "null_query",
         "evidence_list": [{"title": "Acme raises a round", "fact": "unrelated"}]},
        {"query": "Also unanswerable", "answer": "Insufficient information",
         "question_type": "null_query", "evidence_list": []},
        {"query": "Compare the two launches", "answer": "…", "question_type": "comparison_query",
         "evidence_list": [
             {"title": "Launch A", "fact": "A launched in March"},
             {"title": "Launch B", "fact": "B launched in May"},
             {"title": "Launch A", "fact": "A sold 100 units"},
         ]},
    ]), encoding="utf-8")
    (d / "corpus.json").write_text("[]", encoding="utf-8")
    return d


def test_a_multihop_query_becomes_a_cross_document_set_item(anchor_dir):
    """THE REASON `expect_units` EXISTS. Each of these queries needs evidence from DIFFERENT
    articles; the old single-`expect_file` item could not say so, and would have called a query
    answered when one of its two articles arrived."""
    _write_multihop(anchor_dir)
    items = load_anchor("multihop_rag", "retrieval")
    # Both null_query rows are gone, and the one carrying evidence is the one that matters: an
    # unanswerable query has nothing to retrieve, so scoring it would mix "the system failed to
    # find it" with "there was nothing to find".
    assert [i.kind for i in items] == ["inference_query", "comparison_query"]
    assert not any("Unanswerable" in i.question for i in items)
    first = items[0]
    assert first.all_pages is True
    assert first.units() == (("Acme raises a round", None), ("Acme hires a CFO", None))


def test_repeated_evidence_from_one_article_is_one_unit(anchor_dir):
    """The third query cites 'Launch A' twice. Two facts from one article are ONE thing to
    retrieve; counting them twice would make coverage unreachable and quietly depress every arm."""
    _write_multihop(anchor_dir)
    comparison = load_anchor("multihop_rag", "retrieval")[1]
    assert len(comparison.units()) == 2


def test_half_the_evidence_scores_half_the_coverage(anchor_dir):
    """The metric that can see the set, on a real item shape. `page_rr` is blind here — every
    MultiHop-RAG unit is document-level, so there are no pages at all — and `coverage` is the
    number the proposal's multi-hop stratification actually reads."""
    _write_multihop(anchor_dir)
    item = load_anchor("multihop_rag", "retrieval")[0]
    one = [{"file": "Acme raises a round", "page": None, "text": "…"}]
    both = one + [{"file": "Acme hires a CFO", "page": None, "text": "…"}]
    assert per_item(item, one)["coverage"] == 0.5
    assert per_item(item, one)["set_hit"] is False
    got = per_item(item, both)
    assert got["coverage"] == 1.0 and got["set_hit"] is True and got["set_rr"] == 0.5


def test_a_wrong_article_covers_nothing(anchor_dir):
    _write_multihop(anchor_dir)
    item = load_anchor("multihop_rag", "retrieval")[0]
    assert per_item(item, [{"file": "Some other story", "page": None}])["coverage"] == 0.0


# --- QASPER: evidence text relocated to a section ----------------------------------------------

_QASPER = {
    "1801.00001": {
        "title": "A paper",
        "abstract": "…",
        "full_text": [
            {"section_name": "Introduction", "paragraphs": ["We introduce the task.", "It is hard."]},
            {"section_name": "Method", "paragraphs": ["We train a model."]},
            {"section_name": "Results", "paragraphs": ["It scores 42.", "Ablations follow."]},
        ],
        "qas": [
            {"question": "What do they train?", "question_id": "q1",
             "answers": [{"answer": {"evidence": ["We train a model."]}}]},
            {"question": "What is the task and the score?", "question_id": "q2",
             "answers": [{"answer": {"evidence": ["We introduce the task."]}},
                         {"answer": {"evidence": ["It scores 42."]}}]},
            {"question": "What does Figure 2 show?", "question_id": "q3",
             "answers": [{"answer": {"evidence": ["Figure 2: a caption that is not in full_text"]}}]},
        ],
    }
}


def _write_qasper(base):
    d = base / "qasper"
    d.mkdir(parents=True)
    (d / "qasper-train-v0.3.json").write_text(json.dumps(_QASPER), encoding="utf-8")
    return d


def test_evidence_text_is_relocated_to_its_section_index(anchor_dir):
    """A page is the 1-based section index, the same convention as `instrument.fixture_pages`, so
    a QASPER number and a pt-BR instrument number mean the same thing."""
    _write_qasper(anchor_dir)
    by_id = {i.id: i for i in load_anchor("qasper", "retrieval")}
    assert by_id["qasper-q1"].expect_pages == (2,)
    assert by_id["qasper-q1"].kind == "factual" and by_id["qasper-q1"].all_pages is False


def test_annotators_are_unioned_and_multi_section_items_become_sets(anchor_dir):
    """Two annotators gave different evidence for q2, in sections 1 and 3. A passage any annotator
    called evidence is evidence, and an item needing two sections is a set item."""
    _write_qasper(anchor_dir)
    q2 = {i.id: i for i in load_anchor("qasper", "retrieval")}["qasper-q2"]
    assert q2.expect_pages == (1, 3) and q2.all_pages is True and q2.kind == "multi_hop"


def test_evidence_that_is_not_in_the_body_is_dropped_not_guessed(anchor_dir):
    """q3's evidence is a figure caption, which `full_text` does not contain. Assigning it a
    section would put a page number on a unit no retriever can return, and the item would be
    unanswerable by construction while looking like a miss."""
    _write_qasper(anchor_dir)
    assert "qasper-q3" not in {i.id for i in load_anchor("qasper", "retrieval")}


def test_page_tolerance_is_zero_on_qasper(anchor_dir):
    """The synthetic corpus tolerates a page of slack because its sections are short and adjacent.
    A paper's sections are neither, and tolerance here would let a passage from Method count as
    Results."""
    _write_qasper(anchor_dir)
    assert all(i.page_tolerance == 0 for i in load_anchor("qasper", "retrieval"))


def test_qasper_also_loads_as_free_human_segmentation_labels(anchor_dir):
    """The finding in this module's header, as a test. Nobody annotated these boundaries — they
    are where the paper's own author started a section — and they are exact."""
    _write_qasper(anchor_dir)
    docs = load_anchor("qasper", "segmentation")
    assert len(docs) == 1
    doc = docs[0]
    assert len(doc.units) == 5 and doc.segments == 3
    assert list(doc.labels) == [0, 1, 1, 0], "a boundary before each section's first paragraph"
    assert pk(list(doc.labels), list(doc.labels)) == 0.0


# --- the marker-line segmentation releases -----------------------------------------------------

_WIKI = """========,1,preface.
Anarchism is a political philosophy.
It advocates self-governed societies.
========,2,Etymology.
The term derives from the Greek.
It was first used in the 17th century.
========,2,History.
The first anarchist movements emerged in the 19th century.
"""


def _write_wiki(base, name="wiki50", folder="wiki_50", suffix=""):
    d = base / name / folder / "part1"
    d.mkdir(parents=True)
    (d / f"doc0{suffix}").write_text(_WIKI, encoding="utf-8")
    (d / f"doc1{suffix}").write_text(_WIKI, encoding="utf-8")
    return d


def test_a_marker_line_release_parses_into_units_and_boundaries(anchor_dir):
    _write_wiki(anchor_dir)
    docs = load_anchor("wiki50")
    assert len(docs) == 2
    doc = docs[0]
    assert len(doc.units) == 5 and doc.segments == 3
    assert list(doc.labels) == [0, 1, 0, 1]


def test_a_leading_separator_does_not_become_a_boundary(anchor_dir):
    """The off-by-one that would put a boundary before the first sentence of every document in the
    corpus, shifting every Pk and leaving nothing to notice it by."""
    _write_wiki(anchor_dir)
    doc = load_anchor("wiki50")[0]
    assert len(doc.labels) == len(doc.units) - 1
    assert doc.labels[0] == 0, "the first separator opens segment 1, it does not close a segment"


def test_a_wrong_marker_is_refused_rather_than_scored(anchor_dir):
    """THE SILENT FAILURE THIS FILE EXISTS FOR. A marker that does not match the release yields one
    segment per document, all-zero labels, and a Pk that looks excellent. The loader refuses."""
    _write_wiki(anchor_dir, name="choi", folder="choi", suffix=".ref")      # Choi's documents are .ref files
    with pytest.raises(ValueError, match="not one carries a boundary|Fix the marker"):
        load_anchor("choi")


# Koshorek's Wikipedia files write `========,<level>,<title>.`: level 1 is the preface, level 2 the
# article's top-level sections, deeper numbers its sub-sections. Their paper trains and scores the
# top-level segmentation only (Table 2), and their loader keeps markers 1 and 2 by default.
_WIKI_NESTED = """========,1,preface.
Anarchism is a political philosophy.
It advocates self-governed societies.
========,2,History.
The first anarchist movements emerged in the 19th century.
========,3,Early movements.
Some early groups formed in France.
========,2,Etymology.
The term derives from the Greek.
"""


def _write_nested(base, name="wiki50", folder="wiki_50"):
    d = base / name / folder / "part1"
    d.mkdir(parents=True)
    (d / "doc0").write_text(_WIKI_NESTED, encoding="utf-8")
    return d


def test_a_sub_section_heading_is_not_a_boundary_at_the_papers_granularity(anchor_dir):
    """THE LABEL S3 TRAINS ON. Koshorek's Pk (22.13 on Wiki-727K, 18.24 on Wiki-50) is for the
    top-level segmentation. A loader that cut at every marker would score finer segments than the
    paper does, and the Pk would not compare with Table 2 while still looking like one."""
    _write_nested(anchor_dir)
    doc = load_anchor("wiki50")[0]
    assert len(doc.units) == 5
    assert list(doc.labels) == [0, 1, 0, 1], "the level-3 heading folds into the section above it"


def test_every_heading_level_is_a_boundary_only_when_asked_for(anchor_dir):
    _write_nested(anchor_dir)
    doc = load_anchor("wiki50", max_level=None)[0]
    assert list(doc.labels) == [0, 1, 1, 1]


def test_the_summary_pins_the_granularity_it_parsed_at(anchor_dir):
    """A report header that does not say which headings were cut at lets two Pk numbers over the
    same release disagree for a reason nobody can see."""
    _write_nested(anchor_dir)
    assert summarise("wiki50")["max_level"] == 2
    assert summarise("wiki50", max_level=None)["max_level"] is None
    assert summarise("wiki50")["mean_segments"] == 3.0
    assert summarise("wiki50", max_level=None)["mean_segments"] == 4.0


def test_a_release_whose_markers_carry_no_level_is_cut_at_every_marker(anchor_dir):
    """Choi's markers are a bare run of `=`: there is no depth to filter on, and the granularity
    argument must not silently drop them."""
    d = anchor_dir / "choi" / "choi" / "part1"
    d.mkdir(parents=True)
    (d / "doc0.ref").write_text("==========\nFirst topic sentence.\nStill the first topic.\n"
                                "==========\nSecond topic begins.\n", encoding="utf-8")
    doc = load_anchor("choi")[0]
    assert list(doc.labels) == [0, 1]
    assert summarise("choi")["max_level"] is None


def test_a_release_with_only_deep_headings_is_refused_with_the_granularity_in_the_message(anchor_dir):
    """If every marker is deeper than the cut, no document carries a boundary and the zero-boundary
    refusal fires; it has to name `max_level`, or the person is sent to fix a marker that is right."""
    d = anchor_dir / "wiki50" / "wiki_50" / "part1"
    d.mkdir(parents=True)
    (d / "doc0").write_text("========,3,deep.\nOne sentence.\nAnother sentence.\n"
                            "========,4,deeper.\nA third sentence.\n", encoding="utf-8")
    with pytest.raises(ValueError, match="max_level"):
        load_anchor("wiki50")


# The rest of how Koshorek's own code reads these files (wiki_loader.py, read in 2026-10-04): the
# first section is dropped before anything else, in train, dev AND test; and a sentence that has no
# word left once the release's special tokens are removed (a list item, a formula, a code snippet,
# each written as a token line) never becomes a unit. Both are off by default here; Table 1 and
# Table 2 of the paper come from a reader that applies both.
_WIKI_SPECIAL = """========,1,preface.
Intro sentence one.
***LIST***.
Intro sentence two.
========,2,History.
***LIST***.
First real sentence.
Another with ***formula*** inside it.
========,2,Tables.
***formula***.
***codice***.
========,2,Usage.
Closing sentence.
"""


def _write_one(base, text, name="wiki50", folder="wiki_50", doc="doc0"):
    d = base / name / folder / "part1"
    d.mkdir(parents=True, exist_ok=True)
    (d / doc).write_text(text, encoding="utf-8")


def test_dropping_the_preface_removes_the_first_section_and_keeps_the_boundaries_after_it(anchor_dir):
    _write_wiki(anchor_dir)
    plain = load_anchor("wiki50")[0]
    dropped = load_anchor("wiki50", drop_preface=True)[0]
    assert len(plain.units) == 5 and list(plain.labels) == [0, 1, 0, 1]
    assert dropped.units == plain.units[2:], "the two preface sentences are gone, nothing else moved"
    assert list(dropped.labels) == [0, 1]
    assert dropped.segments == 2


def test_an_empty_preface_is_the_section_removed_not_the_first_real_one(anchor_dir):
    """Koshorek's reader drops the first section even when it is empty, so a file that opens with a
    preface marker followed at once by a section marker loses nothing real. Eating the first real
    section instead would shorten exactly the documents that have no preface."""
    _write_one(anchor_dir, "========,1,preface.\n========,2,History.\nFirst real sentence.\n"
                           "Second real sentence.\n========,2,Usage.\nClosing sentence.\n")
    plain = load_anchor("wiki50")[0]
    dropped = load_anchor("wiki50", drop_preface=True)[0]
    assert dropped == plain and list(dropped.labels) == [0, 1]


def _by_name(docs):
    return {d.doc_id.rsplit("/", 1)[-1]: d for d in docs}


def test_text_before_the_first_marker_is_the_preface_when_the_file_has_no_opening_marker(anchor_dir):
    """A second document that keeps a boundary is there for the loader's own refusal: a release in
    which no document carries one is rejected, and this one would be once its preface is gone."""
    _write_one(anchor_dir, "Lead sentence one.\nLead sentence two.\n========,2,History.\n"
                           "First real sentence.\nSecond real sentence.\n")
    _write_one(anchor_dir, _WIKI, doc="real")
    plain = _by_name(load_anchor("wiki50"))["doc0"]
    dropped = _by_name(load_anchor("wiki50", drop_preface=True))["doc0"]
    assert len(plain.units) == 4 and list(plain.labels) == [0, 1, 0]
    assert dropped.units == ("First real sentence.", "Second real sentence.")
    assert list(dropped.labels) == [0]


def test_a_sub_section_heading_after_the_preface_marker_folds_into_the_preface_that_is_dropped(anchor_dir):
    """The reader deletes the deep markers before it splits, so a level-3 heading does not end the
    preface. Dropping the preface then takes its sentences too, not just the ones before the heading."""
    _write_one(anchor_dir, "========,1,preface.\n========,3,Early life.\nA sentence about early life.\n"
                           "Another preface sentence.\n========,2,History.\nFirst real sentence.\n"
                           "Second real sentence.\n")
    _write_one(anchor_dir, _WIKI, doc="real")
    dropped = _by_name(load_anchor("wiki50", drop_preface=True))["doc0"]
    assert dropped.units == ("First real sentence.", "Second real sentence.")


def test_a_document_that_is_only_a_preface_is_skipped_like_a_stub_once_the_preface_goes(anchor_dir):
    _write_one(anchor_dir, "========,1,preface.\nOne.\nTwo.\nThree.\n", doc="only_preface")
    _write_one(anchor_dir, _WIKI, doc="real")
    assert len(load_anchor("wiki50")) == 2
    kept = load_anchor("wiki50", drop_preface=True)
    assert len(kept) == 1 and kept[0].doc_id.endswith("real")


def test_special_lines_are_dropped_without_moving_a_boundary(anchor_dir):
    """A section made only of token lines vanishes, and the boundary it would have closed folds into
    the next one, the way the reader's duplicate end-of-section index collapses. A line that has
    words next to a token stays a unit."""
    _write_one(anchor_dir, _WIKI_SPECIAL)
    plain = load_anchor("wiki50")[0]
    assert len(plain.units) == 9 and list(plain.labels) == [0, 0, 1, 0, 0, 1, 0, 1]
    dropped = load_anchor("wiki50", drop_special_lines=True)[0]
    assert dropped.units == ("Intro sentence one.", "Intro sentence two.", "First real sentence.",
                             "Another with ***formula*** inside it.", "Closing sentence.")
    assert list(dropped.labels) == [0, 1, 0, 1] and dropped.segments == 3


def test_the_two_readings_compose(anchor_dir):
    _write_one(anchor_dir, _WIKI_SPECIAL)
    only_preface = load_anchor("wiki50", drop_preface=True)[0]
    assert len(only_preface.units) == 6 and list(only_preface.labels) == [0, 0, 1, 0, 1]
    both = load_anchor("wiki50", drop_preface=True, drop_special_lines=True)[0]
    assert both.units == ("First real sentence.", "Another with ***formula*** inside it.",
                          "Closing sentence.")
    assert list(both.labels) == [0, 1]


def test_the_summary_records_which_reading_was_applied(anchor_dir):
    """Table 1 and Table 2 come from one reading, and a summary that does not say which one it used
    cannot be checked against them. A request the release's format does not support (Choi has no
    preface and no special tokens) is reported as not applied rather than as honoured."""
    _write_wiki(anchor_dir)
    plain = summarise("wiki50")
    assert plain["drop_preface"] is False and plain["drop_special_lines"] is False
    both = summarise("wiki50", drop_preface=True, drop_special_lines=True)
    assert both["drop_preface"] is True and both["drop_special_lines"] is True
    assert both["max_level"] == 2
    _write_one(anchor_dir, "==========\nFirst topic sentence.\nStill the first topic.\n"
                           "==========\nSecond topic begins.\n", name="choi", folder="choi", doc="doc0.ref")
    choi = summarise("choi", drop_preface=True, drop_special_lines=True)
    assert choi["drop_preface"] is False and choi["drop_special_lines"] is False


def test_the_anchors_command_passes_the_reading_flags_through(anchor_dir, capsys):
    from ai_librarian import cli
    _write_wiki(anchor_dir)
    code = cli.main(["anchors", "--anchor", "wiki50", "--load", "--drop-preface", "--drop-special-lines"])
    out = capsys.readouterr().out
    assert code == 0
    assert '"drop_preface": true' in out and '"drop_special_lines": true' in out
    assert '"max_level": 2' in out


def test_the_labels_feed_the_segmentation_metrics_directly(anchor_dir):
    """The whole point of the shape: a human-text release and the repo's own oracle are scored by
    the same function, so a satellite's Pk on Wikipedia is comparable with its Pk on the corpus."""
    _write_wiki(anchor_dir)
    ref = list(load_anchor("wiki50")[0].labels)
    flat = [0] * len(ref)
    assert pk(ref, ref) == 0.0 and window_diff(ref, ref) == 0.0
    assert pk(ref, flat) > 0.0, "a segmenter that never splits must be penalised"


def test_a_document_with_one_unit_is_skipped_not_an_error(anchor_dir):
    d = anchor_dir / "wiki50" / "wiki_50"
    d.mkdir(parents=True)
    (d / "stub").write_text("========,1,preface.\nOnly one sentence.\n", encoding="utf-8")
    (d / "real").write_text(_WIKI, encoding="utf-8")
    assert len(load_anchor("wiki50")) == 1


def test_the_label_count_invariant_is_enforced_by_the_type():
    """`pk` raises on mismatched lengths, so an anchor that produced the wrong count would fail
    somewhere far from its cause. The dataclass refuses at construction instead."""
    with pytest.raises(ValueError, match="boundary labels"):
        SegmentedDocument("bad", ("a", "b", "c"), (1,))


# --- summaries a report can carry ---------------------------------------------------------------

def test_a_summary_describes_what_was_loaded_for_the_report_header(anchor_dir):
    """A number with no provenance does not enter the paper — the repo's own rule. This is the
    provenance for an anchor: what was read, how much of it, and the citation."""
    _write_multihop(anchor_dir)
    s = summarise("multihop_rag")
    assert s["n"] == 2 and s["set_valued"] == 2 and s["mean_evidence_units"] == 2.0
    assert "arXiv:2401.15391" in s["citation"]


# --- the release's own splits: Wiki-727K ships train, dev and test, and a load must be able to name one ---

_SPLIT_DOC = "========,1,Preface.\nintro one.\n========,2,Section.\nbody one.\nbody two.\n"


def _write_split_release(base):
    root = base / "wiki727k" / "wiki_727"
    for split in ("train", "dev", "test"):
        for i in range(3):
            d = root / split / "00" / "00" / f"{i:02d}"
            d.mkdir(parents=True)
            (d / f"{split}{i}").write_text(_SPLIT_DOC.replace("one", f"{split}{i}"), encoding="utf-8")


def test_a_split_reads_only_that_subdirectory(anchor_dir):
    _write_split_release(anchor_dir)
    for split in ("train", "dev", "test"):
        docs = anchors.load_anchor("wiki727k", "segmentation", split=split)
        assert len(docs) == 3 and all(d.doc_id.startswith(f"{split}/") or d.doc_id.startswith("00/") for d in docs)
        assert all(split in " ".join(d.units) for d in docs)          # the text is that split's own
    assert len(anchors.load_anchor("wiki727k", "segmentation")) == 9      # no split: the whole tree, as before
    assert anchors.summarise("wiki727k", "segmentation", split="dev")["split"] == "dev"


def test_without_a_split_a_limit_takes_the_first_articles_of_dev_which_is_why_the_split_exists(anchor_dir):
    _write_split_release(anchor_dir)
    first = anchors.load_anchor("wiki727k", "segmentation", limit=2)
    assert all("dev" in " ".join(d.units) for d in first)                  # path order: dev < test < train


def test_an_unknown_or_absent_split_is_refused(anchor_dir):
    _write_split_release(anchor_dir)
    with pytest.raises(ValueError, match="no split"):
        anchors.load_anchor("wiki727k", "segmentation", split="validation")
    with pytest.raises(ValueError, match="no split"):
        _write_wiki(anchor_dir)                                           # wiki50 is a test set only
        anchors.load_anchor("wiki50", "segmentation", split="test")
    import shutil
    shutil.rmtree(anchor_dir / "wiki727k" / "wiki_727" / "dev")
    with pytest.raises(FileNotFoundError, match="without its 'dev' split"):
        anchors.load_anchor("wiki727k", "segmentation", split="dev")


def test_choi_reads_only_its_ref_documents_not_the_readme_and_text_files_beside_them(tmp_path, monkeypatch):
    """The release's folder holds a README and three text files next to the `.ref` documents; each of them loaded
    as a one-segment document with no boundary (924 documents where the release has 920)."""
    from ai_librarian.eval import anchors

    root = tmp_path / "choi" / "choi"
    (root / "1" / "3-11").mkdir(parents=True)
    sep = "=========="
    for i in range(3):
        (root / "1" / "3-11" / f"{i}.ref").write_text(f"a{i} one.\n{sep}\nb{i} two.\n{sep}\nc{i} three.\n", encoding="utf-8")
    for name in ("README", "Table.txt", "experiment code.txt", "significance.txt"):
        (root / name).write_text("plain text with no segment marker at all\nand a second line\n", encoding="utf-8")
    monkeypatch.setattr(anchors, "ANCHORS_DIR", tmp_path)
    docs = anchors.load_anchor("choi", "segmentation")
    assert sorted(d.doc_id for d in docs) == ["1/3-11/0.ref", "1/3-11/1.ref", "1/3-11/2.ref"]
    assert all(d.segments == 3 for d in docs)
