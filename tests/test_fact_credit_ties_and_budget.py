"""Decision 0016, the audit of 2026-11-27: credit for the fact a passage carries, a tie order no file's place decides,
the same text counted for B as for F and C, a budget the controls never exceed, and intervals over documents."""

import json
import random
from pathlib import Path

import pytest

from ai_librarian import cli
from ai_librarian.eval import document_of, paired_bootstrap
from ai_librarian.eval.metrics import RetrievalItem, aggregate, fact_rank, fact_set_rank, per_item
from ai_librarian.experiment import generate_skeleton, oracle_micro_documents, render_document
from ai_librarian.experiment.budget import match_budget
from ai_librarian.librarian import build_catalogue, select
from ai_librarian.librarian.selector import chunk_catalogue
from ai_librarian.retrieval.arms import load_arms

FACT = "A esperança de uma variável aleatória discreta é a soma dos valores ponderados pelas probabilidades."
OTHER = "A lei dos gases ideais relaciona pressão, volume, quantidade de matéria e temperatura."


def _item(facts=(FACT,), multi=False):
    return RetrievalItem(id="doc_a:s01:f1:q", question="?", expect_file="doc_a.md", expect_pages=(2,),
                         kind="multi_hop" if multi else "factual", all_pages=multi, expect_facts=tuple(facts))


def test_a_fragment_of_the_expected_page_without_the_fact_gets_no_credit():
    fragment = {"file": "doc_a.md", "page": 2, "pages": [2], "text": "Isso encerra a discussão de esperança."}
    row = per_item(_item(), [fragment])
    assert row["contained_rr"] == 1.0, "the page metric credits the page"
    assert row["fact_rr"] == 0.0, "the fact metric credits nothing the fragment does not carry"


def test_the_same_fact_in_another_document_is_credited_where_it_ranks():
    elsewhere = {"file": "doc_b.md", "page": 3, "text": f"Os pontos essenciais são estes. {FACT}"}
    wrong = {"file": "doc_c.md", "page": 1, "text": OTHER}
    assert fact_rank(_item(), [wrong, elsewhere]) == 1
    assert per_item(_item(), [wrong, elsewhere])["fact_rr"] == 0.5
    assert per_item(_item(), [wrong, elsewhere])["contained_rr"] == 0.0, "the page metric calls it a miss"


def test_the_fact_comparison_ignores_case_and_runs_of_whitespace_and_nothing_else():
    spaced = {"file": "x.md", "page": 1, "text": FACT.upper().replace(" ", "  \n ")}
    assert fact_rank(_item(), [spaced]) == 0
    cut = {"file": "x.md", "page": 1, "text": FACT[:-12]}
    assert fact_rank(_item(), [cut]) is None


def test_a_multi_hop_item_is_complete_only_when_both_facts_have_arrived():
    first = {"file": "a.md", "page": 1, "text": FACT}
    second = {"file": "b.md", "page": 4, "text": OTHER}
    item = _item(facts=(FACT, OTHER), multi=True)
    assert fact_set_rank(item, [first]) is None and fact_set_rank(item, [first, second]) == 1
    row = per_item(item, [first, second])
    assert row["fact_rr"] == 1.0 and row["fact_set_rr"] == 0.5 and row["fact_coverage"] == 1.0
    assert per_item(item, [first])["fact_coverage"] == 0.5


def test_an_item_without_declared_facts_has_no_fact_metrics_and_the_aggregate_skips_it():
    plain = RetrievalItem(id="i", question="?", expect_file="a.md", expect_pages=(1,))
    row = {**per_item(plain, [{"file": "a.md", "page": 1, "text": FACT}]), "sent_tokens": 10}
    assert row["fact_rr"] is None and row["fact_set_rr"] is None
    assert aggregate([row], 5)["fact_mrr"] is None and aggregate([row], 5)["n_with_facts"] == 0


def _docs(n=8, seed=7):
    return [render_document(generate_skeleton(doc_id=f"doc{i}", seed=seed + i,
                                              density="dense" if i % 2 == 0 else "shallow", pages=4)) for i in range(n)]


def _ranked(passages):
    return [(p["file"], tuple(p["pages"]), p["text"]) for p in passages]


def test_the_lexical_floor_ranks_the_same_whatever_order_the_files_come_in():
    docs = _docs()
    questions = [s.title for d in docs for s in d.skeleton.sections][:12]
    shuffled = docs[:]
    random.Random(3).shuffle(shuffled)
    first = build_catalogue((d.file, md) for d in docs for md in oracle_micro_documents(d))
    second = build_catalogue((d.file, md) for d in shuffled for md in oracle_micro_documents(d))
    for q in questions:
        assert _ranked(select(q, first, top_k=5)) == _ranked(select(q, second, top_k=5)), q


def test_arm_b_sends_its_unit_under_the_section_heading_and_counts_it():
    doc = _docs(n=1)[0]
    md = oracle_micro_documents(doc)[0]
    entry = build_catalogue([(doc.file, md)]).entries[0]
    assert entry.text == f"## {md.title}\n\n{md.text}"
    assert entry.tokens > len(md.text.split()) // 2 and f"## {md.title}" in entry.text
    chunks = chunk_catalogue({doc.file: doc.markdown()}, load_arms()["F"].config)
    assert any(c.text.startswith(f"## {md.title}\n") for c in chunks.entries), "F's chunks carry the same heading line"


def test_the_controls_never_send_more_than_b_did():
    assert match_budget(58, [64, 10, 10]) == 0
    assert match_budget(140, [64, 70, 10]) == 2
    assert match_budget(58, [64, 10], minimum_k=1) == 1, "the old floor is there for a caller that asks for it"


def test_resampling_documents_widens_the_interval_when_questions_of_a_document_move_together():
    rng = random.Random(11)
    a, b, groups = [], [], []
    for g in range(20):
        effect = rng.choice([-1.0, 1.0]) * 0.3
        for _ in range(12):
            a.append(0.5 + effect)
            b.append(0.5)
            groups.append(f"doc{g}")
    by_item = paired_bootstrap(a, b, n_boot=2000)
    by_doc = paired_bootstrap(a, b, n_boot=2000, groups=groups)
    assert by_doc.point == by_item.point and by_doc.clusters == 20 and by_item.clusters is None
    assert (by_doc.high - by_doc.low) > 2 * (by_item.high - by_item.low)
    with pytest.raises(ValueError):
        paired_bootstrap(a, b, groups=groups[:-1])
    assert "clusters" not in by_item.as_dict() and by_doc.as_dict()["clusters"] == 20


def test_a_question_id_names_its_document():
    assert document_of("synth_pt_mixed_20260915_000:s03:f1:q") == "synth_pt_mixed_20260915_000"


def test_a_template_corpus_gives_its_questions_their_facts_and_another_writer_does_not(tmp_path: Path):
    out = tmp_path / "c"
    assert cli.main(["corpus", "--out", str(out), "--n", "2", "--seed", "7", "--pages", "4"]) == 0
    items = cli._workload(type("A", (), {"corpus": str(out), "instrument": False})())[1]
    assert items and all(it.expect_facts for it in items)
    doc_text = " ".join(p.read_text(encoding="utf-8") for p in (out / "docs").glob("*.md"))
    assert all(f in doc_text for it in items for f in it.expect_facts), "every declared fact is in the corpus verbatim"
    manifest = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    manifest["writer"] = "llm:some-model"
    (out / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    assert cli._template_facts(out, manifest) is None
