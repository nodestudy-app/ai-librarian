# Banco de fatos: rascunho da ampliação para revisão humana

Data: 2026-11-28. Rascunho, nada aqui entrou no código. O banco atual é `TOPIC_BANK` em `ai_librarian/experiment/skeleton.py` (6 tópicos, 4 fatos por língua em cada). Este arquivo propõe 12 fatos novos por tópico, para revisão dos dois autores antes de virar um JSON passado por `--bank`.

## Resumo

| tópico | atuais | novos | total | marcados ⚠ |
|---|---|---|---|---|
| cauchy_sequences | 4 | 12 | 16 | 2 |
| supremum | 4 | 12 | 16 | 2 |
| expectation | 4 | 12 | 16 | 4 |
| estimators | 4 | 12 | 16 | 2 |
| limiting_reagent | 4 | 12 | 16 | 3 |
| gas_laws | 4 | 12 | 16 | 5 |
| **total por língua** | **24** | **72** | **96** | **18** |

O pedido era de pelo menos 12 por tópico. São 16 porque um documento raso de 4 páginas com 4 fatos por página consome 16 fatos de um tópico só, e porque a folga deixa a revisão rejeitar até 4 fatos por tópico sem cair abaixo de 12.

**Ids.** O banco de hoje não tem id por fato: o id que circula é o do esqueleto (`{doc}:s{NN}:f{k}`), e `load_topic_bank` só aceita listas de strings. Este rascunho usa `{tópico}.{NN}`, com 01 a 04 para os fatos atuais na ordem em que estão no código e 05 a 16 para os novos. Enquanto o formato do banco não mudar, o id é a posição na lista, e só é estável se o banco for só de acréscimo: um fato rejeitado sai das duas línguas e os seguintes não são renumerados no texto (o JSON pula a posição ou o formato passa a guardar o id, ver abaixo).

**Pareamento pt/en.** O gerador sorteia os fatos com `rng.sample(bank[topic][language], capacity[topic])`, e o rng depende só da semente, não da língua. Com o mesmo número de fatos por tópico nas duas línguas, o documento pt e o en da mesma semente recebem os fatos das mesmas posições. Então cada fato novo entra na mesma posição em pt e em en, e um fato rejeitado sai das duas.

### O que muda no gerador para 3 a 4 fatos por página

Hoje cada seção (uma página, com `sections_per_page=1`) recebe `rng.choice((1, 2, 2, 3))` fatos, com o teto `len(facts_avail) - later` que guarda um fato para cada seção posterior do mesmo tópico. Para 3 a 4:

1. **Um parâmetro de fatos por página.** `facts_per_page: tuple[int, ...] = (1, 2, 2, 3)` em `generate_skeleton`, com o padrão de hoje, para que c1, c2, c3 e os testes regenerem byte a byte; o corpus novo passa `(3, 4)`. A mudança do tuple altera a sequência do rng, então um corpus novo com o banco antigo também sai diferente; o manifesto precisa gravar o parâmetro ao lado de `bank_sha256`.
2. **O teto reserva o mínimo, não um.** `n_facts = min(len(facts_avail) - min_k * later, rng.choice(facts_per_page))`, em que `min_k = min(facts_per_page)`, para que as seções seguintes do tópico ainda recebam 3.
3. **A capacidade conta páginas por fatos.** No denso, o candidato passa a exigir `(chosen.count(t) + 1) * min_k <= capacity[t]` em vez de `chosen.count(t) < capacity[t]`; a recusa final passa a ser `chosen.count(t) * min_k > capacity[t]`, com a mensagem dizendo quantos fatos faltam.
4. **O banco novo entra por `--bank`, não no código.** `TOPIC_BANK` fica como está (os testes e o `bank_sha256` `e089703a` dos corpora gravados dependem dele), e o banco ampliado vira um JSON no formato de hoje, por exemplo `configs/fact_bank/v2.json`. Opcional: um formato com `{"id": ..., "text": ...}` por fato e `load_topic_bank` aceitando os dois; isso dá id estável de verdade e permite rejeitar sem buracos.
5. **Opcional, para os ⚠ de resposta concorrente.** Uma lista `conflicts` por tópico no JSON (pares de ids) e o gerador sem pôr os dois fatos de um par no mesmo documento. Sem isso, a revisão rejeita ou reescreve os pares marcados abaixo.

A regra multi-hop da 0015 não muda: ela lê tópicos por página, não fatos. O orçamento de palavras do writer por LLM (`PAGE_WORDS = 500`) passa a levar 3 a 4 fatos em vez de 1 a 3, e a verificação da regra 2 da 0010 passa a ter mais fatos por página para conferir.

