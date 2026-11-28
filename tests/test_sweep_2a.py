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

LABELS = ["r0.25", "r0.5", "r0.75", "r1", "r1.5", "r2", "r3", "r4", "own"]
OWN = {"s0": 0.5658, "s1": 0.0673, "s2": 0.4697}


def _grade(path, dropped=None):
    """A threshold-grid file with the nine points of every checkpoint (`dropped` maps a checkpoint to its lost labels)."""
    dropped = dropped or {}
    cps = {}
    for seg, own in OWN.items():
        pts = [{"label": lb, "r": None if lb == "own" else float(lb[1:]), "threshold": own if lb == "own" else 0.01 * (i + 1)}
               for i, lb in enumerate(LABELS) if lb not in dropped.get(seg, ())]
        cps[seg] = {"own_threshold": own, "revision": "rev", "points": pts, "dropped": []}
    path.write_text(json.dumps({"schema": 1, "dev": {"corpus": "dev", "manifest_sha256": "x"}, "checkpoints": cps}),
                    encoding="utf-8")
    return path


def _parse(tmp_path, *extra, dropped=None):
    grade = _grade(tmp_path / "grade.json", dropped)
    captured = {}
    real = sweep.build_grid

    def spy(a):
        captured["a"] = a
        return real(a)
    sweep.build_grid = spy
    try:
        sweep.main(["--work", str(tmp_path / "work"), "--grid-file", str(grade), "--plan", *extra])
    finally:
        sweep.build_grid = real
    return captured["a"]


def _runs(cells, status, catalogue):
    return sum(1 for c in cells if c["catalogue"] == catalogue for r in c["runs"] if r["status"] == status)


def test_the_default_grid_counts_runs_by_status_and_catalogue(tmp_path, capsys):
    cells = sweep.build_grid(_parse(tmp_path))
    assert len(cells) == 418 and sum(len(c["runs"]) for c in cells) == 1446
    assert [_runs(cells, s, 40) for s in sweep.STATUSES] == [570, 310, 120, 390]
    assert [_runs(cells, s, 200) for s in sweep.STATUSES] == [0, 14, 42, 0]
    assert {c["status"] for c in cells} == {"confirmatory", "descriptive", "ablation", "exploratory"}
    assert sum(c["status"] == "ablation" and c["catalogue"] == 200 for c in cells) == 6
    assert not [c for c in cells if c["catalogue"] == 200 and c["status"] not in ("ablation", "descriptive")]
    grid = json.loads((tmp_path / "work" / "grid.json").read_text(encoding="utf-8"))
    assert grid["n_runs"] == 1446 and grid["tie_seed"] == 20260915 and grid["threshold_grid"]["sha256"]
    assert grid["runs_by_status_and_catalogue"]["ablation/200"] == {"runs": 42} and grid["runs_by_status_and_catalogue"]["descriptive/200"] == {"runs": 14}
    assert len({c["corpus"] for c in grid["cells"]}) == 418, "every cell has a corpus copy of its own"
    assert len({c["id"] for c in grid["cells"]}) == 418
    out = capsys.readouterr().out
    assert out.count("cp -R") == 418 and out.count(" --arm B ") == 418


def test_the_rules_and_the_status_per_run(tmp_path):
    cells = {c["id"]: c for c in sweep.build_grid(_parse(tmp_path))}
    names = lambda cid: [r["name"] for r in cells[cid]["runs"]]       # noqa: E731
    stat = lambda cid: {r["name"]: r["status"] for r in cells[cid]["runs"]}       # noqa: E731
    three = ["B", "F", "C", "F_truncate", "C_truncate", "F_fill", "C_fill"]
    for cid in ("c2a_20261201__g-s0-own-lexical", "c2a_20261201__g-oracle-laya", "c2a_20261201__g-s2-own-laya"):
        assert names(cid) == three
        assert stat(cid) == {"B": "confirmatory", "F": "ablation", "C": "ablation", "F_truncate": "confirmatory",
                             "C_truncate": "confirmatory", "F_fill": "ablation", "C_fill": "ablation"}
    assert set(stat("c2a_20261201__g-s1-own-laya").values()) == {"descriptive"}
    assert names("c2a_20261201__g-s1-own-laya") == three
    assert names("c2a_20261201__g-s0-r2-lexical") == ["B", "F_truncate", "C_truncate"]
    assert set(stat("c2a_20261201__g-s0-r2-lexical").values()) == {"confirmatory"}
    assert set(stat("c2a_20261201__g-s1-r2-lexical").values()) == {"descriptive"}
    assert set(stat("c2a_20261201__g-s2-r4-laya").values()) == {"confirmatory"}
    assert names("c2a_20261201__s-ce-s0-k08") == ["B", "F_truncate", "C_truncate"]
    assert cells["c2a_20261201__s-ce-s0-k08"]["status"] == "exploratory"
    assert names("c2a_200__g-s2-own-lexical") == three and set(stat("c2a_200__g-s1-own-lexical").values()) == {"descriptive"}
    assert "c2a_200__g-s2-r2-lexical" not in cells and "c2a_200__s-lexical-oracle-k01" not in cells


