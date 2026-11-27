"""The boundary question the satellite is asked, in every wording that was registered.

Torch-free so the registry can be read and tested anywhere. Decision 0007 fixes one question under
all four signals; S0 chooses it on the development corpus among these (`train.select_question`).
"""

from __future__ import annotations

from dataclasses import dataclass

BOUNDARY_MARK = "[BOUNDARY]"

#: The id an embedding-similarity S0 (the mmBERT reference) carries in its manifest where a typed
#: question's id would be: it asks nothing, it compares the two sides. Not in `QUESTIONS` on purpose.
EMBEDDING_QUESTION = "embedding-similarity"

Window = tuple[tuple[str, ...], tuple[str, ...]]


@dataclass(frozen=True)
class Question:
    """One way of asking "does a new topic start here?". `boundary_option` is the index, in the
    order Laya renders the options, of the answer that means yes-a-boundary."""

    id: str
    qtype: str                      # "noul" (two options false/true) or "choice"
    instructions: str
    criteria: dict[str, str]
    boundary_option: int

    def options(self) -> list[str]:
        if self.qtype == "choice":
            return [k if not v else f"{k}: {v}" for k, v in self.criteria.items()]
        return ["false: " + self.criteria["false"], "true: " + self.criteria["true"]]


_NEW_EN = "The text has two parts separated by [BOUNDARY]. Does a new topic start right after [BOUNDARY]?"
_SAME_EN = "The text has two parts separated by [BOUNDARY]. Do both parts continue the same topic?"
_NEW_PT = "O texto tem duas partes separadas por [BOUNDARY]. Um novo assunto começa logo depois de [BOUNDARY]?"

#: The candidate wordings, registered before any score is read. S0 picks among them on the
#: DEVELOPMENT corpus (`satellite fit --signal s0` without `--question`) and the winner is then the
#: question under all four signals. Laya's own write-up warns that `noul` can follow its `false:` /
#: `true:` labels instead of the state and recommends a neutral-key `choice`; both forms, in both
#: polarities and in English and Portuguese, are here so the choice is measured, not assumed.
QUESTIONS: dict[str, Question] = {q.id: q for q in (
    Question("noul_new_en", "noul", _NEW_EN,
             {"false": "no, both parts are about the same topic",
              "true": "yes, the second part starts a new topic"}, boundary_option=1),
    Question("noul_same_en", "noul", _SAME_EN,
             {"false": "no, the second part starts a new topic",
              "true": "yes, both parts are about the same topic"}, boundary_option=0),
    Question("choice_new_en", "choice", _NEW_EN.split(". ", 1)[1],
             {"A": "yes, the second part starts a new topic",
              "B": "no, both parts are about the same topic"}, boundary_option=0),
    Question("choice_same_en", "choice", _SAME_EN.split(". ", 1)[1],
             {"A": "yes, both parts are about the same topic",
              "B": "no, the second part starts a new topic"}, boundary_option=1),
    Question("noul_new_pt", "noul", _NEW_PT,
             {"false": "não, as duas partes tratam do mesmo assunto",
              "true": "sim, a segunda parte começa um novo assunto"}, boundary_option=1),
    Question("choice_new_pt", "choice", _NEW_PT.split(". ", 1)[1],
             {"A": "sim, a segunda parte começa um novo assunto",
              "B": "não, as duas partes tratam do mesmo assunto"}, boundary_option=0),
)}

#: What the selector of arms B and F asks of each candidate (decision 0007). `boundary_option` here is the
#: answer that means yes-this-passage-answers. Both polarities are registered because the boundary question
#: came out inverted under one of them; the wording is chosen on a development corpus, never on the instrument.
_ANSWERS = "The text has a question and a passage. Does the passage answer the question?"
_FAILS = "The text has a question and a passage. Does the passage fail to answer the question?"
SELECTION_QUESTIONS: dict[str, Question] = {q.id: q for q in (
    Question("noul_answers_en", "noul", _ANSWERS,
             {"false": "no, the passage does not answer the question",
              "true": "yes, the passage answers the question"}, boundary_option=1),
    Question("noul_fails_en", "noul", _FAILS,
             {"false": "no, the passage answers the question",
              "true": "yes, the passage does not answer the question"}, boundary_option=0),
)}


def render_state(window: Window) -> str:
    left, right = window
    return f"{' '.join(left)} {BOUNDARY_MARK} {' '.join(right)}"


