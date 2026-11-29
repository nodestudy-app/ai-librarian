## Sequências de Cauchy

Todo subconjunto fechado de um espaço métrico completo é, com a mesma métrica, um espaço completo. Seja $(X, d)$ um espaço métrico completo e seja $F \subseteq X$ um subconjunto fechado. Se $(x_n)$ é uma sequência de Cauchy em $(F, d)$, então $(x_n)$ também é uma sequência de Cauchy em $(X, d)$. Como $(X, d)$ é completo, existe $x \in X$ tal que $x_n \to x$. Pelo fato de $F$ ser fechado em $X$, o limite $x$ pertence a $F$. Logo, toda sequência de Cauchy em $(F, d)$ converge em $F$, o que mostra que $(F, d)$ é um espaço métrico completo. A diferença entre termos consecutivos tender a zero não basta para uma sequência ser de Cauchy, e as somas parciais da série harmônica são um contraexemplo. Considere a sequência $(s_n)$ das somas parciais da série harmônica, dada por

$$
s_n = \sum_{k=1}^{n} \frac{1}{k}
$$

A diferença entre termos consecutivos satisfaz $s_{n+1} - s_n = \frac{1}{n+1}$, que tende a zero quando $n \to \infty$. Apesar disso, a sequência $(s_n)$ não é de Cauchy. Portanto, a condição de a diferença entre termos consecutivos tender a zero não é suficiente para garantir que uma sequência seja de Cauchy. Nos racionais existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de $\sqrt{2}$. Seja $(r_n)$ a sequência em $\mathbb{Q}$ formada pelas aproximações decimais de $\sqrt{2}$. Essa sequência é de Cauchy, mas não converge em $\mathbb{Q}$. Assim, em $\mathbb{Q}$ há sequências de Cauchy que não possuem limite em $\mathbb{Q}$.

## Sequências de Cauchy

Uma sequência $(a_n)$ é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual dois termos quaisquer distam menos que $\varepsilon$. Em notação formal, essa condição expressa-se da seguinte maneira:

$$
\forall \varepsilon > 0,\ \exists N \in \mathbb{N} \text{ tal que } m, n \ge N \implies |a_m - a_n| < \varepsilon
$$

Em outras palavras, por menor que seja o valor positivo $\varepsilon$ escolhido, todos os termos da sequência a partir de certo índice permanecem a uma distância inferior a $\varepsilon$ uns dos outros. Toda sequência convergente em $\mathbb{R}$ é de Cauchy. Desse modo, a convergência em $\mathbb{R}$ implica necessariamente a condição de Cauchy. A recíproca também é verdadeira no conjunto dos números reais. Em $\mathbb{R}$, toda sequência de Cauchy converge, e isso equivale à completude de $\mathbb{R}$. Reunindo esses dois resultados, conclui-se que uma sequência em $\mathbb{R}$ converge se e somente se é de Cauchy. A completude de $\mathbb{R}$ traduz-se, portanto, na garantia de que a proximidade mútua dos termos a partir de certo índice é suficiente para assegurar a convergência da sequência. Esse comportamento estende-se naturalmente ao estudo das séries. Pelo critério de Cauchy para séries, uma série $\sum a_k$ converge se e somente se, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual qualquer soma de termos consecutivos tem módulo menor que $\varepsilon$. Formalmente, escrevemos:

$$
\forall \varepsilon > 0,\ \exists N \in \mathbb{N} \text{ tal que } n \ge m \ge N \implies \left|\sum_{k=m}^{n} a_k\right| < \varepsilon
$$

Assim, tanto para sequências quanto para séries em $\mathbb{R}$, a condição de Cauchy caracteriza completamente a convergência.

## Sequências de Cauchy

