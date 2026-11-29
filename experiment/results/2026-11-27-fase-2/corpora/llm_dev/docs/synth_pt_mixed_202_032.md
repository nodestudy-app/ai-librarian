## Complexidade de algoritmos

A análise de complexidade de algoritmos busca estimar quanto tempo um algoritmo leva em função do tamanho da entrada. Uma situação fundamental é o percurso completo de uma lista com $n$ elementos, que leva tempo $O(n)$, pois cada elemento é visitado exatamente uma vez. A notação $O(n)$ é um exemplo de notação assintótica, que descreve o comportamento do tempo de execução quando o tamanho da entrada cresce. Nesse tipo de notação, constantes multiplicativas e termos de menor ordem são ignorados. Assim, se um algoritmo percorre a lista realizando um número de operações proporcional a $n$, o tempo é $O(n)$, independentemente de quantas operações são feitas por elemento. Essa simplificação é útil porque o interesse está na taxa de crescimento, e não nos detalhes de implementação. Termos de menor ordem, como os que poderiam aparecer somados a $n$, tornam-se irrelevantes para entradas grandes, e o mesmo vale para fatores constantes que multiplicam $n$. Dessa forma, percorrer uma lista de $n$ elementos uma vez é classificado como $O(n)$, e a notação assintótica, ao descartar constantes multiplicativas e termos de menor ordem, fornece uma descrição limpa desse custo.

## Séries numéricas

As séries numéricas são objetos centrais na análise, e um exemplo clássico de comportamento sutil é a série harmônica alternada, cujo termo geral é $(-1)^{n+1}/n$.

- A série harmônica alternada converge.
- Contudo, ela não converge absolutamente.

A convergência da série harmônica alternada pode ser compreendida observando que os termos alternados se compensam de modo a produzir um limite finito para a soma parcial. Já a convergência absoluta falharia se exigíssemos que a série dos valores absolutos, $\sum 1/n$, convergisse, o que não ocorre. Assim, a série harmônica alternada é um exemplo típico de série que converge, embora não convirja absolutamente, ilustrando a distinção entre convergência simples e convergência absoluta.

## Distribuição binomial

Considere uma variável aleatória $X$ com distribuição binomial, contando o número de sucessos em $n$ provas independentes, cada uma com probabilidade de sucesso $p$. A probabilidade de obtermos exatamente $k$ sucessos é dada por

$$P(X = k) = \binom{n}{k}\, p^k\, (1-p)^{\,n-k}, \qquad k = 0, 1, \dots, n.$$

Essa fórmula combina o número de maneiras de escolher quais $k$ provas serão sucessos, dado pelo coeficiente binomial $\binom{n}{k}$, com a probabilidade $p^k$ dos sucessos e a probabilidade $(1-p)^{\,n-k}$ dos fracassos. Para estudar a variância da binomial, usamos o fato de que $X$ é soma de $n$ provas de Bernoulli independentes, cada uma com variância $p(1-p)$, de modo que

$$\operatorname{Var}(X) = n\, p\, (1-p).$$

Podemos reescrever essa expressão como $n\left(\tfrac{1}{4} - \left(p - \tfrac{1}{2}\right)^2\right)$, completando o quadrado. Nessa forma, fica claro que a variância atinge seu valor máximo quando o termo ao quadrado se anula, isto é, quando $p = \tfrac{1}{2}$. Assim, a variância da binomial é máxima quando $p = 1/2$, e o valor máximo é $n/4$.

## Complexidade de algoritmos

A análise de algoritmos busca caracterizar o custo de execução à medida que o tamanho da entrada cresce. Para isso, utiliza-se a notação O grande, que descreve um limite superior assintótico para o crescimento do custo de um algoritmo. Em outras palavras, dizer que um algoritmo tem custo $O(f(n))$ significa que, para entradas suficientemente grandes, seu custo não cresce mais rápido do que a função $f(n)$. Além da notação, é preciso definir qual entrada está sendo considerada na análise. A complexidade de pior caso considera a entrada mais desfavorável de cada tamanho, ou seja, entre todas as entradas de um mesmo tamanho $n$, escolhe-se aquela que produz o maior custo. A tabela a seguir organiza esses dois conceitos.

| Conceito | O que caracteriza |
| --- | --- |
| Notação O grande | Descreve um limite superior assintótico para o crescimento do custo de um algoritmo. |
| Complexidade de pior caso | Considera a entrada mais desfavorável de cada tamanho. |

Os dois conceitos se complementam na prática. A notação O grande fornece a forma de expressar o crescimento do custo, enquanto a análise de pior caso define a entrada sobre a qual esse custo é medido. Assim, é comum combinar ambos, descrevendo o comportamento do algoritmo na entrada mais desfavorável de cada tamanho por meio de um limite superior assintótico.
