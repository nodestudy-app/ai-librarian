# Seletor treinado e o satélite nos dois papéis: desenho do item 2b.4

Data: 2026-11-28. Documento de desenho, não decisão; a [decisão 0022](../decisions/0022-o-seletor-treinado-e-o-mesmo-satelite-ajustado-em-relevancia.md) (rascunho) registra só o que este texto fixa. Nada aqui rodou: nenhum ajuste, nenhum braço, nenhuma chamada de API. Os tempos são medidos onde a fonte é citada e estimados no resto, com a conta ao lado.

Siglas, como no resto do repositório: **B** (segmentação por tópico com o satélite, cada tópico um micro-documento, e um seletor que escolhe as unidades sob `top_k` 5), **C** (chunks fixos com busca híbrida e rerank, `top_k` ajustado ao orçamento de tokens de B), **F** (a página como unidade, com o mesmo seletor e o mesmo orçamento de B), **S0** (satélite sem ajuste), **S1** (satélite ajustado nos rótulos exatos do esqueleto sintético), **S2** (auto-destilação de S0), **S3** (satélite ajustado nas fronteiras humanas de seção do Wiki-727K), **oracle** (as fronteiras do esqueleto do gerador). O piso é o lexical de `librarian/catalogue.py` (`select`), que entrega 20 candidatas (`CANDIDATE_K`) ao seletor.

Siglas novas deste item, para os seletores de B e F:

| sigla | o que é | treino |
|---|---|---|
| lexical | a ordem do próprio piso | nenhum |
| Z | o seletor do satélite de hoje: o `laya-multilingual` sem ajuste respondendo `noul_answers_en` por candidata (`LayaSelector`) | nenhum |
| CE | o cross-encoder `ce:cross-encoder/mmarco-mMiniLMv2-L12-H384-v1@1427fd65…` (`RerankerSelector`), o seletor forte padrão | nenhum aqui |
| R | o seletor treinado: o mesmo Laya, LoRA r16 e cabeça, ajustado em relevância pergunta-unidade a partir de S0 | pares de relevância |
| Rh | R só com a cabeça de decisão ajustada (cabeça, `type_emb`, `scorer`), sem LoRA | pares de relevância |
| T3 | o checkpoint de S3 perguntado sobre relevância, sem ajuste de relevância (diagnóstico de transferência) | só o de S3 |
| M3 | o satélite combinado: um só delta (LoRA e cabeça) ajustado ao mesmo tempo nas janelas de fronteira de S3 e nos pares de relevância; segmenta com a pergunta de fronteira e seleciona com a de relevância | janelas de S3 e pares de relevância |

## 1. A pergunta

**A igual orçamento e sobre as mesmas candidatas do piso, o satélite ajustado em relevância pergunta-unidade (R) ordena as unidades de B melhor do que o satélite sem ajuste (Z) e tão bem quanto o cross-encoder (CE)? Com esse seletor, B passa a superar C (chunks fixos no orçamento de B) e F (página como unidade) no corpus por LLM? E um único delta do satélite (M3) segmenta e seleciona sem perder, em nenhum dos dois papéis, para dois deltas separados (S3 como segmentador e R como seletor)?**

São três perguntas encadeadas, e só a primeira é condição das outras: se R não passar de Z, a pergunta do combinado perde o objeto; se R não alcançar CE, a decisão 0007 (item 5) manda trocar o seletor nos dois braços, B e F, porque o desenho exige um seletor só, não que seja o Laya.

**Por que ela importa depois da 2a.** O [resultado da 2a](../resultados/2026-11-28-fase-2a.md) mudou o peso das partes. O seletor pesa mais que a unidade: com o seletor lexical, B perde de C por 0,08 a 0,26 em `fact_rr` e ganha de F por 0,16 a 0,41, porque F sofre com esse seletor; com Z, B fica a menos de 0,02 de C (não inferior) e empata com F nas factuais. A vantagem de B sobre C que sobrevive está nas multi-hop (+0,07 a +0,12 em `fact_set_rr` com Z, estável nos cinco catálogos). Se é o seletor que move o resultado, o próximo ganho possível de B está nele, e um seletor treinado é a alavanca mais barata do repositório: usa o mesmo modelo e o mesmo código de ajuste de S1 e S3.

