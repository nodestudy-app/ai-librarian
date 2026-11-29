"""Item 2b.3 of the roadmap: S1 against S3 on the same model, and B against F on text with no structural markup.

    python scripts/run_2b3.py --work runs/2b3 --llm-dir runs/agy-v2-full/agy-hydrogen-codex/20260915/filter \\
        --s3-n 256 --s3-seed 20260915 --plan
    python scripts/run_2b3.py --work runs/2b3 --llm-dir ... --s3-n 256 --s3-seed 20260915 --run --shard 1/3

EXPLORATORY: nothing here is preregistered (the 2a protocol, decision 0017, covers the template corpus). The grid says so
(`status: exploratory`, `preregistered: false`) and so does every run.

The corpora are the LLM corpus of decision 0020, one per language (`<--llm-dir>/pt`, `<--llm-dir>/en`, the `filter/`
directory `scripts/llm_corpus.py` leaves), in two variants:

  llm       the corpus as written (headings, tables, lists, emphasis);
  nomarkup  the same corpus through `scripts/strip_markup.py` (`<--work>/_nomarkup/<language>`): the page titles become
            the text-less heading `## §`, which is where F finds its pages (generous to F: the oracle's page boundary
            is given, as it is in `llm`; see that script's docstring), and the markdown of the units is taken out.
  nopages   the same stripping with `--boundary none` (`<--work>/_nopages/<language>`): no page heading at all, so F
            sees one page per document, as in text with no structure. Only B and F run (B for the budget F reads; its
            units are those of `nomarkup`). F's page metrics are not defined here (every expected page is read against
            page 1): read F through the factuality of 2b.5 over its `.passages.jsonl`, and B's metrics as in `nomarkup`.

Cells, one per (selector, language, variant, segmenter), each on a copy of its corpus because `arm --arm B` rewrites
`budget_B.json` there and F and C read it:

  B   segmenter oracle (the skeleton's boundaries, a reference with no checkpoint), S0, S1 and S3 (`--segmenters`; S3 is the checkpoint `<--checkpoints>/s3_n<--s3-n>_s<--s3-seed>`, the
      layout of `scripts/curve_s3.py`) at the checkpoint's own threshold, with the selector `lexical` and `laya`;
  F   as B's selector, under `--exact-budget truncate` at the tokens B sent;
  C   fixed chunks (`--context-model section`), the same budget rule.

and, with no copy (they only read), `satellite eval` of S1 and S3 on each corpus and variant against the skeleton's
boundaries (`--save-scores`, so `satellite compare` can pair S1 and S3 by document).

Metrics. A corpus written by a model has no fact in one sentence, so `fact_mrr` and the fact sets are absent from every
row (decision 0016): read `contained_mrr` (the page the passage carries, every page it covers), `page_mrr`,
`page_hit_rate`, `mean_page_grade`, `hit_rate` and the set metrics on the multi-hop items. Each run writes its passages
to `<report stem>.passages.jsonl`, the input of the factuality judge of 2b.5, which is not run here.

Device (decision 0019): with `--gpu-selectors laya` (default) B and F whose selector is `laya` keep the GPU visible, and
so does the segmenter in that process; every other run, C and the lexical cells included, gets an empty
CUDA_VISIBLE_DEVICES. `satellite eval` follows `--eval-device` (default gpu, as the S3 curve of decision 0021: S1 and S3 are
compared on the same device). Each cell and run records its device in `grid.json`.

`--plan` (default) prints the commands and writes `<work>/grid.json`; it runs nothing. `--run` executes the cells of the
shard (`--shard i/n`, whole cells, as scripts/sweep_2a.py), skipping a report that exists (`--force` redoes it), and
appends one record per run to `<work>/runs2b3.<shard>.jsonl`. `--cells FILE` keeps the cell ids in FILE. No API is
called: the providers are the open models of the sweep.
"""

from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))

from sweep_2a import CROSS_ENCODER, EMBEDDER, _code_commit, _csv, _shard, in_shard, only_cells, run_env  # noqa: E402
import strip_markup  # noqa: E402

