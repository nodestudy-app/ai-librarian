"""Arms as configuration, not as code. Each TOML under experiment/arms/ is one arm: `path` says which
code runs it ("pipeline", the retrieval pipeline of `pipeline.py`; "librarian", arm B's catalogue;
"fixed_unit", arm F's chunks under B's first stage and selector), and the `[retrieval]` table of a
pipeline or fixed-unit arm sets fields of `RetrievalConfig` over the deployed
system's defaults (decision 0009). The providers (embedder, reranker, context model) are chosen when
the arm runs and recorded in its report: A+ with one cross-encoder and A+ with another are two
results, and the report is what tells them apart.
"""

from __future__ import annotations

import tomllib
from dataclasses import dataclass, fields
from pathlib import Path

from .config import RetrievalConfig, product_env

ARMS_DIR = Path(__file__).resolve().parents[2] / "experiment" / "arms"
PATHS = ("pipeline", "librarian", "fixed_unit")
_FIELDS = {f.name for f in fields(RetrievalConfig)}


@dataclass(frozen=True)
class Arm:
    id: str
    name: str
    description: str
    path: str                               # "pipeline" | "librarian"
    config: RetrievalConfig | None = None   # pipeline arms only
    top_k: int | None = None                # None = matched to another arm's budget at run time (arm C)
    budget_from: str | None = None          # the arm whose sent tokens set this arm's k
    segmenter: str | None = None            # arm B: oracle | s0 | s1 | s2 | s3

    def to_env(self) -> dict[str, str]:
        """The reference system's flags that make its path behave as this arm, recorded in the report."""
        if self.config is None:
            raise ValueError(f"arm {self.id} is not a pipeline arm")
        return product_env(self.config)


def load_arm(path: Path | str) -> Arm:
    with open(path, "rb") as f:
        d = tomllib.load(f)
    if d["path"] not in PATHS:
        raise ValueError(f"{path}: path must be one of {PATHS}, got {d['path']!r}")
    config = None
    if d["path"] in ("pipeline", "fixed_unit"):
        table = d.get("retrieval", {})
        unknown = set(table) - _FIELDS
        if unknown:
            raise ValueError(f"{path}: unknown retrieval fields {sorted(unknown)}")
        config = RetrievalConfig(**table)
    return Arm(id=d["id"], name=d["name"], description=d.get("description", "").strip(), path=d["path"],
               config=config, top_k=d.get("top_k"), budget_from=d.get("budget_from"), segmenter=d.get("segmenter"))


def load_arms(directory: Path | str = ARMS_DIR) -> dict[str, Arm]:
    arms = {}
    for p in sorted(Path(directory).glob("*.toml")):
        arm = load_arm(p)
        if arm.id in arms:
            raise ValueError(f"duplicate arm id {arm.id} in {p}")
        arms[arm.id] = arm
    return arms
