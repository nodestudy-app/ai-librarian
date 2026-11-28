## Esperança

A variância é a esperança do quadrado do desvio em relação à média. Essa medida descreve o quanto os valores de uma variável aleatória se afastam da sua média, considerando o quadrado dessa diferença. Ao elevar o desvio ao quadrado antes de calcular a esperança, evita-se que desvios positivos e negativos se cancelem na análise. Compreender essa definição a partir da esperança é fundamental para desenvolver propriedades envolvendo mais de uma variável. Quando se considera a soma de duas variáveis aleatórias $X$ e $Y$, a variância de uma soma é $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
$$

Essa expressão mostra que a variância da soma não depende apenas das variâncias individuais de $X$ e de $Y$. Ela inclui também o termo $2\text{Cov}(X, Y)$, que representa a contribuição conjunta das duas variáveis por meio da covariância entre elas. Portanto, o comportamento da soma $X + Y$ reflete tanto a variabilidade própria de cada variável quanto a relação expressa por $\text{Cov}(X, Y)$. Nesse contexto, é importante observar como a independência entre variáveis se relaciona com a covariância. Variáveis independentes têm covariância zero, mas covariância zero não implica independência. Quando $X$ e $Y$ são independentes, o termo $\text{Cov}(X, Y)$ é nulo, o que faz com que o termo $2\text{Cov}(X, Y)$ desapareça na expressão da variância da soma. Assim, para variáveis independentes, a variância da soma se reduz à soma das variâncias individuais, isto é, $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$. No entanto, a recíproca não é verdadeira, pois o fato de $\text{Cov}(X, Y)$ ser igual a zero não garante que $X$ e $Y$ sejam independentes. Dessa forma, a ausência de covariância é uma condição necessária para a independência, mas não suficiente para assegurá-la.

## Esperança