Há duas razões a mais. A primeira é a alegação de produto: a 0007 diz que o argumento prático que sobra é rodar local e poder ajustar. Um satélite de 322M que segmenta e seleciona com um só delta, e não perde para um cross-encoder aberto, é essa alegação medida; sem isso, o seletor do satélite é um reranker pior que o disponível. A segunda é o que a 2a já respondeu e o que não: as células S0 × Z e S2 × Z da 2a são o satélite nos dois papéis ao mesmo tempo, mas sem ajuste em nenhum (duas instâncias dos mesmos pesos, com perguntas diferentes). O que o adendo da 0016 dizia "não medido" está medido para o satélite sem ajuste. O que segue sem medida é o satélite **ajustado** nos dois papéis, e o mesmo delta servindo a ambos.

**O que o template não responde.** Nas factuais do template, C tem `fact_rr` = 1 em toda pergunta (a pergunta repete o fato) e B com Z já está entre 0,98 e 0,998 (decisão 0019, tabela); o seletor treinado não tem espaço para mostrar ganho ali, só para mostrar que não piora. O template responde nas multi-hop (poder baixo: só 19 de 80 documentos têm multi-hop) e serve de controle. A leitura principal é a do corpus por LLM (2b.1), em que a pergunta vem nas palavras de um estudante e não cita o fato.

## 2. O que é o seletor treinado

### Tarefa

Relevância binária por par (pergunta, unidade): "o trecho responde à pergunta?". É a pergunta que Z já faz, `noul_answers_en` de `SELECTION_QUESTIONS` (`segmenter/questions.py`), com o mesmo estado que `LayaSelector.scores` monta (`Question: <pergunta>\nPassage: <texto da unidade com espaços normalizados>`). A saída usada é a margem entre as duas opções, e ela só ordena: o seletor nunca corta por limiar, então temperatura e limiar são gravados no manifesto, mas não entram em nenhuma execução. A redação da pergunta (as duas polaridades registradas) é escolhida no corpus de desenvolvimento por MRR das candidatas, como S0 escolheu a de fronteira, e fica fixa em todo ajuste.

O par de treino é tirado do mesmo lugar em que o seletor trabalha: para cada pergunta de treino, o piso (`select`, 20 candidatas) sobre o catálogo do corpus de treino, montado com o segmentador da célula. As negativas são, portanto, as negativas difíceis que o seletor vê na execução, e as positivas que o piso não traz nunca entram. Isso é proposital (o seletor só reordena o que o piso entrega), e por isso o relatório de cada corpus grava a revocação do piso em 20, que é o teto de qualquer seletor de B e F.

### Dados de treino, com o rótulo e de onde ele vem

| fonte | documentos | rótulo positivo | de onde vem o rótulo |
|---|---|---|---|
| corpus template de treino, `runs/train` (semente 101, 200 documentos) | todos, nas dobras por tópico (abaixo) | a unidade carrega, palavra por palavra, a frase de um fato da pergunta (`facts_carried`, o critério de `fact_rr` da 0016); numa multi-hop, qualquer um dos dois fatos | exato, do esqueleto do gerador (o análogo de S1: sintético, gratuito) |
| corpus por LLM, uma partição de treino gerada à parte (semente própria, cerca de 20 documentos por língua) | todos, nas dobras por tópico | a unidade contém uma frase que o verificador da regra 2 rotulou `fact:<k>`, com `k` um fato da pergunta, em qualquer documento (os rótulos por frase estão em `sections.json`, última checagem da página) | de modelo: o verificador `gpt-6-luna` da decisão 0020 |
| corpus de desenvolvimento template, `runs/dev` | | o mesmo do template | escolha da redação, da época e da dobra; nunca de teste |

Ficam fora do treino, do desenvolvimento e de qualquer escolha: os seis catálogos da 2a (sementes 20261201 a 20261206) e a partição de avaliação do corpus por LLM. c1, c2 e c3 (piloto e replicação da 2a) também ficam fora, para que o piloto da 2b.4 possa rodar neles sem ter sido visto.

