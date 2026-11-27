"""Retrieval metrics, mirrored from the reference system's evaluation harness so that system's own
recorded numbers and every arm measured here are scored by the same function.

hit_rate   the expected file anywhere in top-k
mrr        1 / (rank of the expected file), 0 on a miss
page_mrr   1 / (rank of the first passage on an expected page, within the item's tolerance); this is
           the ORDERING-sensitive number a reranker or a chunking change moves while hit rates sit
           at 1.0, and the proposal's headline retrieval metric
page_grade 0..3 per passage (wrong file / right file wrong place / near / on target), so a one-page
           miss is not scored like the wrong book

Set-level metrics (decision 0005, after Jiang et al., "Efficient, Property-Aligned Fan-Out
Retrieval via RL-Compiled Diffusion", ICML 2026: set-valued objectives are not captured by
top-1 metrics). A `multi_hop` question expects BOTH pages of two sections, and every metric above
is satisfied by the first passage on ANY expected page; with `page_tolerance=1` and adjacent pages
one chunk on page i even covers i+1. For an item that declares `all_pages`:

coverage   expected pages literally contained in a sent passage (its `pages` list, or its `page`),
           over the expected pages; no tolerance, by design: the point is to tell one page from two
set_hit    coverage == 1
set_rr     1 / (rank of the passage that completes the coverage), 0 when it is never complete

A passage can carry several pages (arm B's micro-documents, the merged passages of A+), and `page_rr` reads
only the first, as the product's harness does. Beside it, without touching it (decision 0013):

contained_rr  1 / (rank of the first passage that carries an expected page, reading all its pages), 0 if
              none does. A longer passage carries more pages, so it only compares at equal tokens sent

And for every item, the redundancy of what was sent:

vendi      the Vendi score (Friedman & Dieng 2023) of the sent passages over a lexical Jaccard
           kernel: the effective number of DISTINCT passages, 1.0 for k copies of one text, k for
           k texts sharing no word. R4T's diversity reward, on the no-model path.

A passage is any mapping with `file` and `page` keys (page may be None), which is what both the
backend's `search_passages` and this repo's catalogue selection return; arm B's passages carry a
`pages` list because a micro-document is one passage over several pages.
"""

from __future__ import annotations

import math
import re
import statistics
import unicodedata
from dataclasses import dataclass
from typing import Mapping, Sequence

NEAR_PAGE_SLACK = 2


@dataclass(frozen=True)
class RetrievalItem:
    id: str
    question: str
    expect_file: str
    expect_pages: tuple[int, ...] = ()
    page_tolerance: int = 1
    notes: str | None = None
    kind: str | None = None     # factual | multi_hop | synthesis, when the item declares one
    all_pages: bool = False     # the answer needs EVERY expected page (a multi_hop item), not any one
    #: The evidence as (file, page) PAIRS, for an item whose answer spans SEVERAL DOCUMENTS.
    #:
    #: WHY THE FIELD EXISTS. Every field above assumes one source document: `expect_file` is a
    #: string, and decision 0005's set-valued metrics were written for "the two pages of two
    #: adjacent sections" — two pages of ONE file. That is the shape the synthetic corpus produces,
    #: and it is not the shape of MultiHop-RAG, whose every query carries an `evidence_list` of
    #: facts drawn from DIFFERENT news articles. Scoring those against a single `expect_file` would
    #: have silently kept one arbitrary article and called a query answered when a quarter of its
    #: evidence arrived, which is the exact blindness decision 0005 was written to remove, one level
    #: up. So the anchor loaders emit units and `covered_units` is the general form; the page
    #: metrics remain the single-document special case and are unchanged.
    #:
    #: A page of None means "this file, any page" — a document-level unit, which is what
    #: MultiHop-RAG's articles are (the release gives the article, not an offset into it).
    expect_units: tuple[tuple[str, int | None], ...] = ()
    #: The text of the declared facts the question was derived from, one per fact (two for a multi_hop item),
    #: when the corpus writes them verbatim (the template writer, one sentence per fact). The fact metrics
    #: below read it, and they are None for an item that declares none (decision 0016).
    expect_facts: tuple[str, ...] = ()

    def units(self) -> tuple[tuple[str, int | None], ...]:
        """The evidence this item needs, as (file, page) pairs, whichever way it was declared.

        Declared units win; otherwise the single-document fields are expanded, which is what makes
        every existing item and every existing test keep its exact meaning.
        """
        if self.expect_units:
            return self.expect_units
        if self.expect_pages:
            return tuple((self.expect_file, p) for p in self.expect_pages)
        return ((self.expect_file, None),)


