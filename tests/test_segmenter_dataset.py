"""Tests for segmenter dataset extraction, window generation and document partitioning."""

import tempfile
from pathlib import Path
import pytest

from ai_librarian.experiment import (
    TemplateWriter,
    boundary_labels,
    generate_skeleton,
    oracle_micro_documents,
    render_document,
)
from ai_librarian.segmenter import (
    OracleSegmenter,
    boundaries_to_micro_documents,
    extract_boundary_samples,
    load_samples_jsonl,
    save_samples_jsonl,
    split_samples,
)
from ai_librarian.segmenter.dataset import load_corpus_samples


def test_extract_boundary_samples_shallow_document():
    sk = generate_skeleton(doc_id="shallow_doc", seed=42, density="shallow", pages=4)
    doc = render_document(sk, TemplateWriter())
    samples = extract_boundary_samples(doc, window_size=1)

    assert len(samples) == len(doc.sentences) - 1
    # Shallow document has zero topic transitions
    assert sum(s.label for s in samples) == 0
    assert all(len(s.left_sentences) == 1 for s in samples)
    assert all(len(s.right_sentences) == 1 for s in samples)
    assert all(s.doc_id == "shallow_doc" for s in samples)


def test_extract_boundary_samples_dense_document_and_window_size():
    sk = generate_skeleton(doc_id="dense_doc", seed=99, density="dense", pages=6)
    doc = render_document(sk, TemplateWriter())
    labels = boundary_labels(doc)

    samples_w1 = extract_boundary_samples(doc, window_size=1)
    assert len(samples_w1) == len(labels)
    assert [s.label for s in samples_w1] == labels

    samples_w2 = extract_boundary_samples(doc, window_size=2)
    assert len(samples_w2) == len(labels)
    # Window size 2 captures up to 2 sentences on each side
    assert len(samples_w2[0].left_sentences) == 1  # first boundary has only 1 sentence before
    assert len(samples_w2[1].left_sentences) == 2
    assert samples_w2[0].right_sentences == tuple(doc.sentences[1:3])


def test_boundaries_to_micro_documents_matching_oracle():
    sk = generate_skeleton(doc_id="dense_doc", seed=101, density="dense", pages=4)
    doc = render_document(sk, TemplateWriter())
    labels = boundary_labels(doc)

    oracle_units = oracle_micro_documents(doc)
    sliced_units = boundaries_to_micro_documents(doc, labels)

    assert len(sliced_units) == len(oracle_units)
    for s_unit, o_unit in zip(sliced_units, oracle_units):
        assert s_unit.text == o_unit.text
        assert s_unit.pages == o_unit.pages


def test_boundaries_to_micro_documents_all_zeros():
    sk = generate_skeleton(doc_id="zero_doc", seed=12, density="shallow", pages=3)
    doc = render_document(sk, TemplateWriter())
    zeros = [0] * (len(doc.sentences) - 1)

    units = boundaries_to_micro_documents(doc, zeros)
    assert len(units) == 1
    assert units[0].text == " ".join(doc.sentences)
    assert units[0].pages == (1, 2, 3)


def test_boundaries_to_micro_documents_length_validation():
    sk = generate_skeleton(doc_id="doc_val", seed=1, density="shallow", pages=2)
    doc = render_document(sk, TemplateWriter())

    with pytest.raises(ValueError):
        boundaries_to_micro_documents(doc, [0])  # wrong length


def test_split_samples_prevents_document_leakage():
    samples = []
    for i in range(5):
        sk = generate_skeleton(doc_id=f"doc_{i}", seed=i, density="dense", pages=2)
        doc = render_document(sk, TemplateWriter())
        samples.extend(extract_boundary_samples(doc, window_size=1))

    train, val = split_samples(samples, train_ratio=0.6, seed=123)
    train_docs = {s.doc_id for s in train}
    val_docs = {s.doc_id for s in val}

    assert train_docs.isdisjoint(val_docs)
    assert len(train_docs) + len(val_docs) == 5
    assert len(train) + len(val) == len(samples)


