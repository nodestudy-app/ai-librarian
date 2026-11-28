"""Phase 2a, the grid: the new options of `arm` (threshold, top-k, exact budget) leave the defaults alone, and
`scripts/sweep_2a.py` lays the grid out, shards it and runs it cell by cell. Nothing here needs a model."""

import argparse
import importlib.util
import json
import subprocess
from pathlib import Path

import pytest

from ai_librarian import cli
from ai_librarian.experiment.budget import approx_tokens, exact_budget, match_budget
from ai_librarian.segmenter.manifest import TrainingManifest
from ai_librarian.segmenter.satellite import SatelliteSegmenter

ROOT = Path(__file__).resolve().parents[1]
_SPEC = importlib.util.spec_from_file_location("sweep_2a", ROOT / "scripts" / "sweep_2a.py")
sweep = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(sweep)


def _chunks(*sizes):
    return [{"file": f"f{i}.md", "page": i + 1, "text": " ".join(f"w{i}x{j}" for j in range(n))} for i, n in enumerate(sizes)]


# --- exact budget -------------------------------------------------------------------------------------------

def test_the_default_prefix_leaves_budget_unused_and_truncate_completes_it():
    chunks = _chunks(20, 20, 20)                          # 26 tokens each
    budget = 60
    assert match_budget(budget, [approx_tokens(c["text"]) for c in chunks]) == 2
    got = exact_budget(budget, chunks, "truncate")
    assert len(got) == 3 and got[2]["truncated"] is True and "truncated" not in got[0]
    assert sum(g["tokens"] for g in got) <= budget
    assert budget - sum(g["tokens"] for g in got) < 2                  # as close as a word allows (1.3 tokens a word)
    assert chunks[2]["text"].startswith(got[2]["text"]) and got[2]["tokens"] == approx_tokens(got[2]["text"])
    assert "tokens" not in chunks[0] and "truncated" not in chunks[2]      # the input is untouched


def test_fill_skips_a_chunk_that_does_not_fit_for_a_later_one_that_does():
    chunks = _chunks(20, 20, 40, 5)                       # 26, 26, 52, 7
    got = exact_budget(60, chunks, "fill")
    assert [g["file"] for g in got] == ["f0.md", "f1.md", "f3.md"]
    assert sum(g["tokens"] for g in got) == 59 and not any(g.get("truncated") for g in got)


@pytest.mark.parametrize("mode", ["truncate", "fill"])
def test_exact_budget_never_passes_the_budget_and_is_never_below_the_default(mode):
    chunks = _chunks(7, 30, 3, 12, 25, 9)
    for budget in range(1, 120):
        sizes = [approx_tokens(c["text"]) for c in chunks]
        k = match_budget(budget, sizes)
        got = exact_budget(budget, chunks, mode)
        assert sum(g["tokens"] for g in got) <= budget
        assert sum(g["tokens"] for g in got) >= sum(sizes[:k])
        assert [g["file"] for g in got[:k]] == [c["file"] for c in chunks[:k]]


def test_exact_budget_refuses_an_unknown_mode_and_an_empty_budget():
    with pytest.raises(ValueError, match="mode"):
        exact_budget(10, _chunks(3), "round")
    with pytest.raises(ValueError, match="zero tokens"):
        exact_budget(0, _chunks(3), "fill")


@pytest.fixture
def corpus(tmp_path):
    out = tmp_path / "c"
    assert cli.main(["corpus", "--out", str(out), "--n", "4", "--seed", "7", "--pages", "4"]) == 0
    return out


def _arm(corpus, name, *extra, tag=None):
    report = corpus / f"{tag or name}.json"
    code = cli.main(["arm", "--arm", name, "--corpus", str(corpus), "--report", str(report), *extra])
    return code, (json.loads(report.read_text(encoding="utf-8")) if report.exists() else None)


def test_f_under_an_exact_budget_sends_more_than_the_default_without_passing_b(corpus):
    assert _arm(corpus, "B")[0] == 0
    _, default = _arm(corpus, "F")
    assert "exact_budget" not in default and all("budget" not in r for r in default["rows"])
    for mode in ("truncate", "fill"):
        code, exact = _arm(corpus, "F", "--exact-budget", mode, tag=f"F_{mode}")
        assert code == 0 and exact["exact_budget"] == mode
        for row, base in zip(exact["rows"], default["rows"]):
            assert row["item_id"] == base["item_id"]
            assert base["sent_tokens"] <= row["sent_tokens"] <= row["budget"]
    assert exact["tie_seed"] == 20260915 and "code_commit" in exact
    assert default["cpu_seconds"] >= 0


