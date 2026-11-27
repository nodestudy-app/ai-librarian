"""Arm B, the AI-Librarian's data path: micro-documents plus a central catalogue, and query-time
selection through the catalogue instead of through chunk similarity.

What is HERE is the part that does not depend on how the satellite was trained: the catalogue
shape, the selection rule, and the passage shape the metrics score. What is NOT here is the
satellite itself. `Segmenter` implementations plug in through `build_catalogue(micro_documents)`:
the oracle (experiment.oracle) gives the ceiling; S0 / S1 / S2 are the E2 arms and live in
`ai_librarian/segmenter/`.

The lexical match below (content-word overlap between the question and each entry's topic +
summary) is the first stage and the no-model floor. The satellite does not replace it: it reorders
the floor's candidates, one yes/no per candidate (`librarian.selector`, decision 0007).
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from dataclasses import dataclass
from functools import lru_cache
from typing import Callable, Iterable, Sequence

from ..experiment.oracle import MicroDocument

_STOP = {
    "pt": {"a", "o", "as", "os", "de", "da", "do", "das", "dos", "e", "em", "um", "uma", "que", "para", "por", "com", "no", "na", "nos", "nas", "se", "ao", "à", "é", "são", "sobre", "como", "qual", "quais", "quando", "onde", "porque", "por que", "não", "mais", "seu", "sua", "ou"},
    "en": {"a", "an", "the", "of", "to", "in", "on", "and", "or", "is", "are", "for", "with", "that", "this", "what", "which", "when", "where", "why", "how", "about", "not", "its", "it", "as", "by"},
}


def _norm(word: str) -> str:
    w = unicodedata.normalize("NFKD", word.lower())
    return "".join(c for c in w if not unicodedata.combining(c))


@lru_cache(maxsize=500_000)
def lexical_topics(text: str, language: str = "pt") -> frozenset[str]:
    """Content words, accent-folded, lightly stemmed (a trailing s), so 'sequências' meets 'sequencia'.
    Cached: `select` reads every catalogue line once per question, which over QASPER's 16 thousand
    entries took more than an hour, nearly all of it tokenising the same lines again."""
    words = re.findall(r"[^\W\d_]+", text, flags=re.UNICODE)
    stop = {_norm(s) for s in _STOP.get(language, set())}
    out = set()
    for w in words:
        n = _norm(w)
        if len(n) < 3 or n in stop:
            continue
        if n.endswith("s") and len(n) > 4:
            n = n[:-1]
        out.add(n)
    return frozenset(out)


@dataclass(frozen=True)
class CatalogueEntry:
    id: str
    file: str
    topic: str
    summary: str            # theme + one-line summary, what the satellite writes per micro-document
    pages: tuple[int, ...]
    text: str
    tokens: int


@dataclass(frozen=True)
class Catalogue:
    entries: tuple[CatalogueEntry, ...]
    language: str

    def __len__(self) -> int:
        return len(self.entries)


def build_catalogue(micro_documents: Iterable[tuple[str, MicroDocument]], language: str = "pt",
                    summarise: Callable[[MicroDocument], str] | None = None,
                    tokens: Callable[[str], int] | None = None) -> Catalogue:
    """(file, micro-document) pairs -> catalogue. `summarise` defaults to title + first sentence,
    which is the no-model floor; the satellite's summary replaces it."""
    from ..experiment.budget import approx_tokens
    tokens = tokens or approx_tokens
    entries = []
    for file, md in micro_documents:
        summary = summarise(md) if summarise else f"{md.title}. {md.text.split('. ')[0]}"
        # The unit is sent under its section's heading, the line every fixed chunk of F and C also carries, so the
        # three arms count the tokens of the same kind of text (decision 0016).
        sent = f"## {md.title}\n\n{md.text}" if md.title else md.text
        entries.append(CatalogueEntry(id=md.id, file=file, topic=md.topic, summary=summary,
                                      pages=md.pages, text=sent, tokens=tokens(sent)))
    return Catalogue(entries=tuple(entries), language=language)


#: The seed of the tie order (decision 0016). Every arm that reads the lexical floor records it.
TIE_SEED = 20260915


def tie_key(entry: "CatalogueEntry", seed: int = TIE_SEED) -> str:
    """The order among entries with the same score: a hash of the seed and of what the entry IS (its file, its pages
    and the text it sends), which no file's place in the corpus decides. Breaking ties on catalogue order put the
    first documents ahead of the last ones on every tie, and the catalogue lines of the template corpus tie a lot
    (decision 0016). The id is left out on purpose: the oracle and a satellite name the same unit differently, and
    the same unit must tie the same way under any segmenter."""
    content = f"{seed}\x1f{entry.file}\x1f{','.join(map(str, entry.pages))}\x1f{entry.text}"
    return hashlib.sha256(content.encode("utf-8")).hexdigest()


def select(question: str, catalogue: Catalogue, top_k: int = 5,
           topics_of: Callable[[str, str], set[str]] | None = None, tie_seed: int = TIE_SEED) -> list[dict]:
    """The micro-documents whose catalogue line best matches the question's topics, as passages
    (`file`, `page`, `text`, `score`, `tokens`) the retrieval metrics can score. Ties break on `tie_key`, so a run
    is reproducible and no document wins a tie for coming first. `page` is the FIRST page of the micro-document; a
    multi-page unit is one passage, which is the point of arm B."""
    topics_of = topics_of or lexical_topics
    q = topics_of(question, catalogue.language)
    scored = []
    for e in catalogue.entries:
        line = topics_of(f"{e.topic.replace('_', ' ')} {e.summary}", catalogue.language)
        overlap = len(q & line)
        if overlap:
            scored.append((-overlap / (len(line) ** 0.5 or 1), tie_key(e, tie_seed), e))
    scored.sort(key=lambda t: (t[0], t[1]))
    return [{"file": e.file, "page": e.pages[0], "pages": list(e.pages), "text": e.text,
             "score": -s, "tokens": e.tokens, "topic": e.topic} for s, _, e in scored[:top_k]]


def sent_tokens(passages: Sequence[dict]) -> int:
    """What arm B sent to the generator; arm C matches this number."""
    return sum(int(p.get("tokens", 0)) for p in passages)
