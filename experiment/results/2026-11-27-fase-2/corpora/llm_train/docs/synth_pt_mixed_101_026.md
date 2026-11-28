## Grafos

Um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. O grau de um vértice é o número de arestas incidentes a ele. Para entender a relação entre os graus e as arestas, observe que, ao percorrer todas as arestas e contar suas extremidades, cada aresta contribui exatamente com duas unidades: uma para cada vértice do par que ela liga. Assim, se somarmos os graus de todos os vértices, estaremos contando cada aresta duas vezes. Em notação, se $d(v)$ denota o grau do vértice $v$ e $m$ é o número de arestas, temos

$$\sum_{v \in V} d(v) = 2m.$$

Essa identidade mostra que, em qualquer grafo, a soma dos graus dos vértices é o dobro do número de arestas. A consequência imediata é que essa soma é sempre um número par, pois é o dobro de um inteiro. O argumento é simples: cada aresta liga um par de vértices e, portanto, aparece na contagem de grau de exatamente dois vértices, ou duas vezes no mesmo vértice no caso de laços. De qualquer forma, a contribuição total por aresta é sempre dois, o que fecha a contagem e justifica a fórmula acima.

## Genética mendeliana

A genética mendeliana estabelece padrões de herança que, em alguns casos, apresentam exceções importantes. Um desses casos envolve genes localizados no mesmo cromossomo: genes ligados tendem a ir juntos para os gametas e, por isso, não se distribuem independentemente, como prevê a segunda lei de Mendel. Essa ligação gênica rompe, portanto, a expectativa de segregação independente formulada por Mendel. Outro resultado fundamental da genética mendeliana diz respeito ao cruzamento entre dois indivíduos heterozigotos. No cruzamento de dois heterozigotos $Aa$, a proporção fenotípica esperada é 3 dominantes para 1 recessivo. A tabela a seguir organiza esses dois pontos centrais do conteúdo.

| Situação | O que ocorre | Consequência |
| --- | --- | --- |
| Genes ligados no mesmo cromossomo | Tendem a ir juntos para os gametas | Não se distribuem independentemente, contrariando a segunda lei de Mendel |
| Cruzamento de dois heterozigotos $Aa$ | Combinação dos alelos na prole | Proporção fenotípica esperada de 3 dominantes para 1 recessivo |

Perceba que os dois fatos tratam de aspectos distintos da herança: um deles limita o alcance da segunda lei de Mendel quando há ligação gênica, enquanto o outro descreve o resultado fenotípico esperado em um cruzamento entre heterozigotos. Dominar essa distinção é essencial para interpretar corretamente os padrões de herança estudados nesta seção.

## Grafos

Um grafo é uma estrutura natural para representar problemas de roteamento, e um dos algoritmos mais importantes para esse contexto é o de Dijkstra. A propriedade central que garante sua aplicabilidade está resumida na tabela a seguir.

| Algoritmo | Problema resolvido | Condição sobre os pesos |
| --- | --- | --- |
| Dijkstra | Encontrar caminhos mínimos | Os pesos do grafo devem ser não negativos |
| Dijkstra | Encontrar caminhos mínimos | Não admite pesos negativos |

Em outras palavras, o algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos, isto é, quando cada aresta $(u, v)$ possui um custo $w(u, v) \geq 0$. Essa restrição é essencial: se algum peso fosse negativo, a condição de aplicação do algoritmo deixaria de valer. Assim, ao modelar um problema com custos como distâncias ou tempos, que naturalmente são não negativos, o algoritmo de Dijkstra é uma escolha adequada para obter os caminhos mínimos desejados.

## Probabilidade condicional

A probabilidade condicional permite atualizar a chance de um evento quando sabemos que outro evento ocorreu. A probabilidade de $A$ dado $B$ é $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$, definida quando $P(B) > 0$. Essa fórmula mostra que a informação de que $B$ aconteceu restringe o espaço de resultados e exige que $A$ e $B$ ocorram simultaneamente para que $A$ tenha chance positiva. A tabela a seguir organiza esses dois fatos centrais.

| Conceito | Enunciado | Condição de validade |
|---|---|---|
| Probabilidade condicional | $P(A \mid B) = \dfrac{P(A \cap B)}{P(B)}$ | $P(B) > 0$ |
| Independência e exclusão mútua | Eventos mutuamente exclusivos com probabilidade positiva nunca são independentes | Eventos com probabilidade positiva |

Note que a fórmula condicional exige $P(B) > 0$, pois a divisão por zero não é definida. Já a relação entre exclusão mútua e independência é consequência direta dessa mesma fórmula: se $A$ e $B$ são mutuamente exclusivos, então $P(A \cap B) = 0$, e a divisão por um $P(B)$ positivo resulta em $P(A \mid B) = 0$, o que impede a independência quando ambos têm probabilidade positiva.
