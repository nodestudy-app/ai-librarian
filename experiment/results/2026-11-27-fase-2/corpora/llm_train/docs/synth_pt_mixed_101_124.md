## Integral definida

A integral definida de uma função $f$ entre $a$ e $b$ é definida como o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero.

$$\int_a^b f(x)\,dx = \lim_{\max \Delta x_i \to 0} \sum_{i=1}^{n} f(x_i^*)\,\Delta x_i$$

Essa definição por limite captura a ideia de aproximar a área sob o gráfico de $f$ por retângulos cada vez mais finos. Uma consequência natural dessa noção é a forma como a integral se comporta diante da divisão do intervalo de integração. A integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$, onde $b$ é um ponto intermediário do intervalo.

$$\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx$$

Esse fato expressa que o acúmulo da grandeza representada por $f$ sobre o intervalo $[a,c]$ pode ser obtido somando os acúmulos sobre as partes $[a,b]$ e $[b,c]$. Assim, a definição via somas de Riemann e a propriedade de aditividade do intervalo estão intimamente conectadas: ambas descrevem a integral como uma medida de acúmulo que se decompõe de maneira consistente.

## Grafos

Um grafo é formado por vértices conectados por arestas, e três resultados fundamentais sobre essas estruturas aparecem com frequência no estudo de algoritmos. O primeiro deles diz respeito a caminhos de custo mínimo. O algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos. Isso significa que, desde que nenhuma aresta tenha peso negativo, o método determina, a partir de uma origem, o caminho de menor custo total até cada um dos demais vértices. O segundo resultado envolve árvores, que são grafos conexos sem ciclos. Uma árvore com $n$ vértices tem exatamente $n - 1$ arestas. Essa contagem pode ser obtida por um argumento de construção: começando com um único vértice, cada novo vértice adicionado à árvore exige exatamente uma nova aresta para mantê-la conexa e sem ciclos. Assim, para $n$ vértices, o número de arestas adicionadas é

$$n - 1.$$

O terceiro resultado relaciona graus de vértices com arestas. O grau de um vértice é o número de arestas incidentes a ele. Em qualquer grafo, a soma dos graus dos vértices é o dobro do número de arestas. A justificativa é simples: ao percorrer todas as arestas e contar, para cada aresta, as suas duas extremidades, cada aresta contribui com exatamente duas unidades para a soma dos graus. Em notação, se $E$ é o conjunto de arestas e $d(v)$ o grau do vértice $v$, então

$$\sum_{v \in V} d(v) = 2 \, |E|.$$

Esses três resultados se complementam: o algoritmo de Dijkstra explora grafos ponderados em busca de caminhos mínimos, enquanto as duas propriedades combinatórias descrevem relações exatas entre vértices, arestas e graus, fornecendo ferramentas básicas de verificação em qualquer grafo.

## Termodinâmica

A termodinâmica é a área da física que estuda as trocas de energia entre sistemas e sua vizinhança. Seu princípio fundamental é a primeira lei da termodinâmica, que expressa a conservação da energia nos processos térmicos. De acordo com a primeira lei da termodinâmica, a variação da energia interna é o calor recebido menos o trabalho realizado pelo sistema. Em notação matemática, escrevemos $\Delta U = Q - W$, em que $\Delta U$ representa a variação da energia interna, $Q$ é o calor recebido e $W$ é o trabalho realizado pelo sistema. Essa relação mostra que a energia interna de um sistema pode aumentar quando ele recebe calor, mas diminui quando o sistema realiza trabalho sobre o ambiente. Assim, conhecer o calor trocado e o trabalho envolvido em um processo permite determinar como a energia interna do sistema se modificou ao longo dele.

## Integral definida

A integral definida permite calcular o valor médio de uma função em um intervalo, resumindo o comportamento de $f$ ao longo de $[a, b]$ em um único número. Os pontos essenciais são:

- O valor médio de $f$ em $[a, b]$ é a integral de $f$ nesse intervalo dividida por $b - a$.
- Em símbolos, esse valor é $\dfrac{1}{b-a}\displaystyle\int_a^b f(x)\,dx$, desde que $a \neq b$.

A divisão por $b - a$ faz o papel de média: a integral acumula os valores de $f$ no intervalo, e dividir pelo comprimento $b - a$ distribui esse acúmulo uniformemente. Assim, o valor médio representa o nível típico da função em $[a, b]$, conectando a integral definida à ideia intuitiva de média de um conjunto de valores.
