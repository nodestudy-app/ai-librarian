"""The rubric, the retry, the anchor and the paired analysis of ai_librarian.eval.factuality, with fake models."""

import pytest

from ai_librarian.eval import factuality as F


class Scripted:
    name = "scripted"

    def __init__(self, *replies):
        self.replies, self.calls = list(replies), 0

    def complete(self, messages, *, max_tokens):
        self.calls += 1
        r = self.replies[min(self.calls - 1, len(self.replies) - 1)]
        if isinstance(r, Exception):
            raise r
        return r


ITEM = {"id": "doc_000:s00:f0:q", "kind": "factual", "question": "q?", "reference": "A fact.", "facts": ["A fact."]}
PASSAGE = [{"file": "doc_000.md", "page": 1, "text": "Intro. A fact. More."}]


def _grade(gen, judge):
    return F.grade(F.Role("generator", gen, model="g"), F.Role("judge", judge, model="j"), PASSAGE, ITEM)


@pytest.mark.parametrize("verdict,label", [("ACCEPT", "correto"), ("INCOMPLETE", "parcial"), ("CONTRADICTS", "incorreto"),
                                           ("NOT_DEDUCIBLE", "nao_sustentado")])
def test_the_verdict_maps_to_the_rubric_label(verdict, label):
    row = _grade(Scripted("A fact."), Scripted(verdict))
    assert row["label"] == label and F.score(label) == (1.0 if label == "correto" else 0.0)
    assert F.score("parcial", "sensibilidade") == 0.5 and F.score("nao_sustentado", "sem_sustentacao") == 1.0


def test_insufficient_skips_the_judge_and_is_a_label():
    judge = Scripted("ACCEPT")
    row = _grade(Scripted("INSUFFICIENT"), judge)
    assert row["label"] == "sem_resposta" and judge.calls == 0 and F.score("sem_resposta") == 0.0


def test_an_unparsed_verdict_is_asked_again_once_then_it_is_a_failure_out_of_the_mean():
    ok = _grade(Scripted("A fact."), Scripted("hmm", "ACCEPT"))
    assert ok["label"] == "correto" and ok["attempts"] == 2
    bad = _grade(Scripted("A fact."), Scripted("hmm"))
    assert bad["label"] == "falha" and bad["error"] == "UNPARSED" and F.score("falha") is None
    s = F.summary([{**ok, "sent_tokens": 1}, {**bad, "sent_tokens": 1}])
    assert s["failures"] == 1 and s["n_scored"] == 1 and s["principal"] == 1.0     # the failure is not a 0


def test_a_provider_failure_is_retried_then_counted_not_raised():
    from ai_librarian.retrieval.providers import ProviderError
    row = _grade(Scripted(ProviderError("cut"), ProviderError("cut")), Scripted("ACCEPT"))
    assert row["label"] == "falha" and "ProviderError" in row["error"]
    fine = _grade(Scripted(ProviderError("cut"), "A fact."), Scripted("ACCEPT"))
    assert fine["label"] == "correto"


def test_a_fatal_provider_error_stops_the_run():
    from ai_librarian.experiment.llm_writer import AgyFatalError
    with pytest.raises(AgyFatalError):
        _grade(Scripted(AgyFatalError("quota")), Scripted("ACCEPT"))


def test_the_anchor_labels_context_and_answer_without_a_model():
    assert F.sufficient(ITEM, PASSAGE) == 1 and F.sufficient(ITEM, [{"text": "nothing"}]) == 0 and F.sufficient(ITEM, []) == 0
    assert F.answer_has_fact(ITEM, "Yes: a  FACT.") == 1 and F.answer_has_fact(ITEM, "paraphrase") == 0
    two = {**ITEM, "facts": ["A fact.", "B fact."]}
    assert F.sufficient(two, PASSAGE) == 0                                    # a multi-hop needs every fact
    assert F.fact_rr(ITEM, [{"text": "x"}, PASSAGE[0]]) == 0.5


def _row(i, label, kind="factual", suf=1, has=1, rr=1.0):
    return {"item_id": i, "kind": kind, "label": label, "verdict": "ACCEPT", "sufficient": suf, "answer_has_fact": has,
            "fact_rr": rr, "sent_tokens": 10}


def test_judge_errors_split_false_accept_and_false_reject():
    rows = [_row("d0:a", "correto"), _row("d0:b", "nao_sustentado"),                       # sufficient: one right, one false reject
            _row("d1:a", "correto", suf=0, has=0), _row("d1:b", "nao_sustentado", suf=0, has=0)]   # none: one false accept
    e = F.judge_errors(rows)
    assert e["false_reject"]["k"] == 1 and e["false_reject"]["n"] == 2
    assert e["false_accept_pipeline"]["k"] == 1 and e["false_accept_pipeline"]["n"] == 2
    assert e["confusion"]["contexto_insuficiente"] == {"correto": 1, "nao_sustentado": 1}


def test_paired_analysis_resamples_documents_and_drops_failed_items():
    docs = [f"d{k}" for k in range(8)]
    left = [_row(f"{d}:q{j}", "correto") for d in docs for j in range(3)]
    right = [_row(f"{d}:q{j}", "correto" if (k + j) % 2 else "incorreto") for k, d in enumerate(docs) for j in range(3)]
    right[0] = _row("d0:q0", "falha")
    out = F.compare({"B": left, "C": right}, [("B", "C", "x")], seed=3, n_boot=200, margin=0.02)
    main = next(c for c in out if c["subset"] == "all" and c["reading"] == "principal")
    assert main["documents"] == 8 and main["n"] == 23 and main["dropped"] == 1
    assert main["low"] <= main["difference"] <= main["high"] and "q_low" in main
    assert any(c["subset"] == "factual" for c in out) and not any(c["subset"] == "multi_hop" for c in out)
    assert "within_margin" not in main                                            # only B - A+ carries the margin
    vs = F.compare({"B": left, "A+": left}, [("B", "A+", "x")], seed=3, n_boot=50, margin=0.02)
    assert vs[0]["difference"] == 0 and vs[0]["within_margin"] is True            # an identical arm: inside the margin


def test_decomposition_separates_delivery_from_position():
    left = [_row("d0:a", "correto", suf=1), _row("d0:b", "correto", suf=1)]
    right = [_row("d0:a", "incorreto", suf=0), _row("d0:b", "incorreto", suf=1)]
    d = F.decompose(left, right)
    assert d["items"]["only_left"] == 1 and d["items"]["both"] == 1 and d["contribution"]["only_left"] == 0.5


def test_estimate_is_two_calls_an_item_with_the_envelope():
    e = F.estimate_context(285, 367, 5)
    assert e["max_calls"] == 570 and 270_000 < e["input_tokens"] < 420_000
    assert F.wilson(0, 100)[1] < 0.05