def file_rank(item: RetrievalItem, passages: Sequence[Mapping]) -> int | None:
    needle = item.expect_file.casefold()
    for i, p in enumerate(passages):
        if needle in (p.get("file") or "").casefold():
            return i
    return None


def page_rank(item: RetrievalItem, passages: Sequence[Mapping]) -> int | None:
    needle = item.expect_file.casefold()
    for i, p in enumerate(passages):
        if needle not in (p.get("file") or "").casefold() or p.get("page") is None:
            continue
        if any(abs(int(p["page"]) - ep) <= item.page_tolerance for ep in item.expect_pages):
            return i
    return None


def contained_rank(item: RetrievalItem, passages: Sequence[Mapping]) -> int | None:
    """The first passage on the expected file that literally carries an expected page, reading every
    page it carries (decision 0013). `page_rank` reads only `page`, the first one, as the product's
    harness does, so a merged passage holding the right page is a miss there and a hit here."""
    needle = item.expect_file.casefold()
    wanted = set(item.expect_pages)
    for i, p in enumerate(passages):
        if needle in (p.get("file") or "").casefold() and _pages_of(p) & wanted:
            return i
    return None


def page_grade(item: RetrievalItem, passage: Mapping) -> int:
    if item.expect_file.casefold() not in (passage.get("file") or "").casefold():
        return 0
    page = passage.get("page")
    if page is None or not item.expect_pages:
        return 1
    distance = min(abs(int(page) - ep) for ep in item.expect_pages)
    if distance <= item.page_tolerance:
        return 3
    if distance <= item.page_tolerance + NEAR_PAGE_SLACK:
        return 2
    return 1


def _pages_of(passage: Mapping) -> set[int]:
    """The pages a passage literally carries: arm B's `pages` list, else its `page`."""
    pages = passage.get("pages")
    if pages:
        return {int(x) for x in pages}
    return {int(passage["page"])} if passage.get("page") is not None else set()


def covered_units(item: RetrievalItem, passages: Sequence[Mapping]) -> set[tuple[str, int | None]]:
    """The expected (file, page) units some sent passage literally contains.

    NO TOLERANCE, by design: a multi_hop item's two pages are adjacent by construction, and a
    tolerance of one would let a single chunk on page i count for i+1 — exactly what a set metric
    cannot allow. A unit whose page is None is covered by any passage of that file, which is how a
    document-level anchor (MultiHop-RAG's articles) is scored.
    """
    got: set[tuple[str, int | None]] = set()
    for p in passages:
        name = (p.get("file") or "").casefold()
        if not name:
            continue
        pages = _pages_of(p)
        for unit in item.units():
            wanted_file, wanted_page = unit
            if wanted_file.casefold() not in name:
                continue
            if wanted_page is None or int(wanted_page) in pages:
                got.add(unit)
    return got


def covered_pages(item: RetrievalItem, passages: Sequence[Mapping]) -> set[int]:
    """The single-document view of `covered_units`: the expected PAGE NUMBERS covered, for an item
    that names one file. Kept as the name decision 0005 introduced, and as what the corpus's own
    items mean; an item declaring cross-document units has no single page set and returns none of
    theirs by file, only by page number."""
    return {page for _, page in covered_units(item, passages) if page is not None}


def set_rank(item: RetrievalItem, passages: Sequence[Mapping]) -> int | None:
    """0-based rank of the passage that COMPLETES the item's expected units, or None when the sent
    list never does. The set-valued analogue of `page_rank`: it moves when an arm sends the second
    unit later, or not at all, while `page_rank` sits at the first."""
    wanted = set(item.units())
    if not wanted or (not item.expect_pages and not item.expect_units):
        return None
    for i in range(len(passages)):
        if covered_units(item, passages[: i + 1]) >= wanted:
            return i
    return None


def _plain(text: str) -> str:
    """Text compared for a fact: NFC, case-folded, every run of whitespace one space."""
    return " ".join(unicodedata.normalize("NFC", text).casefold().split())


