"""The comparison recorder gives back the numbers the first run recorded, and refuses what `analyze` refuses."""

import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("record_comparisons", ROOT / "scripts" / "record_comparisons.py")
record_comparisons = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(record_comparisons)

RESULTS = ROOT / "experiment" / "results" / "2026-11-20-corpus-template"
RERUN = ROOT / "experiment" / "results" / "2026-11-27-corpus-template"


def test_it_reproduces_every_retrieval_comparison_the_first_run_recorded():
    recorded = {r["label"]: r for r in map(json.loads, (RESULTS / "e2" / "comparisons.jsonl").read_text(encoding="utf-8").splitlines())
                if r["label"].startswith("ANALYZE")}
    again = {r["label"]: r for r in record_comparisons.record(RESULTS, unit="item")}       # the first run resampled items
    assert set(again) == set(recorded) and len(again) == 26
    for label, row in recorded.items():
        assert again[label] == row, label


def test_it_reproduces_the_rerun_of_decision_0016_with_documents_as_the_unit():
    recorded = [json.loads(line) for line in (RERUN / "e2" / "comparisons.jsonl").read_text(encoding="utf-8").splitlines()]
    assert record_comparisons.record(RERUN) == recorded
    assert all(r["difference"]["clusters"] for r in recorded) and all("by_item" in r for r in recorded)
    assert {r["metric"] for r in recorded} >= {"fact_rr", "fact_set_rr", "contained_rr"}


def _layout(root: Path, shift: float = 0.0, ids: list[str] | None = None) -> None:
    ids = ids or [f"q{i}" for i in range(12)]
    names = ["e1/B", "e1/F", "e1/C"] + [f"e2_budget/{x}_{s}" for x in "BFC" for s in ("s0", "s1", "s2")] + [f"e1_laya/{x}" for x in "BFC"]
    for k, name in enumerate(names):
        rows = [{"item_id": i, "contained_rr": ((n * 7 + k) % 10) / 10 + shift, "page_rr": ((n + k) % 5) / 5,
                 "set_rr": 0.0 if n % 4 else 0.5} for n, i in enumerate(ids)]
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        (root / f"{name}.json").write_text(json.dumps({"rows": rows}), encoding="utf-8")


def test_a_pair_is_one_row_per_metric_in_the_report_order(tmp_path):
    _layout(tmp_path)
    rows = record_comparisons.record(tmp_path, n_boot=50)
    assert len(rows) == 26 and rows[0]["label"] == "ANALYZE B_s0 vs B_oracle contained_rr"
    assert rows[-1]["label"] == "ANALYZE B_laya vs B_lexical set_rr"
    assert all(r["difference"]["n_boot"] == 50 and r["difference"]["seed"] == 20260915 for r in rows)


def test_a_missing_report_is_named_and_not_skipped(tmp_path):
    _layout(tmp_path)
    (tmp_path / "e2_budget" / "C_s1.json").unlink()
    with pytest.raises(FileNotFoundError, match="C_s1"):
        record_comparisons.record(tmp_path, n_boot=50)


def test_two_reports_over_different_items_are_refused(tmp_path):
    _layout(tmp_path)
    shifted = [{"item_id": f"x{i}", "contained_rr": 0.1, "page_rr": 0.1, "set_rr": 0.0} for i in range(12)]
    (tmp_path / "e1" / "B.json").write_text(json.dumps({"rows": shifted}), encoding="utf-8")
    with pytest.raises(ValueError, match="same items"):
        record_comparisons.record(tmp_path, n_boot=50)


def test_the_delivered_reading_is_one_when_the_fact_reached_the_reader_and_has_no_rank(tmp_path):
    """`fact_hit` is `fact_rr` above zero (decision 0016): a fact at rank 5 and a fact at rank 1 both count as delivered."""
    _layout(tmp_path)
    for path in tmp_path.rglob("*.json"):
        data = json.loads(path.read_text(encoding="utf-8"))
        for n, row in enumerate(data["rows"]):
            row["fact_rr"] = [0.0, 1.0, 0.2, 0.5][(n + len(path.stem)) % 4]
        path.write_text(json.dumps(data), encoding="utf-8")
    rows = record_comparisons.record(tmp_path, n_boot=50)
    hit = {r["label"]: r for r in rows if r["metric"] == "fact_hit"}
    assert "ANALYZE B_oracle vs F_oracle fact_hit" in hit and "ANALYZE B_oracle vs C_oracle fact_hit" in hit
    assert "ANALYZE B_s1 vs C_s1 fact_hit" in hit and "ANALYZE B_laya vs B_lexical fact_hit" in hit
    assert len(hit) == 3 * 1 + 3 * 2 + 2 + 1 + 2          # under the oracle, at B's budget, the selector, E1's oracle pair
    ids_a, a = record_comparisons.scores(tmp_path / "e1" / "B.json", "fact_hit")
    assert set(a) <= {0.0, 1.0} and ids_a == [f"q{i}" for i in range(12)]
    ids_b, b = record_comparisons.scores(tmp_path / "e1" / "F.json", "fact_hit")
    point = hit["ANALYZE B_oracle vs F_oracle fact_hit"]["difference"]["point"]
    assert point == pytest.approx(sum(x - y for x, y in zip(a, b)) / len(a))


def test_a_report_without_the_fact_metrics_has_no_delivered_row(tmp_path):
    _layout(tmp_path)
    assert not [r for r in record_comparisons.record(tmp_path, n_boot=50) if r["metric"] == "fact_hit"]
