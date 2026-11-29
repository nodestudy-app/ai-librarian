## Integral definida

A integral definida de uma função $f$ entre $a$ e $b$ pode ser compreendida a partir de duas ideias complementares, apresentadas a seguir.

| Aspecto | Enunciado |
|---|---|
| Definição da integral | A integral definida de $f$ entre $a$ e $b$ é o limite das somas de Riemann quando a maior largura dos subintervalos tende a zero. |
| Propriedade dos limites de integração | Inverter os limites de integração troca o sinal da integral definida. |

A primeira ideia constrói a integral a partir de aproximações: dividimos o intervalo $[a, b]$ em subintervalos, formamos as somas de Riemann e tomamos o limite quando a maior largura dos subintervalos tende a zero, obtendo assim o valor de $\int_a^b f(x)\,dx$. A segunda ideia descreve como a integral se comporta diante da ordem dos limites: se trocamos $a$ e $b$, o sinal da integral definida se inverte, de modo que $\int_b^a f(x)\,dx = -\int_a^b f(x)\,dx$. Essas duas informações se conectam naturalmente, pois a definição via somas de Riemann fixa o sentido do intervalo de $a$ a $b$, e a propriedade dos limites indica o que ocorre quando esse sentido é percorrido ao contrário.

## Integral definida

A integral definida possui uma interpretação geométrica fundamental: quando $f$ é não negativa, a integral definida entre $a$ e $b$ representa a área sob o gráfico de $f$ nesse intervalo. Essa conexão entre o cálculo e a noção de área é um dos pontos de partida mais importantes do estudo das integrais. Além da interpretação geométrica, existem técnicas que permitem calcular integrais de forma mais eficiente. A tabela a seguir organiza os dois conceitos centrais desta seção.

| Conceito | Base ou interpretação | Enunciado |
|---|---|---|
| Integração por partes | Regra do produto | A integral de $u\,dv$ é $uv$ menos a integral de $v\,du$ |
| Integral definida de $f$ não negativa | Área sob o gráfico | A integral definida entre $a$ e $b$ é a área sob o gráfico de $f$ nesse intervalo |

A integração por partes, como indicado na tabela, baseia-se na regra do produto da derivada. Em símbolos, ela diz que $\int u\,dv = uv - \int v\,du$, o que permite transformar uma integral em outra, esperançosamente mais simples. Já a interpretação da integral definida como área vale quando a função $f$ é não negativa, isto é, quando seu gráfico não fica abaixo do eixo horizontal no intervalo considerado. Nesse caso, $\int_a^b f(x)\,dx$ mede exatamente a área sob o gráfico de $f$ entre $a$ e $b$.

## Integral definida

A integral definida de uma função $f$ em um intervalo $[a, b]$ é um dos conceitos centrais do Cálculo, pois permite quantizar grandezas como áreas e valores acumulados ao longo de um intervalo. Uma propriedade fundamental desse conceito é a aditividade em relação ao intervalo de integração. Se $c$ é um ponto tal que o intervalo de $a$ a $c$ pode ser decomposto passando por $b$, então a integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$, ou seja, $\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx$. Essa propriedade expressa a ideia intuitiva de que o valor acumulado em um intervalo maior pode ser obtido somando os valores acumulados em partes consecutivas desse intervalo. Quanto à existência da integral, vale destacar um resultado que garante quando o processo de integração é possível. Toda função contínua em um intervalo fechado é integrável nesse intervalo. Assim, ao trabalhar com funções contínuas em intervalos fechados, podemos ter a segurança de que a integral definida existe, e a propriedade de aditividade nos permite calcular integrais em intervalos extensos a partir de subintervalos menores.

## Integral definida

A integral definida possui uma propriedade fundamental de álgebra, conhecida como linearidade, que facilita o cálculo de integrais de funções construídas a partir de outras.

- A integral definida é linear: a integral de $af + bg$ é igual a $a$ vezes a integral de $f$ mais $b$ vezes a integral de $g$.
- Essa propriedade vale para constantes $a$ e $b$ quaisquer, o que permite retirar fatores constantes de dentro da integral e separar somas de funções.
- A linearidade é útil porque reduz o cálculo de integrais de expressões mais complicadas a integrais de funções mais simples.

Outra noção importante associada à integral definida é a de valor médio de uma função em um intervalo.

- O valor médio de $f$ em $[a, b]$ é a integral de $f$ nesse intervalo dividida por $b - a$, ou seja, $\dfrac{1}{b-a}\int_a^b f(x)\,dx$.
- Intuitivamente, esse valor representa a altura de um retângulo sobre $[a, b]$ cuja área coincide com a área sob o gráfico de $f$.
- Observe que a divisão por $b - a$ faz sentido quando $a < b$, garantindo que o valor médio seja uma média genuína dos valores da função no intervalo.

Em resumo, a linearidade simplifica o cálculo de integrais, enquanto o valor médio fornece uma medida representativa do comportamento de $f$ em $[a, b]$.
