## Circuitos elétricos

Os circuitos elétricos podem ser analisados por meio de duas leis fundamentais, conhecidas como leis de Kirchhoff, que se aplicam a nós e a malhas do circuito. A primeira delas é a lei dos nós, que trata dos pontos em que os condutores se encontram. Pela lei dos nós de Kirchhoff, a soma das correntes que chegam a um nó é igual à soma das correntes que saem dele. Isso significa que a corrente elétrica não se acumula em um nó: tudo o que entra deve sair, garantindo o equilíbrio das correntes naquele ponto. A segunda é a lei das malhas, que se refere a caminhos fechados no circuito. Pela lei das malhas de Kirchhoff, a soma das tensões ao longo de uma malha fechada é zero. Em outras palavras, ao percorrer um caminho completo e retornar ao ponto de partida, as elevações e as quedas de tensão se compensam exatamente. Além dessas leis, a forma como os resistores são conectados influencia o comportamento do circuito. Quando os resistores estão ligados em série, eles somam suas resistências, de modo que a resistência equivalente do trecho é obtida pela soma dos valores individuais. Assim, se três resistores estão em série, com resistências $R_1$, $R_2$ e $R_3$, a resistência equivalente é $R_{eq} = R_1 + R_2 + R_3$. A tabela a seguir resume essas três ideias essenciais.

| Conceito | Enunciado |
| --- | --- |
| Lei dos nós de Kirchhoff | A soma das correntes que chegam a um nó é igual à soma das que saem. |
| Lei das malhas de Kirchhoff | A soma das tensões ao longo de uma malha fechada é zero. |
| Resistores em série | As resistências somam-se, formando a resistência equivalente do trecho. |

Com essas três ferramentas, é possível organizar a análise de circuitos de maneira consistente.

## Circuitos elétricos

O estudo dos circuitos elétricos envolve grandezas fundamentais como a tensão e a corrente, que descrevem o funcionamento dos componentes. Entre esses componentes, o resistor merece atenção especial, pois é nele que a energia elétrica se converte em outra forma de energia. Para quantificar esse fenômeno, utiliza-se o conceito de potência dissipada.

- A potência dissipada em um resistor é a tensão vezes a corrente.
- Em notação matemática, se $V$ é a tensão sobre o resistor e $I$ é a corrente que o atravessa, a potência dissipada é $P = V \cdot I$.

Essa relação é simples e direta: basta multiplicar a tensão pela corrente para obter a potência dissipada. Note que ambas as grandezas contribuem igualmente para o resultado, no sentido de que o aumento de qualquer uma delas, mantendo a outra constante, aumenta a potência dissipada. Por isso, conhecer a tensão e a corrente de um resistor é suficiente para determinar quanta potência ele dissipa em um circuito.

## Circuitos elétricos

Para entender o comportamento de um circuito em série, começamos observando que, em um circuito em série, a corrente é a mesma em todos os elementos. Isso significa que, se o circuito possui vários componentes ligados um após o outro, o mesmo valor de corrente atravessa cada um deles. Para relacionar a corrente com a tensão, utilizamos a lei de Ohm, que diz que a tensão em um resistor é a resistência vezes a corrente. Em notação matemática, escrevemos:

$$V = R \cdot I$$

onde $V$ é a tensão, $R$ é a resistência e $I$ é a corrente. Combinando as duas ideias, podemos determinar a tensão em cada elemento do circuito em série: basta aplicar a lei de Ohm a cada resistor, usando o mesmo valor de corrente que atravessa todos os elementos. Assim, para um resistor de resistência $R$, a tensão sobre ele é dada por $V = R \cdot I$, com o mesmo $I$ em todo o circuito. Dessa forma, a análise de um circuito em série se apoia nesses dois resultados: a corrente comum a todos os elementos e a relação entre tensão, resistência e corrente fornecida pela lei de Ohm.

## Circuitos elétricos

Em um circuito com resistências ligadas em paralelo, todas ficam submetidas à mesma diferença de potencial. A corrente total se divide entre os ramos, de modo que a corrente equivalente é a soma das correntes de cada ramo. Aplicando a lei de Ohm a cada resistência e somando as contribuições, obtemos a relação característica dessa associação:

$$\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} + \frac{1}{R_3} + \cdots$$

Ou seja, em paralelo, o inverso da resistência equivalente é a soma dos inversos das resistências. Note que a resistência equivalente não é obtida somando diretamente os valores de $R_1$, $R_2$, $R_3$, mas sim por meio de seus inversos. Por essa razão, após o cálculo, é necessário inverter o resultado para encontrar o valor de $R_{eq}$.
