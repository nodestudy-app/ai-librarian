## Teorema central do limite

O teorema central do limite afirma que, quando somamos ou fazemos a média de um número suficientemente grande de variáveis independentes, a distribuição resultante se aproxima de uma normal. A qualidade dessa aproximação, porém, depende da forma da distribuição original: quanto mais assimétrica a distribuição original, maior o $n$ necessário para a aproximação normal ser boa. Distribuições quase simétricas exigem valores menores de $n$, enquanto distribuições fortemamente assimétricas precisam de amostras maiores para que a normal seja um bom ajuste. Para entender por que a média se comporta de maneira estável, considere $n$ variáveis independentes, cada uma com desvio padrão $\sigma$. A variância da soma dessas variáveis é $n\sigma^2$, de modo que a variância da média é

$$\mathrm{Var}(\bar{X}) = \frac{n\sigma^2}{n^2} = \frac{\sigma^2}{n}.$$

Tomando a raiz quadrada, concluímos que o desvio padrão da média de $n$ variáveis independentes com desvio padrão $\sigma$ é $\sigma$ dividido pela raiz de $n$:

$$\mathrm{dp}(\bar{X}) = \frac{\sigma}{\sqrt{n}}.$$

Esse resultado mostra que, ao aumentar $n$, a média amostral se concentra cada vez mais em torno de seu valor esperado, e é essa concentração, combinada com a aproximação normal, que torna o teorema central do limite uma ferramenta tão útil na prática.

## Regressão linear

A regressão linear simples busca descrever a relação entre duas variáveis quantitativas, uma explicativa $x$ e uma resposta $y$, por meio de uma reta ajustada aos dados. Uma medida central para avaliar o ajuste é o coeficiente de determinação, denotado por $R^2$, que expressa a proporção da variabilidade de $y$ explicada pela reta.

- Na regressão simples, o $R^2$ é o quadrado do coeficiente de correlação entre $x$ e $y$, ou seja, $R^2 = r^2$.
- Correlação entre duas variáveis não implica que uma cause a outra.

O primeiro ponto conecta duas ferramentas do modelo: uma vez calculado o coeficiente de correlação $r$, basta elevá-lo ao quadrado para obter o $R^2$ da regressão simples. Assim, quanto maior o valor absoluto de $r$, maior a proporção da variação de $y$ capturada pela reta. O segundo ponto é um alerta de interpretação. Mesmo que $x$ e $y$ apresentem correlação forte, e consequentemente um $R^2$ elevado, não se pode concluir que mudanças em $x$ produzem mudanças em $y$. A associação pode decorrer de fatores comuns, coincidências ou da própria estrutura dos dados coletados. Portanto, os valores de $r$ e $R^2$ descrevem a força da relação observada, mas a afirmação de causalidade exige justificativa adicional, vinda do contexto do problema ou de um estudo apropriado para esse fim.

## Teste de hipóteses

O teste de hipóteses é um procedimento em que decisões são tomadas a respeito de uma hipótese nula com base em dados amostrais. Nesse contexto, três ideias centrais merecem destaque, e elas estão resumidas na tabela a seguir.

| Ideia central | Enunciado |
| --- | --- |
| Interpretação da decisão | Não rejeitar a hipótese nula não prova que ela é verdadeira. |
| Erro do tipo II | O erro do tipo II é não rejeitar a hipótese nula quando ela é falsa. |
| Definição de p-valor | O p-valor é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula. |

A primeira ideia corrige um mal-entendido frequente entre estudantes: a ausência de evidência contra a hipótese nula não se converte em evidência a favor dela. Em outras palavras, não rejeitar a hipótese nula não prova que ela é verdadeira, pois a decisão de não rejeitar pode ter ocorrido mesmo com a hipótese nula sendo falsa. É justamente essa situação que caracteriza o erro do tipo II, isto é, não rejeitar a hipótese nula quando ela é falsa. Assim, a decisão de não rejeitar convive com a possibilidade desse erro, o que reforça por que ela não equivale a uma demonstração da hipótese nula. Já o p-valor deve ser interpretado à luz de sua definição: o p-valor é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula. Note que essa probabilidade é calculada sob a suposição de que a hipótese nula é verdadeira, e não como a probabilidade de a hipótese nula ser verdadeira dado o resultado observado. Compreender essa distinção ajuda a evitar interpretações incorretas e conecta as três ideias apresentadas: a decisão de não rejeitar, o risco do erro do tipo II e a leitura adequada do p-valor formam um conjunto coerente de cuidados na prática do teste de hipóteses.

## Determinante

O determinante é uma função que associa a cada matriz quadrada um único número real, e sua interpretação geométrica ajuda a compreender seu significado. No caso de uma matriz $2 \times 2$, o valor absoluto do determinante corresponde exatamente à área do paralelogramo gerado pelas colunas da matriz, tomados como vetores no plano. Assim, se as colunas são os vetores $\begin{pmatrix} a \\ c \end{pmatrix}$ e $\begin{pmatrix} b \\ d \end{pmatrix}$, o módulo do determinante $\det \begin{pmatrix} a & b \\ c & d \end{pmatrix} = ad - bc$ mede a área da região do plano varrida por esses dois vetores. Essa interpretação geométrica explica por que o determinante pode ser negativo: o sinal indica a orientação dos vetores, enquanto o módulo indica a área. Vale destacar que o determinante de uma matriz é igual ao determinante de sua transposta, ou seja, $\det(A) = \det(A^T)$ para qualquer matriz quadrada $A$. Isso significa que as linhas de uma matriz desempenham exatamente o mesmo papel que suas colunas no cálculo do determinante, de modo que qualquer propriedade formulada em termos de colunas também vale para linhas. Outra propriedade fundamental diz respeito à troca de linhas: ao permutar duas linhas de uma matriz, o determinante apenas troca de sinal, mantendo o mesmo valor em módulo. Por exemplo, se $\det(A) = 5$ e $B$ é obtida de $A$ pela troca de duas linhas, então $\det(B) = -5$. Essa sensibilidade ao sinal reflete a mudança de orientação provocada pela permutação, e será explorada em detalhe nas próximas seções.
