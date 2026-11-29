## Integral definida

A integral definida é um dos conceitos centrais do cálculo, e nesta seção reunimos três resultados fundamentais que a caracterizam e permitem trabalhar com ela de maneira eficiente. Cada um deles organiza uma propriedade ou uma definição essencial, como mostramos no quadro a seguir.

| Resultado | Enunciado |
|---|---|
| Aditividade em relação ao intervalo | A integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$, isto é, $\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx$. |
| Valor médio | O valor médio de $f$ em $[a, b]$ é a integral de $f$ nesse intervalo dividida por $b - a$, ou seja, $\dfrac{1}{b-a}\int_a^b f(x)\,dx$. |
| Definição via somas de Riemann | A integral definida de $f$ entre $a$ e $b$ é o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero. |

O primeiro resultado é muito útil na prática, pois permite decompor um intervalo de integração em partes menores e calcular cada trecho separadamente, somando depois os valores obtidos. Já o valor médio associa um número representativo à função no intervalo, obtido a partir de sua integral, o que dá um sentido preciso à ideia de média de uma função contínua em $[a, b]$. Por fim, a definição por somas de Riemann é o ponto de partida teórico de tudo isso: aproximando a área sob o gráfico de $f$ por retângulos em subintervalos de $[a, b]$, a integral definida $\int_a^b f(x)\,dx$ surge como o limite dessas aproximações quando a maior largura dos subintervalos tende a zero.

## Integral definida

A integral definida é um dos conceitos centrais do cálculo, e para calculá-la é comum recorrer a diferentes técnicas de integração. Uma dessas técnicas é a integração por partes, que se baseia na regra do produto para derivadas. A ideia central desse método é dizer que a integral de $u \, dv$ é igual a $uv$ menos a integral de $v \, du$. Em símbolos, temos $\int u \, dv = uv - \int v \, du$. Assim como a regra do produto permite derivar produtos de funções, a integração por partes permite integrar produtos de funções, transformando uma integral em outra que pode ser mais simples de resolver. Ao aplicar o método, escolhemos uma parte do integrando como $u$ e o restante como $dv$, de modo que a integral resultante $\int v \, du$ seja mais acessível. A escolha adequada de $u$ e $dv$ é, portanto, o ponto essencial para o bom uso dessa técnica.

## Integral definida

A integral definida de uma função $f$ em um intervalo $[a, b]$ é denotada por $\int_a^b f(x)\,dx$, onde $a$ e $b$ são os limites de integração. Uma propriedade fundamental dessa notação é que, ao inverter os limites de integração, o sinal da integral definida é trocado. Isso significa que

$$\int_a^b f(x)\,dx = -\int_b^a f(x)\,dx.$$

Podemos justificar essa propriedade a partir da definição da integral como limite de somas de Riemann. Quando dividimos o intervalo $[a, b]$ em $n$ subintervalos, cada ponto amostrado aparece com um fator correspondente à largura $\Delta x = \frac{b-a}{n}$. Se trocarmos $a$ por $b$, essa largura passa a ser $\Delta x = \frac{a-b}{n} = -\frac{b-a}{n}$, ou seja, todos os fatores de largura mudam de sinal, enquanto os pontos amostrados permanecem os mesmos. Consequentemente, cada termo da soma muda de sinal, e o limite também muda de sinal. Além dessa propriedade algébrica, a integral definida possui uma interpretação geométrica importante. Quando $f$ é uma função não negativa em $[a, b]$, a integral definida $\int_a^b f(x)\,dx$ é exatamente a área sob o gráfico de $f$ nesse intervalo, ou seja, a área da região limitada pelo gráfico de $f$, pelo eixo $x$ e pelas retas verticais $x = a$ e $x = b$.

## Integral definida

A integral definida possui uma propriedade fundamental conhecida como linearidade, que a torna uma ferramenta muito prática no cálculo. Essa propriedade diz que, para constantes $a$ e $b$ e funções $f$ e $g$, a integral de $af + bg$ é igual a $a$ vezes a integral de $f$ mais $b$ vezes a integral de $g$. Em símbolos, podemos escrever $\int_{\alpha}^{\beta} (af(x) + bg(x))\,dx = a \int_{\alpha}^{\beta} f(x)\,dx + b \int_{\alpha}^{\beta} g(x)\,dx$. Isso significa que constantes multiplicativas podem ser retiradas de dentro da integral e que a integral de uma soma se decompõe na soma das integrais das parcelas. Além da linearidade, há um resultado importante que garante quando podemos calcular integrais definidas sem nos preocuparmos com patologias. Toda função contínua em um intervalo fechado é integrável nesse intervalo. Assim, se uma função é contínua em $[\alpha, \beta]$, podemos ter certeza de que sua integral definida nesse intervalo existe e tem um valor bem determinado. Essas duas informações se complementam: a continuidade em intervalo fechado assegura a existência da integral, enquanto a linearidade permite simplificar o cálculo quando a função a integrar é uma combinação de outras funções.
