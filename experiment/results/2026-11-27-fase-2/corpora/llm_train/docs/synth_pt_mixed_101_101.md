## Juros compostos

Nos juros simples, os juros de cada período incidem apenas sobre o capital inicial. Isso significa que, a cada período, o valor dos juros é calculado sempre sobre o mesmo montante inicial, e não sobre o capital atualizado. Podemos então escrever o montante após $t$ períodos como a soma do capital com os juros acumulados. Se a taxa por período é $i$, os juros de cada período são iguais, e o montante é dado por

$$M = C(1 + i\,t).$$

Nessa fórmula, o fator $i\,t$ representa a incidência dos juros apenas sobre o capital inicial $C$ em cada um dos $t$ períodos. Quando passamos a considerar a capitalização contínua, a situação muda de natureza. Nesse regime, o montante é o capital vezes $e$ elevado a taxa vezes tempo, ou seja,

$$M = C\,e^{i\,t}.$$

Aqui, a base $e$ da exponencial natural aparece porque a capitalização acontece de maneira contínua no tempo, e o expoente $i\,t$ combina a taxa com a duração da aplicação. Comparando as duas expressões, vemos que a forma linear $C(1 + i\,t)$ reflete a incidência sobre o capital inicial, enquanto a forma exponencial $C\,e^{i\,t}$ descreve o crescimento contínuo do montante.

## Juros compostos

Nos juros compostos, os juros de cada período são incorporados ao capital e passam a render juros. Para entender como isso acontece, considere um capital $C$ aplicado a uma taxa $i$ por período. Ao final do primeiro período, os juros são $C \cdot i$, e o montante passa a ser $C(1+i)$. Como esse montante é incorporado ao capital, no segundo período os juros incidem sobre $C(1+i)$, e não mais sobre $C$. Assim, o novo montante é

$$M = C(1+i)(1+i) = C(1+i)^2.$$

Repetindo esse raciocínio período a período, o fator $(1+i)$ é multiplicado a cada etapa, de modo que, após $n$ períodos, obtém-se

$$M = C(1+i)^n.$$

É justamente a incorporação dos juros ao capital que faz cada período render juros sobre o montante acumulado, caracterizando o regime de juros compostos.

## Juros compostos

Em um regime de juros compostos, o capital cresce geometricamente, e isso permite estimar quanto tempo é necessário para que ele dobre. A ferramenta clássica para essa estimativa é a regra do 72. A ideia parte do fator de crescimento por período. Se a taxa por período é $i$, o capital é multiplicado por $(1+i)$ a cada período, e após $n$ períodos vale

$$C_n = C_0 (1+i)^n.$$

Para dobrar o capital, exigimos $C_n = 2C_0$, ou seja, $(1+i)^n = 2$. Tomando logaritmos, obtemos

$$n = \frac{\ln 2}{\ln(1+i)} \approx \frac{0{,}693}{i}.$$

Como a taxa costuma ser expressa em porcentagem, escrevendo $i = r/100$, o numerador $0{,}693 \times 100 \approx 72$ dá origem à regra: pela regra do 72, o tempo para dobrar o capital é aproximadamente 72 dividido pela taxa percentual por período.

## Juros compostos

No regime de juros compostos, a comparação entre a taxa nominal e a taxa efetiva depende da frequência de capitalização. Suponha que a taxa nominal $i$ seja dividida em $n$ capitalizações por período, cada uma com taxa $i/n$. Ao final de um período, o fator de crescimento é

$$\left(1+\frac{i}{n}\right)^{n}.$$

A taxa efetiva $i_{ef}$ é aquela que produz o mesmo crescimento em uma única capitalização, ou seja, $1+i_{ef}=\left(1+\dfrac{i}{n}\right)^{n}$. Quando a capitalização ocorre mais de uma vez por período, temos $n>1$, e a desigualdade $\left(1+\dfrac{i}{n}\right)^{n}>1+i$ vale, pois o fator $(1+i/n)^{n}$ supera a soma $1+i$ para $n>1$. Consequentemente, $i_{ef}>i$: a taxa efetiva é maior que a taxa nominal quando a capitalização ocorre mais de uma vez por período.
