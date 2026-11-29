## Sequências de Cauchy

O estudo das sequências de Cauchy é fundamental para a análise matemática. Uma sequência é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice a partir do qual dois termos quaisquer distam menos que $\varepsilon$. Em notação formal, para uma sequência $(x_n)$, isso significa que para todo $\varepsilon > 0$ existe $N$ tal que, se $m, n \ge N$, então $|x_m - x_n| < \varepsilon$. Em outras palavras, os termos da sequência tornam-se arbitrariamente próximos uns dos outros à medida que os índices avançam. Essa condição caracteriza o comportamento interno dos termos sem fazer referência direta a um limite. A relação entre convergência e essa propriedade é estabelecida diretamente nos números reais. Toda sequência convergente em $\mathbb{R}$ é de Cauchy. Assim, a convergência em $\mathbb{R}$ garante automaticamente a condição de Cauchy. Os pontos principais desta seção podem ser resumidos nos seguintes itens:

- Uma sequência é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice $N$ tal que dois termos quaisquer com índices maiores ou iguais a $N$ distam menos que $\varepsilon$.
- Toda sequência convergente em $\mathbb{R}$ é de Cauchy.
- Pelo critério de Cauchy para séries, uma série converge se e somente se, para todo $\varepsilon > 0$, existe um índice a partir do qual qualquer soma de termos consecutivos tem módulo menor que $\varepsilon$.
- Pelo teorema do ponto fixo de Banach, toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo.

O critério de Cauchy estende essa mesma ideia para o contexto das séries. Pelo critério de Cauchy para séries, uma série converge se e somente se, para todo $\varepsilon > 0$, existe um índice a partir do qual qualquer soma de termos consecutivos tem módulo menor que $\varepsilon$. Para uma série $\sum a_k$, isso equivale a dizer que existe $N$ tal que, para quaisquer $n \ge m \ge N$, vale $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$. Por fim, o conceito de completude conecta essas noções a resultados sobre pontos fixos. Pelo teorema do ponto fixo de Banach, toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo. Em termos formais, se $T: X \to X$ é uma contração em um espaço métrico completo e não vazio $X$, então existe um único $x \in X$ tal que $T(x) = x$. O teorema assegura simultaneamente a existência e a unicidade desse ponto fixo sob as hipóteses dadas. Dessa forma, a propriedade de Cauchy e a completude articulam-se como pilares centrais da análise.

## Esperança

A covariância de $X$ e $Y$ é a esperança do produto dos desvios de cada variável em relação à sua média. Em notação formal, essa grandeza é expressa pela esperança do produto $(X - E[X])(Y - E[Y])$, conforme apresentado a seguir.

$$
\text{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]
$$

Nessa expressão, cada fator representa o afastamento da respectiva variável em relação à sua própria média. Ao multiplicar esses dois desvios e tomar a esperança do resultado, obtém-se exatamente a covariância entre $X$ e $Y$. A relação entre a covariância e a independência exige atenção cuidadosa. Variáveis independentes têm covariância zero, mas covariância zero não implica independência. Ou seja, se $X$ e $Y$ são independentes, então o valor de $\text{Cov}(X, Y)$ é necessariamente igual a zero. Contudo, a recíproca não é verdadeira, pois encontrar $\text{Cov}(X, Y) = 0$ não garante que $X$ e $Y$ sejam independentes. Portanto, a ausência de covariância não é suficiente para concluir a independência entre as duas variáveis. Passando à análise dos desvios de uma única variável em relação à sua média, considera-se a desigualdade de Chebyshev. Pela desigualdade de Chebyshev, a probabilidade de $X$ se afastar da média por pelo menos $t$, com $t$ positivo, é no máximo $\text{Var}(X)$ dividido por $t^2$. Escrevendo essa afirmação com símbolos matemáticos, para todo $t > 0$, tem-se a seguinte cota superior.

$$
P(|X - E[X]| \ge t) \le \frac{\text{Var}(X)}{t^2}
$$

Essa desigualdade estabelece um limite máximo para a probabilidade de que a distância entre $X$ e sua média $E[X]$ seja maior ou igual a $t$. Assim, a razão entre $\text{Var}(X)$ e o quadrado de $t$ limita superiormente a probabilidade desse afastamento. Por fim, a desigualdade de Jensen relaciona a esperança de uma função convexa com a função aplicada à esperança. Pela desigualdade de Jensen, para toda função convexa $g$ vale $g(E[X]) \le E[g(X)]$.

$$
g(E[X]) \le E[g(X)]
$$

Em outras palavras, ao aplicar uma função convexa $g$ à esperança $E[X]$, obtém-se um valor menor ou igual à esperança da função aplicada à variável $X$. Dessa forma, a desigualdade compara diretamente $g(E[X])$ e $E[g(X)]$, garantindo que o primeiro termo não supera o segundo quando $g$ é convexa.

