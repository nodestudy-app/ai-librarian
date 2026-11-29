## Balanço patrimonial

O balanço patrimonial é uma fotografia da situação financeira da empresa em um instante específico, pois mostra a posição da empresa em uma data. Já a demonstração do resultado acompanha o desempenho ao longo de um intervalo, pois mostra um período. Essa distinção é fundamental para interpretar corretamente as duas peças contábeis: uma retrata um momento, a outra resume um fluxo. A partir do balanço, é possível calcular indicadores de liquidez. O principal deles é o índice de liquidez corrente, que compara os direitos realizáveis de curto prazo com as obrigações de curto prazo. O cálculo é feito dividindo-se o ativo circulante pelo passivo circulante:

$$\text{Liquidez corrente} = \frac{\text{Ativo circulante}}{\text{Passivo circulante}}$$

Observe que esse índice só pode ser obtido porque o balanço apresenta a posição da empresa em uma data, fornecendo os saldos do ativo circulante e do passivo circulante necessários à divisão. Assim, a leitura conjunta das demonstrações permite tanto avaliar a solvência de curto prazo, medida pelo índice, quanto compreender o resultado gerado no período correspondente.

## Determinante

O determinante é um número associado a uma matriz quadrada, e seu estudo revela informações importantes sobre a matriz. Nesta seção, destacamos duas propriedades fundamentais que serão usadas repetidamente ao longo do curso.

- O determinante de uma matriz é igual ao determinante de sua transposta, ou seja, $\det(A) = \det(A^T)$ para toda matriz quadrada $A$.
- Uma matriz quadrada é invertível exatamente quando seu determinante é diferente de zero.

A primeira propriedade é bastante útil nos cálculos: como a transposta troca linhas por colunas, qualquer técnica de cálculo de determinante baseada em linhas pode ser aplicada igualmente às colunas, e vice-versa. Isso dá grande flexibilidade na hora de expandir um determinante por cofatores. A segunda propriedade estabelece uma conexão direta entre o determinante e a invertibilidade. Ela fornece um critério prático: para decidir se uma matriz quadrada $A$ admite inversa, basta calcular $\det(A)$ e verificar se ele é diferente de zero. Se $\det(A) \neq 0$, então $A$ é invertível; se $\det(A) = 0$, então $A$ não é invertível. Em símbolos, $A$ é invertível se, e somente se, $\det(A) \neq 0$.

## Balanço patrimonial

O balanço patrimonial é a demonstração que retrata a situação contábil de uma entidade em determinado momento, reunindo ativos, passivos e patrimônio líquido. Entre esses elementos, o patrimônio líquido merece atenção especial, pois representa a diferença entre o que a entidade possui e o que ela deve. Nesse contexto, é fundamental compreender como os resultados das operações afetam o patrimônio líquido. Receitas aumentam o patrimônio líquido e despesas o reduzem. Assim, quando a entidade realiza suas atividades e obtém receitas, seu patrimônio líquido se expande, enquanto o consumo de recursos por meio de despesas provoca o efeito oposto, diminuindo-o. Essa relação é essencial para interpretar a evolução da situação líquida da entidade ao longo do tempo, pois cada evento econômico registrado se reflete, direta ou indiretamente, na composição do patrimônio líquido apresentado no balanço.

## Determinante

O determinante é um número associado a uma matriz quadrada, e nesta seção veremos como calculá-lo em dois casos importantes. No caso de uma matriz $2 \times 2$ com linhas $(a, b)$ e $(c, d)$, o determinante é dado por $ad - bc$, ou seja, o produto dos elementos da diagonal principal menos o produto dos elementos da diagonal secundária. Já para uma matriz triangular, o cálculo se simplifica ainda mais: o determinante é simplesmente o produto dos elementos da diagonal. Isso significa que, ao encontrar uma matriz em que todos os elementos acima ou abaixo da diagonal principal são nulos, basta multiplicar os valores que aparecem na diagonal para obter o determinante. Vale observar que o caso $2 \times 2$ e o caso triangular se conectam de maneira natural. Uma matriz $2 \times 2$ com linhas $(a, b)$ e $(c, d)$, quando é triangular, tem a forma em que $b = 0$ ou $c = 0$, e então a fórmula $ad - bc$ se reduz ao produto $ad$ dos elementos da diagonal, exatamente como manda a regra das matrizes triangulares.
