"""The factuality half of E1 (item 2b.5; docs/fase-2/factualidade-desenho.md): does a generator that reads only what an arm
sent answer the question with the declared fact?

The generator and the judge are two roles of a model set (`configs/llm_models/<set>.toml`, roles `generator` and `judge`),
validated like the corpus's writer and filter: they must be of different families (decision 0010). The generator reads the
passages an arm sent (`arm --passages`, in the order of the ranking) and answers, or says INSUFFICIENT; the judge compares the
answer with the declared fact (the prompts of the consistency filter, unchanged). The verdict maps to a label:
correto (ACCEPT, score 1), parcial (INCOMPLETE), incorreto (CONTRADICTS), nao_sustentado (NOT_DEDUCIBLE), sem_resposta
(INSUFFICIENT) and falha (a technical failure after one retry: out of every mean and counted apart).

    python scripts/run_factuality.py <corpus> --passages <dir> --out <dir> --model-set <set> --dry-run
    python scripts/run_factuality.py <corpus> --passages <dir> --out <dir> --model-set <set> --max-calls N
        [--reports <dir with the arms' JSON reports>] [--arms B,C,F,A+] [--controls ideal,other-topic,empty|none]
        [--cache PATH] [--limit N] [--margin 0.02]

Beside the arms, three CONTROL contexts are graded by the same two models: `ideal` (the expected pages), `other-topic` (a page
of another topic, factual items) and `empty` (nothing: the closed book, which measures the model's own knowledge and the echo
of a template question that holds its fact). On a template corpus every context is also labelled without a model (the context
carries the fact; the answer holds it), and the judge is validated against that label (`judge_validation`).

Every reply is cached by content (role, model, revision, effort, prompt version, exact prompt), so a rerun and an interrupted run
cost nothing for what was already answered. A real run needs `--max-calls` (the ceiling on LIVE calls) and refuses to start when the
estimate (two calls an item, the worst case) passes it. `--dry-run` calls nothing and prints the estimate per context.
The analysis is paired by item and resamples DOCUMENTS (decision 0016); the interval by question is written beside it. The
hypothesis of E1 at tolerated quality is that B loses at most `margin` against A+: it holds when the lower end of B - A+
(principal reading, all items) is above -margin. The cuts by position and the decomposition are descriptive, not tests.
"""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

from ai_librarian.cli import _code_commit
from ai_librarian.eval import factuality as F
from ai_librarian.experiment.llm_writer import prompts_sha256
from ai_librarian.retrieval.cache import DiskCache

ARMS = ("B", "C", "F", "A+", "A", "D")
PILOT_ARMS = ("B", "C", "F", "A+")
COMPARISONS = (("B", "A+", "qualidade tolerada"), ("B", "C", "orçamento fixo"), ("B", "F", "orçamento fixo"),
               ("B", "D", "orçamentos diferentes"))
WORKLOAD_KEYS = ("seed", "n", "writer", "bank_sha256", "density", "language")
load_items = F.load_items                      # (kept for the callers of the first version of this script)