def facts_carried(item: RetrievalItem, passage: Mapping) -> set[int]:
    """The indexes of the item's declared facts that the passage's text carries word for word (decision 0016).

    A passage counts by what it carries, wherever it came from: the template corpus draws its facts from one bank,
    so the same fact sentence sits in several documents, and a copy in another document answers the question as
    well as the page the question was derived from. And a fragment of the expected page that lacks the fact answers
    nothing, though it carries the page."""
    text = _plain(passage.get("text") or "")
    return {i for i, fact in enumerate(item.expect_facts) if fact and _plain(fact) in text}


def fact_rank(item: RetrievalItem, passages: Sequence[Mapping]) -> int | None:
    """0-based rank of the first passage that carries a declared fact, None when none does or the item declares none."""
    if not item.expect_facts:
        return None
    for i, p in enumerate(passages):
        if facts_carried(item, p):
            return i
    return None


def fact_set_rank(item: RetrievalItem, passages: Sequence[Mapping]) -> int | None:
    """0-based rank of the passage that completes the item's declared facts, the fact analogue of `set_rank`."""
    if not item.expect_facts:
        return None
    wanted, got = set(range(len(item.expect_facts))), set()
    for i, p in enumerate(passages):
        got |= facts_carried(item, p)
        if got >= wanted:
            return i
    return None


_WORD = re.compile(r"[^\W\d_]{3,}", re.UNICODE)


def _tokens(text: str) -> frozenset[str]:
    text = unicodedata.normalize("NFKD", (text or "").casefold())
    text = "".join(c for c in text if not unicodedata.combining(c))
    return frozenset(_WORD.findall(text))


def _symmetric_eigenvalues(matrix: list[list[float]], sweeps: int = 100, tol: float = 1e-12) -> list[float]:
    """Jacobi rotations, pure Python: the kernel is at most the arm's top_k square, and a numpy
    dependency for one small symmetric eigenproblem is not worth what it costs a reviewer."""
    n = len(matrix)
    a = [row[:] for row in matrix]
    for _ in range(sweeps):
        off = sum(a[i][j] * a[i][j] for i in range(n) for j in range(n) if i != j)
        if off < tol:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(a[p][q]) < 1e-15:
                    continue
                theta = (a[q][q] - a[p][p]) / (2.0 * a[p][q])
                t = (1.0 if theta >= 0 else -1.0) / (abs(theta) + math.sqrt(theta * theta + 1.0))
                c = 1.0 / math.sqrt(t * t + 1.0)
                s = t * c
                for k in range(n):
                    akp, akq = a[k][p], a[k][q]
                    a[k][p] = c * akp - s * akq
                    a[k][q] = s * akp + c * akq
                for k in range(n):
                    apk, aqk = a[p][k], a[q][k]
                    a[p][k] = c * apk - s * aqk
                    a[q][k] = s * apk + c * aqk
    return [a[i][i] for i in range(n)]


def vendi_score(texts: Sequence[str]) -> float | None:
    """The Vendi score of `texts` under the Jaccard kernel on their content words: exp of the
    Shannon entropy of the eigenvalues of K/n. 1.0 when every text is the same, len(texts) when
    no two share a word, None with nothing to score. Jaccard similarity is positive definite
    (Gower 1971), so the eigenvalues are a distribution."""
    sets = [_tokens(t) for t in texts]
    n = len(sets)
    if n == 0:
        return None
    if n == 1:
        return 1.0

    def jaccard(a: frozenset[str], b: frozenset[str]) -> float:
        if not a and not b:
            return 1.0
        return len(a & b) / len(a | b)

    kernel = [[jaccard(sets[i], sets[j]) / n for j in range(n)] for i in range(n)]
    entropy = 0.0
    for lam in _symmetric_eigenvalues(kernel):
        if lam > 1e-12:
            entropy -= lam * math.log(lam)
    return round(math.exp(entropy), 4)


