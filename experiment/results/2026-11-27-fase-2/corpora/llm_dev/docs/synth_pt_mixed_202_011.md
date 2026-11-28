## Algoritmos de ordenação

Os algoritmos de ordenação podem ser classificados de acordo com o comportamento que apresentam diante de elementos que possuem a mesma chave. Diz-se que um algoritmo de ordenação é estável quando preserva a ordem relativa de elementos com chaves iguais. Em outras palavras, se dois elementos aparecem em certa ordem na entrada e suas chaves são iguais, a estabilidade garante que essa mesma ordem relativa seja mantida na saída. A estabilidade é uma propriedade que nem todos os algoritmos de ordenação possuem, e a comparação entre o merge sort e o quicksort ilustra bem essa diferença. O merge sort é estável, enquanto a versão usual do quicksort não é. Isso significa que, ao utilizar o merge sort, a ordem relativa de elementos com chaves iguais é preservada, o que não ocorre com a versão usual do quicksort, na qual essa ordem relativa pode ser alterada durante a execução. Ao escolher um algoritmo de ordenação para uma aplicação, portanto, é importante considerar se a preservação da ordem relativa de elementos com chaves iguais é um requisito do problema, pois, nesse caso, o merge sort atende à exigência de estabilidade, ao passo que a versão usual do quicksort não a satisfaz.

## Algoritmos de ordenação

O merge sort funciona dividindo o vetor ao meio, ordenando recursivamente cada metade e, em seguida, intercalando as duas metades ordenadas. Se o custo de intercalar $n$ elementos é $O(n)$, o tempo total satisfaz a recorrência

$$T(n) = 2\,T(n/2) + O(n),$$

cuja solução é $T(n) = O(n \log n)$. Assim, o merge sort divide o vetor ao meio, ordena cada metade e intercala as duas, em tempo $O(n \log n)$. Surge então uma pergunta natural: seria possível fazer melhor? A resposta é negativa para qualquer algoritmo que decida a ordem dos elementos apenas comparando pares deles. Em um algoritmo desse tipo, cada comparação tem dois resultados possíveis, de modo que uma execução com $n!$ permutações possíveis exige uma árvore de decisão com pelo menos $n!$ folhas. Como uma árvore binária de altura $h$ tem no máximo $2^h$ folhas, é necessário que

$$2^h \geq n! \quad\Longrightarrow\quad h \geq \log_2(n!) = \Omega(n \log n),$$

onde a última igualdade usa a aproximação de Stirling para o fatorial. Conclui-se que toda ordenação baseada em comparações faz $\Omega(n \log n)$ comparações no pior caso. O merge sort, portanto, já é assintoticamente ótimo dentro desse modelo. Existe, contudo, um algoritmo de comparação que alcança esse limite inferior com um uso de memória mais econômico. O heapsort ordena em tempo $O(n \log n)$ usando memória adicional constante. Ele explora a estrutura de heap para extrair sucessivamente o maior elemento, e a garantia de memória constante o distingue do merge sort, que precisa de um vetor auxiliar proporcional ao tamanho da entrada para realizar a intercalação.

## Algoritmos de ordenação

Entre os algoritmos de ordenação, o insertion sort destaca-se por seu comportamento em situações favoráveis. Ele é eficiente para vetores quase ordenados, pois, quando cada elemento está próximo de sua posição final, o laço interno desloca poucos elementos antes de encontrar o lugar correto. Podemos argumentar sobre o custo do insertion sort contando o número de deslocamentos realizados. Se o vetor original possui inversões, o algoritmo executa exatamente uma comparação e um deslocamento para cada inversão, de modo que o número total de operações é proporcional a

$$
I = \sum_{i=2}^{n} \bigl(\text{posição final do elemento } i - \text{posição inicial do elemento } i\bigr).
$$

Em um vetor quase ordenado, cada elemento está a poucas posições de seu lugar definitivo, e portanto cada termo dessa soma é pequeno, o que torna o custo total pequeno. Já o counting sort segue uma estratégia completamente diferente, baseada em contagem em vez de comparação. Ele ordena inteiros de um intervalo pequeno em tempo linear sem comparar elementos: o algoritmo conta quantas vezes cada valor ocorre e, a partir dessas contagens, determina diretamente a posição de cada elemento no vetor ordenado. Assim, os dois algoritmos ilustram caminhos distintos para a ordenação: um explora a estrutura quase ordenada da entrada, enquanto o outro explora a natureza dos valores, dispensando comparações por completo.

## Algoritmos de ordenação

Entre os algoritmos de ordenação, o quicksort é um dos mais estudados, e seu desempenho é caracterizado por uma diferença importante entre o caso médio e o pior caso.

| Algoritmo | Tempo médio | Pior caso |
|---|---|---|
| Quicksort | $O(n \log n)$ | $O(n^2)$ |
| Observação | Desempenho típico eficiente | Degradação em situações desfavoráveis |

No caso médio, o quicksort executa em tempo $O(n \log n)$, o que o torna muito eficiente na prática para ordenar grandes volumes de dados. Entretanto, seu pior caso tem tempo $O(n^2)$, o que significa que, em entradas desfavoráveis, o custo quadrático pode comprometer o desempenho esperado. Essa distinção entre $O(n \log n)$ no caso médio e $O(n^2)$ no pior caso é essencial para compreender quando o quicksort se comporta de maneira eficiente e quando seu tempo de execução pode crescer de forma muito mais rápida.
