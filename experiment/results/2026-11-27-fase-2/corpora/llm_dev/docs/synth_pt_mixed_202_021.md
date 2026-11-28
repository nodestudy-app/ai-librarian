## Valor presente líquido

O valor presente líquido é uma ferramenta central na análise de investimentos, pois permite comparar o valor do dinheiro no tempo ao trazer todos os fluxos de caixa de um projeto para o momento presente. O procedimento consiste em descontar cada fluxo futuro por meio da taxa de desconto, aplicando o fator $1/(1+i)^t$, e somar os resultados para obter o valor presente do projeto. Uma propriedade importante desse cálculo é que aumentar a taxa de desconto reduz o valor presente de fluxos futuros positivos. Isso ocorre porque a taxa de desconto funciona como um fator de penalização do tempo: quanto maior ela for, menor será o peso atribuído a cada fluxo que só se realizará em datas futuras. Em consequência, projetos cujos retornos se concentram em períodos mais distantes são os mais sensíveis a variações dessa taxa, e uma elevação na taxa exigida pode transformar um projeto aparentemente atrativo em um projeto com valor presente negativo. Essa sensibilidade evidencia uma limitação de critérios alternativos de avaliação. O payback, por exemplo, mede apenas o tempo necessário para recuperar o investimento inicial, e o payback ignora os fluxos que ocorrem depois da recuperação do investimento. Assim, um projeto pode parecer equivalente a outro pelo critério do payback e ainda assim gerar valor bem diferente, justamente porque os fluxos posteriores, que o valor presente líquido captura adequadamente, são desconsiderados.

## Valor presente líquido

O valor presente líquido (VPL) de um projeto é obtido descontando-se seus fluxos de caixa a uma taxa de desconto $i$ e somando-se os resultados. Se os fluxos de caixa são $CF_0, CF_1, \dots, CF_n$, o VPL é dado por

$$VPL(i) = \sum_{t=0}^{n} \frac{CF_t}{(1+i)^t}.$$

A taxa interna de retorno (TIR) surge quando perguntamos qual taxa de desconto faz o projeto ficar exatamente em equilíbrio, isto é, quando o valor das entradas descontadas compensa precisamente o valor das saídas. Formalmente, a taxa interna de retorno é a taxa de desconto que torna o valor presente líquido igual a zero, o que significa que ela satisfaz a equação

$$\sum_{t=0}^{n} \frac{CF_t}{(1+TIR)^t} = 0.$$

Para entender quantas soluções essa equação pode ter, observe que, ao multiplicarmos ambos os lados por $(1+TIR)^n$, obtemos um polinômio em $(1+TIR)$ cujos coeficientes são os fluxos de caixa. Cada mudança de sinal na sequência dos fluxos corresponde a uma troca de sinal entre coeficientes consecutivos do polinômio. Projetos com fluxos que trocam de sinal mais de uma vez podem ter mais de uma taxa interna de retorno, pois o polinômio resultante pode apresentar mais de uma raiz positiva. Nesses casos, a análise do projeto pela TIR exige cuidado, já que não há uma única taxa que resuma o mérito do investimento.

## Valor presente líquido

O valor presente líquido é uma ferramenta central para avaliar se um projeto merece ser aceito. Quando calculamos o valor presente líquido de um projeto e obtemos um resultado positivo, isso significa que o projeto cria valor à taxa de desconto usada no cálculo. Em outras palavras, um projeto com valor presente líquido positivo gera retorno superior ao custo de oportunidade representado por essa taxa, e por isso sua aceitação aumenta a riqueza dos investidores. Um caso particularmente importante para o cálculo de valores presentes é o das perpetuidades. O valor presente de uma perpetuidade constante é o fluxo dividido pela taxa de desconto, ou seja, $VP = \frac{C}{r}$, em que $C$ é o fluxo periódico constante e $r$ é a taxa de desconto. Esse resultado é muito útil porque permite avaliar de forma imediata fluxos de caixa que se repetem indefinidamente.

- Um projeto com valor presente líquido positivo cria valor à taxa de desconto usada.
- O valor presente de uma perpetuidade constante é o fluxo dividido pela taxa de desconto.

Com esses dois resultados em mãos, o estudante consegue tanto decidir sobre a aceitação de projetos quanto calcular o valor de fluxos constantes sem fim.

## Valor presente líquido

O conceito de valor presente é fundamental para a análise de investimentos, pois permite comparar valores monetários situados em momentos diferentes do tempo. O valor presente de um fluxo futuro é obtido dividindo-se esse fluxo por $(1 + i)$ elevado ao número de períodos, em que $i$ representa a taxa de desconto por período. Assim, um fluxo $F$ que ocorrerá em $n$ períodos tem valor presente dado por $F / (1 + i)^n$, o que traduz a ideia de que dinheiro disponível no futuro vale menos do que dinheiro disponível hoje. Quando avaliamos um projeto completo, porém, não consideramos apenas um fluxo isolado, mas toda a sequência de recebimentos e pagamentos que ele gera ao longo do tempo, além do desembolso necessário para iniciá-lo. É nesse contexto que surge o valor presente líquido. O valor presente líquido de um projeto é a soma dos fluxos descontados menos o investimento inicial. Em outras palavras, calcula-se o valor presente de cada fluxo futuro do projeto, somam-se esses valores e, do resultado, subtrai-se o valor investido no início. Dessa forma, o valor presente líquido reúne, em um único número, o efeito combinado dos retornos futuros descontados e do capital aplicado.
