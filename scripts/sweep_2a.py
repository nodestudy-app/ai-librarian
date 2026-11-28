"""The grid of phase 2a: B against C and F as the segmenter's cut rate, the budget rule and the selector move.

    python scripts/sweep_2a.py --work runs/sweep_2a --checkpoints runs/sat --plan
    python scripts/sweep_2a.py --work runs/sweep_2a --checkpoints runs/sat --run --shard 2/4

Every cell is a copy of one corpus of its own (`arm --arm B` rewrites `budget_B.json` in the corpus it runs on, and C
and F read it, so two cells can never share a directory), and carries a `status` (preregistration 5, 8 and 9):

  confirmatory  oracle, s0 and s2 under `truncate` only (section 5: at the checkpoint's own threshold, x the lexical and
                the satellite selector; section 8.1: the points of the s0 and s2 curves);
  descriptive   s1 everywhere (own threshold, curve points, every rule): it saturates on the template;
  ablation      the other budget rules (`standard`, `fill`) on the confirmatory cells, and the catalogue of 200
                documents (a corpus of its own, the same cells, the three rules);
  exploratory   selector x top_k (8.3): oracle and s0, selectors lexical, laya and `ce`, top_k 1, 2, 3, 5, 8. A cell
                that is already a cell above (top_k 5, same selector and segmenter) is not run twice: it carries
                `also: ["exploratory"]`.

Status is per run (`run["status"]`); a cell's `status` is its B run's.

The granularity thresholds are not swept raw: they are read from `docs/fase-2/grade-limiar.json`, written by
`scripts/threshold_grid.py` on the development corpus (the thresholds that make each checkpoint cut at r times the
oracle's boundary rate, plus the checkpoint's own threshold). A point the file dropped is not in the grid. The three
rules: `standard` (the whole chunks that fit, no flag), `truncate` (the next chunk cut at the last word that fits) and
`fill` (the later chunks that fit whole). B runs first, then F and C for each rule, at the tokens B sent.

`--corpora` lists the corpora (default the five confirmatory c2a_20261201..05 and the 200-document one,
`--catalogue-200` names which of them is the ablation). `--plan` (the default when `--run` is not given) prints the
commands and writes the JSON manifest of the grid, which `scripts/robustness_2a.py` reads; it runs nothing. `--run`
executes the cells in the shard, skipping a report that is already there (`--force` redoes it). `--shard i/n` (i from
1 to n) gives this machine every n-th cell in the manifest's order, whole cells, because the runs of a cell depend on
each other. Each run appends to `<work>/runs.shard<i>of<n>.jsonl` the `code_commit`, the CPU seconds, the wall seconds
and the `tie_seed` its report records. The tie seed orders the ties of the lexical floor, which B and F read; C reads
none, so its `tie_seed` is null.

Nothing here calls a paid API: the providers are the ones named by `--embedder`, `--reranker` and `--ce-selector`, open
models by default. It needs the `satellite` extra for s0 to s2 and for `laya`, and `open` for the cross-encoder.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from ai_librarian.librarian.catalogue import TIE_SEED  # noqa: E402
from threshold_grid import read_grid, sha256_file  # noqa: E402

SCHEMA = 2
EMBEDDER = "st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42"
CROSS_ENCODER = "ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825"
GRID_FILE = Path("docs/fase-2/grade-limiar.json")
CORPORA = tuple(f"runs/c2a_2026120{i}" for i in range(1, 6)) + ("runs/c2a_200",)
CATALOGUE_200 = ("c2a_200",)
SEGMENTERS = ("s0", "s1", "s2")
DESCRIPTIVE = ("s1",)
SELECTORS = ("lexical", "laya")
TOPK_SELECTORS = ("lexical", "laya", "ce")
TOPK_SEGMENTERS = ("oracle", "s0")
TOP_KS = (1, 2, 3, 5, 8)
DEFAULT_TOP_K = 5
RULES = ("standard", "truncate", "fill")
BLOCKS = ("granularity", "selector", "ablation")
STATUSES = ("confirmatory", "descriptive", "ablation", "exploratory")


def _csv(text: str, cast=str) -> tuple:
    return tuple(cast(x) for x in text.split(",") if x.strip())


def _slug(x) -> str:
    return re.sub(r"[^A-Za-z0-9]+", "-", str(x)).strip("-")


def _shard(text: str) -> tuple[int, int]:
    m = re.fullmatch(r"(\d+)/(\d+)", text.strip())
    if not m or not 1 <= int(m.group(1)) <= int(m.group(2)):
        raise argparse.ArgumentTypeError("--shard is i/n with 1 <= i <= n, for example 2/4")
    return int(m.group(1)), int(m.group(2))


def _run(name: str, arm: str, report: Path, args: list[str], *, exact: str | None = None, status: str | None = None) -> dict:
    return {"name": name, "arm": arm, "exact_budget": exact, "status": status, "report": str(report), "args": args}


def _points(grid: dict, seg: str) -> list[dict]:
    try:
        return grid["checkpoints"][seg]["points"]
    except KeyError:
        raise SystemExit(f"{seg} is not in the threshold grid; run scripts/threshold_grid.py first") from None


def _own(grid: dict, seg: str) -> float:
    try:
        return float(grid["checkpoints"][seg]["own_threshold"])
    except KeyError:
        raise SystemExit(f"{seg} is not in the threshold grid; run scripts/threshold_grid.py first") from None


def _fmt(t: float) -> str:
    return format(t, ".10g")


def build_grid(a: argparse.Namespace) -> list[dict]:
    """The cells of the grid, in a fixed order, each with its runs and their arguments (no paths of this machine inside
    `args` but the corpus copy and the report, both under `--work`)."""
    work = Path(a.work)
    grid = a.threshold_grid
    cells = []

    def cell(cid: str, block: str, status, src: str, *, segmenter: str, threshold, point, r, selector: str,
             top_k, rules: tuple[str, ...]):
        """`status` is one label for every run of the cell, or a dict {"B": ..., rule: ...} when the rules differ."""
        st = status if isinstance(status, dict) else {k: status for k in ("B", *RULES)}
        name = Path(src).name
        folder = work / name / cid
        reports, corpus = folder / "reports", folder / "corpus"
        spec = a.selector_specs.get(selector, selector)
        b_args = ["--arm", "B", "--corpus", str(corpus), "--segmenter", segmenter, "--selector", spec,
                  "--cache", a.cache]
        if segmenter != "oracle":
            b_args += ["--checkpoint", str(Path(a.checkpoints) / segmenter)]
        if threshold is not None and point != "own":     # the own threshold is the checkpoint manifest's
            b_args += ["--threshold", _fmt(threshold)]
        if top_k is not None:
            b_args += ["--top-k", str(top_k)]
        f_args = ["--arm", "F", "--corpus", str(corpus), "--selector", spec, "--cache", a.cache]
        c_args = ["--arm", "C", "--corpus", str(corpus), "--context-model", "section", "--embedder", a.embedder,
                  "--reranker", a.reranker, "--cache", a.cache]
        runs = [_run("B", "B", reports / "B.json", b_args, status=st["B"])]
        for rule in rules:
            tag, extra = ("", []) if rule == "standard" else (f"_{rule}", ["--exact-budget", rule])
            exact = None if rule == "standard" else rule
            runs.append(_run(f"F{tag}", "F", reports / f"F{tag}.json", f_args + extra, exact=exact, status=st[rule]))
            runs.append(_run(f"C{tag}", "C", reports / f"C{tag}.json", c_args + extra, exact=exact, status=st[rule]))
        cells.append({"id": f"{name}__{cid}", "block": block, "status": st["B"], "also": [], "corpus_name": name,
                      "catalogue": 200 if name in a.catalogue_200 else 40, "segmenter": segmenter,
                      "threshold": threshold, "point": point, "r": r, "selector": selector, "selector_spec": spec,
                      "top_k": top_k, "rules": list(rules), "dir": str(folder), "corpus_source": str(src),
                      "corpus": str(corpus), "runs": runs})

    def status(seg, own):
        """Per run: S1 is descriptive everywhere; the oracle, S0 and S2 are confirmatory under `truncate` (their own
        threshold, and the curve points) and the other rules at the own threshold are the ablation of the budget rule."""
        if seg in a.descriptive:
            return "descriptive"
        return {"B": "confirmatory", "truncate": "confirmatory", "standard": "ablation", "fill": "ablation"}

    def rules(own):
        return tuple(a.confirm_rules) if own else tuple(a.sweep_rules)

    def checkpoint_cells(src, block, only_own, status_of):
        for sel in a.selectors:
            cell(f"g-oracle-{_slug(sel)}", block, status_of("oracle", True), src, segmenter="oracle", threshold=None,
                 point=None, r=None, selector=sel, top_k=None, rules=rules(True))
        for seg in a.segmenters:
            for pt in _points(grid, seg):
                own = pt["label"] == "own"
                if only_own and not own:
                    continue
                for sel in a.selectors:
                    cell(f"g-{seg}-{pt['label']}-{_slug(sel)}", block, status_of(seg, own), src, segmenter=seg,
                         threshold=float(pt["threshold"]), point=pt["label"], r=pt["r"], selector=sel, top_k=None,
                         rules=rules(own))

    def merge_or_add(src, sel, seg, k):
        """A selector x top_k cell that is a cell of the grid already (same corpus, segmenter, selector, threshold, the
        default top_k and a superset of the rules) is not run twice: the earlier cell gets the label in `also`."""
        thr = None if seg == "oracle" else _own(grid, seg)
        for c in cells:
            if (c["corpus_source"] == str(src) and c["block"] == "granularity" and c["segmenter"] == seg
                    and c["selector"] == sel and c["threshold"] == thr and k == a.default_top_k
                    and set(a.topk_rules) <= set(c["rules"]) and (seg == "oracle" or c["point"] == "own")):
                if "exploratory" not in c["also"]:
                    c["also"].append("exploratory")
                return
        cell(f"s-{_slug(sel)}-{seg}-k{k:02d}", "selector", "exploratory", src, segmenter=seg, threshold=thr,
             point=None if seg == "oracle" else "own", r=None, selector=sel, top_k=k, rules=tuple(a.topk_rules))

    for src in a.corpora:
        if Path(src).name in a.catalogue_200:
            if "ablation" in a.blocks:
                checkpoint_cells(src, "ablation", True, lambda seg, own: "descriptive" if seg in a.descriptive else "ablation")
            continue
        if "granularity" in a.blocks:
            checkpoint_cells(src, "granularity", False, status)
        if "selector" in a.blocks:
            for sel in a.topk_selectors:
                for seg in a.topk_segmenters:
                    for k in a.top_ks:
                        merge_or_add(src, sel, seg, k)
    for i, c in enumerate(cells):
        c["index"] = i
    return cells


def command(run: dict) -> list[str]:
    return [sys.executable, "-m", "ai_librarian", "arm", *run["args"], "--report", run["report"]]


def manifest(a: argparse.Namespace, cells: list[dict]) -> dict:
    n_runs = sum(len(c["runs"]) for c in cells)
    by: dict = {}
    by_run: dict = {}
    for c in cells:
        d = by.setdefault(f"{c['status']}/{c['catalogue']}", {"cells": 0})
        d["cells"] += 1
        for r in c["runs"]:
            d2 = by_run.setdefault(f"{r['status']}/{c['catalogue']}", {"runs": 0})
            d2["runs"] += 1
    return {"schema": SCHEMA, "corpora": list(a.corpora), "work": str(a.work), "tie_seed": TIE_SEED,
            "threshold_grid": {"file": str(a.grid_file), "dev": a.threshold_grid.get("dev"),
                               "sha256": a.threshold_grid_sha256},
            "axes": {"segmenters": list(a.segmenters), "descriptive": list(a.descriptive),
                     "selectors": list(a.selectors), "topk_selectors": list(a.topk_selectors),
                     "topk_segmenters": list(a.topk_segmenters), "top_ks": list(a.top_ks),
                     "confirm_rules": list(a.confirm_rules), "sweep_rules": list(a.sweep_rules),
                     "topk_rules": list(a.topk_rules), "blocks": list(a.blocks), "catalogue_200": list(a.catalogue_200)},
            "providers": {"embedder": a.embedder, "reranker": a.reranker, "ce_selector": a.selector_specs["ce"]},
            "n_cells": len(cells), "n_runs": n_runs, "cells_by_status_and_catalogue": by, "runs_by_status_and_catalogue": by_run, "cells": cells}


def in_shard(cells: list[dict], shard: tuple[int, int] | None) -> list[dict]:
    if shard is None:
        return cells
    i, n = shard
    return [c for c in cells if c["index"] % n == i - 1]


def only_cells(cells: list[dict], path: Path | None) -> list[dict]:
    """Keep the cells whose id is a line of `path` (blank lines and `#` comments ignored), in the grid's order."""
    if path is None:
        return cells
    wanted = [x.strip() for x in Path(path).read_text(encoding="utf-8").splitlines()]
    wanted = {x for x in wanted if x and not x.startswith("#")}
    unknown = wanted - {c["id"] for c in cells}
    if unknown:
        print(f"warning: {len(unknown)} id(s) of {path} are not cells of this shard: {sorted(unknown)[:3]}", file=sys.stderr)
    return [c for c in cells if c["id"] in wanted]


