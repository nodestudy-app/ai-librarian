"""The public datasets this research reads: the registry that pins each release, and the loaders
that turn it into the two shapes the rest of the repo scores.

WHY EXISTING DATASETS ARE THE POINT and not a side anchor. The proposal's corpus is synthetic
because that is the only place a segmentation label is exact and free; its slides say so twice
("o rotulo perfeito existe so onde nos mesmos geramos o texto"). But every arm is finally an
argument about HUMAN text, and there is a public release for each half of it:

  RETRIEVAL   a question, and the evidence a system had to find. MultiHop-RAG and QASPER.
  SEGMENTATION a document, and where its topics change. Wiki-727K, WIKI-50, Choi.

NOT VENDORED. Each release is downloaded by whoever runs the experiment, under its own licence,
into `eval/anchors/<name>/` (git-ignored). Nothing here reaches the network: `status()` reports
which files are present and their SHA-256 so a report can pin the exact release it read, and the
loaders read only what is already on disk. That is deliberate — the licences differ, two of them
require accepting terms on a page, and a repo that downloads a dataset for you has accepted them
on your behalf.

THE ONE FINDING WORTH READING BEFORE THE CODE. The proposal's H0(b) is "training on synthetic text
does not transfer, because human text carries no label". Wiki-727K is the counter-example, and it
is the dataset this field is built on: Koshorek et al. (2018) observed that a Wikipedia article's
own section headings ARE a segmentation label — exact, free, and human-written — and turned 727k
articles into supervised training data with no annotation at all. QASPER's `full_text` is the same
thing for papers, and this repo's own `instrument.fixture_pages` already treats an ATX heading as a
page boundary. So "no label exists in human text" is false as stated; what is true, and sharper, is
that no label exists in text WITHOUT STRUCTURAL MARKUP — a lecture transcript, a scanned chapter,
an OCR'd page. That distinction gives the satellite a third training signal beside S1 (synthetic-
exact) and S2 (distilled): supervision from human structure. `docs/decisions/0006` records it.
"""

from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from .metrics import RetrievalItem

ANCHORS_DIR = Path(__file__).resolve().parents[2] / "eval" / "anchors"

#: A segmented document as the segmentation metrics want it: the sentences (or lines) in order, and
#: one 0/1 label per BOUNDARY between them — `len(labels) == len(units) - 1`, the shape
#: `experiment.oracle.boundary_labels` produces and `eval.segmentation.pk` consumes.
@dataclass(frozen=True)
class SegmentedDocument:
    doc_id: str
    units: tuple[str, ...]
    labels: tuple[int, ...]

    def __post_init__(self) -> None:
        if len(self.labels) != max(0, len(self.units) - 1):
            raise ValueError(
                f"{self.doc_id}: {len(self.units)} units need {max(0, len(self.units) - 1)} "
                f"boundary labels, got {len(self.labels)}")

    @property
    def segments(self) -> int:
        return sum(self.labels) + 1 if self.units else 0


@dataclass(frozen=True)
class Anchor:
    name: str
    citation: str
    homepage: str
    files: tuple[str, ...]        # expected file names under eval/anchors/<name>/
    licence_note: str
    #: "retrieval" (loads RetrievalItem) or "segmentation" (loads SegmentedDocument). What the
    #: dataset SUPPLIES, not what it is about: QASPER is registered twice under one entry because
    #: its `full_text` answers both questions, and `kinds` says so rather than a second row that
    #: would need the same files downloaded twice.
    kinds: tuple[str, ...]
    language: str = "en"
    notes: str = ""


