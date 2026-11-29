## Integral definida

A integral definida é uma ferramenta central do cálculo, e duas questões naturais a seu respeito são quando ela existe e como ela se relaciona com os valores da função. A resposta à primeira questão é dada por um resultado fundamental: toda função contínua em um intervalo fechado é integrável nesse intervalo. Isso significa que, se $f$ é contínua em $[a, b]$, então a integral $\int_a^b f(x)\,dx$ existe, o que garante que o processo de integração é sempre possível nessas condições. Já a segunda questão leva à noção de valor médio de uma função. O valor médio de $f$ em $[a, b]$ é a integral de $f$ nesse intervalo dividida por $b - a$, ou seja, $\dfrac{1}{b-a}\int_a^b f(x)\,dx$. Esse valor resume, com um único número, o comportamento de $f$ ao longo do intervalo. A tabela a seguir organiza essas duas informações.

| Questão | Resposta |
| --- | --- |
| Quando uma função é integrável? | Toda função contínua em um intervalo fechado é integrável nesse intervalo. |
| Como calcular o valor médio de $f$ em $[a, b]$? | O valor médio é a integral de $f$ no intervalo dividida por $b - a$. |

Observe que a integrabilidade garantida pela continuidade é justamente o que permite definir o valor médio, pois esse valor depende da existência da integral no intervalo.

## Juros compostos

No regime de juros compostos, os juros de cada período são calculados sobre o montante acumulado, e não apenas sobre o capital inicial. Por isso, a capitalização em períodos menores produz, ao final de um ano, uma taxa maior que a simples multiplicação da taxa mensal por doze. A tabela a seguir resume a relação entre a taxa mensal e sua equivalente anual nesse regime.

| Período da taxa | Valor da taxa |
| --- | --- |
| Mensal | $1\%$ |
| Anual equivalente | cerca de $12{,}68\%$ |

Assim, uma taxa de $1\%$ ao mês corresponde, em juros compostos, a uma taxa anual equivalente de cerca de $12{,}68\%$. Essa equivalência é obtida capitalizando-se a taxa mensal ao longo dos doze meses do ano, o que evidencia o efeito do crescimento exponencial dos juros compostos em relação à capitalização simples.

## Polinômio de Taylor

Seja $f$ uma função que admite derivadas em torno de um ponto $a$. A ideia central é aproximar $f$ nas vizinhanças de $a$ por um polinômio que reproduza o comportamento local da função. Para que a aproximação seja a melhor possível, exigimos que o polinômio e a função tenham o mesmo valor em $a$ e que suas derivadas coincidam nesse ponto, até a ordem do polinômio. Essa exigência determina completamente os coeficientes. De fato, se derivamos o polinômio $k$ vezes e avaliamos em $a$, todos os termos de grau maior que $k$ desaparecem, e o termo de grau $k$ contribui com o coeficiente multiplicado por $k!$. Assim, para que a $k$-ésima derivada do polinômio em $a$ coincida com a de $f$, o coeficiente do termo de grau $k$ deve ser a $k$-ésima derivada de $f$ em $a$ dividida por $k$ fatorial. Com isso, o polinômio de Taylor de grau $n$ de $f$ em torno de $a$ fica escrito como

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}\,(x-a)^k.$$

Cada parcela desse somatório carrega o coeficiente $\dfrac{f^{(k)}(a)}{k!}$, exatamente como discutido acima, e a potência $(x-a)^k$ mede o afastamento do ponto $a$. Um caso particular importante ocorre quando tomamos $a = 0$. Nessa situação, o polinômio de Taylor recebe o nome de polinômio de Maclaurin, e as potências $(x-a)^k$ se reduzem a $x^k$. Quando deixamos o grau crescer indefinidamente, obtemos uma série. Para a função exponencial, a série de Maclaurin de $e^x$ é a soma de $x$ elevado a $n$ sobre $n$ fatorial, para $n$ de zero ao infinito:

$$e^x = \sum_{n=0}^{\infty} \frac{x^n}{n!}.$$

## Genética mendeliana

A genética mendeliana explica como as características são transmitidas dos pais para os filhos. Pela primeira lei de Mendel, cada característica é determinada por um par de fatores que se separam na formação dos gametas. Assim, cada gameta recebe apenas um fator de cada par, e a união dos gametas na fecundação reconstitui o par no descendente. Quando os dois indivíduos cruzados são heterozigotos, ou seja, possuem genótipo $Aa$, é possível prever os genótipos dos descendentes organizando os gametas em um quadro, como o mostrado a seguir.

| Gametas | $A$ | $a$ |
|---------|-----|-----|
| $A$ | $AA$ | $Aa$ |
| $a$ | $Aa$ | $aa$ |

No cruzamento de dois heterozigotos $Aa$, a proporção genotípica esperada é 1 $AA$, 2 $Aa$ e 1 $aa$. Essa proporção decorre diretamente da separação dos fatores na formação dos gametas, pois cada parente produz gametas $A$ e $a$ na mesma proporção, e as combinações possíveis se distribuem de maneira uniforme no quadro acima. A correspondência entre genótipo e fenótipo depende da relação entre os alelos. Um alelo dominante se manifesta mesmo em heterozigose. Isso significa que os indivíduos $AA$ e $Aa$ apresentam o mesmo fenótipo para a característica em questão, enquanto o alelo recessivo só se manifesta no genótipo $aa$. Dessa forma, a proporção fenotípica esperada no cruzamento entre dois heterozigotos é de 3 para 1, embora a proporção genotípica permaneça 1 $AA$, 2 $Aa$ e 1 $aa$. A primeira lei de Mendel, portanto, fundamenta a previsão das proporções genotípicas e fenotípicas nos cruzamentos.
