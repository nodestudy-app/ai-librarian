"""The window-length check: how many windows the satellite reads whole, with a word counter for a tokenizer."""

import importlib.util
from pathlib import Path

_SPEC = importlib.util.spec_from_file_location("window_lengths", Path(__file__).resolve().parents[1] / "scripts" / "window_lengths.py")
window_lengths = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(window_lengths)


def _words(text: str) -> int:
    return len(text.split())


def test_the_header_counts_the_question_each_option_behind_its_marker_and_the_three_special_tokens():
    header = window_lengths.question_header_tokens(_words, "noul", "Do both parts continue the same topic?",
                                                   ["false: no", "true: yes both"])
    # "noul question: Do both parts continue the same topic?" is 9 words, the options 1 + 2 and 1 + 3, plus 3 specials
    assert header == 9 + 3 + 4 + 3


def test_an_option_is_cut_at_48_tokens_as_build_sequence_cuts_it():
    long_option = " ".join(["w"] * 100)
    header = window_lengths.question_header_tokens(_words, "noul", "q", [long_option])
    assert header == 3 + (1 + 48) + 3


def test_the_room_is_what_is_left_after_the_header_and_the_closing_separator_and_never_negative():
    assert window_lengths.room(1024, 50) == 973
    assert window_lengths.room(40, 50) == 0


def test_a_window_overflows_past_the_room_and_loses_its_right_side_when_the_left_alone_fills_it():
    stats = window_lengths.overflow([(100, 100), (400, 400), (990, 50), (10, 10)], room_tokens=973)
    assert stats["windows"] == 4 and stats["overflow"] == 1          # 201 and 801 and 21 fit, 990 + 1 + 50 does not
    assert stats["right_side_lost"] == 1                              # only the 990-token left side fills the room
    assert stats["overflow_rate"] == 0.25
    assert window_lengths.overflow([], 973)["overflow_rate"] is None
