# E1 e E2 no corpus template, 2026-11-20

O que esta primeira rodada mostra é pequeno e vale ser dito antes dos números: sobre 40 documentos do corpus template, com embedder e reranker abertos e o seletor lexical, o braço B com segmentação pelo oracle fica abaixo de C, de A+ e de D, e acima só do controle de unidade F, por uma diferença de 0,026 em `contained_rr`. A distância até C vem mais do primeiro estágio lexical de B do que da unidade, e o chunk fixo de todos os outros braços é aqui a própria página, porque o template não tem página que passe de 468 caracteres. Com o satélite como seletor, B sobe para 0,1932 e empata com F (diferença de −0,0003 [−0,0362; +0,0354]): a seleção pelo modelo vale 0,08 e a unidade topificada, nada que se detecte. O sinal S1 satura nesse corpus, de modo que ele não responde se o treino em sintético compra algo acima do que é de graça. Nada aqui é resultado do corpus v1 (o writer por LLM ainda não gerou os 40 documentos por língua) nem de texto humano, e nenhuma frase do texto final deve citar estes números como se fosse. Eles são a primeira medição com modelos de verdade do caminho inteiro, e o que ela aponta é onde o próximo passo deve gastar esforço.

Todo número abaixo está nos relatórios de [`experiment/results/2026-11-20-corpus-template/`](../../experiment/results/2026-11-20-corpus-template/README.md), com os comandos que os regeneram. Cada relatório grava a semente, o tamanho, o hash do corpus, os provedores e o commit. O pacote rodou no código de `e9cea28`, o `main` do dia; os relatórios nomeiam `4fb52e2`, um commit local que só acrescenta a data da decisão 0012.

## O instrumento

O corpus é `runs/c1`: 40 documentos em português, densidade mista, quatro páginas, semente 20260915, writer `template-1`, banco de fatos `e089703a`, com 285 itens, 227 de uma página e 58 `multi_hop`. Nos documentos densos há 60 fronteiras de tópico por construção; os documentos rasos têm um tópico só e nenhuma fronteira, de modo que o Pk neles não diz nada e os relatórios o separam por densidade.

Os braços A, A+, C e D rodaram no caminho de recuperação do repositório com o embedder `paraphrase-multilingual-MiniLM-L12-v2` e o reranker `mmarco-mMiniLMv2-L12-H384-v1`, ambos Apache-2.0 e fixados por revisão, e o contexto de D foi a linha `section`, sem modelo. B e F usam o piso lexical do catálogo como seletor, de modo que o satélite entra em B só como segmentador. O satélite é o `laya-multilingual` na revisão `55cf4c4e`, treinado em CPU, e a pergunta escolhida no desenvolvimento foi `noul_same_en`.

## E1, sob o oracle

A tabela abaixo é `e1.md` do relatório, com `contained_mrr` como métrica principal da decisão 0013 e os tokens enviados ao lado, porque `contained_rr` premia o tamanho do trecho.

| braço | `contained_mrr` | `page_mrr` | `set_coverage` | `set_mrr` | tokens enviados |
|---|---|---|---|---|---|
| B (oracle) | 0,109 | 0,1008 | 0,1121 | 0,0 | 353,8 |
| F | 0,0832 | 0,0832 | 0,0862 | 0,0034 | 320,6 |
| A | 0,1986 | 0,1986 | 0,0517 | 0,0 | 235,5 |
| A+ | 0,2094 | 0,2087 | 0,1638 | 0,0695 | 678,1 |
| C | 0,2119 | 0,2119 | 0,0948 | 0,0 | 324,5 |
| D | 0,2186 | 0,2186 | 0,1552 | 0,0034 | 247,7 |

Na leitura a orçamento fixo, B menos C dá −0,1028 em `contained_rr` com intervalo [−0,1449; −0,0609], e B menos F dá +0,0258 [+0,0088; +0,0423]. B menos C compara sistemas inteiros: C recupera pela busca híbrida densa e B pelo piso lexical do catálogo, então a diferença de −0,1028 mistura a unidade com o primeiro estágio. B menos F compara só a unidade, porque F usa o mesmo seletor, o mesmo orçamento e a página como unidade: a unidade topificada recupera um pouco melhor que a página, e a diferença é pequena. Entre F e C só o primeiro estágio muda (F 0,0832, C 0,2119), de modo que o piso lexical custa cerca de 0,13 em `contained_mrr` neste corpus, e é ele, mais que a unidade, que põe B abaixo de C. Na leitura de qualidade tolerada, B menos A+ dá −0,1004 [−0,1435; −0,0589], e A+ envia o dobro dos tokens de B.

O "chunking fixo" desta rodada é a página. O corte de 2000 caracteres com 300 de sobreposição nunca corta nada aqui: o corpus tem 160 páginas de 243 caracteres em média, no máximo 468, e A, C, D e F indexam 160 chunks, um por página (`index.chunks` em `e1/A.json`, `catalogue_size` em `e1/F.json`). Isso muda o que B contra C e B contra F querem dizer: não é a unidade topificada contra um corte que quebra raciocínios, e sim contra a página inteira, e o que varia em B é se páginas adjacentes do mesmo tópico se fundem (100 unidades sob o oracle) ou se dividem além da página (175 sob S0).

