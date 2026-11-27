# 0013. A métrica de página do texto lê todas as páginas do trecho, ao lado do espelho do produto

Data: 2026-11-02. Mudam a leitura de E1 e o que o texto chama de métrica principal; nenhum corpus e nenhuma configuração de braço mudam.

## Contexto

`page_rr`, a métrica principal da proposta, é espelhada do harness do produto e lê só `page`, a primeira página de um trecho. Isso valia para o que o harness mede, um trecho por página. Dois braços daqui enviam trechos de várias páginas: A+ funde irmãos e vizinhos, e B envia micro-documentos. Um trecho que contém a página esperada, mas começa antes dela, conta como erro.

O efeito apareceu na medição do seletor e não é pequeno. Sobre as mesmas execuções, com embedder e reranker abertos:

| execução | itens | `page_mrr` | lendo todas as páginas | tokens enviados, em média |
|---|---|---|---|---|
| A+, instrumento | 26 | 0,269 | 0,917 | 713 |
| A, instrumento | 26 | 0,740 | 0,740 | 439 |
| A+, `c1_eval` | 352 | 0,156 | 0,178 | 694 |
| A, `c1_eval` | 352 | 0,163 | 0,163 | 265 |
| C, `c1_eval` | 352 | 0,170 | 0,170 | 348 |
| D (contexto `section`), `c1_eval` | 352 | 0,186 | 0,186 | 273 |
| B oracle, `c1_eval` | 352 | 0,087 | 0,099 | 379 |

No instrumento, onde todo trecho de A+ tem várias páginas, a métrica faz o estado da prática parecer pior que a linha de base quando ele é melhor. Com ela como principal, uma vantagem de B sobre A+ em E1 poderia ser só esse defeito. Os números são prova do caminho, com provedores abertos e corpus template, e não resultado.

## Decisão

1. **`contained_rr` entra ao lado de `page_rr`, e `page_rr` não muda.** `contained_rr` é 1 sobre a posição do primeiro trecho, no arquivo esperado, que carrega uma página esperada, lendo `pages` quando o trecho tem. Não tem tolerância, como as métricas de conjunto da decisão 0005. `page_rr` continua sendo o espelho do harness, para que um número daqui e um do produto signifiquem o mesmo. `aggregate` publica `contained_mrr`, e `analyze --metric contained_rr` faz a comparação pareada.

2. **No texto, a métrica principal dos itens de uma página passa a ser `contained_rr`.** `page_rr` aparece ao lado, nomeada como a métrica do harness, e o texto diz por que as duas diferem. Para itens `multi_hop` nada muda: `coverage` e `set_rr` já liam todas as páginas.

3. **`contained_rr` só compara braços com o tokens ao lado.** Um trecho maior carrega mais páginas, então a métrica premia tamanho: um micro-documento com o documento inteiro contém toda página dele. Por isso o relatório de todo braço agora traz `sent_tokens` por item e `aggregate` traz `mean_sent_tokens`, que a decisão 0011 já chamava de medida do relatório e o caminho dos braços A, A+, C e D não gravava. A comparação a orçamento fixo é entre B, C e F, que recebem os mesmos tokens. A comparação com A+, que envia 2,6 vezes os tokens de A no corpus template, é a da qualidade tolerada e nunca se lê sozinha por `contained_rr`.

## Consequências

Os números de `page_rr` já publicados continuam corretos pelo que medem, e nenhum precisa ser refeito para isso. Os relatórios antigos não têm `contained_rr` e se refazem quando entrarem no texto. A linha de base registrada (`page_mrr` 0,867) é do harness, com trechos de uma página, e segue comparável com `page_rr` e não com A+.

Para o texto: a proposta nomeava `page_rr` como principal, e isso muda na próxima revisão.

O que esta decisão não resolve. Conter a página não é ter a resposta: um trecho de quatro páginas pode conter a certa e diluí-la, e isso só a factualidade mede, que a pergunta (d) da 0012 deixa em aberto. O produto tem o mesmo ponto cego no harness dele, se medir `page_mrr` com pós-processamento ligado; isso fica para quem cuida do produto, e nenhum número de lá entra aqui.
