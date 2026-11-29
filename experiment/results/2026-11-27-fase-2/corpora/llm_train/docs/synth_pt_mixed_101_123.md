## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental da análise, pois permite aproximar funções por polinômios construídos a partir das derivadas da função em um ponto $a$. Entre os casos particulares dessa construção, destaca-se o polinômio de grau 1, que corresponde à reta tangente ao gráfico de $f$ no ponto $a$. Isso mostra que a aproximação de primeira ordem nada mais é do que a linearização da função em torno do ponto considerado, capturando o comportamento local do gráfico por meio de uma reta. Assim, ao aumentar o grau do polinômio, busca-se obter aproximações cada vez mais refinadas, partindo justamente dessa primeira aproximação dada pela reta tangente.

## Polinômio de Taylor

Seja $f$ uma função com derivadas até a ordem $n$ em torno de um ponto $a$. O polinômio de Taylor de grau $n$ de $f$ em torno de $a$ é construído de modo a reproduzir o comportamento da função nesse ponto. Isso significa que ele tem o mesmo valor e as mesmas derivadas até a ordem $n$ que $f$ no ponto $a$. Para ver como essa condição determina o polinômio, escrevemos

$$P_n(x) = c_0 + c_1(x-a) + c_2(x-a)^2 + \cdots + c_n(x-a)^n.$$

Avaliando em $x = a$, obtemos $P_n(a) = c_0$, e como $P_n(a) = f(a)$, segue que $c_0 = f(a)$. Derivando o polinômio, cada derivação reduz de um o grau dos termos, e ao avaliar novamente em $x = a$ sobram apenas os coeficientes multiplicados pelos fatores apropriados. Assim, a $k$-ésima derivada de $P_n$ em $a$ vale $k! \, c_k$, e a exigência de que $P_n^{(k)}(a) = f^{(k)}(a)$ para $k = 1, \ldots, n$ fornece

$$c_k = \frac{f^{(k)}(a)}{k!}.$$

Com esses coeficientes, o polinômio fica

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k.$$

Um caso particular importante ocorre quando $a = 0$: nesse caso, o polinômio de Taylor recebe o nome de polinômio de Maclaurin. Como exemplo dessa construção, considere $f(x) = \operatorname{sen}(x)$ em $a = 0$. As derivadas de $\operatorname{sen}(x)$ alternam entre $\operatorname{sen}(x)$, $\cos(x)$, $-\operatorname{sen}(x)$ e $-\cos(x)$, e todas as derivadas de ordem par valem zero em $0$, enquanto as de ordem ímpar valem $\pm 1$. Portanto, a série de Maclaurin de $\operatorname{sen}(x)$ contém apenas potências ímpares de $x$.

## Polinômio de Taylor

O polinômio de Taylor de grau $n$ de uma função em torno de um ponto $a$ é uma aproximação polinomial cuja qualidade pode ser medida pelo erro, isto é, pela diferença entre o valor da função e o valor do polinômio em um ponto $x$ próximo de $a$. O comportamento desse erro perto do ponto $a$ pode ser resumido assim:

- Perto do ponto $a$, o erro de um polinômio de Taylor de grau $n$ é muito menor que $|x - a|^n$.
- Em particular, quando $x$ se aproxima de $a$, a quantidade $|x - a|^n$ fica pequena, e o erro fica ainda menor do que ela.

Essas afirmações mostram por que os polinômios de Taylor são aproximações tão boas: quanto mais próximo o ponto $x$ estiver de $a$, menor será o erro, e a aproximação se torna cada vez mais precisa na vizinhança de $a$.

## Polinômio de Taylor

O polinômio de Taylor de uma função $f$ em torno de um ponto $a$ é construído de modo a reproduzir o comportamento local da função por meio de seus polinômios derivados. O coeficiente do termo de grau $k$ nesse polinômio é a $k$-ésima derivada de $f$ avaliada em $a$, dividida por $k$ fatorial, ou seja, $\dfrac{f^{(k)}(a)}{k!}$. Essa escolha dos coeficientes garante que o polinômio acompanhe a função até a ordem desejada, mas, como o polinômio tem grau finito, ele geralmente não coincide exatamente com a função, e surge então a questão de medir o erro cometido pela aproximação. Para tratar esse erro, utiliza-se o resto de Lagrange, que estima a diferença entre a função e o polinômio de Taylor. Esse resto envolve a derivada de ordem $n+1$ da função, avaliada em algum ponto intermediário entre $a$ e o ponto em que a aproximação é avaliada. Assim, o comportamento dessa derivada de ordem $n+1$ fornece uma medida do quanto o polinômio de grau $n$ se afasta da função original, permitindo controlar a qualidade da aproximação de Taylor.
