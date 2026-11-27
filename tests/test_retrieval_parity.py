"""This repository's retrieval pipeline reproduces the deployed system's, output for output
(decision 0009).

`tests/golden/product_reference.json` is the output of the product's own retrieval code, recorded
at the commit the file names, with every model replaced at its
client boundary by the stand-ins in `providers.py`. Here the same inputs go through `pipeline.py`
with the same stand-ins, and every chunk, every BM25 query, every ranked list must come out
identical: six configurations (A, A+ and D at the product's chunking and at 200/50 characters, which
forces multi-chunk pages, sibling merges and overlap stitching), three workloads, 96 questions each.
No model call and no download; the stand-ins make the number meaningless and the comparison exact.

A list is asserted where the product gave the same answer in every recorded run. Where it did not
(an exact cosine tie between identical chunks, broken by its HNSW index differently per process;
see the generator), there is no single answer to equal, and those lists are counted in the file.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from ai_librarian.retrieval import Index, Pipeline, RetrievalConfig
from ai_librarian.retrieval.chunking import chunk_document, read_markdown
from ai_librarian.retrieval.lexical import fts5_available, fts_query, has_precision_signal
from ai_librarian.retrieval.pipeline import dedupe, diversify, fuse_rrf, order_by_scores, stitch
from ai_librarian.retrieval.providers import HashingEmbedder, OverlapReranker, SectionContextualizer

GOLDEN = json.loads((Path(__file__).parent / "golden" / "product_reference.json").read_text(encoding="utf-8"))
CONFIGS = sorted(GOLDEN["configs"])

pytestmark = pytest.mark.skipif(not fts5_available(), reason="this Python's SQLite has no FTS5")


def _sig(p: dict) -> list:
    return [p.get("file"), p.get("page"), hashlib.sha1((p.get("text") or "").encode("utf-8")).hexdigest()[:16]]


def test_the_goldens_name_the_product_commit_and_the_stand_ins():
    assert len(GOLDEN["backend_commit"]) >= 40 and not GOLDEN["backend_commit"].endswith("+dirty")
    lists = GOLDEN["lists"]
    stable = sum(1 for run in GOLDEN["runs"].values() for w in run.values() for observed in w["results"].values()
                 for answers in observed if len(answers) == 1)
    assert stable == lists["total"] - lists["unstable"] and lists["runs_per_config"] >= 3
    assert GOLDEN["stand_ins"] == {"embedder": HashingEmbedder(256).name, "reranker": OverlapReranker.name,
                                   "contextualizer": SectionContextualizer.name}


@pytest.mark.parametrize("name", CONFIGS)
def test_chunks_are_the_products(name):
    cfg = RetrievalConfig(**GOLDEN["configs"][name])
    section = SectionContextualizer()
    for wname, load in GOLDEN["loads"].items():
        ours = []
        for doc, text in load["docs"].items():
            for c in chunk_document(read_markdown(doc, text), cfg, document_id=doc,
                                    contextualize=section.context if cfg.contextual else None):
                ours.append([c.file, c.page, c.chunk_seq if cfg.advanced else None, c.text,
                             c.indexed if c.context else None])
        theirs = GOLDEN["runs"][name][wname]["chunks"]
        assert len(ours) == len(theirs), (name, wname)
        for i, (a, b) in enumerate(zip(ours, theirs)):
            assert a == b, (name, wname, i)


@pytest.mark.parametrize("name", CONFIGS)
def test_ranked_lists_are_the_products(name):
    cfg = RetrievalConfig(**GOLDEN["configs"][name])
    embedder = HashingEmbedder(256)
    for wname, load in GOLDEN["loads"].items():
        pipeline = Pipeline(Index.build(load["docs"], cfg, embedder, SectionContextualizer()), embedder,
                            OverlapReranker())
        for k, observed in GOLDEN["runs"][name][wname]["results"].items():
            for question, answers in zip(load["questions"], observed):
                if len(answers) == 1:
                    assert [_sig(p) for p in pipeline.search(question, int(k))] == answers[0], (name, wname, k, question)


def test_bm25_queries_and_precision_signal_are_the_products():
    unit = GOLDEN["unit"]
    assert {q: fts_query(q) for q in unit["fts_query"]} == unit["fts_query"]
    assert {q: has_precision_signal(q) for q in unit["precision"]} == unit["precision"]


def test_fusion_dedupe_breadth_and_rerank_order_are_the_products():
    unit, crafted = GOLDEN["unit"], GOLDEN["unit"]["crafted"]

    def fresh(key):
        return [dict(p) for p in crafted[key]]

    assert [_sig(p) for p in dedupe(fresh("dedupe"))] == unit["dedupe"]
    assert [_sig(p) for p in diversify(fresh("diversify_single"))] == unit["diversify_single"]
    assert [_sig(p) for p in diversify(fresh("diversify_multi"))] == unit["diversify_multi"]
    assert [[*_sig(p), bool(p.get("lexical"))] for p in fuse_rrf(fresh("fuse_semantic"), fresh("fuse_lexical"))] \
        == unit["fuse"]
    assert [[*_sig(p), bool(p.get("lexical"))]
            for p in fuse_rrf(fresh("fuse_semantic"), fresh("fuse_lexical"), w_lex=2.0)] == unit["fuse_boosted"]
    scores = {int(i): s for i, s in crafted["order_scores"].items()}
    assert [_sig(p) for p in order_by_scores(fresh("fuse_semantic"), scores, 4)] == unit["order_scores"]
    assert [stitch(texts, 5) for texts in crafted["stitch"]] == unit["stitch"]
