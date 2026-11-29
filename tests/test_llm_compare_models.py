"""`scripts/llm_compare_models.py`: two model-set runs over the same skeletons, compared by language, with a fake server."""

from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

import pytest

from ai_librarian.experiment import llm_writer

_SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"


def _load(name: str):
    spec = importlib.util.spec_from_file_location(name, _SCRIPTS / f"{name}.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


lc, cmp = _load("llm_corpus"), _load("llm_compare_models")


def label_reply(first: str, violation: str | None = None) -> str:
    """The verifier's reply for a check prompt: every unit that is (part of) a fact is fact:<k>, the other units are links, and
    a unit holding `violation` is new."""
    head = first.split("<section>", 1)[0].split("Facts the section was written from:", 1)[1]
    facts = re.findall(r"^(\d+)\. (.+)$", head, re.M)
    page = first.split("<section>\n", 1)[1].split("\n</section>", 1)[0]
    lines = []
    for n, u in enumerate((x.strip() for x in re.split(r"(?m)^\[\d+\] ", page)[1:]), start=1):
        k = next((k for k, f in facts if u in f or f in u), None)
        lines.append(f'{n} | new | "{u}"' if violation and violation in u else f"{n} | fact:{k}" if k else f"{n} | link")
    return "\n".join(lines)


def _server(calls: list, *, bad_filter: str | None = None):
    """A fake chat server: every model writes the page at the asked length; the model `bad_filter` finds the text
    short of the fact in every answer (NOT_DEDUCIBLE), any other accepts what the page states."""
    def fake(url, payload, **_):
        calls.append(payload)
        first, last = payload["messages"][0]["content"], payload["messages"][-1]["content"]
        if first.startswith("You label the sentences"):
            content = label_reply(first)      # rule 2: every page follows its facts
        elif first.startswith("You are writing one section"):
            facts = re.findall(r"^\d+\. (.+)$", first.split("Structure:", 1)[0], re.M)
            words = int(re.search(r"About (\d+) words", first).group(1))
            structure = re.search(r"^Structure: (.+)$", first, re.M).group(1)
            block = {"one markdown table": "| a | b |\n|---|---|\n| 1 | 2 |", "one markdown list": "- um\n- dois",
                     "a short derivation": "$$\nx = y\n$$"}
            extra = next((b for k, b in block.items() if structure.startswith(k)), "")
            filler = " ".join(f"Frase de apoio {i} repete o que foi dito." for i in range(words // 8))
            content = "\n".join(facts) + ("\n\n" + extra if extra else "") + "\n\n" + filler.replace(". ", ".\n")
        elif "Write one question" in last:
            facts = [re.sub(r'^"[^"]*": ', "", line) for line in last.split("\n\n")[0].splitlines()[1:]]
            content = "Pergunta: como se explica " + " || ".join(facts) + "?"
        elif last.startswith("Answer the question using only"):
            fragment = last.split("<text>\n", 1)[1].split("\n</text>", 1)[0]
            asked = last.rsplit("Question: ", 1)[1].removeprefix("como se explica ").removesuffix("?").split(" || ")
            content = "A resposta está no texto." if all(f in fragment for f in asked) else "INSUFFICIENT"
        else:
            content = "NOT_DEDUCIBLE" if payload["model"] == bad_filter else "ACCEPT"
        return {"choices": [{"message": {"content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 1000, "completion_tokens": 100}}
    return fake


def _toml(tmp_path, name, filt_id, filt_family):
    path = tmp_path / f"{name}.toml"
    role = 'provider = "vllm"\nrevision = "r1"\nbase_url = "http://{h}:8000/v1"\nfamily = "{f}"\nseed = 1\nhf_id = "{i}"\n'
    path.write_text(f'name = "{name}"\n[writer]\n' + role.format(h="lab3", f="mistral", i="org/mistral-w") + "[filter]\n"
                    + role.format(h="lab7", f=filt_family, i=filt_id), encoding="utf-8")
    return str(path)


@pytest.fixture
def two_runs(tmp_path, monkeypatch):
    calls: list = []
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.setattr(llm_writer, "_post_json", _server(calls, bad_filter="org/gemma-strict"))
    runs = {}
    for name, fid, fam in (("lenient", "org/qwen-f", "qwen"), ("strict", "org/gemma-strict", "gemma")):
        assert lc.main(["--model-set", _toml(tmp_path, name, fid, fam), "--runs-dir", str(tmp_path / "runs"), "--limit", "2",
                        "--pages", "3", "--words-per-fact", "400", "--cache", str(tmp_path / "c.sqlite3")] +
                       (["--reuse-write", str(runs["lenient"])] if name == "strict" else [])) == 0
        runs[name] = tmp_path / "runs" / name / str(lc.SEED)
    return runs, calls


def test_the_comparison_reports_acceptance_pages_outside_proposals_and_tokens_by_language(two_runs, tmp_path):
    runs, _ = two_runs
    md, js = tmp_path / "cmp.md", tmp_path / "cmp.json"
    assert cmp.main([str(runs["lenient"]), str(runs["strict"]), "--md", str(md), "--json", str(js)]) == 0
    result = json.loads(js.read_text(encoding="utf-8"))
    assert result["chunk_size"] == lc.CHUNK_SIZE and set(result["languages"]) == {"pt", "en"}
    for language, (a, b) in result["languages"].items():
        assert (a["set"], b["set"]) == ("lenient", "strict") and a["skeletons_sha256"] == b["skeletons_sha256"]
        assert a["accepted_rate"] == 1.0 and a["docs_fully_accepted_rate"] == 1.0 and a["outside_skeleton"] == 0
        assert b["accepted"] == 0 and b["outside_skeleton"] == b["questions"] > 0 and b["docs_fully_accepted"] == 0
        assert a["pages"]["pages_above_chunk"] == a["pages"]["pages"] > 0 and a["pages"]["min"] > lc.CHUNK_SIZE
        assert a["writer"]["family"] == "mistral" and b["filter"]["family"] == "gemma"
        assert b["write"] == a["write"]                                        # the strict run reused the lenient write
        assert a["filter_stage"]["prompt_tokens"] > 0 and a["filter_stage"]["by_role"]["filter"]["live_calls"] > 0
        assert b["filter_stage"]["by_role"]["asker"]["live_calls"] == 0        # its questions came from the cache
    text = md.read_text(encoding="utf-8")
    assert "## pt" in text and "## en" in text and "lenient" in text and "NOT_DEDUCIBLE" in text and "2000" in text


def test_runs_over_different_skeletons_are_not_compared(two_runs, tmp_path, capsys):
    runs, _ = two_runs
    other = tmp_path / "other"
    for language in ("pt", "en"):
        (other / language).mkdir(parents=True)
        for name in ("manifest.json", "filter_report.json"):
            (other / language / name).write_bytes((runs["lenient"] / "filter" / language / name).read_bytes())
        (other / language / "docs").mkdir()
        (other / language / "skeletons").mkdir()
        for p in (runs["lenient"] / "filter" / language / "docs").glob("*.md"):
            (other / language / "docs" / p.name).write_bytes(p.read_bytes())
        for p in (runs["lenient"] / "filter" / language / "skeletons").glob("*.json"):
            (other / language / "skeletons" / p.name).write_text(p.read_text(encoding="utf-8").replace("seed", "sEEd"),
                                                                 encoding="utf-8")
    assert cmp.main([str(runs["lenient"]), str(other)]) == 2 and "same skeletons" in capsys.readouterr().err
    assert cmp.main([str(runs["lenient"]), str(other), "--allow-different-skeletons", "--languages", "pt"]) == 0


def test_a_run_without_a_filtered_corpus_is_an_error(tmp_path, capsys):
    (tmp_path / "empty").mkdir()
    assert cmp.main([str(tmp_path / "empty"), str(tmp_path / "empty")]) == 2
    assert "filter" in capsys.readouterr().err
