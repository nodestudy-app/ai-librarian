# Relatórios de 2026-11-28: piloto da fase 2a com os checkpoints S1 e S2 reajustados

B (segmentador por sinal, seletor lexical), F e C (no orçamento do B) sob S0, S1 e S2, e sob o oracle (seletor lexical, `e1/`, e seletor laya, `e1_laya/`), nos corpora c2 (semente 20260915, regra `unique-topics`, 40 documentos, 252 perguntas) e c3 (semente 20261121). Os checkpoints S1 e S2 reajustados vêm dos comandos de `satellite fit` do [`README.md` de 2026-11-20](../2026-11-20-corpus-template/README.md), descritos na decisão 0018 (`docs/decisions/0018-a-fase-2a-usa-os-checkpoints-reajustados.md`). Comandos como nos READMEs de [`../2026-11-27-corpus-regra-multi-hop/`](../2026-11-27-corpus-regra-multi-hop/) e [`../2026-11-27-corpus-segunda-semente/`](../2026-11-27-corpus-segunda-semente/).

Máquinas: lab3 (c2) e lab6 (c3), RTX A4000 ociosas, tudo em CPU (`--no-gpu` é opção da ferramenta de laboratório, não do pacote), `~/ai-librarian` no commit `7cbb56b`, venv com Python 3.12. Checkpoints (`sha256` de `trained.safetensors`, 12 primeiros dígitos): S1 `6520ae3708c5`, S2 `1ca3ae4ccb43`; S0 não tem `trained.safetensors`. Embedder e reranker da decisão 0012, `--context-model section`. O cache `runs/cache/e1.sqlite3` começou vazio. Branches `results/2026-11-28-piloto-c2` e `-c3` (a partir de `7cbb56b`).

## Comandos, na ordem (`EMB`/`RER` como na decisão 0012; `<C>` = c2 ou c3; cada sinal num `cp -R runs/<C> runs/<C>_b_<s>`)

```bash
python -m ai_librarian corpus --out runs/c2 --n 40 --seed 20260915 --density mixed --pages 4     # lab3; lab6: c3, --seed 20261121
python -m ai_librarian arm --arm B --corpus runs/<C>_b_<s> --segmenter <s> --checkpoint runs/sat/<s> --selector lexical --report runs/e2_budget_<C>/B_<s>.json
python -m ai_librarian arm --arm F --corpus runs/<C>_b_<s> --selector lexical --report runs/e2_budget_<C>/F_<s>.json
python -m ai_librarian arm --arm C --corpus runs/<C>_b_<s> --report runs/e2_budget_<C>/C_<s>.json --context-model section --cache runs/cache/e1.sqlite3 --embedder $EMB --reranker $RER
                                                                     # s = s0, s1, s2, nessa ordem
python -m ai_librarian arm --arm B --corpus runs/<C>_e1 --segmenter oracle --selector lexical --report runs/e1_<C>/B.json    # e F, e C: e1/
python -m ai_librarian arm --arm B --corpus runs/<C>_laya --segmenter oracle --selector laya --report runs/e1_laya_<C>/B.json  # e F, e C: e1_laya/
python scripts/record_comparisons.py experiment/results/2026-11-28-piloto-checkpoints-reajustados/<C>                         # e2/comparisons.jsonl (64 linhas)
```

O oracle com seletor lexical foi rodado só com B, F e C (sem A, A+ e D de `run_e1.py`), e `e1/` não tem `e1.json`. Os relatórios de S0, do oracle e do laya reproduzem os de 2026-11-27 (fact_mrr e contained_mrr de `aggregate` idênticos). S1 também deu idêntico ao gravado; só S2 mudou. `timing.tsv` (nome, segundos de relógio, usuário, sistema) tem os tempos de cada execução.

## Tempo de CPU (usuário + sistema, s)

| execução | c2 | c3 |
|---|---|---|
| B s0 / s1 / s2 | 153 / 189 / 194 | 156 / 192 / 192 |
| F s0 / s1 / s2 | 0,2 / 0,2 / 0,2 | 0,2 / 0,3 / 0,2 |
| C s0 / s1 / s2 | 15,5 / 8,1 / 8,0 | 16,2 / 8,2 / 8,0 |
| B, F, C oracle lexical | 0,2 / 0,2 / 8,0 | 0,2 / 0,3 / 8,0 |
| B, F, C oracle laya | 2785 / 1745 / 8,2 | 2584 / 1810 / 8,2 |
| total | 5113 (734 s de relógio) | 4982 (715 s de relógio) |

## fact_rr, B menos C e B menos F (IC 95% por documento, 10 mil reamostragens, semente 20260915); entre parênteses, o gravado em 2026-11-27

| | B − C | B − F |
|---|---|---|
| c2 S1 | −0,240 [−0,301; −0,179] (idêntico) | +0,170 [+0,117; +0,227] (idêntico) |
| c2 S2 | −0,071 [−0,109; −0,035] (−0,071 [−0,110; −0,034]) | +0,358 [+0,293; +0,423] (+0,377 [+0,310; +0,444]) |
| c3 S1 | −0,154 [−0,213; −0,093] (idêntico) | +0,246 [+0,203; +0,295] (idêntico) |
| c3 S2 | −0,072 [−0,100; −0,043] (−0,095 [−0,129; −0,061]) | +0,373 [+0,304; +0,442] (+0,350 [+0,286; +0,417]) |
