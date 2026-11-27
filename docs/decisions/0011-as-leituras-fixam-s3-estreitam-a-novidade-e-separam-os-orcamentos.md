# 0011. As leituras fixam o rótulo de S3, estreitam a alegação de novidade e separam os dois orçamentos

Data: 2026-10-04. Nenhum resultado do paper muda por esta decisão; o texto para a próxima revisão do paper está no fim.

## Contexto

Três artigos foram lidos contra o desenho atual, e [`docs/leituras.md`](../leituras.md) guarda a ficha de cada um, com os números e as páginas. Koshorek e colaboradores (2018) definem a tarefa e o rótulo de S3. O CrossFormer (Ni e colaboradores, 2025) usa um segmentador aprendido como divisor de trechos de RAG e é o concorrente de sistema mais próximo. O AREX (2026) treina um agente de pesquisa e não é baseline de nada aqui. As duas primeiras leituras contradizem frases que o repositório afirma hoje, e a leitura do código achou uma terceira coisa: o carregador do Wiki-727K cortava em todo título, de qualquer nível.

## Decisão

1. **S3 é a segmentação de primeiro nível, e o carregador passa a dizê-lo.** Koshorek e colaboradores treinam e pontuam só os títulos de primeiro nível do sumário. O marcador do Wiki-727K (`========,<nível>,<título>.`) traz a profundidade: o nível 1 abre o documento (a preface), o 2 são as seções de primeiro nível e do 3 em diante vêm as subseções. O repositório dos autores lê só os níveis 1 e 2 em treino, desenvolvimento e teste (`WikipediaDataSet` com `high_granularity=False`, em `wiki_loader.py`, `run.py` e `test_accuracy.py`, lidos em 2026-10-04). O carregador anterior cortava em todo marcador, o que dá segmentos mais finos que os do artigo, e um Pk assim não compara com a Tabela 2 embora pareça comparar. `load_anchor` e `summarise` ganham `max_level`, com padrão 2, e o resumo grava o nível; `None` corta em todos. Qualquer Pk já calculado sobre Wiki-727K ou WIKI-50 com o carregador anterior está em outra granularidade e se refaz, e o código de S3, que lê as âncoras, passa a receber o primeiro nível por padrão. Nenhuma release está nesta máquina (as âncoras não são vendorizadas), então a mudança foi testada com fixtures no formato descrito e não contra os 727 mil documentos. O código dos autores faz ainda três coisas que o carregador anterior não fazia, e agora as tem como opções, desligadas por padrão para que uma carga mantenha o documento inteiro. `drop_preface` descarta a primeira seção em treino, desenvolvimento e teste, e não só no treino como diz o artigo. `drop_special_lines` pula as linhas sem palavra depois de tirados os tokens especiais da release (item de lista, fórmula e trecho de código). E `pk_parts` e `pooled_pk` agregam o Pk somando as janelas erradas e as janelas totais de todos os documentos, em vez de tirar a média dos Pk por documento. A leitura que reproduz as Tabelas 1 e 2 é `max_level=2`, `drop_preface=True`, `drop_special_lines=True` e o Pk agregado por janelas (`KOSHOREK_READING`; na linha de comando, `anchors --load --drop-preface --drop-special-lines`). A Tabela 1 do artigo, com 3,48 segmentos por documento e 13,6 sentenças por segmento de primeiro nível, é a conferência da contagem: o script de estatísticas dos autores (`calc_statistics.py`) lê pelo mesmo carregador, o que indica uma contagem sem a preface. `tests/test_koshorek_reading_protocol.py` compara o carregador com um modelo da leitura dos autores em documentos aleatórios, que é um modelo do comportamento deles e não o código deles rodando. Quem monta as janelas de treino de S3 descarta a preface, como Koshorek, e o manifesto diz que descartou. A palavra "exato" nos documentos do repositório passa a valer assim: o título de seção é um rótulo gratuito, reproduzível e humano, exato em relação à regra "um título de primeiro nível abre um segmento", e não uma fronteira semântica ideal (no WIKI-50 os anotadores humanos diferem do sumário em Pk 14,97); o esqueleto sintético é exato do mesmo modo, em relação à regra que o gerou.

