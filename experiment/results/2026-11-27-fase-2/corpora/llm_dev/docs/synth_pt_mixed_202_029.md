## Determinante

O determinante é um número associado a uma matriz quadrada, e seu comportamento diante de linhas repetidas é imediato: se uma matriz tem duas linhas iguais, seu determinante é zero. Podemos ver isso de forma direta. Suponha que a matriz $A$ possua as linhas $i$ e $j$ idênticas. Ao trocar essas duas linhas de posição, a matriz permanece exatamente a mesma, pois as linhas são iguais. Por outro lado, a troca de duas linhas faz o determinante mudar de sinal. Assim, chamando de $D$ o determinante de $A$, temos

$$D = -D,$$

e, conseqüentemente,

$$2D = 0 \quad\Longrightarrow\quad D = 0.$$

Ou seja, o determinante se anula quando há duas linhas iguais. Essa observação se conecta com a questão da invertibilidade. Uma matriz quadrada é invertível exatamente quando seu determinante é diferente de zero. Portanto, se soubermos que a matriz possui duas linhas iguais, seu determinante vale zero e, pela equivalência acima, ela não pode ser invertível. Em resumo, o determinante funciona como um critério: ele é diferente de zero precisamente nos casos em que a matriz admite inversa, e se anula nos casos em que a inversa não existe.

## Determinante

O determinante é um valor numérico associado a uma matriz quadrada, e seu cálculo obedece a propriedades que simplificam bastante o trabalho em diversas situações. Nesta seção, reunimos três dessas propriedades, que aparecem com frequência na resolução de exercícios e na teoria dos sistemas lineares. A tabela a seguir organiza as três propriedades que estudaremos.

| Propriedade | Enunciado |
| --- | --- |
| Troca de linhas | Trocar duas linhas de uma matriz troca o sinal do determinante. |
| Transposta | O determinante de uma matriz é igual ao determinante de sua transposta. |
| Matriz triangular | O determinante de uma matriz triangular é o produto dos elementos da diagonal. |

A primeira propriedade mostra que a ordem das linhas afeta o resultado: se uma matriz $A$ tem determinante $d$, então a matriz obtida ao trocar duas de suas linhas tem determinante $-d$. Por isso, ao operar com linhas, é preciso sempre acompanhar quantas trocas foram feitas, pois cada uma delas inverte o sinal do determinante. A segunda propriedade conecta o determinante com a operação de transposição. Ela garante que, para qualquer matriz $A$, vale a igualdade $\det(A) = \det(A^T)$, o que significa que propriedades envolvendo linhas podem ser traduzidas para colunas sem qualquer alteração no valor obtido. A terceira propriedade é especialmente útil no cálculo prático. Se a matriz é triangular, basta multiplicar os elementos de sua diagonal para obter o determinante, sem necessidade de expandir por cofatores. Em conjunto, essas três propriedades formam uma base sólida para o estudo do determinante e serão usadas nas próximas seções.

## Determinante

O determinante é uma função que associa a cada matriz quadrada um número real, e seu comportamento em relação ao produto de matrizes é descrito por uma propriedade fundamental. A propriedade central desta seção pode ser resumida na tabela a seguir.

| Situação | Propriedade |
|---|---|
| Produto de duas matrizes | O determinante do produto é o produto dos determinantes |
| Em símbolos | $\det(AB) = \det(A)\,\det(B)$ |

Em outras palavras, quando tomamos duas matrizes quadradas $A$ e $B$ de mesma ordem, o determinante da matriz produto $AB$ é exatamente igual ao determinante de $A$ multiplicado pelo determinante de $B$. Essa relação é muito útil nos cálculos, pois permite escolher entre calcular o determinante de uma matriz produto ou calcular separadamente os determinantes das matrizes envolvidas, optando pelo caminho mais simples.

## Determinante

O determinante é um número associado a uma matriz quadrada, e para matrizes $2 \times 2$ ele possui uma interpretação geométrica muito útil.

- O determinante de uma matriz $2 \times 2$ com linhas $(a, b)$ e $(c, d)$ é dado por $ad - bc$.
- Em módulo, ou seja, tomando o valor absoluto, o determinante de uma matriz $2 \times 2$ é a área do paralelogramo gerado por suas colunas.

Assim, dada uma matriz cujas linhas são $(a, b)$ e $(c, d)$, calculamos seu determinante diretamente pela expressão $ad - bc$, que multiplica os elementos da diagonal principal e subtrai o produto dos elementos da diagonal secundária. A interpretação geométrica conecta esse cálculo algébrico com a geometria do plano: se tomarmos as duas colunas da matriz como vetores, eles geram um paralelogramo, e o módulo do determinante, $|ad - bc|$, mede exatamente a área desse paralelogramo. Em outras palavras, o mesmo número $ad - bc$ que obtemos algebricamente carrega essa informação geométrica, bastando considerar seu valor absoluto para obter a área. Essa dupla visão, algébrica e geométrica, torna o determinante de uma matriz $2 \times 2$ um objeto simples de calcular e fácil de interpretar.
