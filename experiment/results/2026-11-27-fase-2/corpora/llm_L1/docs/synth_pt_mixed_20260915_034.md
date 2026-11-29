## Trabalho e energia

Para determinar a energia potencial gravitacional de um corpo próximo à superfície da Terra, podemos partir do trabalho realizado pela força peso. Quando um corpo de massa $m$ é levado de uma altura inicial até uma altura $h$, a força necessária para sustentá-lo tem módulo igual ao peso, dado por $F = mg$, em que $g$ é a aceleração da gravidade. O trabalho realizado por essa força ao deslocar o corpo verticalmente uma distância $h$ é o produto da força pelo deslocamento:

$$W = mgh$$

Esse trabalho fica armazenado na forma de energia potencial gravitacional, de modo que, perto da superfície, a energia potencial gravitacional é a massa vezes a gravidade vezes a altura:

$$E_p = mgh$$

Assim, quanto maior a massa do corpo ou a altura em que se encontra, maior será sua energia potencial gravitacional.

## Polinômio de Taylor

A ideia central da aproximação de Taylor é substituir uma função $f$ por um polinômio que a imita o melhor possível perto de um ponto $a$. O polinômio de Taylor de grau $n$ de $f$ em torno de $a$ é construído justamente para coincidir com a função nesse ponto, e essa coincidência vai além do valor: ele tem o mesmo valor e as mesmas derivadas até a ordem $n$ que $f$ no ponto $a$. Em outras palavras, quanto maior o grau do polinômio, mais informações da função ele reproduz em $a$, o que torna a aproximação cada vez mais fiel na vizinhança desse ponto. O caso mais simples ilustra bem esse comportamento, como resume a tabela a seguir.

| Grau do polinômio | O que ele representa | O que coincide com $f$ em $a$ |
|---|---|---|
| $n = 1$ | A reta tangente ao gráfico de $f$ no ponto $a$ | Valor e primeira derivada |
| $n$ geral | Polinômio de Taylor de grau $n$ em torno de $a$ | Valor e derivadas até a ordem $n$ |

O polinômio de Taylor de grau 1, em particular, é a reta tangente ao gráfico de $f$ no ponto $a$, pois basta igualar o valor da função e o valor de sua derivada nesse ponto para obter a equação da tangente. Naturalmente, um polinômio de grau finito raramente reproduz $f$ exatamente, e por isso é fundamental medir o erro cometido. O resto de Lagrange cumpre esse papel: ele estima o erro da aproximação de Taylor por meio da derivada de ordem $n + 1$ de $f$ avaliada em algum ponto intermediário entre $a$ e o ponto onde a aproximação é usada. Assim, o comportamento dessa derivada de ordem $n + 1$ controla quão boa é a aproximação obtida.

## Trabalho e energia

Nesta seção, estudamos dois conceitos fundamentais da mecânica: potência e energia potencial elástica. Potência é a taxa de realização de trabalho, medida em watts. Isso significa que, quando um agente realiza trabalho ao longo do tempo, a potência descreve quão rapidamente esse trabalho é realizado, e a unidade watt expressa essa taxa no Sistema Internacional de Unidades. Já a energia potencial elástica aparece quando consideramos uma mola ideal de constante $k$ que sofre uma deformação $x$. Nesse caso, a energia potencial elástica armazenada na mola é $k \cdot x^2/2$. Note que essa grandeza depende da constante elástica da mola e do quadrado da deformação, de modo que a energia armazenada cresce com a deformação conforme indicado pela expressão $k \cdot x^2/2$. Os dois conceitos se conectam naturalmente: uma mola deformada armazena energia potencial elástica dada por $k \cdot x^2/2$, e a liberação dessa energia pode realizar trabalho ao longo do tempo, trabalho esse realizado a uma certa taxa, ou seja, com uma certa potência, medida em watts. Compreender potência como a taxa de realização de trabalho e saber calcular a energia potencial elástica $k \cdot x^2/2$ de uma mola ideal são ferramentas essenciais para a análise de muitos problemas de física.

## Integral definida

A integral definida de uma função $f$ no intervalo de $a$ a $b$, escrita como $\int_a^b f(x)\,dx$, possui uma interpretação geométrica fundamental quando a função é não negativa. Nesse caso, a integral definida entre $a$ e $b$ representa exatamente a área sob o gráfico de $f$ nesse intervalo, ou seja, a região limitada pelo gráfico da função, pelo eixo $x$ e pelas retas verticais nos extremos do intervalo. As propriedades principais estudadas nesta seção podem ser organizadas da seguinte forma.

| Propriedade | Enunciado | Interpretação |
|---|---|---|
| Área | Para $f$ não negativa, $\int_a^b f(x)\,dx$ é a área sob o gráfico de $f$ entre $a$ e $b$ | Conexão direta entre integral e geometria |
| Inversão dos limites | $\int_b^a f(x)\,dx = -\int_a^b f(x)\,dx$ | Trocar os limites de integração troca o sinal da integral |
| Linearidade | $\int_a^b (a f(x) + b g(x))\,dx = a \int_a^b f(x)\,dx + b \int_a^b g(x)\,dx$ | A integral respeita somas e múltiplos constantes |

A propriedade da inversão dos limites merece atenção especial, pois estende o significado da integral para situações em que o limite inferior é maior que o limite superior. Em outras palavras, inverter os limites de integração troca o sinal da integral definida, o que garante consistência na notação mesmo quando $a > b$. Já a linearidade mostra que a integral definida se comporta de maneira natural com operações algébricas: a integral de $a f + b g$ é igual a $a$ vezes a integral de $f$ mais $b$ vezes a integral de $g$. Isso significa que constantes multiplicativas podem ser retiradas da integral e que a integral de uma soma é a soma das integrais, facilitando o cálculo de expressões mais complexas a partir de funções conhecidas.
