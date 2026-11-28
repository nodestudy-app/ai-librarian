## Regressão linear

A regressão linear simples busca explicar a variável dependente $y$ por meio de um único regressor $x$. Nesse contexto, uma relação importante conecta a qualidade do ajuste à associação entre as variáveis: na regressão simples, o R² é o quadrado do coeficiente de correlação entre x e y. Assim, quanto maior a correlação linear entre $x$ e $y$, maior será o R² da regressão. Para ver isso, escreva o coeficiente de determinação como a razão entre a soma dos quadrados explicada e a soma dos quadrados total:

$$R^2 = \frac{\sum_i (\hat{y}_i - \bar{y})^2}{\sum_i (y_i - \bar{y})^2}$$

Na regressão simples, essa razão se reduz exatamente ao quadrado da correlação amostral entre $x$ e $y$, o que mostra que o ajuste depende inteiramente da força da associação linear entre as duas variáveis. Um cuidado essencial na especificação do modelo diz respeito às variáveis omitidas. A omissão de uma variável relevante correlacionada com os regressores causa viés nos coeficientes estimados. Isso ocorre porque o efeito da variável deixada de fora acaba sendo absorvido pelos regressores incluídos, distorcendo os coeficientes. Portanto, além de avaliar o ajuste pelo R², é fundamental justificar a escolha das variáveis do modelo.

## Regressão linear

A regressão linear é uma das ferramentas mais utilizadas para descrever a relação entre variáveis, mas sua interpretação exige cuidado. Um ponto central é que a correlação entre duas variáveis não implica que uma cause a outra. Duas variáveis podem variar juntas por coincidência, pela influência de um terceiro fator comum ou até pela forma como os dados foram coletados, sem que exista qualquer relação causal entre elas. Por isso, ao ajustar um modelo de regressão, é essencial não confundir associação estatística com causalidade. Outro aspecto importante diz respeito à qualidade das estimativas dos coeficientes. Quando há multicolinearidade forte entre regressores, ou seja, quando as variáveis explicativas são altamente correlacionadas entre si, a variância das estimativas dos coeficientes aumenta. Isso significa que os coeficientes estimados tornam-se menos precisos e mais sensíveis a pequenas variações nos dados. Em resumo, os cuidados principais ao interpretar um modelo de regressão linear são:

- A correlação entre duas variáveis não implica que uma cause a outra.
- A multicolinearidade forte entre regressores aumenta a variância das estimativas dos coeficientes.

Esses dois pontos devem sempre ser levados em conta na análise e na interpretação dos resultados de um modelo de regressão.

## Regressão linear

A regressão linear busca explicar o comportamento de uma variável resposta a partir de outras variáveis, e a qualidade desse ajuste costuma ser resumida por uma única medida.

| Medida | Interpretação |
|---|---|
| $R^2$ | Fração da variância de $y$ explicada pelo modelo |
| $1 - R^2$ | Fração da variância de $y$ não explicada pelo modelo |

O $R^2$ é a fração da variância de $y$ explicada pelo modelo, o que o torna uma medida natural de ajuste. Quando o $R^2$ é próximo de $1$, o modelo consegue explicar a maior parte da variância de $y$. Quando o $R^2$ é próximo de $0$, o modelo explica pouca coisa, e a variância de $y$ permanece essencialmente sem explicação. Assim, o $R^2$ resume, em um único número entre $0$ e $1$, o quanto o modelo captura da variabilidade dos dados observados.

## Regressão linear

A regressão linear simples ajusta uma reta aos dados por meio de dois coeficientes: o intercepto e o coeficiente angular. O coeficiente angular mede a inclinação da reta e é obtido pela razão entre a covariância entre $x$ e $y$ e a variância de $x$, ou seja, $\beta_1 = \dfrac{\text{Cov}(x, y)}{\text{Var}(x)}$. A escolha dos coeficientes segue o método dos mínimos quadrados, que seleciona aqueles que minimizam a soma dos quadrados dos resíduos, isto é, a soma das diferenças ao quadrado entre os valores observados e os valores ajustados pela reta.

| Aspecto | Descrição |
| --- | --- |
| Coeficiente angular | Covariância entre $x$ e $y$ dividida pela variância de $x$ |
| Método dos mínimos quadrados | Escolhe os coeficientes que minimizam a soma dos quadrados dos resíduos |

Observe que os dois fatos se conectam: o coeficiente angular apresentado na tabela é justamente um dos coeficientes que o método dos mínimos quadrados seleciona, de modo que a fórmula baseada na covariância e na variância resulta do critério de minimização da soma dos quadrados dos resíduos.