SCHEMA = 1
STATUS = "exploratory"
LANGUAGES = ("pt", "en")
VARIANTS = ("llm", "nomarkup", "nopages")
STRIPPED = {"nomarkup": "sentinel", "nopages": "none"}
SEGMENTERS = ("oracle", "s0", "s1", "s3")
SELECTORS = ("lexical", "laya")
EVAL_SEGMENTERS = ("s1", "s3")
RULE = "truncate"
PATH_FLAGS = ("--corpus", "--checkpoint", "--passages", "--model", "--report", "--cache")
METRICS = {
    "read": ["contained_mrr", "page_mrr", "page_hit_rate", "mean_page_grade", "hit_rate", "mrr", "set_coverage",
             "set_mrr", "mean_sent_tokens"],
    "not_valid": ["fact_mrr", "fact_set_coverage", "fact_set_mrr"],
    "why": "the corpus is written by a model: a fact is not one sentence of the page (decision 0016); the fact credit "
           "of 2b.5 is a judge's, over the `.passages.jsonl` each run writes",
    "nopages": "F's page metrics (page_*, contained_*, hit_rate, set_*) are not defined in `nopages`: F has one page per "
               "document; read F there through the 2b.5 judge over its passages",
    "eval": ["auroc", "f1", "pk_pooled", "pk", "window_diff", "ece"],
}


def checkpoint_name(seg: str, a: argparse.Namespace) -> str | None:
    if seg == "oracle":
        return None
    return f"s3_n{a.s3_n}_s{a.s3_seed}" if seg == "s3" else {"s0": a.s0_name, "s1": a.s1_name}[seg]


def _run(name: str, kind: str, report: Path, args: list[str], arm: str | None = None) -> dict:
    return {"name": name, "kind": kind, "arm": arm, "status": STATUS, "report": str(report), "args": args}


def corpus_source(a: argparse.Namespace, language: str, variant: str) -> str:
    return str(Path(a.llm_dir) / language) if variant == "llm" else str(Path(a.work) / f"_{variant}" / language)


def checkpoint_path(seg: str, a: argparse.Namespace) -> str | None:
    name = checkpoint_name(seg, a)
    return None if name is None else str(Path(a.checkpoints) / name)


def build_grid(a: argparse.Namespace) -> list[dict]:
    work = Path(a.work)
    cells: list[dict] = []
    spec_of = {"lexical": "lexical", "laya": "laya"}
    for sel in a.selectors:
        for lang in a.languages:
            for var in a.variants:
                src = corpus_source(a, lang, var)
                for seg in a.segmenters:
                    cid = f"{lang}__{var}__{seg}-{sel}"
                    folder = work / lang / var / f"{seg}-{sel}"
                    corpus, reports = folder / "corpus", folder / "reports"
                    spec = spec_of.get(sel, sel)
                    ckpt = checkpoint_path(seg, a)
                    b = ["--arm", "B", "--corpus", str(corpus), "--segmenter", seg, "--selector", spec, "--cache", a.cache,
                         *(["--checkpoint", ckpt] if ckpt else []),
                         "--passages", str(reports / "B.passages.jsonl")]
                    f = ["--arm", "F", "--corpus", str(corpus), "--selector", spec, "--cache", a.cache,
                         "--exact-budget", RULE, "--passages", str(reports / f"F_{RULE}.passages.jsonl")]
                    c = ["--arm", "C", "--corpus", str(corpus), "--context-model", "section", "--embedder", a.embedder,
                         "--reranker", a.reranker, "--cache", a.cache, "--exact-budget", RULE,
                         "--passages", str(reports / f"C_{RULE}.passages.jsonl")]
                    runs = [_run("B", "arm", reports / "B.json", b, "B"),
                            _run(f"F_{RULE}", "arm", reports / f"F_{RULE}.json", f, "F"),
                            _run(f"C_{RULE}", "arm", reports / f"C_{RULE}.json", c, "C")]
                    if var == "nopages":
                        runs = runs[:2]
                    cells.append({"id": cid, "kind": "arm", "status": STATUS, "language": lang, "variant": var,
                                  "segmenter": seg, "selector": sel, "selector_spec": spec, "rule": RULE,
                                  "checkpoint": ckpt,
                                  "device": "gpu" if sel in a.gpu_selectors else "cpu",
                                  "dir": str(folder), "corpus_source": src, "corpus": str(corpus), "runs": runs})
    for lang in a.languages if a.eval_segmenters else ():
        for var in [v for v in a.variants if v != "nopages"]:
            src = corpus_source(a, lang, var)
            for seg in a.eval_segmenters:
                cid = f"{lang}__{var}__eval-{seg}"
                folder = work / lang / var / f"eval-{seg}"
                report = folder / "reports" / "eval.json"
                args = ["--model", str(Path(a.checkpoints) / checkpoint_name(seg, a)), "--corpus", src,
                        "--report", str(report), "--save-scores"]
                cells.append({"id": cid, "kind": "eval", "status": STATUS, "language": lang, "variant": var,
                              "segmenter": seg, "selector": None, "rule": None,
                              "checkpoint": str(Path(a.checkpoints) / checkpoint_name(seg, a)),
                              "device": a.eval_device, "dir": str(folder), "corpus_source": src, "corpus": src,
                              "runs": [_run("eval", "eval", report, args)]})
    for i, c in enumerate(cells):
        c["index"] = i
    return cells


