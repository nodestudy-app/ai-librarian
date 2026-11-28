"""The grid of phase 2a: B against C and F as the segmenter's boundary threshold, the budget rule and the selector move.

    python scripts/sweep_2a.py --corpus runs/c1 --work runs/sweep_2a --checkpoints runs/sat --plan
    python scripts/sweep_2a.py --corpus runs/c1 --work runs/sweep_2a --checkpoints runs/sat --run --shard 2/4

Three blocks, each cell a copy of the corpus of its own (`arm --arm B` rewrites `budget_B.json` in the corpus it runs on,
and C and F read it, so two cells can never share a directory; see the README of 2026-11-27-corpus-template):

  granularity  for each satellite segmenter (s0, s1, s2) and each boundary threshold, B on that segmentation, then F and C
               at the tokens that B sent (the budget of every cell is recomputed from its own B), each also under every
               exact-budget mode: C and F complete B's budget as closely as they can without passing it (`truncate` cuts
               the next chunk at the last word that fits, `fill` adds the later chunks that fit whole). The oracle
               segmentation is one more cell, with no threshold.
  selector     under the oracle segmentation, each selector (lexical, the satellite `laya`, the open cross-encoder of
               decision 0012) with each top_k of B; F under the same selector and C at B's tokens.

`--plan` (the default when `--run` is not given) prints the commands and writes the JSON manifest of the grid, which
`scripts/robustness_2a.py` reads; it runs nothing. `--run` executes the cells in the shard, skipping a report that is
already there (`--force` redoes it). `--shard i/n` (i from 1 to n) gives this machine every n-th cell in the manifest's
order, whole cells, because the runs of a cell depend on each other. Each run appends to `<work>/runs.shard<i>of<n>.jsonl`
the `code_commit`, the CPU seconds, the wall seconds and the `tie_seed` its report records. The tie seed orders the
ties of the lexical floor, which B and F read; C reads none, so its `tie_seed` is null.

Nothing here calls a paid API: the providers are the ones named by `--embedder`, `--reranker` and `--selectors`, open
models by default. It needs the `satellite` extra for s0 to s2 and for `laya`, and `open` for the cross-encoder.
"""

from __future__ import annotations

import argparse
import json
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ai_librarian.experiment.budget import EXACT_MODES  # noqa: E402
from ai_librarian.librarian.catalogue import TIE_SEED  # noqa: E402

SCHEMA = 1
EMBEDDER = "st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
CROSS_ENCODER = "ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825"
THRESHOLDS = (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9)
SEGMENTERS = ("s0", "s1", "s2")
SELECTORS = ("lexical", "laya", "ce")
TOP_KS = (1, 3, 5, 8, 12)
BLOCKS = ("granularity", "selector")
#: a selector alias in the grid -> the spec `--selector` takes
SELECTOR_SPECS = {"lexical": "lexical", "laya": "laya", "ce": CROSS_ENCODER}


def _csv(text: str, cast=str) -> tuple:
    return tuple(cast(x) for x in text.split(",") if x.strip())


def _slug(x) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", str(x)).strip("-")


def _shard(text: str) -> tuple[int, int]:
    m = re.fullmatch(r"(\d+)/(\d+)", text.strip())
    if not m or not 1 <= int(m.group(1)) <= int(m.group(2)):
        raise argparse.ArgumentTypeError("--shard is i/n with 1 <= i <= n, for example 2/4")
    return int(m.group(1)), int(m.group(2))


def _run(name: str, arm: str, report: Path, args: list[str], *, exact: str | None = None) -> dict:
    return {"name": name, "arm": arm, "exact_budget": exact, "report": str(report), "args": args}