O rótulo do corpus por LLM é por fato, e não por página de origem, pela mesma razão que levou a 0016 a `fact_rr`: o banco é comum (o v2 tem cerca de 5,8 cópias de cada fato em 40 documentos), e rotular como negativa a cópia do fato em outro documento ensinaria o seletor a errar. A página de origem (`expect_pages`) fica gravada ao lado e serve para uma leitura de sensibilidade. Cada par carrega `label_source` (`template-fact-sentence`, `llm-verifier-fact`, `llm-source-page`), e o manifesto conta os pares por fonte.

Desequilíbrio de classe: das 20 candidatas, de 1 a 3 costumam ser positivas. A perda é a entropia cruzada de sempre, sem peso de classe, como nos quatro sinais (0011, item 7); a taxa de positivas fica no manifesto.

### O sinal

Há dois eixos, e o desenho separa os dois para não repetir o confundimento que a 0007 tirou de E2.

1. **De onde vem o rótulo de relevância** (tabela acima): exato e sintético (template) ou de modelo (verificador, no corpus por LLM). O treino padrão usa os dois juntos. Uma ablação descritiva treina só no template e avalia no corpus por LLM, porque responde se o seletor pode ser treinado sem gerar corpus por LLM de treino, que é o item mais caro.
2. **Sobre que pesos o seletor se apoia**: S0 (R e Rh), o checkpoint de S3 sem ajuste de relevância (T3) ou um delta ajustado nos dois ao mesmo tempo (M3). É o eixo de S1 contra S3 do seletor: a pergunta é se o pré-ajuste em fronteiras humanas transfere para relevância (T3 contra Z) e se ajustar as duas tarefas no mesmo delta custa a alguma delas (M3 contra S3 + R).

Um sinal humano de relevância, o análogo de S3 para o seletor, existe em dado público: as perguntas do QASPER com os parágrafos de evidência anotados por pessoas. Ele fica fora deste desenho, porque o pedido limita os dados ao template e ao corpus por LLM, e o QASPER já é âncora de avaliação de segmentação (seria preciso garantir artigos disjuntos). É uma decisão do usuário (seção 7).

S1 (sintético) como base do combinado, M1, não entra: no template S1 satura, e no corpus por LLM o S1 é a pergunta da 2b.3. Se a 2b.3 mostrar S1 à frente de S3 no corpus por LLM, M1 entra no lugar de M3, com o mesmo código.

### Arquitetura

O mesmo `laya-multilingual` (322M, revisão `55cf4c4e`) de S0 a S3, com o mesmo ajuste de `LayaBoundaryModel.fit`: LoRA r16, α 32, dropout 0,05 nas projeções `attn.Wqkv`, `attn.Wo`, `mlp.Wi` e `mlp.Wo` do encoder; cabeça de decisão, `type_emb` e `scorer` ajustados por inteiro; o resto congelado (o embedding de 256 mil tokens incluído). AdamW, lr 2e-4 nos adaptadores e 1e-4 na cabeça, aquecimento linear de 10% e decaimento, decaimento de peso 0,01, corte de gradiente 1,0, 3 épocas, a época de menor perda de desenvolvimento. Rh é o mesmo ajuste sem `enable_lora`. M3 é um ajuste só, com os pares de relevância e as janelas de fronteira de S3 (os mesmos 128 artigos do `train` do Wiki-727K, `--anchor-dev-docs 20`, leitura da 0021) embaralhados nos mesmos lotes, cada item com a sua pergunta; a época é escolhida pela soma das duas perdas de desenvolvimento, e a temperatura e o limiar de fronteira são calibrados nas janelas de desenvolvimento, como em `calibrate`.

O contexto do Laya é de 1024 tokens, cerca de 970 de estado depois do cabeçalho da pergunta (`scripts/window_lengths.py`). Uma unidade do corpus por LLM pode passar disso (páginas de 500 palavras, unidades de B com mais de uma página); `build_sequence` corta o fim do estado. O seletor passa a contar esses cortes, como `RerankerSelector` já conta os do cross-encoder, que corta em 512.

## 3. A combinação segmentador e seletor: o que muda no código

Nenhum braço muda de forma: o catálogo de B é montado pelo segmentador, o piso entrega 20 candidatas e o seletor as ordena, como hoje (`ai_librarian/cli.py`). O que muda:

