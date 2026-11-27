"""Jev as a zero-shot boundary scorer, with the transport stubbed: no key, no network, no torch."""

import json
import math
import types

import pytest

from ai_librarian.retrieval.cache import DiskCache
from ai_librarian.segmenter.jev import (BACKBONE_PREFIX, JevBoundaryModel, JevError, is_jev, logit)
from ai_librarian.segmenter.manifest import TrainingManifest
from ai_librarian.segmenter.questions import QUESTIONS

WINDOW = (("A primeira frase.",), ("A segunda frase.",))


class Stub:
    """A transport that answers from a function of the state, and counts its calls."""

    def __init__(self, answer, model="jev-1.13.0"):
        self.answer, self.model, self.calls = answer, model, []

    def __call__(self, body):
        self.calls.append(body)
        return {"model": self.model, "answers": {"boundary": {"type": "noul", "noul": self.answer(body["state"])}}}


def _model(stub, question="noul_new_en", **kw):
    return JevBoundaryModel(QUESTIONS[question], cache=None, post=stub, sleep=lambda _: None, **kw)


def test_a_yes_to_a_new_topic_is_a_positive_margin_and_the_same_topic_polarity_is_flipped():
    yes_new = _model(Stub(lambda s: 0.9), "noul_new_en")            # "yes" means a boundary
    assert yes_new.margins([WINDOW])[0] == pytest.approx(math.log(9))
    same = _model(Stub(lambda s: 0.9), "noul_same_en")              # "yes" means the same topic: no boundary
    assert same.margins([WINDOW])[0] == pytest.approx(-math.log(9))


def test_the_margin_is_never_infinite_even_for_a_certain_answer():
    assert math.isfinite(logit(0.0)) and math.isfinite(logit(1.0))
    assert _model(Stub(lambda s: 1.0)).margins([WINDOW])[0] == logit(1.0)


def test_the_request_is_the_noul_question_over_the_rendered_window_and_carries_no_key(monkeypatch):
    monkeypatch.setenv("TYPESAFE_API_KEY", "sk-never-in-a-body")
    stub = Stub(lambda s: 0.5)
    _model(stub, "noul_same_en").margins([WINDOW])
    body = stub.calls[0]
    q = body["questions"]["boundary"]
    assert body["state"] == "A primeira frase. [BOUNDARY] A segunda frase."
    assert q["type"] == "noul" and q["instructions"] == QUESTIONS["noul_same_en"].instructions
    assert set(q["criteria"]) == {"true", "false"} and body["model"] == "jev-latest"
    assert "sk-never-in-a-body" not in json.dumps(body)


def test_only_the_yes_no_primitive_is_asked():
    with pytest.raises(ValueError, match="yes/no primitive"):
        JevBoundaryModel(QUESTIONS["choice_new_en"], cache=None, post=Stub(lambda s: 0.5))


def test_every_answer_is_cached_by_its_request_so_a_rerun_needs_no_transport(tmp_path):
    cache = DiskCache(tmp_path / "jev.sqlite3")
    first = Stub(lambda s: 0.25)
    a = JevBoundaryModel(QUESTIONS["noul_new_en"], cache=cache, post=first).margins([WINDOW, WINDOW[::-1]])
    assert len(first.calls) == 2
    never = Stub(lambda s: pytest.fail("a cached window must not reach the transport"))
    again = JevBoundaryModel(QUESTIONS["noul_new_en"], cache=cache, post=never)
    assert again.margins([WINDOW, WINDOW[::-1]]) == a and not never.calls
    assert again.revision == "jev-1.13.0"                              # the version is read back from the cache too


def test_two_versions_in_one_run_stop_it_because_jev_latest_is_an_alias_that_moves():
    versions = iter(["jev-1.13.0", "jev-1.14.0"])

    def post(body):
        return {"model": next(versions), "answers": {"boundary": {"type": "noul", "noul": 0.5}}}

    model = JevBoundaryModel(QUESTIONS["noul_new_en"], cache=None, post=post, workers=1)
    with pytest.raises(RuntimeError, match="more than one version"):
        model.margins([WINDOW, WINDOW[::-1]])


