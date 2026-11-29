## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta central para aproximar funções por polinômios, e a tabela a seguir resume dois resultados importantes que veremos nesta seção.

| Resultado | Enunciado |
|---|---|
| Série de Maclaurin de $e^x$ | A série de Maclaurin de $e^x$ é a soma de $\dfrac{x^n}{n!}$, para $n$ de $0$ ao infinito. |
| Polinômio de Taylor de grau 1 | O polinômio de Taylor de grau 1 é a reta tangente ao gráfico de $f$ no ponto $a$. |

O primeiro resultado mostra que a função exponencial pode ser representada pela soma infinita $\sum_{n=0}^{\infty} \dfrac{x^n}{n!}$, que é justamente sua série de Maclaurin, ou seja, a série de Taylor centrada em $0$. O segundo resultado conecta os polinômios de Taylor com um objeto já conhecido do cálculo diferencial: quando tomamos o grau 1, o polinômio resultante coincide com a reta tangente ao gráfico de $f$ no ponto $a$. Assim, a aproximação polinomial de grau 1 nada mais é do que a aproximação linear fornecida pela reta tangente, enquanto a série de Maclaurin de $e^x$ representa o caso em que essa ideia é levada ao limite, com todos os graus possíveis somados.

## Polinômio de Taylor

Seja $f$ uma função que admite derivadas de ordem até $k$ em torno de um ponto $a$. O polinômio de Taylor de grau $k$ de $f$ em $a$ é construído de modo a reproduzir o comportamento de $f$ nesse ponto. Para determinar o coeficiente de cada termo, escrevemos o polinômio na forma

$$P_k(x) = c_0 + c_1(x-a) + c_2(x-a)^2 + \cdots + c_k(x-a)^k.$$

Ao derivar $P_k$ repetidamente e avaliar em $x = a$, todos os termos de grau menor que a ordem da derivada se anulam, e o termo de grau correspondente sobrevive multiplicado por um fatorial. Assim, a $j$-ésima derivada de $P_k$ em $a$ vale $j! \, c_j$. Igualando esse valor à $j$-ésima derivada de $f$ em $a$, obtemos $c_j = \dfrac{f^{(j)}(a)}{j!}$. Em particular, o coeficiente do termo de grau $k$ no polinômio de Taylor é a $k$-ésima derivada de $f$ em $a$ dividida por $k$ fatorial, ou seja,

$$c_k = \frac{f^{(k)}(a)}{k!}.$$

## Polinômio de Taylor

Seja $f$ uma função com derivadas de todas as ordens em torno de um ponto $a$. O polinômio de Taylor de $f$ em $a$ é construído a partir das derivadas de $f$ avaliadas nesse ponto, de modo que

$$P_n(x) = f(a) + f'(a)(x-a) + \frac{f''(a)}{2!}(x-a)^2 + \cdots + \frac{f^{(n)}(a)}{n!}(x-a)^n.$$

Cada termo do polinômio reproduz o comportamento de $f$ e de suas derivadas no ponto de expansão, e a ordem $n$ controla o grau de aproximação. Um caso particular importante ocorre quando o ponto de expansão é a origem, isto é, quando $a = 0$. Nessa situação, o polinômio de Taylor recebe o nome de polinômio de Maclaurin, e a expansão passa a envolver apenas potências de $x$. Podemos ilustrar isso com a função seno. Como as derivadas de $\operatorname{sen}(x)$ alternam entre $\pm\operatorname{sen}(x)$ e $\pm\cos(x)$, as derivadas de ordem par se anulam em $x = 0$, enquanto as de ordem ímpar valem $\pm 1$. Assim, a série de Maclaurin de $\operatorname{sen}(x)$ contém apenas potências ímpares de $x$:

$$\operatorname{sen}(x) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \cdots$$

## Polinômio de Taylor

O polinômio de Taylor permite aproximar uma função suficientemente derivável em torno de um ponto por um polinômio construído a partir de suas derivadas nesse ponto. Naturalmente, surge a questão de quão boa é essa aproximação, ou seja, de quanto o polinômio se afasta do valor real da função.

- O resto de Lagrange estima o erro da aproximação de Taylor.
- Esse resto é expresso por meio da derivada de ordem $n + 1$ da função, avaliada em algum ponto intermediário.

Em outras palavras, o erro cometido ao substituir a função pelo polinômio de grau $n$ pode ser estimado em termos da derivada de ordem $n + 1$ avaliada em um ponto situado entre o ponto de expansão e o ponto onde a função é avaliada. Essa é a essência do resto de Lagrange: ele fornece uma forma concreta de controlar o erro da aproximação de Taylor.
