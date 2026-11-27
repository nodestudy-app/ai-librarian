"""The two boundaries a reviewer and the ethics committee care about, as tests."""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_human_data_directory_holds_nothing_but_its_readme():
    entries = {p.name for p in (ROOT / "data" / "human").iterdir()}
    assert entries <= {"README.md", ".gitkeep"}, entries


def test_no_product_source_or_secrets_enter_the_research_repo():
    """Decision 0009: the retrieval METHOD the arms measure is implemented here, as this
    repository's own code; the product's SOURCE never is. Nothing imports a product module, and
    nothing defines the product's own entry points under their names, which is what a pasted copy
    would carry."""
    forbidden_defs = re.compile(r"^\s*def (search_passages|apply_advanced|split_chunks|save_to_chroma|_rrf_fuse|"
                                r"_dedupe_passages|_diversify|_fts_query|_contextualise_chunks)\(", re.M)
    product_import = re.compile(r"^\s*(from (rag|llm|metrics|agent)(\.\w+)* import|import (rag|llm|config)\b)", re.M)
    key_like = re.compile(r"(sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|api[_-]?key\s*=\s*['\"][A-Za-z0-9]{16,})", re.I)
    for path in ROOT.rglob("*.py"):
        if ".venv" in path.parts:
            continue
        text = path.read_text(encoding="utf-8")
        assert not forbidden_defs.search(text), f"{path} defines a product function under its own name"
        assert not product_import.search(text), f"{path} imports product code"
        assert not key_like.search(text), f"{path} looks like it carries a credential"
    for path in list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.toml")):
        assert not key_like.search(path.read_text(encoding="utf-8")), path


def test_arm_configs_never_turn_query_translation_on():
    """The pipeline has no query translation at all, and every arm records the product's as off."""
    from ai_librarian.retrieval import load_arms
    for arm in load_arms().values():
        if arm.config is not None:
            assert arm.to_env()["RETRIEVAL_CROSS_LINGUAL"] == "false", arm.id
