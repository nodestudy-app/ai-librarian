# 0012. A fase 1 entrega E1 sob oracle, E2 em texto humano e a metade pública de E3

Data: 2026-10-16, com o escopo fechado na entrega da fase 1, em 2026-11-27.

## Contexto

A proposta divide a pesquisa em três fases e diz que a primeira entrega cobre a primeira fase, sem dizer o que ela contém. Desde a proposta o desenho mudou e boa parte da lista foi medida, o que muda o que a fase 1 consegue afirmar. A decisão 0007 trocou o satélite pelo `laya-multilingual`, o mesmo sob os quatro sinais, e criou o braço F. A 0006 criou o S3. A 0009 trouxe para cá o caminho de recuperação de A, A+, C e D, e a 0011 separou os dois orçamentos e recomendou o S3 na fase 1. S0, S1 e S2 foram medidos contra o oracle no corpus template, com o efeito deles no braço B, e o S3 em WIKI-50 e no `test` do Wiki-727K; a referência mmBERT-base foi medida, e todos os sinais foram levados ao Choi e ao QASPER. O writer por LLM e o filtro de consistência existem (decisão 0010), com uma execução de teste de cinco documentos por língua.

Dois números pesam no escopo. O S1 satura no corpus template (Pk 0 e F1 1,0 com 64 documentos), então a pergunta de aprendizado não se mede nele, e o corpus por LLM deixa de ser opcional para E2. E em texto humano fora da Wikipédia o S3 com 128 artigos supera o S1 sintético em AUROC por +0,18 [+0,16; +0,20] no Choi e +0,10 [+0,08; +0,12] no QASPER, enquanto o mmBERT-base puro supera o Laya sob todos os sinais (a única comparação cujo intervalo inclui zero é o S0 no QASPER).

## Decisão

A fase 1 entrega o que está na tabela.

| item | o que sustenta no texto | estado em 2026-10-20 | o que faltava |
|---|---|---|---|
| Corpus sintético v1 pelo writer por LLM, pt e en, densidade mista, seed 20260915 | é o texto em que E1 e E2 seriam medidos | writer e filtro prontos; execução de teste de 5 documentos por língua; os dois defeitos de esqueleto que ela revelou corrigidos depois dela | revisão manual pelos autores; escolha dos modelos do writer e do filtro; o banco de fatos maior que a 0010 pede; a geração de 40 documentos por língua com manifesto e cache |
| E1 sob oracle: A, A+, B(oracle), C, D e F, com bootstrap pareado | a arquitetura sob segmentação idealizada, nas duas leituras de orçamento da 0011 | B(oracle) roda; A, A+, C e D rodaram de ponta a ponta em 2026-11-01 no corpus template, com embedder e reranker abertos e contexto `section`, o que prova o caminho e não é resultado; F ainda não existia | decidir os provedores do texto, o modelo de contexto de D e a paridade ao vivo contra o produto; o braço F e o seletor de B |
| E2: S0, S1 e S2 sobre o Laya, contra o oracle e no braço B, e a referência mmBERT-base sob S0, S1 e S3 | que sinal de treino ensina a fronteira, e o que o pré-treino de decisão compra | medidos no corpus template e em WIKI-50, Wiki-727K `test`, Choi e QASPER | refazer S1 e o efeito no braço B no corpus v1, onde o S1 não satura; o S3 |
| E3, metade pública: o segmentador treinado em sintético pontuado em texto humano | a transferência para texto que o treino não viu | segmentação pontuada em WIKI-50, Wiki-727K, Choi e QASPER | os itens de recuperação do MultiHop-RAG e do QASPER para os braços |

O S2 da fase 1 é o que foi medido, com o próprio S0 como professor. É uma auto-destilação e o texto a chama assim: mede se ajustar num professor barato melhora o aluno, não a pergunta do S2. Cada ponto das curvas de dados tem uma execução, e o texto diz que os intervalos são só sobre os documentos.

O braço F entra na lista porque a 0011 apoia a leitura a orçamento fixo em B contra C e F, e B contra F é a única comparação que isola a unidade de recuperação.

O S3 entra na fase 1, e S1 contra S3 é a pergunta central de E2. O satélite continua sendo o Laya e a 0007 não muda; o resultado do mmBERT-base é um achado do texto, e a fase seguinte mede os dois lado a lado, incluindo o que o seletor de B perde sem a primitiva `noul`. A factualidade de E1 entra como tentativa, com o juiz do filtro de consistência da 0010; se a medição não estiver lida até a entrega, o texto afirma só a metade a orçamento fixo, e a compressão de 2 a 5 vezes fica para a fase seguinte.

Duas perguntas da 0011 ficaram sem resposta, e a fase 1 rodou com o padrão do código: o S3 treinou sem descartar as linhas de lista, fórmula e código, enquanto a avaliação no WIKI-50 as descarta, e o braço D não recebeu o orçamento de B. As duas continuam abertas para a fase seguinte.

## O que fica fora da fase 1, e por quê

O bloco humano de E3 fica fora porque depende do parecer do CEP, e o parecer depende de um docente responsável. `data/human/` segue vazio (decisão 0003). Nada da fase 1 depende dele.

O Jev zero-shot ficou fora do escopo inicial porque pedia uma chave de API e a leitura dos termos do fornecedor; as duas coisas vieram depois, e ele rodou como referência zero-shot sobre texto público, sob a decisão 0014. Ele é a referência fechada da 0007, não uma linha da pergunta principal.

O professor de verdade do S2 fica fora porque depende de um modelo aberto maior (a 0014 tira o Jev desse papel), e as duas formas baratas de alinhá-lo ao objetivo (best-of-N e rótulos alinhados ao texto) são opções, não planos.

Ficam fora também um pacote de recuperação separado, que a 0009 tornou desnecessário, e o CrossFormer como braço, pelas razões do item 6 da 0011.

O que a fase 1 deixou para a seguinte está, além disso, nas limitações e nos próximos passos do relatório (`paper/relatorio.tex`).
