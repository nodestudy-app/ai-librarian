## Derivada

A derivada de uma função em um ponto pode ser interpretada de duas maneiras complementares: uma geométrica e outra ligada ao comportamento da função. A tabela a seguir organiza essas duas interpretações.

| Interpretação | O que afirma |
|---|---|
| Geométrica | A derivada em um ponto é a inclinação da reta tangente ao gráfico nesse ponto. |
| Pontos extremos | Em um ponto de máximo ou mínimo local no interior do domínio de uma função derivável, a derivada é zero. |

A interpretação geométrica fornece uma visualização imediata: se conhecemos o valor da derivada em um ponto, conhecemos a inclinação da reta tangente ao gráfico nesse ponto, o que descreve a direção da curva naquele local. A segunda interpretação conecta a derivada com a presença de pontos de máximo ou mínimo local. Quando tal ponto ocorre no interior do domínio de uma função derivável, a derivada nesse ponto é zero. Assim, a condição de derivada nula caracteriza esses pontos extremos para funções deriváveis. Em conjunto, as duas interpretações mostram que a derivada em um ponto reúne informação geométrica, dada pela inclinação da reta tangente, e informação sobre o comportamento local da função, dada pelo anulamento da derivada em extremos locais.

## Derivada

A derivada é uma das operações fundamentais do cálculo, e entre as funções elementares existe um caso notável que merece destaque: a função exponencial natural. Quando calculamos a derivada de $e^x$, o resultado é a própria função $e^x$. Em outras palavras, temos que $\frac{d}{dx}e^x = e^x$. Essa propriedade torna a função exponencial natural única entre as funções elementares, pois nenhuma outra função básica coincide exatamente com a sua derivada dessa forma tão simples. É justamente por essa razão que a base $e$ aparece com tanta frequência em modelos de crescimento e decaimento, nos quais a taxa de variação de uma grandeza é proporcional à própria grandeza. Assim, sempre que você precisar derivar $e^x$, basta lembrar que o resultado permanece o mesmo: a derivada de $e^x$ é $e^x$.

## Derivada

O conceito de derivada está associado à ideia de taxa de variação instantânea de uma função. A derivada de $f$ em $a$ é o limite da razão $[f(a+h) - f(a)]/h$ quando $h$ tende a zero. Essa razão representa a variação média de $f$ em um intervalo de comprimento $h$ em torno de $a$, e o processo de passar ao limite refina essa variação média até obter o comportamento local da função no ponto. Quando esse limite existe, dizemos que $f$ é derivável em $a$. Existe uma relação importante entre derivabilidade e continuidade: toda função derivável em um ponto é contínua nesse ponto. Em outras palavras, a existência da derivada em $a$ garante que a função não apresenta saltos nem interrupções ali. É fundamental observar, porém, que a recíproca dessa afirmação é falsa. Ou seja, uma função pode ser contínua em um ponto sem ser derivável nele. O exemplo clássico é a função $|x|$ em zero: ela é perfeitamente contínua na origem, mas não possui derivada nesse ponto, pois o limite da razão incremental assume valores distintos conforme $h$ se aproxima de zero pela esquerda ou pela direita. Assim, derivabilidade é uma condição mais forte que continuidade.

## Derivada

A derivada é uma ferramenta fundamental do cálculo, e duas regras essenciais para calculá-la são a regra do produto e a regra da cadeia. Comecemos pela regra do produto, que nos diz como derivar o produto de duas funções. Se temos uma função que é o produto de $f$ por $g$, a sua derivada é dada por

$$(f \cdot g)' = f' \cdot g + f \cdot g'.$$

Em palavras, a regra do produto diz que a derivada de $f \cdot g$ é $f' \cdot g + f \cdot g'$: derivamos a primeira função mantendo a segunda, e somamos o produto da primeira função (sem derivar) com a derivada da segunda. Já a regra da cadeia trata da derivada de uma composição de funções. Quando temos $f(g(x))$, ou seja, uma função dentro de outra, a sua derivada é

$$(f(g(x)))' = f'(g(x)) \cdot g'(x).$$

Ou seja, a regra da cadeia diz que a derivada de $f(g(x))$ é $f'(g(x)) \cdot g'(x)$: derivamos a função externa avaliada no ponto interno e multiplicamos pela derivada da função interna. Observe que as duas regras se complementam: a regra do produto cuida de operações de multiplicação entre funções, enquanto a regra da cadeia cuida de composições. Dominar ambas permite calcular derivadas de expressões bastante gerais.
