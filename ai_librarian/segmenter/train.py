"""Fitting the satellite under a signal: S0 (no training), S1, S2, S3.

The four signals share everything but the data: the same `LayaBoundaryModel`, the same question,
the same LoRA + head, the same loss, and the same post-training calibration. What `fit_signal`
takes per signal is only where the labelled windows come from:

  s0  none: the untuned model, the question chosen on the development corpus
  s1  the exact skeleton labels of a synthetic corpus (`experiment.oracle.boundary_labels`)
  s2  a teacher's labels over text, read from a file (`{doc_id: [0/1, ...]}`, one per boundary)
  s3  the header boundaries of a human-written anchor (`eval.anchors.SegmentedDocument`)

After any of them the temperature and the threshold are fitted on the DEVELOPMENT windows (never
on the corpus a score is reported on), and the manifest records what was done.
"""

from __future__ import annotations

import json
import random
import time
from pathlib import Path
from typing import Callable, Sequence

from ..eval.anchors import SegmentedDocument
from ..eval.calibration import auroc, best_f1_threshold, binary_ece, fit_temperature, nll, probabilities
from ..experiment.synthetic import Document
from .dataset import extract_boundary_samples, extract_segmented_samples, sentence_windows
from .manifest import TrainingManifest
from .questions import EMBEDDING_QUESTION, QUESTIONS

Labelled = list  # [(Window, 0/1)]

# `fit_signal` is the only function here that needs torch; the window assembly, the calibration and
# the question selection take any object with `margins` / `question`, so they are tested without it.


def labelled_windows(docs: Sequence[Document], window_size: int,
                     labels: dict[str, list[int]] | None = None) -> Labelled:
    """(window, label) per candidate boundary. Labels are the oracle's unless a teacher's are given."""
    out: Labelled = []
    if labels is not None:
        missing = [d.skeleton.doc_id for d in docs if d.skeleton.doc_id not in labels]
        if missing:       # the same refusal `anchor_windows` makes, instead of a bare KeyError on the first one
            raise ValueError(f"the teacher labelled no boundaries for {len(missing)} document(s): {missing}")
    for doc in docs:
        if labels is None:
            out.extend(((s.left_sentences, s.right_sentences), s.label)
                       for s in extract_boundary_samples(doc, window_size))
        else:
            ys = labels[doc.skeleton.doc_id]
            wins = list(sentence_windows(doc.sentences, window_size))
            if len(ys) != len(wins):
                raise ValueError(f"{doc.skeleton.doc_id}: {len(wins)} boundaries, teacher gave {len(ys)}")
            out.extend(zip(wins, ys))
    return out


def sample_documents(docs: Sequence, n: int | None, seed: int) -> list:
    """`n` documents drawn uniformly and reproducibly: shuffled by `seed` and cut, so a smaller `n` is
    always a prefix of a larger one (the data curve nests) and no path order, which here follows article
    ids, decides which articles are read. `n=None` keeps them all, in the order given."""
    docs = list(docs)
    if n is None or n >= len(docs):
        return docs
    order = list(range(len(docs)))
    random.Random(seed).shuffle(order)
    return [docs[i] for i in order[:n]]


def anchor_provenance(name: str) -> dict:
    """What a sampled anchor on disk was made from: `SUBSET.json` (source hash, strides, counts) when the
    release was unpacked with `scripts/koshorek_subset.py`, so a manifest can name the exact sample."""
    from ..eval.anchors import ANCHORS_DIR

    path = ANCHORS_DIR / name / "SUBSET.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}


def anchor_windows(docs: Sequence[SegmentedDocument], window_size: int, language: str,
                   labels: dict[str, list[int]] | None = None) -> Labelled:
    """(window, label) per candidate boundary of anchor documents. With `labels` (a teacher's, by document
    id) the anchor's own headings are NOT used: the text is treated as unlabeled, which is S2 over human text."""
    if labels is not None:
        missing = [d.doc_id for d in docs if d.doc_id not in labels]
        if missing:
            raise ValueError(f"the teacher labelled no boundaries for {len(missing)} document(s): {missing}")
    out: Labelled = []
    for d in docs:
        if labels is not None:
            ys = labels[d.doc_id]
            if len(ys) != len(d.units) - 1:
                raise ValueError(f"{d.doc_id}: {len(d.units) - 1} boundaries, the teacher gave {len(ys)}")
            d = SegmentedDocument(d.doc_id, d.units, tuple(ys))
        out.extend(((s.left_sentences, s.right_sentences), s.label)
                   for s in extract_segmented_samples(d, window_size, language))
    return out


