"""Prints (never runs) the `vllm serve` commands for the open models of docs/fase-2/modelos-abertos.md, the matching
`scripts/llm_corpus.py` command, and a VRAM estimate for each.

    python scripts/vllm_serve_plan.py \\
        --hf-id gemma4-31b=<org/repo> --revision gemma4-31b=<commit sha> \\
        --hf-id qwen3.8-27b=<org/repo> --revision qwen3.8-27b=<commit sha> [--only gemma4-31b qwen3.8-27b]

The Hugging Face id and the revision (the commit hash of the checkpoint) of every model are required parameters: the
4-bit checkpoints are third-party and their exact ids are NOT verified here (the research document lists candidates,
none of them confirmed to load in the vLLM installed in the lab). A model whose id or revision is missing is not
printed; with `--only` unset, every model must have both. The VRAM figures are the document's estimates (third-party
reports, extrapolated to the 4090/A4000), not measurements: measure with `vllm bench serve` on each machine first.
Nothing here starts a process, opens a socket or reads a key.

    python scripts/vllm_serve_plan.py --model-set opcao1 [--sequential]

reads the models from configs/llm_models/<set>.toml instead: one `vllm serve` per local role (id, revision, quantization,
max-model-len, port and host from its `base_url`, optional gpu_memory_utilization, tensor_parallel_size and extra_args),
grouped by host, and the `scripts/llm_corpus.py --model-set` command. A role still marked TODO is an error."""

from __future__ import annotations

import argparse
import importlib.util
import ipaddress
import shlex
import sys
import urllib.parse
from dataclasses import dataclass
from pathlib import Path

SEED = 20260915
SERVED = ("writer", "filter")      # the roles of a model set that are served by default


@dataclass(frozen=True)
class Profile:
    key: str
    label: str
    role: str                 # what the document uses it for
    machine: str
    gpu: str
    gpu_gb: int
    quant: str | None         # vLLM --quantization, or None when the checkpoint's own config decides (the official FP8)
    max_model_len: int
    gpu_util: float
    port: int
    weights_gb: tuple[float, float]
    total_gb: tuple[float, float]   # weights + KV + activations at that max-model-len, the document's estimate
    extra: tuple[str, ...] = ()
    note: str = ""


PROFILES = (
    Profile("gemma4-31b", "Gemma 4 31B-it, 4 bits", "writer (and, in the document, the factuality judge)", "lab7",
            "RTX 4090", 24, "awq", 8192, 0.95, 8001, (18, 20), (21, 23),
            ("--kv-cache-dtype fp8", "--max-num-seqs 8"), "tight: 1 to 3 GB spare; needs vLLM 0.25.0 or newer"),
    Profile("qwen3.8-27b", "Qwen3.8-27B, 4 bits", "consistency filter (and the factuality generator)", "lab7",
            "RTX 4090", 24, "awq", 16384, 0.93, 8002, (17, 17), (20, 22),
            ("--kv-cache-dtype fp8", "--max-num-seqs 8", "--language-model-only"),
            "needs vLLM 0.17.0 or newer and transformers 5.8.0 or newer; --language-model-only is extrapolated from a 5090 recipe"),
    Profile("ministral3-14b", "Ministral 3 14B Instruct, 4 bits", "alternative writer or filter", "lab0/3/5/6 (one replica each)",
            "RTX A4000", 16, "awq", 16384, 0.90, 8003, (8, 10), (11, 13), ("--max-num-seqs 8",),
            "the official checkpoint is FP8 (14 GB of weights), which leaves no KV on a 16 GB A4000, hence a third-party 4-bit one"),
    Profile("ministral3-8b", "Ministral 3 8B Instruct (official FP8)", "arm D context model", "any A4000",
            "RTX A4000", 16, None, 16384, 0.90, 8004, (9, 12), (9, 12), ("--max-num-seqs 8",),
            "official FP8 checkpoint: the quantization comes from its config; Ampere has no native FP8, so vLLM runs weight-only FP8 via Marlin"),
)
BY_KEY = {p.key: p for p in PROFILES}


def serve_command(p: Profile, hf_id: str, revision: str, *, host: str = "0.0.0.0", quant: str | None = None) -> str:
    quantization = quant or p.quant
    parts = ["vllm", "serve", hf_id, "--revision", revision, "--served-model-name", hf_id,
             "--max-model-len", str(p.max_model_len), "--gpu-memory-utilization", str(p.gpu_util),
             *(["--quantization", quantization] if quantization else []),
             "--host", host, "--port", str(p.port), "--seed", str(SEED), *[t for e in p.extra for t in e.split()]]
    return " ".join(shlex.quote(x) for x in parts)


def base_url(p: Profile, host: str) -> str:
    return f"http://{host}:{p.port}/v1"


def vram_line(p: Profile) -> str:
    budget = p.gpu_gb * p.gpu_util
    spare = budget - p.total_gb[1]
    verdict = "fits" if spare >= 0 else "DOES NOT FIT"
    return (f"weights {p.weights_gb[0]:g}-{p.weights_gb[1]:g} GB, total {p.total_gb[0]:g}-{p.total_gb[1]:g} GB (estimate) "
            f"against {budget:.1f} GB usable of {p.gpu_gb} GB on the {p.gpu}: {verdict}, "
            f"{spare:+.1f} GB at the dearer end")


def corpus_command(writer: tuple[Profile, str, str], filt: tuple[Profile, str, str], *, host_writer: str,
                   host_filter: str, out: str = "runs/llm_corpus_open", limit: int | None = None) -> str:
    (wp, wid, wrev), (fp, fid, frev) = writer, filt
    parts = ["python", "scripts/llm_corpus.py", "--out", out, *(["--limit", str(limit)] if limit else ["--n", "40"]),
             "--writer-model", f"openai-compat:{wid}@{base_url(wp, host_writer)}", "--writer-revision", wrev,
             "--filter-model", f"openai-compat:{fid}@{base_url(fp, host_filter)}", "--filter-revision", frev,
             "--cache", "runs/cache/llm_corpus_open.sqlite3"]
    return " ".join(shlex.quote(x) for x in parts)


def parse_pairs(items: list[str], what: str) -> dict[str, str]:
    out = {}
    for item in items or []:
        key, sep, value = item.partition("=")
        if key not in BY_KEY or not sep or not value:
            raise SystemExit(f"{what}: expected <model>=<value> with <model> one of {', '.join(BY_KEY)}; got {item!r}")
        out[key] = value
    return out


def build_plan(ids: dict[str, str], revisions: dict[str, str], only: list[str] | None, *, host: str = "localhost",
               host_filter: str | None = None, quant: str | None = None) -> str:
    keys = only or list(BY_KEY)
    missing = [k for k in keys if k not in ids or k not in revisions]
    if missing:
        raise SystemExit("required: --hf-id and --revision for " + ", ".join(missing) +
                         " (the exact 4-bit checkpoint ids are not verified, so there is no default)")
    lines = ["# Plan only: nothing below was run. VRAM is estimated from the research document, not measured.", ""]
    for k in keys:
        p = BY_KEY[k]
        lines += [f"## {p.label} ({p.role}), {p.machine}", f"# {vram_line(p)}", f"# {p.note}",
                  serve_command(p, ids[k], revisions[k], quant=quant), ""]
    writer, filt = BY_KEY["gemma4-31b"], BY_KEY["qwen3.8-27b"]
    if writer.key in keys and filt.key in keys:
        lines += ["## Corpus: writer Gemma 4, filter Qwen3.8 (different families, decision 0010)",
                  "# WARNING: both run on lab7's single 24 GB 4090, which holds one of them at a time, and llm_corpus.py",
                  "# alternates writer and filter calls. Either serve the filter elsewhere (--filter-host), or fill the",
                  "# cache in two passes; this plan does not decide that.",
                  "# test run, 5 documents per language (pt and en):",
                  corpus_command((writer, ids[writer.key], revisions[writer.key]), (filt, ids[filt.key], revisions[filt.key]),
                                 host_writer=host, host_filter=host_filter or host, limit=5), ""]
    if "ministral3-14b" in keys and "qwen3.8-27b" in keys:
        mini, qwen = BY_KEY["ministral3-14b"], BY_KEY["qwen3.8-27b"]
        lines += ["## Corpus: writer Ministral 3 14B (A4000), filter Qwen3.8 (still two families)",
                  corpus_command((mini, ids[mini.key], revisions[mini.key]), (qwen, ids[qwen.key], revisions[qwen.key]),
                                 host_writer=host, host_filter=host_filter or host, out="runs/llm_corpus_open_alt", limit=5), ""]
    return "\n".join(lines)


