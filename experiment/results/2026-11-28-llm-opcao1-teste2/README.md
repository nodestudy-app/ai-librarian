# Option 1, second test, 2026-11-28 (5 documents per language, new prompts and question extractor)

Code: commit e9f3456 on lab3 and lab7 (`~/ai-librarian`, detached). Servers: vLLM (`~/vllm-venv`), `HF_HUB_OFFLINE=1`, nothing downloaded, no paid API.
Results branch: `results/2026-11-28-llm-opcao1-teste2` (6fa861c, from e9f3456). Model set `opcao1.toml` as committed (no copy: the filter's `effort = "none"` is now in the repo file).

| role | machine / GPU | model | revision | max-model-len |
|---|---|---|---|---|
| writer (and question asker) | lab3, RTX A4000 16 GB | cyankiwi/Ministral-3-14B-Instruct-2512-AWQ-4bit | 99f3df6a39e89502e8323413d032822ff31e9dc4 | 16384 |
| filter (answerer and judge) | lab7, RTX 4090 24 GB | cyankiwi/Qwen3.8-27B-AWQ-INT4 | e3a700906e6a73ba4290b1873dc2ba8198527ab5 | 8192 |

Run A: filter at effort `none` (the toml). Run B: same pages (write reused), filter at effort `low`. Same cache file (`runs/cache/llm_corpus_v1.sqlite3`).

## Commands, in order (all `labm exec auto`; the lab7 address is the one `labm check` shows, not written here)

1. `labm check`, `labm status`: lab3 and lab7 GPU 0 free, disks at 60% and 77%.
2. Both machines: `git fetch origin && git switch --detach e9f3456`.
3. lab7, tmux `vllm-filter`, GPU 0: the command printed by `PYTHONPATH=. py -3.11 scripts/vllm_serve_plan.py --model-set opcao1` (port 8012, `--kv-cache-dtype fp8 --attention-backend TRITON_ATTN --language-model-only`, no `--quantization`). lab3, tmux `vllm-writer`, GPU 0: the writer command from the plan (port 8003, loopback). `--dry-run` first, then the real one.
4. tmux `vram-lab3` and `vram-lab7`: `nvidia-smi --query-gpu=memory.used,memory.total` every 10 s (the timestamp column was lost to a `%T` eaten by the shell, so the files have none).
5. A, lab3, tmux `llm-A`: `.venv/bin/python scripts/llm_corpus.py --model-set opcao1 --limit 5 --filter-base-url http://<lab7>:8012/v1 --compare experiment/llm_test_2026-09-28` (write, filter, review).
6. B, lab3, tmux `llm-B`: the same plus `--filter-effort low --runs-dir runs/llm_B --reuse-write runs/llm/opcao1/20260915` (a separate runs dir because the filter stage lives under `<runs-dir>/<set>/<seed>` whatever the effort, so B would overwrite A's filter; the write stage of A is read, not redone).
7. Results copied into `experiment/results/2026-11-28-llm-opcao1-teste2/` on lab3, checked (no `10.x` address, no `/home/`, no key: grep empty), committed on `results/2026-11-28-llm-opcao1-teste2`, pushed; here `git checkout origin/results/... -- experiment/results/2026-11-28-llm-opcao1-teste2` (then this README, written locally, not committed).
8. tmux `vllm-writer`, `vllm-filter`, `vram-lab3`, `vram-lab7` killed; `labm status`: lab3 GPU0 0.2 GiB, lab7 GPU0 1.1 GiB (a `llama-server` of another user, not mine).

Hiccup: the first launch of `llm-A` had `date +%T` in the command; the `%` was mangled, `date` failed and the Python line never ran (nothing sent). Relaunched with `date -Iseconds`. The run directory `runs/llm/opcao1/20260915` still held the earlier test's stages; the prompt hash changed, so all stages were redone (no stale reuse: the write manifest says 23 and 26 live calls, 0 cached).

## Tables

All "accepted" counts are of the 41 questions per language (35 factual, 6 multi-hop) that the filter stage was asked about; Gemini asked 52 (43 factual, 9 multi-hop). Prev = `experiment/results/2026-11-28-llm-opcao1-teste/` (commit 2af35a1). Gemini = `experiment/llm_test_2026-09-28`. Same 5 documents per language in A, B and Prev (Gemini: its own 5 documents).

### Questions accepted

| | A pt | A en | B pt | B en | Prev pt | Prev en | Gemini pt | Gemini en |
|---|---|---|---|---|---|---|---|---|
| accepted / asked | 28/41 (68%) | 26/41 (63%) | 0/41 | 0/41 | 20/41 (49%) | 20/41 (49%) | 35/52 (67%) | 35/52 (67%) |
| factual | 23/35 | 21/35 | 0/35 | 0/35 | 20/35 | 20/35 | 26/43 | 26/43 |
| multi-hop | 5/6 | 5/6 | 0/6 | 0/6 | 0/6 | 0/6 | 9/9 | 9/9 |

B is not a result about the model: see "Run B" below.

### Questions that are a label or empty, and "why" questions

"Label or empty": the stored question has no question mark and is at most 4 words or ends in ":" (all such cases here are a language label like `**Em português (Brasil):**`; checked by eye for Prev pt).

| | A pt | A en | B pt | B en | Prev pt | Prev en | Gemini pt | Gemini en |
|---|---|---|---|---|---|---|---|---|
| label or empty (of asked) | 0 | 0 | 0 | 0 | 9 | 2 | 0 | 0 |
| with no question mark | 0 | 0 | 0 | 0 | 9 | 2 | 0 | 0 |
| "why" questions asked (Por que / Why) | 13 | 8 | 13 | 8 | 6 | 13 | 0 | 0 |
| "why" questions accepted | 5 | 2 | 0 | 0 | 3 | 4 | 0 | 0 |

The question stage is shared by A and B (B read the 41 questions from the cache). No label and no empty question is left; the extractor fix worked in both languages. The "why" count went up in pt (6 to 13) and down in en (13 to 8); in A, 5 of 13 (pt) and 2 of 8 (en) "why" questions were accepted, against 23 of 28 (pt) and 24 of 33 (en) of the others. 13 of the 21 INSUFFICIENT verdicts (7 pt, 6 en) are "why" questions: the pages state the fact but not the reason.

### Rejection reasons (from the raw answers; A)

| | A pt | A en | Prev pt | Prev en | Gemini pt | Gemini en |
|---|---|---|---|---|---|---|
| ACCEPT | 28 | 26 | 20 | 20 | 35 | 35 |
| INSUFFICIENT (the answerer, seeing the pages, wrote `INSUFFICIENT`; judge not called) | 9 | 12 | 18 | 17 | 0 | 0 |
| ANSWERED_ELSEWHERE (answered and judged ACCEPT, but another page also answers) | 4 | 3 | 3 | 3 | 17 | 16 |
| NO_QUESTION / INCOMPLETE / UNPARSED | 0 | 0 | 0 / 1 NO_QUESTION | 1 NO_QUESTION | 0 | 1 INCOMPLETE |

In A every raw `answer_raw` is either an answer or exactly `INSUFFICIENT`; every judged answer got `ACCEPT` from the judge; the 7 ANSWERED_ELSEWHERE come from the retrieval check, not from the judge. So every rejection is INSUFFICIENT (21 over both languages, down from 35 in Prev) or ANSWERED_ELSEWHERE (7, against 6 in Prev).

### Run B (filter at effort `low`): unusable as run

All 82 questions are `UNPARSED`. The server was started without a reasoning parser, so at effort `low` Qwen3.8 puts its reasoning in the message content: every `answer_raw` (82 of 82) and every `verdict_raw` (82 of 82) contains `</think>`, with the real text after it. The script reads the whole text. Read after `</think>`, the verdict is `ACCEPT` for all 82 (41 + 41), and the answers handed to the judge carried the reasoning (mean 1163 chars pt, 1291 chars en), so even that ACCEPT is not trustworthy: the judge no longer rejected anything. Cost: 25.7k and 25.4k output tokens per language (against 2.9k and 3.0k for A), 555 s and 568 s of call time, about 46 tokens/s per call. Fix before trying again: serve the filter with its reasoning parser, or cut the text at the last `</think>` in the parser and keep `effort = "none"` for the answerer.

### Words per section against the request (min 500, max 750)

Sections are the `## ` blocks of `docs/<lang>/*.md` (heading included), 4 per document, 20 per language; the same documents serve A and B (`write/<lang>/docs`).

| | words mean (min to max) | below 500 | 500 to 750 | above 750 |
|---|---|---|---|---|
| new pt | 533 (354 to 802) | 8 | 11 | 1 |
| new en | 607 (359 to 846) | 5 | 11 | 4 |
| Prev pt | 332 (155 to 501) | 19 | 1 | 0 |
| Prev en | 395 (237 to 693) | 17 | 3 | 0 |
| Gemini pt | 215 (159 to 346) | 20 | 0 | 0 |
| Gemini en | 219 (148 to 291) | 20 | 0 | 0 |

### Characters per page against the 2000-character chunk

| | chars mean (min to max) | chars / 2000, mean | pages above 2000 | chunks per page (rounded up), mean |
|---|---|---|---|---|
| new pt | 3468 (2307 to 5094) | 1.73 | 20 of 20 | 2.25 |
| new en | 3978 (2245 to 6190) | 1.99 | 20 of 20 | 2.45 |
| Prev pt | 2178 (1006 to 3970) | 1.09 | 12 of 20 | 1.60 |
| Prev en | 2610 (1527 to 4240) | 1.31 | 16 of 20 | 1.85 |
| Gemini pt | 1395 (1040 to 2058) | 0.70 | 1 of 20 | 1.05 |
| Gemini en | 1409 (1003 to 1831) | 0.70 | 0 of 20 | 1.00 |

The dry-run estimate was 3234 to 3251 characters per page; pt (3468) and en (3978) came out 7% and 23% above it. Every page now spans two to three chunks, so the pages are longer than the Gemini ones by a factor of 2.5 to 2.8, where Gemini's mostly fit in one chunk.

## Time and throughput

A, wall clock on lab3: 08:43:50 to 08:59:33 = 943 s (write, filter, review). B: 09:00:03 to 09:18:46 = 1123 s. Write is sequential (pt, then en); the filter overlaps it.

| stage | pt | en |
|---|---|---|
| write (A; wall = sum of 23 and 26 live calls) | 431 s | 486 s |
| writer tokens | 9736 in, 18780 out | 13133 in, 21118 out |
| writer tokens/s per call | 43.6 | 43.5 |
| A filter stage wall (overlaps write) | 445 s | 497 s |
| A filter calls (answerer + judge) | 101 live | 91 live |
| A filter call time, tokens/s per call | 80 s, 27.1 | 81 s, 29.1 |
| A question calls (writer) | 22 live, 19 cached, 20 s | 22 live, 19 cached, 17 s |
| A filter tokens | 108791 in, 2164 out | 100678 in, 2352 out |
| B filter calls (effort low) | 82 live, 555 s, 46.4 tok/s | 82 live, 568 s, 44.7 tok/s |
| B filter tokens | 102679 in, 25750 out | 105257 in, 25388 out |

Server side (vLLM log, mean over 10 s windows with output): writer 43.9 tokens/s generation (peak 55, 93 chat requests); filter 39.3 (peak 50, 356 chat requests, A and B together). The A filter's call time is short (80 s for 192 calls) because its output is a few tokens; the run is bound by the writer. B is bound by the filter's reasoning output.

## VRAM (nvidia-smi every 10 s, 218 samples, `vram/lab3.txt` and `vram/lab7.txt`)

| machine | max used | total | weights | KV cache |
|---|---|---|---|---|
| lab3, A4000, writer | 14236 MiB | 16376 MiB | 9.8 GiB | 22528 tokens (1.38x at 16384) |
| lab7, RTX 4090, filter | 23432 MiB | 24564 MiB | 18.2 GiB | 32768 tokens (4.00x at 8192, fp8) |

The 4090 peak is 1.0 GiB above the earlier run (22435 MiB); it settled at 23432 MiB during the effort `low` run of B (63 samples), and at 22361 to 22369 MiB during A.

## Files

- `A/filter/<lang>/`, `B/filter/<lang>/`: `manifest.json`, `filter_report.json` (every question with `question_raw`, `answer_raw`, `verdict_raw`), `questions.jsonl`, `oracle_labels.json`.
- `A/review/`, `B/review/`: `REVIEW_pt.md`, `REVIEW_en.md` (with the Gemini comparison) and `manifest.json`.
- `write/<lang>/`: the 5 generated documents per language and the write manifest (shared by A and B).
- `A/run.log`, `B/run.log`: stdout of the two runs. `vram/`: VRAM samples.
- Not done here: the manual review of the packets (the `REVIEW_*.md` files are ready for it); no fix to the `</think>` parsing.
