## Sequências de Cauchy

Para compreender o conceito de sequências de Cauchy, é fundamental analisar a condição que define sua convergência em espaços métricos. Uma sequência \(\{x_n\}\) em um espaço métrico \((X, d)\) é dita de Cauchy quando, para qualquer número real \(\epsilon > 0\), existe um índice \(N \in \mathbb{N}\) tal que, para todos os \(m, n \geq N\), a distância entre \(x_m\) e \(x_n\) é menor que \(\epsilon\). Essa propriedade reflete a ideia de que os termos da sequência se aproximam entre si à medida que \(n\) e \(m\) crescem, independentemente de saber se a sequência converge para um limite dentro do espaço. Em outras palavras, a condição de Cauchy garante que os termos da sequência ficam arbitrariamente próximos uns dos outros após certo ponto, o que é essencial para a definição de convergência em espaços mais gerais, como os espaços métricos completos. A formalização matemática dessa condição é expressa pela desigualdade:

$$
d(x_m, x_n) < \epsilon \quad \text{para todo} \quad m, n \geq N.
$$

A importância dessa definição reside no fato de que, em espaços métricos completos, toda sequência de Cauchy converge para um limite pertencente ao espaço. Isso significa que, se uma sequência satisfaz a condição de Cauchy, ela não apenas "se aproxima" de si mesma, mas também "se aproxima" de um ponto específico no espaço, garantindo a existência de um limite. Em espaços não completos, como \(\mathbb{Q}\) com a métrica usual, podem existir sequências de Cauchy que não convergem para um elemento dentro do espaço. Nesse caso, a sequência ainda satisfaz a condição de que seus termos se tornam arbitrariamente próximos, mas o limite pode pertencer a uma extensão do espaço, como \(\mathbb{R}\) no exemplo citado. Assim, a noção de sequência de Cauchy é crucial para distinguir entre espaços completos e incompletos, bem como para estabelecer critérios de convergência em contextos mais abstratos.

## Sequências de Cauchy

Em análise matemática, as **sequências de Cauchy** desempenham um papel fundamental na caracterização da completude de um espaço métrico. Uma sequência de Cauchy é definida como uma sequência em que, para qualquer número real positivo ε, existem termos da sequência a partir dos quais a distância entre quaisquer dois termos subsequentes é menor que ε. Essa propriedade reflete a ideia de que os termos da sequência se aproximam cada um dos outros à medida que avançamos na sequência. A completude de um espaço métrico está diretamente ligada à convergência de suas sequências de Cauchy. Em um espaço completo, toda sequência de Cauchy converge para um elemento pertencente ao próprio espaço. No entanto, nem todos os espaços métricos são completos, e isso pode levar a situações interessantes, como a existência de sequências de Cauchy que não convergem dentro do espaço considerado.

| **Fato**                                                                                     | **Explicação**                                                                                                                                                                                                 |
|---------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Nos racionais, existem sequências de Cauchy que não convergem em **Q**.                     | Isso ocorre porque **Q** não é um espaço completo. Por exemplo, as aproximações decimais de **√2** formam uma sequência de Cauchy em **Q**, mas não convergem para um elemento racional, já que **√2** não é racional. |
| As aproximações decimais de **√2** são um exemplo clássico de sequência de Cauchy em **Q**. | Essas aproximações, como 1, 1.4, 1.41, 1.414, ..., satisfazem a condição de Cauchy, mas não convergem para um número racional, pois **√2** é irracional e, portanto, não pertence a **Q**.               |

A incompletude de **Q** é evidenciada pela impossibilidade de "fechar" as sequências de Cauchy dentro do próprio conjunto dos racionais. Isso motiva a construção dos números reais, **R**, que é um espaço completo e contém todas as sequências de Cauchy convergentes, inclusive aquelas que representam números irracionais como **√2**. Assim, a completude de **R** garante que toda sequência de Cauchy em **R** converge para um elemento real, resolvendo o problema observado em **Q**. A existência de sequências de Cauchy não convergentes em **Q** também ilustra a necessidade de uma extensão do sistema numérico para acomodar limites que não são racionais. Essa extensão é formalizada pela construção dos números reais, que preserva as operações algébricas e a ordem dos racionais, mas inclui todos os limites de sequências de Cauchy racionais. Dessa forma, **R** se torna o espaço natural para a análise, onde a completude é uma propriedade garantida.

## Sequências de Cauchy

