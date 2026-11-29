## Juros compostos

Os juros compostos se distinguem dos juros simples pelo comportamento do rendimento ao longo do tempo. Para o mesmo prazo maior que um período e a mesma taxa, os juros compostos rendem mais que os simples. Isso ocorre porque, no regime composto, os juros de cada período são incorporados ao capital, passando a render também nos períodos seguintes. A tabela abaixo resume a comparação entre os dois regimes.

| Regime | Prazo | Taxa | Rendimento |
| --- | --- | --- | --- |
| Juros simples | Prazo maior que um período | Mesma taxa | Menor |
| Juros compostos | Prazo maior que um período | Mesma taxa | Maior |

Observe que a comparação só faz sentido quando o prazo é maior que um período, pois é a partir daí que a capitalização dos juros passa a produzir efeito. Assim, mantidos fixos o prazo e a taxa, o regime composto sempre supera o simples em rendimento.

## Limites

Para entender o comportamento de uma função próximo a um ponto, é fundamental perceber que o limite de uma função em um ponto não depende do valor da função nesse ponto. Isso significa que a função pode nem sequer estar definida no ponto em questão, e ainda assim o limite existe, pois ele descreve a tendência dos valores da função quando a variável se aproxima do ponto, e não o que ocorre exatamente nele. Essa observação é útil quando calculamos limites de expressões que combinam funções. Suponha que temos duas funções $f$ e $g$ e queremos estudar o limite da soma $f(x) + g(x)$ quando $x$ se aproxima de um ponto $a$. Se os limites de $f$ e de $g$ em $a$ ambos existem, então vale a propriedade de que o limite da soma é a soma dos limites:

$$\lim_{x \to a} \left[ f(x) + g(x) \right] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x).$$

Observe como as duas ideias se conectam: cada limite no lado direito da igualdade é calculado de forma independente, sem qualquer referência aos valores das funções no próprio ponto $a$. Assim, mesmo que $f$ ou $g$ tenham comportamentos peculiares exatamente em $a$, a soma dos limites permanece bem definida, desde que cada limite individual exista.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo, em sua forma mais geral, conecta a operação de derivar com a operação de integrar funções compostas. Suponha que $f$ seja uma função contínua e que $g$ seja uma função derivável. Nessas condições, a função obtida integrando $f$ de um limite inferior fixo $a$ até o limite superior variável $g(x)$ é derivável, e sua derivada é dada por $\frac{d}{dx}\int_a^{g(x)} f(t)\,dt = f(g(x))\cdot g'(x)$. Esse resultado mostra que, para derivar uma integral cujo limite superior é uma função, basta avaliar a função integranda no limite superior e multiplicar pela derivada desse limite. A hipótese de continuidade de $f$ garante que a integral está bem definida, enquanto a derivabilidade de $g$ assegura o aparecimento do fator $g'(x)$ na resposta. Trata-se, portanto, de uma combinação direta do teorema fundamental do cálculo com a regra da cadeia.

## Fotossíntese

A fotossíntese pode ser compreendida como um processo em duas etapas conectadas. Primeiro, as reações dependentes de luz ocorrem nos tilacoides do cloroplasto, onde a energia luminosa é convertida em energia química. Essa etapa gera dois produtos essenciais: ATP e NADPH.

$$\text{reações dependentes de luz} \longrightarrow \text{ATP} + \text{NADPH}$$

Em seguida, o ciclo de Calvin utiliza esses compostos para a fixação de carbono. Podemos resumir a relação entre as duas etapas da seguinte forma:

$$\text{ATP} + \text{NADPH} \;\longrightarrow\; \text{ciclo de Calvin}$$

Assim, as reações dependentes de luz produzem ATP e NADPH, que o ciclo de Calvin consome. Essa dependência mútua mostra por que a localização das reações dependentes de luz nos tilacoides do cloroplasto é fundamental para o funcionamento integrado do processo fotossintético.
