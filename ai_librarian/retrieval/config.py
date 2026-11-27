"""Every number the retrieval pipeline runs on, in one frozen object (decision 0009).

The reference system reads these as module constants at import time. Here an arm is a `RetrievalConfig` value, so any number of arms run side by side
in one interpreter and a report can print the exact configuration it ran.

The defaults are the deployed system's values, read from its source at `REFERENCE` and pinned by
the golden tests in `tests/golden/`. Changing one is changing the instrument: the report records the
whole object, and a number measured under a different value is a different arm.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, replace

#: The reference-system commit the defaults and the goldens were read from.
REFERENCE = "reference system 85e67931a (2026-09-28)"


@dataclass(frozen=True)
class RetrievalConfig:
    # Ingestion: a page per ATX heading, then fixed character chunks inside each page.
    chunk_size: int = 2000
    chunk_overlap: int = 300

    # First stage: dense cosine leg, plus the BM25 leg when `hybrid`, fused by reciprocal rank.
    hybrid: bool = True
    rrf_k: int = 60
    lexical_boost: float = 2.0      # the lexical leg's RRF weight on a query with a precision signal
    min_score: float = 0.25         # cosine floor for a passage the lexical leg did not find
    per_page: int = 2               # breadth reorder: chunks of one (file, page) that may lead
    per_file: int = 3               # ...and of one file, once a second file is in the running

    # Cross-encoder rerank of a wide candidate pool ("retrieve wide, rerank narrow").
    rerank: bool = False
    rerank_candidates: int = 20
    rerank_passage_chars: int = 1200

    # Post-pass: same-page sibling merge, then each hit widened to its neighbour window.
    advanced: bool = False
    window: int = 1

    # Contextual chunks: a model-written line situating each chunk, indexed but never served.
    contextual: bool = False
    context_doc_chars: int = 8000
    context_max_chars: int = 220
    context_max_chunks_per_doc: int = 400

    def candidate_k(self, top_k: int) -> int:
        """How many fused candidates reach the reranker (or the final slice when it is off)."""
        return max(top_k, self.rerank_candidates) if self.rerank else top_k

    def fetch_k(self, top_k: int) -> int:
        """How many candidates each leg fetches: headroom for dedup, or the rerank pool."""
        return max(top_k * 2, self.candidate_k(top_k))

    def as_dict(self) -> dict:
        return asdict(self)

    def but(self, **changes) -> "RetrievalConfig":
        return replace(self, **changes)


#: The reference system's flag each field answers to, recorded in each report so a run can be repeated
#: there. Fields with no flag here have no switch in it and are pinned to its constants by the goldens.
PRODUCT_FLAGS = {
    "hybrid": "HYBRID_SEARCH_ENABLED",
    "advanced": "ADVANCED_RAG_ENABLED",
    "rerank": "RERANK_ENABLED",
    "contextual": "CONTEXTUAL_CHUNKS_ENABLED",
    "chunk_size": "CHUNK_SIZE",
    "chunk_overlap": "CHUNK_OVERLAP",
    "rrf_k": "RRF_K",
    "min_score": "RETRIEVAL_MIN_SCORE",
    "rerank_candidates": "RERANK_CANDIDATES",
    "rerank_passage_chars": "RERANK_PASSAGE_CHARS",
    "context_doc_chars": "CONTEXTUAL_CHUNK_DOC_CHARS",
    "context_max_chars": "CONTEXTUAL_CHUNK_MAX_CHARS",
    "context_max_chunks_per_doc": "CONTEXTUAL_CHUNKS_MAX_PER_DOC",
}


def product_env(cfg: RetrievalConfig) -> dict[str, str]:
    """The product environment that makes its retrieval path behave as `cfg`. Query translation and
    the document-summary header are off in every arm, so neither can move a number here."""
    env = {}
    for field, flag in PRODUCT_FLAGS.items():
        value = getattr(cfg, field)
        env[flag] = ("true" if value else "false") if isinstance(value, bool) else str(value)
    env["RETRIEVAL_CROSS_LINGUAL"] = "false"
    env["SUMMARY_CONTEXT_ENABLED"] = "false"
    if cfg.rerank:
        env["RERANK_BACKEND"] = "api"
    return env
