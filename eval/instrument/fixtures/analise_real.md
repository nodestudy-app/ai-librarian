# Análise Real: completude e sequências

## Supremo e ínfimo

Seja $A \subset \mathbb{R}$ um conjunto não vazio e limitado superiormente. Uma cota superior de $A$
é um número $M$ tal que $a \le M$ para todo $a \in A$. O supremo de $A$, escrito $\sup A$, é a menor
das cotas superiores. O axioma da completude afirma que todo conjunto não vazio e limitado
superiormente possui supremo em $\mathbb{R}$. É exatamente esse axioma que distingue os reais dos
racionais: o conjunto $\{q \in \mathbb{Q} : q^2 < 2\}$ é limitado superiormente e não tem supremo
dentro de $\mathbb{Q}$.

O ínfimo é a noção simétrica: a maior das cotas inferiores, escrita $\inf A$.

## Sequências de Cauchy

Uma sequência $(x_n)$ é de Cauchy quando, para todo $\varepsilon > 0$, existe $N$ tal que
$|x_n - x_m| < \varepsilon$ sempre que $n, m > N$. A definição não menciona limite algum: ela fala
apenas da proximidade entre os próprios termos, o que a torna verificável sem se conhecer o
candidato a limite.

Em $\mathbb{R}$ vale a recíproca do fato elementar de que toda sequência convergente é de Cauchy:
toda sequência de Cauchy converge. Essa equivalência é uma forma de enunciar a completude, e é falsa
em $\mathbb{Q}$, onde a sequência das aproximações decimais de $\sqrt{2}$ é de Cauchy sem convergir.

## Teorema de Bolzano-Weierstrass

Toda sequência limitada de números reais possui uma subsequência convergente. A demonstração usual
constrói uma subsequência por bisseções sucessivas de um intervalo que contém infinitos termos,
e o limite aparece como o único ponto comum a todos os intervalos encaixados.
