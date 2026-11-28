## Integral definida

A integral definida surge quando queremos medir o acúmulo de uma função $f$ ao longo de um intervalo $[a, b]$. A ideia central é dividir o intervalo em subintervalos, formar as somas de Riemann e tomar um limite. A tabela a seguir resume os dois conceitos fundamentais desta seção.

| Conceito | Definição |
| --- | --- |
| Integral definida | A integral definida de $f$ entre $a$ e $b$ é o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero. |
| Valor médio | O valor médio de $f$ em $[a, b]$ é a integral de $f$ nesse intervalo dividida por $b - a$. |

Observe que a integral definida é, portanto, um limite: à medida que a maior largura dos subintervalos se aproxima de zero, as somas de Riemann se aproximam de um valor fixo, que é justamente a integral. Em símbolos, escrevemos $\int_a^b f(x)\,dx$ para esse limite. Já o valor médio conecta a integral com a noção intuitiva de média de uma função. Como a integral de $f$ em $[a, b]$ acumula os valores de $f$ no intervalo, dividir esse resultado por $b - a$ produz o valor médio de $f$ nesse mesmo intervalo.

## Integral definida

A integral definida possui uma propriedade fundamental conhecida como linearidade, que a torna uma ferramenta muito prática no cálculo. Essa propriedade diz que a integral de uma combinação linear de funções pode ser calculada integrando cada função separadamente e depois combinando os resultados. Em símbolos, temos que $\int_a^b (af(x) + bg(x))\,dx = a\int_a^b f(x)\,dx + b\int_a^b g(x)\,dx$, onde $a$ e $b$ são constantes reais. Isso significa que constantes multiplicativas podem ser retiradas da integral, e que a integral de uma soma de funções é a soma das integrais de cada uma delas. Graças à linearidade, cálculos que envolvem expressões mais complicadas podem ser decompostos em partes mais simples. Outra propriedade importante envolve os limites de integração. Quando invertemos a ordem dos limites, ou seja, trocamos o limite superior pelo inferior e vice-versa, o sinal da integral definida é trocado. Em símbolos, $\int_a^b f(x)\,dx = -\int_b^a f(x)\,dx$. Essa relação é muito útil em situações em que os limites aparecem em ordem contrária à desejada, pois permite reescrever a integral sem alterar seu valor, apenas ajustando o sinal de forma adequada.

## Integral definida

A integral definida de uma função $f$ entre os limites $a$ e $b$ aparece em situações geométricas muito naturais. Quando $f$ é não negativa, essa integral corresponde exatamente à área sob o gráfico de $f$ no intervalo entre $a$ e $b$. Já quando o objetivo é calcular a integral, uma das ferramentas disponíveis é a integração por partes, que se baseia na regra do produto e diz que a integral de $u\,dv$ é $uv$ menos a integral de $v\,du$. A tabela a seguir organiza essas duas ideias centrais do estudo das integrais.

| Conceito | O que estabelece | Interpretação ou uso |
| --- | --- | --- |
| Integral definida entre $a$ e $b$ | Para $f$ não negativa, é a área sob o gráfico de $f$ nesse intervalo | Conecta o cálculo integral com a geometria do gráfico |
| Integração por partes | Baseia-se na regra do produto | A integral de $u\,dv$ é $uv$ menos a integral de $v\,du$ |

Perceba que a primeira linha da tabela descreve o significado geométrico da integral definida, enquanto a segunda descreve uma técnica de cálculo. Assim, o estudante tem de um lado a interpretação da integral como área e, de outro, um método prático para determiná-la quando necessário.

## Integral definida

A integral definida de uma função $f$ em um intervalo pode ser decomposta em partes menores, desde que o ponto de divisão pertença ao intervalo considerado. Essa ideia é conhecida como propriedade da aditividade em relação ao intervalo de integração. De modo preciso, a integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$, ou seja, $\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx$. Em palavras, isso significa que, ao integrar de $a$ até $c$, podemos passar pelo ponto intermediário $b$ e somar as contribuições de cada trecho. O resultado final é exatamente o mesmo que calcular a integral diretamente no intervalo completo. Essa propriedade é muito útil em cálculos práticos, pois permite dividir intervalos complicados em subintervalos mais simples, facilitando a avaliação da integral definida.
