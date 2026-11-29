## Leis de Newton

As Leis de Newton constituem a base da mecânica clássica, e a grandeza central que elas descrevem é a força. No Sistema Internacional, a força é medida em newtons, e um newton é um kg·m/s². Essa unidade decorre diretamente da segunda lei, que relaciona força e aceleração. De fato, escrevendo a segunda lei na forma vetorial, temos

$$\vec{F} = m\,\vec{a}.$$

Como a massa é medida em quilogramas e a aceleração, em metros por segundo ao quadrado, a unidade de força deve ser o produto dessas unidades, ou seja,

$$1\ \text{N} = 1\ \text{kg}\cdot\text{m/s}^2.$$

Assim, quando dizemos que um corpo sofre uma força de, por exemplo, $10\ \text{N}$, estamos afirmando que essa força é capaz de imprimir a um corpo de $1\ \text{kg}$ uma aceleração de $10\ \text{m/s}^2$. Além da segunda lei, a terceira lei de Newton descreve como as forças surgem em pares: a toda ação corresponde uma reação de mesmo módulo e sentido oposto, aplicada em outro corpo. Em símbolos, se o corpo A exerce sobre o corpo B a força $\vec{F}_{AB}$, então B exerce sobre A a força

$$\vec{F}_{BA} = -\vec{F}_{AB}.$$

O sinal negativo indica exatamente a oposição de sentidos, enquanto a igualdade em módulo garante que as duas forças têm a mesma intensidade, medida em newtons.

## Teoria dos jogos

A teoria dos jogos estuda situações em que o resultado para cada participante depende não apenas de sua própria escolha, mas também das escolhas dos demais. O conceito central de análise é o equilíbrio de Nash, situação em que nenhum jogador tem interesse em mudar unilateralmente de estratégia. Um resultado fundamental garante que todo jogo finito admite pelo menos um equilíbrio de Nash, possivelmente em estratégias mistas, o que assegura que qualquer jogo com número finito de estratégias possui uma solução bem definida. Para entender por que certas estratégias são escolhidas, convém examinar a noção de dominância. Uma estratégia é estritamente dominante quando rende mais que qualquer outra, seja qual for a escolha dos demais. Formalmente, se $s_i$ é uma estratégia do jogador $i$ e $s_i'$ é qualquer alternativa, $s_i$ é estritamente dominante quando

$$u_i(s_i, s_{-i}) > u_i(s_i', s_{-i}) \quad \text{para todo } s_{-i} \text{ e todo } s_i' \neq s_i,$$

em que $s_{-i}$ representa as escolhas dos outros jogadores e $u_i$ a função de utilidade. Quando tal estratégia existe, é racional escolhê-la, pois ela é a melhor resposta independentemente do comportamento alheio. A estrutura do jogo, contudo, pode mudar quando ele é jogado repetidas vezes. A repetição indefinida de um jogo pode sustentar a cooperação que não se sustenta em uma rodada única. Em um jogo de uma só rodada, cada jogador tem incentivo para desviar da cooperação, mas, quando a interação não tem fim previsto, a ameaça de punição futura pode tornar a cooperação mutuamente vantajosa e estável ao longo do tempo.

## Determinante

O determinante é uma função que associa a cada matriz quadrada um único número, e seu comportamento em relação a operações com matrizes segue padrões que vale a pena conhecer bem. O primeiro desses padrões diz respeito ao produto de matrizes. O determinante do produto de duas matrizes é o produto dos determinantes, ou seja, se $A$ e $B$ são matrizes quadradas de mesma ordem, vale $\det(AB) = \det(A)\det(B)$. Essa propriedade é bastante útil nos cálculos, pois permite substituir o determinante de um produto pelo produto dos determinantes, o que muitas vezes simplifica o trabalho. Um segundo padrão envolve linhas repetidas. Se uma matriz tem duas linhas iguais, seu determinante é zero. Vale observar que essa afirmação se aplica exatamente à situação em que duas linhas da matriz são idênticas, e o resultado é sempre o número zero, independentemente dos valores que aparecem nas demais linhas. O terceiro padrão diz respeito às matrizes triangulares. O determinante de uma matriz triangular é o produto dos elementos da diagonal, isto é, basta multiplicar os elementos $a_{11}, a_{22}, \ldots, a_{nn}$ que ocupam a diagonal principal. Essa propriedade torna o cálculo do determinante imediato para matrizes triangulares, já que não é necessário considerar os elementos fora da diagonal. Em resumo, o determinante do produto de duas matrizes é o produto dos determinantes, uma matriz com duas linhas iguais tem determinante zero e o determinante de uma matriz triangular é o produto dos elementos da diagonal.

## Complexidade de algoritmos

A complexidade de algoritmos é uma medida de quanto tempo um algoritmo leva para executar em função do tamanho $n$ da entrada. Ela permite comparar abordagens diferentes para um mesmo problema e prever como o tempo de execução cresce quando os dados aumentam. Um exemplo clássico é o caso de dois laços aninhados sobre $n$ elementos, que levam tempo $O(n^2)$. Isso significa que, se o tamanho da entrada dobra, o tempo de execução cresce aproximadamente por um fator de quatro. Algoritmos com esse comportamento tornam-se rapidamente inviáveis para entradas grandes, pois o número de operações cresce de forma quadrática. Em contraste, a busca binária em um vetor ordenado leva tempo $O(\log n)$. Nesse algoritmo, a cada passo o espaço de busca é reduzido à metade, de modo que mesmo entradas muito grandes são processadas em poucas iterações. A diferença entre $O(n^2)$ e $O(\log n)$ é enorme: para valores grandes de $n$, o crescimento logarítmico é praticamente imperceptível diante do crescimento quadrático. Ao analisar o tempo de execução, é importante distinguir diferentes cenários de entrada. A complexidade de pior caso considera a entrada mais desfavorável de cada tamanho, ou seja, aquela que faz o algoritmo realizar o maior número possível de operações entre todas as entradas de um mesmo tamanho $n$. Essa medida oferece uma garantia: o algoritmo nunca será mais lento do que o seu pior caso indica. Por isso, quando se afirma que um algoritmo leva tempo $O(n^2)$ ou $O(\log n)$, geralmente se está falando desse cenário mais desfavorável, que descreve o limite superior do tempo de execução para cada tamanho de entrada.
