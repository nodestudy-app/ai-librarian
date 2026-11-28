## Algoritmos de ordenação

Os algoritmos de ordenação são fundamentais no estudo de estruturas de dados, e o insertion sort é um dos exemplos mais simples dessa família. Para entender seu comportamento, vale destacar dois pontos centrais sobre seu desempenho.

- O insertion sort é eficiente para vetores quase ordenados.
- Essa eficiência decorre do fato de que, em um vetor quase ordenado, cada elemento precisa ser deslocado apenas por poucas posições durante a inserção.

Assim, quanto menor a quantidade de inversões no vetor, mais próximas as execuções ficam do caso linear, com custo proporcional a $n$, em vez do caso quadrático $O(n^2)$. Na prática, isso torna o insertion sort uma escolha razoável quando se sabe que os dados de entrada já estão quase na ordem desejada, ou quando pequenas inserções de novos elementos ocorrem em um vetor previamente ordenado. Essa característica também explica por que o algoritmo costuma ser combinado com métodos mais sofisticados, que o utilizam em etapas finais sobre trechos pequenos ou quase ordenados do vetor.

## Determinante

O determinante é um valor numérico associado a uma matriz quadrada, e seu estudo revela relações importantes entre operações matriciais. Duas dessas relações merecem destaque, pois aparecem com frequência em cálculos e demonstrações.

- O determinante de uma matriz é igual ao determinante de sua transposta, ou seja, $\det(A) = \det(A^T)$.
- O determinante do produto de duas matrizes é o produto dos determinantes, isto é, $\det(AB) = \det(A)\,\det(B)$.

A primeira dessas propriedades mostra que as linhas e as colunas de uma matriz desempenham papéis equivalentes no cálculo do determinante. Assim, se uma matriz for difícil de trabalhar em sua forma original, pode-se considerar sua transposta sem qualquer alteração no resultado. A segunda propriedade conecta a multiplicação de matrizes com a multiplicação de números. Ela afirma que, ao multiplicar duas matrizes quadradas de mesma ordem, o determinante do resultado pode ser obtido diretamente a partir dos determinantes das matrizes originais, sem a necessidade de calcular o produto primeiro. Essa relação simplifica muitos cálculos, especialmente quando um dos fatores possui determinante conhecido. Juntas, essas duas propriedades formam ferramentas fundamentais para manipular determinantes de maneira eficiente.

## Algoritmos de ordenação

Os algoritmos de ordenação podem ser comparados quanto a propriedades importantes, como a estabilidade e o número de comparações realizadas. O merge sort é estável, ou seja, preserva a ordem relativa de elementos com chaves iguais. Já a versão usual do quicksort não é estável, pois as trocas realizadas durante o particionamento podem alterar a ordem relativa de elementos com chaves iguais. Existe também um limite inferior fundamental para qualquer algoritmo de ordenação baseado em comparações: toda ordenação desse tipo faz $\Omega(n \log n)$ comparações no pior caso. Esse limite decorre do fato de que, para ordenar $n$ elementos por comparações, o algoritmo precisa distinguir entre todas as $n!$ permutações possíveis, o que exige uma altura de pelo menos $\log_2(n!)$ na árvore de decisão, e $\log_2(n!)$ é $\Omega(n \log n)$. Assim, o merge sort, que realiza $O(n \log n)$ comparações, atinge esse limite inferior, enquanto o quicksort, embora tenha bom desempenho médio, não possui a garantia de estabilidade que o merge sort oferece.

## Distribuição binomial

A distribuição binomial conta o número de sucessos em $n$ ensaios independentes com a mesma probabilidade $p$ de sucesso. Para entender sua forma, considere um resultado com exatamente $k$ sucessos em $n$ ensaios, que ocorre com probabilidade $p^k(1-p)^{n-k}$. Como os $k$ sucessos podem ocorrer em qualquer posição entre os $n$ ensaios, há $\binom{n}{k}$ arranjos possíveis, de modo que a probabilidade de exatamente $k$ sucessos é

$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad k = 0, 1, \ldots, n.$$

A independência dos ensaios e a constância da probabilidade $p$ são justamente as hipóteses que garantem esse cálculo. Quando $n$ é grande e $p$ é pequeno, a binomial é aproximada pela distribuição de Poisson de parâmetro $n \cdot p$. Nessa aproximação, escrevemos $\lambda = n \cdot p$ e obtemos

$$P(X = k) \approx \frac{(n p)^k e^{-n p}}{k!}.$$

Assim, a distribuição binomial, que descreve a contagem de sucessos em ensaios independentes com probabilidade $p$ comum, pode ser calculada de forma simplificada pela distribuição de Poisson quando $n$ é grande e $p$ é pequeno.
