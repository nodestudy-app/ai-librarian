# 0005. Itens multi-hop são conjuntos: métricas de cobertura ao lado das de top-1

Data: 2026-09-17. Estado: aceito.

**Contexto.** O corpus sintético deriva perguntas `multi_hop` que relacionam duas seções adjacentes e "esperam as duas páginas" (`experiment/synthetic.derive_questions`). Todas as métricas de recuperação espelhadas do harness do produto (`hit`, `rr`, `page_rr`, `page_grade`) são satisfeitas pelo primeiro trecho em QUALQUER página esperada; e com `page_tolerance=1`, um trecho na página i cobre também a i+1, que é a outra metade do item. Um braço que envia uma das duas páginas pontua igual a um que envia as duas. Essa cegueira é a que Jiang et al. (*Efficient, Property-Aligned Fan-Out Retrieval via RL-Compiled Diffusion*, ICML 2026, arXiv 2603.06397) nomeiam ao motivar o trabalho: objetivos de conjunto não são decomponíveis e não aparecem em métricas que premiam o top-1. E é exatamente o item em que o braço B tem algo a ganhar: um micro-documento de várias páginas é um trecho só.

**Decisão.** `RetrievalItem` ganha `all_pages` (a resposta precisa de TODAS as páginas esperadas). O `corpus` escreve `all_pages: true` nas perguntas `multi_hop`; a leitura infere o mesmo do `kind` quando o campo falta. Para esses itens, `per_item` calcula, ao lado das métricas espelhadas e sem tocá-las:

- `coverage`: páginas esperadas literalmente contidas em algum trecho enviado (a lista `pages` do micro-documento, ou a `page` do chunk), sobre as esperadas. **Sem tolerância**, de propósito: as páginas de um item multi-hop são adjacentes por construção, e uma tolerância de um faria um chunk valer pelas duas.
- `set_hit`: cobertura completa.
- `set_rr`: 1 sobre a posição do trecho que completa a cobertura; zero quando nunca completa. É o análogo de conjunto do `page_rr`: move quando um braço envia a segunda página mais tarde, ou nunca.

E para todo item, `vendi`: o Vendi score (Friedman & Dieng, 2023) dos trechos enviados sob um kernel de Jaccard nas palavras de conteúdo, o número efetivo de trechos DISTINTOS. É a medida de diversidade que o paper usa como recompensa; aqui é diagnóstico do orçamento: dois braços com os mesmos tokens enviados podem cobrir um tópico ou cinco.

`aggregate` publica `n_set_items`, `set_coverage`, `set_hit_rate`, `set_mrr` e `mean_vendi` ao lado das chaves do backend, que continuam idênticas (o teste do espelho agora verifica superconjunto, e que a extensão é exatamente essa). `analyze --metric` aceita `coverage`, `set_rr` e `vendi`.

**O que não muda.** `page_rr` segue sendo a métrica principal da proposta para itens de uma página, e o instrumento de 26 itens (uma página cada) e sua linha de base registrada não se movem. O harness do produto não recebe essas chaves: lá `expect_pages` é declaradamente "qualquer uma", e um espelho que inventa semântica deixa de ser espelho.

**Consequências para o paper.** Os itens multi-hop entram na tabela com `set_coverage` e `set_mrr`, com intervalo por bootstrap pareado como os demais; a hipótese (a) da proposta, "a igual orçamento o satélite não supera C nem D", passa a ser testável no item em que a unidade de recuperação importa. Na seção de trabalhos relacionados, R4T entra pelo argumento de avaliação (conjunto vs top-1), não pelo método: nem o estágio de RL (um pod TPUv6e-16 para uma política de 4B) nem o retriever por difusão (que supõe base fixa) cabem neste projeto. O passo (ii) do paper, "sintetizar pares de treino consistentes com o objetivo", é o sinal S2 com o professor alinhado ao objetivo antes de destilar; um professor best-of-N (N segmentações por documento, fica a que vence as perguntas de recuperação) é a forma barata dessa ideia e fica registrada como opção, não como plano.

**Leitura de origem.** Uma leitura interna do artigo feita para o sistema de produção de referência, em 2026-09-17; nada dela entra aqui além do argumento de avaliação acima.
