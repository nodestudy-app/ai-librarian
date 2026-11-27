"""The satellite as a Segmenter, its manifest and its scoring, with a fake scorer (no torch, no weights)."""

import pytest

from ai_librarian.experiment import TemplateWriter, boundary_labels, generate_skeleton, oracle_micro_documents, render_document
from ai_librarian.segmenter import load_segmenter
from ai_librarian.segmenter.evaluation import evaluate, score_labels
from ai_librarian.segmenter.manifest import MANIFEST_FILE, TrainingManifest
from ai_librarian.segmenter.satellite import SatelliteSegmenter


def _doc(doc_id="sat", seed=5, density="dense", pages=4):
    return render_document(generate_skeleton(doc_id=doc_id, seed=seed, density=density, pages=pages), TemplateWriter())


def _manifest(**kw):
    base = dict(signal="s1", backbone="hub/x:sub", revision="abc", question="noul_same_en", window_size=2, seed=1)
    return TrainingManifest(**{**base, **kw})


class Oracle:
    """A scorer that knows the answer: +5 where a boundary is, -5 elsewhere."""

    def __init__(self, docs):
        self.by_sentences = {tuple(d.sentences): boundary_labels(d) for d in docs}
        self.current = None

    def bind(self, sentences):
        self.current = self.by_sentences[tuple(sentences)]

    def margins(self, windows):
        return [5.0 if y else -5.0 for y in self.current]


class BoundSatellite(SatelliteSegmenter):
    def margins(self, sentences):
        self.scorer.bind(sentences)
        return super().margins(sentences)


def test_manifest_round_trip_and_unknown_keys_are_ignored(tmp_path):
    m = _manifest(threshold=0.3, temperature=2.5, data={"train_windows": 10}, compute={"gpu": "x"})
    path = m.write(tmp_path / "ckpt")
    assert path.name == MANIFEST_FILE
    assert TrainingManifest.read(tmp_path / "ckpt") == m
    assert TrainingManifest.from_dict({**m.__dict__, "from_the_future": 1}) == m
    with pytest.raises(FileNotFoundError, match="not a satellite checkpoint"):
        TrainingManifest.read(tmp_path / "nowhere")


def test_a_perfect_scorer_makes_the_satellite_reproduce_the_oracle_micro_documents():
    doc = _doc()
    sat = BoundSatellite(Oracle([doc]), _manifest(threshold=0.5, temperature=1.0))
    assert sat.predict_boundaries(doc.sentences) == boundary_labels(doc)
    assert [u.text for u in sat.segment(doc)] == [u.text for u in oracle_micro_documents(doc)]
    assert sat.name == "s1"


def test_temperature_and_threshold_move_the_decision():
    doc = _doc()
    scorer = Oracle([doc])
    hot = BoundSatellite(scorer, _manifest(temperature=1.0, threshold=0.5))
    p = hot.boundary_probabilities(doc.sentences)
    assert max(p) > 0.99 and min(p) < 0.01
    cold = BoundSatellite(scorer, _manifest(temperature=1000.0, threshold=0.5))
    assert all(0.49 < q < 0.51 for q in cold.boundary_probabilities(doc.sentences))
    assert sum(BoundSatellite(scorer, _manifest(threshold=1.01)).predict_boundaries(doc.sentences)) == 0


def test_a_one_sentence_document_has_no_boundary_to_decide():
    sat = SatelliteSegmenter(Oracle([]), _manifest())
    assert sat.predict_boundaries(["only one sentence."]) == []


def test_evaluate_scores_a_perfect_and_a_never_splitting_satellite():
    docs = [_doc(f"d{i}", seed=i, density="dense" if i % 2 else "shallow") for i in range(6)]
    perfect = evaluate(BoundSatellite(Oracle(docs), _manifest(temperature=1.0)), docs)
    assert perfect["pk"] == 0.0 and perfect["window_diff"] == 0.0 and perfect["f1"] == 1.0
    assert perfect["auroc"] == 1.0
    assert perfect["never_split"]["recall"] == 0.0 and perfect["never_split"]["pk"] > 0.0
    assert set(perfect["by_density"]) == {"dense", "shallow"}
    assert perfect["by_density"]["shallow"]["true_boundaries"] == 0

    silent = evaluate(BoundSatellite(Oracle(docs), _manifest(threshold=1.01)), docs)
    assert silent["recall"] == 0.0 and silent["predicted_boundaries"] == 0
    assert silent["pk"] == silent["never_split"]["pk"]


