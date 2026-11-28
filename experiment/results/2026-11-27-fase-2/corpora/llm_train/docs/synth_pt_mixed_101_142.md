## Grafos

Um grafo pode ser classificado de acordo com a estrutura de seus vértices e arestas, e duas noções importantes nesse contexto são a bipartição e a existência de circuitos eulerianos. A tabela a seguir resume essas duas noções.

| Conceito | Definição |
| --- | --- |
| Grafo bipartido | Aquele cujos vértices se dividem em dois grupos sem arestas internas a um grupo. |
| Circuito euleriano | Existe quando o grafo é conexo e todos os vértices têm grau par. |

No caso de um grafo bipartido, a condição fundamental é que todo vértice pertença a um de dois grupos, de modo que nenhuma aresta ligue dois vértices do mesmo grupo. Já a noção de circuito euleriano combina duas exigências sobre o grafo: a conexidade e a paridade dos graus. Assim, um grafo possui um circuito euleriano quando é conexo e todos os seus vértices têm grau par, ou seja, quando cada vértice incide em um número par de arestas. Observe que as duas noções são independentes entre si: a primeira diz respeito a como os vértices se organizam em grupos, enquanto a segunda estabelece uma condição sobre a conexidade e os graus dos vértices.

## Leis de Newton

As Leis de Newton permitem relacionar as forças que atuam sobre um corpo com o seu movimento. Um exemplo importante é a força gravitacional, que chamamos de peso. O peso de um corpo é sua massa vezes a aceleração da gravidade local, o que se escreve como

$$P = m \, g,$$

em que $m$ é a massa do corpo e $g$ é a aceleração da gravidade no local considerado. Como $g$ pode variar de um ponto a outro, o peso de um mesmo corpo pode ser diferente em lugares distintos, embora sua massa permaneça a mesma. Outra força de grande interesse prático é o atrito, que surge quando há contato entre superfícies. No caso do atrito cinético, ou seja, quando o corpo já está em movimento, a intensidade da força de atrito é proporcional à força que comprime as superfícies uma contra a outra. A força de atrito cinético é o coeficiente de atrito vezes a força normal, isto é,

$$f_{at} = \mu \, N,$$

onde $\mu$ é o coeficiente de atrito cinético e $N$ é a força normal. Assim, conhecendo a massa, a gravidade local e o coeficiente de atrito, podemos determinar tanto o peso quanto a força de atrito que atuam sobre o corpo.

## Séries numéricas

Para motivar o estudo das séries numéricas, considere uma sequência de termos $a_1, a_2, a_3, \ldots$ e as somas parciais construídas a partir dela. A soma parcial de ordem $n$ é definida por

$$s_n = a_1 + a_2 + \cdots + a_n = \sum_{k=1}^{n} a_k.$$

O critério fundamental para decidir se uma série converge consiste em examinar o comportamento dessas somas parciais. Uma série converge quando a sequência de suas somas parciais tem limite finito, ou seja, quando existe um número real $s$ tal que

$$\lim_{n \to \infty} s_n = s.$$

Nesse caso, dizemos que $s$ é a soma da série. Esse critério é bastante geral e se aplica a qualquer série, inclusive àquelas cujos termos alternam de sinal. Um exemplo importante é a série harmônica alternada, cujos termos são os da série harmônica com sinais alternados. A série harmônica alternada converge, embora não convirja absolutamente. Isso significa que suas somas parciais se aproximam de um limite finito, mas a série obtida tomando-se os valores absolutos dos termos não apresenta o mesmo comportamento. Assim, a convergência simples e a convergência absoluta são situações distintas, e o critério das somas parciais permite reconhecer a primeira delas.

## Grafos

Um grafo é formado por vértices conectados por arestas, e uma pergunta natural é como o grau dos vértices se relaciona com a quantidade de arestas. Para obter essa relação, percorremos todos os vértices do grafo e somamos os seus graus. Ao somar os graus dessa forma, cada aresta é contada exatamente duas vezes, pois cada aresta incide em dois vértices, contribuindo uma vez para o grau de cada um deles. Logo, se o grafo tem $n$ vértices de graus $d(v_1), d(v_2), \ldots, d(v_n)$ e $m$ arestas, vale

$$\sum_{i=1}^{n} d(v_i) = 2m.$$

Em palavras, em qualquer grafo, a soma dos graus dos vértices é o dobro do número de arestas. Essa relação é útil em diversos contextos, inclusive quando estudamos algoritmos de percurso em grafos. Um exemplo importante é a busca em largura, que explora o grafo camada por camada a partir de um vértice inicial. Esse modo de exploração garante que a busca em largura encontra o caminho com menos arestas em um grafo não ponderado, já que as camadas mais próximas do vértice inicial são visitadas antes das camadas mais distantes.
