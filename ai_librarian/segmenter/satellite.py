"""The satellite as a `Segmenter`: any scorer of sentence-boundary windows, a temperature and a
threshold, wrapped so it slices a document into micro-documents like the oracle does.

Torch-free by design. The scorer is anything with `margins(windows)` returning one number per
window, positive when a new topic starts there; `segmenter.laya.LayaBoundaryModel` is the real one
(decision 0007: the same `laya-multilingual` under S0 to S3), a fake in a test is another. Because
the segmenter only sees a scorer, S0, S1, S2 and S3 differ in the weights the scorer loaded and in
nothing this class does.
"""

from __future__ import annotations

from pathlib import Path
from typing import Protocol, Sequence

from ..eval.calibration import probabilities
from . import BoundarySegmenter
from .dataset import sentence_windows
from .manifest import TrainingManifest

Window = tuple[tuple[str, ...], tuple[str, ...]]


class BoundaryScorer(Protocol):
    def margins(self, windows: Sequence[Window]) -> list[float]:
        """One logit margin per (left sentences, right sentences) window, positive = boundary."""
        ...


class SatelliteSegmenter(BoundarySegmenter):
    def __init__(self, scorer: BoundaryScorer, manifest: TrainingManifest, name: str | None = None):
        self.scorer = scorer
        self.manifest = manifest
        self.name = name or manifest.signal

    def margins(self, sentences: Sequence[str]) -> list[float]:
        windows = list(sentence_windows(sentences, self.manifest.window_size))
        return self.scorer.margins(windows) if windows else []

    def boundary_probabilities(self, sentences: Sequence[str]) -> list[float]:
        """Calibrated p(boundary) per candidate boundary: the margin over the fitted temperature."""
        return probabilities(self.margins(sentences), self.manifest.temperature)

    def predict_boundaries(self, sentences: Sequence[str]) -> list[int]:
        return [1 if p >= self.manifest.threshold else 0 for p in self.boundary_probabilities(sentences)]


def load_satellite(directory: Path | str) -> SatelliteSegmenter:
    """Rebuild a trained (or untuned S0) satellite from the directory `satellite fit` wrote."""
    manifest = TrainingManifest.read(directory)
    from .jev import JevBoundaryModel, is_jev

    if is_jev(manifest):                                   # an API scorer: no torch, and a cache answers it offline
        return SatelliteSegmenter(JevBoundaryModel.load(manifest), manifest, name="jev")      # its manifest says s0, the signal it stands beside
    from .laya import EmbeddingBoundaryModel, LayaBoundaryModel        # torch is only needed from here on
    from .questions import EMBEDDING_QUESTION

    if manifest.question == EMBEDDING_QUESTION:
        return SatelliteSegmenter(EmbeddingBoundaryModel.load(manifest), manifest)
    return SatelliteSegmenter(LayaBoundaryModel.load(directory, manifest), manifest)