ANCHORS: dict[str, Anchor] = {
    "multihop_rag": Anchor(
        name="multihop_rag",
        citation=("Tang, Y. and Yang, Y. MultiHop-RAG: Benchmarking Retrieval-Augmented Generation "
                  "for Multi-Hop Queries. 2024. arXiv:2401.15391"),
        homepage="https://github.com/yixuantt/MultiHop-RAG",
        files=("MultiHopRAG.json", "corpus.json"),
        licence_note=("ODC-BY 1.0, per the README of the authors' repository and the Hugging Face dataset card; "
                      "the JSON files are published at huggingface.co/datasets/yixuantt/MultiHopRAG. Attribute on any release."),
        kinds=("retrieval",),
        notes=("Every query's `evidence_list` names facts from SEVERAL news articles, so an item "
               "is a cross-document set: it loads with `expect_units` and `all_pages=True`, and "
               "`coverage` / `set_rr` are the metrics that can see it. `question_type` carries "
               "the taxonomy the proposal stratifies by; `null_query` items are dropped, because "
               "an unanswerable query has no evidence to retrieve and would score 0 for the right "
               "reason and the wrong one at once."),
    ),
    "qasper": Anchor(
        name="qasper",
        citation=("Dasigi, P., Lo, K., Beltagy, I., Cohan, A., Smith, N. A. and Gardner, M. "
                  "A Dataset of Information-Seeking Questions and Answers Anchored in Research "
                  "Papers. NAACL 2021."),
        homepage="https://allenai.org/data/qasper",
        files=("qasper-train-v0.3.json", "qasper-dev-v0.3.json"),
        licence_note="CC BY 4.0 per the release page; cite the paper.",
        kinds=("retrieval", "segmentation"),
        notes=("Evidence is given as paragraph TEXT, so the loader locates each paragraph in "
               "`full_text` to recover which section it came from; a page is the 1-based section "
               "index, the same convention `instrument.fixture_pages` uses. The same `full_text` "
               "is a free human-text segmentation label (sections are author-written), which is "
               "why this entry carries both kinds."),
    ),
    "wiki727k": Anchor(
        name="wiki727k",
        citation=("Koshorek, O., Cohen, A., Mor, N., Rotman, M. and Berant, J. Text Segmentation "
                  "as a Supervised Learning Task. NAACL 2018. arXiv:1803.09337"),
        homepage="https://github.com/koomri/text-segmentation",
        files=("wiki_727",),
        licence_note=("Derived from Wikipedia (CC BY-SA 3.0); redistribute derivatives under the "
                      "same terms and attribute Wikipedia."),
        kinds=("segmentation",),
        notes=("THE dataset for this project's learning question: 727k articles whose section "
               "headings are a free, human-written segmentation label, exact with respect to the "
               "rule 'a top-level heading opens a segment' (the paper's own annotators disagree "
               "with it on about 15% of windows, Pk 14.97 on Wiki-50). It is what makes S2 "
               "(distillation) a choice rather than the only option on human text, and what the "
               "satellite's transfer claim has to be measured against. Loaded at the paper's "
               "granularity by default (`max_level`); `KOSHOREK_READING` adds the rest of how "
               "their reader treats these files."),
    ),
    "wiki50": Anchor(
        name="wiki50",
        citation="Koshorek et al., NAACL 2018 — the held-out 50-article test set.",
        homepage="https://github.com/koomri/text-segmentation",
        files=("wiki_50",),
        licence_note="As wiki727k (Wikipedia, CC BY-SA 3.0).",
        kinds=("segmentation",),
        notes=("Fifty articles, small enough to run every candidate segmenter over in seconds and "
               "the set the paper's headline Pk is reported on — so a number here is comparable "
               "with published work rather than only with our own oracle."),
    ),
    "choi": Anchor(
        name="choi",
        citation=("Choi, F. Y. Y. Advances in domain independent linear text segmentation. "
                  "NAACL 2000."),
        homepage="https://github.com/koomri/text-segmentation",
        files=("choi",),
        licence_note="Built from Brown-corpus excerpts; check the source distribution before re-release.",
        kinds=("segmentation",),
        notes=("The field's oldest benchmark and a SYNTHETIC one — documents assembled by "
               "concatenating unrelated excerpts, so its boundaries are lexically obvious and "
               "modern scores saturate. Registered as a floor, not a target: a segmenter that "
               "cannot clear Choi is broken, and one that clears it has shown nothing."),
    ),
}

