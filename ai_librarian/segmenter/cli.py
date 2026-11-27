"""`python -m ai_librarian satellite <action>`: fit, score, label and sweep the satellite.

  fit     fit one signal (s0 untuned, s1 skeleton labels, s2 teacher labels, s3 anchor headers) and
          write a checkpoint directory: manifest.json (+ trained.safetensors)
  eval    score a checkpoint against the oracle on a corpus, or against an anchor's headings: Pk (mean and
          pooled), WindowDiff, boundary F1, AUROC, ECE, with both floors and the reading it was loaded at
  compare paired bootstrap over articles between two `eval --save-scores` reports (AUROC, pooled Pk, F1)
  label   a teacher checkpoint's hard labels over a corpus, the file S2 trains on
  curve   the data curve: one signal refitted on the first N training documents, scored each time

Everything that picks something (the question, the temperature, the threshold, the best epoch) does
it on `--dev`; everything that is reported is scored on a different corpus.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from .manifest import TrainingManifest


def register(sub) -> None:
    s = sub.add_parser("satellite", help="fit, score, label and sweep the satellite")
    s.set_defaults(fn=run)
    act = s.add_subparsers(dest="action", required=True)

    f = act.add_parser("fit")
    f.add_argument("--signal", required=True, choices=("s0", "s1", "s2", "s3"))
    f.add_argument("--out", required=True)
    f.add_argument("--dev", required=True, help="development corpus: picks question, epoch, temperature, threshold")
    f.add_argument("--train", help="s1/s2: the corpus whose documents are the training text")
    f.add_argument("--labels", help="s2: the teacher's labels file (`satellite label`)")
    f.add_argument("--anchor", help="s3: a segmentation anchor (wiki727k, wiki50, choi, qasper)")
    f.add_argument("--anchor-limit", type=int, default=64,
                   help="s3: how many training articles to draw from the anchor's train split (seeded, uniform)")
    f.add_argument("--anchor-dev-docs", type=int, default=60,
                   help="s3: how many articles of the anchor's dev split choose epoch, temperature and threshold")
    f.add_argument("--drop-preface", action=argparse.BooleanOptionalAction, default=True,
                   help="s3: drop each document's first section, as Koshorek et al. do (decision 0011; default on)")
    f.add_argument("--drop-special-lines", action=argparse.BooleanOptionalAction, default=False,
                   help="s3: skip list, formula and code token lines, as their reader does (default off: still an "
                        "open choice of the authors, decision 0011)")
    f.add_argument("--like", help="a checkpoint dir whose question and window size this one inherits (the same "
                                  "question under every signal)")
    f.add_argument("--question", help="a QUESTIONS id; s0 without it chooses on --dev")
    f.add_argument("--scorer", choices=("question", "embedding", "jev"), default="question",
                   help="s0 only: 'embedding' is the reference encoder's embedding-similarity floor (needs --encoder-from); "
                        "'jev' is the closed zero-shot reference (needs --question or --like, and the key in --jev-key-env)")
    f.add_argument("--jev-model", default="jev-latest", help="--scorer jev: the model name asked for; the version that "
                                                              "answers is what the manifest pins")
    f.add_argument("--jev-key-env", default="TYPESAFE_API_KEY", help="--scorer jev: the variable holding the API key")
    f.add_argument("--jev-cache", default="runs/cache/jev.sqlite3", help="--scorer jev: every answer is cached here")
    f.add_argument("--jev-workers", type=int, default=8, help="--scorer jev: concurrent requests")
    f.add_argument("--window-size", type=int, default=2)
    f.add_argument("--max-docs", type=int, help="train on the first N documents (the data curve)")
    f.add_argument("--seed", type=int, default=20260915)
    f.add_argument("--epochs", type=int, default=3)
    f.add_argument("--min-steps", type=int, default=0, help="raise epochs so tiny sets still get this many steps")
    f.add_argument("--lr", type=float, default=2e-4)
    f.add_argument("--head-lr", type=float, default=1e-4)
    f.add_argument("--batch-size", type=int, default=16)
    f.add_argument("--micro-batch", type=int, help="accumulate each batch's gradient over pieces of this size, for a "
                                                   "batch that does not fit in memory; same update, up to dropout")
    _laya_args(f)

    e = act.add_parser("eval")
    e.add_argument("--model", required=True); e.add_argument("--report", required=True)
    src = e.add_mutually_exclusive_group(required=True)
    src.add_argument("--corpus", help="a synthetic corpus, scored against the oracle")
    src.add_argument("--anchor", help="an anchor (wiki50, wiki727k, choi), scored against its own headings")
    e.add_argument("--anchor-split", help="wiki727k: the release's own split to score on (train, dev or test)")
    e.add_argument("--anchor-limit", type=int, default=None,
                   help="score a seeded uniform sample of this many articles (default: all of them)")
    e.add_argument("--sample-seed", type=int, default=20260915)
    e.add_argument("--save-scores", action="store_true",
                   help="keep each article's margins and labels in the report, for `satellite compare`")
    e.add_argument("--drop-preface", action=argparse.BooleanOptionalAction, default=True,
                   help="anchor: drop each document's first section (default on: the reading of Koshorek's Table 2)")
    e.add_argument("--drop-special-lines", action=argparse.BooleanOptionalAction, default=True,
                   help="anchor: skip list, formula and code token lines (default on: the reading of Table 2)")

    cp = act.add_parser("compare", help="paired bootstrap over articles between two eval reports (--save-scores)")
    cp.add_argument("--a", required=True)
    cp.add_argument("--b", required=True)
    cp.add_argument("--metric", default="auroc", choices=("auroc", "pk_pooled", "f1"))
    cp.add_argument("--n-boot", type=int, default=2000)
    cp.add_argument("--seed", type=int, default=20260915)

    lb = act.add_parser("label")
    lb.add_argument("--model", required=True)
    lb.add_argument("--out", required=True)
    lsrc = lb.add_mutually_exclusive_group(required=True)
    lsrc.add_argument("--corpus", help="a synthetic corpus whose text the teacher labels")
    lsrc.add_argument("--anchor", help="an anchor whose text the teacher labels, ignoring its own headings")
    lb.add_argument("--anchor-split", help="wiki727k: the split to draw the articles from (train)")
    lb.add_argument("--anchor-limit", type=int, default=128, help="how many articles, drawn with --sample-seed")
    lb.add_argument("--sample-seed", type=int, default=7)
    lb.add_argument("--drop-preface", action=argparse.BooleanOptionalAction, default=True)
    lb.add_argument("--drop-special-lines", action=argparse.BooleanOptionalAction, default=False)

    c = act.add_parser("curve")
    c.add_argument("--signal", default="s1", choices=("s1", "s2"))
    c.add_argument("--like", required=True); c.add_argument("--train", required=True)
    c.add_argument("--dev", required=True); c.add_argument("--eval", required=True)
    c.add_argument("--labels"); c.add_argument("--sizes", default="1,2,4,8,16,32,64,128")
    c.add_argument("--out", required=True); c.add_argument("--report", required=True)
    c.add_argument("--seed", type=int, default=20260915); c.add_argument("--epochs", type=int, default=3)
    c.add_argument("--min-steps", type=int, default=100)
    c.add_argument("--batch-size", type=int, default=16)
    _laya_args(c)


def _laya_args(p) -> None:
    p.add_argument("--laya-dir", help="the `multilingual/` folder of the pinned Laya revision "
                                      "(default: AI_LIBRARIAN_LAYA_DIR, then the hub cache)")
    p.add_argument("--allow-download", "--download-laya", dest="download_laya", action="store_true",
                   help="allow fetching from the hub: the pinned Laya checkpoint (about 680 MB) and, with "
                        "--encoder-from, a hub id; without it a run reads only what is already on disk")
    p.add_argument("--encoder-from", help="the mmBERT-base reference: another encoder under the same head/loss")
    p.add_argument("--encoder-revision", help="its hub revision (a full commit hash); recorded in the manifest")


def _corpus_data(corpus: str | Path, what: str) -> dict:
    """Provenance of a corpus that never carries a machine path: its name and its own manifest."""
    d = {"source": what, "corpus": Path(corpus).name}
    mf = Path(corpus) / "manifest.json"
    if mf.is_file():
        m = json.loads(mf.read_text(encoding="utf-8"))
        d.update({k: m[k] for k in ("seed", "n", "writer", "language", "density", "pages") if k in m})
    return d


def _fit(a: argparse.Namespace) -> int:
    from .dataset import load_corpus_documents
    from .train import anchor_provenance, anchor_windows, fit_signal, labelled_windows, sample_documents

    question, window_size = a.question, a.window_size
    if a.like:
        like = TrainingManifest.read(a.like)
        question, window_size = like.question, like.window_size
    dev_docs = load_corpus_documents(a.dev)
    dev = labelled_windows(dev_docs, window_size)
    data = {"dev": _corpus_data(a.dev, "oracle labels")}
    train = None
    if a.signal == "s2" and a.anchor:
        if not a.labels:
            print("s2 needs --labels (a teacher's labels file)", file=sys.stderr)
            return 2
        from ..eval.anchors import ANCHORS, KOSHOREK_MAX_LEVEL, load_anchor

        reading = {"max_level": KOSHOREK_MAX_LEVEL, "drop_preface": a.drop_preface,
                   "drop_special_lines": a.drop_special_lines}
        language = ANCHORS[a.anchor].language
        labels = json.loads(Path(a.labels).read_text(encoding="utf-8"))
        # the articles the teacher labelled, and only those: their own headings are never read as labels
        train_docs = [d for d in load_anchor(a.anchor, "segmentation", split="train", **reading) if d.doc_id in labels]
        train_docs = train_docs[:a.max_docs]
        dev_docs = sample_documents(load_anchor(a.anchor, "segmentation", split="dev", **reading), a.anchor_dev_docs, a.seed)
        train = anchor_windows(train_docs, window_size, language, labels)
        dev = anchor_windows(dev_docs, window_size, language)
        data = {"dev": {"source": f"dev split of {a.anchor}", "documents": len(dev_docs), "reading": reading,
                        "sampling_seed": a.seed},
                "train": {"source": f"teacher labels ({Path(a.labels).name}) over the text of the train split of {a.anchor}; "
                                    f"its headings are not used", "documents": len(train_docs), "reading": reading},
                "release": anchor_provenance(a.anchor)}
    elif a.signal in ("s1", "s2"):
        if not a.train:
            print(f"{a.signal} needs --train", file=sys.stderr)
            return 2
        docs = load_corpus_documents(a.train)[:a.max_docs]
        labels = None
        if a.signal == "s2":
            if not a.labels:
                print("s2 needs --labels (a teacher's labels file)", file=sys.stderr)
                return 2
            labels = json.loads(Path(a.labels).read_text(encoding="utf-8"))
        train = labelled_windows(docs, window_size, labels)
        data["train"] = {**_corpus_data(a.train, "oracle labels" if labels is None else f"teacher labels: {Path(a.labels).name}"),
                         "documents": len(docs)}
    elif a.signal == "s3":
        if not a.anchor:
            print("s3 needs --anchor", file=sys.stderr)
            return 2
        from ..eval.anchors import ANCHORS, KOSHOREK_MAX_LEVEL, load_anchor

        reading = {"max_level": KOSHOREK_MAX_LEVEL, "drop_preface": a.drop_preface,
                   "drop_special_lines": a.drop_special_lines}
        language = ANCHORS[a.anchor].language
        if a.anchor == "wiki727k":
            # the release's own split: train on `train`, choose on `dev`; `test` is never read here
            train_docs = sample_documents(load_anchor(a.anchor, "segmentation", split="train", **reading),
                                          a.anchor_limit, a.seed)[:a.max_docs]
            dev_docs = sample_documents(load_anchor(a.anchor, "segmentation", split="dev", **reading),
                                        a.anchor_dev_docs, a.seed)
            where = {"train": "train split", "dev": "dev split"}
        else:                                   # an anchor with no split of its own: hold out the last 10%
            docs = sample_documents(load_anchor(a.anchor, "segmentation", **reading), a.anchor_limit, a.seed)
            cut = max(1, int(len(docs) * 0.9))
            train_docs, dev_docs = docs[:cut][:a.max_docs], docs[cut:]
            where = {"train": "first 90%", "dev": "held-out 10%"}
        train = anchor_windows(train_docs, window_size, language)
        dev = anchor_windows(dev_docs, window_size, language)
        # the reading and the sample are part of the signal: they go in the manifest, next to the data they shaped
        provenance = anchor_provenance(a.anchor)
        data = {"dev": {"source": f"{where['dev']} of {a.anchor}", "documents": len(dev_docs), "reading": reading,
                        "sampling_seed": a.seed},
                "train": {"source": f"header boundaries, {where['train']} of {a.anchor}", "documents": len(train_docs),
                          "reading": reading, "sampling_seed": a.seed},
                "release": provenance}
    fit_signal(a.signal, a.out, dev, train=train, data=data, question=question, window_size=window_size,
               seed=a.seed, epochs=a.epochs, lr=a.lr, head_lr=a.head_lr, batch_size=a.batch_size,
               min_steps=a.min_steps, checkpoint=a.laya_dir, download=a.download_laya, encoder_from=a.encoder_from,
               encoder_revision=a.encoder_revision, scorer=a.scorer, micro_batch=a.micro_batch,
               jev={"model": a.jev_model, "key_env": a.jev_key_env, "cache": a.jev_cache, "workers": a.jev_workers})
    return 0


def _eval(a: argparse.Namespace) -> int:
    from .dataset import load_corpus_documents
    from .evaluation import evaluate, evaluate_segmented
    from .satellite import load_satellite
    from .train import write_json

    satellite = load_satellite(a.model)
    if a.anchor:
        from ..eval.anchors import KOSHOREK_MAX_LEVEL, load_anchor

        # Koshorek's reading (heading level, preface, special lines) exists only for the Wikipedia releases; Choi
        # and QASPER have none of it, so their report says no reading was applied. QASPER's unit is the paragraph.
        wikipedia = a.anchor in ("wiki727k", "wiki50")
        reading = ({"max_level": KOSHOREK_MAX_LEVEL, "drop_preface": a.drop_preface,
                    "drop_special_lines": a.drop_special_lines} if wikipedia else {})
        from .train import anchor_provenance, sample_documents

        everything = load_anchor(a.anchor, "segmentation", split=a.anchor_split, **reading)
        docs = sample_documents(everything, a.anchor_limit, a.sample_seed)
        report = evaluate_segmented(satellite, docs, anchor=a.anchor, unit="paragraph" if a.anchor == "qasper" else "sentence",
                                    reading=reading or None, keep_scores=a.save_scores)
        report["corpus"] = a.anchor
        report["sample"] = {"split": a.anchor_split, "articles_available": len(everything), "articles_scored": len(docs),
                            "seed": a.sample_seed if len(docs) < len(everything) else None,
                            "release": anchor_provenance(a.anchor)}
    else:
        report = evaluate(satellite, load_corpus_documents(a.corpus), keep_scores=a.save_scores)
        report["corpus"] = Path(a.corpus).name
    report["manifest"] = satellite.manifest.__dict__
    write_json(a.report, report)
    print(json.dumps({k: report[k] for k in ("segmenter", "pk", "pk_pooled", "window_diff", "precision", "recall", "f1", "auroc")}
                     | {"ece": report["calibration"]["ece"]}))
    return 0


def _compare(a: argparse.Namespace) -> int:
    from .compare import compare

    reports = [json.loads(Path(p).read_text(encoding="utf-8")) for p in (a.a, a.b)]
    print(json.dumps(compare(reports[0], reports[1], a.metric, a.n_boot, a.seed)))
    return 0


def _label(a: argparse.Namespace) -> int:
    from .dataset import load_corpus_documents
    from .jev import is_jev
    from .satellite import load_satellite
    from .train import sample_documents, teacher_anchor_labels, teacher_labels, write_json

    teacher = load_satellite(a.model)
    if getattr(teacher, "manifest", None) is not None and is_jev(teacher.manifest):
        # The provider's customer agreement (2.3 b) bars using the service or its output to distil or to train a
        # model to imitate it, and labels for S2 are exactly that.
        print("a Jev checkpoint cannot be a teacher: its terms forbid training on its output (decision 0014)",
              file=sys.stderr)
        return 2
    if a.anchor:
        from ..eval.anchors import KOSHOREK_MAX_LEVEL, load_anchor

        reading = {"max_level": KOSHOREK_MAX_LEVEL, "drop_preface": a.drop_preface,
                   "drop_special_lines": a.drop_special_lines}
        docs = sample_documents(load_anchor(a.anchor, "segmentation", split=a.anchor_split, **reading),
                                a.anchor_limit, a.sample_seed)
        labels = teacher_anchor_labels(teacher, docs)
    else:
        labels = teacher_labels(teacher, load_corpus_documents(a.corpus))
    write_json(a.out, labels)
    print(f"{len(labels)} documents, {sum(sum(v) for v in labels.values())} boundaries -> {Path(a.out).name}")
    return 0


def _curve(a: argparse.Namespace) -> int:
    from .dataset import load_corpus_documents
    from .evaluation import evaluate
    from .satellite import load_satellite
    from .train import anchor_windows, fit_signal, labelled_windows, write_json  # noqa: F401

    like = TrainingManifest.read(a.like)
    dev_docs = load_corpus_documents(a.dev)
    eval_docs = load_corpus_documents(a.eval)
    train_docs = load_corpus_documents(a.train)
    labels = json.loads(Path(a.labels).read_text(encoding="utf-8")) if a.labels else None
    dev = labelled_windows(dev_docs, like.window_size)
    rows = []
    for n in [int(x) for x in a.sizes.split(",")]:
        docs = train_docs[:n]
        out = Path(a.out) / f"{a.signal}_n{n:03d}"
        m = fit_signal(a.signal, out, dev, train=labelled_windows(docs, like.window_size, labels),
                       data={"train": {**_corpus_data(a.train, "curve"), "documents": len(docs)}},
                       question=like.question, window_size=like.window_size, seed=a.seed, epochs=a.epochs,
                       min_steps=a.min_steps, batch_size=a.batch_size, checkpoint=a.laya_dir,
                       download=a.download_laya, encoder_from=a.encoder_from, encoder_revision=a.encoder_revision)
        r = evaluate(load_satellite(out), eval_docs)
        rows.append({"documents": n, "windows": m.data["train_windows"], "epochs": m.hyper["epochs"],
                     "dev_ece": m.calibration["dev_ece"], **{k: r[k] for k in ("pk", "window_diff", "precision", "recall", "f1", "auroc")},
                     "ece": r["calibration"]["ece"], "wall_seconds": m.compute.get("wall_seconds")})
        print(json.dumps(rows[-1]))
        write_json(a.report, {"signal": a.signal, "eval_corpus": Path(a.eval).name, "rows": rows})
    return 0


def run(a: argparse.Namespace) -> int:
    return {"fit": _fit, "eval": _eval, "compare": _compare, "label": _label, "curve": _curve}[a.action](a)
