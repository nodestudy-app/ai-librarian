## Esperança

A variância de uma variável aleatória $X$ é a esperança do quadrado do desvio em relação à média. Em notação formal, essa grandeza escreve-se como a esperança de $(X - E[X])^2$, em que $E[X]$ representa a média de $X$. Assim, podemos expressar a variância diretamente pela fórmula a seguir.

$$
\text{Var}(X) = E[(X - E[X])^2]
$$

Essa expressão mostra que a variância reúne em um único valor a esperança do desvio quadrático em torno da média. Ao considerar duas variáveis aleatórias $X$ e $Y$, a variância de uma soma é dada por $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. Aplicando a definição de variância à soma $X + Y$, obtemos a esperança do quadrado do desvio da soma em relação à sua média. O desenvolvimento dessa expressão conduz diretamente à igualdade da variância da soma.

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
$$

Nessa fórmula, a variância da soma é formada pelas variâncias individuais de $X$ e de $Y$ acrescidas de duas vezes a covariância entre elas. A covariância que aparece na variância da soma também compõe o coeficiente de correlação entre $X$ e $Y$. O coeficiente de correlação é a covariância dividida pelo produto dos desvios-padrão e sempre fica entre $-1$ e $1$. Representando os desvios-padrão por $\sigma_X$ e $\sigma_Y$, o coeficiente de correlação $\rho(X, Y)$ escreve-se como a razão a seguir.

$$
\rho(X, Y) = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}
$$

Por essa razão, o valor obtido pela divisão da covariância pelo produto dos desvios-padrão permanece sempre entre $-1$ e $1$.

## Esperança

Nesta seção, reunimos três propriedades fundamentais que relacionam a esperança, a variância e funções convexas de variáveis aleatórias. Para constantes $a$ e $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, de modo que somar uma constante não muda a variância. Essa expressão mostra que o deslocamento aditivo representado por $b$ desaparece completamente no cálculo da variância. Por outro lado, a multiplicação da variável aleatória $X$ pela constante $a$ altera a variância por um fator igual a $a^2$. Assim, a transformação linear $aX + b$ preserva a invariância sob translações e escala a variância pelo quadrado do coeficiente multiplicativo. Passando à relação conjunta entre duas variáveis aleatórias, a covariância de $X$ e $Y$ é a esperança do produto dos desvios de cada variável em relação à sua média. Em outras palavras, considera-se o desvio de $X$ em torno de sua própria média e o desvio de $Y$ em torno da média de $Y$, multiplicam-se esses dois desvios e toma-se a esperança desse produto. Essa formulação expressa a covariância diretamente por meio da operação de esperança aplicada ao produto dos desvios centrados nas respectivas médias. A terceira propriedade envolve a composição de uma variável aleatória com uma função convexa. Pela desigualdade de Jensen, para toda função convexa $g$ vale $g(E[X]) \le E[g(X)]$. Isso significa que avaliar a função convexa $g$ na esperança $E[X]$ produz um valor menor ou igual à esperança da variável transformada $g(X)$. Dessa forma, a desigualdade estabelece uma comparação direta entre a imagem da média e a média das imagens sob qualquer função convexa $g$. A tabela a seguir organiza esses três resultados e suas respectivas expressões.

| Propriedade | Enunciado resumido | Expressão ou relação |
| :--- | :--- | :--- |
| Variância de transformação linear | Somar uma constante $b$ não altera a variância, enquanto multiplicar por $a$ escala por $a^2$ | $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ |
| Covariância | Esperança do produto dos desvios de $X$ e $Y$ em relação às suas médias | Produto dos desvios sob a esperança |
| Desigualdade de Jensen | Para toda função convexa $g$, o valor na esperança não supera a esperança da função | $g(E[X]) \le E[g(X)]$ |

Em conjunto, essas três relações sintetizam o comportamento da variância sob transformações lineares, a definição da covariância por meio da esperança e a ordenação dada pela desigualdade de Jensen para funções convexas.

## Esperança

