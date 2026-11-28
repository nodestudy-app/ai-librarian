## Polinômio de Taylor

A ideia central do polinômio de Taylor é aproximar uma função $f$ perto de um ponto $a$ por um polinômio de grau $n$. A qualidade dessa aproximação pode ser medida pelo erro, isto é, pela diferença entre $f(x)$ e o valor do polinômio em $x$.

- Perto do ponto $a$, o erro de um polinômio de Taylor de grau $n$ é muito menor que $|x - a|^n$.
- O polinômio de Taylor de grau $1$ é a reta tangente ao gráfico de $f$ no ponto $a$.

O primeiro item mostra por que a aproximação é tão boa: quando $x$ se aproxima de $a$, a quantidade $|x - a|^n$ fica muito pequena, e o erro, sendo muito menor que isso, torna-se desprezível a olho nu. Em outras palavras, quanto mais próximo de $a$, melhor o polinômio reproduz o comportamento da função. O segundo item conecta a teoria com algo já conhecido do estudo de derivadas. O caso $n = 1$ corresponde exatamente à reta tangente ao gráfico de $f$ no ponto $a$, de modo que a aproximação de Taylor pode ser vista como uma generalização natural da reta tangente para polinômios de graus mais altos.

## Polinômio de Taylor

O polinômio de Taylor de uma função $f$ em torno de um ponto $a$ é a ferramenta central para aproximar funções complicadas por polinômios, que são muito mais fáceis de calcular, derivar e integrar. A construção desse polinômio segue uma regra bem definida para seus coeficientes. O coeficiente do termo de grau $k$ no polinômio de Taylor é a $k$-ésima derivada de $f$ avaliada em $a$, dividida por $k$ fatorial, ou seja, $\dfrac{f^{(k)}(a)}{k!}$. Assim, escrevendo o polinômio na forma $P_n(x) = \sum_{k=0}^{n} \dfrac{f^{(k)}(a)}{k!}(x-a)^k$, cada parcela carrega a informação de uma derivada da função no ponto de expansão. Quanto maior o grau $n$, mais derivadas são levadas em conta e, em geral, melhor é a aproximação perto de $a$. Naturalmente, surge a pergunta de quão boa é essa aproximação, e é aqui que entra o resto de Lagrange. O resto de Lagrange estima o erro da aproximação de Taylor por meio da derivada de ordem $n+1$ da função avaliada em algum ponto intermediário entre $a$ e $x$. Em símbolos, o erro pode ser escrito como $R_n(x) = \dfrac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}$, para um certo $c$ nesse intervalo. Quando o grau do polinômio cresce indefinidamente e o resto tende a zero, obtemos uma série de potências. Um exemplo clássico é a função exponencial: a série de Maclaurin de $e^x$ é a soma de $\dfrac{x^n}{n!}$, para $n$ de $0$ ao infinito, isto é, $e^x = \sum_{n=0}^{\infty} \dfrac{x^n}{n!}$. Em resumo:

- O coeficiente de grau $k$ é $\dfrac{f^{(k)}(a)}{k!}$.
- O resto de Lagrange controla o erro com a derivada de ordem $n+1$ em um ponto intermediário.
- A série de Maclaurin de $e^x$ é $\sum_{n=0}^{\infty} \dfrac{x^n}{n!}$.

## Polinômio de Taylor

Seja $f$ uma função derivável em torno de um ponto $a$. O polinômio de Taylor de $f$ em $a$ é construído a partir das derivadas de $f$ nesse ponto, de modo que o polinômio e suas derivadas coincidam com as de $f$ em $a$. Escrevendo o polinômio na forma

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k,$$

vemos que cada termo é determinado pelo valor da $k$-ésima derivada de $f$ avaliada em $a$. Quando $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin. Nesse caso, a expressão se simplifica para

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!}x^k.$$

Para ver como isso funciona, considere a função $f(x) = \operatorname{sen}(x)$. Suas derivadas em $0$ alternam entre $\pm 1$ e $0$: as derivadas de ordem par se anulam em $0$, enquanto as de ordem ímpar valem $\pm 1$. Assim, todos os coeficientes dos termos com potências pares de $x$ são nulos, e a série de Maclaurin de $\operatorname{sen}(x)$ contém apenas potências ímpares de $x$:

$$\operatorname{sen}(x) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \cdots$$

Observe que a série de Maclaurin é o caso particular da série de Taylor com $a = 0$.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta central do cálculo, pois permite aproximar uma função $f$ por um polinômio construído a partir das informações da função em um ponto $a$. A ideia fundamental é que esse polinômio reproduz, junto do ponto $a$, o comportamento local de $f$. A tabela a seguir resume as propriedades de coincidência que caracterizam o polinômio de Taylor de grau $n$ de $f$ em torno de $a$.

| Propriedade | O que ocorre no ponto $a$ |
| --- | --- |
| Valor da função | O polinômio tem o mesmo valor que $f$ no ponto $a$. |
| Derivadas até ordem $n$ | O polinômio tem as mesmas derivadas até a ordem $n$ que $f$ no ponto $a$. |

Essas coincidências mostram que, em torno de $a$, o polinômio de Taylor de grau $n$ é o polinômio que melhor se ajusta às informações de $f$ disponíveis nesse ponto, pois compartilha tanto o valor da função quanto o comportamento de suas derivadas até a ordem $n$.
