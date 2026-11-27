"""The second stage of arms B and F: the lexical floor brings candidates, a `Selector` orders them.

Decision 0007 asks for one selector under both arms, because B against F has to differ only in the unit of
retrieval. So the same object and the same first stage run on micro-documents (B) and on fixed chunks (F), and
the report says which selector ran.

The floor keeps its job. A `choice` over the whole catalogue degrades above 20 options, by the vendor's own
report, so the satellite is asked one yes/no per candidate and never picks from a menu.
"""

from __future__ import annotations

from typing import Protocol, Sequence

from ..retrieval.chunking import chunk_document, read_markdown
from ..retrieval.config import RetrievalConfig
from .catalogue import Catalogue, CatalogueEntry, select

#: How many candidates the floor hands the selector. Fixed for both arms; a change is a change of instrument.
CANDIDATE_K = 20


class Selector(Protocol):
    name: str

    def describe(self) -> dict:
        """What a report records about this selector: at least its name, and for a model its id and revision."""
        ...

    def scores(self, question: str, passages: Sequence[dict]) -> list[float]:
        """One score per passage, higher first. Equal scores keep the floor's order."""
        ...


class LexicalSelector:
    """The no-model floor: the first stage's own order, so B with it is B as it always was."""

    name = "lexical"

    def describe(self) -> dict:
        return {"name": self.name}

    def scores(self, question: str, passages: Sequence[dict]) -> list[float]:
        return [float(p["score"]) for p in passages]


class LayaSelector:
    """The untuned `laya-multilingual` asked, per candidate, whether the passage answers the question."""

    name = "laya"

    def __init__(self, question_id: str = "noul_answers_en", *, model=None, device: str | None = None):
        from ..segmenter.laya import LayaBoundaryModel
        from ..segmenter.questions import SELECTION_QUESTIONS

        self.question = SELECTION_QUESTIONS[question_id]
        self.model = model or LayaBoundaryModel.base(self.question, device=device)

    def describe(self) -> dict:
        return {"name": self.name, "question": self.question.id, "backbone": self.model.backbone,
                "revision": self.model.revision}

    def scores(self, question: str, passages: Sequence[dict]) -> list[float]:
        states = [f"Question: {question}\nPassage: {' '.join((p.get('text') or '').split())}" for p in passages]
        return self.model.margins_of_states(states)


class RerankerSelector:
    """A reranker over the floor's candidates: what decision 0007 compares the satellite against, on equal
    candidates, and what replaces it in both arms if it loses."""

    def __init__(self, reranker):
        self.reranker = reranker
        self.name = reranker.name

    def describe(self) -> dict:
        return {"name": self.name}

    def scores(self, question: str, passages: Sequence[dict]) -> list[float]:
        by_index = self.reranker.scores(question, [" ".join((p.get("text") or "").split()) for p in passages])
        return [float(by_index.get(i, float("-inf"))) for i in range(len(passages))]


def make_selector(spec: str, *, device: str | None = None) -> Selector:
    """`lexical` | `laya` | `laya:<question id>` | `ce:<hub id>[@revision]` | `overlap`"""
    kind, _, rest = spec.partition(":")
    if spec == "lexical":
        return LexicalSelector()
    if kind == "laya":
        return LayaSelector(rest or "noul_answers_en", device=device)
    if kind == "ce" or spec == "overlap":
        from ..retrieval.providers import make_reranker

        return RerankerSelector(make_reranker(spec))
    raise ValueError(f"unknown selector {spec!r}; have lexical, laya, laya:<question id>, ce:<hub id>[@rev], overlap")


def select_with(selector: Selector, question: str, catalogue: Catalogue, *,
                candidate_k: int = CANDIDATE_K) -> list[dict]:
    """The floor's candidates in the selector's order. Sorting is stable, so a tie keeps the floor's order."""
    candidates = select(question, catalogue, top_k=candidate_k)
    if not candidates:
        return []
    scores = selector.scores(question, candidates)
    order = sorted(range(len(candidates)), key=lambda i: -scores[i])
    return [{**candidates[i], "score": float(scores[i])} for i in order]


def chunk_catalogue(docs: dict[str, str], cfg: RetrievalConfig, language: str = "pt") -> Catalogue:
    """Fixed chunks as catalogue entries, with the line B's entries have (title and first sentence), so the same
    floor reads both arms. Chunking is the deployed system's (decision 0009), with the arm's size and overlap."""
    from ..experiment.budget import approx_tokens

    entries = []
    for file in sorted(docs):
        for chunk in chunk_document(read_markdown(file, docs[file]), cfg):
            title = chunk.section or ""
            first = chunk.text.split(". ")[0]
            entries.append(CatalogueEntry(id=f"{file}#{chunk.chunk_seq}", file=file, topic=title,
                                          summary=f"{title}. {first}", pages=(chunk.page,), text=chunk.text,
                                          tokens=approx_tokens(chunk.text)))
    return Catalogue(entries=tuple(entries), language=language)