Para uma variável aleatória discreta $X$, a esperança é obtida pela soma de todos os seus valores possíveis multiplicados pelas respectivas probabilidades. Em outras palavras, cada valor que a variável pode assumir contribui para o resultado final de acordo com o peso dado pela sua probabilidade de ocorrência. Essa soma ponderada sintetiza o comportamento esperado da variável aleatória discreta a partir de seus valores e de suas probabilidades. Dessa forma, a esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades. Além de ser obtida dessa maneira para variáveis discretas, a esperança possui uma propriedade central conhecida como linearidade. A esperança é linear, o que significa que $E[aX + bY] = aE[X] + bE[Y]$ para quaisquer constantes $a$ e $b$. Essa relação mostra que a esperança de uma combinação linear de duas variáveis aleatórias $X$ e $Y$ é igual à mesma combinação linear aplicada às esperanças individuais $E[X]$ e $E[Y]$. Assim, multiplicar uma variável por uma constante ou somar duas variáveis aleatórias com coeficientes constantes preserva a estrutura linear ao se calcular a esperança. Portanto, para quaisquer constantes $a$ e $b$, é possível decompor $E[aX + bY]$ diretamente em $aE[X] + bE[Y]$. Por fim, ao analisar a relação entre diferentes variáveis aleatórias, é necessário distinguir entre independência e covariância nula. Variáveis independentes têm covariância zero, mas covariância zero não implica independência. Isso quer dizer que, sempre que duas variáveis são independentes, a covariância entre elas é necessariamente igual a zero. No entanto, a recíproca não é verdadeira, pois verificar covariância zero entre duas variáveis não garante que elas sejam independentes. Dessa maneira, a independência assegura a covariância nula, ao passo que a covariância zero por si só não permite concluir que há independência entre as variáveis.

## Esperança

O estudo da esperança reúne resultados essenciais para descrever o comportamento médio de variáveis aleatórias e limitar seus desvios. No caso contínuo, a esperança de uma variável aleatória contínua é a integral, em toda a reta, de $x$ multiplicado pela densidade de probabilidade. Em notação formal, se $X$ possui densidade de probabilidade $f$, sua esperança $E[X]$ corresponde à integral $\int_{-\infty}^{\infty} x f(x) \, dx$ tomada sobre toda a reta real. Essa expressão sintetiza como os valores possíveis de $X$ são ponderados pela densidade de probabilidade ao longo de todo o domínio. Quando se considera uma segunda variável aleatória $Y$, a esperança de $X$ também pode ser obtida por meio do condicionamento. Pela lei da esperança total, a esperança de $X$ é a esperança da esperança condicional de $X$ dado $Y$: $E[X] = E[E[X \mid Y]]$. Dessa forma, o cálculo de $E[X]$ se reduz a determinar a esperança da variável $E[X \mid Y]$. Além do valor médio, é possível controlar o quanto uma variável aleatória se distancia dele. Pela desigualdade de Chebyshev, a probabilidade de $X$ se afastar da média por pelo menos $t$, com $t$ positivo, é no máximo $\mathrm{Var}(X)$ dividido por $t^2$. Em termos formais, para todo $t > 0$, tem-se $P(|X - E[X]| \ge t) \le \mathrm{Var}(X) / t^2$. Quanto maior o afastamento $t$ considerado em relação à média, menor é essa cota máxima dada por $\mathrm{Var}(X) / t^2$. Os pontos principais dessa seção podem ser resumidos a seguir:

- A esperança de uma variável aleatória contínua é a integral, em toda a reta, de $x$ multiplicado pela densidade de probabilidade, ou seja, $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$.
- Pela lei da esperança total, vale a identidade $E[X] = E[E[X \mid Y]]$, expressando a esperança de $X$ como a esperança da esperança condicional de $X$ dado $Y$.
- Pela desigualdade de Chebyshev, para todo $t > 0$, a probabilidade de $X$ se afastar da média por pelo menos $t$ é no máximo $\mathrm{Var}(X) / t^2$.

Esses três resultados articulam a definição integral no caso contínuo, o cálculo por condicionamento e o controle probabilístico dos desvios em torno da média.