### Quanto o banco sustenta

**Dentro de um documento (sem repetir fato).** O documento raso de 4 páginas usa um tópico em todas as páginas: 4 × 3 = 12 a 4 × 4 = 16 fatos do tópico. Com 16 por tópico, todo sorteio cabe; com 12 (se a revisão rejeitar 4), o teto do item 2 força 3 por página. O denso de 4 páginas sorteia um grupo de 4 tópicos e não repete tópico em páginas vizinhas, então um tópico ocupa no máximo 2 páginas, até 8 fatos: cabe com folga. Respeitado isso, o número de documentos é ilimitado, porque cada documento sorteia sem reposição só dentro dele.

**Entre documentos (a preocupação da 0016).** O banco não acaba com a repetição entre documentos. Um documento de 4 páginas com 3 a 4 fatos por página usa em média 14 fatos; 96 fatos por língua dão para cerca de 6 documentos sem nenhum fato em comum, e só se forem planejados (um raso por tópico), não sorteados. Em 40 documentos por língua são cerca de 560 usos de fato para 96 fatos, cerca de 5,8 cópias por fato (com 72 fatos, se a revisão deixar 12 por tópico, cerca de 7,8). Hoje, com 1 a 3 fatos por página e 24 fatos, são cerca de 10 cópias (a 0016 mediu mediana de 11 outros documentos). Eliminar a repetição em 40 documentos pediria cerca de 560 fatos por língua, uns 93 por tópico. A repetição que sobra continua coberta por `fact_rr` no corpus template; no corpus por LLM, onde o filtro só confere as páginas do mesmo documento (0010, "O que fica de fora"), ela continua uma ressalva.

### Riscos

- **Resposta concorrente dentro do documento.** O filtro da 0010 tira como `ANSWERED_ELSEWHERE` a pergunta que outra página do mesmo tópico também responde. No raso, as 4 páginas são do mesmo tópico e levam 12 a 16 fatos dele, então todo par de fatos em que um responde a pergunta do outro vai aparecer junto. Os ⚠ marcam esses pares; o escritor template copia a frase do fato (0016), e o par cria duas páginas com resposta.
- **Conhecimento de livro-texto.** São todos fatos que um gerador sabe sem ler (`factualidade-desenho.md`, "Conhecimento próprio"); a ampliação não muda isso.
- **Fontes.** Os números de teorema e seção são das edições que cito de memória (Rudin, 3.ª ed.; Abbott, 2.ª ed.; Bartle e Sherbert, 4.ª ed.; Casella e Berger, 2.ª ed.; DeGroot e Schervish, 4.ª ed.; Atkins, Physical Chemistry, 11.ª ed.; Atkins e Jones, Chemical Principles; Brown et al., Chemistry: The Central Science). A revisão confere a numeração na edição que tiver; o conteúdo é padrão nos três livros de cada área.
- **Colisão lexical entre tópicos.** `expectation.16` cita a distribuição de Cauchy, e o BM25 a aproxima de `cauchy_sequences`.

Os 18 fatos marcados com ⚠: cauchy_sequences.07, .12; supremum.06, .15; expectation.06, .07, .09, .16; estimators.06, .12; limiting_reagent.07, .14, .15; gas_laws.05, .06, .08, .10, .16.

---

## cauchy_sequences (Sequências de Cauchy / Cauchy sequences)

Atuais: .01 definição; .02 convergente implica Cauchy em R; .03 Cauchy converge em R, equivalente à completude; .04 Q tem sequências de Cauchy que não convergem.

