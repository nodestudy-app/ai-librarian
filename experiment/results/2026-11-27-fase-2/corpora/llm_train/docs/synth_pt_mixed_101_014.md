## Derivada

A derivada é uma das ferramentas mais importantes do cálculo, e algumas funções possuem derivadas notavelmente simples. Comecemos pela função exponencial: a derivada de $e^x$ é a própria função $e^x$. Isso significa que, ao derivar a exponencial, obtemos novamente ela mesma, o que pode ser escrito como

$$\frac{d}{dx}e^x = e^x.$$

Essa propriedade torna a função $e^x$ única entre as funções elementares, pois ela é invariante sob a operação de derivação. Já para as potências da variável independente, vale a regra geral: a derivada de $x^n$ é $n$ vezes $x^{n-1}$. Em símbolos,

$$\frac{d}{dx}x^n = n\,x^{n-1}.$$

Podemos justificar essa regra por meio do limite que define a derivada. Aplicando a definição a $f(x) = x^n$, obtemos

$$f'(x) = \lim_{h \to 0}\frac{(x+h)^n - x^n}{h}.$$

Expandindo $(x+h)^n$ pelo binômio de Newton, o primeiro termo é $x^n$, que se cancela, e o termo seguinte é $n\,x^{n-1}h$. Dividindo por $h$ e tomando o limite quando $h$ tende a zero, todos os termos que ainda contêm $h$ desaparecem, restando exatamente $n\,x^{n-1}$. Assim, as duas regras apresentadas, a da exponencial e a da potência, fornecem derivadas imediatas para classes fundamentais de funções.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta fundamental da inferência estatística, e sua precisão pode ser resumida por duas medidas complementares: a largura e a margem de erro. A tabela a seguir organiza essas noções.

| Medida | Definição | Interpretação |
| --- | --- | --- |
| Largura | Distância total entre os limites do intervalo | Indica o tamanho total do intervalo |
| Margem de erro | Metade da largura do intervalo | Indica o afastamento máximo do centro |

A relação entre as duas medidas é direta: a margem de erro de um intervalo de confiança é metade de sua largura. Assim, se a largura do intervalo é $2E$, a margem de erro vale $E$. Em símbolos, se os limites do intervalo são $\bar{x} - E$ e $\bar{x} + E$, então a largura é $(\bar{x} + E) - (\bar{x} - E) = 2E$, e a margem de erro é $E$, exatamente metade da largura. Essa conexão permite obter uma das medidas a partir da outra de forma imediata.

## Monopólio

O monopólio é a estrutura de mercado em que uma única empresa controla a oferta de um bem ou serviço sem substitutos próximos. Nessa situação, o monopolista enfrenta toda a curva de demanda do mercado, o que torna suas decisões de preço e quantidade interdependentes. A questão central para essa empresa é escolher o nível de produção que traz o maior lucro possível. A regra de decisão do monopolista consiste em produzir até o ponto em que a receita marginal se iguala ao custo marginal, ou seja, $RMg = CMg$. Produzir menos que isso deixaria de capturar ganhos ainda disponíveis, enquanto produzir mais faria o custo da última unidade superar a receita que ela gera. Essa condição define a quantidade ótima e, por meio da curva de demanda, o preço cobrado. Para avaliar o quanto uma empresa consegue afastar o preço do custo marginal, utiliza-se o índice de Lerner, definido como $L = (P - CMg)/P$. Esse indicador mede o poder de mercado da empresa: quanto maior o valor do índice, maior a capacidade de precificar acima do custo marginal. No monopolista, a escolha ótima descrita pela igualdade entre receita marginal e custo marginal está diretamente ligada a esse índice, pois é ela que determina a diferença entre preço e custo marginal. Outro aspecto relevante é a origem do poder de mercado. Um monopólio natural surge quando uma única empresa consegue atender todo o mercado com um custo médio menor do que o custo médio de várias empresas operando simultaneamente. A tabela a seguir resume os três pontos centrais desta seção.

| Conceito | Conteúdo |
|---|---|
| Maximização de lucro | O monopolista produz onde a receita marginal é igual ao custo marginal, $RMg = CMg$. |
| Índice de Lerner | Mede o poder de mercado como $L = (P - CMg)/P$. |
| Monopólio natural | Ocorre quando uma única empresa atende o mercado com custo médio menor que várias empresas. |

Em síntese, a condição de maximização de lucro determina a escolha do monopolista, o índice de Lerner quantifica o resultado dessa escolha em termos de poder de mercado, e o monopólio natural explica uma situação em que a estrutura de custos justifica a presença de um único produtor.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta fundamental da inferência estatística, pois permite expressar a incerteza associada à estimação de um parâmetro populacional. Quando a variância da população é conhecida, é possível construir um intervalo de confiança para a média de forma direta. Nesse caso, o intervalo de 95% para a média é dado pela média amostral mais ou menos $1{,}96 \cdot \sigma/\sqrt{n}$, ou seja, o centro do intervalo é a média amostral e a margem de erro é $1{,}96 \cdot \sigma/\sqrt{n}$. Esse resultado mostra que o tamanho do intervalo depende do desvio padrão populacional $\sigma$ e do tamanho da amostra $n$: quanto maior a amostra, menor o valor de $\sigma/\sqrt{n}$ e, portanto, mais estreito é o intervalo. O coeficiente $1{,}96$ está associado ao nível de confiança de 95%, garantindo que, em amostragens repetidas, aproximadamente 95% dos intervalos assim construídos conteriam a verdadeira média populacional.