- Em análise matemática, uma **sequência de Cauchy** (ou sequência fundamental) é uma sequência $(x_n)_{n \in \mathbb{N}}$ em um espaço métrico $(X, d)$ tal que, para todo $\epsilon > 0$, existe um índice $N \in \mathbb{N}$ com a propriedade de que, para todo $m, n \geq N$, tem-se $d(x_m, x_n) < \epsilon$.
- Em outras palavras, os termos da sequência se aproximam entre si à medida que $n$ cresce, independentemente de haver ou não um limite finito.
- A propriedade fundamental das sequências de Cauchy em $\mathbb{R}$ é que **toda sequência de Cauchy em $\mathbb{R}$ converge para um limite em $\mathbb{R}$**.
- Essa afirmação não é trivial: nem todos os espaços métricos possuem essa propriedade, e ela é crucial para a **completude** de $\mathbb{R}$.
- Um espaço métrico $(X, d)$ é dito **completo** se toda sequência de Cauchy em $X$ converge para um ponto em $X$.
- Portanto, a convergência de toda sequência de Cauchy em $\mathbb{R}$ é equivalente a afirmar que $\mathbb{R}$ é um espaço métrico completo.
- Essa completude é uma das razões pelas quais $\mathbb{R}$ é tão bem-comportado em termos de limites e continuidade, em contraste com espaços como $\mathbb{Q}$ (os racionais), onde sequências de Cauchy nem sempre convergem para um racional.
- Em $\mathbb{Q}$, por exemplo, a sequência $(x_n)$ definida por $x_n = \sum_{k=1}^n \frac{1}{k!}$ é de Cauchy, mas seu limite $\lim_{n \to \infty} x_n = e$ não pertence a $\mathbb{Q}$.
- Já em $\mathbb{R}$, qualquer sequência de Cauchy "se estabiliza" em torno de um ponto limite, garantindo que não há "buracos" no espaço que possam impedir a convergência.
- A completude de $\mathbb{R}$ também é fundamental para a construção rigorosa de conceitos como integral de Riemann e séries numéricas, onde a convergência é um tema central.
- Além disso, a propriedade de completude é preservada em subconjuntos fechados de $\mathbb{R}$ e em espaços como $\mathbb{R}^n$ com a métrica euclidiana, mas não é automática em espaços mais gerais, como funções ou espaços de Hilbert.

## Sequências de Cauchy

Para compreender a relação entre sequências convergentes e sequências de Cauchy em $\mathbb{R}$, consideremos a seguinte propriedade fundamental. Uma sequência $(x_n)_{n \in \mathbb{N}}$ em $\mathbb{R}$ é dita *convergente* se existe um limite $L \in \mathbb{R}$ tal que, para todo $\epsilon > 0$, há um índice $N \in \mathbb{N}$ após o qual todos os termos da sequência estão a uma distância menor que $\epsilon$ de $L$. Formalmente, isso se expressa como:

$$
\forall \epsilon > 0, \exists N \in \mathbb{N} \text{ tal que } \forall n \geq N, |x_n - L| < \epsilon.
$$

Agora, supomos que $(x_n)$ seja convergente para $L$. Nosso objetivo é mostrar que ela também é de Cauchy, ou seja, que os termos da sequência se aproximam entre si à medida que $n$ cresce. Para isso, fixemos $\epsilon > 0$ e escolhamos $N$ como no enunciado acima. Então, para quaisquer $m, n \geq N$, temos:

$$
|x_m - x_n| \leq |x_m - L| + |L - x_n| < \epsilon + \epsilon = 2\epsilon.
$$

Como $\epsilon$ é arbitrário, podemos substituí-lo por $\epsilon/2$ no argumento, obtendo assim que $|x_m - x_n| < \epsilon$ para $m, n \geq N'$, onde $N'$ depende apenas de $\epsilon$. Isso prova que toda sequência convergente em $\mathbb{R}$ é de Cauchy. A recíproca — isto é, toda sequência de Cauchy em $\mathbb{R}$ é convergente — também é verdadeira, mas não será demonstrada aqui. O fato de que toda sequência convergente seja de Cauchy é uma consequência direta da definição de convergência e da desigualdade triangular. A propriedade de ser de Cauchy reflete a "coesão interna" da sequência, enquanto a convergência garante a existência de um ponto limite que "atrai" todos os termos. Assim, a condição de Cauchy é uma condição necessária para a convergência em $\mathbb{R}$.
