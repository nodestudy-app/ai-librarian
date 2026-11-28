"""Calibrate the rule 2 verifier (decision 0010) against pages labelled by hand.

The verifier of `ai_librarian.experiment.llm_writer` labels every sentence of a page `fact:<k>`, `link` or `new`. This script
runs it, with the `filter` role of a model set, over the pages of a hand-labelled sample and compares the two, sentence by
sentence and page by page.

    python scripts/llm_rule2_calibrate.py --dry-run                         # parse the labels file, call no model
    python scripts/llm_rule2_calibrate.py --model-set agy-hydrogen-codex    # run the verifier and score it

Input, in `experiment/results/calibracao-regra2/` (`--calibration`, `--selection`):

* `CALIBRACAO.md`: one heading per page, the facts the page was written from (a numbered list under "Fatos declarados:"), then
  the numbered sentences, each with the author's boxes `[x] fato`, `[ ] ligação`, `[ ] proposição nova` (exactly one marked),
  and a line "fatos ausentes:" (numbers of the facts the page does not state, or nothing / "nenhum").
* `selecao.json`: the pages of the sample (a list of ids, a list of objects or an object by id; an object may carry `facts` and
  `language`, used when the .md has no facts for the page).

Scores, per sentence: precision and recall of `new`, and the false-positive rate on `link` (a sentence the author marked as a
link that the verifier called `new`); per page: agreement of the verdict (PASS when no `new` sentence and no absent fact) and of
the coverage. Acceptance: recall of `new` >= 0.90 and false positives on `link` <= 0.10. The raw replies are written to
the result file. Only local or CLI roles run (no price table here): a paid role is refused.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

from ai_librarian.experiment.llm_writer import LANGUAGE, check_page

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_DIR = ROOT / "experiment" / "results" / "calibracao-regra2"
MIN_RECALL_NEW, MAX_FALSE_POSITIVE_LINK = 0.90, 0.10

_HEADING = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")
_SUBLABEL = re.compile(r"^\W*(?:fatos?(?:\s+(?:declarados?|ausentes?))?|frases?|sentences?|facts?|texto|p[áa]gina\s+escrita)\W*$", re.I)
_BOX = re.compile(r"\[\s*([xX✓✔]?)\s*\]\s*(fatos?|fact|liga[cç][aã]o|link|proposi[cç][aã]o\s+nova|nova|new)\b"
                  r"(?:\s*[:#]?\s*(\d+))?", re.I)
_ITEM = re.compile(r"^\s*(?:[-*+]\s+)?\**\s*(\d+)\s*[.)\]]\**\s+(.*)$")
_FACTS_LABEL = re.compile(r"^\W*(?:fatos?(?:\s+declarados?)?|facts?)\W*$", re.I)
_SENTENCES_LABEL = re.compile(r"^\W*(?:frases?|sentences?|texto|p[\u00e1a]gina(?:\s+escrita)?)\W*$", re.I)
_ABSENT = re.compile(r"fatos?\s+ausentes?\b[^:]*:\s*\**\s*(.*)$", re.I)
_NOTHING = re.compile(r"^\W*(?:nenhum[a]?|none|n/?a|0)?\W*$", re.I)
KIND = {"fato": "fact", "fatos": "fact", "fact": "fact", "ligacao": "link", "ligação": "link", "link": "link",
        "nova": "new", "new": "new"}


@dataclass
class Sentence:
    n: int
    text: str
    marks: list[str] = field(default_factory=list)        # the kinds the author ticked, in order


@dataclass
class CalPage:
    id: str
    heading: str
    facts: list[str] = field(default_factory=list)
    sentences: list[Sentence] = field(default_factory=list)
    absent: list | None = None                            # None: no "fatos ausentes:" line; [] none absent
    language: str | None = None
    errors: list[str] = field(default_factory=list)

    def human_class(self, s: Sentence) -> str | None:
        return s.marks[0] if len(s.marks) == 1 else None


def _kind(word: str) -> str:
    w = re.sub(r"\s+", " ", word.lower())
    if w.startswith("proposi"):
        return "new"
    return KIND.get(w.replace("ç", "c").replace("ã", "a"), KIND.get(w, w))


def _clean(text: str) -> str:
    text = re.sub(r"\*\*|__", "", text).strip()
    return text.strip(" |/–—-\t").strip()


def load_selection(path: Path | None) -> dict[str, dict]:
    """{page id: {"facts": [...], "language": ...}} from `selecao.json`, in the file's order; {} when there is no file. The
    file may be a list of ids, a list of objects, an object by id, or an object holding one of those under `pages`."""
    if path is None or not path.is_file():
        return {}
    data = json.loads(path.read_text(encoding="utf-8"))
    if isinstance(data, dict) and any(isinstance(data.get(k), (list, dict)) for k in ("pages", "paginas", "selecao", "selection")):
        data = next(data[k] for k in ("pages", "paginas", "selecao", "selection") if isinstance(data.get(k), (list, dict)))
    entries: list[tuple[str, object]] = []
    if isinstance(data, dict):
        entries = [(str(k), v) for k, v in data.items()]
    else:
        for item in data:
            if isinstance(item, str):
                entries.append((item, {}))
            elif isinstance(item, dict):
                key = next((item[k] for k in ("id", "page", "page_id", "section", "section_id", "pagina") if item.get(k)), None)
                if key is not None:
                    entries.append((str(key), item))
    out = {}
    for key, v in entries:
        v = v if isinstance(v, dict) else {}
        facts = v.get("facts") or v.get("fatos") or []
        out[key] = {"facts": [f if isinstance(f, str) else str(f.get("text", "")) for f in facts],
                    "language": v.get("language") or v.get("idioma") or v.get("lang")}
    return out


def _language_of(page_id: str) -> str | None:
    m = re.search(r"(?:^|[_:\-\s(])(pt|en)(?:[_:\-\s)]|$)", page_id.lower())
    return m.group(1) if m else None


def parse_calibration(text: str, selection: dict[str, dict] | None = None, default_language: str = "pt") -> list[CalPage]:
    """The pages of a CALIBRACAO.md. A page starts at a heading that is not a sub-label (Fatos declarados, Frases...) and
    holds boxes; `fatos ausentes:` ends it. Problems are listed in `page.errors`, not raised, so a dry run reports all."""
    selection = selection or {}
    blocks: list[tuple[str, list[str]]] = []
    for line in text.splitlines():
        m = _HEADING.match(line)
        if m and not _SUBLABEL.match(m.group(2)):
            blocks.append((m.group(2), []))
        elif blocks:
            blocks[-1][1].append(line)
    pages: list[CalPage] = []
    for heading, lines in blocks:
        if not any(_BOX.search(x) for x in lines):
            continue                                   # a title or an introduction: no boxes, not a page
        key = next((k for k in selection if k in heading), None)
        page = CalPage(id=key or _clean(heading), heading=heading)
        sel = selection.get(key or "", {})
        page.language = sel.get("language") or _language_of(page.id) or default_language
        facts_mode, current, items = False, None, []
        for i, raw in enumerate(lines):
            line = raw.rstrip()
            plain = re.sub(r"[*_`]", "", line).strip()
            m = _ABSENT.search(plain)
            if m:                                      # the value may be on the next line
                rest = _clean(m.group(1))
                if not rest:
                    rest = next((_clean(re.sub(r"[*_`]", "", x)) for x in lines[i + 1:] if x.strip()), "")
                    rest = "" if _HEADING.match(rest) or _BOX.search(rest) or _ITEM.match(rest) else rest
                page.absent = [] if _NOTHING.match(rest) else ([int(x) for x in re.findall(r"\d+", rest)] or [rest])
                current = None
                continue
            if _FACTS_LABEL.match(plain.lstrip("#").strip().rstrip(":").strip()) and not _ITEM.match(line):
                facts_mode, current = True, None
                continue
            if _SENTENCES_LABEL.match(plain.lstrip("#").strip()) and not _ITEM.match(line):
                facts_mode, current = False, None
                continue
            item = _ITEM.match(line)
            if item:
                current = {"n": int(item.group(1)), "text": item.group(2), "facts_mode": facts_mode}
                items.append(current)
            elif current is not None and line.strip() and not _HEADING.match(line):
                current["text"] += " " + line.strip()
        sentences: list[Sentence] = []
        for it in items:
            boxes = list(_BOX.finditer(it["text"]))
            if not boxes and it["facts_mode"]:
                page.facts.append(_clean(it["text"]))
                continue
            marks = [_kind(b.group(2)) for b in boxes if b.group(1)]
            body = _clean(_BOX.sub("", it["text"]))
            sentences.append(Sentence(n=it["n"], text=body, marks=marks))
            if not boxes:
                page.errors.append(f"sentence {it['n']}: no boxes")
            elif len(marks) != 1:
                page.errors.append(f"sentence {it['n']}: {len(marks)} boxes ticked (exactly one is expected)")
        page.sentences = sentences
        if not page.facts and sel.get("facts"):
            page.facts = list(sel["facts"])
        if not page.facts:
            page.errors.append("no facts (a numbered list under 'Fatos declarados:' or `facts` in selecao.json)")
        if not sentences:
            page.errors.append("no sentences")
        if page.absent is None:
            page.errors.append("no 'fatos ausentes:' line")
        if [s.n for s in sentences] != list(range(1, len(sentences) + 1)):
            page.errors.append("the sentences are not numbered 1, 2, 3, ... in order")
        pages.append(page)
    return pages


def dry_run_report(pages: list[CalPage], selection: dict[str, dict]) -> tuple[list[str], int]:
    """(lines, number of errors): what the labels file holds, and what in it a run could not use."""
    lines, errors = [f"{len(pages)} page(s) read"], 0
    for p in pages:
        kinds = {k: sum(1 for s in p.sentences if p.human_class(s) == k) for k in ("fact", "link", "new")}
        lines.append(f"  {p.id} [{p.language}]: {len(p.facts)} fact(s), {len(p.sentences)} sentence(s) "
                     f"(fact {kinds['fact']}, link {kinds['link']}, new {kinds['new']}), absent {p.absent}")
        lines += [f"    ERROR {e}" for e in p.errors]
        errors += len(p.errors)
    missing = [k for k in selection if not any(k in p.heading or k == p.id for p in pages)]
    lines += [f"  WARNING selecao.json names a page the .md does not hold: {k}" for k in missing]
    totals = {k: sum(1 for p in pages for s in p.sentences if p.human_class(s) == k) for k in ("fact", "link", "new")}
    lines.append(f"sentences by the author's label: {totals}; {errors} error(s)")
    return lines, errors


def _ratio(num: int, den: int) -> float | None:
    return round(num / den, 4) if den else None


def score(pages: list[CalPage], results: dict[str, dict]) -> dict:
    """Sentence and page scores of the verifier's checks (`results[page.id]`, a `check_page` dict) against the author's."""
    confusion = {h: {v: 0 for v in ("fact", "link", "new")} for h in ("fact", "link", "new")}
    skipped, verdict_agree, coverage_agree, per_page = 0, 0, 0, []
    for p in pages:
        check = results[p.id]
        labels = check["labels"]
        for s, lab in zip(p.sentences, labels):
            h = p.human_class(s)
            if h is None:
                skipped += 1
            else:
                confusion[h][lab["label"]] += 1
        human_cov = not p.absent
        human_ok = human_cov and not any(p.human_class(s) == "new" for s in p.sentences)
        ver_cov = check["parsed"] and not check["missing"]
        verdict_agree += (check["verdict"] == "PASS") == human_ok
        coverage_agree += ver_cov == human_cov
        per_page.append({"page": p.id, "human_verdict": "PASS" if human_ok else "FAIL", "verifier_verdict": check["verdict"],
                         "human_coverage_ok": human_cov, "verifier_coverage_ok": ver_cov, "parsed": check["parsed"],
                         "human_absent": p.absent, "verifier_missing": check["missing"]})
    tp, fn = confusion["new"]["new"], confusion["new"]["fact"] + confusion["new"]["link"]
    fp = confusion["fact"]["new"] + confusion["link"]["new"]
    links = sum(confusion["link"].values())
    recall, precision, fp_link = _ratio(tp, tp + fn), _ratio(tp, tp + fp), _ratio(confusion["link"]["new"], links)
    accepted = recall is not None and fp_link is not None and recall >= MIN_RECALL_NEW and fp_link <= MAX_FALSE_POSITIVE_LINK
    return {"sentences": sum(sum(r.values()) for r in confusion.values()), "skipped_sentences": skipped,
            "confusion_human_rows_verifier_columns": confusion, "new": {"precision": precision, "recall": recall,
            "true_positive": tp, "false_negative": fn, "false_positive": fp},
            "false_positive_rate_link": fp_link, "link_sentences": links,
            "pages": len(pages), "verdict_agreement": _ratio(verdict_agree, len(pages)),
            "coverage_agreement": _ratio(coverage_agree, len(pages)), "per_page": per_page,
            "criterion": {"recall_new_min": MIN_RECALL_NEW, "false_positive_link_max": MAX_FALSE_POSITIVE_LINK},
            "accepted": accepted}


def _sibling(name: str):
    spec = importlib.util.spec_from_file_location(name, Path(__file__).with_name(f"{name}.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def run_verifier(pages: list[CalPage], chat) -> dict[str, dict]:
    """The verifier over every page of the sample, one call each, the raw replies kept in the checks."""
    return {p.id: check_page(chat, p.language if p.language in LANGUAGE else "pt", p.facts, [s.text for s in p.sentences])
            for p in pages}


def _fmt(x) -> str:
    return "n/a" if x is None else f"{x:.3f}"


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--calibration", type=Path, default=DEFAULT_DIR / "CALIBRACAO.md")
    ap.add_argument("--selection", type=Path, default=DEFAULT_DIR / "selecao.json")
    ap.add_argument("--model-set", help="the model set whose `filter` role is the verifier")
    ap.add_argument("--language", choices=tuple(LANGUAGE), default="pt", help="for a page whose id and selection name none")
    ap.add_argument("--cache", default="runs/cache/llm_corpus_v1.sqlite3")
    ap.add_argument("--out", type=Path, help="the result JSON (default: next to the labels file)")
    ap.add_argument("--dry-run", action="store_true", help="parse the labels file and report; call no model")
    a = ap.parse_args(argv)
    if not a.calibration.is_file():
        print(f"{a.calibration}: no such file (the labels file is made by hand; see this script's docstring)", file=sys.stderr)
        return 2
    selection = load_selection(a.selection)
    pages = parse_calibration(a.calibration.read_text(encoding="utf-8"), selection, a.language)
    lines, errors = dry_run_report(pages, selection)
    print("\n".join(lines))
    if a.dry_run:
        return 1 if errors or not pages else 0
    if errors or not pages:
        print("fix the labels file first (nothing was sent to a model)", file=sys.stderr)
        return 2
    if not a.model_set:
        ap.error("--model-set is required (or --dry-run)")
    lc = _sibling("llm_corpus")
    try:
        ms = lc.load_model_set(a.model_set)
        lc.ensure_ready(ms, ("filter",))
    except lc.ModelSetError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    role = ms["roles"]["filter"]
    if not lc.role_is_local(role):
        print(f"error: the filter role of {ms['name']} is a paid server; this script runs local or CLI roles only", file=sys.stderr)
        return 2
    chat = lc.make_chat(role, lc.DiskCache(a.cache))
    results = run_verifier(pages, chat)
    report = score(pages, results)
    out = a.out or a.calibration.with_name(f"resultado_{ms['name']}.json")
    out.write_text(json.dumps({"model_set": ms["name"], "verifier": role["model"], "score": report,
                               "pages": {pid: {k: v for k, v in c.items() if k != "units"} for pid, c in results.items()}},
                              ensure_ascii=False, indent=1), encoding="utf-8")
    n = report["new"]
    print(f"verifier {role['model']}: {report['sentences']} sentences, {report['pages']} pages\n"
          f"  new: precision {_fmt(n['precision'])}, recall {_fmt(n['recall'])} (tp {n['true_positive']}, fn {n['false_negative']}, "
          f"fp {n['false_positive']})\n  false positives on link: {_fmt(report['false_positive_rate_link'])} of {report['link_sentences']}\n"
          f"  page verdict agreement {_fmt(report['verdict_agreement'])}, coverage agreement {_fmt(report['coverage_agreement'])}\n"
          f"  criterion recall >= {MIN_RECALL_NEW} and false positives on link <= {MAX_FALSE_POSITIVE_LINK}: "
          f"{'ACCEPTED' if report['accepted'] else 'NOT ACCEPTED'} -> {out}")
    return 0 if report["accepted"] else 1


if __name__ == "__main__":
    sys.exit(main())
