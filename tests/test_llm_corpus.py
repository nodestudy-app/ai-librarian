"""`scripts/llm_corpus.py`: the v1 corpus by the LLM writer, with the provider replaced by a fake.

What is pinned: --dry-run reaches no provider and needs no key; a real run refuses to start without a price table and
a ceiling and aborts when the estimate passes it; --limit is 1 to 5; the pages the run writes are longer than the
chunk; the manifest names the page length, the chunk and the prices; a second run replays from the SQLite cache; and
the documents of a test run are the first documents of the full run."""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest

from ai_librarian.experiment import TOPIC_BANK
from ai_librarian.experiment import llm_writer
from ai_librarian.retrieval.config import RetrievalConfig

_SPEC = importlib.util.spec_from_file_location("llm_corpus", Path(__file__).resolve().parents[1] / "scripts" / "llm_corpus.py")
lc = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(lc)

_BLOCK = {"one markdown table": "| caso | valor |\n|---|---|\n| a | 1 |\n| b | 2 |",
          "one markdown list": "- primeiro ponto\n- segundo ponto",
          "a short derivation": "$$\nx = y\n$$"}


def _provider(calls: list):
    """An OpenAI-shaped chat endpoint that writes the page at the length it is asked for."""
    def fake(url, payload, **_):
        calls.append(payload)
        first, last = payload["messages"][0]["content"], payload["messages"][-1]["content"]
        if first.startswith("You are writing one section"):
            facts = re.findall(r"^\d+\. (.+)$", first, re.M)
            structure = re.search(r"^Structure: (.+)$", first, re.M).group(1)
            block = next((b for k, b in _BLOCK.items() if structure.startswith(k)), "")
            words = int(re.search(r"About (\d+) words", first).group(1))
            filler = " ".join(f"Frase de apoio número {i} repete o que foi dito." for i in range(words // 8))
            content = "\n".join(facts) + ("\n\n" + block if block else "") + "\n\n" + filler.replace(". ", ".\n")
        elif "Write one question" in last:
            facts = [re.sub(r'^"[^"]*": ', "", line) for line in last.split("\n\n")[0].splitlines()[1:]]
            content = "Pergunta: como se explica " + " || ".join(facts) + "?"
        elif last.startswith("Answer the question using only"):
            fragment = last.split("<text>\n", 1)[1].split("\n</text>", 1)[0]
            asked = last.rsplit("Question: ", 1)[1].removeprefix("como se explica ").removesuffix("?").split(" || ")
            content = "A resposta está no texto." if all(f in fragment for f in asked) else "INSUFFICIENT"
        else:
            content = "ACCEPT"
        return {"choices": [{"message": {"content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 1000, "completion_tokens": 100}, "system_fingerprint": "fp_test"}
    return fake


@pytest.fixture
def provider(monkeypatch):
    calls: list = []
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", _provider(calls))
    return calls


@pytest.fixture
def prices(tmp_path):
    path = tmp_path / "prices.json"
    path.write_text(json.dumps({"fake-model": {"input_usd_per_mtok": 0.5, "output_usd_per_mtok": 2.0}}), encoding="utf-8")
    return str(path)


def _run(tmp_path, *extra, out="corpus"):
    return lc.main(["--out", str(tmp_path / out), "--writer-model", "fake-model", "--cache", str(tmp_path / "c.sqlite3"),
                    *extra])


def test_dry_run_calls_no_provider_reads_no_key_and_prints_the_split(tmp_path, monkeypatch, capsys):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)

    def unreachable(*_a, **_k):
        raise AssertionError("a dry run must not reach the provider")
    monkeypatch.setattr(llm_writer, "_post_json", unreachable)
    assert lc.main(["--out", str(tmp_path / "x"), "--n", "40", "--writer-model", "W", "--filter-model", "F",
                    "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "no provider called" in out and "writer  W" in out and "filter  F" in out and "40 per language" in out
    assert not (tmp_path / "x").exists() and not (tmp_path / "c.sqlite3").exists()


def test_the_estimate_counts_the_real_prompts_and_the_page_is_longer_than_a_chunk():
    est = lc.estimate(languages=["pt", "en"], n=3, seed=lc.SEED, pages=4, bank=TOPIC_BANK, page_words=lc.PAGE_WORDS,
                      writer_model="W", filter_model="F")
    groups = lc.group_totals(est)
    assert set(groups) == {"writer", "filter"}
    w, f = groups["writer"]["W"], groups["filter"]["F"]
    assert w["calls"] >= 6 * 4 and f["calls"] > 0                      # a section call per page, questions after
    assert w["out"] > 1000 * 6 * 4 * 0.5 and f["in"] > w["in"]         # the filter re-reads long pages many times
    assert all(c > RetrievalConfig().chunk_size for d in est["docs"] for c in d["page_chars"])
    longer = lc.estimate(languages=["pt"], n=3, seed=lc.SEED, pages=4, bank=TOPIC_BANK, page_words=800,
                         writer_model="W", filter_model="F")
    assert lc.group_totals(longer)["filter"]["F"]["in"] > lc.group_totals(
        lc.estimate(languages=["pt"], n=3, seed=lc.SEED, pages=4, bank=TOPIC_BANK, page_words=500,
                    writer_model="W", filter_model="F"))["filter"]["F"]["in"]
    assert lc.chunks_per_page(3200) == 2 and lc.chunks_per_page(1300) == 1


def test_a_real_run_refuses_without_prices_and_a_ceiling_and_aborts_over_it(tmp_path, provider, prices, capsys):
    assert _run(tmp_path, "--limit", "1") == 2 and "--prices and --max-usd" in capsys.readouterr().err
    assert _run(tmp_path, "--limit", "1", "--prices", prices) == 2
    assert _run(tmp_path, "--limit", "1", "--max-usd", "5") == 2
    assert _run(tmp_path, "--limit", "1", "--prices", prices, "--max-usd", "0.000001") == 3
    assert "passes --max-usd" in capsys.readouterr().err
    assert provider == [] and not (tmp_path / "corpus").exists()
    other = tmp_path / "other.json"
    other.write_text(json.dumps({"x": {"input_usd_per_mtok": 1, "output_usd_per_mtok": 1}}), encoding="utf-8")
    assert _run(tmp_path, "--limit", "1", "--prices", str(other), "--max-usd", "5") == 2 and provider == []


def test_limit_is_one_to_five():
    for bad in ("0", "6"):
        with pytest.raises(SystemExit) as e:
            lc.main(["--out", "x", "--writer-model", "W", "--dry-run", "--limit", bad])
        assert e.value.code == 2


def test_a_test_run_writes_long_pages_a_manifest_and_replays_from_its_cache(tmp_path, provider, prices, monkeypatch):
    chunk = RetrievalConfig().chunk_size
    assert _run(tmp_path, "--limit", "2", "--prices", prices, "--max-usd", "50", "--pages", "3") == 0
    for language in ("pt", "en"):
        root = tmp_path / "corpus" / language
        manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
        v1 = manifest["v1"]
        assert manifest["seed"] == lc.SEED and manifest["n"] == 2 and manifest["density"] == "mixed"
        assert manifest["page_words"] == lc.PAGE_WORDS and manifest["multi_hop_rule"] == "unique-topics"
        assert v1["limit"] == 2 and v1["chunk_size"] == chunk and v1["max_usd"] == 50
        assert v1["page_chars"]["min"] > chunk and v1["page_chars"]["pages_not_above_chunk"] == 0
        assert (root / "filter_report.json").exists() and (root / "questions.jsonl").exists()
        assert manifest["llm"]["filter"]["questions"] > 0
    first = {p.relative_to(tmp_path).as_posix(): p.read_bytes() for p in (tmp_path / "corpus").rglob("*")
             if p.is_file() and p.name != "manifest.json"}

    def unreachable(*_a, **_k):
        raise AssertionError("a replay must not reach the provider")
    monkeypatch.setattr(llm_writer, "_post_json", unreachable)
    assert _run(tmp_path, "--limit", "2", "--prices", prices, "--max-usd", "50", "--pages", "3", out="again") == 0
    again = {p.relative_to(tmp_path).as_posix().replace("again/", "corpus/", 1): p.read_bytes()
             for p in (tmp_path / "again").rglob("*") if p.is_file() and p.name != "manifest.json"}
    assert again == first


def test_the_ceiling_stops_a_run_when_the_billed_tokens_pass_it_and_keeps_what_was_paid(tmp_path):
    spent = {"usd": 0.0}
    cache = lc.guarded_cache(0.0001, {"input_usd_per_mtok": 100.0, "output_usd_per_mtok": 100.0}, spent)(tmp_path / "g.sqlite3")
    with pytest.raises(lc.BudgetExceeded):
        cache.put_json("chat", "k", {"prompt_tokens": 1000, "completion_tokens": 100})
    assert spent["usd"] > 0.0001 and cache.get_json("chat", "k") is not None


def test_the_first_documents_of_a_full_run_are_a_test_run(tmp_path, provider, prices):
    assert _run(tmp_path, "--limit", "2", "--prices", prices, "--max-usd", "50", "--pages", "3", out="few") == 0
    assert _run(tmp_path, "--n", "4", "--prices", prices, "--max-usd", "50", "--pages", "3", out="all") == 0
    for language in ("pt", "en"):
        few = {p.name: p.read_bytes() for p in (tmp_path / "few" / language / "docs").glob("*.md")}
        full = {p.name: p.read_bytes() for p in (tmp_path / "all" / language / "docs").glob("*.md")}
        assert len(few) == 2 and len(full) == 4 and all(full[k] == v for k, v in few.items())
