## Autovalores e autovetores

Nesta seção, estudamos o conceito de autovalores e autovetores de uma matriz quadrada $A$. A ideia central é procurar direções que a transformação associada a $A$ apenas escala, sem alterar sua direção.

- Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor.
- Os autovalores de $A$ são as raízes do polinômio característico $\det(A - \lambda I)$.
- Toda matriz simétrica real tem apenas autovalores reais.

Observe que a definição exige que o vetor $v$ seja não nulo, pois o vetor nulo satisfaria trivialmente a igualdade para qualquer escalar. Já o escalar $\lambda$, que multiplica o autovetor pela ação da matriz, recebe o nome de autovalor, e é ele que caracteriza o fator de escala na direção de $v$. Para encontrar esses escalares, recorremos ao polinômio característico. Como $Av = \lambda v$ pode ser reescrito como $(A - \lambda I)v = 0$, a existência de um vetor não nulo $v$ nessa condição está ligada ao determinante da matriz $A - \lambda I$. Assim, os autovalores de $A$ são exatamente as raízes da equação $\det(A - \lambda I) = 0$, que é o polinômio característico. Uma vez encontrado um autovalor $\lambda$, o autovetor correspondente é obtido resolvendo o sistema homogêneo $(A - \lambda I)v = 0$. Há ainda um resultado importante sobre matrizes simétricas: toda matriz simétrica real tem apenas autovalores reais. Isso garante que, ao calcular as raízes do polinômio característico de uma matriz simétrica com entradas reais, não surgirão autovalores complexos, o que simplifica bastante a análise dessas matrizes em diversas aplicações.

## Autovalores e autovetores

Seja $A$ uma matriz quadrada e suponha que existam um escalar $\lambda$ e um vetor $v \neq 0$ tais que $Av = \lambda v$. Isso significa que $(A - \lambda I)v = 0$, e como $v$ é não nulo, a matriz $A - \lambda I$ deve ser singular. Em particular, tomando $\lambda = 0$, vemos que $0$ é autovalor de $A$ exatamente quando existe $v \neq 0$ com $Av = 0$, ou seja, exatamente quando $A$ não é invertível.

$$Av = 0v = 0 \quad \Longleftrightarrow \quad \ker(A) \neq \{0\} \quad \Longleftrightarrow \quad A \text{ não é invertível}.$$

Esse critério é útil, por exemplo, para decidir rapidamente se uma matriz singular possui o autovalor nulo. Passemos agora à soma dos autovalores. O polinômio característico de $A$ pode ser escrito como $p(\lambda) = \det(A - \lambda I)$, e suas raízes, contadas com multiplicidade, são precisamente os autovalores de $A$. Quando desenvolvemos esse determinante, o coeficiente de $\lambda^{n-1}$ é dado por $-\operatorname{tr}(A)$, onde $\operatorname{tr}(A)$ denota o traço, isto é, a soma dos elementos da diagonal principal.

$$p(\lambda) = \lambda^n - \operatorname{tr}(A)\,\lambda^{n-1} + \cdots + (-1)^n \det(A).$$

Pelas relações de Viète, a soma das raízes de um polinômio mônico é o oposto do coeficiente do termo de grau $n-1$. Consequentemente, a soma dos autovalores de $A$, contados com multiplicidade, é igual ao seu traço. Resta considerar a independência linear. Suponha que $v_1, \dots, v_k$ sejam autovetores associados a autovalores distintos $\lambda_1, \dots, \lambda_k$. Uma relação de dependência linear $\sum_{i=1}^{k} c_i v_i = 0$ pode ser combinada com a relação obtida aplicando $A$ a ambos os lados, a saber, $\sum_{i=1}^{k} c_i \lambda_i v_i = 0$. Subtraindo $\lambda_1$ vezes a primeira relação da segunda, o termo em $v_1$ desaparece, restando uma relação de dependência envolvendo apenas $v_2, \dots, v_k$. Repetindo esse argumento por indução, concluímos que todos os coeficientes $c_i$ são nulos. Portanto, autovetores associados a autovalores distintos são linearmente independentes.

## Autovalores e autovetores

O estudo de autovalores e autovetores ganha grande parte de sua importância pela possibilidade de diagonalizar matrizes. Nesse contexto, o conceito central é o de diagonalizabilidade, que pode ser caracterizado em termos dos autovetores da matriz.

- Uma matriz $n \times n$ é diagonalizável quando possui $n$ autovetores linearmente independentes.
- Quando isso ocorre, esses $n$ autovetores linearmente independentes formam uma base adequada para o espaço em questão.

Esse critério mostra que a existência de uma base de autovetores é exatamente o que garante a diagonalização. Assim, dada uma matriz quadrada de ordem $n$, a pergunta sobre sua diagonalizabilidade se reduz a verificar se é possível encontrar $n$ autovetores linearmente independentes. Em resumo, a quantidade de autovetores linearmente independentes é o fator decisivo: ter $n$ deles é a condição que torna a matriz diagonalizável.

## Autovalores e autovetores

Dado um operador linear representado por uma matriz quadrada $A$, é natural perguntar quais vetores não nulos são levados por $A$ em múltiplos escalares de si mesmos. Esses vetores são os autovetores de $A$, e os escalares correspondentes são os autovalores. Uma relação fundamental entre os autovalores e o determinante da matriz está resumida na tabela a seguir.

| Objeto | Propriedade |
|---|---|
| Autovalores de $A$ | Contados com multiplicidade, seu produto é igual ao determinante de $A$ |
| Determinante de $A$ | Igual ao produto dos autovalores, contados com multiplicidade |

Em símbolos, se $\lambda_1, \lambda_2, \dots, \lambda_n$ são os autovalores de $A$, contados com multiplicidade, então $\det(A) = \lambda_1 \lambda_2 \cdots \lambda_n$. Essa identidade é útil em ambas as direções: conhecendo os autovalores, obtemos o determinante sem expandi-lo diretamente, e conhecendo o determinante, obtemos uma verificação para os autovalores calculados.
