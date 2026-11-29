"""Compares two or more runs of `scripts/llm_corpus.py --model-set` over the same skeletons, by language.

    python scripts/llm_compare_models.py runs/llm/opcao1/20260915 runs/llm/gemini-api/20260915 --md cmp.md --json cmp.json

A run is `runs/llm/<set>/<seed>` (its `filter/<language>` corpus), or a corpus directory with `<language>/` folders, as the
2026-09-28 test is. Per language and run it reports:

- the filter's acceptance: questions accepted of asked, and documents whose every question was accepted;
- the pages against the 2000-character chunk of arm C: min, median, max, and the pages not above it;
- what the filter pointed out of the skeleton: NOT_DEDUCIBLE (the answer needs something the page does not state) and
  CONTRADICTS (the page disagrees with the declared fact), the two verdicts that mean the model wrote a proposition the
  skeleton did not declare, plus every other verdict;
- tokens and throughput of the stages, as their manifests recorded them (live calls only: a stage replayed from the
  cache shows calls "cached" and no tokens).

It refuses runs whose skeletons differ (another seed, bank or page count is another corpus), unless
`--allow-different-skeletons`. Nothing here calls a model."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from collections import Counter
from pathlib import Path

LANGUAGES = ("pt", "en")
OUTSIDE = ("NOT_DEDUCIBLE", "CONTRADICTS")


def _load_corpus_script():
    spec = importlib.util.spec_from_file_location("llm_corpus_for_compare", Path(__file__).with_name("llm_corpus.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def corpus_dir(run: Path, language: str) -> Path | None:
    for d in (run / "filter" / language, run / language):
        if (d / "manifest.json").exists() and (d / "filter_report.json").exists():
            return d
    return None


def skeleton_sha(corpus: Path) -> str:
    h = hashlib.sha256()
    for p in sorted((corpus / "skeletons").glob("*.json")):
        h.update(p.name.encode() + b"\0" + p.read_bytes() + b"\0")
    return h.hexdigest()


def _stage_report(block: dict | None) -> dict | None:
    if not block:
        return None
    keys = ("live_calls", "cached_calls", "prompt_tokens", "completion_tokens", "seconds", "tokens_per_s")
    by_role = {r: {k: v.get(k) for k in ("model",) + keys} for r, v in (block.get("by_role") or {}).items()}
    return {"wall_seconds": block.get("wall_seconds"), "live_calls": block.get("live_calls"),
            "prompt_tokens": block.get("prompt_tokens"), "completion_tokens": block.get("completion_tokens"),
            "mean_tokens_per_s": block.get("mean_tokens_per_s"), "wall_tokens_per_s": block.get("wall_tokens_per_s"),
            "by_role": by_role}


def summarize(run: Path, language: str, page_stats) -> dict | None:
    corpus = corpus_dir(run, language)
    if corpus is None:
        return None
    manifest = json.loads((corpus / "manifest.json").read_text(encoding="utf-8"))
    report = json.loads((corpus / "filter_report.json").read_text(encoding="utf-8"))
    rows = report["items"]
    by_doc: dict[str, list] = {}
    for r in rows:
        by_doc.setdefault(r["id"].split(":")[0], []).append(r)
    verdicts = Counter(r["verdict"] for r in rows)
    docs = len(manifest["docs"])
    full = sum(1 for e in manifest["docs"]
               if (items := by_doc.get(e["file"].removesuffix(".md"), [])) and all(i["accepted"] for i in items))
    n_q, acc = len(rows), verdicts.get("ACCEPT", 0)
    pages = page_stats(corpus)
    v1, write = manifest.get("v1", {}), manifest.get("write", {})
    set_name = manifest.get("set") or run.parent.name
    return {
        "run": str(run), "set": set_name, "language": language, "skeletons_sha256": skeleton_sha(corpus),
        "writer": {"model": manifest.get("llm", {}).get("writer_model"), "revision": manifest.get("llm", {}).get("writer_revision"),
                   "family": (write.get("role") or {}).get("family"), "name": manifest.get("writer")},
        "filter": {"model": manifest.get("llm", {}).get("filter_model"), "revision": manifest.get("llm", {}).get("filter_revision"),
                   "family": (manifest.get("roles") or {}).get("filter", {}).get("family")},
        "documents": docs, "docs_fully_accepted": full,
        "docs_fully_accepted_rate": round(full / docs, 4) if docs else None,
        "questions": n_q, "accepted": acc, "accepted_rate": round(acc / n_q, 4) if n_q else None,
        "verdicts": dict(sorted(verdicts.items())),
        "outside_skeleton": sum(verdicts.get(v, 0) for v in OUTSIDE),
        "outside_skeleton_rate": round(sum(verdicts.get(v, 0) for v in OUTSIDE) / n_q, 4) if n_q else None,
        "pages": {**pages, "pages_above_chunk": pages["pages"] - pages["pages_not_above_chunk"]},
        "write": _stage_report(write.get("report")), "filter_stage": _stage_report(v1.get("report")),
    }


def compare(runs: list[Path], languages, *, allow_different_skeletons: bool = False) -> dict:
    lc = _load_corpus_script()
    out = {"chunk_size": lc.CHUNK_SIZE, "runs": [str(r) for r in runs], "languages": {}}
    for language in languages:
        rows = [s for r in runs if (s := summarize(r, language, lc.page_stats)) is not None]
        missing = [str(r) for r in runs if corpus_dir(r, language) is None]
        if missing and len(missing) != len(runs):
            raise ValueError(f"{language}: no filtered corpus in {', '.join(missing)}")
        if not rows:
            continue
        if len({r["skeletons_sha256"] for r in rows}) > 1 and not allow_different_skeletons:
            raise ValueError(f"{language}: the runs were not written from the same skeletons "
                             f"({', '.join(r['set'] for r in rows)}); use --allow-different-skeletons to compare anyway")
        out["languages"][language] = rows
    if not out["languages"]:
        raise ValueError("none of the runs has a filter/<language> corpus (run the filter stage first)")
    return out


def _pct(x) -> str:
    return "-" if x is None else f"{100 * x:.1f}%"


def _num(x, fmt="{:,.0f}") -> str:
    return "-" if x is None else fmt.format(x)


def markdown(result: dict) -> str:
    chunk = result["chunk_size"]
    out = ["# Comparação de conjuntos de modelos", "", f"Chunk do braço C: {chunk} caracteres. Execuções: "
           + ", ".join(f"`{r}`" for r in result["runs"]) + ".", ""]
    for language, rows in result["languages"].items():
        names = [r["set"] for r in rows]
        out += [f"## {language}", "", "| | " + " | ".join(names) + " |", "|---|" + "---|" * len(rows)]

        def line(label, f):
            out.append(f"| {label} | " + " | ".join(str(f(r)) for r in rows) + " |")
        line("escritor", lambda r: f"{r['writer']['model']} ({r['writer']['family'] or '?'})")
        line("filtro", lambda r: f"{r['filter']['model']} ({r['filter']['family'] or '?'})")
        line("documentos", lambda r: r["documents"])
        line("documentos com todas as perguntas aceitas", lambda r: f"{r['docs_fully_accepted']} ({_pct(r['docs_fully_accepted_rate'])})")
        line("perguntas aceitas", lambda r: f"{r['accepted']} de {r['questions']} ({_pct(r['accepted_rate'])})")
        line("proposições fora do esqueleto (NOT_DEDUCIBLE + CONTRADICTS)",
             lambda r: f"{r['outside_skeleton']} ({_pct(r['outside_skeleton_rate'])})")
        line("veredictos", lambda r: ", ".join(f"{k} {v}" for k, v in r["verdicts"].items()))
        line(f"página (caracteres; mín / mediana / máx), chunk {chunk}",
             lambda r: f"{r['pages']['min']} / {r['pages']['median']} / {r['pages']['max']}")
        line("páginas acima do chunk", lambda r: f"{r['pages']['pages_above_chunk']} de {r['pages']['pages']}")
        for label, key in (("escrita", "write"), ("filtro", "filter_stage")):
            line(f"{label}: chamadas ao vivo", lambda r, k=key: _num((r[k] or {}).get("live_calls")))
            line(f"{label}: tokens entrada / saída", lambda r, k=key: f"{_num((r[k] or {}).get('prompt_tokens'))} / "
                                                                       f"{_num((r[k] or {}).get('completion_tokens'))}")
            line(f"{label}: tokens de saída por segundo (chamadas)", lambda r, k=key: _num((r[k] or {}).get("mean_tokens_per_s"), "{:.1f}"))
            line(f"{label}: segundos de relógio", lambda r, k=key: _num((r[k] or {}).get("wall_seconds"), "{:.1f}"))
        out.append("")
    out += ["Tokens e vazão são os do manifesto de cada etapa, só das chamadas feitas ao vivo; uma etapa refeita a partir "
            "do cache aparece sem tokens.", ""]
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("runs", nargs="+", type=Path, help="two or more runs (runs/llm/<set>/<seed>)")
    ap.add_argument("--languages", nargs="+", choices=LANGUAGES, default=list(LANGUAGES))
    ap.add_argument("--md", type=Path, help="write the Markdown here (default: stdout)")
    ap.add_argument("--json", type=Path, help="write the JSON here")
    ap.add_argument("--allow-different-skeletons", action="store_true")
    a = ap.parse_args(argv)
    if len(a.runs) < 2:
        ap.error("give two or more runs to compare")
    try:
        result = compare(a.runs, a.languages, allow_different_skeletons=a.allow_different_skeletons)
    except ValueError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2
    text = markdown(result)
    if a.md:
        a.md.write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    if a.json:
        a.json.write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