### cauchy_sequences.05
- pt: Toda sequência de Cauchy de números reais é limitada.
- en: Every Cauchy sequence of real numbers is bounded.
- fonte: Abbott, Understanding Analysis, Lema 2.6.3; Bartle e Sherbert, Introduction to Real Analysis, Lema 3.5.4.
- depende de: .01 (definição).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.06
- pt: Se uma sequência de Cauchy tem uma subsequência convergente, então a sequência inteira converge para o mesmo limite.
- en: If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
- fonte: Bartle e Sherbert, seção 3.5 (prova do critério de Cauchy); Kreyszig, Introductory Functional Analysis with Applications, seção 1.4.
- depende de: .01.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.07 ⚠
- pt: Um espaço métrico é completo quando toda sequência de Cauchy nele converge para um ponto do próprio espaço.
- en: A metric space is complete when every Cauchy sequence in it converges to a point of the space itself.
- fonte: Rudin, Principles of Mathematical Analysis, Definição 3.12.
- depende de: .01.
- ⚠ concorre com .03: a página de .03 diz que a convergência das sequências de Cauchy em R "equivale à completude de R", e o filtro pode aceitá-la como resposta a "o que é um espaço completo?".
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.08
- pt: Pelo critério de Cauchy para séries, uma série converge se e somente se, para todo epsilon positivo, existe um índice a partir do qual qualquer soma de termos consecutivos tem módulo menor que epsilon.
- en: By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
- fonte: Rudin, Teorema 3.22; Abbott, Teorema 2.7.2.
- depende de: .01 e .03 (é o critério aplicado às somas parciais), sem conter nenhum deles.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.09
- pt: Uma sequência contrativa, em que a distância entre termos consecutivos encolhe pelo menos por um fator fixo menor que 1 a cada passo, é de Cauchy.
- en: A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than 1 at each step, is Cauchy.
- fonte: Bartle e Sherbert, Definição 3.5.7 e Teorema 3.5.8.
- depende de: .01.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.10
- pt: Todo subconjunto fechado de um espaço métrico completo é, com a mesma métrica, um espaço completo.
- en: Every closed subset of a complete metric space is itself complete with the same metric.
- fonte: Kreyszig, Teorema 1.4-7.
- depende de: .07 (usa "completo"; sem .07 na mesma página, o writer precisa do termo sem defini-lo).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.11
- pt: A diferença entre termos consecutivos tender a zero não basta para uma sequência ser de Cauchy; as somas parciais da série harmônica são um contraexemplo.
- en: Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.
- fonte: Bartle e Sherbert, seção 3.5; Abbott, seção 2.4 (divergência da série harmônica).
- depende de: .01.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.12 ⚠
- pt: Pelo teorema de Bolzano-Weierstrass, toda sequência limitada de números reais tem uma subsequência convergente.
- en: By the Bolzano-Weierstrass theorem, every bounded sequence of real numbers has a convergent subsequence.
- fonte: Abbott, Teorema 2.5.5; Rudin, Teorema 3.6(b).
- depende de: nenhum.
- ⚠ dois riscos. É um teorema de outro capítulo, na borda do tópico. E .05, .06 e .12 juntos são a prova de .03: uma página com os três deixa .03 dedutível, e no documento raso a pergunta de .03 sairia como `ANSWERED_ELSEWHERE`. Se aprovado, .05, .06 e .12 não deveriam cair no mesmo documento que .03 (item 5 do gerador).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.13
- pt: Pelo critério de Cauchy para convergência uniforme, uma sequência de funções converge uniformemente num conjunto se e somente se, para todo epsilon positivo, existe um índice a partir do qual |f_n(x) − f_m(x)| < epsilon para todo x do conjunto.
- en: By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
- fonte: Rudin, Teorema 7.8.
- depende de: .01.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.14
- pt: Os números reais podem ser construídos como classes de sequências de Cauchy de racionais, em que duas sequências são equivalentes quando a diferença entre elas tende a zero.
- en: The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero.
- fonte: Tao, Analysis I, capítulo 5; Rudin, exercício 3.24.
- depende de: .01; toca .04 (por que Q não basta) sem repeti-lo.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.15
- pt: Pelo teorema do ponto fixo de Banach, toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo.
- en: By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
- fonte: Rudin, Teorema 9.23; Kreyszig, Teorema 5.1-2.
- depende de: .07 (usa "completo").
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### cauchy_sequences.16
- pt: O produto de duas sequências de Cauchy de números reais é uma sequência de Cauchy.
- en: The product of two Cauchy sequences of real numbers is a Cauchy sequence.
- fonte: Tao, Analysis I, seção 5.3.
- depende de: .05 (a prova usa que são limitadas), sem enunciá-lo.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

---

## supremum (Supremo / Supremum)

Atuais: .01 cota superior; .02 supremo é a menor cota superior; .03 axioma da completude; .04 o supremo não precisa pertencer ao conjunto.