2. **Pk e F1 de fronteira são réguas diferentes, e todo número diz qual.** Koshorek publica Pk; o CrossFormer publica precisão, revocação e F1 de fronteira, numa granularidade que o artigo não declara (a Tabela 1 dele tem 6,18 tópicos por documento no Wiki-727K, contra os 3,48 de Koshorek). Um Pk nosso nunca se compara com um F1 deles. Todo número de segmentação carrega, ao lado, a unidade da janela (sentença, parágrafo ou palavra; a QASPER é por parágrafo e o Wiki-727K por sentença), o nível de título, o piso aleatório, o piso de nunca dividir e o limiar usado. O limiar é escolhido no desenvolvimento do próprio sinal e congelado antes do teste, como Koshorek faz na validação do Wiki-727K; a exceção dele é o Choi, em que o τ foi ajustado por validação cruzada no próprio alvo, e por isso um ajuste de limiar no alvo é sempre uma linha à parte, nunca a linha de transferência.

3. **Dois orçamentos, duas perguntas, e elas não se misturam.** A orçamento fixo a pergunta é a qualidade: B, C e F recebem os mesmos tokens por construção (o C iguala os que B enviou, `experiment/budget.py`, e o F fará o mesmo), e é essa a leitura que o CrossFormer não faz, porque fixa o número de trechos (3 ou 5) e deixa o comprimento deles ao divisor. A, A+ e D rodam com `top_k` 5, e os tokens que entregam são uma medida do relatório, não um controle; o README deixa de dizer que os seis sistemas têm o mesmo orçamento. A qualidade tolerada a pergunta é quantos tokens cada sistema precisa entregar, e a compressão de 2 a 5 vezes da hipótese de E1 mora aqui: só vale com a perda máxima de factualidade (2 pontos percentuais em relação a A+, na proposta) fixada antes da execução, e compara B com A+. A hipótese de E1 passa a ser escrita em duas frases, uma por pergunta. Fica apontada, e não fechada, uma lacuna: a hipótese nula da proposta e dos slides fala de D a igual orçamento, mas só o C tem `budget_from = "B"`, e o D roda com `top_k` 5. A leitura a orçamento fixo pede um D que também receba o orçamento de B, que é uma linha de configuração e, por isso, mudança de instrumento (`CONTRIBUTING.md`, item 3), com a linha de base rodada de novo.

4. **O que cada entrega sustenta.** E1 com B(oracle) mede a arquitetura sob segmentação idealizada. O oracle é o teto das fronteiras do esqueleto e não o melhor contexto para cada pergunta (S0 e S2 passam dele em `set_rr` nas medições de E2, e uma pergunta de duas evidências pode pedir dois trechos, ambos cortados certo). E1 com o oracle não mostra que o satélite aprendeu; isso é E2. Como S1 contra S3 é a pergunta da pesquisa e S3 usa só dado público, a recomendação para o escopo da fase 1 é que S3 entre nela ao lado de S1, bloqueado hoje apenas pelo download do Wiki-727K, que quem roda baixa sob a licença dele. Se não entrar, o texto de novembro diz que a pergunta de aprendizado ficou para E2, e a conclusão da fase 1 se limita ao nível de sistema sob oracle.

5. **Segmentar não é tornar autocontido.** B corta e concatena, não reescreve: o oracle junta apenas seções adjacentes do mesmo tópico (`oracle_micro_documents`), e nenhum segmentador copia definição, reúne trechos não adjacentes ou reescreve texto. A autocontenção é uma propriedade a medir na amostra anotada que a proposta prevê, e não uma operação que B realiza. Uma versão de B que passe a fazer qualquer uma dessas operações é um braço novo e pede decisão, porque o ganho dela não se atribuiria ao treino de fronteiras.

