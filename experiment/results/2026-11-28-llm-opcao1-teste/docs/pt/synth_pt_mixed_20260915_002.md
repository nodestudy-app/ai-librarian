## Sequências de Cauchy

No conjunto dos números racionais, é possível encontrar sequências que satisfazem a condição de Cauchy, mas que não convergem para um elemento de $\mathbb{Q}$. Um exemplo clássico é a sequência formada pelas aproximações decimais truncadas de $\sqrt{2}$, como $1$, $1,4$, $1,41$, $1,414$, e assim por diante. Embora essa sequência seja de Cauchy, ela não converge para nenhum número racional, pois $\sqrt{2}$ não pertence a $\mathbb{Q}$. Uma sequência $(x_n)$ é dita de Cauchy quando, para todo $\epsilon > 0$, existe um índice $N$ tal que, para quaisquer $m, n \geq N$, a distância entre $x_m$ e $x_n$ é menor que $\epsilon$. Em outras palavras, os termos da sequência se tornam arbitrariamente próximos à medida que $n$ cresce, independentemente de onde se comece a observar a partir de $N$. Essa propriedade é fundamental para entender a completude de um espaço métrico, como o dos números reais, onde toda sequência de Cauchy converge. A existência de sequências de Cauchy em $\mathbb{Q}$ que não convergem para um racional evidencia uma lacuna no sistema dos números racionais. Essa lacuna é preenchida pela construção dos números reais, que incluem todos os limites de sequências de Cauchy, garantindo assim a completude do espaço. O exemplo de $\sqrt{2}$ ilustra como a noção de completude é essencial para estender o conjunto dos racionais aos reais, permitindo que toda sequência de Cauchy tenha um limite bem definido.

## Esperança

- A **esperança** de uma variável aleatória discreta é definida como a soma dos valores possíveis, cada um multiplicado pela sua respectiva probabilidade. Essa operação resulta em um único valor que representa a média ponderada dos resultados, capturando a tendência central da distribuição.
- Por exemplo, se uma variável \( X \) assume valores \( x_1, x_2, \dots, x_n \) com probabilidades \( P(X = x_i) \), sua esperança é expressa como:

$E[X] = \sum_{i=1}^{n} x_i \cdot P(X = x_i)$.

- Já a **variância** mede o grau de dispersão dos valores em torno da média, sendo calculada como a esperança do quadrado do desvio em relação à média. Isso significa que, ao contrário de uma simples média de desvios (que seria zero), a variância considera a magnitude dos afastamentos, elevando-os ao quadrado antes de calcular a média.
- Assim, se \( \mu = E[X] \), a variância é dada por:

$\text{Var}(X) = E\left[(X - \mu)^2\right]$, garantindo uma medida sempre não negativa da dispersão dos dados.

## Supremo

Para compreender o conceito de *supremo* em análise real, é fundamental partir de três noções interligadas que definem seu significado e propriedades. Essas noções são essenciais para a construção rigorosa dos fundamentos da teoria dos conjuntos em $\mathbb{R}$ e para a demonstração de resultados como a completude do conjunto dos números reais.

| **Conceito**               | **Descrição**                                                                                                                                                                                                 |
|----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Axioma da completude       | Afirma que todo conjunto $A \subseteq \mathbb{R}$ não vazio e limitado superiormente admite um *supremo* em $\mathbb{R}$. Este axioma distingue $\mathbb{R}$ de outros conjuntos numéricos, como $\mathbb{Q}$. |
| Supremo de um conjunto $A$ | É definido como a menor das *cotas superiores* de $A$, ou seja, o menor número real que é maior ou igual a todos os elementos de $A$.                                                                 |
| Cota superior de $A$      | Um número $M \in \mathbb{R}$ é uma cota superior de $A$ se, para todo $x \in A$, vale $x \leq M$. Em outras palavras, $M$ é um limite superior que "cobre" todos os elementos de $A$.                     |