def test_a_selector_cell_that_is_a_confirmatory_cell_is_not_run_twice(tmp_path):
    cells = {c["id"]: c for c in sweep.build_grid(_parse(tmp_path))}
    for sel in ("lexical", "laya"):
        assert "c2a_20261201__s-%s-oracle-k05" % sel not in cells and "c2a_20261201__s-%s-s0-k05" % sel not in cells
        assert cells["c2a_20261201__g-oracle-%s" % sel]["also"] == ["exploratory"]
        assert cells["c2a_20261201__g-s0-own-%s" % sel]["also"] == ["exploratory"]
    assert "c2a_20261201__s-ce-oracle-k05" in cells and "c2a_20261201__s-ce-s0-k05" in cells
    assert "c2a_20261201__s-lexical-s0-k03" in cells and cells["c2a_20261201__g-s2-own-laya"]["also"] == []


def test_thresholds_come_from_the_grade_file_and_a_dropped_point_is_not_run(tmp_path):
    cells = {c["id"]: c for c in sweep.build_grid(_parse(tmp_path, "--corpora", "runs/a", dropped={"s1": ("r0.25", "r4")}))}
    assert "a__g-s1-r0.25-lexical" not in cells and "a__g-s1-r4-laya" not in cells and "a__g-s1-r3-laya" in cells
    b = cells["a__g-s0-r1-lexical"]["runs"][0]["args"]
    assert b[b.index("--threshold") + 1] == "0.04" and b[b.index("--segmenter") + 1] == "s0"
    assert b[b.index("--checkpoint") + 1].replace("\\", "/").endswith("runs/sat/s0")
    own = cells["a__g-s1-own-lexical"]["runs"][0]["args"]
    assert "--threshold" not in own and "--cache" in own     # the own threshold is the checkpoint manifest's
    oracle = cells["a__g-oracle-lexical"]["runs"][0]["args"]
    assert "--threshold" not in oracle and "--checkpoint" not in oracle
    assert cells["a__g-s0-r1-lexical"]["r"] == 1.0 and cells["a__g-s0-own-lexical"]["point"] == "own"


def test_the_selector_block_and_the_generic_selector_name(tmp_path):
    a = _parse(tmp_path, "--corpora", "runs/a", "--blocks", "selector", "--topk-selectors", "lexical,ce,mine:foo",
               "--ce-selector", "ce:other@1")
    cells = {c["id"]: c for c in sweep.build_grid(a)}
    assert len(cells) == 3 * 2 * 5
    s = cells["a__s-ce-s0-k03"]["runs"][0]["args"]
    assert s[s.index("--top-k") + 1] == "3" and s[s.index("--selector") + 1] == "ce:other@1"
    assert "--threshold" not in s and s[s.index("--checkpoint") + 1].endswith("s0")
    o = cells["a__s-mine-foo-oracle-k01"]["runs"][0]["args"]
    assert o[o.index("--selector") + 1] == "mine:foo" and "--threshold" not in o
    assert {c["top_k"] for c in cells.values()} == {1, 2, 3, 5, 8}


def test_a_missing_grade_file_stops_the_plan(tmp_path, capsys):
    with pytest.raises(SystemExit):
        sweep.main(["--work", str(tmp_path / "w"), "--grid-file", str(tmp_path / "nope.json"), "--plan"])
    assert "threshold_grid.py" in capsys.readouterr().err


def test_shards_partition_the_cells_and_plan_prints_only_its_own(tmp_path, capsys):
    cells = sweep.build_grid(_parse(tmp_path))
    parts = [sweep.in_shard(cells, (i, 4)) for i in range(1, 5)]
    assert sorted(c["id"] for p in parts for c in p) == sorted(c["id"] for c in cells)
    assert sum(len(p) for p in parts) == len(cells) and abs(len(parts[0]) - len(parts[3])) <= 1
    capsys.readouterr()
    grade = tmp_path / "grade.json"
    sweep.main(["--work", str(tmp_path / "w"), "--grid-file", str(grade), "--plan", "--shard", "2/4"])
    assert capsys.readouterr().out.count("cp -R") == len(parts[1])
    with pytest.raises(SystemExit):
        sweep.main(["--work", str(tmp_path / "w"), "--grid-file", str(grade), "--shard", "5/4"])


def _small(tmp_path, corpus):
    a = _parse(tmp_path, "--corpora", str(corpus), "--blocks", "selector", "--topk-selectors", "lexical",
               "--topk-segmenters", "oracle", "--top-ks", "3,5")
    a.shard, a.force = (1, 2), False
    return a


