## Regressão linear

A regressão linear simples por mínimos quadrados possui propriedades geométricas e algébricas que vale a pena destacar desde o início do estudo do tema. A tabela a seguir resume três resultados fundamentais que serão discutidos ao longo desta seção.

| Propriedade | Enunciado | Interpretação |
|---|---|---|
| Ponto central da reta | A reta ajustada passa pelo ponto das médias de $x$ e de $y$ | O centro de massa dos dados pertence à reta de mínimos quadrados |
| Coeficiente angular | O coeficiente angular é a covariância entre $x$ e $y$ dividida pela variância de $x$ | A inclinação mede a associação linear entre as variáveis |
| Multicolinearidade | Multicolinearidade forte entre regressores aumenta a variância das estimativas dos coeficientes | Regressores muito correlacionados tornam as estimativas instáveis |

Comecemos pela geometria do ajuste: na regressão simples por mínimos quadrados, a reta ajustada passa pelo ponto das médias de $x$ e de $y$, ou seja, pelo par $(\bar{x}, \bar{y})$. Isso significa que o centro de massa da nuvem de pontos sempre pertence à reta estimada, o que confere uma interpretação natural ao ajuste. Quanto à inclinação, o coeficiente angular da regressão simples é a covariância entre $x$ e $y$ dividida pela variância de $x$, isto é, $\hat{\beta}_1 = \dfrac{\operatorname{Cov}(x, y)}{\operatorname{Var}(x)}$. Essa expressão mostra que a inclinação captura diretamente a associação linear entre as variáveis, normalizada pela dispersão de $x$. Já no contexto de regressão múltipla, um cuidado importante diz respeito à correlação entre os preditores. Quando há multicolinearidade forte entre regressores, a variância das estimativas dos coeficientes aumenta, tornando-as pouco precisas e difíceis de interpretar. Em conjunto, esses três resultados ajudam a compreender tanto o comportamento geométrico do ajuste quanto os limites práticos da estimação por mínimos quadrados.

## Regressão linear

A regressão linear busca explicar o comportamento de uma variável $y$ a partir de uma ou mais variáveis explicativas, os regressores. Um ponto central dessa análise é a escolha correta das variáveis que entram no modelo. Quando uma variável relevante é omitida e essa variável é correlacionada com os regressores incluídos, os coeficientes estimados ficam enviesados. Isso ocorre porque o efeito da variável omitida acaba sendo absorvido pelos regressores presentes no modelo, distorcendo a interpretação dos parâmetros. Para entender melhor a relação entre ajuste e associação, considere o modelo de regressão simples, com apenas um regressor $x$. O coeficiente de determinação mede a qualidade do ajuste e, nesse caso, admite uma expressão particular:

$$R^2 = r_{xy}^2$$

Ou seja, na regressão simples, o $R^2$ é o quadrado do coeficiente de correlação entre $x$ e $y$. Assim, quanto maior a correlação linear entre as duas variáveis, maior a proporção da variabilidade de $y$ explicada pela regressão. Essa conexão entre $R^2$ e correlação, contudo, não deve ser interpretada de forma causal. A correlação entre duas variáveis não implica que uma cause a outra. Duas variáveis podem estar correlacionadas porque ambas respondem a um fator comum, ou mesmo por coincidência nos dados observados. Esses três pontos se complementam no uso cuidadoso da regressão. A omissão de variáveis relevantes correlacionadas com os regressores compromete a estimativa dos coeficientes, gerando viés. O $R^2$, por sua vez, resume o ajuste por meio da correlação na regressão simples. E a correlação, embora útil para medir associação, não autoriza conclusões causais. Portanto, o analista deve combinar atenção à especificação do modelo com cautela na interpretação dos resultados.

## Regressão linear

A regressão linear é uma técnica estatística utilizada para modelar a relação entre uma variável resposta e uma ou mais variáveis explicativas, ajustando aos dados uma reta ou um hiperplano que descreva essa relação. Para avaliar a qualidade do ajuste obtido, utiliza-se o coeficiente de determinação, denotado por $R^2$. O $R^2$ é a fração da variância de $y$ explicada pelo modelo. Em outras palavras, o $R^2$ mede a proporção da variabilidade total da variável resposta que consegue ser capturada pelo ajuste linear. Seu valor está contido no intervalo de $0$ a $1$: valores próximos de $1$ indicam que o modelo explica grande parte da variância de $y$, enquanto valores próximos de $0$ indicam que o modelo explica pouca dessa variância. Dessa forma, o $R^2$ serve como uma medida resumida do poder explicativo do modelo de regressão ajustado.

## Regressão linear

A regressão linear ajusta um modelo linear aos dados, e o método dos mínimos quadrados é o critério de ajuste usual. Dados os pontos $(x_i, y_i)$, o modelo prevê valores $\hat{y}_i = a + b x_i$, e os resíduos são as diferenças $e_i = y_i - \hat{y}_i$ entre valores observados e previstos. O método dos mínimos quadrados escolhe os coeficientes que minimizam a soma dos quadrados dos resíduos. A função objetivo é

$$S(a, b) = \sum_{i=1}^{n} (y_i - a - b x_i)^2.$$

Derivando $S$ em relação a $a$ e a $b$ e igualando as derivadas a zero, obtemos as equações normais

$$\frac{\partial S}{\partial a} = -2 \sum_{i=1}^{n} (y_i - a - b x_i) = 0, \qquad \frac{\partial S}{\partial b} = -2 \sum_{i=1}^{n} x_i (y_i - a - b x_i) = 0.$$

Resolvendo esse sistema linear, encontramos os coeficientes $\hat{a}$ e $\hat{b}$ que tornam mínima a soma dos quadrados dos resíduos, e esses são justamente os coeficientes escolhidos pelo método dos mínimos quadrados.
