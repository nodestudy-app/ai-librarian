## Autovalores e autovetores

Os autovalores e autovetores de uma matriz guardam relações muito úteis com outras quantidades que já conhecemos, como o traço e o determinante. Vamos destacar três resultados fundamentais:

- A soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço.
- O produto dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu determinante.
- Uma matriz $n \times n$ é diagonalizável quando possui $n$ autovetores linearmente independentes.

A primeira relação conecta o espectro da matriz com a soma dos elementos da diagonal principal. Assim, se conhecemos os autovalores $\lambda_1, \lambda_2, \ldots, \lambda_n$, cada um repetido conforme sua multiplicidade, então $\operatorname{tr}(A) = \lambda_1 + \lambda_2 + \cdots + \lambda_n$. De modo análogo, a segunda relação conecta o espectro com o determinante: o produto $\lambda_1 \lambda_2 \cdots \lambda_n$, novamente contando cada autovalor com sua multiplicidade, resulta exatamente em $\det(A)$. Essas duas fórmulas funcionam como uma verificação rápida: ao calcular autovalores, podemos conferir se a soma e o produto batem com o traço e o determinante da matriz original. Já a terceira relação responde à pergunta de quando a diagonalização é possível. Uma matriz $A$ de ordem $n$ é diagonalizável quando existe uma base do espaço formada por $n$ autovetores linearmente independentes de $A$. Nesse caso, usando esses autovetores como colunas de uma matriz invertível, obtemos uma matriz diagonal cuja diagonal principal é formada pelos autovalores de $A$. Em resumo, os autovalores determinam o traço e o determinante da matriz, e a existência de $n$ autovetores linearmente independentes garante que a matriz possa ser levada a uma forma diagonal.

## Leis de Newton

As leis de Newton constituem a base da mecânica clássica e descrevem o movimento dos corpos. A segunda lei de Newton diz que a força resultante é igual à massa vezes a aceleração, o que se expressa pela relação $F_R = m \cdot a$, em que $F_R$ representa a força resultante, $m$ a massa do corpo e $a$ a aceleração adquirida. Essa relação permite calcular a aceleração de um corpo quando se conhecem as forças que atuam sobre ele, ou determinar a força resultante necessária para produzir uma aceleração desejada. É importante observar que as leis de Newton valem em referenciais inerciais, ou seja, somente quando o referencial adotado é inercial é que essas leis podem ser aplicadas corretamente. Assim, ao resolver problemas de dinâmica, deve-se sempre verificar se o referencial em que o movimento é analisado é inercial, pois apenas nessas condições a segunda lei, com a força resultante igual à massa vezes a aceleração, descreve adequadamente o comportamento do corpo.

## Autovalores e autovetores

Seja $A$ uma matriz quadrada e $v$ um vetor não nulo tal que $Av = \lambda v$ para algum escalar $\lambda$; nesse caso, dizemos que $\lambda$ é um autovalor de $A$ e que $v$ é um autovetor associado a $\lambda$. Uma pergunta natural é quando o escalar zero pode aparecer como autovalor. A resposta é que zero é autovalor de uma matriz exatamente quando a matriz não é invertível. De fato, se $\lambda = 0$ e $Av = 0v = 0$ com $v \neq 0$, então $A$ leva um vetor não nulo no vetor nulo, o que só é possível quando $A$ não é invertível. Reciprocamente, se $A$ não é invertível, existe um vetor não nulo $v$ com $Av = 0 = 0 \cdot v$, de modo que $0$ é autovalor de $A$. Essa equivalência é útil porque conecta uma propriedade espectral da matriz com uma propriedade de sua invertibilidade. Outro resultado fundamental sobre autovalores diz respeito à independência linear. Autovetores associados a autovalores distintos são linearmente independentes. Assim, se uma matriz possui autovalores distintos, os autovetores correspondentes, tomados um para cada autovalor, formam automaticamente um conjunto linearmente independente, sem necessidade de verificação adicional.

## Leis de Newton

As leis de Newton descrevem o comportamento dos corpos a partir da noção de força resultante. A primeira delas, conhecida como lei da inércia, estabelece o que acontece quando a força resultante sobre um corpo é nula.

| Lei | Situação | Conclusão |
| --- | --- | --- |
| Primeira lei de Newton | Corpo sem força resultante | Permanece em repouso |
| Primeira lei de Newton | Corpo sem força resultante | Permanece em movimento retilíneo uniforme |

Observe que a tabela resume os dois possíveis estados de um corpo livre de força resultante: o repouso e o movimento retilíneo uniforme. Em ambos os casos, a velocidade não varia, pois não há força resultante atuando sobre o corpo. Assim, a primeira lei de Newton garante que um corpo sem força resultante permanece em repouso ou em movimento retilíneo uniforme.
