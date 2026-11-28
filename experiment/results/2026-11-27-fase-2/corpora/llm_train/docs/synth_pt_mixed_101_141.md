## Autovalores e autovetores

Seja $A$ uma matriz quadrada. Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor. Para encontrar os autovalores, reescrevemos a equação na forma

$$ (A - \lambda I)v = 0, $$

em que $I$ é a matriz identidade. Como $v$ deve ser não nulo, o sistema homogêneo acima precisa ter solução não trivial, o que ocorre quando o determinante de $A - \lambda I$ se anula. Resolvendo essa equação em $\lambda$, obtemos os autovalores e, para cada um deles, resolvemos o sistema para achar os autovetores correspondentes. Uma propriedade fundamental é que autovetores associados a autovalores distintos são linearmente independentes. De fato, suponha que $v_1$ e $v_2$ sejam autovetores associados a autovalores distintos $\lambda_1 \neq \lambda_2$ e que exista uma relação $c_1 v_1 + c_2 v_2 = 0$. Aplicando $A$ e usando $Av_i = \lambda_i v_i$, obtemos $c_1 \lambda_1 v_1 + c_2 \lambda_2 v_2 = 0$. Subtraindo $\lambda_2$ vezes a primeira relação da segunda, segue que $c_1(\lambda_1 - \lambda_2)v_1 = 0$, e como $\lambda_1 \neq \lambda_2$ e $v_1 \neq 0$, concluímos que $c_1 = 0$; analogamente, $c_2 = 0$. Portanto, os vetores são linearmente independentes. Outro resultado importante diz respeito às matrizes simétricas reais, isto é, matrizes $A$ com $A = A^T$. Toda matriz simétrica real tem apenas autovalores reais. Isso garante que, ao trabalhar com tais matrizes, a equação característica produz somente soluções reais, o que simplifica a análise e assegura que os autovetores possam ser escolhidos em espaços reais.

## Autovalores e autovetores

Seja $A$ uma matriz $n \times n$. Para encontrar os autovalores de $A$, procuramos os escalares $\lambda$ para os quais existe um vetor não nulo $v$ satisfazendo $Av = \lambda v$. Reescrevendo essa condição como $(A - \lambda I)v = 0$, vemos que ela só pode ter solução não trivial quando a matriz $A - \lambda I$ não é invertível, ou seja, quando seu determinante se anula. Assim, os autovalores de $A$ são exatamente as raízes do polinômio característico

$$p(\lambda) = \det(A - \lambda I).$$

Como $p(\lambda)$ é um polinômio de grau $n$, esse procedimento produz, contando as multiplicidades, $n$ autovalores, possivelmente complexos. Uma vez conhecidos os autovalores, podemos nos perguntar se a matriz admite uma base de autovetores. É aqui que entra a noção de diagonalização: uma matriz $n \times n$ é diagonalizável quando possui $n$ autovetores linearmente independentes. Nesse caso, tomando esses autovetores como colunas de uma matriz invertível $P$, obtemos $P^{-1}AP$ diagonal, com os autovalores na diagonal principal. Portanto, a existência de $n$ autovetores linearmente independentes é precisamente o que garante que a matriz possa ser levada a uma forma diagonal. Os autovalores também carregam informação sobre o determinante da matriz. De fato, o polinômio característico pode ser fatorado em termos de suas raízes, e avaliá-lo em $\lambda = 0$ fornece

$$\det(A) = \prod_{i=1}^{n} \lambda_i.$$

Ou seja, o produto dos autovalores de $A$, contados com multiplicidade, é igual ao seu determinante. Esse resultado oferece uma verificação rápida: se algum autovalor é nulo, o determinante também é nulo, e a matriz não é invertível.

## Autovalores e autovetores

O traço de uma matriz quadrada é a soma dos elementos da sua diagonal principal, e ele guarda uma relação importante com os autovalores. A tabela a seguir resume essa relação.

| Objeto | O que se considera | Resultado |
| --- | --- | --- |
| Autovalores de uma matriz | Soma, contados com multiplicidade | Igual ao traço da matriz |
| Traço da matriz | Soma dos elementos da diagonal principal | Coincide com a soma dos autovalores |

Em outras palavras, se uma matriz possui autovalores repetidos, cada um deles entra na soma tantas vezes quanto a sua multiplicidade algébrica. Assim, conhecer o traço permite verificar rapidamente a soma dos autovalores, contados com multiplicidade, sem precisar calculá-los individualmente. Essa relação é simétrica no sentido de que a soma dos autovalores, com multiplicidade, é exatamente o traço, e o traço é exatamente essa soma.

## Autovalores e autovetores

Os autovalores de uma matriz estão diretamente ligados à sua invertibilidade. A relação central que devemos observar é a seguinte.

| Propriedade da matriz | Conclusão sobre o autovalor zero |
|---|---|
| A matriz é invertível | Zero não é autovalor |
| A matriz não é invertível | Zero é autovalor |

Em outras palavras, zero é autovalor de uma matriz exatamente quando a matriz não é invertível. Trata-se de uma equivalência, pois vale nos dois sentidos: se a matriz não é invertível, então zero é seu autovalor, e se zero é autovalor, então a matriz não é invertível. Note que a tabela expressa essa dupla implicação por meio de suas duas linhas, cada uma correspondendo a um dos sentidos da equivalência. Assim, para decidir se $0$ é autovalor de uma matriz, basta verificar se ela é invertível ou não.
