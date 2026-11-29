## Distribuição normal

A distribuição normal padrão é obtida a partir de uma variável aleatória normal qualquer por meio da transformação de padronização. Se $X$ tem média $\mu$ e desvio padrão $\sigma$, definimos

$$Z = \frac{X - \mu}{\sigma}.$$

Essa transformação subtrai a média e divide pelo desvio padrão, de modo que a nova variável $Z$ fica centrada em zero e com dispersão unitária. De fato, aplicando as propriedades de esperança e variância, obtemos

$$E[Z] = E\!\left[\frac{X-\mu}{\sigma}\right] = \frac{E[X]-\mu}{\sigma} = 0,$$

e, analogamente,

$$\mathrm{Var}(Z) = \mathrm{Var}\!\left(\frac{X-\mu}{\sigma}\right) = \frac{\mathrm{Var}(X)}{\sigma^2} = 1.$$

Portanto, a normal padrão tem média zero e variância um, o que a torna a forma canônica da distribuição normal, amplamente utilizada como referência para o cálculo de probabilidades.

## Distribuição normal

A distribuição normal é um dos modelos mais importantes da estatística, e sua forma simétrica em torno da média permite descrever com precisão como a probabilidade se concentra perto do centro.

- Na normal, cerca de 68% da probabilidade fica a menos de um desvio padrão da média.
- De modo equivalente, o intervalo de $\mu - \sigma$ a $\mu + \sigma$, onde $\mu$ é a média e $\sigma$ é o desvio padrão, contém aproximadamente 68% da probabilidade total.

Essa é a chamada regra de um desvio padrão, que resume de forma simples o comportamento dos valores em torno do centro da distribuição. Em termos práticos, ao conhecer a média e o desvio padrão de uma variável normal, já é possível saber que a grande maioria das observações se situa a uma distância de até um desvio padrão dessa média. O resultado é útil porque mostra que, quanto mais próximo da média, maior a concentração de probabilidade, enquanto os valores muito distantes dela se tornam progressivamente mais raros.

## Distribuição normal

A distribuição normal é um dos modelos mais importantes da estatística, e suas propriedades fundamentais facilitam muito o trabalho com dados contínuos. Uma característica essencial desse modelo é que a soma de variáveis normais independentes também tem distribuição normal. Isso significa que, se combinamos várias quantidades que seguem esse tipo de distribuição e que não influenciam umas às outras, o resultado dessa combinação aditiva continua sendo descrito por uma normal. Essa propriedade de fechamento sob a soma torna o modelo extremamente conveniente em situações em que um total é formado por diversas parcelas independentes. Outra propriedade importante é a simetria. A distribuição normal é simétrica em torno da média, que coincide com a mediana e a moda. Em outras palavras, os três principais valores de tendência central se sobrepõem em um único ponto, localizado exatamente no centro da curva. A metade esquerda da distribuição é o espelho da metade direita, e não há assimetria para a esquerda nem para a direita. Essa simetria em torno da média reflete-se na forma característica do gráfico da densidade, cujo pico ocorre justamente nesse ponto central. Além disso, é possível transformar qualquer variável normal em uma variável de referência por meio da padronização. Padronizar uma variável normal consiste em subtrair a média e dividir pelo desvio padrão, o que dá a normal padrão. Esse procedimento remove a localização e a escala originais da variável, deixando apenas a estrutura comum a todas as normais. Assim, qualquer problema envolvendo uma variável normal pode ser convertido em um problema equivalente envolvendo a normal padrão, o que simplifica o estudo e a comparação entre diferentes variáveis. Em resumo, a soma de normais independentes permanece normal, a distribuição é simétrica em torno da média, que é também mediana e moda, e a padronização, feita subtraindo a média e dividindo pelo desvio padrão, produz a normal padrão.

## Distribuição normal

A distribuição normal é um modelo de probabilidade amplamente utilizado, e sua forma simétrica em torno da média permite descrever com precisão como os valores se distribuem perto do centro.

- Na distribuição normal, cerca de 95% da probabilidade fica a menos de $1{,}96$ desvios padrão da média.
- Em termos práticos, isso corresponde ao intervalo entre $\mu - 1{,}96\,\sigma$ e $\mu + 1{,}96\,\sigma$, em que $\mu$ é a média e $\sigma$ é o desvio padrão.

O valor $1{,}96$ funciona, assim, como uma referência central para construir intervalos que capturam a maior parte da probabilidade da distribuição. Quanto maior o desvio padrão, mais largos se tornam os limites desse intervalo, pois a dispersão dos dados em torno da média aumenta. Em aplicações práticas, esse fato fundamenta a construção de intervalos de confiança e testes de hipóteses, nos quais o nível de 95% de probabilidade é amplamente adotado como padrão de referência.
