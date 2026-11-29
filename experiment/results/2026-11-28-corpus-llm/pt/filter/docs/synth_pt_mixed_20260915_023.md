## Estimadores

O estudo das propriedades dos estimadores permite avaliar como diferentes quantidades calculadas a partir de uma amostra se comportam em relação aos parâmetros de interesse. Um estimador é não viesado quando sua esperança é igual ao parâmetro estimado. Em termos formais, sendo $\hat{\theta}$ um estimador para o parâmetro $\theta$, a condição de ausência de viés é expressa por $E(\hat{\theta}) = \theta$. Dessa forma, o valor esperado do estimador coincide exatamente com o parâmetro que se deseja estimar. Além da ausência de viés, outra propriedade relevante diz respeito ao comportamento do estimador à medida que mais dados são coletados. Um estimador cujo erro quadrático médio tende a zero quando o tamanho da amostra cresce é consistente. Assim, quando o tamanho amostral $n$ aumenta indefinidamente e o erro quadrático médio de $\hat{\theta}$ se aproxima de zero, garante-se a consistência do estimador. No caso específico da média amostral, é possível descrever sua dispersão a partir da variabilidade das observações individuais. A variância da média amostral de $n$ observações independentes e identicamente distribuídas com variância $\sigma^2$ é $\sigma^2$ dividido por $n$. Representando a média amostral por $\bar{X}$, essa relação escreve-se como $\text{Var}(\bar{X}) = \frac{\sigma^2}{n}$. Nota-se, portanto, que a variância da média amostral é inversamente proporcional ao tamanho da amostra $n$ quando as observações são independentes e identicamente distribuídas com variância $\sigma^2$. Por fim, no contexto da estimação por máxima verossimilhança, destaca-se uma propriedade que facilita a obtenção de estimadores para funções de parâmetros. Pela invariância da máxima verossimilhança, se $\hat{\theta}$ é o estimador de máxima verossimilhança de $\theta$, então $g(\hat{\theta})$ é o estimador de máxima verossimilhança de $g(\theta)$. Em outras palavras, ao aplicar uma função $g$ ao estimador de máxima verossimilhança $\hat{\theta}$, obtém-se diretamente o estimador de máxima verossimilhança para a quantidade transformada $g(\theta)$. A tabela a seguir organiza essas quatro propriedades e resultados fundamentais sobre estimadores.

| Propriedade ou resultado | Descrição | Expressão |
| --- | --- | --- |
| Não viesamento | Esperança igual ao parâmetro estimado | $E(\hat{\theta}) = \theta$ |
| Consistência | Erro quadrático médio tende a zero quando $n$ cresce | $\text{EQM}(\hat{\theta}) \to 0$ |
| Variância da média amostral | Variância $\sigma^2$ dividida por $n$ | $\text{Var}(\bar{X}) = \frac{\sigma^2}{n}$ |
| Invariância da máxima verossimilhança | Função do estimador estima a função do parâmetro | $g(\hat{\theta})$ estima $g(\theta)$ |

Em conjunto, essas afirmações sintetizam critérios centrais para caracterizar estimadores e suas transformações.

## Estimadores

Quando se analisa a dispersão de uma amostra de tamanho $n$, a escolha do denominador na fórmula da variância amostral altera diretamente o comportamento do estimador. A variância amostral com denominador $n - 1$, denotada por $S^2$, é um estimador não viesado da variância populacional $\sigma^2$.

$$
S^2 = \frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2
$$

Por outro lado, a variância amostral calculada com denominador $n$ é viesada para baixo, pois tende a subestimar o valor verdadeiro da variância populacional. Essa diferença mostra que a divisão por $n - 1$ garante que o valor esperado do estimador coincida com o parâmetro populacional, enquanto a divisão por $n$ produz um valor esperado menor que $\sigma^2$. A partir da variância amostral não viesada, obtém-se naturalmente o estimador correspondente para o desvio-padrão populacional $\sigma$. O desvio-padrão amostral, definido como a raiz quadrada da variância amostral com denominador $n - 1$, é dado por $S = \sqrt{S^2}$.

$$
S = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2}
$$

Embora $S^2$ seja não viesado para $\sigma^2$, o desvio-padrão amostral $S$ é um estimador viesado do desvio-padrão populacional. Portanto, a propriedade de ausência de viés da variância amostral não se preserva ao se extrair a raiz quadrada para obter o desvio-padrão amostral. Além da análise do viés de estimadores específicos, é necessário dispor de um procedimento sistemático para construir estimadores de parâmetros desconhecidos. O método dos momentos estima os parâmetros igualando os momentos amostrais aos momentos populacionais correspondentes e resolvendo as equações resultantes. Em termos formais, iguala-se cada momento amostral $m_k$ ao respectivo momento populacional $\mu_k(\theta)$, formando um sistema de equações em função dos parâmetros $\theta$.

$$
m_k = \mu_k(\theta)
$$

