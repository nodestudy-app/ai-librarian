## Valor presente líquido

O valor presente líquido é uma ferramenta central para avaliar projetos de investimento, pois permite comparar o valor do dinheiro hoje com o valor do dinheiro no futuro. A ideia fundamental é que um fluxo de caixa que só será recebido mais adiante vale menos hoje, e a taxa de desconto é justamente o instrumento que traduz essa relação entre o futuro e o presente.

- O valor presente de um fluxo futuro é obtido dividindo esse fluxo por $(1 + i)$ elevado ao número de períodos, em que $i$ é a taxa de desconto.
- Um projeto com valor presente líquido positivo cria valor à taxa de desconto usada.
- A taxa interna de retorno é a taxa de desconto que torna o valor presente líquido igual a zero.

A partir da primeira ideia, entende-se por que o desconto funciona: se um fluxo $F$ será recebido daqui a $n$ períodos, seu valor presente é $F / (1 + i)^n$. Quanto maior a taxa ou o número de períodos, menor o valor presente do fluxo. Com isso, o valor presente líquido de um projeto soma os valores presentes de todos os seus fluxos, e a interpretação é direta: se o resultado é positivo, o projeto cria valor à taxa de desconto usada, ou seja, ele rende mais do que aquilo que aquela taxa representa. Se o resultado é negativo, o projeto destrói valor nessa mesma referência. A taxa interna de retorno complementa essa análise, pois é exatamente a taxa de desconto que faz o valor presente líquido se anular. Ela indica o ponto de equilíbrio entre criar e destruir valor, servindo de comparação natural com a taxa de desconto adotada na avaliação.

## Valor presente líquido

O valor presente líquido (VPL) de um projeto é obtido descontando-se todos os fluxos de caixa à taxa de desconto $i$ e somando-os ao investimento inicial. Se o investimento inicial $C_0$ é seguido dos fluxos $C_1, C_2, \ldots, C_n$, escrevemos

$$VPL = -C_0 + \frac{C_1}{1+i} + \frac{C_2}{(1+i)^2} + \cdots + \frac{C_n}{(1+i)^n}.$$

O projeto é aceito quando o VPL é positivo, pois ele mede o ganho líquido em valores de hoje. Essa métrica contrasta com o payback, que apenas mede quanto tempo leva para recuperar o investimento. O payback ignora os fluxos que ocorrem depois da recuperação do investimento, de modo que um projeto pode parecer atrativo mesmo que os fluxos posteriores sejam negativos ou pouco expressivos. O VPL, ao contrário, incorpora todos os fluxos até o horizonte do projeto, evitando essa distorção. Outra ferramenta usual é a taxa interna de retorno (TIR), definida como a taxa $i$ que zera o VPL. Para encontrá-la, resolvemos

$$-C_0 + \frac{C_1}{1+i} + \frac{C_2}{(1+i)^2} + \cdots + \frac{C_n}{(1+i)^n} = 0.$$

Projetos com fluxos que trocam de sinal mais de uma vez podem ter mais de uma taxa interna de retorno, pois a equação acima pode ter múltiplas raízes. Nesses casos, a TIR deixa de indicar de forma unívoca a rentabilidade, e o VPL permanece o critério mais confiável.

## Valor presente líquido

O valor presente líquido de um projeto é a soma dos fluxos descontados menos o investimento inicial. Essa medida permite comparar o valor que o projeto gera ao longo do tempo com o desembolso necessário para iniciá-lo, trazendo todos os valores a um mesmo momento por meio do desconto. Para entender a construção, considere que cada fluxo de caixa futuro é descontado a uma taxa apropriada e, em seguida, todos os valores descontados são somados. Subtraindo o investimento inicial dessa soma, obtemos

$$VPL = \sum_{t=1}^{n} \frac{FC_t}{(1+i)^t} - I_0$$

em que $FC_t$ representa o fluxo do período $t$, $i$ é a taxa de desconto e $I_0$ é o investimento inicial. Um caso particular importante surge quando os fluxos se estendem indefinidamente e permanecem constantes. Nesse caso, o valor presente de uma perpetuidade constante é o fluxo dividido pela taxa de desconto, ou seja,

$$VP = \frac{FC}{i}$$

Esse resultado simplifica bastante o cálculo, pois elimina a necessidade de somar infinitos termos descontados. Combinando a fórmula da perpetuidade com a definição de valor presente líquido, é possível tratar projetos com fluxos constantes e horizonte indefinido de maneira direta, descontando o fluxo pela taxa e subtraindo o investimento inicial.

## Valor presente líquido

O valor presente líquido depende diretamente da taxa de desconto utilizada para trazer os fluxos de caixa futuros a valor presente. Quando a taxa de desconto aumenta, o fator de desconto $1/(1+i)^t$ se torna menor para cada período, o que reduz o valor presente de fluxos futuros positivos. Em outras palavras, quanto maior a taxa aplicada, menos valem hoje os recebimentos que ocorrerão no futuro, pois cada fluxo positivo é descontado de forma mais intensa. Essa relação inversa entre a taxa de desconto e o valor presente dos fluxos positivos faz com que projetos avaliados com taxas mais altas apresentem valores presentes líquidos menores, já que os desembolsos iniciais permanecem inalterados enquanto as entradas futuras perdem valor. Por isso, a escolha da taxa de desconto é uma decisão sensível na análise de investimentos, pois pequenas variações nela podem alterar significativamente o resultado do cálculo.