def _require_both_classes(dev: Labelled, what: str) -> None:
    """Everything chosen on the development windows needs a boundary and a non-boundary among them. With
    one class the AUROC is NaN (so `max` would pick the first question by accident), the temperature
    stays at 1.0 and the threshold at 1.0 (so the satellite would never cut): all of it silent."""
    labels = {1 if y else 0 for _, y in dev}
    if labels != {0, 1}:
        have = "no boundary" if labels == {0} else "only boundaries" if labels == {1} else "no window"
        raise ValueError(f"cannot choose {what} on a development set with {have}; use a corpus of density "
                         "'dense' or 'mixed' so it has both")


def select_question(model, dev: Labelled, candidates: Sequence[str] | None = None,
                    log: Callable[[str], None] = print) -> tuple[str, dict[str, float]]:
    """S0's one degree of freedom: which wording of the question to ask. Ranked by AUROC on the
    development windows; the winner is fixed for every signal afterwards."""
    _require_both_classes(dev, "the question")
    windows = [w for w, _ in dev]
    labels = [y for _, y in dev]
    scores: dict[str, float] = {}
    for qid in (candidates or list(QUESTIONS)):
        model.question = QUESTIONS[qid]
        scores[qid] = round(auroc(model.margins(windows), labels), 4)
        log(f"  {qid}: dev AUROC {scores[qid]}")
    return max(scores, key=scores.get), scores


def calibrate(model, dev: Labelled) -> dict:
    """Temperature, then the F1-optimal threshold on the calibrated probability, both on dev."""
    _require_both_classes(dev, "the temperature and the threshold")
    windows = [w for w, _ in dev]
    labels = [y for _, y in dev]
    margins = model.margins(windows)
    temperature = fit_temperature(margins, labels)
    probs = probabilities(margins, temperature)
    raw = probabilities(margins, 1.0)
    return {"temperature": round(temperature, 4), "threshold": round(best_f1_threshold(probs, labels), 4),
            "calibration": {"dev_ece_uncalibrated": round(binary_ece(raw, labels), 4),
                            "dev_ece": round(binary_ece(probs, labels), 4),
                            "dev_nll_uncalibrated": round(nll(raw, labels), 4), "dev_nll": round(nll(probs, labels), 4),
                            "dev_auroc": round(auroc(margins, labels), 4)}}