def test_score_labels_pools_f1_over_documents():
    refs = [[1, 0, 0], [0, 0, 0]]
    hyps = [[1, 0, 0], [1, 0, 0]]                       # one hit, one false alarm on a one-topic document
    s = score_labels(refs, hyps)
    assert s["precision"] == 0.5 and s["recall"] == 1.0 and s["true_boundaries"] == 1


def test_load_segmenter_needs_a_checkpoint_for_the_satellite_signals(tmp_path):
    assert load_segmenter("oracle").name == "oracle"
    for name in ("s0", "s1", "s2", "s3"):
        with pytest.raises(ValueError, match="needs a trained satellite"):
            load_segmenter(name)
    with pytest.raises(ValueError, match="unknown segmenter"):
        load_segmenter("s9")
    with pytest.raises(FileNotFoundError):
        load_segmenter("s1", checkpoint=str(tmp_path / "missing"))


def test_the_question_registry_is_well_formed():
    from ai_librarian.segmenter import QUESTIONS

    assert len(QUESTIONS) >= 4
    for qid, q in QUESTIONS.items():
        assert q.id == qid and q.qtype in ("noul", "choice")
        assert q.boundary_option in (0, 1) and len(q.options()) == 2
        assert "[BOUNDARY]" in q.instructions or q.qtype == "choice"
    # both polarities and both primitives are registered, so the wording is measured, not assumed
    assert {q.qtype for q in QUESTIONS.values()} == {"noul", "choice"}
    assert {q.boundary_option for q in QUESTIONS.values()} == {0, 1}


# ---- training data assembly and calibration, with a fake model (no torch) -------------------------------

class FakeModel:
    """`margins` and `question`, the whole surface `select_question` and `calibrate` touch."""

    def __init__(self, by_question):
        self.by_question = by_question
        self.question = None

    def margins(self, windows):
        return self.by_question[self.question.id](windows)


def _dev_windows():
    from ai_librarian.segmenter.train import labelled_windows

    return labelled_windows([_doc("dev0", seed=11), _doc("dev1", seed=12)], window_size=2)


def test_labelled_windows_use_the_oracle_labels_or_a_teachers():
    from ai_librarian.segmenter.train import labelled_windows, teacher_labels

    docs = [_doc("a", seed=1), _doc("b", seed=2, density="shallow")]
    own = labelled_windows(docs, window_size=2)
    assert [y for _, y in own] == boundary_labels(docs[0]) + boundary_labels(docs[1])
    assert all(len(left) <= 2 and len(right) <= 2 for (left, right), _ in own)

    silent = {d.skeleton.doc_id: [0] * (len(d.sentences) - 1) for d in docs}
    assert sum(y for _, y in labelled_windows(docs, 2, silent)) == 0        # the teacher's labels win
    with pytest.raises(ValueError, match="teacher gave"):
        labelled_windows(docs, 2, {**silent, "a": [0]})

    sat = BoundSatellite(Oracle(docs), _manifest())
    assert teacher_labels(sat, docs) == {d.skeleton.doc_id: boundary_labels(d) for d in docs}


def test_anchor_windows_carry_the_anchors_labels_and_language():
    from ai_librarian.eval.anchors import SegmentedDocument
    from ai_librarian.segmenter.train import anchor_windows

    docs = [SegmentedDocument("w0", ("a", "b", "c"), (0, 1)), SegmentedDocument("w1", ("x", "y"), (1,))]
    out = anchor_windows(docs, window_size=1, language="en")
    assert [y for _, y in out] == [0, 1, 1]
    assert out[1][0] == (("b",), ("c",))


def test_select_question_ranks_by_dev_auroc_and_leaves_the_winner_on_the_model():
    from ai_librarian.segmenter.train import select_question

    dev = _dev_windows()
    labels = [y for _, y in dev]
    good = lambda ws: [3.0 if y else -3.0 for y in labels]                  # noqa: E731
    inverted = lambda ws: [-3.0 if y else 3.0 for y in labels]              # noqa: E731
    model = FakeModel({"noul_new_en": inverted, "noul_same_en": good, "choice_new_en": inverted,
                       "choice_same_en": inverted, "noul_new_pt": inverted, "choice_new_pt": inverted})
    qid, scores = select_question(model, dev, log=lambda _: None)
    assert qid == "noul_same_en" and scores["noul_same_en"] == 1.0 and scores["noul_new_en"] == 0.0


