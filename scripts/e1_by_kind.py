"""Split the phase-2 E1 differences (B - C, B - F) by question type.

The E1 reports pool factual and multi-hop questions. The two types move in
opposite directions, so the final report gives them apart. Each interval is a
paired bootstrap that resamples documents (decision 0016).

    python scripts/e1_by_kind.py experiment/results/2026-11-27-fase-2 \
        --out experiment/results/2026-11-27-fase-2/e1_por_tipo.json
"""

from __future__ import annotations

import argparse
import json
import random
from pathlib import Path

SELECTORS = {"e1": "lexical", "e1_laya": "satellite"}
CORPORA = ("tplv2_L1", "tplv2_L2", "llm_L1", "llm_L2")


def metric_for(corpus: str, kind: str) -> str:
    template = corpus.startswith("tpl")
    if kind == "factual":
        return "fact_rr" if template else "contained_rr"
    return "fact_set_rr" if template else "set_rr"


def load_rows(path: Path) -> dict[str, dict]:
    return {row["item_id"]: row for row in json.loads(path.read_text())["rows"]}


def paired_by_document(b: dict, x: dict, kind: str, metric: str, *, n_boot: int, seed: int) -> dict:
    by_doc: dict[str, list[float]] = {}
    for item_id, row in b.items():
        other = x.get(item_id)
        if row["kind"] != kind or other is None:
            continue
        if row.get(metric) is None or other.get(metric) is None:
            continue
        by_doc.setdefault(item_id.split(":")[0], []).append(row[metric] - other[metric])
    docs = list(by_doc)
    n_items = sum(len(v) for v in by_doc.values())
    point = sum(sum(v) for v in by_doc.values()) / n_items
    rng = random.Random(seed)
    draws = []
    for _ in range(n_boot):
        total = count = 0
        for _ in docs:
            diffs = by_doc[rng.choice(docs)]
            total += sum(diffs)
            count += len(diffs)
        draws.append(total / count)
    draws.sort()
    return {
        "delta": round(point, 4),
        "ci95": [round(draws[int(0.025 * n_boot)], 4), round(draws[int(0.975 * n_boot) - 1], 4)],
        "n_items": n_items,
        "n_documents": len(docs),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("results", type=Path)
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--n-boot", type=int, default=10000)
    parser.add_argument("--seed", type=int, default=20260915)
    args = parser.parse_args()

    out = []
    for folder, selector in SELECTORS.items():
        for corpus in CORPORA:
            arms = {arm: load_rows(args.results / folder / corpus / f"{arm}.json") for arm in "BCF"}
            for kind in ("factual", "multi_hop"):
                metric = metric_for(corpus, kind)
                for other in "CF":
                    cell = paired_by_document(
                        arms["B"], arms[other], kind, metric, n_boot=args.n_boot, seed=args.seed
                    )
                    out.append({"selector": selector, "corpus": corpus, "kind": kind, "metric": metric,
                                "comparison": f"B-{other}", **cell})
                    print(f"{selector:9} {corpus:8} {kind:9} {metric:12} B-{other} "
                          f"{cell['delta']:+.3f} [{cell['ci95'][0]:+.3f}; {cell['ci95'][1]:+.3f}] n={cell['n_items']}")
    args.out.write_text(json.dumps({"seed": args.seed, "n_boot": args.n_boot, "cells": out}, indent=1) + "\n")


if __name__ == "__main__":
    main()
