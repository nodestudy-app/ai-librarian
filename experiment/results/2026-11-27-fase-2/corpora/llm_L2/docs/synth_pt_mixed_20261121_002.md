## Integral definida

A integral definida é uma das ferramentas centrais do cálculo, permitindo calcular grandezas como áreas e acumulações ao longo de um intervalo. Para que esse recurso possa ser aplicado com segurança, é fundamental saber em que condições uma função pode de fato ser integrada. Nesse sentido, um resultado básico garante que toda função contínua em um intervalo fechado é integrável nesse intervalo. Isso significa que, se não houver descontinuidades no intervalo considerado, a integral definida da função existe, o que torna as funções contínuas um caso particularmente conveniente para o estudo e a aplicação da integração. Além das propriedades básicas da integral, existem técnicas que facilitam o cálculo de integrais quando a função a ser integrada tem uma estrutura mais elaborada. A mais importante delas é a integração por partes, que se baseia na regra do produto para derivadas. Essa técnica diz que a integral de $u\,dv$ é $uv$ menos a integral de $v\,du$. Em símbolos, temos $\int u\,dv = uv - \int v\,du$. A ideia é escolher convenientemente $u$ e $dv$ de modo que a nova integral $\int v\,du$ seja mais simples de calcular do que a original, transformando assim um problema difícil em outro mais acessível.

## Grafos

Um grafo é uma estrutura formada por vértices e arestas, e duas de suas propriedades fundamentais aparecem com frequência em problemas de contagem. Vale destacar os seguintes resultados:

- Em qualquer grafo, a soma dos graus dos vértices é o dobro do número de arestas, ou seja, $\sum_{v \in V} d(v) = 2|E|$.
- Uma árvore com $n$ vértices tem exatamente $n - 1$ arestas.

A primeira propriedade é conhecida como Lema do Aperto de Mão. Ela decorre do fato de que cada aresta incide em exatamente dois vértices, contribuindo com $1$ para o grau de cada um deles; assim, ao somar os graus, cada aresta é contada duas vezes. Uma consequência imediata é que a soma dos graus de qualquer grafo é sempre um número par. Já a segunda propriedade caracteriza o tamanho de uma árvore em função de sua quantidade de vértices. Se uma árvore possui $n$ vértices, basta aplicar a fórmula $n - 1$ para obter o número de arestas sem precisar contá-las uma a uma. Essa relação é muito útil em exercícios que pedem, por exemplo, o número de arestas de uma árvore a partir de seu número de vértices, ou o número de vértices a partir do número de arestas. Em conjunto, esses dois resultados permitem resolver rapidamente muitas questões envolvendo grafos e árvores.

## Integral definida

A integral definida de uma função $f$ entre $a$ e $b$ surge naturalmente quando buscamos medir grandezas acumuladas, como a área sob o gráfico da função. Para construir essa noção, partimos das somas de Riemann, que aproximam a grandeza desejada por meio de retângulos construídos sobre subintervalos do intervalo $[a, b]$.

- Quanto mais refinamos a partição do intervalo, tornando os subintervalos cada vez mais estreitos, mais precisa se torna a aproximação dada pela soma de Riemann.
- A integral definida de $f$ entre $a$ e $b$ é o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero.

Em outras palavras, quando a maior largura dos subintervalos tende a zero, o número de subintervalos cresce e os retângulos se ajustam cada vez melhor ao comportamento da função. É precisamente nesse limite que definimos a integral definida, denotada por $\int_a^b f(x)\,dx$.

## Grafos

Um grafo é uma estrutura matemática formada por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Essa definição simples permite modelar diversas situações em que há objetos e conexões entre eles. Para organizar os conceitos envolvidos, veja o quadro a seguir.

| Conceito | Descrição |
|---|---|
| Vértices | Conjunto de elementos que compõem o grafo |
| Arestas | Conjunto de ligações entre pares de vértices |
| Circuito euleriano | Circuito que existe quando o grafo é conexo e todos os vértices têm grau par |

Observe que a existência de um circuito euleriano depende de duas condições simultâneas. Primeiro, o grafo precisa ser conexo, ou seja, não pode estar separado em partes isoladas. Segundo, todos os vértices devem ter grau par, o que significa que o número de arestas incidentes a cada vértice é um número par. Quando essas duas condições são satisfeitas, dizemos que o grafo tem um circuito euleriano. Perceba como a estrutura básica do grafo, formada por vértices e arestas que ligam pares de vértices, é justamente o que permite calcular o grau de cada vértice e verificar as condições do circuito euleriano. Assim, os dois conceitos se conectam naturalmente no estudo de grafos.
