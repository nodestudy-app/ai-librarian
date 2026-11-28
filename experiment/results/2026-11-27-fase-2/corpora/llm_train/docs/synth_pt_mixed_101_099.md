## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por polinômios, construído a partir das derivadas da função em um ponto $a$.

- O coeficiente do termo de grau $k$ no polinômio de Taylor é a $k$-ésima derivada em $a$ dividida por $k$ fatorial, ou seja, $\dfrac{f^{(k)}(a)}{k!}$.
- Quando $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin.

Essa regra dos coeficientes é o que garante que o polinômio reproduza, no ponto $a$, o comportamento da função até a ordem desejada, pois cada derivada do polinômio naquele ponto coincide com a derivada correspondente da função. Assim, quanto maior o grau do polinômio, mais informações da função são incorporadas à aproximação. Um exemplo importante desse tipo de construção é a função seno. A série de Maclaurin de $\operatorname{sen}(x)$ contém apenas potências ímpares de $x$, o que significa que, ao desenvolver o seno em torno de $a = 0$, os termos de grau par simplesmente não aparecem. Isso está diretamente ligado ao comportamento das derivadas do seno na origem: as derivadas de ordem par se anulam nesse ponto, e, pela regra dos coeficientes, termos com coeficiente nulo não contribuem para o polinômio. Portanto, os polinômios de Maclaurin do seno são formados exclusivamente por potências ímpares, como $x$, $x^3$, $x^5$ e assim por diante, cada uma com o coeficiente determinado pela derivada apropriada dividida pelo fatorial correspondente. Esse exemplo ilustra bem como a estrutura geral do polinômio de Taylor se manifesta em casos concretos, e como a escolha do ponto $a = 0$ simplifica a forma dos coeficientes obtidos.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por polinômios, e os casos de graus baixos já aparecem em situações conhecidas do cálculo. Os pontos principais desta seção são:

- O polinômio de Taylor de grau $1$ é a reta tangente ao gráfico de $f$ no ponto $a$.
- Essa reta tangente é, portanto, a aproximação de $f$ fornecida pelo polinômio de Taylor de grau $1$.

Isso significa que, ao truncar o polinômio de Taylor no grau $1$, obtemos exatamente a aproximação linear da função, construída a partir do valor de $f$ e de sua derivada no ponto $a$. Em outras palavras, a reta tangente não é apenas uma construção geométrica: ela é o primeiro polinômio de Taylor, o que dá a esse objeto um papel central na teoria das aproximações polinomiais. Compreender bem esse caso inicial ajuda a interpretar os polinômios de graus superiores como generalizações naturais da ideia de tangência, refinando a aproximação da função perto do ponto $a$.

## Polinômio de Taylor

O polinômio de Taylor de grau $n$ de uma função em torno de um ponto $a$ é uma aproximação polinomial cuja qualidade pode ser medida pelo erro, isto é, pela diferença entre o valor da função e o valor do polinômio em um ponto $x$ próximo de $a$. O comportamento desse erro perto do ponto $a$ pode ser resumido assim:

- Perto do ponto $a$, o erro de um polinômio de Taylor de grau $n$ é muito menor que $|x - a|^n$.
- Em particular, quando $x$ se aproxima de $a$, a quantidade $|x - a|^n$ fica pequena, e o erro fica ainda menor do que ela.

Essas afirmações mostram por que os polinômios de Taylor são aproximações tão boas: quanto mais próximo o ponto $x$ estiver de $a$, menor será o erro, e a aproximação se torna cada vez mais precisa na vizinhança de $a$.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por polinômios. Dada uma função $f$ e um ponto $a$, o polinômio de Taylor de grau $n$ de $f$ em torno de $a$ é construído de modo a reproduzir o comportamento da função nas vizinhanças desse ponto. A propriedade central desse polinômio é que ele tem o mesmo valor e as mesmas derivadas até a ordem $n$ que $f$ no ponto $a$. Em outras palavras, se chamamos de $P_n$ o polinômio de Taylor de grau $n$ de $f$ em torno de $a$, então $P_n(a) = f(a)$ e $P_n^{(k)}(a) = f^{(k)}(a)$ para todo $k$ de $1$ a $n$. Essa condição de coincidência das derivadas é o que garante que o polinômio se ajuste bem à função junto ao ponto $a$, pois valor e inclinações sucessivas são compartilhados. Um caso particularmente importante ocorre quando o ponto de expansão é a origem, situação em que se fala em série de Maclaurin. Para a função exponencial, a série de Maclaurin de $e^x$ é a soma de $\frac{x^n}{n!}$, para $n$ de zero ao infinito. Esse exemplo ilustra como uma função pode ser representada por uma soma infinita de termos polinomiais.
