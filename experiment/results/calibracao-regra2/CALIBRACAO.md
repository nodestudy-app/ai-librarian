# Calibração da regra 2: revisão humana de frases

Marcado por um agente (Claude Opus) em 2026-11-28 como gabarito provisório; o autor pode revisar; cópia em branco em CALIBRACAO_em_branco.md. Enquadramento avaliativo conta como ligação (decisão do autor, 2026-11-28).

Este arquivo tem 20 páginas de texto gerado. Para cada página, leia os fatos declarados (o que o texto devia cobrir) e marque cada frase do texto.

Cada linha numerada é uma frase (linhas de tabela e equações também recebem número). Marque **uma** classe por linha:

- **fato**: reformula ou faz uma nota formal de um fato declarado, ou é um passo de derivação que usa só os fatos declarados.
- **ligação**: transição ou enquadramento sem conteúdo novo (por exemplo, "Em síntese," ou "A seguir, veja...").
- **proposição nova**: qualquer fato, exemplo, número, lei, teorema, definição ou aplicação que não esteja nos fatos declarados.

Se uma frase mistura reformulação de fato com conteúdo fora dos fatos, marque **proposição nova**.

Ordem sugerida:

1. Leia os fatos declarados da página.
2. Leia o texto inteiro uma vez, sem marcar.
3. Marque as frases em ordem, da primeira à última.
4. Em "fatos ausentes:", escreva o número de cada fato declarado que o texto não cobre. Deixe em branco se nenhum faltar.

---

## M-en-002-p2 · Expectation · lista

**Fatos declarados:**

1. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. The variance is the expectation of the squared deviation from the mean.

**Texto:**

**1.** [x] fato  [ ] ligação  [ ] proposição nova — The expectation of a discrete random variable is defined as the sum of all possible values, each multiplied by its probability of occurrence.

**2.** [ ] fato  [ ] ligação  [x] proposição nova — This weighted sum ensures that outcomes with higher probabilities contribute more significantly to the overall average, reflecting the long-term behavior of the variable across repeated trials.

**3.** [x] fato  [ ] ligação  [ ] proposição nova — For example, if a random variable \( X \) takes values \( x_1, x_2, \dots, x_n \) with probabilities \( p_1, p_2, \dots, p_n \), its expectation \( E[X] \) is computed as \( E[X] = \sum_{i=1}^n x_i p_i \).

**4.** [ ] fato  [ ] ligação  [x] proposição nova — This formulation distinguishes expectation from a simple arithmetic mean by incorporating the probabilistic structure of the variable.

**5.** [ ] fato  [ ] ligação  [x] proposição nova — While expectation captures the central tendency of a random variable, it does not account for the variability or dispersion of its possible values.

**6.** [x] fato  [ ] ligação  [ ] proposição nova — To quantify this spread, statisticians use the concept of *variance*, which measures how much the values of the random variable deviate from their mean. (?)

**7.** [ ] fato  [ ] ligação  [x] proposição nova — Unlike expectation, which is a linear function of the random variable, variance is a nonlinear measure that emphasizes larger deviations through squaring.

**8.** [x] fato  [ ] ligação  [ ] proposição nova — Specifically, the variance \( \text{Var}(X) \) is defined as the expectation of the squared deviation from the mean, expressed as \( \text{Var}(X) = E[(X - \mu)^2] \), where \( \mu = E[X] \).

**9.** [ ] fato  [ ] ligação  [x] proposição nova — This definition ensures that variance is always non-negative and penalizes larger deviations more heavily, making it a sensitive indicator of data spread.

**10.** [ ] fato  [x] ligação  [ ] proposição nova — The distinction between expectation and variance is crucial because they serve different but complementary roles in describing a random variable’s distribution. (enquadramento)

**11.** [ ] fato  [ ] ligação  [x] proposição nova — Expectation provides a single summary statistic that represents the "average" outcome, while variance offers insight into the consistency or unpredictability of the variable’s behavior.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — For instance, two random variables might share the same expectation but differ significantly in variance, indicating that one is more concentrated around its mean than the other.

**13.** [ ] fato  [ ] ligação  [x] proposição nova — This relationship is foundational in probability theory, underpinning concepts like the law of large numbers, the Central Limit Theorem, and the bias-variance tradeoff in statistical modeling.

**14.** [ ] fato  [x] ligação  [ ] proposição nova — The use of squared deviations in the variance formula is not arbitrary but serves a critical mathematical purpose. (enquadramento)

**15.** [ ] fato  [ ] ligação  [x] proposição nova — Squaring ensures that deviations in either direction (above or below the mean) contribute positively to the variance, and it amplifies the impact of larger deviations.

**16.** [ ] fato  [ ] ligação  [x] proposição nova — This property makes variance particularly useful in applications where outliers or extreme values are of interest, such as in robust statistics or financial risk assessment. ⚠ erro: robust statistics evita a variância justamente por ela ser sensível a outliers

**17.** [ ] fato  [ ] ligação  [x] proposição nova — Additionally, the squaring operation allows variance to be mathematically tractable, enabling properties like additivity under independence and connections to higher moments, such as skewness and kurtosis.

**18.** [ ] fato  [ ] ligação  [x] proposição nova — In practical applications, the expectation and variance are often estimated from sample data rather than computed from theoretical distributions.

**19.** [ ] fato  [ ] ligação  [x] proposição nova — For example, the sample mean \( \bar{X} \) serves as an unbiased estimator of the population expectation \( E[X] \), while the sample variance \( s^2 \) (adjusted for degrees of freedom) estimates the population variance \( \text{Var}(X) \).

**20.** [ ] fato  [ ] ligação  [x] proposição nova — These estimators are widely used in exploratory data analysis, quality control, and experimental design, where understanding both central tendency and variability is essential for drawing valid inferences.

**21.** [ ] fato  [ ] ligação  [x] proposição nova — The interplay between these two measures also highlights the importance of sample size, as larger samples tend to yield more reliable estimates of both expectation and variance.

**22.** [ ] fato  [ ] ligação  [x] proposição nova — The definitions of expectation and variance extend beyond discrete random variables to include continuous and mixed distributions, though the computational approach differs.

**23.** [ ] fato  [ ] ligação  [x] proposição nova — For continuous random variables, the sums are replaced by integrals over the probability density function, preserving the core idea of weighted averages and squared deviations.

**24.** [ ] fato  [ ] ligação  [x] proposição nova — This generalization is essential in fields like physics, engineering, and economics, where continuous distributions (e.g., normal, exponential) are commonly encountered.

**25.** [ ] fato  [ ] ligação  [x] proposição nova — Even in discrete settings, the concepts remain foundational, appearing in areas such as Markov chains, queueing theory, and decision analysis, where probabilistic modeling is indispensable.

**26.** [ ] fato  [ ] ligação  [x] proposição nova — The relationship between expectation and variance is not only theoretical but also has direct implications for statistical inference and predictive modeling.

**27.** [ ] fato  [ ] ligação  [x] proposição nova — For example, the variance of a sample mean decreases as the sample size increases, a principle formalized in the Central Limit Theorem. ⚠ erro: a queda da variância da média amostral (sigma^2/n) não é formalizada pelo Teorema Central do Limite

**28.** [ ] fato  [ ] ligação  [x] proposição nova — Similarly, in regression analysis, the variance of the error term influences the precision of coefficient estimates, while the expectation of the response variable determines the model’s intercept. ⚠ erro: a esperança da resposta não determina o intercepto (que é E[Y|X=0])

**29.** [ ] fato  [ ] ligação  [x] proposição nova — These connections underscore the importance of understanding both measures when designing experiments, interpreting data, or building predictive models.

**30.** [ ] fato  [ ] ligação  [x] proposição nova — Finally, the expectation and variance are often used in conjunction with other statistical measures to provide a more complete description of a random variable’s distribution.

**31.** [ ] fato  [ ] ligação  [x] proposição nova — For instance, the standard deviation (the square root of variance) offers a more interpretable unit of measurement, while higher moments like skewness and kurtosis capture additional aspects of the data’s shape.

**32.** [ ] fato  [ ] ligação  [x] proposição nova — Together, these measures form the basis for descriptive statistics, hypothesis testing, and Bayesian inference, where the expectation and variance play central roles in summarizing uncertainty and making data-driven decisions.

**33.** [ ] fato  [ ] ligação  [x] proposição nova — Their interplay ensures that probabilistic models are both theoretically sound and practically applicable across a wide range of disciplines.

fatos ausentes: nenhum

---

## H-pt-001-p2 · Sequências de Cauchy · tabela

**Fatos declarados:**

1. Nos racionais existem sequências de Cauchy que não convergem em Q, como as aproximações decimais de raiz de 2.

**Texto:**

**1.** [x] fato  [ ] ligação  [ ] proposição nova — No conjunto dos números racionais, representado por $Q$, existem sequências de Cauchy.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Um caso mencionado nesse conjunto é o das aproximações decimais de $\sqrt{2}$.

**3.** [ ] fato  [x] ligação  [ ] proposição nova — | Aspecto | Descrição no conjunto $Q$ |

**4.** [x] fato  [ ] ligação  [ ] proposição nova — | Tipo de sequência | Sequências de Cauchy em $Q$ |

**5.** [x] fato  [ ] ligação  [ ] proposição nova — | Caso citado | Aproximações decimais de $\sqrt{2}$ |

**6.** [x] fato  [ ] ligação  [ ] proposição nova — Dessa forma, as aproximações decimais de $\sqrt{2}$ exemplificam sequências de Cauchy presentes nos números racionais.

fatos ausentes: 1

---

## M-en-004-p4 · Expectation · prosa

**Fatos declarados:**

1. The variance is the expectation of the squared deviation from the mean.
2. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
3. Independent variables have zero covariance, but zero covariance does not imply independence.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — The concept of *expectation* lies at the heart of probability theory, serving as a foundational tool for summarizing the behavior of random variables. (enquadramento)

**2.** [ ] fato  [ ] ligação  [x] proposição nova — When analyzing a random variable, its expectation—often called the *mean*—provides a single value that represents its central tendency.

**3.** [x] fato  [ ] ligação  [ ] proposição nova — For a discrete random variable, this expectation is computed as the sum of all possible values, each multiplied by its corresponding probability.

**4.** [x] fato  [ ] ligação  [ ] proposição nova — In mathematical terms, if a discrete random variable \(X\) takes values \(x_1, x_2, \dots, x_n\) with probabilities \(P(X = x_i) = p_i\), then its expectation \(E[X]\) is given by \(E[X] = \sum_{i=1}^n x_i p_i\).

