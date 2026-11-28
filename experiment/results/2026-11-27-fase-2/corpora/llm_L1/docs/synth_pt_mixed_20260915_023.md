## Derivada

A derivada é uma das ferramentas mais importantes do cálculo, pois mede a taxa de variação instantânea de uma função. Entre as funções elementares, uma delas merece destaque especial: a função exponencial. A derivada de $e^x$ é a própria função $e^x$, o que torna essa função única e de grande utilidade em diversos contextos. Para lidar com funções mais elaboradas, é fundamental conhecer a regra da cadeia. A regra da cadeia diz que a derivada de $f(g(x))$ é $f'(g(x)) \cdot g'(x)$. Em outras palavras, quando uma função é composta por outra, sua derivada é obtida derivando a função externa avaliada na função interna e multiplicando pelo resultado da derivada da função interna. Essas duas informações se conectam de maneira natural. Como a derivada de $e^x$ é a própria $e^x$, ao aplicar a regra da cadeia a uma composição que envolve a exponencial, como $e^{g(x)}$, obtemos $e^{g(x)} \cdot g'(x)$, pois a função externa $f(u) = e^u$ tem derivada igual a ela mesma. Assim, a propriedade especial da exponencial, combinada com a regra da cadeia, permite calcular derivadas de composições envolvendo $e^x$ de forma direta e elegante.

## Derivada

A derivada é um dos conceitos centrais do cálculo, e sua definição formal é feita por meio de um limite. De acordo com essa definição, a derivada de $f$ em $a$ é o limite da razão $[f(a+h) - f(a)]/h$ quando $h$ tende a zero. Essa razão mede a variação da função em relação à variação da variável independente, e o limite captura a ideia de taxa de variação instantânea. Para organizar as principais informações sobre a derivada, considere a tabela a seguir.

| Aspecto | Descrição |
|---|---|
| Definição | A derivada de $f$ em $a$ é o limite da razão $[f(a+h) - f(a)]/h$ quando $h$ tende a zero. |
| Interpretação geométrica | A derivada em um ponto é a inclinação da reta tangente ao gráfico nesse ponto. |
| Papel na otimização | Em um ponto de máximo ou mínimo local no interior do domínio de uma função derivável, a derivada é zero. |

A interpretação geométrica dá um significado visual à definição: a derivada em um ponto é a inclinação da reta tangente ao gráfico nesse ponto. Assim, quando calculamos o limite da razão $[f(a+h) - f(a)]/h$ com $h$ tendendo a zero, estamos obtendo a inclinação dessa reta tangente. Essa conexão entre definição e geometria é o que torna a derivada uma ferramenta poderosa no estudo do comportamento das funções. Em particular, ela permite localizar pontos de extremo: em um ponto de máximo ou mínimo local no interior do domínio de uma função derivável, a derivada é zero. Portanto, ao procurar valores em que a função atinge um extremo local, basta buscar os pontos em que a reta tangente ao gráfico é horizontal, isto é, os pontos em que a derivada se anula.

## Derivada

A derivada mede a taxa de variação instantânea de uma função, e operações entre funções exigem regras próprias de derivação. Quando duas funções $f$ e $g$ aparecem multiplicadas, não se deriva o produto derivando cada fator separadamente. A regra correta para esse caso é organizada a seguir.

| Situação | Regra de derivação |
| --- | --- |
| Produto de duas funções $f \cdot g$ | A derivada é $f' \cdot g + f \cdot g'$ |
| Papel de cada termo | $f' \cdot g$ deriva o primeiro fator, e $f \cdot g'$ deriva o segundo |

Observe que a regra do produto combina as duas contribuições por meio de uma soma. Cada termo da soma mantém um dos fatores original e deriva o outro, o que garante que nenhuma parte do produto seja esquecida. Assim, para derivar $f \cdot g$, basta calcular $f'$ e $g'$ e montar a expressão $f' \cdot g + f \cdot g'$.

## Derivada

A derivada é um dos conceitos centrais do cálculo, e seu estudo se apoia em resultados fundamentais que convém organizar com cuidado.

| Resultado | Enunciado | Observação |
| --- | --- | --- |
| Regra de derivação | A derivada de $x^n$ é $n \, x^{n-1}$ | Válida para potências de $x$ |
| Derivabilidade e continuidade | Toda função derivável em um ponto é contínua nesse ponto | A recíproca é falsa, como mostra $|x|$ em zero |

A primeira linha da tabela apresenta a regra de derivação de potências: a derivada de $x^n$ é $n \, x^{n-1}$. Essa regra permite calcular derivadas de funções da forma $x^n$ de maneira direta, bastando multiplicar pelo expoente e diminuí-lo de uma unidade. A segunda linha relaciona derivabilidade e continuidade. Toda função derivável em um ponto é contínua nesse ponto, de modo que a existência da derivada garante a continuidade. Contudo, a recíproca é falsa, como mostra $|x|$ em zero: essa função é contínua em zero, mas não é derivável nesse ponto. Assim, os dois resultados se complementam: a regra da potência fornece um instrumento prático de cálculo, enquanto a relação entre derivabilidade e continuidade esclarece o que a existência da derivada implica e o que ela não implica.
