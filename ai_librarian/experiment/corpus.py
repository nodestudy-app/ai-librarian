"""A generated corpus directory read back as `Document`s: the one place that knows how.

`corpus` writes each document's pages to `docs/` as markdown and, next to the skeletons, the units
each page holds (`units/<doc>.json`). Anything that needs the `Document` again (arm B's catalogue, the
satellite's windows and oracle labels) reads it here, so they all see the text the run wrote and not a
re-render of the skeleton.
"""

from __future__ import annotations

import json
from pathlib import Path

from .skeleton import Skeleton
from .synthetic import Document, StoredWriter, TemplateWriter, render_document


def load_corpus_documents(corpus: Path | str) -> list[Document]:
    """The corpus's documents (sorted by file name), with the text the run wrote to `docs/`. The units
    each page holds are read back from `units/`; a corpus that predates them and was written by the
    template writer is re-rendered from its skeletons (the template is a function of the skeleton, and
    byte-identical); any other corpus without `units/` is refused, because re-rendering it with the
    template would hand arm B and the satellite text that is not the text the other arms index."""
    corpus = Path(corpus)
    skeletons = corpus / "skeletons"
    if not skeletons.is_dir():
        raise FileNotFoundError(f"skeletons directory not found under {corpus}")
    manifest_path = corpus / "manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    writer = str(manifest.get("writer") or TemplateWriter.name)
    docs = []
    for sk_path in sorted(skeletons.glob("*.json")):
        sk = Skeleton.from_json(sk_path.read_text(encoding="utf-8"))
        units = corpus / "units" / f"{sk.doc_id}.json"
        if units.exists():
            page_writer = StoredWriter(json.loads(units.read_text(encoding="utf-8")), writer)
        elif writer.startswith("template"):
            page_writer = TemplateWriter()
        else:
            raise ValueError(f"{corpus.name} was written by {writer}, whose pages cannot be re-rendered from the "
                             f"skeleton, and it has no units/ for {sk.doc_id}: generate it again with the current "
                             f"`corpus` command")
        docs.append(render_document(sk, page_writer))
    return docs
