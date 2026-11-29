## Grafos

Um grafo é uma estrutura matemática formada por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Essa definição simples dá origem a diversos tipos especiais de grafos, como as árvores e os grafos bipartidos, que aparecem com frequência no estudo de algoritmos e de estruturas de dados. Para organizar os principais resultados que veremos nesta seção, a tabela a seguir resume as propriedades fundamentais que todo estudante deve conhecer.

| Conceito | Propriedade |
|---|---|
| Árvore | Uma árvore com $n$ vértices tem exatamente $n - 1$ arestas. |
| Grafo bipartido | Um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar. |
| Grafo | Um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. |

Comecemos pela contagem de arestas em árvores. Se uma árvore possui $n$ vértices, então ela possui exatamente $n - 1$ arestas, e essa quantidade não depende de como a árvore foi construída. Esse resultado é muito útil em verificações de algoritmos, pois permite conferir rapidamente se uma estrutura com $n$ vértices pode de fato ser uma árvore apenas contando suas arestas. Passemos agora aos grafos bipartidos. A caracterização é elegante: um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar. Assim, para decidir se um grafo é bipartido, basta procurar ciclos cujo comprimento seja um número ímpar, como $3$, $5$ ou $7$. Se nenhum desses ciclos existir, o grafo é bipartido; se algum deles existir, o grafo não é bipartido. Observe como os três fatos se complementam: a definição de grafo descreve a estrutura básica de vértices e arestas, a contagem de arestas caracteriza as árvores e a ausência de ciclos de comprimento ímpar caracteriza os grafos bipartidos.

## Limites

O estudo de limites começa com a ideia de que uma função $f(x)$ se aproxima de um valor quando $x$ se aproxima de um ponto. Para que esse valor seja de fato o limite da função, é necessário examinar o comportamento da função pelos dois lados do ponto. Um limite existe quando os limites laterais à esquerda e à direita existem e são iguais. Em símbolos, escrevemos

$$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L,$$

e somente nessa situação podemos afirmar que $\lim_{x \to a} f(x) = L$. Se os limites laterais existirem mas forem diferentes, o limite não existe. Um recurso importante para calcular limites é o teorema do confronto. Pelo teorema do confronto, se $g(x) \leq f(x) \leq h(x)$ e $g$ e $h$ tendem ao mesmo limite $L$, então $f$ também tende a $L$. A intuição é que a função do meio fica "espremida" entre duas funções que convergem para o mesmo valor, não tendo para onde ir a não ser em direção a esse valor. Assim, a existência do limite depende da igualdade dos limites laterais, e o teorema do confronto oferece um caminho para determinar o valor desse limite quando a função está situada entre outras duas cujo comportamento já conhecemos.

## Genética mendeliana

A genética mendeliana clássica parte da ideia de que os genes se distribuem de forma independente durante a formação dos gametas, o que corresponde à segunda lei de Mendel. Essa expectativa, porém, vale apenas quando os genes estão em cromossomos diferentes. Quando dois genes estão ligados no mesmo cromossomo, eles tendem a ir juntos para os gametas e, portanto, não se distribuem independentemente, contrariando o que se esperaria pela segunda lei de Mendel. Para entender a lógica da herança, considere um indivíduo heterozigoto em um dado loco, com genótipo $Aa$. Na formação dos gametas, os alelos se separam, de modo que

$$P(\text{gameta } A) = \tfrac{1}{2}, \qquad P(\text{gameta } a) = \tfrac{1}{2}.$$

O cruzamento de dois heterozigotos produz, então, as proporções esperadas

$$P(AA) = \tfrac{1}{4}, \qquad P(Aa) = \tfrac{1}{2}, \qquad P(aa) = \tfrac{1}{4}.$$

Note que os dois primeiros genótipos, $AA$ e $Aa$, apresentam o mesmo fenótipo, pois um alelo dominante se manifesta mesmo em heterozigose. Assim, a presença de um único alelo dominante é suficiente para expressar o caráter, o que explica a proporção fenotípica de $3:1$ observada nesses cruzamentos.

## Determinante

O determinante é um número associado a uma matriz quadrada, e seu cálculo se simplifica muito quando a matriz possui forma triangular. Nesse caso, basta multiplicar os elementos da diagonal principal: o determinante de uma matriz triangular é o produto dos elementos da diagonal. Por exemplo, para uma matriz triangular $3 \times 3$ com elementos diagonais $a$, $b$ e $c$, temos

$$\det = a \cdot b \cdot c.$$

Esse resultado decorre diretamente da definição de determinante, pois os únicos produtos que sobrevivem na expansão são aqueles que tomam exatamente um elemento de cada linha e de cada coluna, e na matriz triangular apenas a permutação identidade evita os zeros fora da diagonal. Além de seu papel algébrico, o determinante possui uma interpretação geométrica importante no caso bidimensional. Em módulo, o determinante de uma matriz $2 \times 2$ é a área do paralelogramo gerado por suas colunas. Se as colunas são os vetores $\begin{pmatrix} a \\ c \end{pmatrix}$ e $\begin{pmatrix} b \\ d \end{pmatrix}$, então

$$\left| \det \begin{pmatrix} a & b \\ c & d \end{pmatrix} \right| = |ad - bc|$$

é exatamente a área desse paralelogramo. O valor absoluto é necessário porque o determinante pode ser negativo, dependendo da orientação dos vetores, enquanto a área é sempre positiva.