#: The segmentation releases above ship one document per file with segments separated by a marker
#: LINE. The marker differs per release, so it is data rather than a constant; a parser with the
#: wrong marker silently returns one segment for every document, which is why `load_anchor`
#: refuses a parse that finds no boundary anywhere.
_SEGMENT_MARKERS: dict[str, str] = {"wiki727k": "========", "wiki50": "========", "choi": "=========="}

#: The Wikipedia releases write each heading as `========,<level>,<title>.`, and the level is how deep
#: the heading sits: 1 is the preface, 2 the article's top-level sections, 3 and below their
#: sub-sections. Koshorek et al. (2018) train and score the TOP-LEVEL segmentation only (Section 4.1;
#: the statistics in their Table 1 are over top-level segments), and the dataset class in their
#: repository keeps markers 1 and 2 by default (`wiki_loader.py`, `high_granularity=False`). Cutting
#: at every marker scores a finer segmentation than the paper does, so a Pk computed that way does
#: not compare with its Table 2.
KOSHOREK_MAX_LEVEL = 2

#: Their reader also drops the first section (the preface) and every sentence that has no word left
#: once the release's special tokens are removed (list items, formulas and code snippets are each
#: written as a token line), and it does both for train, dev and test. `drop_preface` and
#: `drop_special_lines` do the same here, off by default so a load keeps the document whole. The
#: reading Tables 1 and 2 come from is `load_anchor(name, **KOSHOREK_READING)`, and its Pk is
#: pooled over documents (`eval.segmentation.pooled_pk`). See docs/decisions/0011.
KOSHOREK_READING = {"max_level": KOSHOREK_MAX_LEVEL, "drop_preface": True, "drop_special_lines": True}

#: The files of a release that are documents, when its folder also holds files that are not. Choi's folder carries
#: its README and three text files (Table.txt, experiment code.txt, significance.txt) beside the four directories of
#: `.ref` documents, and reading every file loaded those four as documents with no boundary: 924 where the release
#: has 920, each of the four a one-segment document that no segmenter can get wrong and every Pk counts as a success.
_DOCUMENT_SUFFIX: dict[str, str] = {"choi": ".ref"}

#: Releases in Koshorek's Wikipedia format: markers carry a depth, the first section is the preface,
#: and special tokens stand in for list items, formulas and code snippets. Choi's markers are a bare
#: run of `=` and its documents have none of that, so the readings above do not apply to it.
_WIKIPEDIA_FORMAT = frozenset({"wiki727k", "wiki50"})

#: The release's own division of an anchor into subdirectories. Wiki-727K ships `train`, `dev` and `test`
#: under `wiki_727/`; without naming one, a load walks all three in path order, so `limit=N` returns the
#: first N articles of `dev` and an unlimited load puts the test articles in whatever trains on it.
_SPLITS: dict[str, tuple[str, ...]] = {"wiki727k": ("train", "dev", "test")}

#: What the Wikipedia releases write in place of a list item, a formula and a code snippet.
_SPECIAL_TOKENS = ("***LIST***", "***formula***", "***codice***")
_WORD = re.compile(r"\w")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def status(name: str) -> dict:
    """Which of the anchor's files are present locally, with their hashes, so a report can pin the
    exact release it read. Nothing is downloaded here.

    A directory (the segmentation releases ship trees, not single files) is reported present with
    its file COUNT in place of a hash: hashing 727k files to answer "is it there" would take
    minutes, and the count plus the loader's own summary is what a report needs.
    """
    anchor = ANCHORS[name]
    base = ANCHORS_DIR / name
    present: dict[str, str | int | None] = {}
    for fname in anchor.files:
        p = base / fname
        if p.is_dir():
            present[fname] = sum(1 for _ in p.rglob("*") if _.is_file())
        elif p.exists():
            present[fname] = sha256(p)
        else:
            present[fname] = None
    return {"anchor": name, "dir": str(base), "kinds": list(anchor.kinds),
            "files": present, "complete": all(v is not None for v in present.values())}


