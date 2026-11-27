"""The retrieval pipeline arms A, A+, C and D run on, end to end, with no product in the process.

    index    chunks of every document (chunking.py), their vectors, and a BM25 table (lexical.py)
    search   1. dense leg: exact cosine top `fetch_k` (the product uses an HNSW index; at these
                corpus sizes the two return the same neighbours, which the parity report checks)
             2. BM25 leg: top `fetch_k`, when `hybrid`
             3. reciprocal-rank fusion, k=60; a passage both legs found sums both contributions; the
                lexical leg weighs double on a query with a dotted reference or a formula
             4. near-duplicate removal within a file, then a cosine floor of 0.25 for any passage
                the lexical leg did not vouch for
             5. breadth reorder: at most 2 chunks of one page and 3 of one file lead, the rest
                follow in rank order; nothing is dropped
             6. rerank the first `candidate_k` with a cross-encoder, when `rerank`; else the first
                `top_k` as ranked
             7. when `advanced`: same-page sibling hits merge into one passage, then every hit is
                rebuilt over its neighbour window (sequence +-1 inside its document) and hits whose
                windows touch are rebuilt once

Every step is the deployed system's rule at `config.REFERENCE`, reimplemented; the goldens in
`tests/golden/` hold this code to the product's own output. Passages are plain dicts with the keys
the metrics read (`file`, `page`, `text`), plus `pages` on a passage rebuilt from more than one page,
so the set metrics of decision 0005 credit a widened passage with every page its text comes from
(the product's passages have no such key; nothing in the ranking reads it).
"""

from __future__ import annotations

import math
import re
import unicodedata
from dataclasses import dataclass, field
from typing import Mapping, Sequence

from .chunking import Chunk, chunk_document, read_markdown
from .config import RetrievalConfig
from .lexical import LexicalIndex, has_precision_signal
from .providers import Contextualizer, Embedder, Reranker


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", s).strip()


def _source(p: Mapping) -> tuple:
    return (p.get("file"), p.get("document_id"))


def dedup_candidates(hits: Sequence[dict]) -> list[dict]:
    """One copy per exact (file, page, document, text) inside a leg, the best-scored, in first-seen
    order."""
    best: dict[tuple, dict] = {}
    order: list[tuple] = []
    for h in hits:
        key = (h.get("file"), h.get("page"), h.get("document_id"), h.get("text"))
        if key not in best:
            order.append(key)
            best[key] = h
        elif (h.get("score") or 0.0) > (best[key].get("score") or 0.0):
            best[key] = h
    return [best[k] for k in order]


def fuse_rrf(semantic: list[dict], lexical_hits: list[dict], k: int = 60,
             w_sem: float = 1.0, w_lex: float = 1.0) -> list[dict]:
    """Reciprocal-rank fusion: best rank within a leg, sum across legs. The semantic copy of a
    passage both legs found is the one kept (it carries the cosine), flagged `lexical`."""
    if not lexical_hits:
        return semantic

    def key(p: Mapping) -> tuple:
        return (p.get("file"), p.get("page"), p.get("document_id"), norm_text(p.get("text") or ""))

    def best_per_leg(items: list[dict], weight: float) -> dict:
        best: dict = {}
        for rank, p in enumerate(items):
            kk = key(p)
            contrib = weight / (k + rank + 1)
            if kk not in best or contrib > best[kk][1]:
                best[kk] = [p, contrib]
        return best

    fused: dict = {kk: [p, c] for kk, (p, c) in best_per_leg(semantic, w_sem).items()}
    for kk, (p, c) in best_per_leg(lexical_hits, w_lex).items():
        if kk in fused:
            fused[kk][1] += c
            fused[kk][0]["lexical"] = True
        else:
            fused[kk] = [p, c]
    return [p for p, _ in sorted(fused.values(), key=lambda e: e[1], reverse=True)]


