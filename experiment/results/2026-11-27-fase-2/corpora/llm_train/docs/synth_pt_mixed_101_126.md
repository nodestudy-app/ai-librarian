## Derivada

A derivada é um dos conceitos centrais do cálculo, e sua definição pode ser entendida sob duas perspectivas complementares: a geométrica e a algébrica.

| Perspectiva | O que afirma a derivada de $f$ em $a$ |
|---|---|
| Geométrica | É a inclinação da reta tangente ao gráfico de $f$ no ponto $a$. |
| Algébrica | É o limite da razão $\dfrac{f(a+h) - f(a)}{h}$ quando $h$ tende a zero. |

Pela perspectiva geométrica, a derivada em um ponto é a inclinação da reta tangente ao gráfico nesse ponto, o que dá uma interpretação visual imediata do conceito. Pela perspectiva algébrica, a derivada de $f$ em $a$ é o limite da razão $\dfrac{f(a+h) - f(a)}{h}$ quando $h$ tende a zero, ou seja, $\lim_{h \to 0} \dfrac{f(a+h) - f(a)}{h}$. Essas duas visões se conectam porque a razão $\dfrac{f(a+h) - f(a)}{h}$ representa a inclinação de uma reta secante que passa por dois pontos do gráfico de $f$, e, quando $h$ tende a zero, essa secante se aproxima da reta tangente. Assim, o limite que define a derivada corresponde exatamente à inclinação da reta tangente ao gráfico no ponto considerado.

## Integral definida

A integral definida de uma função $f$ no intervalo de $a$ a $b$, denotada por $\int_a^b f(x)\,dx$, surge naturalmente quando desejamos medir grandezas acumuladas, como áreas de regiões planas. Quando $f$ é uma função não negativa no intervalo $[a, b]$, a integral definida $\int_a^b f(x)\,dx$ representa exatamente a área da região situada sob o gráfico de $f$, acima do eixo $x$, e compreendida entre as retas verticais $x = a$ e $x = b$. Para dar um significado preciso a essa área, recorremos às somas de Riemann. Dividimos o intervalo $[a, b]$ em subintervalos, escolhemos um ponto em cada um deles e somamos as áreas dos retângulos assim formados, obtendo um valor que aproxima a área desejada. A integral definida de $f$ entre $a$ e $b$ é então definida como o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero. Ou seja, à medida que a partição se torna cada vez mais fina, os retângulos se ajustam melhor ao gráfico de $f$, e o valor das somas se aproxima da área sob o gráfico, caso $f$ seja não negativa. Dessa forma, os dois pontos de vista se complementam: o limite das somas de Riemann fornece a definição formal da integral, enquanto a interpretação geométrica como área sob o gráfico lhe dá um significado intuitivo e visual.

## Intervalo de confiança

O intervalo de confiança para uma proporção é construído a partir da estimativa pontual $\hat{p}$ obtida na amostra. Para quantificar a incerteza dessa estimativa, é necessário calcular o erro padrão, que neste caso é dado por $\sqrt{\hat{p}(1-\hat{p})/n}$, em que $n$ representa o tamanho da amostra. Esse erro padrão é dito estimado porque o verdadeiro valor da proporção populacional $p$ é desconhecido, sendo substituído por $\hat{p}$ na expressão. O termo $\hat{p}(1-\hat{p})$ reflete a variabilidade inerente a uma proporção, e a divisão por $n$ mostra que amostras maiores produzem erros padrão menores. Combinando a estimativa pontual com o erro padrão estimado $\sqrt{\hat{p}(1-\hat{p})/n}$, obtém-se a margem de erro que define os limites do intervalo de confiança. Assim, quanto maior o tamanho da amostra, mais estreito tende a ser o intervalo resultante.

## Derivada

A derivada é uma ferramenta fundamental para estudar taxas de variação, e duas regras merecem destaque neste momento do curso. A primeira delas é a regra da cadeia, que nos permite diferenciar a composição de duas funções. Se temos uma função composta da forma $f(g(x))$, em que uma função é aplicada "por dentro" de outra, a derivada dessa composição é obtida multiplicando-se a derivada da função externa, avaliada na função interna, pela derivada da função interna. Em símbolos, escrevemos:

$$\frac{d}{dx}\, f(g(x)) = f'(g(x)) \cdot g'(x)$$

Em palavras, derivamos de fora para dentro, multiplicando os fatores ao longo do caminho. A segunda regra diz respeito à função exponencial natural. A derivada de $e^x$ é a própria função $e^x$, ou seja:

$$\frac{d}{dx}\, e^x = e^x$$

Essa é uma propriedade notável, pois a função exponencial natural é a única função do tipo exponencial que coincide com a sua própria derivada. Combinando as duas regras, podemos diferenciar composições que envolvem a exponencial. Por exemplo, se a função interna é $g(x)$, a regra da cadeia aplicada a $e^{g(x)}$ fornece $e^{g(x)} \cdot g'(x)$, mostrando como as duas regras trabalham juntas na prática.
