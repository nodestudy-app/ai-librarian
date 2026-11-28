## Juros compostos

Os juros compostos caracterizam-se pela incorporação dos juros ao capital a cada período, de modo que, no período seguinte, os juros incidem sobre um valor maior. Uma forma de descrever esse crescimento é por meio da capitalização contínua, na qual o montante é dado pelo capital multiplicado por $e$ elevado à taxa vezes o tempo, ou seja, $M = C \cdot e^{i \cdot t}$, em que $C$ é o capital, $i$ é a taxa e $t$ é o tempo. Essa expressão mostra que o montante cresce de maneira exponencial com o tempo, refletindo o efeito da capitalização sucessiva dos juros. É justamente esse efeito que diferencia os juros compostos dos juros simples. De fato, para o mesmo prazo maior que um período e a mesma taxa, os juros compostos rendem mais que os juros simples. Isso ocorre porque, nos juros simples, os juros são calculados sempre sobre o capital inicial, enquanto nos juros compostos cada período considera o valor acumulado até então, gerando juros sobre juros. Assim, quanto maior o prazo, mais significativa se torna a diferença entre as duas modalidades de capitalização, o que torna o regime composto especialmente relevante em operações de longo prazo.

## Complexidade de algoritmos

A análise de complexidade busca quantificar quanto tempo um algoritmo leva em função do tamanho $n$ da entrada. Dois exemplos clássicos ilustram bem esse tipo de raciocínio. Considere primeiro a busca binária em um vetor ordenado. A cada passo, o algoritmo compara o elemento procurado com o do meio e descarta metade do vetor, de modo que o tamanho do intervalo de busca segue a recorrência

$$
T(n) = T(n/2) + 1.
$$

Resolvendo essa recorrência, obtemos

$$
T(n) = O(\log n),
$$

pois o número de vezes que $n$ pode ser dividido por $2$ até chegar a $1$ é $\log_2 n$. Assim, a busca binária em um vetor ordenado leva tempo $O(\log n)$. Considere agora dois laços aninhados sobre $n$ elementos. O laço externo executa $n$ vezes e, para cada iteração dele, o laço interno também executa $n$ vezes. O número total de operações do corpo interno é, portanto,

$$
n \times n = n^2,
$$

o que significa que dois laços aninhados sobre $n$ elementos levam tempo $O(n^2)$. Esses dois resultados mostram como a estrutura do algoritmo, divisão sucessiva do problema ou repetição dupla, determina diretamente sua ordem de complexidade.

## Custos de produção

O estudo dos custos de produção envolve conceitos fundamentais para a análise econômica das empresas. Um desses conceitos é o custo médio, que corresponde ao custo total dividido pela quantidade produzida, ou seja, $CT_{meio} = \frac{CT}{Q}$, em que $CT$ representa o custo total e $Q$ a quantidade produzida. Esse indicador permite avaliar quanto, em média, a empresa gasta para produzir cada unidade do bem. Ao relacionar o custo total com o volume de produção, o custo médio oferece uma medida útil para comparações entre diferentes níveis de atividade produtiva. Outro aspecto importante diz respeito à distinção entre curto e longo prazo. No longo prazo, todos os custos são variáveis, pois a empresa tem tempo suficiente para ajustar todos os seus fatores de produção. Isso significa que, nesse horizonte, não existem custos fixos, já que nenhum insumo permanece imutável diante de mudanças na quantidade produzida. Essa característica do longo prazo contrasta com situações em que alguns custos não podem ser imediatamente alterados. Compreender que a flexibilidade dos custos aumenta com o horizonte de tempo é essencial para a análise das decisões da firma, e o custo médio, definido como a razão entre o custo total e a quantidade produzida, permanece como instrumento central dessa análise.

## Complexidade de algoritmos

A noção de complexidade de algoritmos permite comparar o custo de operações básicas em termos do tamanho da entrada. A tabela a seguir resume o caso fundamental de percorrer uma lista.

| Operação | Tamanho da entrada | Custo de tempo |
| --- | --- | --- |
| Percorrer uma lista uma vez | $n$ elementos | $O(n)$ |
| Percorrer uma lista uma vez | lista qualquer | proporcional ao número de elementos |

Percorrer uma lista de $n$ elementos uma vez leva tempo $O(n)$, ou seja, o tempo cresce de maneira proporcional ao número de elementos visitados. Isso significa que, ao dobrar o tamanho da lista, o custo da travessia também dobra, mantendo a mesma ordem de grandeza. Essa medida serve de referência para avaliar algoritmos que examinam cada elemento de uma lista exatamente uma vez.
