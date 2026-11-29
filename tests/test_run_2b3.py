"""`scripts/run_2b3.py`: the grid of item 2b.3 (S1 against S3, B against F without markup), its shards, its device rule and a
whole run of it with a fake satellite. Nothing here needs a model or an API."""

import importlib.util
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from ai_librarian import cli
from ai_librarian.segmenter import satellite as satellite_module
from ai_librarian.segmenter.manifest import TrainingManifest
from ai_librarian.segmenter.satellite import SatelliteSegmenter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
_SPEC = importlib.util.spec_from_file_location("run_2b3", ROOT / "scripts" / "run_2b3.py")
r2 = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(r2)


@pytest.fixture
def llm(tmp_path):
    """A stand-in for the `filter/` directory of the LLM corpus: one tiny template corpus per language."""
    for lang in ("pt", "en"):
        assert cli.main(["corpus", "--out", str(tmp_path / "llm" / lang), "--n", "3", "--seed", "1",
                         "--language", lang]) == 0
    return tmp_path / "llm"


@pytest.fixture
def sat(tmp_path):
    """The checkpoint directories the grid points at (names only: the segmenter is faked where it is loaded)."""
    for name in ("s0", "s1", "s3_n256_s20260915"):
        (tmp_path / "sat" / name).mkdir(parents=True)
    return tmp_path / "sat"


def _args(tmp_path, llm, sat, *extra):
    return ["--work", str(tmp_path / "work"), "--llm-dir", str(llm), "--checkpoints", str(sat), "--s3-n", "256",
            "--s3-seed", "20260915", *extra]


def _grid(tmp_path, llm, sat, *extra):
    assert r2.main([*_args(tmp_path, llm, sat, *extra), "--plan"]) == 0
    return json.loads((tmp_path / "work" / "grid.json").read_text(encoding="utf-8"))


def _flag(args, name):
    return args[args.index(name) + 1]


def test_the_plan_for_two_languages_is_136_runs_in_56_cells(tmp_path, llm, sat, capsys):
    g = _grid(tmp_path, llm, sat)
    assert (g["n_cells"], g["n_arm_runs"], g["n_eval_runs"], g["n_runs"]) == (56, 128, 8, 136)
    assert g["status"] == "exploratory" and g["preregistered"] is False and g["item"] == "2b.3"
    assert {c["status"] for c in g["cells"]} == {"exploratory"} == {r["status"] for c in g["cells"] for r in c["runs"]}
    assert g["device"]["gpu_selectors"] == ["laya"] and g["device"]["eval_device"] == "gpu"
    assert "fact_mrr" in g["metrics"]["not_valid"] and "contained_mrr" in g["metrics"]["read"]
    assert g["s3"] == {"n": 256, "seed": 20260915, "curve": "decision 0021"}
    arm = [c for c in g["cells"] if c["kind"] == "arm"]
    assert len({c["id"] for c in g["cells"]}) == 56
    assert {(c["language"], c["variant"], c["segmenter"], c["selector"]) for c in arm} == {
        (lang, var, seg, sel) for lang in ("pt", "en") for var in ("llm", "nomarkup", "nopages") for seg in ("oracle", "s0", "s1", "s3")
        for sel in ("lexical", "laya")}
    assert {c["device"] for c in arm if c["selector"] == "laya"} == {"gpu"} and {c["device"] for c in arm if c["selector"] == "lexical"} == {"cpu"}
    nopages = [c for c in arm if c["variant"] == "nopages"]
    assert nopages and all([r["arm"] for r in c["runs"]] == ["B", "F"] for c in nopages)
    oracle = [c for c in arm if c["segmenter"] == "oracle"]
    assert oracle and all(c["checkpoint"] is None and "--checkpoint" not in c["runs"][0]["args"] for c in oracle)
    out = capsys.readouterr().out
    assert out.count("scripts/strip_markup.py") == 4 and out.count("--boundary none") == 2 and out.count("satellite eval") == 8


def test_the_arm_commands_follow_the_sweep_and_carry_the_passages_for_the_factuality_judge(tmp_path, llm, sat):
    g = _grid(tmp_path, llm, sat)
    c = next(c for c in g["cells"] if c["id"] == "en__nomarkup__s3-laya")
    b, f, ch = c["runs"]
    assert [r["name"] for r in c["runs"]] == ["B", "F_truncate", "C_truncate"]
    assert _flag(b["args"], "--segmenter") == "s3" and _flag(b["args"], "--checkpoint").endswith("s3_n256_s20260915")
    assert _flag(b["args"], "--selector") == "laya" and "--threshold" not in b["args"]
    assert _flag(f["args"], "--selector") == "laya" and _flag(f["args"], "--exact-budget") == "truncate"
    assert _flag(ch["args"], "--exact-budget") == "truncate" and _flag(ch["args"], "--context-model") == "section"
    assert all(_flag(r["args"], "--passages").endswith(".passages.jsonl") for r in c["runs"])
    assert len({_flag(r["args"], "--corpus") for r in c["runs"]}) == 1 and c["corpus_source"].endswith(os.path.join("_nomarkup", "en"))
    ev = next(c for c in g["cells"] if c["id"] == "pt__llm__eval-s1")
    assert _flag(ev["runs"][0]["args"], "--model").endswith("s1") and "--save-scores" in ev["runs"][0]["args"]
    assert _flag(ev["runs"][0]["args"], "--corpus") == str(llm / "pt")


