## Integral definida

A integral definida de uma função $f$ em um intervalo $[a, b]$ possui interpretações e propriedades fundamentais que vale a pena destacar desde o início do estudo do cálculo. A primeira delas é de natureza geométrica: quando $f$ é uma função não negativa, a integral definida de $f$ entre $a$ e $b$ corresponde à área sob o gráfico de $f$ nesse intervalo. Essa interpretação dá um significado concreto à operação de integrar e conecta o cálculo com a noção intuitiva de medida de regiões planas. Além dessa interpretação, a integral definida satisfaz uma propriedade algébrica essencial, conhecida como linearidade. Em termos práticos, isso significa que:

- A integral de $af + bg$ entre $a$ e $b$ é igual a $a$ vezes a integral de $f$ mais $b$ vezes a integral de $g$.
- Constantes multiplicativas podem ser retiradas de dentro da integral, e a integral de uma soma pode ser calculada somando-se as integrais das parcelas.

A linearidade permite decompor integrais de expressões mais complicadas em integrais de parcelas mais simples, o que a torna uma ferramenta de cálculo indispensável. Outra noção importante associada à integral definida é a de valor médio de uma função. O valor médio de $f$ em $[a, b]$ é definido como a integral de $f$ nesse intervalo dividida por $b - a$. Intuitivamente, trata-se de um número que resume o comportamento da função ao longo de todo o intervalo, de modo análogo à média aritmética de um conjunto finito de valores, mas agora considerando todos os pontos do intervalo de forma contínua. Em resumo, a integral definida combina uma interpretação geométrica, uma propriedade algébrica e uma noção de média, formando a base para o desenvolvimento do cálculo integral.

## Integral definida

A integral definida possui uma propriedade fundamental de aditividade em relação ao intervalo de integração. Se conhecemos os valores das integrais em intervalos adjacentes, podemos combiná-los para obter a integral em um intervalo maior. Essa ideia é expressa pela relação

$$\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx.$$

Em palavras, a integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$. Essa propriedade é muito útil quando o intervalo pode ser naturalmente dividido em partes menores, permitindo calcular cada trecho separadamente e depois somar os resultados. Outra ferramenta importante no cálculo de integrais é a integração por partes. Ela se baseia na regra do produto para derivadas: ao integrar o produto de funções, invertemos o processo de derivação do produto. O resultado é a fórmula

$$\int u\,dv = uv - \int v\,du.$$

Ou seja, a integral de $u\,dv$ é $uv$ menos a integral de $v\,du$. A escolha adequada de $u$ e $dv$ é o que torna o método eficaz, pois busca-se que a nova integral $\int v\,du$ seja mais simples que a original. Por fim, vale destacar uma condição que garante a existência da integral definida. Toda função contínua em um intervalo fechado é integrável nesse intervalo. Assim, quando trabalhamos com funções contínuas, podemos ter a certeza de que a integral definida existe, e as técnicas apresentadas, como a aditividade do intervalo e a integração por partes, podem ser aplicadas com segurança.

## Integral definida

A integral definida de uma função $f$ entre $a$ e $b$ é definida como o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero. Em notação, escrevemos $\int_a^b f(x)\,dx$ para esse limite. A ideia central é aproximar a área sob o gráfico de $f$ por meio de retângulos construídos sobre os subintervalos do intervalo $[a,b]$, somando as áreas desses retângulos para obter uma soma de Riemann. À medida que refinamos a partição, ou seja, quando a maior largura dos subintervalos se torna cada vez menor, as somas de Riemann se aproximam de um valor fixo, e é precisamente esse valor que chamamos de integral definida de $f$ entre $a$ e $b$. Assim, o processo de integração consiste em tomar o limite dessas aproximações por retângulos quando a maior largura dos subintervalos tende a zero.

## Integral definida

A integral definida possui uma propriedade importante relacionada à ordem dos limites de integração. Quando escrevemos $\int_a^b f(x)\,dx$, estamos assumindo que a integração vai do limite inferior $a$ ao limite superior $b$. Os pontos essenciais são:

- Inverter os limites de integração troca o sinal da integral definida, ou seja, $\int_b^a f(x)\,dx = -\int_a^b f(x)\,dx$.
- Em consequência, se $\int_a^b f(x)\,dx = 5$, então $\int_b^a f(x)\,dx = -5$, pois os limites foram invertidos.

Essa relação significa que, ao trocarmos a posição dos limites, mantendo a mesma função, o valor da integral passa a ser o oposto do valor original. Assim, quando o limite inferior é maior que o limite superior, o resultado aparece com sinal invertido em relação à integração feita na ordem usual. Essa propriedade é frequentemente utilizada em cálculos e demonstrações envolvendo integrais definidas.
