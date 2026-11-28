## Determinante

O determinante é um número associado a uma matriz quadrada, e ele desempenha um papel fundamental no estudo da invertibilidade de matrizes. De fato, uma matriz quadrada é invertível exatamente quando seu determinante é diferente de zero. Isso significa que, ao calcular o determinante de uma matriz quadrada, obtemos um critério imediato para decidir se ela possui inversa: se o valor obtido for diferente de zero, a matriz é invertível; caso o determinante seja igual a zero, a matriz não é invertível. No caso particular de uma matriz $2 \times 2$, o cálculo do determinante é especialmente simples. Para uma matriz cuja primeira linha é formada pelos elementos $a$ e $b$, e cuja segunda linha é formada pelos elementos $c$ e $d$, o determinante é dado por $ad - bc$. Em outras palavras, multiplica-se o elemento da primeira linha e primeira coluna pelo elemento da segunda linha e segunda coluna, e desse produto subtrai-se o produto dos elementos da primeira linha e segunda coluna pelo da segunda linha e primeira coluna. Assim, para uma matriz $2 \times 2$, basta verificar se $ad - bc$ é diferente de zero para concluir que a matriz é invertível, aplicando diretamente o critério geral do determinante.

## Determinante

O determinante é um número associado a uma matriz quadrada, e algumas de suas propriedades fundamentais podem ser compreendidas por meio de argumentos simples. Considere primeiro uma matriz que possui duas linhas iguais. Ao trocar duas linhas de lugar, o determinante muda de sinal; entretanto, como as duas linhas são idênticas, a matriz permanece a mesma após a troca. Assim, se $D$ é o determinante dessa matriz, a troca de linhas fornece $D = -D$, de onde concluímos que

$$
2D = 0 \quad \Longrightarrow \quad D = 0.
$$

Portanto, se uma matriz tem duas linhas iguais, seu determinante é zero. Passemos agora ao caso de uma matriz triangular, na qual todos os elementos acima (ou abaixo) da diagonal principal são nulos. O desenvolvimento de Laplace pela primeira linha, repetido sucessivamente, elimina a cada passo uma linha e uma coluna, e o único termo não nulo em cada etapa é justamente o elemento da diagonal. Desse modo, o determinante se reduz ao produto dos elementos da diagonal principal:

$$
\det(A) = a_{11}\, a_{22}\, \cdots\, a_{nn}.
$$

Essa propriedade torna o cálculo de determinantes de matrizes triangulares imediato, bastando multiplicar os termos da diagonal.

## Determinante

O determinante é um número associado a uma matriz quadrada, e sua interpretação geométrica no caso 2×2 é bastante intuitiva. Considere uma matriz 2×2 cujas colunas são dois vetores do plano. Esses dois vetores, a partir da origem, geram um paralelogramo. Em módulo, o determinante dessa matriz é exatamente a área desse paralelogramo. Em outras palavras, se os vetores-coluna da matriz são $v_1$ e $v_2$, então $|\det(A)|$ mede a área do paralelogramo formado por $v_1$ e $v_2$. O uso do módulo é necessário porque o determinante pode ser negativo, enquanto a área é sempre uma grandeza positiva. Assim, quando o determinante é negativo, seu valor absoluto ainda corresponde à área do paralelogramo gerado pelas colunas da matriz.

## Determinante

O determinante é um valor numérico associado a uma matriz quadrada, e uma de suas características fundamentais envolve a relação entre uma matriz e sua transposta. A propriedade central desta seção pode ser resumida nos seguintes pontos:

- O determinante de uma matriz é igual ao determinante de sua transposta.
- Em símbolos, para uma matriz $A$, vale $\det(A) = \det(A^T)$, onde $A^T$ é a transposta de $A$.

Essa igualdade é bastante útil na prática, pois permite escolher a forma da matriz que torna o cálculo mais conveniente. Se o determinante de $A^T$ for mais simples de calcular do que o de $A$, o resultado será o mesmo, já que os dois valores coincidem. Vale destacar que a transposta de uma matriz é obtida trocando-se suas linhas por colunas, e, mesmo após essa transformação, o determinante permanece inalterado.
