"""Which multi-hop questions of a corpus have more than one correct answer.

    python scripts/multi_hop_labels.py CORPUS [--out report.json]

A template multi-hop question names two topics ("Relate A and B in the document") and expects the two ADJACENT pages
it was derived from. When the document carries either topic on another page, that page answers the question just as
well, and a retriever that returns it is scored as a miss: the label is one of several correct answers, so the
multi-hop rows of a report are a lower bound and not a clean measure. The factual questions do not have the problem,
because `generate_skeleton` draws each fact once per document and a factual question names its own fact.

`derive_questions` now asks a multi-hop question only when both topics sit on no other page (the `unique-topics` rule, the
corpus command's default), so a corpus made under it reports zero here; one made under `adjacent`, the rule of the first
corpus, reports the share above. Run it on any corpus before reading its multi-hop rows.

This reads a corpus directory (`questions.jsonl` and `skeletons/`, the shape `corpus` and `export_anchor_corpus`
write), counts the multi-hop questions with a competing page and the unordered topic pairs a document asks twice, and
needs no model and no network.
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Mapping, Sequence


def competing_pages(topics: Sequence[str], expect_pages: Sequence[int]) -> list[int]:
    """The 1-based pages that carry a topic the question names but are not among the expected ones.
    `topics[i]` is the topic of page `i + 1`."""
    named = {topics[p - 1] for p in expect_pages}
    return [i + 1 for i, t in enumerate(topics) if t in named and (i + 1) not in set(expect_pages)]


def audit(questions: Sequence[Mapping], topics_by_file: Mapping[str, Sequence[str]]) -> dict:
    """The counts for a corpus: `questions` are the rows of `questions.jsonl`, `topics_by_file` maps a document file to
    the topic of each of its pages in order."""
    multi = [q for q in questions if q.get("kind") == "multi_hop"]
    competing = []
    pairs: Counter = Counter()
    for q in multi:
        topics = topics_by_file[q["expect_file"]]
        pages = [int(p) for p in q["expect_pages"]]
        if competing_pages(topics, pages):
            competing.append(q["id"])
        pairs[(q["expect_file"], frozenset(topics[p - 1] for p in pages))] += 1
    asked_twice = sum(1 for n in pairs.values() if n > 1)
    return {"questions": len(questions), "multi_hop": len(multi), "with_competing_page": len(competing),
            "rate": round(len(competing) / len(multi), 4) if multi else None,
            "topic_pairs_asked_twice_in_a_document": asked_twice,
            "factual": sum(1 for q in questions if q.get("kind") == "factual")}


def load(corpus: Path) -> tuple[list[dict], dict[str, list[str]]]:
    questions = [json.loads(line) for line in (corpus / "questions.jsonl").read_text(encoding="utf-8").splitlines()
                 if line.strip()]
    topics: dict[str, list[str]] = {}
    for path in sorted((corpus / "skeletons").glob("*.json")):
        sections = json.loads(path.read_text(encoding="utf-8"))["sections"]
        topics[f"{path.stem}.md"] = [s["topic"] for s in sections]
    missing = {q["expect_file"] for q in questions if q.get("kind") == "multi_hop"} - set(topics)
    if missing:
        raise ValueError(f"{corpus}: no skeleton for {sorted(missing)[:3]}; this is not a corpus directory")
    return questions, topics


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus", type=Path)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)
    report = audit(*load(a.corpus))
    print(json.dumps(report))
    if a.out:
        a.out.write_text(json.dumps(report, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
