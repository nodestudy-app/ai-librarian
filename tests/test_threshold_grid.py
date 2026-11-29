"""Phase 2a, the threshold grid: the thresholds that make a checkpoint cut at r times the oracle's boundary rate on the
development corpus, from a fake scorer (no torch, no model)."""

import hashlib
import importlib.util
import json
from pathlib import Path

import pytest

from ai_librarian import cli
from ai_librarian.segmenter.manifest import TrainingManifest

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("threshold_grid", ROOT / "scripts" / "threshold_grid.py")
tg = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(tg)


def test_threshold_for_cuts_exactly_k_windows():
    probs = sorted([0.9, 0.8, 0.7, 0.4, 0.3, 0.1], reverse=True)
    t, why = tg.threshold_for(probs, 3)
    assert why is None and t == 0.55 and tg.cut_count(probs, t) == 3


def test_threshold_for_drops_unreachable_points_with_the_reason():
    assert "zero" in tg.threshold_for([0.9, 0.5], 0)[1]
    assert "every window" in tg.threshold_for([0.9, 0.5], 2)[1]
    t, why = tg.threshold_for([0.9, 0.5, 0.5, 0.1], 2)
    assert t is None and "tied" in why
    t, why = tg.threshold_for([0.5000004, 0.5000001], 1)
    assert t is None and "below" in why


def test_checkpoint_grid_has_the_own_threshold_as_the_ninth_point():
    probs = [i / 100 for i in range(1, 100)]                      # 99 windows, ten of them are oracle boundaries
    g = tg.checkpoint_grid(probs, 10, 0.5)
    labels = [p["label"] for p in g["points"]]
    assert labels == ["r0.25", "r0.5", "r0.75", "r1", "r1.5", "r2", "r3", "r4", "own"] and not g["dropped"]
    assert [p["cuts"] for p in g["points"][:-1]] == [3, 5, 8, 10, 15, 20, 30, 40]     # round(r * 10), half up
    for p in g["points"][:-1]:
        assert tg.cut_count(probs, p["threshold"]) == p["cuts"]
    own = g["points"][-1]
    assert own["threshold"] == 0.5 and own["cuts"] == 50 and own["r"] == 5.0


def test_tied_probabilities_remove_points_and_say_why():
    probs = [0.9] * 40 + [0.1] * 60                              # S1-like: every cut count between 1 and 39 is tied
    g = tg.checkpoint_grid(probs, 10, 0.5)
    assert [d["r"] for d in g["dropped"]] == [0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0] and "tied" in g["dropped"][0]["reason"]
    assert [p["label"] for p in g["points"]] == ["r4", "own"] and g["points"][0]["cuts"] == 40


class _Fake:
    """A satellite without a model: a probability per window that depends only on the sentence text."""

    def __init__(self, salt, manifest):
        self.salt, self.manifest = salt, manifest

    def boundary_probabilities(self, sentences):
        out = []
        for a, b in zip(sentences, sentences[1:]):
            h = int(hashlib.sha256(f"{self.salt}|{a}|{b}".encode()).hexdigest()[:8], 16)
            out.append(0.02 + 0.96 * h / 0xFFFFFFFF)
        return out


@pytest.fixture
def dev(tmp_path):
    out = tmp_path / "dev"
    assert cli.main(["corpus", "--out", str(out), "--n", "6", "--seed", "202", "--pages", "4"]) == 0
    return out


def test_compute_writes_a_stable_file_with_hashes_and_revisions(dev, tmp_path):
    sat = tmp_path / "sat"
    for sig, th in (("s0", 0.5658), ("s1", 0.0673), ("s2", 0.4697)):
        TrainingManifest(signal=sig, backbone="fake:b", revision=f"rev-{sig}", question="q", window_size=2, seed=1,
                         threshold=th, temperature=1.5).write(sat / sig)
    loader = lambda d: _Fake(Path(d).name, TrainingManifest.read(d))        # noqa: E731
    out = tg.compute(dev, sat, loader=loader)
    assert out == tg.compute(dev, sat, loader=loader), "the file is a function of its inputs"
    assert out["schema"] == 1 and out["dev"]["manifest_sha256"] == hashlib.sha256((dev / "manifest.json").read_bytes()).hexdigest()
    d = out["dev"]
    assert d["oracle_rate"] == d["oracle_boundaries"] / d["windows"] and d["oracle_boundaries"] > 0
    assert list(out["checkpoints"]) == ["s0", "s1", "s2"]
    s1 = out["checkpoints"]["s1"]
    assert s1["revision"] == "rev-s1" and s1["own_threshold"] == 0.0673 and len(s1["manifest_sha256"]) == 64
    assert s1["points"][-1]["label"] == "own" and s1["points"][-1]["threshold"] == 0.0673
    for p in s1["points"][:-1]:
        assert p["cuts"] == p["target_cuts"] and 0 < p["threshold"] < 1
    target = path = tmp_path / "grade.json"
    path.write_text(json.dumps(out), encoding="utf-8")
    assert tg.read_grid(target)["checkpoints"]["s0"]["revision"] == "rev-s0"


def test_compute_refuses_a_directory_that_is_not_a_corpus(tmp_path):
    with pytest.raises(FileNotFoundError, match="development corpus"):
        tg.compute(tmp_path, tmp_path, loader=lambda d: None)
