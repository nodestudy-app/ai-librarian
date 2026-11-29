## Esperança

Pela lei da esperança total, a esperança de $X$ é a esperança da esperança condicional de $X$ dado $Y$.

$$
E[X] = E[E[X \mid Y]]
$$

Essa relação expressa que o valor esperado de $X$ pode ser obtido ao se tomar a esperança da sua esperança condicional dado $Y$. A covariância de $X$ e $Y$ é a esperança do produto dos desvios de cada variável em relação à sua média.

$$
\operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]
$$

Em outros termos, multiplica-se o desvio de $X$ em relação à sua média pelo desvio de $Y$ em relação à sua média e calcula-se a esperança desse produto. Um caso direto dessa construção surge quando se observa o desvio de uma única variável em relação à sua própria média. A variância é a esperança do quadrado do desvio em relação à média.

$$
\operatorname{Var}(X) = E[(X - E[X])^2]
$$

Ao substituir $Y$ por $X$ na expressão da covariância, o produto dos desvios $(X - E[X])(Y - E[Y])$ reduz-se a $(X - E[X])(X - E[X])$, que corresponde exatamente ao quadrado do desvio $(X - E[X])^2$. Dessa forma, a esperança do produto dos desvios quando ambas as variáveis são iguais a $X$ coincide com a esperança do quadrado do desvio de $X$ em relação à sua média, mostrando que $\operatorname{Cov}(X, X) = \operatorname{Var}(X)$.

## Esperança

Nesta seção, reunimos três resultados sobre esperança, variância e covariância.

- Pela desigualdade de Jensen, para toda função convexa $g$ vale $g(E[X]) \le E[g(X)]$.
- Para constantes $a$ e $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, de modo que somar uma constante não muda a variância.
- Variáveis independentes têm covariância zero, mas covariância zero não implica independência.

O primeiro resultado trata da relação entre a esperança de uma função de $X$ e a função aplicada à esperança de $X$. Pela desigualdade de Jensen, sempre que $g$ for uma função convexa, tem-se $g(E[X]) \le E[g(X)]$. Em outras palavras, aplicar uma função convexa à esperança produz um valor menor ou igual à esperança da função aplicada à variável. Essa desigualdade vale para toda função convexa $g$, garantindo uma comparação direta entre $g(E[X])$ e $E[g(X)]$. O segundo resultado descreve como a variância se comporta diante de transformações lineares da forma $aX + b$. Para quaisquer constantes $a$ e $b$, vale a identidade $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$. Disso segue imediatamente que somar uma constante $b$ não altera a variância da variável. Por outro lado, multiplicar $X$ pela constante $a$ multiplica a variância pelo fator $a^2$. O terceiro resultado esclarece a relação entre independência e covariância nula. Se duas variáveis são independentes, então sua covariância é igual a zero. No entanto, a recíproca não é verdadeira, pois covariância zero não implica independência. Assim, saber que a covariância entre duas variáveis é nula não basta para concluir que elas são independentes. Em conjunto, esses três pontos sintetizam propriedades fundamentais para a análise de variáveis aleatórias.

## Esperança

O estudo da esperança e das medidas de dispersão começa pela análise de como a variabilidade se comporta quando combinamos duas variáveis aleatórias. A variância de uma soma é dada por $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. Essa expressão mostra que a variância da soma de $X$ e $Y$ resulta da soma das variâncias individuais, acrescida do dobro da covariância entre essas variáveis. Assim, a covariância aparece diretamente na fórmula como o termo que acompanha o fator $2$ ao se calcular $\text{Var}(X + Y)$. Compreender essa relação é fundamental para acompanhar as próximas medidas que relacionam duas variáveis. Além da covariância presente na variância da soma, outra medida importante que a utiliza é o coeficiente de correlação. O coeficiente de correlação é a covariância dividida pelo produto dos desvios-padrão e sempre fica entre $-1$ e $1$. Em termos simbólicos, sendo $\text{Cov}(X, Y)$ a covariância e $\sigma_X$ e $\sigma_Y$ os respectivos desvios-padrão, esse coeficiente é expresso pela razão $\frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$. O valor obtido por essa divisão nunca ultrapassa os limites desse intervalo, permanecendo sempre maior ou igual a $-1$ e menor ou igual a $1$. Dessa forma, o coeficiente de correlação sintetiza a covariância normalizada pelo produto dos desvios-padrão dentro de uma faixa fixa. Passando agora para o caso de uma única variável aleatória contínua, é possível definir diretamente o seu valor esperado. A esperança de uma variável aleatória contínua é a integral, em toda a reta, de $x$ multiplicado pela densidade de probabilidade. Na notação matemática, representando a densidade de probabilidade por $f(x)$, escreve-se essa esperança como $\int_{-\infty}^{+\infty} x f(x) \, dx$. A integração percorre toda a reta real, de $-\infty$ até $+\infty$, acumulando o produto da variável $x$ pela sua função densidade de probabilidade. Com isso, encerra-se a apresentação dessas três propriedades centrais sobre esperança, variância da soma e correlação.

## Esperança

A esperança de uma variável aleatória discreta $X$ é obtida pela soma de todos os valores que ela pode assumir, cada um multiplicado por sua respectiva probabilidade. Em notação formal, se $X$ assume valores $x_i$ com probabilidades $P(X = x_i)$, então a esperança $E[X]$ é dada por $E[X] = \sum_i x_i P(X = x_i)$. Essa soma ponderada sintetiza os possíveis resultados da variável aleatória discreta de acordo com o peso probabilístico de cada valor. Dessa forma, cada valor possível contribui para a esperança proporcionalmente à sua probabilidade de ocorrência. Além disso, a esperança possui a propriedade da linearidade. Para quaisquer variáveis aleatórias $X$ e $Y$ e quaisquer constantes $a$ e $b$, vale a igualdade $E[aX + bY] = aE[X] + bE[Y]$. Isso significa que a esperança de uma combinação linear de variáveis aleatórias coincide com a mesma combinação linear das esperanças individuais. Consequentemente, constantes multiplicativas podem ser retiradas de dentro do operador de esperança, e a esperança de uma soma se separa na soma das esperanças. Essa propriedade é fundamental para a análise de expressões envolvendo múltiplas variáveis aleatórias. Por fim, a relação entre o afastamento de uma variável aleatória em relação à sua média e a sua variância é expressa pela desigualdade de Chebyshev. Pela desigualdade de Chebyshev, a probabilidade de $X$ se afastar da média por pelo menos $t$, com $t$ positivo, é no máximo $\operatorname{Var}(X)$ dividido por $t^2$. Em termos formais, escrevemos que $P(|X - E[X]| \ge t) \le \frac{\operatorname{Var}(X)}{t^2}$ para todo $t > 0$. Assim, quanto maior for o valor positivo de $t$, menor será o limite superior $\frac{\operatorname{Var}(X)}{t^2}$ para a probabilidade de um desvio dessa magnitude. De modo equivalente, a desigualdade estabelece um teto para a probabilidade de $X$ se distanciar da média por uma quantidade igual ou superior a $t$.