1. **A pergunta por item, e não por instância** (`segmenter/laya.py`). Hoje uma instância de `LayaBoundaryModel` é um par (pesos, pergunta), e `fit` só aceita janelas de fronteira (`_item(window)`). Passam a existir `margins_of_states(states, question=None)` e `margins(windows, question=None)`, com a pergunta da instância como padrão (o comportamento de hoje não muda), e um `fit_items(train, dev)` sobre itens já montados, cada um com estado, pergunta e rótulo; o rótulo vira opção pela `boundary_option` da pergunta do item. `fit` passa a montar itens e chamar `fit_items`, para que S1 e S3 continuem a rodar o mesmo caminho e regenerar igual (um teste confere os mesmos parâmetros depois de um passo com semente fixa).
2. **Um só lugar monta o estado de seleção.** A string `Question: …\nPassage: …` sai de `LayaSelector.scores` para uma função (`selection_state`) que o treino e a execução chamam, para que não possam divergir.
3. **Os pares de relevância** (`ai_librarian/librarian/relevance.py`, novo, sem torch). Dado um corpus, um segmentador e as perguntas, monta os pares pelo piso, com rótulo, `label_source`, documento e tópico; aplica as dobras por tópico (a seção 6) e recusa qualquer corpus cujo manifesto tenha semente de um catálogo de avaliação. Testado sem modelo.
4. **O ajuste do seletor** (`segmenter/train.py`): `fit_selector` com os mesmos hiperparâmetros, ou `fit_signal` com `task="relevance"`; `--task relevance|boundary+relevance` em `satellite fit`. O manifesto ganha `task` (padrão `boundary`, de modo que os manifestos gravados continuam a ler) e, para o combinado, as duas perguntas; `data` grava corpora, sementes, documentos, dobra, tópicos excluídos, segmentador que montou as unidades e pares por fonte de rótulo; a calibração do seletor grava AUROC e MRR das candidatas de desenvolvimento.
5. **O seletor carrega um checkpoint** (`librarian/selector.py`): `laya@<diretório>` em `make_selector`, que reconstrói o modelo por `LayaBoundaryModel.load`. `describe()` passa a trazer `task`, a redação da pergunta e o sha256 de `trained.safetensors`, porque é o `describe()` que a trava de F confere contra `budget_B.selector.json`: sem o hash, um F com o delta da outra dobra passaria. `LayaSelector` ganha `stats()` e `note_sent()` (unidades cortadas no contexto), como `RerankerSelector`.
6. **O combinado.** Para medir, basta carregar o mesmo diretório duas vezes, uma como segmentador (`--segmenter s3 --checkpoint <M3>`, a pergunta de fronteira, o limiar do manifesto) e outra como seletor (`--selector laya@<M3>`, a pergunta de relevância): o resultado é o mesmo de uma instância compartilhada. A instância compartilhada (um modelo na memória, a pergunta por chamada) é otimização e serve só para a medida de memória e latência do produto; ela entra com um teste de que as margens são iguais às das duas instâncias. `load_segmenter` continua a exigir que o manifesto diga `s3`, e o combinado diz `s3` com `task` `boundary+relevance`.
7. **A grade** (`scripts/sweep_2b4.py`, novo, no molde de `sweep_2a.py`): células, dobras e sementes; cada execução de uma dobra só pontua as perguntas dos tópicos que aquela dobra não viu, e a junção das duas dobras dá a avaliação completa; `--gpu-selectors` como na 0019.

## 4. Comparações, métricas, corpora e sementes

Todas a igual orçamento no sentido da 0011: C e F recebem os tokens que B enviou (`--exact-budget truncate`), e F roda sob o seletor de B. As comparações entre seletores dentro de B (R contra Z, contra CE) não são a igual orçamento por construção, porque B envia `top_k` 5 unidades e o seletor muda quais; os tokens enviados ficam ao lado de cada diferença.

