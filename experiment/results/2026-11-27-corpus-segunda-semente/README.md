# Relatórios de 2026-11-27: E1, o efeito em B e o seletor no corpus da segunda semente, depois da auditoria

Estes são os relatórios de recuperação do corpus `runs/c3` (40 documentos de semente 20261121, o mesmo banco de fatos, o writer `template-1` e a regra `unique-topics`: 233 perguntas factuais e 28 multi-hop, nenhuma com página concorrente), refeitos com o código da [decisão 0016](../../../docs/decisions/0016-o-credito-e-pelo-fato-os-empates-pelo-conteudo-e-o-intervalo-por-documento.md). Eles substituem, no texto, os de [`../2026-11-21-corpus-segunda-semente/`](../2026-11-21-corpus-segunda-semente/), que continuam ali. O que a decisão muda e o que ela não muda está no README de [`../2026-11-27-corpus-template/`](../2026-11-27-corpus-template/), e as pastas têm a mesma forma. Os documentos são outros que os dos dois primeiros corpora, de modo que as tabelas que juntam este corpus com o da regra corrigida (`paper/tabelas/e1_agrupado*.tex`) reamostram 80 documentos.

O corpus se regenera com o comando da pasta de 2026-11-21, e `corpus_c3_manifest.json` é o mesmo de lá. O pacote rodou no commit `fd25f27`, com os mesmos provedores, checkpoints e cache da rodada do primeiro corpus.

## Comandos

Os mesmos da pasta do primeiro corpus, trocando `c1` por `c3`:

```bash
python -m ai_librarian corpus --out runs/c3 --n 40 --seed 20261121 --density mixed --pages 4
python scripts/run_e1.py runs/c3 --out runs/e1_c3 --cache runs/cache/e1.sqlite3 --context-model section --embedder $EMB --reranker $RER
python -m ai_librarian arm --arm B --corpus runs/c3_b_s0 --segmenter s0 --checkpoint runs/sat/s0 --selector lexical --report runs/e2_budget_c3/B_s0.json
                                                                                                    # F e C, e s1 e s2, como lá
python -m ai_librarian arm --arm B --corpus runs/c3_laya --segmenter oracle --selector laya --report runs/e1_laya_c3/B.json   # e F e C
python scripts/multi_hop_labels.py runs/c3 --out experiment/results/2026-11-27-corpus-segunda-semente/multi_hop_labels.json
python scripts/record_comparisons.py experiment/results/2026-11-27-corpus-segunda-semente
```

`e2_budget/` e `e1_laya/` têm os relatórios de `runs/e2_budget_c3/` e `runs/e1_laya_c3/`, e `e2/comparisons.jsonl` as diferenças pareadas, com 10 mil reamostragens de semente 20260915 sobre os documentos e, ao lado, sobre as perguntas.
