## Leis de Newton

Entre as grandezas fundamentais da dinâmica está o peso, que relaciona a massa de um corpo com a gravidade do lugar onde ele se encontra. O peso de um corpo é sua massa vezes a aceleração da gravidade local. Assim, partindo da segunda lei de Newton, quando a única grandeza em jogo é a atração gravitacional local, escrevemos a força resultante como o produto da massa pela aceleração da gravidade, o que nos dá

$$P = m \cdot g$$

em que $P$ é o peso, $m$ é a massa do corpo e $g$ é a aceleração da gravidade local. Perceba que a massa é uma característica do corpo, enquanto a aceleração da gravidade depende do ponto do espaço considerado, de modo que o mesmo corpo pode ter pesos diferentes em locais com valores distintos de $g$. É essa expressão que permite calcular o peso a partir de medidas de massa e da gravidade local.

## Regressão linear

A regressão linear busca ajustar uma reta aos dados, e o critério de ajuste mais tradicional é o método dos mínimos quadrados.

- O método dos mínimos quadrados escolhe os coeficientes que minimizam a soma dos quadrados dos resíduos.
- Os resíduos são as diferenças entre os valores observados e os valores previstos pelo modelo, isto é, $e_i = y_i - \hat{y}_i$.

Ao elevar cada resíduo ao quadrado e somar os resultados, obtemos uma medida do erro total do ajuste, frequentemente escrita como $S(b_0, b_1) = \sum_{i=1}^{n} (y_i - b_0 - b_1 x_i)^2$. A escolha dos coeficientes $\hat{b}_0$ e $\hat{b}_1$ que minimizam essa soma garante que nenhuma outra reta produza um erro quadrático total menor. Em outras palavras, o método dos mínimos quadrados fornece a reta que fica, segundo esse critério, o mais próxima possível de todos os pontos observados ao mesmo tempo.

## Trabalho e energia

Quando um corpo de massa $m$ é erguido até uma altura $h$ perto da superfície da Terra, a força gravitacional que atua sobre ele tem intensidade constante igual a $mg$, onde $g$ é a aceleração da gravidade. O trabalho realizado contra essa força para elevar o corpo corresponde à energia armazenada na forma de energia potencial gravitacional. Como a força é constante, o trabalho é simplesmente o produto da força pelo deslocamento na direção do movimento, o que nos leva à expressão

$$E_p = mgh.$$

Essa é a energia potencial gravitacional perto da superfície: massa vezes gravidade vezes altura. Quanto maior a altura ou a massa, maior a energia armazenada no corpo. Para descrever quão rápido essa energia é transferida ou transformada, usamos o conceito de potência. Potência é a taxa de realização de trabalho, medida em watts. Se um trabalho $W$ é realizado em um intervalo de tempo $\Delta t$, a potência média é dada por

$$P = \frac{W}{\Delta t}.$$

Assim, erguer um corpo até uma altura $h$ exige o trabalho $mgh$, e a potência do agente que realiza essa tarefa indica a rapidez com que esse trabalho é feito. Um watt corresponde a um joule de trabalho realizado por segundo.

## Leis de Newton

As leis de Newton formam a base do estudo da dinâmica, descrevendo como os corpos se movem sob a ação de forças. Para organizá-las, a tabela a seguir resume o conteúdo essencial de cada uma delas.

| Lei | Enunciado essencial |
| --- | --- |
| Primeira lei | Um corpo sem força resultante permanece em repouso ou em movimento retilíneo uniforme. |
| Segunda lei | A força resultante é igual à massa vezes a aceleração, ou seja, $F_R = m \cdot a$. |
| Validade | As leis de Newton valem em referenciais inerciais. |

A primeira lei, também chamada de lei da inércia, estabelece que, quando a força resultante sobre um corpo é nula, ele não sofre variação de seu estado de movimento. Assim, um corpo sem força resultante permanece em repouso ou em movimento retilíneo uniforme, mantendo sua velocidade constante. Já a segunda lei de Newton diz que a força resultante é igual à massa vezes a aceleração. Em notação matemática, escrevemos $F_R = m \cdot a$, em que $F_R$ é a força resultante, $m$ é a massa e $a$ é a aceleração. Essa relação conecta a causa do movimento, que é a força, com o seu efeito, que é a aceleração adquirida pelo corpo. Vale destacar, por fim, que as leis de Newton valem em referenciais inerciais. Isso significa que, ao aplicar a primeira e a segunda lei, é necessário considerar um referencial no qual elas sejam válidas. Dessa forma, as duas leis trabalham de modo complementar: a primeira descreve o que acontece quando a força resultante é nula, enquanto a segunda quantifica o comportamento do corpo quando existe uma força resultante atuando sobre ele, por meio de $F_R = m \cdot a$.