Dois limites de leitura valem para toda a tabela. Os níveis absolutos são baixos, entre 0,08 e 0,22, porque o corpus template repete frases entre documentos e a busca densa empata em cosseno exato. E C e F nunca passam do orçamento de B por regra (`match_budget` toma o maior k que cabe), então enviam cerca de 10% menos tokens que ele: 320,6 e 324,5 contra 353,8. A favor de B nessa comparação, não contra.

## E2, os sinais contra o oracle

O mesmo satélite sob três sinais, medido nas fronteiras do oracle sobre os 40 documentos de `c1`, com a janela de duas sentenças e o limiar escolhido no desenvolvimento (`runs/dev`, semente 202).

| sinal | AUROC | F1 de fronteira | Pk | ECE | fronteiras previstas |
|---|---|---|---|---|---|
| S0 | 0,7022 | 0,2974 | 0,5837 | 0,3433 | 135 de 60 |
| S1 | 0,9999 | 0,9916 | 0,005 | 0,0011 | 59 de 60 |
| S2 | 0,7721 | 0,3077 | 0,6283 | 0,2057 | 122 de 60 |

S1 foi treinado em 64 documentos do corpus de treino (semente 101) e a perda de treino chega a 0,0 na terceira época. Ele satura: o corpus é gerado por um molde, e um modelo que aprende o molde acerta as 60 fronteiras sem aprender nada que viaje. Por isso a diferença S1 menos S0 de +0,2977 em AUROC, com intervalo [+0,2432; +0,3530] sobre 40 documentos, mede quanto o molde é aprendível, e a pergunta de aprendizado só pode ser respondida em texto que o treino não viu (decisão 0012).

S2 aqui é a auto-destilação que a decisão 0012 descreve, com o próprio S0 como professor. Ela ordena melhor as fronteiras que S0, +0,0699 em AUROC [+0,0333; +0,1065], e calibra melhor, mas não segmenta melhor: o Pk sobe de 0,5837 para 0,6283 e o F1 quase não se move, porque o modelo continua a prever o dobro de fronteiras que existem (122 contra 60). Ajustar num professor barato melhora o aluno só no que o professor já sabia ordenar.

## E2, o efeito no braço B

B refeito sob cada segmentador, com C e F no orçamento que o próprio B enviou naquela execução, sempre com o seletor lexical.

| B sob | catálogo | tokens de B | B | F | C |
|---|---|---|---|---|---|
| oracle | 100 | 353,8 | 0,109 | 0,0832 | 0,2119 |
| S0 | 175 | 179,9 | 0,1485 | 0,0604 | 0,1561 |
| S1 | 99 | 348,5 | 0,1084 | 0,0825 | 0,2119 |
| S2 | 162 | 202,7 | 0,1282 | 0,0627 | 0,1649 |

Os valores de B, F e C são `contained_mrr`. A linha do oracle repete a de E1, com C e F nos tokens daquela rodada. B menos F, que isola a unidade, é positivo nos três segmentadores: +0,0881 [+0,0504; +0,1267] sob S0, +0,0259 [+0,0090; +0,0423] sob S1 e +0,0656 [+0,0329; +0,0997] sob S2. B menos C é −0,0076 [−0,0569; +0,0418] sob S0, −0,0366 [−0,0859; +0,0139] sob S2 e −0,1034 [−0,1453; −0,0611] sob S1.

O que isso permite dizer é pouco e específico. Com o mesmo seletor e o mesmo orçamento, a unidade topificada recupera melhor que a página sob os três segmentadores, e a diferença cresce com a finura do catálogo: B menos F é +0,0259 [+0,0090; +0,0423] sob S1 (99 unidades), +0,0656 [+0,0329; +0,0997] sob S2 (162) e +0,0881 [+0,0504; +0,1267] sob S0 (175). Contra C, que tem o primeiro estágio mais forte, B perde quando o catálogo é do tamanho da página ou mais grosso (−0,1034 [−0,1453; −0,0611] sob S1, −0,1028 sob o oracle) e empata quando é mais fino (−0,0076 [−0,0569; +0,0418] sob S0, −0,0366 [−0,0859; +0,0139] sob S2, intervalos que incluem zero). Isso é, em outras palavras, que unidades finas cobrem o que o piso lexical custa, e B o faz enviando metade dos tokens do oracle (180 e 203 contra 354), razão pela qual a comparação com o oracle (+0,0395 [+0,0028; +0,0773] sob S0) não é a de B contra C no mesmo orçamento. Nenhuma medição aqui mostra B acima de C. O `set_rr` dos itens de conjunto fica entre 0,0 e 0,0092 em todos os braços sob o seletor lexical, e nenhuma diferença nele exclui o zero em B contra o oracle.

## E1 com o satélite como seletor