| comparação | o que responde |
|---|---|
| B(R) − B(Z), mesmo segmentador | ajustar o seletor melhora a ordem |
| B(R) − B(CE) | o satélite treinado alcança o reranker aberto (0007, item 5) |
| B(R) − C | com o seletor treinado, a unidade por tópico supera o chunk fixo |
| B(R) − F(R) | a mesma pergunta isolando a unidade, sob o mesmo seletor |
| B(Rh) − B(R) | o encoder precisa mexer, ou basta a cabeça |
| B(T3) − B(Z) | o ajuste em fronteiras humanas transfere para relevância sem treino de relevância |
| B(M3 nos dois papéis) − B(S3 + R) | um delta só custa à seleção (não inferioridade) |
| AUROC de fronteira de M3 − S3 | um delta só custa à segmentação (não inferioridade) |

Segmentadores: oracle (isola o seletor da segmentação) e S3 (o checkpoint que a 2b.2 e a 2b.3 fixarem). Os de S0 e S2 com Z já estão na 2a e não se refazem no template.

**Corpus template.** Avaliação nos cinco catálogos confirmatórios da 2a (sementes 20261201 a 20261205, 40 documentos cada). Métricas: `fact_rr` nas factuais (B − C como não inferioridade, δ = 0,05, como na 0017, porque C está no teto), `fact_set_rr` nas multi-hop e `contained_rr` nas factuais. As células de lexical, Z e CE sob o oracle já existem na 2a; refazem-se no commit da 2b.4 (custa minutos) e se conferem contra os relatórios gravados, para que todas as células da comparação venham do mesmo código.

**Corpus por LLM.** Avaliação na partição confirmatória da 2b.1, por língua. `fact_rr` não existe ali (0016); a métrica principal é `contained_rr` nas factuais e `set_rr` nas multi-hop, exploratória. Ao lado, uma métrica nova e exploratória, `verifier_fact_rr`: a posição do primeiro trecho com uma frase rotulada `fact:<k>` de um fato da pergunta, em qualquer documento, que corrige o falso negativo da cópia do fato em outro documento e depende do verificador. A factualidade das respostas entra pelo protocolo da 2b.5 ([`factualidade-desenho.md`](factualidade-desenho.md)) em cinco execuções sob S3: B(R), B(Z), B(CE), C e F(R), com uma semente de ajuste (20260915), descritiva enquanto a regra de decisão da 2b.5 não estiver registrada.

**Família proposta para o pré-registro da 2b.4.** No corpus por LLM, `contained_rr` nas factuais: {B(R) − B(Z), B(R) − B(CE), B(R) − C, B(R) − F(R)} × {oracle, S3}, oito células, Holm, as quatro leituras da 0017 (B acima, B abaixo, equivalente por TOST, inconclusiva) com δ = 0,05. Separada, a família do combinado, de não inferioridade: B(M3) − B(S3 + R) em `contained_rr` (δ = 0,05) e AUROC de M3 − S3 no WIKI-50, no Choi, no QASPER e nas fronteiras do corpus por LLM (δ a fixar; sugestão 0,02). O template é replicação e controle, com as mesmas células sem teste.

**Sementes e intervalos.** Cada configuração treinada (R, Rh, M3) é ajustada com três sementes (20260915, 20261211, 20261212) em cada uma das duas dobras de tópico: seis ajustes por configuração. A semente move a ordem dos lotes e a inicialização dos adaptadores; os pares são todos usados, sem sorteio. O intervalo é o bootstrap em dois níveis da 0021 (sementes com reposição e, dentro delas, documentos), com 50 000 reamostras nas células do pré-registro, e o intervalo só por documentos ao lado. A partição de treino do corpus por LLM tem semente própria, distinta das da 2b.1 (sugestão: 20261221).

## 5. Custo em GPU e tempo

Referências medidas: o ajuste de S3 com 128 artigos (7.748 janelas, 3 épocas, 1.455 passos) levou de 211 a 344 s numa A4000, com pico de 7,0 GB (`experiment/results/2026-11-28-curva-s3/times.tsv` e manifestos), cerca de 70 itens por segundo com estados de 110 a 170 tokens; B com Z em GPU leva 27 s por execução de 40 documentos e F com Z, 23 s (README da rodada da 2a); a avaliação de segmentação de um checkpoint nas quatro âncoras, cerca de 110 s.

Estimativas (a conta está na linha; a primeira coisa a rodar é um ajuste cronometrado, que as substitui):