O estudo das sequências de Cauchy reúne propriedades fundamentais para a análise. Se uma sequência de Cauchy $(x_n)$ possui uma subsequência $(x_{n_k})$ convergente para um limite $L$, então a sequência inteira $(x_n)$ também converge para o mesmo limite $L$. Em outras palavras, a convergência de apenas uma subsequência para $L$ garante que todos os termos da sequência de Cauchy se aproximam de $L$. Assim, basta identificar o limite $L$ de uma subsequência para determinar o comportamento de toda a sequência.

- Se uma sequência de Cauchy tem uma subsequência convergente, então a sequência inteira converge para o mesmo limite.
- Toda sequência de Cauchy de números reais é limitada.
- Pelo teorema do ponto fixo de Banach, toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo.

Além dessa relação com subsequências, toda sequência de Cauchy $(x_n)$ de números reais é limitada. Isso significa que a sequência permanece confinada, sem crescer indefinidamente. Portanto, qualquer sequência de Cauchy em $\mathbb{R}$ é necessariamente limitada. Em um contexto mais amplo, o teorema do ponto fixo de Banach estabelece que toda contração $T: X \to X$ de um espaço métrico completo e não vazio $X$ em si mesmo tem exatamente um ponto fixo. Ou seja, existe um único elemento $x \in X$ tal que $T(x) = x$. Dessa forma, a completude e a não vacuidade do espaço métrico, aliadas à condição de contração, asseguram tanto a existência quanto a unicidade desse ponto fixo.

## Sequências de Cauchy

O critério de Cauchy para convergência uniforme estabelece uma condição equivalente para que uma sequência de funções $(f_n)$ convirja uniformemente em um conjunto. Segundo esse critério, a sequência de funções converge uniformemente nesse conjunto se, e somente se, para todo $\epsilon > 0$, existir um índice a partir do qual $|f_n(x) - f_m(x)| < \epsilon$ para todo $x$ pertencente ao conjunto. Em outras palavras, a diferença entre quaisquer dois termos da sequência com índices suficientemente grandes torna-se menor do que $\epsilon$ de maneira simultânea para todos os pontos $x$ do conjunto. Essa formulação caracteriza a convergência uniforme inteiramente por meio da proximidade entre os próprios termos $f_n(x)$ e $f_m(x)$ da sequência. Além do contexto das sequências de funções, o conceito de sequência de Cauchy também aparece associado às sequências contrativas. Uma sequência contrativa é aquela em que a distância entre termos consecutivos encolhe, a cada passo, pelo menos por um fator fixo menor que $1$. Toda sequência contrativa com essa propriedade é uma sequência de Cauchy. Isso significa que a redução progressiva da distância entre termos vizinhos por um fator fixo menor que $1$ garante que a sequência seja de Cauchy. Outra propriedade importante refere-se às operações algébricas entre sequências de Cauchy de números reais. O produto de duas sequências de Cauchy de números reais é também uma sequência de Cauchy. Dessa forma, ao multiplicar termo a termo duas sequências de Cauchy reais, o resultado obtido preserva a condição de ser uma sequência de Cauchy.

| Tópico | Enunciado principal | Elemento central |
| --- | --- | --- |
| Critério de Cauchy para convergência uniforme | $(f_n)$ converge uniformemente no conjunto se, e somente se, para todo $\epsilon > 0$, existe índice a partir do qual $|f_n(x) - f_m(x)| < \epsilon$ para todo $x$ do conjunto | Proximidade uniforme entre $f_n(x)$ e $f_m(x)$ |
| Sequência contrativa | A distância entre termos consecutivos encolhe pelo menos por um fator fixo menor que $1$ a cada passo, logo é de Cauchy | Fator fixo menor que $1$ |
| Produto de sequências de Cauchy | O produto de duas sequências de Cauchy de números reais é uma sequência de Cauchy | Preservação da propriedade no produto |

A tabela acima sintetiza os três resultados apresentados sobre sequências de Cauchy e convergência uniforme. Em conjunto, essas afirmações mostram como a condição de Cauchy se manifesta tanto na convergência uniforme de funções quanto em sequências contrativas e no produto de sequências reais.