Ao resolver essas equações para os parâmetros desconhecidos, obtêm-se os estimadores pelo método dos momentos diretamente a partir das quantidades calculadas na amostra. Dessa forma, o procedimento estabelece uma ligação direta entre a estrutura teórica da população e os momentos observados nos dados amostrais.

## Estimadores

O estudo de estimadores é central para a análise estatística. O estimador de máxima verossimilhança é o valor do parâmetro que maximiza a função de verossimilhança dos dados observados. Em notação formal, dado um parâmetro $\theta$ e a função de verossimilhança $L(\theta)$ associada aos dados observados, esse estimador $\hat{\theta}$ corresponde ao argumento que torna $L(\theta)$ máxima. Assim, busca-se o valor $\hat{\theta} = \arg\max_{\theta} L(\theta)$ que atribui a maior verossimilhança possível aos dados observados. Os pontos principais sobre esses estimadores podem ser resumidos nos seguintes itens:

- O estimador de máxima verossimilhança corresponde ao valor do parâmetro $\theta$ que maximiza a função de verossimilhança $L(\theta)$ dos dados observados.
- A média amostral $\bar{X}$ é um estimador não viesado da média populacional $\mu$.
- Pelo teorema de Rao-Blackwell, a esperança condicional $E(\hat{\theta} \mid T)$ de um estimador não viesado $\hat{\theta}$ dada uma estatística suficiente $T$ é um estimador não viesado com variância menor ou igual à de $\hat{\theta}$.

A média amostral é um estimador não viesado da média populacional. Isso significa que o valor esperado da média amostral $\bar{X}$ coincide exatamente com a média populacional $\mu$, o que se expressa por $E(\bar{X}) = \mu$. Dessa forma, em termos de esperança matemática, $\bar{X}$ não apresenta viés ao estimar $\mu$. Além da ausência de viés, a variância de um estimador também pode ser reduzida por meio do teorema de Rao-Blackwell. Pelo teorema de Rao-Blackwell, a esperança condicional de um estimador não viesado dada uma estatística suficiente é um estimador não viesado com variância menor ou igual. Formalmente, se $\hat{\theta}$ é um estimador não viesado e $T$ é uma estatística suficiente, então o novo estimador $\tilde{\theta} = E(\hat{\theta} \mid T)$ mantém a propriedade de ser não viesado e satisfaz $\text{Var}(\tilde{\theta}) \le \text{Var}(\hat{\theta})$. Portanto, ao condicionar um estimador não viesado em uma estatística suficiente $T$, obtém-se um estimador igualmente não viesado cuja variância não supera a do estimador original.

## Estimadores

O erro-padrão de um estimador é o desvio-padrão da sua distribuição amostral. Em termos formais, para um estimador $\hat{\theta}$, o erro-padrão corresponde à raiz quadrada da variância da distribuição amostral de $\hat{\theta}$, sendo frequentemente denotado por $\text{EP}(\hat{\theta})$. Essa medida expressa a dispersão esperada do estimador em torno da sua própria média nas repetições do processo amostral. Além da dispersão em torno de sua própria média, interessa avaliar o afastamento global do estimador em relação ao valor verdadeiro que se deseja estimar. O erro quadrático médio de um estimador é a esperança do quadrado da diferença entre o estimador e o parâmetro. Utilizando a notação matemática, para um estimador $\hat{\theta}$ e um parâmetro $\theta$, o erro quadrático médio é definido por $\text{EQM}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2]$. Essa grandeza considera o valor esperado da distância quadrática entre $\hat{\theta}$ e $\theta$ sobre a distribuição amostral. Portanto, quanto menor for essa esperança, mais próximo o estimador tende a estar do parâmetro $\theta$ em média quadrática. As duas medidas apresentadas avaliam o comportamento do estimador sob perspectivas complementares, enquanto uma terceira propriedade trata da informação contida nos dados. A tabela a seguir organiza esses três conceitos centrais relacionados a estimadores.

| Conceito | Definição | Expressão ou condição formal |
| :--- | :--- | :--- |
| Erro-padrão | Desvio-padrão da distribuição amostral do estimador | $\text{EP}(\hat{\theta}) = \sqrt{\text{Var}(\hat{\theta})}$ |
| Erro quadrático médio | Esperança do quadrado da diferença entre o estimador e o parâmetro | $\text{EQM}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2]$ |
| Estatística suficiente | Estatística cuja distribuição condicional da amostra dada ela não depende do parâmetro | $P(X = x \mid T(X) = t, \theta) = P(X = x \mid T(X) = t)$ |

Uma estatística é suficiente para um parâmetro quando a distribuição condicional da amostra, dada a estatística, não depende do parâmetro. Se $X$ representa a amostra e $T(X)$ denota a estatística, a suficiência para $\theta$ significa que a distribuição condicional de $X$ dado $T(X) = t$ é idêntica para qualquer valor de $\theta$. Em outras palavras, uma vez conhecido o valor observado de $T(X)$, a distribuição probabilística da amostra completa torna-se livre do parâmetro $\theta$.