def test_exact_budget_is_refused_where_there_is_no_budget_to_match(corpus, capsys):
    assert _arm(corpus, "B", "--exact-budget", "fill")[0] == 2 and "arms C and F" in capsys.readouterr().err


def test_top_k_moves_only_b_and_is_recorded(corpus, capsys):
    _, five = _arm(corpus, "B", tag="B5")
    code, two = _arm(corpus, "B", "--top-k", "2", tag="B2")
    assert code == 0 and two["top_k"] == 2 and five["top_k"] == 5
    assert all(len(r["got"]) <= 2 for r in two["rows"]) and any(len(r["got"]) > 2 for r in five["rows"])
    assert _arm(corpus, "F", "--top-k", "2")[0] == 2 and "take theirs from B's budget" in capsys.readouterr().err
    assert _arm(corpus, "B", "--top-k", "0")[0] == 2


def test_threshold_is_refused_for_the_oracle_and_for_a_value_that_is_no_probability(corpus, capsys):
    assert _arm(corpus, "B", "--threshold", "0.3")[0] == 2 and "satellite" in capsys.readouterr().err
    assert _arm(corpus, "F", "--threshold", "0.3")[0] == 2


class _Scorer:
    """A satellite's scorer without a model: the margins run from -2 to 2 along the document."""

    def margins(self, windows):
        return [float((i % 5) - 2) for i in range(len(windows))]


def _manifest(threshold=0.5):
    return TrainingManifest(signal="s0", backbone="fake", revision="0", question="q", window_size=2, seed=1,
                            threshold=threshold)


def test_threshold_changes_the_segmentation_of_this_run_and_not_the_checkpoint(corpus, monkeypatch):
    sat = SatelliteSegmenter(_Scorer(), _manifest(0.5))
    monkeypatch.setattr(cli, "load_segmenter", lambda name, checkpoint=None: sat)
    _, default = _arm(corpus, "B", "--segmenter", "s0", "--checkpoint", "x", tag="B_default")
    _, low = _arm(corpus, "B", "--segmenter", "s0", "--checkpoint", "x", "--threshold", "0.1", tag="B_low")
    _, high = _arm(corpus, "B", "--segmenter", "s0", "--checkpoint", "x", "--threshold", "0.9", tag="B_high")
    assert "threshold" not in default and low["threshold"] == 0.1
    assert low["satellite"]["threshold"] == 0.1 and default["satellite"]["threshold"] == 0.5
    assert low["catalogue_size"] > default["catalogue_size"] > high["catalogue_size"]
    assert _arm(corpus, "B", "--segmenter", "s0", "--checkpoint", "x", "--threshold", "1.5")[0] == 2


# --- the grid -----------------------------------------------------------------------------------------------

def _parse(tmp_path, *extra):
    captured = {}
    real = sweep.build_grid

    def spy(a):
        captured["a"] = a
        return real(a)
    sweep.build_grid = spy
    try:
        sweep.main(["--corpus", str(tmp_path / "corpus"), "--work", str(tmp_path / "work"), "--plan", *extra])
    finally:
        sweep.build_grid = real
    return captured["a"]


def test_the_default_grid_has_the_runs_the_docstring_counts(tmp_path, capsys):
    a = _parse(tmp_path)
    cells = sweep.build_grid(a)
    assert len(cells) == 28 + 15 and sum(len(c["runs"]) for c in cells) == 28 * 7 + 15 * 3 == 241
    grid = json.loads((tmp_path / "work" / "grid.json").read_text(encoding="utf-8"))
    assert grid["n_runs"] == 241 and grid["n_cells"] == 43 and grid["tie_seed"] == 20260915
    assert len({c["corpus"] for c in grid["cells"]}) == 43, "every cell has a corpus copy of its own"
    out = capsys.readouterr().out
    assert out.count("cp -R") == 43 and out.count(" --arm B ") == 43
    assert out.count("--exact-budget truncate") == 2 * 28 and out.count("--exact-budget fill") == 2 * 28