def available() -> list[str]:
    """The anchors whose files are actually on this machine. The CLI prints it, and a test that
    needs a real release skips on it rather than failing on a checkout that has none."""
    return [name for name in ANCHORS if status(name)["complete"]]


# --- retrieval loaders -----------------------------------------------------------------------

def _load_multihop_rag(base: Path, limit: int | None) -> list[RetrievalItem]:
    """MultiHop-RAG queries as CROSS-DOCUMENT set items.

    The release's `MultiHopRAG.json` is a list of `{query, answer, question_type, evidence_list}`,
    and each evidence entry names the article it came from by `title`. So the unit of retrieval is
    an ARTICLE — the release gives no offset into the body — and the item's evidence is the SET of
    distinct titles, which is what `expect_units` with a page of None expresses.

    `null_query` is dropped. Those items are unanswerable by design and have no evidence to find;
    scoring them would mix "the system failed to retrieve" with "there was nothing to retrieve",
    and the proposal's taxonomy has no cell for that.

    `expect_file` is kept as the FIRST title so every single-document consumer (hit_rate, mrr,
    page_grade) still reads something meaningful, and `all_pages=True` routes the honest number to
    `coverage` / `set_rr`.
    """
    path = base / "MultiHopRAG.json"
    rows = json.loads(path.read_text(encoding="utf-8"))
    items: list[RetrievalItem] = []
    for i, row in enumerate(rows):
        kind = (row.get("question_type") or "").strip() or None
        if kind == "null_query":
            continue
        titles: list[str] = []
        for ev in row.get("evidence_list") or []:
            title = (ev.get("title") or "").strip()
            if title and title not in titles:
                titles.append(title)
        if not titles:
            continue
        items.append(RetrievalItem(
            id=f"multihop_rag-{i:05d}",
            question=(row.get("query") or "").strip(),
            expect_file=titles[0],
            expect_units=tuple((t, None) for t in titles),
            kind=kind,
            all_pages=True,
            notes=f"{len(titles)} source articles",
        ))
        if limit and len(items) >= limit:
            break
    return items


_WS = re.compile(r"\s+")


def _norm(text: str) -> str:
    return _WS.sub(" ", (text or "")).strip().casefold()


def _load_qasper(base: Path, limit: int | None) -> list[RetrievalItem]:
    """QASPER questions as single-document, multi-section set items.

    A page is the 1-BASED INDEX OF THE SECTION in `full_text`, matching `instrument.fixture_pages`,
    so a number from this anchor and a number from the pt-BR instrument mean the same thing.

    The work is in the evidence. QASPER gives evidence as the paragraph's TEXT, not its position,
    so the loader indexes every paragraph of the paper by normalised text and looks each evidence
    string up. Evidence that does not match any paragraph is DROPPED rather than guessed at: the
    release's `evidence` field also carries figure and table captions, which are not in `full_text`
    at all, and inventing a section for them would put a page number on a unit no retriever can
    return. An item left with no locatable evidence is skipped entirely.

    Annotators disagree, and the union is taken across all of an item's answers: a passage that any
    annotator called evidence is evidence a retriever should find.

    A paragraph whose text appears in two sections counts for the FIRST of them, so a retriever that returns the
    later copy is scored a miss. In the train and dev files that touches 10 of the 2,986 items with locatable
    evidence, and the page stays the one the loader says.
    """
    items: list[RetrievalItem] = []
    for fname in ("qasper-train-v0.3.json", "qasper-dev-v0.3.json"):
        path = base / fname
        if not path.exists():
            continue
        papers = json.loads(path.read_text(encoding="utf-8"))
        for paper_id, paper in papers.items():
            sections = paper.get("full_text") or []
            where: dict[str, int] = {}
            for page, section in enumerate(sections, start=1):
                for para in section.get("paragraphs") or []:
                    key = _norm(para)
                    if key and key not in where:
                        where[key] = page
            for qa in paper.get("qas") or []:
                pages: set[int] = set()
                for answer in qa.get("answers") or []:
                    for para in (answer.get("answer") or {}).get("evidence") or []:
                        page = where.get(_norm(para))
                        if page:
                            pages.add(page)
                if not pages:
                    continue
                items.append(RetrievalItem(
                    id=f"qasper-{qa.get('question_id') or paper_id}",
                    question=(qa.get("question") or "").strip(),
                    expect_file=paper_id,
                    expect_pages=tuple(sorted(pages)),
                    page_tolerance=0,
                    kind="multi_hop" if len(pages) > 1 else "factual",
                    all_pages=len(pages) > 1,
                    notes=f"{len(sections)} sections",
                ))
                if limit and len(items) >= limit:
                    return items
    return items


