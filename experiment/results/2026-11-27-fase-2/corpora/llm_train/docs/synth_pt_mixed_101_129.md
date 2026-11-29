## Teoria dos jogos

A teoria dos jogos estuda situações em que o resultado para cada participante depende das escolhas de todos, e não apenas da sua própria decisão. O conceito central dessa análise é o equilíbrio de Nash, que descreve uma situação estável de interação estratégica. Um equilíbrio de Nash é um perfil de estratégias em que nenhum jogador ganha ao mudar sozinho de estratégia. Em outras palavras, se todos os demais mantiverem suas escolhas, nenhum participante tem incentivo para desviarse unilateralmente, pois isso não melhoraria seu resultado. Essa noção se aplica tanto a jogos simultâneos quanto a jogos sequenciais, nos quais os jogadores agem em momentos distintos e podem observar as decisões anteriores dos outros. Em jogos sequenciais, a indução retroativa encontra o equilíbrio perfeito em subjogos. O procedimento consiste em raciocinar do fim do jogo para trás: em cada ponto de decisão, o jogador escolhe a ação que maximiza seu pagamento dado o que ocorrerá depois, e esse raciocínio se propaga até o início do jogo. Dessa forma, obtém-se um equilíbrio que é coerente não apenas globalmente, mas também em cada parte do jogo considerada isoladamente. Um resultado fundamental garante a existência de soluções estratégicas em condições bastante gerais. Todo jogo finito admite pelo menos um equilíbrio de Nash, possivelmente em estratégias mistas. Isso significa que, mesmo quando não há equilíbrio em estratégias puras, ele pode surgir quando os jogadores randomizam suas escolhas segundo probabilidades adequadas. Assim, a existência de equilíbrio é assegurada para qualquer jogo com número finito de jogadores e de estratégias, o que torna o equilíbrio de Nash uma ferramenta universal de análise, complementada, nos jogos sequenciais, pelo refinamento obtido por indução retroativa.

## Teoria dos jogos

A teoria dos jogos oferece exemplos clássicos que ilustram como a racionalidade individual pode conflitar com o interesse coletivo. Dois deles são o dilema dos prisioneiros e o jogo de par ou ímpar, resumidos a seguir.

| Jogo | Resultado principal | Interpretação |
| --- | --- | --- |
| Dilema dos prisioneiros | Confessar é estratégia dominante para os dois jogadores | Ambos ficariam melhor calando |
| Par ou ímpar | Não há equilíbrio de Nash em estratégias puras | Nenhuma escolha fixa se sustenta |

No dilema dos prisioneiros, cada jogador tem uma estratégia dominante, ou seja, uma escolha que é melhor independentemente do que o outro faça. Essa estratégia é confessar, e ela vale para os dois jogadores. O paradoxo é que, ao confessarem ambos, cada um segue sua racionalidade individual, embora ambos ficassem melhor calando. Já no jogo de par ou ímpar a situação é diferente, pois o interesse dos jogadores é estritamente oposto. Nesse jogo não há equilíbrio de Nash em estratégias puras, o que significa que nenhuma combinação fixa de escolhas é estável contra desvios. Comparando os dois exemplos, vemos que o dilema dos prisioneiros mostra a tensão entre dominância e eficiência, enquanto o par ou ímpar mostra a ausência de estabilidade em estratégias puras.

## Teoria dos jogos

A teoria dos jogos estuda situações em que o resultado para cada jogador depende não apenas de sua própria escolha, mas também das escolhas dos demais. Um conceito central é o de estratégia estritamente dominante: uma estratégia é estritamente dominante quando rende mais que qualquer outra, seja qual for a escolha dos demais. Formalmente, se $s_i$ é a estratégia do jogador $i$ e $s_{-i}$ denota o perfil de estratégias dos outros jogadores, dizemos que $s_i$ é estritamente dominante quando

$$u_i(s_i, s_{-i}) > u_i(s_i', s_{-i}) \quad \text{para toda estratégia alternativa } s_i' \text{ e todo } s_{-i}.$$

Quando um jogador dispõe de tal estratégia, não há motivo para escolher outra, pois ela é a melhor resposta independentemente do que os adversários façam. Esse critério permite prever o comportamento racional sem necessidade de suposições adicionais sobre as expectativas dos jogadores. Um segundo resultado importante diz respeito aos jogos repetidos. A repetição indefinida de um jogo pode sustentar a cooperação que não se sustenta em uma rodada única. A intuição é que, em um jogo com horizonte indefinido, cada jogador tem incentivo para cooperar hoje, pois desviar pode provocar retaliações futuras que eliminam os ganhos de curto prazo obtidos com a desviação. Assim, a perspectiva de interações futuras transforma incentivos que, em uma rodada única, levariam à não cooperação.

## Teoria dos jogos

Para entender o que caracteriza uma ameaça não crível, podemos raciocinar em termos da decisão do jogador no momento de agir. Suponha que um jogador anuncie uma ameaça e que, se ela for levada a sério, o oponente se desvia de sua estratégia. O valor da ameaça para quem a profere pode ser representado por

$$U(\text{cumprir}) - U(\text{não cumprir}).$$

Se, chegada a hora de agir, esse valor for negativo, ou seja,

$$U(\text{cumprir}) < U(\text{não cumprir}),$$

então o jogador prefere não cumprir o que prometeu. Uma ameaça não crível é exatamente aquela que o jogador não teria interesse em cumprir chegada a hora. Por isso, o oponente racional desconsidera tal ameaça, pois sabe que, quando o momento da decisão chegar, quem a fez terá incentivo para recuar. A credibilidade, portanto, depende da consistência entre o anúncio e o interesse posterior de quem o fez.