### supremum.05
- pt: O ínfimo de A é a maior das cotas inferiores de A, isto é, dos números menores ou iguais a todo elemento de A.
- en: The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
- fonte: Rudin, Definição 1.8; Abbott, Definição 1.3.3.
- depende de: nenhum (espelha .01 e .02 sem repeti-los).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.06 ⚠
- pt: Uma cota superior s de A é o supremo de A se e somente se, para todo epsilon positivo, existe um elemento de A maior que s menos epsilon.
- en: An upper bound s of A is the supremum of A if and only if, for every positive epsilon, there is an element of A greater than s minus epsilon.
- fonte: Abbott, Lema 1.3.8; Bartle e Sherbert, Lema 2.3.4.
- depende de: .01, .02.
- ⚠ concorre com .02: é uma caracterização equivalente, e a página dela pode ser aceita como resposta a "o que é o supremo?".
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.07
- pt: Quando o supremo de um conjunto pertence a ele, o supremo é o máximo do conjunto.
- en: When the supremum of a set belongs to it, the supremum is the maximum of the set.
- fonte: Abbott, seção 1.3; Bartle e Sherbert, seção 2.3.
- depende de: complementa .04 sem contê-lo.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.08
- pt: Um conjunto tem no máximo um supremo.
- en: A set has at most one supremum.
- fonte: Bartle e Sherbert, seção 2.3; Abbott, seção 1.3.
- depende de: .02.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.09
- pt: Para um conjunto A não vazio e limitado inferiormente, o ínfimo de A é igual a menos o supremo do conjunto formado pelos opostos dos elementos de A.
- en: For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.
- fonte: Rudin, Teorema 1.11; Bartle e Sherbert, seção 2.4.
- depende de: .05 (usa "ínfimo").
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.10
- pt: Toda sequência crescente e limitada superiormente converge para o supremo do conjunto de seus termos.
- en: Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
- fonte: Abbott, Teorema 2.4.2; Rudin, Teorema 3.14.
- depende de: .03 (a prova usa a existência do supremo).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.11
- pt: A propriedade arquimediana, consequência do axioma da completude, diz que o conjunto dos números naturais não é limitado superiormente em R.
- en: The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in R.
- fonte: Rudin, Teorema 1.20(a); Abbott, Teorema 1.4.2.
- depende de: .03 (cita o axioma sem enunciá-lo).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.12
- pt: Os racionais não têm a propriedade do supremo: existem subconjuntos de Q não vazios e limitados superiormente que não têm supremo em Q.
- en: The rationals lack the least-upper-bound property: there are non-empty subsets of Q bounded above that have no supremum in Q.
- fonte: Rudin, Exemplos 1.1 e 1.9.
- depende de: contrasta com .03.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.13
- pt: Para conjuntos A e B não vazios e limitados superiormente, o supremo do conjunto das somas a + b é a soma dos supremos de A e de B.
- en: For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.
- fonte: Abbott, exercício 1.3.6; Bartle e Sherbert, seção 2.4.
- depende de: .02.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.14
- pt: Se A é não vazio, está contido em B e B é limitado superiormente, então o supremo de A é menor ou igual ao supremo de B.
- en: If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.
- fonte: Bartle e Sherbert, seção 2.4; Abbott, exercício 1.3.
- depende de: .02.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.15 ⚠
- pt: Na reta estendida, o supremo de um conjunto não limitado superiormente é, por convenção, mais infinito.
- en: In the extended real line, the supremum of a set that is not bounded above is, by convention, plus infinity.
- fonte: Rudin, seção 1.23.
- depende de: nenhum.
- ⚠ é convenção, não teorema, e parte dos textos de graduação deixa o supremo indefinido nesse caso; uma página com .15 pode parecer contradizer .03 para o filtro ("só conjuntos limitados têm supremo").
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### supremum.16
- pt: O limite superior de uma sequência limitada é o limite, quando n cresce, do supremo dos termos de índice maior ou igual a n.
- en: The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.
- fonte: Bartle e Sherbert, seção 3.4 (Definição 3.4.10 e Teorema 3.4.11); Rudin, Definição 3.16 (define pelo supremo dos limites subsequenciais, equivalente).
- depende de: .02.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

---

## expectation (Esperança / Expectation)

Atuais: .01 esperança discreta; .02 linearidade; .03 variância como esperança do desvio quadrático; .04 independência implica covariância zero, não a recíproca.