O seletor `laya` é a decisão em tempo de consulta que a proposta atribui ao modelo: o piso lexical traz os candidatos e o `laya-multilingual` sem ajuste (S0, a pergunta `noul_answers_en`) decide quais respondem, até o orçamento. Rodei B sob o oracle com ele, F sob o mesmo seletor e C no orçamento que o B dessa execução enviou, no mesmo corpus.

| braço | `contained_mrr` | `page_mrr` | `set_coverage` | `set_mrr` | tokens enviados |
|---|---|---|---|---|---|
| B (oracle, seletor laya) | 0,1932 | 0,1461 | 0,1207 | 0,0 | 518,2 |
| F (seletor laya) | 0,1936 | 0,1936 | 0,1724 | 0,0 | 486,5 |
| C (orçamento deste B) | 0,2306 | 0,2306 | 0,0948 | 0,0 | 488,2 |

Trocar o seletor lexical pelo do satélite sobe B de 0,109 para 0,1932 em `contained_mrr`, +0,0842 [+0,0418; +0,1275], e é a maior alteração desta rodada: a decisão em tempo de consulta vale mais que a escolha do segmentador. Ela vem com mais tokens, 518 contra 354, porque o seletor admite mais candidatos, e portanto o ganho não se lê sozinho. A orçamento igual, B menos F é −0,0003 [−0,0362; +0,0354] em `contained_rr`: com o mesmo seletor, a unidade topificada não recupera nem melhor nem pior que a página, que é a forma que a hipótese nula do README toma para o par B e F (a topificação offline não comprou nada acima da seleção online). O ganho de +0,0259 que apareceu sob o seletor lexical some quando o seletor é o modelo. Em `page_rr` B fica abaixo de F, −0,0475 [−0,0784; −0,0168], o que é a limitação da decisão 0013 e não perda de conteúdo: um micro-documento que começa antes da página esperada não conta nessa métrica. B menos C é −0,0374 [−0,0794; +0,0051] em `contained_rr` e −0,0845 [−0,1268; −0,0418] em `page_rr`. O `set_rr` é 0,0 nos três, e a cobertura de conjunto de B (0,1207) fica entre a de C (0,0948) e a de F (0,1724).

Esta é uma medição única e o intervalo de B menos F tem meia largura de 0,036 em `contained_rr`: um efeito dessa ordem poderia estar escondido nele. O que o par permite dizer é que, neste corpus, com o oracle como segmentador, o seletor tem efeito de 0,08 e a unidade não tem efeito detectável; não permite dizer que a unidade nunca importa, porque aqui a página já é do tamanho do micro-documento.

## O que estas medições não mostram

Os títulos das unidades de B sob S0, S1 e S2 não são do satélite: cada unidade herda o cabeçalho da seção do esqueleto onde começa (`boundaries_to_micro_documents`), que é o mesmo cabeçalho que os braços de chunk fixo leem, de modo que a diferença entre B e F mede o que as fronteiras compram e não o que um resumo gerado pelo modelo compraria. Elas não mostram nada sobre texto humano, sobre o corpus v1 nem sobre o português fora do template, e os intervalos são só sobre os documentos de uma semente e de um corpus. O seletor do satélite rodou só com o S0 sem ajuste e sob o oracle: não há seletor ajustado por S1, S2 ou S3, nem sob os segmentadores treinados. Não há factualidade, só recuperação (decisão 0012, pergunta d). O S3 não rodou, porque o Wiki-727K e os outros datasets âncora não foram baixados nesta máquina, e o Jev zero-shot segue fora. D não recebeu o orçamento de B, como a 0012 deixa em aberto. E as 58 perguntas `multi_hop` deste corpus foram geradas pela regra antiga, que pede as duas páginas vizinhas mesmo quando um dos tópicos aparece em outra página: isso valia para 33 delas, e um recuperador que devolvia a outra página era pontuado como erro. Os números de `set_rr` e `set_coverage` acima carregam esse defeito; a regra corrigida e a rodada de novo estão na decisão 0015 e no relatório da fase 1, e são esses os que o texto cita.

## O que fica para o próximo passo

A pergunta de E1 só tem sentido em documentos cujas páginas passam do tamanho do chunk, porque só ali o corte fixo pode quebrar uma ideia e a topificação pode evitar isso. O template não produz páginas assim, e o corpus v1 pelo writer por LLM deve produzi-las: é o que mais desbloqueia, e pede uma chave de API e a revisão manual da execução de teste. É também o corpus em que S1 deixa de saturar. Antes dele, e sem chave, cabem as âncoras públicas, que dão o S3 e a leitura em texto humano com páginas e artigos longos, e o cross-encoder como seletor (`--selector ce:<id>`, que o código já permite), para ver se a unidade importa sob um seletor mais forte que o S0 sem ajuste. O seletor `laya` não usa checkpoint ajustado: um seletor treinado por S1 ou S3 é código que ainda não existe.

## Reproduzir

Os comandos, na ordem, estão no [README dos resultados](../../experiment/results/2026-11-20-corpus-template/README.md). O corpus e os checkpoints não entram no git: o primeiro se regenera com a semente, e os segundos pelo `satellite fit`, que grava o manifesto de cada um ao lado do relatório (`e2/s*_manifest.json`).