def test_calibrate_shrinks_an_overconfident_model_and_picks_a_threshold_between_the_classes():
    from ai_librarian.segmenter.train import calibrate

    dev = _dev_windows()
    labels = [y for _, y in dev]
    rng = __import__("random").Random(0)
    # a model that is right about 85% of the time but reports margins of +-30: badly overconfident
    margins = [(30.0 if y else -30.0) * (1 if rng.random() < 0.85 else -1) for y in labels]
    model = FakeModel({"noul_same_en": lambda ws: margins})
    model.question = __import__("ai_librarian.segmenter", fromlist=["QUESTIONS"]).QUESTIONS["noul_same_en"]
    out = calibrate(model, dev)
    assert out["temperature"] > 5.0                                  # the margins had to be shrunk
    assert out["calibration"]["dev_ece"] < out["calibration"]["dev_ece_uncalibrated"]
    assert 0.0 < out["threshold"] < 1.0


def test_the_arm_runs_with_a_satellite_checkpoint_and_the_report_carries_its_manifest(tmp_path, monkeypatch):
    """The satellite's end-to-end contract: `arm --arm B --segmenter s1 --checkpoint <dir>` runs and the report says
    how that satellite was made. The scorer is fake here; the real one is exercised by `satellite eval`."""
    import json

    from ai_librarian import cli
    from ai_librarian.segmenter import satellite as satellite_module
    from ai_librarian.segmenter.dataset import load_corpus_documents

    corpus = tmp_path / "c"
    assert cli.main(["corpus", "--out", str(corpus), "--n", "6", "--seed", "77", "--pages", "3"]) == 0
    docs = load_corpus_documents(corpus)
    manifest = _manifest(signal="s1", threshold=0.5, temperature=1.0, data={"train_windows": 9},
                         compute={"gpu": "fake"})
    monkeypatch.setattr(satellite_module, "load_satellite", lambda d: BoundSatellite(Oracle(docs), manifest))

    assert cli.main(["arm", "--arm", "B", "--corpus", str(corpus), "--report", str(tmp_path / "oracle.json")]) == 0
    assert cli.main(["arm", "--arm", "B", "--corpus", str(corpus), "--segmenter", "s1", "--checkpoint", "ckpt",
                     "--report", str(tmp_path / "s1.json")]) == 0
    oracle = json.loads((tmp_path / "oracle.json").read_text())
    s1 = json.loads((tmp_path / "s1.json").read_text())
    assert s1["segmenter"] == "s1" and s1["satellite"]["question"] == "noul_same_en"
    assert s1["satellite"]["data"] == {"train_windows": 9} and s1["satellite"]["compute"] == {"gpu": "fake"}
    assert "satellite" not in oracle
    assert [r["page_rr"] for r in s1["rows"]] == [r["page_rr"] for r in oracle["rows"]]   # a perfect scorer = the oracle

    monkeypatch.undo()
    assert cli.main(["arm", "--arm", "B", "--corpus", str(corpus), "--segmenter", "s1",
                     "--report", str(tmp_path / "x.json")]) == 3             # no checkpoint: refused, not silently the oracle


# ---- anchors: the reading S3 trains on and the report a Pk is read from (decision 0011) ----------------------

def _anchor_docs():
    from ai_librarian.eval.anchors import SegmentedDocument

    return [SegmentedDocument("w0", tuple(f"w0 sentence {i}." for i in range(12)),
                              tuple(1 if i in (3, 8) else 0 for i in range(11))),
            SegmentedDocument("w1", tuple(f"w1 sentence {i}." for i in range(9)),
                              tuple(1 if i == 4 else 0 for i in range(8)))]


class _AnchorOracle:
    def __init__(self, docs):
        self.by_units = {d.units: list(d.labels) for d in docs}
        self.current = None

    def bind(self, units):
        self.current = self.by_units[tuple(units)]

    def margins(self, windows):
        return [5.0 if y else -5.0 for y in self.current]


