"""A retrieval anchor written out as a corpus directory, so every arm reads it the way it reads a synthetic one.

`load_anchor` gives the items; an arm also needs the documents those items point at. This writes both in
the shape `corpus` writes (`docs/`, `skeletons/`, `units/`, `oracle_labels.json`, `questions.jsonl`,
`manifest.json`), so the arms, `analyze` and the satellite run on it unchanged.

A PAGE STAYS WHAT THE LOADER SAID IT WAS. QASPER's `expect_pages` are 1-based indices into `full_text`, so
the file has exactly one heading per section, in order, and nothing else that the ingester would read as a
heading: a title line would shift every page by one, an empty section dropped would shift the ones after it,
and a paragraph that opens with `#` or a code fence would open a page, or swallow the following ones.

THE SKELETON HERE DESCRIBES, IT DOES NOT GENERATE. Each section is its own topic (authors' sections are the
only structure the release declares, so the oracle is "the section headings") and declares no facts, because
none were declared before the text existed. A QASPER unit is a paragraph, the release's own unit (decision
0011); a MultiHop-RAG article is one page, because the release gives no offset into its body.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path

from ..eval import anchors
from ..eval.metrics import RetrievalItem
from .oracle import boundary_labels
from .skeleton import Section, Skeleton
from .synthetic import Document, StoredWriter, render_document

_WS = re.compile(r"\s+")
_OPENS_A_BLOCK = re.compile(r"^(#|`{3}|~{3})")


@dataclass(frozen=True)
class _Source:
    doc_id: str
    sections: tuple[tuple[str, tuple[str, ...]], ...]      # (title, units) in page order


def _clean(text: str) -> str:
    return _WS.sub(" ", text or "").strip()


def _unit(text: str) -> str:
    """One line of body text that the page splitter cannot read as a heading or a fence."""
    text = _clean(text)
    return "\\" + text if _OPENS_A_BLOCK.match(text) else text


def _section(index: int, name: str, units: list[str]) -> tuple[str, tuple[str, ...]]:
    """(title, units). A section with no text keeps its page, carrying its own title as its one unit:
    dropping it would move every later page away from the number the items expect."""
    title = _clean(name) or f"Section {index}"
    return title, tuple(u for u in map(_unit, units) if u) or (_unit(title),)


def _qasper_sources(base: Path) -> dict[str, _Source]:
    out: dict[str, _Source] = {}
    for fname in ("qasper-train-v0.3.json", "qasper-dev-v0.3.json"):
        path = base / fname
        if not path.exists():
            continue
        for paper_id, paper in json.loads(path.read_text(encoding="utf-8")).items():
            sections = tuple(_section(i, s.get("section_name") or "", s.get("paragraphs") or [])
                             for i, s in enumerate(paper.get("full_text") or [], start=1))
            if sections:
                out[paper_id] = _Source(paper_id, sections)
    return out


def _article_id(title: str) -> str:
    return "mh_" + hashlib.sha256(title.encode("utf-8")).hexdigest()[:12]


def _multihop_sources(base: Path) -> tuple[dict[str, _Source], int]:
    """The articles by title, and how many later rows repeated a title (the first one is kept)."""
    rows = json.loads((base / "corpus.json").read_text(encoding="utf-8"))
    out: dict[str, _Source] = {}
    repeated = 0
    for row in rows:
        title = (row.get("title") or "").strip()
        if not title:
            continue
        if title in out:
            repeated += 1
            continue
        if "body" not in row:
            raise ValueError(f"multihop_rag: corpus.json row {title!r} has no `body`; this is not the expected release")
        paragraphs = [p for p in re.split(r"\n\s*\n", row["body"] or "") if p.strip()]
        out[title] = _Source(_article_id(title), (_section(1, title, paragraphs),))
    return out, repeated


def _document(source: _Source, name: str) -> Document:
    sections = tuple(Section(id=f"{source.doc_id}:s{i:03d}", topic=f"s{i:03d}", title=title, structure="prose", facts=())
                     for i, (title, _) in enumerate(source.sections))
    skeleton = Skeleton(doc_id=source.doc_id, language="en", density="human", pages=len(sections), seed=0,
                        sections=sections)
    units = {s.id: list(u) for s, (_, u) in zip(sections, source.sections)}
    return render_document(skeleton, StoredWriter(units, name))


def _question(item: RetrievalItem, file: str | None = None, units: list[str] | None = None) -> dict:
    row = {"id": item.id, "question": item.question, "expect_file": file or f"{item.expect_file}.md",
           "expect_pages": list(item.expect_pages), "page_tolerance": 0, "kind": item.kind,
           "all_pages": item.all_pages}
    if units is not None:
        row["expect_units"] = [[u, None] for u in units]
    return row


def export_anchor_corpus(name: str, out: Path | str, *, limit: int | None = None) -> dict:
    """Write retrieval anchor `name` to `out` as a corpus and return its manifest. With `limit`, only the
    first `limit` items and the documents they cite (a shape check); without it, every document of the
    release, because the ones no question cites are the distractors a retriever has to rank below."""
    if name not in anchors.ANCHORS:
        raise KeyError(f"unknown anchor {name!r}; have {sorted(anchors.ANCHORS)}")
    anchor = anchors.ANCHORS[name]
    if "retrieval" not in anchor.kinds:
        raise ValueError(f"{name} has no questions to export: it supplies {anchor.kinds}")
    items = anchors.load_anchor(name, "retrieval", limit=limit)
    base = anchors.ANCHORS_DIR / name
    dropped: dict[str, int] = {}
    questions: list[dict] = []
    if name == "qasper":
        sources = _qasper_sources(base)
        cited = {i.expect_file for i in items}
        questions = [_question(i) for i in items]
    else:
        by_title, repeated = _multihop_sources(base)
        dropped["repeated_article_titles"] = repeated
        cited, missing = set(), 0
        for item in items:
            titles = [t for t, _ in item.units()]
            if not all(t in by_title for t in titles):
                missing += 1
                continue
            cited.update(titles)
            files = [f"{by_title[t].doc_id}.md" for t in titles]
            questions.append(_question(item, files[0], files))
        dropped["items_citing_an_article_not_in_corpus"] = missing
        sources = by_title
    if not questions:
        raise ValueError(f"{name}: no item survived the export; the files under {base} are not the expected release")

    out = Path(out)
    for sub in ("docs", "skeletons", "units"):
        (out / sub).mkdir(parents=True, exist_ok=True)
    writer = f"anchor:{name}"
    labels: dict[str, list[int]] = {}
    pages = 0
    written = 0
    for key in sorted(sources):
        if limit and key not in cited:
            continue
        doc = _document(sources[key], writer)
        (out / "docs" / doc.file).write_text(doc.markdown(), encoding="utf-8")
        (out / "skeletons" / f"{doc.skeleton.doc_id}.json").write_text(doc.skeleton.to_json(), encoding="utf-8")
        (out / "units" / f"{doc.skeleton.doc_id}.json").write_text(
            json.dumps({p.section_id: list(p.sentences) for p in doc.pages}, ensure_ascii=False, indent=0),
            encoding="utf-8")
        labels[doc.file] = boundary_labels(doc)
        pages += len(doc.pages)
        written += 1
    (out / "questions.jsonl").write_text("\n".join(json.dumps(q, ensure_ascii=False) for q in questions) + "\n",
                                         encoding="utf-8")
    (out / "oracle_labels.json").write_text(json.dumps(labels, indent=0), encoding="utf-8")
    manifest = {"anchor": name, "citation": anchor.citation, "licence_note": anchor.licence_note,
                "release_files": anchors.status(name)["files"], "writer": writer, "language": "en", "density": "human",
                "n": written, "pages": pages, "questions": len(questions), "limit": limit, "dropped": dropped,
                "set_valued": sum(1 for q in questions if q["all_pages"])}
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    return manifest