# --- segmentation loaders --------------------------------------------------------------------

def _marker_level(stripped: str, marker: str) -> int:
    """The heading depth a marker line carries, or 1 when the release's markers carry none."""
    m = re.match(re.escape(marker) + r",(\d+),", stripped)
    return int(m.group(1)) if m else 1


def _has_no_words(line: str) -> bool:
    """True for a line that Koshorek's reader never turns into a sentence: no word character is
    left once the three special tokens are removed (their tokenizer is `\\w+`)."""
    for token in _SPECIAL_TOKENS:
        line = line.replace(token, "")
    return _WORD.search(line) is None


def _parse_marked_document(text: str, marker: str, doc_id: str, max_level: int | None = None,
                           *, drop_preface: bool = False,
                           drop_special_lines: bool = False) -> SegmentedDocument | None:
    """One document whose segments are separated by lines beginning with `marker`.

    The shape Koshorek's distribution ships for all three segmentation releases: content lines, and
    a separator line that opens each section (for Wikipedia it also carries the heading and its
    depth). A leading separator is not a boundary: it opens the first segment, which is the
    off-by-one that would otherwise put a boundary before the first sentence of every document in
    the corpus.

    A separator deeper than `max_level` is skipped: it is a sub-section heading, and its sentences
    stay in the segment above it. `None` cuts at every separator.

    `drop_preface` removes the first section the way their reader does: when the file opens with a
    separator, the section that separator opens (even if it is empty, so a document with no preface
    loses nothing real); when it opens with text, that text. `drop_special_lines` skips the lines
    `_has_no_words` recognises, without moving a boundary: a section made only of them vanishes and
    the boundary it would have closed falls on the next sentence that survives.

    Returns None for a document with fewer than two units, which is not an error: the releases
    contain stubs, and one unit has no boundary to label. That includes a document that is nothing
    but its preface once the preface is dropped.
    """
    units: list[str] = []
    labels: list[int] = []
    pending = False
    markers_seen = 0
    preface_markers: int | None = None      # separators that come before the preface's own lines
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(marker):
            if max_level is None or _marker_level(stripped, marker) <= max_level:
                markers_seen += 1
                if preface_markers is None:
                    preface_markers = 1
                pending = True
            continue
        if preface_markers is None:
            preface_markers = 0
        if drop_preface and markers_seen == preface_markers:
            continue
        if drop_special_lines and _has_no_words(stripped):
            continue
        if units:
            labels.append(1 if pending else 0)
        pending = False
        units.append(stripped)
    if len(units) < 2:
        return None
    return SegmentedDocument(doc_id=doc_id, units=tuple(units), labels=tuple(labels))