def test_run_copies_the_corpus_per_cell_logs_each_run_and_resumes(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    (corpus / "questions.jsonl").write_text("x", encoding="utf-8")
    calls = []

    def fake(cmd, cwd=None, env=None):
        calls.append(cmd)
        report = Path(cmd[cmd.index("--report") + 1])
        arm = cmd[cmd.index("--arm") + 1]
        report.write_text(json.dumps({"arm": arm, "code_commit": "abc", "cpu_seconds": 1.5,
                                      **({"tie_seed": 20260915} if arm != "C" else {})}), encoding="utf-8")
        return subprocess.CompletedProcess(cmd, 0)

    a = _small(tmp_path, corpus)
    cells = sweep.in_shard(sweep.build_grid(a), a.shard)
    assert [c["id"] for c in cells] == ["corpus__s-lexical-oracle-k03"]
    assert sweep.execute(cells, a, runner=fake) == 0 and len(calls) == 3
    assert (Path(cells[0]["dir"]) / "corpus" / "questions.jsonl").exists()
    log = [json.loads(x) for x in (tmp_path / "work" / "runs.shard1of2.jsonl").read_text(encoding="utf-8").splitlines()]
    assert [r["run"] for r in log] == ["B", "F_truncate", "C_truncate"]
    assert all(r["code_commit"] == "abc" and r["cpu_seconds"] == 1.5 and r["status"] == "exploratory" for r in log)
    assert [r["tie_seed"] for r in log] == [20260915, 20260915, None]
    assert sweep.execute(cells, a, runner=fake) == 0 and len(calls) == 3, "reports that exist are not redone"
    a.force = True
    sweep.execute(cells, a, runner=fake)
    assert len(calls) == 6


def test_a_failed_run_stops_its_cell_and_is_counted(tmp_path):
    (tmp_path / "corpus").mkdir()
    a = _small(tmp_path, tmp_path / "corpus")
    a.shard = None
    cells = sweep.build_grid(a)
    seen = []

    def failing(cmd, cwd=None, env=None):
        seen.append(cmd)
        return subprocess.CompletedProcess(cmd, 1)
    assert sweep.execute(cells[:1], a, runner=failing) == 1 and len(seen) == 1


def test_cells_file_restricts_after_the_shard_and_logs_to_its_own_file(tmp_path, capsys):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    a = _small(tmp_path, corpus)
    a.shard = None
    all_cells = sweep.build_grid(a)
    assert len(all_cells) == 2
    ids = tmp_path / "metade_b.txt"
    ids.write_text("\n".join(["# comment", "", all_cells[1]["id"], "not-a-cell"]), encoding="utf-8")
    assert [c["id"] for c in sweep.only_cells(all_cells, ids)] == [all_cells[1]["id"]]
    assert sweep.only_cells(all_cells, None) is all_cells
    assert sweep.only_cells(sweep.in_shard(all_cells, (1, 2)), ids) == []
    a.cells = ids
    assert sweep._log_name(a) == "runs.metade_b.jsonl"
    a.cells = None
    a.shard = (2, 4)
    assert sweep._log_name(a) == "runs.shard2of4.jsonl"


def test_gpu_selectors_hide_the_gpu_from_every_run_but_b_and_f_of_a_listed_selector(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    a = _parse(tmp_path, "--corpora", str(corpus), "--blocks", "selector", "--topk-selectors", "lexical,laya",
               "--topk-segmenters", "oracle", "--top-ks", "5", "--gpu-selectors", "laya")
    a.shard, a.force = None, False
    assert a.gpu_selectors == ("laya",)
    cells = sweep.build_grid(a)
    seen = []

    def fake(cmd, cwd=None, env=None):
        seen.append((cmd[cmd.index("--selector") + 1] if "--selector" in cmd else None, cmd[cmd.index("--arm") + 1], env))
        report = Path(cmd[cmd.index("--report") + 1])
        report.write_text(json.dumps({"selector_device": "cuda"}), encoding="utf-8")
        return subprocess.CompletedProcess(cmd, 0)

    assert sweep.execute(cells, a, runner=fake) == 0
    by = {(sel, arm): env for sel, arm, env in seen}
    assert by[("laya", "B")] is not None and by[("laya", "B")].get("CUDA_VISIBLE_DEVICES") != ""
    assert by[("laya", "F")].get("CUDA_VISIBLE_DEVICES") != ""
    assert by[("lexical", "B")]["CUDA_VISIBLE_DEVICES"] == "" and by[("lexical", "F")]["CUDA_VISIBLE_DEVICES"] == ""
    assert by[(None, "C")]["CUDA_VISIBLE_DEVICES"] == ""
    log = [json.loads(x) for x in (tmp_path / "work" / "runs.jsonl").read_text(encoding="utf-8").splitlines()]
    assert all(r["device"] == "cuda" for r in log)


def test_without_gpu_selectors_the_runs_inherit_the_environment(tmp_path):
    corpus = tmp_path / "corpus"
    corpus.mkdir()
    a = _small(tmp_path, corpus)
    a.shard = None
    assert a.gpu_selectors == ()
    seen = []

    def fake(cmd, cwd=None, env=None):
        seen.append(env)
        Path(cmd[cmd.index("--report") + 1]).write_text("{}", encoding="utf-8")
        return subprocess.CompletedProcess(cmd, 0)
    sweep.execute(sweep.build_grid(a)[:1], a, runner=fake)
    assert seen and all(e is None for e in seen)
