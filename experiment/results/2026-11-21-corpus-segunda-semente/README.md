# Relatórios de 2026-11-21: E1, E2 e o seletor num segundo corpus template, de outra semente

O corpus é `runs/c3` (`corpus_c3_manifest.json`): 40 documentos de semente 20261121, com o mesmo banco de fatos (`bank_sha256` igual ao do primeiro corpus), o mesmo writer `template-1`, densidade mista, quatro páginas e a regra multi-hop `unique-topics`. Tem 233 perguntas factuais e 28 multi-hop, nenhuma com página concorrente (`multi_hop_labels.json`). Os documentos são outros, de modo que um relatório daqui não compartilha item com os do corpus de `../2026-11-21-corpus-regra-multi-hop/` (semente 20260915), e os dois juntos dão 513 itens e 53 multi-hop. A semente foi escolhida antes de ver qualquer número, e nada nos braços, nos provedores ou nos checkpoints do satélite mudou: o satélite continua treinado nos corpora `runs/train` e `runs/dev`, de sementes 101 e 202.

## Comandos

O pacote rodou no código do commit que os relatórios gravam, com o embedder e o reranker das rodadas anteriores, nas mesmas revisões, e o cache dos provedores delas (os documentos novos entram nele).

```bash
python -m ai_librarian corpus --out runs/c3 --n 40 --seed 20261121 --density mixed --pages 4
python scripts/run_e1.py runs/c3 --out runs/e1_c3 --cache runs/cache/e1.sqlite3 --context-model section \
    --embedder st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42 \
    --reranker ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825
python scripts/multi_hop_labels.py runs/c3 --out multi_hop_labels.json
```

O efeito em B sob o oracle e sob cada segmentador (`e2_budget/`) e o seletor do satélite (`e1_laya/`) rodaram com os mesmos comandos da pasta de `../2026-11-21-corpus-regra-multi-hop/`, trocando `c2` por `c3` (cada execução num corpus copiado, porque `arm --arm B` reescreve `budget_B.json` no diretório). `e2/comparisons.jsonl` tem as 26 diferenças pareadas, de `python scripts/record_comparisons.py experiment/results/2026-11-21-corpus-segunda-semente`, e `e1/` os seis relatórios de braço com `e1.json`, `e1.md` e `e1.tex`. A semente do bootstrap é 20260915, com 10 mil reamostragens sobre os itens. As tabelas que juntam os dois corpora corrigidos (`paper/tabelas/e1_agrupado*.tex`) tratam os itens deles como um conjunto só, porque são documentos diferentes.