6. **A alegação de novidade estreita, e o CrossFormer não vira braço.** Segmentação aprendida como divisor de trechos de RAG tem antecedente, com codificadores de 110M a 435M de parâmetros, o que tira "sub-bilionário" da lista do que é novo. O que segue sem medição, até onde as leituras alcançam, é o segmentador aprendido contra o estado da prática inteiro (A+: busca híbrida, janela de sentença, auto-merge e rerank) e não contra divisores por caracteres com recuperação densa simples; a igual orçamento de tokens, com o F isolando a unidade; que sinal de treino ensina o modelo, num modelo só; e a transferência para texto sem marcação estrutural e para o português. Isto estreita a última consequência da decisão 0006, que dizia que ninguém mediu topificação offline por modelo sub-bilionário contra o estado da prática, no mesmo orçamento de tokens e no mesmo harness: o que sobra dessa frase é o estado da prática inteiro, o orçamento de tokens e o harness, e não o tamanho do modelo. O CrossFormer não entra como braço: o artigo lido não informa a liberação de código ou de pesos, não controla o comprimento do trecho (então não cabe no orçamento de B sem uma regra por cima) e treinar um Longformer sob S3 sai do desenho de um satélite só (decisão 0007). Se os autores quiserem a comparação, ela é um braço novo e uma decisão nova.

7. **O AREX fica fora da proposta.** Não é baseline de nenhum dos dois níveis. Fica um cuidado para o treino do satélite: a perda e o peso da classe de fronteira são os mesmos nos quatro sinais e constam do manifesto de treino de cada um, porque onde a perda cai mexeu 8,4 pontos no AREX, a orçamento igual, o que tem o tamanho de um efeito de sinal.

## O que esta decisão não resolve

Os números dos artigos foram lidos nos PDFs e conferidos contra as tabelas, mas o carregador novo não rodou numa release real, e o formato do marcador vem do código dos autores e dos fixtures do repositório, não de um arquivo baixado. As três leituras do item 1 estão implementadas e comparadas com um modelo do código dos autores, mas nenhuma rodou numa release real: a primeira vez que alguém baixar o WIKI-50, a contagem de `anchors --load` com as duas opções se confere contra a Tabela 1, e uma diferença é defeito de um dos dois lados. Um título com ponto no meio, se a release tiver algum, o padrão de marcador dos autores corta no primeiro ponto e deixa o resto na seção como uma sentença a mais; o carregador não copia essa falha. O LumberChunker e o Meta-Chunking, que o CrossFormer cita, não foram lidos, e o D a orçamento de B continua por decidir.

## Texto para a próxima revisão do paper

Os rótulos B, F, S1 e S3 são os da revisão que as decisões 0006 e 0007 já pedem.

Na introdução, no lugar da frase que começa em "O que permanece inexplorado":

```latex
Segmentação semântica aprendida como divisor de trechos para RAG já tem antecedentes
\citep{ni2025crossformer}, avaliada contra divisores por regra e por LLM com um número
fixo de trechos recuperados. O que permanece sem medição é a frente complementar: fazer
um modelo pequeno reestruturar o corpus \emph{offline} em micro-documentos por tópico e
selecionar os relevantes em tempo de consulta, de modo que o gerador receba menos tokens,
e compará-lo ao estado da prática inteiro (busca híbrida, janela de sentença, auto-merge
e rerank), a igual orçamento de tokens, isolando que sinal de treino ensina esse modelo a
decidir a fronteira.
```

Nos trabalhos relacionados, um parágrafo novo:

