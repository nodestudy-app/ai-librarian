"""The satellite's model code on a tiny random ModernBERT and a stub tokenizer: no weights, no download.

What is checked is the machinery every signal shares (the question layout, LoRA, the loss, saving
and reloading the trained delta, the alternative encoder), not Laya's quality; the parity of the
real checkpoint against the reference implementation was checked by hand when the port was written.
"""

import zlib

import os

import pytest

if os.environ.get("AI_LIBRARIAN_REQUIRE_SATELLITE"):
    # the gate and the CI set this: without the `satellite` extra these tests would be SKIPPED, and a
    # green run would say nothing about the LoRA, the loss, the save/load or the encoder swap
    import safetensors  # noqa: F401
    import torch
    import transformers
else:
    torch = pytest.importorskip("torch")
    transformers = pytest.importorskip("transformers")
    pytest.importorskip("safetensors")

from ai_librarian.eval.calibration import auroc
from ai_librarian.segmenter.laya import (DecisionModel, LayaBoundaryModel, LoRALinear, QUESTIONS, attach_lora,
                                         build_sequence, render_state)

VOCAB = 300


class StubTokenizer:
    """Whitespace tokens hashed into a small vocabulary, with the special tokens Laya's layout needs."""

    mask_token, pad_token_id, cls_token_id, sep_token_id, mask_token_id = "<mask>", 0, 1, 2, 4

    def __len__(self):
        return VOCAB

    def __call__(self, text, add_special_tokens=False):
        return {"input_ids": [10 + zlib.crc32(w.encode()) % (VOCAB - 10) for w in text.split()]}


def _encoder(seed=0):
    from transformers import AutoModel, ModernBertConfig

    torch.manual_seed(seed)
    cfg = ModernBertConfig(vocab_size=VOCAB, hidden_size=32, intermediate_size=48, num_hidden_layers=2,
                           num_attention_heads=2, max_position_embeddings=256, local_attention=8,
                           pad_token_id=0, bos_token_id=1, eos_token_id=2, cls_token_id=1, sep_token_id=2)
    return AutoModel.from_config(cfg, attn_implementation="sdpa")


def _model(seed=0, question="noul_same_en"):
    enc = _encoder(seed)
    torch.manual_seed(seed)
    decision = DecisionModel(enc, head_layers=1, n_act=2, dropout=0.0)
    cfg = {"max_len": 128, "head_max_len": 64, "amp_dtype": "bf16"}
    return LayaBoundaryModel(decision.eval(), StubTokenizer(), cfg, QUESTIONS[question], torch.device("cpu"))


def _windows(n, seed=0):
    """Boundary windows the model can learn: a boundary switches from 'alpha' words to 'beta' words."""
    import random

    rng = random.Random(seed)
    out = []
    for i in range(n):
        left = tuple(f"alpha{rng.randint(0, 3)} aa{rng.randint(0, 3)}" for _ in range(2))
        boundary = i % 2 == 0
        right = tuple((f"beta{rng.randint(0, 3)} bb{rng.randint(0, 3)}" if boundary else
                       f"alpha{rng.randint(0, 3)} aa{rng.randint(0, 3)}") for _ in range(2))
        out.append(((left, right), 1 if boundary else 0))
    return out


def test_micro_batches_give_the_same_update_as_the_whole_batch():
    """`--micro-batch` is how a batch that does not fit in memory trains: the same update, so a point fitted with
    it still compares with the others. No dropout here, so nothing else differs between the two."""
    train, dev = _windows(32, seed=1), _windows(16, seed=2)
    lora = {"r": 4, "alpha": 8.0, "dropout": 0.0}
    whole, pieces = _model(), _model()
    a = whole.fit(train, dev, epochs=2, batch_size=16, seed=7, lora=lora, log=lambda _: None)
    b = pieces.fit(train, dev, epochs=2, batch_size=16, seed=7, lora=lora, micro_batch=4, log=lambda _: None)
    assert a["steps"] == b["steps"] == 4
    assert [h["train_loss"] for h in a["history"]] == pytest.approx([h["train_loss"] for h in b["history"]], abs=1e-3)
    windows = [w for w, _ in dev]
    assert whole.margins(windows) == pytest.approx(pieces.margins(windows), abs=1e-3)


