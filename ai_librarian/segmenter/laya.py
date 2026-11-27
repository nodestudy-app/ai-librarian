"""The satellite's model: `laya-multilingual` asked one typed question per sentence boundary.

Decision 0007 puts the same weights, the same head and the same loss under S0, S1, S2 and S3, so
everything that differs between signals is data. This module is the "same" part: it loads the
checkpoint pinned by revision, renders a boundary window into Laya's question format, scores it
(`margins`), and fine-tunes it (`fit`) with LoRA on the encoder plus the decision head. S0 is
`margins` before any `fit`.

The model code (`DecisionModel`, `build_sequence`) follows the reference implementation shipped
with the checkpoint (`rl_common.py`, Apache-2.0, convaiinnovations/laya) so the state dict loads
strictly and the inputs are the ones the model was trained on; `tests/` check its
behaviour against the reference `RLAgent`. Nothing is imported from the hub repository at run time.

Needs torch and transformers (optional dependencies, `pip install -e ".[satellite]"`); the rest of
the package does not.
"""

from __future__ import annotations

import json
import math
import os
import random
import time
from pathlib import Path
from typing import Callable, Sequence

import torch
import torch.nn as nn
import torch.nn.functional as F

from .manifest import TrainingManifest
from .questions import BOUNDARY_MARK, EMBEDDING_QUESTION, QUESTIONS, Question, Window, render_state  # noqa: F401

LAYA_REPO = "convaiinnovations/laya"
LAYA_SUBFOLDER = "multilingual"
LAYA_REVISION = "55cf4c4ebb4ebe31b2550e8bdf3bd21b99753851"
LAYA_BACKBONE = f"{LAYA_REPO}:{LAYA_SUBFOLDER}"
LAYA_DIR_ENV = "AI_LIBRARIAN_LAYA_DIR"
TRAINED_FILE = "trained.safetensors"

QTYPES = {"choice": 0, "score": 1, "noul": 2}


# ----------------------------------------------------------------------------- the question
# (Question, QUESTIONS and render_state live in questions.py so the wording registry needs no torch)