def _load_marked_tree(base: Path, marker: str, limit: int | None, max_level: int | None = None,
                      *, drop_preface: bool = False, drop_special_lines: bool = False,
                      suffix: str | None = None) -> list[SegmentedDocument]:
    docs: list[SegmentedDocument] = []
    for path in sorted(p for p in base.rglob("*") if p.is_file() and not p.name.startswith(".")
                       and (suffix is None or p.suffix == suffix)):
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        doc = _parse_marked_document(text, marker, path.relative_to(base).as_posix(), max_level,
                                     drop_preface=drop_preface, drop_special_lines=drop_special_lines)
        if doc is not None:
            docs.append(doc)
        if limit and len(docs) >= limit:
            break
    return docs


def _load_qasper_segmentation(base: Path, limit: int | None) -> list[SegmentedDocument]:
    """QASPER papers as segmented documents: a unit is a paragraph, a boundary is a section change.

    THE FREE HUMAN LABEL this module's header is about. Nobody annotated these boundaries for
    segmentation; they are where the paper's own author started a new section, and they are exact.
    """
    docs: list[SegmentedDocument] = []
    for fname in ("qasper-train-v0.3.json", "qasper-dev-v0.3.json"):
        path = base / fname
        if not path.exists():
            continue
        for paper_id, paper in json.loads(path.read_text(encoding="utf-8")).items():
            units: list[str] = []
            labels: list[int] = []
            for section in paper.get("full_text") or []:
                paragraphs = [p for p in (section.get("paragraphs") or []) if (p or "").strip()]
                for j, para in enumerate(paragraphs):
                    if units:
                        labels.append(1 if j == 0 else 0)
                    units.append(para.strip())
            if len(units) >= 2:
                docs.append(SegmentedDocument(paper_id, tuple(units), tuple(labels)))
            if limit and len(docs) >= limit:
                return docs
    return docs


_RETRIEVAL_LOADERS: dict[str, Callable[[Path, int | None], list[RetrievalItem]]] = {
    "multihop_rag": _load_multihop_rag,
    "qasper": _load_qasper,
}


def load_anchor(name: str, kind: str | None = None, *, limit: int | None = None,
                max_level: int | None = KOSHOREK_MAX_LEVEL, drop_preface: bool = False,
                drop_special_lines: bool = False, split: str | None = None):
    """Read anchor `name` off disk and return its items.

    `kind` is "retrieval" or "segmentation"; it may be omitted when the anchor supplies only one.
    Returns `list[RetrievalItem]` or `list[SegmentedDocument]` accordingly.

    `max_level` is the deepest heading a Wikipedia release is cut at (see `KOSHOREK_MAX_LEVEL`);
    `None` cuts at every heading. `drop_preface` and `drop_special_lines` are the rest of how their
    reader handles these files (see `KOSHOREK_READING`). None of the three changes anything for the
    other anchors, whose files have no depth, no preface and no special tokens.

    `split` reads one of the release's own subdirectories (`train`, `dev` or `test` for Wiki-727K,
    which is the only anchor that ships them); `None` reads the whole tree. Training on `train`,
    choosing on `dev` and scoring on `test` or on Wiki-50 needs the split named: see `_SPLITS`.

    RAISES rather than returning an empty list when the files are missing, or when a segmentation
    parse finds no boundary in any document. The second is the failure that would otherwise be
    silent and wrong: a marker that does not match the release yields one segment per document,
    every Pk comes out at the trivial value, and nothing says the parser never fired.
    """
    if name not in ANCHORS:
        raise KeyError(f"unknown anchor {name!r}; have {sorted(ANCHORS)}")
    anchor = ANCHORS[name]
    if split is not None and split not in _SPLITS.get(name, ()):
        raise ValueError(f"{name} has no split {split!r}; its splits are {list(_SPLITS.get(name, ())) or 'none'}")
    kind = kind or (anchor.kinds[0] if len(anchor.kinds) == 1 else None)
    if kind not in anchor.kinds:
        raise ValueError(f"anchor {name!r} supplies {anchor.kinds}, not {kind!r}")
    base = ANCHORS_DIR / name
    if not base.exists():
        raise FileNotFoundError(
            f"{base} is absent. Anchors are not vendored: download {anchor.name} from "
            f"{anchor.homepage} under its own licence ({anchor.licence_note}) into that directory. "
            f"See eval/anchors/README.md.")

    if kind == "retrieval":
        items = _RETRIEVAL_LOADERS[name](base, limit)
        if not items:
            raise ValueError(f"{name}: the release parsed to zero retrieval items; the files under "
                             f"{base} are not the expected release")
        return items

    if name == "qasper":
        docs = _load_qasper_segmentation(base, limit)
    else:
        marker = _SEGMENT_MARKERS[name]
        root = base / anchor.files[0]
        if split is not None:
            root = root / split
            if not root.is_dir():
                raise FileNotFoundError(f"{root} is absent: {name} is on disk without its {split!r} split")
        wikipedia = name in _WIKIPEDIA_FORMAT
        docs = _load_marked_tree(root if root.exists() else base, marker, limit,
                                 max_level if wikipedia else None,
                                 drop_preface=drop_preface and wikipedia,
                                 drop_special_lines=drop_special_lines and wikipedia,
                                 suffix=_DOCUMENT_SUFFIX.get(name))
    if not docs:
        raise ValueError(f"{name}: no document under {base} parsed into two or more units")
    if not any(d.segments > 1 for d in docs):
        raise ValueError(
            f"{name}: {len(docs)} documents parsed and not one carries a boundary. The segment "
            f"marker for this release is {_SEGMENT_MARKERS.get(name)!r}, cut at max_level="
            f"{max_level if name in _WIKIPEDIA_FORMAT else None}; if the release ships a different "
            f"separator, the labels here are all zeros and every Pk would be trivially good. Fix "
            f"the marker (or raise max_level if every heading is deeper than the cut) rather than "
            f"the metric.")
    return docs