| item | conta | GPU |
|---|---|---|
| pares do template por dobra | cerca de 1.270 perguntas em 200 documentos × 20 candidatas ÷ 2 dobras ≈ 12.700 pares, estados do tamanho das janelas de S3: 12.700 × 3 ÷ 70 | ~9 min |
| pares do corpus por LLM por dobra | 40 documentos × ~7 perguntas × 20 ÷ 2 ≈ 2.800 pares, estados de ~900 tokens (cerca de 7 vezes o custo de uma janela): 2.800 × 7 × 3 ÷ 70 | ~14 min |
| R, um ajuste | as duas linhas acima | ~25 min |
| R, seis ajustes | 2 dobras × 3 sementes | ~2,5 h |
| Rh, seis ajustes | só a cabeça recebe gradiente, cerca de um terço | ~0,8 h |
| M3, seis ajustes | R mais as 7.748 janelas de S3 (~6 min) | ~3,1 h |
| T3 | nenhum ajuste | 0 |
| avaliação de segmentação de M3 | 6 × 110 s | ~11 min |
| **ajustes, total** | | **~6,5 h de GPU** |
| template, avaliação | por catálogo ~35 pares B+F com seletor em GPU (5 configurações treinadas × 6 ajustes, mais Z, CE, T3 e lexical sob S3 e M3) × 50 s; 5 catálogos | ~2,5 h |
| corpus por LLM, avaliação | as mesmas ~35 pares por língua, com o seletor cerca de 6 vezes mais lento (estados ~6 vezes maiores) e a segmentação de S3 e M3 em GPU; 2 línguas | ~7 h |
| **avaliação, total** | | **~9,5 h de GPU** |

No total, cerca de 16 horas de GPU, ou de 5 a 6 horas de relógio nas três A4000 (lab3, lab5, lab6), mais minutos de CPU para C. Com estados de ~900 tokens, o lote de 16 não cabe nos 16 GB da A4000; o ajuste usa `micro_batch` 4, que não muda a atualização. Fora da GPU: a partição de treino do corpus por LLM (cerca de 20 documentos por língua) leva perto de 4 horas de escrita e filtro pelas assinaturas do autor, pela proporção do teste v2 da 0020 (58,5 minutos para 5 documentos por língua), sujeita ao limite de requisições; e a factualidade das cinco execuções, pelo protocolo da 2b.5, até cerca de 560 chamadas por execução e língua, isto é, até 5.600 chamadas.

## 6. Riscos