### expectation.05
- pt: A esperança de uma variável aleatória contínua é a integral, em toda a reta, de x multiplicado pela densidade de probabilidade.
- en: The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.
- fonte: Casella e Berger, Statistical Inference, Definição 2.2.1; DeGroot e Schervish, Probability and Statistics, seção 4.1.
- depende de: nenhum (paralelo contínuo de .01).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.06 ⚠
- pt: Para calcular a esperança de g(X), basta ponderar g(x) pela probabilidade ou pela densidade de X, sem obter antes a distribuição de g(X).
- en: To compute the expectation of g(X), it suffices to weight g(x) by the probability or density of X, without first finding the distribution of g(X).
- fonte: DeGroot e Schervish, Teorema 4.1.1; Casella e Berger, seção 2.2.
- depende de: .01, .05.
- ⚠ concorre com .01: com g a identidade, a página de .06 responde "como se calcula a esperança de uma variável discreta?".
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.07 ⚠
- pt: A variância também pode ser calculada como a esperança do quadrado menos o quadrado da esperança: Var(X) = E[X²] − (E[X])².
- en: The variance can also be computed as the expectation of the square minus the square of the expectation: Var(X) = E[X²] − (E[X])².
- fonte: DeGroot e Schervish, Teorema 4.3.1; Casella e Berger, seção 2.3.
- depende de: .03, .02.
- ⚠ concorre com .03: a página de .07 pode ser aceita como resposta a "o que é a variância?".
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.08
- pt: Para constantes a e b, Var(aX + b) = a² Var(X), de modo que somar uma constante não muda a variância.
- en: For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
- fonte: Casella e Berger, Teorema 2.3.4; DeGroot e Schervish, seção 4.3.
- depende de: .03.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.09 ⚠
- pt: Se X e Y são independentes, então E[XY] = E[X]E[Y].
- en: If X and Y are independent, then E[XY] = E[X]E[Y].
- fonte: Casella e Berger, Teorema 4.2.10; DeGroot e Schervish, Teorema 4.2.6.
- depende de: nenhum.
- ⚠ com .11 (definição de covariância) na mesma página, a primeira metade de .04 fica dedutível; uma página de .09 sozinha não responde .04.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.10
- pt: A variância de uma soma é Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
- en: The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
- fonte: Casella e Berger, Teorema 4.5.6; DeGroot e Schervish, Teorema 4.6.6.
- depende de: .11 (usa Cov).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.11
- pt: A covariância de X e Y é a esperança do produto dos desvios de cada variável em relação à sua média.
- en: The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
- fonte: Casella e Berger, Definição 4.5.1; DeGroot e Schervish, seção 4.6.
- depende de: nenhum (.04 usa o termo sem defini-lo).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.12
- pt: O coeficiente de correlação é a covariância dividida pelo produto dos desvios-padrão e sempre fica entre −1 e 1.
- en: The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
- fonte: Casella e Berger, Definição 4.5.2 e Teorema 4.5.7; DeGroot e Schervish, seção 4.6.
- depende de: .11.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.13
- pt: Pela desigualdade de Jensen, para toda função convexa g vale g(E[X]) ≤ E[g(X)].
- en: By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
- fonte: Casella e Berger, Teorema 4.7.7; DeGroot e Schervish, seção 4.2.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.14
- pt: Pela desigualdade de Chebyshev, a probabilidade de X se afastar da média por pelo menos t, com t positivo, é no máximo Var(X) dividido por t².
- en: By Chebyshev's inequality, the probability that X deviates from its mean by at least t, for positive t, is at most Var(X) divided by t².
- fonte: DeGroot e Schervish, Teorema 6.2.2; Casella e Berger, Teorema 3.6.1.
- depende de: .03 (usa a variância).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.15
- pt: Pela lei da esperança total, a esperança de X é a esperança da esperança condicional de X dado Y: E[X] = E[E[X | Y]].
- en: By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].
- fonte: Casella e Berger, Teorema 4.4.3; DeGroot e Schervish, Teorema 4.7.1.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### expectation.16 ⚠
- pt: Nem toda variável aleatória tem esperança: na distribuição de Cauchy, a integral que definiria a média não converge.
- en: Not every random variable has an expectation: for the Cauchy distribution, the integral that would define the mean does not converge.
- fonte: Casella e Berger, Exemplo 2.2.4; DeGroot e Schervish, seção 4.1.
- depende de: .05.
- ⚠ colisão lexical: "Cauchy" é o termo do título de `cauchy_sequences`, e num documento denso o BM25 pode trazer a página de sequências de Cauchy para esta pergunta. Pode ser desejável como distrator, mas é uma variável a mais que o desenho não declara.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

---

## estimators (Estimadores / Estimators)

Atuais: .01 não viesado; .02 média amostral não viesada; .03 variância amostral com n − 1 e com n; .04 consistência.

