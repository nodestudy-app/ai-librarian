"""The `agy` provider, against a fake executable that imitates the CLI's JSON: the real agy is never called."""

from __future__ import annotations

import importlib.util
import json
import os
import sys
from pathlib import Path

import pytest

from ai_librarian.experiment import llm_writer
from ai_librarian.experiment.llm_writer import AgyChat, AgyError, AgyFatalError
from ai_librarian.retrieval.cache import DiskCache

REPO = Path(__file__).resolve().parents[1]

FAKE = r'''
import json, os, sys
log = os.environ["FAKE_LOG"]
sys.stdin.reconfigure(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8")
if sys.argv[1:] == ["--version"]:
    print("9.9.9"); sys.exit(0)
prompt = sys.stdin.read()
n = len(open(log, encoding="utf-8").read().splitlines()) if os.path.exists(log) else 0
with open(log, "a", encoding="utf-8") as f:
    f.write(json.dumps({"argv": sys.argv[1:], "cwd": os.getcwd(), "prompt": prompt,
                        "keys": [k for k in os.environ if k.endswith("_API_KEY")]}) + "\n")
mode = os.environ.get("FAKE_MODE", "ok")
if mode == "quota":
    print(json.dumps({"status": "ERROR", "response": "Quota exceeded, try again tomorrow"})); sys.exit(1)
if mode == "flaky" and n == 0:
    sys.stderr.write("boom"); sys.exit(1)
if mode == "empty":
    print(json.dumps({"status": "SUCCESS", "response": "  "})); sys.exit(0)
print(json.dumps({"conversation_id": "x", "status": "SUCCESS", "response": "ECO: " + prompt[:20] + "\n", "num_turns": 1,
                  "duration_seconds": 0.1, "usage": {"input_tokens": 100, "output_tokens": 7, "thinking_tokens": 3}}))
'''


@pytest.fixture
def fake(tmp_path, monkeypatch):
    script = tmp_path / "fake_agy.py"
    script.write_text(FAKE, encoding="utf-8")
    log = tmp_path / "calls.jsonl"
    monkeypatch.setenv("FAKE_LOG", str(log))
    monkeypatch.setattr(llm_writer, "agy_command", lambda: [sys.executable, str(script)])
    return log


def calls(log: Path) -> list[dict]:
    return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []


def test_a_call_runs_the_cli_the_documented_way_and_returns_the_response_field(fake, tmp_path, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-not-for-agy")
    chat = AgyChat("gemini-4-hydrogen-low", cache=None)
    assert chat.complete([{"role": "user", "content": "Olá, ação\n\ncom linhas"}], max_tokens=50) == "ECO: Olá, ação\n\ncom linha"
    (call,) = calls(fake)
    assert call["argv"] == ["--model", "gemini-4-hydrogen-low", "--output-format", "json", "--sandbox",
                            "--disable-slash-commands"]
    assert "--dangerously-skip-permissions" not in call["argv"]
    assert call["prompt"] == "Olá, ação\n\ncom linhas"                      # on the standard input, accents and all
    assert call["keys"] == []                                               # no paid key reaches the CLI
    assert not Path(call["cwd"]).is_relative_to(REPO) and os.listdir(call["cwd"]) == []   # empty, outside the repository
    assert chat.call_log[0]["prompt_tokens"] == 100 and chat.call_log[0]["completion_tokens"] == 10
    assert chat.name == "agy:gemini-4-hydrogen-low" and chat.version() == "9.9.9"


def test_an_answer_is_cached_by_provider_model_and_request(fake, tmp_path):
    cache = DiskCache(tmp_path / "c.sqlite")
    msg = [{"role": "user", "content": "abc"}]
    a, b = AgyChat("m1", cache=cache), AgyChat("m1", cache=cache)
    assert a.complete(msg, max_tokens=10) == b.complete(msg, max_tokens=10)
    assert len(calls(fake)) == 1 and b.usage["cached"] == 1
    AgyChat("m2", cache=cache).complete(msg, max_tokens=10)                   # another model is another key
    assert len(calls(fake)) == 2


def test_a_quota_message_is_fatal_and_not_retried(fake, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "quota")
    with pytest.raises(AgyFatalError, match="Quota"):
        AgyChat("m", cache=None, backoff=0).complete([{"role": "user", "content": "x"}], max_tokens=10)
    assert len(calls(fake)) == 1


def test_a_transient_failure_is_retried_and_an_empty_answer_fails_after_the_attempts(fake, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "flaky")
    assert AgyChat("m", cache=None, backoff=0).complete([{"role": "user", "content": "x"}], max_tokens=10).startswith("ECO")
    assert len(calls(fake)) == 2
    monkeypatch.setenv("FAKE_MODE", "empty")
    with pytest.raises(AgyError, match="no text"):
        AgyChat("m", cache=None, backoff=0, attempts=2).complete([{"role": "user", "content": "y"}], max_tokens=10)


def _corpus():
    spec = importlib.util.spec_from_file_location("llm_corpus_agy", REPO / "scripts" / "llm_corpus.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_agy_model_set_loads_with_two_families_and_the_manifest_says_what_the_cli_cannot_control(fake):
    lc = _corpus()
    ms = lc.load_model_set("agy-hydrogen")
    w, f = ms["roles"]["writer"], ms["roles"]["filter"]
    assert (w["provider"], w["family"], f["family"]) == ("agy", "gemini", "claude")
    assert lc.role_is_local(w) and lc.role_is_local(f)                       # no price, no ceiling
    pub = lc.public_role(w, ("model", "revision", "family", "seed"))
    assert pub["provider"] == "agy" and pub["cli_version"] == "9.9.9" and pub["model"] == "gemini-4-hydrogen-low"
    assert pub["temperature_controllable"] is False and pub["seed_controllable"] is False and pub["date"]
    assert isinstance(lc.make_chat(f, None), AgyChat) and lc.role_hash(w) != lc.role_hash(f)


def test_a_timeout_kills_the_process_and_a_locked_directory_never_aborts(fake, monkeypatch, tmp_path):
    slow = tmp_path / "slow.py"
    slow.write_text("import time, sys\nsys.stdin.read(); time.sleep(30)\n", encoding="utf-8")
    monkeypatch.setattr(llm_writer, "agy_command", lambda: [sys.executable, str(slow)])
    chat = AgyChat("m", cache=None, timeout=1, attempts=1)
    with pytest.raises(AgyError, match="timed out"):
        chat.complete([{"role": "user", "content": "x"}], max_tokens=10)
    real = llm_writer.shutil.rmtree
    monkeypatch.setattr(llm_writer.shutil, "rmtree", lambda path, ignore_errors=False, **k: None)   # a directory that stays locked
    monkeypatch.setattr(llm_writer.time, "sleep", lambda s: None)
    llm_writer._remove_dir(chat.workdir)                                      # gives up quietly instead of raising
    monkeypatch.setattr(llm_writer.shutil, "rmtree", real)
    llm_writer._remove_dir(chat.workdir)
    assert not os.path.exists(chat.workdir)