def per_item(item: RetrievalItem, passages: Sequence[Mapping]) -> dict:
    r = file_rank(item, passages)
    pr = page_rank(item, passages) if item.expect_pages else None
    cr = contained_rank(item, passages) if item.expect_pages else None
    row = {
        "item_id": item.id, "kind": item.kind,
        "hit": r is not None, "rank": r,
        "rr": (1.0 / (r + 1)) if r is not None else 0.0,
        "page_hit": (pr is not None) if item.expect_pages else None,
        "page_rank": pr,
        "page_rr": ((1.0 / (pr + 1)) if pr is not None else 0.0) if item.expect_pages else None,
        "page_grade": max((page_grade(item, p) for p in passages), default=0),
        "contained_rr": ((1.0 / (cr + 1)) if cr is not None else 0.0) if item.expect_pages else None,
        "got": [{"file": p.get("file"), "page": p.get("page")} for p in passages],
        # Set-level, decision 0005: None unless the item declares that every page is needed.
        "coverage": None, "set_hit": None, "set_rank": None, "set_rr": None,
        "vendi": vendi_score([p.get("text") or "" for p in passages]) if any(p.get("text") for p in passages) else None,
    }
    if item.all_pages and (item.expect_pages or item.expect_units):
        covered = covered_units(item, passages)
        sr = set_rank(item, passages)
        row.update({
            "coverage": round(len(covered) / len(item.units()), 4),
            "set_hit": len(covered) == len(item.units()),
            "set_rank": sr,
            "set_rr": (1.0 / (sr + 1)) if sr is not None else 0.0,
        })
    # The fact metrics (decision 0016): None unless the item declares its facts.
    fr = fact_rank(item, passages)
    row["fact_rr"] = ((1.0 / (fr + 1)) if fr is not None else 0.0) if item.expect_facts else None
    row["fact_coverage"] = row["fact_set_rr"] = None
    if item.expect_facts and item.all_pages:
        carried = set().union(*(facts_carried(item, p) for p in passages)) if passages else set()
        fsr = fact_set_rank(item, passages)
        row["fact_coverage"] = round(len(carried) / len(item.expect_facts), 4)
        row["fact_set_rr"] = (1.0 / (fsr + 1)) if fsr is not None else 0.0
    return row


def aggregate(rows: Sequence[dict], top_k: int) -> dict:
    """The same keys the backend prints, so a number from either side reads the same."""
    with_pages = [r for r in rows if r["page_hit"] is not None]
    set_items = [r for r in rows if r.get("coverage") is not None]
    with_vendi = [r["vendi"] for r in rows if r.get("vendi") is not None]
    with_facts = [r for r in rows if r.get("fact_rr") is not None]
    fact_sets = [r for r in rows if r.get("fact_set_rr") is not None]
    return {
        "n": len(rows), "top_k": top_k,
        "hit_rate": round(sum(1 for r in rows if r["hit"]) / len(rows), 4) if rows else 0.0,
        "mrr": round(statistics.mean(r["rr"] for r in rows), 4) if rows else 0.0,
        "n_with_pages": len(with_pages),
        "page_hit_rate": round(sum(1 for r in with_pages if r["page_hit"]) / len(with_pages), 4) if with_pages else None,
        "page_near_rate": round(sum(1 for r in with_pages if r["page_grade"] == 2) / len(with_pages), 4) if with_pages else None,
        "mean_page_grade": round(statistics.mean(r["page_grade"] for r in with_pages) / 3, 4) if with_pages else None,
        "page_mrr": round(statistics.mean(r["page_rr"] for r in with_pages), 4) if with_pages else None,
        # This repo's extension (decision 0005), absent from the backend's aggregate: the set-valued
        # items and the redundancy of every sent list.
        "contained_mrr": round(statistics.mean(r["contained_rr"] for r in with_pages), 4) if with_pages else None,
        "mean_sent_tokens": round(statistics.mean(r["sent_tokens"] for r in rows), 1) if rows and all("sent_tokens" in r for r in rows) else None,
        "n_set_items": len(set_items),
        "set_coverage": round(statistics.mean(r["coverage"] for r in set_items), 4) if set_items else None,
        "set_hit_rate": round(sum(1 for r in set_items if r["set_hit"]) / len(set_items), 4) if set_items else None,
        "set_mrr": round(statistics.mean(r["set_rr"] for r in set_items), 4) if set_items else None,
        "mean_vendi": round(statistics.mean(with_vendi), 4) if with_vendi else None,
        # Decision 0016: credit for the fact a passage carries, not for the page it comes from.
        "n_with_facts": len(with_facts),
        "fact_mrr": round(statistics.mean(r["fact_rr"] for r in with_facts), 4) if with_facts else None,
        "fact_set_coverage": round(statistics.mean(r["fact_coverage"] for r in fact_sets), 4) if fact_sets else None,
        "fact_set_mrr": round(statistics.mean(r["fact_set_rr"] for r in fact_sets), 4) if fact_sets else None,
    }
