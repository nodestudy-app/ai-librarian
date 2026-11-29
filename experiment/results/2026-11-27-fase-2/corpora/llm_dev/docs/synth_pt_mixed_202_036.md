## Juros compostos

Nos juros compostos, os juros de cada período são incorporados ao capital e passam a render juros. Isso significa que, a cada período, o cálculo não incide apenas sobre o valor inicial, mas sobre o total acumulado até aquele momento, o que faz o capital crescer de forma cada vez mais acelerada.

- Nos juros compostos, os juros de cada período são incorporados ao capital e passam a render juros.
- Na capitalização contínua, o montante é o capital vezes $e$ elevado a taxa vezes tempo, ou seja, $M = C \cdot e^{i \cdot t}$.

A incorporação dos juros ao capital é justamente o que caracteriza o regime composto: em vez de serem pagos ou retirados ao fim de cada período, os juros são somados ao capital, e esse novo total passa a render juros no período seguinte. Assim, o rendimento de um período depende de todo o acúmulo anterior. Quando a capitalização é feita de maneira contínua, ou seja, quando os juros são incorporados de forma ininterrupta, o montante é obtido multiplicando-se o capital pela constante $e$ elevada ao produto da taxa pelo tempo. Essa expressão, $M = C \cdot e^{i \cdot t}$, é a forma contínua do crescimento por juros compostos, em que a incorporação constante dos juros ao capital está refletida no uso da base $e$.

## Autovalores e autovetores

Nesta seção, estudamos a noção de autovalor e autovetor de uma matriz $A$.

- Um autovetor de $A$ é um vetor não nulo $v$ tal que $Av = \lambda v$ para algum escalar $\lambda$, chamado autovalor.
- Zero é autovalor de uma matriz exatamente quando a matriz não é invertível.

A definição diz, portanto, que o vetor $v$, que precisa ser não nulo, é levado pela matriz $A$ em um múltiplo escalar de si mesmo, e esse escalar $\lambda$ recebe o nome de autovalor associado a $v$. Note que a condição $Av = \lambda v$ envolve tanto o vetor quanto o escalar, de modo que o autovetor e o autovalor aparecem sempre em par. Já a segunda afirmação estabelece uma equivalência: zero é autovalor de uma matriz se, e somente se, essa matriz não é invertível. Em outras palavras, quando a matriz é invertível, zero não pode ser autovalor; e, quando a matriz não é invertível, zero é necessariamente um autovalor. Essa equivalência conecta a noção de autovalor à propriedade de invertibilidade da matriz, mostrando que a existência do autovalor zero carrega informação precisa sobre a estrutura algébrica de $A$.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com probabilidade de sucesso $p$. Para trabalhar com essa distribuição, é essencial conhecer tanto a medida de dispersão quanto a forma de calcular probabilidades pontuais. Os pontos-chave são:

- A variância de uma variável binomial é $n \cdot p \cdot (1 - p)$.
- A probabilidade de obter exatamente $k$ sucessos é $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$.

A fórmula da variância mostra que a dispersão depende tanto do número de provas quanto da probabilidade de sucesso, atingindo seu maior valor quando $p$ se aproxima de $1/2$. Já a fórmula da probabilidade pontual combina o número de combinações possíveis de $k$ sucessos entre $n$ provas, dado por $C(n, k)$, com as potências de $p$ e de $(1 - p)$ que correspondem aos sucessos e aos fracassos, respectivamente. Observe que, na fórmula da probabilidade, o expoente $n - k$ indica o número de fracassos, de modo que $k$ e $n - k$ somam sempre $n$ provas. Dominar essas duas expressões permite caracterizar completamente o comportamento de uma variável binomial em termos de variabilidade e de probabilidades de valores exatos.

## Autovalores e autovetores

Sejam $\lambda_1, \lambda_2, \ldots, \lambda_n$ os autovalores de uma matriz $A$ de ordem $n$, contados com multiplicidade. O polinômio característico de $A$ pode ser escrito na forma fatorada

$$p(\lambda) = \det(\lambda I - A) = (\lambda - \lambda_1)(\lambda - \lambda_2)\cdots(\lambda - \lambda_n).$$

Avaliando esse polinômio em $\lambda = 0$, obtemos

$$p(0) = \det(-A) = (-1)^n \det A = (-1)^n \lambda_1 \lambda_2 \cdots \lambda_n.$$

Dividindo ambos os membros por $(-1)^n$, concluímos que o produto dos autovalores de $A$, contados com multiplicidade, é igual ao determinante de $A$:

$$\lambda_1 \lambda_2 \cdots \lambda_n = \det A.$$

Por outro lado, o coeficiente de $\lambda^{n-1}$ no polinômio característico é igual a $-\operatorname{tr}(A)$, onde $\operatorname{tr}(A)$ denota o traço de $A$, isto é, a soma dos elementos da diagonal principal. Na forma fatorada, esse mesmo coeficiente é $-(\lambda_1 + \lambda_2 + \cdots + \lambda_n)$. Comparando as duas expressões, obtemos

$$\lambda_1 + \lambda_2 + \cdots + \lambda_n = \operatorname{tr}(A).$$

Assim, a soma dos autovalores de $A$, contados com multiplicidade, é igual ao traço de $A$. Essas duas relações fornecem uma verificação rápida de cálculos de autovalores: basta conferir se o produto e a soma dos valores encontrados coincidem, respectivamente, com o determinante e com o traço da matriz.
