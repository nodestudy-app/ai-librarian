# Datasets públicos

Os conjuntos existentes sobre os quais esta pesquisa roda. **Nada aqui é vendorizado**: cada pessoa que roda baixa a release sob a licença dela, para `eval/anchors/<nome>/`, e este diretório fica fora do git. O registro em `ai_librarian/eval/anchors.py` é a fonte da verdade sobre nome de arquivo, proveniência e licença; a tabela abaixo é a leitura humana dele.

```bash
python -m ai_librarian anchors                 # o que está presente, o que falta, e de onde vem
python -m ai_librarian anchors --load          # parseia o que está presente e resume
python -m ai_librarian anchors --anchor qasper --load --limit 200
python -m ai_librarian anchors --name qasper --out runs/qasper   # uma âncora de recuperação como corpus que todo braço lê (qasper, multihop_rag)
```

`--out` escreve `docs/`, `skeletons/`, `units/`, `oracle_labels.json`, `questions.jsonl` e `manifest.json`, a mesma forma do corpus sintético, e o relatório de um braço carrega do manifesto o sha256 de cada arquivo da release, a citação e a licença. Sem `--limit` entram todos os documentos da release, porque os que nenhuma pergunta cita são os distratores; com `--limit`, só os citados, o que serve para conferir a forma e não para medir. Uma página do QASPER continua sendo o índice da seção em `full_text`: o arquivo tem um título por seção e nenhum outro, e o MultiHop-RAG tem um artigo por arquivo, com uma página só, porque a release não dá posição dentro do texto.

`--load` existe para ser conferido contra as estatísticas publicadas da release **antes** que qualquer número calculado sobre ela saia daqui. Um carregador que leu o arquivo errado aparece como uma contagem que não bate com o paper.

## Os cinco