**5.** [x] fato  [ ] ligação  [ ] proposição nova — This definition reflects how likely each outcome is, weighting the contributions of higher or lower values accordingly. (?)

**6.** [x] fato  [ ] ligação  [ ] proposição nova — Beyond the mean, another key measure derived from expectation is *variance*, which quantifies how spread out the values of a random variable are around its mean. (?)

**7.** [x] fato  [ ] ligação  [ ] proposição nova — Variance is defined as the expectation of the squared deviation from the mean, capturing both the magnitude and the squared nature of these deviations.

**8.** [ ] fato  [ ] ligação  [x] proposição nova — Formally, if \(\mu = E[X]\) is the mean of \(X\), then the variance \(\text{Var}(X)\) is expressed as \(E[(X - \mu)^2]\). This formulation ensures that variance is always non-negative, as squaring any deviation eliminates negative values while preserving their relative size. The square root of variance, known as the *standard deviation*, is often used in practice because it returns to the original units of the random variable, making it more interpretable. A related but distinct concept is *covariance*, which measures how two random variables vary together. When two variables are *independent*, their covariance is zero, meaning that knowing the value of one provides no information about the other. However, the converse is not true: zero covariance does not necessarily imply independence. Two variables may have no linear relationship (and thus zero covariance) while still being dependent in a nonlinear way. For instance, if \(X\) is uniformly distributed on \([-1, 1]\) and \(Y = X^2\), then \(X\) and \(Y\) are dependent because \(Y\) is determined by \(X\), yet their covariance is zero because \(E[XY] = E[X \cdot X^2] = E[X^3] = 0\) (since \(X^3\) is an odd function over a symmetric interval).

**9.** [ ] fato  [ ] ligação  [x] proposição nova — This distinction is crucial in statistical modeling, where assumptions of independence or dependence can drastically affect the validity of inferences.

**10.** [ ] fato  [x] ligação  [ ] proposição nova — The interplay between expectation, variance, and covariance underscores the importance of carefully defining relationships in probability.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — While expectation provides a central summary, variance and covariance reveal the structure of variability and association.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — These measures are not only theoretical but also practical, guiding everything from hypothesis testing in statistics to the design of algorithms in machine learning.

**13.** [ ] fato  [x] ligação  [ ] proposição nova — Understanding how they interact—such as how independence affects covariance or how deviations from the mean inform variance—allows for deeper insights into the behavior of random phenomena. (enquadramento)

fatos ausentes: nenhum

---

## M-pt-000-p3 · Supremo · derivação

**Fatos declarados:**

1. Uma cota superior de um conjunto A é um número maior ou igual a todo elemento de A.
2. O supremo de A é a menor das cotas superiores de A.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — Para compreender o conceito de *supremo* de um conjunto, é fundamental primeiro estabelecer o que significa uma *cota superior*.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Uma cota superior de um conjunto \( A \) é qualquer número real que seja maior ou igual a todos os elementos de \( A \).

**3.** [x] fato  [ ] ligação  [ ] proposição nova — Em outras palavras, se \( M \) é uma cota superior de \( A \), então para todo \( a \in A \), vale a desigualdade \( a \leq M \).

**4.** [ ] fato  [ ] ligação  [x] proposição nova — Esse é um conceito-chave, pois permite delimitar um limite superior para os elementos de \( A \), mesmo que \( A \) não possua um máximo explícito.

**5.** [ ] fato  [ ] ligação  [x] proposição nova — Por exemplo, considere o conjunto \( A = \{x \in \mathbb{R} \mid 0 < x < 1\} \). Nenhum elemento de \( A \) é maior ou igual a 1, mas 1 é uma cota superior de \( A \), pois \( x \leq 1 \) para todo \( x \in A \). Da mesma forma, 2 também é uma cota superior, assim como qualquer número maior que 1. Isso ilustra que um conjunto pode ter infinitas cotas superiores, e nem todas precisam ser o menor possível. O *supremo* de \( A \), denotado por \( \sup A \), é definido como a menor das cotas superiores de \( A \).

**6.** [ ] fato  [ ] ligação  [x] proposição nova — Isso significa que \( \sup A \) é o menor número real \( m \) tal que \( a \leq m \) para todo \( a \in A \). É importante notar que o supremo nem sempre pertence ao conjunto \( A \); ele apenas estabelece um limite inferior para todas as cotas superiores possíveis. No caso do conjunto \( A = \{x \in \mathbb{R} \mid 0 < x < 1\} \), o supremo é 1, pois 1 é a menor cota superior, ainda que não faça parte de \( A \).

**7.** [ ] fato  [x] ligação  [ ] proposição nova — Para formalizar essa ideia, podemos expressar o supremo através da seguinte condição:

**8.** [ ] fato  [ ] ligação  [x] proposição nova — $$ \sup A = \inf \{M \in \mathbb{R} \mid M \text{ é uma cota superior de } A\}. $$ (?)

**9.** [ ] fato  [ ] ligação  [x] proposição nova — Aqui, \( \inf \) denota o ínfimo, que é o menor elemento de um conjunto de cotas superiores. Assim, o supremo é o ínfimo das cotas superiores de \( A \), o que garante que ele seja o menor número que ainda assim é maior ou igual a todos os elementos de \( A \). É essencial distinguir o supremo do *máximo* de um conjunto. Enquanto o máximo é um elemento de \( A \) que é maior ou igual a todos os outros elementos de \( A \), o supremo pode não pertencer a \( A \), mas ainda assim atuar como um limite superior. Por exemplo, no conjunto \( B = \{x \in \mathbb{R} \mid x \leq -1\} \), o máximo é \(-1\), e também é o supremo. No entanto, em conjuntos como \( A \) acima, o supremo existe, mas o máximo não pertence ao conjunto. A existência do supremo não é garantida para todos os conjuntos, mas é assegurada para conjuntos não vazios e limitados superiormente em \( \mathbb{R} \). ⚠ erro: define o ínfimo como "menor elemento" (é a maior cota inferior) e diz que "o máximo não pertence ao conjunto" quando o máximo não existe

**10.** [ ] fato  [ ] ligação  [x] proposição nova — Isso decorre do axioma da completude dos números reais, que garante que todo conjunto não vazio e limitado superiormente possui uma menor cota superior, ou seja, um supremo.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — Essa propriedade é fundamental na análise real e permite a definição rigorosa de conceitos como limites, continuidade e integrais.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — Em resumo, o supremo é uma ferramenta poderosa para descrever limites superiores em conjuntos, mesmo quando esses limites não são atingidos pelos elementos do conjunto.

**13.** [ ] fato  [ ] ligação  [x] proposição nova — Ele generaliza a noção de máximo, permitindo tratar casos em que o conjunto não possui um elemento que seja maior ou igual a todos os outros, mas ainda assim possui um limite superior bem definido.

fatos ausentes: nenhum

---

## M-pt-004-p1 · Leis dos gases · prosa

**Fatos declarados:**

1. A lei dos gases ideais relaciona pressão, volume, quantidade de matéria e temperatura por PV = nRT.
2. Gases reais desviam do comportamento ideal em alta pressão e baixa temperatura.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — A relação entre as propriedades dos gases é fundamental para entender seu comportamento em diferentes condições.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — A lei dos gases ideais estabelece uma equação que conecta quatro variáveis essenciais: pressão ($P$), volume ($V$), quantidade de matéria ($n$) e temperatura ($T$).

**3.** [ ] fato  [ ] ligação  [x] proposição nova — Essa relação é expressa pela equação $PV = nRT$, onde $R$ representa a constante universal dos gases, que depende apenas da unidade de medida utilizada.

**4.** [ ] fato  [ ] ligação  [x] proposição nova — Essa equação é válida para gases que se comportam idealmente, ou seja, quando as moléculas não interagem significativamente entre si e ocupam volume desprezível em comparação com o volume total do sistema.

**5.** [ ] fato  [ ] ligação  [x] proposição nova — Em condições normais de temperatura e pressão, muitos gases reais, como o oxigênio, o nitrogênio ou o hidrogênio, apresentam comportamento próximo ao ideal.

**6.** [ ] fato  [ ] ligação  [x] proposição nova — Isso ocorre porque, nessas situações, as forças intermoleculares são mínimas e o volume ocupado pelas moléculas é insignificante frente ao volume total disponível.

**7.** [x] fato  [ ] ligação  [ ] proposição nova — No entanto, quando as condições se afastam desse cenário, como em altas pressões ou baixas temperaturas, os gases reais passam a desviar-se do comportamento ideal.

**8.** [ ] fato  [ ] ligação  [x] proposição nova — Em altas pressões, as moléculas de um gás real ficam tão próximas umas das outras que as forças de atração e repulsão entre elas passam a ser significativas.

**9.** [ ] fato  [ ] ligação  [x] proposição nova — Isso reduz o volume efetivo disponível para o movimento, fazendo com que o gás ocupe menos espaço do que o previsto pela equação ideal. ⚠ erro: o volume próprio das moléculas faz o gás ocupar mais, não menos, que o previsto (Z>1 em alta pressão)

**10.** [ ] fato  [ ] ligação  [x] proposição nova — Além disso, em baixas temperaturas, a energia cinética das moléculas diminui, o que intensifica o efeito das forças intermoleculares, levando a uma compressibilidade maior do que a esperada para um gás ideal.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — Esses desvios são explicados pela teoria dos gases reais, que considera não apenas a energia cinética das moléculas, mas também as interações entre elas.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — A equação de van der Waals, por exemplo, introduz correções para o volume ocupado pelas moléculas e para as forças de atração entre elas, permitindo uma descrição mais precisa do comportamento dos gases em condições não ideais.

**13.** [ ] fato  [ ] ligação  [x] proposição nova — No entanto, mesmo sem recorrer a modelos mais complexos, é possível compreender que a lei dos gases ideais serve como uma aproximação útil em muitas situações práticas, desde que as condições estejam dentro de um intervalo razoável.

**14.** [ ] fato  [ ] ligação  [x] proposição nova — A importância da lei dos gases ideais vai além de sua aplicabilidade imediata, pois ela fornece uma base teórica para o estudo de sistemas mais complexos, como misturas gasosas ou reações químicas envolvendo gases.

**15.** [ ] fato  [ ] ligação  [x] proposição nova — Além disso, ela é essencial para a compreensão de fenômenos físicos e químicos em que os gases desempenham papéis centrais, como na termodinâmica e na cinética química.

**16.** [ ] fato  [x] ligação  [ ] proposição nova — Dessa forma, mesmo reconhecendo as limitações do modelo ideal, sua utilidade como ferramenta de análise e previsão continua sendo inegável em diversas áreas do conhecimento. (enquadramento)

