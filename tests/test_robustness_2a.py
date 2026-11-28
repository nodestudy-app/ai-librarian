"""The robustness of B minus C and B minus F along the grid: the crossing of zero, its bootstrap, the seed check."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("robustness_2a", ROOT / "scripts" / "robustness_2a.py")
rob = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(rob)

DOCS = [f"synth_{d:03d}" for d in range(8)]


def _write(path: Path, scores: dict[str, float], metric_rows=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    rows = [{"item_id": i, "fact_rr": v, "contained_rr": v} for i, v in scores.items()]
    path.write_text(json.dumps({"rows": rows}), encoding="utf-8")


def _grid(tmp_path, b_minus_c, extra_f=0.1, variant_runs=False):
    """Three-point threshold series: per document, B scores `b_minus_c[j]` above C at point j, and F is `extra_f` below B."""
    items = [f"{d}:s01:f1:q{q}" for d in DOCS for q in range(2)]
    cells = []
    for j, (x, delta) in enumerate(zip((0.2, 0.5, 0.8), b_minus_c)):
        base = tmp_path / f"cell{j}" / "reports"
        _write(base / "B.json", {i: 0.5 + delta for i in items})
        _write(base / "C.json", {i: 0.5 for i in items})
        _write(base / "F.json", {i: 0.5 + delta - extra_f for i in items})
        runs = [{"name": n, "report": str(base / f"{n}.json")} for n in ("B", "F", "C")]
        cells.append({"id": f"g-s0-t{x:.2f}", "block": "granularity", "segmenter": "s0", "selector": "lexical",
                      "threshold": x, "top_k": None, "runs": runs})
    cells.append({"id": "g-oracle", "block": "granularity", "segmenter": "oracle", "selector": "lexical", "threshold": None,
                  "top_k": None, "runs": []})
    return {"cells": cells}


def test_crossing_interpolates_between_the_points_around_the_sign_change():
    assert rob.crossing([0.2, 0.5, 0.8], [0.2, 0.1, -0.2]) == pytest.approx(0.5 + 0.3 * 0.1 / 0.3)
    assert rob.crossing([0.2, 0.5], [0.0, 0.3]) == 0.2 and rob.crossing([1, 2, 3], [0.1, 0.2, 0.3]) is None
    assert rob.crossing([1, 2, 3], [-0.1, -0.2, 0.05]) == pytest.approx(2 + 0.2 / 0.25)
    assert rob.side([0.1, 0.2]) == "above" and rob.side([-0.1, -0.2]) == "below"


def test_a_curve_that_changes_sign_has_its_crossing_and_an_interval_around_it(tmp_path):
    grid = _grid(tmp_path, [0.2, 0.1, -0.2])
    result = rob.analyse(grid, n_boot=300)
    assert len(result["series"]) == 1, "the oracle cell has no threshold and is not a point"
    s = result["series"][0]
    assert s["key"] == ["granularity", "s0", "lexical"] and s["axis"] == "threshold"
    for seed in (rob.SEED, rob.CHECK_SEED):
        c = s["comparisons"]["B-C"]["fact_rr"]["by_seed"][str(seed)]
        assert [p["x"] for p in c["points"]] == [0.2, 0.5, 0.8]
        assert c["crossing"]["point"] == pytest.approx(0.6)
        assert c["crossing"]["share_with_crossing"] == 1.0          # every document carries the same differences
        assert c["crossing"]["low"] == pytest.approx(0.6) == pytest.approx(c["crossing"]["high"])
        assert c["points"][0]["excludes_zero_by_document"] and c["points"][0]["by_document"]["clusters"] == len(DOCS)
    check = s["comparisons"]["B-C"]["fact_rr"]["seed_check"]
    assert check["seeds"] == [rob.SEED, rob.CHECK_SEED] and check["same_intervals_exclude_zero"] is True


def test_b_minus_f_is_its_own_curve_and_a_curve_without_crossing_says_which_side(tmp_path):
    result = rob.analyse(_grid(tmp_path, [0.3, 0.3, 0.3], extra_f=0.1), metrics=("fact_rr", "fact_hit"), seeds=(rob.SEED,),
                         n_boot=100)
    comp = result["series"][0]["comparisons"]
    for name in ("B-C", "B-F"):
        c = comp[name]["fact_rr"]["by_seed"][str(rob.SEED)]
        assert c["crossing"]["point"] is None and c["side_without_crossing"] == "above"
        assert c["crossing"]["share_with_crossing"] == 0.0 and c["crossing"]["low"] is None
        # fact_hit is 1 for both arms wherever the fact reaches the reader: a curve that is zero throughout crosses nowhere
        z = comp[name]["fact_hit"]["by_seed"][str(rob.SEED)]
        assert z["crossing"]["point"] is None and z["side_without_crossing"] == "zero"
    assert [p["difference"] for p in comp["B-F"]["fact_rr"]["by_seed"][str(rob.SEED)]["points"]] == pytest.approx([0.1] * 3)


def test_documents_that_disagree_widen_the_crossing_interval(tmp_path):
    grid = _grid(tmp_path, [0.2, 0.0, -0.2])
    for j, cell in enumerate(grid["cells"][:3]):                      # half the documents lean one way, half the other
        for name in ("B", "F"):
            path = Path(cell["runs"][0 if name == "B" else 1]["report"])
            rep = json.loads(path.read_text(encoding="utf-8"))
            for r in rep["rows"]:
                if int(r["item_id"][6:9]) % 2:
                    r["fact_rr"] = r["contained_rr"] = 1.0 - r["fact_rr"] + 0.0
            path.write_text(json.dumps(rep), encoding="utf-8")
    c = rob.analyse(grid, metrics=("fact_rr",), seeds=(rob.SEED,), n_boot=400)["series"][0]["comparisons"]["B-C"]["fact_rr"]
    cross = c["by_seed"][str(rob.SEED)]["crossing"]
    assert cross["share_with_crossing"] < 1.0 or cross["low"] != cross["high"]


def test_a_missing_report_is_named_unless_the_cell_is_dropped_and_misaligned_items_are_refused(tmp_path):
    grid = _grid(tmp_path, [0.2, 0.1, -0.2])
    Path(grid["cells"][1]["runs"][2]["report"]).unlink()
    with pytest.raises(FileNotFoundError, match="1 report"):
        rob.load_series(grid)
    assert [p["x"] for p in rob.load_series(grid, allow_missing=True)[0]["points"]] == [0.2, 0.8]
    grid = _grid(tmp_path / "b", [0.2, 0.1, -0.2])
    path = Path(grid["cells"][0]["runs"][2]["report"])
    rep = json.loads(path.read_text(encoding="utf-8"))
    rep["rows"].reverse()
    path.write_text(json.dumps(rep), encoding="utf-8")
    with pytest.raises(ValueError, match="same items in the same order"):
        rob.analyse(grid, n_boot=10)


def test_the_exact_budget_variants_are_read_by_name_and_cells_without_them_are_left_out(tmp_path):
    grid = _grid(tmp_path, [0.2, 0.1, -0.2])
    for cell in grid["cells"][:2]:
        base = Path(cell["runs"][0]["report"]).parent
        for arm in ("C", "F"):
            _write(base / f"{arm}_fill.json", {r["item_id"]: 0.4 for r in json.loads((base / "B.json").read_text())["rows"]})
            cell["runs"].append({"name": f"{arm}_fill", "report": str(base / f"{arm}_fill.json")})
    series = rob.load_series(grid, "fill")
    assert [p["x"] for p in series[0]["points"]] == [0.2, 0.5]


def test_the_output_is_json_and_the_text_table_lists_every_point(tmp_path, capsys):
    grid = _grid(tmp_path, [0.2, 0.1, -0.2])
    (tmp_path / "grid.json").write_text(json.dumps(grid), encoding="utf-8")
    assert rob.main([str(tmp_path / "grid.json"), "--n-boot", "50", "--metrics", "fact_rr"]) == 0
    printed = capsys.readouterr().out
    assert "crossing: 0.6" in printed and printed.count("doc [") == 3 * 2 * 1       # 3 points, B-C and B-F, one metric
    saved = json.loads((tmp_path / "robustness_2a_standard.json").read_text(encoding="utf-8"))
    assert saved["variant"] == "standard" and saved["seeds"] == [20260915, 20261121]


def test_it_reads_scores_through_record_comparisons_so_fact_hit_means_the_same_there():
    assert rob.record_comparisons.scores.__module__ == "record_comparisons"
    assert rob.SEED == rob.record_comparisons.SEED == 20260915


def test_schema_2_cells_are_ordered_by_r_and_kept_apart_per_corpus(tmp_path):
    grid = _grid(tmp_path, [0.2, 0.1, -0.2])
    for cell, r in zip(grid["cells"][:3], (4.0, 1.0, 0.25)):          # r in the reverse order of the thresholds
        cell.update({"r": r, "corpus_name": "c1", "point": "own" if r == 1.0 else f"r{r}"})
    series = rob.load_series(grid)
    assert series[0]["key"] == ["c1", "granularity", "s0", "lexical"] and series[0]["axis"] == "r"
    assert [p["x"] for p in series[0]["points"]] == [0.25, 1.0, 4.0]
