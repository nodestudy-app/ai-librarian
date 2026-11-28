## Teste de hipóteses

O teste de hipóteses é uma ferramenta estatística que envolve riscos de decisão, e é fundamental compreender os erros que podem ocorrer ao utilizá-la. O erro do tipo I é rejeitar a hipótese nula quando ela é verdadeira. Em outras palavras, trata-se de concluir que existe um efeito ou uma diferença quando, na realidade, nada disso está presente. Já o erro do tipo II é não rejeitar a hipótese nula quando ela é falsa. Nesse caso, o pesquisador deixa de detectar um efeito que realmente existe. A probabilidade de cometer um erro do tipo I está diretamente ligada ao nível de significância adotado no teste, frequentemente fixado em $5\%$. Esse valor significa que, em um único teste, aceitamos uma chance de $5\%$ de rejeitar a hipótese nula mesmo sendo ela verdadeira. Contudo, um cuidado importante surge quando realizamos múltiplas comparações: fazer muitos testes ao mesmo nível de $5\%$ aumenta a chance de pelo menos um falso positivo. Isso ocorre porque, embora cada teste individualmente mantenha a taxa de $5\%$, a probabilidade de que pelo menos um deles rejeite incorretamente a hipótese nula cresce à medida que o número de testes aumenta. Assim, ao interpretar resultados de testes de hipóteses, é essencial ter em mente os dois tipos de erro e suas consequências. O erro do tipo I leva a conclusões falsamente positivas, enquanto o erro do tipo II leva à perda de detecção de efeitos reais. A escolha do nível de significância e a atenção ao número de testes realizados são, portanto, aspectos centrais para uma análise estatística adequada.

## Algoritmos de ordenação

O insertion sort funciona mantendo uma porção inicial do vetor já ordenada e inserindo cada novo elemento na posição correta dessa porção. Para inserir um elemento, o algoritmo desloca os elementos maiores uma posição à direita até encontrar o lugar adequado. Se o vetor já está quase ordenado, poucos deslocamentos são necessários, pois cada novo elemento raramente precisa percorrer muitas posições. No melhor caso, em que o vetor já está ordenado, o número de comparações é

$$
C(n) = \sum_{i=2}^{n} 1 = n - 1,
$$

ou seja, cresce de forma linear com o tamanho do vetor. É justamente por esse comportamento que o insertion sort é eficiente para vetores quase ordenados: quanto mais próxima a entrada está de estar ordenada, mais próximo o custo se aproxima desse caso linear, em contraste com o custo quadrático que ocorre quando o vetor está em ordem inversa.

## Circuitos elétricos

Para compreender o comportamento de um circuito elétrico, é fundamental dominar três relações básicas que aparecem constantemente na análise de circuitos. Elas envolvem a potência dissipada em um resistor, a característica dos circuitos em série e a lei das malhas de Kirchhoff. A tabela a seguir organiza esses três resultados de forma resumida.

| Conceito | Enunciado |
| --- | --- |
| Potência em um resistor | A potência dissipada em um resistor é a tensão vezes a corrente, isto é, $P = V \cdot I$. |
| Circuito em série | Em um circuito em série, a corrente é a mesma em todos os elementos. |
| Lei das malhas de Kirchhoff | A soma das tensões ao longo de uma malha fechada é zero. |

Comecemos pela potência dissipada em um resistor, que é obtida multiplicando-se a tensão sobre o resistor pela corrente que o atravessa, ou seja, $P = V \cdot I$. Essa relação permite calcular quanta energia é dissipada por segundo em cada elemento resistivo do circuito. Em um circuito em série, os elementos são percorridos pela mesma corrente, pois não há ramificações no caminho. Assim, se um resistor em série dissipa potência, o cálculo usa a mesma corrente que atravessa todos os demais elementos. A lei das malhas de Kirchhoff complementa essa análise ao afirmar que a soma das tensões ao longo de uma malha fechada é zero. Percorrendo o circuito em um sentido escolhido, as quedas e as elevações de tensão se cancelam exatamente. Combinando essas três relações, é possível relacionar a corrente comum de um circuito em série às tensões individuais dos elementos e, a partir delas, às potências dissipadas em cada resistor.

## Teste de hipóteses

O teste de hipóteses é um procedimento fundamental da estatística inferencial, pois permite avaliar afirmações sobre uma população a partir de dados amostrais. Nele, formulam-se duas hipóteses concorrentes: a hipótese nula, geralmente representada por $H_0$, e a hipótese alternativa, $H_1$. Os pontos essenciais dessa avaliação são:

- A hipótese nula funciona como a suposição de partida, sendo aquela que se busca confrontar com os dados observados.
- O p-valor é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula.
- Quanto menor o p-valor, menor a compatibilidade entre os dados e a hipótese nula, o que orienta a decisão do teste.

Assim, o p-valor resume, em uma única medida, o quanto o resultado observado se afasta do esperado sob $H_0$. Com base nele, o pesquisador decide se rejeita ou não a hipótese nula, sempre lembrando que essa decisão envolve um critério de significância previamente estabelecido.
