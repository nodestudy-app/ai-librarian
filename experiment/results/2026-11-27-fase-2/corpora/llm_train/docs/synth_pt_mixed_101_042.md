## Juros compostos

Nos juros simples, os juros de cada período incidem apenas sobre o capital inicial. Isso significa que, se um capital $C$ rende a uma taxa $i$ por período, o montante após $t$ períodos é dado por $M = C(1 + it)$, pois os juros são calculados sempre sobre o mesmo valor de partida. Nos juros compostos, por outro lado, os juros de cada período incidem sobre o montante acumulado até então, e não apenas sobre o capital inicial. Assim, o montante após $t$ períodos passa a ser

$$M = C(1+i)^t$$

pois a cada período o fator de crescimento multiplica o resultado anterior. Essa diferença tem consequências importantes quando comparamos taxas em períodos diferentes. Considere, por exemplo, uma taxa de $1\%$ ao mês, ou seja, $i = 0{,}01$. Para encontrar a taxa anual equivalente em juros compostos, aplicamos o fator de capitalização doze vezes, uma vez por mês ao longo do ano.

$$1{,}01^{12} \approx 1{,}1268$$

Portanto, a taxa anual equivalente a $1\%$ ao mês em juros compostos é cerca de $12{,}68\%$, e não simplesmente $12\%$, como ocorreria se os juros incidissem apenas sobre o capital inicial. Um caso limite interessante é o da capitalização contínua, em que os juros são capitalizados a cada instante. Nesse regime, o montante é o capital vezes $e$ elevado a taxa vezes tempo, isto é,

$$M = C e^{it}$$

em que $e$ é a base do logaritmo natural. A função exponencial descreve, assim, o crescimento do capital quando a capitalização se torna contínua, generalizando a fórmula dos juros compostos por períodos discretos.

## Integral definida

A integral definida surge do problema de calcular a área sob o gráfico de uma função contínua. Para isso, dividimos o intervalo $[a, b]$ em subintervalos, escolhemos um ponto em cada um deles e formamos as somas de Riemann, que aproximam a área desejada por retângulos. Se $P = \{x_0, x_1, \dots, x_n\}$ é uma partição de $[a, b]$, com $a = x_0 < x_1 < \dots < x_n = b$, e escolhemos pontos $c_i \in [x_{i-1}, x_i]$, a soma de Riemann associada é

$$S(P, c) = \sum_{i=1}^{n} f(c_i)\,\Delta x_i,$$

em que $\Delta x_i = x_i - x_{i-1}$ é a largura do $i$-ésimo subintervalo. A integral definida de $f$ entre $a$ e $b$ é então o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero, ou seja,

$$\int_a^b f(x)\,dx = \lim_{\max \Delta x_i \to 0} \sum_{i=1}^{n} f(c_i)\,\Delta x_i.$$

Uma questão natural é saber quando esse limite existe, isto é, quando a função é integrável. Nesse ponto, a continuidade garante o resultado: toda função contínua em um intervalo fechado é integrável nesse intervalo.

## Inflação

A inflação inesperada transfere riqueza dos credores para os devedores. Isso ocorre porque os contratos de empréstimo são estabelecidos em termos nominais, e uma inflação acima do previsto reduz o valor real do que os devedores precisam reembolsar, beneficiando-os em detrimento dos credores. Para entender melhor essa dinâmica, é fundamental distinguir entre taxas de juros nominais e reais. A taxa de juros real é aproximadamente a taxa nominal menos a inflação esperada, ou seja, $r \approx i - \pi^e$, em que $r$ é a taxa real, $i$ é a taxa nominal e $\pi^e$ é a inflação esperada. Quando a inflação realizada acaba sendo maior do que a inflação esperada no momento da contratação, a taxa de juros real efetivamente paga torna-se menor do que o previsto. Nesse caso, os devedores devolvem um montante cujo poder de compra é inferior ao imaginado, e a diferença corresponde justamente à transferência de riqueza dos credores para os devedores. Por outro lado, se a inflação realizada for menor do que a esperada, ocorre o movimento inverso. Assim, a incerteza sobre a inflação futura é o elemento central que determina quem ganha e quem perde com surpresas inflacionárias, pois é ela que faz a taxa real se afastar daquela acordada entre as partes.

## Juros compostos

No regime de juros compostos, o cálculo do montante segue uma regra específica que leva em conta a capitalização do valor ao longo do tempo. O montante a juros compostos é o capital vezes $(1 + i)$ elevado ao número de períodos, ou seja, $M = C \cdot (1 + i)^n$, em que $C$ representa o capital, $i$ é a taxa e $n$ é o número de períodos. Essa expressão mostra que, a cada período, o valor acumulado é multiplicado pelo fator $(1 + i)$, o que caracteriza o crescimento do montante por meio dessa elevação à potência correspondente ao número de períodos. Assim, conhecendo o capital, a taxa e o número de períodos, basta aplicar a fórmula $M = C \cdot (1 + i)^n$ para obter o montante a juros compostos.
