"""`scripts/strip_markup.py`: a corpus without structural markup keeps its words, its questions and the oracle's pages,
loses titles and layout, and both B and F run on it. Nothing here needs a model or an API."""

import importlib.util
import json
import shutil
import sys
from pathlib import Path

import pytest

from ai_librarian import cli
from ai_librarian.experiment.corpus import load_corpus_documents
from ai_librarian.experiment.oracle import boundary_labels, oracle_micro_documents
from ai_librarian.retrieval.chunking import read_markdown
from ai_librarian.segmenter.evaluation import evaluate
from ai_librarian.segmenter.manifest import TrainingManifest
from ai_librarian.segmenter.satellite import SatelliteSegmenter

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
_SPEC = importlib.util.spec_from_file_location("strip_markup", ROOT / "scripts" / "strip_markup.py")
sm = importlib.util.module_from_spec(_SPEC)
_SPEC.loader.exec_module(sm)

TICK = chr(96)


@pytest.fixture
def template(tmp_path):
    out = tmp_path / "t"
    assert cli.main(["corpus", "--out", str(out), "--n", "4", "--seed", "1"]) == 0
    return out


def _marked(template: Path, tmp_path: Path) -> Path:
    """The template corpus with markup put into its units, as a model's pages carry it (the same units, one added)."""
    out = tmp_path / "m"
    shutil.copytree(template, out)
    for p in sorted((out / "units").glob("*.json")):
        units = json.loads(p.read_text(encoding="utf-8"))
        for us in units.values():
            us[0] = "**" + us[0].rstrip(".") + "**."
            us[1] = "- " + us[1]
            us += ["| Fato | Valor |\n| --- | --- |\n| " + us[2].rstrip(".") + " | $|x_n| \\le M$ |",
                   "_" + us[-1].rstrip(".") + "_.", "$$\n|x_n| \\le M\n$$"]
        p.write_text(json.dumps(units, ensure_ascii=False), encoding="utf-8")
    labels = {d.file: boundary_labels(d) for d in load_corpus_documents(out)}     # a page's first unit is still its first
    (out / "oracle_labels.json").write_text(json.dumps(labels), encoding="utf-8")
    return out


@pytest.mark.parametrize("unit,expected", [
    ("**Teorema.** Seja $x_n$ uma *sequencia* de _Cauchy_ em $\\mathbb{R}$; veja [Wiki](http://a.b/c_d) e " + TICK + "code" + TICK + ".",
     "Teorema. Seja $x_n$ uma sequencia de Cauchy em $\\mathbb{R}$; veja Wiki e code."),
    ("| Fact | Setting |\n| --- | :---: |\n| $|x_n|$ bound | Reals |", "Fact; Setting\n$|x_n|$ bound; Reals"),
    ("- item **um** com 3 * 4 = 12", "item um com 3 * 4 = 12"),
    ("2. segundo item", "segundo item"),
    ("1) outro", "outro"),
    ("$$\n|x_n| \\le M\n$$", "$$\n|x_n| \\le M\n$$"),
    ("snake_case_name e 2*3*4 e $5 e $6", "snake_case_name e 2*3*4 e $5 e $6"),
    ("> citacao com __negrito__ e ***ambos***", "citacao com negrito e ambos"),
    ("## Titulo dentro", "Titulo dentro"),
    ("frase simples.", "frase simples."),
])
def test_strip_unit(unit, expected):
    assert sm.strip_unit(unit) == expected


def test_strip_unit_counts_what_it_removes():
    counts = sm._new_counts()
    sm.strip_unit("| a | b |\n| --- | --- |\n| **c** | d |", counts)
    assert counts["table_row"] == 2 and counts["table_separator"] == 1 and counts["emphasis"] == 1


def test_the_template_corpus_has_no_markup_in_its_units_and_comes_out_with_the_same_ones(template, tmp_path):
    rec = sm.strip_corpus(template, tmp_path / "n")
    assert rec["units"]["changed"] == 0 and rec["units"]["dropped"] == 0 and rec["removed"]["emphasis"] == 0
    for p in (template / "units").glob("*.json"):
        assert json.loads(p.read_text(encoding="utf-8")) == json.loads((tmp_path / "n" / "units" / p.name).read_text(encoding="utf-8"))
    assert (template / "questions.jsonl").read_bytes() == (tmp_path / "n" / "questions.jsonl").read_bytes()
    assert json.loads((template / "oracle_labels.json").read_text()) == json.loads((tmp_path / "n" / "oracle_labels.json").read_text())


def test_markup_goes_and_the_oracle_pages_and_labels_stay(template, tmp_path):
    marked = _marked(template, tmp_path)
    rec = sm.strip_corpus(marked, tmp_path / "n")
    out = tmp_path / "n"
    before, after = load_corpus_documents(marked), load_corpus_documents(out)
    assert [len(d.pages) for d in before] == [len(d.pages) for d in after]
    assert [[len(p.sentences) for p in d.pages] for d in before] == [[len(p.sentences) for p in d.pages] for d in after]
    assert [[m.pages for m in oracle_micro_documents(d)] for d in before] == [[m.pages for m in oracle_micro_documents(d)] for d in after]
    assert json.loads((marked / "oracle_labels.json").read_text()) == json.loads((out / "oracle_labels.json").read_text())
    text = " ".join(u for d in after for u in d.sentences)
    assert "**" not in text and "| ---" not in text and "- Os" not in text and "_." not in text
    assert "$|x_n| \\le M$" in text and "$$\n|x_n| \\le M\n$$" in text          # LaTeX is content, kept
    r = rec["removed"]
    assert r["emphasis"] > 0 and r["item"] > 0 and r["table_separator"] > 0 and r["table_row"] > 0
    assert rec["kept"]["equation_units"] == sum(len(d.pages) for d in after) and rec["units"]["dropped"] == 0
    man = json.loads((out / "manifest.json").read_text(encoding="utf-8"))
    assert man["markup_stripped"] == rec and man["markup_stripped"]["source"] == "m"
    assert [e["sentences"] for e in man["docs"]] == [len(d.sentences) for d in after]


