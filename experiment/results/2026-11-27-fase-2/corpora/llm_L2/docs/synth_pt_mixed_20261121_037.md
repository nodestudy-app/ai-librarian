## Valor presente líquido

O valor presente líquido é uma ferramenta central na avaliação de projetos, mas sua interpretação depende de características dos fluxos de caixa envolvidos. Duas situações merecem destaque, pois ilustram como o comportamento dos fluxos e a estrutura do desconto afetam a análise. A tabela a seguir organiza esses dois pontos.

| Situação | Consequência para a análise |
| --- | --- |
| Fluxos de caixa que trocam de sinal mais de uma vez | O projeto pode apresentar mais de uma taxa interna de retorno |
| Perpetuidade constante | O valor presente é obtido dividindo o fluxo pela taxa de desconto |

Quando os fluxos de caixa de um projeto trocam de sinal mais de uma vez, surge a possibilidade de existir mais de uma taxa interna de retorno. Isso ocorre porque cada mudança de sinal pode introduzir raízes adicionais na equação que define essa taxa, de modo que o analista não pode assumir, nesses casos, que existirá uma única taxa interna de retorno para o projeto. Já no caso de uma perpetuidade constante, o cálculo do valor presente é direto: basta tomar o fluxo e dividi-lo pela taxa de desconto. Em símbolos, o valor presente é $VP = \frac{FC}{i}$, em que $FC$ é o fluxo constante e $i$ é a taxa de desconto.

## Valor presente líquido

O valor presente líquido é uma ferramenta central para avaliar investimentos ao longo do tempo, pois permite comparar valores que ocorrem em datas diferentes. O ponto de partida é o cálculo do valor presente de cada fluxo de caixa futuro. O valor presente de um fluxo futuro é obtido dividindo-se esse fluxo por $(1 + i)^n$, em que $i$ é a taxa de desconto e $n$ é o número de períodos entre o momento presente e o recebimento do fluxo. Em símbolos, um fluxo $F$ que ocorre em $n$ períodos vale hoje $VP = \dfrac{F}{(1+i)^n}$. A taxa de desconto desempenha, portanto, um papel decisivo nesse cálculo. Quanto maior a taxa utilizada, menor o denominador da expressão cresce e menor se torna o valor presente obtido. Assim, aumentar a taxa de desconto reduz o valor presente de fluxos futuros positivos. Essa sensibilidade à taxa é o que faz com que a escolha de $i$ seja uma decisão relevante em qualquer análise de investimento. A tabela a seguir organiza os três conceitos fundamentais apresentados.

| Conceito | Definição |
| --- | --- |
| Valor presente de um fluxo futuro | O fluxo dividido por $(1 + i)^n$, com $i$ a taxa de desconto e $n$ o número de períodos |
| Efeito da taxa de desconto | Aumentar a taxa de desconto reduz o valor presente de fluxos futuros positivos |
| Taxa interna de retorno | A taxa de desconto que torna o valor presente líquido igual a zero |

Combinando esses elementos, o valor presente líquido de um projeto soma os valores presentes de todos os seus fluxos. A taxa interna de retorno surge então como um critério complementar: ela é a taxa de desconto que torna o valor presente líquido igual a zero, ou seja, o valor de $i$ que satisfaz $VPL = 0$.

## Valor presente líquido

O payback é uma técnica de análise de investimentos bastante simples e intuitiva, mas apresenta uma limitação importante que deve ser considerada pelo analista.

- O payback ignora os fluxos que ocorrem depois da recuperação do investimento.
- O valor presente líquido de um projeto é a soma dos fluxos descontados menos o investimento inicial.

A primeira limitação significa que dois projetos com o mesmo prazo de retorno podem ter desempenhos muito diferentes, pois tudo o que acontece após o payback simplesmente não é levado em conta na decisão. Um projeto que gera receitas expressivas depois da recuperação do capital pode parecer equivalente a outro que nada produz nesse período, o que pode levar a escolhas equivocadas. O valor presente líquido surge, nesse contexto, como um critério que contorna esse problema, pois considera todos os fluxos de caixa do projeto. Seu cálculo consiste em descontar cada fluxo para o valor presente e somá-los, subtraindo em seguida o investimento inicial, isto é, $VPL = \sum_{t=1}^{n} \frac{FC_t}{(1+i)^t} - I_0$. Assim, enquanto o payback olha apenas para o horizonte até a recuperação do capital, o valor presente líquido incorpora a totalidade dos fluxos, oferecendo uma visão mais completa da capacidade do projeto de gerar valor.

## Valor presente líquido

O valor presente líquido (VPL) mede o valor que um projeto agrega, descontando seus fluxos de caixa à taxa exigida. Seja $C_t$ o fluxo de caixa no período $t$ e $i$ a taxa de desconto; então

$$VPL = \sum_{t=0}^{n} \frac{C_t}{(1+i)^t}.$$

Para interpretar esse resultado, suponha que o projeto seja aceito e que seus fluxos sejam levados ao presente pela taxa $i$. Se o VPL é positivo, a soma descontada dos recebimentos excede a soma descontada dos desembolsos, de modo que, após remunerar o capital investido exatamente à taxa $i$, sobra um excedente em termos presentes. Esse excedente pertence aos proprietários do projeto, e é por isso que um projeto com valor presente líquido positivo cria valor à taxa de desconto usada. Em outras palavras, aceitar o projeto deixa a empresa mais rica em termos do valor presente medido a essa taxa, sem que seja necessário abrir mão da remuneração exigida pelo capital empregado.