O *supremo* não deve ser confundido com o *máximo* de um conjunto, embora ambos estejam relacionados. Enquanto o máximo é um elemento pertencente a $A$ que é maior ou igual a todos os outros, o supremo pode não pertencer ao conjunto (por exemplo, o supremo do intervalo aberto $(0,1)$ é $1$, que não está contido em $(0,1)$). A existência do supremo garante que, mesmo em casos como esse, há um limite "teto" bem definido em $\mathbb{R}$. A noção de *cota superior* é crucial para formalizar o supremo, pois permite estabelecer uma relação de ordem entre os limites superiores de $A$. Se $M_1$ e $M_2$ são cotas superiores de $A$, então $M_1 \leq M_2$ ou $M_2 \leq M_1$, dependendo de qual é menor. O supremo, sendo a menor dessas cotas, atua como um ponto de referência mínimo que satisfaz a condição de limite superior. O axioma da completude não é apenas uma propriedade técnica, mas um pilar da análise matemática. Ele assegura que $\mathbb{R}$ não possui "buracos" em sua estrutura, ou seja, não há "espaços" entre os números reais que possam conter conjuntos limitados sem um supremo. Isso é fundamental para a demonstração de teoremas como o da convergência de sequências monótonas ou o teorema do valor intermediário. Por fim, é importante ressaltar que o supremo é único. Se existissem dois supremos distintos para um mesmo conjunto $A$, digamos $s_1$ e $s_2$, então $s_1$ não seria a menor cota superior (pois $s_2$ seria menor ou igual a $s_1$), o que contradiz a definição. Essa unicidade reforça a robustez do conceito e sua aplicabilidade em problemas que exigem limites precisos, como na otimização ou na análise de funções.

## Estimadores

Um estimador é uma função das observações amostrais usada para inferir o valor de um parâmetro desconhecido da população. Quando falamos da média amostral, por exemplo, notamos que ela é calculada como a soma de todas as observações dividida pelo tamanho da amostra. Essa média amostral, denotada por $\bar{X}$, possui uma propriedade fundamental: ela é um estimador não viesado da média populacional $\mu$. Para entender por que isso ocorre, consideremos a definição de viés. Um estimador $T$ é não viesado para $\mu$ se sua esperança for igual a $\mu$, ou seja, $E[T] = \mu$. No caso da média amostral, temos:

$$
E[\bar{X}] = E\left[\frac{1}{n}\sum_{i=1}^n X_i\right] = \frac{1}{n}\sum_{i=1}^n E[X_i] = \frac{1}{n} \cdot n\mu = \mu.
$$

A igualdade decorre da linearidade da esperança e do fato de que cada $X_i$ é uma variável aleatória com média $\mu$. Assim, a média amostral satisfaz a condição de não viés, o que a torna uma escolha natural para estimar $\mu$. Além do viés, outro conceito importante na teoria de estimadores é a consistência. Um estimador é consistente se converge em probabilidade para o parâmetro que estima quando o tamanho da amostra $n$ cresce indefinidamente. Em termos formais, um estimador $T_n$ é consistente para $\mu$ se:

$$
\lim_{n \to \infty} P(|T_n - \mu| \geq \epsilon) = 0 \quad \text{para todo} \quad \epsilon > 0.
$$

A média amostral, por exemplo, é consistente para $\mu$ porque, pela lei dos grandes números, ela converge em probabilidade para $\mu$ à medida que $n$ aumenta. Isso significa que, com amostras cada vez maiores, a média amostral se aproxima do valor verdadeiro da média populacional com probabilidade cada vez maior. A consistência é uma propriedade desejável, pois garante que, em amostras grandes, o estimador produzirá resultados próximos ao parâmetro real. No entanto, é importante ressaltar que a consistência não implica necessariamente eficiência ou não viés, embora muitos estimadores consistentes também sejam não viesados, como é o caso da média amostral.
