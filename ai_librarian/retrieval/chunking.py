"""Ingestion: a markdown document becomes pages, and each page becomes fixed character chunks.

The rules are the deployed system's, reimplemented here and pinned to its output by
`tests/test_retrieval_parity.py`:

  pages     one page per ATX heading of any level (a `#` line inside a fenced code block is code,
            not a heading), the heading line kept in its page; empty blocks are skipped and pages
            are numbered contiguously from 1. A document with no heading is one page.
  cleaning  characters with no glyph (Unicode Cf, Co) are dropped, C0/C1 control characters other
            than newline, carriage return and tab become U+FFFD, a form feed becomes a newline, and a
            base64 data URI is replaced by a short placeholder. The product also repairs two
            artefacts of PDF text layers (TeX spacing accents, one-glyph superscript runs); the
            research ingests text, never PDFs, so neither applies here.
  chunks    recursive character splitting with the separators paragraph, line, sentence end
            (". ", "? ", "! ", "; "), word, character; 2000 characters with 300 of overlap. The
            algorithm is LangChain's RecursiveCharacterTextSplitter (langchain-text-splitters
            1.1.2, MIT licence) with `keep_separator=True` and `strip_whitespace=True`, which is
            what the product calls, rewritten here so the package keeps no dependency.
  order     each chunk carries its running index inside its document (`chunk_seq`) and a parent id
            per page, which the advanced post-pass reads.

Contextual chunks (arm D) are composed here too: the context is a single line put in front of the
chunk with a fixed separator, embedded and BM25-indexed, and never served (`served_text`).
"""

from __future__ import annotations

import re
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from typing import Callable, Sequence

from .config import RetrievalConfig

SEPARATORS = ("\n\n", "\n", ". ", "? ", "! ", "; ", " ", "")
CONTEXT_SEPARATOR = "\n\n---\n"

_HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$")
_FENCE_RE = re.compile(r"^\s{0,3}(`{3,}|~{3,})")
_DATA_URI_RE = re.compile(r"data:([\w.+-]+/[\w.+-]+)(?:;[\w.+-]+=[\w.+-]+)*;base64,[A-Za-z0-9+/=]{64,}")
_INVISIBLE = ("Cf", "Co")
_CONTROLS = {**{code: "�" for code in [*range(0x00, 0x20), 0x7F, *range(0x80, 0xA0)]
                if chr(code) not in "\n\r\t"},
             0x0C: "\n"}


@dataclass(frozen=True)
class Page:
    file: str
    page: int
    text: str
    section: str | None = None


@dataclass
class Chunk:
    file: str
    page: int
    text: str                       # the chunk as split: what a citation shows
    document_id: str
    chunk_seq: int
    section: str | None = None
    context: str | None = None      # arm D: the situating line, when one was written
    indexed: str = ""               # what is embedded and BM25-indexed
    served: str = ""                # what retrieval returns
    _extra: dict = field(default_factory=dict, repr=False)

    @property
    def parent_id(self) -> str:
        return f"{self.document_id}:p{self.page}"


def decode_text(data: bytes) -> str:
    """Bytes of a text file as the product decodes an upload: UTF-16 with a BOM, else UTF-8 with an
    optional BOM, else Windows-1252."""
    if (data[:2] == b"\xff\xfe" and data[2:4] != b"\x00\x00") or data[:2] == b"\xfe\xff":
        return data.decode("utf-16")
    try:
        return data.decode("utf-8-sig")
    except UnicodeDecodeError:
        return data.decode("cp1252", errors="replace")


def omit_inlined_data(text: str) -> str:
    return _DATA_URI_RE.sub(lambda m: f"[{m.group(1)} data omitted]", text)


def sanitize(text: str) -> str:
    if not text:
        return text
    text = "".join(c for c in text if unicodedata.category(c) not in _INVISIBLE)
    return text.translate(_CONTROLS)


def split_sections(raw: str) -> list[tuple[str | None, str]]:
    """(heading, body) per ATX heading, fence-aware; the heading line stays in its body."""
    sections: list[tuple[str | None, str]] = []
    heading: str | None = None
    body: list[str] = []
    in_fence, fence_char, fence_len = False, "", 0
    for line in raw.splitlines():
        fm = _FENCE_RE.match(line)
        if fm:
            run = fm.group(1)
            if not in_fence:
                in_fence, fence_char, fence_len = True, run[0], len(run)
                body.append(line)
                continue
            if run[0] == fence_char and len(run) >= fence_len:
                in_fence = False
                body.append(line)
                continue
        m = _HEADING_RE.match(line) if not in_fence else None
        if m:
            if body:
                sections.append((heading, "\n".join(body)))
            heading = m.group(1).strip()
            body = [line]
        else:
            body.append(line)
    if body:
        sections.append((heading, "\n".join(body)))
    return sections or [(None, raw)]


def read_markdown(file: str, text: str) -> list[Page]:
    """Pages of one markdown document. A leading byte-order mark is dropped, as decoding the file
    with `decode_text` would, so a first heading after one is still a heading."""
    pages: list[Page] = []
    for heading, body in split_sections(omit_inlined_data(text.removeprefix("\ufeff"))):
        body = (body or "").strip()
        if body:
            pages.append(Page(file=file, page=len(pages) + 1, text=body, section=heading))
    return pages