def test_the_sequence_layout_has_one_marker_per_option_and_fits_the_budget():
    tok = StubTokenizer()
    for q in QUESTIONS.values():
        ids, markers = build_sequence(tok, render_state((("a b",), ("c d",))), q, max_len=128, head_max_len=64)
        assert len(markers) == 2 and all(ids[m] == tok.mask_token_id for m in markers)
        assert ids[0] == tok.cls_token_id and ids[-1] == tok.sep_token_id and len(ids) <= 128
    long_state = render_state((("word " * 400,), ("more " * 400,)))
    ids, markers = build_sequence(tok, long_state, QUESTIONS["noul_same_en"], max_len=128, head_max_len=64)
    assert len(ids) <= 128 and len(markers) == 2       # a long state is truncated, the options never are


def test_a_fresh_lora_adapter_changes_nothing_and_freezes_the_base():
    m = _model()
    windows = [w for w, _ in _windows(6)]
    before = m.margins(windows)
    m.enable_lora(r=4, alpha=8.0, dropout=0.0)
    assert m.margins(windows) == pytest.approx(before, abs=1e-5)
    names = set(m.trainable())
    assert any(n.endswith(".A") for n in names) and any(n.endswith(".B") for n in names)
    assert not any(".base." in n for n in names)          # the wrapped projections stay frozen
    assert any(n.startswith("head.") for n in names) and any(n.startswith("scorer.") for n in names)


def test_margin_orientation_follows_the_questions_boundary_option():
    """The same question read the other way round is the exact negative margin: which option means
    "boundary" is the only thing `boundary_option` changes."""
    import dataclasses

    m = _model(question="noul_same_en")
    windows = [w for w, _ in _windows(6)]
    forward = m.margins(windows)
    m.question = dataclasses.replace(QUESTIONS["noul_same_en"], boundary_option=1)
    backward = m.margins(windows)
    assert backward == pytest.approx([-x for x in forward], abs=1e-5)
    assert len(forward) == 6 and any(abs(x) > 0 for x in forward)


def test_fit_learns_a_separable_boundary_and_keeps_the_best_epoch():
    m = _model()
    train, dev = _windows(96, seed=1), _windows(32, seed=2)
    before = auroc(m.margins([w for w, _ in dev]), [y for _, y in dev])
    run = m.fit(train, dev, epochs=6, lr=3e-3, head_lr=3e-3, batch_size=16, seed=7,
                lora={"r": 4, "alpha": 8.0, "dropout": 0.0}, log=lambda _: None)
    after = auroc(m.margins([w for w, _ in dev]), [y for _, y in dev])
    assert run["history"][-1]["train_loss"] < run["history"][0]["train_loss"]
    # Not 0.95: this tiny fit lands between 0.92 and 1.0 across fit seeds, and the same seed moves from 0.949 to
    # 0.988 with the thread count alone. The test asks whether it learned, and `before` is near chance.
    assert after > 0.9 and after > before
    assert run["best_dev_loss"] == min(h["dev_loss"] for h in run["history"])
    assert run["steps"] == 6 * 6 and run["compute"]["device"] == "cpu"


def test_lora_is_enabled_once_and_a_fit_at_another_rank_is_refused():
    m = _model()
    m.enable_lora(r=4, alpha=8.0, dropout=0.0)
    with pytest.raises(RuntimeError, match="already enabled"):
        m.enable_lora(r=8, alpha=16.0, dropout=0.0)
    with pytest.raises(ValueError, match="already carries"):
        m.fit(_windows(8), _windows(8, seed=2), epochs=1, lora={"r": 8}, log=lambda _: None)


def test_a_fit_whose_development_loss_is_never_finite_says_so(monkeypatch):
    m = _model()
    monkeypatch.setattr(m, "_loss", lambda items, batch_size: float("nan"))
    with pytest.raises(RuntimeError, match="no epoch had a finite development loss"):
        m.fit(_windows(16), _windows(8, seed=2), epochs=2, batch_size=8, lora={"r": 4, "alpha": 8.0, "dropout": 0.0},
              log=lambda _: None)


def test_the_trained_delta_saves_and_reloads_into_a_fresh_model(tmp_path):
    a = _model()
    train, dev = _windows(48, seed=3), _windows(16, seed=4)
    a.fit(train, dev, epochs=3, lr=3e-3, head_lr=3e-3, batch_size=16, seed=1,
          lora={"r": 4, "alpha": 8.0, "dropout": 0.0}, log=lambda _: None)
    file = a.save_trained(tmp_path)
    windows = [w for w, _ in dev]

    b = _model()                                          # same base weights, untrained
    b.enable_lora(r=4, alpha=8.0, dropout=0.0)
    b.load_trained(tmp_path / file)
    assert b.margins(windows) == pytest.approx(a.margins(windows), abs=1e-5)

    c = _model()                                          # a delta trained for another rank is refused
    c.enable_lora(r=2, alpha=4.0, dropout=0.0)
    with pytest.raises((ValueError, RuntimeError)):
        c.load_trained(tmp_path / file)