def test_every_title_becomes_the_sentinel_in_the_skeleton_and_in_the_pages_f_reads(template, tmp_path):
    sm.strip_corpus(template, tmp_path / "n")
    out = tmp_path / "n"
    titles = {s["title"] for p in (out / "skeletons").glob("*.json") for s in json.loads(p.read_text(encoding="utf-8"))["sections"]}
    assert titles == {"§"}
    for d_old in load_corpus_documents(template):
        pages = read_markdown(d_old.file, (out / "docs" / d_old.file).read_text(encoding="utf-8"))
        assert [p.page for p in pages] == [p.number for p in d_old.pages]           # F's pages are the oracle's
        assert all(p.section == "§" for p in pages)
        assert not any(t.title in p.text for t in d_old.pages for p in pages)       # no title text anywhere


def test_boundary_none_leaves_f_one_page_per_document(template, tmp_path):
    sm.strip_corpus(template, tmp_path / "n", boundary="none")
    for d in load_corpus_documents(tmp_path / "n"):
        md = (tmp_path / "n" / "docs" / d.file).read_text(encoding="utf-8")
        assert "#" not in md and len(read_markdown(d.file, md)) == 1
        assert len(d.pages) == 4                                                   # the oracle's pages are still there for B


def test_refuses_what_would_lose_text_or_overwrite(template, tmp_path):
    sm.strip_corpus(template, tmp_path / "n")
    with pytest.raises(FileExistsError):
        sm.strip_corpus(template, tmp_path / "n")
    sm.strip_corpus(template, tmp_path / "n", force=True)
    bare = tmp_path / "bare"
    shutil.copytree(template, bare)
    p = next((bare / "units").glob("*.json"))
    units = json.loads(p.read_text(encoding="utf-8"))
    units[next(iter(units))] = ["| --- | --- |"]
    p.write_text(json.dumps(units), encoding="utf-8")
    with pytest.raises(ValueError, match="no text left"):
        sm.strip_corpus(bare, tmp_path / "x")
    assert not (tmp_path / "x").exists() and not list(tmp_path.glob("x.tmp*"))
    assert sm.main([str(tmp_path / "nowhere"), str(tmp_path / "y")]) == 2


def _arm(corpus, name, *extra):
    rep, pas = corpus / f"{name}.json", corpus / f"{name}.jsonl"
    assert cli.main(["arm", "--arm", name, "--corpus", str(corpus), "--report", str(rep), "--passages", str(pas), *extra]) == 0
    passages = [json.loads(x) for x in pas.read_text(encoding="utf-8").splitlines()]
    return json.loads(rep.read_text(encoding="utf-8")), " ".join(p["text"] for row in passages for p in row["passages"])


def test_b_and_f_run_on_the_stripped_corpus_and_no_title_reaches_a_passage(template, tmp_path):
    marked = _marked(template, tmp_path)
    sm.strip_corpus(marked, tmp_path / "n")
    titles = {p.title for d in load_corpus_documents(marked) for p in d.pages}
    for corpus, leaks in ((marked, True), (tmp_path / "n", False)):
        b, b_text = _arm(corpus, "B")
        f, f_text = _arm(corpus, "F", "--exact-budget", "truncate")
        assert b["aggregate"]["contained_mrr"] is not None and f["aggregate"]["page_mrr"] is not None
        assert any(t in f_text for t in titles) is leaks and any(t in b_text for t in titles) is leaks
        assert f["exact_budget"] == "truncate"
    f, _ = _arm(tmp_path / "n", "F", "--exact-budget", "truncate")
    assert f["aggregate"]["page_mrr"] > 0.0                                          # F still finds pages


def test_a_satellite_with_a_fake_scorer_runs_on_the_stripped_corpus(template, tmp_path, monkeypatch):
    class Scorer:
        def margins(self, windows):
            return [float((i % 5) - 2) for i in range(len(windows))]
    marked = _marked(template, tmp_path)
    sm.strip_corpus(marked, tmp_path / "n")
    sat = SatelliteSegmenter(Scorer(), TrainingManifest(signal="s1", backbone="fake", revision="0", question="q",
                                                         window_size=2, seed=1, threshold=0.5))
    monkeypatch.setattr(cli, "load_segmenter", lambda name, checkpoint=None: sat)
    rep = tmp_path / "B.json"
    assert cli.main(["arm", "--arm", "B", "--corpus", str(tmp_path / "n"), "--segmenter", "s1", "--checkpoint", "x",
                     "--report", str(rep)]) == 0
    got = evaluate(sat, load_corpus_documents(tmp_path / "n"))
    assert got["segmenter"] and 0.0 <= got["auroc"] <= 1.0