def test_b_runs_first_in_each_cell_and_the_flags_reach_the_command(tmp_path):
    cells = {c["id"]: c for c in sweep.build_grid(_parse(tmp_path, "--thresholds", "0.25", "--top-ks", "3"))}
    g = cells["g-s1-t0.25"]
    assert [r["name"] for r in g["runs"]][:3] == ["B", "F", "C"]
    b = g["runs"][0]["args"]
    assert b[b.index("--threshold") + 1] == "0.25" and b[b.index("--segmenter") + 1] == "s1"
    assert b[b.index("--checkpoint") + 1].replace("\\", "/").endswith("runs/sat/s1")
    s = cells["s-ce-k03"]["runs"][0]["args"]
    assert s[s.index("--top-k") + 1] == "3" and s[s.index("--selector") + 1].startswith("ce:cross-encoder/")
    assert "--threshold" not in s and [r["name"] for r in cells["s-laya-k03"]["runs"]] == ["B", "F", "C"]


def test_shards_partition_the_cells_and_plan_prints_only_its_own(tmp_path, capsys):
    cells = sweep.build_grid(_parse(tmp_path))
    parts = [sweep.in_shard(cells, (i, 4)) for i in range(1, 5)]
    assert sorted(c["id"] for p in parts for c in p) == sorted(c["id"] for c in cells)
    assert sum(len(p) for p in parts) == len(cells) and abs(len(parts[0]) - len(parts[3])) <= 1
    capsys.readouterr()
    sweep.main(["--corpus", "c", "--work", str(tmp_path / "w"), "--plan", "--shard", "2/4"])
    assert capsys.readouterr().out.count("cp -R") == len(parts[1])
    with pytest.raises(SystemExit):
        sweep.main(["--corpus", "c", "--work", str(tmp_path / "w"), "--shard", "5/4"])


def test_run_copies_the_corpus_per_cell_logs_each_run_and_resumes(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "questions.jsonl").write_text("x", encoding="utf-8")
    calls = []

    def fake(cmd, cwd=None):
        calls.append(cmd)
        report = Path(cmd[cmd.index("--report") + 1])
        arm = cmd[cmd.index("--arm") + 1]
        report.write_text(json.dumps({"arm": arm, "code_commit": "abc", "cpu_seconds": 1.5,
                                      **({"tie_seed": 20260915} if arm != "C" else {})}), encoding="utf-8")
        return subprocess.CompletedProcess(cmd, 0)

    a = _parse(tmp_path)                              # the defaults, for a Namespace of the right shape
    a.corpus, a.work, a.blocks, a.selectors, a.top_ks = str(corpus), str(tmp_path / "w"), ("selector",), ("lexical",), (3, 5)
    a.shard, a.force = (1, 2), False
    cells = sweep.in_shard(sweep.build_grid(a), a.shard)
    assert [c["id"] for c in cells] == ["s-lexical-k03"]
    assert sweep.execute(cells, a, runner=fake) == 0 and len(calls) == 3
    assert (tmp_path / "w" / "s-lexical-k03" / "corpus" / "questions.jsonl").exists()
    log = [json.loads(x) for x in (tmp_path / "w" / "runs.shard1of2.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [r["run"] for r in log] == ["B", "F", "C"] and all(r["code_commit"] == "abc" and r["cpu_seconds"] == 1.5 for r in log)
    assert [r["tie_seed"] for r in log] == [20260915, 20260915, None]
    assert sweep.execute(cells, a, runner=fake) == 0 and len(calls) == 3, "reports that exist are not redone"
    a.force = True
    sweep.execute(cells, a, runner=fake)
    assert len(calls) == 6


def test_a_failed_run_stops_its_cell_and_is_counted(tmp_path):
    (tmp_path / "corpus").mkdir()
    a = _parse(tmp_path)
    a.blocks, a.selectors, a.top_ks, a.shard, a.force = ("selector",), ("lexical",), (3,), None, False
    cells = sweep.build_grid(a)
    seen = []

    def failing(cmd, cwd=None):
        seen.append(cmd)
        return subprocess.CompletedProcess(cmd, 1)
    assert sweep.execute(cells, a, runner=failing) == 1 and len(seen) == 1