def dedupe(passages: Sequence[dict]) -> list[dict]:
    """Drop near-duplicates within one source, keeping the first (the input is score-sorted): the
    same page's identical or contained text, or the same page's chunk sharing over 80% of words."""
    kept: list[dict] = []
    kept_norms: list[str] = []
    kept_words: list[set] = []
    for p in passages:
        norm = norm_text(p.get("text") or "")
        words = set(norm.split())
        dup = False
        for q, qn, qw in zip(kept, kept_norms, kept_words):
            if _source(p) != _source(q) or p.get("page") != q.get("page"):
                continue
            if norm and (norm == qn or (len(norm) >= 40 and norm in qn)):
                dup = True
                break
            if words and qw and len(words & qw) / min(len(words), len(qw)) > 0.8:
                dup = True
                break
        if not dup:
            kept.append(p)
            kept_norms.append(norm)
            kept_words.append(words)
    return kept


def diversify(passages: Sequence[dict], per_page: int = 2, per_file: int = 3) -> list[dict]:
    """Reorder for breadth, dropping nothing. The per-file cap engages only when a second file is
    in the list, so a single-document result is never reordered by it."""
    kept: list[dict] = []
    held: list[dict] = []
    seen_page: dict = {}
    seen_file: dict = {}
    multi_file = len({p.get("file") for p in passages}) > 1
    for p in passages:
        page_key = (p.get("file"), p.get("page"))
        if seen_page.get(page_key, 0) < per_page and (not multi_file or seen_file.get(p.get("file"), 0) < per_file):
            seen_page[page_key] = seen_page.get(page_key, 0) + 1
            seen_file[p.get("file")] = seen_file.get(p.get("file"), 0) + 1
            kept.append(p)
        else:
            held.append(p)
    return kept + held


def order_by_scores(passages: Sequence[dict], scores: Mapping[int, float], top_k: int) -> list[dict]:
    """Descending score, ties and unscored passages in retrieval order."""
    order = sorted(range(len(passages)), key=lambda i: (-scores.get(i, -1.0), i))
    return [passages[i] for i in order][:top_k]


# --- the advanced post-pass ---------------------------------------------------------------------

def stitch(texts: Sequence[str], max_overlap: int) -> str:
    """Join adjacent chunk texts, collapsing the splitter's suffix/prefix overlap at each seam."""
    out = ""
    for t in texts:
        if not out:
            out = t
            continue
        lo = min(len(out), len(t), max_overlap)
        cut = 0
        for n in range(lo, 0, -1):
            if out.endswith(t[:n]):
                cut = n
                break
        out += t[cut:]
    return out


def _stitch_run(group: Sequence[dict], overlap: int) -> str:
    out = ""
    prev = None
    for h in group:
        text = h.get("text") or ""
        seq = h.get("chunk_seq")
        if not out:
            out = text
        elif prev is not None and seq is not None and seq == prev + 1:
            out = stitch([out, text], overlap)
        else:
            out += "\n\n" + text
        prev = seq
    return out


def merge_siblings(passages: list[dict], overlap: int) -> list[dict]:
    """Hits on the same page of the same document collapse into one passage at the best sibling's
    rank, stitched in chunk order, scored by the best sibling."""
    by_parent: dict[str, list[dict]] = {}
    for p in passages:
        if p.get("parent_id") is not None:
            by_parent.setdefault(p["parent_id"], []).append(p)
    merged_parents = {pid for pid, group in by_parent.items() if len(group) > 1}
    if not merged_parents:
        return passages
    out: list[dict] = []
    done: set[str] = set()
    for p in passages:
        pid = p.get("parent_id")
        if pid not in merged_parents:
            out.append(p)
            continue
        if pid in done:
            continue
        done.add(pid)
        group = sorted(by_parent[pid], key=lambda s: s.get("chunk_seq") or 0)
        merged = dict(p)
        merged["text"] = _stitch_run(group, overlap)
        merged["score"] = max(s.get("score") or 0.0 for s in group)
        seqs = [s["chunk_seq"] for s in group if s.get("chunk_seq") is not None]
        if seqs:
            merged["chunk_seq"], merged["chunk_seq_end"] = min(seqs), max(seqs)
        out.append(merged)
    return out


