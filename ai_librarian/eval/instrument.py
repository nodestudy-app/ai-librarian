"""The recorded instrument: 26 pt-BR items over four original fixture documents, mirrored from the
reference system's evaluation harness (commit e4dc193b, mirrored 2026-09-16). Original teaching text written for the eval; no
student data, no production text. The two documents `estatistica.md` and `probabilidade.md` share
vocabulary on purpose (média, variância, distribuição, esperança) so items are not answerable by
keyword overlap, and ten items are marked HARD/paraphrase-gap: phrased the way a student asks,
avoiding the target passage's words.

KNOW WHAT IT MEASURES. file_hit is saturated at 1.0 from top_k=3; page_mrr is the number that
moves. Every arm is a BEFORE/AFTER on these 26 items, never an absolute number, and n=26 over 16
chunks cannot rank two close arms against each other (the 2026-09-16 arms table below could say
"neither prefix earned a default" and no more). The synthetic corpus is where n grows.
"""

from __future__ import annotations

import json
import os
import re
from pathlib import Path

from .metrics import RetrievalItem

INSTRUMENT_DIR = Path(__file__).resolve().parents[2] / "eval" / "instrument"
ITEMS_PATH = INSTRUMENT_DIR / "items.jsonl"
FIXTURES_DIR = INSTRUMENT_DIR / "fixtures"

# The backend's own recorded rows, copied so nobody re-runs them to learn whether they regressed.
# Every row: text-embedding-3-small, page_tolerance=0 (as the items declare), n=26.
RECORDED_BASELINE = {
    "2026-07-31 (post-processing off)": {
        1: {"file_hit": 0.962, "mrr": 0.962, "page_hit": 0.808, "page_mrr": 0.808},
        3: {"file_hit": 1.000, "mrr": 0.981, "page_hit": 0.962, "page_mrr": 0.859},
        5: {"file_hit": 1.000, "mrr": 0.962, "page_hit": 1.000, "page_mrr": 0.867},
    },
    # page_mrr at k=5, then at k=1; hybrid on, RETRIEVAL_CROSS_LINGUAL=false, ephemeral Fly machine.
    "2026-09-16 contextual-retrieval arms (page_mrr k=5 / k=1)": {
        "base (every flag off)": (0.853, 0.846),
        "CONTEXTUAL_CHUNKS_ENABLED (per-chunk LLM context)": (0.873, 0.769),
        "SUMMARY_CONTEXT_ENABLED (document header)": (0.811, 0.846),
        "header + per-chunk context": (0.814, 0.808),
        "RERANK_ENABLED (RERANK_BACKEND=llm)": (0.962, 0.923),
        "header + rerank": (0.962, 0.962),
        "per-chunk context + rerank": (0.962, 0.923),
    },
}


def load_items(path: os.PathLike | str = ITEMS_PATH) -> list[RetrievalItem]:
    items: list[RetrievalItem] = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            d = json.loads(line)
            items.append(RetrievalItem(
                id=d["id"], question=d["question"], expect_file=d["expect_file"],
                expect_pages=tuple(d.get("expect_pages") or ()), page_tolerance=int(d.get("page_tolerance", 1)),
                notes=d.get("notes"), kind="hard_paraphrase" if "HARD" in (d.get("notes") or "") else "factual",
            ))
    return items


def load_fixture_texts(directory: os.PathLike | str = FIXTURES_DIR) -> dict[str, str]:
    """{file name: markdown text}. A page per heading, the ingester's convention (see fixture_pages)."""
    out = {}
    for name in sorted(os.listdir(directory)):
        if name.endswith(".md"):
            out[name] = Path(directory, name).read_text(encoding="utf-8")
    return out


_HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")


def fixture_pages(text: str) -> list[tuple[int, str, str]]:
    """(page number, title, body) per ATX heading of ANY level, 1-based: the ingester's own rule
    (`rag/ingestion._split_sections`), so the fixture's `# Título` intro is page 1 and its three
    `##` sections are pages 2 to 4, which is how the items' `expect_pages` count."""
    pages: list[tuple[int, str, str]] = []
    title, body = None, []
    for line in text.splitlines():
        m = _HEADING.match(line)
        if m:
            if title is not None:
                pages.append((len(pages) + 1, title, "\n".join(body).strip()))
            title, body = m.group(1).strip(), []
        elif title is not None:
            body.append(line)
    if title is not None:
        pages.append((len(pages) + 1, title, "\n".join(body).strip()))
    return pages
