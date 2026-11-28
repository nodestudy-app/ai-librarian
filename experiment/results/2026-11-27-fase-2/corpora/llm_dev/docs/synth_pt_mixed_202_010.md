## Espaços vetoriais

Um dos conceitos fundamentais no estudo de espaços vetoriais é a noção de independência linear, que descreve quando um conjunto de vetores não possui redundâncias entre seus elementos.

- Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos.
- Em símbolos, se $a_1 v_1 + a_2 v_2 + \cdots + a_n v_n = 0$, então a independência linear exige que $a_1 = a_2 = \cdots = a_n = 0$.

Em outras palavras, nenhuma escolha de coeficientes, exceto a escolha trivial em que todos são nulos, consegue produzir o vetor nulo a partir dos vetores do conjunto. Essa condição garante que cada vetor contribua de maneira essencial, sem poder ser compensado por uma combinação dos demais. A ideia será retomada nas próximas seções do curso.

## Limites

Ao estudar limites, é fundamental reconhecer situações em que o cálculo direto não fornece uma resposta imediata. A expressão $0/0$ é o exemplo mais importante de indeterminação, pois ela não possui um valor definido por si mesma. O quadro a seguir resume essa situação.

| Expressão | Classificação | Consequência para o limite |
| --- | --- | --- |
| $0/0$ | Indeterminação | O limite pode valer qualquer número |
| $0/0$ | Indeterminação | O limite pode não existir |

Quando uma substituição direta produz $0/0$, não se pode concluir nada apenas com esse resultado, pois a forma $0/0$ esconde comportamentos muito diferentes. De fato, diante de uma indeterminação desse tipo, o limite pode valer qualquer número, dependendo de como as funções envolvidas se comportam próximo ao ponto em questão. Além disso, é possível que o limite simplesmente não exista, e a ocorrência de $0/0$ não garante, portanto, existência nem valor para o limite.

## Espaços vetoriais

Um espaço vetorial de dimensão finita pode ser descrito por meio de bases, que são conjuntos de vetores que geram o espaço de modo independente. Um resultado fundamental da teoria garante que, escolhidas quaisquer duas bases de um mesmo espaço vetorial de dimensão finita, elas terão necessariamente o mesmo número de elementos. Esse número comum a todas as bases recebe o nome de dimensão do espaço vetorial. Assim, a dimensão é uma característica intrínseca do espaço, e não depende da base escolhida para representá-lo. As transformações lineares são funções entre espaços vetoriais que preservam as operações de soma e de produto por escalar. Dada uma transformação linear, é de grande interesse estudar o conjunto dos vetores do espaço de partida que são levados ao vetor nulo do espaço de chegada. Esse conjunto é chamado de núcleo da transformação linear. Em símbolos, o núcleo de uma transformação $T$ é o conjunto dos vetores $v$ tais que $T(v) = 0$. A noção de dimensão e a noção de núcleo se conectam naturalmente no estudo de transformações lineares entre espaços de dimensão finita, pois ambas descrevem aspectos estruturais essenciais dos espaços e das aplicações entre eles.

## Termodinâmica

A segunda lei da termodinâmica afirma que a entropia de um sistema isolado nunca diminui. Isso significa que, para qualquer processo que ocorra espontaneamente em um sistema isolado, a variação de entropia satisfaz

$$\Delta S \geq 0.$$

A igualdade vale apenas quando o sistema já se encontra em equilíbrio, pois nesse caso não há processo espontâneo acontecendo. Podemos usar esse princípio para entender a direção do fluxo de calor. Considere dois corpos, um mais quente e outro mais frio, formando juntos um sistema isolado. Se uma quantidade de calor $Q$ passasse do corpo frio para o corpo quente, a entropia total variaria de

$$\Delta S = \frac{Q}{T_q} - \frac{Q}{T_f} < 0,$$

já que $T_q > T_f$, o que violaria a segunda lei. Em contrapartida, se o calor $Q$ flui do corpo quente para o corpo frio, a variação de entropia total é

$$\Delta S = \frac{Q}{T_f} - \frac{Q}{T_q} > 0,$$

o que é permitido pela segunda lei. Concluímos que o calor flui espontaneamente do corpo mais quente para o mais frio, exatamente o que a experiência cotidiana confirma.