def test_an_anchor_report_says_what_it_is_a_number_of():
    from ai_librarian.segmenter.evaluation import evaluate_segmented

    docs = _anchor_docs()
    scorer = _AnchorOracle(docs)

    class Bound(SatelliteSegmenter):
        def margins(self, sentences):
            scorer.bind(sentences)
            return super().margins(sentences)

    reading = {"max_level": 2, "drop_preface": True, "drop_special_lines": True}
    r = evaluate_segmented(Bound(scorer, _manifest(temperature=1.0)), docs, anchor="wiki50", reading=reading)
    assert r["pk"] == 0.0 and r["pk_pooled"] == 0.0 and r["f1"] == 1.0 and r["auroc"] == 1.0
    assert r["anchor"] == "wiki50" and r["window_unit"] == "sentence" and r["heading_level"] == 2
    assert r["reading"] == reading and r["reference"] == "headings of wiki50"
    assert r["threshold"] == 0.5 and r["temperature"] == 1.0
    # both floors sit beside the number, and a perfect segmenter beats each of them
    assert r["never_split"]["pk"] > 0.0 and r["never_split"]["recall"] == 0.0
    floor = r["random_floor"]
    assert floor["pk"] > 0.0 and floor["seed"] == 20260915 and 0.0 < floor["boundary_rate"] < 1.0


def test_the_random_floor_is_deterministic_and_follows_the_corpus_boundary_rate():
    from ai_librarian.segmenter.evaluation import random_floor

    refs = [[0, 0, 1, 0, 0, 0, 1, 0, 0, 0]] * 5
    a, b = random_floor(refs), random_floor(refs)
    assert a == b and a["boundary_rate"] == 0.2
    assert random_floor([[0] * 10] * 3)["f1"] == 0.0           # nothing to find: the floor finds nothing


def test_the_pooled_pk_is_reported_and_is_the_window_weighted_one():
    from ai_librarian.eval.segmentation import pk, pk_parts, pooled_pk
    from ai_librarian.segmenter.evaluation import score_labels

    refs = [[0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0], [1, 0]]          # an 12-sentence article and a stub
    hyps = [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0]]
    s = score_labels(refs, hyps)
    assert s["pk_pooled"] == round(pooled_pk(pk_parts(r, h) for r, h in zip(refs, hyps)), 4)
    assert s["pk"] == round((pk(refs[0], hyps[0]) + pk(refs[1], hyps[1])) / 2, 4)
    assert s["pk_pooled"] != s["pk"]                           # the stub does not count as much as the article


def test_s3_is_fitted_on_the_koshorek_reading_and_the_manifest_records_it(tmp_path, monkeypatch):
    from ai_librarian import cli
    from ai_librarian.eval import anchors
    from ai_librarian.segmenter import train

    dev = tmp_path / "dev"
    assert cli.main(["corpus", "--out", str(dev), "--n", "2", "--seed", "3", "--pages", "3"]) == 0
    seen = {}

    def fake_load_anchor(name, kind=None, *, limit=None, **reading):
        seen["load"] = (name, kind, reading)
        return _anchor_docs() * 6

    def fake_fit(signal, out, dev_windows, *, train, data, **kw):
        seen["fit"] = (signal, data, len(train), len(dev_windows), kw)

    monkeypatch.setattr(anchors, "load_anchor", fake_load_anchor)
    monkeypatch.setattr(train, "fit_signal", fake_fit)
    base = ["satellite", "fit", "--signal", "s3", "--dev", str(dev), "--anchor", "wiki50", "--out", str(tmp_path / "o")]

    assert cli.main(base) == 0
    name, kind, reading = seen["load"]
    assert (name, kind) == ("wiki50", "segmentation")
    assert reading == {"max_level": 2, "drop_preface": True, "drop_special_lines": False}   # decision 0011
    signal, data, n_train, n_dev, _ = seen["fit"]
    assert signal == "s3" and data["train"]["reading"] == reading and data["dev"]["reading"] == reading
    assert n_train > 0 and n_dev > 0

    assert cli.main(base + ["--no-drop-preface", "--drop-special-lines"]) == 0
    assert seen["load"][2] == {"max_level": 2, "drop_preface": False, "drop_special_lines": True}


