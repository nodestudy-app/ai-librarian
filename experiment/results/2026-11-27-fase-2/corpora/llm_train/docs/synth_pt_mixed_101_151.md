## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por polinômios, e sua qualidade pode ser medida por meio do resto de Lagrange, que estima o erro da aproximação de Taylor pela derivada de ordem $n+1$ em algum ponto intermediário do intervalo considerado. Um caso particularmente importante ocorre quando a expansão é feita em torno de zero, dando origem à série de Maclaurin. Para a função exponencial, a série de Maclaurin de $e^x$ é a soma de $x^n$ sobre $n$ fatorial, para $n$ de zero ao infinito, ou seja, $\sum_{n=0}^{\infty} \frac{x^n}{n!}$.

- A série de Maclaurin é obtida tomando o centro da expansão em $x = 0$.
- No caso da exponencial, cada termo da série tem a forma $\frac{x^n}{n!}$, com $n$ variando de $0$ a $\infty$.
- O resto de Lagrange fornece uma estimativa do erro cometido ao truncar a aproximação de Taylor, envolvendo a derivada de ordem $n+1$ avaliada em algum ponto intermediário.

Assim, quanto mais termos da série são utilizados, maior a ordem $n$ do polinômio, e o resto de Lagrange permite controlar o erro dessa aproximação por meio da derivada de ordem $n+1$ em algum ponto intermediário.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por polinômios em torno de um ponto $a$. Cada termo desse polinômio tem um coeficiente determinado de maneira precisa: o coeficiente do termo de grau $k$ é a $k$-ésima derivada da função avaliada em $a$, dividida por $k$ fatorial, ou seja, $\dfrac{f^{(k)}(a)}{k!}$. Assim, o polinômio de Taylor de grau $n$ é construído somando termos da forma $\dfrac{f^{(k)}(a)}{k!}(x-a)^k$, para $k$ de $0$ a $n$. Essa escolha dos coeficientes garante que o polinômio reproduza, no ponto $a$, o comportamento da função e de suas derivadas até ordem $n$. A qualidade dessa aproximação é medida pelo erro, que é a diferença entre o valor da função e o valor do polinômio. Perto do ponto $a$, o erro de um polinômio de Taylor de grau $n$ é muito menor que $|x-a|^n$. Isso significa que, à medida que $x$ se aproxima de $a$, a aproximação se torna extremamente boa, pois o erro diminui muito mais rapidamente do que a distância $|x-a|^n$. Em outras palavras, quanto mais próximo de $a$, melhor o polinômio de Taylor representa a função.

## Polinômio de Taylor

Seja $f$ uma função com derivadas até ordem $n$ em torno de um ponto $a$. A ideia do polinômio de Taylor é construir um polinômio de grau $n$ que aproxime $f$ perto de $a$, exigindo que o polinômio e suas $n$ primeiras derivadas coincidam com as de $f$ no ponto $a$. Escrevendo o polinômio na forma $P_n(x) = c_0 + c_1(x-a) + c_2(x-a)^2 + \cdots + c_n(x-a)^n$, a condição de coincidência das derivadas determina os coeficientes, e obtemos

$$P_n(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \cdots + \frac{f^{(n)}(a)}{n!}(x-a)^n.$$

Cada coeficiente $c_k = \dfrac{f^{(k)}(a)}{k!}$ surge porque, ao derivar $P_n$ $k$ vezes e avaliar em $x = a$, todos os termos desaparecem exceto o $k$-ésimo. Um caso particular importante ocorre quando tomamos $a = 0$: nesse caso, o polinômio de Taylor recebe o nome de polinômio de Maclaurin. Nele, os fatores $(x-a)^k$ tornam-se simplesmente $x^k$. Vale destacar também o caso de grau baixo. Para $n = 1$, o polinômio de Taylor é a reta tangente ao gráfico de $f$ no ponto $a$, pois $P_1(x) = f(a) + f'(a)(x-a)$ é exatamente a equação da tangente em $x = a$.

## Polinômio de Taylor

O polinômio de Taylor de grau $n$ de uma função $f$ em torno de um ponto $a$ é construído de modo a reproduzir o comportamento local da função nesse ponto. A tabela a seguir resume as duas propriedades centrais desta seção.

| Propriedade | Enunciado |
| --- | --- |
| Ajuste no ponto $a$ | O polinômio de Taylor de grau $n$ de $f$ em torno de $a$ tem o mesmo valor e as mesmas derivadas até a ordem $n$ que $f$ no ponto $a$. |
| Estrutura da série de Maclaurin de $\sin(x)$ | A série de Maclaurin de $\sin(x)$ contém apenas potências ímpares de $x$. |

A primeira propriedade mostra em que sentido o polinômio aproxima a função: em $x = a$, ele coincide com $f$ não apenas no valor, mas também em todas as derivadas até a ordem $n$, o que garante um contato de alta ordem entre as duas funções naquele ponto. A segunda propriedade ilustra como essa construção se manifesta num exemplo clássico. Como a série de Maclaurin é o caso particular em que $a = 0$, o fato de ela conter apenas potências ímpares de $x$ reflete a estrutura da função seno, e cada polinômio de Taylor obtido por truncamento herda esse comportamento.
