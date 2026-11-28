## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com probabilidade de sucesso $p$. Sua variância é dada por $n \, p \, (1-p)$, e essa expressão revela um comportamento importante: a variância da binomial é máxima quando $p = 1/2$. Isso ocorre porque o produto $p(1-p)$ atinge seu maior valor justamente nesse ponto, quando sucesso e fracasso são igualmente prováveis, e diminui à medida que $p$ se aproxima de $0$ ou de $1$. Existe ainda uma conexão clássica entre a binomial e outras distribuições. Quando $n$ é grande e $p$ é pequeno, de modo que o produto $n \, p$ permaneça moderado, calcular probabilidades binomiais diretamente pode ser trabalhoso. Nessas condições, a binomial é aproximada pela distribuição de Poisson de parâmetro $n \, p$. Essa aproximação é muito útil na prática, pois substitui o cálculo com potências e coeficientes binomiais por fórmulas mais simples, mantendo boa precisão justamente nos casos em que eventos raros são observados ao longo de muitas repetições. Em resumo, a variância da binomial depende de $p$ e é máxima em $p = 1/2$, enquanto a aproximação pela distribuição de Poisson de parâmetro $n \, p$ simplifica o estudo de situações com $n$ grande e $p$ pequeno.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ ensaios independentes, cada um com probabilidade de sucesso $p$. Nesse contexto, duas grandezas resumem bem o comportamento da variável: a média e a probabilidade de um valor exato. A tabela a seguir organiza essas duas informações centrais.

| Grandeza | Expressão | Interpretação |
| --- | --- | --- |
| Média | $n \cdot p$ | Valor esperado de sucessos nos $n$ ensaios |
| Probabilidade de exatamente $k$ sucessos | $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$ | Chance de obter precisamente $k$ sucessos |

A média de uma variável binomial é $n \cdot p$, o que mostra que o número esperado de sucessos cresce tanto com o número de ensaios quanto com a probabilidade de sucesso em cada ensaio. Já a probabilidade de exatamente $k$ sucessos na binomial é $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$, em que o termo $C(n, k)$ conta as maneiras de escolher os $k$ ensaios com sucesso, $p^k$ corresponde aos sucessos e $(1 - p)^{n - k}$ aos demais ensaios. Combinando as duas informações, é possível tanto localizar o valor típico da distribuição, dado por $n \cdot p$, quanto calcular a probabilidade associada a qualquer quantidade específica de sucessos por meio de $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$.

## Distribuição binomial

A distribuição binomial conta o número de sucessos em $n$ ensaios independentes com a mesma probabilidade $p$ de sucesso. Para entender a média e a variância dessa distribuição, vale a pena pensar em cada ensaio como uma variável indicadora que vale $1$ em caso de sucesso e $0$ em caso de fracasso. Cada indicadora tem média $p$ e variância $p(1-p)$, pois o valor quadrático médio se reduz a $p$. Como os ensaios são independentes, a variável binomial é a soma das $n$ indicadoras, e a variância de uma soma de variáveis independentes é a soma das variâncias. Somando $n$ vezes a mesma variância $p(1-p)$, obtemos

$$\operatorname{Var}(X) = n \cdot p \cdot (1 - p).$$

Esse resultado mostra que a dispersão do número de sucessos depende tanto do número de ensaios quanto da probabilidade de sucesso. Quando $p$ se aproxima de $0$ ou de $1$, o produto $p(1-p)$ diminui, e a contagem de sucessos se torna menos dispersa em torno de sua média.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ tentativas independentes, cada uma com a mesma probabilidade de sucesso $p$. Um caso particular importante dessa distribuição ocorre quando temos apenas uma tentativa, ou seja, quando $n = 1$. Nesse caso especial, a distribuição binomial coincide exatamente com a distribuição de Bernoulli, que modela um único ensaio com dois resultados possíveis, sucesso ou fracasso. Em outras palavras, a distribuição de Bernoulli é a binomial com $n = 1$, de modo que toda variável de Bernoulli pode ser vista como uma variável binomial com um único ensaio. Essa observação se conecta a uma propriedade útil de composição: se tomamos duas ou mais variáveis binomiais independentes, todas com a mesma probabilidade de sucesso $p$, então a soma delas também segue uma distribuição binomial. O parâmetro $n$ dessa distribuição resultante é igual à soma dos parâmetros $n$ das distribuições que foram somadas. Assim, por exemplo, somar uma binomial com $n = 1$ e outra com $n = 1$, ambas independentes e com o mesmo $p$, produz uma binomial com $n = 2$. Isso mostra que a binomial pode ser construída a partir de Bernoullis independentes, e que a operação de soma preserva a família binomial sempre que o parâmetro $p$ é comum a todas as parcelas.