## Supremo

Uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. Em termos formais, um número $M$ é uma cota superior de $A$ quando vale a desigualdade $a \le M$ para todo $a \in A$.

$$
a \le M \quad \text{para todo } a \in A
$$

Dessa forma, qualquer elemento pertencente ao conjunto $A$ não ultrapassa o valor dessa cota superior $M$. Quando o supremo de um conjunto pertence a ele, o supremo é o máximo do conjunto. Assim, se denotarmos o supremo de um conjunto $A$ por $\sup A$ e tivermos $\sup A \in A$, então esse valor coincide com o máximo de $A$. Nesse caso, o próprio supremo faz parte dos elementos do conjunto e assume o papel de seu maior elemento. Para conjuntos $A$ e $B$ não vazios e limitados superiormente, o supremo do conjunto das somas $a + b$ é a soma dos supremos de $A$ e de $B$. Se considerarmos o conjunto formado por todas as somas $a + b$, com $a \in A$ e $b \in B$, obtemos a seguinte igualdade.

$$
\sup\{a + b : a \in A,\; b \in B\} = \sup A + \sup B
$$

Portanto, para determinar o supremo do conjunto das somas, basta calcular separadamente o supremo de $A$ e o supremo de $B$ e somar esses dois valores. Essa relação mostra como a operação de tomar o supremo se comporta diante da soma de elementos de dois conjuntos não vazios e limitados superiormente. O limite superior de uma sequência limitada é o limite, quando $n$ cresce, do supremo dos termos de índice maior ou igual a $n$. Dada uma sequência limitada $(x_k)$, consideramos, para cada $n$, o supremo do conjunto dos termos $x_k$ tais que $k \ge n$.

$$
\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \sup_{k \ge n} x_k
$$

À medida que $n$ cresce, observamos o comportamento desse supremo dos termos de índice maior ou igual a $n$, cujo limite define o limite superior da sequência limitada.

## Estimadores

No estudo de estimadores, é essencial compreender as propriedades que relacionam as estatísticas calculadas na amostra aos parâmetros da população. A média amostral é um estimador não viesado da média populacional. Em termos formais, sendo $\bar{X}$ a média amostral e $\mu$ a média populacional, essa propriedade significa que o valor esperado de $\bar{X}$ coincide com $\mu$, ou seja, $E(\bar{X}) = \mu$. Dessa forma, a média amostral não apresenta viés sistemático ao estimar a média da população. Outra propriedade central refere-se à suficiência de uma estatística em relação a um parâmetro. Uma estatística é suficiente para um parâmetro quando a distribuição condicional da amostra, dada a estatística, não depende do parâmetro. Se denotarmos a amostra por $X$, a estatística por $T(X)$ e o parâmetro por $\theta$, a distribuição condicional de $X$ dado $T(X) = t$ é independente de $\theta$. Isso indica que, uma vez conhecido o valor da estatística suficiente, a distribuição da amostra restante não traz dependência adicional em relação ao parâmetro de interesse. Além do viés e da suficiência, analisa-se o comportamento do estimador à medida que o tamanho amostral aumenta. Consistência significa que o estimador converge em probabilidade para o parâmetro quando $n$ cresce. Para um estimador $\hat{\theta}_n$ de um parâmetro $\theta$, essa convergência em probabilidade é expressa por $\hat{\theta}_n \xrightarrow{p} \theta$ quando $n \to \infty$. Assim, o aumento de $n$ aproxima probabilisticamente o estimador do valor do parâmetro populacional. Os pontos principais dessas propriedades podem ser resumidos a seguir:

- A média amostral $\bar{X}$ é um estimador não viesado da média populacional $\mu$.
- Uma estatística $T(X)$ é suficiente para $\theta$ quando a distribuição condicional da amostra dada $T(X)$ não depende de $\theta$.
- Um estimador $\hat{\theta}_n$ é consistente quando converge em probabilidade para $\theta$ à medida que $n$ cresce.
- O desvio-padrão amostral $S$, definido como a raiz quadrada da variância amostral com denominador $n - 1$, é um estimador viesado do desvio-padrão populacional $\sigma$.

Por fim, convém destacar o comportamento específico da estimativa de dispersão. O desvio-padrão amostral, raiz quadrada da variância amostral com denominador $n$ menos 1, é um estimador viesado do desvio-padrão populacional. Representando a variância amostral por $S^2$ com denominador $n - 1$, o desvio-padrão amostral é dado por $S = \sqrt{S^2}$, e seu valor esperado $E(S)$ não é igual ao desvio-padrão populacional $\sigma$. Portanto, mesmo utilizando o denominador $n - 1$ na variância amostral, a extração da raiz quadrada resulta em um estimador que possui viés em relação a $\sigma$.
