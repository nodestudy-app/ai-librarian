## Esperança

A esperança satisfaz propriedades fundamentais que relacionam seu valor ao de transformações e combinações de variáveis aleatórias. Pela desigualdade de Jensen, para toda função convexa $g$ vale $g(E[X]) \le E[g(X)]$. Em outras palavras, ao aplicar uma função convexa $g$ à esperança de $X$, o resultado obtido nunca supera a esperança da própria função aplicada a $X$. Essa relação mostra que a ordem entre o cálculo da esperança e a aplicação de $g$ altera o valor final no sentido indicado pela desigualdade. Assim, a imagem da média sob uma função convexa funciona como um limite inferior para a média das imagens. Além dessa relação com funções convexas, é possível limitar o quanto uma variável aleatória se distancia de sua média. Pela desigualdade de Chebyshev, a probabilidade de $X$ se afastar da média por pelo menos $t$, com $t$ positivo, é no máximo $\operatorname{Var}(X)$ dividido por $t^2$. Em notação formal, para todo $t > 0$, essa afirmação estabelece que $P(|X - E[X]| \ge t) \le \frac{\operatorname{Var}(X)}{t^2}$. Dessa forma, o desvio em relação à média $E[X]$ por uma quantidade igual ou superior a $t$ tem sua probabilidade controlada pela razão entre a variância $\operatorname{Var}(X)$ e o quadrado de $t$. Quanto maior for o valor positivo de $t$, menor se torna esse limite superior dado por $\operatorname{Var}(X) / t^2$. Por fim, a esperança também possui uma propriedade estrutural simples ao lidar com combinações lineares. A esperança é linear: $E[aX + bY] = aE[X] + bE[Y]$ para quaisquer constantes $a$ e $b$. Isso significa que a esperança de uma soma ponderada de duas variáveis aleatórias $X$ e $Y$ coincide com a soma ponderada de suas esperanças individuais, mantendo os mesmos coeficientes constantes $a$ e $b$. De modo equivalente, é possível distribuir o operador de esperança sobre a soma e retirar as constantes multiplicativas $a$ e $b$ para fora dele. Essa linearidade vale de maneira geral para quaisquer escolhas das constantes $a$ e $b$.

## Esperança

A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades. Em notação formal, para uma variável aleatória discreta $X$ que assume valores $x_i$ com probabilidades $p_i$, a esperança $E[X]$ é dada por $E[X] = \sum_i x_i p_i$. Cada valor possível da variável é multiplicado pela sua respectiva probabilidade antes de todos os termos serem somados. Dessa forma, a média obtida reflete o peso de cada resultado possível na distribuição discreta. A variância é a esperança do quadrado do desvio em relação à média. Representando a média por $\mu = E[X]$, o desvio em relação à média é $X - \mu$, e a variância $\text{Var}(X)$ escreve-se como $\text{Var}(X) = E[(X - \mu)^2]$. Substituindo $\mu$ pela esperança, obtém-se a expressão equivalente $\text{Var}(X) = E[(X - E[X])^2]$. Assim, calcula-se primeiro a diferença entre a variável e sua média, eleva-se essa diferença ao quadrado e toma-se a esperança do resultado. O coeficiente de correlação é a covariância dividida pelo produto dos desvios-padrão e sempre fica entre $-1$ e $1$. Denotando a covariância entre $X$ e $Y$ por $\text{Cov}(X, Y)$ e os respectivos desvios-padrão por $\sigma_X$ e $\sigma_Y$, o coeficiente de correlação $\rho$ é expresso por $\rho = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Qualquer que seja o par de variáveis considerado, o valor de $\rho$ satisfaz a desigualdade $-1 \le \rho \le 1$.

| Conceito | Definição | Expressão formal |
| :--- | :--- | :--- |
| Esperança | Soma dos valores ponderados por suas probabilidades | $E[X] = \sum_i x_i p_i$ |
| Variância | Esperança do quadrado do desvio em relação à média | $\text{Var}(X) = E[(X - E[X])^2]$ |
| Coeficiente de correlação | Covariância dividida pelo produto dos desvios-padrão, entre $-1$ e $1$ | $\rho = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$ |

A tabela acima sintetiza as três definições apresentadas e suas respectivas fórmulas. Em conjunto, esses conceitos articulam a esperança de uma variável aleatória discreta, a variância e o coeficiente de correlação em uma mesma estrutura conceitual.

## Esperança

A esperança de uma variável aleatória contínua é a integral, em toda a reta, de $x$ multiplicado pela densidade de probabilidade. Se $X$ possui função densidade de probabilidade $f(x)$, essa esperança escreve-se como $\int_{-\infty}^{\infty} x f(x)\,dx$. Em outras palavras, integra-se o produto entre o valor $x$ e a densidade correspondente ao longo de toda a reta real. Ao considerar transformações lineares de uma variável aleatória $X$, observa-se como a variância responde a mudanças de escala e de posição. Para constantes $a$ e $b$, vale a relação $\text{Var}(aX + b) = a^2 \text{Var}(X)$, de modo que somar uma constante não muda a variância. O deslocamento representado pela constante $b$ não aparece no resultado final, pois somar uma constante não muda a variância. Por outro lado, o fator multiplicativo $a$ aparece elevado ao quadrado, multiplicando a variância original $\text{Var}(X)$ por $a^2$. Quando se analisam duas variáveis aleatórias em conjunto, a relação entre independência e covariância exige atenção cuidadosa. Variáveis independentes têm covariância zero, mas covariância zero não implica independência. Assim, a independência garante que a covariância seja nula, embora o inverso não seja verdadeiro em geral. Saber que a covariância entre duas variáveis é igual a zero não permite concluir que elas sejam independentes.

| Conceito | Relação ou definição | Observação |
| --- | --- | --- |
| Esperança contínua | $\int_{-\infty}^{\infty} x f(x)\,dx$ | Integral de $x$ pela densidade em toda a reta |
| Variância de $aX + b$ | $\text{Var}(aX + b) = a^2 \text{Var}(X)$ | Somar a constante $b$ não muda a variância |
| Independência e covariância | Independência implica covariância zero | Covariância zero não implica independência |

Esses três resultados sintetizam propriedades centrais sobre esperança, variância sob transformações lineares e a distinção entre covariância nula e independência.

## Esperança

A covariância de $X$ e $Y$ é a esperança do produto dos desvios de cada variável em relação à sua média. Em outras palavras, essa medida expressa o valor esperado obtido ao multiplicar o desvio de $X$ em torno de sua média pelo desvio de $Y$ em torno da média correspondente. Essa relação entre as duas variáveis aparece diretamente quando analisamos a variabilidade conjunta de sua soma. A variância de uma soma é $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
$$

Assim, a variância da soma de $X$ e $Y$ resulta da adição da variância de $X$, da variância de $Y$ e do dobro da covariância entre $X$ e $Y$. Dessa forma, o termo que envolve o produto dos desvios em relação às médias integra o cálculo da variância da soma. Além de relacionar desvios de duas variáveis, a esperança também pode ser obtida de maneira encadeada por meio de condicionamento. Pela lei da esperança total, a esperança de $X$ é a esperança da esperança condicional de $X$ dado $Y$: $E[X] = E[E[X \mid Y]]$.

$$
E[X] = E[E[X \mid Y]]
$$

Isso significa que o valor esperado de $X$ coincide com a esperança aplicada sobre a esperança condicional de $X$ quando se considera $Y$. Portanto, o cálculo de $E[X]$ pode ser expresso por meio da aplicação sucessiva da esperança sobre $E[X \mid Y]$.
