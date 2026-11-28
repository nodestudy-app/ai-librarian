## Autovalores e autovetores

Nesta seção, estudamos três relações fundamentais entre autovalores, determinante e invertibilidade de uma matriz quadrada $A$.

- Os autovalores de $A$ são as raízes do polinômio característico $\det(A - \lambda I)$.
- O produto dos autovalores de $A$, contados com multiplicidade, é igual ao seu determinante $\det(A)$.
- Zero é autovalor de $A$ exatamente quando $A$ não é invertível.

Comecemos pela definição prática de como encontrar os autovalores. Dada uma matriz quadrada $A$, formamos o polinômio característico $\det(A - \lambda I)$, no qual $I$ é a matriz identidade da mesma ordem e $\lambda$ é a variável. Os autovalores de $A$ são exatamente as raízes desse polinômio, isto é, os valores de $\lambda$ para os quais $\det(A - \lambda I) = 0$. O polinômio característico também revela uma conexão importante com o determinante. Se $A$ é uma matriz de ordem $n$, seu polinômio característico tem grau $n$, e suas $n$ raízes, contadas com multiplicidade, são os autovalores de $A$. O produto dessas raízes, contadas com multiplicidade, é igual ao determinante da matriz: $\det(A) = \lambda_1 \lambda_2 \cdots \lambda_n$. Essa relação nos dá um critério imediato de invertibilidade. De fato, uma matriz é invertível precisamente quando seu determinante é diferente de zero. Como o determinante é o produto dos autovalores, ele é nulo exatamente quando algum autovalor é nulo. Portanto, zero é autovalor de $A$ exatamente quando $A$ não é invertível: se $A$ é invertível, então $0$ não é raiz do polinômio característico, e se $A$ não é invertível, então $0$ é uma de suas raízes.

## Autovalores e autovetores

Seja $A$ uma matriz quadrada. Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, e esse escalar é chamado de autovalor de $A$ associado ao autovetor $v$. A ideia central é que a ação de $A$ sobre um autovetor se reduz a uma simples multiplicação por um escalar, sem alterar a direção do vetor, apenas podendo escalá-lo. Essa é a razão pela qual autovetores e autovalores aparecem em tantas situações: eles descrevem as direções privilegiadas da transformação representada pela matriz. Vale destacar uma propriedade importante sobre a relação entre autovetores e autovalores diferentes. Autovetores associados a autovalores distintos são linearmente independentes. Assim, se $v_1$ e $v_2$ são autovetores cujos autovalores $\lambda_1$ e $\lambda_2$ satisfazem $\lambda_1 \neq \lambda_2$, então não existe escalar $c$ tal que $v_1 = c v_2$, pois isso forçaria os autovalores a coincidirem. Essa independência garante, por exemplo, que uma matriz com autovalores todos distintos possui uma base de autovetores. Existe ainda uma relação elegante entre os autovalores e uma quantidade simples de calcular diretamente da matriz. A soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço, ou seja, à soma dos elementos da diagonal principal. Em símbolos, se os autovalores de $A$ são $\lambda_1, \lambda_2, \ldots, \lambda_n$, contados com multiplicidade, então $\lambda_1 + \lambda_2 + \cdots + \lambda_n = \operatorname{tr}(A)$. Essa identidade fornece uma verificação rápida de cálculos de autovalores, bastando comparar a soma obtida com o traço da matriz.

## Autovalores e autovetores

O conceito de diagonalização está diretamente ligado à existência de uma base adequada de autovetores. De fato, uma matriz $n \times n$ é diagonalizável quando possui $n$ autovetores linearmente independentes. A tabela a seguir organiza os elementos essenciais dessa caracterização.

| Conceito | Condição | Consequência |
| --- | --- | --- |
| Matriz $n \times n$ | Possui $n$ autovetores linearmente independentes | É diagonalizável |
| Matriz $n \times n$ | Não possui $n$ autovetores linearmente independentes | Não é diagonalizável |

Observe que a condição envolve exatamente a quantidade de autovetores linearmente independentes, e não apenas a existência de alguns deles. Assim, para uma matriz $n \times n$, é preciso reunir $n$ autovetores que formem um conjunto linearmente independente para garantir a diagonalização. Em resumo, a diagonalizabilidade de uma matriz $n \times n$ se resume à pergunta de se ela possui $n$ autovetores linearmente independentes.

## Autovalores e autovetores

Considere uma matriz simétrica real $A$, ou seja, uma matriz com entradas reais satisfazendo $A^T = A$. Seja $\lambda$ um autovalor de $A$ associado ao autovetor $v \neq 0$, de modo que

$$Av = \lambda v.$$

Tomando o conjugado complexo dessa igualdade e usando o fato de que $A$ tem entradas reais, obtemos $\overline{Av} = \overline{\lambda v}$, isto é,

$$A\overline{v} = \overline{\lambda}\,\overline{v}.$$

Multiplicando $Av = \lambda v$ à esquerda por $\overline{v}^{\,T}$, segue que

$$\overline{v}^{\,T} A v = \lambda\, \overline{v}^{\,T} v.$$

Por outro lado, como $A = A^T$, temos $\overline{v}^{\,T} A v = (A\overline{v})^T v = \overline{\lambda}\, \overline{v}^{\,T} v$. Como $v \neq 0$, o escalar $\overline{v}^{\,T} v$ é positivo e, portanto, não nulo. Comparando as duas expressões, concluímos que $\lambda = \overline{\lambda}$, o que significa que $\lambda$ é real. Assim, toda matriz simétrica real tem apenas autovalores reais.
