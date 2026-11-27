"""The skeleton is deterministic in the seed, the oracle is read off it, and the labels have the
shape a segmenter must output."""

from ai_librarian.experiment import (TemplateWriter, boundary_labels, derive_questions, generate_skeleton,
                                     oracle_micro_documents, render_document)
from ai_librarian.experiment.skeleton import TOPIC_BANK, Skeleton, load_topic_bank


def test_same_seed_same_skeleton_and_same_bytes():
    a = generate_skeleton(doc_id="d", seed=7, language="pt", density="dense", pages=5)
    b = generate_skeleton(doc_id="d", seed=7, language="pt", density="dense", pages=5)
    assert a == b
    assert render_document(a).markdown() == render_document(b).markdown()
    c = generate_skeleton(doc_id="d", seed=8, language="pt", density="dense", pages=5)
    assert c != a


def test_dense_never_repeats_a_topic_across_adjacent_sections():
    sk = generate_skeleton(doc_id="d", seed=3, density="dense", pages=12)
    topics = [s.topic for s in sk.sections]
    assert all(x != y for x, y in zip(topics, topics[1:]))
    assert len(set(topics)) >= 2


def test_shallow_is_one_topic_and_has_no_oracle_boundary():
    sk = generate_skeleton(doc_id="d", seed=3, density="shallow", pages=4)
    assert len(sk.topics) == 1
    doc = render_document(sk)
    assert sum(boundary_labels(doc)) == 0
    assert len(oracle_micro_documents(doc)) == 1        # one topic, one unit: cutting it would be wrong


def test_oracle_units_are_the_topic_runs_and_labels_have_one_entry_per_boundary():
    sk = generate_skeleton(doc_id="d", seed=11, density="dense", pages=6)
    doc = render_document(sk)
    labels = boundary_labels(doc)
    assert len(labels) == len(doc.sentences) - 1
    units = oracle_micro_documents(doc)
    assert sum(labels) == len(units) - 1                # a boundary opens every unit but the first
    assert [u.pages for u in units] == [tuple(range(u.pages[0], u.pages[-1] + 1)) for u in units]
    assert {f for u in units for f in u.fact_ids} == {f.id for s in sk.sections for f in s.facts}


def test_skeleton_round_trips_through_json():
    sk = generate_skeleton(doc_id="d", seed=5, language="en", density="dense", pages=3)
    assert Skeleton.from_json(sk.to_json()) == sk


def test_questions_carry_the_page_that_holds_their_fact():
    sk = generate_skeleton(doc_id="d", seed=2, density="dense", pages=4)
    doc = render_document(sk, TemplateWriter())
    qs = derive_questions(doc)
    factual = [q for q in qs if q.kind == "factual"]
    assert len(factual) == sum(len(s.facts) for s in sk.sections)
    for q in factual:
        page = doc.pages[q.expect_pages[0] - 1]
        fact_text = next(f.text for s in sk.sections for f in s.facts if f.id == q.fact_id)
        assert fact_text in page.text
    multi = [q for q in qs if q.kind == "multi_hop"]
    assert multi and all(len(q.expect_pages) == 2 for q in multi)


def test_language_and_range_are_validated():
    import pytest
    with pytest.raises(ValueError):
        generate_skeleton(doc_id="d", seed=1, language="es")
    with pytest.raises(ValueError):
        generate_skeleton(doc_id="d", seed=1, pages=1)
    with pytest.raises(ValueError):
        generate_skeleton(doc_id="d", seed=1, pages=21)


def test_section_titles_are_in_the_document_language():
    # The bug this guards: every pt section came out titled with the English topic key ("## Cauchy sequences").
    for density in ("shallow", "dense"):
        for seed in range(30):
            for language in ("pt", "en"):
                # Four pages: a shallow document repeats ONE topic on every page, and since facts are never repeated a
                # topic cannot cover more sections than it has facts (the built-in bank has four).
                sk = generate_skeleton(doc_id="d", seed=seed, language=language, density=density, pages=4)
                for s in sk.sections:
                    assert s.title == TOPIC_BANK[s.topic]["title"][language]
                    if language == "pt":
                        assert s.title != s.topic.replace("_", " ").capitalize()
                        assert s.title != TOPIC_BANK[s.topic]["title"]["en"]
                        assert f"## {s.title}\n" in render_document(sk).markdown()


def test_a_json_bank_may_title_its_topics_per_language(tmp_path):
    import json
    import pytest
    path = tmp_path / "bank.json"
    path.write_text(json.dumps({
        "titled": {"pt": ["Um fato."], "en": ["A fact."], "title": {"pt": "Com título", "en": "Titled"}},
        "plain_topic": {"pt": ["Outro fato."], "en": ["Another fact."]},
    }), encoding="utf-8")
    bank = load_topic_bank(str(path))
    titles = {s.topic: s.title for seed in range(20)
              for s in generate_skeleton(doc_id="d", seed=seed, density="dense", pages=2, bank=bank).sections}
    assert titles == {"titled": "Com título", "plain_topic": "Plain topic"}   # the key is the declared fallback
    path.write_text(json.dumps({"t": {"pt": ["Um fato."], "title": {"pt": ""}}}), encoding="utf-8")
    with pytest.raises(ValueError):
        load_topic_bank(str(path))


def test_a_document_whose_pages_and_sections_disagree_is_refused_not_shortened():
    import dataclasses

    import pytest

    doc = render_document(generate_skeleton(doc_id="d", seed=3, density="dense", pages=4))
    cut = dataclasses.replace(doc, pages=doc.pages[:-1])
    with pytest.raises(ValueError):
        boundary_labels(cut)
    with pytest.raises(ValueError):
        oracle_micro_documents(cut)
