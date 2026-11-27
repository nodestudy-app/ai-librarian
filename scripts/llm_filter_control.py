"""Two controls for the consistency filter and the writer (decision 0010).

A filter that keeps every question it sees is either looking at a writer that carries every fact or
is not filtering. Both controls ask each kept factual question of an LLM corpus again, with a page
that is NOT one of its expected pages, the first one found in the same document or else in the next:

  --mode other-topic  a page of another topic. The only right outcome is a rejection, so the share
                      still accepted is the filter's false-acceptance rate.
  --mode same-topic   a page of the same topic whose section does not declare the fact. An accept
                      here means a second page answers the question, so `expect_pages` is short by
                      one: the leak the writer's "no other proposition" rule exists to prevent.

    python scripts/llm_filter_control.py <corpus dir> --mode other-topic --filter-model <model>
        [--filter-base-url URL] [--filter-key-env VAR] [--filter-effort E] [--token-field max_tokens]
        [--cache PATH]

It writes `control_<mode>.json` beside `filter_report.json` and prints the summary.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path

from ai_librarian.experiment.llm_writer import ChatModel, _judge
from ai_librarian.retrieval.cache import DiskCache


def _pages(markdown: str) -> list[tuple[str, str]]:
    parts = re.split(r"^## (.+)$", markdown, flags=re.M)
    return [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("corpus")
    ap.add_argument("--mode", choices=("other-topic", "same-topic"), default="other-topic")
    ap.add_argument("--filter-model", required=True)
    ap.add_argument("--filter-base-url")
    ap.add_argument("--filter-key-env", default="OPENAI_API_KEY")
    ap.add_argument("--filter-effort")
    ap.add_argument("--token-field", default="max_completion_tokens")
    ap.add_argument("--cache", default="runs/cache/corpus.sqlite3")
    a = ap.parse_args(argv)
    root = Path(a.corpus)
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    report = json.loads((root / "filter_report.json").read_text(encoding="utf-8"))
    chat = ChatModel(a.filter_model, base_url=a.filter_base_url, api_key_env=a.filter_key_env,
                     token_field=a.token_field, effort=a.filter_effort, cache=DiskCache(a.cache))
    docs = []                                   # [(doc id, [(topic, fact texts, title, text)])] in manifest order
    for doc in manifest["docs"]:
        doc_id = doc["file"].removesuffix(".md")
        skeleton = json.loads((root / "skeletons" / f"{doc_id}.json").read_text(encoding="utf-8"))
        pages = _pages((root / "docs" / doc["file"]).read_text(encoding="utf-8"))
        docs.append((doc_id, [(s["topic"], {f["text"] for f in s["facts"]}, title, text)
                              for s, (title, text) in zip(skeleton["sections"], pages)]))
    order = [d for d, _ in docs]

    def eligible(item, doc_id, k, topic, facts) -> bool:
        if (doc_id, k) in {(item["id"].split(":")[0], p) for p in item["pages"]}:
            return False
        if a.mode == "other-topic":
            return topic != item["topic"]
        return topic == item["topic"] and item["fact"] not in facts   # the fact may recur on a later page

    rows = []
    for item in report["items"]:
        if item["kind"] != "factual" or not item["accepted"]:
            continue
        start = order.index(item["id"].split(":")[0])
        wrong = next(((d, k) for d, pages in docs[start:] + docs[:start]
                      for k, (topic, facts, _, _) in enumerate(pages, 1) if eligible(item, d, k, topic, facts)), None)
        if wrong is None:
            continue
        doc_id, k = wrong
        topic, _, title, text = dict(docs)[doc_id][k - 1]
        answer, verdict = _judge(chat, f"## {title}\n\n{text}", item["question"], item["fact"])
        rows.append({"id": item["id"], "topic": item["topic"], "wrong_page": f"{doc_id}#{k}", "wrong_topic": topic,
                     "question": item["question"], "answer": answer, "verdict": verdict})
    verdicts = Counter(r["verdict"] for r in rows)
    summary = {"corpus": str(root), "mode": a.mode, "filter_model": chat.name, "questions": len(rows),
               "accepted_on_another_page": verdicts.get("ACCEPT", 0),
               "rate": round(verdicts.get("ACCEPT", 0) / len(rows), 4) if rows else None,
               "verdicts": dict(sorted(verdicts.items())), "usage": dict(sorted(chat.usage.items()))}
    (root / f"control_{a.mode}.json").write_text(json.dumps({**summary, "items": rows}, ensure_ascii=False, indent=1),
                                                 encoding="utf-8")
    print(json.dumps(summary, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
