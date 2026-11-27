# 0003. A pesquisa roda só em texto sintético e em datasets públicos

Data: 2026-09-16; revista em 2026-11-27.

**Contexto.** A proposta previa, ao lado dos benchmarks públicos, um bloco de 100 a 200 perguntas formuladas por estudantes reais, que pediria aprovação de um comitê de ética antes de qualquer coleta. Esse bloco não foi feito e saiu do desenho.

**Decisão.** Todo experimento roda sobre o corpus sintético gerado aqui e sobre datasets públicos de terceiros, registrados com licença, fonte e carregador em `eval/anchors/`: MultiHop-RAG e QASPER para recuperação, QASPER, Wiki-727K, WIKI-50 e Choi para segmentação. O texto humano da pesquisa é o desses datasets, escrito e anotado por pessoas e já publicado; as perguntas do QASPER, por exemplo, são perguntas reais de leitores sobre artigos. Nenhum dado coletado de participantes entra no repositório nem em experimento.

**Consequências.** A validade externa de E3 se mede nos datasets públicos. Um estudo com participantes, se um dia existir, é um projeto próprio, com aprovação ética antes da coleta, e não uma extensão deste repositório.
