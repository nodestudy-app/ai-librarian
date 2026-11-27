"""The loader's Koshorek reading, against a reference model of how their own code reads a file.

NO REAL RELEASE IS ON THIS MACHINE, and the Wiki-727K files may not be redistributed, so the only
way to know that `drop_preface`, `drop_special_lines` and `max_level` do what Table 1 and Table 2
assume is to compare them with the reading they describe. `_reference_read` below is a Python 3
restatement of `wiki_loader.py` in github.com/koomri/text-segmentation as read on 2026-10-04
(`get_scections_from_text`, `get_sections` and `read_wiki_file`, called with `high_granularity=False`
and the defaults `WikipediaDataSet.__getitem__` passes). It is a model of their behaviour, not their
code run, and where it and the repository's loader differ one of the two is wrong.

What it pins: deep headings are deleted before the split, so they never end a section; the first
section is dropped even when it is empty; a sentence with no `\\w+` token once the three special
tokens are removed never reaches the data; and a section that contributes no sentence collapses into
the next boundary. Titles here have no inner period, because their marker pattern stops at the first
period and would leave the rest of such a title in the section as a spurious sentence, a quirk this
loader deliberately does not copy.
"""

import random
import re

import pytest

from ai_librarian.eval.anchors import _parse_marked_document

_SEP = "========"
_SPECIAL = ("***LIST***", "***formula***", "***codice***")


def _pattern(levels=None):
    level = r"\d" if levels is None else f"[{levels[0]}-{levels[1]}]"
    return _SEP + "," + level + r",.*?\."


def _reference_read(raw: str, *, all_levels: bool, drop_preface: bool, drop_special: bool):
    text = raw.strip()
    if not all_levels:
        text = re.sub(_pattern((3, 999)), "", text)
        text = "\n".join(s for s in text.strip().split("\n") if s).strip("\n")
    pieces = re.split(_pattern() if all_levels else _pattern((1, 2)), text)
    sections = [s.strip("\n") for s in pieces if s]
    if drop_preface and sections:
        sections = sections[1:]
    sentences, ends = [], []
    for section in (s for s in sections if s):
        for line in section.split("\n"):
            probe = line
            if drop_special:
                if line == "***LIST***.":
                    continue
                for token in _SPECIAL:
                    probe = probe.replace(token, "")
            if re.findall(r"\w+", probe):
                sentences.append(line)
        if sentences:
            ends.append(len(sentences) - 1)
    labels = [1 if i in set(ends) else 0 for i in range(max(0, len(sentences) - 1))]
    return (None, None) if len(sentences) < 2 else (sentences, labels)


_WORDS = ("alpha", "beta", "gamma", "delta", "epsilon", "zeta")


def _sentence(rng, with_special):
    roll = rng.random()
    if with_special and roll < 0.10:
        return "***LIST***."
    if with_special and roll < 0.16:
        return "***formula***."
    if with_special and roll < 0.19:
        return "***codice***."
    if with_special and roll < 0.22:
        return "."
    if with_special and roll < 0.30:
        return f"{rng.choice(_WORDS)} ***formula*** {rng.choice(_WORDS)}."
    return " ".join(rng.choices(_WORDS, k=rng.randint(1, 5))) + "."


def _document(rng, with_special):
    lines = []
    if rng.random() < 0.2:                                   # text before any marker
        lines += [_sentence(rng, with_special) for _ in range(rng.randint(1, 3))]
    for _ in range(rng.randint(0, 7)):
        level = rng.choice([1, 2, 2, 2, 3, 3, 4])
        lines.append(f"{_SEP},{level},Title {rng.choice(_WORDS)}.")
        lines += [_sentence(rng, with_special) for _ in range(rng.choice([0, 0, 1, 2, 3, 4]))]
        if rng.random() < 0.1:
            lines.append("")
    if lines and rng.random() < 0.3:
        lines.insert(0, "")
    return "\n".join(lines) + "\n"


@pytest.mark.parametrize("with_special", [True, False])
@pytest.mark.parametrize("all_levels", [False, True])
@pytest.mark.parametrize("drop_preface", [False, True])
def test_the_loader_reads_a_file_the_way_koshorek_reads_it(with_special, all_levels, drop_preface):
    """Random documents with empty sections, deep headings, text before the first marker, token
    lines and wordless lines, under each combination of the three readings. The special-line option
    is on exactly when the documents contain special lines, because without it their reader would
    still drop a wordless line and this loader would not, by design."""
    rng = random.Random(20261004 + 4 * with_special + 2 * all_levels + drop_preface)
    for _ in range(1500):
        raw = _document(rng, with_special)
        expected = _reference_read(raw, all_levels=all_levels, drop_preface=drop_preface,
                                   drop_special=with_special)
        doc = _parse_marked_document(raw, _SEP, "x", None if all_levels else 2,
                                     drop_preface=drop_preface, drop_special_lines=with_special)
        got = (None, None) if doc is None else (list(doc.units), list(doc.labels))
        assert got == expected, raw