**17.** [ ] fato  [ ] ligação  [x] proposição nova — Por fim, é crucial destacar que o desvio do comportamento ideal não invalida a lei dos gases ideais, mas sim expande o escopo de análise para incluir situações em que as interações moleculares são relevantes.

**18.** [ ] fato  [ ] ligação  [x] proposição nova — Isso permite que os cientistas desenvolvam modelos mais precisos, capazes de descrever com maior exatidão o comportamento dos gases em condições extremas.

**19.** [ ] fato  [x] ligação  [ ] proposição nova — Assim, a equação $PV = nRT$ permanece como um pilar fundamental, enquanto os desvios observados em gases reais enriquecem a compreensão dos fenômenos físicos e químicos associados. (enquadramento)

fatos ausentes: nenhum

---

## M-en-002-p3 · Supremum · tabela

**Fatos declarados:**

1. The completeness axiom states that every non-empty set bounded above has a supremum in R.
2. The supremum of A is the least of the upper bounds of A.
3. An upper bound of a set A is a number greater than or equal to every element of A.

**Texto:**

**1.** [x] fato  [ ] ligação  [ ] proposição nova — The concept of the *supremum* is fundamental in real analysis, providing a precise way to describe the "least upper bound" of a set. (?)

**2.** [x] fato  [ ] ligação  [ ] proposição nova — This idea is closely tied to the *completeness axiom* of the real numbers, which guarantees that every non-empty set with an upper bound has a supremum.

**3.** [ ] fato  [x] ligação  [ ] proposição nova — To understand this, we must first clarify what an *upper bound* is and how the supremum relates to it.

**4.** [x] fato  [ ] ligação  [ ] proposição nova — An upper bound of a set \( A \) is a number that is greater than or equal to every element in \( A \).

**5.** [ ] fato  [ ] ligação  [x] proposição nova — For example, if \( A = \{1, 2, 3\} \), then \( 4 \) is an upper bound because \( 4 \geq 1 \), \( 4 \geq 2 \), and \( 4 \geq 3 \). However, \( 4 \) is not the *least* upper bound, since \( 3.5 \) is also an upper bound and smaller than \( 4 \). The supremum of \( A \) is defined as the smallest such upper bound, meaning it is the least number that satisfies the condition of being an upper bound. The completeness axiom formalizes this intuition by stating that every non-empty set bounded above has a supremum in \( \mathbb{R} \).

**6.** [ ] fato  [ ] ligação  [x] proposição nova — This property distinguishes the real numbers from other number systems, such as the rational numbers, where a set may have an upper bound but no least upper bound within the system.

**7.** [ ] fato  [ ] ligação  [x] proposição nova — For instance, the set \( A = \{x \in \mathbb{Q} \mid x^2 < 2\} \) is bounded above in \( \mathbb{Q} \) by \( 2 \), but its supremum \( \sqrt{2} \) is not a rational number. In \( \mathbb{R} \), however, such a supremum always exists.

**8.** [ ] fato  [x] ligação  [ ] proposição nova — The following table summarizes these key definitions and properties:

**9.** [ ] fato  [x] ligação  [ ] proposição nova — | **Term**               | **Definition**                                                                                                                                                                                                 |

**10.** [x] fato  [ ] ligação  [ ] proposição nova — | **Upper bound**        | A number \( u \) is an upper bound of a set \( A \) if for every \( a \in A \), \( u \geq a \).                                                                                                           |

**11.** [x] fato  [ ] ligação  [ ] proposição nova — | **Supremum**           | The supremum of \( A \), denoted \( \sup A \), is the least upper bound of \( A \). This means \( \sup A \) is an upper bound, and no smaller number is an upper bound of \( A \).                     |

**12.** [x] fato  [ ] ligação  [ ] proposição nova — | **Completeness axiom** | Every non-empty set \( A \subseteq \mathbb{R} \) that is bounded above has a supremum in \( \mathbb{R} \). This ensures that the real numbers are "complete" in the sense that they contain all necessary bounds. | (?)

**13.** [ ] fato  [x] ligação  [ ] proposição nova — The completeness axiom is not just a theoretical convenience; it has practical implications in analysis. (enquadramento)

**14.** [ ] fato  [ ] ligação  [x] proposição nova — For example, it allows us to prove the existence of limits, roots of continuous functions, and the convergence of sequences.

**15.** [ ] fato  [ ] ligação  [x] proposição nova — Without this property, many standard results in calculus would fail.

**16.** [ ] fato  [ ] ligação  [x] proposição nova — The supremum itself is used to define concepts like the least upper bound of a function’s range or the infimum (greatest lower bound) of a set, which is simply the negative of the supremum of the set’s negatives.

**17.** [x] fato  [ ] ligação  [ ] proposição nova — In summary, the supremum is a precise mathematical tool that captures the idea of the "smallest number that is larger than or equal to all elements of a set." The completeness axiom guarantees that such a number always exists in the real numbers, making the supremum a cornerstone of real analysis. ⚠ erro: diz que o supremo "sempre existe" em R, omitindo as hipóteses não vazio e limitado superiormente

**18.** [ ] fato  [ ] ligação  [x] proposição nova — Understanding this concept is essential for grasping more advanced topics, such as the definition of the Riemann integral or the properties of continuous functions.

fatos ausentes: nenhum

---

## M-en-004-p2 · Cauchy sequences · tabela

**Fatos declarados:**

1. Every convergent sequence in R is Cauchy.
2. In R every Cauchy sequence converges; this is equivalent to the completeness of R.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — The study of sequences in the real numbers $\mathbb{R}$ reveals a fundamental connection between convergence and a property called *Cauchy-ness*.

**2.** [ ] fato  [x] ligação  [ ] proposição nova — This relationship is central to understanding the structure of $\mathbb{R}$ and is often expressed in two key directions.

**3.** [x] fato  [ ] ligação  [ ] proposição nova — The first establishes that convergence implies a sequence is Cauchy, while the second asserts that, in $\mathbb{R}$, the converse holds—every Cauchy sequence converges.

**4.** [ ] fato  [ ] ligação  [x] proposição nova — Together, these facts characterize what it means for $\mathbb{R}$ to be *complete*, a property that distinguishes it from other ordered fields like the rational numbers $\mathbb{Q}$.

**5.** [ ] fato  [x] ligação  [ ] proposição nova — The following table organizes these facts, clarifying their logical relationship and the conditions under which they hold.

**6.** [ ] fato  [x] ligação  [ ] proposição nova — | **Fact**                                                                                     | **Explanation and Context**                                                                                                                                                                                                 |

**7.** [ ] fato  [ ] ligação  [x] proposição nova — | Every convergent sequence in $\mathbb{R}$ is Cauchy.                                        | If a sequence $(x_n)$ in $\mathbb{R}$ converges to a limit $L$, then for any $\epsilon > 0$, there exists an $N$ such that for all $n, m \geq N$, the distance $|x_n - x_m|$ is less than $\epsilon$. This is the definition of a Cauchy sequence. |

**8.** [ ] fato  [ ] ligação  [x] proposição nova — | In $\mathbb{R}$, every Cauchy sequence converges; this is equivalent to the completeness of $\mathbb{R}$. | Unlike in $\mathbb{Q}$, where Cauchy sequences like those approximating $\sqrt{2}$ may not converge, $\mathbb{R}$ has the property that every Cauchy sequence $(x_n)$ has a limit in $\mathbb{R}$. This "fills in the gaps" left by $\mathbb{Q}$ and is what we mean by completeness. |

**9.** [ ] fato  [x] ligação  [ ] proposição nova — The first fact is a direct consequence of the definition of convergence.

**10.** [ ] fato  [x] ligação  [ ] proposição nova — Suppose $(x_n)$ converges to $L$. (?)

**11.** [ ] fato  [ ] ligação  [x] proposição nova — By the definition of convergence, for any $\epsilon > 0$, there exists $N$ such that for all $n \geq N$, $|x_n - L| < \epsilon/2$.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — Then, for any $n, m \geq N$, the triangle inequality gives $|x_n - x_m| \leq |x_n - L| + |L - x_m| < \epsilon/2 + \epsilon/2 = \epsilon$.

**13.** [x] fato  [ ] ligação  [ ] proposição nova — Thus, $(x_n)$ is Cauchy.

**14.** [ ] fato  [ ] ligação  [x] proposição nova — This direction holds in any metric space, not just $\mathbb{R}$, and does not rely on the space being complete.

**15.** [ ] fato  [ ] ligação  [x] proposição nova — The second fact, however, is specific to $\mathbb{R}$ and is what makes it a *complete* metric space.

**16.** [ ] fato  [ ] ligação  [x] proposição nova — In $\mathbb{Q}$, there exist Cauchy sequences that do not converge within $\mathbb{Q}$—for example, the sequence of decimal expansions of $\sqrt{2}$ truncated at each step.

**17.** [ ] fato  [ ] ligação  [x] proposição nova — Such sequences "approach" a limit that is not in $\mathbb{Q}$, but $\mathbb{R}$ is constructed precisely to include all such limits.

**18.** [x] fato  [ ] ligação  [ ] proposição nova — The completeness of $\mathbb{R}$ ensures that no such "gaps" remain, and this is why every Cauchy sequence in $\mathbb{R}$ must converge to some real number. (?)

**19.** [ ] fato  [ ] ligação  [x] proposição nova — The equivalence to completeness means that if we were to define a space where every Cauchy sequence converges, that space would inherently be complete.

**20.** [ ] fato  [x] ligação  [ ] proposição nova — The interplay between these two facts is subtle but crucial.

**21.** [ ] fato  [ ] ligação  [x] proposição nova — The first fact tells us that convergence implies Cauchy-ness, but it does not guarantee that every Cauchy sequence converges—this depends on the space.

**22.** [ ] fato  [ ] ligação  [x] proposição nova — The second fact, which is unique to $\mathbb{R}$ (and more generally, to complete metric spaces), closes this gap.

**23.** [x] fato  [ ] ligação  [ ] proposição nova — Without completeness, we could not assert that every Cauchy sequence has a limit, and the structure of the space would be fundamentally different. (?)

**24.** [ ] fato  [ ] ligação  [x] proposição nova — For instance, in the rational numbers, the set of Cauchy sequences forms a space that is larger than $\mathbb{Q}$ itself, and $\mathbb{R}$ can be seen as the completion of $\mathbb{Q}$ under this equivalence.

