## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta central para aproximar funções por polinômios. Dada uma função $f$ e um ponto $a$, o polinômio de Taylor de grau $n$ de $f$ em torno de $a$ é construído de modo a reproduzir o comportamento local da função nesse ponto. Os pontos essenciais são:

- O polinômio de Taylor de grau $n$ de $f$ em torno de $a$ tem o mesmo valor que $f$ no ponto $a$.
- Ele também tem as mesmas derivadas que $f$ até a ordem $n$ no ponto $a$.

Em outras palavras, a aproximação não apenas coincide com a função no ponto $a$, mas também acompanha sua variação, sua concavidade e as demais derivadas até a ordem $n$, o que torna o polinômio uma cópia muito fiel de $f$ nas vizinhanças de $a$. Quando tomamos $a = 0$, obtemos um caso particular de grande importância prática. Um exemplo clássico é a função exponencial: a série de Maclaurin de $e^x$ é a soma de $\frac{x^n}{n!}$, para $n$ de $0$ ao infinito. Essa série mostra como a função exponencial pode ser representada exatamente por uma soma infinita de termos polinomiais, cada um deles obtido a partir das derivadas da função na origem.

## Polinômio de Taylor

O polinômio de Taylor de grau $n$ aproxima uma função em torno de um ponto $a$, e a qualidade dessa aproximação pode ser resumida em uma ideia central: perto do ponto $a$, o erro de um polinômio de Taylor de grau $n$ é muito menor que $|x - a|^n$. A tabela abaixo organiza essa afirmação.

| Aspecto | O que se afirma |
|---|---|
| Objeto | Polinômio de Taylor de grau $n$ |
| Região considerada | Perto do ponto $a$ |
| Comparação do erro | O erro é muito menor que $|x - a|^n$ |

Em outras palavras, quando $x$ se aproxima de $a$, a quantidade $|x - a|^n$ se torna pequena, e o erro do polinômio de Taylor de grau $n$ é ainda menor do que ela, nas vizinhanças do ponto $a$. Essa comparação entre o erro e $|x - a|^n$ é justamente o que caracteriza a precisão da aproximação de Taylor perto do ponto de expansão.

## Polinômio de Taylor

Seja $f$ uma função com derivadas até a ordem $n+1$ em um intervalo contendo o ponto $a$. O polinômio de Taylor de grau $n$ de $f$ em $a$ aproxima a função nas vizinhanças desse ponto, e a qualidade dessa aproximação é medida pelo resto de Lagrange. A ideia central é que a diferença entre $f(x)$ e o polinômio de Taylor pode ser expressa em termos da derivada de ordem $n+1$ avaliada em algum ponto intermediário $c$ entre $a$ e $x$. Isso fornece uma estimativa do erro cometido ao substituir a função pelo polinômio:

$$R_n(x) = \frac{f^{(n+1)}(c)}{(n+1)!}(x-a)^{n+1}, \quad \text{com } c \text{ entre } a \text{ e } x.$$

Assim, quanto menor a derivada de ordem $n+1$ no ponto intermediário, menor o erro da aproximação de Taylor. Um caso particularmente simples ocorre quando $n = 1$. Nessa situação, o polinômio de Taylor de grau 1 é a reta tangente ao gráfico de $f$ no ponto $a$, ou seja,

$$P_1(x) = f(a) + f'(a)(x-a).$$

O resto de Lagrange, nesse caso, estima o erro cometido ao aproximar a função por essa reta tangente, usando a derivada de segunda ordem em um ponto intermediário entre $a$ e $x$.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta central do cálculo para aproximar funções por polinômios construídos a partir das derivadas da função em um ponto fixo $a$. A estrutura desse polinômio é determinada por uma regra simples e uniforme para seus coeficientes, o que o torna fácil de calcular quando as derivadas da função são conhecidas. A tabela a seguir resume os três fatos fundamentais que organizam o estudo desse polinômio.

| Aspecto | Enunciado |
|---|---|
| Coeficiente do termo de grau $k$ | É a $k$-ésima derivada da função no ponto $a$, dividida por $k$ fatorial, ou seja, $\dfrac{f^{(k)}(a)}{k!}$ |
| Caso particular $a = 0$ | O polinômio de Taylor recebe o nome de polinômio de Maclaurin |
| Série de Maclaurin de $\operatorname{sen}(x)$ | Contém apenas potências ímpares de $x$ |

O primeiro aspecto mostra que cada termo do polinômio de Taylor é obtido diretamente das derivadas sucessivas da função avaliadas em $a$, com o fatorial de $k$ no denominador ajustando a contribuição de cada grau. Assim, conhecer o comportamento diferencial da função em $a$ é suficiente para montar o polinômio completo. O segundo aspecto destaca um caso especialmente conveniente. Quando o ponto de expansão é $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin, e os cálculos dos coeficientes ficam simplificados, pois todas as derivadas são avaliadas na origem. O terceiro aspecto ilustra como essa construção se manifesta em um exemplo clássico. A série de Maclaurin de $\operatorname{sen}(x)$ contém apenas potências ímpares de $x$, refletindo a estrutura das derivadas da função seno avaliadas em $a = 0$.
