"""The hand-review packet of an LLM-written corpus (decision 0010).

For each document, the facts the skeleton declared for each section beside the page the model wrote
from them, then every question with the filter's answer and verdict. The JSON files are what the
pipeline reads; this is what a person reads to decide whether the writer carries the bank.

    python scripts/llm_review_packet.py <corpus dir> > <corpus dir>/REVIEW.md

A `llm_corpus.py` output has one corpus per language (<out>/pt, <out>/en). Given that directory the script writes one
packet per language, <out>/REVIEW_pt.md and <out>/REVIEW_en.md, each followed by the same documents of the 2026-09-28
Gemini test (experiment/llm_test_2026-09-28/<language>, the same seed, so the same skeletons) for comparing the
quality in Portuguese and in English; `--compare DIR` points at another test, `--no-compare` leaves it out.
A model-set run (`llm_corpus.py --model-set`, runs/llm/<set>/<seed>) is read from its `filter/` stage; that script's
`review` stage writes the packets itself, to <run>/review/.
"""

from __future__ import annotations

import json
import re
import sys
from collections import defaultdict
from pathlib import Path


def _pages(markdown: str) -> list[tuple[str, str]]:
    parts = re.split(r"^## (.+)$", markdown, flags=re.M)
    return [(parts[i].strip(), parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)]


def _quote(text: str) -> str:
    return "\n".join(f"> {line}" if line else ">" for line in text.splitlines())


def _short(text: str, width: int = 110) -> str:
    one = " ".join(text.split())
    return one if len(one) <= width else one[:width - 1] + "…"


def _label_text(x: dict) -> str:
    return "new" if x["label"] == "new" else ("link" if x["label"] == "link" else "fact:" + ",".join(map(str, x["facts"])))


def _history_text(event: dict) -> str:
    if event["event"] == "check":
        said = f"checagem {event['verdict']}"
        if event.get("new"):
            said += f" (frases new: {', '.join(map(str, event['new']))})"
        if event.get("missing"):
            said += f" (fatos sem frase: {', '.join(map(str, event['missing']))})"
        return said + ("" if event.get("parsed", True) else " (resposta ilegível)")
    if event["event"] == "repair":
        acts = ", ".join(f"{x['n']} {'reescrita' if x['action'] == 'rewrite' else 'removida'}" for x in event["sentences"])
        return f"reparo {event['attempt']} ({acts})"
    return f"página refeita do zero ({event['reason']})"


def _rule2_lines(r2: dict | None) -> list[str]:
    """What the rule 2 check said of one page, for the reviewer: the label of every sentence of the last check, the
    coverage of the facts and the history of repairs (nothing for a corpus written without the check)."""
    if not r2:
        return []
    checks = r2.get("checks") or []
    last = checks[-1] if checks else {}
    out = ["", f"Regra 2: {r2.get('verdict')} na primeira checagem, {r2.get('final_verdict', r2.get('verdict'))} na última"
               + (" (documento EXCLUÍDO do corpus)" if r2.get("excluded") else "") + "."]
    if r2.get("reason") and r2.get("excluded"):
        out.append(f"Motivo da exclusão: {r2['reason']}.")
    if last.get("labels"):
        out += ["", "Rótulos por frase (última checagem):"]
        out += [f"{x['n']}. [{_label_text(x)}]{' (sem rótulo)' if x.get('unlabeled') else ''} {_short(units)}"
                for x, units in zip(last["labels"], last.get("units") or [""] * len(last["labels"]))]
    n_facts = len(last.get("covered", [])) + len(last.get("missing", []))
    if checks:
        out.append("")
        out.append(f"Cobertura: {len(last.get('covered', []))} de {n_facts} fatos com frase fact:<k>"
                   + (f"; sem frase: {', '.join(map(str, last['missing']))}" if last.get("missing") else "") + ".")
    if r2.get("history") and len(r2["history"]) > 1:
        out.append("Histórico: " + " → ".join(_history_text(e) for e in r2["history"]) + ".")
        for e in r2["history"]:
            if e["event"] == "repair":
                out += [f'- reparo {e["attempt"]}, frase {x["n"]} "{_short(x["text"])}": '
                        + (f'reescrita como "{_short(x["replacement"])}"' if x["action"] == "rewrite" else "removida")
                        for x in e["sentences"]]
    if not all(c.get("parsed", True) for c in checks):
        out.append("(uma resposta da checagem não pôde ser lida; a página foi tratada como FAIL)")
    return out