**25.** [x] fato  [ ] ligação  [ ] proposição nova — In summary, the two facts together define a bidirectional relationship in $\mathbb{R}$: convergence and Cauchy-ness are equivalent, and this equivalence is what gives $\mathbb{R}$ its completeness.

**26.** [ ] fato  [ ] ligação  [x] proposição nova — The first fact is a general property of convergent sequences, while the second is a defining feature of $\mathbb{R}$ that sets it apart from other ordered fields.

**27.** [ ] fato  [ ] ligação  [x] proposição nova — Together, they provide a rigorous foundation for analyzing limits and continuity in $\mathbb{R}$, ensuring that every sequence that "gets arbitrarily close" to its terms will indeed have a limit within the space.

fatos ausentes: nenhum

---

## H-pt-001-p1 · Sequências de Cauchy · derivação

**Fatos declarados:**

1. Uma sequência é de Cauchy quando, para todo epsilon positivo, existe um índice a partir do qual dois termos quaisquer distam menos que epsilon.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — Para caracterizar quando uma sequência é de Cauchy, precisamos examinar a proximidade entre os seus termos à medida que avançamos nos índices.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Considere uma sequência qualquer e fixe um número positivo $\varepsilon$, isto é:

**3.** [x] fato  [ ] ligação  [ ] proposição nova — $$ \varepsilon > 0 $$

**4.** [x] fato  [ ] ligação  [ ] proposição nova — A condição exigida é que, a partir de um certo ponto da sequência, quaisquer dois termos escolhidos tenham distância menor que esse valor $\varepsilon$.

**5.** [x] fato  [ ] ligação  [ ] proposição nova — Em outras palavras, deve existir um índice que serve como marco a partir do qual todos os termos subsequentes ficam próximos uns dos outros.

**6.** [x] fato  [ ] ligação  [ ] proposição nova — Se tomarmos quaisquer dois termos a partir desse índice, eles devem cumprir a seguinte exigência:

**7.** [x] fato  [ ] ligação  [ ] proposição nova — $$ \text{distância} < \varepsilon $$

**8.** [ ] fato  [x] ligação  [ ] proposição nova — Cada parte dessa condição traduz um passo necessário para a verificação.

**9.** [x] fato  [ ] ligação  [ ] proposição nova — Primeiro, a escolha de $\varepsilon$ positivo pode ser feita livremente, o que garante que a propriedade vale para todo $\varepsilon$ positivo.

**10.** [x] fato  [ ] ligação  [ ] proposição nova — Em seguida, a existência do índice assegura que há sempre um ponto da sequência a partir do qual a condição passa a valer.

**11.** [x] fato  [ ] ligação  [ ] proposição nova — Por fim, dois termos quaisquer tomados a partir desse índice distam menos que $\varepsilon$.

**12.** [x] fato  [ ] ligação  [ ] proposição nova — Quando essa condição se verifica para todo $\varepsilon$ positivo, dizemos então que a sequência é de Cauchy.

fatos ausentes: nenhum

---

## M-pt-004-p4 · Esperança · prosa

**Fatos declarados:**

1. A variância é a esperança do quadrado do desvio em relação à média.
2. A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades.
3. Variáveis independentes têm covariância zero, mas covariância zero não implica independência.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — No contexto da teoria da probabilidade e estatística, o conceito de *esperança* ocupa um lugar central, servindo como ferramenta fundamental para descrever o comportamento médio de variáveis aleatórias. (enquadramento)

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Quando se trata de variáveis discretas, a esperança é calculada como a soma dos valores possíveis da variável, cada um multiplicado pela sua respectiva probabilidade.

**3.** [x] fato  [ ] ligação  [ ] proposição nova — Essa definição reflete a noção intuitiva de um "valor médio ponderado", onde eventos mais prováveis contribuem mais para o resultado final. (?)

**4.** [ ] fato  [ ] ligação  [x] proposição nova — A esperança não se limita apenas a variáveis discretas, mas também pode ser estendida a contextos mais complexos, como a definição da variância.

**5.** [x] fato  [ ] ligação  [ ] proposição nova — Neste caso, a variância é interpretada como a *esperança do quadrado do desvio* em relação à média, ou seja, mede o quanto os valores típicos de uma variável afastam-se do seu centro. (?)

**6.** [ ] fato  [ ] ligação  [x] proposição nova — Essa formulação destaca a importância da dispersão em relação à tendência central, fornecendo uma medida quantitativa da variabilidade dos dados.

**7.** [ ] fato  [x] ligação  [ ] proposição nova — Outro aspecto relevante é a relação entre independência e covariância.

**8.** [ ] fato  [ ] ligação  [x] proposição nova — Quando duas variáveis aleatórias são independentes, sua covariância é necessariamente zero, pois a ocorrência de uma não influencia a distribuição da outra.

**9.** [x] fato  [ ] ligação  [ ] proposição nova — No entanto, o inverso não é verdadeiro: covariância zero não garante independência.

**10.** [ ] fato  [ ] ligação  [x] proposição nova — Isso significa que, mesmo sem correlação linear, as variáveis podem ainda apresentar dependência de outro tipo, como associações não lineares ou condicionais.

**11.** [ ] fato  [x] ligação  [ ] proposição nova — Essas conexões ilustram como a esperança, além de ser uma medida de tendência central, também está intrinsecamente ligada à análise da relação entre variáveis. (enquadramento)

**12.** [x] fato  [ ] ligação  [ ] proposição nova — A variância, por exemplo, não apenas quantifica a dispersão, mas também pode ser vista como uma esperança de uma função específica do desvio.

**13.** [x] fato  [ ] ligação  [ ] proposição nova — Já a covariância, embora relacionada à independência, exige cautela, pois sua ausência não elimina a possibilidade de dependências mais sutis.

**14.** [ ] fato  [x] ligação  [ ] proposição nova — Em síntese, o estudo da esperança vai além de uma simples média ponderada: ele abrange a compreensão de como variáveis se relacionam, como se dispersam em torno de um valor central e como essas propriedades podem ser formalizadas matematicamente. (?)

**15.** [ ] fato  [ ] ligação  [x] proposição nova — A distinção entre independência e covariância zero, por exemplo, ressalta a importância de analisar não apenas a linearidade, mas também outras formas de associação estatística.

**16.** [ ] fato  [x] ligação  [ ] proposição nova — Assim, a esperança emerge como um pilar não só para a descrição de fenômenos aleatórios, mas também para a inferência sobre suas estruturas subjacentes. (enquadramento)

fatos ausentes: nenhum

---

## M-en-000-p3 · Supremum · derivação

**Fatos declarados:**

1. An upper bound of a set A is a number greater than or equal to every element of A.
2. The supremum of A is the least of the upper bounds of A.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — To understand the supremum of a set, we first need to grasp the concept of an upper bound.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — An upper bound of a set \( A \) is any number that is greater than or equal to every element in \( A \).

**3.** [ ] fato  [ ] ligação  [x] proposição nova — For instance, if \( A = \{1, 2, 3\} \), then 4 is an upper bound because it is greater than each element of \( A \).

**4.** [ ] fato  [ ] ligação  [x] proposição nova — Similarly, 3 is also an upper bound since it is equal to the largest element in \( A \).

**5.** [x] fato  [ ] ligação  [ ] proposição nova — This definition ensures that no element of \( A \) exceeds the upper bound, which is a fundamental requirement for such a bound.

**6.** [ ] fato  [ ] ligação  [x] proposição nova — The existence of an upper bound is not guaranteed for every set, but when it does exist, the set is said to be bounded above.

**7.** [ ] fato  [ ] ligação  [x] proposição nova — For example, the set \( B = \{x \in \mathbb{R} \mid x < 5\} \) is bounded above because any number greater than or equal to 5 serves as an upper bound. However, the set \( C = \{x \in \mathbb{R} \mid x^2 < 1\} \) is also bounded above, as all its elements lie between \(-1\) and \(1\), and thus any number greater than or equal to \(1\) is an upper bound.

**8.** [ ] fato  [x] ligação  [ ] proposição nova — Once we have established that a set has upper bounds, we can consider the smallest of these bounds.

**9.** [x] fato  [ ] ligação  [ ] proposição nova — This smallest upper bound is called the supremum (or least upper bound) of the set.

**10.** [ ] fato  [ ] ligação  [x] proposição nova — The supremum is not necessarily an element of the set itself, but it is the greatest number that satisfies the condition of being an upper bound. ⚠ erro: diz que o supremo é o "maior" número que é cota superior; é o menor

**11.** [ ] fato  [ ] ligação  [x] proposição nova — For example, if \( D = \{x \in \mathbb{R} \mid x \leq 2\} \), then the supremum of \( D \) is \(2\), which is also the largest element of \( D \).

**12.** [ ] fato  [ ] ligação  [x] proposição nova — However, if \( E = \{x \in \mathbb{R} \mid x < 2\} \), the supremum of \( E \) is still \(2\), even though \(2\) is not in \( E \). To formalize this, let \( A \) be a set with an upper bound. The supremum of \( A \), denoted by \( \sup A \), is defined as the least upper bound of \( A \).

**13.** [x] fato  [ ] ligação  [ ] proposição nova — This means that for any \( \epsilon > 0 \), there exists an element \( a \in A \) such that \( a > \sup A - \epsilon \). (?)

**14.** [x] fato  [ ] ligação  [ ] proposição nova — In other words, the supremum is the smallest number that is greater than or equal to every element of \( A \), and it is approached arbitrarily closely by elements of \( A \).

**15.** [ ] fato  [ ] ligação  [x] proposição nova — $$ \sup A = \inf \{ x \in \mathbb{R} \mid x \text{ is an upper bound of } A \}. $$ (?)

**16.** [ ] fato  [ ] ligação  [x] proposição nova — This equation captures the essence of the supremum by expressing it as the infimum (greatest lower bound) of the set of all upper bounds of \( A \).

**17.** [x] fato  [ ] ligação  [ ] proposição nova — The supremum is unique if it exists, meaning that there cannot be two distinct numbers that both satisfy the definition of the supremum for the same set. (?)

**18.** [ ] fato  [ ] ligação  [x] proposição nova — This uniqueness is a consequence of the completeness property of the real numbers, which ensures that every non-empty set of real numbers that is bounded above has a supremum. ⚠ erro: a unicidade do supremo decorre da definição (menor elemento), não da completude, que garante a existência

**19.** [ ] fato  [x] ligação  [ ] proposição nova — The distinction between an upper bound and the supremum is crucial.

**20.** [x] fato  [ ] ligação  [ ] proposição nova — While an upper bound is simply any number that satisfies the condition of being greater than or equal to every element of the set, the supremum is the *least* such number.

