# 0006 — O rótulo de segmentação existe em texto humano onde há estrutura

Data: 2026-09-18 · Estado: aceita · Substitui parcialmente a redação de H0(b) na proposta

## Contexto

A proposta e os slides afirmam, em duas formulações:

> "O rótulo perfeito existe **só** onde nós mesmos geramos o texto. O uso real é em livro, artigo e nota de aula."

e a hipótese nula (b): *"o treino em texto sintético não transfere: a segmentação em texto humano não supera o piso instruído."*

Os três sinais de treino do satélite foram derivados dessa premissa: **S0** instruído sem ajuste, **S1** supervisão exata do esqueleto (só no corpus sintético), **S2** destilação de um professor maior — descrito como *"o único sinal disponível onde não existe esqueleto, isto é, em todo texto humano"*.

## A premissa está errada como escrita

Koshorek et al. (NAACL 2018), que a apresentação da proposta cita como o enquadramento da tarefa, existe porque observaram o contrário: **os títulos de seção de um artigo da Wikipédia são um rótulo de segmentação exato, gratuito e escrito por humanos**. Foi assim que construíram o Wiki-727K — 727 mil documentos de treino supervisionado sem nenhuma anotação.

Isso não é um caso isolado nem um detalhe da Wikipédia:

- O `full_text` do QASPER é uma lista de seções com nome, escritas pelos autores dos artigos.
- Os quatro documentos do instrumento em pt-BR deste repositório já são lidos assim: `eval/instrument.fixture_pages` trata cada cabeçalho ATX como fronteira de página, e é essa a convenção que o ingestor do sistema de produção de referência usa.

Ou seja: a mecânica "estrutura declarada é rótulo" já roda dentro deste repositório, sobre texto humano, desde antes desta decisão.

## O que é verdade, e é mais afiado

O rótulo não falta em *texto humano*. Falta em **texto sem marcação estrutural**: transcrição de aula, capítulo digitalizado, PDF sem sumário, foto de caderno. É exatamente o material que um tutor com RAG recebe de estudante, o que torna a distinção mais relevante na prática, não menos.

E a pergunta de pesquisa fica melhor. Em vez de *"sintético transfere para humano?"* — cuja resposta negativa seria previsível e cuja resposta positiva seria difícil de atribuir — passa a ser:

> A supervisão sintética exata (S1) compra alguma coisa **acima** da supervisão estrutural humana, que é gratuita e existe em escala? E onde as duas falham, que é no texto sem marcação?

Isso admite um teto, um piso e uma comparação pareada, que é o que um comitê de revisão pede.

## Decisão

1. **Um quarto sinal de treino, S3: supervisão estrutural humana.** Fronteiras derivadas de cabeçalhos de seção em texto humano (Wiki-727K para treino, WIKI-50 para teste, QASPER para mudança de domínio). Entra ao lado de S0/S1/S2, não no lugar de nenhum.
2. **A hipótese (b) é reescrita** na próxima revisão da proposta: o alvo da transferência deixa de ser "humano" e passa a ser "humano **sem marcação estrutural**", e S1 passa a ser comparado contra S3 e não só contra S0.
3. **Os datasets entram no registro** (`ai_librarian/eval/anchors.py`) com licença, proveniência e carregador, e o Wiki-727K/WIKI-50 deixam de ser "trabalho relacionado" para virar instrumento.
4. **O corpus sintético continua sendo o principal**, e a razão não muda: ele é o único lugar onde a *densidade conceitual* é variável manipulável e onde as perguntas derivam de fatos declarados. O que ele perde é o monopólio do rótulo exato, não o papel.

## Consequências

- O Pk e o WindowDiff de `eval/segmentation.py` passam a ter conjuntos humanos onde rodar, com números publicados para comparação — antes só havia o oracle do próprio corpus, isto é, só a nossa régua.
- O item de recuperação precisou ser generalizado: o `evidence_list` do MultiHop-RAG atravessa **vários documentos**, e a decisão 0005 só sabia falar de várias páginas de **um** documento. `RetrievalItem.expect_units` e `covered_units` são essa generalização; `covered_pages` continua sendo o caso de um documento só.
- Uma parte do argumento de venda do projeto enfraquece por honestidade: "ninguém tem rótulo em texto humano" era uma frase forte e não se sustenta. O que sobra é mais defensável e ainda é uma lacuna real — ninguém mediu topificação offline por modelo sub-bilionário contra o estado da prática, no mesmo orçamento de tokens e no mesmo harness.
