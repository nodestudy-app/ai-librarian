## Circuitos elétricos

Para entender quanto de energia um resistor converte em calor, analisamos a relação entre a tensão sobre ele e a corrente que o atravessa. A potência dissipada em um resistor é a tensão vezes a corrente. Assim, se conhecemos essas duas grandezas, obtemos diretamente a potência por meio do produto entre elas.

$$P = V \cdot i$$

Essa expressão é o ponto de partida para o estudo de circuitos, pois permite quantificar a energia transferida por unidade de tempo em cada elemento do circuito. A partir dela, podemos analisar como os resistores se comportam quando são conectados uns aos outros. Considere agora vários resistores ligados em série, ou seja, percorridos pela mesma corrente. Nesse caso, a tensão total sobre o conjunto é a soma das tensões sobre cada resistor. Aplicando a relação entre potência, tensão e corrente a cada elemento e somando as contribuições, concluímos que a resistência equivalente do conjunto é obtida somando as resistências individuais.

$$R_{eq} = R_1 + R_2 + \cdots + R_n$$

Em outras palavras, resistores em série somam suas resistências. Esse resultado simplifica a análise de circuitos, pois permite substituir todo o ramo série por um único resistor de resistência equivalente, mantendo o mesmo comportamento elétrico do conjunto original.

## Distribuição normal

A distribuição normal é um dos modelos mais importantes da estatística, e compreender suas propriedades básicas é essencial para o estudo que faremos a seguir. Nesta seção, destacamos três pontos fundamentais sobre esse modelo.

- A soma de variáveis normais independentes também tem distribuição normal.
- Uma normal fica determinada por dois parâmetros, a média e a variância.
- Padronizar uma variável normal é subtrair a média e dividir pelo desvio padrão, o que dá a normal padrão.

O primeiro ponto tem grande importância prática: se $X$ e $Y$ são variáveis normais independentes, então a soma $X + Y$ também segue uma distribuição normal. Essa propriedade de fechamento sob soma permite combinar quantidades normais independentes sem sair da família de distribuições normais, o que simplifica muito os cálculos em diversas situações. O segundo ponto mostra que, para descrever completamente uma distribuição normal, basta conhecer seus dois parâmetros: a média $\mu$ e a variância $\sigma^2$. Uma vez fixados esses valores, a distribuição fica inteiramente determinada, sem necessidade de qualquer outra informação. Assim, distribuições normais diferentes se distinguem apenas pelos valores desses parâmetros. O terceiro ponto descreve um procedimento muito útil, chamado padronização. Dada uma variável normal $X$ com média $\mu$ e desvio padrão $\sigma$, subtraímos a média e dividimos pelo desvio padrão, obtendo a variável padronizada $Z = (X - \mu)/\sigma$. O resultado dessa transformação é uma variável com distribuição normal padrão, ou seja, uma normal cujos parâmetros são conhecidos e fixos. Isso conecta os dois pontos anteriores: embora cada normal seja determinada por sua média e sua variância, a padronização reduz qualquer uma delas a um único caso de referência, a normal padrão, sobre o qual podemos trabalhar de forma uniforme.

## Circuitos elétricos

Os circuitos elétricos são analisados por meio de relações fundamentais entre tensões e correntes. Um dos princípios básicos utilizados nesse estudo é a lei das malhas de Kirchhoff, que estabelece uma condição essencial para o comportamento das grandezas elétricas em um percurso fechado do circuito.

- Pela lei das malhas de Kirchhoff, a soma das tensões ao longo de uma malha fechada é zero.
- Essa soma nula vale para qualquer malha fechada do circuito.

Essa lei permite escrever equações que relacionam as tensões presentes em um caminho fechado, garantindo a consistência energética do circuito. Ao percorrer uma malha completa, cada elemento contribui com uma tensão, e o balanço total dessas contribuições deve se anular. Assim, a lei das malhas de Kirchhoff é uma ferramenta indispensável para a formulação e a resolução de problemas envolvendo circuitos elétricos.

## Regressão linear

A regressão linear simples busca uma reta que descreva a relação entre uma variável explicativa $x$ e uma variável resposta $y$. Para ajustar essa reta, utilizamos o método dos mínimos quadrados, que escolhe os coeficientes da reta de modo a minimizar a soma dos quadrados dos resíduos. Os resíduos são as diferenças entre os valores observados de $y$ e os valores preditos pela reta. Assim, o critério de ajuste consiste em minimizar a quantidade

$$S(a,b) = \sum_{i=1}^{n} \bigl(y_i - a - b x_i\bigr)^2,$$

em que $a$ e $b$ são o intercepto e a inclinação da reta, respectivamente. Os coeficientes escolhidos pelo método dos mínimos quadrados são justamente aqueles que tornam essa soma o menor possível. Uma vez ajustado o modelo, podemos medir a qualidade do ajuste por meio do coeficiente de determinação $R^2$. Na regressão simples, o $R^2$ é o quadrado do coeficiente de correlação entre $x$ e $y$, ou seja,

$$R^2 = r_{xy}^2.$$

Essa relação conecta os dois conceitos centrais da seção: o método dos mínimos quadrados fornece os coeficientes que minimizam a soma dos quadrados dos resíduos, e o $R^2$, por sua vez, expressa essa qualidade de ajuste em termos da correlação entre as variáveis.