def command(run: dict) -> list[str]:
    if run["kind"] == "eval":
        return [sys.executable, "-m", "ai_librarian", "satellite", "eval", *run["args"]]
    return [sys.executable, "-m", "ai_librarian", "arm", *run["args"], "--report", run["report"]]


def strip_command(a: argparse.Namespace, language: str, variant: str = "nomarkup") -> list[str]:
    return ["python", "scripts/strip_markup.py", corpus_source(a, language, "llm"), corpus_source(a, language, variant),
            "--boundary", STRIPPED[variant]]


def manifest(a: argparse.Namespace, cells: list[dict]) -> dict:
    arm_runs = sum(len(c["runs"]) for c in cells if c["kind"] == "arm")
    eval_runs = sum(len(c["runs"]) for c in cells if c["kind"] == "eval")
    return {"schema": SCHEMA, "item": "2b.3", "status": STATUS, "preregistered": False,
            "question": "S1 against S3 on the same model, and B against F on text with no structural markup",
            "corpus": {"dir": str(a.llm_dir), "languages": list(a.languages),
                       "variants": {"llm": "as written", "nomarkup": "scripts/strip_markup.py, boundary=sentinel",
                                    "nopages": "scripts/strip_markup.py, boundary=none; B and F only"},
                       "nomarkup_dir": str(Path(a.work) / "_nomarkup"), "nopages_dir": str(Path(a.work) / "_nopages"),
                       "strip": {"boundary": "sentinel", "sentinel": strip_markup.SENTINEL},
                       "n_docs_per_language": {lang: _count_docs(Path(corpus_source(a, lang, "llm"))) for lang in a.languages}},
            "segmenters": {s: checkpoint_path(s, a) or "the skeleton's boundaries" for s in sorted({*a.segmenters, *a.eval_segmenters})},
            "s3": {"n": a.s3_n, "seed": a.s3_seed, "curve": "decision 0021"},
            "selectors": list(a.selectors), "budget_rule": RULE, "threshold": "the checkpoint's own",
            "device": {"policy": "decision 0019", "gpu_selectors": list(a.gpu_selectors), "eval_device": a.eval_device,
                       "rest": "cpu (CUDA_VISIBLE_DEVICES empty)"},
            "metrics": METRICS, "factuality": "2b.5: every run writes <report stem>.passages.jsonl; no judge here",
            "providers": {"embedder": a.embedder, "reranker": a.reranker, "context_model": "section"},
            "work": str(a.work), "n_cells": len(cells), "n_arm_runs": arm_runs, "n_eval_runs": eval_runs,
            "n_runs": arm_runs + eval_runs, "cells": cells}


def _count_docs(corpus: Path) -> int | None:
    docs = corpus / "docs"
    return len(list(docs.glob("*.md"))) if docs.is_dir() else None


