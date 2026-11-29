"""The `codex` provider, against a fake executable that imitates `codex exec --json -o FILE -`: the real codex is never called."""

from __future__ import annotations

import importlib.util
import json
import os
import sys
from pathlib import Path

import pytest

from ai_librarian.experiment import llm_writer
from ai_librarian.experiment.llm_writer import CodexChat, CodexError, CodexFatalError
from ai_librarian.retrieval.cache import DiskCache

REPO = Path(__file__).resolve().parents[1]

FAKE = r'''
import json, os, sys
log = os.environ["FAKE_LOG"]
sys.stdin.reconfigure(encoding="utf-8"); sys.stdout.reconfigure(encoding="utf-8")
if sys.argv[1:] == ["--version"]:
    print("codex-cli 9.9.9"); sys.exit(0)
prompt = sys.stdin.read()
n = len(open(log, encoding="utf-8").read().splitlines()) if os.path.exists(log) else 0
with open(log, "a", encoding="utf-8") as f:
    f.write(json.dumps({"argv": sys.argv[1:], "cwd": os.getcwd(), "prompt": prompt,
                        "keys": [k for k in os.environ if k.endswith("_API_KEY")]}) + "\n")
mode = os.environ.get("FAKE_MODE", "ok")
def ev(**k): print(json.dumps(k))
ev(type="thread.started", thread_id="t")
ev(type="turn.started")
if mode == "quota":
    ev(type="turn.failed", error={"message": "You've hit your usage limit. Try again later."}); sys.exit(1)
if mode == "model":
    ev(type="turn.failed", error={"message": "The 'luna' model is not supported when using Codex with a ChatGPT account."}); sys.exit(1)
if mode == "flaky" and n == 0:
    sys.stderr.write("boom"); sys.exit(1)
if mode == "empty":
    ev(type="item.completed", item={"type": "agent_message", "text": " "}); ev(type="turn.completed", usage={}); sys.exit(0)
text = "ECO: " + prompt[:20] + "\n"
if mode != "nofile":
    out = sys.argv[sys.argv.index("-o") + 1]
    open(out, "w", encoding="utf-8").write(text)
ev(type="item.completed", item={"type": "agent_message", "text": text.strip()})
ev(type="turn.completed", usage={"input_tokens": 100, "output_tokens": 7, "reasoning_output_tokens": 3})
'''


@pytest.fixture
def fake(tmp_path, monkeypatch):
    script = tmp_path / "fake_codex.py"
    script.write_text(FAKE, encoding="utf-8")
    log = tmp_path / "calls.jsonl"
    monkeypatch.setenv("FAKE_LOG", str(log))
    monkeypatch.setattr(llm_writer, "codex_command", lambda: [sys.executable, str(script)])
    return log


def calls(log: Path) -> list[dict]:
    return [json.loads(x) for x in log.read_text(encoding="utf-8").splitlines()] if log.exists() else []


