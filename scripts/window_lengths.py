"""How many of an anchor's windows the satellite reads whole, and how many it cuts.

    python scripts/window_lengths.py [--anchor qasper] [--limit 40] [--window-size 2] [--out report.json]

`laya.build_sequence` keeps the FIRST tokens of the state that fit the model's input and drops the rest without a word,
so a window of long units (a QASPER paragraph is a hundred tokens or more) can lose the end of its right side, the half the
question is about. This counts that for the same documents, sampling and window size a `satellite eval` reads, using the
Laya tokenizer already in the local hub cache (nothing is downloaded), and prints how many windows overflow the room the
state has and how many lose the right side entirely. A number from an anchor whose windows overflow is read with that
beside it.

The room is the model's `max_len` minus the question's header and options, which `question_header_tokens` measures with
the same tokenizer and the same layout as `build_sequence`.
"""

from __future__ import annotations

import argparse
import json
import statistics
import sys
from pathlib import Path
from typing import Callable, Sequence

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

DEFAULT_QUESTION = "noul_same_en"
MAX_LEN = 1024                  # `max_len` of the Laya checkpoint's rl_agent_config.json (read again by `room`)
SPECIAL = 3                     # [CLS], the [SEP] after the question and the one after the options, as `build_sequence` lays them out


def question_header_tokens(count: Callable[[str], int], qtype: str, instructions: str, options: Sequence[str]) -> int:
    """Tokens the question takes before the state: `<type> question: <instructions>`, each option behind a [MASK]
    marker (cut at 48 tokens), and the three special tokens, the layout of `laya.build_sequence`."""
    return count(f"{qtype} question: {instructions}") + sum(1 + min(48, count(" " + o)) for o in options) + SPECIAL


def room(max_len: int, header: int) -> int:
    """What `build_sequence` leaves the state: the input length minus the question and one closing [SEP]."""
    return max(0, max_len - header - 1)


def overflow(window_lengths: Sequence[tuple[int, int]], room_tokens: int) -> dict:
    """`window_lengths` are (left tokens, right tokens) per window; the boundary mark counts one token. A window
    overflows when the state is longer than the room; it loses its right side when the left side and the mark alone fill it."""
    totals = [left + 1 + right for left, right in window_lengths]
    n = len(totals)
    over = sum(1 for t in totals if t > room_tokens)
    lost = sum(1 for left, _ in window_lengths if left + 1 >= room_tokens)
    return {"windows": n, "room_tokens": room_tokens, "overflow": over, "right_side_lost": lost,
            "overflow_rate": round(over / n, 4) if n else None,
            "median_tokens": statistics.median(totals) if totals else None,
            "p90_tokens": sorted(totals)[int(0.9 * len(totals))] if totals else None}


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--anchor", action="append", help="wiki50, choi or qasper (repeat; default: the three)")
    ap.add_argument("--limit", type=int, default=40, help="documents drawn, as `satellite eval --anchor-limit` does")
    ap.add_argument("--window-size", type=int, default=2)
    ap.add_argument("--sample-seed", type=int, default=20260915)
    ap.add_argument("--question", default=DEFAULT_QUESTION)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args(argv)

    from ai_librarian.eval.anchors import KOSHOREK_MAX_LEVEL, load_anchor
    from ai_librarian.segmenter.dataset import sentence_windows
    from ai_librarian.segmenter.laya import resolve_checkpoint
    from ai_librarian.segmenter.questions import QUESTIONS
    from ai_librarian.segmenter.train import sample_documents
    from transformers import AutoTokenizer

    root = resolve_checkpoint(None, False)
    tok = AutoTokenizer.from_pretrained(str(root / "tokenizer"))
    config = json.loads((root / "rl_agent_config.json").read_text(encoding="utf-8"))

    def count(text: str) -> int:
        return len(tok(text, add_special_tokens=False)["input_ids"])

    q = QUESTIONS[a.question]
    header = question_header_tokens(count, q.qtype, q.instructions, q.options())
    available = room(config["max_len"], header)
    report = {"question": q.id, "max_len": config["max_len"], "header_tokens": header, "anchors": {}}
    for name in a.anchor or ["wiki50", "choi", "qasper"]:
        reading = ({"max_level": KOSHOREK_MAX_LEVEL, "drop_preface": True, "drop_special_lines": True}
                   if name in ("wiki50", "wiki727k") else {})
        docs = load_anchor(name, "segmentation", **reading)
        docs = sample_documents(docs, None if name == "wiki50" else a.limit, a.sample_seed)
        lengths = [(count(" ".join(left)), count(" ".join(right)))
                   for d in docs for left, right in sentence_windows(list(d.units), a.window_size)]
        report["anchors"][name] = {"documents": len(docs), **overflow(lengths, available)}
        print(name, json.dumps(report["anchors"][name]))
    if a.out:
        a.out.write_text(json.dumps(report, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
