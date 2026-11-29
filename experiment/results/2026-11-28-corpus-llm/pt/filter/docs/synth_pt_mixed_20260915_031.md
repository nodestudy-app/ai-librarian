## Supremo

O conceito de cota superior é fundamental para o estudo do supremo. Uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. Em notação formal, dizemos que um número $M$ é uma cota superior de $A$ quando $a \le M$ para todo $a \in A$. Dessa forma, qualquer elemento pertencente ao conjunto $A$ não ultrapassa o valor dessa cota. A partir da noção de cota superior, podemos analisar o comportamento do supremo em operações entre conjuntos. Para conjuntos $A$ e $B$ não vazios e limitados superiormente, o supremo do conjunto das somas $a + b$ é a soma dos supremos de $A$ e de $B$. Indicando por $A + B$ o conjunto $\{a + b : a \in A, b \in B\}$, essa propriedade escreve-se como $\sup(A + B) = \sup A + \sup B$. Em outras palavras, ao somarmos cada elemento de $A$ com cada elemento de $B$, o supremo do novo conjunto obtido coincide exatamente com a soma de $\sup A$ e $\sup B$. Se $M_A$ é uma cota superior de $A$ e $M_B$ é uma cota superior de $B$, então $a \le M_A$ para todo $a \in A$ e $b \le M_B$ para todo $b \in B$, o que implica $a + b \le M_A + M_B$.

- Uma cota superior de $A$ é um número $M$ tal que $a \le M$ para todo $a \in A$.
- Para conjuntos $A$ e $B$ não vazios e limitados superiormente, vale $\sup(A + B) = \sup A + \sup B$.
- Para um conjunto $A$ não vazio e limitado inferiormente, tem-se $\inf A = -\sup(-A)$.

Além da soma de conjuntos, o supremo também se relaciona diretamente com o ínfimo por meio da troca de sinal dos elementos. Para um conjunto $A$ não vazio e limitado inferiormente, o ínfimo de $A$ é igual a menos o supremo do conjunto formado pelos opostos dos elementos de $A$. Denotando por $-A$ o conjunto $\{-a : a \in A\}$, essa relação expressa-se por $\inf A = -\sup(-A)$. Ou seja, para encontrar o ínfimo de $A$, basta considerar o conjunto dos opostos $-a$ para cada $a \in A$, tomar o seu supremo e inverter o sinal do resultado. Essas propriedades sintetizam as relações essenciais envolvendo cotas superiores, supremos e ínfimos.

## Supremo

Um conjunto tem no máximo um supremo. Essa unicidade garante que, quando o supremo de um conjunto existe, ele é determinado de maneira única. Se $s_1$ e $s_2$ são supremos de um mesmo conjunto, então ambos representam o mesmo elemento, isto é, $s_1 = s_2$. Assim, não há ambiguidade ao se referir ao supremo de um conjunto que o possua. No entanto, a existência do supremo não é garantida em qualquer conjunto numérico. Os racionais não têm a propriedade do supremo: existem subconjuntos de $\mathbb{Q}$ não vazios e limitados superiormente que não têm supremo em $\mathbb{Q}$. Em outras palavras, é possível encontrar um subconjunto $B \subset \mathbb{Q}$, com $B \neq \emptyset$ e limitado superiormente, para o qual não existe nenhum elemento em $\mathbb{Q}$ que seja o seu supremo. Essa limitação mostra que, mesmo sendo limitado superiormente e não vazio, um subconjunto de $\mathbb{Q}$ pode deixar de possuir supremo dentro de $\mathbb{Q}$. O ínfimo de $A$ é a maior das cotas inferiores de $A$, isto é, dos números menores ou iguais a todo elemento de $A$. Formalmente, um número $c$ é cota inferior de $A$ quando $c \leq a$ para todo $a \in A$. Dentre todas essas cotas inferiores, o ínfimo de $A$, denotado por $\inf A$, é exatamente a maior delas. A tabela a seguir organiza os três fatos apresentados sobre o supremo e o ínfimo.

