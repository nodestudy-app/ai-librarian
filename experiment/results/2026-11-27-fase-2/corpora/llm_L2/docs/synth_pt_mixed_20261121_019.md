## Distribuição normal

A distribuição normal é um dos modelos mais importantes da estatística, e duas de suas propriedades merecem destaque.

- Cerca de $95\%$ da probabilidade de uma variável normal está a menos de $1{,}96$ desvios padrão da média, ou seja, no intervalo $\mu \pm 1{,}96\sigma$.
- A soma de variáveis normais independentes também tem distribuição normal.

A primeira propriedade explica por que o valor $1{,}96$ aparece com tanta frequência na construção de intervalos de confiança e em testes de hipóteses: ele delimita a região central que concentra aproximadamente $95\%$ da probabilidade total da distribuição. A segunda propriedade, conhecida como estabilidade da soma, garante que, se $X$ e $Y$ são variáveis normais independentes, então $X + Y$ também segue uma distribuição normal. Isso é muito útil na prática, pois permite combinar quantidades aleatórias sem abandonar o modelo normal. Juntas, essas duas propriedades tornam a distribuição normal uma ferramenta central: a primeira fornece uma referência rápida para quantificar a dispersão em torno da média, enquanto a segunda assegura que operações de soma entre variáveis normais independentes preservam a forma da distribuição, facilitando o cálculo de probabilidades em situações que envolvem múltiplas fontes de variação.

## Distribuição normal

A distribuição normal é um dos modelos mais importantes da estatística, e compreender seus parâmetros é essencial para o estudo que faremos a seguir.

- Uma normal fica determinada por dois parâmetros, a média e a variância.
- A distribuição normal é simétrica em torno da média, que coincide com a mediana e a moda.

O primeiro ponto merece destaque: basta conhecermos a média $\mu$ e a variância $\sigma^2$ para sabermos exatamente qual distribuição normal estamos tratando. Não há nenhum outro parâmetro a especificar, o que torna esse modelo bastante econômico do ponto de vista descritivo. Uma vez fixados esses dois valores, a distribuição fica completamente determinada. O segundo ponto descreve o formato da curva. Como a distribuição é simétrica em torno da média, os valores se distribuem de maneira equilibrada à esquerda e à direita desse centro. Essa simetria tem uma consequência importante: a média, a mediana e a moda assumem o mesmo valor, de modo que o centro da distribuição pode ser identificado por qualquer uma dessas três medidas. Assim, o ponto de maior concentração da curva coincide com o valor que divide a área ao meio e com a média aritmética da distribuição. Em resumo, os dois parâmetros definem a normal, e a simetria garante a coincidência entre média, mediana e moda.

## Distribuição normal

A distribuição normal é uma das mais importantes da estatística, e um caso especial dela merece destaque: a normal padrão, que tem média zero e variância um. Para entender por que esse caso é tão útil, considere uma variável aleatória $X$ com distribuição normal qualquer, de média $\mu$ e desvio padrão $\sigma$. Podemos transformá-la em uma nova variável $Z$ por meio da operação

$$Z = \frac{X - \mu}{\sigma}$$

Ou seja, padronizar uma variável normal consiste em subtrair a média e dividir pelo desvio padrão. Essa transformação desloca a distribuição para que seu centro fique em zero e reescala os valores em unidades de desvios padrão. O resultado é que a variável $Z$ obtida dessa forma tem distribuição normal padrão, isto é, uma normal com média zero e variância um. Em símbolos, escrevemos $Z \sim N(0, 1)$. A importância desse procedimento está no fato de que qualquer variável normal pode ser levada à normal padrão pela padronização. Assim, o estudo de todas as distribuições normais se reduz ao estudo de uma única delas, a normal padrão, cujos valores são amplamente tabelados e utilizados em cálculos de probabilidades.

## Distribuição normal

A distribuição normal é um dos modelos mais importantes da estatística, e sua forma em sino traz consequências práticas muito úteis para a interpretação de dados.

- Na distribuição normal, cerca de 68% da probabilidade fica a menos de um desvio padrão da média.
- Em símbolos, se $X$ é normal com média $\mu$ e desvio padrão $\sigma$, então aproximadamente 68% da probabilidade está contida no intervalo entre $\mu - \sigma$ e $\mu + \sigma$.

Esse resultado é conhecido como regra empírica e serve como referência rápida para avaliar a dispersão dos valores em torno da média. Quando conhecemos $\mu$ e $\sigma$, podemos ter uma boa noção de onde se concentra a maior parte da probabilidade sem precisar de cálculos elaborados. Assim, valores que caem fora dessa faixa já se destacam como relativamente incomuns, o que torna a regra uma ferramenta valiosa de análise exploratória.
