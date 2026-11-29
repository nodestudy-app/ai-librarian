## Grafos

Um grafo é dito euleriano quando possui um circuito euleriano, isto é, um passeio fechado que percorre todas as arestas exatamente uma vez. A existência desse circuito depende de duas condições que podem ser verificadas diretamente sobre a estrutura do grafo. A tabela a seguir resume as condições e a propriedade fundamental envolvidas.

| Condição / Propriedade | Enunciado |
| --- | --- |
| Existência de circuito euleriano | Um grafo tem um circuito euleriano quando é conexo e todos os vértices têm grau par. |
| Conectividade | O grafo deve ser conexo para que o circuito possa passar por todos os vértices. |
| Paridade dos graus | Todos os vértices devem ter grau par. |
| Soma dos graus | Em qualquer grafo, a soma dos graus dos vértices é o dobro do número de arestas, ou seja, $\sum_{v \in V} d(v) = 2|E|$. |

A condição de conexidade garante que não há partes isoladas do grafo, enquanto a paridade dos graus assegura que, sempre que o circuito chega a um vértice, existe uma aresta distinta pela qual ele pode sair. A relação entre a soma dos graus e o número de arestas complementa essa análise, pois cada aresta contribui com exatamente uma unidade para o grau de cada um de seus dois extremos, o que explica por que a soma total é sempre $2|E|$.

## Determinante

O determinante é uma função que associa a cada matriz quadrada um único número, e para matrizes $2 \times 2$ ele possui uma interpretação geométrica muito útil. Em módulo, o determinante de uma matriz $2 \times 2$ é a área do paralelogramo gerado por suas colunas. Isso significa que, ao tomar os dois vetores-coluna da matriz e montar o paralelogramo que eles determinam, o valor absoluto do determinante mede exatamente a área dessa figura. Assim, o determinante conecta diretamente uma noção algébrica a uma noção geométrica. Para calcular o determinante, existe uma fórmula simples em termos das entradas da matriz. O determinante de uma matriz $2 \times 2$ com linhas $(a, b)$ e $(c, d)$ é $ad - bc$. Ou seja, multiplica-se a entrada da primeira linha e primeira coluna pela entrada da segunda linha e segunda coluna, e subtrai-se o produto das outras duas entradas. A tabela a seguir resume essas duas informações.

| Aspecto | Descrição |
| --- | --- |
| Interpretação geométrica | Em módulo, o determinante é a área do paralelogramo gerado pelas colunas da matriz $2 \times 2$. |
| Fórmula de cálculo | Para a matriz com linhas $(a, b)$ e $(c, d)$, o determinante é $ad - bc$. |

Combinando as duas informações, percebe-se que a expressão $ad - bc$, calculada a partir das entradas, fornece um número cujo módulo corresponde à área daquele paralelogramo. Dessa forma, o cálculo algébrico e a leitura geométrica se complementam no estudo das matrizes $2 \times 2$.

## Política monetária

A política monetária utiliza instrumentos como o depósito compulsório para controlar a oferta de moeda. Para entender seu efeito, considere o multiplicador monetário $m$, dado por

$$m = \frac{1}{r},$$

em que $r$ é o coeficiente de depósitos compulsórios. Quando o banco central aumenta o depósito compulsório, o coeficiente $r$ se eleva. Como $r$ aparece no denominador da expressão, um aumento em $r$ faz com que o valor de $m$ diminua. Portanto, aumentar o depósito compulsório reduz o multiplicador monetário. Com um multiplicador menor, cada unidade de base monetária gera menos moeda em circulação, o que restringe a liquidez da economia. Esse mecanismo explica por que a elevação dos compulsórios é um instrumento de política monetária contracionista, enquanto sua redução amplia a capacidade de criação de moeda pelo sistema bancário.

## Grafos

Um grafo é uma estrutura matemática formada por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Essa noção simples permite modelar relações entre objetos, como conexões de redes ou dependências entre tarefas. Nesta seção, destacamos os seguintes pontos:

- Um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices.
- Um grafo bipartido é aquele cujos vértices se dividem em dois grupos sem arestas internas a um grupo.
- Um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar.

A definição de bipartição organiza os vértices em duas partes, de modo que toda aresta liga vértices de grupos distintos. Em outras palavras, um grafo bipartido é aquele cujos vértices se dividem em dois grupos sem arestas internas a um grupo, o que significa que nenhuma aresta tem seus dois extremos no mesmo grupo. Existe uma caracterização elegante dessa classe de grafos: um grafo é bipartido exatamente quando não tem ciclos de comprimento ímpar. Assim, para decidir se um grafo pode ter seus vértices separados em dois grupos sem arestas internas a um grupo, basta examinar seus ciclos. Se algum ciclo tiver comprimento ímpar, a bipartição é impossível; se todos os ciclos tiverem comprimento par, o grafo é bipartido. Essa equivalência conecta diretamente a definição estrutural, baseada na divisão dos vértices em dois grupos, a uma condição combinatória sobre os ciclos do grafo. Dominar essa relação é fundamental para reconhecer grafos bipartidos e compreender o comportamento de problemas que podem ser formulados sobre eles.
