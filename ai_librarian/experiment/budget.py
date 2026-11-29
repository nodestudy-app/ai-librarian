"""Arm C, the budget control: fixed chunking whose top_k is chosen so the generator sees the SAME
number of tokens arm B sent. Separates the structure of the retrieval unit from mere compression."""

from __future__ import annotations

import re
from typing import Sequence


def match_budget(b_tokens: int, chunk_tokens: list[int], *, minimum_k: int = 0) -> int:
    """The largest k whose first k chunks (in retrieval order) fit inside B's token budget. Zero when not even the
    first fits: the control never sends more than B did, which is what makes it a control (decision 0016; a floor of
    one chunk let F under S0 send 64 tokens against B's 58). `minimum_k` keeps the old floor for a caller that asks.
    Deterministic; ties never arise because k is an integer. Raises when B sent nothing."""
    if b_tokens <= 0:
        raise ValueError("arm B sent zero tokens; there is no budget to match")
    total, k = 0, 0
    for t in chunk_tokens:
        if total + t > b_tokens:
            break
        total += t
        k += 1
    return max(k, minimum_k)


def approx_tokens(text: str) -> int:
    """A cheap, deterministic token proxy (whitespace words x 1.3, the usual pt/en ratio) for
    budget matching when the real tokenizer is not the point. Reports are computed with the
    generator's own tokenizer; this is for arm configuration only."""
    return int(len(text.split()) * 1.3 + 0.5)


EXACT_MODES = ("truncate", "fill")


def exact_budget(b_tokens: int, passages: Sequence[dict], mode: str) -> list[dict]:
    """The passages C or F send when they complete B's budget as closely as they can without passing it.

    First the longest prefix that fits, as `match_budget`. Then the rest of the budget, which is what the default
    leaves unused: `truncate` cuts the next chunk at the last word that still fits (its text is a prefix of the
    chunk's, `truncated` is True on it and `tokens` is its own count); `fill` instead walks the following chunks in
    rank order and adds each one that fits whole, so the rank order of what is sent is kept and nothing is cut.
    The tokens are `approx_tokens` of the text, the count `match_budget` is fed, so the total is never above
    `b_tokens`. Each returned passage is a copy; the input is not changed."""
    if mode not in EXACT_MODES:
        raise ValueError(f"exact budget mode must be one of {EXACT_MODES}, got {mode!r}")
    if b_tokens <= 0:
        raise ValueError("arm B sent zero tokens; there is no budget to match")
    sizes = [approx_tokens(p.get("text") or "") for p in passages]
    k = match_budget(b_tokens, sizes)
    out = [dict(p, tokens=sizes[i]) for i, p in enumerate(passages[:k])]
    left = b_tokens - sum(sizes[:k])
    if left <= 0 or k >= len(passages):
        return out
    if mode == "fill":
        for p, t in zip(passages[k + 1:], sizes[k + 1:]):
            if 0 < t <= left:
                out.append(dict(p, tokens=t))
                left -= t
        return out
    text = passages[k].get("text") or ""
    ends = [m.end() for m in re.finditer(r"\S+", text)]
    fit = 0
    while fit < len(ends) and approx_tokens(text[:ends[fit]]) <= left:
        fit += 1
    if fit:
        cut = text[:ends[fit - 1]]
        out.append(dict(passages[k], text=cut, tokens=approx_tokens(cut), truncated=True))
    return out
