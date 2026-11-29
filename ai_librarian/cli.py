"""`python -m ai_librarian <command>`: the things the experiment does, each reproducible from
its arguments alone.

  corpus      generate N synthetic documents from a seed (skeletons, markdown, oracle labels, questions);
              `--writer llm` writes the prose with a model and filters the questions (decision 0010)
  arm         score one arm over a corpus or the instrument (every arm runs here, decision 0009)
  analyze     bootstrap intervals over one or two arm reports (paired when two)
  instrument  the 26-item pt-BR instrument: items, fixture pages, recorded baseline
  anchors     the public datasets: which are present, and what each loads into
  satellite   fit / eval / label / curve for the satellite under S0 to S3 (needs the `satellite` extra)
"""

from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import subprocess
import sys
import time
from dataclasses import replace
from pathlib import Path

from .experiment import (TOPIC_BANK, TemplateWriter, boundary_labels, derive_questions, generate_skeleton,
                         render_document)
from .experiment.corpus import load_corpus_documents
from .experiment.synthetic import DEFAULT_MULTI_HOP_RULE, MULTI_HOP_RULES
from .experiment.llm_writer import ChatModel, LLMWriter, consistency_filter, filter_report, prompts_sha256
from .experiment.skeleton import bank_sha256, load_bank_review, load_topic_bank, parse_facts_per_page
from .experiment.budget import EXACT_MODES, approx_tokens, exact_budget, match_budget
from .eval import (RECORDED_BASELINE, aggregate, bootstrap_ci, load_fixture_texts, load_items,
                   paired_bootstrap)
from .eval.metrics import RetrievalItem, per_item
from .eval.instrument import fixture_pages
from .librarian import build_catalogue
from .librarian.catalogue import TIE_SEED, sent_tokens
from .librarian.selector import chunk_catalogue, make_selector, select_with
from .retrieval import REFERENCE, Index, Pipeline, load_arms
from .retrieval.cache import DiskCache
from .retrieval.chunking import decode_text
from .retrieval.providers import (CachedContextualizer, CachedEmbedder, CachedReranker, ProviderError,
                                  make_contextualizer, make_embedder, make_reranker, prompt_sha256)
from .segmenter import load_segmenter

REPO = Path(__file__).resolve().parents[1]


