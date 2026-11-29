# Model sets for the LLM corpus

One `.toml` per set of models. `scripts/llm_corpus.py --model-set <name>` reads it; `scripts/vllm_serve_plan.py
--model-set <name>` prints the `vllm serve` commands for its local roles; `scripts/llm_compare_models.py` compares runs.

Roles: `writer` and `filter` (required; the filter stage also asks the questions, with the writer's model), and `generator`,
`judge`, `context` (factuality and arm D; validated, not yet read by the corpus script).

Fields of a role: `provider` (`vllm`, `ollama`, `openai-compat`, `agy`), `model` (the name the server answers to; defaults to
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

## The `agy` provider

`agy-hydrogen.toml` runs both roles through the local `agy` CLI on the user's subscription: no key, no price, so no `--prices`
or `--max-usd`. A role needs only `provider = "agy"`, `model` (an id of `agy models`) and `family`; no `base_url`, no `revision`.
Each call is `agy --model M --output-format json --sandbox --disable-slash-commands` with the prompt on the standard input
(`-p` takes the prompt as its own value, so it is not used), in an empty temporary directory outside the repository, with a
300 s timeout and three attempts; the answer is the `response` field. The CLI controls neither temperature nor seed, so the
manifest records `provider: agy`, the model, the CLI version (`agy --version`), the date and that both are uncontrollable: a rerun
is reproduced by the cache (`--cache`), not by the model. A quota, authentication or tool-permission message stops the run
(never retried, and `--dangerously-skip-permissions` is never passed). `*_API_KEY` variables are removed from the CLI's
environment so it cannot fall back to a paid key. Each call leaves a saved conversation (`agy conversations clean`).

    python scripts/llm_corpus.py --model-set agy-hydrogen --limit 5 --runs-dir runs/agy

## Prompt changes

2026-11-28: the question, multi-hop, answer and write prompts changed (new `prompts_sha256`; stages made with the old prompts are not reused). The open-model run showed the question parser keeping only a language label or an introduction (`_first_line`), questions cut at "Specifically:", invented concepts and unjustified "why" questions, a filter that rejected a fact-answer when the question asked for a reason, and pages shorter than asked ("About N words" is now "At least N words", with connecting prose allowed).

2026-11-28 (second change): rule 2 of decision 0010 is now enforced, not only asked for. The open-model test 2 broke it on 32 of 40 pages (examples, neighbouring laws, theorems, new definitions, other pages' facts, English and prompt leaks), with 7 factual errors. Two changes, both in `prompts_sha256` (`write` changed, `rule2` is new, so the write stage and everything after it are redone):

- The write prompt asks for "About N words" again (not "At least N ... at most M") and spells rule 2 out: only rephrase, connect and summarise the facts; no example, number, calculation, other law, theorem, new definition, application or fact of another section; written entirely in the requested language. Pages come out shorter when a page has few facts.
- The write stage now has two roles: after each page the `filter` model (another family) reads it with its facts and answers `PROPOSITIONS:` (each one quoted) and `VERDICT: PASS|FAIL`. A FAIL page is rewritten once by the writer with the quoted propositions to remove; a page that fails again leaves its document out of the corpus, with the reason in `write/<language>/manifest.json` and `filter/<language>/manifest.json` (`rule2.excluded`). Raw replies, first-check propositions and the pre-rewrite text are in `write/<language>/sections.json` (and `filter_report.json`, `sections.<id>.rule2`), with a summary in `filter_report.json` (`rule2`); the review packet shows them beside each page. Cost per document: one check call per page, plus a rewrite and a second check for each page that fails (`--dry-run` assumes 30%, `--rule2-fail-share` changes it).
- The filter role is therefore needed in the write stage (the write hash includes its role and the `rule2` prompt hash). With `--sequential` the write stage runs in phases (all drafts, all checks, all rewrites, all second checks), so one GPU still serves one model at a time, with two more model swaps than before. With `--reuse-write` the pages keep the check of the run that wrote them. The old `--out` mode of `llm_corpus.py` (through `ai_librarian.cli`) does not check rule 2.

## The `codex` provider

`agy-hydrogen-codex.toml`: the writer through `agy` (as above) and the filter and rule 2 check through the local `codex` CLI
on the user's ChatGPT subscription (no key, no price). Each call is `codex exec -m M -s read-only --skip-git-repo-check
--ephemeral --color never --json -o FILE -` with the prompt on the standard input, in an empty temporary directory outside the
repository, with a 300 s timeout and three attempts; the answer is the last agent message (the `-o` file, with the `--json`
events giving the usage). The process is waited for and, on a timeout, killed with its children; a directory the CLI still holds
never aborts the run. Quota, authentication or a model the account cannot use stops the run (never retried);
`--dangerously-bypass-approvals-and-sandbox` is never passed and `*_API_KEY` variables are removed from the environment. The
model id must be a slug of `codex debug models`: the bare `luna` is refused ("not supported when using Codex with a ChatGPT
account"), `gpt-6-luna` works. The CLI controls neither temperature nor seed: the manifest records `provider: codex`, the
model, `cli_version`, the date and `temperature_controllable: false`. For a CLI provider the `family` may be declared in the
`.toml` even when the model id does not carry it (`luna`); the manifest says `family_declared: true` and
`family_in_model_name` (whether the id also names it), so a declared family is never mistaken for an inferred one.
Each call also starts the CLI's own base prompt (about 16k input tokens), so the usage counts are larger than the page.

    python scripts/llm_corpus.py --model-set agy-hydrogen-codex --limit 5 --runs-dir runs/agy --cache runs/agy/cache.sqlite

2026-11-28 (third change): rule 2 is restructured around ONE content specification (`llm_writer.content_spec`: allowed = restating a fact, its own notation, a derivation step from the facts, a connecting or evaluative framing sentence; not allowed = a fact not given, an undefined term's definition, an example with numbers, another law or theorem, an application). The write, check and repair prompts are generated from it; `prompts_sha256` has `write`, `rule2` and the new `repair` (all changed, so write stages and everything after them are redone).

- The filter's model labels every sentence of a page `<n> | fact:<k>`, `<n> | link` or `<n> | new | "<sentence>"` (raw reply kept). A page passes when no sentence is `new` and every fact has a `fact:<k>` sentence.
- A `new` sentence is removed or rewritten alone by the writer's model (`<n> | REMOVE` / `<n> | REWRITE | text`) and the page is checked again, twice at most. A page missing a fact is written again once (with a note naming the missing facts). A document is excluded only when a page does not recover; the manifest gives the reason and the history.
- The write prompt asks for `--words-per-fact` (default 120) words per fact of the page, developed only with what the specification allows; `--page-words` is now only for the old `--out` mode. Pages may therefore be shorter than a 2000-character chunk when a page has few facts.
- The review packet shows the label of each sentence, the coverage and the repair history per page.
- `scripts/llm_rule2_calibrate.py` scores the verifier against `experiment/results/calibracao-regra2/CALIBRACAO.md` (accept: recall of `new` >= 0.90, false positives on `link` <= 0.10); `--dry-run` validates the file without a model.
