"""The second stage of arms B and F: the lexical floor brings candidates, a `Selector` orders them.

Decision 0007 asks for one selector under both arms, because B against F has to differ only in the unit of
retrieval. So the same object and the same first stage run on micro-documents (B) and on fixed chunks (F), and
the report says which selector ran.

The floor keeps its job. A `choice` over the whole catalogue degrades above 20 options, by the vendor's own
report, so the satellite is asked one yes/no per candidate and never picks from a menu.
"""

from __future__ import annotations

from types import SimpleNamespace
from typing import Protocol, Sequence

from ..retrieval.chunking import chunk_document, read_markdown
from ..retrieval.config import RetrievalConfig
from .catalogue import Catalogue, CatalogueEntry, select, tie_key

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

    #: Equal scores are ordered by `tie_key` (decision 0016), not by the floor's order.
    tie_break = True

    def __init__(self, reranker):
        self.reranker = reranker
        self.name = reranker.name
        self.scored = 0
        self.truncated = 0
        self.truncated_sent = 0

    def _model(self):
        inner = getattr(self.reranker, "inner", self.reranker)
        return getattr(inner, "_model", None)

    def _limits(self):
        """(tokenizer, max_length) of an open cross-encoder, or (None, None) for a reranker without one."""
        model = self._model()
        tok, limit = getattr(model, "tokenizer", None), getattr(model, "max_seq_length", None)
        return (tok, int(limit)) if tok is not None and limit else (None, None)

    def describe(self) -> dict:
        out = {"name": self.name}
        if self.name.startswith("ce:"):
            model, _, revision = self.name[3:].partition("@")
            out.update({"model": model, "revision": revision or "main", "max_length": self._limits()[1]})
        return out

    def stats(self) -> dict:
        """Counters of this selector's run, kept out of `describe` so B's and F's selectors still compare equal."""
        return {"scored": self.scored, "truncated": self.truncated, "truncated_sent": self.truncated_sent}

    def _over(self, question: str, text: str) -> bool:
        tok, limit = self._limits()
        return tok is not None and len(tok(question, " ".join((text or "").split()), add_special_tokens=True)["input_ids"]) > limit

    def note_sent(self, question: str, passages: Sequence[dict]) -> None:
        """Count, among the units that were sent, those whose pair the model had to cut at max_length."""
        self.truncated_sent += sum(self._over(question, p.get("text")) for p in passages)

    def scores(self, question: str, passages: Sequence[dict]) -> list[float]:
        texts = [" ".join((p.get("text") or "").split()) for p in passages]
        tok, limit = self._limits()
        if tok is not None:
            for t in texts:     # the pair the model reads, cut by the tokenizer at max_length
                self.truncated += int(len(tok(question, t, add_special_tokens=True)["input_ids"]) > limit)
        self.scored += len(texts)
        by_index = self.reranker.scores(question, texts)
        return [float(by_index.get(i, float("-inf"))) for i in range(len(passages))]


_RERANKERS: dict = {}


def make_selector(spec: str, *, device: str | None = None, cache=None) -> Selector:
    """`lexical` | `laya` | `laya:<question id>` | `ce:<hub id>[@revision]` | `overlap`. `cache` is a `DiskCache`
    shared with the providers of arm C; a model is loaded once per process however many selectors ask for it."""
    kind, _, rest = spec.partition(":")
    if spec == "lexical":
        return LexicalSelector()
    if kind == "laya":
        return LayaSelector(rest or "noul_answers_en", device=device)
    if kind == "ce" or spec == "overlap":
        from ..retrieval.providers import CachedReranker, make_reranker

        if kind == "ce" and "@" not in rest:
            raise ValueError(f"selector {spec!r} has no revision: write ce:<hub id>@<revision> (the pin is mandatory)")
        if spec not in _RERANKERS:
            _RERANKERS[spec] = make_reranker(spec)
        reranker = _RERANKERS[spec]
        return RerankerSelector(CachedReranker(reranker, cache) if cache is not None else reranker)
    raise ValueError(f"unknown selector {spec!r}; have lexical, laya, laya:<question id>, ce:<hub id>[@rev], overlap")


def select_with(selector: Selector, question: str, catalogue: Catalogue, *,
                candidate_k: int = CANDIDATE_K) -> list[dict]:
    """The floor's candidates in the selector's order. Sorting is stable, so a tie keeps the floor's order."""
    candidates = select(question, catalogue, top_k=candidate_k)
    if not candidates:
        return []
    scores = selector.scores(question, candidates)
    if getattr(selector, "tie_break", False):
        keys = [tie_key(SimpleNamespace(file=c["file"], pages=c["pages"], text=c["text"])) for c in candidates]
        order = sorted(range(len(candidates)), key=lambda i: (-scores[i], keys[i]))
    else:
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
