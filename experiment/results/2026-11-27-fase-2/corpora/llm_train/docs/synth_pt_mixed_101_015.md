## Determinante

O determinante é uma função que associa a cada matriz quadrada um único número, e algumas de suas propriedades mais úteis envolvem a estrutura da matriz e a relação com sua transposta.

- O determinante de uma matriz triangular é o produto dos elementos da diagonal.
- O determinante de uma matriz é igual ao determinante de sua transposta.
- Se uma matriz tem duas linhas iguais, seu determinante é zero.

A primeira propriedade torna o cálculo muito simples quando a matriz é triangular, pois basta multiplicar os elementos que aparecem na diagonal principal. Por exemplo, se $A$ é triangular, então $\det(A) = a_{11} \cdot a_{22} \cdots a_{nn}$, o que evita qualquer expansão mais trabalhosa. A segunda propriedade mostra que a operação de transposição não altera o valor do determinante, ou seja, $\det(A) = \det(A^T)$. Isso significa que tudo o que vale para linhas tem um correspondente para colunas, e vice-versa, o que amplia bastante o alcance das demais propriedades. A terceira propriedade estabelece que, se uma matriz possui duas linhas iguais, então seu determinante é necessariamente nulo. Esse fato é frequentemente usado como um teste rápido: ao perceber duas linhas idênticas, conclui-se imediatamente que $\det(A) = 0$, sem necessidade de nenhum cálculo adicional. Em conjunto, essas três propriedades formam uma base prática para o estudo dos determinantes. A primeira simplifica o cálculo em casos estruturados, a segunda conecta linhas e colunas por meio da transposta, e a terceira fornece uma condição de nulidade fácil de verificar. Dominá-las ajuda a trabalhar com determinantes de forma mais eficiente em diversas situações do curso.

## Determinante

O determinante é um número associado a uma matriz quadrada, e suas propriedades revelam informações importantes sobre a matriz. Uma dessas propriedades diz respeito à troca de linhas: se trocarmos duas linhas de uma matriz, o determinante troca de sinal. Em outras palavras, se uma matriz tem determinante $d$, a matriz obtida pela permutação de duas de suas linhas terá determinante $-d$. Essa propriedade de alternância de sinal está intimamente ligada à questão da invertibilidade. De fato, uma matriz quadrada é invertível exatamente quando seu determinante é diferente de zero. Assim, calcular o determinante oferece um critério direto para decidir se existe a matriz inversa: determinante nulo significa que a matriz não é invertível, enquanto determinante não nulo garante que a inversa existe. A conexão entre essas duas ideias é natural no estudo de matrizes. A sensibilidade do determinante à troca de linhas mostra como operações elementares sobre as linhas afetam esse valor, e o critério de invertibilidade pelo determinante diferente de zero fornece uma ferramenta prática e amplamente utilizada na análise de sistemas lineares e de transformações. Dominar essas duas propriedades é essencial para trabalhar com determinantes de forma eficiente.

## Determinante

O determinante é uma função que associa a matrizes quadradas um único número. No caso de uma matriz $2 \times 2$, cujas linhas são $(a, b)$ e $(c, d)$, o determinante é dado por $ad - bc$, ou seja, o produto dos elementos da diagonal principal menos o produto dos elementos da diagonal secundária. A tabela a seguir organiza essas duas informações centrais sobre o determinante de matrizes $2 \times 2$.

| Aspecto | Descrição |
| --- | --- |
| Cálculo algébrico | Para uma matriz com linhas $(a, b)$ e $(c, d)$, o determinante é $ad - bc$. |
| Interpretação geométrica | Em módulo, o determinante de uma matriz $2 \times 2$ é a área do paralelogramo gerado por suas colunas. |

Essas duas perspectivas se complementam. A primeira fornece uma fórmula direta para calcular o determinante a partir das entradas da matriz, enquanto a segunda revela o significado geométrico desse número. Assim, ao aplicar a expressão $ad - bc$ a uma matriz $2 \times 2$, obtém-se um valor cujo módulo corresponde exatamente à área do paralelogramo determinado pelas colunas da matriz. Dessa forma, o mesmo número que surge de um cálculo algébrico simples mede uma quantidade geométrica concreta.

## Determinante

Vamos mostrar que o determinante do produto de duas matrizes é o produto dos determinantes. Sejam $A$ e $B$ matrizes quadradas de mesma ordem. Queremos estabelecer a identidade

$$\det(AB) = \det(A)\,\det(B).$$

A argumentação parte do caso mais simples, em que $B$ é obtida de $A$ por operações elementares: cada operação sobre as linhas multiplica o determinante por um fator, e a mesma operação aplicada ao produto produz exatamente o mesmo fator, de modo que a igualdade se preserva a cada passo. Como toda matriz quadrada pode ser reduzida à identidade por operações elementares, o resultado vale em geral, pois $\det(I) = 1$ torna a identidade consistente nos dois lados. Assim, concluímos que

$$\det(AB) = \det(A)\,\det(B),$$

ou seja, o determinante do produto de duas matrizes é o produto dos determinantes.