def _corpus_module():
    """`scripts/llm_corpus.py`, only to read a model set with its checks and to build a chat (imported, never run)."""
    spec = importlib.util.spec_from_file_location("llm_corpus_for_factuality", Path(__file__).with_name("llm_corpus.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def workload(corpus: Path) -> dict:
    path = corpus / "manifest.json"
    manifest = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    return {"corpus": str(corpus), **{k: manifest[k] for k in WORKLOAD_KEYS if k in manifest}}


def _file_name(arm: str) -> str:
    return "A_plus.jsonl" if arm == "A+" else f"{arm}.jsonl"


def load_passages(path: Path) -> dict[str, list[dict]]:
    out = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            out[d["item_id"]] = d["passages"]
    return out


def check_report(arm: str, path: Path, passages: dict, report_path: Path) -> dict[str, int]:
    """The arm's own report must name this passages file (sha256) and the same `got` for every item: the factuality then reads
    the retrieval the text cites. Returns item id -> `sent_tokens` of the report."""
    report = json.loads(report_path.read_text(encoding="utf-8"))
    sha = (report.get("passages") or {}).get("sha256")
    if sha and sha != hashlib.sha256(path.read_bytes()).hexdigest():
        raise SystemExit(f"{arm}: {path} is not the file {report_path} was written with (sha256 differs)")
    tokens = {}
    for row in report["rows"]:
        got = [{"file": p["file"], "page": p["page"]} for p in passages.get(row["item_id"], [])]
        if got != row["got"]:
            raise SystemExit(f"{arm}: the passages of {row['item_id']} differ from `got` in {report_path}: "
                             "the factuality would read another retrieval than the report cites")
        tokens[row["item_id"]] = row.get("sent_tokens")
    return tokens


def load_arms(a: argparse.Namespace, items: list[dict]) -> tuple[dict, dict, dict]:
    """(context -> item id -> passages, context -> sha256 of its file, context -> item id -> report sent_tokens)."""
    ctx, shas, tokens = {}, {}, {}
    for arm in [x.strip() for x in a.arms.split(",") if x.strip()]:
        path = a.passages / _file_name(arm)
        if not path.exists():
            print(f"{arm}: {path} not found, skipped")
            continue
        passages = load_passages(path)
        missing = [it["id"] for it in items if it["id"] not in passages]
        if missing:
            raise SystemExit(f"no passages for {missing[0]} in {path}: rerun the arm with --passages")
        ctx[arm] = {it["id"]: passages[it["id"]] for it in items}
        shas[arm] = hashlib.sha256(path.read_bytes()).hexdigest()
        if getattr(a, "reports", None):
            rpath = a.reports / (_file_name(arm).removesuffix(".jsonl") + ".json")
            if rpath.exists():
                tokens[arm] = check_report(arm, path, passages, rpath)
    return ctx, shas, tokens


def model_roles(a: argparse.Namespace, *, need_ready: bool):
    """The generator's and the judge's roles of the model set, with the family check of the corpus (and refusal when a field
    is still TODO in a real run)."""
    mod = _corpus_module()
    try:
        ms = mod.load_model_set(a.model_set)
        for role in ("generator", "judge"):
            if role not in ms["roles"]:
                raise mod.ModelSetError(f"{ms['name']}: the [{role}] role is required for the factuality")
        if need_ready:
            mod.ensure_ready(ms, ("generator", "judge"))
    except mod.ModelSetError as e:
        raise SystemExit(str(e))
    return mod, ms


def role_info(mod, role: dict) -> dict:
    """What the report says of a role: no address (the repo may be published)."""
    keys = ("provider", "model", "hf_id", "revision", "quantization", "family", "effort", "temperature", "seed")
    info = {k: role.get(k) for k in keys}
    info["family_declared"] = bool(role.get("family_declared"))
    info["host"] = role.get("gpu")
    if role["provider"] in mod.CLI_PROVIDERS:
        info.update(temperature_controllable=False, seed_controllable=False)
    return info


def build_contexts(a: argparse.Namespace, items: list[dict]):
    ctx, shas, tokens = load_arms(a, items)
    controls = [c.strip() for c in a.controls.split(",") if c.strip() and c.strip() != "none"]
    unknown = set(controls) - set(F.CONTROLS)
    if unknown:
        raise SystemExit(f"unknown control(s) {sorted(unknown)}; the controls are {F.CONTROLS}")
    if controls:
        ctx.update({f"ctrl:{k}": v for k, v in F.build_controls(a.corpus, items, controls).items()})
    return ctx, shas, tokens


def print_estimate(est: dict) -> str:
    lines = ["| contexto | itens | tokens enviados (média) | chamadas (máx.) | tokens de entrada (aprox.) |", "|---|---|---|---|---|"]
    for name, e in est.items():
        if name != "total":
            lines.append(f"| {name} | {e['items']} | {e['mean_sent_tokens']} | {e['max_calls']} | {e['input_tokens']} |")
    t = est["total"]
    lines.append(f"| total | | | {t['max_calls']} | {t['input_tokens']} |")
    return "\n".join(lines) + "\n"


def run(a: argparse.Namespace, generator=None, judge=None) -> int:
    """`generator` and `judge`: chats (anything with `complete`) for a test; in a real run they are built from the model set."""
    items = F.load_items(a.corpus)
    if getattr(a, "limit", None):
        items = items[:a.limit]
    anchored = F.is_template(a.corpus)
    contexts, shas, report_tokens = build_contexts(a, items)
    estimate = F.estimate(contexts, items)
    md_est = print_estimate(estimate)
    chats = generator is not None and judge is not None
    if a.dry_run:
        mod, ms = model_roles(a, need_ready=False) if not chats else (None, None)
        if ms:
            for r in ("generator", "judge"):
                pend = mod.pending_fields(ms["roles"][r])
                print(f"{r}: {ms['roles'][r]['provider']} {ms['roles'][r]['model']} ({ms['roles'][r]['family']})"
                      + (f"  PENDING: {', '.join(pend)}" if pend else ""))
        print(md_est + "\nupper bound: two calls an item; the judge is skipped when the generator says INSUFFICIENT; "
                       "hidden reasoning tokens are not counted.")
        return 0
    if a.max_calls is None:
        raise SystemExit("a real run needs --max-calls (the ceiling on live calls); --dry-run prints the estimate")
    if estimate["total"]["max_calls"] > a.max_calls:
        raise SystemExit(f"the estimate ({estimate['total']['max_calls']} calls, worst case) passes --max-calls {a.max_calls}: "
                         "raise it, or run fewer arms or controls, or --limit")
    infos, versions = {}, {}
    if not chats:
        mod, ms = model_roles(a, need_ready=True)
        cache_path = None if a.no_cache else a.cache
        generator = mod.make_chat(ms["roles"]["generator"], None)       # no cache of its own: the content cache is ours
        judge = mod.make_chat(ms["roles"]["judge"], None)
        infos = {r: role_info(mod, ms["roles"][r]) for r in ("generator", "judge")}
        for r, c in (("generator", generator), ("judge", judge)):
            if hasattr(c, "version"):
                infos[r]["cli_version"] = c.version()
        versions = {"model_set": ms["name"], "model_set_path": ms["path"]}
    else:
        cache_path = None if getattr(a, "no_cache", False) else getattr(a, "cache", None)
        infos = {r: {"model": getattr(c, "name", str(c))} for r, c in (("generator", generator), ("judge", judge))}
    cache = DiskCache(cache_path) if cache_path else None
    budget = F.Budget(a.max_calls)
    g = F.Role("generator", generator, model=infos["generator"].get("model"), revision=infos["generator"].get("revision"),
               effort=infos["generator"].get("effort"), cache=cache, budget=budget)
    j = F.Role("judge", judge, model=infos["judge"].get("model"), revision=infos["judge"].get("revision"),
               effort=infos["judge"].get("effort"), cache=cache, budget=budget)
    by_id = {it["id"]: it for it in items}
    rows: dict[str, list[dict]] = {}
    try:
        for name, ctx in contexts.items():
            rows[name] = [F.annotate({"context": name, **F.grade(g, j, passages, by_id[i])}, by_id[i], passages,
                                     anchored=anchored, sent_tokens=(report_tokens.get(name) or {}).get(i))
                          for i, passages in ctx.items()]
    except F.CallCeiling as e:
        print(f"stopped: {e}; everything answered so far is in the cache: raise --max-calls and rerun")
        return 2
    arms = [n for n in rows if not n.startswith("ctrl:")]
    agg = {n: F.summary(rs) for n, rs in rows.items()}
    comparisons = F.compare({n: rows[n] for n in arms}, COMPARISONS, seed=a.boot_seed, n_boot=a.n_boot, margin=a.margin)
    result = {"roles": infos, **versions, "prompt_version": F.PROMPT_VERSION, "prompts_sha256": prompts_sha256(),
              "rubric": F.RUBRIC, "readings": F.READINGS, "workload": workload(a.corpus), "template_anchor": anchored,
              "code_commit": _code_commit(), "passages": shas, "margin": a.margin, "boot_seed": a.boot_seed, "n_boot": a.n_boot,
              "unit_of_resampling": "document", "max_calls": a.max_calls, "estimate": estimate,
              "calls": {"generator": {"live": g.live, "cached": g.cached}, "judge": {"live": j.live, "cached": j.cached}},
              "usage": {r: dict(getattr(c, "usage", {})) for r, c in (("generator", generator), ("judge", judge))},
              "aggregates": agg, "comparisons": comparisons,
              "by_position": {n: F.by_position(rows[n]) for n in arms} if anchored else {},
              "decomposition": {f"{l}-{r}": F.decompose(rows[l], rows[r]) for l, r, _ in COMPARISONS
                                if l in rows and r in rows} if anchored else {},
              "judge_validation": F.validate_judge(rows, arms) if anchored else {},
              "failures": {n: [{"item_id": r["item_id"], "error": r["error"]} for r in rs if r["label"] == F.FAILED]
                           for n, rs in rows.items() if any(r["label"] == F.FAILED for r in rs)}}
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / "factuality.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")
    (a.out / "factuality_rows.jsonl").write_text(     # raw replies included: the number is read from these
        "\n".join(json.dumps(r, ensure_ascii=False) for rs in rows.values() for r in rs) + "\n", encoding="utf-8")
    md = table(agg, comparisons, result["judge_validation"], a.margin)
    (a.out / "factuality.md").write_text(md, encoding="utf-8")
    print(md)
    return 0


def table(agg: dict, comparisons: list[dict], validation: dict, margin: float) -> str:
    lines = ["| contexto | n | falhas | principal | factuais | multi-hop | sensibilidade (parcial 0,5) | sem sustentação | tokens enviados | rótulos |",
             "|---|---|---|---|---|---|---|---|---|---|"]
    fmt = lambda v: "-" if v is None else f"{v:.4f}"
    for name, g in agg.items():
        labels = ", ".join(f"{k} {n}" for k, n in g["labels"].items())
        lines.append(f"| {name} | {g['n']} | {g['failures']} | {fmt(g['principal'])} | {fmt(g['principal_factual'])} "
                     f"| {fmt(g['principal_multi_hop'])} | {fmt(g['sensibilidade'])} | {fmt(g['sem_sustentacao'])} "
                     f"| {g['mean_sent_tokens']} | {labels} |")
    lines += ["", "| comparação | itens | leitura | n | documentos | diferença | IC 95% (documentos) | IC 95% (perguntas) | dentro da margem |",
              "|---|---|---|---|---|---|---|---|---|"]
    for c in comparisons:
        within = "" if "within_margin" not in c else ("sim" if c["within_margin"] else "não")
        lines.append(f"| {c['a']} − {c['b']} ({c['note']}) | {c['subset']} | {c['reading']} | {c['n']} | {c['documents']} "
                     f"| {c['difference']:+.4f} | [{c['low']:+.4f}; {c['high']:+.4f}] | [{c['q_low']:+.4f}; {c['q_high']:+.4f}] | {within} |")
    if validation:
        t = validation["total"]
        lines += ["", f"Validação do juiz (critério proposto, não decidido): aceite falso {t['false_accept_pipeline']['rate']} "
                      f"(limite superior {t['false_accept_pipeline']['high']}), concordância {t['concordance']['rate']}, "
                      f"dispersão do erro entre braços {validation['arm_error_spread']}; passa: {validation['passes']}."]
    lines.append(f"\nA margem de B − A+ é {margin:.2f}.")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")       # the tables hold accents and the minus sign
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("corpus", type=Path)
    p.add_argument("--passages", type=Path, required=True, help="the directory with <arm>.jsonl from arm --passages")
    p.add_argument("--reports", type=Path, help="the directory with the arms' JSON reports: checks sha256 and `got`, reads sent_tokens")
    p.add_argument("--out", type=Path, required=True)
    p.add_argument("--model-set", required=True, help="configs/llm_models/<name>.toml with the roles generator and judge")
    p.add_argument("--arms", default=",".join(PILOT_ARMS))
    p.add_argument("--controls", default=",".join(F.CONTROLS), help="ideal,other-topic,empty or none")
    p.add_argument("--cache", default="runs/cache/factuality.sqlite3"); p.add_argument("--no-cache", action="store_true")
    p.add_argument("--max-calls", type=int, help="the ceiling on live calls (required for a real run)")
    p.add_argument("--dry-run", action="store_true"); p.add_argument("--limit", type=int, help="the first N questions only")
    p.add_argument("--margin", type=float, default=0.02)
    p.add_argument("--boot-seed", type=int, default=20260915); p.add_argument("--n-boot", type=int, default=10000)
    return run(p.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