A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades. Em notação formal, para uma variável aleatória discreta $X$ que assume valores $x_i$ com probabilidades $p_i = P(X = x_i)$, sua esperança é dada por $E[X] = \sum_i x_i p_i$. Cada valor possível da variável contribui para essa soma na proporção direta da sua probabilidade de ocorrência. Desse modo, a esperança representa a média ponderada dos valores que a variável aleatória discreta pode assumir. Esse conceito serve de base para definir medidas que relacionam duas variáveis aleatórias, como a covariância. A covariância de $X$ e $Y$ é a esperança do produto dos desvios de cada variável em relação à sua média. Utilizando a notação de esperança, os desvios de $X$ e $Y$ em relação às suas respectivas médias são $X - E[X]$ e $Y - E[Y]$. Assim, a covariância entre $X$ e $Y$ é expressa formalmente por $\operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]$. Em outras palavras, calcula-se o produto entre o desvio de $X$ em relação à sua média e o desvio de $Y$ em relação à sua média, tomando-se em seguida a esperança desse produto. A partir da covariância, é possível obter uma medida relacionada que envolve os desvios-padrão das variáveis. O coeficiente de correlação é a covariância dividida pelo produto dos desvios-padrão e sempre fica entre $-1$ e $1$. Em termos formais, denotando os desvios-padrão de $X$ e $Y$ por $\sigma_X$ e $\sigma_Y$, o coeficiente de correlação é dado por $\rho_{X,Y} = \frac{\operatorname{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Substituindo a expressão da covariância, tem-se $\rho_{X,Y} = \frac{E[(X - E[X])(Y - E[Y])]}{\sigma_X \sigma_Y}$. Independentemente das variáveis consideradas, esse quociente satisfaz sempre a desigualdade $-1 \le \rho_{X,Y} \le 1$. Assim, o coeficiente de correlação reúne a covariância e os desvios-padrão em um único valor compreendido entre $-1$ e $1$.

## Esperança

O estudo da esperança matemática reúne resultados centrais para a compreensão do comportamento de variáveis aleatórias. A esperança de uma variável aleatória contínua é a integral, em toda a reta, de $x$ multiplicado pela densidade de probabilidade. Em termos formais, essa integral sobre toda a reta real acumula os valores $x$ ponderados pela densidade de probabilidade correspondente. Assim, o valor esperado no caso contínuo é obtido diretamente por meio dessa integração ao longo de todo o domínio real. Os três pontos principais que estruturam esta seção podem ser resumidos da seguinte forma:

- Pela lei da esperança total, a esperança de $X$ é a esperança da esperança condicional de $X$ dado $Y$: $E[X] = E[E[X \mid Y]]$.
- A esperança de uma variável aleatória contínua é a integral, em toda a reta, de $x$ multiplicado pela densidade de probabilidade.
- Pela desigualdade de Chebyshev, a probabilidade de $X$ se afastar da média por pelo menos $t$, com $t$ positivo, é no máximo $\mathrm{Var}(X)$ dividido por $t^2$.

A lei da esperança total estabelece que a esperança de $X$ coincide com a esperança da esperança condicional de $X$ dado $Y$, o que se escreve como $E[X] = E[E[X \mid Y]]$. Dessa igualdade, segue que o cálculo de $E[X]$ pode ser expresso pela média da esperança condicional $E[X \mid Y]$. Em outras palavras, ao tomar a esperança de $E[X \mid Y]$, recupera-se exatamente o valor de $E[X]$. Por fim, a desigualdade de Chebyshev fornece um limite superior para a probabilidade de $X$ se afastar de sua média. Especificamente, para qualquer $t > 0$, a probabilidade de $X$ se afastar da média por pelo menos $t$ é no máximo $\mathrm{Var}(X)$ dividido por $t^2$. Em notação matemática, isso significa que $P(|X - E[X]| \ge t) \le \mathrm{Var}(X) / t^2$ para todo $t$ positivo. Esses resultados sintetizam a definição integral da esperança contínua, a lei da esperança total e a limitação dada pela desigualdade de Chebyshev.

## Esperança

A esperança possui uma propriedade estrutural fundamental conhecida como linearidade. Para quaisquer constantes $a$ e $b$ e quaisquer variáveis $X$ e $Y$, a esperança da combinação linear $aX + bY$ coincide com a combinação linear das esperanças individuais. Essa relação pode ser expressa formalmente pela seguinte igualdade:

$$
E[aX + bY] = aE[X] + bE[Y]
$$

Em outras palavras, o operador de esperança distribui-se sobre a soma e permite retirar fatores constantes multiplicativos para fora do cálculo. A linearidade da esperança constitui um ponto de partida essencial para manipular expressões que envolvem somas ponderadas de variáveis. A partir dessa propriedade básica, torna-se possível decompor expressões compostas em parcelas mais simples de analisar. Além da linearidade, a relação entre a esperança e transformações não lineares é descrita pela desigualdade de Jensen. Segundo esse resultado, para toda função convexa $g$, o valor da função aplicada à esperança de $X$ é menor ou igual à esperança da função aplicada a $X$. Em notação matemática, a desigualdade de Jensen estabelece que:

$$
g(E[X]) \leq E[g(X)]
$$

Desse modo, ao aplicar uma função convexa $g$, a ordem entre a aplicação da função e o cálculo da esperança altera o resultado no sentido indicado pela desigualdade. Essa relação contrasta diretamente com o comportamento linear, no qual as constantes e as somas comutam exatamente com o operador de esperança. Assim, enquanto combinações lineares preservam a igualdade, funções convexas satisfazem uma limitação unilateral bem definida. Por fim, o efeito de transformações lineares sobre a variância segue uma regra específica para escalonamento e deslocamento. Para quaisquer constantes $a$ e $b$, a variância da variável transformada $aX + b$ relaciona-se com a variância original de $X$ pela expressão:

$$
\text{Var}(aX + b) = a^2 \text{Var}(X)
$$

Nota-se, portanto, que o fator multiplicativo $a$ afeta a variância ao quadrado, multiplicando $\text{Var}(X)$ por $a^2$. Por outro lado, a constante aditiva $b$ desaparece completamente da expressão final, de modo que somar uma constante não altera a variância. Em conjunto, essas três propriedades sintetizam o comportamento da esperança sob combinações lineares, a limitação imposta pela desigualdade de Jensen para funções convexas e a resposta da variância a transformações afins.
