## Probabilidade condicional

A probabilidade condicional surge quando temos informação parcial sobre um experimento aleatório e desejamos atualizar a probabilidade de um evento à luz dessa informação. Se sabemos que o evento $B$ ocorreu, a probabilidade de que ocorra também o evento $A$ é chamada de probabilidade de $A$ dado $B$, e é definida pela razão entre a probabilidade da interseção e a probabilidade do evento condicionante:

$$P(A|B) = \frac{P(A \cap B)}{P(B)}$$

Essa definição faz sentido apenas quando $P(B) > 0$, pois a divisão por zero não é definida. Intuitivamente, ao condicionar em $B$, restringimos o espaço de resultados àqueles em que $B$ ocorre, e a fórmula acima mede a fração desse novo espaço em que $A$ também ocorre. A partir dessa definição, podemos reescrever o numerador usando a própria fórmula condicional aplicada em sentido trocado, isto é, expressando $P(A \cap B)$ como $P(B|A) \cdot P(A)$. Substituindo na definição, obtemos o teorema de Bayes:

$$P(A|B) = \frac{P(B|A) \cdot P(A)}{P(B)}$$

Esse resultado é fundamental, pois permite calcular a probabilidade de $A$ dado $B$ quando conhecemos a probabilidade reversa, de $B$ dado $A$, juntamente com as probabilidades $P(A)$ e $P(B)$.

## Elasticidade

A elasticidade é uma medida de sensibilidade que relaciona variações de uma variável a variações de outra, e seu estudo revela comportamentos importantes da demanda. Dois resultados merecem destaque, pois organizam a comparação entre horizontes de tempo e entre tipos de bens.

| Resultado | O que ele afirma |
| --- | --- |
| Elasticidade e horizonte de tempo | A demanda costuma ser mais elástica no longo prazo do que no curto prazo. |
| Elasticidade-renda e tipo de bem | A elasticidade-renda é negativa para bens inferiores. |

O primeiro resultado mostra que o horizonte de tempo importa: como a demanda costuma ser mais elástica no longo prazo do que no curto prazo, os consumidores dispõem de mais tempo para ajustar seu comportamento quando o período considerado se alonga. O segundo resultado conecta a elasticidade-renda à classificação dos bens: como a elasticidade-renda é negativa para bens inferiores, um aumento na renda do consumidor se reflete em uma redução da quantidade demandada desses bens. Em conjunto, os dois resultados mostram que a elasticidade não é um número fixo, pois depende tanto do horizonte de tempo considerado quanto da natureza do bem em questão, o que torna sua interpretação sensível ao contexto em que é aplicada.

## Fotossíntese

A fotossíntese é um processo em que ocorre a liberação de oxigênio para o ambiente. Um ponto fundamental para compreender esse processo é identificar a origem desse oxigênio.

| Aspecto | Descrição |
|---|---|
| Processo | Fotossíntese |
| Produto liberado | Oxigênio ($O_2$) |
| Origem do oxigênio | Quebra da molécula de água ($H_2O$) |

O oxigênio liberado na fotossíntese vem da quebra da molécula de água. Isso significa que a água participa diretamente do processo e é dela que o oxigênio se origina. Quando a molécula de água é quebrada, o oxigênio que a compunha se torna disponível para ser liberado. Portanto, a presença de água é essencial para que haja liberação de oxigênio na fotossíntese. Em resumo, sem a quebra da molécula de água, não há origem para o oxigênio liberado nesse processo.

## Teoria dos jogos

Para entender por que certas ameaças não funcionam em um jogo, é preciso examinar o que aconteceria de fato se chegasse o momento de executá-las. Uma ameaça não crível é aquela que o jogador não teria interesse em cumprir chegada a hora. Isso significa que, embora anunciar a ameaça possa parecer vantajoso, quando o momento da decisão chega o jogador prefere não realizá-la, pois cumpri-la lhe traria um resultado pior do que não cumpri-la. Essa noção se conecta com o conceito de equilíbrio de Nash, que exige que cada jogador escolha uma estratégia da qual não queira se desviar unilateralmente. Se uma ameaça faz parte de uma estratégia que o jogador não deseja executar quando chega sua vez, ela não pode ser sustentada em um equilíbrio. Um exemplo clássico de ausência de equilíbrio em estratégias puras é o jogo de par ou ímpar. Nele, se um jogador escolhe par com certeza, o outro prefere escolher ímpar, e vice-versa. Assim, denotando por $p$ a probabilidade de escolher par, o valor esperado para o oponente é

$$\frac{1}{2}(+1) + \frac{1}{2}(-1) = 0,$$

o que ilustra que nenhuma escolha pura se sustenta. No jogo de par ou ímpar não há equilíbrio de Nash em estratégias puras.
