"""The cross-encoder selector of arms B and F (`--selector ce:<id>@<revision>`), with a fake provider."""
from types import SimpleNamespace

from ai_librarian.librarian import selector as sel
from ai_librarian.librarian.catalogue import Catalogue, CatalogueEntry, tie_key
from ai_librarian.librarian.selector import LexicalSelector, RerankerSelector, make_selector, select_with
from ai_librarian.retrieval.cache import DiskCache


class FakeTok:
    def __call__(self, a, b, add_special_tokens=True):
        return {"input_ids": (a + " " + b).split()}


class FakeCE:
    """Stands in for CrossEncoderReranker: same name shape, `_model` with a tokenizer and max_seq_length."""
    name = "ce:org/model@abc123"

    def __init__(self, table=None, limit=6):
        self._model = SimpleNamespace(tokenizer=FakeTok(), max_seq_length=limit)
        self.table, self.calls = table or {}, 0

    def scores(self, query, documents):
        self.calls += 1
        return {i: self.table.get(d, 0.5) for i, d in enumerate(documents)}


def catalogue(texts):
    entries = tuple(CatalogueEntry(id=f"u{i}", file=f"f{i}.md", topic="cell", summary="cell membrane",
                                   pages=(1,), text=t, tokens=3) for i, t in enumerate(texts))
    return Catalogue(entries=entries, language="en")


def test_orders_by_model_score_and_keeps_title_line():
    cat = catalogue(["## A\n\ncell one", "## B\n\ncell two", "## C\n\ncell three"])
    ce = FakeCE({"## B cell two": 0.9, "## C cell three": 0.7})
    out = select_with(RerankerSelector(ce), "cell?", cat)
    assert [p["text"][:4] for p in out] == ["## B", "## C", "## A"]
    assert out[0]["score"] == 0.9


def test_ties_break_by_tie_key_not_floor_order():
    texts = [f"## T{i}\n\ncell {i}" for i in range(8)]
    cat = catalogue(texts)
    out = select_with(RerankerSelector(FakeCE()), "cell?", cat)
    keys = [tie_key(SimpleNamespace(file=p["file"], pages=p["pages"], text=p["text"])) for p in out]
    assert keys == sorted(keys)


def test_describe_and_truncation_count():
    s = RerankerSelector(FakeCE(limit=6))
    d = s.describe()
    assert d == {"name": "ce:org/model@abc123", "model": "org/model", "revision": "abc123", "max_length": 6}
    s.scores("q", [{"text": "short"}, {"text": "a very long unit text indeed over the limit"}])
    assert s.stats() == {"scored": 2, "truncated": 1, "truncated_sent": 0}
    s.note_sent("q", [{"text": "a very long unit text indeed over the limit"}, {"text": "short"}])
    assert s.stats()["truncated_sent"] == 1
    assert s.describe() == d    # counters never enter the description F compares against B


def test_cache_wraps_and_describe_survives(tmp_path):
    from ai_librarian.retrieval.providers import CachedReranker
    ce = FakeCE()
    s = RerankerSelector(CachedReranker(ce, DiskCache(tmp_path / "c.sqlite")))
    assert s.describe()["max_length"] == 6
    s.scores("q", [{"text": "x"}]); s.scores("q", [{"text": "x"}])
    assert ce.calls == 1


def test_make_selector_loads_model_once(monkeypatch):
    made = []
    import ai_librarian.retrieval.providers as prov
    monkeypatch.setattr(prov, "make_reranker", lambda spec: made.append(spec) or FakeCE())
    monkeypatch.setattr(sel, "_RERANKERS", {})
    a, b = make_selector("ce:org/model@abc123"), make_selector("ce:org/model@abc123")
    assert made == ["ce:org/model@abc123"] and a.describe() == b.describe()


def test_default_is_still_lexical():
    s = make_selector("lexical")
    assert isinstance(s, LexicalSelector) and s.describe() == {"name": "lexical"} and not hasattr(s, "stats")


def test_ce_without_revision_is_refused():
    import pytest
    with pytest.raises(ValueError, match="revision"):
        make_selector("ce:org/model")
