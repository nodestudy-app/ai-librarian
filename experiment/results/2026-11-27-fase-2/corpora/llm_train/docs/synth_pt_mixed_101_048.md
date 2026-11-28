## Grafos

A busca em largura encontra o caminho com menos arestas em um grafo não ponderado. Já o algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos. Esses dois resultados mostram como a escolha do algoritmo depende da estrutura de pesos do grafo em questão. A tabela a seguir organiza esses fatos.

| Algoritmo | Tipo de grafo | O que garante |
| --- | --- | --- |
| Busca em largura | Grafo não ponderado | Encontra o caminho com menos arestas |
| Dijkstra | Grafo com pesos não negativos | Encontra caminhos mínimos |

Observe que, em um grafo não ponderado, cada aresta tem o mesmo peso, de modo que minimizar o número de arestas equivale a minimizar o custo total do caminho. Por isso, a busca em largura encontra o caminho com menos arestas em um grafo não ponderado, e esse caminho é também um caminho mínimo no sentido dos pesos. Quando os pesos das arestas podem variar, a busca em largura não é mais suficiente, e o algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos, desde que nenhum peso seja negativo. Além das questões de caminhos mínimos, os grafos também possuem propriedades estruturais importantes. Um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar. Essa caracterização fornece um critério claro: para verificar se um grafo é bipartido, basta examinar seus ciclos e verificar se algum deles tem comprimento ímpar. Se todos os ciclos tiverem comprimento par, o grafo é bipartido; se existir um ciclo de comprimento ímpar, o grafo não é bipartido.

## Oferta e demanda

A oferta e a demanda interagem no mercado para determinar o preço de equilíbrio, aquele em que a quantidade ofertada coincide com a quantidade demandada. Quando o governo intervém fixando um preço mínimo acima desse nível de equilíbrio, o resultado é o surgimento de um excedente no mercado. Isso ocorre porque, ao preço mínimo estabelecido, a quantidade ofertada passa a ser maior do que a quantidade demandada, e a diferença entre elas constitui justamente o excedente. Esse tipo de intervenção, portanto, impede que o mercado alcance naturalmente o ponto de equilíbrio, deixando vendedores dispostos a ofertar mais do que os compradores estão dispostos a adquirir ao preço fixado.

## Grafos

Um grafo é uma estrutura matemática fundamental para representar relações entre objetos. De modo geral, um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Podemos destacar os dois componentes essenciais dessa definição:

- O conjunto de vértices, que podemos denotar por $V$, representando os objetos ou pontos da estrutura.
- O conjunto de arestas, que podemos denotar por $E$, em que cada aresta corresponde a um par de vértices de $V$, indicando que existe uma ligação entre eles.

Dessa forma, o grafo pode ser visto como o par $G = (V, E)$, reunindo esses dois conjuntos. Os vértices desempenham o papel de objetos, enquanto as arestas representam as conexões entre eles. Essa é a ideia central da definição: um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices, e todo o estudo dessa estrutura parte dessa composição básica.

## Espaços vetoriais

Para compreender os espaços vetoriais, é fundamental entender primeiro a noção de subespaço vetorial. Um subespaço vetorial precisa conter o vetor nulo e ser fechado para soma e para multiplicação por escalar. Isso significa que, ao tomarmos dois vetores quaisquer do subespaço e somá-los, o resultado deve permanecer no subespaço, e o mesmo vale quando multiplicamos um vetor do subespaço por um escalar qualquer. A presença do vetor nulo garante que o conjunto não seja vazio e que as operações tenham um elemento neutro dentro do próprio conjunto. Com esses critérios em mãos, podemos organizar os espaços vetoriais por meio da ideia de base. Uma base é um conjunto de vetores que gera todo o espaço e é linearmente independente. Todas as bases de um espaço vetorial de dimensão finita têm o mesmo número de elementos, chamado dimensão. Assim, a dimensão é uma característica intrínseca do espaço, e não depende da escolha particular da base que utilizamos para descrevê-lo. As transformações lineares conectam espaços vetoriais distintos, preservando as operações de soma e de multiplicação por escalar. O núcleo de uma transformação linear é o conjunto dos vetores levados ao vetor nulo. O núcleo é, portanto, formado por todos os vetores do domínio que a transformação "apaga", enviando-os para o vetor nulo do espaço de chegada. Esses três conceitos se complementam: os subespacos estruturam o espaço, as bases medem sua dimensão e o núcleo revela como uma transformação linear age sobre essa estrutura.
