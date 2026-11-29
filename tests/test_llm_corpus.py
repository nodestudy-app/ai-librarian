"""`scripts/llm_corpus.py`: the v1 corpus by the LLM writer, with the provider replaced by a fake.

What is pinned: --dry-run reaches no provider and needs no key; a real run refuses to start without a price table and
a ceiling and aborts when the estimate passes it; --limit is 1 to 5; the pages the run writes are longer than the
chunk; the manifest names the page length, the chunk and the prices; a second run replays from the SQLite cache; and
the documents of a test run are the first documents of the full run."""

from __future__ import annotations

import importlib.util
import json
import re
import sys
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


def _provider(calls: list):
    """An OpenAI-shaped chat endpoint that writes the page at the length it is asked for."""
    def fake(url, payload, **_):
        calls.append(payload)
        first, last = payload["messages"][0]["content"], payload["messages"][-1]["content"]
        if first.startswith("You label the sentences"):
            content = label_reply(first)
        elif first.startswith("You are writing one section"):
            facts = re.findall(r"^\d+\. (.+)$", first.split("Structure:", 1)[0], re.M)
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
    return lc.main(["--out", str(tmp_path / out), "--writer-model", "fake-model", "--allow-same-filter", "--cache", str(tmp_path / "c.sqlite3"),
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


# --- local vLLM servers (openai-compat:<model>@<base_url>) ----------------------------------------------------

_SPEC = "openai-compat:org/mistral-writer@http://lab7:8001/v1"
_SPEC_F = "openai-compat:org/qwen-filter@http://lab7:8002/v1"


def _local_run(tmp_path, *extra, out="local", writer=_SPEC, filt=_SPEC_F):
    return lc.main(["--out", str(tmp_path / out), "--writer-model", writer, "--filter-model", filt,
                    "--writer-revision", "w-rev-1", "--filter-revision", "f-rev-1", "--limit", "1", "--pages", "3",
                    "--cache", str(tmp_path / "local.sqlite3"), *extra])


@pytest.fixture
def local_provider(monkeypatch):
    """The fake server again, with no key in the environment and every request recorded with its url and key."""
    seen: list = []
    fake = _provider([])
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_BASE_URL", raising=False)

    def post(url, payload, **kw):
        seen.append((url, payload, kw.get("api_key")))
        return fake(url, payload, **kw)
    monkeypatch.setattr(llm_writer, "_post_json", post)
    return seen


def test_the_provider_syntax_splits_the_model_from_its_server():
    assert lc.parse_model_spec(_SPEC) == ("org/mistral-writer", "http://lab7:8001/v1")
    assert lc.parse_model_spec("plain-model") == ("plain-model", None) and lc.parse_model_spec(None) == (None, None)
    for bad in ("openai-compat:org/mistral-writer", "openai-compat:@http://x/v1", "openai-compat:m@lab7:8001"):
        with pytest.raises(ValueError):
            lc.parse_model_spec(bad)


def test_a_local_run_needs_no_key_no_prices_and_records_time_tokens_and_throughput(tmp_path, local_provider):
    assert _local_run(tmp_path) == 0
    assert local_provider and all(k == "EMPTY" and u.startswith(("http://lab7:8001/v1/", "http://lab7:8002/v1/"))
                                  for u, _, k in local_provider)
    assert all(p["temperature"] == 0 and p["seed"] == lc.SEED and "revision" not in p for _, p, _ in local_provider)
    assert {p["model"] for _, p, _ in local_provider} == {"org/mistral-writer", "org/qwen-filter"}
    for language in ("pt", "en"):
        m = json.loads((tmp_path / "local" / language / "manifest.json").read_text(encoding="utf-8"))
        assert (m["llm"]["writer_revision"], m["llm"]["filter_revision"]) == ("w-rev-1", "f-rev-1")
        assert m["llm"]["seed"] == lc.SEED and m["llm"]["temperature"] == 0
        loc = m["v1"]["local"]
        assert "estimate_usd" not in m["v1"] and "max_usd" not in m["v1"]
        assert loc["wall_seconds"] >= 0 and loc["live_calls"] == len(loc["calls"]) > 0
        assert loc["prompt_tokens"] == 1000 * loc["live_calls"] and loc["completion_tokens"] == 100 * loc["live_calls"]
        assert {c["role"] for c in loc["calls"]} == {"writer", "filter"}
        assert all(c["prompt_tokens"] == 1000 and c["completion_tokens"] == 100 and c["seconds"] >= 0 for c in loc["calls"])
        assert loc["by_role"]["writer"]["revision"] == "w-rev-1" and loc["by_role"]["filter"]["model"] == "org/qwen-filter"
        assert loc["mean_tokens_per_s"] is None or loc["mean_tokens_per_s"] > 0


def test_the_revision_is_in_the_cache_key_and_is_required(tmp_path, local_provider, capsys):
    assert _local_run(tmp_path) == 0
    first = len(local_provider)
    assert _local_run(tmp_path, out="replay") == 0 and len(local_provider) == first        # same revision: replayed
    assert lc.main(["--out", str(tmp_path / "r2"), "--writer-model", _SPEC, "--filter-model", _SPEC_F, "--limit", "1",
                    "--pages", "3", "--cache", str(tmp_path / "local.sqlite3"), "--writer-revision", "w-rev-2",
                    "--filter-revision", "f-rev-1"]) == 0
    assert len(local_provider) > first                                                     # another checkpoint: asked again
    with pytest.raises(SystemExit) as e:
        lc.main(["--out", str(tmp_path / "r3"), "--writer-model", _SPEC, "--limit", "1"])
    assert e.value.code == 2 and "--writer-revision" in capsys.readouterr().err


def test_a_hosted_openai_compat_server_still_needs_prices_and_a_key(tmp_path, local_provider, capsys):
    hosted = "openai-compat:m@https://api.example.com/v1"
    assert lc.main(["--out", str(tmp_path / "h"), "--writer-model", hosted, "--writer-revision", "r", "--limit", "1",
                    "--allow-same-filter"]) == 2
    assert "--prices and --max-usd" in capsys.readouterr().err and local_provider == []


def test_the_review_packet_is_split_by_language_and_carries_the_gemini_test_beside_it(tmp_path, local_provider):
    spec = importlib.util.spec_from_file_location("llm_review_packet", Path(lc.__file__).with_name("llm_review_packet.py"))
    rp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(rp)
    assert _local_run(tmp_path) == 0
    assert rp.main([str(tmp_path / "local")]) == 0
    old = rp.COMPARE
    for language in ("pt", "en"):
        text = (tmp_path / "local" / f"REVIEW_{language}.md").read_text(encoding="utf-8")
        assert f"({language})" in text and "Comparação" in text and "2026-09-28" in text
        assert f"synth_{language}_mixed_{lc.SEED}_000" in text.split("Comparação", 1)[0]
        if old.exists():
            assert "gemini-3.8-flash" in text.split("Comparação", 1)[1]
    other = tmp_path / "local" / "REVIEW_pt.md"
    assert "synth_en" not in other.read_text(encoding="utf-8")


def test_the_serve_plan_prints_commands_and_demands_every_checkpoint_id(capsys):
    spec = importlib.util.spec_from_file_location("vllm_serve_plan", Path(lc.__file__).with_name("vllm_serve_plan.py"))
    plan = importlib.util.module_from_spec(spec)
    sys.modules["vllm_serve_plan"] = plan                      # a dataclass looks its module up by name
    spec.loader.exec_module(plan)
    with pytest.raises(SystemExit) as e:
        plan.main(["--only", "gemma4-31b"])
    assert "gemma4-31b" in str(e.value)
    assert plan.main(["--only", "gemma4-31b", "qwen3.8-27b", "--hf-id", "gemma4-31b=a/g", "--revision", "gemma4-31b=r1",
                      "--hf-id", "qwen3.8-27b=b/q", "--revision", "qwen3.8-27b=r2"]) == 0
    out = capsys.readouterr().out
    for needle in ("vllm serve a/g --revision r1", "--max-model-len 8192", "--gpu-memory-utilization", "--quantization awq",
                   "--port 8001", "--port 8002", "openai-compat:a/g@http://localhost:8001/v1", "--writer-revision r1",
                   "VRAM", "estimate", "scripts/llm_corpus.py"):
        assert needle in out or needle.lower() in out.lower()


# --- model sets: stages, reuse, families, one GPU ---------------------------------------------------------------

_ROLE = ('provider = "vllm"\nhf_id = "{id}"\nrevision = "{rev}"\nquantization = "awq"\nbase_url = "{url}"\n'
         'family = "{family}"\nseed = 20260915\nmax_model_len = 16384\n')


def _toml(tmp_path, name, writer=("org/mistral-w", "wr1", "http://lab3:8003/v1", "mistral"),
          filt=("org/qwen-f", "fr1", "http://lab7:8002/v1", "qwen")):
    def role(tag, v):
        return f"[{tag}]\n" + _ROLE.format(id=v[0], rev=v[1], url=v[2], family=v[3])
    path = tmp_path / f"{name}.toml"
    path.write_text(f'name = "{name}"\n' + role("writer", writer) + role("filter", filt), encoding="utf-8")
    return str(path)


def _set_run(tmp_path, ref, *extra):
    return lc.main(["--model-set", ref, "--runs-dir", str(tmp_path / "runs"), "--cache", str(tmp_path / "set.sqlite3"),
                    "--limit", "1", "--pages", "3", *extra])


def _run_dir(tmp_path, name):
    return tmp_path / "runs" / name / str(lc.SEED)


def _models_of(calls):
    return [p["model"] for _, p, _ in calls]


def test_the_shipped_model_sets_load_and_the_option_one_ids_are_still_todo():
    one = lc.load_model_set("opcao1")
    assert one["roles"]["writer"]["family"] != one["roles"]["filter"]["family"]
    assert {"generator", "judge", "context"} <= set(one["roles"])
    lc.ensure_ready(one, ("writer", "filter"))          # the roles that are served carry no TODO
    assert not lc.pending_fields(one["roles"]["writer"]) and not lc.pending_fields(one["roles"]["filter"])
    assert "10." + "23." not in Path(one["path"]).read_text(encoding="utf-8")           # the repo is public: no internal IP
    gem = lc.load_model_set("gemini-api")
    assert (gem["roles"]["writer"]["model"], gem["roles"]["filter"]["model"]) == ("gemini-3.8-flash", "qwen3.8-flash")
    assert not lc.role_is_local(gem["roles"]["writer"]) and gem["roles"]["writer"]["seed"] is None
    lc.ensure_ready(gem, ("writer", "filter"))


def test_a_model_set_is_validated(tmp_path):
    same = _toml(tmp_path, "same", filt=("org/mistral-f", "fr1", "http://lab7:8002/v1", "Mistral"))
    with pytest.raises(lc.ModelSetError, match="writer and filter.*differ"):
        lc.load_model_set(same)
    ok = _toml(tmp_path, "ok")
    assert lc.load_model_set(ok)["roles"]["filter"]["revision"] == "fr1"
    text = Path(ok).read_text(encoding="utf-8")
    Path(ok).write_text(text.replace('revision = "wr1"\n', ""), encoding="utf-8")
    with pytest.raises(lc.ModelSetError, match="needs `revision`"):
        lc.load_model_set(ok)
    Path(ok).write_text(text + "[generator]\n" + _ROLE.format(id="gemma-g", rev="1", url="http://a:1/v1", family="gemma")
                        + "[judge]\n" + _ROLE.format(id="gemma-j", rev="1", url="http://b:1/v1", family="Gemma"), encoding="utf-8")
    with pytest.raises(lc.ModelSetError, match="generator and judge"):
        lc.load_model_set(ok)
    Path(ok).write_text(text.replace("seed = 20260915", "temperature = 0.7\nseed = 1", 1), encoding="utf-8")
    with pytest.raises(lc.ModelSetError, match="temperature"):
        lc.load_model_set(ok)


def test_facts_per_page_and_bank_reach_the_shared_skeletons_the_manifests_and_the_hash(tmp_path, local_provider):
    ref = _toml(tmp_path, "setF")
    bank = str(lc.Path(__file__).resolve().parents[1] / "configs" / "fact_banks" / "banco-v2.json")
    assert _set_run(tmp_path, ref, "--bank", bank, "--facts-per-page", "3,4") == 0
    shared = tmp_path / "runs" / "_shared" / str(lc.SEED)
    meta = json.loads((shared / "shared.json").read_text(encoding="utf-8"))
    assert meta["facts_per_page"] == [3, 4]
    sk = json.loads(next((shared / "skeletons" / "pt").glob("*.json")).read_text(encoding="utf-8"))
    assert all(3 <= len(s["facts"]) <= 4 for s in sk["sections"])
    run = _run_dir(tmp_path, "setF")
    for stage in ("write", "filter"):
        m = json.loads((run / stage / "pt" / "manifest.json").read_text(encoding="utf-8"))
        assert m["facts_per_page"] == [3, 4]
    # another draw is another corpus: the shared stage refuses to mix them
    with pytest.raises(SystemExit):
        _set_run(tmp_path, ref, "--bank", bank, "--facts-per-page", "1,2")


def test_a_model_set_run_writes_each_stage_to_its_own_directory_and_a_rerun_calls_nothing(tmp_path, local_provider, capsys):
    ref = _toml(tmp_path, "setA")
    assert _set_run(tmp_path, ref) == 0
    run = _run_dir(tmp_path, "setA")
    shared = tmp_path / "runs" / "_shared" / str(lc.SEED)
    assert (shared / "bank.json").exists() and len(list((shared / "skeletons" / "pt").glob("*.json"))) == 1
    for language in ("pt", "en"):
        w = json.loads((run / "write" / language / "manifest.json").read_text(encoding="utf-8"))
        f = json.loads((run / "filter" / language / "manifest.json").read_text(encoding="utf-8"))
        assert w["stage"] == "write" and w["role_sha256"] == lc.role_hash(lc.load_model_set(ref)["roles"]["writer"])
        assert f["stage"] == "filter" and f["write"]["config_hash"] == w["config_hash"] and f["roles"]["filter"]["family"] == "qwen"
        assert (run / "filter" / language / "questions.jsonl").exists() and (run / "review" / f"REVIEW_{language}.md").exists()
        assert w["report"]["by_role"]["writer"]["live_calls"] > 0 and f["v1"]["report"]["by_role"]["filter"]["live_calls"] > 0
    assert {"org/mistral-w", "org/qwen-f"} == set(_models_of(local_provider))
    first = len(local_provider)
    mtime = (run / "filter" / "pt" / "manifest.json").stat().st_mtime_ns
    capsys.readouterr()
    assert _set_run(tmp_path, ref) == 0
    out = capsys.readouterr().out
    assert len(local_provider) == first and "write is up to date" in out and "filter is up to date" in out
    assert (run / "filter" / "pt" / "manifest.json").stat().st_mtime_ns == mtime
    assert _set_run(tmp_path, ref, "--force") == 0 and len(local_provider) == first        # redone, but from the cache


def test_changing_only_the_filter_reuses_the_write_and_repeats_no_call(tmp_path, local_provider):
    a = _toml(tmp_path, "setA")
    b = _toml(tmp_path, "setB", filt=("org/gemma-f2", "fr2", "http://lab8:8002/v1", "gemma"))
    assert _set_run(tmp_path, a) == 0
    before = len(local_provider)
    assert _set_run(tmp_path, b, "--reuse-write", str(_run_dir(tmp_path, "setA"))) == 0
    new = local_provider[before:]
    assert new and set(_models_of(new)) == {"org/gemma-f2"}                          # no section written, no question asked again
    assert not (_run_dir(tmp_path, "setB") / "write").exists()
    f = json.loads((_run_dir(tmp_path, "setB") / "filter" / "pt" / "manifest.json").read_text(encoding="utf-8"))
    assert f["write"]["set"] == "setA" and f["llm"]["filter_model"] == "org/gemma-f2" and f["llm"]["writer_model"] == "org/mistral-w"
    n = len(local_provider)
    assert _set_run(tmp_path, b, "--reuse-write", str(_run_dir(tmp_path, "setA"))) == 0 and len(local_provider) == n
    for language in ("pt", "en"):                                              # the same pages, judged by another filter
        pa = {p.name: p.read_bytes() for p in (_run_dir(tmp_path, "setA") / "filter" / language / "docs").glob("*.md")}
        pb = {p.name: p.read_bytes() for p in (_run_dir(tmp_path, "setB") / "filter" / language / "docs").glob("*.md")}
        assert pa == pb and pa


def test_a_reused_write_by_the_filters_own_family_is_refused_before_any_call(tmp_path, local_provider, capsys):
    a = _toml(tmp_path, "setA")
    assert _set_run(tmp_path, a) == 0
    n = len(local_provider)
    c = _toml(tmp_path, "setC", writer=("org/gemma-w3", "wr3", "http://lab3:8003/v1", "gemma"),
                  filt=("org/mistral-f3", "fr3", "http://lab8:8002/v1", "mistral"))
    assert _set_run(tmp_path, c, "--reuse-write", str(_run_dir(tmp_path, "setA"))) == 2
    assert "same family" in capsys.readouterr().err and len(local_provider) == n


def _pending_toml(tmp_path):
    path = Path(_toml(tmp_path, "pend"))
    path.write_text(path.read_text(encoding="utf-8").replace('hf_id = "org/mistral-w"', 'hf_id = "TODO"', 1)
                    .replace('revision = "wr1"', 'revision = "TODO"'), encoding="utf-8")
    return str(path)


def test_the_shipped_option_one_has_no_todo_in_writer_and_filter():
    text = Path(lc.CONFIG_DIR / "opcao1.toml").read_text(encoding="utf-8")
    for table in ("writer", "filter"):
        block = text.split(f"[{table}]", 1)[1].split("\n[", 1)[0]
        assert "TODO" not in block


def test_a_pending_checkpoint_refuses_a_run_but_not_a_dry_run(tmp_path, local_provider, capsys):
    ref = _pending_toml(tmp_path)
    assert _set_run(tmp_path, ref) == 2 and "TODO" in capsys.readouterr().err and local_provider == []
    assert _set_run(tmp_path, ref, "--dry-run") == 0
    assert "NOT READY" in capsys.readouterr().out and local_provider == []


def test_sequential_serves_one_model_at_a_time_in_phases_and_writes_the_same_corpus(tmp_path, local_provider):
    assert _set_run(tmp_path, _toml(tmp_path, "setS"), "--sequential") == 0
    models = _models_of(local_provider)
    blocks = [m for k, m in enumerate(models) if k == 0 or m != models[k - 1]]
    # per language every draft (writer) then every rule 2 check (filter), then every question (writer), then every verdict
    assert blocks == ["org/mistral-w", "org/qwen-f"] * 3
    live = len(local_provider)
    assert _set_run(tmp_path, _toml(tmp_path, "setP")) == 0 and len(local_provider) == live   # both at once: all cached
    for language in ("pt", "en"):
        seq, par = (_run_dir(tmp_path, n) / "filter" / language for n in ("setS", "setP"))
        for name in ("questions.jsonl", "oracle_labels.json"):
            assert (seq / name).read_bytes() == (par / name).read_bytes()
        assert {x.name: x.read_bytes() for x in (seq / "docs").glob("*.md")} == \
            {x.name: x.read_bytes() for x in (par / "docs").glob("*.md")}


def test_stages_can_be_run_one_at_a_time(tmp_path, local_provider, capsys):
    ref = _toml(tmp_path, "setT")
    assert _set_run(tmp_path, ref, "--stage", "filter") == 2 and "run --stage write first" in capsys.readouterr().err
    assert _set_run(tmp_path, ref, "--stage", "write") == 0
    run = _run_dir(tmp_path, "setT")
    assert (run / "write" / "pt" / "manifest.json").exists() and not (run / "filter").exists()
    assert set(_models_of(local_provider)) == {"org/mistral-w", "org/qwen-f"}               # the writer, and the filter's rule 2 check
    assert _set_run(tmp_path, ref, "--stage", "filter") == 0 and (run / "filter" / "en" / "manifest.json").exists()
    assert not (run / "review").exists()
    assert _set_run(tmp_path, ref, "--stage", "review") == 0 and (run / "review" / "REVIEW_pt.md").exists()


def test_the_serve_plan_reads_a_model_set(tmp_path, capsys):
    spec = importlib.util.spec_from_file_location("vllm_serve_plan_ms", Path(lc.__file__).with_name("vllm_serve_plan.py"))
    plan = importlib.util.module_from_spec(spec)
    sys.modules["vllm_serve_plan_ms"] = plan
    spec.loader.exec_module(plan)
    with pytest.raises(SystemExit, match="TODO"):
        plan.main(["--model-set", _pending_toml(tmp_path)])
    assert plan.main(["--model-set", "opcao1"]) == 0          # writer and filter are filled; the other roles are not served
    shipped = capsys.readouterr().out
    assert "generator: TODO, não servido" in shipped and "--host 127.0.0.1 --port 8003" in shipped \
        and "--host 0.0.0.0 --port 8012" in shipped and "RTX 4090 24 GB (lab7)" in shipped
    assert "--quantization" not in shipped and "--attention-backend TRITON_ATTN" in shipped
    with pytest.raises(SystemExit, match="TODO"):
        plan.main(["--model-set", "opcao1", "--roles", "writer", "generator"])
    assert "--quantization" not in plan.role_serve_command({**lc.load_model_set("opcao1")["roles"]["writer"], "quantization": None})
    assert "--quantization awq" in plan.role_serve_command({**lc.load_model_set("opcao1")["roles"]["writer"], "quantization": "awq"})
    assert plan.main(["--model-set", _toml(tmp_path, "setV")]) == 0
    out = capsys.readouterr().out
    for needle in ("vllm serve org/mistral-w --revision wr1 --served-model-name org/mistral-w --max-model-len 16384", "--quantization awq",
                   "--port 8003", "--port 8002", "## on lab3", "## on lab7", "--model-set setV"):
        assert needle in out


# --- review findings: where a server is, which key it gets, what a reused write must be, what a manifest says ------------

def _role(tmp_path, **over):
    path = Path(_toml(tmp_path, "r"))
    text = path.read_text(encoding="utf-8")
    for old, new in over.items():
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")
    return str(path)


def test_a_local_provider_pointed_at_a_public_url_is_refused_and_a_paid_role_is_not_local(tmp_path):
    public = {"role": "writer", "provider": "vllm", "base_url": "https://api.openai.com/v1"}
    assert not lc.role_is_local(public)
    with pytest.raises(lc.ModelSetError, match="not on this machine or network"):
        lc.load_model_set(_role(tmp_path, **{"http://lab3:8003/v1": "https://api.openai.com/v1"}))
    ms = lc.load_model_set(_role(tmp_path))
    with pytest.raises(lc.ModelSetError, match="not on this machine"):
        lc.override_base_urls(ms, "http://134744072/v1", None)
    lc.override_base_urls(ms, "http://10.1.2.3:8003/v1/", None)
    assert ms["roles"]["writer"]["base_url"] == "http://10.1.2.3:8003/v1" and lc.role_is_local(ms["roles"]["writer"])


def test_the_base_url_override_reaches_the_server_but_no_manifest(tmp_path, local_provider):
    ref = _toml(tmp_path, "setO")
    assert _set_run(tmp_path, ref, "--writer-base-url", "http://10.9.8.7:8003/v1", "--filter-base-url",
                    "http://10.9.8.6:8002/v1") == 0
    assert {u for u, _, _ in local_provider} == {"http://10.9.8.7:8003/v1/chat/completions",
                                                 "http://10.9.8.6:8002/v1/chat/completions"}
    for path in _run_dir(tmp_path, "setO").rglob("manifest.json"):
        text = path.read_text(encoding="utf-8")
        assert "10.9.8" not in text and "http://" not in text


def test_manifests_name_the_lab_host_not_an_address(tmp_path, local_provider):
    ref = _role(tmp_path, **{"seed = 20260915\n": 'seed = 20260915\ngpu = "RTX A4000 (lab3)"\n'})
    assert _set_run(tmp_path, ref) == 0
    text = (_run_dir(tmp_path, "r") / "write" / "pt" / "manifest.json").read_text(encoding="utf-8")
    assert "RTX A4000 (lab3)" in text and "http" not in text and "8003" not in text


def test_two_roles_on_one_server_must_name_one_checkpoint(tmp_path):
    ref = _toml(tmp_path, "same-url", filt=("org/qwen-f", "fr1", "http://lab3:8003/v1", "qwen"))
    with pytest.raises(lc.ModelSetError, match="share the server"):
        lc.load_model_set(ref)


def test_a_family_must_appear_in_the_checkpoint_name(tmp_path):
    with pytest.raises(lc.ModelSetError, match="family 'mistral' appears neither"):
        lc.load_model_set(_toml(tmp_path, "wrongfam", writer=("org/llama-w", "wr1", "http://lab3:8003/v1", "mistral")))
    ok = lc.load_model_set(_toml(tmp_path, "okfam", writer=("cyankiwi/Ministral-3-14B", "wr1", "http://lab3:8003/v1", "Mistral"),
                                 filt=("cyankiwi/Qwen3.8-27B-AWQ", "fr1", "http://lab7:8002/v1", "qwen3.8")))
    assert ok["roles"]["writer"]["family"] == "mistral"


def test_the_old_out_mode_refuses_the_writers_own_model_as_filter_unless_allowed(tmp_path, local_provider, capsys):
    argv = ["--out", str(tmp_path / "o"), "--writer-model", _SPEC, "--writer-revision", "w1", "--limit", "1",
            "--cache", str(tmp_path / "o.sqlite3")]
    with pytest.raises(SystemExit) as e:
        lc.main(argv)
    assert e.value.code == 2 and "--allow-same-filter" in capsys.readouterr().err and local_provider == []
    assert lc.main([*argv, "--allow-same-filter"]) == 0
    manifest = json.loads((tmp_path / "o" / "pt" / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["v1"]["allow_same_filter"] is True


def test_a_local_server_never_gets_the_default_paid_key(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "sk-real")
    monkeypatch.setenv("LAB_KEY", "lab-secret")
    assert llm_writer.ChatModel("m", base_url="http://lab7:8002/v1")._api_key() == "EMPTY"
    assert llm_writer.ChatModel("m", base_url="http://lab7:8002/v1", api_key_env="LAB_KEY")._api_key() == "lab-secret"
    assert llm_writer.ChatModel("m")._api_key() == "sk-real"


def test_a_paid_role_hash_includes_its_endpoint_and_a_local_one_does_not():
    paid = {**lc.DEFAULTS, "provider": "openai-compat", "model": "m", "base_url": "https://a.example/v1"}
    assert lc.role_hash(paid) != lc.role_hash({**paid, "base_url": "https://b.example/v1"})
    local = {**lc.DEFAULTS, "provider": "vllm", "model": "m", "base_url": "http://lab3:1/v1"}
    assert lc.role_hash(local) == lc.role_hash({**local, "base_url": "http://10.0.0.5:1/v1"})


def test_the_writer_name_carries_the_checkpoint_revision():
    a = llm_writer.LLMWriter(llm_writer.ChatModel("m", base_url="http://lab3:1/v1", revision="aaaaaaaaaaaaaaaa")).name
    b = llm_writer.LLMWriter(llm_writer.ChatModel("m", base_url="http://lab3:1/v1", revision="bbbbbbbbbbbbbbbb")).name
    assert a != b and "[aaaaaaaaaaaa]" in a


def test_a_reused_write_must_be_the_same_skeletons_and_its_units_are_rehashed(tmp_path, local_provider, capsys):
    a = _toml(tmp_path, "setA")
    assert _set_run(tmp_path, a) == 0
    b = _toml(tmp_path, "setB", filt=("org/gemma-f2", "fr2", "http://lab8:8002/v1", "gemma"))
    reuse = ["--reuse-write", str(_run_dir(tmp_path, "setA"))]
    wm_path = _run_dir(tmp_path, "setA") / "write" / "pt" / "manifest.json"
    manifest = json.loads(wm_path.read_text(encoding="utf-8"))
    n = len(local_provider)
    for key, bad in (("inputs_sha256", "0" * 64), ("words_per_fact", 1), ("pages", 9), ("n", 7)):     # forged manifest fields
        wm_path.write_text(json.dumps({**manifest, key: bad}), encoding="utf-8")
        assert _set_run(tmp_path, b, *reuse) == 2 and "another corpus" in capsys.readouterr().err
    wm_path.write_text(json.dumps({**manifest, "output_sha256": "0" * 64}), encoding="utf-8")      # a copied hash is not trusted
    assert _set_run(tmp_path, b, *reuse) == 2 and "no longer hash" in capsys.readouterr().err
    wm_path.write_text(json.dumps(manifest), encoding="utf-8")
    unit = next((_run_dir(tmp_path, "setA") / "write" / "pt" / "units").glob("*.json"))
    unit.write_text(unit.read_text(encoding="utf-8").replace("a", "b", 1), encoding="utf-8")     # edited units
    assert _set_run(tmp_path, b, *reuse) == 2 and "no longer hash" in capsys.readouterr().err
    assert len(local_provider) == n


def test_the_review_key_follows_the_compared_manifest_not_its_path(tmp_path):
    cmp_dir = tmp_path / "cmp"
    cmp_dir.mkdir()
    (cmp_dir / "manifest.json").write_text('{"a": 1}', encoding="utf-8")
    first = lc.compare_manifest_sha(str(cmp_dir), ["pt"])
    assert first == lc.compare_manifest_sha(str(cmp_dir), ["pt"]) and lc.compare_manifest_sha(None, ["pt"]) is None
    (cmp_dir / "manifest.json").write_text('{"a": 2}', encoding="utf-8")
    assert lc.compare_manifest_sha(str(cmp_dir), ["pt"]) != first


def test_the_family_is_a_closed_set_matched_to_the_checkpoint_name(tmp_path):
    for bad in ("3", "", "q", "zebra"):
        with pytest.raises(lc.ModelSetError, match="not one of|is required"):
            lc.load_model_set(_toml(tmp_path, "badfam", writer=("org/qwen-w", "wr1", "http://lab3:8003/v1", bad)))
    with pytest.raises(lc.ModelSetError, match="appears neither"):      # a real family the name does not carry
        lc.load_model_set(_toml(tmp_path, "nomatch", writer=("org/qwen-w", "wr1", "http://lab3:8003/v1", "gemma")))
    with pytest.raises(lc.ModelSetError, match="both of family 'qwen'"):   # two Qwen models cannot pass as two families
        lc.load_model_set(_toml(tmp_path, "twoqwen", writer=("org/Qwen3-w", "wr1", "http://lab3:8003/v1", "qwen"),
                                filt=("org/qwen-f", "fr1", "http://lab7:8002/v1", "qwen")))
    assert lc.families_of("cyankiwi/Ministral-3-14B", "x") == {"mistral"} and lc.families_of("phi-4", "philosophy") == {"phi"}


def test_a_reused_write_is_refused_when_the_names_show_the_same_family(tmp_path, local_provider, capsys):
    a = _toml(tmp_path, "setA")
    assert _set_run(tmp_path, a) == 0
    wm_path = _run_dir(tmp_path, "setA") / "write" / "pt" / "manifest.json"
    manifest = json.loads(wm_path.read_text(encoding="utf-8"))
    manifest["role"]["family"] = "gemma"                                 # a manifest that lies about the family
    manifest["role"]["model"] = "org/qwen-w"
    wm_path.write_text(json.dumps(manifest), encoding="utf-8")
    assert _set_run(tmp_path, _toml(tmp_path, "setB"), "--reuse-write", str(_run_dir(tmp_path, "setA"))) == 2
    assert "same family" in capsys.readouterr().err


def test_the_old_out_mode_checks_the_family_of_the_names(tmp_path, local_provider, capsys):
    argv = ["--out", str(tmp_path / "o"), "--limit", "1", "--cache", str(tmp_path / "o.sqlite3"), "--writer-revision", "w1",
            "--writer-model", "openai-compat:org/qwen-a@http://lab7:8001/v1",
            "--filter-model", "openai-compat:org/qwen-b@http://lab7:8002/v1"]
    with pytest.raises(SystemExit) as e:
        lc.main(argv)
    assert e.value.code == 2 and "inferable family" in capsys.readouterr().err and local_provider == []
    assert lc.main([*argv, "--allow-same-filter"]) == 0
    assert json.loads((tmp_path / "o" / "pt" / "manifest.json").read_text(encoding="utf-8"))["v1"]["allow_same_filter"]


def test_an_override_that_makes_a_paid_role_local_needs_its_revision(tmp_path):
    ms = lc.load_model_set("gemini-api")
    assert not lc.role_is_local(ms["roles"]["writer"])
    with pytest.raises(lc.ModelSetError, match="needs `revision`"):
        lc.override_base_urls(ms, "http://10.1.2.3:8000/v1", None)


def test_userinfo_in_a_base_url_is_refused_by_a_role_and_by_an_override(tmp_path):
    with pytest.raises(lc.ModelSetError, match="user:password"):
        lc.load_model_set(_role(tmp_path, **{"http://lab3:8003/v1": "http://u:p@lab3:8003/v1"}))
    ms = lc.load_model_set(_role(tmp_path))
    with pytest.raises(lc.ModelSetError, match="user:password"):
        lc.override_base_urls(ms, "http://u:p@10.1.2.3:8003/v1", None)


def test_the_review_key_hashes_the_compared_docs_and_a_missing_folder_is_refused(tmp_path, capsys):
    cmp_dir = tmp_path / "cmp"
    (cmp_dir / "pt" / "docs").mkdir(parents=True)
    (cmp_dir / "pt" / "docs" / "a.md").write_text("one", encoding="utf-8")
    first = lc.compare_manifest_sha(str(cmp_dir), ["pt"])
    (cmp_dir / "pt" / "docs" / "a.md").write_text("two", encoding="utf-8")
    assert lc.compare_manifest_sha(str(cmp_dir), ["pt"]) != first
    (cmp_dir / "pt" / "filter_report.json").write_text("{}", encoding="utf-8")
    assert lc.compare_manifest_sha(str(cmp_dir), ["pt"]) != first
    with pytest.raises(lc.ModelSetError, match="no such folder"):
        lc.compare_manifest_sha(str(tmp_path / "nope"), ["pt"])
    with pytest.raises(SystemExit):
        _set_run(tmp_path, _toml(tmp_path, "setC"), "--compare", str(tmp_path / "nope"))
    assert "no such folder" in capsys.readouterr().err


def test_families_are_found_as_a_prefix_of_a_name_token_and_openai_and_claude_are_known():
    assert lc.families_of("org/QwenCoder-14B") == {"qwen"} and lc.families_of("PhiMini-4") == {"phi"}
    assert lc.families_of("GPT-4o", "claude-4") == {"openai", "claude"}


def test_the_old_out_mode_is_case_blind_and_refuses_names_with_no_family(tmp_path, local_provider, capsys):
    base = ["--out", str(tmp_path / "o"), "--limit", "1", "--cache", str(tmp_path / "o.sqlite3"), "--writer-revision", "w1"]
    for writer, filt in (("openai-compat:Org/Mistral-W@http://lab7:8001/v1", "openai-compat:org/mistral-w@http://lab7:8001/v1"),
                         ("openai-compat:org/alpha@http://lab7:8001/v1", "openai-compat:org/beta@http://lab7:8002/v1")):
        with pytest.raises(SystemExit) as e:
            lc.main([*base, "--writer-model", writer, "--filter-model", filt])
        assert e.value.code == 2 and "--allow-same-filter" in capsys.readouterr().err
    assert local_provider == []


def test_the_review_key_skips_nothing_and_survives_subfolders_of_the_compared_corpus(tmp_path):
    cmp_dir = tmp_path / "cmp"
    (cmp_dir / "pt" / "docs" / "nested").mkdir(parents=True)
    (cmp_dir / "pt" / "docs" / "nested" / "b.md").write_text("x", encoding="utf-8")
    assert lc.compare_manifest_sha(str(cmp_dir), ["pt"])


def test_option_one_matches_the_measured_run():
    ms = lc.load_model_set("opcao1")
    W, F = ms["roles"]["writer"], ms["roles"]["filter"]
    assert W["quantization"] == F["quantization"] == "compressed-tensors"
    assert F["base_url"] == "http://lab7:8012/v1" and F["effort"] == "none"
    assert "--attention-backend TRITON_ATTN" in F["extra_args"]


def test_effort_flags_override_the_toml_with_a_model_set(tmp_path, local_provider):
    ref = _toml(tmp_path, "setE")
    assert _set_run(tmp_path, ref, "--writer-effort", "low", "--filter-effort", "none") == 0
    base = lc.load_model_set(ref)["roles"]
    for stage, role, effort in (("write", "writer", "low"), ("filter", "filter", "none")):
        for path in _run_dir(tmp_path, "setE").glob(f"{stage}/*/manifest.json"):
            m = json.loads(path.read_text(encoding="utf-8"))
            got = m["role"] if stage == "write" else m["roles"]["filter"]
            assert got["effort"] == effort
            assert (m["role_sha256"] if stage == "write" else m["roles"]["filter_sha256"]) != lc.role_hash(base[role])


# --- rule 2 in a model-set run: check, one rewrite, exclusion of the document --------------------------------------

DICE = "Ao lançar um dado de seis faces, a esperança do resultado é 3.5."        # a sentence of the 2026-11-28 review (pt-000 p1)


def _rule2_provider(twice_marker: str, once_marker: str):
    """The fake server, except that the writer adds DICE to the draft of the page whose facts hold `twice_marker` or
    `once_marker`; the verifier labels a unit holding DICE `new`; the repair of the `twice_marker` page rewrites the
    sentence into DICE again (so the page never recovers) and the repair of the other page removes it."""
    base = _provider([])

    def reply(content):
        return {"choices": [{"message": {"content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 10, "completion_tokens": 5}}

    def fake(url, payload, **kw):
        first = payload["messages"][0]["content"]
        if first.startswith("You label the sentences"):
            return reply(label_reply(first, DICE))
        if first.startswith("You repair one section"):
            wanted = re.findall(r'^(\d+)\. "', first.split("Sentences to repair", 1)[1], re.M)
            return reply("\n".join(f"{n} | REWRITE | {DICE}" if twice_marker in first else f"{n} | REMOVE" for n in wanted))
        out = base(url, payload, **kw)
        if first.startswith("You are writing one section") and (twice_marker in first or once_marker in first):
            out["choices"][0]["message"]["content"] += "\n" + DICE
        return out
    return fake


def _pt_sections():
    from ai_librarian.experiment import generate_skeleton
    out = []
    for i, density in ((0, "dense"), (1, "shallow")):
        out.append(generate_skeleton(doc_id=f"synth_pt_mixed_{lc.SEED}_{i:03d}", seed=lc.SEED * 1000 + i, language="pt",
                                     density=density, pages=3, bank=TOPIC_BANK))
    return out


def test_a_document_with_a_page_that_does_not_recover_is_left_out_with_its_reason_and_a_repaired_page_is_kept(
        tmp_path, monkeypatch):
    sk0, sk1 = _pt_sections()
    twice = "\n".join(f"{k}. {f.text}" for k, f in enumerate(sk0.sections[0].facts, start=1))
    once = "\n".join(f"{k}. {f.text}" for k, f in enumerate(sk1.sections[1].facts, start=1))
    assert twice != once
    seen: list = []
    fake = _rule2_provider(twice, once)
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("OPENAI_BASE_URL", raising=False)
    monkeypatch.setattr(llm_writer, "_post_json", lambda url, payload, **kw: (seen.append(payload), fake(url, payload, **kw))[1])
    assert _set_run(tmp_path, _toml(tmp_path, "setR"), "--limit", "2") == 0
    run = _run_dir(tmp_path, "setR")
    w = json.loads((run / "write" / "pt" / "manifest.json").read_text(encoding="utf-8"))
    f = json.loads((run / "filter" / "pt" / "manifest.json").read_text(encoding="utf-8"))
    doc0, doc1 = sk0.doc_id, sk1.doc_id
    # the excluded document is named, with the reason, the sentences and the page, in both manifests
    assert [e["doc"] for e in w["rule2"]["excluded"]] == [doc0] == [e["doc"] for e in f["rule2"]["excluded"]]
    e = w["rule2"]["excluded"][0]
    assert e["section"] == sk0.sections[0].id and e["propositions"] == [DICE] and DICE in e["page"]
    assert "rule 2" in e["reason"] and "2 repair" in e["reason"] and [x["event"] for x in e["history"]] == \
        ["check", "repair", "check", "repair", "check"]
    assert w["rule2"]["prompts_sha256"] == llm_writer.prompts_sha256()["rule2"] and w["rule2"]["checker"]["model"] == "org/qwen-f"
    assert w["rule2"]["repair_prompts_sha256"] == llm_writer.prompts_sha256()["repair"] and w["words_per_fact"] == lc.WORDS_PER_FACT
    # it is not in the corpus: no page, no skeleton, no question; the other document is
    assert [d["file"] for d in f["docs"]] == [f"{doc1}.md"]
    assert not (run / "filter" / "pt" / "docs" / f"{doc0}.md").exists() and (run / "write" / "pt" / "docs" / f"{doc0}.md").exists()
    questions = (run / "filter" / "pt" / "questions.jsonl").read_text(encoding="utf-8")
    assert doc0 not in questions and doc1 in questions
    # the page repaired once was kept; the report says so, page by page, with the raw replies and the labels
    report = json.loads((run / "filter" / "pt" / "filter_report.json").read_text(encoding="utf-8"))
    repaired = report["sections"][sk1.sections[1].id]["rule2"]
    assert (repaired["verdict"], repaired["repair_attempts"], repaired["redone"], repaired["final_verdict"], repaired["excluded"]) == \
        ("FAIL", 1, False, "PASS", False)
    assert repaired["propositions"] == [DICE] and "new" in repaired["checks"][0]["raw"] and repaired["checks"][1]["missing"] == []
    assert [x["label"] for x in repaired["checks"][0]["labels"]].count("new") == 1
    assert report["rule2"]["excluded_documents"] == [doc0] and report["rule2"]["repaired"] == 2 and report["rule2"]["redone"] == 0
    assert DICE not in (run / "filter" / "pt" / "docs" / f"{doc1}.md").read_text(encoding="utf-8")
    # the English corpus was written from other facts and is whole
    assert json.loads((run / "filter" / "en" / "manifest.json").read_text(encoding="utf-8"))["rule2"]["excluded"] == []
    # the review packet shows the labels, the coverage and the repair history beside each page, and the excluded document apart
    text = (run / "review" / "REVIEW_pt.md").read_text(encoding="utf-8").split("Comparação", 1)[0]
    assert "Rótulos por frase" in text and "[fact:1]" in text and "Cobertura:" in text and "Histórico:" in text
    assert "checagem FAIL (frases new" in text and "reparo 1" in text and "Documentos excluídos pela regra 2" in text
    assert DICE in text and "PASS na primeira checagem" in text
    # a rerun replays everything from the cache, exclusions included
    n = len(seen)
    assert _set_run(tmp_path, _toml(tmp_path, "setR"), "--limit", "2", "--force") == 0 and len(seen) == n


def test_the_dry_run_counts_the_rule_2_calls_and_the_old_out_mode_does_not(capsys):
    kw = dict(languages=["pt"], n=2, seed=lc.SEED, pages=4, bank=TOPIC_BANK, page_words=lc.PAGE_WORDS, writer_model="W", filter_model="F")
    plain = lc.group_totals(lc.estimate(**kw))
    none = lc.group_totals(lc.estimate(**kw, rule2=True, rule2_share=0.0))
    some = lc.group_totals(lc.estimate(**kw, rule2=True, rule2_share=0.5))
    assert none["filter"]["F"]["calls"] - plain["filter"]["F"]["calls"] == 2 * 4            # one check per page
    assert none["writer"]["W"]["calls"] == plain["writer"]["W"]["calls"]
    assert some["writer"]["W"]["calls"] - plain["writer"]["W"]["calls"] == 2 * 4 // 2        # half of the pages get one repair
    assert some["filter"]["F"]["calls"] - none["filter"]["F"]["calls"] == 2 * 4 // 2         # and a second check
    est = lc.estimate(**kw, rule2=True)
    lc.print_estimate(est, None, "x")
    assert "rule 2" in capsys.readouterr().out and lc.RULE2_FAIL_SHARE == est["rule2_share"]


def test_the_length_asked_follows_the_number_of_facts_and_the_flag_replaces_page_words_in_a_model_set(tmp_path, local_provider, capsys):
    ref = _toml(tmp_path, "setW")
    assert _set_run(tmp_path, ref, "--words-per-fact", "50") == 0
    asked = {int(re.search(r"About (\d+) words", p["messages"][0]["content"]).group(1)):
             len(re.findall(r"^\d+\. ", p["messages"][0]["content"].split("Structure:")[0], re.M))
             for _, p, _ in local_provider if p["messages"][0]["content"].startswith("You are writing one section")}
    assert asked and all(words == 50 * facts for words, facts in asked.items())
    with pytest.raises(SystemExit):
        _set_run(tmp_path, ref, "--page-words", "500", "--dry-run")
    assert "--words-per-fact" in capsys.readouterr().err
    cfg = lambda *extra: json.loads((_run_dir(tmp_path, "setW") / "write" / "pt" / "manifest.json").read_text(encoding="utf-8"))
    assert cfg()["words_per_fact"] == 50 and "page_words" not in cfg()
    before = len(local_provider)
    assert _set_run(tmp_path, ref, "--words-per-fact", "60") == 0 and len(local_provider) > before   # another length is another stage


# --- --docs i/n and --merge-parts n -----------------------------------------------------------------

def _argv(tmp_path, ref, runs, cache, *extra):
    return ["--model-set", ref, "--runs-dir", str(tmp_path / runs), "--cache", str(tmp_path / cache), "--limit", "4",
            "--pages", "3", "--languages", "pt", *extra]


def _snapshot(run, language="pt"):
    f, w = run / "filter" / language, run / "write" / language
    rd = lambda p: json.loads(p.read_text(encoding="utf-8"))
    return {"docs": {p.name: p.read_text(encoding="utf-8") for p in sorted((f / "docs").glob("*.md"))},
            "units": {p.name: p.read_text(encoding="utf-8") for p in sorted((w / "units").glob("*.json"))},
            "skeletons": {p.name: p.read_text(encoding="utf-8") for p in sorted((f / "skeletons").glob("*.json"))},
            "questions": (f / "questions.jsonl").read_text(encoding="utf-8"), "labels": rd(f / "oracle_labels.json"),
            "report": rd(f / "filter_report.json"), "sections": rd(w / "sections.json"),
            "entries": rd(f / "manifest.json")["docs"], "excluded": rd(w / "manifest.json")["rule2"]}


def test_three_parts_merge_into_the_run_of_no_parts(tmp_path, local_provider):
    ref = _toml(tmp_path, "setP")
    assert lc.main(_argv(tmp_path, ref, "whole", "whole.sqlite3")) == 0
    whole = tmp_path / "whole" / "setP" / str(lc.SEED)
    for i in (1, 2, 3):
        assert lc.main(_argv(tmp_path, ref, "split", f"p{i}.sqlite3", "--docs", f"{i}/3")) == 0
    split = tmp_path / "split" / "setP" / str(lc.SEED)
    assert sorted(p.name for p in (split / "parts").iterdir()) == ["part-1-of-3", "part-2-of-3", "part-3-of-3"]
    docs = [len(list((split / "parts" / f"part-{i}-of-3" / "write" / "pt" / "units").glob("*.json"))) for i in (1, 2, 3)]
    assert docs == [2, 1, 1] and not (split / "write").exists() and not (split / "review").exists()
    assert lc.main(_argv(tmp_path, ref, "split", "unused.sqlite3", "--merge-parts", "3")) == 0
    assert not (tmp_path / "unused.sqlite3").exists()          # the merge opens no cache and calls no provider
    assert _snapshot(split) == _snapshot(whole)
    m = json.loads((split / "filter" / "pt" / "manifest.json").read_text(encoding="utf-8"))
    assert [p["part"] for p in m["parts"]] == ["part-1-of-3", "part-2-of-3", "part-3-of-3"] and all(len(p["manifest_sha256"]) == 64 for p in m["parts"])
    assert m["n"] == 4 and m["inputs_sha256"] == json.loads((whole / "filter" / "pt" / "manifest.json").read_text(encoding="utf-8"))["inputs_sha256"]
    assert (split / "review" / "REVIEW_pt.md").exists()
    before = len(local_provider)
    assert lc.main(_argv(tmp_path, ref, "split", "unused.sqlite3", "--stage", "review", "--force")) == 0 and len(local_provider) == before


def test_a_part_does_not_redo_the_documents_already_in_its_cache(tmp_path, local_provider):
    import shutil
    ref = _toml(tmp_path, "setQ")
    assert lc.main(_argv(tmp_path, ref, "whole", "whole.sqlite3")) == 0
    calls = len(local_provider)
    for i in (1, 2, 3):
        shutil.copyfile(tmp_path / "whole.sqlite3", tmp_path / f"p{i}.sqlite3")
        assert lc.main(_argv(tmp_path, ref, "split", f"p{i}.sqlite3", "--docs", f"{i}/3")) == 0
    assert len(local_provider) == calls                     # every call of the parts was answered by the copied cache
    assert lc.main(_argv(tmp_path, ref, "split", "x.sqlite3", "--merge-parts", "3", "--stage", "filter")) == 0


def test_the_merge_refuses_incomplete_or_stale_parts(tmp_path, local_provider, capsys):
    ref = _toml(tmp_path, "setR")
    for i in (1, 2):
        assert lc.main(_argv(tmp_path, ref, "split", f"p{i}.sqlite3", "--docs", f"{i}/3")) == 0
    merge = _argv(tmp_path, ref, "split", "x.sqlite3", "--merge-parts", "3")
    assert lc.main(merge) == 2 and "part-3-of-3" in capsys.readouterr().err
    assert lc.main(_argv(tmp_path, ref, "split", "p3.sqlite3", "--docs", "3/3")) == 0
    run = tmp_path / "split" / "setR" / str(lc.SEED)
    unit = next((run / "parts" / "part-2-of-3" / "write" / "pt" / "units").glob("*.json"))
    unit.write_text(unit.read_text(encoding="utf-8").replace("Frase", "Outra"), encoding="utf-8")
    assert lc.main(merge) == 2 and "no longer hash" in capsys.readouterr().err
    assert not (run / "write").exists()
    with pytest.raises(SystemExit):
        lc.main(_argv(tmp_path, ref, "split", "x.sqlite3", "--docs", "4/3"))
    with pytest.raises(SystemExit):
        lc.main(_argv(tmp_path, ref, "split", "x.sqlite3", "--docs", "1/3", "--merge-parts", "3"))


def test_two_parts_cannot_claim_the_same_document(tmp_path, local_provider, capsys):
    import shutil
    ref = _toml(tmp_path, "setS")
    for i in (1, 2):
        assert lc.main(_argv(tmp_path, ref, "split", f"p{i}.sqlite3", "--docs", f"{i}/2")) == 0
    run = tmp_path / "split" / "setS" / str(lc.SEED)
    shutil.rmtree(run / "parts" / "part-2-of-2")
    shutil.copytree(run / "parts" / "part-1-of-2", run / "parts" / "part-2-of-2")
    assert lc.main(_argv(tmp_path, ref, "split", "x.sqlite3", "--merge-parts", "2")) == 2
    assert "not part 2 of 2" in capsys.readouterr().err
