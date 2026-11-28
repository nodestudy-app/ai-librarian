# Model sets for the LLM corpus

One `.toml` per set of models. `scripts/llm_corpus.py --model-set <name>` reads it; `scripts/vllm_serve_plan.py
--model-set <name>` prints the `vllm serve` commands for its local roles; `scripts/llm_compare_models.py` compares runs.

Roles: `writer` and `filter` (required; the filter stage also asks the questions, with the writer's model), and `generator`,
`judge`, `context` (factuality and arm D; validated, not yet read by the corpus script).

Fields of a role: `provider` (`vllm`, `ollama`, `openai-compat`), `model` (the name the server answers to; defaults to
`hf_id`), `hf_id`, `revision`, `quantization`, `base_url`, `family`, `temperature` (0), `seed`, `effort`, `max_model_len`,
`token_field`, `key_env`, and for the serve plan `gpu`, `gpu_memory_utilization`, `tensor_parallel_size`, `extra_args`.

Rules checked on load: writer and filter of different `family`; generator and judge likewise; `revision` required for a
local server (a `vllm`/`ollama` provider or a local URL); temperature 0. A value of `TODO` loads, but a run refuses to
start while the writer or filter has one (`--dry-run` and the serve plan say what is missing).

What changes a stage's hash: provider, model, revision, quantization, temperature, seed, effort, max_model_len,
token_field. What does not: `base_url`, `key_env`, `gpu`, `family`: moving a server does not redo the work.

## Running

    python scripts/llm_corpus.py --model-set opcao1 --dry-run          # estimate, and which stages are up to date
    python scripts/llm_corpus.py --model-set opcao1 --limit 5          # write, filter and review, two servers at once
    python scripts/llm_corpus.py --model-set opcao1 --sequential       # one GPU: write, then questions, then verdicts

Output: `runs/llm/<set>/<seed>/{write,filter,review}/` (`filter/<language>` is a complete corpus directory), and
`runs/llm/_shared/<seed>/` for the skeletons and the fact bank, which every set reads.

## Re-evaluating with another set

    python scripts/llm_corpus.py --model-set outro --reuse-write runs/llm/opcao1/20260915   # new filter, same pages
    python scripts/llm_corpus.py --model-set outro                                           # new writer and filter
    python scripts/llm_compare_models.py runs/llm/opcao1/20260915 runs/llm/outro/20260915 --md cmp.md --json cmp.json

Keep the same `--cache` file: every call already made (same model, revision, request) is replayed, not sent again.
A stage whose configuration hash and input hash are unchanged is skipped; `--force` redoes it.

## The lab7 name from lab3

On lab3 the name `lab7` does not resolve to the right address, so the run there passes
`--filter-base-url http://<address of lab7 according to labm check>:8012/v1` (the address is not written in any file).
`--writer-effort` and `--filter-effort` also work with `--model-set`: they override the `effort` of the `.toml`
(hashed and written to the manifest like the other fields).

## What counts as a local server

`base_url` is local (no key, no price, no ceiling) when its host is loopback, an RFC 1918 address (10/8, 172.16/12,
192.168/16), a link-local address (169.254/16, fe80::/10), a name ending in `.local`, `.lan`, `.internal` or `.localhost`, or a
bare name without a dot such as `lab7`. A bare name is trusted as a lab host: whoever controls DNS or `hosts` decides where it
goes, so the `--writer-base-url` / `--filter-base-url` overrides take an IP when the name does not resolve. Never local: a
host made only of digits or hex (`134744072`, `0x08080808`), `0.0.0.0`, the documentation ranges, a URL with `user:pass@`, and
the cloud metadata address `169.254.169.254` (explicitly refused although link-local). A `vllm`/`ollama` role must be local; a
local role gets the key `EMPTY` unless `key_env` is set. `family` must be one of qwen, mistral (aliases ministral, mixtral),
gemma, gemini, llama, deepseek, phi, olmo, must appear in the `hf_id` or `model` name, and the two models of a pair must not
share a family by either their declaration or their names.

## Prompt changes

2026-11-28: the question, multi-hop, answer and write prompts changed (new `prompts_sha256`; stages made with the old prompts are not reused). The open-model run showed the question parser keeping only a language label or an introduction (`_first_line`), questions cut at "Specifically:", invented concepts and unjustified "why" questions, a filter that rejected a fact-answer when the question asked for a reason, and pages shorter than asked ("About N words" is now "At least N words", with connecting prose allowed).

2026-11-28 (second change): rule 2 of decision 0010 is now enforced, not only asked for. The open-model test 2 broke it on 32 of 40 pages (examples, neighbouring laws, theorems, new definitions, other pages' facts, English and prompt leaks), with 7 factual errors. Two changes, both in `prompts_sha256` (`write` changed, `rule2` is new, so the write stage and everything after it are redone):

- The write prompt asks for "About N words" again (not "At least N ... at most M") and spells rule 2 out: only rephrase, connect and summarise the facts; no example, number, calculation, other law, theorem, new definition, application or fact of another section; written entirely in the requested language. Pages come out shorter when a page has few facts.
- The write stage now has two roles: after each page the `filter` model (another family) reads it with its facts and answers `PROPOSITIONS:` (each one quoted) and `VERDICT: PASS|FAIL`. A FAIL page is rewritten once by the writer with the quoted propositions to remove; a page that fails again leaves its document out of the corpus, with the reason in `write/<language>/manifest.json` and `filter/<language>/manifest.json` (`rule2.excluded`). Raw replies, first-check propositions and the pre-rewrite text are in `write/<language>/sections.json` (and `filter_report.json`, `sections.<id>.rule2`), with a summary in `filter_report.json` (`rule2`); the review packet shows them beside each page. Cost per document: one check call per page, plus a rewrite and a second check for each page that fails (`--dry-run` assumes 30%, `--rule2-fail-share` changes it).
- The filter role is therefore needed in the write stage (the write hash includes its role and the `rule2` prompt hash). With `--sequential` the write stage runs in phases (all drafts, all checks, all rewrites, all second checks), so one GPU still serves one model at a time, with two more model swaps than before. With `--reuse-write` the pages keep the check of the run that wrote them. The old `--out` mode of `llm_corpus.py` (through `ai_librarian.cli`) does not check rule 2.
