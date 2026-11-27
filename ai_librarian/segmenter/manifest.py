"""The training manifest every satellite checkpoint carries, and every arm-B report that uses one
repeats: decision 0007 makes it the record of what a number came from (checkpoint id and revision,
seed, data size, compute, calibration temperature), because only a number measured here with a
manifest enters the paper.

Standard library only; the torch side fills `compute` through `compute_info`.
"""

from __future__ import annotations

import json
import time
from dataclasses import asdict, dataclass, field
from pathlib import Path

MANIFEST_FILE = "manifest.json"


@dataclass
class TrainingManifest:
    signal: str                          # s0 | s1 | s2 | s3
    backbone: str                        # "<hub id>:<subfolder>" the weights come from
    revision: str                        # the hub revision of that checkpoint, pinned
    question: str                        # id of the boundary question (see segmenter.laya.QUESTIONS)
    window_size: int                     # sentences either side of the candidate boundary
    seed: int
    data: dict = field(default_factory=dict)           # where the labels came from and how many
    hyper: dict = field(default_factory=dict)          # optimiser, epochs, LoRA rank, ...
    compute: dict = field(default_factory=dict)        # device, wall seconds, peak memory
    threshold: float = 0.5               # p(boundary) cut-off, chosen on the development corpus
    temperature: float = 1.0             # fitted on the development corpus
    calibration: dict = field(default_factory=dict)    # ECE / NLL before and after the temperature
    trained_weights: str | None = None   # file next to the manifest with the fine-tuned parameters
    created: str = field(default_factory=lambda: time.strftime("%Y-%m-%d"))

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, indent=1)

    @classmethod
    def from_dict(cls, d: dict) -> "TrainingManifest":
        known = {f for f in cls.__dataclass_fields__}
        return cls(**{k: v for k, v in d.items() if k in known})

    def write(self, directory: Path | str) -> Path:
        out = Path(directory)
        out.mkdir(parents=True, exist_ok=True)
        path = out / MANIFEST_FILE
        path.write_text(self.to_json() + "\n", encoding="utf-8")
        return path

    @classmethod
    def read(cls, directory: Path | str) -> "TrainingManifest":
        path = Path(directory) / MANIFEST_FILE
        if not path.is_file():
            raise FileNotFoundError(f"no {MANIFEST_FILE} in {directory}: not a satellite checkpoint")
        return cls.from_dict(json.loads(path.read_text(encoding="utf-8")))