def test_lora_wraps_only_the_attention_and_mlp_projections():
    enc = _encoder()
    n = attach_lora(enc, r=2, alpha=4.0, dropout=0.0)
    wrapped = [name for name, mod in enc.named_modules() if isinstance(mod, LoRALinear)]
    assert n == len(wrapped) == 2 * 4                    # two layers x (Wqkv, attn.Wo, mlp.Wi, mlp.Wo)
    assert all(name.endswith(("attn.Wqkv", "attn.Wo", "mlp.Wi", "mlp.Wo")) for name in wrapped)


def _fake_root(tmp_path, vocab_size=VOCAB):
    """A checkpoint folder with only what `base(encoder_from=...)` reads: a tokenizer and a config."""
    import json

    from tokenizers import Tokenizer, models, pre_tokenizers

    vocab = {"<pad>": 0, "<bos>": 1, "<eos>": 2, "<unk>": 3, "<mask>": 4}
    vocab.update({f"w{i}": i for i in range(5, vocab_size)})
    tk = Tokenizer(models.WordLevel(vocab, unk_token="<unk>"))
    tk.pre_tokenizer = pre_tokenizers.Whitespace()
    root = tmp_path / "root"
    (root / "tokenizer").mkdir(parents=True)
    tk.save(str(root / "tokenizer" / "tokenizer.json"))
    (root / "tokenizer" / "tokenizer_config.json").write_text(json.dumps({
        "tokenizer_class": "PreTrainedTokenizerFast", "bos_token": "<bos>", "cls_token": "<bos>", "eos_token": "<eos>",
        "sep_token": "<eos>", "mask_token": "<mask>", "pad_token": "<pad>", "unk_token": "<unk>"}), encoding="utf-8")
    (root / "rl_agent_config.json").write_text(json.dumps({
        "encoder": "unused", "head_layers": 1, "max_len": 128, "head_max_len": 64, "amp_dtype": "bf16",
        "act_costs": {"escalate": 0.5}}), encoding="utf-8")
    return root


def test_the_reference_encoder_can_be_swapped_under_the_same_head(tmp_path):
    """`encoder_from` is how the mmBERT-base reference plugs in: another encoder, a fresh head."""
    _encoder(seed=5).save_pretrained(tmp_path / "enc")
    root = _fake_root(tmp_path)
    m = LayaBoundaryModel.base("noul_same_en", checkpoint=root, device="cpu", encoder_from=str(tmp_path / "enc"))
    assert m.backbone == str(tmp_path / "enc") and m.revision == "local"
    windows = [w for w, _ in _windows(4)]
    windows = [(tuple(x.replace("alpha", "w7").replace("beta", "w8") for x in left), tuple(x.replace("alpha", "w7").replace("beta", "w8") for x in right))
               for left, right in windows]
    margins = m.margins(windows)
    assert len(margins) == 4 and all(abs(x) < 1e3 for x in margins)
    assert not any(p.requires_grad for p in m.model.parameters())     # untuned until enable_lora / fit
    assert m.margins_of_states(["w7 w8 w9", "w10 w11"]) == pytest.approx(m.margins_of_states(["w7 w8 w9", "w10 w11"]))
    assert len(m.margins_of_states(["w7 w8 w9", "w10 w11"])) == 2     # the selector's states, not boundary windows

    with pytest.raises(ValueError, match="vocab"):                    # an encoder that does not match the tokenizer
        LayaBoundaryModel.base("noul_same_en", checkpoint=_fake_root(tmp_path / "other", 250), device="cpu",
                               encoder_from=str(tmp_path / "enc"))


# --- S0 of the mmBERT reference: embedding similarity, no question, no head -----------------------------------------

def _embedding_encoder(tmp_path, seed):
    _encoder(seed=seed).save_pretrained(tmp_path / "enc")
    return str(tmp_path / "enc"), _fake_root(tmp_path)