def build_grid(a: argparse.Namespace) -> list[dict]:
    """The cells of the grid, in a fixed order, each with its runs and their arguments (no paths of this machine inside
    `args` but the corpus copy and the report, both under `--work`)."""
    work = Path(a.work)
    cells = []

    def cell(cid: str, block: str, *, segmenter: str, threshold, selector: str, top_k, exact_modes: tuple[str, ...]):
        folder, reports = work / cid, work / cid / "reports"
        corpus = folder / "corpus"
        spec = SELECTOR_SPECS.get(selector, selector)
        b_args = ["--arm", "B", "--corpus", str(corpus), "--segmenter", segmenter, "--selector", spec]
        if segmenter != "oracle":
            b_args += ["--checkpoint", str(Path(a.checkpoints) / segmenter)]
        if threshold is not None:
            b_args += ["--threshold", f"{threshold:g}"]
        if top_k is not None:
            b_args += ["--top-k", str(top_k)]
        f_args = ["--arm", "F", "--corpus", str(corpus), "--selector", spec]
        c_args = ["--arm", "C", "--corpus", str(corpus), "--context-model", "section", "--embedder", a.embedder,
                  "--reranker", a.reranker, "--cache", a.cache]
        runs = [_run("B", "B", reports / "B.json", b_args), _run("F", "F", reports / "F.json", f_args),
                _run("C", "C", reports / "C.json", c_args)]
        for mode in exact_modes:
            runs.append(_run(f"F_{mode}", "F", reports / f"F_{mode}.json", f_args + ["--exact-budget", mode], exact=mode))
            runs.append(_run(f"C_{mode}", "C", reports / f"C_{mode}.json", c_args + ["--exact-budget", mode], exact=mode))
        cells.append({"id": cid, "block": block, "segmenter": segmenter, "threshold": threshold, "selector": selector,
                      "selector_spec": spec, "top_k": top_k, "dir": str(folder), "corpus": str(corpus), "runs": runs})

    modes = tuple(a.exact_modes)
    if "granularity" in a.blocks:
        cell("g-oracle", "granularity", segmenter="oracle", threshold=None, selector=a.granularity_selector, top_k=None,
             exact_modes=modes)
        for seg in a.segmenters:
            for th in a.thresholds:
                cell(f"g-{seg}-t{th:.2f}", "granularity", segmenter=seg, threshold=th, selector=a.granularity_selector,
                     top_k=None, exact_modes=modes)
    if "selector" in a.blocks:
        for sel in a.selectors:
            for k in a.top_ks:
                cell(f"s-{_slug(sel)}-k{k:02d}", "selector", segmenter="oracle", threshold=None, selector=sel, top_k=k,
                     exact_modes=())
    for i, c in enumerate(cells):
        c["index"] = i
    return cells


def command(run: dict) -> list[str]:
    return [sys.executable, "-m", "ai_librarian", "arm", *run["args"], "--report", run["report"]]


def manifest(a: argparse.Namespace, cells: list[dict]) -> dict:
    n_runs = sum(len(c["runs"]) for c in cells)
    return {"schema": SCHEMA, "corpus": str(a.corpus), "work": str(a.work), "tie_seed": TIE_SEED,
            "axes": {"segmenters": list(a.segmenters), "thresholds": list(a.thresholds), "selectors": list(a.selectors),
                     "top_ks": list(a.top_ks), "exact_modes": list(a.exact_modes), "blocks": list(a.blocks),
                     "granularity_selector": a.granularity_selector},
            "providers": {"embedder": a.embedder, "reranker": a.reranker, "cross_encoder": CROSS_ENCODER},
            "n_cells": len(cells), "n_runs": n_runs, "cells": cells}


def in_shard(cells: list[dict], shard: tuple[int, int] | None) -> list[dict]:
    if shard is None:
        return cells
    i, n = shard
    return [c for c in cells if c["index"] % n == i - 1]


def _code_commit() -> str | None:
    try:
        head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True,
                              check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--untracked-files=no"],
                               capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return head + ("+dirty" if dirty else "")