**21.** [x] fato  [ ] ligação  [ ] proposição nova — This means that the supremum is the smallest number that still meets the criteria of being an upper bound.

**22.** [ ] fato  [ ] ligação  [x] proposição nova — For instance, if \( F = \{x \in \mathbb{R} \mid x \leq 3\} \), then \(3\) is both an upper bound and the supremum of \( F \).

**23.** [ ] fato  [ ] ligação  [x] proposição nova — However, if \( G = \{x \in \mathbb{R} \mid x < 3\} \), then \(3\) is still the supremum of \( G \), but it is not an element of \( G \).

**24.** [x] fato  [ ] ligação  [ ] proposição nova — In summary, the supremum of a set is the smallest number that is greater than or equal to every element of the set.

**25.** [ ] fato  [ ] ligação  [x] proposição nova — It is a fundamental concept in analysis and is closely related to the idea of limits and convergence.

**26.** [ ] fato  [ ] ligação  [x] proposição nova — The existence of the supremum for any bounded set of real numbers is a direct consequence of the completeness of the real numbers, which is a defining property of the real number system. ⚠ erro: "qualquer conjunto limitado" omite a hipótese não vazio (o vazio não tem supremo em R)

**27.** [ ] fato  [ ] ligação  [x] proposição nova — This property ensures that we can always find a least upper bound for any set that is bounded above, provided that the set is non-empty.

fatos ausentes: nenhum

---

## M-pt-001-p3 · Sequências de Cauchy · lista

**Fatos declarados:**

1. Em R, toda sequência de Cauchy converge; isso equivale à completude de R.

**Texto:**

**1.** [ ] fato  [ ] ligação  [x] proposição nova — Uma **sequência de Cauchy** em um espaço métrico é uma sequência $(x_n)$ tal que, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual todos os termos da sequência estão a uma distância menor que $\varepsilon$ entre si.

**2.** [ ] fato  [ ] ligação  [x] proposição nova — Em outras palavras, para $m, n \geq N$, tem-se $d(x_m, x_n) < \varepsilon$.

**3.** [ ] fato  [ ] ligação  [x] proposição nova — Em $\mathbb{R}$, o espaço dos números reais com a métrica usual $d(x, y) = |x - y|$, a noção de sequência de Cauchy é fundamental para entender a **completude** do espaço.

**4.** [x] fato  [ ] ligação  [ ] proposição nova — A completude de $\mathbb{R}$ significa que toda sequência de Cauchy em $\mathbb{R}$ converge para um limite que também pertence a $\mathbb{R}$.

**5.** [x] fato  [ ] ligação  [ ] proposição nova — A afirmação de que "toda sequência de Cauchy em $\mathbb{R}$ converge" é equivalente a dizer que $\mathbb{R}$ é um espaço métrico completo.

**6.** [ ] fato  [x] ligação  [ ] proposição nova — Isso não é óbvio e requer uma prova rigorosa, mas é um resultado central na análise real. (enquadramento)

**7.** [ ] fato  [ ] ligação  [x] proposição nova — Para compreender por que isso é importante, considere que nem todos os espaços métricos são completos.

**8.** [ ] fato  [ ] ligação  [x] proposição nova — Por exemplo, o conjunto $\mathbb{Q}$ dos números racionais com a métrica usual não é completo, pois existem sequências de Cauchy em $\mathbb{Q}$ que não convergem para um elemento de $\mathbb{Q}$ (como a sequência dos racionais que aproximam $\sqrt{2}$).

**9.** [x] fato  [ ] ligação  [ ] proposição nova — A completude de $\mathbb{R}$ garante que não há "buracos" no espaço: toda sequência que se aproxima cada vez mais de um ponto (no sentido de Cauchy) realmente atinge um limite dentro de $\mathbb{R}$. (?)

**10.** [ ] fato  [ ] ligação  [x] proposição nova — Isso é crucial para a construção rigorosa do cálculo e da análise.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — Um exemplo intuitivo pode ajudar: imagine uma sequência de números reais que se aproxima cada vez mais de $\pi$.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — Se essa sequência for de Cauchy, ela deve convergir para $\pi$, que está em $\mathbb{R}$.

**13.** [ ] fato  [ ] ligação  [x] proposição nova — Se o espaço fosse $\mathbb{Q}$, essa sequência não convergiria para um racional, pois $\pi$ não é racional.

**14.** [ ] fato  [ ] ligação  [x] proposição nova — A equivalência entre a convergência de sequências de Cauchy e a completude de $\mathbb{R}$ pode ser formalizada da seguinte maneira: um espaço métrico é completo se e somente se toda sequência de Cauchy nele definida converge para um ponto no próprio espaço.

**15.** [ ] fato  [ ] ligação  [x] proposição nova — Essa propriedade é tão forte que $\mathbb{R}$ é frequentemente usado como o exemplo prototípico de um espaço completo.

**16.** [ ] fato  [ ] ligação  [x] proposição nova — Outros espaços, como $\mathbb{R}^n$ com a métrica euclidiana ou espaços de funções com métricas apropriadas, também podem ser completos, mas $\mathbb{R}$ é o caso mais básico e intuitivo.

**17.** [ ] fato  [ ] ligação  [x] proposição nova — A prova de que $\mathbb{R}$ é completo geralmente envolve a construção explícita do limite de uma sequência de Cauchy usando o **teorema do supremo** (ou axioma da completude de $\mathbb{R}$).

**18.** [ ] fato  [ ] ligação  [x] proposição nova — Esse teorema afirma que todo conjunto não vazio e majorado em $\mathbb{R}$ possui um supremo (menor majorante).

**19.** [ ] fato  [ ] ligação  [x] proposição nova — A conexão entre sequências de Cauchy e o teorema do supremo é profunda: o fato de $\mathbb{R}$ satisfazer o teorema do supremo implica que toda sequência de Cauchy em $\mathbb{R}$ converge.

**20.** [ ] fato  [ ] ligação  [x] proposição nova — Essa implicação é uma das razões pelas quais o teorema do supremo é tão importante na análise real.

**21.** [ ] fato  [ ] ligação  [x] proposição nova — Em contraste, em espaços incompletos como $\mathbb{Q}$, sequências de Cauchy podem não convergir para um elemento do espaço.

**22.** [ ] fato  [ ] ligação  [x] proposição nova — Isso motiva a construção de espações completos, como a **reta real completa** $\overline{\mathbb{Q}}$, que é isomorfa a $\mathbb{R}$ e contém todos os limites de sequências de Cauchy de racionais. ⚠ erro: o completamento de Q é o próprio R; a notação Q-barra costuma denotar os algébricos ou o fecho, não uma "reta real completa"

**23.** [ ] fato  [ ] ligação  [x] proposição nova — A completude de $\mathbb{R}$ também é essencial para garantir a validade de resultados como o **teorema do ponto fixo de Banach** (em espaços métricos completos) ou a existência de soluções para equações diferenciais ordinárias, onde a completude do espaço de funções é frequentemente assumida.

**24.** [ ] fato  [ ] ligação  [x] proposição nova — Em resumo, a propriedade de que "toda sequência de Cauchy em $\mathbb{R}$ converge" não é apenas um fato técnico, mas uma característica fundamental que distingue $\mathbb{R}$ de outros espaços métricos e que é crucial para a rigorosidade da análise matemática.

fatos ausentes: nenhum

---

## M-pt-003-p1 · Leis dos gases · tabela

**Fatos declarados:**

1. A lei dos gases ideais relaciona pressão, volume, quantidade de matéria e temperatura por PV = nRT.

**Texto:**

**1.** [x] fato  [ ] ligação  [ ] proposição nova — A relação entre as propriedades macroscópicas dos gases — pressão, volume, temperatura e quantidade de matéria — é descrita pela **lei dos gases ideais**, um modelo fundamental para entender o comportamento dos gases em diferentes condições.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Essa lei estabelece uma equação que conecta essas variáveis de forma direta e quantitativa, permitindo prever como uma alteração em uma propriedade afeta as outras. (?)

**3.** [x] fato  [ ] ligação  [ ] proposição nova — A equação que expressa essa relação é **PV = nRT**, onde cada símbolo representa uma grandeza específica:

**4.** [ ] fato  [x] ligação  [ ] proposição nova — | Símbolo | Grandeza física          | Unidade no SI (exemplo)       | Significado no contexto da lei |

**5.** [ ] fato  [ ] ligação  [x] proposição nova — | P       | Pressão                  | Pascal (Pa) ou atm            | Força exercida por unidade de área pelas moléculas do gás contra as paredes do recipiente. |

**6.** [ ] fato  [ ] ligação  [x] proposição nova — | V       | Volume                   | Metro cúbico (m³) ou litro (L)| Espaço ocupado pelo gás, que pode variar com a temperatura ou a pressão. |

**7.** [ ] fato  [ ] ligação  [x] proposição nova — | n       | Quantidade de matéria    | Mol (mol)                     | Número de moles do gás, relacionado à massa por meio da massa molar. |

**8.** [ ] fato  [ ] ligação  [x] proposição nova — | R       | Constante universal dos gases | J/(mol·K) ou L·atm/(mol·K) | Valor fixo que depende das unidades usadas (8,314 J/(mol·K) no SI), derivado da teoria cinética dos gases. |

**9.** [ ] fato  [ ] ligação  [x] proposição nova — | T       | Temperatura              | Kelvin (K)                    | Medida da energia cinética média das moléculas do gás, expressa em escala absoluta. |

**10.** [ ] fato  [ ] ligação  [x] proposição nova — A equação **PV = nRT** é válida para **gases ideais**, um modelo teórico que pressupõe que as moléculas do gás não interagem entre si (exceto por colisões elásticas) e ocupam volume desprezível em comparação com o volume total do gás.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — Embora nenhum gás real seja perfeitamente ideal, especialmente em condições de alta pressão ou baixa temperatura, essa lei fornece uma aproximação útil para a maioria dos gases em condições normais.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — A **temperatura absoluta (T)** é um fator crítico, pois aparece na equação em escala Kelvin, não em Celsius.

**13.** [ ] fato  [ ] ligação  [x] proposição nova — Isso ocorre porque a energia cinética das moléculas — e, portanto, a pressão exercida — depende diretamente da temperatura medida a partir do zero absoluto (0 K ou -273,15 °C).

**14.** [ ] fato  [ ] ligação  [x] proposição nova — Uma elevação de 1 K em T resulta em um aumento proporcional na energia cinética média das moléculas, o que, por sua vez, eleva a pressão se o volume e a quantidade de matéria forem constantes.

