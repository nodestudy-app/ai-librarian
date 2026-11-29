## Regressão linear

A regressão linear busca estimar coeficientes que capturem o efeito de cada regressor sobre a variável resposta, e a confiabilidade dessas estimativas depende das relações existentes entre as variáveis explicativas. Um aspecto central a considerar é o comportamento das estimativas na presença de correlação entre os regressores:

- A multicolinearidade forte entre regressores aumenta a variância das estimativas dos coeficientes.
- Essa elevação da variância decorre da dificuldade em separar os efeitos individuais de regressores fortemente correlacionados entre si.

Quando os regressores são altamente correlacionados, o modelo não consegue distinguir com precisão a contribuição de cada um, o que se traduz em estimativas de coeficientes com variância elevada. Coeficientes com variância grande são instáveis, podendo mudar consideravelmente diante de pequenas variações nos dados. Por essa razão, ao ajustar um modelo de regressão linear, é fundamental examinar as relações entre os regressores, pois a multicolinearidade forte compromete diretamente a precisão com que os coeficientes são estimados.

## Elasticidade

A elasticidade-preço da demanda mede a variação percentual da quantidade demandada diante de uma variação percentual do preço, e ela está diretamente ligada ao comportamento da receita total do vendedor, definida como o produto do preço pela quantidade vendida. Para entender essa relação, considere a receita total $R = P \cdot Q$, em que $P$ é o preço e $Q$ é a quantidade demandada. Quando a demanda é elástica, ou seja, quando a elasticidade em valor absoluto é maior que um, uma redução de preço eleva a quantidade vendida em proporção maior do que a queda do preço, de modo que a receita total aumenta; quando a demanda é inelástica, com elasticidade em valor absoluto menor que um, a redução de preço faz a receita total diminuir, pois o ganho em quantidade não compensa a perda no preço. No ponto em que a elasticidade é exatamente igual a um em valor absoluto, os dois efeitos se anulam, e a receita total atinge seu valor máximo; por isso, a receita total é máxima no ponto de elasticidade unitária.

$$\varepsilon = -\frac{\Delta Q / Q}{\Delta P / P}$$

Nesse ponto, $\varepsilon = -1$, e qualquer pequeno deslocamento do preço para cima ou para baixo reduz a receita total, o que confirma que se trata de um máximo. Além da elasticidade-preço, a elasticidade-renda mede a sensibilidade da demanda a variações na renda do consumidor, e ela permite classificar os bens conforme o sinal e a magnitude do resultado. Bens de luxo têm elasticidade-renda maior que um, pois a demanda por eles cresce mais do que proporcionalmente quando a renda aumenta. Já a elasticidade-renda é negativa para bens inferiores, já que o aumento da renda faz o consumidor reduzir o consumo desses bens.

## Juros compostos

Nos juros compostos, o montante cresce de forma exponencial ao longo do tempo. O montante a juros compostos é o capital vezes $(1 + i)$ elevado ao número de períodos, ou seja, $M = C \cdot (1 + i)^n$, em que $C$ é o capital, $i$ é a taxa por período e $n$ é o número de períodos. Uma consequência prática desse crescimento é a estimativa do tempo necessário para que um capital dobre. Pela regra do 72, o tempo para dobrar o capital é aproximadamente 72 dividido pela taxa percentual por período, isto é, $t \approx 72 / i\%$. A tabela a seguir organiza essas duas ideias centrais do estudo dos juros compostos.

| Conceito | Expressão | Interpretação |
| --- | --- | --- |
| Montante a juros compostos | $M = C \cdot (1 + i)^n$ | Capital vezes $(1 + i)$ elevado ao número de períodos |
| Regra do 72 | $t \approx 72 / i\%$ | Tempo para dobrar o capital, aproximadamente 72 dividido pela taxa percentual por período |

Observe que a fórmula do montante descreve quanto o capital se torna após $n$ períodos, enquanto a regra do 72 responde de maneira rápida a pergunta de quando esse capital dobra.

## Elasticidade

A elasticidade-preço da demanda mede a sensibilidade da quantidade demandada a variações no preço, sendo definida por

$$E_p = \frac{\%\Delta Q}{\%\Delta P}.$$

Quando $|E_p| < 1$, dizemos que a demanda é inelástica: a variação percentual da quantidade é menor que a variação percentual do preço. Nesse caso, podemos mostrar o efeito sobre a receita total, $R = P \cdot Q$. Diferenciando em relação ao preço,

$$\frac{dR}{dP} = Q + P\frac{dQ}{dP} = Q\left(1 + E_p\right).$$

Se a demanda é inelástica, $|E_p| < 1$, de modo que $1 + E_p > 0$ (lembrando que $E_p$ é negativo). Portanto, $\frac{dR}{dP} > 0$: quando a demanda é inelástica, um aumento de preço aumenta a receita total. Intuitivamente, a perda de vendas é proporcionalmente menor do que o ganho de preço, e a receita sobe. Já o horizonte de tempo também importa para a elasticidade. A demanda costuma ser mais elástica no longo prazo do que no curto prazo, pois consumidores têm mais tempo para ajustar seus hábitos, encontrar substitutos e se adaptar à nova realidade de preços. Assim, uma mesma elevação de preço pode gerar pouca reação imediata, mas uma redução bem maior da quantidade demandada quando o período de ajuste é mais longo.
