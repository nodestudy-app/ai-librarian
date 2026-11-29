## Teorema fundamental do cálculo

O Teorema Fundamental do Cálculo conecta as duas grandes ideias do cálculo: a derivada e a integral. Antes de enunciá-lo, vale lembrar um exemplo simples de primitiva. Para $x > 0$, uma primitiva de $1/x$ é o logaritmo natural de $x$, pois a derivada de $\ln x$ é exatamente $1/x$ nesse intervalo. O teorema propriamente dito diz o seguinte: se $f$ é contínua em $[a, b]$ e $F$ é uma primitiva de $f$, então a integral de $f$ entre $a$ e $b$ é dada por

$$\int_a^b f(x)\,dx = F(b) - F(a).$$

Esse resultado é muito útil na prática, porque transforma o problema de calcular uma integral no problema, geralmente mais simples, de encontrar uma primitiva e avaliá-la nos extremos do intervalo. No exemplo mencionado acima, podemos aplicar o teorema à função $f(x) = 1/x$ no intervalo $[1, x]$, com $x > 0$, usando a primitiva $F(t) = \ln t$:

$$\int_1^x \frac{1}{t}\,dt = \ln x - \ln 1 = \ln x.$$

Isso mostra como o logaritmo natural surge naturalmente como área sob a hipérbole. Uma observação importante sobre primitivas: duas primitivas da mesma função em um intervalo diferem por uma constante. Isso significa que, ao escolher uma primitiva $F$ para aplicar o teorema, qualquer outra primitiva $F + C$ produziria o mesmo resultado, já que a constante $C$ se cancela na diferença $F(b) - F(a)$. Por isso, o valor da integral definida não depende da primitiva escolhida.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece a conexão central entre derivada e integral. Se $f$ é contínua, então a função $F(x)$, definida como a integral de $f$ de $a$ até $x$, é derivável e satisfaz $F'(x) = f(x)$. Isso significa que, sob a hipótese de continuidade, o processo de integração pode ser "desfeito" pela derivação, revelando que a função área acumulada é uma primitiva de $f$. Em outras palavras, derivar $F$ devolve exatamente a função original que foi integrada. O quadro a seguir organiza essas duas ideias fundamentais.

| Enunciado | Significado |
|---|---|
| Se $f$ é contínua, a função $F(x) = \int_a^x f(t)\,dt$ é derivável e $F'(x) = f(x)$ | A função integral é uma primitiva de $f$, ligando derivada e integral |
| A integral indefinida de $f$ representa a família de todas as primitivas de $f$ | Denotada por $\int f(x)\,dx$, ela reúne todas as funções cuja derivada é $f$ |

Observe que os dois resultados se complementam: o primeiro garante a existência de primitivas para funções contínuas, enquanto o segundo descreve o que a notação de integral indefinida representa, ou seja, toda a família de primitivas de $f$.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo é o resultado que liga a derivada e a integral como operações inversas. Isso significa que, sob condições apropriadas, aplicar a integral e depois a derivada (ou o contrário) retorna a função original, revelando que esses dois processos, aparentemente distintos, estão profundamente conectados. Esse vínculo se expressa por meio do conceito de primitiva. Uma primitiva de $f$ é qualquer função cuja derivada é $f$. Em outras palavras, se temos uma função $F$ tal que $F'(x) = f(x)$, então $F$ é uma primitiva de $f$.

- O teorema fundamental do cálculo estabelece que derivada e integral são operações inversas uma da outra.
- Uma primitiva de $f$ é qualquer função $F$ cuja derivada é $f$, ou seja, $F' = f$.

Assim, o teorema mostra que calcular uma integral pode ser feito encontrando uma primitiva, e que a derivada de uma função construída por integração recupera a função integranda. É justamente essa relação de inversão entre os dois operadores que dá ao teorema seu papel central no estudo do cálculo, unindo em um único resultado as noções de derivada, integral e primitiva.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo, em sua forma mais geral, conecta a operação de derivar com a operação de integrar funções compostas. Suponha que $f$ seja uma função contínua e que $g$ seja uma função derivável. Nessas condições, a função obtida integrando $f$ de um limite inferior fixo $a$ até o limite superior variável $g(x)$ é derivável, e sua derivada é dada por $\frac{d}{dx}\int_a^{g(x)} f(t)\,dt = f(g(x))\cdot g'(x)$. Esse resultado mostra que, para derivar uma integral cujo limite superior é uma função, basta avaliar a função integranda no limite superior e multiplicar pela derivada desse limite. A hipótese de continuidade de $f$ garante que a integral está bem definida, enquanto a derivabilidade de $g$ assegura o aparecimento do fator $g'(x)$ na resposta. Trata-se, portanto, de uma combinação direta do teorema fundamental do cálculo com a regra da cadeia.