def cmd_corpus(a: argparse.Namespace) -> int:
    bank = load_topic_bank(a.bank) if a.bank else TOPIC_BANK
    review = load_bank_review(a.bank) if a.bank else None
    try:
        facts_per_page = parse_facts_per_page(a.facts_per_page) if getattr(a, "facts_per_page", None) else None
    except ValueError as e:
        print(e, file=sys.stderr)
        return 2
    asker = answerer = cache = None
    if a.writer == "llm":
        if not a.writer_model:
            print("--writer llm needs --writer-model: the model is part of the corpus, so there is no default",
                  file=sys.stderr)
            return 2
        cache = None if a.no_cache else DiskCache(a.cache)
        asker = ChatModel(a.writer_model, base_url=a.llm_base_url, api_key_env=a.llm_key_env,
                          token_field=a.llm_token_field, seed=a.llm_seed, effort=a.llm_effort, cache=cache)
        answerer = asker
        if a.filter_model or a.filter_base_url or a.filter_key_env or a.filter_effort:
            answerer = ChatModel(a.filter_model or a.writer_model, base_url=a.filter_base_url or a.llm_base_url,
                                 api_key_env=a.filter_key_env or a.llm_key_env, token_field=a.llm_token_field,
                                 seed=a.llm_seed, effort=a.filter_effort or a.llm_effort, cache=cache)
        writer = LLMWriter(asker, words=getattr(a, "page_words", None))
    else:
        writer = TemplateWriter()
    out = Path(a.out)
    (out / "docs").mkdir(parents=True, exist_ok=True)
    (out / "skeletons").mkdir(exist_ok=True)
    (out / "units").mkdir(exist_ok=True)
    manifest = {"seed": a.seed, "n": a.n, "language": a.language, "density": a.density,
                "pages": a.pages, **({"page_words": a.page_words} if getattr(a, "page_words", None) else {}),
                "writer": writer.name, "bank_sha256": bank_sha256(bank), "multi_hop_rule": a.multi_hop_rule,
                **({"facts_per_page": list(facts_per_page)} if facts_per_page else {}),
                **({"review": review} if review else {}),
                "docs": []}
    questions, labels, checked = [], {}, []

    def build(i: int):
        doc_id = f"synth_{a.language}_{a.density}_{a.seed}_{i:03d}"
        density = a.density if a.density != "mixed" else ("dense" if i % 2 == 0 else "shallow")
        sk = generate_skeleton(doc_id=doc_id, seed=a.seed * 1000 + i, language=a.language,
                               density=density, pages=a.pages, bank=bank,
                               **({"facts_per_page": facts_per_page} if facts_per_page else {}))
        doc = render_document(sk, writer)
        if asker is None:
            return doc_id, density, sk, doc, derive_questions(doc, a.multi_hop_rule), []
        kept, rows = consistency_filter(doc, asker=asker, answerer=answerer, multi_hop=a.multi_hop_rule)
        return doc_id, density, sk, doc, kept, rows

    # Documents are independent, so an LLM corpus writes several at once; the results are taken back
    # in document order, so the files, the questions and the manifest are the same for any --jobs.
    jobs = getattr(a, "jobs", 1) or 1   # scripts/llm_corpus.py builds its own Namespace without --jobs
    if jobs > 1:
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            built = list(pool.map(build, range(a.n)))
    else:
        built = [build(i) for i in range(a.n)]
    for doc_id, density, sk, doc, kept, rows in built:
        (out / "docs" / doc.file).write_text(doc.markdown(), encoding="utf-8")
        (out / "skeletons" / f"{doc_id}.json").write_text(sk.to_json(), encoding="utf-8")
        (out / "units" / f"{doc_id}.json").write_text(
            json.dumps({p.section_id: list(p.sentences) for p in doc.pages}, ensure_ascii=False, indent=0), encoding="utf-8")
        labels[doc.file] = boundary_labels(doc)
        checked += rows
        for q in kept:
            questions.append({"id": q.id, "question": q.text, "expect_file": q.expect_file,
                              "expect_pages": list(q.expect_pages), "page_tolerance": 0,
                              "kind": q.kind, "fact_id": q.fact_id,
                              "all_pages": q.kind == "multi_hop"})
        manifest["docs"].append({"file": doc.file, "pages": len(doc.pages), "topics": sk.topics,
                                 "density": density, "sentences": len(doc.sentences)})
    (out / "questions.jsonl").write_text("\n".join(json.dumps(q, ensure_ascii=False) for q in questions) + "\n",
                                          encoding="utf-8")
    (out / "oracle_labels.json").write_text(json.dumps(labels, indent=0), encoding="utf-8")
    if asker is not None:
        report = filter_report(checked, writer=writer, asker=asker, answerer=answerer)
        (out / "filter_report.json").write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
        manifest["llm"] = {
            "writer_model": asker.model, "writer_effort": asker.effort,
            "filter_model": answerer.model, "filter_effort": answerer.effort,
            "endpoints": sorted({asker.base_url, answerer.base_url}), "temperature": 0, "seed": a.llm_seed,
            "prompts_sha256": prompts_sha256(), "date": datetime.datetime.now(datetime.timezone.utc).date().isoformat(),
            "system_fingerprints": sorted(asker.fingerprints | answerer.fingerprints),
            "usage": {"writer": dict(sorted(asker.usage.items())),
                      **({"filter": dict(sorted(answerer.usage.items()))} if answerer is not asker else {})},
            "cache": cache.stats() if cache is not None else None, "filter": report["overall"]}
        print(f"filter: {report['overall']['accepted']} of {report['overall']['questions']} questions kept "
              f"(rejection rate {report['overall']['rejection_rate']}), see {out / 'filter_report.json'}")
    (out / "manifest.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"corpus: {a.n} docs, {len(questions)} questions, seed {a.seed}, writer {writer.name} -> {out}")
    return 0


def _load_questions(path: Path, facts: dict[str, str] | None = None) -> list[RetrievalItem]:
    """The corpus's questions as items. With `facts` (fact id to its text), each item also carries the text of the
    facts it was derived from, which the fact metrics read (decision 0016)."""
    items = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            d = json.loads(line)
            fact_ids = [f for f in str(d.get("fact_id") or "").split("+") if f]
            # A multi_hop question expects BOTH its pages (decision 0005); the file may also say so.
            items.append(RetrievalItem(id=d["id"], question=d["question"], expect_file=d["expect_file"],
                                       expect_pages=tuple(d.get("expect_pages") or ()),
                                       page_tolerance=int(d.get("page_tolerance", 0)), kind=d.get("kind"),
                                       all_pages=bool(d.get("all_pages", d.get("kind") == "multi_hop")),
                                       expect_units=tuple((f, pg) for f, pg in d.get("expect_units") or ()),
                                       expect_facts=tuple(facts[f] for f in fact_ids) if facts and fact_ids else ()))
    return items


def _template_facts(corpus: Path, manifest: dict) -> dict[str, str] | None:
    """Fact id to fact text for a corpus the template writer wrote, None for any other writer (decision 0016).

    The template writes each fact as one sentence, word for word, so a passage carries a fact exactly when its text
    contains that sentence. A language model paraphrases, so on its corpus the same test would read as a miss what
    is a hit, and the fact metrics are left out there until a judge decides them."""
    if not str(manifest.get("writer") or TemplateWriter.name).startswith("template"):
        return None
    return {f.id: f.text for d in load_corpus_documents(corpus) for s in d.skeleton.sections for f in s.facts}


def _corpus_docs(corpus: Path):
    """The corpus's documents with the text the run wrote (`experiment.corpus.load_corpus_documents`)."""
    return load_corpus_documents(corpus)


def _code_commit() -> str | None:
    """This repository's HEAD, `+dirty` when tracked files differ from it: the code a report ran."""
    try:
        head = subprocess.run(["git", "-C", str(REPO), "rev-parse", "HEAD"], capture_output=True, text=True,
                              check=True).stdout.strip()
        dirty = subprocess.run(["git", "-C", str(REPO), "status", "--porcelain", "--untracked-files=no"],
                               capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None
    return head + ("+dirty" if dirty else "")


def _sha256_of(named: dict[str, bytes]) -> str:
    h = hashlib.sha256()
    for name in sorted(named):
        h.update(name.encode("utf-8") + b"\0" + named[name] + b"\0")
    return h.hexdigest()


def _workload(a: argparse.Namespace):
    """(documents, items, provenance) of a corpus directory or of the 26-item instrument."""
    if getattr(a, "instrument", False):
        docs = load_fixture_texts()
        items = load_items()
        from .eval.instrument import FIXTURES_DIR, ITEMS_PATH
        named = {p.name: p.read_bytes() for p in sorted(Path(FIXTURES_DIR).glob("*.md"))}
        named["items.jsonl"] = Path(ITEMS_PATH).read_bytes()
        return docs, items, {"workload": "instrument", "sha256": _sha256_of(named)}
    corpus = Path(a.corpus)
    paths = sorted((corpus / "docs").glob("*.md"))
    docs = {p.name: decode_text(p.read_bytes()) for p in paths}
    manifest = json.loads((corpus / "manifest.json").read_text(encoding="utf-8")) if (corpus / "manifest.json").exists() else {}
    facts = _template_facts(corpus, manifest) if (corpus / "skeletons").is_dir() else None
    items = _load_questions(corpus / "questions.jsonl", facts)
    named = {p.name: p.read_bytes() for p in paths}
    named["questions.jsonl"] = (corpus / "questions.jsonl").read_bytes()
    return docs, items, {"workload": str(corpus), "sha256": _sha256_of(named),
                         **{k: manifest[k] for k in ("seed", "n", "writer", "bank_sha256", "density", "language", "anchor",
                                                     "citation", "licence_note", "release_files")
                            if k in manifest}}


def _selector_cache(a: argparse.Namespace):
    """The provider cache, opened only for a selector that calls a model through it (the default opens nothing)."""
    return None if a.no_cache or (a.selector or "lexical").partition(":")[0] != "ce" else DiskCache(a.cache)


def _selector_device(selector) -> str | None:
    """Where the selector's model ran ("cpu" or "cuda"); None for the lexical floor, which has no model (decision 0019)."""
    model = getattr(selector, "model", None)
    if model is None and hasattr(selector, "_model"):
        model = selector._model()
    dev = getattr(model, "device", None) or getattr(model, "_target_device", None)
    return getattr(dev, "type", None) or (str(dev) if dev is not None else None)


def _make_selector(a: argparse.Namespace):
    cache = _selector_cache(a)
    return make_selector(a.selector or "lexical", cache=cache) if cache is not None else make_selector(a.selector or "lexical")


def _providers(a: argparse.Namespace, arm):
    """The arm's embedder, reranker and contextualizer, cached unless --no-cache; and their names."""
    cache = None if a.no_cache else DiskCache(a.cache)
    embedder = make_embedder(a.embedder)
    reranker = make_reranker(a.reranker) if arm.config.rerank else None
    contextualizer = None
    if arm.config.contextual:
        if not a.context_model:
            raise SystemExit(f"arm {arm.id} writes a context per chunk: name the model with --context-model "
                             "(or 'section' for the no-model stand-in)")
        contextualizer = make_contextualizer(a.context_model, base_url=a.context_base_url,
                                             effort=a.context_effort, token_field=a.context_token_field)
    if cache is not None:
        embedder = CachedEmbedder(embedder, cache)
        reranker = CachedReranker(reranker, cache) if reranker else None
        contextualizer = CachedContextualizer(contextualizer, cache) if contextualizer else None
    names = {"embedder": embedder.name, "reranker": reranker.name if reranker else None,
             "contextualizer": contextualizer.name if contextualizer else None,
             "context_prompt_sha256": prompt_sha256() if contextualizer else None}
    return embedder, reranker, contextualizer, names, cache


def _budget(a: argparse.Namespace, arm) -> dict:
    if not arm.budget_from:
        return {}
    if getattr(a, "instrument", False):
        raise SystemExit(f"arm {arm.id} matches arm {arm.budget_from}'s budget, which only a corpus run of "
                         f"{arm.budget_from} records")
    path = Path(a.corpus) / f"budget_{arm.budget_from}.json"
    if not path.exists():
        raise SystemExit(f"run arm {arm.budget_from} on this corpus first: {path} is missing")
    return json.loads(path.read_text(encoding="utf-8"))


def _budget_run(a: argparse.Namespace, arm) -> dict | None:
    """Which B run the budget of arm C or F came from: its segmenter, selector and item count. The budget file is
    overwritten by every B run in a corpus directory, so a C or F report that does not say which B it matched
    cannot be told from one that matched another. None for the arms that match no budget, and for a corpus whose
    B ran before this was recorded."""
    if not arm.budget_from or getattr(a, "instrument", False):
        return None
    path = Path(a.corpus) / f"budget_{arm.budget_from}.run.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


def _write_passages(path: Path, arm: str, texts: dict[str, list[dict]]) -> str:
    """One line per item with the text the arm sends, in rank order: the input of the factuality judge
    (decision 0012, question d). The report keeps only where each passage came from, and the sha256 this
    returns, which the factuality report repeats, so the two name the same file."""
    lines = [json.dumps({"arm": arm, "item_id": item_id,
                         "passages": [{"file": p.get("file"), "page": p.get("page"), "text": p.get("text") or ""}
                                      for p in passages]}, ensure_ascii=False)
             for item_id, passages in texts.items()]
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def cmd_arm(a: argparse.Namespace) -> int:
    arms = load_arms()
    if a.arm not in arms:
        print(f"unknown arm {a.arm}; have {sorted(arms)}", file=sys.stderr)
        return 2
    arm = arms[a.arm]
    started = time.process_time()
    for flag in ("top_k", "exact_budget", "threshold"):       # a caller that builds its own Namespace need not set them
        if not hasattr(a, flag):
            setattr(a, flag, None)
    if a.top_k is not None:
        if arm.path != "librarian":
            print("--top-k sets how many micro-documents arm B sends; arms C and F take theirs from B's budget",
                  file=sys.stderr)
            return 2
        if a.top_k < 1:
            print("--top-k must be at least 1", file=sys.stderr)
            return 2
        arm = replace(arm, top_k=a.top_k)
    if a.exact_budget and not arm.budget_from:
        print("--exact-budget is for arms C and F, which match B's budget", file=sys.stderr)
        return 2
    if a.threshold is not None and arm.path != "librarian":
        print("--threshold is the satellite's boundary cut-off, for arm B", file=sys.stderr)
        return 2
    if arm.path == "librarian" and a.instrument:
        print("arm B reads a synthetic corpus's skeletons; it does not run on the instrument", file=sys.stderr)
        return 2
    docs, items, workload = _workload(a)
    texts: dict[str, list[dict]] = {}     # what the generator would read, per item (`--passages`)
    report = {"arm": arm.id, "arm_name": arm.name, "workload": workload, "top_k": arm.top_k,
              "segmenter": arm.segmenter, "code_commit": _code_commit(), "rows": []}
    if arm.path in ("librarian", "fixed_unit"):
        report["tie_seed"] = TIE_SEED       # the order of the lexical floor's ties (decision 0016)
    if arm.path == "librarian":
        corpus = Path(a.corpus)
        seg_name = getattr(a, "segmenter", None) or arm.segmenter or "oracle"
        try:
            segmenter = load_segmenter(seg_name, checkpoint=getattr(a, "checkpoint", None))
        except (ValueError, FileNotFoundError) as exc:
            print(exc, file=sys.stderr)
            return 3
        report["segmenter"] = seg_name
        if a.threshold is not None:
            if not hasattr(segmenter, "manifest"):
                print(f"--threshold needs a satellite segmenter (s0 to s3); {seg_name} has no boundary cut-off",
                      file=sys.stderr)
                return 2
            if not 0.0 < a.threshold < 1.0:
                print("--threshold is a probability: it must lie strictly between 0 and 1", file=sys.stderr)
                return 2
            segmenter.manifest = replace(segmenter.manifest, threshold=a.threshold)   # this run only, the checkpoint is untouched
            report["threshold"] = a.threshold
        if hasattr(segmenter, "manifest"):     # a satellite: the report carries how it was made (decision 0007)
            report["satellite"] = segmenter.manifest.__dict__
        try:
            corpus_docs = _corpus_docs(corpus)
        except ValueError as exc:
            print(exc, file=sys.stderr)
            return 2
        language = corpus_docs[0].skeleton.language if corpus_docs else "pt"
        catalogue = build_catalogue(((d.file, md) for d in corpus_docs for md in segmenter.segment(d)),
                                    language=language)
        selector = _make_selector(a)
        report["selector"] = selector.describe()
        sent = {}
        texts = {}
        for it in items:
            passages = select_with(selector, it.question, catalogue)[:arm.top_k or 5]
            if hasattr(selector, "note_sent"):
                selector.note_sent(it.question, passages)
            row = per_item(it, passages)
            row["sent_tokens"] = sent_tokens(passages)
            sent[it.id] = row["sent_tokens"]
            texts[it.id] = passages
            report["rows"].append(row)
        report["catalogue_size"] = len(catalogue)
        if hasattr(selector, "stats"):
            st = selector.stats()
            # Counts over the scored candidates (question x unit pairs), not over the units sent; the sent ones apart.
            report["selector_scored"] = st["scored"]
            report["selector_truncated"] = st["truncated"]
            report["selector_truncated_sent"] = st["truncated_sent"]
        report["selector_device"] = _selector_device(selector)
        (corpus / "budget_B.json").write_text(json.dumps(sent), encoding="utf-8")
        (corpus / "budget_B.selector.json").write_text(json.dumps(selector.describe()), encoding="utf-8")
        (corpus / "budget_B.run.json").write_text(
            json.dumps({"segmenter": seg_name, "selector": selector.describe(), "items": len(items)}), encoding="utf-8")
    elif arm.path == "fixed_unit":
        selector = _make_selector(a)
        budget = {}
        if not a.instrument:
            budget = _budget(a, arm)
            marker = Path(a.corpus) / "budget_B.selector.json"
            if marker.exists() and json.loads(marker.read_text(encoding="utf-8")) != selector.describe():
                print(f"arm F has to run under B's selector ({marker.read_text(encoding='utf-8')}); "
                      f"this run asked for {json.dumps(selector.describe())}", file=sys.stderr)
                return 2
        catalogue = chunk_catalogue(docs, arm.config, language=workload.get("language", "pt"))
        report.update({"config": arm.config.as_dict(), "selector": selector.describe(), "chunk_size": arm.config.chunk_size,
                       "chunk_overlap": arm.config.chunk_overlap, "catalogue_size": len(catalogue),
                       "budget_run": _budget_run(a, arm)})
        for it in items:
            ranked = select_with(selector, it.question, catalogue)
            # As arm C: the longest prefix inside B's budget. The instrument has no B, so it gets B's top_k.
            if a.instrument:
                passages = ranked[:5]
            elif a.exact_budget:
                passages = exact_budget(budget.get(it.id, 0) or 1, ranked, a.exact_budget)
            else:
                passages = ranked[:match_budget(budget.get(it.id, 0) or 1, [p["tokens"] for p in ranked])]
            if hasattr(selector, "note_sent"):
                selector.note_sent(it.question, passages)
            texts[it.id] = passages
            row = per_item(it, passages)
            row["sent_tokens"], row["k"] = sent_tokens(passages), len(passages)
            if a.exact_budget:
                row["budget"] = budget.get(it.id, 0) or 1
            report["rows"].append(row)
        if hasattr(selector, "stats"):
            st = selector.stats()
            # Counts over the scored candidates (question x unit pairs), not over the units sent; the sent ones apart.
            report["selector_scored"] = st["scored"]
            report["selector_truncated"] = st["truncated"]
            report["selector_truncated_sent"] = st["truncated_sent"]
        report["selector_device"] = _selector_device(selector)
    else:
        budget = _budget(a, arm)
        embedder, reranker, contextualizer, names, cache = _providers(a, arm)
        index = Index.build(docs, arm.config, embedder, contextualizer)
        report.update({"config": arm.config.as_dict(), "reference": REFERENCE, "providers": names,
                       "index": index.stats, "budget_run": _budget_run(a, arm)})
        results = _search_all(arm, Pipeline(index, embedder, reranker), items, budget, a.exact_budget)
        texts = {it.id: passages for it, passages in zip(items, results)}
        report["rows"] = [{**per_item(it, passages), "sent_tokens": sum(approx_tokens(p.get("text") or "") for p in passages),
                           **({"budget": budget.get(it.id, 0) or 1, "k": len(passages)} if a.exact_budget else {})}
                          for it, passages in zip(items, results)]
        if cache is not None:
            report["cache"] = cache.stats()
    if a.exact_budget:
        report["exact_budget"] = a.exact_budget       # absent when the budget is the default prefix of whole chunks
    report["aggregate"] = aggregate(report["rows"], arm.top_k or 0)
    report["cpu_seconds"] = round(time.process_time() - started, 3)
    if getattr(a, "passages", None):
        report["passages"] = {"path": str(a.passages), "sha256": _write_passages(Path(a.passages), arm.id, texts)}
    Path(a.report).write_text(json.dumps(report, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(report["aggregate"]))
    return 0


def _search_all(arm, searcher, items, budget: dict, exact: str | None = None) -> list[list[dict]]:
    """Each item's passages. Arm C probes 20 and keeps the longest prefix inside B's budget."""
    out = []
    for it in items:
        if arm.budget_from:
            probe = searcher.search(it.question, top_k=20)
            if exact:
                out.append(exact_budget(budget.get(it.id, 0) or 1, probe, exact))
                continue
            k = match_budget(budget.get(it.id, 0) or 1, [approx_tokens(p.get("text") or "") for p in probe])
            out.append(probe[:k])
        else:
            out.append(searcher.search(it.question, top_k=arm.top_k or 5))
    return out


def cmd_analyze(a: argparse.Namespace) -> int:
    def scores(path: str, metric: str) -> tuple[list[str], list[float]]:
        rep = json.loads(Path(path).read_text(encoding="utf-8"))
        rows = [r for r in rep["rows"] if r.get(metric) is not None]
        return [r["item_id"] for r in rows], [float(r[metric]) for r in rows]
    ids_a, sa = scores(a.report, a.metric)
    if a.against:
        ids_b, sb = scores(a.against, a.metric)
        if ids_a != ids_b:
            print("the two reports do not score the same items in the same order; a paired interval needs that",
                  file=sys.stderr)
            return 2
        res = paired_bootstrap(sa, sb, seed=a.seed, n_boot=a.n_boot)
        print(json.dumps({"metric": a.metric, "difference": res.as_dict(), "excludes_zero": res.excludes_zero()}))
    else:
        res = bootstrap_ci(sa, seed=a.seed, n_boot=a.n_boot)
        print(json.dumps({"metric": a.metric, "interval": res.as_dict()}))
    return 0


def cmd_instrument(a: argparse.Namespace) -> int:
    items = load_items()
    texts = load_fixture_texts()
    print(f"{len(items)} items over {len(texts)} fixture documents; "
          f"{sum(1 for i in items if i.kind == 'hard_paraphrase')} HARD/paraphrase-gap")
    for name, text in texts.items():
        pages = fixture_pages(text)
        print(f"  {name}: {len(pages)} pages: " + " | ".join(t for _, t, _ in pages))
    print("recorded baseline:")
    print(json.dumps(RECORDED_BASELINE, ensure_ascii=False, indent=1))
    return 0


def cmd_anchors(a: argparse.Namespace) -> int:
    """What public data this machine has, and — with `--load` — what it parses into.

    The summary is the point rather than a nicety: a fresh download should be checked against the
    release's own published statistics (MultiHop-RAG's query count, Wiki-50's fifty articles)
    BEFORE any number computed over it goes anywhere, and a loader that silently read the wrong
    file shows up here as a count that does not match the paper.
    """
    from .eval.anchors import ANCHORS, status, summarise
    if a.out:
        from .experiment.anchor_corpus import export_anchor_corpus
        if not a.anchor:
            print("--out writes one anchor: name it with --name", file=sys.stderr)
            return 2
        try:
            manifest = export_anchor_corpus(a.anchor, a.out, limit=a.limit)
        except (KeyError, ValueError, FileNotFoundError) as exc:
            print(exc, file=sys.stderr)
            return 4
        print(f"corpus: {manifest['n']} docs, {manifest['questions']} questions, {manifest['writer']} -> {a.out}")
        return 0
    names = [a.anchor] if a.anchor else sorted(ANCHORS)
    for name in names:
        anchor = ANCHORS[name]
        st = status(name)
        mark = "present" if st["complete"] else "ABSENT"
        print(f"{name:14s} {mark:8s} {'/'.join(anchor.kinds):24s} {anchor.citation}")
        if not st["complete"]:
            missing = [f for f, v in st["files"].items() if v is None]
            print(f"{'':14s}          missing {missing} — download from {anchor.homepage}")
            print(f"{'':14s}          licence: {anchor.licence_note}")
            continue
        for fname, value in st["files"].items():
            print(f"{'':14s}          {fname}: {value if isinstance(value, str) else f'{value} files'}")
        if a.load:
            for kind in anchor.kinds:
                try:
                    print(f"{'':14s}          " + json.dumps(
                        summarise(name, kind, limit=a.limit, drop_preface=a.drop_preface,
                                  drop_special_lines=a.drop_special_lines, split=a.split), ensure_ascii=False))
                except (ValueError, FileNotFoundError, KeyError) as exc:
                    print(f"{'':14s}          {kind}: FAILED {exc}", file=sys.stderr)
                    return 4
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="ai_librarian", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("corpus"); c.set_defaults(fn=cmd_corpus)
    c.add_argument("--out", required=True); c.add_argument("--n", type=int, default=20)
    c.add_argument("--seed", type=int, default=20260915); c.add_argument("--language", choices=("pt", "en"), default="pt")
    c.add_argument("--density", choices=("dense", "shallow", "mixed"), default="mixed")
    c.add_argument("--pages", type=int, default=4)
    c.add_argument("--page-words", type=int, help="--writer llm: words asked of every section (default: 80 + 60 per fact, "
                                                  "pages shorter than a chunk)")
    c.add_argument("--bank", help="a fact bank JSON in TOPIC_BANK's shape or a version 2 file such as "
                                  "configs/fact_banks/banco-v2.json (default: the built-in bank)")
    c.add_argument("--facts-per-page", help="the facts one page declares, drawn from these comma-separated numbers "
                                            "(default: 1,2,2,3, the rule of the first corpora; e.g. 3,4); "
                                            "recorded in the manifest only when given")
    c.add_argument("--multi-hop-rule", choices=MULTI_HOP_RULES, default=DEFAULT_MULTI_HOP_RULE,
                   help="which adjacent pairs get a multi-hop question: unique-topics (default, one correct pair) or "
                        "adjacent (every pair of different topics, the rule of the first corpus)")
    c.add_argument("--writer", choices=("template", "llm"), default="template")
    c.add_argument("--writer-model", help="--writer llm: the chat model that writes prose and questions (no default)")
    c.add_argument("--llm-base-url", help="an OpenAI-compatible endpoint (default OPENAI_BASE_URL, else OpenAI's)")
    c.add_argument("--llm-key-env", default="OPENAI_API_KEY", help="the environment variable holding its key")
    c.add_argument("--llm-token-field", default="max_completion_tokens",
                   help="max_tokens for servers that predate the newer name")
    c.add_argument("--llm-seed", type=int, help="the seed parameter, for providers that honour one")
    c.add_argument("--llm-effort", help="reasoning_effort for a thinking model ('none' turns thinking off where the "
                                        "endpoint allows it); part of the writer's name")
    c.add_argument("--filter-model", help="the model that answers and judges (default: the writer model)")
    c.add_argument("--filter-effort", help="its reasoning_effort (default: the writer's)")
    c.add_argument("--filter-base-url", help="its endpoint, when it is not the writer's")
    c.add_argument("--filter-key-env", help="its key's environment variable, when it is not the writer's")
    c.add_argument("--jobs", type=int, default=1, help="--writer llm: documents written at once (the output does not depend on it)")
    c.add_argument("--cache", default="runs/cache/corpus.sqlite3")
    c.add_argument("--no-cache", action="store_true")
    for name, fn in (("arm", cmd_arm),):
        r = sub.add_parser(name); r.set_defaults(fn=fn)
        r.add_argument("--arm", required=True); r.add_argument("--report", required=True)
        w = r.add_mutually_exclusive_group(required=True)
        w.add_argument("--corpus"); w.add_argument("--instrument", action="store_true",
                                                   help="the 26-item pt-BR instrument instead of a corpus")
        r.add_argument("--embedder", default="openai:text-embedding-3-small",
                       help="openai:<model> | st:<hub id>[@rev] | hashing[-dim] (no model: a smoke test)")
        r.add_argument("--reranker", default="cohere:rerank-v3.5",
                       help="rerank arms only: cohere:<model> | ce:<hub id>[@rev] | overlap (no model)")
        r.add_argument("--passages", help="also write, per item, the text the arm sends (JSONL)")
        r.add_argument("--context-model", help="arm D only: a chat model id, or 'section' (no model)")
        r.add_argument("--context-base-url", help="an OpenAI-compatible endpoint (default OpenAI's)")
        r.add_argument("--context-effort", help="reasoning effort, for a reasoning context model")
        r.add_argument("--context-token-field", default="max_completion_tokens")
        r.add_argument("--cache", default="runs/cache/providers.sqlite3")
        r.add_argument("--no-cache", action="store_true")
        if name == "arm":
            r.add_argument("--segmenter", help="override the arm's segmenter for a librarian arm: oracle | s0 | s1 | s2 | s3")
            r.add_argument("--checkpoint", help="the satellite directory `satellite fit` wrote, for s0 to s3")
            r.add_argument("--threshold", type=float,
                           help="arm B under s0 to s3: the p(boundary) cut-off for this run, over the checkpoint's own "
                                "(default: the checkpoint's)")
            r.add_argument("--top-k", type=int, dest="top_k",
                           help="arm B: how many micro-documents it sends (default: the arm's, 5); C and F follow B's budget")
            r.add_argument("--exact-budget", choices=EXACT_MODES, dest="exact_budget",
                           help="arms C and F: complete B's budget as closely as possible without passing it, by cutting the "
                                "next chunk at the last word that fits (truncate) or by adding the later chunks that fit "
                                "whole (fill); default: only whole chunks in rank order")
            r.add_argument("--selector", help="arms B and F: lexical (default, no model) | laya | laya:<question id> | "
                                              "ce:<hub id>@<revision> (cross-encoder); "
                                              "the same for both arms (decision 0007)")
    n = sub.add_parser("analyze"); n.set_defaults(fn=cmd_analyze)
    n.add_argument("--report", required=True); n.add_argument("--against")
    n.add_argument("--metric", default="page_rr",
                   help="per-item column: rr | page_rr | contained_rr | page_grade | hit | coverage | set_rr | vendi "
                        "(coverage and set_rr exist only on all_pages items, decision 0005)")
    n.add_argument("--seed", type=int, default=20260915); n.add_argument("--n-boot", type=int, default=10_000)
    i = sub.add_parser("instrument"); i.set_defaults(fn=cmd_instrument)
    k = sub.add_parser("anchors"); k.set_defaults(fn=cmd_anchors)
    k.add_argument("--anchor", "--name", dest="anchor", help="one of multihop_rag qasper wiki727k wiki50 choi; default all")
    k.add_argument("--out", help="a retrieval anchor only: write it as a corpus directory every arm can read")
    k.add_argument("--load", action="store_true", help="parse each present anchor and summarise it")
    k.add_argument("--limit", type=int, help="stop after N items/documents (a fast shape check)")
    k.add_argument("--split", help="wiki727k only: read one of its own subdirectories (train, dev or test); "
                                   "default the whole tree, which mixes them")
    k.add_argument("--drop-preface", action="store_true",
                   help="Wikipedia releases: drop each document's first section, as Koshorek's reader does")
    k.add_argument("--drop-special-lines", action="store_true",
                   help="Wikipedia releases: skip list, formula and code token lines, as Koshorek's reader does "
                        "(with --drop-preface, the reading their Tables 1 and 2 come from)")
    from .segmenter.cli import register as register_satellite
    register_satellite(sub)
    a = ap.parse_args(argv)
    try:
        return a.fn(a)
    except ProviderError as exc:
        print(f"provider error: {exc}", file=sys.stderr)
        return 4


if __name__ == "__main__":
    sys.exit(main())
