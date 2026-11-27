# Relatórios de 2026-11-27: E1, o efeito em B e o seletor no corpus da regra multi-hop corrigida, depois da auditoria

Estes são os relatórios de recuperação do corpus `runs/c2` (os mesmos 40 documentos e as mesmas 227 perguntas factuais do primeiro, com a regra `unique-topics`, que faz uma pergunta multi-hop só quando os dois tópicos não aparecem em outra página do documento: 25 delas, nenhuma com página concorrente), refeitos com o código da [decisão 0016](../../../docs/decisions/0016-o-credito-e-pelo-fato-os-empates-pelo-conteudo-e-o-intervalo-por-documento.md). Eles substituem, no texto, os de [`../2026-11-21-corpus-regra-multi-hop/`](../2026-11-21-corpus-regra-multi-hop/), que continuam ali. O que a decisão muda e o que ela não muda (a segmentação, que não lê pergunta nenhuma) está no README de [`../2026-11-27-corpus-template/`](../2026-11-27-corpus-template/), e as pastas têm a mesma forma.

O corpus se regenera com o comando da pasta de 2026-11-21, e `corpus_c2_manifest.json` é o mesmo de lá. O pacote rodou no commit `fd25f27`, com os mesmos provedores, checkpoints e cache da rodada do primeiro corpus.

## Comandos

Os mesmos da pasta do primeiro corpus, trocando `c1` por `c2` e sem `--multi-hop-rule adjacent`:

```bash
python -m ai_librarian corpus --out runs/c2 --n 40 --seed 20260915 --density mixed --pages 4        # a regra padrão, unique-topics
python scripts/run_e1.py runs/c2 --out runs/e1_c2 --cache runs/cache/e1.sqlite3 --context-model section --embedder $EMB --reranker $RER
python -m ai_librarian arm --arm B --corpus runs/c2_b_s0 --segmenter s0 --checkpoint runs/sat/s0 --selector lexical --report runs/e2_budget_c2/B_s0.json
                                                                                                    # F e C, e s1 e s2, como lá
python -m ai_librarian arm --arm B --corpus runs/c2_laya --segmenter oracle --selector laya --report runs/e1_laya_c2/B.json   # e F e C
python scripts/multi_hop_labels.py runs/c2 --out experiment/results/2026-11-27-corpus-regra-multi-hop/multi_hop_labels.json
python scripts/record_comparisons.py experiment/results/2026-11-27-corpus-regra-multi-hop
```

`e2_budget/` e `e1_laya/` têm os relatórios de `runs/e2_budget_c2/` e `runs/e1_laya_c2/`, e `e2/comparisons.jsonl` as diferenças pareadas, com 10 mil reamostragens de semente 20260915 sobre os documentos e, ao lado, sobre as perguntas.
