## Complexidade de algoritmos

A análise de complexidade de algoritmos busca caracterizar como o custo de execução cresce à medida que o tamanho da entrada aumenta. Para isso, utiliza-se a notação assintótica, que abstrai detalhes irrelevantes do comportamento do algoritmo em entradas grandes.

- A notação O grande descreve um limite superior assintótico para o crescimento do custo de um algoritmo.
- Constantes multiplicativas e termos de menor ordem são ignorados na notação assintótica.

O limite superior assintótico significa que, para entradas suficientemente grandes, o custo do algoritmo não cresce mais rápido do que a função indicada pela notação. Assim, dizer que um algoritmo tem custo $O(n^2)$ afirma que seu crescimento é limitado superiormente por uma função quadrática, sem se comprometer com uma contagem exata de operações. A simplificação da expressão de custo é o que torna a notação prática. Em uma expressão como $3n^2 + 5n + 7$, o termo dominante $n^2$ é o que determina o comportamento assintótico, de modo que as constantes multiplicativas, como o fator $3$, e os termos de menor ordem, como $5n$ e $7$, são ignorados. O resultado é uma descrição do crescimento do custo que depende apenas da forma do termo dominante, permitindo comparar algoritmos de maneira simples e focada no que importa para entradas grandes.

## Derivada

A derivada é uma das ferramentas mais importantes do cálculo, pois permite analisar como uma função varia em cada ponto do seu domínio. Entre as regras de derivação, uma das mais fundamentais é a regra da potência, que se aplica a funções da forma $x^n$.

- A derivada de $x^n$ é $n$ vezes $x^{n-1}$, ou seja, $\frac{d}{dx}(x^n) = n \cdot x^{n-1}$.
- Em um ponto de máximo ou mínimo local no interior do domínio de uma função derivável, a derivada é zero.

A regra da potência é muito útil porque reduz o cálculo da derivada de uma potência a um procedimento simples: basta copiar o expoente como fator multiplicativo e diminuir o expoente em uma unidade. Por exemplo, a derivada de $x^3$ é $3x^2$, seguindo diretamente a regra. Já o segundo ponto listado conecta a derivada com a otimização. Quando uma função derivável atinge um máximo ou um mínimo local em um ponto interior ao seu domínio, a inclinação da reta tangente nesse ponto é nula, o que se traduz em derivada igual a zero. Esses pontos são chamados de pontos críticos e constituem candidatos naturais na busca por valores extremos de uma função.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental da análise matemática, construída a partir dos valores de uma função e de suas derivadas em um ponto $a$.

- A ideia central é aproximar uma função por um polinômio que reproduza o comportamento da função nas vizinhanças do ponto $a$.
- O polinômio de Taylor de grau $n$ de uma função $f$ em torno do ponto $a$ é dado por $P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k$.
- Quando $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin.

Nesse caso particular, a expressão se simplifica, pois os termos envolvem potências de $x$ diretamente, sem o deslocamento $(x-a)$. Assim, o polinômio de Maclaurin é simplesmente um caso especial do polinômio de Taylor, obtido ao escolher o ponto de expansão na origem.

## Complexidade de algoritmos

A análise de complexidade permite comparar o custo de execução de algoritmos de forma assintótica. Dois exemplos clássicos ilustram bem essa ideia.

| Algoritmo | Estrutura | Complexidade |
| --- | --- | --- |
| Busca binária | Vetor ordenado | $O(\log n)$ |
| Laços aninhados | Dois laços sobre $n$ elementos | $O(n^2)$ |

A busca binária, quando aplicada a um vetor ordenado, leva tempo $O(\log n)$. Isso significa que o custo cresce de maneira logarítmica com o tamanho da entrada, o que torna esse algoritmo muito eficiente para grandes volumes de dados. Já a estrutura de dois laços aninhados sobre $n$ elementos leva tempo $O(n^2)$. Nesse caso, o custo cresce quadraticamente, pois cada elemento do laço externo é combinado com uma passagem completa do laço interno. A comparação entre $O(\log n)$ e $O(n^2)$ mostra a diferença drástica que a escolha do algoritmo e da estrutura de dados pode provocar no desempenho. Enquanto a busca binária explora a ordenação do vetor para reduzir o espaço de busca, a dupla iteração sobre os mesmos $n$ elementos multiplica o trabalho realizado. Por isso, a complexidade assintótica é uma ferramenta essencial para prever o comportamento de um algoritmo quando a entrada cresce.
