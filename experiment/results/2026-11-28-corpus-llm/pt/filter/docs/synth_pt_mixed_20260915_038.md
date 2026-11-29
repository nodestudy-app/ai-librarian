## Reagente limitante

A quantidade de matéria de uma amostra, em mols, é a sua massa dividida pela massa molar da substância. Em notação simbólica, essa relação pode ser expressa como $n = m / M$, em que $n$ representa a quantidade de matéria em mols, $m$ indica a massa da amostra e $M$ corresponde à massa molar da substância. Dessa forma, a razão entre a massa da amostra e a massa molar da substância fornece a quantidade de matéria em mols. A quantidade que sobra do reagente em excesso é a quantidade inicial dele menos a que reage com todo o reagente limitante. Se representarmos a quantidade restante por $n_{\text{sobra}}$, a quantidade inicial por $n_{\text{inicial}}$ e a quantidade consumida pelo reagente limitante por $n_{\text{reage}}$, a expressão correspondente é $n_{\text{sobra}} = n_{\text{inicial}} - n_{\text{reage}}$. Assim, a diferença entre o que havia no início e o que foi efetivamente consumido pelo reagente limitante determina exatamente o quanto permanece sem reagir ao final do processo.

| Grandeza | Relação | Expressão |
| :--- | :--- | :--- |
| Quantidade de matéria | Massa dividida pela massa molar | $n = m / M$ |
| Sobra do reagente em excesso | Quantidade inicial menos a que reage com o limitante | $n_{\text{sobra}} = n_{\text{inicial}} - n_{\text{reage}}$ |
| Rendimento percentual | Rendimento real dividido pelo teórico, vezes $100$ | $R_{\%} = (R_{\text{real}} / R_{\text{teórico}}) \times 100$ |

O rendimento percentual é o rendimento real dividido pelo rendimento teórico, multiplicado por $100$. Escrita com símbolos, essa definição assume a forma $R_{\%} = (R_{\text{real}} / R_{\text{teórico}}) \times 100$, relacionando o rendimento real ao rendimento teórico em escala percentual. Portanto, o rendimento percentual é obtido pela razão entre o rendimento real e o rendimento teórico, multiplicada por $100$.

## Estimadores

Considere $n$ observações independentes e identicamente distribuídas, cada uma com variância $\sigma^2$. A variância da média amostral $\bar{X}$ dessas $n$ observações é igual a $\sigma^2$ dividido por $n$. Em notação formal, essa relação é expressa pela seguinte equação:

$$
\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}
$$

Essa expressão mostra que a variabilidade da média amostral depende diretamente da variância individual $\sigma^2$ e do tamanho $n$ da amostra. Quando $n$ cresce, o denominador aumenta e a variância da média amostral $\frac{\sigma^2}{n}$ torna-se menor. Além da variabilidade, interessa saber se um estimador acerta o valor do parâmetro em média, o que nos leva ao conceito de viés. Um estimador $\hat{\theta}$ é não viesado quando sua esperança é igual ao parâmetro estimado $\theta$. Formalmente, essa propriedade é escrita como:

$$
\mathbb{E}[\hat{\theta}] = \theta
$$

Se a esperança $\mathbb{E}[\hat{\theta}]$ coincide com $\theta$, o estimador não apresenta desvio sistemático em relação ao parâmetro que busca estimar. Caso contrário, quando $\mathbb{E}[\hat{\theta}] \neq \theta$, o estimador é classificado como viesado. Esse critério permite avaliar diretamente o comportamento do desvio-padrão amostral $S$ como estimador do desvio-padrão populacional $\sigma$. O desvio-padrão amostral é definido como a raiz quadrada da variância amostral $S^2$ calculada com denominador $n - 1$. Em termos simbólicos, temos:

$$
S = \sqrt{S^2}
$$

Embora a variância amostral $S^2$ utilize o denominador $n - 1$, o desvio-padrão amostral $S$ é um estimador viesado do desvio-padrão populacional $\sigma$. Isso significa que a esperança do desvio-padrão amostral não é igual ao desvio-padrão populacional:

$$
\mathbb{E}[S] \neq \sigma
$$

Assim, mesmo partindo de uma variância amostral com denominador $n - 1$, a extração da raiz quadrada resulta em um estimador cujo valor esperado difere do parâmetro populacional $\sigma$.

## Reagente limitante