### estimators.05
- pt: O erro quadrático médio de um estimador é a esperança do quadrado da diferença entre o estimador e o parâmetro.
- en: The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter.
- fonte: Casella e Berger, Definição 7.3.1.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.06 ⚠
- pt: O erro quadrático médio de um estimador é igual à sua variância mais o quadrado do seu viés.
- en: The mean squared error of an estimator equals its variance plus the square of its bias.
- fonte: Casella e Berger, seção 7.3.1 (equação 7.3.1); DeGroot e Schervish, seção 8.7.
- depende de: .05; usa "viés", que o banco não define (.01 só define "não viesado").
- ⚠ concorre com .05 (a página de .06 pode ser aceita como resposta a "o que é o erro quadrático médio?"), e a regra 2 da 0010 pode reprovar a página se o writer definir o viés para usá-lo.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.07
- pt: O erro-padrão de um estimador é o desvio-padrão da sua distribuição amostral.
- en: The standard error of an estimator is the standard deviation of its sampling distribution.
- fonte: Wasserman, All of Statistics, seção 6.3; Casella e Berger, seção 5.2.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.08
- pt: A variância da média amostral de n observações independentes e identicamente distribuídas com variância sigma² é sigma² dividido por n.
- en: The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
- fonte: Casella e Berger, Teorema 5.2.6.
- depende de: nenhum (complementa .02).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.09
- pt: O estimador de máxima verossimilhança é o valor do parâmetro que maximiza a função de verossimilhança dos dados observados.
- en: The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
- fonte: Casella e Berger, Definição 7.2.4; DeGroot e Schervish, seção 7.5.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.10
- pt: Pela invariância da máxima verossimilhança, se theta-chapéu é o estimador de máxima verossimilhança de theta, então g(theta-chapéu) é o estimador de máxima verossimilhança de g(theta).
- en: By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).
- fonte: Casella e Berger, Teorema 7.2.10; DeGroot e Schervish, Teorema 7.6.1.
- depende de: .09.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.11
- pt: O método dos momentos estima os parâmetros igualando os momentos amostrais aos momentos populacionais correspondentes e resolvendo as equações.
- en: The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.
- fonte: Casella e Berger, seção 7.2.1; DeGroot e Schervish, seção 7.6.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.12 ⚠
- pt: Sob condições de regularidade, a desigualdade de Cramér-Rao diz que a variância de um estimador não viesado do parâmetro é pelo menos o inverso da informação de Fisher da amostra.
- en: Under regularity conditions, the Cramér-Rao inequality states that the variance of an unbiased estimator of the parameter is at least the inverse of the Fisher information of the sample.
- fonte: Casella e Berger, Teorema 7.3.9 e Corolário 7.3.10; DeGroot e Schervish, seção 8.8.
- depende de: .01.
- ⚠ "condições de regularidade" fica vago numa frase só, e a forma vale para estimar o próprio parâmetro (para g(theta) o numerador muda); um estudante pode perguntar quais condições, e a página não as tem.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.13
- pt: Pelo teorema de Rao-Blackwell, a esperança condicional de um estimador não viesado dada uma estatística suficiente é um estimador não viesado com variância menor ou igual.
- en: By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
- fonte: Casella e Berger, Teorema 7.3.17; DeGroot e Schervish, seção 7.9.
- depende de: .01, .14.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.14
- pt: Uma estatística é suficiente para um parâmetro quando a distribuição condicional da amostra, dada a estatística, não depende do parâmetro.
- en: A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
- fonte: Casella e Berger, Definição 6.2.1; DeGroot e Schervish, seção 7.7.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.15
- pt: Um estimador cujo erro quadrático médio tende a zero quando o tamanho da amostra cresce é consistente.
- en: An estimator whose mean squared error tends to zero as the sample size grows is consistent.
- fonte: Casella e Berger, Teorema 10.1.3.
- depende de: .04 (usa "consistente" sem defini-lo), .05.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### estimators.16
- pt: O desvio-padrão amostral, raiz quadrada da variância amostral com denominador n menos 1, é um estimador viesado do desvio-padrão populacional.
- en: The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.
- fonte: DeGroot e Schervish, seção 8.7; segue de Jensen (expectation.13).
- depende de: .03 (cita a variância amostral com n − 1 sem dizer que é não viesada).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário: (vale para toda distribuição não degenerada; o viés é para baixo)

---

## limiting_reagent (Reagente limitante / Limiting reagent)

Atuais: .01 definição; .02 o excesso sobra; .03 identificar dividindo mols pelo coeficiente; .04 rendimento teórico pelo limitante.

