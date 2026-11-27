"""Arm B end to end with the oracle, zero model calls: corpus -> oracle catalogue -> selection ->
the same metrics the pipeline arms are scored with. Also the CLI, which is what a collaborator runs."""

import json
import subprocess
import sys
from pathlib import Path

from ai_librarian.experiment import derive_questions, generate_skeleton, oracle_micro_documents, render_document
from ai_librarian.experiment.budget import match_budget
from ai_librarian.eval.metrics import RetrievalItem, aggregate, per_item
from ai_librarian.librarian import build_catalogue, select


def _corpus(n=6, seed=42):
    docs = []
    for i in range(n):
        sk = generate_skeleton(doc_id=f"doc{i}", seed=seed + i, density="dense" if i % 2 == 0 else "shallow", pages=4)
        docs.append(render_document(sk))
    return docs


def test_oracle_catalogue_answers_its_own_factual_questions():
    docs = _corpus()
    catalogue = build_catalogue((d.file, md) for d in docs for md in oracle_micro_documents(d))
    rows = []
    for d in docs:
        for q in derive_questions(d):
            if q.kind != "factual":
                continue
            it = RetrievalItem(id=q.id, question=q.text, expect_file=q.expect_file, expect_pages=q.expect_pages,
                               page_tolerance=0, kind=q.kind)
            passages = select(it.question, catalogue, top_k=5)
            rows.append(per_item(it, passages))
    agg = aggregate(rows, top_k=5)
    # Template questions restate the fact, so the lexical floor finds the FILE nearly always. The
    # PAGE is where the floor shows its limit and the test records it rather than hiding it: the
    # six-topic bank puts the same topic in several documents, the catalogue line of the no-model
    # floor is title + lead sentence (identical across those documents), and ties break on a
    # seeded hash of the entry (decision 0016). That is exactly the disambiguation the satellite's per-unit summary must
    # buy; a page_mrr near 1.0 HERE would mean the floor was already the librarian.
    assert agg["hit_rate"] >= 0.9, agg
    assert 0.2 <= agg["page_mrr"] < 0.9, agg


def test_selection_is_deterministic_and_reports_tokens_for_arm_c():
    docs = _corpus(n=3)
    catalogue = build_catalogue((d.file, md) for d in docs for md in oracle_micro_documents(d))
    q = derive_questions(docs[0])[0].text
    a, b = select(q, catalogue), select(q, catalogue)
    assert a == b and all(p["tokens"] > 0 for p in a)
    sent = sum(p["tokens"] for p in a)
    k = match_budget(sent, [120] * 20)
    assert 0 <= k <= 20 and k * 120 <= sent       # never more than B sent, none when not even one chunk fits


def test_cli_corpus_arm_analyze_round_trip(tmp_path: Path):
    py = sys.executable
    root = Path(__file__).resolve().parents[1]
    out = tmp_path / "corpus"
    r = subprocess.run([py, "-m", "ai_librarian", "corpus", "--out", str(out), "--n", "4", "--seed", "9", "--pages", "3"],
                       cwd=root, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    assert (out / "questions.jsonl").exists() and (out / "oracle_labels.json").exists()
    manifest = json.loads((out / "manifest.json").read_text())
    assert manifest["seed"] == 9 and len(manifest["docs"]) == 4
    rep = tmp_path / "B.json"
    r = subprocess.run([py, "-m", "ai_librarian", "arm", "--arm", "B", "--corpus", str(out), "--report", str(rep)],
                       cwd=root, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    report = json.loads(rep.read_text())
    assert report["arm"] == "B" and report["rows"] and (out / "budget_B.json").exists()
    r = subprocess.run([py, "-m", "ai_librarian", "analyze", "--report", str(rep), "--metric", "page_rr", "--n-boot", "500"],
                       cwd=root, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    interval = json.loads(r.stdout)["interval"]
    assert interval["seed"] == 20260915 and interval["low"] <= interval["point"] <= interval["high"]
    # a pipeline arm whose provider has no key names it instead of scoring zeros (decision 0009:
    # no checkout of the reference system is involved)
    env = {k: v for k, v in __import__("os").environ.items() if k != "OPENAI_API_KEY"}
    r = subprocess.run([py, "-m", "ai_librarian", "arm", "--arm", "A", "--corpus", str(out), "--report",
                        str(tmp_path / "A.json"), "--no-cache"], cwd=root, capture_output=True, text=True, env=env)
    assert r.returncode == 4 and "OPENAI_API_KEY" in r.stderr and "Traceback" not in r.stderr
    # ...and with the no-model stand-ins the same arm runs here, recording what it ran on
    for arm in ("A", "A+", "C", "D"):
        rep_arm = tmp_path / f"{arm}.json"
        r = subprocess.run([py, "-m", "ai_librarian", "arm", "--arm", arm, "--corpus", str(out), "--report", str(rep_arm),
                            "--embedder", "hashing", "--reranker", "overlap", "--context-model", "section",
                            "--cache", str(tmp_path / "cache.sqlite3")], cwd=root, capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        report = json.loads(rep_arm.read_text())
        assert report["providers"]["embedder"] == "hashing-256" and report["reference"].startswith("reference system")
        assert report["config"]["chunk_size"] == 2000 and len(report["workload"]["sha256"]) == 64
        assert report["workload"]["bank_sha256"] == manifest["bank_sha256"]
        assert len(report["rows"]) == len(json.loads(rep.read_text())["rows"])
    assert json.loads((tmp_path / "A+.json").read_text())["providers"]["reranker"] == "overlap"
    assert json.loads((tmp_path / "D.json").read_text())["index"]["contextualized_chunks"] > 0
    # arm D without a named context model refuses rather than picking one
    r = subprocess.run([py, "-m", "ai_librarian", "arm", "--arm", "D", "--corpus", str(out), "--report",
                        str(tmp_path / "D2.json"), "--embedder", "hashing", "--no-cache"], cwd=root, capture_output=True, text=True)
    assert r.returncode != 0 and "--context-model" in r.stderr
