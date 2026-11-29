"""The LLM writer and the consistency filter (decision 0010), with the HTTP call replaced: the page
keeps a table, a list or an equation whole, a missing structure is asked for once more, the filter
keeps only questions the source fragment answers, and the corpus command writes the template
path's files plus `filter_report.json` and replays from its cache without the provider."""

from __future__ import annotations

import json
import re
from pathlib import Path

import pytest

from ai_librarian import cli
from ai_librarian.experiment import TOPIC_BANK, generate_skeleton, render_document
from ai_librarian.experiment import llm_writer
from ai_librarian.experiment.llm_writer import (ChatModel, LLMWriter, consistency_filter, filter_report,
                                                split_units, structure_found)
from ai_librarian.experiment.skeleton import bank_sha256
from ai_librarian.retrieval.providers import ProviderError

_BLOCK = {"one markdown table": "| caso | valor |\n|---|---|\n| a | 1 |\n| b | 2 |",
          "one markdown list": "- primeiro ponto\n- segundo ponto",
          "a short derivation": "$$\nE[aX + bY] = aE[X] + bE[Y]\n$$"}


def _provider(calls: list, *, reject_title: str | None = None, withhold_first: bool = False):
    """An OpenAI-shaped chat endpoint. The writer gets the facts back one per line, plus the block
    its structure asked for (only on the second ask when `withhold_first`); a question names its
    facts; an answer exists only when every fact of the question is in the fragment, and never for a
    fragment holding `reject_title`'s page; every verdict is ACCEPT."""
    def fake(url, payload, **_):
        calls.append(payload)
        first, last = payload["messages"][0]["content"], payload["messages"][-1]["content"]
        if first.startswith("You are writing one section"):
            content = "\n".join(re.findall(r"^\d+\. (.+)$", first, re.M))
            structure = re.search(r"^Structure: (.+)$", first, re.M).group(1)
            block = next((b for k, b in _BLOCK.items() if structure.startswith(k)), None)
            if block and (len(payload["messages"]) > 1 or not withhold_first):
                content += "\n\n" + block
        elif "Write one question" in last:
            facts = [re.sub(r'^"[^"]*": ', "", line) for line in last.split("\n\n")[0].splitlines()[1:]]
            content = "Pergunta: como se explica " + " || ".join(facts) + "?"
        elif last.startswith("Answer the question using only"):
            fragment = last.split("<text>\n", 1)[1].split("\n</text>", 1)[0]
            asked = last.rsplit("Question: ", 1)[1].removeprefix("como se explica ").removesuffix("?").split(" || ")
            known = all(f in fragment for f in asked) and not (reject_title and f"## {reject_title}\n" in fragment)
            content = "A resposta está no texto." if known else "INSUFFICIENT"
        else:
            content = "ACCEPT"
        return {"choices": [{"message": {"content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 7, "completion_tokens": 3}, "system_fingerprint": "fp_test"}
    return fake


@pytest.fixture
def chat_calls(monkeypatch):
    calls: list = []
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", _provider(calls))
    return calls


def test_blocks_stay_whole_headings_are_dropped_and_template_pages_are_unchanged():
    units, dropped = split_units("## Título\nUma frase. Outra frase.\n\n| a | b |\n|---|---|\n| 1 | 2 |\n\n"
                                 "- um\n- dois\n\n$$\nx = 1\n$$\n---\nFim, e.g. aqui.")
    assert units == ["Uma frase.", "Outra frase.", "| a | b |\n|---|---|\n| 1 | 2 |", "- um", "- dois",
                     "$$\nx = 1\n$$", "Fim, e.g. aqui."]
    assert dropped == 2
    # the structure is a controlled variable: a page holding every kind of block holds none of them
    assert not any(structure_found(units, s) for s in ("prose", "table", "list", "derivation"))
    for structure, block in (("table", units[2]), ("list", units[3:5]), ("derivation", units[5])):
        only = ["Uma frase.", *([block] if isinstance(block, str) else block), "Fim."]
        assert structure_found(only, structure) and not structure_found(only, "prose")
    doc = render_document(generate_skeleton(doc_id="t", seed=3, pages=6))
    assert all(p.text == " ".join(p.sentences) for p in doc.pages)


def test_a_missing_structure_is_asked_for_once_more(monkeypatch):
    calls: list = []
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", _provider(calls, withhold_first=True))
    sk = generate_skeleton(doc_id="s", seed=11, pages=8)
    writer = LLMWriter(ChatModel("fake-model"))
    doc = render_document(sk, writer)
    for section in sk.sections:
        got = writer.sections[section.id]
        assert got["honoured"] and got["asks"] == (1 if section.structure == "prose" else 2)
    asked = [(p, s) for p, s in zip(doc.pages, sk.sections) if s.structure != "prose"]
    assert asked, "the seed should ask for some structure"
    for page, section in asked:
        block = next(b for k, b in _BLOCK.items() if llm_writer.STRUCTURE_REQUEST[section.structure].startswith(k))
        assert f"\n\n{block}" in page.text
    assert all(c["temperature"] == 0 and "seed" not in c for c in calls)


def test_the_filter_keeps_only_questions_the_fragment_answers(monkeypatch):
    sk = generate_skeleton(doc_id="f", seed=4, density="dense", pages=6)
    rejected = sk.sections[0]
    calls: list = []
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", _provider(calls, reject_title=rejected.title))
    chat = ChatModel("fake-model")
    writer = LLMWriter(chat)
    doc = render_document(sk, writer)
    kept, rows = consistency_filter(doc, asker=chat, answerer=chat)
    pages_of_rejected = {p.number for p, s in zip(doc.pages, sk.sections) if s.topic == rejected.topic}
    assert kept and all(not set(q.expect_pages) & pages_of_rejected for q in kept)
    assert all(q.text.startswith("como se explica ") for q in kept)
    assert {r["verdict"] for r in rows if set(r["pages"]) & pages_of_rejected} == {"INSUFFICIENT"}
    # the first answer to each question saw its own pages and nothing else of the document
    answers = iter(c["messages"][0]["content"] for c in calls if c["messages"][0]["content"].startswith("Answer the question"))
    for row in rows:
        prompt = next(answers)
        shown = {p.number for p in doc.pages if f"## {p.title}\n\n{p.text}" in prompt}
        assert shown >= set(row["pages"]) and len(re.findall(r"^## ", prompt, re.M)) == len(row["pages"])
        if row["kind"] == "factual" and row["verdict"] in ("ACCEPT", "ANSWERED_ELSEWHERE"):
            # then one answer from each other page of its topic, one page at a time
            for p, s in zip(doc.pages, sk.sections):
                if s.topic == row["topic"] and p.number not in row["pages"]:
                    other = next(answers)
                    assert f"## {p.title}\n\n{p.text}" in other and len(re.findall(r"^## ", other, re.M)) == 1
    report = filter_report(rows, writer=writer, asker=chat, answerer=chat)
    assert report["by_topic"][rejected.topic]["rejection_rate"] == 1.0
    assert report["overall"]["accepted"] == len(kept)


class _LeakyWriter:
    """Each section's facts one per unit; the last page also states the first page's first fact."""
    name = "leaky"

    def __init__(self, skeleton):
        self.leak, self.last = skeleton.sections[0].facts[0].text, skeleton.sections[-1].id

    def write_section(self, section, language):
        return [f.text for f in section.facts] + ([self.leak] if section.id == self.last else [])


def test_a_question_another_page_of_its_topic_also_answers_is_dropped(chat_calls):
    sk = generate_skeleton(doc_id="e", seed=2, density="shallow", pages=4)
    doc = render_document(sk, _LeakyWriter(sk))
    chat = ChatModel("fake-model")
    kept, rows = consistency_filter(doc, asker=chat, answerer=chat)
    for row in (r for r in rows if r["kind"] == "factual"):
        also = sorted(p.number for p in doc.pages if p.number not in row["pages"] and row["fact"] in p.text)
        assert row["answered_elsewhere_by"] == also
        assert row["verdict"] == ("ANSWERED_ELSEWHERE" if also else "ACCEPT")
    leaked = next(r for r in rows if r["fact_id"] == sk.sections[0].facts[0].id)
    assert leaked["verdict"] == "ANSWERED_ELSEWHERE" and 4 in leaked["answered_elsewhere_by"]
    assert leaked["id"] not in {q.id for q in kept}


def _files(root: Path) -> dict[str, bytes]:
    return {p.relative_to(root).as_posix(): p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_llm_corpus_writes_the_template_files_plus_the_report_and_replays_from_its_cache(tmp_path, chat_calls, monkeypatch):
    args = ["corpus", "--n", "2", "--seed", "5", "--pages", "3"]
    llm = ["--writer", "llm", "--writer-model", "fake-model", "--cache", str(tmp_path / "c.sqlite3")]
    assert cli.main(args + ["--out", str(tmp_path / "tpl")]) == 0
    assert cli.main(args + ["--out", str(tmp_path / "llm")] + llm) == 0
    tpl, first = _files(tmp_path / "tpl"), _files(tmp_path / "llm")
    assert set(first) == set(tpl) | {"filter_report.json"}
    manifest = json.loads(first["manifest.json"])
    assert manifest["bank_sha256"] == json.loads(tpl["manifest.json"])["bank_sha256"] == bank_sha256(TOPIC_BANK)
    assert manifest["writer"].startswith("llm:fake-model#") and manifest["llm"]["writer_model"] == "fake-model"
    assert manifest["llm"]["filter_model"] == "fake-model" and manifest["llm"]["date"]
    assert manifest["llm"]["system_fingerprints"] == ["fp_test"] and manifest["llm"]["usage"]["writer"]["calls"] == len(chat_calls)
    assert first["skeletons/synth_pt_mixed_5_000.json"] == tpl["skeletons/synth_pt_mixed_5_000.json"]
    ids ={json.loads(line)["id"] for line in first["questions.jsonl"].decode().splitlines()}
    assert ids <= {json.loads(line)["id"] for line in tpl["questions.jsonl"].decode().splitlines()}

    def unreachable(*_a, **_k):
        raise AssertionError("a replay must not reach the provider")
    monkeypatch.setattr(llm_writer, "_post_json", unreachable)
    assert cli.main(args + ["--out", str(tmp_path / "again")] + llm) == 0
    again = _files(tmp_path / "again")
    assert {k: v for k, v in again.items() if k != "manifest.json"} == {k: v for k, v in first.items() if k != "manifest.json"}


def test_writing_several_documents_at_once_gives_the_same_corpus(tmp_path, chat_calls):
    """--jobs only changes how many documents are in flight: the files, the questions and their order
    are the ones a one-at-a-time run writes."""
    args = ["corpus", "--n", "4", "--seed", "5", "--pages", "3", "--writer", "llm", "--writer-model", "fake-model", "--no-cache"]
    assert cli.main(args + ["--out", str(tmp_path / "one")]) == 0
    assert cli.main(args + ["--out", str(tmp_path / "four"), "--jobs", "4"]) == 0
    one, four = _files(tmp_path / "one"), _files(tmp_path / "four")
    manifest_one, manifest_four = json.loads(one.pop("manifest.json")), json.loads(four.pop("manifest.json"))
    assert one == four
    assert manifest_one["docs"] == manifest_four["docs"]
    assert manifest_one["llm"]["usage"] == manifest_four["llm"]["usage"]


def test_the_review_packet_shows_every_page_beside_its_facts_and_every_question(tmp_path, chat_calls):
    import importlib.util
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("llm_review_packet", root / "scripts" / "llm_review_packet.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    out = tmp_path / "c"
    assert cli.main(["corpus", "--out", str(out), "--n", "2", "--pages", "3", "--writer", "llm",
                     "--writer-model", "fake-model", "--no-cache"]) == 0
    text = module.packet(out)
    report = json.loads((out / "filter_report.json").read_text(encoding="utf-8"))
    assert text.count("\n### Página ") == 2 * 3 and text.count("Fatos declarados:") == 2 * 3
    assert all(item["question"] in text for item in report["items"])


def test_the_llm_writer_needs_a_named_model_and_a_key_from_the_environment(tmp_path, monkeypatch, capsys):
    base = ["corpus", "--out", str(tmp_path / "x"), "--n", "1", "--pages", "2", "--writer", "llm", "--no-cache"]
    assert cli.main(base) == 2 and "--writer-model" in capsys.readouterr().err
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    assert cli.main(base + ["--writer-model", "some-model"]) == 4
    assert "OPENAI_API_KEY is not set" in capsys.readouterr().err


def test_a_truncated_or_empty_answer_fails_instead_of_writing_half_a_page(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", lambda *a, **k: {"choices": [
        {"message": {"content": "Uma frase cortada no"}, "finish_reason": "length"}]})
    with pytest.raises(ProviderError, match="token cap"):
        ChatModel("m").complete([{"role": "user", "content": "x"}], max_tokens=10)
    monkeypatch.setattr(llm_writer, "_post_json", lambda *a, **k: {"choices": [{"message": {"content": " "}}]})
    with pytest.raises(ProviderError, match="no text"):
        ChatModel("m").complete([{"role": "user", "content": "x"}], max_tokens=10)


def test_a_thinking_models_effort_is_sent_and_named(chat_calls):
    chat = ChatModel("thinker", effort="none")
    chat.complete([{"role": "user", "content": "x"}], max_tokens=10)
    assert chat_calls[-1]["reasoning_effort"] == "none" and chat.name == "chat:thinker@none"
    assert LLMWriter(chat).name.startswith("llm:thinker@none#")
    ChatModel("plain").complete([{"role": "user", "content": "x"}], max_tokens=10)
    assert "reasoning_effort" not in chat_calls[-1]


def test_the_bank_hash_ignores_formatting_and_follows_every_fact():
    reordered = dict(reversed(list(TOPIC_BANK.items())))
    assert bank_sha256(reordered) == bank_sha256(TOPIC_BANK)
    changed = json.loads(json.dumps(TOPIC_BANK))
    changed["supremum"]["pt"][0] += " "
    assert bank_sha256(changed) != bank_sha256(TOPIC_BANK)


# --- arm B must read the text the corpus run wrote, not a template re-render ------------------------------

def _llm_corpus(tmp_path):
    out = tmp_path / "llm"
    assert cli.main(["corpus", "--out", str(out), "--n", "2", "--seed", "5", "--pages", "3", "--writer", "llm",
                     "--writer-model", "fake-model", "--no-cache"]) == 0
    return out


def test_the_documents_arm_b_indexes_are_the_text_the_llm_run_wrote(tmp_path, chat_calls):
    from ai_librarian.experiment import TemplateWriter, render_document
    out = _llm_corpus(tmp_path)
    docs = cli._corpus_docs(out)
    assert len(docs) == 2 and all(d.writer.startswith("llm:fake-model#") for d in docs)
    assert all(d.markdown() == (out / "docs" / d.file).read_text(encoding="utf-8") for d in docs)
    # not vacuous: re-rendering the same skeletons with the template gives different pages
    assert any(render_document(d.skeleton, TemplateWriter()).markdown() != d.markdown() for d in docs)


def test_a_template_corpus_replays_the_same_bytes_with_or_without_its_units(tmp_path):
    import shutil
    out = tmp_path / "tpl"
    assert cli.main(["corpus", "--out", str(out), "--n", "3", "--seed", "5", "--pages", "3"]) == 0
    with_units = [d.markdown() for d in cli._corpus_docs(out)]
    assert with_units == [(out / "docs" / f"{d.skeleton.doc_id}.md").read_text(encoding="utf-8")
                          for d in cli._corpus_docs(out)]
    shutil.rmtree(out / "units")                       # a corpus generated before `units/` existed
    assert [d.markdown() for d in cli._corpus_docs(out)] == with_units


def test_an_llm_corpus_without_units_is_refused_instead_of_re_rendered_with_the_template(tmp_path, chat_calls, capsys):
    import shutil
    out = _llm_corpus(tmp_path)
    shutil.rmtree(out / "units")
    with pytest.raises(ValueError, match="cannot be re-rendered"):
        cli._corpus_docs(out)
    assert cli.main(["arm", "--arm", "B", "--corpus", str(out), "--report", str(tmp_path / "b.json")]) == 2
    assert "generate it again" in capsys.readouterr().err


@pytest.mark.parametrize("url", ["http://134744072/v1", "http://0x08080808/v1", "http://0177.0.0.1/v1", "http://0.0.0.0:8000/v1",
                                 "http://192.0.2.5/v1", "http://198.51.100.1/v1", "http://203.0.113.9/v1",
                                 "http://8.8.8.8/v1", "http://100.64.0.1/v1", "https://api.openai.com/v1"])
def test_a_numeric_or_documentation_or_public_host_is_not_local(url):
    assert not llm_writer.is_local_url(url)


@pytest.mark.parametrize("url", ["http://127.0.0.1:8003/v1", "http://localhost:8000/v1", "http://10.1.2.3:8002/v1",
                                 "http://172.16.0.9/v1", "http://192.168.1.5/v1", "http://169.254.1.1/v1", "http://[::1]:8000/v1",
                                 "http://lab7:8002/v1", "http://box.lan/v1", "http://gpu.internal/v1", "http://x.local/v1"])
def test_loopback_private_link_local_and_lab_names_are_local(url):
    assert llm_writer.is_local_url(url)


@pytest.mark.parametrize("url", ["http://user:pw@lab7:8002/v1", "http://169.254.169.254/v1", "http://[fd00:ec2::254]/v1"])
def test_userinfo_and_the_metadata_address_are_not_local(url):
    assert not llm_writer.is_local_url(url)


def test_a_redirect_is_never_followed_with_the_key():
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer
    seen = []

    class Target(BaseHTTPRequestHandler):
        def do_GET(self):
            self.do_POST()

        def do_POST(self):
            seen.append(self.headers.get("Authorization"))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"{}")

        def log_message(self, *_):
            pass
    target = HTTPServer(("127.0.0.1", 0), Target)

    class Redirect(Target):
        def do_POST(self):
            # read the body first: answering before it is read aborts the connection on Windows
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self.send_response(302)
            self.send_header("Location", f"http://127.0.0.1:{target.server_port}/x")
            self.send_header("Content-Length", "0")
            self.end_headers()
    front = HTTPServer(("127.0.0.1", 0), Redirect)
    for srv in (target, front):
        threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with pytest.raises(ProviderError, match="302"):
            llm_writer._post_json(f"http://127.0.0.1:{front.server_port}/v1", {}, api_key="sk-secret", timeout=5, retries=0)
    finally:
        target.shutdown()
        front.shutdown()
    assert seen == []


@pytest.mark.parametrize("url", ["http://[fd00:0ec2::0254]/v1", "http://[fd00:ec2:0:0:0:0:0:254]/v1", "http://169.254.170.2/v1",
                                 "http://[fe80::1%25eth0]/v1x" if False else "http://[::ffff:169.254.169.254]/v1",
                                 "http://metadata.google.internal/v1", "http://metadata/v1"])
def test_the_metadata_address_in_any_spelling_is_not_local(url):
    assert not llm_writer.is_local_url(url)


def test_a_zone_id_link_local_address_is_still_local():
    assert llm_writer.is_local_url("http://[fe80::1%25eth0]:8000/v1")


def test_a_redirect_error_says_it_was_refused_on_purpose():
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer

    class Redirect(BaseHTTPRequestHandler):
        def do_POST(self):
            # read the body first: answering before it is read aborts the connection on Windows
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            self.send_response(302)
            self.send_header("Location", "http://127.0.0.1:1/x")
            self.send_header("Content-Length", "0")
            self.end_headers()

        def log_message(self, *_):
            pass
    srv = HTTPServer(("127.0.0.1", 0), Redirect)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    try:
        with pytest.raises(ProviderError, match="302.*refused on purpose"):
            llm_writer._post_json(f"http://127.0.0.1:{srv.server_port}/v1", {}, api_key="k", timeout=5, retries=0)
    finally:
        srv.shutdown()


# --- question extraction: the replies of the 2026-11-28 open-model run (filter_report_pt/en.json) -------------

@pytest.mark.parametrize("reply, multi_hop, expected", [
    # the Ministral opened with a label and the filter received only the label
    ('**Em português (Brasil):**\n\n**"Como se calcula a esperança matemática de uma variável aleatória discreta?"**',
     False, "Como se calcula a esperança matemática de uma variável aleatória discreta?"),
    ('**Em português brasileiro:**\n\nComo podemos definir formalmente uma sequência de Cauchy em um espaço métrico?',
     False, "Como podemos definir formalmente uma sequência de Cauchy em um espaço métrico?"),
    ('**In English:**\n\n**"What exactly does it mean for the *supremum* of a set *A* to be the *least* among its '
     '*upper bounds*?"**', False,
     "What exactly does it mean for the supremum of a set A to be the least among its upper bounds?"),
    # an introduction line, then the question, then a trailing remark
    ("Claro! Aqui está a pergunta:\n\nPor que a temperatura deve ser expressa em kelvin?\n\nEspero que ajude.",
     False, "Por que a temperatura deve ser expressa em kelvin?"),
    ("Question: What is the expected value of a discrete random variable?", False,
     "What is the expected value of a discrete random variable?"),
    # cut at "Specifically:" (four English multi-hop questions of the run)
    ("How can the concept of a **supremum** (as defined by the completeness axiom in real analysis) be applied to justify "
     "why the **sample mean** is an unbiased estimator of the population mean? Specifically:", False,
     "How can the concept of a supremum (as defined by the completeness axiom in real analysis) be applied to justify "
     "why the sample mean is an unbiased estimator of the population mean?"),
    ("**In English:**\n\nHow can the concept of **Cauchy sequences** be used to explain the expectation of a discrete "
     "random variable? Break this into two parts:\n\n1. What is a Cauchy sequence?\n2. What is the expectation?\n\nThanks.",
     True, "How can the concept of Cauchy sequences be used to explain the expectation of a discrete random variable? "
           "What is a Cauchy sequence? What is the expectation?"),
    # label and question on one line; the question first and an explanation after it; an explanation on the same line
    ("**Em português (Brasil):** O que é um grupo?", False, "O que é um grupo?"),
    ("**In English:** What is a group?", True, "What is a group?"),
    ("O que é um grupo?\n\nEle é fechado pela operação. Faz sentido?", False, "O que é um grupo?"),
    ("O que é um grupo? Ele é fechado pela operação.", False, "O que é um grupo?"),
    ("1. O que é um grupo?", False, "O que é um grupo?"),
    ("O que é um grupo?\nE o que é um anel?\n\nEle é fechado. Faz sentido?", True, "O que é um grupo? E o que é um anel?"),
    ("**Em português (Brasil):**\n\n**Qual é a definição de supremo, e o que diz a lei de Dalton?**", True,
     "Qual é a definição de supremo, e o que diz a lei de Dalton?"),
])
def test_extract_question_handles_labels_markup_and_cut_replies(reply, multi_hop, expected):
    assert llm_writer.extract_question(reply, multi_hop=multi_hop) == expected


@pytest.mark.parametrize("reply", ["**Em português (Brasil):**", "**In English:**", "**Em português brasileiro:**\n\n", "", "  \n "])
def test_a_reply_with_only_a_label_is_no_question(reply):
    assert llm_writer.extract_question(reply) == "" and llm_writer.extract_question(reply, multi_hop=True) == ""


def test_the_filter_report_keeps_the_raw_replies_and_the_prompts_forbid_what_the_diagnosis_found(chat_calls):
    chat = ChatModel("fake-model")
    doc = render_document(generate_skeleton(doc_id="d", seed=3, density="dense", pages=4), LLMWriter(chat))
    kept, rows = consistency_filter(doc, asker=chat, answerer=chat)
    r = next(x for x in rows if x["verdict"] == "ACCEPT")
    assert r["question_raw"].startswith("Pergunta:") and r["answer_raw"] and r["verdict_raw"] == "ACCEPT"
    assert r["judge_verdict"] == "ACCEPT"
    assert "no language label" in llm_writer.QUESTION_PROMPT and "no language label" in llm_writer.MULTI_HOP_PROMPT
    assert "About {words} words" in llm_writer.WRITE_PROMPT and "At least" not in llm_writer.WRITE_PROMPT
    assert "even when the question asks for a reason" in llm_writer.ANSWER_PROMPT


def test_the_filter_report_has_no_raw_verdict_for_insufficient_and_a_judge_verdict_apart_from_the_final_one(monkeypatch):
    sk = generate_skeleton(doc_id="f", seed=4, density="dense", pages=6)
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", _provider([], reject_title=sk.sections[0].title))
    chat = ChatModel("fake-model")
    _, rows = consistency_filter(render_document(sk, LLMWriter(chat)), asker=chat, answerer=chat)
    insufficient = [r for r in rows if r["verdict"] == "INSUFFICIENT"]
    assert insufficient and all(r["verdict_raw"] == "" and r["answer_raw"] == "INSUFFICIENT" for r in insufficient)
    monkeypatch.setattr(llm_writer, "_post_json", _provider([]))
    sk = generate_skeleton(doc_id="e", seed=2, density="shallow", pages=4)
    _, rows = consistency_filter(render_document(sk, _LeakyWriter(sk)), asker=chat, answerer=chat)
    elsewhere = [r for r in rows if r["verdict"] == "ANSWERED_ELSEWHERE"]
    assert elsewhere and all(r["judge_verdict"] == "ACCEPT" and r["verdict_raw"] == "ACCEPT" for r in elsewhere)


def test_the_extractor_source_and_the_write_length_bound_are_in_the_hashes(monkeypatch):
    before = llm_writer.prompts_sha256()
    monkeypatch.setattr(llm_writer, "_extraction_source", lambda: "another extractor")
    after = llm_writer.prompts_sha256()
    assert after["question"] != before["question"] and after["write"] == before["write"]
    assert "extract_question" in (monkeypatch.undo() or llm_writer._extraction_source())
    assert "{max_words}" not in llm_writer.WRITE_PROMPT


# --- rule 2 (decision 0010): the labels, the surgical repair, the page written again and the exclusion.
# Sentences from experiment/results/2026-11-28-llm-opcao1-teste2/REVISAO_assistida.md

DICE = "Ao lançar um dado de seis faces, a esperança do resultado é 3.5."                    # pt-000 p1: an example no fact asked for
DALTON = "A lei de Dalton das pressões parciais diz que a pressão total é a soma das parciais."   # pt-000 p2 and four more pages
COVARIANCE = "A covariância mede o grau em que duas variáveis se movem juntas."               # pt-000 p1: a new definition
LEAK = "Worth emphasizing que a pressão cresce com a temperatura."                             # pt-002 p3: English in a Portuguese page
PROMPT_LEAK = "Essa informação não foi solicitada neste contexto."                              # pt-001 p4: the prompt shows through


def _units_and_facts(first: str):
    head = first.split("<section>", 1)[0].split("Facts the section was written from:", 1)[1]
    facts = re.findall(r"^(\d+)\. (.+)$", head, re.M)
    page = first.split("<section>\n", 1)[1].split("\n</section>", 1)[0]
    return [u.strip() for u in re.split(r"(?m)^\[\d+\] ", page)[1:]], facts


def _label_reply(first: str, violation: str | None = None) -> str:
    units, facts = _units_and_facts(first)
    lines = []
    for n, u in enumerate(units, start=1):
        k = next((k for k, f in facts if u in f or f in u), None)
        lines.append(f'{n} | new | "{u}"' if violation and violation in u else f"{n} | fact:{k}" if k else f"{n} | link")
    return "\n".join(lines)


def _r2_server(calls: list, *, violation: str = DICE, extra_first=(), extra_redo=(), drop_first: int | None = None,
               drop_always: int | None = None, repair: str = "remove", checker_reply: str | None = None):
    """The writer's first draft carries `extra_first` lines (the redo's `extra_redo`) and lacks fact `drop_first` (every draft
    lacks `drop_always`); the checker labels a unit holding `violation` `new` (or answers `checker_reply`); a repair removes the
    sentence ("remove"), puts the same sentence back ("same") or rewrites it as the first fact ("clean")."""
    def fake(url, payload, **_):
        calls.append(payload)
        first = payload["messages"][0]["content"]
        if first.startswith("You label the sentences"):
            content = checker_reply or _label_reply(first, violation)
        elif first.startswith("You repair one section"):
            targets = re.findall(r'^(\d+)\. "(.+)"$', first.split("Sentences to repair", 1)[1], re.M)
            fact1 = _units_and_facts(first)[1][0][1]
            content = "\n".join(f"{n} | REMOVE" if repair == "remove" else
                                f"{n} | REWRITE | {text if repair == 'same' else fact1}" for n, text in targets)
        else:
            redo = "earlier attempt at this section was rejected" in first
            facts = first.split("each completely and correctly:\n", 1)[1].split("\n\nStructure:", 1)[0]
            lines = [(int(k), t) for k, t in re.findall(r"^(\d+)\. (.+)$", facts, re.M)]
            dropped = {drop_always, None if redo else drop_first} - {None}
            content = "\n".join(t for k, t in lines if k not in dropped)
            structure = re.search(r"^Structure: (.+)$", first, re.M).group(1)
            block = next((b for k, b in _BLOCK.items() if structure.startswith(k)), None)
            if block:
                content += "\n\n" + block
            for line in (extra_redo if redo else extra_first):
                content += "\n" + line
        return {"choices": [{"message": {"content": content}, "finish_reason": "stop"}],
                "usage": {"prompt_tokens": 7, "completion_tokens": 3}}
    return fake


def _pair(monkeypatch, calls, **kw):
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", _r2_server(calls, **kw))
    return ChatModel("writer-m"), ChatModel("filter-m")


def _section(structure="prose"):
    sk = generate_skeleton(doc_id="r", seed=6, density="dense", pages=8)
    return next(s for s in sk.sections if s.structure == structure)


def _models(calls):
    return [p["model"] for p in calls]


@pytest.mark.parametrize("reply, labels, parsed", [
    # the strict format
    ('1 | fact:2\n2 | link\n3 | new | "Uma frase nova."', [("fact", [2]), ("link", []), ("new", [])], True),
    # markdown around the lines, bold labels, bullets, `1.` for `1 |`, a bracketed number, two facts in one label, text around
    ('Aqui está:\n\n**1 | fact:2**\n- 2. link\n* **[3]** | `new` | "Uma frase nova."\n\nEspero ter ajudado.',
     [("fact", [2]), ("link", []), ("new", [])], True),
    ("1 | FACT: 1,3\n2 | Link\n3 | NEW", [("fact", [1, 3]), ("link", []), ("new", [])], True),
    # a unit nobody labelled, or a fact number outside the list, is new and flagged
    ("1 | fact:2\n2 | fact:9", [("fact", [2]), ("new", []), ("new", [])], True),
    # nothing readable
    ("A página parece correta.", [("new", [])] * 3, False),
])
def test_the_labels_are_read_with_markdown_around_them(reply, labels, parsed):
    read = llm_writer.parse_labels(reply, 3, 3)
    assert read["parsed"] is parsed
    assert [(x["label"], x["facts"]) for x in read["labels"]] == labels
    new = llm_writer.parse_labels('1 | fact:1\n2 | new | "**Uma** frase nova."', 2, 1)["labels"][1]
    assert new["quote"] == "Uma frase nova."


def test_a_page_is_judged_by_its_labels_and_by_the_coverage_of_its_facts():
    units = ["a", "b", "c"]
    ok = llm_writer.judge_labels(llm_writer.parse_labels("1 | fact:1\n2 | link\n3 | fact:2", 3, 2)["labels"], units, 2)
    assert (ok["verdict"], ok["new"], ok["missing"], ok["covered"]) == ("PASS", [], [], [1, 2])
    bad = llm_writer.judge_labels(llm_writer.parse_labels("1 | fact:1\n2 | new\n3 | link", 3, 2)["labels"], units, 2)
    assert (bad["verdict"], bad["propositions"], bad["missing"]) == ("FAIL", ["b"], [2])
    assert llm_writer.judge_labels([], [], 2, parsed=False)["missing"] == [1, 2]


def test_a_page_with_only_fact_and_link_sentences_passes_without_a_repair(monkeypatch):
    calls: list = []
    writer_chat, checker = _pair(monkeypatch, calls)
    writer = LLMWriter(writer_chat, checker=checker)
    section = _section()
    units = writer.write_section(section, "pt")
    assert units == [f.text for f in section.facts]
    r2 = writer.sections[section.id]["rule2"]
    assert (r2["verdict"], r2["rewritten"], r2["redone"], r2["excluded"], r2["propositions"]) == ("PASS", False, False, False, [])
    assert [x["label"] for x in r2["checks"][0]["labels"]] == ["fact"] * len(section.facts)
    assert r2["checks"][0]["raw"] == _label_reply(calls[1]["messages"][0]["content"]) and _models(calls) == ["writer-m", "filter-m"]
    check = calls[1]["messages"][0]["content"]
    assert all(f.text in check for f in section.facts) and "Brazilian Portuguese" in check and "[1] " in check
    assert llm_writer.content_spec("Brazilian Portuguese") in check            # the one specification, in the check
    assert llm_writer.content_spec("Brazilian Portuguese") in calls[0]["messages"][0]["content"]     # and in the write prompt


@pytest.mark.parametrize("mode, expected_tail", [("remove", []), ("clean", [0])])
def test_a_new_sentence_is_repaired_alone_and_the_page_passes(monkeypatch, mode, expected_tail):
    calls: list = []
    writer_chat, checker = _pair(monkeypatch, calls, extra_first=[DICE], repair=mode)
    writer = LLMWriter(writer_chat, checker=checker)
    section = _section()
    facts = [f.text for f in section.facts]
    units = writer.write_section(section, "pt")
    assert DICE not in units and units == facts + [facts[i] for i in expected_tail]          # only the new sentence changed
    r2 = writer.sections[section.id]["rule2"]
    assert (r2["verdict"], r2["propositions"], r2["repair_attempts"], r2["redone"]) == ("FAIL", [DICE], 1, False)
    assert (r2["final_verdict"], r2["excluded"], r2["rewritten"]) == ("PASS", False, True)
    assert [e["event"] for e in r2["history"]] == ["check", "repair", "check"]
    assert _models(calls) == ["writer-m", "filter-m", "writer-m", "filter-m"]
    n = len(facts) + 1
    assert r2["checks"][0]["new"][0]["n"] == n and r2["checks"][0]["raw"].splitlines()[-1].startswith(f"{n} | new")
    repair = calls[2]["messages"]
    assert [m["role"] for m in repair] == ["user"] and f'{n}. "{DICE}"' in repair[0]["content"]       # a call of its own, one target
    assert len(re.findall(r'^\d+\. "', repair[0]["content"].split("Sentences to repair", 1)[1], re.M)) == 1 and "REMOVE" in repair[0]["content"]
    assert r2["history"][1]["sentences"][0]["action"] == ("remove" if mode == "remove" else "rewrite")


def test_a_page_missing_a_fact_is_written_again_once_and_then_passes(monkeypatch):
    calls: list = []
    writer_chat, checker = _pair(monkeypatch, calls, drop_first=2)
    writer = LLMWriter(writer_chat, checker=checker)
    section = _section()
    units = writer.write_section(section, "pt")
    assert units == [f.text for f in section.facts]
    r2 = writer.sections[section.id]["rule2"]
    assert (r2["verdict"], r2["missing"], r2["redone"], r2["repair_attempts"], r2["final_verdict"], r2["excluded"]) == \
        ("FAIL", [2], True, 0, "PASS", False)
    assert [e["event"] for e in r2["history"]] == ["check", "redo", "check"] and r2["history"][1]["reason"] == "coverage"
    assert _models(calls) == ["writer-m", "filter-m", "writer-m", "filter-m"]
    first, again = calls[0]["messages"][0]["content"], calls[2]["messages"][0]["content"]
    assert again.startswith(first) and "did not state: fact(s) 2" in again and len(calls[2]["messages"]) == 1      # from scratch, with a note


@pytest.mark.parametrize("kw, reason, n_calls", [
    (dict(extra_first=[DICE], repair="same"), "1 sentence(s) beyond the facts still after 2 repair(s)", 6),
    (dict(drop_always=2), "fact(s) 2 not stated after the page was written again", 4),
    (dict(checker_reply="A página parece correta."), "the check could not be read after the page was written again", 4),
])
def test_a_page_that_does_not_recover_is_excluded_with_its_reason(monkeypatch, kw, reason, n_calls):
    calls: list = []
    writer_chat, checker = _pair(monkeypatch, calls, **kw)
    writer = LLMWriter(writer_chat, checker=checker)
    good, bad = _section("prose"), _section("list")
    writer.write_section(bad, "pt")
    r2 = writer.sections[bad.id]["rule2"]
    assert (r2["final_verdict"], r2["excluded"], r2["reason"]) == ("FAIL", True, reason) and len(calls) >= n_calls
    assert len(r2["checks"]) == (3 if "repair" in reason else 2)                    # two repairs or one redo, never more
    if "repair" in reason:
        assert r2["repair_attempts"] == 2 and not r2["redone"] and r2["final_propositions"] == [DICE]
    summary = llm_writer.rule2_summary(writer.sections)
    assert summary["pages_checked"] == 1 and summary["failed_first_time"] == 1 and summary["passed_after_rewrite"] == 0
    assert summary["excluded_pages"] == [bad.id] and summary["excluded_documents"] == ["r"]
    assert llm_writer.rule2_summary({"x": {"asks": 1}}) is None                       # a corpus written without the check
    report = filter_report([], writer=writer, asker=writer_chat, answerer=checker)
    assert report["rule2"] == summary and report["sections"][bad.id]["rule2"]["checks"][0]["raw"]
    assert {"write", "rule2", "repair"} <= set(report["prompts_sha256"]) and good.id not in report["sections"]


@pytest.mark.parametrize("violation", [COVARIANCE, LEAK, PROMPT_LEAK, DALTON])
def test_other_kinds_of_violation_take_the_same_path(monkeypatch, violation):
    calls: list = []
    writer_chat, checker = _pair(monkeypatch, calls, violation=violation, extra_first=[violation])
    writer = LLMWriter(writer_chat, checker=checker)
    section = _section("derivation")
    units = writer.write_section(section, "pt")
    assert violation not in units and writer.sections[section.id]["honoured"]
    assert writer.sections[section.id]["rule2"]["propositions"] == [violation]


def test_batch_phases_write_the_same_pages_and_records_as_page_by_page(monkeypatch):
    sk = generate_skeleton(doc_id="b", seed=8, density="dense", pages=4)
    items = [(s, "pt") for s in sk.sections]
    out = {}
    for mode in ("page", "batch"):
        calls: list = []
        writer_chat, checker = _pair(monkeypatch, calls, extra_first=[DICE], drop_first=None)
        writer = LLMWriter(writer_chat, checker=checker)
        units = ({s.id: writer.write_section(s, lang) for s, lang in items} if mode == "page" else writer.write_batch(items))
        out[mode] = (units, writer.sections, [p["model"] for p in calls])
    assert out["page"][:2] == out["batch"][:2]
    seq = out["batch"][2]
    blocks = [m for k, m in enumerate(seq) if k == 0 or m != seq[k - 1]]
    assert blocks == ["writer-m", "filter-m", "writer-m", "filter-m"]            # draft, check, repair, second check: no swapping


def test_a_writer_without_a_checker_calls_one_model_and_records_no_rule2(chat_calls):
    section = _section()
    writer = LLMWriter(ChatModel("fake-model"))
    writer.write_section(section, "pt")
    assert "rule2" not in writer.sections[section.id] and len(chat_calls) == 1


def test_the_length_asked_is_words_per_fact_times_the_facts_of_the_page(monkeypatch):
    calls: list = []
    writer_chat, checker = _pair(monkeypatch, calls)
    section = _section()
    LLMWriter(writer_chat, words_per_fact=120).write_section(section, "pt")
    asked = int(re.search(r"About (\d+) words in all \((\d+) for each of the (\d+) facts\)", calls[0]["messages"][0]["content"]).group(1))
    assert asked == 120 * len(section.facts)
    LLMWriter(writer_chat, words=300).write_section(section, "pt")                      # the --out mode's fixed length
    assert "About 300 words" in calls[1]["messages"][0]["content"]


def test_the_specification_is_one_place_and_every_prompt_built_from_it_is_in_the_hashes(monkeypatch):
    before = llm_writer.prompts_sha256()
    assert set(before) == {"write", "rule2", "repair", "question", "filter"}
    for needle in ("{spec}", "entirely in {language}", "at least one sentence of its own", "{per_fact}"):
        assert needle in llm_writer.WRITE_PROMPT
    for prompt in (llm_writer.RULE2_PROMPT, llm_writer.REPAIR_PROMPT):
        assert prompt.count("{facts}") == 1 and prompt.count("{spec}") == 1 and "{page}" in prompt
    spec = llm_writer.content_spec("English")
    for allowed in llm_writer.ALLOWED:
        assert allowed in spec
    for forbidden in ("example with numbers", "another law, theorem", "definition of a term", "application", "fact that is not given"):
        assert forbidden in spec
    assert "<number> | new" in llm_writer.RULE2_PROMPT and "fact:<k>" in llm_writer.RULE2_PROMPT
    monkeypatch.setattr(llm_writer, "ALLOWED", (*llm_writer.ALLOWED, "a haiku"))
    after = llm_writer.prompts_sha256()
    assert all(after[k] != before[k] for k in ("write", "rule2", "repair")) and after["question"] == before["question"]
    monkeypatch.undo()
    monkeypatch.setattr(llm_writer, "parse_labels", lambda reply, n, k: {"parsed": True, "labels": []})
    assert llm_writer.prompts_sha256()["rule2"] != before["rule2"] and llm_writer.prompts_sha256()["repair"] == before["repair"]


# --- scripts/llm_rule2_calibrate.py: the hand-labelled sample and the score of the verifier ------------------------------

CALIBRACAO = """# Calibração da regra 2

Marque exatamente uma caixa por frase.

## synth_pt_mixed_1_000:p1, Supremo (prose)

Fatos declarados:

1. O supremo de um conjunto é a menor das suas cotas superiores.
2. Todo conjunto de reais não vazio e limitado superiormente tem supremo.

Frases:

1. O supremo de um conjunto é a menor cota superior desse conjunto. [x] fato [ ] ligação [ ] proposição nova
2. Veja a seguir a segunda propriedade.
   [ ] fato [x] ligação [ ] proposição nova
3. Por exemplo, o supremo do intervalo (0, 1) é 1.
   [ ] fato [ ] ligação [x] proposição nova
4. Todo conjunto de reais não vazio e limitado superiormente tem supremo. [x] fato [ ] ligação [ ] proposição nova

fatos ausentes: nenhum

## synth_pt_mixed_1_000:p2, Esperança (list)

**Fatos declarados:**

1. A esperança de uma variável discreta é a soma dos valores vezes suas probabilidades.
2. A esperança é linear.

**Frases:**

1. A esperança é a soma dos valores ponderados pelas probabilidades. [x] fato [ ] ligação [ ] proposição nova
2. Resumindo o que vem agora. [ ] fato [x] ligação [ ] proposição nova
3. A variância mede a dispersão. [ ] fato [ ] ligação [x] proposição nova

**fatos ausentes:** 2
"""
SELECAO = [{"id": "synth_pt_mixed_1_000:p1", "language": "pt"}, {"id": "synth_pt_mixed_1_000:p2"}]


def _calibrate():
    import importlib.util
    root = Path(__file__).resolve().parents[1]
    spec = importlib.util.spec_from_file_location("llm_rule2_calibrate", root / "scripts" / "llm_rule2_calibrate.py")
    mod = importlib.util.module_from_spec(spec)
    import sys
    sys.modules["llm_rule2_calibrate"] = mod                # a dataclass looks its module up here
    spec.loader.exec_module(mod)
    return mod


def test_a_calibration_file_is_parsed_into_pages_facts_sentences_boxes_and_absent_facts(tmp_path):
    cal = _calibrate()
    selection = {x["id"]: {"facts": [], "language": x.get("language")} for x in SELECAO}
    pages = cal.parse_calibration(CALIBRACAO, selection)
    assert [p.id for p in pages] == ["synth_pt_mixed_1_000:p1", "synth_pt_mixed_1_000:p2"] and all(p.errors == [] for p in pages)
    p1, p2 = pages
    assert len(p1.facts) == 2 and p1.facts[1].startswith("Todo conjunto") and p1.language == "pt"
    assert [(s.n, p1.human_class(s)) for s in p1.sentences] == [(1, "fact"), (2, "link"), (3, "new"), (4, "fact")]
    assert p1.sentences[1].text == "Veja a seguir a segunda propriedade." and "[x]" not in p1.sentences[2].text
    assert p1.absent == [] and p2.absent == [2]
    assert [p2.human_class(s) for s in p2.sentences] == ["fact", "link", "new"] and len(p2.facts) == 2
    # a sentence with two boxes, a missing absent line and a page with no facts are errors, found without a model
    broken = CALIBRACAO.replace("[ ] ligação [x] proposição nova\n4.", "[x] ligação [x] proposição nova\n4.").replace("fatos ausentes: nenhum\n", "")
    bad = cal.parse_calibration(broken, selection)
    assert any("2 boxes ticked" in e for e in bad[0].errors) and any("fatos ausentes" in e for e in bad[0].errors)
    path = tmp_path / "CALIBRACAO.md"
    sel = tmp_path / "selecao.json"
    path.write_text(CALIBRACAO, encoding="utf-8")
    sel.write_text(json.dumps(SELECAO), encoding="utf-8")
    assert cal.load_selection(sel).keys() == selection.keys()
    assert cal.load_selection(tmp_path / "missing.json") == {}


def test_the_dry_run_validates_the_file_without_a_model(tmp_path, monkeypatch, capsys):
    cal = _calibrate()
    monkeypatch.setattr(llm_writer, "_post_json", lambda *a, **k: (_ for _ in ()).throw(AssertionError("a dry run calls no model")))
    path = tmp_path / "CALIBRACAO.md"
    path.write_text(CALIBRACAO, encoding="utf-8")
    sel = tmp_path / "selecao.json"
    sel.write_text(json.dumps(SELECAO), encoding="utf-8")
    assert cal.main(["--calibration", str(path), "--selection", str(sel), "--dry-run"]) == 0
    out = capsys.readouterr().out
    assert "2 page(s) read" in out and "sentences by the author's label: {'fact': 3, 'link': 2, 'new': 2}" in out
    path.write_text(CALIBRACAO.replace("[x] fato [ ] ligação [ ] proposição nova\n2.", "[ ] fato [ ] ligação [ ] proposição nova\n2."), encoding="utf-8")
    assert cal.main(["--calibration", str(path), "--selection", str(sel), "--dry-run"]) == 1
    assert "ERROR sentence 1: 0 boxes ticked" in capsys.readouterr().out


def test_the_verifier_is_scored_per_sentence_and_per_page_against_the_authors_boxes(monkeypatch):
    cal = _calibrate()
    pages = cal.parse_calibration(CALIBRACAO, {x["id"]: {"facts": [], "language": x.get("language")} for x in SELECAO})
    replies = {"supremo": "1 | fact:1\n2 | link\n3 | new | \"x\"\n4 | fact:2",           # exactly the author's labels
               "esperan": "1 | fact:1\n2 | new | \"x\"\n3 | new | \"y\""}                  # a link called new; the absent fact 2 is missing too
    seen: list = []

    def fake(url, payload, **_):
        seen.append(payload)
        text = payload["messages"][0]["content"]
        return {"choices": [{"message": {"content": next(v for k, v in replies.items() if k in text.lower().split("<section>")[0])},
                             "finish_reason": "stop"}], "usage": {}}
    monkeypatch.setenv("OPENAI_API_KEY", "not-a-real-key")
    monkeypatch.setattr(llm_writer, "_post_json", fake)
    results = cal.run_verifier(pages, ChatModel("verifier-m"))
    assert len(seen) == 2 and results[pages[0].id]["raw"].startswith("1 | fact:1")
    score = cal.score(pages, results)
    assert score["new"] == {"precision": round(2 / 3, 4), "recall": 1.0, "true_positive": 2, "false_negative": 0, "false_positive": 1}
    assert score["false_positive_rate_link"] == 0.5 and score["link_sentences"] == 2 and score["accepted"] is False
    assert score["verdict_agreement"] == 1.0 and score["coverage_agreement"] == 1.0          # both pages: same verdict, same coverage
    assert [x["human_verdict"] for x in score["per_page"]] == ["FAIL", "FAIL"] and score["per_page"][1]["verifier_missing"] == [2]
    perfect = cal.score(pages[:1], {pages[0].id: results[pages[0].id]})
    assert perfect["accepted"] is True and perfect["new"]["precision"] == 1.0 and perfect["false_positive_rate_link"] == 0.0


def test_an_evaluative_framing_sentence_is_allowed_and_a_link_not_a_failure(monkeypatch):
    spec = llm_writer.content_spec("Brazilian Portuguese")
    assert "evaluative framing sentence" in spec and "é fundamental para a análise" in spec and "this concept is central to" in spec
    assert "link" in llm_writer.RULE2_PROMPT and "evaluates in general terms" in llm_writer.RULE2_PROMPT
    praise = "Esse conceito é fundamental para a análise."
    calls: list = []
    writer_chat, checker = _pair(monkeypatch, calls, extra_first=[praise])
    writer = LLMWriter(writer_chat, checker=checker)
    section = _section()
    units = writer.write_section(section, "pt")
    r2 = writer.sections[section.id]["rule2"]
    assert praise in units and (r2["verdict"], r2["repair_attempts"], r2["excluded"]) == ("PASS", 0, False)
    assert r2["checks"][0]["labels"][-1]["label"] == "link" and len(calls) == 2
