"""The S3 curve analysis on small synthetic reports: identical S3 and S1, a better S3, and the two-level interval."""

import importlib.util
import json
import random
from pathlib import Path

import pytest

np = pytest.importorskip("numpy")

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("curve_s3", ROOT / "scripts" / "curve_s3.py")
cv = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(cv)

from ai_librarian.eval.calibration import auroc  # noqa: E402


def _labels(rng, n_docs=30, windows=12):
    out = []
    for _ in range(n_docs):
        y = [1 if rng.random() < 0.2 else 0 for _ in range(windows)]
        y[0], y[1] = 1, 0
        out.append(y)
    return out


def _report(labels, signal, seed):
    rr = random.Random(seed)
    scores = [{"doc": f"d{i}", "margins": [rr.gauss(signal * y, 1.0) for y in ys], "labels": ys}
              for i, ys in enumerate(labels)]
    return {"segmenter": "x", "temperature": 1.0, "threshold": 0.5, "scores": scores}


def _grid(tmp, s1, s3_by_seed, n=8, anchor="choi"):
    (tmp / f"s1_{anchor}.json").write_text(json.dumps(s1), encoding="utf-8")
    (tmp / f"s0_{anchor}.json").write_text(json.dumps(s1), encoding="utf-8")
    for seed, rep in s3_by_seed.items():
        (tmp / f"s3_n{n}_s{seed}_{anchor}.json").write_text(json.dumps(rep), encoding="utf-8")


def test_auroc_arrays_matches_the_package_with_ties():
    rng = random.Random(1)
    m = [round(rng.gauss(0, 1), 1) for _ in range(200)]
    y = [rng.randrange(2) for _ in range(200)]
    assert cv.auroc_arrays(np.array(m), np.array(y)) == pytest.approx(auroc(m, y))


def test_identical_s3_and_s1_give_zero_with_an_interval_around_it(tmp_path):
    s1 = _report(_labels(random.Random(2)), 0.5, 2)
    _grid(tmp_path, s1, {s: s1 for s in (1, 2, 3)})
    row = cv.analyse(cv.discover(tmp_path), n_boot=300)["anchors"]["choi"][0]
    assert row["s1"]["difference"]["auroc"] == 0
    t = row["s1"]["two_level"]
    assert t["low"] <= 0 <= t["high"]
    assert all(v["difference"] == 0 and v["low"] <= 0 <= v["high"] for v in row["s1"]["per_seed"].values())


def test_a_better_s3_is_positive_and_excludes_zero(tmp_path):
    labels = _labels(random.Random(3))
    s1 = _report(labels, 0.0, 3)
    _grid(tmp_path, s1, {s: _report(labels, 2.0, 10 + s) for s in (1, 2, 3)})
    row = cv.analyse(cv.discover(tmp_path), n_boot=300)["anchors"]["choi"][0]
    assert row["s1"]["difference"]["auroc"] > 0.2
    assert row["s1"]["two_level"]["low"] > 0 and row["s1"]["two_level"]["excludes_zero"]


def test_two_level_interval_is_wider_than_one_seed_when_seeds_vary(tmp_path):
    labels = _labels(random.Random(4))
    s1 = _report(labels, 0.5, 4)
    s3 = {s: _report(labels, sig, 20 + s) for s, sig in zip((1, 2, 3, 4, 5), (0.0, 0.6, 1.2, 1.8, 2.4))}
    _grid(tmp_path, s1, s3)
    c = cv.analyse(cv.discover(tmp_path), n_boot=600)["anchors"]["choi"][0]["s1"]
    two = c["two_level"]["high"] - c["two_level"]["low"]
    widths = [v["high"] - v["low"] for v in c["per_seed"].values()]
    assert two > max(widths)


def test_map_and_markdown(tmp_path):
    s1 = _report(_labels(random.Random(5)), 0.5, 5)
    for name in ("a.json", "b.json"):
        (tmp_path / name).write_text(json.dumps(s1), encoding="utf-8")
    (tmp_path / "map.json").write_text(json.dumps(
        {"s3": [{"n": 8, "seed": 1, "anchor": "qasper", "report": "a.json"}], "s1": {"qasper": "b.json"}}), encoding="utf-8")
    md = cv.markdown(cv.analyse(cv.from_map(tmp_path / "map.json"), n_boot=50))
    assert "## qasper" in md and "+0.10" in md and "S3 − S1" in md
