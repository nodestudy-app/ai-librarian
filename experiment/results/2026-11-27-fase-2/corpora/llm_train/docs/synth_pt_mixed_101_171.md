## Grafos

Um grafo é uma estrutura matemática fundamental para representar relações entre objetos. De modo geral, um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Podemos organizar esses dois componentes da seguinte forma:

| Componente | Descrição |
|---|---|
| Vértices | Conjunto de objetos que formam a estrutura do grafo |
| Arestas | Conjunto de ligações entre pares de vértices |

Cada aresta estabelece uma conexão entre dois vértices, de modo que o conjunto de arestas pode ser visto como um subconjunto dos pares formados a partir dos vértices. Se denotarmos o conjunto de vértices por $V$ e o conjunto de arestas por $E$, um grafo fica caracterizado por esses dois conjuntos, com $E$ contendo ligações entre elementos de $V$. Assim, a ideia central é simples: os vértices representam os objetos e as arestas indicam quais pares de vértices estão ligados entre si.

## Grafos

Grafos são estruturas formadas por vértices conectados por arestas, e algumas de suas propriedades fundamentais aparecem com frequência em algoritmos e em problemas de modelagem. Nesta seção, destacamos três resultados essenciais que todo estudante deve conhecer.

- A busca em largura encontra o caminho com menos arestas em um grafo não ponderado.
- Em qualquer grafo, a soma dos graus dos vértices é o dobro do número de arestas.
- Um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar.

O primeiro ponto diz respeito a percursos: quando todas as arestas têm o mesmo peso, ou seja, quando o grafo não é ponderado, o algoritmo de busca em largura explora os vértices por camadas de distância e, por isso, encontra o caminho com menos arestas entre dois vértices. Isso torna essa técnica a escolha natural para problemas de caminho mínimo nesse tipo de grafo. O segundo ponto é uma relação de contagem muito útil. Se $d(v)$ denota o grau de um vértice $v$, então, em qualquer grafo, vale $\sum_{v} d(v) = 2|E|$, em que $|E|$ é o número de arestas. Em palavras, a soma dos graus dos vértices é o dobro do número de arestas, pois cada aresta contribui exatamente para o grau de seus dois extremos. O terceiro ponto caracteriza uma classe importante de grafos: um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar. Assim, para decidir se um grafo é bipartido, basta verificar a existência de ciclos de comprimento ímpar; a ausência deles garante a bipartição, e a presença de qualquer um deles a impede. Esses três resultados se complementam: um guia a escolha de algoritmo de caminhos, outro fornece uma identidade de contagem e o terceiro oferece uma caracterização estrutural.

## Grafos

Grafos são estruturas fundamentais para modelar relações entre objetos, e dois resultados clássicos sobre eles aparecem com frequência no estudo de algoritmos e de estruturas combinatórias.

- O algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos.
- Uma árvore com $n$ vértices tem exatamente $n - 1$ arestas.

O primeiro ponto diz respeito a um dos algoritmos mais conhecidos da teoria dos grafos. Ele resolve o problema dos caminhos mínimos a partir de uma origem, mas sua validade depende de uma condição essencial: os pesos das arestas devem ser não negativos. Quando essa condição é satisfeita, o algoritmo encontra caminhos mínimos de maneira correta. O segundo ponto é uma propriedade básica das árvores, que são grafos conexos sem ciclos. Se uma árvore possui $n$ vértices, então ela possui exatamente $n - 1$ arestas. Essa contagem é útil em diversas situações práticas, pois permite verificar rapidamente se uma estrutura com $n$ vértices pode ser uma árvore apenas observando seu número de arestas. Observe que os dois fatos se complementam no estudo de grafos ponderados: enquanto a contagem de arestas caracteriza a estrutura de uma árvore, o algoritmo de Dijkstra opera sobre grafos gerais, desde que os pesos respeitem a restrição de não negatividade.

## Grafos

Um grafo bipartido é aquele cujos vértices se dividem em dois grupos sem arestas internas a um grupo. Em outras palavras, toda aresta de um grafo bipartido liga um vértice de um grupo a um vértice do outro grupo, nunca dois vértices do mesmo grupo. Já um grafo tem um circuito euleriano quando é conexo e todos os vértices têm grau par. Podemos destacar os dois conceitos centrais desta seção:

- um grafo bipartido é aquele cujos vértices se dividem em dois grupos sem arestas internas a um grupo;
- um grafo tem um circuito euleriano quando é conexo e todos os vértices têm grau par.

As duas condições do circuito euleriano se complementam: a conexidade garante que é possível alcançar todas as arestas a partir de qualquer ponto, enquanto a paridade dos graus assegura que, sempre que se chega a um vértice por uma aresta, existe outra aresta pela qual se pode sair. Sem conexidade, o passeio não cobriria todo o grafo, e sem graus pares, algum vértice se tornaria um beco sem saída no meio do percurso. Ao estudar grafos, portanto, vale observar tanto a forma como os vértices se organizam em grupos, como no caso bipartido, quanto as propriedades de conexidade e de grau que determinam a existência de circuitos eulerianos.