| Conceito | Propriedade central | Expressão |
| :--- | :--- | :--- |
| Supremo | Um conjunto tem no máximo um supremo | Se $s_1$ e $s_2$ são supremos, $s_1 = s_2$ |
| Racionais ($\mathbb{Q}$) | Não têm a propriedade do supremo | Há $B \subset \mathbb{Q}$ não vazio e limitado superiormente sem supremo em $\mathbb{Q}$ |
| Ínfimo de $A$ | É a maior das cotas inferiores de $A$ | $c \leq a$ para todo $a \in A$, sendo $\inf A$ o maior desses $c$ |

Essas propriedades sintetizam a unicidade do supremo, a ausência da propriedade do supremo nos racionais e a caracterização do ínfimo como a maior cota inferior.

## Supremo

O conceito de supremo desempenha um papel central no estudo dos conjuntos numéricos e das sequências. O supremo de um conjunto $A$ é a menor das cotas superiores de $A$. Isso significa que, entre todas as cotas superiores de $A$, o supremo, denotado por $\sup A$, ocupa a menor posição possível. Assim, qualquer cota superior de $A$ é maior ou igual a $\sup A$. Entretanto, o supremo de um conjunto não precisa pertencer ao conjunto. Por exemplo, o intervalo aberto $(0, 1)$ tem supremo $1$. Nesse caso, embora $1$ seja a menor das cotas superiores de $(0, 1)$, o número $1$ não pertence ao intervalo $(0, 1)$. Portanto, um conjunto pode admitir supremo sem que esse valor faça parte de seus elementos. A relação entre o supremo e a convergência de sequências também se expressa diretamente por meio dessas ideias. Toda sequência crescente e limitada superiormente converge para o supremo do conjunto de seus termos. Se $(a_n)$ é uma sequência crescente e limitada superiormente, o conjunto de seus termos admite uma menor cota superior, e é exatamente para esse valor que $(a_n)$ converge. A tabela a seguir organiza os pontos principais sobre o supremo apresentados nesta seção.

| Aspecto | Descrição | Exemplo ou notação |
| :--- | :--- | :--- |
| Definição | Menor das cotas superiores de um conjunto $A$ | $\sup A$ |
| Pertinência | Não precisa pertencer ao conjunto | $\sup (0, 1) = 1$, com $1 \notin (0, 1)$ |
| Convergência | Limite de toda sequência crescente e limitada superiormente | $\lim a_n = \sup \{a_n\}$ |

Essas propriedades mostram como a menor das cotas superiores caracteriza tanto conjuntos quanto o comportamento limite de sequências crescentes e limitadas superiormente. Mesmo quando o supremo está fora do conjunto, como ocorre com o intervalo aberto $(0, 1)$ e seu supremo $1$, ele continua sendo o menor limitante superior e o valor de convergência associado.

## Supremo

Se $A$ é não vazio, está contido em $B$ e $B$ é limitado superiormente, então o supremo de $A$ é menor ou igual ao supremo de $B$. Em símbolos, para conjuntos $A$ e $B$ nessas condições, temos a desigualdade fundamental abaixo.

$$
A \neq \emptyset,\; A \subseteq B \implies \sup A \le \sup B
$$

Essa relação expressa a monotonicidade do supremo em relação à inclusão de conjuntos. Como todo elemento de $A$ pertence também a $B$, o conjunto $A$ herda a limitação superior de $B$, garantindo que $\sup A$ não ultrapasse $\sup B$. O limite superior de uma sequência limitada é o limite, quando $n$ cresce, do supremo dos termos de índice maior ou igual a $n$. Formalmente, escrevemos essa relação por meio da seguinte expressão.

$$
\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left( \sup_{k \ge n} x_k \right)
$$

À medida que $n$ aumenta, o conjunto dos termos de índice maior ou igual a $n$ fica contido no conjunto correspondente ao índice anterior. Pela propriedade de inclusão vista anteriormente, os supremos desses conjuntos não aumentam quando $n$ cresce. Assim, o limite superior captura o comportamento assintótico desses supremos sucessivos. Por fim, a propriedade arquimediana, consequência do axioma da completude, diz que o conjunto dos números naturais não é limitado superiormente em $\mathbb{R}$. Em outras palavras, não existe nenhum número real que seja maior ou igual a todos os elementos de $\mathbb{N}$. Dessa forma, o estudo do supremo articula tanto a comparação entre conjuntos e o comportamento de sequências limitadas quanto a própria ilimitação dos naturais em $\mathbb{R}$.