**15.** [x] fato  [ ] ligação  [ ] proposição nova — A **quantidade de matéria (n)**, expressa em moles, é diretamente proporcional à pressão e ao volume. (?)

**16.** [x] fato  [ ] ligação  [ ] proposição nova — Isso significa que, se dobrarmos o número de moles de gás em um recipiente de volume fixo, a pressão também dobrará, desde que a temperatura permaneça constante.

**17.** [ ] fato  [ ] ligação  [x] proposição nova — Essa relação é especialmente relevante em processos químicos ou físicos onde a massa do gás varia, como em reações ou misturas.

**18.** [ ] fato  [ ] ligação  [x] proposição nova — A **constante dos gases (R)** atua como um fator de proporcionalidade que garante a consistência dimensional da equação.

**19.** [ ] fato  [ ] ligação  [x] proposição nova — Seu valor depende das unidades escolhidas para as outras variáveis: por exemplo, se a pressão for medida em atmosferas (atm) e o volume em litros (L), R assume o valor de 0,0821 L·atm/(mol·K).

**20.** [ ] fato  [ ] ligação  [x] proposição nova — Essa constante é derivada experimentalmente e é a mesma para todos os gases ideais, reforçando a universalidade da lei.

**21.** [ ] fato  [ ] ligação  [x] proposição nova — A lei dos gases ideais também permite derivar outras relações empíricas, como as **leis de Boyle-Mariotte**, **Charles** e **Gay-Lussac**, que descrevem comportamentos específicos quando algumas variáveis são mantidas constantes.

**22.** [ ] fato  [ ] ligação  [x] proposição nova — Por exemplo, a **lei de Boyle-Mariotte** (P ∝ 1/V, para T e n constantes) é um caso particular da equação geral, assim como a **lei de Charles** (V ∝ T, para P e n constantes).

**23.** [ ] fato  [ ] ligação  [x] proposição nova — Essas simplificações são úteis para analisar situações onde apenas duas variáveis variam, mas a equação completa **PV = nRT** oferece uma visão mais abrangente e flexível.

**24.** [x] fato  [ ] ligação  [ ] proposição nova — Em resumo, a lei dos gases ideais unifica as quatro propriedades macroscópicas dos gases em uma única equação, permitindo prever seu comportamento em diferentes cenários.

**25.** [ ] fato  [ ] ligação  [x] proposição nova — Sua aplicabilidade vai desde cálculos em laboratório até modelagens em engenharia e meteorologia, sempre que as condições se aproximarem do comportamento ideal.

**26.** [ ] fato  [ ] ligação  [x] proposição nova — A precisão dessa lei depende da proximidade do sistema real com o modelo teórico, mas seu valor como ferramenta de análise e previsão é inegável.

fatos ausentes: nenhum

---

## H-pt-001-p3 · Sequências de Cauchy · lista

**Fatos declarados:**

1. Em R, toda sequência de Cauchy converge; isso equivale à completude de R.

**Texto:**

**1.** [x] fato  [ ] ligação  [ ] proposição nova — Em $R$, toda sequência de Cauchy converge.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Essa propriedade equivale à completude de $R$.

**3.** [x] fato  [ ] ligação  [ ] proposição nova — Toda sequência de Cauchy em $R$ é convergente.

**4.** [x] fato  [ ] ligação  [ ] proposição nova — A convergência de toda sequência de Cauchy em $R$ equivale à completude de $R$.

**5.** [x] fato  [ ] ligação  [ ] proposição nova — Dessa forma, afirmar que toda sequência de Cauchy converge em $R$ é o mesmo que afirmar a completude de $R$.

**6.** [ ] fato  [x] ligação  [ ] proposição nova — Essa equivalência resume a relação entre as sequências de Cauchy e a completude de $R$.

fatos ausentes: nenhum

---

## M-pt-000-p1 · Esperança · lista

**Fatos declarados:**

1. A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades.
2. Variáveis independentes têm covariância zero, mas covariância zero não implica independência.

**Texto:**

**1.** [x] fato  [ ] ligação  [ ] proposição nova — A **esperança** de uma variável aleatória discreta é um conceito fundamental em probabilidade, definido como a soma dos valores possíveis da variável, cada um multiplicado pela sua respectiva probabilidade.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Isso significa que, para uma variável \( X \) com valores \( x_1, x_2, \dots, x_n \) e probabilidades \( P(X = x_i) = p_i \), a esperança \( E[X] \) é calculada como \( \sum_{i=1}^{n} x_i \cdot p_i \).

**3.** [ ] fato  [ ] ligação  [x] proposição nova — Esse valor representa o resultado médio esperado se o experimento aleatório fosse repetido infinitas vezes, sendo uma medida objetiva e não subjetiva do comportamento da variável.

**4.** [ ] fato  [ ] ligação  [x] proposição nova — A esperança generaliza a noção de média para situações onde os dados não são determinísticos, permitindo previsões em contextos de incerteza, como lançamentos de dados, modelos financeiros ou estudos demográficos.

**5.** [ ] fato  [ ] ligação  [x] proposição nova — Por exemplo, ao lançar um dado de seis faces, a esperança do resultado é \( 3.5 \), mesmo que nenhum dos valores \( 1 \) a \( 6 \) seja mais provável do que outro individualmente.

**6.** [ ] fato  [x] ligação  [ ] proposição nova — Além da esperança, outro tema relevante é a relação entre variáveis aleatórias, frequentemente analisada por meio da **covariância**. (enquadramento)

**7.** [ ] fato  [ ] ligação  [x] proposição nova — A covariância mede o grau em que duas variáveis se movem juntas: se uma aumenta quando a outra também aumenta, a covariância é positiva; se uma cresce enquanto a outra decresce, a covariância é negativa.

**8.** [x] fato  [ ] ligação  [ ] proposição nova — Um caso especial ocorre quando duas variáveis são **independentes**, situação em que a covariância é sempre zero.

**9.** [x] fato  [ ] ligação  [ ] proposição nova — No entanto, é importante destacar que **covariância zero não implica independência**.

**10.** [ ] fato  [ ] ligação  [x] proposição nova — Isso significa que duas variáveis podem ter covariância nula, indicando ausência de uma relação linear, mas ainda assim serem dependentes de outras formas, como em relações não lineares ou dependências mais complexas.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — Por exemplo, se \( Y = X^2 \) e \( X \) assume valores \( -1, 0, 1 \) com probabilidades iguais, a covariância entre \( X \) e \( Y \) será zero, mas as variáveis são claramente dependentes, pois \( Y \) é determinado por \( X \).

**12.** [ ] fato  [ ] ligação  [x] proposição nova — Essas distinções são essenciais em aplicações práticas, como em modelos estatísticos ou em machine learning, onde a independência entre variáveis pode influenciar a validade de técnicas como regressão linear ou análise de componentes principais.

**13.** [ ] fato  [ ] ligação  [x] proposição nova — Ignorar essa diferença pode levar a conclusões incorretas, como assumir independência quando, na verdade, a relação entre as variáveis é mais sutil.

**14.** [ ] fato  [ ] ligação  [x] proposição nova — Em síntese, a esperança de uma variável aleatória discreta é uma medida central de seu comportamento médio, enquanto a covariância e a independência revelam as relações entre variáveis.

**15.** [ ] fato  [x] ligação  [ ] proposição nova — A seguir, destacam-se dois pontos-chave sobre esses conceitos:

**16.** [ ] fato  [ ] ligação  [x] proposição nova — A esperança de uma variável aleatória discreta é calculada como a soma dos valores possíveis ponderados por suas probabilidades, representando o valor médio esperado em experimentos repetidos.

**17.** [ ] fato  [ ] ligação  [x] proposição nova — Variáveis independentes apresentam covariância zero, mas covariância zero não garante independência, pois a ausência de relação linear não exclui outras formas de dependência.

fatos ausentes: nenhum

---

## M-en-003-p2 · Gas laws · derivação

**Fatos declarados:**

1. Real gases deviate from ideal behaviour at high pressure and low temperature.

**Texto:**

**1.** [ ] fato  [ ] ligação  [x] proposição nova — The behaviour of gases is often described using the ideal gas law, which assumes that gas molecules occupy negligible volume and experience no intermolecular forces.

**2.** [ ] fato  [ ] ligação  [x] proposição nova — This simplification allows for a straightforward relationship between pressure, volume, temperature, and the number of moles of gas, expressed as:

**3.** [ ] fato  [ ] ligação  [x] proposição nova — $$ PV = nRT $$

**4.** [ ] fato  [ ] ligação  [x] proposição nova — where \(P\) is the pressure, \(V\) is the volume, \(n\) is the number of moles, \(R\) is the universal gas constant, and \(T\) is the temperature in Kelvin.

**5.** [x] fato  [ ] ligação  [ ] proposição nova — While this equation is highly useful in many practical scenarios, it does not account for the fact that real gases deviate from ideal behaviour under certain conditions. (?)

**6.** [ ] fato  [ ] ligação  [x] proposição nova — At high pressures, the assumption that gas molecules occupy negligible volume becomes increasingly inaccurate.

**7.** [ ] fato  [ ] ligação  [x] proposição nova — As pressure rises, the molecules are forced closer together, reducing the available space for movement.

**8.** [ ] fato  [ ] ligação  [x] proposição nova — This compression effect means that the actual volume occupied by the gas molecules cannot be ignored, leading to deviations from the ideal gas law.

**9.** [ ] fato  [ ] ligação  [x] proposição nova — The compressibility factor \(Z\), defined as \(Z = \frac{PV}{nRT}\), is often used to quantify these deviations. When \(Z = 1\), the gas behaves ideally, but at high pressures, \(Z\) typically exceeds 1, indicating that the gas is less compressible than predicted by the ideal model.

**10.** [ ] fato  [ ] ligação  [x] proposição nova — Similarly, at low temperatures, the kinetic energy of gas molecules decreases, weakening their ability to overcome attractive intermolecular forces.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — These forces, which are negligible in the ideal gas approximation, become significant and cause the gas to condense or liquefy rather than remain in a gaseous state.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — The van der Waals equation, an extension of the ideal gas law, incorporates these corrections by introducing terms to account for the finite volume of gas molecules and their attractive interactions:

**13.** [ ] fato  [ ] ligação  [x] proposição nova — $$ \left(P + \frac{an^2}{V^2}\right)(V - nb) = nRT $$

**14.** [ ] fato  [ ] ligação  [x] proposição nova — Here, \(a\) and \(b\) are empirical constants specific to each gas, representing the magnitude of intermolecular attractions and the effective volume occupied by the molecules, respectively.

