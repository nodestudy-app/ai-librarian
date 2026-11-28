## Grafos

Um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Formalmente, podemos escrever um grafo como $G = (V, E)$, em que $V$ é o conjunto de vértices e $E$ é o conjunto de arestas, de modo que cada aresta é um par de vértices. Quando as arestas possuem pesos, é natural perguntar qual é o caminho de custo mínimo entre dois vértices. Se um caminho é uma sequência de arestas que liga um vértice de origem a um vértice de destino, o custo desse caminho é a soma dos pesos de suas arestas:

$$c(p) = \sum_{i=1}^{k} w(e_i),$$

em que $e_1, e_2, \ldots, e_k$ são as arestas do caminho $p$ e $w(e_i)$ é o peso da aresta $e_i$. O algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos. A restrição de não negatividade é essencial para o funcionamento do algoritmo, pois garante que, ao fixar a menor estimativa de distância ainda não processada, essa estimativa já corresponde à distância mínima definitiva. Assim, o algoritmo constrói progressivamente os caminhos mínimos a partir da origem, atualizando as estimativas dos vértices adjacentes conforme encontra caminhos de custo menor.

## Determinante

O determinante é um valor numérico associado a uma matriz quadrada, e uma de suas características fundamentais envolve a relação entre uma matriz e sua transposta. A propriedade central desta seção pode ser resumida na tabela a seguir.

| Matriz | Transposta | Relação entre os determinantes |
| --- | --- | --- |
| $A$ | $A^T$ | $\det(A) = \det(A^T)$ |
| $B$ | $B^T$ | $\det(B) = \det(B^T)$ |

Em outras palavras, o determinante de uma matriz é igual ao determinante de sua transposta. Isso significa que, se tomarmos uma matriz qualquer e trocarmos suas linhas por colunas, o valor do determinante permanece o mesmo. Essa igualdade vale para qualquer matriz quadrada, de modo que podemos escolher a forma mais conveniente para realizar os cálculos, sem alterar o resultado obtido.

## Ácidos e bases

O conceito de ácido e base pode ser compreendido pela teoria de Brønsted-Lowry, segundo a qual um ácido é um doador de prótons e uma base é um receptor de prótons. Nessa perspectiva, uma reação ácido-base consiste na transferência de um próton de uma espécie para outra. O ácido cede o próton, enquanto a base o recebe, estabelecendo-se assim um par conjugado ácido-base. A acidez de uma solução é medida pelo pH, definido em termos da atividade dos íons hidrônio. Para uma solução neutra a 25 °C, temos

$$\mathrm{pH} = 7$$

pois, nessa temperatura, as concentrações de íons hidrônio e de íons hidroxila são iguais. Valores de pH menores que 7 indicam caráter ácido, enquanto valores maiores que 7 indicam caráter básico. Um aspecto importante do equilíbrio ácido-base em soluções é a resistência a mudanças de pH. Uma solução tampão resiste a variações de pH quando se adiciona um pouco de ácido ou de base. Isso ocorre porque o tampão contém espécies capazes de consumir tanto os prótons adicionados quanto as bases introduzidas no meio. Podemos ilustrar esse comportamento com um tampão formado por um ácido fraco e sua base conjugada. Quando se adiciona uma pequena quantidade de ácido, a base conjugada presente reage com ele; quando se adiciona uma pequena quantidade de base, o ácido fraco reage com ela. Em ambos os casos, o pH sofre apenas uma alteração muito pequena. Assim, a teoria de Brønsted-Lowry fornece a linguagem para descrever as reações envolvidas, o pH permite quantificar a acidez do meio, e os tampões explicam como certas soluções mantêm seu pH praticamente constante frente a pequenas adições de ácido ou de base.

## Monopólio

O monopólio é a estrutura de mercado em que uma única firma é a ofertante do bem, o que lhe confere poder de mercado, isto é, a capacidade de fixar o preço acima do custo marginal. Para medir esse poder de mercado, utiliza-se o índice de Lerner, definido como o markup do preço sobre o custo marginal relativo ao preço. A derivação parte da condição de maximização de lucro da firma, que iguala a receita marginal ao custo marginal: $RMg = CMg$. Como $RMg = P(1 - 1/|\varepsilon|)$, com $\varepsilon$ a elasticidade-preço da demanda, segue que

$$P\left(1 - \frac{1}{|\varepsilon|}\right) = CMg.$$

Reorganizando os termos, obtém-se

$$\frac{P - CMg}{P} = \frac{1}{|\varepsilon|}.$$

O lado esquerdo dessa expressão é exatamente o índice de Lerner, que mede o poder de mercado como $(P - CMg)/P$. Quanto menor a elasticidade da demanda, maior o índice, indicando maior poder de mercado da firma monopolista.