- **Vazamento entre treino e avaliação pelo banco de fatos.** É o risco principal. O template tira todos os fatos do mesmo banco de 24 por língua, e a pergunta é `Sobre {título}: {fato}`: um seletor treinado em `runs/train` já viu cada pergunta de avaliação e a página que a responde, quase palavra por palavra, embora os documentos sejam outros. O banco v2 do corpus por LLM tem os mesmos seis tópicos. Excluir os catálogos de avaliação não basta. Mitigação: duas dobras por tópico, cruzadas nos dois corpora, com três tópicos em cada e uma área de cada lado (sugestão: {`cauchy_sequences`, `expectation`, `limiting_reagent`} e {`supremum`, `estimators`, `gas_laws`}); cada pergunta de avaliação é pontuada pelo seletor da dobra que não viu o tópico dela, e as unidades dos tópicos excluídos saem do treino também como negativas. Custo: uma multi-hop cujos dois tópicos caem em dobras diferentes não tem seletor limpo (cerca de 60% delas, se os pares de tópicos fossem uniformes); ela é pontuada à parte, como leitura contaminada, e a família multi-hop, que já tinha poder baixo, encolhe. Um seletor sem dobra fica como linha de teto, marcada.
- **O seletor aprende a casar o fato literal.** No template, a positiva carrega a frase da pergunta; o que R aprende ali pode ser casamento lexical, que transfere mal para a pergunta parafraseada do corpus por LLM. A ablação "só template" mede isso.
- **O teto de C.** Nas factuais do template B − C não pode ser positivo, e Z já está perto de 1 em `fact_rr`. Se C também ficar perto do teto em `contained_rr` no corpus por LLM, onde a busca híbrida e o rerank de C são fortes, B − C não terá espaço em lugar nenhum, e o que a 2b.4 pode afirmar se reduz a R contra Z e CE e à não inferioridade do combinado. A 2b.1 mede o nível de C antes; o pré-registro da 2b.4 espera por ele.
- **O piso como gargalo.** B e F reordenam as 20 candidatas do piso lexical; C usa busca híbrida. No corpus por LLM a pergunta do estudante pode não casar lexicalmente com a página, e a revocação do piso em 20 limita qualquer seletor. Ela é medida sem GPU, antes de qualquer ajuste; abaixo de um piso que o usuário fixe, aumentar `CANDIDATE_K` ou trocar o piso é mudança de instrumento de B e F e pede decisão.
- **Dependência do corpus por LLM.** A leitura principal mora num corpus que ainda não existe além de dez documentos de teste, com o banco v2 não revisado pelo autor e um verificador que não passou no critério de falso positivo (0020). O rótulo de treino do corpus por LLM vem desse verificador. A partição de treino é geração a mais, com semente própria, e compete em cota com a partição de avaliação. Se a 2b.1 atrasar, a 2b.4 roda só a parte do template, que é controle, e nenhuma conclusão sobre B contra C sai dela.
- **Comprimento de contexto desigual.** CE corta em 512 tokens e o Laya em cerca de 970; no corpus por LLM, R contra CE mistura qualidade do modelo com quanto texto cada um lê. Os dois seletores gravam as unidades cortadas, e o texto diz isso se a diferença vier daí.
- **Dispositivo.** R, Rh, T3, M3 e Z rodam em GPU (bf16), como na 0019; CE rodou em CPU na 2a. Para R − CE no mesmo dispositivo, B(CE) e F(CE) rodam em GPU na 2b.4 (o piso de B é lexical, então só o cross-encoder muda de dispositivo), com uma célula repetida em CPU como referência; C continua em CPU.
- **Transferência negativa no combinado.** Ajustar relevância no mesmo delta pode piorar a fronteira; por isso a família de não inferioridade lê as duas tarefas, e não só a recuperação.
- **Leitura escolhida depois.** A família e as margens se registram antes de rodar, como na 0017; o que se escolher depois descreve, não testa (adendo da 0016).

## 7. O que precisa de decisão do usuário

1. **As configurações que entram.** Recomendação: R, Rh e M3 treinados; T3 como diagnóstico sem custo; M1 fora até a 2b.3.
2. **Os dados de treino.** Template de treino e uma partição de treino do corpus por LLM (quantos documentos por língua, a semente), ou só o template. E se o sinal humano de relevância do QASPER entra como "S3 do seletor".
3. **O controle de vazamento.** Duas dobras por tópico (recomendado, com a partição sugerida na seção 6) ou nenhuma, e o que fazer com as multi-hop de tópicos em dobras diferentes.
4. **O rótulo no corpus por LLM.** O fato rotulado pelo verificador em qualquer documento (recomendado) ou a página de origem.
5. **O checkpoint de S3** que serve de segmentador e de base de M3: 128 ou 256 artigos, e qual semente da curva da 0021.
6. **A família confirmatória, as margens e o pré-registro.** As oito células e a família do combinado da seção 4, δ = 0,05 em `contained_rr`, o δ do AUROC (sugestão 0,02), e se a 2b.4 ganha um pré-registro próprio no molde do da 2a (recomendado).
7. **As sementes.** Três por configuração e dobra, com o bootstrap em dois níveis, ou uma.
8. **O cross-encoder.** Em GPU na 2b.4 (recomendado) e, no corpus por LLM, se ganha uma variante que lê a unidade em janelas de 512 e fica com a maior nota, que é outro instrumento.
9. **O piso.** O valor mínimo de revocação em 20 abaixo do qual a 2b.4 para e o piso é revisto.
10. **A factualidade.** As cinco execuções sob S3 com uma semente, dentro do orçamento de chamadas da 2b.5, ou nenhuma.
11. **A ordem.** Rodar já a parte do template como piloto (sem dependência do corpus por LLM: os ajustes só com os pares do template, cerca de 2,7 horas de GPU, e a avaliação nos cinco catálogos, cerca de 2,5 horas) ou esperar a 2b.1.
