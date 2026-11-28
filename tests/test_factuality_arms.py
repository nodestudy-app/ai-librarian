"""The factuality script end to end with fake generator and judge: no key, no provider, no CLI."""

import argparse
import importlib.util
import json
from pathlib import Path

import pytest

from ai_librarian import cli
from ai_librarian.eval import factuality as F

_SPEC = importlib.util.spec_from_file_location(
    "run_factuality", Path(__file__).resolve().parents[1] / "scripts" / "run_factuality.py")
run_factuality = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(run_factuality)


class Gen:
    """The generator: the fact when the text holds it; with no text at all, the question echoed (its own knowledge);
    INSUFFICIENT when the text lacks the fact."""
    name = "gen:fake"

    def __init__(self, facts):
        self.facts, self.calls = facts, 0

    def complete(self, messages, *, max_tokens):
        self.calls += 1
        prompt = messages[0]["content"]
        text = prompt.split("<text>", 1)[1].split("</text>", 1)[0].strip()
        question = prompt.rsplit("Question:", 1)[1].strip()
        if not text:
            return question
        found = [f for f in self.facts if f in text and f in question]
        return found[0] if found else "INSUFFICIENT"


class Judge:
    """ACCEPT only when the answer holds the reference fact AND the text does (sustained); NOT_DEDUCIBLE otherwise."""
    name = "judge:fake"

    def __init__(self, lenient=False):
        self.lenient, self.calls = lenient, 0

    def complete(self, messages, *, max_tokens):
        self.calls += 1
        prompt = messages[0]["content"]
        text = prompt.split("<text>", 1)[1].split("</text>", 1)[0]
        ref = prompt.rsplit("Reference fact:", 1)[1].split("\n", 1)[0].strip()
        answer = prompt.split("Answer:", 1)[1].split("Reference fact:", 1)[0]
        if self.lenient:
            return "ACCEPT"
        return "ACCEPT" if ref in text and ref in answer else "NOT_DEDUCIBLE"


@pytest.fixture(scope="module")
def corpus(tmp_path_factory):
    out = tmp_path_factory.mktemp("c") / "c"
    assert cli.main(["corpus", "--out", str(out), "--n", "3", "--seed", "7", "--pages", "4"]) == 0
    return out


@pytest.fixture(scope="module")
def arms(corpus, tmp_path_factory):
    root = tmp_path_factory.mktemp("arms")
    for arm in ("B", "C", "F", "A+"):
        name = run_factuality._file_name(arm)
        assert cli.main(["arm", "--arm", arm, "--corpus", str(corpus), "--report", str(root / f"{name[:-6]}.json"),
                         "--passages", str(root / "p" / name), "--embedder", "hashing", "--reranker", "overlap",
                         "--context-model", "section", "--no-cache"]) == 0
    return root


def _args(corpus, root, out, **kw):
    base = dict(corpus=corpus, passages=root / "p" if root else None, reports=root, out=out, arms="B,C,F,A+",
                controls="ideal,other-topic,empty", cache=str(out / "cache.sqlite3"), no_cache=False, max_calls=100000,
                dry_run=False, limit=None, margin=0.02, boot_seed=1, n_boot=40, model_set="x")
    base.update(kw)
    return argparse.Namespace(**base)


def _facts(corpus):
    return [i["reference"] for i in F.load_items(corpus) if i["kind"] != "multi_hop"]


def test_arm_text_matches_the_report_and_a_changed_one_is_refused(corpus, arms, tmp_path):
    items = F.load_items(corpus)
    a = _args(corpus, arms, tmp_path)
    ctx, shas, tokens = run_factuality.load_arms(a, items)
    assert set(ctx) == {"B", "C", "F", "A+"} and set(shas) == set(ctx) and tokens["B"]
    bad = tmp_path / "p"
    bad.mkdir()
    lines = (arms / "p" / "B.jsonl").read_text(encoding="utf-8").splitlines()
    d = json.loads(lines[0])
    d["passages"] = d["passages"][:-1] or [{"file": "x.md", "page": 1, "text": "t"}]
    (bad / "B.jsonl").write_text("\n".join([json.dumps(d)] + lines[1:]) + "\n", encoding="utf-8")
    with pytest.raises(SystemExit):
        run_factuality.load_arms(_args(corpus, arms, tmp_path, passages=bad, arms="B"), items)