def run_env_2b3(c: dict, run: dict, a: argparse.Namespace) -> dict | None:
    """The sweep's environment rule for B and F; `satellite eval` keeps the GPU only with `--eval-device gpu`."""
    if run["kind"] == "eval":
        return None if a.eval_device == "gpu" else {**os.environ, "CUDA_VISIBLE_DEVICES": ""}
    return run_env(c, run, a)


def _absolute(args: list[str]) -> list[str]:
    """The runs execute with cwd=ROOT: every path they carry (relative to where this script was called) is made absolute."""
    out, prev = [], None
    for x in args:
        out.append(str(Path(x).resolve()) if prev in PATH_FLAGS and not x.startswith("openai:") else x)
        prev = x
    return out


def ensure_nomarkup(a: argparse.Namespace, languages, variant: str = "nomarkup") -> None:
    """The stripped corpora the shard needs, made from the source, and checked against it when they exist."""
    for lang in languages:
        src, dst = Path(corpus_source(a, lang, "llm")).resolve(), Path(corpus_source(a, lang, variant)).resolve()
        if not (src / "docs").is_dir():
            raise SystemExit(f"{src} is not a corpus: run the LLM corpus first (scripts/llm_corpus.py)")
        if dst.is_dir() and (dst / "manifest.json").exists():
            rec = json.loads((dst / "manifest.json").read_text(encoding="utf-8")).get("markup_stripped") or {}
            if (rec.get("source_sha256") != strip_markup.source_sha256(src)
                    or rec.get("boundary", STRIPPED[variant]) != STRIPPED[variant]):
                raise SystemExit(f"{dst} was stripped from another version of {src}: remove it and run again")
            continue
        strip_markup.strip_corpus(src, dst, boundary=STRIPPED[variant])


def preflight(cells: list[dict]) -> None:
    missing = sorted({c["checkpoint"] for c in cells if c["checkpoint"] and not (ROOT / c["checkpoint"]).exists()
                      and not Path(c["checkpoint"]).exists()})
    if missing:
        raise SystemExit("checkpoint(s) not found: " + ", ".join(missing))