**15.** [ ] fato  [ ] ligação  [x] proposição nova — The term \(\frac{an^2}{V^2}\) adjusts for the reduction in pressure due to attractive forces, while \(nb\) accounts for the excluded volume of the gas molecules themselves. The deviations from ideal behaviour at high pressures and low temperatures are not merely theoretical curiosities but have practical implications. For instance, in industrial processes such as gas liquefaction or the operation of internal combustion engines, understanding these deviations is crucial for accurate predictions and efficient design. The ideal gas law provides a useful starting point, but real-world applications require more sophisticated models that account for the non-ideal behaviour of gases under extreme conditions. The transition from ideal to real gas behaviour can also be understood through the lens of the compressibility factor \(Z\). At standard temperature and pressure (STP), most gases exhibit \(Z\) values close to 1, meaning they approximate ideal behaviour reasonably well. However, as conditions move away from STP—either toward higher pressures or lower temperatures—the value of \(Z\) diverges from 1, signalling the increasing importance of molecular volume and intermolecular forces.

**16.** [ ] fato  [ ] ligação  [x] proposição nova — This divergence is not uniform across all gases; for example, gases with stronger intermolecular attractions, such as water vapour, may deviate more significantly than those with weaker interactions, like noble gases.

**17.** [ ] fato  [ ] ligação  [x] proposição nova — The van der Waals equation, while more accurate than the ideal gas law, still represents an approximation.

**18.** [ ] fato  [ ] ligação  [x] proposição nova — In some cases, especially at very high pressures or near the critical point (where the distinction between liquid and gas phases disappears), even more complex equations of state may be required to describe gas behaviour precisely.

**19.** [ ] fato  [ ] ligação  [x] proposição nova — Nevertheless, the principles underlying these deviations—namely, the finite size of molecules and their mutual attractions—remain fundamental to understanding the limitations of the ideal gas model.

**20.** [x] fato  [ ] ligação  [ ] proposição nova — In summary, while the ideal gas law offers a convenient and widely applicable framework for describing gaseous systems, real gases exhibit behaviour that diverges from this model under conditions of high pressure and low temperature.

**21.** [ ] fato  [ ] ligação  [x] proposição nova — These deviations arise from the non-negligible volume of gas molecules and the presence of intermolecular forces, both of which become increasingly significant as the gas moves away from ideal conditions.

**22.** [ ] fato  [x] ligação  [ ] proposição nova — Recognising these limitations is essential for developing accurate models and predictions in both theoretical and applied contexts.

fatos ausentes: nenhum

---

## M-en-003-p3 · Gas laws · lista

**Fatos declarados:**

1. The temperature in the ideal gas equation is always absolute, in kelvin.

**Texto:**

**1.** [ ] fato  [ ] ligação  [x] proposição nova — The ideal gas equation is a cornerstone of physical chemistry, providing a quantitative relationship between the pressure, volume, temperature, and amount of a gas.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Central to its application is the requirement that temperature must always be expressed in **absolute terms**, specifically in **kelvin (K)**.

**3.** [ ] fato  [ ] ligação  [x] proposição nova — This is not a matter of convention but a necessity rooted in the physical interpretation of temperature as a measure of molecular kinetic energy.

**4.** [ ] fato  [ ] ligação  [x] proposição nova — When temperature is reported in Celsius or Fahrenheit, the ideal gas law fails to accurately describe the behavior of gases because these scales do not account for the theoretical minimum energy state—absolute zero.

**5.** [ ] fato  [ ] ligação  [x] proposição nova — For example, a temperature of 0°C (32°F) corresponds to 273.15 K, while -273.15°C (-460°F) is absolute zero (0 K), the point at which thermal motion theoretically ceases.

**6.** [x] fato  [ ] ligação  [ ] proposição nova — The ideal gas law’s predictions, such as changes in pressure or volume with temperature, only hold true when temperature is measured relative to this absolute baseline. (?)

**7.** [ ] fato  [x] ligação  [ ] proposição nova — Key constraints of the ideal gas equation include:

**8.** [ ] fato  [ ] ligação  [x] proposição nova — **Temperature must always be in kelvin** when used in the equation, as it directly influences the kinetic energy of gas molecules.

**9.** [ ] fato  [ ] ligação  [x] proposição nova — **Conversions from Celsius to kelvin** are required by adding 273.15, ensuring that any temperature input reflects its absolute value (e.g., 25°C = 298.15 K).

**10.** [ ] fato  [ ] ligação  [x] proposição nova — This requirement extends beyond the ideal gas law to other gas laws, such as Charles’s law and Gay-Lussac’s law, which also rely on absolute temperature to maintain proportional relationships.

**11.** [ ] fato  [ ] ligação  [x] proposição nova — For instance, if a gas’s temperature is increased from 273.15 K to 546.3 K (doubled in absolute terms), its volume will double at constant pressure, provided the gas behaves ideally.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — However, if the same increase were mistakenly applied in Celsius (e.g., from 0°C to 273.15°C), the volume would not double, as the relationship would no longer be linear with respect to absolute temperature. ⚠ erro: a relação com a temperatura em Celsius continua linear (afim); o que se perde é a proporcionalidade

**13.** [ ] fato  [ ] ligação  [x] proposição nova — Such errors can lead to significant discrepancies in experimental results, engineering calculations, or theoretical predictions.

**14.** [ ] fato  [ ] ligação  [x] proposição nova — In practical scenarios, such as calculating the pressure of a gas in a sealed container or determining the volume of a gas produced in a chemical reaction, the use of absolute temperature ensures accuracy.

**15.** [ ] fato  [ ] ligação  [x] proposição nova — For example, in the design of pneumatic systems or combustion engines, engineers must account for temperature changes in gases to predict performance.

**16.** [ ] fato  [ ] ligação  [x] proposição nova — If they were to use Celsius instead of kelvin, their models would be flawed, potentially leading to inefficient designs or safety hazards.

**17.** [ ] fato  [ ] ligação  [x] proposição nova — Similarly, in laboratory settings, experiments involving gases—such as gas chromatography or the study of reaction kinetics—require precise temperature measurements to ensure reproducibility.

**18.** [ ] fato  [ ] ligação  [x] proposição nova — Even small deviations from absolute temperature can introduce errors in calculations, such as those involving the ideal gas constant \( R \), which is defined in units that assume temperature is in kelvin (e.g., \( \text{J} \cdot \text{mol}^{-1} \cdot \text{K}^{-1} \)). The necessity of absolute temperature also highlights the importance of unit consistency in scientific calculations. The ideal gas equation \( PV = nRT \) is derived from statistical mechanics, where energy is fundamentally tied to temperature on an absolute scale.

**19.** [ ] fato  [ ] ligação  [x] proposição nova — If temperature were expressed in Celsius, the equation would not reflect the true energetic relationships governing gas behavior.

**20.** [ ] fato  [ ] ligação  [x] proposição nova — For example, the average kinetic energy of gas molecules is directly proportional to absolute temperature, not to temperature on any other scale.

**21.** [ ] fato  [ ] ligação  [x] proposição nova — This proportionality is what allows the ideal gas law to predict macroscopic properties like pressure and volume based on microscopic behavior.

**22.** [ ] fato  [ ] ligação  [x] proposição nova — In summary, the requirement for absolute temperature in the ideal gas equation is a direct consequence of the physical principles underlying gas behavior.

**23.** [ ] fato  [ ] ligação  [x] proposição nova — The use of kelvin ensures that calculations are both theoretically sound and experimentally valid.

**24.** [x] fato  [ ] ligação  [ ] proposição nova — Whether applying the ideal gas law to solve a problem in a textbook, designing a real-world system, or analyzing data from a laboratory experiment, it is essential to remember that temperature must always be expressed in kelvin.

**25.** [ ] fato  [ ] ligação  [x] proposição nova — This practice guarantees that the relationships described by the ideal gas equation—and by extension, other gas laws—remain accurate and reliable.

fatos ausentes: nenhum

---

## H-en-004-p1 · Gas laws · prosa

**Fatos declarados:**

1. The ideal gas law relates pressure, volume, amount of substance and temperature through PV = nRT.
2. Real gases deviate from ideal behaviour at high pressure and low temperature.

**Texto:**

**1.** [x] fato  [ ] ligação  [ ] proposição nova — The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = nRT$.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — In this relation, these four quantities are connected within a single expression.

**3.** [x] fato  [ ] ligação  [ ] proposição nova — However, real gases do not always follow this ideal behaviour under all conditions.

**4.** [x] fato  [ ] ligação  [ ] proposição nova — Specifically, real gases deviate from ideal behaviour at high pressure and low temperature.

**5.** [ ] fato  [x] ligação  [ ] proposição nova — Together, these two facts summarize the relation that defines the ideal gas law and the conditions under which real gases depart from it.

fatos ausentes: nenhum

---

## M-pt-004-p2 · Sequências de Cauchy · tabela

**Fatos declarados:**

1. Toda sequência convergente em R é de Cauchy.
2. Em R, toda sequência de Cauchy converge; isso equivale à completude de R.

**Texto:**

**1.** [ ] fato  [ ] ligação  [x] proposição nova — Em uma análise mais aprofundada das sequências numéricas, um dos conceitos fundamentais é o de **sequências de Cauchy**, que desempenham um papel crucial na caracterização da completude de um espaço métrico.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — Em particular, no contexto dos números reais, esses conceitos estão intimamente ligados à noção de convergência e à propriedade de que \(\mathbb{R}\) é um espaço completo. A primeira observação relevante é que **toda sequência convergente em \(\mathbb{R}\) é de Cauchy**.

**3.** [ ] fato  [ ] ligação  [x] proposição nova — Isso significa que, se uma sequência \((x_n)\) converge para um limite \(L \in \mathbb{R}\), então, para qualquer \(\epsilon > 0\), existe um índice \(N\) tal que, para todo \(m, n \geq N\), a distância \(|x_m - x_n|\) é menor que \(\epsilon\). Em outras palavras, os termos da sequência se aproximam entre si à medida que \(n\) cresce, independentemente do limite. Por outro lado, a recíproca não é necessariamente verdadeira em espaços arbitrários, mas **em \(\mathbb{R}\), toda sequência de Cauchy converge**.

**4.** [x] fato  [ ] ligação  [ ] proposição nova — Essa propriedade é uma consequência direta da **completude de \(\mathbb{R}\)**, ou seja, da afirmação de que toda sequência de Cauchy em \(\mathbb{R}\) possui um limite real.

