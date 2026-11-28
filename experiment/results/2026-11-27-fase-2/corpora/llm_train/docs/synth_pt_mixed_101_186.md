## Juros compostos

Para entender os juros compostos, é útil começar lembrando como funcionam os juros simples. Nos juros simples, os juros de cada período incidem apenas sobre o capital inicial. Isso significa que, a cada período, o acréscimo é sempre o mesmo, calculado sobre o valor inicial $C$, com taxa $i$. Assim, após $n$ períodos, o montante dos juros simples seria

$$J = C \cdot i \cdot n$$

Nos juros compostos, por outro lado, os juros de cada período passam a incidir sobre o capital atualizado, ou seja, sobre o montante do período anterior. Desse modo, a cada período o montante é multiplicado pelo fator $(1 + i)$. Após $n$ períodos, obtemos

$$M = C \cdot (1 + i)^n$$

Essa fórmula mostra como o capital cresce de forma exponencial quando os juros são compostos.

## Valor presente líquido

O valor presente líquido de um projeto é a soma dos fluxos descontados menos o investimento inicial. Em termos formais, se os fluxos de caixa são $CF_t$ para $t = 0, 1, \ldots, n$ e a taxa de desconto é $i$, então o valor presente líquido é dado por $VPL = \sum_{t=0}^{n} \frac{CF_t}{(1+i)^t}$, em que o fluxo inicial $CF_0$ corresponde, em geral, ao investimento inicial com sinal negativo. Essa medida permite avaliar se o projeto cria ou destrói valor: quando o resultado é positivo, os fluxos descontados superam o investimento realizado. A taxa interna de retorno é a taxa de desconto que torna o valor presente líquido igual a zero. Em outras palavras, trata-se da taxa $i$ que satisfaz a equação $\sum_{t=0}^{n} \frac{CF_t}{(1+i)^t} = 0$. A relação entre os dois conceitos é direta: enquanto o valor presente líquido depende de uma taxa de desconto escolhida pelo analista, a taxa interna de retorno é justamente aquela que zera essa medida. É importante observar, contudo, que a taxa interna de retorno nem sempre é única. Projetos com fluxos que trocam de sinal mais de uma vez podem ter mais de uma taxa interna de retorno. Isso ocorre porque cada mudança de sinal na sequência de fluxos pode gerar uma raiz adicional na equação que define a taxa interna de retorno. Nesses casos, a interpretação da taxa interna de retorno como critério único de decisão se torna ambígua, e o valor presente líquido, calculado a uma taxa de desconto adequada, permanece como referência mais confiável para a análise do projeto.

## Estequiometria

A estequiometria é a parte da química que estuda as relações quantitativas entre reagentes e produtos em uma reação química. Seu fundamento mais importante é a lei de Lavoisier, segundo a qual a massa total se conserva em uma reação química em sistema fechado. Isso significa que os átomos são apenas rearranjados durante a transformação, de modo que a soma das massas dos reagentes consumidos é igual à soma das massas dos produtos formados. Com base nessa conservação, é possível prever quanto de cada substância participa da reação, desde que se saiba qual reagente controla o processo. Em muitas situações, os reagentes não estão presentes em quantidades estequiométricas exatas, e então um deles se esgota antes dos demais. O reagente limitante é o que se esgota primeiro e determina a quantidade máxima de produto que pode ser obtida. Os outros reagentes, presentes em excesso, permanecem parcialmente sem reagir ao final do processo. Para realizar esses cálculos, é essencial conhecer a composição das substâncias envolvidas. A fórmula mínima dá a proporção mais simples entre os átomos de um composto, indicando a razão inteira mais reduzida entre os elementos que o constituem. A partir dela, e conhecendo as massas dos elementos, é possível relacionar a composição de uma amostra com as quantidades de matéria que nela existem. Assim, os três conceitos se articulam: a lei de Lavoisier garante que nada se perde em massa, a fórmula mínima descreve a proporção dos átomos em cada composto e a identificação do reagente limitante permite determinar a quantidade máxima de produto formado em uma reação.

## Valor presente líquido

O valor presente líquido (VPL) de um projeto é obtido descontando-se seus fluxos de caixa futuros à taxa de desconto apropriada e somando-se ao investimento inicial. Se os fluxos de caixa são $C_0, C_1, \ldots, C_n$, o cálculo segue a expressão

$$VPL = C_0 + \sum_{t=1}^{n} \frac{C_t}{(1+i)^t},$$

em que $i$ é a taxa de desconto utilizada. Quando o resultado é positivo, a soma dos valores presentes dos fluxos futuros supera o desembolso inicial, e o projeto cria valor à taxa de desconto usada. Isso significa que, avaliado àquela taxa, o projeto gera riqueza acima do retorno exigido. A taxa de desconto desempenha, portanto, papel central nessa avaliação. Como cada fluxo futuro é dividido por $(1+i)^t$, um aumento na taxa de desconto reduz o valor presente de fluxos futuros positivos, pois o fator de desconto se torna menor. Consequentemente, o VPL diminui quando a taxa sobe, o que pode transformar um projeto atrativo em um projeto rejeitado se a taxa de desconto refletir adequadamente o custo de oportunidade do capital.
