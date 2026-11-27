# 0016. O crédito é pelo fato que o trecho carrega, os empates são decididos pelo conteúdo, os braços contam o mesmo texto e o intervalo reamostra documentos

Data: 2026-11-27. Muda a métrica principal de recuperação no corpus template, a ordem dos empates do piso lexical, o texto que B envia, a regra do orçamento de C e F e a unidade do bootstrap das comparações de recuperação. Os relatórios gravados de 2026-11-20 e 2026-11-21 continuam reproduzíveis: o código novo aceita `unit="item"` e as métricas antigas ficam ao lado das novas.

## Contexto

Uma auditoria do código que produz os números do relatório da fase 1, em 2026-11-27, recomputou cada linha gravada a partir de corpora regenerados e achou quatro defeitos que mudam leituras do texto. Os cálculos de segmentação, AUROC, F1, $P_k$, ECE e as contagens de fronteira, batem até a quarta casa; os de recuperação não medem o que o texto diz.

O corpus template tira os fatos de um banco comum, então a mesma frase de fato aparece em 2 a 13 outros documentos (mediana 11), e 95 das 227 páginas esperadas são idênticas byte a byte a uma página de outro documento. As métricas de página só dão crédito à página de onde a pergunta saiu, e uma cópia do fato em outro documento, que responde a pergunta do mesmo jeito, conta como erro. No sentido contrário, `contained_rr` dá crédito a qualquer trecho que carregue a página esperada, e sob S0 e S2, que cortam demais, um fragmento da página sem o fato ganha o crédito: no primeiro corpus, 12 itens sob S0 e 14 sob S2.

O piso lexical decide os empates pela ordem do catálogo, que é a ordem dos arquivos, e as linhas do catálogo do oracle empatam muito: no c2, 100 entradas têm 24 linhas distintas. Os dez últimos documentos dão 0 em B e F nos três corpora. As unidades de B são enviadas sem a linha `## título` e os chunks de F e C com ela, de 2 a 6 tokens a mais por página, então F cabe menos no mesmo orçamento. `match_budget` devolve pelo menos um chunk, e um controle pode passar do orçamento de B. E o bootstrap reamostra perguntas, que vêm agrupadas em 40 documentos.

## Decisão

No corpus template, a métrica principal de recuperação passa a ser `fact_rr`: o inverso da posição do primeiro trecho cujo texto carrega a frase de um fato declarado da pergunta, venha de onde vier. Para as perguntas multi-hop, `fact_set_rr` é o inverso da posição do trecho que completa os dois fatos. O template escreve cada fato como uma frase, palavra por palavra, então a comparação é de texto, sem diferença de caixa nem de espaços. `contained_rr`, `page_rr` e `set_rr` continuam gravados ao lado, como antes. Num corpus de outro escritor as métricas de fato ficam de fora, porque um modelo de linguagem parafraseia e o mesmo teste leria como erro o que é acerto; ali o juiz da factualidade é que decide.

Os empates do piso lexical são decididos por um hash da semente `TIE_SEED` (20260915) com o arquivo, as páginas e o texto da entrada. O id fica de fora de propósito: o oracle e um satélite nomeiam a mesma unidade de modos diferentes, e a mesma unidade tem de empatar do mesmo jeito sob qualquer segmentador. Os relatórios de B e de F gravam `tie_seed`.

A unidade de B é enviada sob o título da seção onde começa (`## título`, uma linha em branco e o texto), a mesma linha que todo chunk de F e C carrega, e os tokens contam esse texto. O caminho de C e F continua o do produto (decisão 0009), e é B que passa a contar como eles.

C e F nunca mandam mais que B: `match_budget` devolve zero quando nem o primeiro chunk cabe.

As comparações de recuperação reamostram documentos: cada reamostra sorteia tantos documentos quantos há, com reposição, e faz a média das diferenças de todas as perguntas deles. O intervalo por pergunta fica gravado ao lado, para comparação.

## Consequências

E1, o seletor do satélite e o efeito em B sob cada sinal rodam de novo nos três corpora, e as tabelas e o texto passam a ler as métricas de fato e os intervalos por documento. A tabela de E2 passa a imprimir o $P_k$ agregado, como a de E3 e como a seção 3.4 do relatório promete. Os níveis absolutos de A, A+, C e D sobem, porque uma cópia do fato em outro documento deixa de ser erro. Os intervalos ficam mais largos, e a auditoria mediu de 1,4 a 1,9 vezes nos números antigos. A frase "C e F nunca excedem o orçamento de B" volta a ser verdade, e "F troca só a unidade" passa a ser o que o código roda.

## Adendo de 2026-11-27: a rerodada nos três corpora e a leitura de entrega

A rerodada terminou nos três corpora (o primeiro, o corrigido e a segunda semente), e a leitura dela é mais estreita do que o texto anterior ao PR dizia e diferente dele. Com o seletor do satélite sem ajuste, B supera C e F a igual orçamento nos três corpora em `fact_rr` ($+0{,}0985$, $+0{,}0439$ e $+0{,}0549$ contra C; $+0{,}1266$, $+0{,}1083$ e $+0{,}0524$ contra F), todos com intervalo por documento fora de zero. Isso desfaz a frase do relatório de que B nunca supera C: ela valia para a métrica de página, que contava como erro o fato achado em outro documento. Com o seletor lexical B continua abaixo de C em `fact_rr` (de $-0{,}15$ a $-0{,}24$ sob o oracle, e em 8 das 9 comparações sob S0, S1 e S2). Das 33 células das onze diferenças, 32 têm intervalo fora de zero, e a exceção é B menos C sob S2 no primeiro corpus ($-0{,}0320$).

A leitura de entrega, `fact_hit`, acrescenta o que `fact_rr` esconde: ela vale 1 quando algum trecho enviado carrega o fato, em qualquer posição, e 0 quando nenhum o carrega. É derivada de `fact_rr` (acima de zero), gravada em `scripts/record_comparisons.py` para as comparações de E2 e do seletor e, nova, para B contra F e C sob o oracle, e impressa em `paper/tabelas/e2_regra_entregue.tex`. Nela B e F entregam o fato com a mesma frequência em cada documento sob o oracle nos dois primeiros corpora, e B entrega $+0{,}0421$ mais no terceiro; sob S0 e S2 a diferença é de $+0{,}15$ a $+0{,}19$, com F enviando de 10% a 13% menos tokens. Contra C, B entrega o fato tanto quanto C ou mais em 14 das 15 comparações (7 positivas e detectáveis, 7 indistinguíveis de zero, uma negativa), de modo que o que B perde para C sob o seletor lexical é posição, não entrega.

Esta leitura foi escolhida depois de ver os resultados da rerodada, a pedido de quem as lia, e não foi registrada antes dela. Ela descreve em vez de testar, e o relatório diz isso. Uma regra de decisão sobre B contra C continua a ser a de `fact_rr`, fixada por esta decisão antes da rerodada.

Os tokens enviados por C e F ficam de 3% a 15% abaixo dos de B (de 3% a 9% sob o oracle e S1, de 4% a 6% com o seletor do satélite e de 10% a 15% sob S0 e S2), nunca acima. O que não foi medido é o satélite como segmentador e como seletor ao mesmo tempo: B com o seletor do satélite só rodou sobre as unidades do oracle.
