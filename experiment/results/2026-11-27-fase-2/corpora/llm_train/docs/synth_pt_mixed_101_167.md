## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece uma conexão profunda entre derivação e integração, permitindo derivar funções definidas por integrais cujo limite superior também é uma função.

- Se $f$ é contínua e $g$ é derivável, então a derivada da integral de $f$ de $a$ até $g(x)$ é dada por $f(g(x)) \cdot g'(x)$.
- Uma primitiva de $1/x$ para $x$ positivo é o logaritmo natural de $x$, ou seja, $\ln(x)$.

O primeiro item é uma consequência direta da regra da cadeia combinada com o teorema fundamental do cálculo. Quando o limite superior da integral depende de $x$ por meio de uma função $g$, devemos derivar a integral em relação a $g(x)$ e depois multiplicar pela derivada $g'(x)$. Isso generaliza o caso mais simples em que o limite superior é simplesmente $x$. O segundo item mostra como o teorema fundamental do cálculo nos permite identificar primitivas de funções importantes. Como a derivada de $\ln(x)$ é $1/x$ para $x$ positivo, concluímos que $\ln(x)$ serve como primitiva de $1/x$ nesse domínio. Esse resultado é fundamental para a integração de funções do tipo $1/x$, que aparece com frequência em diversas aplicações.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece a conexão entre os dois grandes ramos do cálculo: a derivada e a integral. Para enunciá-lo, precisamos primeiro do conceito de primitiva.

- Uma primitiva de $f$ é qualquer função cuja derivada é $f$.
- Se $f$ é contínua em $[a, b]$ e $F$ é uma primitiva de $f$, então a integral de $f$ entre $a$ e $b$ é $F(b) - F(a)$.

Em outras palavras, uma primitiva de $f$ é uma função $F$ tal que $F'(x) = f(x)$. O teorema fundamental do cálculo afirma que, sob a hipótese de continuidade de $f$ no intervalo $[a, b]$, o valor da integral definida $\int_a^b f(x)\,dx$ pode ser obtido a partir de qualquer primitiva $F$ de $f$, bastando calcular a diferença $F(b) - F(a)$. Esse resultado é de enorme importância prática, pois transforma o problema de calcular integrais definidas no problema de encontrar primitivas. Assim, em vez de recorrer a processos de aproximação, podemos avaliar a integral diretamente por meio da expressão $\int_a^b f(x)\,dx = F(b) - F(a)$, sempre que conhecermos uma primitiva da função contínua $f$.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo é um dos resultados centrais dessa área da matemática, pois estabelece uma conexão profunda entre dois conceitos que, à primeira vista, parecem distintos: a derivada e a integral. Para enunciar a primeira parte do teorema, considere uma função $f$ contínua em um intervalo e um ponto fixo $a$ nesse intervalo. Definimos então a função $F(x)$ como a integral de $f$ de $a$ até $x$, ou seja, $F(x) = \int_a^x f(t)\,dt$. O teorema afirma que, se $f$ é contínua, essa função $F$ é derivável e, além disso, vale a identidade $F'(x) = f(x)$. Em outras palavras, ao derivar a função $F$, obtemos de volta a própria função $f$ que foi integrada. Isso significa que a derivada desfaz o efeito da integração, revelando que esses dois operações estão intimamente relacionadas. É justamente nesse sentido que o teorema fundamental do cálculo liga a derivada e a integral como operações inversas uma da outra. A derivada e a integral, vistas por essa ótica, compensam mutuamente seus efeitos, e o teorema formaliza essa relação de forma precisa e rigorosa.

## Teorema fundamental do cálculo

Sejam $F$ e $G$ duas primitivas de uma mesma função $f$ em um intervalo $I$. Isso significa que $F'(x) = f(x)$ e $G'(x) = f(x)$ para todo $x$ em $I$. Definindo $H(x) = F(x) - G(x)$, obtemos, pela regra de derivação da diferença,

$$H'(x) = F'(x) - G'(x) = f(x) - f(x) = 0$$

para todo $x$ em $I$. Como uma função com derivada nula em um intervalo é constante nesse intervalo, concluímos que $H(x) = C$, com $C$ uma constante real. Portanto, duas primitivas da mesma função em um intervalo diferem por uma constante. Esse resultado mostra que, conhecendo uma primitiva $F$ de $f$, todas as demais primitivas têm a forma $F(x) + C$, em que $C$ percorre os números reais. É exatamente por isso que a integral indefinida de $f$, denotada por

$$\int f(x)\,dx = F(x) + C,$$

representa a família de todas as primitivas de $f$. A constante $C$, chamada constante de integração, é o que distingue as infinitas primitivas entre si. Assim, a notação de integral indefinida não descreve uma única função, mas toda a coleção de funções cuja derivada é $f$.