def test_the_s3_size_and_seed_name_the_checkpoint_and_are_required(tmp_path, llm, sat):
    g = _grid(tmp_path, llm, sat, "--segmenters", "s3", "--eval-segmenters", "", "--languages", "pt", "--variants", "llm")
    assert g["n_runs"] == 6 and all(c["checkpoint"].endswith("s3_n256_s20260915") for c in g["cells"])
    with pytest.raises(SystemExit):
        r2.main(["--work", str(tmp_path / "w"), "--plan"])


def test_shards_split_whole_cells_and_each_shard_gets_both_selectors(tmp_path, llm, sat):
    g = _grid(tmp_path, llm, sat)
    ids = [c["id"] for c in g["cells"]]
    for n in (2, 3, 4):
        parts = [[c["id"] for c in r2.in_shard(g["cells"], (i, n))] for i in range(1, n + 1)]
        assert sorted(x for p in parts for x in p) == sorted(ids)
        assert all(any("-laya" in x for x in p) and any("-lexical" in x for x in p) for p in parts)
    only = tmp_path / "only.txt"
    only.write_text("# a\npt__llm__s0-lexical\n\nen__llm__eval-s3\n", encoding="utf-8")
    assert [c["id"] for c in r2.only_cells(g["cells"], only)] == ["pt__llm__s0-lexical", "en__llm__eval-s3"]


class _Fake:
    """A runner that records each command and its environment and writes the report the command names."""

    def __init__(self, fail: str | None = None):
        self.calls, self.fail = [], fail

    def __call__(self, cmd, cwd=None, env=None):
        self.calls.append((cmd, env))
        report = Path(cmd[cmd.index("--report") + 1])
        bad = self.fail is not None and self.fail in " ".join(cmd)
        if not bad:
            report.parent.mkdir(parents=True, exist_ok=True)
            report.write_text(json.dumps({"code_commit": "abc", "cpu_seconds": 1.0, "tie_seed": 7, "selector_device": "cuda"}), encoding="utf-8")
        return subprocess.CompletedProcess(cmd, 1 if bad else 0)


def _run(tmp_path, llm, sat, runner, *extra):
    argv = _args(tmp_path, llm, sat, *extra)
    ap_args = {}
    real = r2.build_grid

    def spy(ns):
        ap_args["a"] = ns
        return real(ns)
    r2.build_grid = spy
    try:
        assert r2.main([*argv, "--plan"]) == 0
    finally:
        r2.build_grid = real
    a = ap_args["a"]
    cells = r2.in_shard(r2.build_grid(a), a.shard)
    return a, r2.execute(cells, a, runner=runner), cells


def test_the_device_rule_gpu_for_the_satellite_selector_and_nothing_else(tmp_path, llm, sat, monkeypatch):
    monkeypatch.setenv("CUDA_VISIBLE_DEVICES", "0")
    fake = _Fake()
    _, failed, cells = _run(tmp_path, llm, sat, fake, "--languages", "pt", "--variants", "llm")
    assert failed == 0
    by = {}
    for cmd, env in fake.calls:
        arm = cmd[cmd.index("--arm") + 1] if "--arm" in cmd else "eval"
        sel = _flag(cmd, "--selector") if "--selector" in cmd else None
        by[(arm, sel)] = env["CUDA_VISIBLE_DEVICES"] if env else "inherit"      # "0": the GPU the test left visible
    assert by == {("B", "lexical"): "", ("F", "lexical"): "", ("C", None): "", ("B", "laya"): "0",
                  ("F", "laya"): "0", ("eval", None): "inherit"}


def test_eval_device_gpu_and_no_gpu_selectors(tmp_path, llm, sat, monkeypatch):
    monkeypatch.setenv("CUDA_VISIBLE_DEVICES", "0")
    fake = _Fake()
    _run(tmp_path, llm, sat, fake, "--languages", "pt", "--variants", "llm", "--eval-device", "gpu", "--segmenters", "s1")
    evals = [env for cmd, env in fake.calls if "satellite" in cmd]
    assert evals == [None, None]
    fake = _Fake()
    _run(tmp_path / "x", llm, sat, fake, "--languages", "pt", "--variants", "llm", "--gpu-selectors", "", "--segmenters", "s1")
    assert all(env is None for cmd, env in fake.calls if "--arm" in cmd)


