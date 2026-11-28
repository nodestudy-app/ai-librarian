# agy + codex test, 2026-11-28 (5 documents per language, rule 2 enforced)

Code: working tree on branch `claude/ai-librarian-fase-2-orquestration-9e85f8` (uncommitted: `CodexChat` in `ai_librarian/experiment/llm_writer.py`, the `codex` provider in `scripts/llm_corpus.py`, `configs/llm_models/agy-hydrogen-codex.toml`, `tests/test_llm_codex.py`). Nothing paid, nothing downloaded, no key: both CLIs run on the user's own subscriptions.

| role | CLI | model | version | family |
|---|---|---|---|---|
| writer and question asker | `agy` 1.5.19 | gemini-4-hydrogen-low | | gemini |
| filter, rule 2 check, answerer, judge | `codex` 0.172.0 | gpt-6-luna | | openai (declared in the .toml; the id also names `gpt`) |

The user asked for the model `luna`. `codex exec -m luna` is refused by the ChatGPT account ("The 'luna' model is not supported when using Codex with a ChatGPT account"); `codex debug models` lists `gpt-6-luna` and `gpt-5.6-luna`, and `gpt-6-luna` was used. Neither CLI controls temperature or seed: the manifests say `temperature_controllable: false`, `seed_controllable: false`, with provider, CLI version and date; a rerun is reproduced from `runs/agy/cache.sqlite`, not from the models.

## Commands

1. `codex exec --help`; one short call: `echo "Responda só: OK" | codex exec -m luna -s read-only --skip-git-repo-check --ephemeral --color never --json -o out.txt -` (refused, see above), then the same with `-m gpt-6-luna` (answer `OK`, 4 s). Format that works: `codex exec -m gpt-6-luna -s read-only --skip-git-repo-check --ephemeral --color never --json -o FILE -`, prompt on the standard input, an empty temporary directory outside the repository as the working directory; the answer is the `-o` file (the last agent message), the `--json` events give the usage (`turn.completed`) and any failure (`turn.failed`).
2. `PYTHONPATH=. py -3.11 -m pytest -q -p no:cacheprovider tests/test_llm_corpus.py tests/test_llm_writer.py tests/test_llm_compare_models.py tests/test_llm_agy.py tests/test_llm_codex.py`: all pass (the codex tests use a fake executable).
3. `PYTHONUNBUFFERED=1 PYTHONPATH=. py -3.11 scripts/llm_corpus.py --model-set agy-hydrogen-codex --limit 5 --runs-dir runs/agy --cache runs/agy/cache.sqlite` (write, filter, review), in the background; the script itself issues the calls one at a time per stage (the filter stage overlaps the write stage), so at most 2 calls run at once. The 71 writer calls already in the cache (3 pt documents from the earlier agy-only attempt) were reused where the request was identical: 33 cached agy calls.
4. Results copied here; a grep for the user's home path, 10.x addresses and key patterns finds nothing in the folder.

Run wall clock: about 26.5 min (12:25 to 12:51), write pt 779 s and write en 677 s (each with its checks), filter stage overlapped.

## Calls per provider (live / cached, seconds summed over calls)

| | pt write | en write | pt filter | en filter | total live | cached | seconds |
|---|---|---|---|---|---|---|---|
| agy gemini-4-hydrogen-low (writer, asker) | 24 / 15 | 32 / 0 | 1 / 3 | 22 / 15 | 79 | 33 | 714 |
| codex gpt-6-luna (rule 2 check, answer, judge) | 36 / 0 | 32 / 0 | 17 / 0 | 90 / 0 | 175 | 0 | 1396 |

agy about 9 s a call, codex about 8 s a call; every codex call carries about 16k input tokens of its own base prompt (2.84 M input tokens in total, 76 k output), so token counts here are not comparable with an API run. No quota or authentication error.

## Rule 2 check (decision 0010), against Ministral teste 2

Teste 2 (`../2026-11-28-llm-opcao1-teste2/REVISAO_assistida.md`, read by hand): 40 pages, 32 violate rule 2 (pt 17 of 20, en 15 of 20), 7 factual errors, 1 acceptable. Here the check is the filter model's, run on every page, and a failing page is rewritten once.

| | pt | en |
|---|---|---|
| pages checked | 20 | 20 |
| PASS on the first check | 4 | 8 |
| failed first check (rewritten) | 16 | 12 |
| PASS after the rewrite | 12 | 11 |
| failed twice, document excluded | 4 pages, 4 documents (000, 002, 003, 004) | 1 page, 1 document (003) |
| documents kept | 1 of 5 | 4 of 5 |

Exclusion reasons (second check, the proposition the checker quoted): pt-000 s00 the sentence "Esta seção apresenta os pontos sobre esperança, independência e covariância" (a framing sentence); pt-002 s03 a display equation restating consistency; pt-003 s01 a display equation `Gases reais => desvio do comportamento ideal` restating the fact; pt-004 s02 the sentence "a definição da escala térmica constitui um passo fundamental" (framing); en-003 s01 the quoted proposition is `$$\text` (a truncated LaTeX fragment of an equation that restates the fact). None of the five is a fact from outside the declared ones: the exclusions are false positives of a strict checker on framing sentences and restating equations.

