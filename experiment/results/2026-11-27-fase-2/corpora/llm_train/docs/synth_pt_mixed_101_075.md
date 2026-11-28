## Circuitos elétricos

Os circuitos elétricos podem ser analisados com o auxílio de duas ferramentas fundamentais: a lei de Ohm e a lei dos nós de Kirchhoff. A lei de Ohm relaciona as grandezas de um resistor, afirmando que a tensão em um resistor é a resistência vezes a corrente, ou seja, $V = R \cdot i$. Já a lei dos nós de Kirchhoff trata do comportamento das correntes em um ponto de conexão do circuito, estabelecendo que a soma das correntes que chegam a um nó é igual à soma das que saem. A tabela a seguir organiza o que cada uma dessas ferramentas afirma.

| Ferramenta | Grandeza envolvida | O que afirma |
| --- | --- | --- |
| Lei de Ohm | Tensão, resistência e corrente | A tensão em um resistor é a resistência vezes a corrente, isto é, $V = R \cdot i$ |
| Lei dos nós de Kirchhoff | Correntes em um nó | A soma das correntes que chegam a um nó é igual à soma das que saem |

Perceba que as duas ferramentas são complementares. Enquanto a lei de Ohm descreve o comportamento de um elemento individual, o resistor, a lei dos nós de Kirchhoff descreve uma condição de equilíbrio das correntes em um ponto do circuito.

## Circuitos elétricos

Os circuitos elétricos podem combinar resistores de duas maneiras fundamentais: em série e em paralelo. Em um circuito em série, os elementos são ligados um após o outro, formando um único caminho para a corrente elétrica. Nessa configuração, a corrente é a mesma em todos os elementos do circuito, pois não há ramificações por onde ela possa se dividir. Quanto às resistências, os resistores em série somam suas resistências, de modo que a resistência equivalente é dada por $R_{eq} = R_1 + R_2 + \cdots + R_n$. Já na associação em paralelo, os resistores são conectados de modo que todos fiquem ligados aos mesmos dois pontos do circuito, criando caminhos alternativos para a corrente. Nesse caso, o inverso da resistência equivalente é a soma dos inversos das resistências, o que se escreve como $\frac{1}{R_{eq}} = \frac{1}{R_1} + \frac{1}{R_2} + \cdots + \frac{1}{R_n}$. Podemos resumir as regras de combinação da seguinte forma:

- Em uma associação em série, as resistências se somam diretamente, e a corrente que percorre cada elemento é a mesma.
- Em uma associação em paralelo, o inverso da resistência equivalente é a soma dos inversos das resistências individuais.

Essas duas regras permitem simplificar circuitos complexos: pode-se substituir grupos de resistores por um único resistor equivalente, reduzindo o circuito passo a passo até uma forma mais simples de analisar. Note a diferença de comportamento entre as duas associações: em série, a resistência total cresce com cada resistor adicionado, enquanto em paralelo a resistência equivalente diminui à medida que novos caminhos são abertos para a corrente. Dominar essas duas regras é essencial para a análise de qualquer circuito resistivo.

## Circuitos elétricos

Os circuitos elétricos podem ser organizados de diferentes maneiras, e a forma como os elementos são conectados determina o comportamento das grandezas elétricas no conjunto. Vale destacar dois resultados fundamentais:

- Em um circuito em paralelo, a tensão é a mesma em todos os ramos.
- A potência dissipada em um resistor é a tensão vezes a corrente.

O primeiro resultado é essencial para a análise de ligações em paralelo: como todos os ramos estão conectados aos mesmos dois nós, cada um deles fica submetido à mesma diferença de potencial. Isso significa que, conhecendo a tensão entre os nós principais, conhecemos automaticamente a tensão em cada ramo do circuito. O segundo resultado relaciona as duas grandezas que caracterizam o funcionamento de um resistor. Se $V$ é a tensão sobre o resistor e $I$ é a corrente que o atravessa, a potência dissipada é dada por $P = V \cdot I$. Essa expressão permite calcular diretamente a energia dissipada por unidade de tempo em qualquer resistor. Combinando os dois resultados, percebe-se que, em um circuito em paralelo, a potência dissipada em cada ramo pode ser obtida multiplicando a tensão comum a todos os ramos pela corrente particular de cada um deles.

## Circuitos elétricos

Os circuitos elétricos são analisados por meio de relações fundamentais entre tensões e correntes. Um dos princípios básicos utilizados nesse estudo é a lei das malhas de Kirchhoff, que estabelece uma condição essencial para o comportamento das grandezas elétricas em um percurso fechado do circuito.

- Pela lei das malhas de Kirchhoff, a soma das tensões ao longo de uma malha fechada é zero.
- Essa soma nula vale para qualquer malha fechada do circuito.

Essa lei permite escrever equações que relacionam as tensões presentes em um caminho fechado, garantindo a consistência energética do circuito. Ao percorrer uma malha completa, cada elemento contribui com uma tensão, e o balanço total dessas contribuições deve se anular. Assim, a lei das malhas de Kirchhoff é uma ferramenta indispensável para a formulação e a resolução de problemas envolvendo circuitos elétricos.