```latex
A segmentação de texto por tópico como aprendizado supervisionado foi formulada por
\citet{koshorek2018segmentation}, que usam os títulos de seção da Wikipédia como rótulo
de fronteira em 727 mil documentos e avaliam com $P_k$, uma medida de erro de segmentação
(menor é melhor); é a referência do sinal S3 deste projeto. \citet{ni2025crossformer}
treinam no mesmo conjunto um modelo com fusão entre os segmentos do documento e o usam
como divisor de trechos em RAG, com vantagem de 0,37 e 0,80 ponto sobre o melhor divisor
por regra na média de oito conjuntos do LongBench, recuperando 3 e 5 trechos. Esse desenho
fixa o número de trechos e não os tokens entregues ao gerador, não compara com busca
híbrida nem rerank e usa um único sinal de treino, de modo que não responde às perguntas
deste projeto sobre a unidade de recuperação a igual orçamento (B contra F) e sobre o sinal
de treino (S1 contra S3).
```

Em E1, no lugar da frase "Hipótese: B preserva factualidade dentro de 2 pontos percentuais de A+ com compressão de 2 a 5 vezes e supera C e D no mesmo orçamento":

```latex
Duas hipóteses, para duas perguntas. A orçamento fixo, B supera os controles que recebem
os mesmos tokens que ele (C e F), especialmente em multi-hop; D só entra nessa leitura
quando recebe também o orçamento de B. A qualidade tolerada, fixada antes da execução em
uma perda máxima de 2 pontos percentuais de factualidade em relação a A+, B entrega de 2
a 5 vezes menos tokens ao gerador do que A+.
```

E a entrada para o `references.bib`:

```bibtex
@article{ni2025crossformer,
  title={{CrossFormer}: Cross-Segment Semantic Fusion for Document Segmentation},
  author={Ni, Tongke and Fan, Yang and Zhou, Junru and Wu, Xiangping and Chen, Qingcai},
  journal={arXiv preprint arXiv:2503.23671},
  year={2025}
}
```

## Correção de 2026-10-08, depois do primeiro download

Duas frases desta decisão estavam erradas, e o primeiro download do Wiki-727K e do WIKI-50 as mostrou.

**A Tabela 1 de Koshorek não tem coluna do WIKI-50.** As colunas dela são WIKI-727K, CHOI, MANIFESTO, CITIES e ELEMENTS. A conferência da contagem que o item 1 e a seção "O que esta decisão não resolve" atribuem ao WIKI-50 vale para o Wiki-727K. Sobre uma amostra uniforme do split `train` (5.826 de 582.160 artigos, `scripts/koshorek_subset.py`), a leitura `KOSHOREK_READING` deu 3,458 segmentos por documento e 13,82 sentenças por segmento, contra 3,48 e 13,6 da tabela; sem `drop_preface` o número de segmentos sobe cerca de 1 (no WIKI-50, 4,48 contra 3,54 com a preface descartada), que é o que a leitura sem preface previa. O WIKI-50 não tem contagem publicada na Tabela 1 com a qual se conferir. A parte "primeira vez que alguém baixar o WIKI-50" do texto acima fica, portanto, cumprida para o Wiki-727K e sem equivalente para o WIKI-50.

**O carregador não separava os splits.** O Wiki-727K vem em `train`, `dev` e `test`, e `load_anchor` lia a árvore inteira em ordem de caminho, em que `dev` vem antes de `test` e `test` antes de `train`: `limit=N` devolvia os N primeiros artigos do dev, e uma carga sem limite punha o teste em qualquer treino. `load_anchor(..., split=)` lê um subdiretório da release, e o S3 treina em `train`, escolhe em `dev` e é pontuado em `test` e no WIKI-50.

**O ponto do Python 2 está resolvido.** O código dos autores é Python 2, e a dúvida era se o `\w` com que ele decide que uma linha não tem palavra era só ASCII, o que descartaria linhas de letras não-ASCII que o carregador daqui mantém. `extract_sentence_words` (`text_manipulation.py`, lido em 2026-10-09) troca os tokens especiais por vazio e tokeniza com `RegexpTokenizer(r'\w+')` do NLTK, cujos sinalizadores padrão incluem `re.UNICODE`; o `\w` deles é, portanto, Unicode como o do Python 3, e a leitura do carregador coincide. O que ainda não foi conferido é a lista exata de tokens especiais (`wiki_utils.get_special_tokens`, que não foi lida).
