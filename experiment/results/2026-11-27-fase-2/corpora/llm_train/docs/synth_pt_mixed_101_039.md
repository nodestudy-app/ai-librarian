## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece uma conexão profunda entre os processos de derivação e de integração, permitindo calcular integrais por meio de primitivas. Para compreender esse resultado, é útil observar um exemplo simples de primitiva. Uma primitiva de $1/x$ para $x$ positivo é o logaritmo natural de $x$, ou seja, $\ln(x)$, pois sua derivada recupera a função original. O teorema também possui uma versão que envolve a regra da cadeia dentro da integral. Se $f$ é contínua e $g$ é derivável, a derivada da integral de $f$ de $a$ até $g(x)$ é $f(g(x)) \cdot g'(x)$. Essa fórmula mostra que, quando o limite superior da integração depende de $x$, a taxa de variação da integral combina o valor da função nesse limite com a derivada do limite superior. Assim, a derivada da integral com limite variável pode ser obtida diretamente, sem necessidade de calcular a integral explicitamente antes de derivar. Em conjunto, esses resultados ilustram como a operação de integração, quando combinada com a derivação, comporta-se de maneira previsível e pode ser manipulada com as regras já conhecidas do cálculo diferencial.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece uma conexão profunda entre os conceitos de derivada e integral, e para compreendê-lo é essencial primeiro entender a noção de primitiva. Uma primitiva de $f$ é qualquer função cuja derivada é $f$. Em outras palavras, dada uma função $f$, procuramos uma função $F$ tal que $F'(x) = f(x)$ para todo $x$ do domínio considerado. Por exemplo, se $f(x) = x^2$, então $F(x) = \frac{x^3}{3}$ é uma primitiva de $f$, pois ao derivar $F$ obtemos exatamente $f$. Um ponto importante surge imediatamente: se encontramos uma primitiva, encontramos muitas outras. De fato, duas primitivas da mesma função em um intervalo diferem por uma constante. Isso acontece porque a derivada de uma constante é zero, de modo que se $F$ é uma primitiva de $f$, então $F(x) + C$ também o é, para qualquer constante real $C$. Reciprocamente, se $F$ e $G$ são ambas primitivas de $f$ em um intervalo, sua diferença $F - G$ tem derivada nula nesse intervalo, o que garante que $F - G$ é constante. Assim, o conjunto de todas as primitivas de uma função em um intervalo é descrito por uma única primitiva somada a uma constante arbitrária, escrita usualmente como $F(x) + C$, chamada de constante de integração.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo é o resultado que liga a derivada e a integral como operações inversas. Em outras palavras, ele mostra que o processo de derivar e o processo de integrar se desfazem mutuamente, o que dá unidade ao cálculo como um todo. Para chegar ao enunciado do teorema, considere uma função $f$ contínua em $[a, b]$ e suponha que conhecemos uma primitiva $F$ de $f$, ou seja, uma função cuja derivada é $f$. A ideia do argumento é comparar a variação de $F$ no intervalo com a integral de $f$ nesse mesmo intervalo. Como $F'$ é $f$, a soma das pequenas variações de $F$, capturada pela integral, deve reconstruir a variação total de $F$ entre os extremos do intervalo. Isso conduz à fórmula

$$\int_a^b f(x)\, dx = F(b) - F(a).$$

Esse resultado é conhecido como a segunda parte do teorema fundamental do cálculo, e é ele que torna possível calcular integrais definidas sem recorrer a somas ou a limites: basta encontrar uma primitiva e avaliá-la nos extremos do intervalo. Vale destacar também o papel da integral indefinida. A integral indefinida de $f$ representa a família de todas as primitivas de $f$, o que significa que, ao integrar, obtemos não uma única função, mas todas as funções cuja derivada é $f$. É justamente essa família que fornece as candidatas a $F$ na fórmula acima, e a diferença $F(b) - F(a)$ não depende de qual primitiva da família seja escolhida.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece uma conexão direta entre derivada e integral. Suponha que $f$ seja uma função contínua em um intervalo e fixe um ponto $a$ desse intervalo. Definimos então a função $F$ por

$$F(x) = \int_{a}^{x} f(t)\, dt.$$

A pergunta natural é se essa função $F$, construída a partir da integral, pode ser derivada. A resposta é afirmativa: se $f$ é contínua, então $F$ é derivável. Mais do que isso, o teorema afirma que a derivada de $F$ em cada ponto é exatamente o valor de $f$ naquele ponto, ou seja,

$$F'(x) = f(x).$$

Em outras palavras, a derivada da função acumuladora $F$ recupera a função original $f$. Isso mostra que a operação de derivar desfaz a operação de integrar, revelando que derivada e integral são processos inversos um do outro.