def fit_signal(signal: str, out_dir: Path | str, dev: Labelled, *, train: Labelled | None = None,
               data: dict | None = None, question: str | None = None, window_size: int = 2, seed: int = 20260915,
               epochs: int = 3, lr: float = 2e-4, head_lr: float = 1e-4, batch_size: int = 16,
               lora: dict | None = None, min_steps: int = 0, checkpoint: str | None = None,
               device: str | None = None, download: bool = False, encoder_from: str | None = None,
               encoder_revision: str | None = None, scorer: str = "question", micro_batch: int | None = None,
               jev: dict | None = None, log: Callable[[str], None] = print) -> TrainingManifest:
    """Fit one signal and write `<out_dir>/manifest.json` (+ `trained.safetensors` unless s0).

    `scorer="embedding"` is S0 of the mmBERT reference: embedding similarity between the two sides of a
    boundary, no question and no training; only the temperature and the threshold are fitted."""
    if signal not in ("s0", "s1", "s2", "s3"):
        raise ValueError(f"unknown signal {signal}")
    if signal != "s0" and not train:
        raise ValueError(f"{signal} needs training windows")
    if scorer == "jev":                                   # no torch: Jev is an API, and nothing is trained
        return _fit_jev(signal, out_dir, dev, question=question, window_size=window_size, seed=seed, data=data,
                        options=jev or {}, log=log)
    from .laya import EmbeddingBoundaryModel, LayaBoundaryModel, compute_info      # torch is only needed to fit

    t0 = time.time()
    if scorer == "embedding":
        if signal != "s0" or not encoder_from:
            raise ValueError("the embedding scorer is S0 of a reference encoder: it needs --signal s0 and --encoder-from")
        emb = EmbeddingBoundaryModel.base(encoder_from, encoder_revision, checkpoint=checkpoint, device=device,
                                          download=download)
        fitted = calibrate(emb, dev)
        manifest = TrainingManifest(
            signal="s0", backbone=emb.backbone, revision=emb.revision, question=EMBEDDING_QUESTION,
            window_size=window_size, seed=seed,
            data={**(data or {}), "dev_windows": len(dev), "dev_boundaries": sum(y for _, y in dev)},
            hyper={"scorer": "mean-pooled encoder embeddings; margin = -cosine(left, right); no training",
                   "max_len": emb.max_len},
            compute=compute_info(emb.device, time.time() - t0), threshold=fitted["threshold"],
            temperature=fitted["temperature"], calibration=fitted["calibration"], trained_weights=None)
        manifest.write(out_dir)
        log(f"s0 (embedding similarity, {emb.backbone}): threshold {manifest.threshold}, T {manifest.temperature}, "
            f"dev AUROC {fitted['calibration']['dev_auroc']}")
        return manifest
    model = LayaBoundaryModel.base(question or "noul_new_en", checkpoint=checkpoint, device=device,
                                   download=download, encoder_from=encoder_from, encoder_revision=encoder_revision,
                                   seed=seed)
    selection = None
    if signal == "s0" and question is None:
        log("choosing the question on the development windows")
        qid, selection = select_question(model, dev, log=log)
        model.question = QUESTIONS[qid]
    hyper: dict = {"question_selection": selection} if selection else {}
    weights = None
    if signal != "s0":
        lora = lora or {"r": 16, "alpha": 32.0, "dropout": 0.05}
        per_epoch = -(-len(train) // batch_size)
        if min_steps:
            epochs = max(epochs, min(30, -(-min_steps // per_epoch)))
        log(f"fitting {signal}: {len(train)} windows, {epochs} epochs, batch {batch_size}")
        run = model.fit(train, dev, epochs=epochs, lr=lr, head_lr=head_lr, batch_size=batch_size,
                        seed=seed, lora=lora, micro_batch=micro_batch, log=log)
        weights = model.save_trained(out_dir)
        hyper.update({"lora": lora, "epochs": epochs, "lr": lr, "head_lr": head_lr, "batch_size": batch_size,
                      "micro_batch": micro_batch, "optimizer": "AdamW, linear warmup then decay, weight decay 0.01, grad clip 1.0",
                      "steps": run["steps"], "history": run["history"], "best_dev_loss": run["best_dev_loss"]})
    fitted = calibrate(model, dev)
    manifest = TrainingManifest(
        signal=signal, backbone=model.backbone, revision=model.revision, question=model.question.id,
        window_size=window_size, seed=seed,
        data={**(data or {}), "dev_windows": len(dev), "dev_boundaries": sum(y for _, y in dev),
              **({"train_windows": len(train), "train_boundaries": sum(y for _, y in train)} if train else {})},
        hyper=hyper, compute=compute_info(model.device, time.time() - t0),
        threshold=fitted["threshold"], temperature=fitted["temperature"], calibration=fitted["calibration"],
        trained_weights=weights)
    manifest.write(out_dir)
    log(f"{signal}: question {manifest.question}, threshold {manifest.threshold}, T {manifest.temperature}, "
        f"dev ECE {fitted['calibration']['dev_ece_uncalibrated']} -> {fitted['calibration']['dev_ece']}")
    return manifest


def _fit_jev(signal: str, out_dir: Path | str, dev: Labelled, *, question: str | None, window_size: int, seed: int,
             data: dict | None, options: dict, log: Callable[[str], None]) -> TrainingManifest:
    """Jev zero-shot, the closed reference of decision 0007: the same question as S0 over the same windows, and only
    the temperature and the threshold fitted on the development corpus, like every other signal."""
    from .jev import JevBoundaryModel

    if signal != "s0":
        raise ValueError("Jev is the zero-shot reference: it is S0's counterpart, and nothing is trained on it")
    if not question:
        raise ValueError("Jev is asked S0's question: pass --question <id> or --like <the S0 checkpoint>")
    if question not in QUESTIONS:
        raise ValueError(f"unknown question {question}; have {sorted(QUESTIONS)}")
    t0 = time.time()
    model = JevBoundaryModel(QUESTIONS[question], **options)
    fitted = calibrate(model, dev)
    manifest = TrainingManifest(
        signal="s0", backbone=model.backbone, revision=model.revision, question=question, window_size=window_size,
        seed=seed, data={**(data or {}), "dev_windows": len(dev), "dev_boundaries": sum(y for _, y in dev)},
        hyper={"scorer": "Jev zero-shot (closed reference); no training, only the temperature and the threshold are fitted",
               "requested_model": model.requested_model, "served_by": sorted(model.served_by)},
        compute={"device": "api", "wall_seconds": round(time.time() - t0, 1)}, threshold=fitted["threshold"],
        temperature=fitted["temperature"], calibration=fitted["calibration"], trained_weights=None)
    manifest.write(out_dir)
    log(f"jev ({manifest.revision}): question {question}, threshold {manifest.threshold}, T {manifest.temperature}, "
        f"dev AUROC {fitted['calibration']['dev_auroc']}")
    return manifest


def teacher_labels(segmenter, docs: Sequence[Document]) -> dict[str, list[int]]:
    """Hard labels from a teacher satellite over text, the S2 signal: `{doc_id: [0/1 per boundary]}`."""
    return {d.skeleton.doc_id: segmenter.predict_boundaries(d.sentences) for d in docs}


def teacher_anchor_labels(segmenter, docs: Sequence[SegmentedDocument]) -> dict[str, list[int]]:
    """The same for anchor documents: the teacher's decision at every boundary, from the text alone."""
    return {d.doc_id: segmenter.predict_boundaries(list(d.units)) for d in docs}


def write_json(path: Path | str, obj) -> None:
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    Path(path).write_text(json.dumps(obj, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