def build_sequence(tok, state: str, question: Question, max_len: int, head_max_len: int) -> tuple[list[int], list[int]]:
    """[CLS] <type> question: instructions [SEP] [MASK] opt0 [MASK] opt1 [SEP] state [SEP], the
    reference layout; returns the ids and the position of each option's [MASK] marker."""
    mask_tok = tok.mask_token
    opts = question.options()
    ins = question.instructions.replace(mask_tok, " ")
    head_ids = tok(f"{question.qtype} question: {ins}", add_special_tokens=False)["input_ids"]
    opt_ids = [[tok.mask_token_id] + tok(" " + o.replace(mask_tok, " "), add_special_tokens=False)["input_ids"][:48]
               for o in opts]
    opt_budget = head_max_len - sum(len(o) for o in opt_ids)
    if opt_budget < 16:
        per = max(4, (head_max_len - 16) // max(1, len(opt_ids)))
        opt_ids = [o[:per] for o in opt_ids]
        opt_budget = head_max_len - sum(len(o) for o in opt_ids)
    head_ids = head_ids[:max(8, opt_budget)]
    ids = [tok.cls_token_id] + head_ids + [tok.sep_token_id]
    markers = []
    for o in opt_ids:
        markers.append(len(ids))
        ids.extend(o)
    ids.append(tok.sep_token_id)
    room = max(0, max_len - len(ids) - 1)
    st = tok(state.replace(mask_tok, " "), add_special_tokens=False)["input_ids"][:room]
    ids = ids + st + [tok.sep_token_id]
    return ids[:max_len], [m for m in markers if m < max_len]


# ----------------------------------------------------------------------------- the network
class DecisionModel(nn.Module):
    """Pretrained bidirectional encoder + a decision head: each option has a [MASK] marker, the head
    scores the markers, a softmax over the question's options is the answer. Parameter names match
    the reference checkpoint's state dict."""

    def __init__(self, encoder: nn.Module, head_layers: int = 2, n_act: int = 2, dropout: float = 0.1):
        super().__init__()
        self.encoder = encoder
        d = encoder.config.hidden_size
        layer = nn.TransformerEncoderLayer(d, max(1, d // 64), 4 * d, dropout, batch_first=True, norm_first=True)
        self.head = nn.TransformerEncoder(layer, head_layers, enable_nested_tensor=False) if head_layers > 0 else None
        self.type_emb = nn.Embedding(3, d)
        self.scorer = nn.Sequential(nn.LayerNorm(d), nn.Linear(d, d), nn.GELU(), nn.Linear(d, 1))
        self.act_head = nn.Sequential(nn.Linear(d + 4, 256), nn.GELU(), nn.Linear(256, n_act))
        self.register_buffer("temperature", torch.ones(3))

    def forward(self, input_ids, attention_mask, marker_pos, marker_mask, qtype):
        h = self.encoder(input_ids=input_ids, attention_mask=attention_mask).last_hidden_state
        h = h + self.type_emb(qtype)[:, None, :]
        if self.head is not None:
            pad = ~attention_mask.bool()
            for layer in self.head.layers:
                h = layer(h, src_key_padding_mask=pad)
        idx = marker_pos.clamp(min=0)[:, :, None].expand(-1, -1, h.size(-1))
        logits = self.scorer(torch.gather(h, 1, idx)).squeeze(-1).float()
        return logits.masked_fill(~marker_mask, -1e4)


class LoRALinear(nn.Module):
    """W x + (alpha / r) B A x, the base weight frozen. B starts at zero, so a fresh adapter
    changes nothing until it is trained."""

    def __init__(self, base: nn.Linear, r: int, alpha: float, dropout: float):
        super().__init__()
        self.base = base
        self.scale = alpha / r
        self.A = nn.Parameter(torch.empty(r, base.in_features, device=base.weight.device))
        self.B = nn.Parameter(torch.zeros(base.out_features, r, device=base.weight.device))
        nn.init.kaiming_uniform_(self.A, a=math.sqrt(5))
        self.drop = nn.Dropout(dropout)
        base.weight.requires_grad_(False)
        if base.bias is not None:
            base.bias.requires_grad_(False)

    def forward(self, x):
        return self.base(x) + (self.drop(x) @ self.A.t().to(x.dtype) @ self.B.t().to(x.dtype)) * self.scale


LORA_TARGETS = ("attn.Wqkv", "attn.Wo", "mlp.Wi", "mlp.Wo")


def attach_lora(encoder: nn.Module, r: int, alpha: float, dropout: float) -> int:
    """Wrap every attention and MLP projection of the encoder; returns how many were wrapped."""
    targets = [(name, m) for name, m in encoder.named_modules()
               if isinstance(m, nn.Linear) and name.endswith(LORA_TARGETS)]
    for name, m in targets:
        parent = encoder.get_submodule(name.rsplit(".", 1)[0])
        setattr(parent, name.rsplit(".", 1)[1], LoRALinear(m, r, alpha, dropout))
    return len(targets)


# ----------------------------------------------------------------------------- loading
def resolve_checkpoint(directory: str | Path | None = None, download: bool = False) -> Path:
    """The `multilingual/` folder of the pinned Laya revision: an explicit directory, else
    `AI_LIBRARIAN_LAYA_DIR`, else the hub cache. Downloads only when `download=True` (about 680 MB),
    never as a side effect of a run."""
    given = directory or os.environ.get(LAYA_DIR_ENV)
    if given:
        return Path(given)
    from huggingface_hub import snapshot_download

    try:
        root = snapshot_download(LAYA_REPO, revision=LAYA_REVISION,
                                 allow_patterns=[f"{LAYA_SUBFOLDER}/*", f"{LAYA_SUBFOLDER}/**"],
                                 local_files_only=not download)
    except Exception as exc:
        raise FileNotFoundError(
            f"{LAYA_REPO}@{LAYA_REVISION[:8]} is not in the local hub cache; pass its `{LAYA_SUBFOLDER}/` "
            f"folder or set {LAYA_DIR_ENV}, or re-run with the download flag (about 680 MB)") from exc
    return Path(root) / LAYA_SUBFOLDER


def _pick_device(device: str | None) -> torch.device:
    return torch.device(device or ("cuda" if torch.cuda.is_available() else "cpu"))


def _amp_dtype(cfg: dict, device: torch.device) -> torch.dtype:
    if device.type == "cuda" and torch.cuda.get_device_capability(device)[0] < 8:
        return torch.float16
    return torch.bfloat16 if cfg.get("amp_dtype") == "bf16" else torch.float16


def _resolved_revision(encoder: nn.Module, asked: str | None, source: str) -> str:
    """The revision an encoder was actually loaded at: the one asked for, else the commit the cache resolved
    (a hub id), else "local" (a folder). A manifest never says "main": a hub id whose commit the cache did not
    record is refused, because "local" there would reload whatever the cache holds by default."""
    resolved = asked or getattr(encoder.config, "_commit_hash", None)
    if resolved:
        return resolved
    if Path(source).is_dir():
        return "local"
    raise ValueError(f"{source}: the cache did not record which commit was loaded; pass --encoder-revision")


def compute_info(device: torch.device, seconds: float) -> dict:
    info = {"device": device.type, "wall_seconds": round(seconds, 1), "torch": torch.__version__}
    if device.type == "cuda":
        info["gpu"] = torch.cuda.get_device_name(device)
        info["peak_gpu_gb"] = round(torch.cuda.max_memory_allocated(device) / 1e9, 2)
    return info


class LayaBoundaryModel:
    """`margins(windows)` scores; `fit(...)` fine-tunes. One instance is one (weights, question)."""

    def __init__(self, model: DecisionModel, tok, cfg: dict, question: Question, device: torch.device,
                 backbone: str = LAYA_BACKBONE, revision: str = LAYA_REVISION):
        self.model, self.tok, self.cfg = model, tok, cfg
        self.question, self.device = question, device
        self.backbone, self.revision = backbone, revision
        self.dtype = _amp_dtype(cfg, device)
        self.lora: dict | None = None

    # -- construction
    @classmethod
    def base(cls, question: str | Question = "noul_new_en", checkpoint: str | Path | None = None,
             device: str | None = None, download: bool = False, encoder_from: str | None = None,
             encoder_revision: str | None = None, seed: int = 0) -> "LayaBoundaryModel":
        """The untuned satellite (S0's weights). With `encoder_from` set to another hub id or folder
        (the mmBERT-base reference of decision 0007) the encoder is that model and the decision
        head starts from scratch, everything else identical. Nothing is fetched from the hub unless
        `download` is true: the Laya checkpoint and a hub-id encoder alike."""
        from safetensors.torch import load_file
        from transformers import AutoConfig, AutoModel, AutoTokenizer

        q = QUESTIONS[question] if isinstance(question, str) else question
        root = resolve_checkpoint(checkpoint, download)
        dev = _pick_device(device)
        cfg = json.loads((root / "rl_agent_config.json").read_text(encoding="utf-8"))
        tok = AutoTokenizer.from_pretrained(str(root / "tokenizer"))
        torch.manual_seed(seed)
        with torch.device(dev):
            if encoder_from is None:
                enc = AutoModel.from_config(AutoConfig.from_pretrained(str(root / "encoder")), attn_implementation="sdpa")
            else:
                # a hub id is fetched only when downloading was allowed, like the Laya checkpoint
                enc = AutoModel.from_pretrained(encoder_from, revision=encoder_revision, attn_implementation="sdpa",
                                                dtype=torch.float32, local_files_only=not download)
                if enc.config.vocab_size != len(tok):
                    raise ValueError(f"{encoder_from} has vocab {enc.config.vocab_size}, the tokenizer {len(tok)}")
            model = DecisionModel(enc, cfg["head_layers"], len(cfg["act_costs"]) + 1)
        if encoder_from is None:
            model.load_state_dict(load_file(str(root / "model.safetensors"), device=str(dev)), strict=True)
        model.to(dev).eval()
        model.encoder.config.reference_compile = False
        for p in model.parameters():
            p.requires_grad_(False)
        return cls(model, tok, cfg, q, dev,
                   backbone=LAYA_BACKBONE if encoder_from is None else encoder_from,
                   revision=LAYA_REVISION if encoder_from is None
                   else _resolved_revision(model.encoder, encoder_revision, encoder_from))

    @classmethod
    def load(cls, directory: str | Path, manifest: TrainingManifest, checkpoint: str | Path | None = None,
             device: str | None = None) -> "LayaBoundaryModel":
        """Rebuild what `satellite fit` saved: the base weights (by revision) plus the trained delta."""
        encoder_from = None if manifest.backbone == LAYA_BACKBONE else manifest.backbone
        if encoder_from is None and manifest.revision != LAYA_REVISION:
            raise ValueError(f"{directory} was trained on Laya revision {manifest.revision}, this code pins "
                             f"{LAYA_REVISION}; refusing to mix them")
        m = cls.base(manifest.question, checkpoint=checkpoint, device=device, encoder_from=encoder_from,
                     encoder_revision=manifest.revision if encoder_from and manifest.revision != "local" else None)
        if manifest.trained_weights:
            m.enable_lora(**manifest.hyper["lora"])
            m.load_trained(Path(directory) / manifest.trained_weights)
        return m

    def load_trained(self, path: str | Path) -> None:
        """Copy a saved delta into the trainable parameters. LoRA must already be enabled with the
        rank it was trained at; a delta that does not fit this model is refused, not partly loaded."""
        from safetensors.torch import load_file

        state = load_file(str(path), device=str(self.device))
        params = dict(self.model.named_parameters())
        names = {n for n, p in params.items() if p.requires_grad}
        if names != set(state) or any(params[n].shape != t.shape for n, t in state.items() if n in params):
            raise ValueError(f"{path} does not match this model's trainable parameters "
                             f"({len(names ^ set(state))} names differ, or a LoRA rank differs)")
        with torch.no_grad():
            for n, t in state.items():
                params[n].copy_(t)
        self.model.eval()

    # -- scoring
    def _item(self, window: Window) -> tuple[list[int], list[int]]:
        return self._item_of_state(render_state(window))

    def _item_of_state(self, state: str) -> tuple[list[int], list[int]]:
        ids, markers = build_sequence(self.tok, state, self.question, self.cfg["max_len"], self.cfg["head_max_len"])
        if len(markers) != 2:
            raise ValueError("the question's options do not fit in head_max_len")
        return ids, markers

    def _collate(self, items: Sequence[tuple[list[int], list[int]]]) -> tuple[torch.Tensor, ...]:
        n, longest = len(items), max(len(ids) for ids, _ in items)
        pad = self.tok.pad_token_id
        ids = torch.full((n, longest), pad, dtype=torch.long)
        att = torch.zeros((n, longest), dtype=torch.long)
        mpos = torch.zeros((n, 2), dtype=torch.long)
        for i, (seq, markers) in enumerate(items):
            ids[i, :len(seq)] = torch.tensor(seq)
            att[i, :len(seq)] = 1
            mpos[i] = torch.tensor(markers)
        mmask = torch.ones((n, 2), dtype=torch.bool)
        qtype = torch.full((n,), QTYPES[self.question.qtype], dtype=torch.long)
        return tuple(t.to(self.device) for t in (ids, att, mpos, mmask, qtype))

    def _logits(self, items) -> torch.Tensor:
        ids, att, mpos, mmask, qtype = self._collate(items)
        with torch.autocast(device_type=self.device.type, dtype=self.dtype, enabled=self.device.type == "cuda"):
            return self.model(ids, att, mpos, mmask, qtype)

    def _margin_from(self, logits: torch.Tensor) -> torch.Tensor:
        b = self.question.boundary_option
        return logits[:, b] - logits[:, 1 - b]

    def margins(self, windows: Sequence[Window], batch_size: int = 32) -> list[float]:
        return self._margins_of_items([self._item(w) for w in windows], batch_size)

    def margins_of_states(self, states: Sequence[str], batch_size: int = 32) -> list[float]:
        """The same margin over states that are not boundary windows: what the selector of arms B and F asks."""
        return self._margins_of_items([self._item_of_state(s) for s in states], batch_size)

    @torch.no_grad()
    def _margins_of_items(self, items: Sequence[tuple[list[int], list[int]]], batch_size: int) -> list[float]:
        self.model.eval()
        order = sorted(range(len(items)), key=lambda i: len(items[i][0]))
        out = [0.0] * len(items)
        for s in range(0, len(order), batch_size):
            idx = order[s:s + batch_size]
            m = self._margin_from(self._logits([items[i] for i in idx])).float().cpu().tolist()
            for i, v in zip(idx, m):
                out[i] = v
        return out

    # -- training
    def enable_lora(self, r: int = 16, alpha: float = 32.0, dropout: float = 0.05) -> None:
        """LoRA on the encoder's attention and MLP projections; the decision head, the type
        embedding and the scorer train in full. Everything else (the 256k-token embedding included)
        stays frozen, which is what fits a 322M model in a 6 GB card. Once, per model: wrapping the wrapped
        projections again would find no target and blame the module names."""
        if self.lora is not None:
            raise RuntimeError(f"LoRA is already enabled at {self.lora}; build a fresh model to change its rank")
        wrapped = attach_lora(self.model.encoder, r, alpha, dropout)
        if wrapped == 0:
            raise RuntimeError("no encoder projection matched the LoRA targets; the module names changed")
        for module in (self.model.head, self.model.type_emb, self.model.scorer):
            if module is not None:
                for p in module.parameters():
                    p.requires_grad_(True)
        self.lora = {"r": r, "alpha": alpha, "dropout": dropout}

    def trainable(self) -> dict[str, torch.nn.Parameter]:
        return {n: p for n, p in self.model.named_parameters() if p.requires_grad}

    def fit(self, train: Sequence[tuple[Window, int]], dev: Sequence[tuple[Window, int]], *, epochs: int = 3,
            lr: float = 2e-4, head_lr: float = 1e-4, batch_size: int = 16, seed: int = 0,
            lora: dict | None = None, micro_batch: int | None = None,
            log: Callable[[str], None] = print) -> dict:
        """Cross-entropy over the question's two options, the label saying which one is right.
        Keeps the epoch with the lowest development loss. Returns the history."""
        if self.lora is None:
            self.enable_lora(**(lora or {}))
        elif lora and any(self.lora.get(k) != v for k, v in lora.items()):
            raise ValueError(f"asked to fit at LoRA {lora} but this model already carries {self.lora}")
        random.seed(seed)
        torch.manual_seed(seed)
        rng = random.Random(seed)
        b = self.question.boundary_option
        items = [(self._item(w), b if y else 1 - b) for w, y in train]
        dev_items = [(self._item(w), b if y else 1 - b) for w, y in dev]
        params = self.trainable()
        head = [p for n, p in params.items() if not n.endswith((".A", ".B"))]
        adapters = [p for n, p in params.items() if n.endswith((".A", ".B"))]
        opt = torch.optim.AdamW([{"params": adapters, "lr": lr}, {"params": head, "lr": head_lr}], weight_decay=0.01)
        steps = epochs * math.ceil(len(items) / batch_size)
        warm = max(1, steps // 10)
        sched = torch.optim.lr_scheduler.LambdaLR(
            opt, lambda s: (s + 1) / warm if s < warm else max(0.0, (steps - s) / max(1, steps - warm)))
        history, best, best_loss, step = [], None, float("inf"), 0
        if self.device.type == "cuda":
            torch.cuda.reset_peak_memory_stats(self.device)
        t0 = time.time()
        for epoch in range(1, epochs + 1):
            self.model.train()
            rng.shuffle(items)
            total = 0.0
            for s in range(0, len(items), batch_size):
                chunk = items[s:s + batch_size]
                opt.zero_grad(set_to_none=True)
                # The batch's mean loss, its gradient summed over micro-batches so a long batch fits in
                # memory. The update is the same one whatever `micro_batch` is, up to the dropout draws.
                for m in range(0, len(chunk), micro_batch or batch_size):
                    part = chunk[m:m + (micro_batch or batch_size)]
                    logits = self._logits([it for it, _ in part])
                    target = torch.tensor([t for _, t in part], device=self.device)
                    loss = F.cross_entropy(logits, target, reduction="sum") / len(chunk)
                    loss.backward()
                    total += float(loss.detach()) * len(chunk)
                torch.nn.utils.clip_grad_norm_([p for g in opt.param_groups for p in g["params"]], 1.0)
                opt.step()
                sched.step()
                step += 1
            dev_loss = self._loss(dev_items, batch_size) if dev_items else float("nan")
            history.append({"epoch": epoch, "train_loss": round(total / len(items), 4),
                            "dev_loss": round(dev_loss, 4)})
            log(f"  epoch {epoch}/{epochs}: train {history[-1]['train_loss']} dev {history[-1]['dev_loss']}")
            if not dev_items or dev_loss < best_loss:
                best_loss = dev_loss
                best = {n: p.detach().clone() for n, p in params.items()}
        if best is None:
            raise RuntimeError("no epoch had a finite development loss, so there is no epoch to keep; the fit diverged "
                               f"({[h['dev_loss'] for h in history]}), lower the learning rates")
        with torch.no_grad():
            for n, p in params.items():
                p.copy_(best[n])
        self.model.eval()
        return {"history": history, "steps": step, "best_dev_loss": round(best_loss, 4),
                "compute": compute_info(self.device, time.time() - t0)}

    @torch.no_grad()
    def _loss(self, items, batch_size: int) -> float:
        self.model.eval()
        total = 0.0
        for s in range(0, len(items), batch_size):
            chunk = items[s:s + batch_size]
            logits = self._logits([it for it, _ in chunk])
            target = torch.tensor([t for _, t in chunk], device=self.device)
            total += float(F.cross_entropy(logits, target, reduction="sum"))
        return total / len(items)

    def save_trained(self, directory: str | Path) -> str:
        """The fine-tuned parameters only (LoRA and the head), named next to the manifest; the base
        weights are referenced by revision, not copied."""
        from safetensors.torch import save_file

        out = Path(directory)
        out.mkdir(parents=True, exist_ok=True)
        save_file({n: p.detach().cpu().contiguous() for n, p in self.trainable().items()}, str(out / TRAINED_FILE))
        return TRAINED_FILE


class EmbeddingBoundaryModel:
    """S0 of the mmBERT-base reference (decision 0007): no question, no head, no labels. A candidate
    boundary is scored by how far apart the mean-pooled embeddings of the sentences either side are,
    which is TextTiling (Hearst, 1997) with an encoder in place of word counts: margin = -cosine, so a
    dissimilar pair is a likely boundary. It is the classical floor the typed-decision pre-training of
    Laya has to beat to have bought anything. Only the temperature and the threshold are fitted, on the
    development windows, like every other signal.

    Each side is embedded on its own and cut at `max_len` tokens from its START, so a side longer than that
    loses the end that touches the boundary. Sentence windows stay far below it; a window of long paragraphs
    (QASPER's, a hundred tokens each) can reach it, and a number from such an anchor is read with that in mind."""

    max_len = 256

    def __init__(self, encoder, tok, device: torch.device, backbone: str, revision: str):
        self.encoder, self.tok, self.device = encoder, tok, device
        self.backbone, self.revision = backbone, revision
        self.dtype = torch.bfloat16 if device.type == "cuda" and torch.cuda.get_device_capability(device)[0] >= 8 else torch.float16

    @classmethod
    def base(cls, encoder_from: str, encoder_revision: str | None = None, checkpoint: str | Path | None = None,
             device: str | None = None, download: bool = False) -> "EmbeddingBoundaryModel":
        from transformers import AutoModel, AutoTokenizer

        root = resolve_checkpoint(checkpoint, download)        # the tokenizer is the one Laya and mmBERT share
        dev = _pick_device(device)
        tok = AutoTokenizer.from_pretrained(str(root / "tokenizer"))
        enc = AutoModel.from_pretrained(encoder_from, revision=encoder_revision, attn_implementation="sdpa",
                                        dtype=torch.float32, local_files_only=not download).to(dev).eval()
        if enc.config.vocab_size != len(tok):
            raise ValueError(f"{encoder_from} has vocab {enc.config.vocab_size}, the tokenizer {len(tok)}")
        for p in enc.parameters():
            p.requires_grad_(False)
        return cls(enc, tok, dev, backbone=encoder_from, revision=_resolved_revision(enc, encoder_revision, encoder_from))

    @classmethod
    def load(cls, manifest: TrainingManifest, checkpoint: str | Path | None = None,
             device: str | None = None) -> "EmbeddingBoundaryModel":
        return cls.base(manifest.backbone, manifest.revision if manifest.revision != "local" else None,
                        checkpoint=checkpoint, device=device)

    @torch.no_grad()
    def _embed(self, texts: Sequence[str]) -> torch.Tensor:
        batch = self.tok(list(texts), truncation=True, max_length=self.max_len, padding=True,
                         return_tensors="pt").to(self.device)
        with torch.autocast(device_type=self.device.type, dtype=self.dtype, enabled=self.device.type == "cuda"):
            hidden = self.encoder(input_ids=batch["input_ids"], attention_mask=batch["attention_mask"]).last_hidden_state
        mask = batch["attention_mask"].unsqueeze(-1).to(hidden.dtype)
        pooled = (hidden.float() * mask.float()).sum(1) / mask.float().sum(1).clamp(min=1)
        return F.normalize(pooled, dim=-1)

    @torch.no_grad()
    def margins(self, windows: Sequence[Window], batch_size: int = 32) -> list[float]:
        lefts = [" ".join(left) for left, _ in windows]
        rights = [" ".join(right) for _, right in windows]
        out: list[float] = []
        for s in range(0, len(windows), batch_size):
            cos = (self._embed(lefts[s:s + batch_size]) * self._embed(rights[s:s + batch_size])).sum(-1)
            out.extend((-cos).float().cpu().tolist())
        return out