def test_run_grades_arms_and_controls_validates_the_judge_and_compares_by_document(corpus, arms, tmp_path):
    gen, judge = Gen(_facts(corpus)), Judge()
    assert run_factuality.run(_args(corpus, arms, tmp_path), gen, judge) == 0
    r = json.loads((tmp_path / "factuality.json").read_text(encoding="utf-8"))
    n = len(F.load_items(corpus))
    assert set(r["aggregates"]) >= {"B", "C", "F", "A+", "ctrl:ideal", "ctrl:other-topic", "ctrl:empty"}
    assert r["aggregates"]["ctrl:ideal"]["principal_factual"] == 1.0              # the ideal context answers every factual item
    assert r["aggregates"]["ctrl:empty"]["principal"] == 0.0                      # closed book: an echo is not support
    assert r["aggregates"]["ctrl:empty"]["labels"].get("nao_sustentado", 0) > 0
    assert r["aggregates"]["ctrl:other-topic"]["principal"] == 0.0
    assert r["aggregates"]["B"]["n"] == n and r["unit_of_resampling"] == "document"
    assert all("q_low" in c and c["documents"] for c in r["comparisons"])
    assert {c["b"] for c in r["comparisons"]} == {"A+", "C", "F"}
    assert [c for c in r["comparisons"] if "within_margin" in c][0]["b"] == "A+"
    v = r["judge_validation"]
    assert v["total"]["false_accept_pipeline"]["k"] == 0 and r["by_position"]["B"] and r["decomposition"]["B-C"]
    assert r["roles"]["generator"]["model"] == "gen:fake" and r["roles"]["judge"]["model"] == "judge:fake"
    rows = [json.loads(x) for x in (tmp_path / "factuality_rows.jsonl").read_text(encoding="utf-8").splitlines()]
    assert all("raw_answer" in x and "raw_verdict" in x for x in rows)           # the raw replies are kept
    assert (tmp_path / "factuality.md").read_text(encoding="utf-8").startswith("| contexto |")


def test_a_lenient_judge_fails_the_validation_because_of_the_empty_control(corpus, arms, tmp_path):
    run_factuality.run(_args(corpus, arms, tmp_path, arms="B,C"), Gen(_facts(corpus)), Judge(lenient=True))
    r = json.loads((tmp_path / "factuality.json").read_text(encoding="utf-8"))
    assert r["aggregates"]["ctrl:empty"]["principal"] == 1.0                      # the echo passes as right
    assert r["judge_validation"]["checks"]["false_accept"] is False and r["judge_validation"]["passes"] is False


def test_cache_replays_by_content_and_a_new_revision_is_new(corpus, arms, tmp_path):
    kw = dict(arms="B", controls="empty")
    g1, j1 = Gen(_facts(corpus)), Judge()
    run_factuality.run(_args(corpus, arms, tmp_path, **kw), g1, j1)
    assert g1.calls > 0
    g2, j2 = Gen(_facts(corpus)), Judge()
    run_factuality.run(_args(corpus, arms, tmp_path, **kw), g2, j2)
    assert (g2.calls, j2.calls) == (0, 0)                                          # everything replayed
    cache = F.DiskCache(tmp_path / "cache.sqlite3")
    g = F.Role("generator", Gen([]), model="m", revision="r1", cache=cache)
    assert g.key("p", 0) != F.Role("generator", Gen([]), model="m", revision="r2", cache=cache).key("p", 0)
    assert g.key("p", 0) != F.Role("generator", Gen([]), model="n", revision="r1", cache=cache).key("p", 0)
    assert g.key("p", 0) != g.key("q", 0) and g.key("p", 0) != g.key("p", 1)


def test_a_real_run_needs_a_ceiling_and_refuses_one_below_the_estimate(corpus, arms, tmp_path):
    with pytest.raises(SystemExit):
        run_factuality.run(_args(corpus, arms, tmp_path, max_calls=None), Gen([]), Judge())
    with pytest.raises(SystemExit):
        run_factuality.run(_args(corpus, arms, tmp_path, max_calls=10), Gen([]), Judge())


def test_the_live_ceiling_stops_the_run_and_a_cached_reply_does_not_count(tmp_path):
    budget = F.Budget(2)
    cache = F.DiskCache(tmp_path / "c.sqlite3")
    g = F.Role("generator", Gen([]), model="m", budget=budget, cache=cache)
    g.chat.complete = lambda messages, max_tokens: "x"
    g.ask("a", 10)
    g.ask("a", 10)                          # replayed: free
    g.ask("b", 10)
    with pytest.raises(F.CallCeiling):
        g.ask("c", 10)
    assert g.live == 2 and g.cached == 1


def test_dry_run_prints_the_estimate_and_calls_nothing(corpus, arms, tmp_path, capsys):
    out = tmp_path / "o"
    rc = run_factuality.main([str(corpus), "--passages", str(arms / "p"), "--out", str(out), "--model-set", "agy-hydrogen-codex",
                              "--dry-run", "--arms", "B,C"])
    text = capsys.readouterr().out
    n = len(F.load_items(corpus))
    assert rc == 0 and f"| B | {n} |" in text and "| ctrl:empty |" in text and "| total |" in text
    assert not out.exists() and "gpt-6-luna" in text


def test_generator_and_judge_of_the_same_family_are_refused(tmp_path):
    toml = tmp_path / "same.toml"
    toml.write_text("""name = "same"
[writer]
provider = "agy"
model = "gemini-4-hydrogen-low"
family = "gemini"
[filter]
provider = "agy"
model = "claude-sonnet-5-5-low"
family = "claude"
[generator]
provider = "agy"
model = "gemini-4-hydrogen-low"
family = "gemini"
[judge]
provider = "codex"
model = "gemini-9"
family = "gemini"
""", encoding="utf-8")
    a = _args(None, None, tmp_path, model_set=str(toml))
    with pytest.raises(SystemExit, match="generator and judge"):
        run_factuality.model_roles(a, need_ready=False)
    ok = _args(None, None, tmp_path, model_set="agy-hydrogen-codex")
    _, ms = run_factuality.model_roles(ok, need_ready=True)
    assert ms["roles"]["generator"]["family"] != ms["roles"]["judge"]["family"]
