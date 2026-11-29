"""A corpus without structural markup, for item 2b.3 (B against F on text that does not announce its structure).

    python scripts/strip_markup.py runs/agy-v2-full/agy-hydrogen-codex/20260915/filter/pt runs/2b3/nomarkup/pt

Copies a corpus directory (`docs/`, `skeletons/`, `units/`, `questions.jsonl`, `oracle_labels.json`, `manifest.json`)
and takes the markdown structure out of the text, keeping the words, the questions, the oracle's page for every
sentence and so every metric that reads pages. Removed, and counted in the manifest:

  heading      a `#`..`######` marker at the start of a line, and the TITLE of every page (the skeleton's section title,
               which B's catalogue line and F's chunks both carry as `## <title>`): the title text is replaced by a
               constant that says nothing, `--sentinel` (default `§`), so both arms keep their line and count the
               same tokens;
  table        the pipes and the separator row of a table unit: the cells of a row stay, joined with `; `, one line
               per row;
  item         the `-`, `*`, `+`, `1.` or `1)` that opens a list item;
  emphasis     `**x**`, `__x__`, `*x*`, `_x_`, `~~x~~` and inline `` `x` `` become `x`;
  link         `[text](url)` becomes `text` (an image `![alt](url)` becomes `alt`);
  quote        the `>` that opens a quoted line.

Left alone, and counted as `kept`: LaTeX (`$..$`, `$$..$$`, `\\[..\\]`, `\\(..\\)`), because it is the content of a
fact and not the layout of a page, and every display-equation unit. Nothing is rewritten that is not markup: a corpus
with no markup (the template corpus) comes out with the same units.

How F reads the result (the question the roadmap asks). F's page is a heading of the markdown (`read_markdown`, decision
0009): with no heading line a document is ONE page, and then the page metrics are not defined for F. So the default
`--boundary sentinel` writes a heading line that carries no text, `## §`, at the start of each page, and F finds the
page there. That boundary is the one the oracle scores against (the writer's section), so in this condition F is given
its pages for free, as it is in the marked corpus; what it loses is the title text and the layout. B never reads
`docs/`: it reads `units/`, which have no heading, and the title of its catalogue line comes from the skeleton, which this
script also neutralises. So the comparison is fair in what it removes (the same words go from both arms) and generous
to F in what it keeps (the page boundary): a B that matches or beats F here does so against an F that has oracle pages,
which no real unmarked text gives. `--boundary none` does not write the marker: one page per document, which is what F
would see in text with no structure at all, and then F's page metrics are meaningless (every expected page is read
against page 1); it is for a file-level reading only.

The manifest gets a `markup_stripped` block: what was removed (counts by kind, units changed, characters before and
after), the boundary mode, the sentinel, a hash of the source documents and one of the result. The oracle labels are
recomputed from the stripped units (the same count of boundaries, checked); a page that would be left with no unit is an
error, never a silent drop. Nothing calls a model or an API.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from ai_librarian.experiment.corpus import load_corpus_documents  # noqa: E402
from ai_librarian.experiment.oracle import boundary_labels  # noqa: E402
from ai_librarian.experiment.synthetic import join_units, unit_kind  # noqa: E402

SCHEMA = 1
SENTINEL = "§"
BOUNDARIES = ("sentinel", "none")
KINDS = ("heading", "table_row", "table_separator", "item", "emphasis", "code", "link", "quote")
#: files `strip_corpus` rewrites; everything else a corpus holds is copied as it is, except the budget files of a run.
REWRITTEN = ("docs", "units", "skeletons", "oracle_labels.json", "manifest.json")
_SKIP = ("budget_",)

_HEADING = re.compile(r"^(\s{0,3})#{1,6}[ \t]+")
_HEADING_ONLY = re.compile(r"^(\s{0,3})#{1,6}\s*$")
_ITEM = re.compile(r"^(\s*)(?:[-*+]|\d+[.)])[ \t]+")
_QUOTE = re.compile(r"^(\s{0,3})>[ \t]?")
_SEPARATOR = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)*\|?\s*$")
_MATH = re.compile(r"\$\$.+?\$\$|\\\[.+?\\\]|\\\(.+?\\\)|(?<![\\$])\$(?!\s)[^$\n]+?(?<!\s)\$(?!\d)", re.S)
_CODE = re.compile(r"(`+)(?!`)(.+?)(?<!`)\1(?!`)")
_IMAGE = re.compile(r"!\[([^\]]*)\]\([^)\s]*(?:\s+\"[^\"]*\")?\)")
_LINK = re.compile(r"\[([^\]]+)\]\([^)\s]*(?:\s+\"[^\"]*\")?\)")
_BOLD_ITALIC = re.compile(r"(?<![\w*])\*{3}(?!\s)(.+?)(?<!\s)\*{3}(?![\w*])|(?<![\w_])_{3}(?!\s)(.+?)(?<!\s)_{3}(?![\w_])")
_BOLD = re.compile(r"(?<![\w*])\*{2}(?!\s)(.+?)(?<!\s)\*{2}(?![\w*])|(?<![\w_])_{2}(?!\s)(.+?)(?<!\s)_{2}(?![\w_])")
_ITALIC = re.compile(r"(?<![\w*])\*(?![\s*])([^*\n]+?)(?<![\s*])\*(?![\w*])|(?<![\w_])_(?![\s_])([^_\n]+?)(?<![\s_])_(?![\w_])")
_STRIKE = re.compile(r"(?<!~)~~(?!\s)(.+?)(?<!\s)~~(?!~)")
_SPACES = re.compile(r"[ \t]{2,}")
_PH = "{}"
_PH_RE = re.compile("(\\d+)")


def _new_counts() -> dict:
    return {k: 0 for k in KINDS} | {"math_kept": 0, "equation_units_kept": 0}


def _mask_math(text: str, store: list[str]) -> str:
    def hold(m):
        store.append(m.group(0))
        return _PH.format(len(store) - 1)
    return _MATH.sub(hold, text)


def _unmask(text: str, store: list[str]) -> str:
    return _PH_RE.sub(lambda m: store[int(m.group(1))], text)


def _inline(text: str, counts: dict) -> str:
    """Emphasis, code and links of one line of text (math already masked)."""
    def sub(pattern, text, key):
        text, n = pattern.subn(lambda m: next(g for g in m.groups() if g is not None), text)
        counts[key] += n
        return text
    for _ in range(3):                        # nested: **bold _and italic_**
        before = text
        text = sub(_IMAGE, text, "link")
        text = sub(_LINK, text, "link")
        text = _CODE.sub(lambda m: (counts.__setitem__("code", counts["code"] + 1), m.group(2))[1], text)
        text = sub(_BOLD_ITALIC, text, "emphasis")
        text = sub(_BOLD, text, "emphasis")
        text = sub(_ITALIC, text, "emphasis")
        text = sub(_STRIKE, text, "emphasis")
        if text == before:
            break
    return text


def _cells(row: str) -> list[str]:
    """The cells of one table row, `\\|` kept as a literal pipe (math is masked before this)."""
    row = row.strip()
    row = row[1:] if row.startswith("|") else row
    row = row[:-1] if row.endswith("|") and not row.endswith("\\|") else row
    return [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", row)]


def strip_unit(unit: str, counts: dict | None = None) -> str:
    """One unit of a page without its markdown. Returns the unit itself when there is none to take out."""
    counts = counts if counts is not None else _new_counts()
    kind = unit_kind(unit)
    if kind == "equation":
        counts["equation_units_kept"] += 1
        return unit
    store: list[str] = []
    masked = _mask_math(unit, store)
    counts["math_kept"] += len(store)
    lines = []
    for line in masked.split("\n"):
        if kind == "table":
            if _SEPARATOR.match(line):
                counts["table_separator"] += 1
                continue
            cells = [_inline(c, counts) for c in _cells(line)]
            counts["table_row"] += 1
            line = "; ".join(c for c in cells if c)
        else:
            if _HEADING_ONLY.match(line):
                counts["heading"] += 1
                continue
            for pattern, key in ((_HEADING, "heading"), (_QUOTE, "quote"), (_ITEM, "item")):
                if pattern is _ITEM and kind != "item":
                    continue
                line, n = pattern.subn(r"\1", line, count=1)
                counts[key] += n
            line = _inline(line, counts)
        lines.append(line)
    out = "\n".join(lines)
    out = _unmask(out, store)
    if out != unit:
        out = _SPACES.sub(" ", out).strip()
    return out


def _sha(paths) -> str:
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(p.name.encode("utf-8") + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def source_sha256(corpus: Path) -> str:
    """The hash `markup_stripped.source_sha256` records: the documents, the units and the skeletons of the source."""
    corpus = Path(corpus)
    return _sha([*(corpus / "docs").glob("*.md"), *(corpus / "units").glob("*.json"),
                 *(corpus / "skeletons").glob("*.json")])


def strip_corpus(src: Path | str, dst: Path | str, *, boundary: str = "sentinel", sentinel: str = SENTINEL,
                 force: bool = False) -> dict:
    """Write the stripped copy of `src` to `dst` and return the `markup_stripped` record. Refuses an existing `dst`
    unless `force`. A corpus without `units/` (the template corpus of an older run) is read through
    `load_corpus_documents` and its units are written, so the copy always has them."""
    src, dst = Path(src), Path(dst)
    if boundary not in BOUNDARIES:
        raise ValueError(f"--boundary is one of {BOUNDARIES}, not {boundary!r}")
    if not sentinel.strip():
        raise ValueError("the sentinel has to be a non-blank text, or F reads no heading at all")
    if not (src / "docs").is_dir() or not (src / "skeletons").is_dir():
        raise FileNotFoundError(f"{src} is not a corpus directory (docs/ and skeletons/ expected)")
    if dst.exists() and any(dst.iterdir()):
        if not force:
            raise FileExistsError(f"{dst} exists; pass --force to rewrite it")
        shutil.rmtree(dst)
    docs = load_corpus_documents(src)
    manifest = json.loads((src / "manifest.json").read_text(encoding="utf-8")) if (src / "manifest.json").exists() else {}
    counts = _new_counts()
    changed = dropped = 0
    chars_before = chars_after = 0
    stripped = {}
    for d in docs:
        sections = {}
        for page in d.pages:
            new = []
            for u in page.sentences:
                s = strip_unit(u, counts)
                chars_before += len(u)
                if s != u:
                    changed += 1
                if not s.strip():
                    dropped += 1
                    continue
                chars_after += len(s)
                new.append(s)
            if not new:
                raise ValueError(f"{d.file} page {page.number} has no text left once its markup is out")
            sections[page.section_id] = new
        stripped[d.skeleton.doc_id] = sections
    tmp = dst.with_name(dst.name + f".tmp{os.getpid()}")
    if tmp.exists():
        shutil.rmtree(tmp)
    try:
        for item in sorted(src.iterdir()):
            if item.name in REWRITTEN or item.name.startswith(_SKIP):
                continue
            if item.is_dir():
                shutil.copytree(item, tmp / item.name)
            else:
                tmp.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(item, tmp / item.name)
        for sub in ("docs", "units", "skeletons"):
            (tmp / sub).mkdir(parents=True, exist_ok=True)
        title = sentinel if boundary == "sentinel" else ""
        if (src / "manifest.json").exists():          # load_corpus_documents reads the writer's name from it
            shutil.copyfile(src / "manifest.json", tmp / "manifest.json")
        for sk_path in sorted((src / "skeletons").glob("*.json")):
            sk = json.loads(sk_path.read_text(encoding="utf-8"))
            for s in sk["sections"]:
                s["title"] = title
            (tmp / "skeletons" / sk_path.name).write_text(json.dumps(sk, ensure_ascii=False, indent=1), encoding="utf-8")
        for doc_id, sections in stripped.items():
            (tmp / "units" / f"{doc_id}.json").write_text(json.dumps(sections, ensure_ascii=False, indent=0), encoding="utf-8")
        new_docs = load_corpus_documents(tmp)
        labels = {}
        for d_old, d in zip(docs, new_docs, strict=True):
            labels[d.file] = boundary_labels(d)
            if sum(labels[d.file]) != sum(boundary_labels(d_old)):
                raise ValueError(f"{d.file}: the oracle's boundaries changed ({sum(boundary_labels(d_old))} to {sum(labels[d.file])})")
            if boundary == "sentinel":
                text = d.markdown()
            else:
                text = "\n\n".join(p.text for p in d.pages) + "\n"
            (tmp / "docs" / d.file).write_text(text, encoding="utf-8")
        (tmp / "oracle_labels.json").write_text(json.dumps(labels, indent=0), encoding="utf-8")
        sentences = {d.file: len(d.sentences) for d in new_docs}
        for entry in manifest.get("docs", []):
            if entry.get("file") in sentences:
                entry["sentences"] = sentences[entry["file"]]
        record = {"schema": SCHEMA, "tool": "scripts/strip_markup.py", "boundary": boundary,
                  "sentinel": sentinel if boundary == "sentinel" else None,
                  "source": src.name, "source_sha256": source_sha256(src),
                  "removed": {k: counts[k] for k in KINDS},
                  "kept": {"math_spans": counts["math_kept"], "equation_units": counts["equation_units_kept"]},
                  "units": {"total": sum(len(u) for s in stripped.values() for u in s.values()), "changed": changed,
                            "dropped": dropped},
                  "chars": {"before": chars_before, "after": chars_after},
                  "documents": len(new_docs), "pages": sum(len(d.pages) for d in new_docs),
                  "titles_replaced": sum(len(d.pages) for d in new_docs),
                  "f_reads_pages_from": "the sentinel heading, one per page, the oracle's page boundary" if boundary == "sentinel"
                  else "nothing: one page per document (F's page metrics are not defined)"}
        record["result_sha256"] = _sha([*(tmp / "docs").glob("*.md"), *(tmp / "units").glob("*.json"),
                                         *(tmp / "skeletons").glob("*.json")])
        manifest["markup_stripped"] = record
        (tmp / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
        dst.parent.mkdir(parents=True, exist_ok=True)
        if dst.exists() and not any(dst.iterdir()):
            dst.rmdir()                          # Windows will not replace a directory, even an empty one
        try:
            os.replace(tmp, dst)
        except OSError:
            if dst.exists() and any(dst.iterdir()):          # another shard of the same machine got there first
                shutil.rmtree(tmp)
            else:
                raise
    except BaseException:
        shutil.rmtree(tmp, ignore_errors=True)
        raise
    return record


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("src", type=Path, help="the corpus directory to read")
    ap.add_argument("dst", type=Path, help="where the stripped copy goes (must not exist unless --force)")
    ap.add_argument("--boundary", choices=BOUNDARIES, default="sentinel",
                    help="sentinel (default): a text-less heading per page, where F finds its pages; none: one page per document")
    ap.add_argument("--sentinel", default=SENTINEL, help=f"the text of the page heading, default {SENTINEL}")
    ap.add_argument("--force", action="store_true", help="rewrite an existing dst")
    a = ap.parse_args(argv)
    try:
        rec = strip_corpus(a.src, a.dst, boundary=a.boundary, sentinel=a.sentinel, force=a.force)
    except (FileNotFoundError, FileExistsError, ValueError) as exc:
        print(exc, file=sys.stderr)
        return 2
    print(json.dumps({k: rec[k] for k in ("documents", "pages", "removed", "kept", "units", "chars")}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
