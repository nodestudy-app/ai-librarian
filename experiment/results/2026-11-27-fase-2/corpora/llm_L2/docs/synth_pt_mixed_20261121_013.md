## Polinômio de Taylor

Seja $f$ uma função com derivada em um ponto $a$. Queremos aproximar $f$ perto de $a$ por um polinômio de grau 1, ou seja, por uma reta $p(x) = b_0 + b_1 x$. Para que a aproximação seja boa em $a$, exigimos que o polinômio concorde com $f$ em valor e em derivada nesse ponto:

$$p(a) = f(a), \qquad p'(a) = f'(a).$$

Como $p'(x) = b_1$ e $p(a) = b_0 + b_1 a$, obtemos $b_1 = f'(a)$ e $b_0 = f(a) - f'(a)\,a$. Logo,

$$p(x) = f(a) + f'(a)(x - a).$$

Essa é exatamente a equação da reta tangente ao gráfico de $f$ no ponto $a$. Portanto, o polinômio de Taylor de grau 1 é a reta tangente ao gráfico de $f$ no ponto $a$.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por meio de polinômios construídos a partir das derivadas da função em um ponto $a$. A ideia central é que, quanto maior o grau do polinômio utilizado, melhor tende a ser a aproximação da função original em uma vizinhança desse ponto.

- O polinômio de Taylor de uma função $f$ em torno de um ponto $a$ é construído usando o valor de $f(a)$ e o valor de suas derivadas sucessivas avaliadas em $a$.
- Quando o ponto de expansão é $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin.
- Um exemplo clássico é a função $e^x$, cuja série de Maclaurin é a soma de $x^n$ sobre $n$ fatorial, para $n$ de zero ao infinito, ou seja, $\sum_{n=0}^{\infty} \frac{x^n}{n!}$.

Observe que, no caso da função exponencial, os polinômios de Maclaurin de graus crescentes formam aproximações cada vez mais precisas de $e^x$ perto da origem. A série de Maclaurin de $e^x$ é um exemplo importante porque mostra como uma função pode ser representada exatamente por uma soma infinita de potências de $x$, com cada termo $\frac{x^n}{n!}$ correspondendo à contribuição do polinômio de Maclaurin de grau $n$.

## Polinômio de Taylor

Quando aproximamos uma função $f$ pelo seu polinômio de Taylor de grau $n$ em torno de um ponto $a$, é natural perguntar quão grande pode ser o erro dessa aproximação. A resposta é que, para valores de $x$ suficientemente próximos de $a$, o erro cometido é muito menor que $|x - a|^n$. Em outras palavras, o resíduo da aproximação decai mais rapidamente do que a potência $n$-ésima da distância entre $x$ e o ponto de expansão $a$. Isso significa que, quanto mais próximo $x$ estiver de $a$, a aproximação pelo polinômio de Taylor de grau $n$ se torna extremamente boa, pois o erro diminui com uma velocidade superior à de $|x - a|^n$. É justamente esse comportamento do erro que torna os polinômios de Taylor ferramentas tão eficazes para aproximar funções localmente.

## Polinômio de Taylor

Quando aproximamos uma função por meio de seu polinômio de Taylor em torno de um ponto $a$, surge naturalmente a questão de quão boa é essa aproximação. O resto de Lagrange é a ferramenta que estima o erro cometido ao substituir a função pelo polinômio. Esse resto envolve a derivada de ordem $n+1$ da função avaliada em algum ponto intermediário entre $a$ e o ponto onde a aproximação é avaliada. Assim, o erro depende diretamente do comportamento dessa derivada de ordem $n+1$ na região de interesse. Por outro lado, a construção do polinômio de Taylor também merece atenção. O coeficiente do termo de grau $k$ no polinômio de Taylor é dado pela $k$-ésima derivada da função no ponto $a$, dividida por $k$ fatorial, ou seja, $\frac{f^{(k)}(a)}{k!}$. Isso significa que cada derivada da função em $a$ determina um coeficiente específico do polinômio. Essas duas informações se complementam: os coeficientes $\frac{f^{(k)}(a)}{k!}$ definem completamente o polinômio aproximador, enquanto o resto de Lagrange, por meio da derivada de ordem $n+1$ em um ponto intermediário, permite controlar a qualidade dessa aproximação. Dessa forma, temos tanto um método para construir o polinômio quanto um critério para avaliar o erro envolvido.
