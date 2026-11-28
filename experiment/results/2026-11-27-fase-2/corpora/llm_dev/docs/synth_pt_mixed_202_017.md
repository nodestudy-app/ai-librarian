## Juros compostos

Nos juros simples, os juros de cada período incidem apenas sobre o capital inicial. Isso significa que, a cada período, o valor que rende juros é sempre o mesmo, ou seja, o montante aplicado no início da operação. Assim, os juros gerados em um período não são incorporados ao capital para produzir novos juros no período seguinte. Essa característica distingue o regime de juros simples de outros regimes de capitalização, pois a base de cálculo permanece constante ao longo do tempo. Em consequência, o crescimento do montante é linear, já que cada período acrescenta exatamente o mesmo valor de juros ao capital inicial. Compreender esse funcionamento é fundamental antes de estudar os juros compostos, pois permite perceber a diferença entre calcular juros sempre sobre o capital inicial e calcular juros sobre um capital que se atualiza a cada período.

## Juros compostos

Nos juros compostos, os juros de cada período são incorporados ao capital e passam a render juros. Isso significa que, a cada período, o montante é recalculado sobre uma base maior, pois o que era juro passa a funcionar como capital. Se chamarmos de $C$ o capital inicial e de $i$ a taxa por período de capitalização, o montante após $n$ períodos é dado por

$$M = C(1+i)^n.$$

A expressão acima evidencia o efeito da incorporação: o fator $(1+i)$ é elevado a $n$, refletindo que os juros gerados em um período rendem juros nos períodos seguintes. Essa característica tem uma consequência importante quando a capitalização ocorre mais de uma vez por período. Nesse caso, a taxa efetiva é maior que a taxa nominal. Se a taxa nominal anual é $i$ e a capitalização acontece $m$ vezes por ano, a taxa efetiva anual é

$$i_{ef} = \left(1 + \frac{i}{m}\right)^m - 1,$$

que supera a taxa nominal $i$ sempre que $m > 1$. A razão é justamente a incorporação dos juros dentro do período: cada capitalização parcial gera juros que, ao serem incorporados, rendem juros nas capitalizações seguintes do mesmo período. O crescimento exponencial dos juros compostos também permite estimar rapidamente o tempo necessário para dobrar um capital. Pela regra do 72, o tempo para dobrar o capital é aproximadamente 72 dividido pela taxa percentual por período. Em símbolos, se a taxa percentual por período é $i\%$, então

$$n \approx \frac{72}{i}.$$

Assim, os três aspectos se conectam: a incorporação dos juros a cada período é o mecanismo fundamental, ela faz com que a taxa efetiva supere a nominal quando há mais de uma capitalização por período, e produz um crescimento que a regra do 72 resume de forma prática.

## Juros compostos

Os juros compostos caracterizam-se pela incorporação dos juros ao capital a cada período, de modo que o rendimento é calculado sempre sobre um valor atualizado. A fórmula do montante nesse regime é $M = C \cdot (1 + i)^n$, em que $C$ é o capital, $i$ é a taxa e $n$ é o número de períodos. Isso significa que o montante a juros compostos é o capital vezes $(1 + i)$ elevado ao número de períodos. A tabela a seguir organiza essas informações.

| Aspecto | Juros compostos |
|---|---|
| Fórmula do montante | $M = C \cdot (1 + i)^n$ |
| Comparação com juros simples (mesmo prazo $n > 1$ e mesma taxa) | Rende mais que os juros simples |

Observe que, para o mesmo prazo maior que um período e a mesma taxa, os juros compostos rendem mais que os simples. Essa vantagem decorre do efeito da exponenciação na fórmula $M = C \cdot (1 + i)^n$, pois o fator $(1 + i)$ é elevado ao número de períodos. Assim, quanto maior o prazo, mais expressiva se torna a diferença em favor do regime composto.

## Juros compostos

No regime de juros compostos, os juros de cada período são calculados sobre o montante acumulado, e não apenas sobre o capital inicial. Por isso, a conversão de taxas entre períodos diferentes não é feita por proporcionalidade simples, mas por meio da capitalização composta, usando a expressão $i_{anual} = (1 + i_{mensal})^{12} - 1$. A tabela a seguir organiza a comparação entre a taxa mensal e a taxa anual equivalente.

| Período | Taxa | Tipo de capitalização |
| --- | --- | --- |
| Mensal | $1\%$ ao mês | Base da conversão |
| Anual | cerca de $12{,}68\%$ | Equivalente composto |

Observe que a taxa anual equivalente a $1\%$ ao mês em juros compostos é cerca de $12{,}68\%$, valor superior aos $12\%$ que resultariam de uma simples multiplicação. Essa diferença evidencia o efeito da capitalização composta ao longo do ano.