def _log_name(a: argparse.Namespace) -> str:
    cells = getattr(a, "cells", None)
    if cells is not None:
        return f"runs.{Path(cells).stem}.jsonl"
    return "runs.jsonl" if a.shard is None else f"runs.shard{a.shard[0]}of{a.shard[1]}.jsonl"


def _code_commit() -> str | None:
    try:
        head = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True,
                              check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(ROOT), "status", "--porcelain", "--untracked-files=no"],
                               capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return head + ("+dirty" if dirty else "")


def run_env(c: dict, run: dict, a: argparse.Namespace) -> dict | None:
    """The environment of one run (decision 0019): with `--gpu-selectors`, B and F whose selector is listed inherit the
    environment (the GPU stays visible) and every other run gets an empty CUDA_VISIBLE_DEVICES. None (inherit) without it."""
    listed = tuple(getattr(a, "gpu_selectors", ()) or ())
    if not listed:
        return None
    env = dict(os.environ)
    if not (run["arm"] in ("B", "F") and c["selector"] in listed):
        env["CUDA_VISIBLE_DEVICES"] = ""
    return env


def execute(cells: list[dict], a: argparse.Namespace, runner=subprocess.run) -> int:
    """Run the cells' runs, each cell on its own copy of the corpus. Returns the number of runs that failed."""
    log_name = _log_name(a)
    work = Path(a.work).resolve()
    log = work / log_name
    log.parent.mkdir(parents=True, exist_ok=True)
    failed = 0
    for c in cells:
        # the runs execute with cwd=ROOT: every path they carry has to be absolute (--corpora and --work may be relative)
        old = c["corpus"]
        c["corpus"] = str(Path(old).resolve())
        for run in c["runs"]:
            run["args"] = [c["corpus"] if x == old else x for x in run["args"]]
            run["report"] = str(Path(run["report"]).resolve())
        c["corpus_source"] = str(Path(c["corpus_source"]).resolve())
        corpus = Path(c["corpus"])
        if not corpus.exists():
            shutil.copytree(Path(c["corpus_source"]).resolve(), corpus)             # the plan prints it as cp -R
        for run in c["runs"]:
            report = Path(run["report"])
            if report.exists() and not a.force:
                print(f"skip {c['id']}/{run['name']}: {report} exists")
                continue
            report.parent.mkdir(parents=True, exist_ok=True)
            wall = time.perf_counter()
            env = run_env(c, run, a)
            done = runner(command(run), cwd=ROOT, **({} if env is None else {"env": env}))
            wall = time.perf_counter() - wall
            row = {"cell": c["id"], "status": run["status"], "run": run["name"], "report": run["report"],
                   "exit_code": done.returncode, "wall_seconds": round(wall, 3), "argv": command(run)}
            if done.returncode == 0 and report.exists():
                rep = json.loads(report.read_text(encoding="utf-8"))
                row.update({"code_commit": rep.get("code_commit"), "cpu_seconds": rep.get("cpu_seconds"),
                            "tie_seed": rep.get("tie_seed"),
                            "device": rep.get("selector_device")})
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
        print(f"# cell {c['index']} {c['id']} [{c['status']}]")
        print(shlex.join(["cp", "-R", c["corpus_source"], c["corpus"]]))
        for run in c["runs"]:
            print(shlex.join(["python", "-m", "ai_librarian", "arm", *run["args"], "--report", run["report"]]))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpora", type=lambda t: _csv(t), default=CORPORA, help="the corpora every cell copies, by path")
    ap.add_argument("--catalogue-200", type=lambda t: _csv(t), default=CATALOGUE_200,
                    help="names (the last path part) of the corpora that are the 200-document ablation")
    ap.add_argument("--work", type=Path, required=True, help="where the cells, their reports and the manifest go")
    ap.add_argument("--checkpoints", type=Path, default=Path("runs/sat"), help="the directory holding s0, s1 and s2")
    ap.add_argument("--grid-file", type=Path, default=GRID_FILE, help="the thresholds scripts/threshold_grid.py wrote")
    ap.add_argument("--blocks", type=lambda t: _csv(t), default=BLOCKS, help=f"default {','.join(BLOCKS)}")
    ap.add_argument("--segmenters", type=lambda t: _csv(t), default=SEGMENTERS)
    ap.add_argument("--descriptive", type=lambda t: _csv(t), default=DESCRIPTIVE,
                    help="segmenters whose off-own curve points are labelled descriptive")
    ap.add_argument("--selectors", type=lambda t: _csv(t), default=SELECTORS, help="granularity and ablation selectors")
    ap.add_argument("--confirm-rules", type=lambda t: _csv(t), default=RULES,
                    help="budget rules of the confirmatory (own-threshold and oracle) cells: standard, truncate, fill")
    ap.add_argument("--sweep-rules", type=lambda t: _csv(t), default=("truncate",), help="rules of the other curve points")
    ap.add_argument("--topk-selectors", type=lambda t: _csv(t), default=TOPK_SELECTORS,
                    help="selector block: lexical, laya, ce or any --selector spec")
    ap.add_argument("--topk-segmenters", type=lambda t: _csv(t), default=TOPK_SEGMENTERS)
    ap.add_argument("--top-ks", type=lambda t: _csv(t, int), default=TOP_KS, help="selector block: B's top_k values")
    ap.add_argument("--topk-rules", type=lambda t: _csv(t), default=("truncate",))
    ap.add_argument("--ce-selector", default=CROSS_ENCODER, help="the --selector spec the alias `ce` stands for")
    ap.add_argument("--embedder", default=EMBEDDER)
    ap.add_argument("--reranker", default=CROSS_ENCODER)
    ap.add_argument("--cache", default="runs/cache/sweep_2a.sqlite3")
    ap.add_argument("--manifest", type=Path, help="where to write the grid (default <work>/grid.json)")
    ap.add_argument("--shard", type=_shard, help="i/n: this machine's cells, i from 1 to n")
    ap.add_argument("--cells", type=Path, help="file of cell ids, one per line: run only those (after --shard); the "
                    "runs are logged to runs.<file stem>.jsonl, not to the shard's log")
    ap.add_argument("--gpu-selectors", type=lambda t: _csv(t), default=(), help="selectors (laya, ...) whose B and F runs "
                    "keep the GPU visible; every other run hides it (CUDA_VISIBLE_DEVICES empty). Default none: unchanged")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--plan", action="store_true", help="print the commands and write the manifest; run nothing (default)")
    mode.add_argument("--run", action="store_true", help="execute the cells of the shard")
    ap.add_argument("--force", action="store_true", help="redo a run whose report already exists")
    a = ap.parse_args(argv)
    bad = [x for x in a.blocks if x not in BLOCKS]
    bad += [m for rules in (a.confirm_rules, a.sweep_rules, a.topk_rules) for m in rules if m not in RULES]
    bad += [s for s in (*a.segmenters, *a.descriptive) if s not in ("s0", "s1", "s2", "s3")]
    bad += [s for s in a.topk_segmenters if s not in ("oracle", "s0", "s1", "s2", "s3")]
    if bad:
        ap.error(f"unknown value(s): {bad}")
    grid_path = a.grid_file if a.grid_file.is_absolute() or a.grid_file.exists() else ROOT / a.grid_file
    if not grid_path.is_file():
        ap.error(f"{a.grid_file} not found: run scripts/threshold_grid.py first")
    a.threshold_grid = read_grid(grid_path)
    a.threshold_grid_sha256 = sha256_file(grid_path)
    a.default_top_k = DEFAULT_TOP_K
    a.selector_specs = {"lexical": "lexical", "laya": "laya", "ce": a.ce_selector}
    cells = build_grid(a)
    grid = manifest(a, cells)
    target = a.manifest or Path(a.work) / "grid.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(grid, indent=1) + "\n", encoding="utf-8")
    mine = only_cells(in_shard(cells, a.shard), a.cells)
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