def test_a_throttled_call_is_retried_and_a_persistent_failure_raises_instead_of_degrading():
    attempts = []

    def flaky(body):
        attempts.append(1)
        if len(attempts) < 3:
            raise JevError(429)
        return {"model": "jev-1.13.0", "answers": {"boundary": {"type": "noul", "noul": 0.5}}}

    assert _model(flaky).margins([WINDOW]) == [0.0] and len(attempts) == 3

    def down(body):
        raise JevError(503)

    with pytest.raises(JevError):
        _model(down, retries=2).margins([WINDOW])

    def refused(body):
        raise JevError(401)

    calls = []
    with pytest.raises(JevError):
        _model(lambda b: calls.append(1) or refused(b)).margins([WINDOW])
    assert len(calls) == 1                                              # a refusal is not retried


def test_a_missing_key_names_the_variable_and_never_prints_a_value(monkeypatch):
    monkeypatch.delenv("TYPESAFE_API_KEY", raising=False)
    model = JevBoundaryModel(QUESTIONS["noul_new_en"], cache=None)
    with pytest.raises(RuntimeError, match="TYPESAFE_API_KEY"):
        model.margins([WINDOW])


def test_a_fit_writes_an_s0_manifest_that_pins_the_served_version_and_a_label_run_refuses_it(tmp_path):
    from ai_librarian.segmenter.cli import _label
    from ai_librarian.segmenter.train import _fit_jev

    dev = [(WINDOW, 0), (WINDOW[::-1], 1), (WINDOW, 0), (WINDOW[::-1], 1)]
    options = {"cache": None, "post": Stub(lambda s: 0.8 if s.startswith("A segunda") else 0.2),
               "sleep": lambda _: None}
    manifest = _fit_jev("s0", tmp_path / "jev", dev, question="noul_new_en", window_size=2, seed=7, data={},
                        options=options, log=lambda _: None)
    assert manifest.signal == "s0" and manifest.backbone == f"{BACKBONE_PREFIX}jev-latest"
    assert manifest.revision == "jev-1.13.0" and manifest.compute["device"] == "api" and manifest.trained_weights is None
    assert is_jev(TrainingManifest.read(tmp_path / "jev"))

    args = types.SimpleNamespace(model=str(tmp_path / "jev"), anchor=None, corpus=str(tmp_path), out=str(tmp_path / "x.json"))
    assert _label(args) == 2 and not (tmp_path / "x.json").exists()      # its terms bar training on its output


def test_jev_is_only_the_zero_shot_counterpart_of_s0_and_needs_the_question_s0_was_asked(tmp_path):
    from ai_librarian.segmenter.train import _fit_jev

    dev = [(WINDOW, 0), (WINDOW[::-1], 1)]
    kwargs = dict(window_size=2, seed=1, data={}, options={"cache": None}, log=lambda _: None)
    with pytest.raises(ValueError, match="S0's counterpart"):
        _fit_jev("s1", tmp_path, dev, question="noul_new_en", **kwargs)
    with pytest.raises(ValueError, match="S0's question"):
        _fit_jev("s0", tmp_path, dev, question=None, **kwargs)


def test_a_jev_checkpoint_is_named_jev_not_the_signal_it_stands_beside_and_a_comparison_says_which_model_each_side_is(tmp_path):
    from ai_librarian.segmenter.compare import compare
    from ai_librarian.segmenter.satellite import load_satellite

    manifest = TrainingManifest(signal="s0", backbone=f"{BACKBONE_PREFIX}jev-latest", revision="jev-1.14.0",
                                question="noul_same_en", window_size=2, seed=1, threshold=0.5, temperature=1.0,
                                hyper={"requested_model": "jev-latest"})
    manifest.write(tmp_path / "jev")
    assert load_satellite(tmp_path / "jev").name == "jev"

    def report(name, backbone, revision):
        scores = [{"doc": "a", "margins": [1.0, -1.0, 0.5, -0.5], "labels": [1, 0, 1, 0]},
                  {"doc": "b", "margins": [0.2, -0.3, 0.9, -0.9], "labels": [0, 0, 1, 0]}]
        return {"segmenter": name, "temperature": 1.0, "threshold": 0.5, "scores": scores,
                "manifest": {"backbone": backbone, "revision": revision}}

    out = compare(report("jev", f"{BACKBONE_PREFIX}jev-latest", "jev-1.14.0"),
                  report("s0", "convaiinnovations/laya:multilingual", "55cf4c4e"), "auroc", n_boot=20)
    assert out["a"] == "jev" and out["b"] == "s0"
    assert out["a_model"] == "typesafe:jev-latest@jev-1.14.0" and out["b_model"] == "convaiinnovations/laya:multilingual@55cf4c4e"