def execute(cells: list[dict], a: argparse.Namespace, runner=subprocess.run) -> int:
    """Run the cells' runs, each cell on its own copy of the corpus. Returns the number of runs that failed."""
    log_name = "runs.jsonl" if a.shard is None else f"runs.shard{a.shard[0]}of{a.shard[1]}.jsonl"
    log = Path(a.work) / log_name
    log.parent.mkdir(parents=True, exist_ok=True)
    failed = 0
    for c in cells:
        corpus = Path(c["corpus"])
        if not corpus.exists():
            shutil.copytree(a.corpus, corpus)                       # the plan prints it as cp -R
        for run in c["runs"]:
            report = Path(run["report"])
            if report.exists() and not a.force:
                print(f"skip {c['id']}/{run['name']}: {report} exists")
                continue
            report.parent.mkdir(parents=True, exist_ok=True)
            wall = time.perf_counter()
            done = runner(command(run), cwd=ROOT)
            wall = time.perf_counter() - wall
            row = {"cell": c["id"], "run": run["name"], "report": run["report"], "exit_code": done.returncode,
                   "wall_seconds": round(wall, 3), "argv": command(run)}
            if done.returncode == 0 and report.exists():
                rep = json.loads(report.read_text(encoding="utf-8"))
                row.update({"code_commit": rep.get("code_commit"), "cpu_seconds": rep.get("cpu_seconds"),
                            "tie_seed": rep.get("tie_seed")})
            else:
                failed += 1
                row["code_commit"] = _code_commit()
            with log.open("a", encoding="utf-8") as f:
                f.write(json.dumps(row) + "\n")
            if done.returncode != 0:
                print(f"FAILED {c['id']}/{run['name']} (exit {done.returncode}); the rest of this cell needs it, moving on",
                      file=sys.stderr)
                break
    return failed


def print_plan(cells: list[dict], a: argparse.Namespace) -> None:
    for c in cells:
        print(f"# cell {c['index']} {c['id']}")
        print(shlex.join(["cp", "-R", str(a.corpus), c["corpus"]]))
        for run in c["runs"]:
            print(shlex.join(["python", "-m", "ai_librarian", "arm", *run["args"], "--report", run["report"]]))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus", type=Path, required=True, help="the corpus directory every cell copies")
    ap.add_argument("--work", type=Path, required=True, help="where the cells, their reports and the manifest go")
    ap.add_argument("--checkpoints", type=Path, default=Path("runs/sat"), help="the directory holding s0, s1 and s2")
    ap.add_argument("--blocks", type=lambda t: _csv(t), default=BLOCKS, help=f"default {','.join(BLOCKS)}")
    ap.add_argument("--segmenters", type=lambda t: _csv(t), default=SEGMENTERS)
    ap.add_argument("--thresholds", type=lambda t: _csv(t, float), default=THRESHOLDS)
    ap.add_argument("--exact-modes", type=lambda t: _csv(t), default=EXACT_MODES,
                    help="the exact-budget modes C and F also run under in the granularity block; empty for none")
    ap.add_argument("--granularity-selector", default="lexical", help="the selector of the granularity block")
    ap.add_argument("--selectors", type=lambda t: _csv(t), default=SELECTORS,
                    help="selector block: lexical, laya, ce (the open cross-encoder of decision 0012) or any --selector spec")
    ap.add_argument("--top-ks", type=lambda t: _csv(t, int), default=TOP_KS, help="selector block: B's top_k values")
    ap.add_argument("--embedder", default=EMBEDDER)
    ap.add_argument("--reranker", default=CROSS_ENCODER)
    ap.add_argument("--cache", default="runs/cache/sweep_2a.sqlite3")
    ap.add_argument("--manifest", type=Path, help="where to write the grid (default <work>/grid.json)")
    ap.add_argument("--shard", type=_shard, help="i/n: this machine's cells, i from 1 to n")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--plan", action="store_true", help="print the commands and write the manifest; run nothing (default)")
    mode.add_argument("--run", action="store_true", help="execute the cells of the shard")
    ap.add_argument("--force", action="store_true", help="redo a run whose report already exists")
    a = ap.parse_args(argv)
    bad = [x for x in a.blocks if x not in BLOCKS] + [m for m in a.exact_modes if m not in EXACT_MODES]
    bad += [s for s in a.segmenters if s not in ("s0", "s1", "s2", "s3")]
    if bad:
        ap.error(f"unknown value(s): {bad}")
    if any(not 0 < t < 1 for t in a.thresholds):
        ap.error("thresholds are probabilities strictly between 0 and 1")
    cells = build_grid(a)
    grid = manifest(a, cells)
    target = a.manifest or Path(a.work) / "grid.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(grid, indent=1) + "\n", encoding="utf-8")
    mine = in_shard(cells, a.shard)
    if not a.run:
        print_plan(mine, a)
        print(f"# {len(mine)} of {len(cells)} cells, {sum(len(c['runs']) for c in mine)} of {grid['n_runs']} runs; "
              f"manifest {target}", file=sys.stderr)
        return 0
    failed = execute(mine, a)
    print(f"{len(mine)} cells, {failed} failed run(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
