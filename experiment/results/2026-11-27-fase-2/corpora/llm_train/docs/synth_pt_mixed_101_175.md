## Autovalores e autovetores

O estudo de autovalores e autovetores parte de uma pergunta simples: quando a multiplicação por uma matriz age sobre um vetor apenas esticando ou encolhendo ele, sem mudar sua direção? Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor. Em outras palavras, o vetor $v$ é transformado pela matriz em um múltiplo escalar de si mesmo, e esse múltiplo é justamente o autovalor $\lambda$ associado. A exigência de que $v$ seja não nulo é essencial, pois sem ela a igualdade $Av = \lambda v$ seria trivialmente verdadeira para qualquer $\lambda$ com o vetor nulo, o que não traria informação alguma sobre a matriz. Assim, o par formado pelo autovetor e seu autovalor revela as direções privilegiadas da transformação linear representada por $A$.

## Autovalores e autovetores

O traço de uma matriz quadrada é a soma dos elementos da sua diagonal principal, e ele guarda uma relação importante com os autovalores. A tabela a seguir resume essa relação.

| Objeto | O que se considera | Resultado |
| --- | --- | --- |
| Autovalores de uma matriz | Soma, contados com multiplicidade | Igual ao traço da matriz |
| Traço da matriz | Soma dos elementos da diagonal principal | Coincide com a soma dos autovalores |

Em outras palavras, se uma matriz possui autovalores repetidos, cada um deles entra na soma tantas vezes quanto a sua multiplicidade algébrica. Assim, conhecer o traço permite verificar rapidamente a soma dos autovalores, contados com multiplicidade, sem precisar calculá-los individualmente. Essa relação é simétrica no sentido de que a soma dos autovalores, com multiplicidade, é exatamente o traço, e o traço é exatamente essa soma.

## Autovalores e autovetores

Para entender quando uma matriz pode ser levada a uma forma diagonal, o conceito central é o de diagonalização. Uma matriz $A$ de ordem $n \times n$ é chamada de diagonalizável quando possui $n$ autovetores linearmente independentes. Essa condição garante que a matriz possa ser escrita na forma $A = PDP^{-1}$, em que $D$ é uma matriz diagonal cujas entradas são os autovalores de $A$, e as colunas de $P$ são justamente os autovetores correspondentes. Nem toda matriz quadrada, porém, satisfaz essa condição, e é aí que entra uma classe muito importante de matrizes. A tabela a seguir resume os dois resultados fundamentais desta seção.

| Conceito | Enunciado |
| --- | --- |
| Matriz diagonalizável | Uma matriz $n \times n$ é diagonalizável quando possui $n$ autovetores linearmente independentes. |
| Matriz simétrica real | Toda matriz simétrica real tem apenas autovalores reais. |

Observe que o segundo resultado é uma garantia forte: como toda matriz simétrica real tem apenas autovalores reais, não há surpresas complexas ao trabalhar com esse tipo de matriz. Isso torna as matrizes simétricas reais particularmente agradáveis em aplicações, pois seus autovalores podem sempre ser tratados dentro do conjunto dos números reais, sem necessidade de recorrer aos números complexos.

## Autovalores e autovetores

Seja $A$ uma matriz quadrada. Um número $\lambda$ é autovalor de $A$ quando existe um vetor não nulo $v$ tal que $Av = \lambda v$. Para encontrar os autovalores, reescrevemos a equação como $(A - \lambda I)v = 0$, onde $I$ é a matriz identidade. Essa equação homogênea admite solução não trivial precisamente quando a matriz $A - \lambda I$ não é inversível, ou seja, quando seu determinante se anula. Assim, os autovalores de $A$ são as raízes do polinômio característico

$$p(\lambda) = \det(A - \lambda I).$$

Uma vez obtido um autovalor $\lambda$, os autovetores associados são as soluções não nulas do sistema $(A - \lambda I)v = 0$. Vale destacar uma propriedade fundamental desses vetores. Suponha que $\lambda_1 \neq \lambda_2$ sejam autovalores distintos de $A$, com autovetores $v_1$ e $v_2$ associados. Se existisse uma dependência linear $c_1 v_1 + c_2 v_2 = 0$ com coeficientes não ambos nulos, aplicaríamos $A$ e usaríamos $Av_i = \lambda_i v_i$ para obter

$$c_1 \lambda_1 v_1 + c_2 \lambda_2 v_2 = 0.$$

Comparando com a relação original e multiplicando por $(\lambda_1 - \lambda_2)$, concluímos que $c_1 = c_2 = 0$, uma contradição. Logo, autovetores associados a autovalores distintos são linearmente independentes.
