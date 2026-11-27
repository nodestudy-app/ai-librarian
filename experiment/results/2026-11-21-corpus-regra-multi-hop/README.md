# Relatórios de 2026-11-21: E1 no corpus template com a regra multi-hop corrigida

Estes são os relatórios que a seção de resultados do relatório da fase 1 cita para a verificação de sensibilidade às perguntas multi-hop: E1, o efeito em B sob cada sinal e o seletor do satélite, refeitos no corpus corrigido. O corpus é `runs/c2` (`corpus_c2_manifest.json`): os mesmos 40 documentos do corpus de `../2026-11-20-corpus-template/` (semente 20260915, writer `template-1`, densidade mista, quatro páginas), com a regra `unique-topics` do comando `corpus`, que faz uma pergunta multi-hop só quando os dois tópicos que ela cita não aparecem em outra página do documento. Os documentos, os esqueletos, os rótulos do oracle e as 227 perguntas factuais são idênticos aos do primeiro corpus (`diff -r runs/c1/docs runs/c2/docs` não acha diferença), de modo que os checkpoints do satélite e os arquivos em cache não mudam. O que muda são as perguntas multi-hop: 58 no primeiro corpus, 33 delas com uma página concorrente, e 25 neste, nenhuma. `multi_hop_labels.json` é a contagem de cada um (`python scripts/multi_hop_labels.py runs/c2 --out multi_hop_labels.json`, a do primeiro está na pasta dele).

## Comandos

O pacote rodou no código do commit que os relatórios gravam, com o embedder e o reranker da rodada do primeiro corpus, nas mesmas revisões, e o cache dos provedores da rodada anterior, que já tinha os documentos. O primeiro corpus se regenera agora com `--multi-hop-rule adjacent`.

```bash
python -m ai_librarian corpus --out runs/c2 --n 40 --seed 20260915 --density mixed --pages 4        # a regra padrão, unique-topics
python scripts/run_e1.py runs/c2 --out runs/e1_c2 --cache runs/cache/e1.sqlite3 --context-model section \
    --embedder st:sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2@e8f8c211226b894fcb81acc59f3b34ba3efd5f42 \
    --reranker ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd652930e4ba29e8149678df786c240d8825
```

`e1/` tem os seis relatórios de braço e `e1.json`, `e1.md` e `e1.tex`. O efeito em B, com cada execução num corpus copiado (`cp -R runs/c2 runs/c2_b_s0`), porque `arm --arm B` reescreve `budget_B.json` dentro do diretório do corpus e C e F leem esse arquivo, e depois o seletor do satélite, em outra cópia, com os mesmos comandos da pasta de 2026-11-20 trocando `c1` por `c2`:

```bash
python -m ai_librarian arm --arm B --corpus runs/c2_b_s0 --segmenter s0 --checkpoint runs/sat/s0 --selector lexical --report runs/e2_budget_c2/B_s0.json
python -m ai_librarian arm --arm F --corpus runs/c2_b_s0 --selector lexical --report runs/e2_budget_c2/F_s0.json
python -m ai_librarian arm --arm C --corpus runs/c2_b_s0 --report runs/e2_budget_c2/C_s0.json --context-model section --cache runs/cache/e1.sqlite3 \
    --embedder <o mesmo st:> --reranker <o mesmo ce:>                                      # e s1 e s2 do mesmo modo
python -m ai_librarian arm --arm B --corpus runs/c2_laya --segmenter oracle --selector laya --report runs/e1_laya_c2/B.json   # e F, e C, como acima
python scripts/record_comparisons.py experiment/results/2026-11-21-corpus-regra-multi-hop     # e2/comparisons.jsonl
```

`e2_budget/` e `e1_laya/` têm os relatórios (renomeados dos `e2_budget_c2/` e `e1_laya_c2/` de `runs/`, para ter a mesma forma da pasta de 2026-11-20), e `e2/comparisons.jsonl` as 26 diferenças pareadas, que `scripts/record_comparisons.py` escreve (o mesmo script, sobre a pasta de 2026-11-20, devolve as 26 linhas que ela gravou). A semente do bootstrap é 20260915, com 10 mil reamostragens sobre os itens. O que não muda com a regra e não foi refeito: a segmentação (S0, S1, S2, S3 e o Jev contra as fronteiras do oracle e as âncoras públicas), que não lê pergunta nenhuma.

A mesma rodada com outra semente está em `../2026-11-21-corpus-segunda-semente/`.