| âncora | fornece | fonte | arquivos em `eval/anchors/<nome>/` | licença |
|---|---|---|---|---|
| `multihop_rag` | recuperação | Tang & Yang 2024, arXiv:2401.15391, [github](https://github.com/yixuantt/MultiHop-RAG) | `MultiHopRAG.json`, `corpus.json` | ODC-BY 1.0, com atribuição; os JSON estão em [huggingface.co/datasets/yixuantt/MultiHopRAG](https://huggingface.co/datasets/yixuantt/MultiHopRAG) |
| `qasper` | recuperação **e** segmentação | Dasigi et al., NAACL 2021, [allenai.org](https://allenai.org/data/qasper) | `qasper-train-v0.3.json`, `qasper-dev-v0.3.json` | CC BY 4.0 (página da release) |
| `wiki727k` | segmentação | Koshorek et al., NAACL 2018, arXiv:1803.09337, [github](https://github.com/koomri/text-segmentation) | `wiki_727/` | Wikipédia, CC BY-SA 3.0 |
| `wiki50` | segmentação | idem, conjunto de teste de 50 artigos | `wiki_50/` | idem |
| `choi` | segmentação | Choi, NAACL 2000 | `choi/` | excertos do Brown; confira a distribuição antes de redistribuir |

Nenhum deles contém participante de pesquisa nosso; todos são releases públicas de terceiros. As 100–200 perguntas de estudantes reais da proposta **não** são uma âncora nesse sentido e vivem sob a regra do CEP (`docs/protocolo-etico.md`, `data/human/README.md`).

## As duas formas que um carregador produz

- **Recuperação** → `eval.metrics.RetrievalItem`, a mesma classe que o corpus sintético e o instrumento em pt-BR usam. Um item do MultiHop-RAG atravessa **vários documentos**, o que a decisão 0005 não sabia expressar (ela fala de várias páginas de um documento); `expect_units` é a generalização, e `coverage` / `set_rr` são as métricas que enxergam isso.
- **Segmentação** → `eval.anchors.SegmentedDocument`, que é `(unidades, rótulos de fronteira)` — exatamente o que `eval.segmentation.pk` / `window_diff` / `boundary_f1` consomem, e exatamente o que `experiment.oracle.boundary_labels` produz. Assim o Pk do satélite sobre a Wikipédia e o Pk sobre o corpus sintético são calculados pela mesma função.

## Duas armadilhas que os carregadores recusam em vez de esconder

**Marcador de segmento errado.** As três releases de segmentação separam segmentos por uma linha marcadora, e o marcador difere entre elas. Um marcador que não casa produz **um segmento por documento**, rótulos todos zero, e um Pk que parece excelente. `load_anchor` recusa quando nenhum documento do conjunto carrega fronteira, e diz para consertar o marcador e não a métrica.

**Evidência que não está no corpo.** A evidência do QASPER vem como o **texto** do parágrafo, e parte dela são legendas de figura e tabela que não estão em `full_text`. O carregador localiza cada parágrafo e **descarta** o que não encontra, em vez de chutar uma seção: um número de página sobre uma unidade que nenhum recuperador consegue devolver torna o item impossível por construção e ainda parece um erro do sistema.

## Qual título é fronteira, e o que mais o leitor dos autores faz

Os arquivos do Wiki-727K e do WIKI-50 escrevem cada título como `========,<nível>,<título>.`, e o nível é a profundidade: 1 é a preface, 2 são as seções de primeiro nível e 3 em diante as subseções. O artigo de Koshorek treina e pontua só o primeiro nível, e o repositório dos autores lê os níveis 1 e 2, então o carregador faz o mesmo por padrão (`max_level`, padrão 2; `None` corta em todos). Um Pk calculado cortando em todo título não compara com a Tabela 2 do artigo.

O leitor dos autores faz mais duas coisas em treino, desenvolvimento e teste, e o carregador as tem como opções, desligadas por padrão para que uma carga mantenha o documento inteiro. `drop_preface` descarta a primeira seção (a preface, mesmo vazia, ou o texto que vem antes do primeiro título). `drop_special_lines` pula as linhas sem palavra depois de tirados os tokens especiais da release, que são os itens de lista (`***LIST***.`), as fórmulas (`***formula***.`) e os trechos de código (`***codice***.`). A leitura de onde saem as Tabelas 1 e 2 é a soma das três, `KOSHOREK_READING` em `ai_librarian/eval/anchors.py`, e na linha de comando:

```bash
python -m ai_librarian anchors --anchor wiki727k --split train --load --drop-preface --drop-special-lines
```

O resumo grava `max_level`, `drop_preface` e `drop_special_lines`, e um pedido que o formato da release não suporta, como no Choi, sai como não aplicado. A Tabela 1 dá 3,48 segmentos por documento e 13,6 sentenças por segmento, de primeiro nível; o script de estatísticas dos autores (`calc_statistics.py`) lê pelo mesmo carregador, o que indica uma contagem sem a preface, e é com essa leitura que a contagem daqui deve ser conferida. **A Tabela 1 não tem coluna do WIKI-50** (as colunas são WIKI-727K, CHOI, MANIFESTO, CITIES e ELEMENTS), então essa conferência de contagem vale para o Wiki-727K. Sobre a amostra descrita abaixo, o split `train` deu 3,458 segmentos por documento e 13,82 sentenças por segmento (o artigo: 3,48 e 13,6), e sem `--drop-preface` o primeiro número sobe cerca de 1, que é o que a leitura sem preface prevê.

O Pk do artigo também é agregado de um jeito: o código dos autores soma as janelas erradas e as janelas totais de todos os documentos, em vez de tirar a média dos Pk por documento. `pk_parts` (por documento) e `pooled_pk` (sobre o conjunto), em `ai_librarian/eval/segmentation.py`, fazem essa conta. Como nenhuma release está nesta máquina, `tests/test_koshorek_reading_protocol.py` compara o carregador com um modelo da leitura deles em documentos aleatórios; isso é um modelo do comportamento, não o código deles rodando, e a primeira conferência de verdade é a contagem de um download contra a Tabela 1. Choi e QASPER não carregam profundidade, preface nem tokens especiais, e as três opções não os afetam.

## Como obter o Wiki-727K e o WIKI-50, e ler um split

Os autores publicam os dois numa pasta do Dropbox que o README do repositório deles aponta; ela baixa como um zip (cerca de 1,5 GB) com `wiki_727K.tar.bz2` (1,57 GB, 727.746 artigos), `wiki_test_50.tar.bz2` (50 artigos) e dois modelos treinados em formato Torch7 (`.t7`) que este projeto **não abre**. Nada aqui é vendorizado; cada pessoa baixa e confere o hash. Os dois tarballs usados na primeira carga tinham:

```
wiki_727K.tar.bz2     sha256 873533aaffb5bf0250360bd8d57feaf8345e9653f2e7d66223295d74a8aa5191
wiki_test_50.tar.bz2  sha256 9a39de23dc3dfa5522819d485c82cb4454483543616c938da480d8de42ce8a2c
```

O Wiki-727K desempacotado tem 5,1 GB e mais de 500 mil diretórios. Como o satélite é treinado e pontuado em alguns milhares de janelas, `scripts/koshorek_subset.py` guarda uma **amostra determinística**: um artigo fica se `sha256(caminho do membro)` é divisível pelo passo do split (`--train-stride`, `--dev-stride` e `--test-stride`; passo 1 guarda tudo). Com os passos 100, 100 e 50 ficam 5.826 artigos de `train`, 687 de `dev` e 1.459 de `test`, de 582.160, 72.354 e 73.232 na release (a soma, 727.746, é o número do artigo). A regra, os passos, as contagens e o hash do tarball ficam em `SUBSET.json`, e um relatório pode citá-los.

A release vem dividida em `train`, `dev` e `test`, e o carregador lê a árvore em ordem de caminho, em que `dev` vem antes de `test` e `test` antes de `train`. Sem dizer o split, `limit=N` devolve os N primeiros artigos do **dev**, e uma carga sem limite põe os artigos de teste em qualquer treino. `load_anchor("wiki727k", split="train")` lê só aquele subdiretório (`split` é recusado para uma âncora que não tem splits, como o WIKI-50, que é só teste). O satélite sorteia os artigos com semente (`satellite fit --anchor-limit` e `satellite eval --anchor-limit`), de modo que um sorteio menor é sempre prefixo de um maior.

## O que esses dados dizem sobre a hipótese

O Wiki-727K existe porque os títulos de seção da Wikipédia **são** um rótulo de segmentação gratuito e humano, exato em relação à regra de rotulagem (um título de primeiro nível abre um segmento) e não uma fronteira semântica ideal. Isso contradiz a redação de H0(b) na proposta e a torna mais afiada; está registrado em [`docs/decisions/0006`](../../docs/decisions/0006-o-rotulo-humano-existe-onde-ha-estrutura.md).