### limiting_reagent.05
- pt: O rendimento percentual é o rendimento real dividido pelo rendimento teórico, multiplicado por 100.
- en: The percent yield is the actual yield divided by the theoretical yield, multiplied by 100.
- fonte: Brown et al., Chemistry: The Central Science, seção 3.7; Atkins e Jones, Chemical Principles, Fundamentos M.
- depende de: .04 (usa "rendimento teórico").
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.06
- pt: O rendimento real costuma ficar abaixo do teórico por causa de reações incompletas, reações paralelas e perdas na separação do produto.
- en: The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product.
- fonte: Brown et al., seção 3.7; Atkins e Jones, Fundamentos M.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.07 ⚠
- pt: Quando os reagentes estão exatamente na proporção estequiométrica, todos se esgotam ao mesmo tempo e nenhum sobra em excesso.
- en: When the reagents are exactly in the stoichiometric ratio, they are all used up at the same time and none is left in excess.
- fonte: Atkins e Jones, Fundamentos M; Brown et al., seção 3.7.
- depende de: .01, .02.
- ⚠ os livros divergem em como chamar esse caso (há quem diga que todos são limitantes, há quem diga que não há limitante); a frase evita o nome, e um estudante que pergunte "qual é o limitante?" não tem resposta na página.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.08
- pt: O reagente presente em menor massa não é necessariamente o reagente limitante.
- en: The reagent present in the smaller mass is not necessarily the limiting reagent.
- fonte: Brown et al., seção 3.7.
- depende de: .09 (a razão é que os coeficientes relacionam mols, não massas), sem enunciá-lo.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.09
- pt: Os coeficientes de uma equação química balanceada dão a razão entre as quantidades de matéria de reagentes e produtos, e não entre suas massas.
- en: The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents and products, not between their masses.
- fonte: Brown et al., seção 3.6; Atkins e Jones, Fundamentos L.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.10
- pt: A quantidade de matéria de uma amostra, em mols, é a sua massa dividida pela massa molar da substância.
- en: The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
- fonte: Brown et al., seção 3.4; Atkins e Jones, Fundamentos E.
- depende de: nenhum (estequiometria geral, usada para chegar a .03).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.11
- pt: A quantidade de matéria de um soluto em solução é o produto da sua concentração em quantidade de matéria pelo volume da solução.
- en: The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
- fonte: Brown et al., seção 4.5; Atkins e Jones, Fundamentos G.
- depende de: nenhum.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.12
- pt: A quantidade que sobra do reagente em excesso é a quantidade inicial dele menos a que reage com todo o reagente limitante.
- en: The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent.
- fonte: Brown et al., seção 3.7.
- depende de: .01, .02 (quantifica o que .02 só afirma).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.13
- pt: Qual reagente é o limitante depende das quantidades misturadas, e não da identidade das substâncias, de modo que a mesma reação pode ter limitantes diferentes em experimentos diferentes.
- en: Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments.
- fonte: Atkins e Jones, Fundamentos M; Brown et al., seção 3.7.
- depende de: .01.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.14 ⚠
- pt: Em sínteses, costuma-se pôr em excesso o reagente mais barato ou mais fácil de remover, para garantir o consumo completo do reagente mais valioso.
- en: In syntheses, the cheaper or more easily removed reagent is usually put in excess, to ensure the more valuable reagent is fully consumed.
- fonte: Brown et al., seção 3.7 (discussão); Clayden, Greeves e Warren, Organic Chemistry (prática de síntese).
- depende de: .02.
- ⚠ é uma prática, não uma proposição de livro-texto com teorema ou definição; "costuma-se" é difícil de julgar como verdadeiro ou falso, e a fonte não tem seção exata.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.15 ⚠
- pt: Numa síntese em várias etapas sucessivas, o rendimento global é o produto dos rendimentos fracionários de cada etapa.
- en: In a synthesis with several successive steps, the overall yield is the product of the fractional yields of the steps.
- fonte: Clayden, Greeves e Warren, Organic Chemistry; Brown et al., seção 3.7 (rendimento).
- depende de: .05 (rendimento como fração).
- ⚠ fica na borda do tópico (rendimento, não reagente limitante) e a fonte de química geral não tem seção exata.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### limiting_reagent.16
- pt: Num sistema fechado, pela conservação da massa, a massa dos produtos formados mais a do reagente que sobrou é igual à massa total dos reagentes iniciais.
- en: In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.
- fonte: Brown et al., seção 3.1; Atkins e Jones, Fundamentos A.
- depende de: .02.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

---

## gas_laws (Leis dos gases / Gas laws)

Atuais: .01 PV = nRT; .02 pressão parcial como pressão do gás sozinho; .03 temperatura absoluta; .04 desvio dos gases reais em alta pressão e baixa temperatura.

