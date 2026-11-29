## Autovalores e autovetores

Os autovalores de uma matriz revelam informações estruturais importantes sobre ela, e três resultados fundamentais merecem destaque neste estudo. O primeiro deles conecta a existência do autovalor nulo com a invertibilidade da matriz. De acordo com o quadro a seguir, esses três fatos se organizam da seguinte maneira:

| Resultado | Enunciado | Consequência prática |
| --- | --- | --- |
| Autovalor nulo e invertibilidade | Zero é autovalor de uma matriz exatamente quando a matriz não é invertível. | Basta verificar se a matriz é invertível para decidir se $0$ pertence ao seu espectro. |
| Soma dos autovalores e traço | A soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço. | O traço oferece um atalho para obter a soma dos autovalores sem calculá-los individualmente. |
| Matrizes simétricas reais | Toda matriz simétrica real tem apenas autovalores reais. | Não há necessidade de procurar autovalores complexos no caso simétrico real. |

Observe que o primeiro resultado é uma equivalência: se a matriz é invertível, então zero não é autovalor, e, reciprocamente, se zero não é autovalor, então a matriz é invertível. Essa dupla implicação torna o critério especialmente útil em verificações rápidas. O segundo resultado relaciona os autovalores, tomados com multiplicidade, a uma quantidade facilmente computável, o traço da matriz. Assim, conhecendo parte dos autovalores, é possível obter informações sobre os demais por meio dessa soma. Já o terceiro resultado garante que, no caso de uma matriz simétrica real, o espectro fica inteiramente contido no conjunto dos números reais. Em conjunto, esses três fatos fornecem ferramentas essenciais para a análise de matrizes em diversas aplicações do curso.

## Autovalores e autovetores

Nesta seção, estudamos duas propriedades fundamentais sobre autovalores e autovetores que serão essenciais para o estudo de diagonalização de matrizes. O primeiro resultado importante estabelece uma relação entre autovetores associados a autovalores diferentes:

- Autovetores associados a autovalores distintos são linearmente independentes.

Esse resultado garante que, ao tomarmos um autovetor para cada autovalor distinto de uma matriz, o conjunto formado por esses autovetores será automaticamente linearmente independente, sem a necessidade de qualquer verificação adicional. O segundo resultado caracteriza quando uma matriz pode ser diagonalizada:

- Uma matriz $n \times n$ é diagonalizável quando possui $n$ autovetores linearmente independentes.

Observe como os dois resultados se conectam: se uma matriz $n \times n$ possuir $n$ autovalores distintos, então, pelo primeiro resultado, os autovetores associados a esses autovalores serão linearmente independentes entre si. Como são exatamente $n$ autovetores linearmente independentes, o segundo resultado nos assegura que a matriz é diagonalizável. Portanto, a independência linear dos autovetores é o critério central para a diagonalização, e a existência de autovalores distintos é uma situação em que esse critério é automaticamente satisfeito.

## Autovalores e autovetores

Nesta seção, estudamos dois conceitos centrais da álgebra linear: autovalores e autovetores.

- Um autovetor de uma matriz $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor.
- Os autovalores de $A$ são as raízes do polinômio característico $\det(A - \lambda I)$.

A ideia por trás desses conceitos é encontrar direções especiais nas quais a transformação linear associada a $A$ age simplesmente por uma escala. Quando um vetor $v$ não nulo satisfaz $Av = \lambda v$, a ação de $A$ sobre $v$ se reduz a multiplicá-lo pelo escalar $\lambda$, sem alterar sua direção. Para determinar os autovalores, construímos o polinômio característico $\det(A - \lambda I)$, em que $I$ é a matriz identidade. As raízes dessa equação polinomial são exatamente os autovalores de $A$. Uma vez conhecido um autovalor $\lambda$, podemos buscar os autovetores correspondentes, isto é, os vetores não nulos $v$ que satisfazem a relação $Av = \lambda v$. Assim, o polinômio característico fornece o caminho para encontrar os autovalores, e a definição de autovetor completa o quadro, ligando cada autovalor aos vetores que ele escala.

## Autovalores e autovetores

Os autovalores de uma matriz guardam uma relação direta com o seu determinante. Esse vínculo é resumido na tabela a seguir.

| Elemento | Propriedade |
| --- | --- |
| Autovalores | Contados com multiplicidade |
| Produto dos autovalores | Igual ao determinante da matriz |

Em outras palavras, se uma matriz possui autovalores que aparecem repetidos conforme sua multiplicidade, o produto de todos eles resulta exatamente no determinante dessa matriz. Isso significa que, ao calcular o determinante, obtém-se também uma informação sobre o comportamento conjunto dos autovalores, sem precisar determiná-los individualmente. A exigência de contar os autovalores com multiplicidade é essencial: cada repetição de um autovalor entra no produto o número de vezes correspondente. Dessa forma, o determinante pode ser interpretado como o produto completo do espectro da matriz, levando em conta todas as suas ocorrências.