Na análise quantitativa de uma reação química, o reagente limitante é o que se esgota primeiro e determina a quantidade máxima de produto. Quando esse reagente acaba, a formação de produto cessa, pois não há mais quantidade disponível dele para continuar reagindo. Assim, a quantidade máxima que se pode obter teoricamente fica limitada exclusivamente pelo reagente que se consome por completo antes dos demais. A quantidade de matéria de um soluto em solução é o produto da sua concentração em quantidade de matéria pelo volume da solução. Em notação formal, essa relação é expressa por $n = c \cdot V$, em que $n$ representa a quantidade de matéria do soluto, $c$ representa a concentração em quantidade de matéria e $V$ representa o volume da solução. Enquanto o reagente limitante se esgota, parte de outro reagente pode permanecer sem reagir ao final do processo. Num sistema fechado, pela conservação da massa, a massa dos produtos formados mais a do reagente que sobrou é igual à massa total dos reagentes iniciais. Essa igualdade pode ser escrita como $m_{\text{produtos}} + m_{\text{restante}} = m_{\text{iniciais}}$, onde $m_{\text{produtos}}$ é a massa dos produtos formados, $m_{\text{restante}}$ é a massa do reagente que sobrou e $m_{\text{iniciais}}$ é a massa total dos reagentes iniciais. Portanto, em um sistema fechado, nenhuma massa se perde nem se cria durante a transformação química, distribuindo-se a massa inicial entre os produtos e o reagente que não foi consumido.

| Aspecto | Expressão ou condição | Relação com o processo |
| :--- | :--- | :--- |
| Reagente limitante | Esgota-se primeiro | Determina a quantidade máxima de produto |
| Soluto em solução | $n = c \cdot V$ | Fornece a quantidade de matéria a partir da concentração e do volume |
| Sistema fechado | $m_{\text{produtos}} + m_{\text{restante}} = m_{\text{iniciais}}$ | Garante a conservação da massa total |
| Rendimento real | Abaixo do rendimento teórico | Decorre de reações incompletas, paralelas e perdas na separação |

Embora o reagente limitante estabeleça a quantidade máxima de produto possível, a quantidade efetivamente obtida na prática costuma ser menor. O rendimento real costuma ficar abaixo do teórico por causa de reações incompletas, reações paralelas e perdas na separação do produto. Por esses motivos, o rendimento real permanece inferior ao rendimento teórico calculado a partir do reagente limitante.

## Sequências de Cauchy

Em $\mathbb{R}$, toda sequência de Cauchy converge. Essa propriedade equivale à completude de $\mathbb{R}$. Dizer que o conjunto dos números reais é completo significa precisamente que não há sequências de Cauchy que deixem de convergir em $\mathbb{R}$. Assim, a convergência de toda sequência de Cauchy e a completude de $\mathbb{R}$ expressam o mesmo fato fundamental da análise real. Passando a contextos mais gerais, todo subconjunto fechado de um espaço métrico completo é, com a mesma métrica, um espaço completo. Se tomarmos uma sequência de Cauchy contida em um subconjunto fechado de um espaço métrico completo, ela também é uma sequência de Cauchy no espaço ambiente. Como o espaço métrico ambiente é completo, essa sequência converge para algum ponto desse espaço. Pelo fato de o subconjunto ser fechado, o limite pertence necessariamente ao próprio subconjunto, garantindo que ele seja completo com a mesma métrica. O conceito de sequência de Cauchy também se estende ao estudo de sequências de funções. Pelo critério de Cauchy para convergência uniforme, uma sequência de funções $(f_n)$ converge uniformemente em um conjunto se e somente se, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual $|f_n(x) - f_m(x)| < \varepsilon$ para todo $x$ do conjunto. Em outras palavras, a condição exige que, para quaisquer índices $n$ e $m$ suficientemente grandes, a distância $|f_n(x) - f_m(x)|$ permaneça menor que $\varepsilon$ simultaneamente em todos os pontos $x$ do conjunto considerado. Essa equivalência fornece uma caracterização completa da convergência uniforme por meio do critério de Cauchy. Por fim, é importante observar que a diferença entre termos consecutivos tender a zero não basta para uma sequência ser de Cauchy. As somas parciais da série harmônica constituem um contraexemplo para essa afirmação. Embora a diferença entre termos consecutivos dessas somas parciais tenda a zero, a sequência das somas parciais não é uma sequência de Cauchy. Portanto, exigir apenas que termos adjacentes se aproximem cada vez mais não garante que a sequência satisfaça a condição de Cauchy.
