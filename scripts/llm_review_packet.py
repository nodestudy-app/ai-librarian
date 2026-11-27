"""The hand-review packet of an LLM-written corpus (decision 0010).

For each document, the facts the skeleton declared for each section beside the page the model wrote
from them, then every question with the filter's answer and verdict. The JSON files are what the
pipeline reads; this is what a person reads to decide whether the writer carries the bank.

    python scripts/llm_review_packet.py <corpus dir> > <corpus dir>/REVIEW.md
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
            out += ["", _quote(text)]
        out += ["", "### Perguntas", ""]
        for item in by_doc.get(doc_id, []):
            also = item.get("answered_elsewhere_by") or []
            out.append(f"- **{item['verdict']}** ({item['kind']}, páginas {item['pages']}"
                       + (f", também respondida pela página {', '.join(map(str, also))}" if also else "")
                       + f"). Pergunta: {item['question']} Resposta do filtro: {' '.join(item['answer'].split())}")
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    sys.stdout.write(packet(Path(sys.argv[1])))
