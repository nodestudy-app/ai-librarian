"""The factuality half of E1, with a fake answerer: no key and no provider."""

import argparse
import importlib.util
import json
from pathlib import Path

import pytest

from ai_librarian import cli

_SPEC = importlib.util.spec_from_file_location(
    "run_factuality", Path(__file__).resolve().parents[1] / "scripts" / "run_factuality.py")
run_factuality = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(run_factuality)


class FakeChat:
    """Answers with the fact when the text holds it, INSUFFICIENT otherwise, and accepts any answer it gave."""
    name = "fake"

    def __init__(self, facts):
        self.facts, self.calls = facts, 0

    def complete(self, messages, *, max_tokens):
        self.calls += 1
        prompt = messages[0]["content"]
        text = prompt.split("<text>", 1)[1].split("</text>", 1)[0]
        if "check whether an answer" in prompt:
            return "ACCEPT"
        found = [f for f in self.facts if f in text]
        return found[0] if found else "INSUFFICIENT"


@pytest.fixture
def corpus(tmp_path):
    out = tmp_path / "c"
    assert cli.main(["corpus", "--out", str(out), "--n", "3", "--seed", "7", "--pages", "4"]) == 0
    return out


def _arm(corpus, tmp_path, arm):
    name = run_factuality._file_name(arm)
    assert cli.main(["arm", "--arm", arm, "--corpus", str(corpus), "--report", str(tmp_path / f"{arm}.json"),
                     "--passages", str(tmp_path / "p" / name), "--embedder", "hashing", "--reranker", "overlap",
                     "--context-model", "section", "--no-cache"]) == 0


def test_arm_writes_the_text_it_sends(corpus, tmp_path):
    _arm(corpus, tmp_path, "B")
    report = json.loads((tmp_path / "B.json").read_text(encoding="utf-8"))
    passages = run_factuality.load_passages(tmp_path / "p" / "B.jsonl")
    assert set(passages) == {r["item_id"] for r in report["rows"]}
    for row in report["rows"]:
        got = [{"file": p["file"], "page": p["page"]} for p in passages[row["item_id"]]]
        assert got == row["got"]
        assert all(p["text"] for p in passages[row["item_id"]])


def test_items_carry_both_facts_of_a_multi_hop_question(corpus):
    items = run_factuality.load_items(corpus)
    lines = [json.loads(x) for x in (corpus / "questions.jsonl").read_text(encoding="utf-8").splitlines() if x]
    assert [i["id"] for i in items] == [q["id"] for q in lines]
    assert all(i["reference"] for i in items)
    multi = [i for i in items if i["kind"] == "multi_hop"]
    if multi:
        q = next(q for q in lines if q["id"] == multi[0]["id"])
        assert "+" in q["fact_id"]


def test_run_scores_compares_and_writes(corpus, tmp_path):
    for arm in ("B", "A+", "C"):
        _arm(corpus, tmp_path, arm)
    items = run_factuality.load_items(corpus)
    chat = FakeChat([i["reference"] for i in items if i["kind"] != "multi_hop"])
    a = argparse.Namespace(corpus=corpus, passages=tmp_path / "p", out=tmp_path / "out", arms="B,A+,C,F",
                           margin=0.02, boot_seed=1, n_boot=50)
    assert run_factuality.run(a, chat) == 0
    result = json.loads((tmp_path / "out" / "factuality.json").read_text(encoding="utf-8"))
    assert set(result["aggregates"]) == {"B", "A+", "C"}           # F had no passages and is skipped
    for g in result["aggregates"].values():
        assert g["n"] == len(items) and 0 <= g["factuality"] <= 1
        assert sum(g["verdicts"].values()) == g["n"]
    vs_a_plus = next(c for c in result["comparisons"] if c["b"] == "A+")
    assert vs_a_plus["within_margin"] == (vs_a_plus["low"] > -0.02)
    assert not any("within_margin" in c for c in result["comparisons"] if c["b"] != "A+")
    assert "compression_vs_A+" in result["aggregates"]["B"]
    assert (tmp_path / "out" / "factuality.md").read_text(encoding="utf-8").startswith("| braço |")


def test_judging_in_parallel_gives_the_same_report_and_resamples_documents(corpus, tmp_path):
    for arm in ("B", "A+"):
        _arm(corpus, tmp_path, arm)
    items = run_factuality.load_items(corpus)
    results = []
    for workers in (1, 4):
        chat = FakeChat([i["reference"] for i in items if i["kind"] != "multi_hop"])
        a = argparse.Namespace(corpus=corpus, passages=tmp_path / "p", out=tmp_path / f"out{workers}", arms="B,A+",
                               margin=0.02, boot_seed=1, n_boot=50, workers=workers)
        assert run_factuality.run(a, chat) == 0
        results.append(json.loads((tmp_path / f"out{workers}" / "factuality.json").read_text(encoding="utf-8")))
    assert results[0]["aggregates"] == results[1]["aggregates"]
    assert results[0]["comparisons"] == results[1]["comparisons"]
    c = results[0]["comparisons"][0]
    assert c["unit"] == "document" and c["documents"] <= c["n"] and set(c["by_item"]) == {"low", "high"}


def test_the_report_names_the_corpus_the_code_and_the_runs_it_scored(corpus, tmp_path):
    """Every report carries seed, n, n_boot, the writer and the fact bank hash (README.md, Reproducibility); this one also carries
    the sha256 of each arm's passages, which the arm's own report records, so the two name the same run."""
    for arm in ("B", "A+"):
        _arm(corpus, tmp_path, arm)
    items = run_factuality.load_items(corpus)
    a = argparse.Namespace(corpus=corpus, passages=tmp_path / "p", out=tmp_path / "out", arms="B,A+",
                           margin=0.02, boot_seed=1, n_boot=20, seed=3)
    assert run_factuality.run(a, FakeChat([i["reference"] for i in items])) == 0
    result = json.loads((tmp_path / "out" / "factuality.json").read_text(encoding="utf-8"))
    manifest = json.loads((corpus / "manifest.json").read_text(encoding="utf-8"))
    for key in ("seed", "n", "writer", "bank_sha256"):
        assert result["workload"][key] == manifest[key]
    assert result["n_boot"] == 20 and result["model_seed"] == 3 and "code_commit" in result
    for arm in ("B", "A+"):
        report = json.loads((tmp_path / f"{arm}.json").read_text(encoding="utf-8"))
        assert result["passages"][arm] == report["passages"]["sha256"]


def test_missing_passages_for_an_item_is_refused(corpus):
    items = run_factuality.load_items(corpus)
    with pytest.raises(SystemExit):
        run_factuality.score_arm(FakeChat([]), items, {})
