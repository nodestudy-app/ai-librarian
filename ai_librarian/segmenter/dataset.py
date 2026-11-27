"""Dataset utilities for satellite topic segmentation: sentence windows and boundary labels.

Extracts boundary classification samples from synthetic corpora (the S1 signal, read off the
skeleton) or from the public anchors' `SegmentedDocument`s (the S3 signal and the test sets),
without requiring any deep learning framework (standard library only). Both sources end in the
same `BoundarySample`, so a trainer never asks where a window came from.
"""

from __future__ import annotations

import json
import random
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Sequence

from ..eval.anchors import SegmentedDocument
from ..experiment.corpus import load_corpus_documents  # noqa: F401  (re-exported: the one reader)
from ..experiment.oracle import boundary_labels
from ..experiment.synthetic import Document


@dataclass(frozen=True)
class BoundarySample:
    """A candidate sentence boundary with context window and ground-truth topic transition label."""

    doc_id: str
    boundary_index: int
    left_sentences: tuple[str, ...]
    right_sentences: tuple[str, ...]
    label: int
    #: 1-based pages either side of the boundary; 0 when the source has no pages (the anchors).
    page: int = 0
    next_page: int = 0
    language: str = "pt"

    @property
    def left_text(self) -> str:
        return " ".join(self.left_sentences)

    @property
    def right_text(self) -> str:
        return " ".join(self.right_sentences)

    def to_dict(self) -> dict:
        d = asdict(self)
        d["left_sentences"] = list(self.left_sentences)
        d["right_sentences"] = list(self.right_sentences)
        return d

    @classmethod
    def from_dict(cls, d: dict) -> BoundarySample:
        return cls(
            doc_id=d["doc_id"],
            boundary_index=int(d["boundary_index"]),
            left_sentences=tuple(d["left_sentences"]),
            right_sentences=tuple(d["right_sentences"]),
            label=int(d["label"]),
            page=int(d.get("page", 0)),
            next_page=int(d.get("next_page", 0)),
            language=str(d.get("language", "pt")),
        )


def _sentence_page_numbers(doc: Document) -> list[int]:
    """Map each sentence in doc.sentences to its 1-based page number."""
    pages = []
    for p in doc.pages:
        for _ in p.sentences:
            pages.append(p.number)
    return pages


def extract_boundary_samples(doc: Document, window_size: int = 1) -> list[BoundarySample]:
    """Extract all boundary samples from a document with the given sentence window size.

    For N sentences, produces N - 1 samples.
    window_size controls how many sentences before and after the candidate boundary are captured.
    """
    if window_size < 1:
        raise ValueError(f"window_size must be >= 1, got {window_size}")

    sentences = doc.sentences
    n_sentences = len(sentences)
    if n_sentences < 2:
        return []

    labels = boundary_labels(doc)
    page_numbers = _sentence_page_numbers(doc)
    doc_id = doc.skeleton.doc_id
    language = doc.skeleton.language

    return [
        BoundarySample(doc_id=doc_id, boundary_index=i, left_sentences=left, right_sentences=right,
                       label=labels[i], page=page_numbers[i], next_page=page_numbers[i + 1],
                       language=language)
        for i, (left, right) in enumerate(sentence_windows(sentences, window_size))
    ]


def extract_segmented_samples(doc: SegmentedDocument, window_size: int = 1,
                              language: str = "en") -> list[BoundarySample]:
    """The same windows over an anchor document (Wiki-727K, WIKI-50, Choi, QASPER): `units` are
    the sentences and `labels` are the boundaries, already one per adjacent pair."""
    if window_size < 1:
        raise ValueError(f"window_size must be >= 1, got {window_size}")
    return [
        BoundarySample(doc_id=doc.doc_id, boundary_index=i, left_sentences=left,
                       right_sentences=right, label=doc.labels[i], language=language)
        for i, (left, right) in enumerate(sentence_windows(doc.units, window_size))
    ]


def sentence_windows(sentences: Sequence[str], window_size: int):
    """(left, right) sentence windows around each of the N - 1 candidate boundaries."""
    n = len(sentences)
    for i in range(n - 1):
        yield (tuple(sentences[max(0, i + 1 - window_size): i + 1]),
               tuple(sentences[i + 1: min(n, i + 1 + window_size)]))


def load_corpus_samples(corpus_dir: Path | str, window_size: int = 1) -> list[BoundarySample]:
    """Load all boundary samples from a generated corpus directory."""
    samples: list[BoundarySample] = []
    for doc in load_corpus_documents(corpus_dir):
        samples.extend(extract_boundary_samples(doc, window_size=window_size))
    return samples


def split_samples(
    samples: Sequence[BoundarySample],
    train_ratio: float = 0.8,
    seed: int = 42,
) -> tuple[list[BoundarySample], list[BoundarySample]]:
    """Partition boundary samples into train and validation sets at the document level.

    Grouping by doc_id prevents sentence leakage between training and evaluation partitions.
    """
    if not 0.0 < train_ratio < 1.0:
        raise ValueError(f"train_ratio must be between 0.0 and 1.0, got {train_ratio}")

    doc_ids = sorted({s.doc_id for s in samples})
    rng = random.Random(seed)
    rng.shuffle(doc_ids)

    n_train = max(1, round(len(doc_ids) * train_ratio))
    train_docs = set(doc_ids[:n_train])

    train_samples = [s for s in samples if s.doc_id in train_docs]
    val_samples = [s for s in samples if s.doc_id not in train_docs]
    return train_samples, val_samples


def save_samples_jsonl(samples: Sequence[BoundarySample], path: Path | str) -> None:
    """Save boundary samples to a JSON Lines file."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps(s.to_dict(), ensure_ascii=False) for s in samples]
    p.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")


def load_samples_jsonl(path: Path | str) -> list[BoundarySample]:
    """Load boundary samples from a JSON Lines file."""
    p = Path(path)
    samples = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if line.strip():
            samples.append(BoundarySample.from_dict(json.loads(line)))
    return samples