def test_a_run_makes_the_stripped_corpora_copies_each_cell_logs_and_skips_what_is_done(tmp_path, llm, sat):
    fake = _Fake()
    a, failed, cells = _run(tmp_path, llm, sat, fake, "--languages", "pt", "--segmenters", "s1", "--selectors", "lexical",
                            "--shard", "1/1")
    assert failed == 0
    nomarkup = tmp_path / "work" / "_nomarkup" / "pt"
    assert json.loads((nomarkup / "manifest.json").read_text(encoding="utf-8"))["markup_stripped"]["boundary"] == "sentinel"
    assert (tmp_path / "work" / "pt" / "nomarkup" / "s1-lexical" / "corpus" / "docs").is_dir()
    assert not (tmp_path / "work" / "pt" / "llm" / "eval-s1" / "corpus").exists()          # eval only reads
    rows = [json.loads(x) for x in (tmp_path / "work" / "runs2b3.shard1of1.jsonl").read_text(encoding="utf-8").splitlines()]
    assert len(rows) == 3 + 3 + 2 + 4 and {r["exit_code"] for r in rows} == {0}
    assert {(r["variant"], r["run"]) for r in rows} >= {("nomarkup", "B"), ("llm", "C_truncate"), ("llm", "eval")}
    assert all(r["code_commit"] == "abc" and r["status"] == "exploratory" for r in rows)
    again = _Fake()
    cells2 = r2.in_shard(r2.build_grid(a), a.shard)
    assert r2.execute(cells2, a, runner=again) == 0 and again.calls == []


def test_a_failed_run_stops_its_cell_and_is_counted(tmp_path, llm, sat):
    fake = _Fake(fail="--arm F")
    _, failed, _ = _run(tmp_path, llm, sat, fake, "--languages", "pt", "--variants", "llm", "--segmenters", "s1",
                        "--selectors", "lexical", "--eval-segmenters", "")
    assert failed == 1 and len(fake.calls) == 2                       # B ran, F failed, C did not


def test_a_stale_stripped_corpus_is_refused_and_a_missing_checkpoint_is_named(tmp_path, llm, sat, capsys):
    _run(tmp_path, llm, sat, _Fake(), "--languages", "pt", "--segmenters", "s1", "--selectors", "lexical")
    (llm / "pt" / "docs" / sorted(p.name for p in (llm / "pt" / "docs").glob("*.md"))[0]).write_text("# changed\n\ntext\n", encoding="utf-8")
    with pytest.raises(SystemExit, match="another version"):
        _run(tmp_path, llm, sat, _Fake(), "--languages", "pt", "--segmenters", "s1", "--selectors", "lexical", "--force")
    shutil.rmtree(sat / "s3_n256_s20260915")
    with pytest.raises(SystemExit, match="s3_n256_s20260915"):
        r2.main([*_args(tmp_path, llm, sat), "--run", "--segmenters", "s3"])


class _Scorer:
    def margins(self, windows):
        return [float((i % 5) - 2) for i in range(len(windows))]


def test_a_whole_run_with_a_fake_satellite_writes_every_report(tmp_path, llm, sat, monkeypatch):
    """The real `arm` and `satellite eval` commands, in this process, with the satellite replaced by a fake scorer and the
    open models by `hashing` and `overlap`: the grid, the stripped corpora and the reports hang together."""
    def fake_sat(path):
        return SatelliteSegmenter(_Scorer(), TrainingManifest(signal=Path(path).name.split("_")[0], backbone="fake", revision="0",
                                                               question="q", window_size=2, seed=1, threshold=0.5))
    real_load = cli.load_segmenter
    monkeypatch.setattr(cli, "load_segmenter",
                        lambda name, checkpoint=None: real_load(name) if name == "oracle" else fake_sat(checkpoint))
    monkeypatch.setattr(satellite_module, "load_satellite", fake_sat)

    def in_process(cmd, cwd=None, env=None):
        return subprocess.CompletedProcess(cmd, cli.main(cmd[cmd.index("ai_librarian") + 1:]))

    argv = _args(tmp_path, llm, sat, "--languages", "pt", "--selectors", "lexical", "--embedder", "hashing",
                 "--reranker", "overlap", "--cache", str(tmp_path / "cache.sqlite3"), "--eval-segmenters", "s1,s3")
    assert r2.main([*argv, "--plan"]) == 0
    ns = {}
    real = r2.build_grid
    r2.build_grid = lambda a: (ns.setdefault("a", a), real(a))[1]
    try:
        r2.main([*argv, "--plan"])
    finally:
        r2.build_grid = real
    a = ns["a"]
    cells = real(a)
    assert r2.execute(cells, a, runner=in_process) == 0
    for c in cells:
        for run in c["runs"]:
            rep = json.loads(Path(run["report"]).read_text(encoding="utf-8"))
            if c["kind"] == "eval":
                assert 0.0 <= rep["auroc"] <= 1.0
                assert Path(run["report"]).parent.name == "reports"
            else:
                assert rep["aggregate"]["contained_mrr"] is not None and rep["aggregate"]["fact_mrr"] is not None
                assert Path(run["report"].replace(".json", ".passages.jsonl")).exists()
    f = json.loads(Path(next(c for c in cells if c["id"] == "pt__nomarkup__s3-lexical")["runs"][1]["report"]).read_text(encoding="utf-8"))
    assert f["exact_budget"] == "truncate" and f["budget_run"]["segmenter"] == "s3"