def test_jsonl_round_trip():
    sk = generate_skeleton(doc_id="rt_doc", seed=55, density="dense", pages=3)
    doc = render_document(sk, TemplateWriter())
    original = extract_boundary_samples(doc, window_size=2)

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_path = Path(tmpdir) / "samples.jsonl"
        save_samples_jsonl(original, tmp_path)
        loaded = load_samples_jsonl(tmp_path)

        assert len(loaded) == len(original)
        assert loaded == original


def test_oracle_segmenter_protocol():
    segmenter = OracleSegmenter()
    assert segmenter.name == "oracle"

    sk = generate_skeleton(doc_id="test_oracle", seed=77, density="dense", pages=3)
    doc = render_document(sk, TemplateWriter())
    units = segmenter.segment(doc)
    assert units == oracle_micro_documents(doc)


def test_extract_segmented_samples_from_an_anchor_document():
    from ai_librarian.eval.anchors import SegmentedDocument
    from ai_librarian.segmenter import extract_segmented_samples

    doc = SegmentedDocument(doc_id="wiki_0", units=("a", "b", "c", "d"), labels=(0, 1, 0))
    samples = extract_segmented_samples(doc, window_size=2, language="en")

    assert [s.label for s in samples] == [0, 1, 0]
    assert samples[0].left_sentences == ("a",) and samples[0].right_sentences == ("b", "c")
    assert samples[1].left_sentences == ("a", "b") and samples[1].right_sentences == ("c", "d")
    assert all(s.page == 0 and s.next_page == 0 and s.language == "en" for s in samples)
    with pytest.raises(ValueError):
        extract_segmented_samples(doc, window_size=0)


def test_anchor_samples_survive_the_jsonl_round_trip(tmp_path):
    from ai_librarian.eval.anchors import SegmentedDocument
    from ai_librarian.segmenter import extract_segmented_samples

    doc = SegmentedDocument(doc_id="wiki_1", units=("x", "y", "z"), labels=(1, 0))
    original = extract_segmented_samples(doc)
    save_samples_jsonl(original, tmp_path / "s.jsonl")
    assert load_samples_jsonl(tmp_path / "s.jsonl") == original


def test_boundary_segmenter_slices_with_the_predicted_boundaries():
    from ai_librarian.segmenter import BoundarySegmenter

    class Perfect(BoundarySegmenter):
        name = "perfect"

        def __init__(self, labels):
            self._labels = labels

        def predict_boundaries(self, sentences):
            return self._labels

    sk = generate_skeleton(doc_id="bs_doc", seed=7, density="dense", pages=4)
    doc = render_document(sk, TemplateWriter())
    units = Perfect(boundary_labels(doc)).segment(doc)
    assert [u.text for u in units] == [u.text for u in oracle_micro_documents(doc)]




def test_the_satellite_reads_the_text_a_corpus_wrote_not_a_template_re_render(tmp_path):
    """A corpus whose pages are not a function of the skeleton (an LLM wrote them) is read from its
    units/: the windows and the oracle labels follow those sentences, and a corpus of such a writer
    without units/ is refused rather than silently re-rendered with the template."""
    import json
    import shutil

    from ai_librarian import cli
    from ai_librarian.segmenter import load_corpus_documents

    out = tmp_path / "c"
    assert cli.main(["corpus", "--out", str(out), "--n", "2", "--seed", "3", "--pages", "3"]) == 0
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    manifest["writer"] = "llm:fake-model#abc"
    (out / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    units_file = next((out / "units").glob("*.json"))
    units = json.loads(units_file.read_text(encoding="utf-8"))
    first = next(iter(units))
    units[first] = ["Uma frase escrita por um modelo.", "Outra frase, de outro jeito."]
    units_file.write_text(json.dumps(units, ensure_ascii=False), encoding="utf-8")

    docs = load_corpus_documents(out)
    changed = next(d for d in docs if d.skeleton.doc_id == units_file.stem)
    assert changed.pages[0].sentences == ("Uma frase escrita por um modelo.", "Outra frase, de outro jeito.")
    samples = [s for s in load_corpus_samples(out, window_size=1) if s.doc_id == units_file.stem]
    assert samples[0].left_sentences == ("Uma frase escrita por um modelo.",)
    assert len(samples) == len(changed.sentences) - 1

    shutil.rmtree(out / "units")
    with pytest.raises(ValueError, match="cannot be re-rendered"):
        load_corpus_documents(out)
