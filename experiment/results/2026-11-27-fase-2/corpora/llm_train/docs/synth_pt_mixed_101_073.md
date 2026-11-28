## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ tentativas independentes, cada uma com a mesma probabilidade de sucesso $p$. Nesse contexto, a probabilidade de obtermos exatamente $k$ sucessos é dada por $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$. Essa fórmula combina duas ideias: o coeficiente binomial $C(n, k)$ conta de quantas maneiras diferentes os $k$ sucessos podem ocorrer entre as $n$ tentativas, enquanto o fator $p^k \cdot (1 - p)^{n - k}$ corresponde à probabilidade de uma sequência específica com $k$ sucessos e $n - k$ fracassos. Além da probabilidade de valores individuais, a distribuição binomial também possui uma medida de tendência central muito útil. A média de uma variável binomial é $n \cdot p$, o que significa que o valor esperado de sucessos cresce tanto com o número de tentativas quanto com a probabilidade de sucesso em cada tentativa. Assim, conhecendo apenas $n$ e $p$, conseguimos tanto calcular probabilidades pontuais quanto antecipar o número médio de sucessos esperado em um experimento binomial.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com probabilidade de sucesso $p$. Para uma variável aleatória $X$ com essa distribuição, a variância é dada por $n \cdot p \cdot (1 - p)$, expressão que mostra como a dispersão dos resultados depende tanto do número de provas quanto da probabilidade de sucesso em cada uma delas. Os principais pontos desta seção são:

- A variância de uma variável binomial é $n \cdot p \cdot (1 - p)$.
- Quando $n$ é grande e $p$ é pequeno, a distribuição binomial pode ser aproximada pela distribuição de Poisson com parâmetro $n \cdot p$.
- A distribuição de Bernoulli corresponde ao caso particular da binomial com $n = 1$.

A aproximação pela distribuição de Poisson é especialmente útil em situações práticas em que se conta a ocorrência de eventos raros em um grande número de provas, pois evita cálculos combinatórios pesados. Nesse regime, o parâmetro da Poisson é o produto $n \cdot p$, que representa o número esperado de sucessos. Já a relação com a distribuição de Bernoulli decorre de uma escolha natural de convenção: quando há apenas uma prova, ou seja, $n = 1$, a binomial se reduz exatamente à distribuição de Bernoulli, que descreve um único resultado que pode ser sucesso ou fracasso. Assim, a Bernoulli pode ser vista como o bloco elementar a partir do qual a binomial é construída, e a fórmula da variância permanece coerente nesse caso, pois com $n = 1$ ela se torna $p \cdot (1 - p)$.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com probabilidade de sucesso $p$. Se $X \sim \text{Bin}(n, p)$, sua variância é dada por $\operatorname{Var}(X) = n p (1 - p)$. Essa expressão revela um comportamento importante: a variância da binomial é máxima quando $p = 1/2$. De fato, a função $p(1-p)$ é uma parábola invertida cujo ponto mais alto ocorre exatamente em $p = 1/2$, onde a variância vale $n/4$. À medida que $p$ se aproxima de $0$ ou de $1$, o produto $p(1-p)$ diminui e a variância se torna cada vez menor, refletindo o fato de que, nesses extremos, o número de sucessos é mais previsível. Outra propriedade útil diz respeito à combinação de variáveis binomiais. A soma de binomiais independentes com o mesmo $p$ é binomial, com $n$ igual à soma dos $n$. Assim, se $X \sim \text{Bin}(n_1, p)$ e $Y \sim \text{Bin}(n_2, p)$ são independentes, então $X + Y \sim \text{Bin}(n_1 + n_2, p)$. Esse resultado de aditividade é frequentemente usado para simplificar cálculos, pois permite tratar a soma de várias contagens de sucessos como uma única variável binomial, desde que a probabilidade de sucesso seja comum a todas elas e as variáveis sejam independentes.

## Distribuição binomial

A distribuição binomial é um modelo fundamental para situações em que repetimos um mesmo experimento várias vezes. Ela conta o número de sucessos em $n$ ensaios independentes com a mesma probabilidade $p$ de sucesso. Para organizar os elementos envolvidos, considere a tabela a seguir.

| Elemento | Papel no modelo |
| --- | --- |
| $n$ | número de ensaios independentes realizados |
| $p$ | probabilidade de sucesso, igual em todos os ensaios |
| Variável de interesse | número de sucessos contados nos $n$ ensaios |

Cada ensaio deve ser independente dos demais, de modo que o resultado de um não influencia o resultado de outro. Além disso, a probabilidade $p$ de sucesso deve ser a mesma em todos os ensaios, garantindo a homogeneidade das repetições. Sob essas condições, a distribuição binomial descreve a contagem de quantos sucessos ocorrem ao longo dos $n$ ensaios, sendo essa contagem a grandeza de interesse do modelo.