def test_sampled_documents_are_uniform_reproducible_and_nested():
    from ai_librarian.segmenter.train import sample_documents

    docs = [f"d{i:03d}" for i in range(200)]
    a, b = sample_documents(docs, 20, seed=1), sample_documents(docs, 20, seed=1)
    assert a == b and len(set(a)) == 20
    assert sample_documents(docs, 10, seed=1) == a[:10]                  # a smaller draw is a prefix (the curve nests)
    assert sample_documents(docs, 20, seed=2) != a
    assert a != sorted(a) or a != docs[:20]                              # not just the first articles in path order
    assert sample_documents(docs, None, seed=1) == docs and sample_documents(docs, 500, seed=1) == docs


def test_s3_on_wiki727k_trains_on_train_chooses_on_dev_and_never_reads_test(tmp_path, monkeypatch):
    from ai_librarian import cli
    from ai_librarian.eval import anchors
    from ai_librarian.segmenter import train

    dev = tmp_path / "dev"
    assert cli.main(["corpus", "--out", str(dev), "--n", "2", "--seed", "3", "--pages", "3"]) == 0
    splits, seen = [], {}

    def fake_load_anchor(name, kind=None, *, limit=None, split=None, **reading):
        splits.append(split)
        return _anchor_docs() * (8 if split == "train" else 3)

    def fake_fit(signal, out, dev_windows, *, train, data, **kw):
        seen.update(data=data, n_train=len(train), n_dev=len(dev_windows))

    monkeypatch.setattr(anchors, "load_anchor", fake_load_anchor)
    monkeypatch.setattr(train, "fit_signal", fake_fit)
    assert cli.main(["satellite", "fit", "--signal", "s3", "--dev", str(dev), "--anchor", "wiki727k",
                     "--anchor-limit", "5", "--anchor-dev-docs", "2", "--out", str(tmp_path / "o")]) == 0
    assert splits == ["train", "dev"]                                    # the test split is not touched by a fit
    assert seen["data"]["train"]["documents"] == 5 and seen["data"]["dev"]["documents"] == 2
    assert seen["data"]["train"]["source"].endswith("train split of wiki727k")
    assert seen["data"]["dev"]["source"].endswith("dev split of wiki727k")
    assert seen["n_train"] > 0 and seen["n_dev"] > 0


# ---- paired bootstrap over articles between two satellites ---------------------------------------------------

def _report(name, margins_for, docs, temperature=1.0, threshold=0.5):
    return {"segmenter": name, "temperature": temperature, "threshold": threshold,
            "scores": [{"doc": d.doc_id, "margins": margins_for(d), "labels": list(d.labels)} for d in docs]}


def _many_docs(n=30):
    import random

    from ai_librarian.eval.anchors import SegmentedDocument

    rng = random.Random(4)
    out = []
    for i in range(n):
        labels = tuple(1 if rng.random() < 0.15 else 0 for _ in range(19))
        out.append(SegmentedDocument(f"a{i}", tuple(f"s{j}" for j in range(20)), labels))
    return out


def test_compare_separates_a_good_satellite_from_a_noisy_one_and_not_from_itself():
    import random

    from ai_librarian.segmenter.compare import compare

    docs = _many_docs()
    rng = random.Random(9)
    good = _report("good", lambda d: [4.0 if y else -4.0 for y in d.labels], docs)
    noisy = _report("noisy", lambda d: [rng.gauss(0, 2) + (0.3 if y else 0) for y in d.labels], docs)

    r = compare(good, noisy, "auroc", n_boot=400)
    assert r["point_a"] == 1.0 and r["point_b"] < 0.8 and r["excludes_zero"] and r["low"] > 0
    assert r["articles"] == 30 and r["seed"] == 20260915 and r["level"] == 0.95
    assert compare(good, noisy, "pk_pooled", n_boot=400)["difference"] < 0           # lower Pk is better
    assert compare(good, noisy, "f1", n_boot=400)["excludes_zero"]
    same = compare(good, good, "auroc", n_boot=200)
    assert same["difference"] == 0.0 and same["low"] == 0.0 and not same["excludes_zero"]
    assert compare(good, noisy, "auroc", n_boot=400) == r                           # deterministic for a seed


