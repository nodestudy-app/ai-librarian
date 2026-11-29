## Circuitos elétricos

Os circuitos elétricos podem ser analisados por meio de algumas relações fundamentais que conectam grandezas como corrente, tensão e resistência. A primeira delas é a lei dos nós de Kirchhoff, que trata do comportamento das correntes em um ponto de conexão do circuito. Pela lei dos nós de Kirchhoff, a soma das correntes que chegam a um nó é igual à soma das que saem. Essa ideia expressa um equilíbrio: nada de corrente se acumula no nó, e tudo o que entra precisa sair. Já a relação entre tensão e corrente em um resistor é descrita pela lei de Ohm. A lei de Ohm diz que a tensão em um resistor é a resistência vezes a corrente. Em notação usual, escrevemos $V = R \cdot i$, em que $V$ é a tensão, $R$ é a resistência e $i$ é a corrente. A terceira relação importante diz respeito à forma como os elementos são ligados. Em um circuito em série, a corrente é a mesma em todos os elementos. Isso significa que, se houver vários resistores em série, todos são percorridos pela mesma corrente. A tabela a seguir resume as três relações apresentadas.

| Relação | Enunciado | Grandeza envolvida |
| --- | --- | --- |
| Lei dos nós de Kirchhoff | A soma das correntes que chegam a um nó é igual à soma das que saem | Corrente |
| Lei de Ohm | A tensão em um resistor é a resistência vezes a corrente | Tensão, resistência e corrente |
| Circuito em série | A corrente é a mesma em todos os elementos | Corrente |

Perceba que as três relações se complementam: a lei de Ohm liga tensão e corrente em um resistor, a lei dos nós de Kirchhoff descreve como as correntes se comportam nos nós e a característica do circuito em série garante que a corrente seja comum a todos os elementos.

## Determinante

O determinante é um número associado a uma matriz quadrada que desempenha um papel fundamental no estudo de sistemas lineares e de invertibilidade. No caso de uma matriz $2 \times 2$ com linhas $(a, b)$ e $(c, d)$, o determinante é dado por $ad - bc$, ou seja, o produto dos elementos da diagonal principal menos o produto dos elementos da diagonal secundária. O determinante também fornece um critério simples para decidir se uma matriz pode ser invertida: uma matriz quadrada é invertível exatamente quando seu determinante é diferente de zero. Assim, calcular o determinante de uma matriz quadrada permite verificar imediatamente se ela é invertível, bastando conferir se o valor obtido, como $ad - bc$ no caso $2 \times 2$, é diferente de zero.

## Circuitos elétricos

Em um circuito elétrico, a forma como os resistores são conectados determina como suas resistências se combinam. Quando os resistores estão ligados em série, as resistências individuais se somam para formar a resistência total do trecho do circuito. A tabela a seguir organiza essa ideia:

| Tipo de ligação | Como as resistências se combinam |
| --- | --- |
| Série | As resistências se somam |
| Série | A resistência total é a soma das resistências individuais |

Assim, se um circuito em série possui resistores com resistências $R_1$, $R_2$ e $R_3$, a resistência equivalente é dada por $R_{eq} = R_1 + R_2 + R_3$. De modo geral, para $n$ resistores em série, basta somar todos os valores: $R_{eq} = R_1 + R_2 + \cdots + R_n$. Essa propriedade de soma é a característica fundamental da associação em série.

## Determinante

O determinante é um número associado a uma matriz quadrada, e uma de suas propriedades mais úteis envolve a transposta da matriz. Seja $A$ uma matriz quadrada e $A^T$ sua transposta, obtida trocando linhas por colunas. A propriedade fundamental afirma que

$$\det(A) = \det(A^T).$$

Isso significa que, do ponto de vista do cálculo do determinante, não há diferença entre trabalhar com as linhas ou com as colunas da matriz: qualquer observação válida para as linhas de $A$ vale também para as colunas de $A^T$, e vice-versa. Essa propriedade nos permite deduzir imediatamente um resultado importante sobre linhas repetidas. Suponha que a matriz $A$ possua duas linhas iguais. Ao transpor $A$, essas duas linhas iguais tornam-se duas colunas iguais em $A^T$. Sabemos que, quando uma matriz tem duas colunas iguais, seu determinante é zero, pois a propriedade de alternância garante que trocar duas colunas iguais não altera a matriz, mas troca o sinal do determinante, de modo que $\det(A^T) = -\det(A^T)$, o que só é possível se

$$\det(A^T) = 0.$$

Pela propriedade da transposta, concluímos então que

$$\det(A) = \det(A^T) = 0.$$

Portanto, se uma matriz tem duas linhas iguais, seu determinante é zero.
