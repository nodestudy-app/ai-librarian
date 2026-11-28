## Juros compostos

Os juros compostos caracterizam-se pelo fato de que, a cada período, os juros incidem sobre o capital acrescido dos juros acumulados até então. Assim, se $i$ é a taxa por período e $n$ é o número de períodos, o montante $M$ obtido a partir de um capital $C$ é dado por

$$M = C(1+i)^n,$$

ou seja, o montante a juros compostos é o capital vezes $(1+i)$ elevado ao número de períodos. Essa fórmula decorre da aplicação sucessiva do fator de crescimento $(1+i)$ em cada período: após o primeiro período o capital vale $C(1+i)$, após o segundo vale $C(1+i)^2$, e assim por diante, de modo que após $n$ períodos o fator aparece elevado à potência $n$. Quando o número de capitalizações dentro de cada período cresce sem limite, chegamos à capitalização contínua. Nesse regime, o fator $(1+i)^n$ é substituído por uma exponencial de base $e$, e o montante passa a ser o capital vezes $e$ elevado a taxa vezes tempo. Em notação, se $r$ é a taxa e $t$ o tempo,

$$M = C\,e^{rt}.$$

A capitalização contínua é, portanto, o caso limite da fórmula composta quando a frequência de capitalização tende ao infinito.

## Determinante

O determinante é uma função que associa a cada matriz quadrada um único número real, e é justamente esse número que revela se a matriz pode ser invertida. A conexão central é a seguinte: uma matriz quadrada é invertível exatamente quando seu determinante é diferente de zero. Assim, calcular o determinante é o caminho mais direto para decidir a invertibilidade de uma matriz, sem precisar tentar construir a inversa. Além do papel algébrico, o determinante também carrega um significado geométrico importante. No caso de uma matriz $2 \times 2$, o valor absoluto do determinante corresponde à área do paralelogramo gerado pelas colunas da matriz. Isso mostra que o determinante mede, em módulo, como a transformação associada à matriz dilata ou comprime o plano. Há ainda uma propriedade que conecta o determinante à multiplicação de matrizes: o determinante do produto de duas matrizes é o produto dos determinantes. Em símbolos, se $A$ e $B$ são matrizes quadradas de mesma ordem, vale $\det(AB) = \det(A)\,\det(B)$. Essa identidade é muito útil, pois permite calcular o determinante de um produto sem efetuar a multiplicação das matrizes. A tabela a seguir resume os três fatos fundamentais apresentados nesta seção.

| Fato | Enunciado | Interpretação |
| --- | --- | --- |
| Invertibilidade | Uma matriz quadrada é invertível exatamente quando seu determinante é diferente de zero | O determinante decide se existe matriz inversa |
| Geometria | Em módulo, o determinante de uma matriz $2 \times 2$ é a área do paralelogramo gerado por suas colunas | O determinante mede área no plano |
| Produto | O determinante do produto de duas matrizes é o produto dos determinantes | $\det(AB) = \det(A)\,\det(B)$ |

Com esses três fatos, você dispõe do essencial sobre determinantes para o restante do curso.

## Juros compostos

Os juros compostos têm um comportamento que costuma surpreender quem está acostumado a cálculos lineares. Quando um capital cresce a uma taxa de $1\%$ ao mês, a taxa anual equivalente em regime de juros compostos é cerca de $12{,}68\%$, e não simplesmente $12\%$. Essa diferença entre a soma das taxas mensais e o resultado da capitalização composta é um dos pontos mais importantes para entender esse regime. A tabela a seguir organiza os três pontos centrais deste texto.

| Conceito | Enunciado |
| --- | --- |
| Taxa anual equivalente | A taxa anual equivalente a $1\%$ ao mês em juros compostos é cerca de $12{,}68\%$. |
| Regra do 72 | O tempo para dobrar o capital é aproximadamente $72$ dividido pela taxa percentual por período. |
| Taxa efetiva e nominal | A taxa efetiva é maior que a taxa nominal quando a capitalização ocorre mais de uma vez por período. |

A regra do 72 é um atalho prático muito usado para estimativas rápidas. Pela regra do 72, o tempo para dobrar o capital é aproximadamente $72$ dividido pela taxa percentual por período. Assim, quanto maior a taxa de cada período, menor o tempo necessário para que o capital dobre. Vale destacar ainda a distinção entre taxa efetiva e taxa nominal. A taxa efetiva é maior que a taxa nominal quando a capitalização ocorre mais de uma vez por período. Esse fenômeno está diretamente ligado ao efeito da capitalização composta que explica a taxa anual de $12{,}68\%$ mencionada anteriormente. Compreender essas três ideias juntas ajuda a interpretar corretamente taxas anunciadas em períodos diferentes e a comparar ofertas de forma consistente.

## Limites

O conceito de limite é fundamental para o estudo do Cálculo. Dizemos que o limite de $f(x)$ quando $x$ tende a $a$ é $L$ quando $f(x)$ fica tão perto de $L$ quanto se queira para $x$ suficientemente perto de $a$, com $x$ diferente de $a$. É importante observar que, nessa definição, o valor de $f$ no próprio ponto $a$ não é considerado, pois exige-se apenas que $x$ seja diferente de $a$. O que interessa é o comportamento da função nas vizinhanças do ponto, ou seja, para valores de $x$ que se aproximam de $a$. Ao calcular limites, deparamo-nos frequentemente com a expressão $\frac{0}{0}$, que é uma indeterminação: o limite pode valer qualquer número ou não existir. Isso significa que, diante de um quociente desse tipo, não podemos concluir diretamente qual é o valor do limite, sendo necessário analisar mais cuidadosamente a função envolvida para decidir se ele existe e, caso exista, qual número ele iguala.
