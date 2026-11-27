"""A skeleton never declares the same fact twice in one document.

When a topic's facts ran out the skeleton used to draw them again, so a shallow four-page document
declared one fact on two pages and `derive_questions` labelled each copy with one page only.
"""

import pytest

from ai_librarian.experiment.skeleton import TOPIC_BANK, generate_skeleton
from ai_librarian.experiment.synthetic import derive_questions, render_document

SEEDS = range(200)


def _assert_no_repeated_fact(sk):
    texts = [f.text for s in sk.sections for f in s.facts]
    assert len(texts) == len(set(texts)), f"{sk.doc_id} seed {sk.seed} repeats a fact"
    assert all(s.facts for s in sk.sections), f"{sk.doc_id} seed {sk.seed} has a section without facts"


@pytest.mark.parametrize("pages", [2, 3, 4])
@pytest.mark.parametrize("language", ["pt", "en"])
def test_shallow_skeleton_declares_each_fact_once(pages, language):
    for seed in SEEDS:
        _assert_no_repeated_fact(generate_skeleton(doc_id="d", seed=seed, language=language,
                                                   density="shallow", pages=pages))


@pytest.mark.parametrize("pages", [2, 4, 6, 12, 20])
@pytest.mark.parametrize("language", ["pt", "en"])
def test_dense_skeleton_declares_each_fact_once(pages, language):
    for seed in SEEDS:
        _assert_no_repeated_fact(generate_skeleton(doc_id="d", seed=seed, language=language,
                                                   density="dense", pages=pages))


def test_every_factual_question_has_one_answering_page():
    # The defect as the corpus sees it: two factual questions on the same fact text, each expecting
    # one page while the other page also answers.
    for seed in SEEDS:
        sk = generate_skeleton(doc_id="d", seed=seed, density="shallow", pages=4)
        doc = render_document(sk)
        facts = {f.id: f.text for s in sk.sections for f in s.facts}
        asked = [facts[q.fact_id] for q in derive_questions(doc) if q.kind == "factual"]
        assert len(asked) == len(set(asked))


def test_a_shallow_document_longer_than_its_topic_is_refused():
    smallest = min(len(by_lang["pt"]) for by_lang in TOPIC_BANK.values())
    with pytest.raises(ValueError, match="bank"):
        generate_skeleton(doc_id="d", seed=1, density="shallow", pages=smallest + 1)
