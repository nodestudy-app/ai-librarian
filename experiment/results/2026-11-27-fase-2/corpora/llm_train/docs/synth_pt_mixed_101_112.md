## Juros compostos

Os juros compostos caracterizam-se pelo fato de que, a cada período, os juros incidem sobre o capital atualizado, e não apenas sobre o valor inicial. Dessa forma, o montante cresce de maneira acelerada ao longo do tempo. O montante obtido após $n$ períodos, a uma taxa $i$ por período, a partir de um capital $C$, é dado por $M = C \cdot (1 + i)^n$, ou seja, o capital vezes $(1 + i)$ elevado ao número de períodos. Essa fórmula permite calcular quanto o investimento valerá em qualquer horizonte de tempo, bastando substituir o número de períodos desejado. Uma consequência prática muito útil desse crescimento é a possibilidade de estimar rapidamente quanto tempo é necessário para que o capital inicial dobre de valor, sem precisar resolver a equação do montante de forma exata. Para essa estimativa utiliza-se a regra do 72, segundo a qual o tempo para dobrar o capital é aproximadamente $72$ dividido pela taxa percentual por período. Assim, se a taxa for de $6\%$ ao período, o capital dobra em cerca de $72 \div 6 = 12$ períodos. Quanto maior a taxa, menor o tempo de duplicação, o que evidencia o efeito poderoso dos juros compostos no crescimento do dinheiro ao longo do tempo.

## Teoria dos jogos

A teoria dos jogos estuda situações em que o resultado para cada participante depende das escolhas de todos. Um conceito central é o equilíbrio de Nash, situação em que nenhum jogador tem interesse em mudar unilateralmente sua estratégia. Um resultado fundamental garante que todo jogo finito admite pelo menos um equilíbrio de Nash, possivelmente em estratégias mistas. Isso significa que, mesmo quando não há equilíbrio em estratégias puras, ele sempre existe quando se permite que os jogadores randomizem suas escolhas. Para ver como isso funciona, considere um jogo com dois jogadores, em que o jogador 1 usa a estratégia pura $s$ com probabilidade $p$ e o jogador 2 usa a estratégia pura $t$ com probabilidade $q$. Um equilíbrio misto é um par $(p, q)$ tal que cada jogador é indiferente entre suas estratégias puras, ou seja,

$$U_1(s, q^*) = U_1(s', q^*) \quad \text{e} \quad U_2(p^*, t) = U_2(p^*, t'),$$

onde as probabilidades do oponente tornam ambos indiferentes. Como as probabilidades podem variar continuamente, esse sistema sempre tem solução em jogos finitos. Um exemplo clássico é o dilema dos prisioneiros, em que cada jogador escolhe entre confessar ou calar. Nesse jogo, confessar é estratégia dominante para os dois jogadores, embora ambos ficassem melhor calando. Assim, o equilíbrio de Nash resulta em um desfecho que não é o melhor possível para o grupo, ilustrando como a racionalidade individual pode levar a um resultado coletivamente pior.

## Teorema central do limite

O teorema central do limite é um resultado fundamental sobre o comportamento de médias de variáveis aleatórias. Ele diz que a média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal. Em outras palavras, quando calculamos a média $\bar{X}$ de um grande número de variáveis com essas características, sua distribuição se aproxima da distribuição normal, mesmo que as variáveis originais não sejam normais. Para organizar as informações essenciais sobre esse teorema, considere a tabela a seguir.

| Aspecto | O que o teorema estabelece |
| --- | --- |
| Conclusão | A média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal |
| Condição | As variáveis devem ter variância finita |

A condição exigida pelo teorema merece destaque: o teorema central do limite exige que as variáveis tenham variância finita. Isso significa que a hipótese de variância finita, isto é, a exigência de que $\operatorname{Var}(X) < \infty$, faz parte do enunciado do resultado. Assim, os dois pontos centrais que o estudante deve reter são a conclusão de normalidade aproximada para a média e a hipótese de variância finita das variáveis envolvidas. Sem atender à condição sobre a variância, não se pode aplicar o teorema para justificar a aproximação normal da média.

## Juros compostos

Nos regimes de capitalização, a forma como os juros são calculados muda completamente o comportamento do montante ao longo do tempo. Dois casos merecem destaque: os juros simples e a capitalização contínua. Nos juros simples, os juros de cada período incidem apenas sobre o capital inicial. Isso significa que o valor dos juros gerados permanece constante de um período para o outro, pois a base de cálculo nunca é atualizada. Já na capitalização contínua, o montante é o capital vezes $e$ elevado a taxa vezes tempo, ou seja, $M = C \cdot e^{i \cdot t}$. Aqui, a base de cálculo é atualizada continuamente, o que faz o montante crescer de maneira exponencial. A tabela a seguir organiza a comparação entre os dois regimes:

| Regime | Base de incidência dos juros | Expressão do montante |
| --- | --- | --- |
| Juros simples | Apenas o capital inicial | Incidência por período sobre o capital inicial |
| Capitalização contínua | Atualização contínua do capital | $M = C \cdot e^{i \cdot t}$ |

Perceba que, enquanto no regime simples a base permanece fixa, na capitalização contínua o montante é dado pelo capital multiplicado por $e^{i \cdot t}$, refletindo o efeito da atualização constante da base de cálculo.
