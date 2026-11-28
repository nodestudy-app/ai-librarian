# 0018. A fase 2a usa os checkpoints reajustados em 2026-11-28, e o piloto de S1 e S2 roda de novo com eles

Data: 2026-11-28. Rascunho. Muda os checkpoints que o pré-registro da 2a ([`docs/fase-2/preregistro-2a.md`](../fase-2/preregistro-2a.md), seções 3 e 5) fixava e os limiares citados nele; não muda métrica, célula, família, δ nem semente de avaliação.

Siglas: S0 é o satélite sem ajuste, S1 o satélite treinado em sintético com rótulo exato, S2 a auto-destilação de S0. B é a segmentação por tópico com o satélite, C os chunks fixos no orçamento de B, F a página como unidade com o mesmo seletor e orçamento de B.

## Contexto

O pré-registro fixava como checkpoints os de 2026-11-20 (`runs/sat/s0`, `s1`, `s2`, semente de ajuste 20260915), "sem novo ajuste", e dizia que eles estavam no repositório de pesquisa dos autores (seção 3). Eles não foram encontrados. Os checkpoints do repositório de pesquisa local são de 2026-10-08, de um gerador anterior, e escolhem outros limiares; não são os que produziram os relatórios de 2026-11-20 e 2026-11-27.

Em 2026-11-28, `runs/train` (semente 101, n 200) e `runs/dev` (semente 202, n 40) foram regenerados com `--multi-hop-rule adjacent`, e S0, S1 e S2 foram reajustados com os comandos do `README.md` de `experiment/results/2026-11-20-corpus-template` (`satellite fit` de S0 em `runs/dev`; S1 e S2 em `runs/train` com `--max-docs 64`, S2 sobre os rótulos que S0 deu a esses documentos), no commit 7cbb56b, em CPU, em duas máquinas, lab3 e lab6:

- os corpora saíram idênticos nas duas (hash da concatenação `1c86c7b5…`);
- os checkpoints saíram idênticos nas duas (S1 `6520ae37…`, S2 `1ca3ae4c…`).

Os limiares escolhidos em `runs/dev`:

| checkpoint | fase 1 (2026-11-20) | reajuste (2026-11-28) |
|---|---|---|
| S0 | 0,5658 | 0,5658 (idêntico) |
| S1 | 0,0673 | 0,7993 |
| S2 | 0,4697 | 0,4616 |

O reajuste é reprodutível entre máquinas e não reproduz a fase 1 em S1 e S2. A causa provável tem duas partes, nenhuma conferida: o commit e9cea28, em que o ajuste de 2026-11-20 rodou (o `README.md` daquela pasta o nomeia), não está neste clone, e as versões de biblioteca mudaram (hoje torch 2.15.0+cu132, transformers 5.24.1, sentence-transformers 6.3.0). S0 não ajusta pesos em `runs/train`, só escolhe pergunta, temperatura e limiar em `runs/dev`, e repete o limiar da fase 1.

## Decisão

1. **A 2a usa os checkpoints reajustados em 2026-11-28** (S1 `6520ae37…`, S2 `1ca3ae4c…`, S0 reajustado com o mesmo limiar de antes), nos limiares deles: S0 0,5658, S1 0,7993, S2 0,4616. Os de 2026-11-20 não existem para ser usados, e os de 2026-10-08 são de outro gerador.
2. **As células de S1 e S2 do piloto (c2 e c3) rodam de novo com os checkpoints reajustados**, para o piloto e o confirmatório usarem os mesmos modelos: B sob S1 e sob S2, com F e C no orçamento de cada B, como em `e2_budget/`. As execuções de 2026-11-27 continuam gravadas e são as do relatório da fase 1; as novas são gravadas ao lado, não por cima.
3. **A variância do piloto e o poder (pré-registro, seção 9) são recalculados quando essas execuções voltarem**, com as mesmas funções e o mesmo filtro por tipo de pergunta. Até lá, os números da seção 9 nas células de S2 (e os de S1, descritivos) são os dos checkpoints antigos, e a direção esperada da seção 5 para S2 também.
4. **S0 não muda**: S0 tem o mesmo limiar. As células de S0 e do oracle (lexical e laya) rodaram de novo só como verificação, e reproduziram as de 2026-11-27.
5. **A grade de limiar (pré-registro, seção 8.1) é calculada sobre os checkpoints reajustados.** O limiar de cada checkpoint, que é o nono ponto da grade e a célula confirmatória, é o da tabela acima.

## Consequências

O pré-registro passa a citar os limiares novos (seções 5 e 8.1) e registra este desvio na seção 11. O relatório da fase 1 diz, na seção de reprodutibilidade, que os limiares de S1 e S2 não se regeneram com os comandos gravados, mas o piloto refeito dá S1 idêntico ao gravado (o limiar mudou sem mudar os resultados, porque S1 satura) e só S2 mudou, em no máximo 0,02 em `fact_rr`.

O salto do limiar de S1 (de 0,0673 para 0,7993) diz que as probabilidades calibradas do S1 reajustado ficam noutra faixa, não que ele corte em outra taxa; se B sob S1 continua a reproduzir o oracle no template, que é o motivo de S1 ser descritivo (pré-registro, seção 5), só as execuções novas dizem. O mesmo vale para a afirmação, na seção 9.4 do pré-registro, de que S1 e S2 viram os documentos 000 a 063 de `runs/train`: ela agora vale para o código que rodou (7cbb56b), porque o reajuste foi feito nele.

## O que esta decisão não resolve

- Por que S1 e S2 mudaram: o commit e9cea28 e as versões de biblioteca de 2026-11-20 não foram recuperados, e o efeito de cada um não foi separado.
- Se `runs/train` e `runs/dev` regenerados são byte a byte os de 2026-11-20: o hash de 2026-11-28 bate entre lab3 e lab6, mas não há hash gravado dos corpora de 2026-11-20 para comparar.
- O reajuste rodou em CPU; se em GPU ele dá os mesmos checkpoints não foi medido.
- As linhas de S1 e S2 do relatório da fase 1 (seção E2) continuam sendo as dos checkpoints de 2026-11-20, que não existem mais; elas ficam como registro; o piloto refeito reproduz as de S1 e difere nas de S2 em no máximo 0,02 em `fact_rr`.

## Adendo de 2026-11-28: o reajuste reproduz só no mesmo processador

O reajuste deu checkpoints idênticos em lab0, lab3, lab5 e lab6, todas com Xeon w3-2435, e um S1 diferente na lab7, com i9-14900K (limiar 0,5 em vez de 0,7993), com o mesmo commit, as mesmas bibliotecas e a mesma semente. O determinismo vale por tipo de processador, provavelmente pela ordem das somas em ponto flutuante da biblioteca de álgebra linear. A rodada confirmatória da 2a usa só as quatro máquinas Xeon; a lab7 fica fora dela.
