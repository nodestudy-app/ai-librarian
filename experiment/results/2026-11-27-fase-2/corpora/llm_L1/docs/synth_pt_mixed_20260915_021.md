## Polinômio de Taylor

A ideia central do polinômio de Taylor é aproximar uma função $f$ nas vizinhanças de um ponto $a$ por um polinômio construído a partir das derivadas de $f$ nesse ponto. Quando $a = 0$, obtemos o caso particular conhecido como série de Maclaurin, que é justamente o que permite representar funções como somas infinitas de potências de $x$. Para ver como isso funciona, considere a função exponencial. Calculando as derivadas sucessivas de $e^x$ em $x = 0$, todas elas valem $1$, e a série resultante é

$$e^x = \sum_{n=0}^{\infty} \frac{x^n}{n!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots$$

Essa é a série de Maclaurin de $e^x$: a soma de $x^n$ sobre $n$ fatorial, para $n$ de zero ao infinito. Outro exemplo importante é a função seno. Como as derivadas de ordem par de $\sin(x)$ se anulam em $x = 0$, sobram apenas os termos de ordem ímpar, de modo que a série de Maclaurin de $\sin(x)$ contém apenas potências ímpares de $x$. Vale destacar também o que acontece quando truncamos a série em um grau baixo. O polinômio de Taylor de grau $1$ é dado por $P_1(x) = f(a) + f'(a)(x - a)$, e essa expressão é exatamente a reta tangente ao gráfico de $f$ no ponto $a$. Assim, a aproximação de ordem um nada mais é do que a linearização da função, e os polinômios de graus superiores generalizam essa ideia, incorporando derivadas de ordens mais altas para aproximar melhor o comportamento de $f$ próximo de $a$.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por meio de polinômios construídos a partir das derivadas da função em um ponto $a$.

- O coeficiente do termo de grau $k$ no polinômio de Taylor é a $k$-ésima derivada da função em $a$ dividida por $k$ fatorial, ou seja, $\dfrac{f^{(k)}(a)}{k!}$.
- Quando $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin.

A fórmula do coeficiente mostra que cada termo do polinômio depende diretamente do comportamento das derivadas da função no ponto de expansão. Assim, quanto maior a ordem do termo, maior a ordem da derivada utilizada em seu cálculo, sempre ajustada pelo fatorial correspondente. O caso particular em que o ponto de expansão é a origem merece destaque, pois é muito comum nas aplicações. Nessa situação, todas as derivadas são avaliadas em $a = 0$, e o polinômio resultante é chamado de polinômio de Maclaurin. Em outras palavras, o polinômio de Maclaurin é simplesmente um caso especial do polinômio de Taylor, obtido quando escolhemos $a = 0$ como ponto central da expansão.

## Polinômio de Taylor

Seja $f$ uma função com derivadas até a ordem $n$ em torno de um ponto $a$. A ideia central é construir um polinômio $P_n(x)$ que copie o comportamento local de $f$ da maneira mais fiel possível. Para isso, exigimos que $P_n$ tenha em $a$ o mesmo valor de $f$ e as mesmas derivadas de $f$ até a ordem $n$, ou seja,

$$P_n(a) = f(a), \quad P_n'(a) = f'(a), \quad \ldots, \quad P_n^{(n)}(a) = f^{(n)}(a).$$

Essa condição determina completamente os coeficientes do polinômio, que fica na forma

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\,(x-a)^k.$$

O erro da aproximação é a diferença $R_n(x) = f(x) - P_n(x)$. Como o polinômio foi construído para coincidir com $f$ no ponto $a$ até a derivada de ordem $n$, o erro se anula em $a$ com multiplicidade pelo menos $n+1$. Consequentemente, perto do ponto $a$, o erro de um polinômio de Taylor de grau $n$ é muito menor que $|x-a|^n$. Em símbolos, quando $x \to a$ temos

$$\lim_{x \to a} \frac{R_n(x)}{(x-a)^n} = 0.$$

Assim, quanto mais próximo $x$ estiver de $a$, melhor será a aproximação de $f$ por $P_n$.

## Polinômio de Taylor

O polinômio de Taylor fornece uma aproximação polinomial de uma função em torno de um ponto, mas é fundamental saber o quão distante essa aproximação está do valor exato da função. Para organizar essa ideia, veja o resumo a seguir.

| Elemento | Papel no estudo do erro |
|---|---|
| Resto de Lagrange | Estima o erro da aproximação de Taylor |
| Derivada de ordem $n+1$ | Aparece no resto, avaliada em algum ponto intermediário |

O resto de Lagrange estima o erro da aproximação de Taylor pela derivada de ordem $n+1$ em algum ponto intermediário, ou seja, em um ponto situado entre o centro da expansão e o ponto onde a função é avaliada. Dessa forma, o comportamento dessa derivada no intervalo considerado permite controlar a qualidade da aproximação obtida pelo polinômio de Taylor.