def execute(cells: list[dict], a: argparse.Namespace, runner=subprocess.run) -> int:
    """Run the runs of each cell, the arm cells on their own copy of the corpus. Returns the number of runs that failed."""
    work = Path(a.work).resolve()
    cells_file = getattr(a, "cells", None)
    log_name = (f"runs2b3.{Path(cells_file).stem}.jsonl" if cells_file is not None
                else "runs2b3.jsonl" if a.shard is None else f"runs2b3.shard{a.shard[0]}of{a.shard[1]}.jsonl")
    log = work / log_name
    log.parent.mkdir(parents=True, exist_ok=True)
    for var in STRIPPED:
        if any(c["variant"] == var for c in cells):
            ensure_nomarkup(a, sorted({c["language"] for c in cells if c["variant"] == var}), var)
    failed = 0
    for c in cells:
        old, old_src = c["corpus"], c["corpus_source"]
        c["corpus_source"] = str(Path(old_src).resolve())
        c["corpus"] = str(Path(old).resolve()) if c["kind"] == "arm" else c["corpus_source"]
        for run in c["runs"]:
            run["args"] = _absolute([c["corpus"] if x == old else x for x in run["args"]])
            run["report"] = str(Path(run["report"]).resolve())
        if c["kind"] == "arm" and not Path(c["corpus"]).exists():
            shutil.copytree(c["corpus_source"], c["corpus"])
        for run in c["runs"]:
            report = Path(run["report"])
            if report.exists() and not a.force:
                print(f"skip {c['id']}/{run['name']}: {report} exists")
                continue
            report.parent.mkdir(parents=True, exist_ok=True)
            env = run_env_2b3(c, run, a)
            wall = time.perf_counter()
            done = runner(command(run), cwd=ROOT, **({} if env is None else {"env": env}))
            wall = time.perf_counter() - wall
            row = {"cell": c["id"], "kind": run["kind"], "status": run["status"], "run": run["name"],
                   "language": c["language"], "variant": c["variant"], "segmenter": c["segmenter"],
                   "selector": c["selector"], "device_policy": c["device"], "report": run["report"],
                   "exit_code": done.returncode, "wall_seconds": round(wall, 3), "argv": command(run)}
            if done.returncode == 0 and report.exists():
                rep = json.loads(report.read_text(encoding="utf-8"))
                row.update({"code_commit": rep.get("code_commit"), "cpu_seconds": rep.get("cpu_seconds"),
                            "tie_seed": rep.get("tie_seed"), "device": rep.get("selector_device")})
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
    for var in STRIPPED:
        for lang in sorted({c["language"] for c in cells if c["variant"] == var}):
            print(shlex.join(strip_command(a, lang, var)))
    for c in cells:
        print(f"# cell {c['index']} {c['id']} [{c['status']}, {c['device']}]")
        if c["kind"] == "arm":
            print(shlex.join(["cp", "-R", c["corpus_source"], c["corpus"]]))
        for run in c["runs"]:
            print(shlex.join(["python", *command(run)[1:]]))


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", type=Path, required=True, help="where the cells, the stripped corpora, reports and grid.json go")
    ap.add_argument("--llm-dir", type=Path, default=Path("runs/agy-v2-full/agy-hydrogen-codex/20260915/filter"),
                    help="the filter/ directory of the LLM corpus run, holding one corpus directory per language")
    ap.add_argument("--languages", type=lambda t: _csv(t), default=LANGUAGES)
    ap.add_argument("--variants", type=lambda t: _csv(t), default=VARIANTS, help="llm, nomarkup, nopages")
    ap.add_argument("--checkpoints", type=Path, default=Path("runs/sat"), help="the directory holding s0, s1 and the S3 curve")
    ap.add_argument("--s3-n", type=int, required=True, help="S3's training size: the checkpoint is s3_n<N>_s<SEED>")
    ap.add_argument("--s3-seed", type=int, required=True, help="S3's seed (decision 0021: 20260915, 20261211..14)")
    ap.add_argument("--s0-name", default="s0")
    ap.add_argument("--s1-name", default="s1")
    ap.add_argument("--segmenters", type=lambda t: _csv(t), default=SEGMENTERS)
    ap.add_argument("--selectors", type=lambda t: _csv(t), default=SELECTORS)
    ap.add_argument("--eval-segmenters", type=lambda t: _csv(t), default=EVAL_SEGMENTERS,
                    help="`satellite eval` on the LLM corpus; empty for none")
    ap.add_argument("--embedder", default=EMBEDDER)
    ap.add_argument("--reranker", default=CROSS_ENCODER)
    ap.add_argument("--cache", default="runs/cache/run_2b3.sqlite3")
    ap.add_argument("--gpu-selectors", type=lambda t: _csv(t), default=("laya",),
                    help="selectors whose B and F runs keep the GPU visible, every other run hiding it (decision 0019); "
                    "empty: the environment is left alone. Default laya")
    ap.add_argument("--eval-device", choices=("cpu", "gpu"), default="gpu", help="where `satellite eval` runs (default gpu)")
    ap.add_argument("--manifest", type=Path, help="where to write the grid (default <work>/grid.json)")
    ap.add_argument("--shard", type=_shard, help="i/n: this machine's cells, i from 1 to n")
    ap.add_argument("--cells", type=Path, help="file of cell ids, one per line: run only those (after --shard)")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--plan", action="store_true", help="print the commands and write grid.json; run nothing (default)")
    mode.add_argument("--run", action="store_true", help="execute the cells of the shard")
    ap.add_argument("--force", action="store_true", help="redo a run whose report already exists")
    a = ap.parse_args(argv)
    bad = [v for v in a.variants if v not in VARIANTS] + [s for s in (*a.segmenters, *a.eval_segmenters) if s not in ("oracle", "s0", "s1", "s2", "s3")]
    bad += [s for s in a.selectors if s not in ("lexical", "laya")]
    if bad:
        ap.error(f"unknown value(s): {bad}")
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
    preflight(mine)
    failed = execute(mine, a)
    print(f"{len(mine)} cells, {failed} failed run(s)")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