**5.** [x] fato  [ ] ligação  [ ] proposição nova — Essa equivalência é fundamental: a completude de \(\mathbb{R}\) garante que não existem "buracos" no conjunto dos números reais, ou seja, não há sequências de Cauchy que não possam ser "preenchidas" por um limite dentro de \(\mathbb{R}\). (?)

**6.** [ ] fato  [x] ligação  [ ] proposição nova — A tabela a seguir resume e conecta esses dois fatos centrais, destacando como eles se relacionam com a estrutura de \(\mathbb{R}\):

**7.** [ ] fato  [x] ligação  [ ] proposição nova — | **Fato**                                                                                     | **Interpretação e conexão com a completude de \(\mathbb{R}\)**                                                                                                                                                                                                 |

**8.** [ ] fato  [ ] ligação  [x] proposição nova — | Toda sequência convergente em \(\mathbb{R}\) é de Cauchy.                                    | Isso mostra que a convergência implica em uma aproximação arbitrária entre os termos da sequência, independentemente do limite. É uma propriedade geral em espaços métricos, mas em \(\mathbb{R}\) ela se integra à completude.                                                                                     |

**9.** [ ] fato  [ ] ligação  [x] proposição nova — | Em \(\mathbb{R}\), toda sequência de Cauchy converge; isso equivale à completude de \(\mathbb{R}\). | A completude de \(\mathbb{R}\) é o que garante que sequências de Cauchy, que são "potencialmente convergentes", sempre possam ser associadas a um limite real. Essa propriedade é única e não é compartilhada por todos os espaços métricos, como os racionais \(\mathbb{Q}\). |

**10.** [ ] fato  [ ] ligação  [x] proposição nova — É importante notar que, embora a primeira afirmação seja válida em qualquer espaço métrico (ou seja, em qualquer conjunto munido de uma métrica), a segunda é específica de \(\mathbb{R}\) e de espaços completos em geral. A completude é uma propriedade topológica forte que assegura que não há sequências "crescentes" que não possam ser "completadas" por um ponto limite dentro do espaço. Em \(\mathbb{R}\), isso significa que não há lacunas: qualquer sequência que se aproxime de si mesma indefinidamente deve convergir para algum número real. ⚠ erro: completude é propriedade métrica, não topológica, e não se refere a sequências "crescentes"

**11.** [ ] fato  [ ] ligação  [x] proposição nova — Além disso, a equivalência entre a convergência de sequências de Cauchy e a completude de \(\mathbb{R}\) é um exemplo clássico de como propriedades analíticas podem ser expressas em termos de sequências. Essa conexão é tão profunda que, na construção dos números reais a partir dos racionais (por exemplo, via classes de equivalência de sequências de Cauchy), a completude é o que garante que essa construção é bem-sucedida e que o resultado é um espaço no qual todas as sequências de Cauchy convergem. Por fim, vale ressaltar que, embora o foco aqui esteja em \(\mathbb{R}\), o conceito de sequência de Cauchy e a noção de completude são gerais e aplicáveis a outros espaços métricos, como espaços de funções ou espaços de Hilbert.

**12.** [ ] fato  [ ] ligação  [x] proposição nova — No entanto, em \(\mathbb{R}\), a completude é uma propriedade tão fundamental que muitas vezes é usada como ponto de partida para definir ou caracterizar outros conceitos, como a noção de integral de Riemann ou a convergência uniforme. ⚠ erro: a definição de convergência uniforme (e a de integral de Riemann) não parte da completude

fatos ausentes: nenhum

---

## M-pt-002-p4 · Estimadores · derivação

**Fatos declarados:**

1. A média amostral é um estimador não viesado da média populacional.
2. Consistência significa que o estimador converge em probabilidade para o parâmetro quando n cresce.

**Texto:**

**1.** [ ] fato  [ ] ligação  [x] proposição nova — Um estimador é uma função da amostra que visa aproximar um parâmetro desconhecido da população.

**2.** [ ] fato  [x] ligação  [ ] proposição nova — Quando falamos de estimadores, dois conceitos fundamentais surgem: a não-viesagem e a consistência.

**3.** [ ] fato  [ ] ligação  [x] proposição nova — O primeiro refere-se à precisão do estimador em torno do valor verdadeiro, enquanto o segundo aborda sua capacidade de se aproximar desse valor à medida que o tamanho da amostra aumenta. ⚠ erro: não-viesamento diz respeito à centralidade (ausência de viés), não à precisão do estimador

**4.** [x] fato  [ ] ligação  [ ] proposição nova — A média amostral, denotada por $\bar{X} = \frac{1}{n}\sum_{i=1}^n X_i$, é um exemplo clássico de estimador não viesado para a média populacional $\mu$.

**5.** [x] fato  [ ] ligação  [ ] proposição nova — Isso significa que, em média, o valor estimado pela amostra coincide com o parâmetro populacional. (?)

**6.** [ ] fato  [x] ligação  [ ] proposição nova — Matematicamente, podemos demonstrar isso calculando o valor esperado da média amostral:

**7.** [ ] fato  [ ] ligação  [x] proposição nova — $$ E[\bar{X}] = E\left[\frac{1}{n}\sum_{i=1}^n X_i\right] = \frac{1}{n}\sum_{i=1}^n E[X_i] = \frac{1}{n} \cdot n\mu = \mu. $$ (?)

**8.** [x] fato  [ ] ligação  [ ] proposição nova — A igualdade $E[\bar{X}] = \mu$ confirma que a média amostral não possui viés, ou seja, não superestima nem subestima sistematicamente o parâmetro populacional.

**9.** [ ] fato  [ ] ligação  [x] proposição nova — Esse resultado é crucial, pois garante que, em repetidas amostragens, a média amostral flutuará em torno de $\mu$ sem tendência.

**10.** [ ] fato  [x] ligação  [ ] proposição nova — Além da não-viesagem, outro atributo desejável em um estimador é a consistência.

**11.** [x] fato  [ ] ligação  [ ] proposição nova — Um estimador é consistente se, à medida que o tamanho da amostra $n$ cresce, ele converge em probabilidade para o parâmetro verdadeiro.

**12.** [x] fato  [ ] ligação  [ ] proposição nova — Em termos formais, dizemos que $\hat{\theta}_n \xrightarrow{p} \theta$ quando $n \to \infty$, onde $\hat{\theta}_n$ é o estimador baseado em uma amostra de tamanho $n$ e $\theta$ é o parâmetro populacional.

**13.** [x] fato  [ ] ligação  [ ] proposição nova — A consistência é uma propriedade assintótica, ou seja, ela descreve o comportamento do estimador quando $n$ se torna muito grande. (?)

**14.** [ ] fato  [ ] ligação  [x] proposição nova — Isso não implica necessariamente que o estimador seja ótimo para amostras pequenas, mas garante que, com dados suficientes, a estimativa se aproximará do valor verdadeiro com probabilidade cada vez maior.

**15.** [ ] fato  [ ] ligação  [x] proposição nova — Por exemplo, a média amostral é não viesada para qualquer $n$, mas também é consistente, pois satisfaz a condição de convergência em probabilidade para $\mu$ quando $n$ aumenta.

**16.** [ ] fato  [x] ligação  [ ] proposição nova — A relação entre não-viesagem e consistência é importante, mas não exclusiva. (enquadramento)

**17.** [ ] fato  [ ] ligação  [x] proposição nova — Um estimador pode ser não viesado sem ser consistente, ou consistente sem ser não viesado.

**18.** [ ] fato  [ ] ligação  [x] proposição nova — No entanto, a consistência é uma propriedade altamente valorizada, pois assegura que, com amostras grandes, as estimativas serão confiáveis.

**19.** [ ] fato  [ ] ligação  [x] proposição nova — A média amostral, por ser não viesada e consistente, é um dos estimadores mais utilizados na prática estatística, servindo como base para muitos outros métodos de inferência.

**20.** [ ] fato  [ ] ligação  [x] proposição nova — Em resumo, a média amostral exemplifica como um bom estimador deve ser projetado: sem viés e capaz de se aproximar do parâmetro à medida que os dados se acumulam.

**21.** [ ] fato  [x] ligação  [ ] proposição nova — Essas propriedades não apenas fundamentam a teoria estatística, mas também orientam a aplicação prática em pesquisas e análises de dados.

fatos ausentes: nenhum

---

## H-en-000-p3 · Supremum · derivação

**Fatos declarados:**

1. An upper bound of a set A is a number greater than or equal to every element of A.
2. The supremum of A is the least of the upper bounds of A.

**Texto:**

**1.** [ ] fato  [x] ligação  [ ] proposição nova — To characterize the supremum of a set $A$, we begin with the notion of an upper bound of $A$.

**2.** [x] fato  [ ] ligação  [ ] proposição nova — An upper bound of $A$ is a number that is greater than or equal to every element of $A$.

**3.** [x] fato  [ ] ligação  [ ] proposição nova — In symbols, a number $u$ is an upper bound of $A$ when

**4.** [x] fato  [ ] ligação  [ ] proposição nova — $$ u \ge a \quad \text{for every } a \in A. $$

**5.** [x] fato  [ ] ligação  [ ] proposição nova — Every element of $A$ is therefore bounded above by $u$, and $u$ itself is at least as large as each element in $A$.

**6.** [ ] fato  [x] ligação  [ ] proposição nova — Now consider the collection of all such upper bounds of $A$.

**7.** [x] fato  [ ] ligação  [ ] proposição nova — Among all numbers that are greater than or equal to every element of $A$, we look for the smallest one.

**8.** [x] fato  [ ] ligação  [ ] proposição nova — The supremum of $A$ is defined as the least of the upper bounds of $A$.

**9.** [x] fato  [ ] ligação  [ ] proposição nova — Thus, a number $s$ is the supremum of $A$ when $s$ is an upper bound of $A$ and $s$ is less than or equal to every upper bound $u$ of $A$:

**10.** [x] fato  [ ] ligação  [ ] proposição nova — $$ s \le u \quad \text{for every upper bound } u \text{ of } A. $$

**11.** [ ] fato  [x] ligação  [ ] proposição nova — Combining these two requirements gives the complete characterization of the supremum of $A$.

**12.** [x] fato  [ ] ligação  [ ] proposição nova — First, $s$ must be greater than or equal to every element of $A$, so that $s$ belongs to the upper bounds of $A$.

**13.** [x] fato  [ ] ligação  [ ] proposição nova — Second, $s$ must be the least among all upper bounds of $A$, meaning no upper bound of $A$ is smaller than $s$.

fatos ausentes: nenhum

---
