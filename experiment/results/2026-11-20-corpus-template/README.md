# Relatórios de 2026-11-20: E1 e E2 no corpus template

Estes são os relatórios que [`docs/resultados/2026-11-20-corpus-template.md`](../../../docs/resultados/2026-11-20-corpus-template.md) cita, e só eles: o corpus, os checkpoints e o cache dos provedores ficam em `runs/`, fora do git, e se regeneram com os comandos abaixo. Nada daqui vem de corpus v1 nem de texto humano, e nenhum número é resultado do paper.

O corpus é `runs/c1` (`corpus_c1_manifest.json`: 40 documentos, semente 20260915, writer `template-1`, densidade mista, quatro páginas). O pacote rodou no código de `e9cea28`; os relatórios gravam `4fb52e2`, um commit local que só acrescenta a data da decisão 0012. Os pesos do satélite são o `laya-multilingual` na revisão `55cf4c4ebb4ebe31b2550e8bdf3bd21b99753851`, baixada com `--download-laya` (cerca de 680 MB), e os provedores abertos de A, A+, C e D vêm da decisão 0012: `st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42` e `ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825`. O ambiente é `pip install -e ".[dev,satellite,open]"` num venv com Python 3.12; os ajustes rodaram em CPU, e `compute.wall_seconds` de cada manifesto diz quanto levaram (486 s para S0, 838 s para S1, 671 s para S2).

## Pastas

`e1/` tem os seis relatórios de braço e `e1.json`, `e1.md` e `e1.tex`, que `scripts/run_e1.py` escreve. `e2/` tem a avaliação de cada sinal contra o oracle com os escores por janela (`s*_eval.json`, de `satellite eval --save-scores`), o manifesto de cada checkpoint (`s*_manifest.json`) e `comparisons.jsonl`, uma linha por comparação pareada, com o comando que a gerou no campo `label`. `multi_hop_labels.json` conta as perguntas multi-hop do corpus que têm mais de uma resposta certa (33 das 58) e os pares de tópicos perguntados duas vezes (11), de `python scripts/multi_hop_labels.py runs/c1 --out multi_hop_labels.json`, e é a contagem que a seção de E1 do relatório cita ao comparar com o corpus de `../2026-11-21-corpus-regra-multi-hop/`, que tem a regra corrigida. O comando `corpus` ganhou `--multi-hop-rule` depois desta rodada, e o corpus daqui se regenera com `adjacent`, a regra de então (as perguntas saem byte a byte as mesmas). `e2_budget/` tem B refeito sob cada segmentador e C e F no orçamento que o B daquela execução enviou. `e1_laya/` tem B sob o oracle com o satélite como seletor, F sob o mesmo seletor e C no orçamento desse B.

## Comandos, na ordem em que rodaram

```bash
python -m ai_librarian corpus --out runs/c1    --n 40  --seed 20260915 --density mixed --pages 4 --multi-hop-rule adjacent
python -m ai_librarian corpus --out runs/train --n 200 --seed 101
python -m ai_librarian corpus --out runs/dev   --n 40  --seed 202

python scripts/run_e1.py runs/c1 --out runs/e1_template --cache runs/cache/e1.sqlite3 --context-model section \
    --embedder st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42 \
    --reranker ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825

python -m ai_librarian satellite fit   --signal s0 --dev runs/dev --out runs/sat/s0 --download-laya
python -m ai_librarian satellite fit   --signal s1 --dev runs/dev --train runs/train --max-docs 64 --like runs/sat/s0 --out runs/sat/s1
python -m ai_librarian satellite label --model runs/sat/s0 --corpus runs/train --out runs/sat/labels.json
python -m ai_librarian satellite fit   --signal s2 --dev runs/dev --train runs/train --max-docs 64 --labels runs/sat/labels.json --like runs/sat/s0 --out runs/sat/s2
python -m ai_librarian satellite eval  --model runs/sat/s1 --corpus runs/c1 --save-scores --report runs/sat/s1_eval.json   # e s0, s2
python -m ai_librarian satellite compare --a runs/sat/s1_eval.json --b runs/sat/s0_eval.json --metric auroc                 # s2 contra s0, s1 contra s2
```

O efeito em B, com cada execução num corpus copiado (`cp -R runs/c1 runs/c1_b_s0`), porque `arm --arm B` reescreve `budget_B.json` dentro do diretório do corpus e C e F leem esse arquivo:

```bash
python -m ai_librarian arm --arm B --corpus runs/c1_b_s0 --segmenter s0 --checkpoint runs/sat/s0 --selector lexical --report runs/e2_budget/B_s0.json
python -m ai_librarian arm --arm F --corpus runs/c1_b_s0 --selector lexical --report runs/e2_budget/F_s0.json
python -m ai_librarian arm --arm C --corpus runs/c1_b_s0 --report runs/e2_budget/C_s0.json --context-model section --cache runs/cache/e1.sqlite3 \
    --embedder <o mesmo st:> --reranker <o mesmo ce:>
python -m ai_librarian analyze --report runs/e2_budget/B_s0.json --against runs/e2_budget/C_s0.json --metric contained_rr   # e F, e set_rr; s1 e s2 do mesmo modo
python -m ai_librarian analyze --report runs/e2_budget/B_s0.json --against runs/e1_template/B.json --metric contained_rr   # B sob o satélite contra B sob o oracle
python scripts/record_comparisons.py experiment/results/2026-11-20-corpus-template --out e2/comparisons.jsonl   # as 26 linhas ANALYZE, de uma vez
```

Com o satélite como seletor (B, F e C sobre `cp -R runs/c1 runs/c1_laya`, pelo mesmo motivo do `budget_B.json`):

```bash
python -m ai_librarian arm --arm B --corpus runs/c1_laya --segmenter oracle --selector laya --report runs/e1_laya/B.json
python -m ai_librarian arm --arm F --corpus runs/c1_laya --selector laya --report runs/e1_laya/F.json
python -m ai_librarian arm --arm C --corpus runs/c1_laya --report runs/e1_laya/C.json --context-model section --cache runs/cache/e1.sqlite3 \
    --embedder <o mesmo st:> --reranker <o mesmo ce:>
python -m ai_librarian analyze --report runs/e1_laya/B.json --against runs/e1_laya/F.json --metric contained_rr   # e C, e page_rr, set_rr
python -m ai_librarian analyze --report runs/e1_laya/B.json --against runs/e1_template/B.json --metric contained_rr   # seletor laya contra lexical
```

A semente do bootstrap é 20260915 em todos os comandos, com 10 mil reamostragens nos de recuperação e 2 mil nos de AUROC entre sinais.