def test_the_embedding_scorer_puts_a_repeated_pair_below_a_different_one(tmp_path):
    from ai_librarian.segmenter.laya import EmbeddingBoundaryModel

    enc, root = _embedding_encoder(tmp_path, 7)
    m = EmbeddingBoundaryModel.base(enc, checkpoint=root, device="cpu")
    same = (("w7 w8 w9",), ("w7 w8 w9",))
    other = (("w7 w8 w9",), ("w40 w41 w42 w43",))
    margins = m.margins([same, other])
    assert margins[0] == pytest.approx(-1.0, abs=1e-4)            # identical sides: cosine 1, no boundary
    assert margins[1] > margins[0]                                # dissimilar sides rank as more of a boundary
    assert m.backbone == enc and m.revision == "local" and not any(p.requires_grad for p in m.encoder.parameters())


def test_an_embedding_s0_is_fitted_saved_and_reloaded_as_what_it_is(tmp_path, monkeypatch):
    from ai_librarian.segmenter.laya import LAYA_DIR_ENV
    from ai_librarian.segmenter.questions import EMBEDDING_QUESTION
    from ai_librarian.segmenter.satellite import load_satellite
    from ai_librarian.segmenter.train import fit_signal

    enc, root = _embedding_encoder(tmp_path, 8)
    boundary = lambda i: ((f"w{7 + i % 3} w8",), (f"w{40 + i % 5} w41",))          # noqa: E731
    repeat = lambda i: ((f"w{7 + i % 3} w8",), (f"w{7 + i % 3} w8",))              # noqa: E731
    dev = [(boundary(i), 1) for i in range(12)] + [(repeat(i), 0) for i in range(30)]
    m = fit_signal("s0", tmp_path / "ck", dev, encoder_from=enc, scorer="embedding", checkpoint=root,
                   device="cpu", window_size=1, log=lambda _: None)
    assert m.question == EMBEDDING_QUESTION and m.signal == "s0" and m.trained_weights is None
    assert m.calibration["dev_auroc"] == 1.0 and m.backbone == enc and m.revision == "local"
    assert not (tmp_path / "ck" / "trained.safetensors").exists()

    monkeypatch.setenv(LAYA_DIR_ENV, str(root))                   # the tokenizer is found as for Laya
    sat = load_satellite(tmp_path / "ck")
    assert type(sat.scorer).__name__ == "EmbeddingBoundaryModel"
    assert len(sat.margins(["w7 w8", "w9 w10", "w11 w12"])) == 2

    with pytest.raises(ValueError, match="needs --signal s0"):
        fit_signal("s1", tmp_path / "x", dev, train=dev, encoder_from=enc, scorer="embedding", checkpoint=root,
                   device="cpu", log=lambda _: None)


def test_a_hub_encoder_loaded_from_the_cache_records_the_commit_it_resolved(tmp_path):
    """A manifest never says "main": the revision is the one asked for, else the commit the cache resolved."""
    from ai_librarian.segmenter.laya import _resolved_revision

    enc = _encoder(seed=9)
    assert _resolved_revision(enc, "abc123", "org/enc") == "abc123"
    assert _resolved_revision(enc, None, str(tmp_path)) == "local"            # a folder has no commit
    with pytest.raises(ValueError, match="pass --encoder-revision"):          # a hub id with no recorded commit
        _resolved_revision(enc, None, "org/enc")
    enc.config._commit_hash = "f" * 40
    assert _resolved_revision(enc, None, "org/enc") == "f" * 40


def test_a_hub_encoder_is_fetched_only_when_downloading_is_allowed(tmp_path, monkeypatch):
    """`--encoder-from <hub id>` used to call `from_pretrained` with no guard, so a run could download a
    model nobody asked for. The id here is a local folder (nothing leaves the machine); what is checked is
    the `local_files_only` the call carries."""
    import transformers

    _encoder(seed=6).save_pretrained(tmp_path / "enc")
    root = _fake_root(tmp_path)
    real, seen = transformers.AutoModel.from_pretrained, []

    def spy(name, **kw):
        seen.append(kw.get("local_files_only"))
        return real(name, **kw)

    monkeypatch.setattr(transformers.AutoModel, "from_pretrained", staticmethod(spy))
    LayaBoundaryModel.base("noul_same_en", checkpoint=root, device="cpu", encoder_from=str(tmp_path / "enc"))
    LayaBoundaryModel.base("noul_same_en", checkpoint=root, device="cpu", encoder_from=str(tmp_path / "enc"), download=True)
    assert seen == [True, False]                       # offline by default, the hub only when allowed