### gas_laws.05 ⚠
- pt: Pela lei de Boyle, a temperatura e quantidade de matéria constantes, a pressão de um gás é inversamente proporcional ao seu volume.
- en: By Boyle's law, at constant temperature and amount of substance, the pressure of a gas is inversely proportional to its volume.
- fonte: Atkins, Physical Chemistry, Tópico 1A.
- depende de: .01 (é um caso de .01).
- ⚠ dedutível de .01: no documento raso, a página com PV = nRT pode ser aceita como resposta a "o que diz a lei de Boyle?", e a pergunta sairia como `ANSWERED_ELSEWHERE`.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.06 ⚠
- pt: Pela lei de Charles, a pressão constante, o volume de uma quantidade fixa de gás é diretamente proporcional à sua temperatura absoluta.
- en: By Charles's law, at constant pressure, the volume of a fixed amount of gas is directly proportional to its absolute temperature.
- fonte: Atkins, Tópico 1A.
- depende de: .01, .03.
- ⚠ mesmo risco de .05 (dedutível de .01); além disso diz "temperatura absoluta" e pode ser aceita para a pergunta de .03.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.07
- pt: Pela lei de Dalton, a pressão total de uma mistura de gases ideais é a soma das pressões parciais dos componentes.
- en: By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its components.
- fonte: Atkins, Tópico 1A.
- depende de: .02 (usa "pressão parcial" sem defini-la).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.08 ⚠
- pt: A pressão parcial de um componente de uma mistura de gases ideais é a sua fração molar multiplicada pela pressão total.
- en: The partial pressure of a component of an ideal gas mixture is its mole fraction multiplied by the total pressure.
- fonte: Atkins, Tópico 1A.
- depende de: .02, .07.
- ⚠ concorre com .02: no Atkins esta é a definição de pressão parcial, e a página de .08 responde "o que é a pressão parcial?" (a execução de teste da 0010 já teve uma derivação de pressão parcial respondendo outra página).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.09
- pt: A constante dos gases R vale aproximadamente 8,314 J por mol por kelvin.
- en: The gas constant R is approximately 8.314 J per mole per kelvin.
- fonte: Atkins, Tópico 1A e tabela de constantes fundamentais.
- depende de: .01 (nomeia R sem repetir a equação).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário: (número permitido: é constante definitória)

### gas_laws.10 ⚠
- pt: Um mol de gás ideal a 0 °C e 1 atm ocupa cerca de 22,4 litros.
- en: One mole of an ideal gas at 0 °C and 1 atm occupies about 22.4 litres.
- fonte: Atkins, Tópico 1A (volume molar); Brown et al., seção 10.4.
- depende de: .01.
- ⚠ a condição "normal" mudou: a IUPAC usa 1 bar desde 1982 (22,7 L), e há textos com 25 °C (24,5 L); o número é derivado, não definitório, e a frase fixa a condição para não ficar ambígua.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.11
- pt: A equação de van der Waals corrige a lei dos gases ideais com um termo para as atrações entre as moléculas e outro para o volume que as próprias moléculas ocupam.
- en: The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy.
- fonte: Atkins, Tópico 1C.2.
- depende de: .01; explica .04 sem dizer quando o desvio acontece.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.12
- pt: O fator de compressibilidade Z = PV/(nRT) vale 1 para um gás ideal, e o seu afastamento de 1 mede o desvio de um gás real do comportamento ideal.
- en: The compressibility factor Z = PV/(nRT) equals 1 for an ideal gas, and its departure from 1 measures how far a real gas deviates from ideal behaviour.
- fonte: Atkins, Tópico 1C.1.
- depende de: .01.
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.13
- pt: Pela teoria cinética dos gases, a energia cinética média de translação de uma molécula é três meios de k vezes a temperatura absoluta, em que k é a constante de Boltzmann.
- en: According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of k times the absolute temperature, where k is the Boltzmann constant.
- fonte: Atkins, Tópico 1B.1.
- depende de: .03 (usa a temperatura absoluta sem afirmar .03).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.14
- pt: A velocidade quadrática média das moléculas de um gás é a raiz quadrada de 3RT dividido pela massa molar.
- en: The root-mean-square speed of the molecules of a gas is the square root of 3RT divided by the molar mass.
- fonte: Atkins, Tópico 1B.1 (equação 1B.3).
- depende de: .09 (R).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.15
- pt: Pela lei de Graham, a taxa de efusão de um gás é inversamente proporcional à raiz quadrada da sua massa molar.
- en: By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
- fonte: Atkins, Tópico 1B.2; Atkins e Jones, seção 4.
- depende de: nenhum (consequência de .14, sem contê-lo).
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:

### gas_laws.16 ⚠
- pt: O modelo do gás ideal supõe moléculas de volume desprezível que não interagem entre si, a não ser nas colisões elásticas.
- en: The ideal gas model assumes molecules of negligible volume that do not interact with each other except in elastic collisions.
- fonte: Atkins, Tópico 1B.1 (hipóteses do modelo cinético).
- depende de: nenhum.
- ⚠ concorre com .11: a página da correção de van der Waals (atrações e volume próprio) pode ser aceita como resposta a "o que o modelo do gás ideal supõe?".
- [ ] aprovo  [ ] corrigir  [ ] rejeitar
- comentário:
