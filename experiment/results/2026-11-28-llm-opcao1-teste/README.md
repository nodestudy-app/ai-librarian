# Option 1 test run, 2026-11-28 (5 documents per language)

Code: commit 2af35a1 on lab3 and lab7 (`~/ai-librarian`, detached). Servers: vLLM 0.34.0 (`~/vllm-venv`), `HF_HUB_OFFLINE=1`, nothing downloaded.
Results branch: `results/2026-11-28-llm-opcao1-teste` (d923d03). Model set: `opcao1.toml`, with the changes listed below (`opcao1-none.toml` here).

## Models

| role | machine / GPU | model | revision | max-model-len |
|---|---|---|---|---|
| writer (and question asker) | lab3, RTX A4000 16 GB | cyankiwi/Ministral-3-14B-Instruct-2512-AWQ-4bit | 99f3df6a39e89502e8323413d032822ff31e9dc4 | 16384 |
| filter (answerer and judge) | lab7, RTX 4090 24 GB | cyankiwi/Qwen3.8-27B-AWQ-INT4 | e3a700906e6a73ba4290b1873dc2ba8198527ab5 | 8192 |

Both fitted at the planned max-model-len; no fallback was needed.

## Commands, in order (all through `labm exec auto`)

1. Both machines: `git fetch origin claude/ai-librarian-fase-2-orquestration-9e85f8 && git switch --detach 2af35a1`. The only change to `pyproject.toml` is the `analysis = ["numpy"]` extra; numpy 2.5.5 was already installed, so no reinstall (an offline `pip install -e` failed on build isolation and was dropped).
2. lab7, tmux `vllm-filter`, GPU 0: `vllm serve cyankiwi/Qwen3.8-27B-AWQ-INT4 --revision e3a7009... --served-model-name ... --max-model-len 8192 --gpu-memory-utilization 0.93 --host 0.0.0.0 --port 8012 --seed 20260915 --kv-cache-dtype fp8 --max-num-seqs 8 --language-model-only --attention-backend TRITON_ATTN`
3. lab3, tmux `vllm-writer`, GPU 0: `vllm serve cyankiwi/Ministral-3-14B-Instruct-2512-AWQ-4bit --revision 99f3df6... --served-model-name ... --max-model-len 16384 --gpu-memory-utilization 0.9 --host 127.0.0.1 --port 8003 --seed 20260915 --max-num-seqs 8`
4. lab3, tmux `llm-opcao1`: `.venv/bin/python scripts/llm_corpus.py --model-set ~/opcao1-none.toml --limit 5 --filter-base-url http://<lab7 ip>:8012/v1 --compare experiment/llm_test_2026-09-28` (write, filter and review stages; the review packets `REVIEW_pt.md` and `REVIEW_en.md` come from the review stage, which calls `llm_review_packet.py` with the comparison).
5. VRAM sampled every 10 s with `nvidia-smi --query-gpu=memory.used,memory.total` in tmux `vram-lab3` and `vram-lab7`.
6. Servers and tmux sessions stopped; `labm status` showed both GPUs free.

## Deviations from the plan (what did not work as written)

- **`--quantization awq` removed** from both `vllm serve` commands: both checkpoints declare `compressed-tensors`, and vLLM refuses a mismatch. The plan script prints `awq` (it follows the toml `quantization`); it needs fixing.
- **Filter port 8012, not 8002**: 8002 on lab7 is already taken by another listener (outra interface de rede), so `bind` failed. The URL is only on the command line.
- **`--attention-backend TRITON_ATTN` on the filter**: with `--kv-cache-dtype fp8` vLLM picks FlashInfer, which needs `nvcc` to JIT and lab7 has none. Not a memory problem.
- **The name `lab7` resolves on lab3 to another address** than the one `labm check` shows, and that one does not answer on the port; the filter URL used the address from `labm check`. Not written to any file here.
- **Filter at `effort = "none"`**: first attempt failed because Qwen3.8 thinks by default and hit the 2000-token cap (`stopped at the 2000-token cap`). `--filter-effort` is ignored with `--model-set` (the script reads the role's effort from the toml, line 544), so a copy of `opcao1.toml` with `effort = "none"` in `[filter]` was used (`opcao1-none.toml`; the repo file was not edited). The filter's config hash and name (`@none`) differ from the repo toml. Opcao1 as committed cannot run the filter until effort is set or the cap is raised.
- The write stage reused 17 cached writer calls from the two aborted runs (pt: 6 live calls, 17 cached; en: 23 live, 0 cached), so the pt write time understates a cold run.

## Time and throughput

| | pt | en |
|---|---|---|
| write wall time | 78 s (6 live calls) | 285 s (23 live calls) |
| writer tokens/s per call (mean) | 43.2 | 43.6 |
| writer tokens | 2082 in, 3004 out | 7793 in, 12397 out |
| filter calls (answer + verdict) | 93 | 90 |
| filter tokens | 65741 in, 2288 out | 66632 in, 2796 out |

Whole corpus command: about 7 minutes (07:42:54 to about 07:50), filter included (the two languages ran one after the other, writer and filter overlapping inside each). Single stream (one request at a time, `Running: 1 reqs`):

- Writer (A4000), from the vLLM log: about 45 tokens/s generation on average over active windows, peak 84.
- Filter (4090): about 29 tokens/s generation on average over active windows, 50 tokens/s at its steady peak; prompt processing up to 1167 tokens/s (mean about 380 over active windows). Filter output is short (about 25 tokens a call), so its time is dominated by prompt processing.

## VRAM (nvidia-smi, `vram.txt`)

| machine | max used | total |
|---|---|---|
| lab3, A4000, writer | 14206 MiB | 16376 MiB |
| lab7, RTX 4090, filter | 22435 MiB | 24564 MiB |

Weights: 9.8 GiB (writer) and 18.2 GiB (filter). KV cache: writer 22528 tokens (1.38x concurrency at 16384), filter 32768 tokens (4.00x at 8192, fp8).

## Filter result

| | pt | en |
|---|---|---|
| documents written and kept | 5 of 5 | 5 of 5 |
| questions accepted | 20 of 41 (48.8%) | 20 of 41 (48.8%) |
| rejected | 21 (INSUFFICIENT 18, ANSWERED_ELSEWHERE 3) | 21 (INSUFFICIENT 17, ANSWERED_ELSEWHERE 3, NO_QUESTION 1) |
| factual / multi-hop accepted | 20 of 35 / 0 of 6 | 20 of 35 / 0 of 6 |

The filter drops questions, not documents: every document stays and only the 20 accepted questions per language go to `docs/<lang>/questions.jsonl`. No multi-hop question survived in either language. See `REVIEW_pt.md` and `REVIEW_en.md` for the manual review and the comparison with `experiment/llm_test_2026-09-28`.

## Page size against the 2000-character chunk

Pages here are the document sections (4 per document, 20 per language), measured on `docs/<lang>/*.md` (text, including the heading).

| | pt | en |
|---|---|---|
| pages | 20 | 20 |
| characters, mean (min to max) | 2178 (1006 to 3970) | 2610 (1527 to 4240) |
| words, mean | 332 | 395 |
| target (500 words) | pages came out shorter in words than the 500 asked | same |

The mean page is 1.09 chunks (pt) and 1.31 chunks (en) of 2000 characters; the longest pages span two chunks. The dry-run estimate assumed 3229 to 3244 characters per page (500 words), so the writer produced pages about 20 to 33% shorter in pt and en by characters (pt 33%, en 19%).
