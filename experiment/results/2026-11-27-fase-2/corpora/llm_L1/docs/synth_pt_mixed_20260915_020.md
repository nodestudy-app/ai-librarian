## Probabilidade condicional

A probabilidade condicional aparece com frequência em situações práticas, e um exemplo importante vem dos testes diagnósticos. Em um teste diagnóstico, a sensibilidade é a probabilidade de resultado positivo dado que a pessoa tem a doença, ou seja, $P(\text{positivo} \mid \text{doença})$. Um cuidado essencial é não inverter a ordem da condicional. Em geral, $P(A \mid B)$ é diferente de $P(B \mid A)$, e confundir as duas é a falácia do promotor. No contexto do teste, isso significa que a probabilidade de positivo dado que a pessoa tem a doença não coincide, em geral, com a probabilidade de a pessoa ter a doença dado que o resultado foi positivo.

- A sensibilidade de um teste diagnóstico é $P(\text{positivo} \mid \text{doença})$.
- Em geral, $P(A \mid B) \neq P(B \mid A)$.
- Confundir $P(A \mid B)$ com $P(B \mid A)$ é a falácia do promotor.

O nome "falácia do promotor" lembra que essa confusão pode ter consequências sérias, como em julgamentos, quando se interpreta uma evidência de forma invertida. Sempre verifique qual evento está condicionado a qual antes de interpretar um valor de probabilidade condicional.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta que traduz a incerteza amostral em um intervalo de valores plausíveis para o parâmetro de interesse. A interpretação correta do nível de confiança é frequentemente mal compreendida pelos estudantes. Um intervalo de 95% de confiança é produzido por um procedimento que cobre o parâmetro verdadeiro em 95% das amostras repetidas. Isso significa que a propriedade de 95% pertence ao método de construção do intervalo, e não a um intervalo particular já calculado. Em outras palavras, se o procedimento fosse aplicado muitas vezes a amostras repetidas, aproximadamente 95% dos intervalos resultantes conteriam o parâmetro verdadeiro. A relação entre intervalos de confiança e testes de hipóteses fica clara quando comparamos os dois procedimentos, como resume a tabela a seguir.

| Situação | Interpretação |
| --- | --- |
| Intervalo de 95% de confiança | O procedimento cobre o parâmetro verdadeiro em 95% das amostras repetidas |
| Intervalo de 95% para a diferença entre duas médias que não contém zero | Corresponde a rejeitar a igualdade das médias ao nível de 5% |
| Aumento do nível de confiança, mantido o tamanho da amostra | O intervalo se alarga |

Note que um intervalo de 95% para a diferença entre duas médias que não contém zero corresponde a rejeitar a igualdade das médias ao nível de 5%. Assim, a decisão do teste pode ser lida diretamente a partir do intervalo, sem necessidade de refazer os cálculos. Por fim, há um compromisso importante a considerar. Aumentar o nível de confiança, mantido o tamanho da amostra, alarga o intervalo. Portanto, ganhar confiança custa precisão, e o pesquisador deve equilibrar esses dois aspectos ao planejar sua análise.

## Grafos

Considere um grafo qualquer e lembre que o grau de um vértice é o número de arestas incidentes a ele. Para obter a soma dos graus de todos os vértices, podemos percorrer as arestas uma a uma, contando, para cada aresta, as suas duas extremidades. Cada aresta contribui exatamente com $2$ para essa contagem, pois incide em dois vértices (que podem ser iguais no caso de um laço, caso em que contribui duas vezes para o mesmo vértice). Se $d(v)$ denota o grau do vértice $v$ e $m$ é o número de arestas, obtemos

$$\sum_{v \in V} d(v) = 2m.$$

Em palavras, em qualquer grafo a soma dos graus dos vértices é o dobro do número de arestas. Em particular, essa soma é sempre um número par, o que decorre imediatamente da igualdade acima.

## Inflação

A inflação é um tema central da macroeconomia, e sua análise exige atenção a diferentes tipos de choques que podem afetar a economia. Um choque de oferta, como a alta do petróleo, pode elevar a inflação e reduzir o produto ao mesmo tempo. Esse resultado simultâneo ajuda a explicar por que tais choques representam um desafio para a condução da política econômica, pois as medidas que combatem a alta de preços podem agravar a queda do produto, e vice-versa. É importante não confundir inflação com o fenômeno oposto. Deflação é a queda persistente do nível geral de preços. Assim, enquanto a inflação corresponde ao aumento generalizado e contínuo dos preços, a deflação caracteriza-se justamente pela direção contrária e pela persistência do movimento de queda. Compreender esses dois conceitos permite situar os choques de oferta em um contexto mais amplo. Quando um choque de oferta, como a alta do petróleo, eleva a inflação e reduz o produto ao mesmo tempo, o analista deve considerar que a economia pode se aproximar de cenários em que a variação dos preços se torna negativa e persistente, ou seja, cenários de deflação. A distinção entre esses fenômenos é, portanto, essencial para a interpretação correta dos dados macroeconômicos.
