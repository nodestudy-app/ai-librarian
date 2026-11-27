"""The satellite's side of arm B: the `Segmenter` protocol every training signal implements, the
window dataset it trains on, and the oracle ceiling.

Decision 0007 makes the satellite one model (`laya-multilingual`) under all four signals, so S0 to
S3 differ in the weights they load, not in this interface: each answers "does a new topic start
between sentence i and i + 1?" (`predict_boundaries`) and inherits `segment` from
`BoundarySegmenter`, which slices the document into the `MicroDocument`s the catalogue takes.
"""

from __future__ import annotations

from typing import Callable, Protocol, Sequence

from ..experiment.oracle import MicroDocument, oracle_micro_documents
from ..experiment.synthetic import Document
from .questions import QUESTIONS, Question
from .dataset import (
    BoundarySample,
    extract_boundary_samples,
    extract_segmented_samples,
    load_corpus_documents,
    load_corpus_samples,
    load_samples_jsonl,
    save_samples_jsonl,
    sentence_windows,
    split_samples,
)

__all__ = [
    "QUESTIONS",
    "Question",
    "sentence_windows",
    "Segmenter",
    "OracleSegmenter",
    "BoundarySegmenter",
    "BoundarySample",
    "boundaries_to_micro_documents",
    "extract_boundary_samples",
    "extract_segmented_samples",
    "load_corpus_documents",
    "load_corpus_samples",
    "load_samples_jsonl",
    "load_segmenter",
    "save_samples_jsonl",
    "split_samples",
]


class Segmenter(Protocol):
    """Common protocol for topic segmenters."""

    name: str

    def predict_boundaries(self, sentences: Sequence[str]) -> list[int]:
        """Return binary labels (0 or 1) for candidate boundaries between adjacent sentences.

        Given N sentences, returns N - 1 labels. A label of 1 denotes a topic boundary
        immediately following the corresponding sentence.
        """
        ...

    def segment(self, doc: Document) -> list[MicroDocument]:
        """Partition a full Document into coherent MicroDocument units."""
        ...


def boundaries_to_micro_documents(
    doc: Document,
    boundaries: Sequence[int],
    title_fn: Callable[[Sequence[str]], str] | None = None,
) -> list[MicroDocument]:
    """Slice a Document into MicroDocuments given sentence boundary decisions.

    The boundaries are the segmenter's; the TITLE of each unit is not: unless `title_fn` writes one, it is the
    heading of the skeleton section the unit's first sentence belongs to, which is the heading printed in the
    document and what the fixed-chunk arms read as `chunk.section`. A satellite that wrote its own titles would
    change what the lexical floor sees, so a result under these titles says what the boundaries buy and not
    what a generated summary would."""
    sentences = doc.sentences
    if len(boundaries) != max(0, len(sentences) - 1):
        raise ValueError(
            f"expected {len(sentences) - 1} boundary labels for {len(sentences)} sentences, "
            f"got {len(boundaries)}"
        )
    if not sentences:
        return []

    # Map each sentence index to its (page_number, section)
    sentence_meta: list[tuple[int, str, tuple[str, ...]]] = []
    for page, section in zip(doc.pages, doc.skeleton.sections, strict=True):      # a mismatch is a corrupt document
        for _ in page.sentences:
            sentence_meta.append((page.number, section.title, tuple(f.id for f in section.facts)))

    # Break sentences into contiguous segments
    segments_sent: list[list[str]] = [[sentences[0]]]
    segments_meta: list[list[tuple[int, str, tuple[str, ...]]]] = [[sentence_meta[0]]]

    for i, b in enumerate(boundaries):
        if b:
            segments_sent.append([])
            segments_meta.append([])
        segments_sent[-1].append(sentences[i + 1])
        segments_meta[-1].append(sentence_meta[i + 1])

    doc_id = doc.skeleton.doc_id
    out: list[MicroDocument] = []
    for k, (seg_sents, seg_meta) in enumerate(zip(segments_sent, segments_meta)):
        seg_id = f"{doc_id}:seg{k:02d}"
        text = " ".join(seg_sents)
        pages = tuple(sorted({m[0] for m in seg_meta}))
        facts = tuple(sorted({fid for m in seg_meta for fid in m[2]}))
        primary_title = seg_meta[0][1]

        title = title_fn(seg_sents) if title_fn else primary_title
        out.append(
            MicroDocument(
                id=seg_id,
                topic=f"topic_{k}",
                title=title,
                text=text,
                fact_ids=facts,
                pages=pages,
            )
        )
    return out


class BoundarySegmenter:
    """Base for the learned segmenters: a subclass supplies `predict_boundaries` and the slicing is
    shared, so S0 to S3 cannot differ in how a boundary decision becomes a micro-document."""

    name = "boundary"

    def predict_boundaries(self, sentences: Sequence[str]) -> list[int]:
        raise NotImplementedError

    def segment(self, doc: Document) -> list[MicroDocument]:
        return boundaries_to_micro_documents(doc, self.predict_boundaries(doc.sentences))


class OracleSegmenter:
    """The oracle segmenter: ground-truth segmentation read directly from document skeleton."""

    name = "oracle"

    def predict_boundaries(self, sentences: Sequence[str]) -> list[int]:
        raise NotImplementedError("Oracle requires a Document structure; use segment(doc)")

    def segment(self, doc: Document) -> list[MicroDocument]:
        return oracle_micro_documents(doc)


SATELLITE_SIGNALS = ("s0", "s1", "s2", "s3")


def load_segmenter(name: str, checkpoint: str | None = None) -> Segmenter:
    """Factory: `oracle` needs nothing; `s0` to `s3` load the satellite directory that
    `python -m ai_librarian satellite fit --signal <name>` wrote, whose manifest must say the same
    signal, so a report cannot name S1 and run S0's weights."""
    norm = name.strip().lower()
    if norm == "oracle":
        return OracleSegmenter()
    if norm in SATELLITE_SIGNALS:
        if not checkpoint:
            raise ValueError(f"segmenter {norm} needs a trained satellite: pass --checkpoint <dir> "
                             f"(python -m ai_librarian satellite fit --signal {norm} ...)")
        from .satellite import load_satellite

        satellite = load_satellite(checkpoint)
        if satellite.manifest.signal != norm:
            raise ValueError(f"{checkpoint} holds a {satellite.manifest.signal} satellite, not {norm}")
        return satellite
    raise ValueError(f"unknown segmenter {name}; expected 'oracle' or one of {SATELLITE_SIGNALS}")