def packet(root: Path) -> str:
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    report = json.loads((root / "filter_report.json").read_text(encoding="utf-8"))
    by_doc: dict[str, list[dict]] = defaultdict(list)
    for item in report["items"]:
        by_doc[item["id"].split(":")[0]].append(item)
    o, llm = report["overall"], manifest.get("llm", {})
    out = [f"# Revisão manual: {manifest['writer']} ({manifest['language']})", "",
           f"Seed {manifest['seed']}, {manifest['n']} documentos de {manifest['pages']} páginas, densidade "
           f"{manifest['density']}, banco `{manifest['bank_sha256'][:12]}`, filtro `{report['filter_model']}`, "
           f"gerado em {llm.get('date', '?')}. {o['accepted']} de {o['questions']} perguntas aceitas "
           f"(taxa de rejeição {o['rejection_rate']}).", "",
           "| tópico | perguntas | aceitas | taxa de rejeição | veredictos |", "|---|---|---|---|---|"]
    for topic, t in list(report["by_topic"].items()) + [(f"({k})", v) for k, v in report["by_kind"].items()]:
        out.append(f"| {topic} | {t['questions']} | {t['accepted']} | {t['rejection_rate']} | "
                   + ", ".join(f"{k} {v}" for k, v in t["verdicts"].items()) + " |")
    out += ["", "| estrutura | seções | atendidas | pedidas duas vezes |", "|---|---|---|---|"]
    for name, s in report["structure"].items():
        out.append(f"| {name} | {s.get('sections', 0)} | {s.get('honoured', 0)} | {s.get('asked_twice', 0)} |")
    r2s = report.get("rule2")
    if r2s:
        out += ["", f"Regra 2: {r2s['pages_checked']} páginas checadas, {r2s['pass_first_time']} passaram de primeira, "
                    f"{r2s.get('repaired', r2s['rewritten'])} tiveram frases reparadas, {r2s.get('redone', 0)} foram refeitas do zero "
                    f"({r2s['passed_after_rewrite']} das {r2s['failed_first_time']} que falharam passaram depois), "
                    f"{len(r2s['excluded_pages'])} páginas irrecuperáveis, "
                    f"{len(r2s['excluded_documents'])} documentos excluídos do corpus."]
    for doc in manifest["docs"]:
        doc_id = doc["file"].removesuffix(".md")
        skeleton = json.loads((root / "skeletons" / f"{doc_id}.json").read_text(encoding="utf-8"))
        pages = _pages((root / "docs" / doc["file"]).read_text(encoding="utf-8"))
        out += ["", f"## {doc_id} ({doc['density']})"]
        for k, (section, (title, text)) in enumerate(zip(skeleton["sections"], pages), start=1):
            got = report["sections"].get(section["id"], {})
            out += ["", f"### Página {k}: {title} ({section['structure']}, "
                        f"{'atendida' if got.get('honoured') else 'NÃO atendida'})", "", "Fatos declarados:", ""]
            out += [f"{j}. {f['text']}" for j, f in enumerate(section["facts"], start=1)]
            out += ["", _quote(text)] + _rule2_lines(got.get("rule2"))
        out += ["", "### Perguntas", ""]
        for item in by_doc.get(doc_id, []):
            also = item.get("answered_elsewhere_by") or []
            out.append(f"- **{item['verdict']}** ({item['kind']}, páginas {item['pages']}"
                       + (f", também respondida pela página {', '.join(map(str, also))}" if also else "")
                       + f"). Pergunta: {item['question']} Resposta do filtro: {' '.join(item['answer'].split())}")
    excluded = (manifest.get("rule2") or {}).get("excluded") or []
    if excluded:
        out += ["", "## Documentos excluídos pela regra 2", "",
                "Uma página não se recuperou (reparo das frases new ou página refeita); o documento não está no corpus "
                "(sem perguntas, sem páginas acima)."]
        for e in excluded:
            out += ["", f"### {e['doc']}, {e['title']} ({e['section']})", "", f"Motivo: {e['reason']}.", "",
                    "Frases new na última checagem:"] + [f'- "{p}"' for p in e.get("propositions") or []]
            if e.get("missing_facts"):
                out.append(f"Fatos sem frase fact:<k>: {', '.join(map(str, e['missing_facts']))}.")
            if len(e.get("history") or []) > 1:
                out.append("Histórico: " + " → ".join(_history_text(x) for x in e["history"]) + ".")
            out += ["", _quote(e.get("page", ""))]
    return "\n".join(out) + "\n"


COMPARE = Path(__file__).resolve().parents[1] / "experiment" / "llm_test_2026-09-28"
LANGUAGES = ("pt", "en")


def language_packets(root: Path, compare: Path | None = COMPARE) -> dict[str, str]:
    """{language: packet} for every language folder of `root`; each packet ends with the comparison test's packet
    for the same language (its headings one level down), when that folder exists."""
    out = {}
    for language in LANGUAGES:
        if not (root / language / "manifest.json").exists():
            continue
        text = packet(root / language)
        if compare is not None and (compare / language / "manifest.json").exists():
            old = packet(compare / language).replace("\n#", "\n##")
            text += (f"\n---\n\n# Comparação ({language}): o teste de {compare.name.removeprefix('llm_test_')}, "
                     f"mesma semente e mesmos esqueletos\n\n" + old.replace("# Revisão manual:", "Revisão manual:", 1))
        out[language] = text
    return out


def main(argv: list[str]) -> int:
    args = [x for x in argv if not x.startswith("--")]
    compare = COMPARE
    if "--no-compare" in argv:
        compare = None
    if "--compare" in argv:
        compare = Path(argv[argv.index("--compare") + 1])
        args = [x for x in args if x != str(compare)]
    root = Path(args[0])
    if (root / "filter").is_dir() and not (root / "manifest.json").exists():     # runs/llm/<set>/<seed>
        root = root / "filter"
    if (root / "manifest.json").exists():
        sys.stdout.write(packet(root))
        return 0
    packets = language_packets(root, compare)
    if not packets:
        print(f"{root}: no manifest.json, and no pt/ or en/ corpus inside", file=sys.stderr)
        return 2
    for language, text in packets.items():
        (root / f"REVIEW_{language}.md").write_text(text, encoding="utf-8")
        print(f"{root / f'REVIEW_{language}.md'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