class RecursiveSplitter:
    """Recursive character splitting, separator kept at the start of the piece that follows it."""

    def __init__(self, chunk_size: int, chunk_overlap: int, separators: Sequence[str] = SEPARATORS):
        if chunk_size <= 0 or chunk_overlap < 0 or chunk_overlap > chunk_size:
            raise ValueError(f"invalid chunking {chunk_size}/{chunk_overlap}")
        self.size, self.overlap, self.separators = chunk_size, chunk_overlap, list(separators)

    def split(self, text: str) -> list[str]:
        return self._split(text, self.separators)

    @staticmethod
    def _pieces(text: str, separator: str) -> list[str]:
        if not separator:
            return [c for c in text if c]
        parts = re.split(f"({re.escape(separator)})", text)
        pieces = [parts[0]] + [parts[i] + parts[i + 1] for i in range(1, len(parts) - 1, 2)]
        return [p for p in pieces if p]

    def _split(self, text: str, separators: list[str]) -> list[str]:
        separator, rest = separators[-1], []
        for i, s in enumerate(separators):
            if not s:
                separator = s
                break
            if s in text:
                separator, rest = s, separators[i + 1:]
                break
        out: list[str] = []
        small: list[str] = []
        for piece in self._pieces(text, separator):
            if len(piece) < self.size:
                small.append(piece)
                continue
            if small:
                out.extend(self._merge(small))
                small = []
            out.extend(self._split(piece, rest) if rest else [piece])
        if small:
            out.extend(self._merge(small))
        return out

    def _merge(self, pieces: list[str]) -> list[str]:
        """Greedy packing up to `size`; on overflow the window slides, keeping at most `overlap`
        characters of trailing pieces as the start of the next chunk."""
        docs: list[str] = []
        current: list[str] = []
        total = 0
        for piece in pieces:
            n = len(piece)
            if total + n > self.size:
                if current:
                    joined = "".join(current).strip()
                    if joined:
                        docs.append(joined)
                    while total > self.overlap or (total + n > self.size and total > 0):
                        total -= len(current[0])
                        current = current[1:]
            current.append(piece)
            total += n
        joined = "".join(current).strip()
        if joined:
            docs.append(joined)
        return docs


def compose_indexed(original: str, context: str | None, max_chars: int) -> str:
    ctx = " ".join(str(context).split()) if context and str(context).strip() else ""
    prefix = ctx[:max_chars].rstrip()
    return f"{prefix}{CONTEXT_SEPARATOR}{original}" if prefix else original


def served_text(indexed: str, max_chars: int) -> str:
    """The text retrieval returns: a one-line head of at most `max_chars` before the context
    separator is taken for a generated context and removed. The product applies this rule to every
    chunk it serves, contextualised or not, so an ordinary one-line paragraph followed by a markdown
    rule loses that line there too; it is reproduced rather than corrected, because it is part of
    what the product's arms measure."""
    head, sep, tail = indexed.partition(CONTEXT_SEPARATOR)
    return tail if sep and len(head) <= max_chars and "\n" not in head else indexed


#: (document text, chunk text) -> the situating context, or None when none could be written.
Contextualize = Callable[[str, str], "str | None"]


def chunk_document(pages: Sequence[Page], cfg: RetrievalConfig, *, document_id: str | None = None,
                   contextualize: Contextualize | None = None, workers: int = 8) -> list[Chunk]:
    """One document's pages into chunks, stamped and (under `cfg.contextual`) contextualised. The
    unit is ONE document on purpose: the context model is shown this document and no other, and the
    per-document chunk ceiling counts this document's chunks."""
    if not pages:
        return []
    doc_id = document_id or pages[0].file
    splitter = RecursiveSplitter(cfg.chunk_size, cfg.chunk_overlap)
    clean = [Page(p.file, p.page, sanitize(p.text), p.section) for p in pages]
    chunks: list[Chunk] = []
    for page in clean:
        for piece in splitter.split(page.text):
            chunks.append(Chunk(file=page.file, page=page.page, text=piece, document_id=doc_id,
                                chunk_seq=len(chunks), section=page.section))
    if cfg.contextual and contextualize is not None and len(chunks) <= cfg.context_max_chunks_per_doc:
        whole = "\n\n".join(p.text for p in clean)[:cfg.context_doc_chars]
        with ThreadPoolExecutor(max_workers=max(1, min(workers, len(chunks)))) as pool:
            contexts = list(pool.map(lambda c: contextualize(whole, c.text), chunks))
        for chunk, ctx in zip(chunks, contexts):
            ctx = " ".join(str(ctx or "").split())[:cfg.context_max_chars]
            chunk.context = ctx or None
    for chunk in chunks:
        chunk.indexed = compose_indexed(chunk.text, chunk.context, cfg.context_max_chars)
        chunk.served = served_text(chunk.indexed, cfg.context_max_chars)
    return chunks
