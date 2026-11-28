## Complexidade de algoritmos

A análise de algoritmos busca caracterizar como o custo de execução cresce à medida que o tamanho da entrada aumenta. Para isso, utiliza-se a notação O grande, que descreve um limite superior assintótico para o crescimento do custo de um algoritmo. Em outras palavras, dizer que um algoritmo tem custo $O(f(n))$ significa que, a partir de algum ponto, seu custo não cresce mais rápido do que $f(n)$. Os pontos essenciais desta notação são:

- A notação $O$ fornece um limite superior assintótico, ou seja, uma cota válida quando o tamanho da entrada $n$ tende ao infinito.
- Constantes multiplicativas são ignoradas, de modo que, por exemplo, $3n^2$ e $n^2$ são tratados da mesma forma.
- Termos de menor ordem também são ignorados, de modo que, por exemplo, $n^2 + n + 5$ é tratado simplesmente como $n^2$.

Essas simplificações são justamente o que caracteriza a análise assintótica: ao descartar constantes multiplicativas e termos de menor ordem, concentra-se a atenção no comportamento do custo para entradas grandes, que é o que a notação O grande busca capturar. Assim, a notação oferece uma descrição do crescimento do custo sem se prender a detalhes que se tornam irrelevantes nesse regime.

## Complexidade de algoritmos

A análise de complexidade permite comparar o desempenho de algoritmos à medida que o tamanho da entrada cresce. Nesse contexto, a notação assintótica descreve o comportamento do tempo de execução para entradas grandes, e é com base nela que fazemos comparações entre algoritmos. Um exemplo clássico dessa comparação envolve um algoritmo com complexidade $O(n \log n)$ e outro com complexidade $O(n^2)$. Quando os tamanhos das entradas crescem, o algoritmo $O(n \log n)$ é assintoticamente mais rápido que o $O(n^2)$, pois sua função de custo cresce em um ritmo menor. Essa diferença de ritmo de crescimento é o que orienta a escolha de algoritmos mais eficientes para grandes volumes de dados. Além do ritmo de crescimento, é importante considerar qual entrada está sendo analisada. A complexidade de pior caso considera a entrada mais desfavorável de cada tamanho, ou seja, para cada valor de $n$, mede-se o custo do algoritmo sobre a entrada que o faz trabalhar mais. Essa medida oferece uma garantia de limite superior para o tempo de execução. A tabela a seguir organiza os conceitos apresentados.

| Conceito | O que afirma |
| --- | --- |
| Comparação assintótica | Um algoritmo $O(n \log n)$ é assintoticamente mais rápido que um $O(n^2)$. |
| Pior caso | A complexidade de pior caso considera a entrada mais desfavorável de cada tamanho. |
| Acesso a vetor | Acessar um elemento de um vetor pelo índice leva tempo constante, $O(1)$. |

Um caso particular útil é o acesso a elementos de um vetor. Acessar um elemento de um vetor pelo índice leva tempo constante, $O(1)$, independentemente do tamanho do vetor. Por isso, estruturas que permitem acesso direto por índice são muito eficientes para leituras desse tipo.

## Complexidade de algoritmos

A análise de complexidade permite comparar o custo de execução de algoritmos de forma assintótica. Dois exemplos clássicos ilustram bem essa ideia.

| Algoritmo | Estrutura | Complexidade |
| --- | --- | --- |
| Busca binária | Vetor ordenado | $O(\log n)$ |
| Laços aninhados | Dois laços sobre $n$ elementos | $O(n^2)$ |

A busca binária, quando aplicada a um vetor ordenado, leva tempo $O(\log n)$. Isso significa que o custo cresce de maneira logarítmica com o tamanho da entrada, o que torna esse algoritmo muito eficiente para grandes volumes de dados. Já a estrutura de dois laços aninhados sobre $n$ elementos leva tempo $O(n^2)$. Nesse caso, o custo cresce quadraticamente, pois cada elemento do laço externo é combinado com uma passagem completa do laço interno. A comparação entre $O(\log n)$ e $O(n^2)$ mostra a diferença drástica que a escolha do algoritmo e da estrutura de dados pode provocar no desempenho. Enquanto a busca binária explora a ordenação do vetor para reduzir o espaço de busca, a dupla iteração sobre os mesmos $n$ elementos multiplica o trabalho realizado. Por isso, a complexidade assintótica é uma ferramenta essencial para prever o comportamento de um algoritmo quando a entrada cresce.

## Complexidade de algoritmos

A notação $O(n)$ descreve o comportamento do tempo de execução de um algoritmo quando o tamanho da entrada cresce. No caso de percorrer uma lista de $n$ elementos uma vez, o tempo necessário é $O(n)$. A tabela a seguir organiza essa informação.

| Operação | Tamanho da entrada | Tempo |
| --- | --- | --- |
| Percorrer uma lista uma vez | $n$ elementos | $O(n)$ |
| Percorrer uma lista uma vez | lista qualquer | $O(n)$ |

Esse resultado indica que o tempo de execução cresce de forma proporcional ao número de elementos da lista. Assim, ao percorrer uma lista de $n$ elementos uma única vez, cada elemento é visitado, o que caracteriza o tempo $O(n)$.
