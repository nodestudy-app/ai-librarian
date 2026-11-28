# 0019. Na rodada confirmatória da 2a, o seletor do satélite roda em GPU e o resto em CPU

Data: 2026-11-28. Muda o ambiente de execução de uma parte da rodada confirmatória; nenhuma métrica, célula, regra de decisão ou corpus muda.

## Contexto

A rodada confirmatória da 2a começou em CPU, como o piloto. O seletor do satélite (`--selector laya`, o satélite sem ajuste escolhendo as unidades de B e de F) leva de 4 a 5,5 minutos por execução em CPU e responde por cerca de 90% do tempo da varredura, e o fatiamento por rodízio pôs quase todas essas células em duas das quatro máquinas: a estimativa passou de 16 horas para o término.

Um teste na lab3 (A4000, código `b9c933b`), na célula do oracle com o seletor do satélite de um corpus confirmatório (244 perguntas), comparou a mesma execução em CPU e em GPU. Em GPU o código usa autocast bf16 (capacidade de computação 8 ou mais), sem opção para fp32.

| | CPU | GPU (bf16) |
|---|---|---|
| B, relógio | 336 s | 24,5 s |
| F, relógio | 242 s | 20,5 s |
| perguntas com algum campo diferente | | 67 (B) e 142 (F) de 244 |
| perguntas com `fact_rr` diferente | | 1 (B) e 1 (F) |
| `fact_mrr` | 0,9959 (B), 0,9753 (F) | 0,9980 (B), 0,9748 (F) |

A diferença é quase toda a ordem das páginas enviadas, com o mesmo conjunto; os agregados mexem na terceira ou quarta casa.

## Decisão

1. Todas as execuções de B e de F com o seletor do satélite da rodada confirmatória rodam em GPU (bf16), inclusive as que já tinham rodado em CPU, que são refeitas. Os relatórios de CPU dessas execuções são guardados à parte, como comparação, e não entram na análise.
2. Todas as outras execuções (B e F com o seletor lexical ou com o cross-encoder, e C) rodam em CPU, com a GPU escondida da execução, porque o embedder e o reranker também mudariam de dispositivo.
3. Os relatórios gravam o dispositivo; a análise confirmatória confere que nenhuma execução do seletor do satélite misture CPU e GPU.
4. Antes da redistribuição, uma célula é repetida duas vezes em GPU para saber se a GPU repete o próprio resultado; o resultado fica registrado no README da rodada.

## Consequências

O instrumento do seletor do satélite na rodada confirmatória deixa de ser o do piloto (CPU, fp32). A direção esperada e as variâncias do pré-registro vêm do piloto em CPU; a diferença medida acima é muito menor que os efeitos e que os intervalos, e o texto diz isso. As comparações de B contra C e F com o seletor do satélite são entre execuções do mesmo dispositivo dentro de cada braço do seletor (B e F do satélite em GPU), e C, que não usa o satélite, roda em CPU como no piloto.

## O que esta decisão não resolve

A reprodutibilidade exata das execuções em GPU depende do modelo de GPU e das bibliotecas; as quatro máquinas usadas têm a mesma A4000 e o mesmo driver, exceto a lab0, que não roda o seletor do satélite. Rodar em fp32 na GPU pediria uma opção nova no código, e não foi feito.
