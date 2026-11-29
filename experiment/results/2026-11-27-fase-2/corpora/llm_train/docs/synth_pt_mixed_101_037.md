## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece que a derivada e a integral são operações inversas uma da outra. Para compreender essa conexão, considere uma função contínua $f$ e defina a função acumuladora

$$F(x) = \int_{a}^{x} f(t)\, dt.$$

Ao derivar $F$, obtemos

$$F'(x) = \frac{d}{dx}\int_{a}^{x} f(t)\, dt = f(x).$$

Isso mostra que a derivada desfaz o efeito da integral, recuperando a função original. De modo análogo, a integral desfaz o efeito da derivada, pois

$$\int_{a}^{b} F'(x)\, dx = F(b) - F(a).$$

Assim, o teorema fundamental do cálculo liga a derivada e a integral como operações inversas, permitindo calcular integrais por meio de antiderivadas e revelando a profunda unidade entre os dois processos do cálculo.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece a conexão central entre derivadas e integrais, mostrando que o cálculo de uma integral definida pode ser feito por meio de uma primitiva da função integranda. De modo preciso, se $f$ é contínua em $[a, b]$ e $F$ é uma primitiva de $f$, então a integral de $f$ entre $a$ e $b$ é dada por $F(b) - F(a)$. Isso significa que, em vez de calcular a integral diretamente, basta encontrar uma primitiva e avaliá-la nos extremos do intervalo, tomando a diferença entre os valores obtidos. A tabela a seguir organiza os três resultados fundamentais desta seção.

| Resultado | Hipóteses | Conclusão |
|---|---|---|
| Teorema fundamental do cálculo | $f$ contínua em $[a, b]$ e $F$ primitiva de $f$ | a integral de $f$ entre $a$ e $b$ é $F(b) - F(a)$ |
| Primitiva de $1/x$ | $x$ positivo | uma primitiva de $1/x$ é o logaritmo natural de $x$ |
| Regra da cadeia para integrais | $f$ contínua e $g$ derivável | a derivada da integral de $f$ de $a$ até $g(x)$ é $f(g(x)) \cdot g'(x)$ |

O segundo resultado da tabela fornece um exemplo essencial de primitiva: para $x$ positivo, uma primitiva de $1/x$ é o logaritmo natural de $x$. Assim, integrais envolvendo a função $1/x$ podem ser calculadas com o teorema fundamental, usando o logaritmo natural como primitiva. O terceiro resultado combina a integração com a regra da cadeia. Ele afirma que, se $f$ é contínua e $g$ é derivável, então a derivada da integral de $f$ de $a$ até $g(x)$ é $f(g(x)) \cdot g'(x)$. Em conjunto, esses três resultados constituem as ferramentas básicas para calcular e derivar integrais definidas.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece a conexão entre os dois grandes objetos do cálculo: a derivada e a integral. Para compreender essa conexão, é preciso primeiro lembrar o que significa primitivar uma função. Uma primitiva de uma função $f$ em um intervalo é uma função $F$ cuja derivada é $f$, ou seja, $F'(x) = f(x)$ em todo ponto desse intervalo. Um primeiro resultado importante diz respeito à relação entre primitivas de uma mesma função. Duas primitivas da mesma função em um intervalo diferem por uma constante. Isso significa que, se $F$ e $G$ são ambas primitivas de $f$ nesse intervalo, então existe uma constante $C$ tal que $G(x) = F(x) + C$ para todo $x$ do intervalo. Em outras palavras, conhecendo uma primitiva de $f$, conhecemos todas as demais, bastando somar constantes. Essa observação motiva a noção de integral indefinida. A integral indefinida de $f$ representa a família de todas as primitivas de $f$. Costuma-se escrever $\int f(x)\,dx = F(x) + C$, onde $F$ é uma primitiva qualquer de $f$ e $C$ é uma constante arbitrária, chamada constante de integração. Assim, a integral indefinida não é um número, mas sim uma coleção de funções que diferem entre si apenas por constantes. O teorema fundamental do cálculo, por sua vez, trata de uma função construída a partir da integral definida. Se $f$ é contínua em um intervalo e $a$ é um ponto fixo desse intervalo, podemos definir $F(x) = \int_a^x f(t)\,dt$ para cada $x$ do intervalo. O teorema afirma que essa função $F$ é derivável e que $F'(x) = f(x)$. Em outras palavras, a função obtida integrando $f$ de $a$ até $x$ tem como derivada a própria $f$, o que mostra que $F$ é uma primitiva de $f$ e revela que derivação e integração são operações inversas uma da outra.

## Teorema fundamental do cálculo

O Teorema Fundamental do Cálculo estabelece a conexão central entre os dois grandes ramos do cálculo: a derivada e a integral. Para compreender essa conexão, é essencial partir da noção de primitiva. Uma primitiva de $f$ é qualquer função cuja derivada é $f$. Assim, se uma função $F$ satisfaz a condição de que $F'(x) = f(x)$, então $F$ é uma primitiva de $f$. Essa ideia inverte o processo usual de derivação: em vez de perguntar qual é a derivada de uma função dada, perguntamos qual função tem como derivada a função $f$. É justamente esse vínculo entre derivação e a busca de primitivas que o teorema fundamental do cálculo explora, mostrando que os processos de derivar e de integrar são, em certo sentido, operações inversas uma da outra.