Most flagged propositions on the first check (pt 39 propositions on 16 pages, en 27 on 12 pages): connective or framing sentences ("é fundamental considerar...", "Esses dois pontos sintetizam o essencial desta seção", "Understanding how expectation is formed provides the foundation...", "a fundamental distinction exists", "paying close attention to the temperature unit is essential") about 34 of 39 in pt and 22 of 27 in en by a formula-free count; display equations that restate a declared fact (`$$\hat\theta_n \xrightarrow{p} \theta$$`, `T = T_absolute (in kelvin)`); and the steps of a proof when the structure is "derivation" (pt-001 s03 and en-001 s03: the epsilon/2 argument for "every convergent sequence is Cauchy", 4 and 8 propositions). Failing first check by structure: derivation 6 of 7 (pt) and 5 of 7 (en), table 4/5 and 2/5, list 5/5 and 3/5, prose 1/3 and 2/3. A few are real additions (en-002 s03 "an estimator is used to approximate an unknown parameter of a population"; "the sample mean neither overestimates nor underestimates...").

## Words and characters (sections are the `## ` blocks, heading included, as in teste 2)

| | words mean (min to max) | below 500 | chars mean (min to max) | pages above the 2000-char chunk |
|---|---|---|---|---|
| pt, 20 written pages | 128 (48 to 226) | 20 | 791 (291 to 1388) | 0 |
| pt, 4 pages of the kept document | 101 (54 to 197) | 4 | 629 (352 to 1247) | 0 |
| en, 20 written pages | 116 (43 to 240) | 20 | 694 (289 to 1282) | 0 |
| en, 16 pages of the 4 kept documents | 125 (43 to 240) | 16 | 754 (289 to 1282) | 0 |
| teste 2 Ministral pt / en | 533 / 607 | 8 / 5 | 3468 / 3978 | 20 / 20 |
| teste 2 Gemini (old) pt / en | 215 / 219 | 20 / 20 | 1395 / 1409 | 1 / 0 |

The pages are about 4 to 5 times shorter than the 500 words asked and shorter than the old Gemini test (a page of one chunk, 0.3 to 0.4 of it), as the rule 2 wording (rephrase, add nothing) and the rewrite step push them to the facts alone. The dry-run estimate (3238 to 3262 chars a page) is wrong for this model.

## Questions accepted (of those asked, kept documents only)

| | pt | en |
|---|---|---|
| accepted / asked | 3 / 4 | 37 / 37 |
| factual | 3 / 4 | 31 / 31 |
| multi-hop | 0 / 0 (the only kept document has one topic) | 6 / 6 |
| rejected | 1 INSUFFICIENT (the rational-sequences page, see below) | 0 |

Teste 2 Ministral (run A): pt 28/41 (factual 23/35, multi-hop 5/6), en 26/41 (21/35, 5/6).

## Reading of 8 approved pages (pt-001 p1, p2, p3, p4; en-000 p1, p3, p4 and en-004 p3, p4 against the facts in REVIEW_*.md)

No page adds a theorem, example, neighbouring law or number outside its facts: the check let through only soft embellishment. Findings:

1. pt-001 p2 (table) lost part of its fact. The fact is "Nos racionais existem sequências de Cauchy que não convergem em Q, como as aproximações decimais de raiz de 2". The checker quoted "Não convergem em $Q$" as beyond the facts on the first check; the rewrite removed it, and the page that passed says "existem sequências de Cauchy. Um caso mencionado nesse conjunto é o das aproximações decimais de $\sqrt{2}$", with no mention of not converging. The question on it was then rejected (INSUFFICIENT). The check works against fact completeness: a quoted piece of a declared fact is deleted, and nothing checks that every fact is still stated.
2. en-000 p4 (Cauchy, PASS first time) passes with "Each term in that sequence is a rational number, and the terms grow arbitrarily close to one another, yet the sequence has no limit in $\mathbb{Q}$": implied by the facts, not new.
3. en-004 p2 (Cauchy table, PASS first time) says the converse "carries a deeper structural meaning" and that convergence and Cauchy "go hand in hand": rhetoric, not a proposition outside the facts, but the first sentence is the kind of line the checker flagged elsewhere (inconsistent strictness).
4. en-000 p3 (supremum, PASS first time): "no upper bound of $A$ is smaller than $s$" and the two inequalities restate the definition of "least upper bound"; correct.
5. pt-001 p1, p3, p4, en-000 p1, en-004 p3: restate the facts with connectives; "Cada parte dessa condição traduz um passo necessário para a verificação" is filler. Facts correct.

## Files

`<lang>/write/manifest.json` and `sections.json` (per page: facts, units, rule 2 verdicts with the raw replies of every check, the page before the rewrite, `excluded`), `<lang>/write/docs_written/` (all 5 documents as written, excluded ones included), `<lang>/filter/` (manifest, `filter_report.json` with `rule2`, per-question raw question, answer and verdict, `questions.jsonl`, `oracle_labels.json`, `docs_kept/`), `REVIEW_pt.md`, `REVIEW_en.md`, `review_manifest.json`, `agy-hydrogen-codex.toml`. The review headings are in Portuguese in both files (the review script's language).