def test_compare_refuses_what_it_cannot_pair():
    import pytest

    from ai_librarian.segmenter.compare import compare

    docs = _many_docs(6)
    a = _report("a", lambda d: [1.0] * 19, docs)
    with pytest.raises(ValueError, match="same articles"):
        compare(a, _report("b", lambda d: [1.0] * 19, docs[:5]), "auroc", n_boot=10)
    with pytest.raises(ValueError, match="--save-scores"):
        compare({"segmenter": "x"}, a, "auroc", n_boot=10)
    with pytest.raises(ValueError, match="unknown metric"):
        compare(a, a, "accuracy", n_boot=10)


def test_an_anchor_eval_keeps_the_scores_only_when_asked():
    from ai_librarian.segmenter.evaluation import evaluate_segmented

    docs = _anchor_docs()
    scorer = _AnchorOracle(docs)

    class Bound(SatelliteSegmenter):
        def margins(self, sentences):
            scorer.bind(sentences)
            return super().margins(sentences)

    sat = Bound(scorer, _manifest(temperature=1.0))
    assert "scores" not in evaluate_segmented(sat, docs, anchor="wiki50")
    kept = evaluate_segmented(sat, docs, anchor="wiki50", keep_scores=True)["scores"]
    assert [d["doc"] for d in kept] == ["w0", "w1"] and kept[0]["labels"] == list(docs[0].labels)
    assert len(kept[0]["margins"]) == len(docs[0].labels)


def test_the_embedding_scorer_and_the_pinned_encoder_reach_the_fit(tmp_path, monkeypatch):
    from ai_librarian import cli
    from ai_librarian.segmenter import QUESTIONS, train
    from ai_librarian.segmenter.questions import EMBEDDING_QUESTION

    assert EMBEDDING_QUESTION not in QUESTIONS                    # a typed-question loader is never asked for it
    dev = tmp_path / "dev"
    assert cli.main(["corpus", "--out", str(dev), "--n", "2", "--seed", "3", "--pages", "3"]) == 0
    seen = {}
    monkeypatch.setattr(train, "fit_signal", lambda signal, out, dev_windows, **kw: seen.update(kw, signal=signal))
    assert cli.main(["satellite", "fit", "--signal", "s0", "--scorer", "embedding", "--encoder-from", "org/enc",
                     "--encoder-revision", "a" * 40, "--dev", str(dev), "--out", str(tmp_path / "o")]) == 0
    assert seen["scorer"] == "embedding" and seen["encoder_from"] == "org/enc" and seen["encoder_revision"] == "a" * 40
    assert seen["download"] is False                              # nothing is fetched unless allowed


# ---- S2 over human text: a teacher labels unlabeled articles, the student never sees their headings -------------

def test_teacher_labels_replace_the_headings_in_the_windows():
    from ai_librarian.eval.anchors import SegmentedDocument
    from ai_librarian.segmenter.train import anchor_windows, teacher_anchor_labels

    doc = SegmentedDocument("w0", ("a", "b", "c", "d"), (0, 1, 0))          # the headings say: a segment starts after b
    own = anchor_windows([doc], 1, "en")
    assert [y for _, y in own] == [0, 1, 0]
    taught = anchor_windows([doc], 1, "en", labels={"w0": [1, 0, 0]})       # the teacher disagrees
    assert [y for _, y in taught] == [1, 0, 0] and [w for w, _ in taught] == [w for w, _ in own]
    with pytest.raises(ValueError, match="the teacher gave"):
        anchor_windows([doc], 1, "en", labels={"w0": [1, 0]})
    with pytest.raises(ValueError, match=r"1 document\(s\): \['w0'\]"):      # names what the teacher skipped
        anchor_windows([doc], 1, "en", labels={"other": [1, 0, 0]})

    class Teacher:
        def predict_boundaries(self, sentences):
            return [1 if s == "c" else 0 for s in sentences[1:]]

    assert teacher_anchor_labels(Teacher(), [doc]) == {"w0": [0, 1, 0]}


