## Teorema central do limite

O teorema central do limite afirma que, sob condições adequadas, a distribuição da média amostral de uma amostra aleatória se aproxima da distribuição normal quando o tamanho da amostra cresce. Essas condições incluem a existência de variância finita na população de origem. Nem toda distribuição satisfaz essa exigência. A distribuição de Cauchy não tem variância finita e por isso não obedece ao teorema central do limite. Em outras palavras, quando os dados provêm de uma Cauchy, a média amostral não se comporta como a teoria normal previria, por maior que seja a amostra. Essa limitação não diminui a utilidade do teorema na prática estatística. Quando a população tem variância finita e a amostra é grande, a aproximação normal da média amostral permite construir intervalos de confiança aproximados para a média populacional. É exatamente essa aproximação que justifica intervalos de confiança aproximados para a média com amostras grandes, pois a incerteza da média amostral pode ser quantificada pela variância amostral dividida pelo tamanho da amostra, isto é, por $S^2/n$. Assim, o teorema central do limite conecta o comportamento assintótico da média amostral a uma ferramenta inferencial de uso cotidiano, desde que se lembre de que populações sem variância finita, como a Cauchy, ficam fora do seu alcance.

## Teorema central do limite

O teorema central do limite trata do comportamento da média de um conjunto de variáveis aleatórias independentes. Quando trabalhamos com a média de várias variáveis independentes, a dispersão desse resultado depende do número de variáveis envolvidas e do desvio padrão de cada uma delas. O resultado fundamental é o seguinte:

- Se $X_1, X_2, \ldots, X_n$ são $n$ variáveis independentes, cada uma com desvio padrão $\sigma$, então a média $\bar{X} = \frac{X_1 + X_2 + \cdots + X_n}{n}$ tem desvio padrão igual a $\sigma / \sqrt{n}$.
- Em outras palavras, o desvio padrão da média de $n$ variáveis independentes com desvio padrão $\sigma$ é $\sigma$ dividido pela raiz de $n$.

Como $\sqrt{n}$ cresce com o número de variáveis, o desvio padrão da média se torna cada vez menor, o que reflete o ganho de precisão ao trabalhar com médias de muitas observações independentes.

## Teorema central do limite

O teorema central do limite é um dos resultados mais importantes da probabilidade e da estatística, pois descreve o comportamento da média de um grande número de variáveis aleatórias. De modo geral, ele afirma o seguinte:

- Se $X_1, X_2, \ldots, X_n$ são variáveis independentes e identicamente distribuídas, então, quando $n$ é grande, a média $\bar{X}_n = \frac{X_1 + X_2 + \cdots + X_n}{n}$ tem distribuição aproximadamente normal.
- Esse resultado vale mesmo quando a distribuição original das variáveis não é normal, ou seja, as variáveis podem seguir qualquer distribuição.

Esse segundo ponto é o que torna o teorema tão surpreendente e útil: independentemente da forma da distribuição de cada variável, o comportamento da média se aproxima de uma distribuição normal à medida que o número de variáveis aumenta. Na prática, isso significa que fenômenos que resultam da soma ou da média de muitas contribuições independentes tendem a exibir distribuição aproximadamente normal, o que justifica o papel central dessa distribuição na estatística aplicada.

## Teorema central do limite

O teorema central do limite é um dos resultados mais importantes da probabilidade e da estatística, pois descreve o comportamento da soma (ou da média) de um grande número de variáveis aleatórias.

- O teorema central do limite exige que as variáveis tenham variância finita.
- Sem variância finita, as hipóteses do teorema não são satisfeitas e suas conclusões não podem ser garantidas.

A exigência de variância finita significa que, para cada variável $X$ envolvida, deve-se ter $ \mathrm{Var}(X) < \infty $. Essa condição faz parte do conjunto de hipóteses que sustentam o resultado e, portanto, não pode ser omitida. Ao aplicar o teorema na prática, é preciso verificar se as variáveis consideradas possuem variância finita. Sem essa verificação, não é legítimo invocar o teorema central do limite para justificar o comportamento aproximado das somas ou médias amostrais.