def coalesce(hits: list[dict], window: int, overlap: int) -> list[dict]:
    """Hits of one document whose +-window spans overlap or touch become one hit at the best
    member's rank, so a shared neighbour is rebuilt, and sent, once."""
    clusters: dict[tuple, list[dict]] = {}
    cluster_of: dict[int, tuple] = {}
    by_doc: dict[str, list[dict]] = {}
    for h in hits:
        doc_key = h.get("document_id") or h.get("file")
        if h.get("chunk_seq") is None or not doc_key:
            continue
        by_doc.setdefault(doc_key, []).append(h)
    for doc_key, members in by_doc.items():
        cid, cur_end = None, None
        for h in sorted(members, key=lambda s: s["chunk_seq"]):
            lo = h["chunk_seq"] - window
            hi = (h.get("chunk_seq_end") or h["chunk_seq"]) + window
            if cid is not None and lo <= cur_end:
                cur_end = max(cur_end, hi)
            else:
                cid, cur_end = (doc_key, h["chunk_seq"]), hi
                clusters[cid] = []
            clusters[cid].append(h)
            cluster_of[id(h)] = cid
    out: list[dict] = []
    done: set[tuple] = set()
    for h in hits:
        cid = cluster_of.get(id(h))
        if cid is None or len(clusters[cid]) == 1:
            out.append(h)
            continue
        if cid in done:
            continue
        done.add(cid)
        group = sorted(clusters[cid], key=lambda s: s["chunk_seq"])
        merged = dict(h)
        merged["text"] = _stitch_run(group, overlap)
        merged["score"] = max(s.get("score") or 0.0 for s in clusters[cid])
        merged["chunk_seq"] = min(s["chunk_seq"] for s in group)
        merged["chunk_seq_end"] = max((s.get("chunk_seq_end") or s["chunk_seq"]) for s in group)
        pages = [s.get("page") for s in group if s.get("page") is not None]
        if pages:
            merged["page"], merged["page_end"] = min(pages), max(pages)
            merged["pages"] = sorted(set(pages))
        out.append(merged)
    return out


def assemble(rows: Sequence[Chunk], overlap: int) -> str:
    """A contiguous span rebuilt from chunks in sequence order: overlap collapsed within a page, a
    paragraph break across pages."""
    out = ""
    prev_page = None
    for c in rows:
        if not c.served:
            continue
        if not out:
            out = c.served
        elif c.page == prev_page:
            out = stitch([out, c.served], overlap)
        else:
            out += "\n\n" + c.served
        prev_page = c.page
    return out


# --- index and search -----------------------------------------------------------------------------

@dataclass
class Index:
    cfg: RetrievalConfig
    chunks: list[Chunk]
    vectors: list[list[float]]
    lexical: LexicalIndex | None
    stats: dict = field(default_factory=dict)

    def __post_init__(self):
        self.norms = [math.sqrt(sum(x * x for x in v)) for v in self.vectors]
        self.by_document: dict[str, dict[int, Chunk]] = {}
        for c in self.chunks:
            self.by_document.setdefault(c.document_id, {})[c.chunk_seq] = c

    @classmethod
    def build(cls, documents: Mapping[str, str], cfg: RetrievalConfig, embedder: Embedder,
              contextualizer: Contextualizer | None = None) -> "Index":
        """`documents` maps a file name to its markdown; iteration order is the ingestion order."""
        if cfg.contextual and contextualizer is None:
            raise ValueError("a contextual arm needs a contextualizer")
        chunks: list[Chunk] = []
        skipped = 0
        for name, text in documents.items():
            doc_chunks = chunk_document(read_markdown(name, text), cfg, document_id=name,
                                        contextualize=contextualizer.context if cfg.contextual else None)
            if cfg.contextual and len(doc_chunks) > cfg.context_max_chunks_per_doc:
                skipped += 1
            chunks.extend(doc_chunks)
        vectors = embedder.embed_documents([c.indexed for c in chunks]) if chunks else []
        lexical = LexicalIndex([c.indexed for c in chunks]) if cfg.hybrid and chunks else None
        stats = {"documents": len(documents), "chunks": len(chunks)}
        if cfg.contextual:
            stats["contextualized_chunks"] = sum(1 for c in chunks if c.context)
            stats["documents_over_context_ceiling"] = skipped
        return cls(cfg=cfg, chunks=chunks, vectors=vectors, lexical=lexical, stats=stats)

    def passage(self, i: int, score: float, *, lexical: bool = False) -> dict:
        c = self.chunks[i]
        p = {"text": c.served, "page": c.page, "file": c.file, "score": score, "document_id": c.document_id}
        if lexical:
            # A BM25 row carries no sequence keys in the product, so the advanced post-pass never
            # merges or widens a hit only the lexical leg found; reproduced as is.
            p["lexical"] = True
        elif self.cfg.advanced:
            p["chunk_seq"], p["parent_id"] = c.chunk_seq, c.parent_id
        return p

    def dense(self, query_vector: Sequence[float], k: int) -> list[dict]:
        qn = math.sqrt(sum(x * x for x in query_vector))
        scores = [(sum(a * b for a, b in zip(query_vector, v)) / (qn * n)) if qn and n else 0.0
                  for v, n in zip(self.vectors, self.norms)]
        order = sorted(range(len(scores)), key=lambda i: (-scores[i], i))[:k]
        return [self.passage(i, scores[i]) for i in order]

    def bm25(self, question: str, k: int) -> list[dict]:
        if self.lexical is None:
            return []
        return [self.passage(i, 0.0, lexical=True) for i in self.lexical.search(question, k)]

    def span(self, document_id: str, lo: int, hi: int) -> list[Chunk]:
        seqs = self.by_document.get(document_id, {})
        return [seqs[s] for s in range(lo, hi + 1) if s in seqs]


