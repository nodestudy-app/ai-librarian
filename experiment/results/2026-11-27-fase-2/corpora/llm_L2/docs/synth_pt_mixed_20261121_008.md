## Custos de produção

Para compreender a formação dos custos de uma empresa, dois conceitos fundamentais devem ser distinguidos: o custo médio e o custo marginal. O custo médio é o custo total dividido pela quantidade produzida. Em termos matemáticos, se $CT$ representa o custo total e $Q$ a quantidade produzida, o custo médio é dado por $CMe = \frac{CT}{Q}$. Esse indicador mostra quanto, em média, cada unidade produzida custa à empresa, sendo útil para avaliar a eficiência do processo produtivo como um todo. Já o custo marginal é o aumento do custo total ao produzir uma unidade a mais. Ele pode ser expresso como $CMg = \frac{\Delta CT}{\Delta Q}$, em que $\Delta CT$ é a variação do custo total e $\Delta Q$ é a variação da quantidade. Quando a variação da quantidade é de uma única unidade, o custo marginal corresponde exatamente ao acréscimo de custo decorrente dessa unidade adicional. Os dois conceitos se complementam na análise das decisões de produção. Enquanto o custo médio oferece uma visão global do custo por unidade, o custo marginal captura o efeito imediato de expandir a produção. A comparação entre eles permite entender como o custo por unidade se comporta quando a empresa decide produzir mais ou menos.

## Valor presente líquido

O valor presente líquido é uma ferramenta central para avaliar investimentos, e um dos casos mais importantes é o das perpetuidades constantes, que pagam o mesmo fluxo de caixa para sempre. A relação fundamental pode ser resumida na tabela a seguir.

| Conceito | Fórmula | Interpretação |
|---|---|---|
| Perpetuidade constante | $VP = \dfrac{C}{i}$ | O valor presente é o fluxo $C$ dividido pela taxa de desconto $i$ |
| Elementos da fórmula | $C$ e $i$ | $C$ é o fluxo constante recebido e $i$ é a taxa de desconto |

O que a tabela mostra é que, quando os fluxos são constantes e se estendem indefinidamente, o cálculo se torna muito simples: basta dividir o fluxo pela taxa de desconto. Assim, o valor presente de uma perpetuidade constante é o fluxo dividido pela taxa de desconto, resultado que evita somar infinitos termos e fornece uma expressão direta para a avaliação.

## Teorema central do limite

A lei dos grandes números afirma que a média amostral converge para a média populacional à medida que o tamanho da amostra cresce. Já o teorema central do limite descreve a forma da flutuação da média amostral em torno desse valor. Em outras palavras, a lei dos grandes números diz para onde a média amostral vai, enquanto o teorema central do limite diz como ela oscila ao redor do limite. Para entender o teorema, considere $X_1, X_2, \ldots, X_n$ variáveis independentes e identicamente distribuídas, com média $\mu$ e variância $\sigma^2$. A média amostral é

$$\bar{X}_n = \frac{X_1 + X_2 + \cdots + X_n}{n}.$$

O teorema central do limite diz que a média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal. Mais precisamente, quando $n$ é grande, a quantidade padronizada

$$\frac{\bar{X}_n - \mu}{\sigma/\sqrt{n}}$$

tem distribuição aproximadamente normal padrão. Isso significa que, mesmo que as variáveis originais não sejam normais, sua média amostral se comporta, para amostras grandes, como se fosse uma observação de uma normal. Essa aproximação normal é a base de muitas aplicações práticas. Em particular, o teorema central do limite justifica intervalos de confiança aproximados para a média com amostras grandes. Como a média amostral padronizada é aproximadamente normal padrão, podemos usar quantis da normal padrão para construir um intervalo em torno de $\bar{X}_n$ que captura $\mu$ com uma probabilidade controlada, sem precisar conhecer a distribuição exata dos dados. Assim, o teorema conecta a convergência garantida pela lei dos grandes números à construção de procedimentos inferenciais válidos para amostras grandes.

## Regressão linear

A regressão linear simples estuda a relação entre uma variável explicativa $x$ e uma variável resposta $y$ por meio de uma reta ajustada aos dados. Uma medida central do ajuste é o coeficiente de determinação, denotado por $R^2$, que resume o quanto da variação de $y$ é explicado pela reta. No caso da regressão simples, o $R^2$ é o quadrado do coeficiente de correlação entre $x$ e $y$, ou seja, $R^2 = r^2$, em que $r$ é a correlação amostral entre as duas variáveis. Como o quadrado de um número é sempre não negativo, essa relação evidencia que o $R^2$ na regressão simples é uma quantidade entre $0$ e $1$, já que o próprio coeficiente de correlação está entre $-1$ e $1$. Assim, quanto maior a intensidade da associação linear entre $x$ e $y$, mais próximo de $1$ estará o $R^2$. Outra propriedade importante diz respeito à posição geométrica da reta estimada. Na regressão simples pelo método dos mínimos quadrados, a reta ajustada passa pelo ponto $(\bar{x}, \bar{y})$, formado pelas médias de $x$ e de $y$. Isso significa que, ao substituir $x$ pela média amostral $\bar{x}$ na equação da reta, o valor predito é exatamente a média amostral $\bar{y}$.
