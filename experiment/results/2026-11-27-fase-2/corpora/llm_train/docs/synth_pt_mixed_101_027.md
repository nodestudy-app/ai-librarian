## Autovalores e autovetores

Os autovalores de uma matriz estão diretamente ligados à sua invertibilidade. A relação central que devemos observar é a seguinte.

| Propriedade da matriz | Conclusão sobre o autovalor zero |
|---|---|
| A matriz é invertível | Zero não é autovalor |
| A matriz não é invertível | Zero é autovalor |

Em outras palavras, zero é autovalor de uma matriz exatamente quando a matriz não é invertível. Trata-se de uma equivalência, pois vale nos dois sentidos: se a matriz não é invertível, então zero é seu autovalor, e se zero é autovalor, então a matriz não é invertível. Note que a tabela expressa essa dupla implicação por meio de suas duas linhas, cada uma correspondendo a um dos sentidos da equivalência. Assim, para decidir se $0$ é autovalor de uma matriz, basta verificar se ela é invertível ou não.

## Autovalores e autovetores

Dada uma matriz quadrada $A$, o estudo de autovalores e autovetores busca vetores cuja ação de $A$ se reduz a uma simples multiplicação por um escalar.

- Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor.
- Os autovalores de $A$ são as raízes do polinômio característico $\det(A - \lambda I)$.

A definição de autovetor exige que $v$ seja não nulo, pois o vetor nulo sempre satisfaria a equação $Av = \lambda v$ trivialmente, sem fornecer informação útil sobre a matriz. O escalar $\lambda$ que acompanha um autovetor é o seu autovalor associado, indicando o fator pelo qual $A$ alonga ou comprime esse vetor. Para encontrar os autovalores, constrói-se o polinômio característico $\det(A - \lambda I)$, em que $I$ é a matriz identidade. As raízes dessa expressão, ou seja, os valores de $\lambda$ que a anulam, são exatamente os autovalores de $A$. Uma vez obtido um autovalor, a equação $Av = \lambda v$ permite determinar os autovetores correspondentes, completando a descrição do comportamento de $A$ nas direções privilegiadas por esses vetores.

## Autovalores e autovetores

O estudo da diagonalização de matrizes começa com a noção de matriz diagonalizável. Uma matriz $n \times n$ é diagonalizável quando possui $n$ autovetores linearmente independentes. Essa condição garante que a matriz pode ser escrita em uma forma que simplifica diversos cálculos, como a potência de matrizes. Quando os autovetores linearmente independentes existem em número igual à ordem da matriz, eles formam uma base adequada para a diagonalização. Além da existência dos autovetores, os autovalores de uma matriz carregam informações importantes que podem ser resumidas em duas medidas já conhecidas: o traço e o determinante. A tabela a seguir organiza essas relações.

| Medida da matriz | Relação com os autovalores | Observação sobre a contagem |
| --- | --- | --- |
| Traço | A soma dos autovalores é igual ao traço da matriz | Os autovalores são contados com multiplicidade |
| Determinante | O produto dos autovalores é igual ao determinante da matriz | Os autovalores são contados com multiplicidade |

Como a tabela indica, a soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço. Da mesma forma, o produto dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu determinante. Em ambas as relações, a expressão "contados com multiplicidade" significa que, se um mesmo autovalor aparece várias vezes como raiz do polinômio característico, ele deve ser considerado tantas vezes quantas forem essas aparições. Essas duas relações funcionam como verificações rápidas em problemas de cálculo de autovalores. Ao encontrar os autovalores de uma matriz, o estudante pode conferir se a soma deles reproduz o traço e se o produto deles reproduz o determinante, obtendo assim um controle de consistência antes de prosseguir com a diagonalização.

## Autovalores e autovetores

Um resultado central no estudo de matrizes simétricas reais é que sua estrutura espectral apresenta propriedades muito convenientes. Os dois fatos fundamentais que utilizaremos nesta seção estão resumidos na tabela a seguir.

| Propriedade | Enunciado |
| --- | --- |
| Realidade dos autovalores | Toda matriz simétrica real tem apenas autovalores reais. |
| Independência linear | Autovetores associados a autovalores distintos são linearmente independentes. |

A primeira propriedade garante que, ao calcular os autovalores de uma matriz simétrica real $A$, não encontraremos raízes complexas, o que simplifica bastante a análise espectral. Em símbolos, se $A = A^T$ com entradas reais e $Av = \lambda v$, então $\lambda \in \mathbb{R}$. A segunda propriedade trata dos autovetores correspondentes. Se $\lambda_1 \neq \lambda_2$ são autovalores distintos de $A$, com autovetores $v_1$ e $v_2$ associados, então o conjunto $\{v_1, v_2\}$ é linearmente independente. O mesmo raciocínio se estende a qualquer coleção de autovetores ligados a autovalores dois a dois distintos. Esses dois resultados se complementam naturalmente: como os autovalores de uma matriz simétrica real são todos reais, podemos ordená-los e identificar quais são distintos, e então aplicar a independência linear para construir bases de autovetores.
