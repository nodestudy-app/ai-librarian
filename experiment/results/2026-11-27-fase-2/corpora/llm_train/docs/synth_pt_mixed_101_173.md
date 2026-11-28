## Probabilidade condicional

A probabilidade condicional descreve como a informação de que um evento ocorreu altera a chance de outro evento, e ela aparece em situações práticas muito importantes, como a interpretação de testes diagnósticos. Em um teste diagnóstico, a sensibilidade é a probabilidade de resultado positivo dado que a pessoa tem a doença, ou seja, $P(\text{positivo} \mid \text{doença})$. Esse conceito se conecta diretamente com a prevalência da doença na população, pois é a probabilidade condicional que permite calcular a chance de alguém estar doente após receber um resultado positivo. A tabela a seguir resume os pontos centrais desta seção.

| Situação | O que acontece | Interpretação |
| --- | --- | --- |
| Teste para doença rara | Até um teste com alta sensibilidade e especificidade pode ter a maioria dos positivos falsos | O resultado positivo deve ser lido à luz da baixa prevalência |
| Eventos mutuamente exclusivos com probabilidade positiva | Nunca são independentes | Saber que um ocorreu garante que o outro não ocorreu |
| Sensibilidade de um teste | Probabilidade de resultado positivo dado que a pessoa tem a doença | Mede o desempenho do teste entre os doentes |

O primeiro ponto da tabela merece atenção especial: quando a doença é rara, até um teste com alta sensibilidade e especificidade pode ter a maioria dos positivos falsos. Isso acontece porque o número de pessoas doentes é pequeno em comparação com o número de pessoas sadias, de modo que mesmo uma pequena taxa de falsos positivos entre os sadios pode superar o número de verdadeiros positivos. O segundo ponto mostra uma relação entre exclusão mútua e independência: eventos mutuamente exclusivos com probabilidade positiva nunca são independentes. A razão é que a ocorrência de um deles torna impossível a ocorrência do outro, o que caracteriza uma forte dependência entre eles.

## Probabilidade condicional

A probabilidade condicional permite calcular a chance de um evento ocorrer quando temos informação adicional sobre outro evento. Com ela, escrevemos a probabilidade de $A$ dado $B$ como $P(A|B)$, e essa noção se conecta diretamente à ideia de independência entre eventos.

- Dois eventos são independentes quando $P(A \text{ e } B) = P(A) \cdot P(B)$.
- Pela lei da probabilidade total, $P(A)$ é a soma de $P(A|B_i) \cdot P(B_i)$ sobre uma partição de eventos $B_i$.

A independência significa que a ocorrência de um evento não altera a probabilidade do outro, o que fica registrado na igualdade $P(A \text{ e } B) = P(A) \cdot P(B)$. Quando essa igualdade não vale, os eventos são dependentes, e a probabilidade condicional se torna a ferramenta adequada para relacioná-los. Já a lei da probabilidade total é útil quando o espaço amostral é dividido em uma partição de eventos $B_i$, ou seja, em pedaços que cobrem todas as possibilidades. Nesse caso, a probabilidade de $A$ é obtida somando as contribuições de cada pedaço, calculadas como $P(A|B_i) \cdot P(B_i)$. Assim, condicionamento e partição se combinam para decompor problemas complexos em partes mais simples de analisar.

## Probabilidade condicional

A probabilidade condicional permite atualizar a chance de um evento quando temos informação sobre outro evento. Um ponto essencial é que, em geral, $P(A|B)$ é diferente de $P(B|A)$, ou seja, a probabilidade de $A$ dado $B$ não coincide, de modo geral, com a probabilidade de $B$ dado $A$. A tabela abaixo organiza esses dois aspectos centrais do tema.

| Conceito | O que afirma |
|---|---|
| Diferença entre condicionais | Em geral $P(A|B)$ é diferente de $P(B|A)$, e confundir as duas é a falácia do promotor. |
| Teorema de Bayes | Escreve $P(A|B)$ como $P(B|A) \cdot P(A)$ dividido por $P(B)$. |

A falácia do promotor é justamente o erro de tratar $P(A|B)$ como se fosse $P(B|A)$, trocando o papel do evento observado e do evento de interesse. Essa confusão é um erro clássico de interpretação de probabilidades condicionais. O teorema de Bayes oferece a relação correta entre as duas quantidades: ele expressa $P(A|B)$ por meio de $P(B|A) \cdot P(A)$ dividido por $P(B)$. Assim, quando conhecemos a probabilidade de $B$ dado $A$, a probabilidade prévia de $A$ e a probabilidade de $B$, podemos calcular a probabilidade condicional desejada sem incorrer na falácia do promotor.

## Probabilidade condicional

Muitas vezes queremos medir a probabilidade de um evento $A$ quando já sabemos que outro evento $B$ ocorreu. A ideia central é que, sabendo que $B$ aconteceu, o espaço de possibilidades fica restrito a $B$, e só interessa a parte de $A$ que se sobrepõe a $B$. Assim, a probabilidade de $A$ dado $B$ é a probabilidade de $A$ e $B$ dividida pela probabilidade de $B$. Em símbolos, escrevemos

$$P(A \mid B) = \frac{P(A \text{ e } B)}{P(B)},$$

e essa definição faz sentido quando $P(B) > 0$. De fato, se $P(B) = 0$, a divisão acima não poderia ser realizada, pois o denominador seria nulo. Quando $P(B) > 0$, a fórmula compara a ocorrência conjunta de $A$ e $B$ com a ocorrência de $B$, medindo a fração de $B$ em que $A$ também se realiza.
