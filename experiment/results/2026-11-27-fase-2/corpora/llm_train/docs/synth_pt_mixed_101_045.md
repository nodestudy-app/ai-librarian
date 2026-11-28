## Algoritmos de ordenação

Os algoritmos de ordenação podem ser comparados quanto ao tempo de execução, ao uso de memória adicional e à estabilidade. Para entender por que o heapsort atinge seu limite de tempo, observe que a altura de uma heap binária com $n$ elementos é da ordem de $\log n$, de modo que cada uma das $n$ remoções do elemento máximo custa no máximo uma quantidade proporcional a $\log n$. Somando o custo de todas as remoções, obtemos

$$
T(n) \in O(n \log n).
$$

Além desse tempo, o heapsort ordena em tempo $O(n \log n)$ usando memória adicional constante, pois todas as operações são realizadas por trocas dentro do próprio vetor, sem estruturas auxiliares que cresçam com a entrada. Essa combinação de garantia assintótica e economia de espaço torna o heapsort uma referência entre os métodos baseados em comparação. Já a estabilidade é uma propriedade que distingue outros algoritmos. O merge sort é estável, enquanto a versão usual do quicksort não é. No merge sort, a estabilidade decorre do cuidado de, ao intercalar duas metades, dar preferência ao elemento da metade esquerda em caso de empate. No quicksort usual, as trocas de partição podem mover elementos iguais para posições relativas invertidas, o que explica a perda dessa propriedade.

## Algoritmos de ordenação

Os algoritmos de ordenação podem ser classificados de acordo com a técnica fundamental que utilizam para organizar os dados. Uma distinção importante separa os métodos baseados em comparações daqueles que exploram propriedades específicas das chaves.

- Toda ordenação baseada em comparações faz $\Omega(n \log n)$ comparações no pior caso.
- O counting sort ordena inteiros de um intervalo pequeno em tempo linear sem comparar elementos.

O primeiro ponto estabelece um limite inferior fundamental: nenhum algoritmo que decide a ordem dos elementos apenas por comparações entre pares pode ter comportamento assintoticamente melhor do que $n \log n$ no pior caso. Isso significa que algoritmos como merge sort e heap sort, que atingem esse limite, são assintoticamente ótimos dentro dessa classe de métodos. O segundo ponto mostra que existe uma saída dessa barreira quando as restrições sobre a entrada são mais fortes. O counting sort não decide a ordem por comparações; ele explora o fato de que as chaves são inteiros pertencentes a um intervalo pequeno, contando ocorrências para posicionar cada elemento diretamente. Por não se encaixar no modelo de comparações, ele escapa do limite inferior e alcança tempo linear. Assim, a escolha do algoritmo depende das garantias disponíveis sobre os dados de entrada.

## Algoritmos de ordenação

Os algoritmos de ordenação podem ser classificados segundo diversas características, e uma delas é a estabilidade. Um algoritmo de ordenação é estável quando preserva a ordem relativa de elementos com chaves iguais. Essa propriedade é relevante em situações em que os registros já possuem uma ordenação prévia por outro critério, pois a estabilidade garante que esse ordenamento anterior não seja destruído durante a nova ordenação. Entre os métodos elementares, o insertion sort merece destaque por seu comportamento em entradas parcialmente organizadas. O insertion sort é eficiente para vetores quase ordenados, pois, nesse caso, cada elemento precisa ser deslocado apenas por poucas posições até encontrar seu lugar definitivo. Assim, quanto mais próxima a entrada estiver da forma ordenada, menor será o trabalho realizado pelo algoritmo. Já o merge sort pertence à família dos algoritmos que empregam a estratégia de dividir para conquistar. O merge sort divide o vetor ao meio, ordena cada metade e intercala as duas, em tempo $O(n \log n)$. A divisão sucessiva reduz o problema a instâncias cada vez menores, e a intercalação combina as metades já ordenadas em um único vetor ordenado. O custo $O(n \log n)$ decorre do fato de que o vetor é dividido em $O(\log n)$ níveis e, em cada nível, a intercalação realiza trabalho proporcional a $n$. Ao comparar esses algoritmos, percebe-se que cada um possui um cenário em que se destaca. O insertion sort é uma escolha natural quando se sabe que o vetor está quase ordenado, enquanto o merge sort oferece a garantia de desempenho $O(n \log n)$ independentemente da disposição inicial dos elementos. Além disso, o conceito de estabilidade permite avaliar se a ordem relativa de elementos com chaves iguais será mantida, o que constitui um critério importante na escolha do algoritmo mais adequado para uma dada aplicação.

## Algoritmos de ordenação

Entre os algoritmos de ordenação, o quicksort é um dos mais estudados, e seu desempenho costuma ser resumido por duas medidas de complexidade de tempo. A tabela a seguir organiza essas medidas.

| Medida de complexidade | Notação | Valor |
| --- | --- | --- |
| Tempo médio | $O(n \log n)$ | Crescimento proporcional a $n \log n$ |
| Pior caso | $O(n^2)$ | Crescimento proporcional a $n^2$ |

O tempo médio $O(n \log n)$ indica que, em situações típicas, o quicksort se comporta de maneira eficiente à medida que o tamanho da entrada $n$ aumenta. Já o pior caso $O(n^2)$ mostra que existe a possibilidade de o algoritmo apresentar um crescimento quadrático, bem mais desfavorável que o comportamento médio. Assim, ao analisar o quicksort, é importante considerar tanto o cenário médio quanto o pior caso, pois eles revelam comportamentos bastante distintos do mesmo algoritmo.
