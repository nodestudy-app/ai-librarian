## Regressão linear

A regressão linear simples estuda a relação entre uma variável explicativa $x$ e uma variável resposta $y$ por meio de uma reta ajustada aos dados. Nesse contexto, uma quantidade central para avaliar a qualidade do ajuste é o coeficiente de determinação, denotado por $R^2$. Na regressão simples, o $R^2$ é o quadrado do coeficiente de correlação entre $x$ e $y$. Assim, se $r$ é o coeficiente de correlação entre as duas variáveis, temos $R^2 = r^2$. Essa relação mostra que, no caso de uma única variável explicativa, a medida de ajuste do modelo decorre diretamente da associação linear entre $x$ e $y$. Como o quadrado de um número real é sempre não negativo, o $R^2$ resultante reflete a intensidade dessa associação linear elevada ao quadrado, ligando o coeficiente de correlação ao coeficiente de determinação do modelo ajustado.

## Lógica proposicional

A lógica proposicional e a lógica de predicados fornecem as ferramentas básicas para raciocinar com precisão sobre enunciados matemáticos. Dois conceitos centrais desse estudo são a negação de proposições quantificadas e a noção de tautologia. Os pontos essenciais são os seguintes:

- A negação da proposição "para todo $x$, $P(x)$" é a proposição "existe $x$ tal que não $P(x)$".
- Uma tautologia é uma fórmula verdadeira para qualquer valoração de suas variáveis.

A primeira regra mostra como negar um enunciado universal: para que "para todo $x$, $P(x)$" seja falso, basta que haja algum $x$ para o qual $P(x)$ falhe, o que se expressa por "existe $x$ tal que não $P(x)$". Em símbolos, a negação de $\forall x\, P(x)$ é $\exists x\, \neg P(x)$. Já a noção de tautologia descreve as fórmulas cuja verdade não depende dos valores atribuídos às suas variáveis: qualquer que seja a valoração considerada, a fórmula resulta verdadeira. Esses dois conceitos se complementam no estudo da lógica: a regra de negação de quantificadores permite transformar enunciados corretamente, enquanto o reconhecimento de tautologias identifica as formas de argumento que são sempre válidas, independentemente do conteúdo das proposições envolvidas.

## Regressão linear

A regressão linear simples busca descrever a relação entre uma variável resposta e uma variável explicativa por meio de uma reta. O método dos mínimos quadrados escolhe os coeficientes que minimizam a soma dos quadrados dos resíduos. Se os dados são $(x_i, y_i)$ e a reta ajustada é $\hat{y}_i = \hat{\beta}_0 + \hat{\beta}_1 x_i$, os resíduos são $e_i = y_i - \hat{y}_i$, e o objetivo é minimizar a função

$$S(\beta_0, \beta_1) = \sum_{i=1}^{n} (y_i - \beta_0 - \beta_1 x_i)^2.$$

Para encontrar o mínimo, derivamos $S$ em relação a $\beta_0$ e a $\beta_1$ e igualamos as derivadas a zero. A derivada em relação a $\beta_0$ produz a condição $\sum_i (y_i - \beta_0 - \beta_1 x_i) = 0$, que pode ser reescrita como $\bar{y} = \hat{\beta}_0 + \hat{\beta}_1 \bar{x}$. Essa condição mostra que, na regressão simples por mínimos quadrados, a reta ajustada passa pelo ponto das médias de $x$ e de $y$, ou seja, pelo ponto $(\bar{x}, \bar{y})$. Esse resultado é útil como verificação rápida dos cálculos e como propriedade interpretativa do ajuste. Quando passamos de um único regressor a vários regressores, surge uma preocupação nova: a correlação entre as variáveis explicativas. Multicolinearidade forte entre regressores aumenta a variância das estimativas dos coeficientes. Intuitivamente, quando dois regressores são quase combinações lineares um do outro, os dados têm pouca informação para separar os efeitos individuais de cada um, e as estimativas oscilam muito de amostra para amostra. Por isso, antes de interpretar coeficientes de um modelo com várias variáveis explicativas, é prudente examinar o grau de colinearidade entre os regressores.

## Lógica proposicional

A lógica proposicional oferece ferramentas para raciocinar sobre afirmações e suas negações. Duas dessas ferramentas são a prova por absurdo e as leis de De Morgan, que organizamos na tabela a seguir.

| Ferramenta | O que estabelece |
|---|---|
| Prova por absurdo | Supõe a negação da afirmação e chega a uma contradição. |
| Leis de De Morgan | A negação de uma conjunção equivale à disjunção das negações: $\neg(p \wedge q) \equiv \neg p \vee \neg q$. |

A prova por absurdo é um método em que se assume, inicialmente, a negação da afirmação que se deseja demonstrar. A partir dessa suposição, desenvolve-se o raciocínio até chegar a uma contradição, o que caracteriza o método. Já as leis de De Morgan tratam da negação de proposições compostas. Segundo essas leis, $\neg(p \wedge q)$ equivale a $\neg p \vee \neg q$, de modo que negar uma conjunção corresponde a negar cada uma de suas partes e ligá-las por uma disjunção. Essas duas ferramentas se conectam naturalmente: ao conduzir uma prova por absurdo, pode ser necessário manipular negações de proposições compostas, e as leis de De Morgan fornecem a equivalência $\neg(p \wedge q) \equiv \neg p \vee \neg q$ para esse fim.
