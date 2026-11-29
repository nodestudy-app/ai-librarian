## Leis de Newton

As Leis de Newton fornecem a base para compreender como as forças atuam sobre os corpos e produzem acelerações. Vamos considerar dois resultados importantes que decorrem dessa estrutura. Primeiro, analisemos o movimento circular uniforme. Nesse tipo de movimento, embora o módulo da velocidade permaneça constante, a direção do vetor velocidade muda continuamente, o que exige a presença de uma aceleração. Pela Segunda Lei de Newton, toda aceleração está associada a uma força resultante. No caso do movimento circular uniforme, essa aceleração é dirigida para o centro da trajetória, e, portanto, a força resultante aponta para o centro da trajetória. Essa força é frequentemente chamada de força centrípeta, pois é ela que mantém o corpo descrevendo o círculo em vez de seguir em linha reta. Segundo, consideremos a força peso, que atua sobre todo corpo próximo à superfície de um planeta. O peso de um corpo é sua massa vezes a aceleração da gravidade local. Em notação matemática, escrevemos:

$$P = m \cdot g$$

onde $P$ é o peso, $m$ é a massa do corpo e $g$ é a aceleração da gravidade local. Note que, embora a massa seja uma propriedade intrínseca do corpo, o peso depende do valor de $g$ no local considerado, pois é a aceleração da gravidade local que determina a intensidade dessa força.

## Teorema central do limite

O teorema central do limite é um dos resultados mais úteis da estatística, pois permite trabalhar com a média amostral mesmo quando não conhecemos a distribuição da população. Em sua forma mais comum, ele diz que a média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal, à medida que o número de variáveis cresce. Podemos resumir os pontos essenciais do teorema da seguinte maneira:

- A média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal.
- O teorema central do limite justifica intervalos de confiança aproximados para a média com amostras grandes.
- Quanto mais assimétrica a distribuição original, maior o $n$ necessário para a aproximação normal ser boa.

Esse resultado é a base de muitas técnicas de inferência. Em particular, como a média amostral pode ser tratada como se tivesse distribuição normal, ainda que a distribuição populacional não seja normal, podemos construir intervalos de confiança aproximados para a média quando o tamanho da amostra é suficientemente grande. Assim, mesmo sem saber a forma exata da distribuição dos dados, dispomos de um procedimento válido para amostras grandes. Um ponto importante é que a qualidade dessa aproximação depende das características da distribuição original. Distribuições muito assimétricas exigem amostras maiores para que a média amostral se comporte de maneira suficientemente próxima de uma normal, enquanto distribuições mais simétricas permitem aproximações boas com amostras menores. Portanto, ao aplicar métodos que dependem do teorema central do limite, é preciso considerar tanto o tamanho da amostra quanto o grau de assimetria dos dados, garantindo que a aproximação normal seja adequada ao problema em questão.

## Teorema fundamental do cálculo

O conceito de primitiva está no coração da relação entre derivadas e integrais. Uma primitiva de $f$ é qualquer função cuja derivada é $f$. Assim, procurar uma primitiva é o problema inverso do problema de derivar: em vez de partir de uma função para obter sua derivada, parte-se da derivada para recuperar a função original. Essa inversão é o que dá ao teorema fundamental do cálculo o seu papel de ponte entre os dois grandes operadores do cálculo. Para organizar essas ideias, vale reunir os três fatos centrais desta seção no quadro a seguir.

| Conceito | Enunciado |
|---|---|
| Primitiva de $f$ | Uma primitiva de $f$ é qualquer função cuja derivada é $f$. |
| Integral indefinida de $f$ | A integral indefinida de $f$ representa a família de todas as primitivas de $f$. |
| Exemplo fundamental | Uma primitiva de $1/x$ para $x$ positivo é o logaritmo natural de $x$. |

A noção de integral indefinida segue naturalmente da definição de primitiva. Como uma primitiva de $f$ é qualquer função cuja derivada é $f$, existe não uma, mas uma família inteira de funções com essa propriedade. A integral indefinida de $f$ representa justamente a família de todas as primitivas de $f$, reunindo em um único objeto todas as soluções do problema inverso da derivação. O exemplo do logaritmo mostra como o conceito se concretiza. Uma primitiva de $1/x$ para $x$ positivo é o logaritmo natural de $x$, ou seja, $\ln(x)$ tem derivada igual a $1/x$ nesse domínio. Em símbolos, $\frac{d}{dx}\ln(x) = \frac{1}{x}$ para $x > 0$, o que confirma que $\ln(x)$ pertence à família de primitivas que a integral indefinida de $1/x$ representa.

## Derivada

A derivada de uma função $f$ em um ponto $a$ é definida como o limite da razão incremental quando $h$ tende a zero, ou seja,

$$f'(a) = \lim_{h \to 0} \frac{f(a+h) - f(a)}{h}.$$

Essa razão $\frac{f(a+h) - f(a)}{h}$ representa o coeficiente angular da reta secante que passa pelos pontos $(a, f(a))$ e $(a+h, f(a+h))$ do gráfico de $f$. Quando $h$ tende a zero, o ponto $(a+h, f(a+h))$ se aproxima do ponto $(a, f(a))$, e a reta secante tende à reta tangente ao gráfico no ponto $a$. Geometricamente, portanto, a derivada em um ponto é a inclinação da reta tangente ao gráfico nesse ponto. Assim, se $f'(a) > 0$, a tangente sobe; se $f'(a) < 0$, a tangente desce; e se $f'(a) = 0$, a tangente é horizontal. Para funções compostas, é preciso uma ferramenta adicional. Se $f$ e $g$ são deriváveis, a função composta $f(g(x))$ também é derivável, e a regra da cadeia diz que a derivada de $f(g(x))$ é $f'(g(x)) \cdot g'(x)$. A intuição por trás dessa regra é que a variação de $x$ provoca uma variação em $g(x)$, que por sua vez provoca uma variação em $f(g(x))$. A inclinação da tangente à composta é então o produto das inclinações das tangentes de $f$ e $g$, avaliadas nos pontos apropriados: $g'(x)$ mede a inclinação de $g$ em $x$, enquanto $f'(g(x))$ mede a inclinação de $f$ no ponto $g(x)$. Em símbolos, a regra da cadeia pode ser escrita como

$$\frac{d}{dx}\, f(g(x)) = f'(g(x)) \cdot g'(x).$$

Com a definição de derivada como limite, a interpretação geométrica como inclinação da tangente e a regra da cadeia, dispomos dos elementos essenciais para calcular e interpretar derivadas de funções simples e compostas.