def test_a_call_runs_codex_exec_read_only_in_an_empty_directory_and_returns_the_last_message(fake, monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-not-for-codex")
    chat = CodexChat("gpt-6-luna", cache=None)
    assert chat.complete([{"role": "user", "content": "Olá, ação\n\ncom linhas"}], max_tokens=50) == "ECO: Olá, ação\n\ncom linha"
    (call,) = calls(fake)
    argv = call["argv"]
    assert argv[:7] == ["exec", "-m", "gpt-6-luna", "-s", "read-only", "--skip-git-repo-check", "--ephemeral"]
    assert argv[-1] == "-" and "--json" in argv and "-o" in argv
    assert not any("dangerously" in a for a in argv)
    assert call["prompt"] == "Olá, ação\n\ncom linhas" and call["keys"] == []
    assert not Path(call["cwd"]).is_relative_to(REPO)
    assert chat.call_log[0]["prompt_tokens"] == 100 and chat.call_log[0]["completion_tokens"] == 10
    assert chat.name == "codex:gpt-6-luna" and chat.version() == "codex-cli 9.9.9"


def test_the_json_event_is_the_fallback_when_the_output_file_is_missing(fake, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "nofile")
    assert CodexChat("m", cache=None).complete([{"role": "user", "content": "abc"}], max_tokens=5) == "ECO: abc"


def test_an_answer_is_cached_by_provider_model_and_request(fake, tmp_path):
    cache = DiskCache(tmp_path / "c.sqlite")
    msg = [{"role": "user", "content": "abc"}]
    a, b = CodexChat("m1", cache=cache), CodexChat("m1", cache=cache)
    assert a.complete(msg, max_tokens=10) == b.complete(msg, max_tokens=10)
    assert len(calls(fake)) == 1 and b.usage["cached"] == 1
    CodexChat("m2", cache=cache).complete(msg, max_tokens=10)
    assert len(calls(fake)) == 2
    assert llm_writer.cache_key("codex", {"a": 1}) != llm_writer.cache_key("agy", {"a": 1})


@pytest.mark.parametrize("mode,match", [("quota", "usage limit"), ("model", "not supported")])
def test_quota_authentication_and_unsupported_model_are_fatal_and_not_retried(fake, monkeypatch, mode, match):
    monkeypatch.setenv("FAKE_MODE", mode)
    with pytest.raises(CodexFatalError, match=match):
        CodexChat("m", cache=None, backoff=0).complete([{"role": "user", "content": "x"}], max_tokens=10)
    assert len(calls(fake)) == 1


def test_a_transient_failure_is_retried_and_an_empty_answer_fails(fake, monkeypatch):
    monkeypatch.setenv("FAKE_MODE", "flaky")
    assert CodexChat("m", cache=None, backoff=0).complete([{"role": "user", "content": "x"}], max_tokens=10).startswith("ECO")
    assert len(calls(fake)) == 2
    monkeypatch.setenv("FAKE_MODE", "empty")
    with pytest.raises(CodexError, match="no text"):
        CodexChat("m", cache=None, backoff=0, attempts=2).complete([{"role": "user", "content": "y"}], max_tokens=10)


def test_a_timeout_kills_the_process(fake, monkeypatch, tmp_path):
    slow = tmp_path / "slow.py"
    slow.write_text("import time, sys\nsys.stdin.read(); time.sleep(30)\n", encoding="utf-8")
    monkeypatch.setattr(llm_writer, "codex_command", lambda: [sys.executable, str(slow)])
    with pytest.raises(CodexError, match="timed out"):
        CodexChat("m", cache=None, timeout=1, attempts=1).complete([{"role": "user", "content": "x"}], max_tokens=10)


def _corpus():
    spec = importlib.util.spec_from_file_location("llm_corpus_codex", REPO / "scripts" / "llm_corpus.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_the_codex_model_set_has_two_families_and_the_manifest_records_the_declared_family(fake):
    lc = _corpus()
    ms = lc.load_model_set("agy-hydrogen-codex")
    w, f = ms["roles"]["writer"], ms["roles"]["filter"]
    assert (w["provider"], f["provider"], w["family"], f["family"]) == ("agy", "codex", "gemini", "openai")
    assert lc.role_is_local(f) and isinstance(lc.make_chat(f, None), CodexChat)
    pub = lc.public_role(f, ("model", "revision", "family", "seed"))
    assert pub["provider"] == "codex" and pub["cli_version"] == "codex-cli 9.9.9" and pub["family_declared"] is True
    assert pub["temperature_controllable"] is False and pub["seed_controllable"] is False and pub["date"]
    assert pub["family_in_model_name"] is True            # gpt-6-luna names its family too


def test_a_cli_model_id_without_its_family_may_declare_it_but_an_http_role_may_not(fake, tmp_path):
    lc = _corpus()
    cli = ('[writer]\nprovider="agy"\nmodel="gemini-4-hydrogen-low"\nfamily="gemini"\n'
           '[filter]\nprovider="codex"\nmodel="luna"\nfamily="openai"\n')
    p = tmp_path / "s.toml"
    p.write_text(cli, encoding="utf-8")
    f = lc.load_model_set(str(p))["roles"]["filter"]
    pub = lc.public_role(f, ("model", "family"))
    assert pub["family_declared"] is True and pub["family_in_model_name"] is False
    p.write_text('[writer]\nprovider="agy"\nmodel="gemini-4-hydrogen-low"\nfamily="gemini"\n'
                 '[filter]\nprovider="vllm"\nbase_url="http://localhost:8000/v1"\nrevision="x"\nmodel="luna"\nfamily="openai"\n',
                 encoding="utf-8")
    with pytest.raises(lc.ModelSetError, match="appears neither"):
        lc.load_model_set(str(p))