def summarise(name: str, kind: str | None = None, *, limit: int | None = None,
              max_level: int | None = KOSHOREK_MAX_LEVEL, drop_preface: bool = False,
              drop_special_lines: bool = False, split: str | None = None) -> dict:
    """A one-line-able description of what loading the anchor produced, for a report header and
    for a human checking a fresh download against the release's published statistics. The
    segmentation summary carries the reading it applied (heading depth, preface, special lines),
    because two Pk numbers over the same release only compare when they were read the same way; a
    request the release's format cannot honour is reported as not applied."""
    loaded = load_anchor(name, kind, limit=limit, max_level=max_level, drop_preface=drop_preface,
                         drop_special_lines=drop_special_lines, split=split)
    anchor = ANCHORS[name]
    if loaded and isinstance(loaded[0], RetrievalItem):
        kinds: dict[str, int] = {}
        for item in loaded:
            kinds[item.kind or "unknown"] = kinds.get(item.kind or "unknown", 0) + 1
        units = [len(i.units()) for i in loaded]
        return {"anchor": name, "kind": "retrieval", "n": len(loaded), "by_question_type": kinds,
                "mean_evidence_units": round(sum(units) / len(units), 3),
                "set_valued": sum(1 for i in loaded if i.all_pages), "citation": anchor.citation}
    segs = [d.segments for d in loaded]
    lens = [len(d.units) for d in loaded]
    return {"anchor": name, "kind": "segmentation", "n": len(loaded), "split": split,
            "max_level": max_level if name in _WIKIPEDIA_FORMAT else None,
            "drop_preface": bool(drop_preface and name in _WIKIPEDIA_FORMAT),
            "drop_special_lines": bool(drop_special_lines and name in _WIKIPEDIA_FORMAT),
            "mean_segments": round(sum(segs) / len(segs), 3),
            "mean_units": round(sum(lens) / len(lens), 3),
            "mean_units_per_segment": round(sum(lens) / sum(segs), 3), "citation": anchor.citation}
