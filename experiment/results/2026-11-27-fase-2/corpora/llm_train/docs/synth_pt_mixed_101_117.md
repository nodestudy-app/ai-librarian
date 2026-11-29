## Algoritmos de ordenação

Entre os algoritmos de ordenação, o counting sort se destaca por uma característica incomum: ele não compara elementos entre si para decidir a ordem. A tabela a seguir resume o essencial sobre esse algoritmo.

| Aspecto | Descrição |
| --- | --- |
| Tipo de entrada | Inteiros pertencentes a um intervalo pequeno |
| Mecanismo de ordenação | Sem comparação de elementos |
| Complexidade de tempo | Linear |

A exigência de que os valores sejam inteiros de um intervalo pequeno é o que torna viável o funcionamento do algoritmo, pois permite tratar cada valor possível de forma direta. Justamente por dispensar comparações, o counting sort consegue ordenar em tempo linear, algo que o diferencia dos métodos baseados em comparação. Assim, quando a entrada se encaixa nas condições descritas, o algoritmo oferece um desempenho muito eficiente, já que o custo cresce de maneira linear com o tamanho da entrada.

## Algoritmos de ordenação

A ordenação de dados é um dos problemas centrais da computação, e os algoritmos que a resolvem podem ser caracterizados por seu custo de tempo, seu consumo de memória e seu comportamento diante de chaves repetidas. Uma primeira observação importante diz respeito ao limite inferior do problema. Toda ordenação baseada em comparações faz $\Omega(n \log n)$ comparações no pior caso. Isso significa que nenhum algoritmo desse tipo pode garantir, no pior caso, um número de comparações menor que essa ordem de grandeza. O quadro a seguir resume três características fundamentais dos algoritmos de ordenação.

| Característica | Enunciado |
|---|---|
| Limite inferior | Toda ordenação baseada em comparações faz $\Omega(n \log n)$ comparações no pior caso. |
| Eficiência do heapsort | O heapsort ordena em tempo $O(n \log n)$ usando memória adicional constante. |
| Estabilidade | Um algoritmo de ordenação é estável quando preserva a ordem relativa de elementos com chaves iguais. |

O heapsort é notável porque atinge o limite superior compatível com o limite inferior mencionado acima. Como o heapsort ordena em tempo $O(n \log n)$ usando memória adicional constante, ele combina um custo assintótico ótimo para métodos baseados em comparações com um uso de memória muito econômico. Já a estabilidade é uma propriedade de natureza diferente, ligada ao efeito da ordenação sobre registros com chaves iguais. Um algoritmo de ordenação é estável quando preserva a ordem relativa de elementos com chaves iguais, de modo que a ordenação por uma segunda chave não destrói a organização obtida pela primeira. Em síntese, o limite de $\Omega(n \log n)$ comparações no pior caso, o desempenho do heapsort com memória adicional constante e a noção de estabilidade formam um conjunto de referências essenciais para avaliar algoritmos de ordenação.

## Algoritmos de ordenação

Os algoritmos de ordenação eficientes exploram a técnica de dividir para conquistar, e dois exemplos clássicos são o merge sort e o quicksort.

- O merge sort divide o vetor ao meio, ordena cada metade e intercala as duas partes ordenadas, tudo isso em tempo $O(n \log n)$.
- O quicksort tem tempo médio $O(n \log n)$, mas seu pior caso é $O(n^2)$.

No merge sort, a divisão sucessiva do vetor reduz o problema a metades cada vez menores, e a etapa de intercalação combina as metades já ordenadas em um único vetor ordenado. Essa estrutura garante o custo de $O(n \log n)$ de forma consistente. Já o quicksort apresenta um comportamento que depende da escolha dos elementos durante o processo de partição. Em situações típicas, ele alcança o tempo médio de $O(n \log n)$, o mesmo patamar do merge sort. Contudo, em certas configurações de entrada, o algoritmo degrada para o pior caso de $O(n^2)$, o que representa uma diferença importante em relação ao merge sort, cujo custo permanece $O(n \log n)$. Assim, ao comparar os dois métodos, o merge sort oferece uma garantia de desempenho em $O(n \log n)$, enquanto o quicksort, embora rápido em média, pode atingir $O(n^2)$ no pior caso.

## Algoritmos de ordenação

Os algoritmos de ordenação apresentam comportamentos bastante distintos dependendo da estrutura dos dados de entrada e das propriedades que preservam no resultado. Vale destacar dois pontos fundamentais:

- O insertion sort é eficiente para vetores quase ordenados.
- O merge sort é estável, enquanto a versão usual do quicksort não é.

A eficiência do insertion sort em vetores quase ordenados decorre do fato de que, quando a maior parte dos elementos já se encontra próxima de sua posição final, poucos deslocamentos são necessários, o que torna o algoritmo uma escolha natural nesse cenário. Já a distinção entre merge sort e quicksort envolve a noção de estabilidade. O merge sort é estável, ou seja, preserva a ordem relativa de elementos com chaves iguais, enquanto a versão usual do quicksort não é. Essa diferença é relevante em situações em que se ordena por uma chave secundária, pois a estabilidade garante que ordenações anteriores sejam respeitadas. Assim, a escolha do algoritmo deve considerar tanto a natureza dos dados de entrada, como no caso do insertion sort com vetores quase ordenados, quanto a necessidade de estabilidade, presente no merge sort e ausente na versão usual do quicksort.