def _model_sets():
    spec = importlib.util.spec_from_file_location("llm_corpus_for_plan", Path(__file__).with_name("llm_corpus.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def _bind_host(hostname: str | None) -> str:
    """Bind to loopback when the corpus reaches the server through loopback; otherwise to every interface of the lab host."""
    try:
        loopback = ipaddress.ip_address(hostname or "").is_loopback
    except ValueError:
        loopback = (hostname or "").lower() == "localhost"
    return "127.0.0.1" if loopback else "0.0.0.0"


def role_serve_command(role: dict) -> str:
    """`vllm serve` for one role of a model set; the served name is the role's `model`, which is what the corpus asks for.
    No `--quantization` for `compressed-tensors` (vLLM reads it from the checkpoint and refuses a mismatch) or when absent."""
    url = urllib.parse.urlparse(role["base_url"])
    parts = ["vllm", "serve", role["hf_id"] or role["model"], "--revision", role["revision"], "--served-model-name",
             role["model"], *(["--max-model-len", str(role["max_model_len"])] if role["max_model_len"] else []),
             *(["--gpu-memory-utilization", str(role["gpu_memory_utilization"])] if role["gpu_memory_utilization"] else []),
             *(["--quantization", role["quantization"]] if role["quantization"] not in (None, "compressed-tensors") else []),
             *(["--tensor-parallel-size", str(role["tensor_parallel_size"])] if role["tensor_parallel_size"] else []),
             "--host", _bind_host(url.hostname), *(["--port", str(url.port)] if url.port else []),
             *(["--seed", str(role["seed"])] if role["seed"] is not None else []),
             *[t for e in role["extra_args"] for t in e.split()]]
    return " ".join(shlex.quote(x) for x in parts)


def build_set_plan(ref: str, *, sequential: bool = False, roles: tuple[str, ...] = SERVED) -> str:
    """The plan for the roles that will be served (default the writer and the filter): only those must be free of TODO;
    the others are listed as not served."""
    lc = _model_sets()
    try:
        ms = lc.load_model_set(ref)
        chosen = {r: v for r, v in ms["roles"].items() if r in roles}
        lc.ensure_ready({**ms, "roles": chosen}, tuple(chosen))
    except lc.ModelSetError as e:
        raise SystemExit(str(e))
    local = {r: v for r, v in chosen.items() if lc.role_is_local(v)}
    lines = [f"# Plan only: nothing below was run. Model set {ms['name']}: {ms['description']}", ""]
    by_host: dict[str, list] = {}
    for r, v in local.items():
        by_host.setdefault(urllib.parse.urlparse(v["base_url"]).hostname, []).append((r, v))
    for host, group in by_host.items():
        lines.append(f"## on {host} (GPU: {'; '.join(sorted({v['gpu'] or 'not stated' for _, v in group}))})")
        for r, v in group:
            lines += [f"# {r}: {v['model']} ({v['family']}), {v['gpu'] or 'gpu not stated'}", role_serve_command(v)]
        if len(group) > 1:
            lines.append("# WARNING: several roles share this host; they fit one GPU only if started one at a time.")
        lines.append("")
    for r, v in ms["roles"].items():
        if r not in chosen:
            lines.append(f"# {r}: " + ("TODO, não servido" if lc.pending_fields(v) else "não servido (fora de --roles)"))
    if "writer" in chosen and "filter" in chosen:
        W, F = chosen["writer"], chosen["filter"]
        lines += ["", "## corpus", "# writer and filter at once, each on its own server:" if W["base_url"] != F["base_url"] and not sequential
                  else "# one GPU: write, then the questions, then the verdicts; start the writer's server for the first two, the filter's after:",
                  f"python scripts/llm_corpus.py --model-set {ms['name']} --limit 5" + (" --sequential" if sequential else ""), ""]
    return "\n".join(lines)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--hf-id", action="append", metavar="MODEL=ORG/REPO", help=f"required per model: one of {', '.join(BY_KEY)}")
    ap.add_argument("--revision", action="append", metavar="MODEL=SHA", help="required per model: the checkpoint's commit hash")
    ap.add_argument("--only", nargs="+", choices=list(BY_KEY), help="print only these models (default: all)")
    ap.add_argument("--host", default="localhost", help="where the corpus command reaches the servers (default localhost)")
    ap.add_argument("--filter-host", help="where the filter model is served, if another machine")
    ap.add_argument("--quantization", help="override vLLM's --quantization for the 4-bit checkpoints (default awq)")
    ap.add_argument("--model-set", help="read the models from configs/llm_models/<name>.toml (then --hf-id, --revision, "
                    "--only and --quantization are not used)")
    ap.add_argument("--sequential", action="store_true", help="with --model-set: the plan for one GPU")
    ap.add_argument("--roles", nargs="+", default=list(SERVED), help="with --model-set: the roles to serve (default: writer "
                    "filter); only these must be free of TODO, the rest are listed as not served")
    a = ap.parse_args(argv)
    if a.model_set:
        print(build_set_plan(a.model_set, sequential=a.sequential, roles=tuple(a.roles)))
        return 0
    print(build_plan(parse_pairs(a.hf_id, "--hf-id"), parse_pairs(a.revision, "--revision"), a.only, host=a.host,
                     host_filter=a.filter_host, quant=a.quantization))
    return 0


if __name__ == "__main__":
    sys.exit(main())
