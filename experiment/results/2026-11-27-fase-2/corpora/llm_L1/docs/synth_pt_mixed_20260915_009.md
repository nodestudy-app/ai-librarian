## Grafos

Um grafo é dito bipartido quando seus vértices podem ser divididos em dois conjuntos de modo que toda aresta ligue vértices de conjuntos diferentes. Uma caracterização fundamental desse tipo de grafo é a seguinte: um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar. Assim, para decidir se um grafo é bipartido, basta examinar seus ciclos: se todos tiverem comprimento par, o grafo é bipartido; se existir algum ciclo de comprimento ímpar, ele não é. Passemos agora a uma relação básica entre vértices e arestas. Em qualquer grafo, a soma dos graus dos vértices é o dobro do número de arestas. A justificativa é simples: cada aresta incide em exatamente dois vértices, e, ao percorrer todas as arestas contando as incidências, cada aresta é contada duas vezes. Em símbolos, se $V$ é o conjunto de vértices, $E$ o conjunto de arestas e $d(v)$ o grau do vértice $v$, vale

$$\sum_{v \in V} d(v) = 2\,|E|.$$

Essa identidade é muito útil em verificações rápidas: por exemplo, a soma dos graus é sempre um número par, pois é o dobro do número de arestas.

## Grafos

Um grafo é chamado de bipartido quando seus vértices podem ser divididos em dois grupos distintos, de modo que toda aresta do grafo liga vértices de grupos diferentes. Em outras palavras, não existem arestas internas a um grupo, isto é, arestas cujos dois extremos pertencem ao mesmo conjunto de vértices. Os pontos essenciais dessa definição são:

- Os vértices se dividem em dois grupos.
- Toda aresta conecta vértices de grupos diferentes.
- Não há arestas internas a um grupo.

Podemos denotar os dois grupos por $A$ e $B$, e então cada aresta tem a forma $\{u, v\}$ com $u \in A$ e $v \in B$. Essa divisão em dois grupos é a característica que dá nome ao grafo bipartido, pois os vértices ficam organizados em duas partes sem conexões dentro de cada parte.

## Grafos

Grafos são estruturas fundamentais para modelar relações entre objetos, e dois resultados clássicos sobre eles aparecem com frequência no estudo de algoritmos e de estruturas combinatórias.

- O algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos.
- Uma árvore com $n$ vértices tem exatamente $n - 1$ arestas.

O primeiro desses pontos diz respeito a um dos algoritmos mais conhecidos da teoria dos grafos. Vale destacar que a restrição aos pesos não negativos é essencial para a validade do método: é sob essa condição que o algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos. Quando os pesos satisfazem essa hipótese, o algoritmo produz as distâncias mínimas a partir de uma origem escolhida. O segundo ponto é uma propriedade estrutural das árvores, que são grafos conexos sem ciclos. Se denotarmos por $n$ o número de vértices, uma árvore com $n$ vértices tem exatamente $n - 1$ arestas. Essa contagem aparece em diversas situações práticas, como na análise de estruturas de dados hierárquicas e na verificação de propriedades de redes. Observe que os dois fatos se complementam em contextos de otimização: enquanto um fornece um método para calcular caminhos de custo mínimo, o outro descreve uma relação exata entre vértices e arestas em um tipo particular de grafo.

## Grafos

Um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Podemos denotar um grafo por $G = (V, E)$, em que $V$ é o conjunto de vértices e $E$ é o conjunto de arestas, de modo que cada aresta liga um par de vértices. A partir dessa estrutura, é possível estudar propriedades importantes dos grafos. Uma delas diz respeito à existência de circuitos eulerianos. Um grafo tem um circuito euleriano quando é conexo e todos os vértices têm grau par. O grau de um vértice $v$ é o número de arestas incidentes a ele, e a soma dos graus de todos os vértices pode ser escrita como

$$\sum_{v \in V} \deg(v) = 2|E|,$$

pois cada aresta contribui com uma unidade para o grau de cada um de seus dois extremos. Essa relação entre graus e arestas ajuda a compreender por que a condição de todos os vértices terem grau par aparece na caracterização do circuito euleriano, junto com a exigência de que o grafo seja conexo. Outro aspecto fundamental do estudo de grafos é a navegação por seus vértices e arestas, o que é feito por meio de algoritmos de busca. Entre eles, a busca em largura encontra o caminho com menos arestas em um grafo não ponderado. Assim, os três conceitos se conectam: o grafo fornece a estrutura de vértices e arestas, a análise dos graus permite reconhecer quando existe um circuito euleriano, e a busca em largura permite determinar caminhos com o menor número de arestas quando as arestas não possuem pesos.
