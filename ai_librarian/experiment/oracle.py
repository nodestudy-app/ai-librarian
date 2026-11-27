"""The oracle: the slicing a perfect librarian would produce, known by construction.

Because the writer renders one skeleton section per page and every section carries one topic, the
ideal micro-documents ARE the sections, and the boundary label of a sentence is "first sentence of
a section whose topic differs from the previous section's". In the dense regime every section
boundary is a topic boundary; in the shallow regime (one topic per document) there are none, which
is the right answer, not a degenerate case: a segmenter that cuts a one-topic document is wrong.
"""

from __future__ import annotations

from dataclasses import dataclass

from .synthetic import Document


@dataclass(frozen=True)
class MicroDocument:
    id: str
    topic: str
    title: str
    text: str
    fact_ids: tuple[str, ...]
    pages: tuple[int, ...]


def oracle_micro_documents(doc: Document) -> list[MicroDocument]:
    """Adjacent same-topic sections merge into one micro-document (a topic that continues across
    a page break is one unit); a topic change opens a new one."""
    out: list[MicroDocument] = []
    current = None
    # strict: the writer renders one section per page, and a plain zip would drop the tail of the longer
    # side without a word, which turns a corrupt document into a shorter one with no error to find it by.
    for page, section in zip(doc.pages, doc.skeleton.sections, strict=True):
        if current is not None and current["topic"] == section.topic:
            current["text"].append(page.text)
            current["facts"].extend(f.id for f in section.facts)
            current["pages"].append(page.number)
            continue
        if current is not None:
            out.append(_close(current))
        current = {"id": section.id, "topic": section.topic, "title": section.title,
                   "text": [page.text], "facts": [f.id for f in section.facts], "pages": [page.number]}
    if current is not None:
        out.append(_close(current))
    return out


def _close(c: dict) -> MicroDocument:
    return MicroDocument(id=c["id"], topic=c["topic"], title=c["title"], text=" ".join(c["text"]),
                         fact_ids=tuple(c["facts"]), pages=tuple(c["pages"]))


def boundary_labels(doc: Document) -> list[int]:
    """One label per SENTENCE BOUNDARY (len(sentences) - 1 labels): 1 where a new topic starts.

    This is the S1 supervision signal exactly: Koshorek et al. (2018) frame segmentation as a
    binary decision per candidate boundary, and here the decision is read off the skeleton.
    """
    labels: list[int] = []
    prev_topic = None
    for page, section in zip(doc.pages, doc.skeleton.sections, strict=True):     # see oracle_micro_documents
        for j, _ in enumerate(page.sentences):
            if page.number == 1 and j == 0:
                prev_topic = section.topic
                continue                     # no boundary BEFORE the first sentence
            is_topic_start = j == 0 and section.topic != prev_topic
            labels.append(1 if is_topic_start else 0)
        prev_topic = section.topic
    return labels
