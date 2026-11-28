## Integral definida

A integral definida possui propriedades algébricas que facilitam o cálculo e a manipulação de expressões envolvendo integrais. Nesta seção, apresentamos duas delas: o comportamento da integral quando os limites de integração são invertidos e a linearidade em relação à combinação de funções. A primeira propriedade diz respeito à orientação do intervalo de integração. Se trocarmos a ordem dos limites, o valor da integral muda de sinal, ou seja, $\int_a^b f(x)\,dx = -\int_b^a f(x)\,dx$. A segunda propriedade é a linearidade, que garante que a integral respeita a estrutura de combinações lineares de funções. Isso significa que $\int_a^b \bigl(af(x) + bg(x)\bigr)\,dx = a\int_a^b f(x)\,dx + b\int_a^b g(x)\,dx$. A tabela a seguir organiza essas duas propriedades de forma resumida.

| Propriedade | Enunciado |
| --- | --- |
| Inversão dos limites | Inverter os limites de integração troca o sinal da integral definida. |
| Linearidade | A integral de $af + bg$ é $a$ vezes a integral de $f$ mais $b$ vezes a integral de $g$. |

Observe que a linearidade vale para quaisquer constantes $a$ e $b$ reais, incluindo o caso em que uma delas é negativa. Já a inversão dos limites é útil quando queremos reescrever uma integral em uma ordem de limites mais conveniente, bastando lembrar de compensar a troca com a mudança de sinal.

## Integral definida

A integral definida é um dos conceitos centrais do Cálculo, e sua definição formal nasce a partir da ideia de aproximação por retângulos. Dada uma função $f$ definida em um intervalo $[a, b]$, podemos dividir esse intervalo em subintervalos e construir somas de Riemann, que somam as áreas de retângulos construídos sobre cada subintervalo.

- A integral definida de $f$ entre $a$ e $b$ é o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero.
- Para $f$ não negativa, a integral definida entre $a$ e $b$ é a área sob o gráfico de $f$ nesse intervalo.

Em notação, escrevemos essa integral como $\int_a^b f(x)\,dx$, em que $a$ e $b$ são os limites de integração. Quanto mais finos forem os subintervalos, melhor a soma de retângulos se aproxima do valor exato, e é justamente esse refinamento que o limite captura. Quando $f(x) \geq 0$ no intervalo, a interpretação geométrica é direta: o valor da integral corresponde à área da região limitada pelo gráfico de $f$, pelo eixo $x$ e pelas retas verticais em $a$ e $b$. Assim, o processo de limite que define a integral também explica por que ela mede áreas de regiões curvas com precisão.

## Integral definida

A integral definida é o objeto central do cálculo integral, e para calculá-la dispomos de diversas técnicas. Entre elas, destaca-se a integração por partes, que será apresentada a seguir.

- A integração por partes se baseia na regra do produto de derivadas.
- Ela diz que a integral de $u \, dv$ é $uv$ menos a integral de $v \, du$, ou seja, $\int u \, dv = uv - \int v \, du$.

A escolha de qual fator será tratado como $u$ e qual será tratado como $dv$ é fundamental para que a técnica seja útil. Em geral, busca-se escolher $u$ de modo que a nova integral $\int v \, du$ seja mais simples que a original. Assim, a integração por partes transforma uma integral em outra, esperançosamente mais fácil de resolver, e por isso é uma das ferramentas mais empregadas no cálculo de integrais.

## Integral definida

A integral definida possui propriedades que facilitam seu cálculo e interpretação, e duas delas merecem destaque: a propriedade aditiva e o valor médio de uma função.

- A integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$, ou seja, $\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx$.
- O valor médio de $f$ em $[a, b]$ é a integral de $f$ nesse intervalo dividida por $b - a$, isto é, $\dfrac{1}{b-a}\int_a^b f(x)\,dx$.

A propriedade aditiva permite dividir um intervalo de integração em subintervalos menores. Assim, se conhecemos as integrais de $f$ em $[a, b]$ e em $[b, c]$, obtemos diretamente a integral em $[a, c]$ somando esses dois resultados, desde que $b$ pertença ao intervalo $[a, c]$. Já o valor médio associa um número único à função no intervalo considerado. Ele é obtido dividindo a integral de $f$ em $[a, b]$ pelo comprimento do intervalo, $b - a$. Esse número representa o valor típico de $f$ no intervalo, distribuindo uniformemente o total acumulado pela integral ao longo de $[a, b]$.
