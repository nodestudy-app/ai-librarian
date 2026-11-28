## Política monetária

A política monetária afeta a inflação com defasagens de vários meses, o que significa que os efeitos de uma decisão presente sobre os preços só se manifestam no futuro. Essa defasagem ocorre porque as mudanças na taxa de juros precisam percorrer a economia antes de atingir a demanda agregada e, por fim, os preços. Um dos canais de transição passa pela oferta de moeda, que depende do comportamento dos bancos e do depósito compulsório. Para entender esse canal, considere o multiplicador monetário $m$, definido em função da razão depósito/compulsório $c$ e da razão moeda em poder do público/depósitos $r$:

$$m = \frac{1 + r}{c + r}$$

Aumentar o depósito compulsório reduz o multiplicador monetário, pois elevar $c$ diminui o valor de $m$ na expressão acima. Com um multiplicador menor, a mesma base monetária sustenta uma quantidade menor de moeda em circulação, o que restringe o crédito e a liquidez da economia. É justamente por esse mecanismo que o compulsório funciona como instrumento de contração monetária quando a autoridade deseja conter pressões inflacionárias. Há, porém, uma situação em que esse instrumental convencional se esgota. Na armadilha da liquidez, com juros perto de zero, a política monetária convencional perde força. Nesse cenário, reduzir ainda mais a taxa de juros não é possível, e o público está disposto a reter qualquer quantidade adicional de moeda sem que isso estimule gastos. Assim, mesmo que a base monetária se expanda, o multiplicador e a demanda não respondem como no caso normal. Em consequência, a defasagem habitual de vários meses entre a ação monetária e a inflação se torna ainda mais difícil de administrar, pois os instrumentos tradicionais não conseguem imprimir o estímulo desejado.

## Algoritmos de ordenação

Entre os algoritmos de ordenação, vale destacar o comportamento do insertion sort em situações práticas. O insertion sort é eficiente para vetores quase ordenados, pois nesse cenário o deslocamento de elementos é reduzido e o custo do algoritmo se aproxima de um crescimento linear em $n$. Já ao comparar merge sort e quicksort, um critério importante é a estabilidade. O merge sort é estável, enquanto a versão usual do quicksort não é. Isso significa que, quando a ordem relativa de elementos com chaves iguais precisa ser preservada, o merge sort atende a esse requisito e a versão usual do quicksort não atende. A tabela a seguir resume esses pontos.

| Algoritmo | Característica destacada |
| --- | --- |
| Insertion sort | É eficiente para vetores quase ordenados |
| Merge sort | É estável |
| Quicksort (versão usual) | Não é estável |

Em resumo, a escolha do algoritmo depende do contexto. Se o vetor de entrada tende a estar quase ordenado, o insertion sort é uma opção eficiente. Se a estabilidade é exigida, o merge sort é preferível à versão usual do quicksort, que não garante essa propriedade.

## Determinante

O determinante é um número associado a uma matriz quadrada, e nesta seção estudaremos o caso mais simples, o das matrizes de ordem 2. Considere uma matriz 2×2 cuja primeira linha é formada pelos elementos $a$ e $b$, e cuja segunda linha é formada pelos elementos $c$ e $d$. O determinante dessa matriz é obtido por meio de um cálculo direto: multiplica-se o elemento $a$ da primeira linha e primeira coluna pelo elemento $d$ da segunda linha e segunda coluna, e desse produto subtrai-se o produto do elemento $b$ da primeira linha e segunda coluna pelo elemento $c$ da segunda linha e primeira coluna. Em símbolos, o determinante da matriz com linhas $(a, b)$ e $(c, d)$ é $ad - bc$. Observe que a expressão $ad - bc$ combina os quatro elementos da matriz em um único número, o que torna o determinante uma ferramenta útil para resumir informações sobre a matriz em questão.

## Teste de hipóteses

O teste de hipóteses é uma ferramenta estatística que permite avaliar afirmações sobre parâmetros de uma população a partir de dados amostrais. Nesse contexto, é fundamental compreender o significado da decisão tomada ao final do procedimento, como resume a tabela a seguir.

| Decisão | Interpretação correta |
|---------|----------------------|
| Rejeitar $H_0$ | Conclui-se que há evidência amostral contra a hipótese nula |
| Não rejeitar $H_0$ | Não se prova que $H_0$ é verdadeira |

A linha final da tabela destaca um ponto essencial: não rejeitar a hipótese nula não prova que ela é verdadeira. Isso ocorre porque a ausência de evidência contrária em uma amostra não equivale à demonstração de que a hipótese nula descreve corretamente a realidade populacional. Portanto, ao interpretar resultados, o estudante deve evitar afirmar que a hipótese nula foi aceita ou confirmada, pois a decisão de não rejeitar apenas indica que os dados não forneceram suporte suficiente contra ela.
