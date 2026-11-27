# Relatórios de 2026-11-27: E1, o efeito em B sob cada sinal e o seletor, refeitos depois da auditoria

Estes são os relatórios de recuperação que o relatório da fase 1 cita para o primeiro corpus template, refeitos com o código da [decisão 0016](../../../docs/decisions/0016-o-credito-e-pelo-fato-os-empates-pelo-conteudo-e-o-intervalo-por-documento.md): o crédito pelo fato que o trecho carrega (`fact_rr`, e `fact_set_rr` nas perguntas multi-hop), os empates do piso lexical decididos pelo conteúdo, a unidade de B enviada sob o título da seção como os chunks de F e C, um orçamento que C e F nunca excedem e comparações que reamostram documentos. Eles substituem, no texto, os de [`../2026-11-20-corpus-template/`](../2026-11-20-corpus-template/), que continuam ali e se reproduzem com o código novo (`scripts/record_comparisons.py --unit item`). A segmentação daquela pasta (`e2/s*_eval.json`, os sinais contra as fronteiras do oracle, e as diferenças de AUROC entre eles) não lê pergunta nenhuma, a auditoria a recomputou até a quarta casa, e ela não foi refeita: as tabelas a leem de lá.

O corpus é `runs/c1`, regenerado com o comando da pasta de 2026-11-20. `corpus_c1_manifest.json` é o manifesto de lá com um campo a mais, `multi_hop_rule`, que o comando `corpus` passou a gravar; as 285 perguntas saem byte a byte as mesmas. O pacote rodou no commit `fd25f27`, que cada relatório grava em `code_commit`, com o embedder, o reranker e os checkpoints do satélite da rodada de 2026-11-20, nas mesmas revisões, e com o cache dos provedores daquela rodada.

## Pastas

`e1/` tem os seis relatórios de braço e `e1.json`, `e1.md` e `e1.tex`, que `scripts/run_e1.py` escreve; cada comparação de `e1.json` grava o intervalo por documento em `low` e `high`, o número de documentos em `documents` e o intervalo por pergunta em `item_low` e `item_high`. `e2_budget/` tem B refeito sob cada segmentador e C e F no orçamento que o B daquela execução enviou. `e1_laya/` tem B sob o oracle com o satélite como seletor, F sob o mesmo seletor e C no orçamento desse B. `e2/comparisons.jsonl` tem as comparações pareadas dessas duas pastas, uma linha por par e métrica, com o intervalo por documento em `difference` e o por pergunta em `by_item`. `multi_hop_labels.json` conta as perguntas multi-hop com mais de uma resposta certa (33 das 58), de `scripts/multi_hop_labels.py`.

## Comandos, na ordem em que rodaram

Os provedores são os da decisão 0012, `EMB=st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42` e `RER=ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825`, e os checkpoints `runs/sat/s0`, `s1` e `s2` são os de 2026-11-20 (os comandos de `satellite fit` estão no README daquela pasta).

```bash
python -m ai_librarian corpus --out runs/c1 --n 40 --seed 20260915 --density mixed --pages 4 --multi-hop-rule adjacent
python scripts/run_e1.py runs/c1 --out runs/e1_c1 --cache runs/cache/e1.sqlite3 --context-model section --embedder $EMB --reranker $RER
```

O efeito em B, cada sinal num corpus copiado (`cp -R runs/c1 runs/c1_b_s0`), porque `arm --arm B` reescreve `budget_B.json` dentro do diretório do corpus e C e F leem esse arquivo:

```bash
python -m ai_librarian arm --arm B --corpus runs/c1_b_s0 --segmenter s0 --checkpoint runs/sat/s0 --selector lexical --report runs/e2_budget_c1/B_s0.json
python -m ai_librarian arm --arm F --corpus runs/c1_b_s0 --selector lexical --report runs/e2_budget_c1/F_s0.json
python -m ai_librarian arm --arm C --corpus runs/c1_b_s0 --report runs/e2_budget_c1/C_s0.json --context-model section \
    --cache runs/cache/e1.sqlite3 --embedder $EMB --reranker $RER          # e s1 e s2 do mesmo modo
```

O satélite como seletor, sobre outra cópia (`cp -R runs/c1 runs/c1_laya`):

```bash
python -m ai_librarian arm --arm B --corpus runs/c1_laya --segmenter oracle --selector laya --report runs/e1_laya_c1/B.json
python -m ai_librarian arm --arm F --corpus runs/c1_laya --selector laya --report runs/e1_laya_c1/F.json
python -m ai_librarian arm --arm C --corpus runs/c1_laya --report runs/e1_laya_c1/C.json --context-model section \
    --cache runs/cache/e1.sqlite3 --embedder $EMB --reranker $RER
```

Depois os relatórios foram copiados para esta pasta (`runs/e2_budget_c1/` para `e2_budget/`, `runs/e1_laya_c1/` para `e1_laya/`) e as comparações gravadas de uma vez:

```bash
python scripts/multi_hop_labels.py runs/c1 --out experiment/results/2026-11-27-corpus-template/multi_hop_labels.json
python scripts/record_comparisons.py experiment/results/2026-11-27-corpus-template        # e2/comparisons.jsonl
```

A semente do bootstrap é 20260915 em todos os comandos, com 10 mil reamostragens sobre os documentos e, ao lado, sobre as perguntas.
