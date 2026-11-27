"""The mirrored instrument loads as 26 items over four documents whose pages exist; the arms load as
configurations of this repository's pipeline (decision 0009), each mapped to the reference system's
flags in its report."""

from ai_librarian.eval import load_fixture_texts, load_items
from ai_librarian.eval.instrument import fixture_pages, RECORDED_BASELINE
from ai_librarian.retrieval import load_arms


def test_instrument_is_26_items_whose_expected_pages_exist():
    items = load_items()
    texts = load_fixture_texts()
    assert len(items) == 26 and len(texts) == 4
    assert sum(1 for i in items if i.kind == "hard_paraphrase") == 10
    pages_by_file = {name: len(fixture_pages(text)) for name, text in texts.items()}
    for it in items:
        assert it.expect_file in pages_by_file, it.expect_file
        assert all(1 <= p <= pages_by_file[it.expect_file] for p in it.expect_pages), it.id
    assert RECORDED_BASELINE["2026-07-31 (post-processing off)"][5]["page_mrr"] == 0.867


def test_arms_load_as_configurations_of_the_in_repo_pipeline():
    arms = load_arms()
    assert set(arms) == {"A", "A+", "B", "C", "D", "F"}
    assert arms["B"].path == "librarian" and arms["B"].segmenter == "oracle" and arms["B"].config is None
    assert arms["C"].budget_from == "B" and arms["C"].top_k is None
    for aid in ("A", "A+", "C", "D"):
        cfg = arms[aid].config
        assert arms[aid].path == "pipeline" and cfg.hybrid, aid
        assert (cfg.chunk_size, cfg.chunk_overlap) == (2000, 300), aid
        env = arms[aid].to_env()
        assert env["RETRIEVAL_CROSS_LINGUAL"] == "false" and env["SUMMARY_CONTEXT_ENABLED"] == "false", aid
    assert not (arms["A"].config.advanced or arms["A"].config.rerank or arms["A"].config.contextual)
    assert arms["A+"].config.advanced and arms["A+"].config.rerank and not arms["A+"].config.contextual
    assert arms["D"].config.contextual and not arms["D"].config.rerank
    assert arms["C"].config == arms["A"].config
    assert arms["A+"].to_env()["RERANK_BACKEND"] == "api" and arms["D"].to_env()["CONTEXTUAL_CHUNKS_ENABLED"] == "true"

