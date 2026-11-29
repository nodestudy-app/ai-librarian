## Autovalores e autovetores

Dado uma matriz quadrada $A$, um número $\lambda$ é chamado de autovalor de $A$ quando existe um vetor não nulo $v$ tal que $Av = \lambda v$. Nesse caso, o vetor $v$ é um autovetor associado ao autovalor $\lambda$. Os autovalores de $A$ podem ser obtidos a partir do polinômio característico, definido por $p(\lambda) = \det(A - \lambda I)$, em que $I$ é a matriz identidade da mesma ordem que $A$. Os autovalores de $A$ são exatamente as raízes desse polinômio, ou seja, os valores de $\lambda$ para os quais $\det(A - \lambda I) = 0$. Existe uma relação importante entre autovalores e invertibilidade: zero é autovalor de uma matriz exatamente quando a matriz não é invertível. De fato, se $\lambda = 0$ é raiz do polinômio característico, então $\det(A - 0 \cdot I) = \det(A) = 0$, o que caracteriza uma matriz não invertível. Reciprocamente, se $A$ não é invertível, então $\det(A) = 0$, o que significa que $\lambda = 0$ é raiz do polinômio característico e, portanto, é autovalor de $A$. Assim, o estudo do polinômio característico permite não apenas determinar os autovalores de uma matriz, mas também decidir sobre sua invertibilidade.

## Autovalores e autovetores

Seja $A$ uma matriz quadrada e considere seus autovalores, levando em conta a multiplicidade de cada um deles, ou seja, contando cada autovalor tantas vezes quantas forem as suas repetições no polinômio característico. Com essa convenção, vale um resultado importante: a soma dos autovalores de $A$ é igual ao seu traço, que é a soma dos elementos da diagonal principal. Assim, se os autovalores forem $\lambda_1, \lambda_2, \ldots, \lambda_n$, temos $\lambda_1 + \lambda_2 + \cdots + \lambda_n = \operatorname{tr}(A)$. De modo análogo, o produto dos autovalores de $A$, também contados com multiplicidade, é igual ao seu determinante. Em símbolos, $\lambda_1 \lambda_2 \cdots \lambda_n = \det(A)$. Essas duas relações são muito úteis na prática, pois permitem verificar rapidamente cálculos envolvendo autovalores. Por exemplo, ao determinar os autovalores de uma matriz, podemos conferir se a soma encontrada coincide com o traço e se o produto obtido coincide com o determinante, o que serve como um teste de consistência dos resultados.

## Autovalores e autovetores

Nesta seção, estudamos o conceito de autovalor e autovetor de uma matriz quadrada $A$.

- Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor.
- Autovetores associados a autovalores distintos são linearmente independentes.

A definição expressa que, ao aplicarmos a matriz $A$ ao vetor $v$, o resultado é simplesmente um múltiplo escalar do próprio vetor, ou seja, a ação de $A$ sobre $v$ se reduz a uma dilatação ou contração, possivelmente com troca de sentido, governada pelo escalar $\lambda$. É essencial que $v$ seja não nulo, pois a condição $Av = \lambda v$ só tem significado de autovetor quando o vetor envolvido é diferente de zero. Já o segundo ponto estabelece uma propriedade importante sobre a relação entre autovetores e seus autovalores: se tomamos autovetores associados a autovalores distintos, eles são linearmente independentes. Isso significa que nenhum desses autovetores pode ser escrito como combinação linear dos demais, o que garante que cada autovalor diferente contribui com direções genuinamente novas no espaço. Essa independência será fundamental em diversos resultados posteriores do curso, como a diagonalização de matrizes.

## Autovalores e autovetores

Seja $A$ uma matriz $n \times n$. Dizemos que $A$ é diagonalizável quando possui $n$ autovetores linearmente independentes. Para entender por que essa condição é suficiente, suponha que $v_1, v_2, \ldots, v_n$ sejam autovetores de $A$ linearmente independentes, com autovalores associados $\lambda_1, \lambda_2, \ldots, \lambda_n$. Montando a matriz $P$ cujas colunas são esses autovetores, temos

$$AP = P \begin{pmatrix} \lambda_1 & 0 & \cdots & 0 \\ 0 & \lambda_2 & \cdots & 0 \\ \vdots & \vdots & \ddots & \vdots \\ 0 & 0 & \cdots & \lambda_n \end{pmatrix},$$

pois cada coluna de $P$ satisfaz $Av_i = \lambda_i v_i$. Como as colunas de $P$ são linearmente independentes, $P$ é invertível, e a igualdade acima mostra que $A$ é semelhante a uma matriz diagonal. Um caso particularmente importante é o das matrizes simétricas reais, isto é, matrizes $A$ com $A = A^T$. Toda matriz simétrica real tem apenas autovalores reais. Isso garante que, ao trabalhar com matrizes simétricas reais, os autovalores que aparecem na diagonal da matriz diagonal são sempre números reais, o que torna a diagonalização especialmente útil em aplicações.
