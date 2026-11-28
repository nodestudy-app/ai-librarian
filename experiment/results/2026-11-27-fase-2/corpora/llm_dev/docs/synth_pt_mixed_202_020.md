## Intervalo de confiança

O intervalo de confiança é uma ferramenta fundamental da inferência estatística, pois fornece uma faixa de valores plausíveis para um parâmetro desconhecido. A interpretação correta de um intervalo de 95% de confiança é frequentemente mal compreendida: ele é produzido por um procedimento que cobre o parâmetro verdadeiro em 95% das amostras repetidas. Ou seja, se o mesmo procedimento de construção do intervalo fosse aplicado a muitas amostras independentes da mesma população, aproximadamente 95% desses intervalos conteriam o valor verdadeiro do parâmetro. Essa interpretação é feita sobre o procedimento, e não sobre um intervalo particular já calculado, pois o parâmetro é fixo e não aleatório. O nível de confiança descreve a performance do método em uso repetido. Os intervalos de confiança também possuem uma conexão direta com os testes de hipóteses. No caso da comparação entre dois grupos, um intervalo de 95% para a diferença entre duas médias que não contém zero corresponde a rejeitar a igualdade das médias ao nível de 5%. Assim, quando o intervalo exclui o valor zero, temos evidência estatística de que as médias diferem, com significância de 5%.

## Determinante

O determinante é um número associado a uma matriz quadrada, e sua principal aplicação no contexto deste estudo é decidir se a matriz pode ser invertida.

- Uma matriz quadrada $A$ é invertível quando seu determinante é diferente de zero, ou seja, quando $\det(A) \neq 0$.
- Uma matriz quadrada $A$ não é invertível quando seu determinante é igual a zero, ou seja, quando $\det(A) = 0$.

Esses dois itens descrevem o mesmo critério visto dos dois lados: a invertibilidade de uma matriz quadrada e a condição de que o determinante seja diferente de zero são completamente equivalentes. Não existe caso intermediário, pois o determinante de $A$ ou é diferente de zero, e então $A$ é invertível, ou é igual a zero, e então $A$ não é invertível. Por isso, ao analisar uma matriz quadrada $A$, basta calcular $\det(A)$ e verificar se esse valor é diferente de zero para saber se existe a inversa $A^{-1}$. Essa é uma forma rápida de testar a invertibilidade sem precisar tentar construir a matriz inversa diretamente.

## Integral definida

A integral definida é um dos conceitos centrais do cálculo, e nesta seção reunimos três resultados fundamentais que você utilizará constantemente. Eles aparecem organizados a seguir.

- A integral definida de $f$ entre $a$ e $b$ é o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero, ou seja, $\int_a^b f(x)\,dx = \lim_{\max \Delta x_k \to 0} \sum_{k=1}^{n} f(x_k^*)\,\Delta x_k$.
- A integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$, isto é, $\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx$.
- A integração por partes se baseia na regra do produto e diz que a integral de $u\,dv$ é $uv$ menos a integral de $v\,du$, em símbolos, $\int u\,dv = uv - \int v\,du$.

O primeiro item é a própria definição da integral definida. Ele conecta a ideia geométrica de área sob a curva com um processo de limite, tornando o conceito rigoroso e permitindo calcular integrais a partir de aproximações por somas. O segundo item é uma consequência natural dessa definição. Essa propriedade de aditividade permite dividir um intervalo de integração em partes menores, o que é especialmente útil quando a função tem comportamentos diferentes em trechos distintos do intervalo. O terceiro item apresenta uma técnica essencial de cálculo. A fórmula de integração por partes é a ferramenta adequada quando o integrando é um produto de funções de tipos diferentes, como um polinômio multiplicado por uma exponencial. Dominar esses três resultados é indispensável para avançar no estudo das integrais.

## Determinante

O determinante é um número associado a uma matriz quadrada, e nesta seção reunimos três informações fundamentais sobre ele. A primeira delas mostra como calcular o determinante no caso mais simples, o de uma matriz $2 \times 2$ com linhas $(a, b)$ e $(c, d)$: o resultado é $ad - bc$. Essa fórmula serve de ponto de partida para o estudo dos determinantes, pois envolve apenas o produto dos elementos da diagonal principal menos o produto dos elementos da outra diagonal. A segunda informação trata das matrizes triangulares, para as quais o cálculo se torna ainda mais direto: o determinante é simplesmente o produto dos elementos da diagonal. Isso significa que, conhecendo a diagonal de uma matriz triangular, obtemos seu determinante com um único produto. A terceira informação conecta o determinante com a operação de transposição: o determinante de uma matriz é igual ao determinante de sua transposta. Assim, se precisarmos trabalhar com a transposta de uma matriz, o valor do determinante permanece o mesmo. A tabela a seguir organiza essas três informações.

| Informação | Enunciado |
| --- | --- |
| Matriz $2 \times 2$ | O determinante de uma matriz com linhas $(a, b)$ e $(c, d)$ é $ad - bc$. |
| Matriz triangular | O determinante é o produto dos elementos da diagonal. |
| Transposta | O determinante de uma matriz é igual ao determinante de sua transposta. |

Observe que as três informações se complementam: a primeira dá a fórmula básica, a segunda simplifica o cálculo em um caso importante e a terceira garante que a transposição não altera o valor obtido.