class Pipeline:
    def __init__(self, index: Index, embedder: Embedder, reranker: Reranker | None = None):
        if index.cfg.rerank and reranker is None:
            raise ValueError("a rerank arm needs a reranker")
        self.index, self.cfg, self.embedder, self.reranker = index, index.cfg, embedder, reranker

    def search(self, question: str, top_k: int) -> list[dict]:
        cfg = self.cfg
        fetch_k, candidate_k = cfg.fetch_k(top_k), cfg.candidate_k(top_k)
        semantic = dedup_candidates(self.index.dense(self.embedder.embed_query(question), fetch_k))
        lexical_hits = dedup_candidates(self.index.bm25(question, fetch_k)) if cfg.hybrid else []
        semantic.sort(key=lambda p: p["score"], reverse=True)
        w_lex = cfg.lexical_boost if has_precision_signal(question) else 1.0
        fused = fuse_rrf(semantic, lexical_hits, k=cfg.rrf_k, w_lex=w_lex)
        # Dedupe keeps the best-scored copy, so it runs on a score-sorted view; the fused order is
        # then restored for the survivors.
        survivors = {id(p) for p in dedupe(sorted(fused, key=lambda p: p["score"], reverse=True))}
        passages = [p for p in fused if id(p) in survivors]
        passages = [p for p in passages if p.get("lexical") or p["score"] >= cfg.min_score]
        passages = diversify(passages, cfg.per_page, cfg.per_file)
        passages = self._rerank(question, passages[:candidate_k], top_k)
        if cfg.advanced and passages:
            passages = self._widen(merge_siblings(passages, cfg.chunk_overlap))
        return passages

    def _rerank(self, question: str, pool: list[dict], top_k: int) -> list[dict]:
        if not self.cfg.rerank or len(pool) <= 1:
            return pool[:top_k]
        docs = [" ".join((p.get("text") or "").split())[:self.cfg.rerank_passage_chars] for p in pool]
        return order_by_scores(pool, self.reranker.scores(question, docs), top_k)

    def _widen(self, hits: list[dict]) -> list[dict]:
        cfg = self.cfg
        hits = coalesce(hits, cfg.window, cfg.chunk_overlap)
        for hit in hits:
            seq = hit.get("chunk_seq")
            doc_key = hit.get("document_id") or hit.get("file")
            if seq is None or not doc_key:
                continue
            hi = hit.get("chunk_seq_end") or seq
            rows = self.index.span(doc_key, seq - cfg.window, hi + cfg.window)
            if len(rows) <= 1:
                continue
            widened = assemble(rows, cfg.chunk_overlap)
            if widened:
                hit["match_text"] = hit.get("match_text") or hit["text"]
                hit["text"] = widened
                hit["pages"] = sorted({c.page for c in rows} | set(hit.get("pages") or ()))
        return hits
