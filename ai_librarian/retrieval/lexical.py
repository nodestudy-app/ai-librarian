"""The BM25 leg: SQLite FTS5 over every chunk's indexed text, one in-memory table per index.

Same engine and tokenizer as the deployed system (`unicode61 remove_diacritics 2`, FTS5's bm25 with
its default parameters), so the ranking is the same function, not an imitation of it. A question
becomes an OR of double-quoted tokens (student text can never inject FTS5 syntax), with adjacency
phrases for the two shapes embeddings wash out: a dotted reference ("Seção 6.3" -> "seção 6 3" and
"6 3") and a formula ("x^2" -> "x 2", "y_t" -> "y t").

The product also drops lexical hits over common words, but only on its shared corpus; the arms
index each corpus the way the product indexes a student's own material, where that guard does not
run, so it has no counterpart here.
"""

from __future__ import annotations

import re
import sqlite3
import unicodedata
from typing import Sequence

STOPWORDS = frozenset({
    "a", "as", "o", "os", "e", "de", "do", "da", "dos", "das", "um", "uma", "em", "no", "na",
    "que", "qual", "como", "para", "por", "com", "the", "of", "and", "in", "on", "to", "is",
    "are", "what", "how", "does", "an",
})

# The product's character class, kept as it is for parity: U+00C0 to U+024F also covers the multiplication
# and division signs (U+00D7, U+00F7), so "3×4" is one token here and two to FTS5, which still matches the
# quoted phrase. Narrowing the class here would be a divergence from the product, and divergences are decisions.
_ALNUM = "0-9a-zA-ZÀ-ɏ"
_TOKEN = re.compile(f"[{_ALNUM}]+")
_REFERENCE = re.compile(r"\d+(?:\.\d+)+")
_FORMULA = re.compile(rf"[{_ALNUM}]+\s*(?:\^|\*\*|_)\s*\{{?\s*[{_ALNUM}]+")
_WORD_REFERENCE = re.compile(rf"([{_ALNUM}]{{2,}})\s+(\d+(?:\.\d+)+)")
_POWER = re.compile(rf"([{_ALNUM}]+)\s*(?:\^|\*\*)\s*\{{?\s*([{_ALNUM}]+)")
_SUBSCRIPT = re.compile(rf"([{_ALNUM}]+)\s*_\s*\{{?\s*([{_ALNUM}]+)")


def has_precision_signal(question: str) -> bool:
    """A dotted reference or a formula shape: the query where the term match is the trustworthy
    leg, so the fusion doubles its weight."""
    text = unicodedata.normalize("NFKC", question or "")
    return bool(_REFERENCE.search(text) or _FORMULA.search(text))


def fts_query(question: str) -> str:
    text = unicodedata.normalize("NFKC", question or "")
    combos = ['"' + m.group(1).lower() + " " + " ".join(re.findall(r"\d+", m.group(2))) + '"'
              for m in _WORD_REFERENCE.finditer(text)]
    phrases = ['"' + " ".join(re.findall(r"\d+", ref)) + '"' for ref in _REFERENCE.findall(text)]
    formulas = [f"{m.group(1).lower()} {m.group(2).lower()}" for m in _POWER.finditer(text)]
    formulas += [f"{m.group(1).lower()} {m.group(2).lower()}" for m in _SUBSCRIPT.finditer(text)]
    tokens = [t for t in _TOKEN.findall(text.lower()) if len(t) >= 2 and t not in STOPWORDS]
    parts = combos + phrases + ['"' + f + '"' for f in formulas] + ['"' + t + '"' for t in tokens]
    return " OR ".join(dict.fromkeys(parts))


def fts5_available() -> bool:
    try:
        with sqlite3.connect(":memory:") as conn:
            conn.execute("CREATE VIRTUAL TABLE probe USING fts5(x)")
        return True
    except sqlite3.OperationalError:
        return False


class LexicalIndex:
    """Rows are the chunk ids of the owning index, inserted in chunk order (FTS5 breaks bm25 ties by
    insertion order, so the order is part of the ranking)."""

    def __init__(self, texts: Sequence[str]):
        if not fts5_available():
            raise RuntimeError("this Python's SQLite has no FTS5; the hybrid arms cannot run on it")
        self._conn = sqlite3.connect(":memory:", check_same_thread=False)
        self._conn.execute("CREATE VIRTUAL TABLE chunks USING fts5(text, cid UNINDEXED, "
                           "tokenize='unicode61 remove_diacritics 2')")
        self._conn.executemany("INSERT INTO chunks (text, cid) VALUES (?, ?)",
                               [(t, i) for i, t in enumerate(texts)])
        self._conn.commit()

    def search(self, question: str, top_k: int) -> list[int]:
        match = fts_query(question)
        if not match:
            return []
        rows = self._conn.execute("SELECT cid FROM chunks WHERE chunks MATCH ? ORDER BY rank LIMIT ?",
                                  (match, top_k)).fetchall()
        return [int(r[0]) for r in rows]