def test_s2_over_an_anchor_trains_on_the_teachers_labels_of_exactly_the_articles_it_labelled(tmp_path, monkeypatch):
    import json

    from ai_librarian import cli
    from ai_librarian.eval import anchors
    from ai_librarian.eval.anchors import SegmentedDocument
    from ai_librarian.segmenter import satellite as satellite_module
    from ai_librarian.segmenter import train

    dev = tmp_path / "dev"
    assert cli.main(["corpus", "--out", str(dev), "--n", "2", "--seed", "3", "--pages", "3"]) == 0
    docs = [SegmentedDocument(f"d{i}", tuple(f"s{i}-{j}" for j in range(8)), (0, 0, 1, 0, 0, 0, 1)) for i in range(10)]

    class Teacher:
        manifest = None

        def predict_boundaries(self, sentences):
            return [0, 1, 0, 0, 0, 0, 0]                             # says something else than the headings

    monkeypatch.setattr(satellite_module, "load_satellite", lambda path: Teacher())
    monkeypatch.setattr(anchors, "load_anchor", lambda name, kind=None, *, split=None, **kw: docs)
    labels_file = tmp_path / "labels.json"
    assert cli.main(["satellite", "label", "--model", "teacher", "--anchor", "wiki727k", "--anchor-split", "train",
                     "--anchor-limit", "4", "--out", str(labels_file)]) == 0
    labels = json.loads(labels_file.read_text(encoding="utf-8"))
    assert len(labels) == 4 and all(v == [0, 1, 0, 0, 0, 0, 0] for v in labels.values())

    seen = {}
    monkeypatch.setattr(train, "fit_signal", lambda signal, out, dev_windows, *, train, data, **kw:
                        seen.update(signal=signal, train=train, data=data))
    assert cli.main(["satellite", "fit", "--signal", "s2", "--dev", str(dev), "--anchor", "wiki727k",
                     "--labels", str(labels_file), "--out", str(tmp_path / "o")]) == 0
    assert seen["signal"] == "s2" and seen["data"]["train"]["documents"] == 4        # only the labelled articles
    assert sum(y for _, y in seen["train"]) == 4                                     # the teacher's one boundary each
    assert "headings are not used" in seen["data"]["train"]["source"]


def test_one_flag_allows_every_download_and_the_old_name_still_works(tmp_path, monkeypatch):
    from ai_librarian import cli
    from ai_librarian.segmenter import train

    dev = tmp_path / "dev"
    assert cli.main(["corpus", "--out", str(dev), "--n", "2", "--seed", "3", "--pages", "3"]) == 0
    seen = []
    monkeypatch.setattr(train, "fit_signal", lambda *a, **kw: seen.append(kw["download"]))
    base = ["satellite", "fit", "--signal", "s0", "--dev", str(dev), "--out", str(tmp_path / "o")]
    for flags in ([], ["--allow-download"], ["--download-laya"]):
        assert cli.main(base + flags) == 0
    assert seen == [False, True, True]                  # nothing is fetched unless one of the two spellings is given


def test_a_teacher_that_skipped_a_document_is_named_in_the_error_not_a_bare_key_error():
    from ai_librarian.segmenter.train import labelled_windows

    docs = [_doc("a", seed=1), _doc("b", seed=2)]
    only_a = {"a": [0] * (len(docs[0].sentences) - 1)}
    with pytest.raises(ValueError, match=r"labelled no boundaries for 1 document.*\['b'\]"):
        labelled_windows(docs, 2, only_a)


def test_nothing_is_chosen_on_a_development_set_without_both_classes():
    """One class makes the AUROC NaN (so the question would be the first by accident), leaves the
    temperature at 1.0 and the threshold at 1.0, and the satellite would then never cut: refused instead."""
    from ai_librarian.segmenter.questions import QUESTIONS
    from ai_librarian.segmenter.train import calibrate, labelled_windows, select_question

    shallow = labelled_windows([_doc("a", seed=1, density="shallow")], window_size=2)
    assert sum(y for _, y in shallow) == 0
    model = FakeModel({q: (lambda ws: [0.0] * len(ws)) for q in QUESTIONS})
    with pytest.raises(ValueError, match="no boundary"):
        select_question(model, shallow, log=lambda _: None)
    with pytest.raises(ValueError, match="no boundary"):
        calibrate(model, shallow)
    with pytest.raises(ValueError, match="no window"):
        calibrate(model, [])


def test_slicing_a_document_whose_sections_outnumber_its_pages_is_refused():
    import dataclasses

    from ai_librarian.segmenter import boundaries_to_micro_documents

    doc = _doc("a", seed=1)
    cut = dataclasses.replace(doc, pages=doc.pages[:-1])
    boundaries = [0] * (len(cut.sentences) - 1)
    with pytest.raises(ValueError):
        boundaries_to_micro_documents(cut, boundaries)
