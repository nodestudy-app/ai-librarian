## Produto interno bruto

O produto interno bruto é um dos principais indicadores utilizados para medir o desempenho econômico de um país. No entanto, para comparar o nível de riqueza entre países ou regiões com populações de tamanhos muito diferentes, costuma-se utilizar o PIB per capita. O PIB per capita é o PIB dividido pela população, ou seja, $\text{PIB per capita} = \frac{\text{PIB}}{\text{população}}$. Esse indicador expressa, em média, quanto do produto gerado pela economia corresponde a cada habitante. Assim, se dois países tiverem o mesmo PIB, mas populações distintas, o país com menor população apresentará um PIB per capita mais elevado. Por essa razão, o PIB per capita é frequentemente empregado em análises que buscam comparar o padrão de vida entre diferentes economias, complementando a informação fornecida pelo PIB total.

## Distribuição binomial

A distribuição binomial descreve uma situação em que realizamos $n$ ensaios independentes, cada um com a mesma probabilidade $p$ de sucesso, e contamos o número total de sucessos obtidos. Se $X$ é essa contagem, escrevemos $X \sim \operatorname{Bin}(n, p)$. Para entender por que a contagem segue essa lei, observe que cada sequência de resultados com exatamente $k$ sucessos tem probabilidade $p^k (1-p)^{n-k}$, pois os ensaios são independentes e todos têm a mesma probabilidade $p$. Como existem $\binom{n}{k}$ sequências desse tipo, obtemos

$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad k = 0, 1, \dots, n.$$

A soma das probabilidades sobre todos os valores possíveis de $k$ é

$$\sum_{k=0}^{n} \binom{n}{k} p^k (1-p)^{n-k} = \bigl(p + (1-p)\bigr)^n = 1,$$

pelo binômio de Newton, o que confirma que se trata de uma distribuição de probabilidade. Uma propriedade importante é a seguinte: se $X_1, X_2, \dots, X_m$ são variáveis binomiais independentes, todas com o mesmo parâmetro $p$, então a soma

$$Y = X_1 + X_2 + \cdots + X_m$$

também é binomial com o mesmo $p$, e o parâmetro $n$ de $Y$ é a soma dos parâmetros $n$ das variáveis somadas. Isso acontece porque somar contagens de sucessos em grupos independentes de ensaios equivale a contar sucessos em todos os ensaios de uma vez, já que todos compartilham a mesma probabilidade $p$.

## Circuitos elétricos

Os circuitos elétricos podem ser analisados por meio de algumas relações fundamentais que conectam grandezas como corrente, tensão e resistência. A primeira delas diz respeito ao comportamento das correntes em um ponto de conexão do circuito. Pela lei dos nós de Kirchhoff, a soma das correntes que chegam a um nó é igual à soma das que saem. Essa ideia reflete a conservação da carga: o que entra em um nó deve sair integralmente dele, sem acúmulo nem perda. Já a relação entre tensão e corrente em um resistor é descrita pela lei de Ohm. Ela diz que a tensão em um resistor é a resistência vezes a corrente, ou seja, $V = R \cdot i$. Com essa expressão, conhecendo dois dos três valores envolvidos, é possível determinar o terceiro.

- Pela lei dos nós de Kirchhoff, a soma das correntes que chegam a um nó é igual à soma das que saem.
- A lei de Ohm diz que a tensão em um resistor é a resistência vezes a corrente: $V = R \cdot i$.
- Resistores em série somam suas resistências: $R_{eq} = R_1 + R_2 + \cdots + R_n$.

Quando vários resistores estão ligados em série, ou seja, percorridos pela mesma corrente, suas resistências somam-se para formar a resistência equivalente do trecho. Assim, um conjunto de resistores em série pode ser tratado como um único resistor cuja resistência é a soma das resistências individuais. Combinando essas três ferramentas, é possível resolver boa parte dos circuitos simples: aplicam-se as leis de Kirchhoff para relacionar as correntes nos nós, usa-se a lei de Ohm para ligar tensões e correntes em cada elemento, e simplificam-se os resistores em série pela soma de suas resistências.

## Integral definida

A integral definida de uma função $f$ no intervalo de $a$ a $b$, denotada por $\int_a^b f(x)\,dx$, pode ser interpretada geometricamente de maneira muito intuitiva. Quando $f$ é uma função não negativa, essa integral representa exatamente a área sob o gráfico de $f$ no intervalo considerado, ou seja, a região limitada pelo gráfico da função, pelo eixo $x$ e pelas retas verticais nos extremos do intervalo. Essa interpretação como área é o ponto de partida para compreender o significado da integral definida. Nem toda função, porém, possui integral definida em um dado intervalo, e é importante saber quando o cálculo é possível. A garantia vem de um resultado fundamental: toda função contínua em um intervalo fechado é integrável nesse intervalo. Assim, se $f$ é contínua em $[a, b]$, podemos ter certeza de que $\int_a^b f(x)\,dx$ existe, o que torna as funções contínuas o caso mais conveniente na prática. Além disso, a notação da integral definida envolve dois limites de integração, e a ordem em que eles aparecem tem consequência direta no resultado. Inverter os limites de integração troca o sinal da integral definida, o que significa que $\int_b^a f(x)\,dx = -\int_a^b f(x)\,dx$. Em particular, quando os limites coincidem, a integral vale zero, pois o sinal se anula com a inversão. O quadro a seguir resume essas três informações essenciais.

| Aspecto | Enunciado |
| --- | --- |
| Interpretação geométrica | Para $f$ não negativa, $\int_a^b f(x)\,dx$ é a área sob o gráfico de $f$ entre $a$ e $b$. |
| Existência | Toda função contínua em um intervalo fechado é integrável nesse intervalo. |
| Inversão dos limites | Inverter os limites de integração troca o sinal da integral definida. |

Com esses três pontos em mente, você já possui a base conceitual necessária para avançar no estudo da integral definida e de suas aplicações.
