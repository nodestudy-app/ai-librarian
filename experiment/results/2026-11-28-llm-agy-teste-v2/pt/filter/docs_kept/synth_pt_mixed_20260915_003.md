## Supremo

Sejam $A$ e $B$ dois conjuntos não vazios e limitados superiormente em $\mathbb{R}$. Para conjuntos $A$ e $B$ não vazios e limitados superiormente, o supremo do conjunto das somas $a + b$ é a soma dos supremos de $A$ e de $B$. Se denotarmos por $A + B$ o conjunto formado por todas as somas $a + b$ com $a \in A$ e $b \in B$, essa propriedade escreve-se formalmente como uma igualdade entre supremos.

$$
\sup(A + B) = \sup A + \sup B
$$

Como $\sup A$ limita superiormente $A$ e $\sup B$ limita superiormente $B$, tem-se $a \le \sup A$ para todo $a \in A$ e $b \le \sup B$ para todo $b \in B$. Somando essas duas desigualdades, obtemos $a + b \le \sup A + \sup B$ para quaisquer $a \in A$ e $b \in B$, o que mostra que $\sup A + \sup B$ limita superiormente o conjunto $A + B$. Por outro lado, como $A + B$ é não vazio e limitado superiormente, seu supremo existe e satisfaz $\sup(A + B) \le \sup A + \sup B$. A igualdade garante que nenhum número menor que $\sup A + \sup B$ pode limitar superiormente $A + B$, encerrando a relação entre a soma dos conjuntos e a soma de seus supremos. O conceito de supremo também se aplica ao comportamento de sequências crescentes e limitadas superiormente. Toda sequência crescente e limitada superiormente converge para o supremo do conjunto de seus termos. Seja $(x_n)$ uma sequência crescente e limitada superiormente, e seja $S$ o conjunto formado por todos os seus termos. Como $S$ é não vazio e limitado superiormente, existe o seu supremo $\sup S$, e a convergência da sequência expressa-se pelo limite abaixo.

$$
\lim x_n = \sup S
$$

Assim, à medida que os termos avançam em ordem crescente sem ultrapassar uma cota superior, eles se aproximam indefinidamente do menor limite superior possível para o conjunto $S$. Essa propriedade conecta a noção de ordem do supremo com a noção analítica de convergência de sequências. Além de caracterizar limites de sequências crescentes, o supremo fundamenta propriedades estruturais dos números reais. A propriedade arquimediana, consequência do axioma da completude, diz que o conjunto dos números naturais não é limitado superiormente em $\mathbb{R}$. Em termos equivalentes, não existe nenhum número real $M$ que seja maior ou igual a todos os elementos do conjunto $\mathbb{N}$.

$$
\text{Para todo } M \in \mathbb{R}, \text{ existe } n \in \mathbb{N} \text{ tal que } n > M.
$$

Dessa forma, a propriedade arquimediana assegura que os números naturais crescem sem limite superior dentro da reta real.

## Supremo

O conceito de supremo é fundamental para a análise matemática. Por definição, o supremo de um conjunto $A$, denotado por $\sup A$, é a menor das cotas superiores de $A$. Isso significa que, entre todos os números que são maiores ou iguais a qualquer elemento de $A$, o supremo é o menor deles. Em outras palavras, $\sup A$ é uma cota superior de $A$ que não supera nenhuma outra cota superior desse conjunto. O axioma da completude afirma que todo conjunto não vazio e limitado superiormente possui supremo em $\mathbb{R}$. Assim, se $A \subset \mathbb{R}$ é não vazio e admite ao menos uma cota superior, então existe um número real $s = \sup A$ que é a menor de suas cotas superiores. A noção de supremo também é usada para definir o limite superior de uma sequência limitada. O limite superior de uma sequência limitada $(x_n)$ é o limite, quando $n$ cresce, do supremo dos termos de índice maior ou igual a $n$. Formalmente, escrevemos $\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left(\sup_{k \ge n} x_k\right)$. Para cada $n$, o conjunto dos termos $\{x_k : k \ge n\}$ é não vazio e limitado superiormente, pois a sequência é limitada, o que garante que $\sup_{k \ge n} x_k$ existe em $\mathbb{R}$ pelo axioma da completude. Ao fazer $n$ crescer, acompanhamos o limite desses supremos sucessivos.

| Conceito | Caracterização | Notação |
| :--- | :--- | :--- |
| Supremo de $A$ | Menor das cotas superiores de $A$ | $\sup A$ |
| Axioma da completude | Todo conjunto não vazio e limitado superiormente possui supremo em $\mathbb{R}$ | $\sup A \in \mathbb{R}$ |
| Limite superior de $(x_n)$ | Limite, quando $n$ cresce, do supremo dos termos de índice $k \ge n$ | $\lim_{n \to \infty} \left(\sup_{k \ge n} x_k\right)$ |

Essa organização resume como a menor cota superior se articula com a completude de $\mathbb{R}$ e com o limite superior de uma sequência limitada.

## Supremo

O estudo do supremo permite compreender propriedades fundamentais dos conjuntos numéricos limitados. Para um conjunto $A$ não vazio e limitado inferiormente, o ínfimo de $A$ é igual a menos o supremo do conjunto formado pelos opostos dos elementos de $A$. Em notação formal, se $-A = \{-x : x \in A\}$, então $\inf A = -\sup(-A)$. Essa relação mostra que o ínfimo de um conjunto limitado inferiormente pode ser obtido diretamente a partir do supremo do conjunto dos seus opostos. Dessa forma, a análise do ínfimo reduz-se ao cálculo do supremo após a troca de sinal de todos os elementos de $A$. Além dessa relação com o ínfimo, é importante observar a posição do supremo em relação ao próprio conjunto. O supremo de um conjunto não precisa pertencer ao conjunto; o intervalo aberto $(0, 1)$ tem supremo $1$. Embora $1$ seja o supremo de $(0, 1)$, esse número não faz parte do intervalo aberto. Portanto, um conjunto pode admitir supremo sem que esse valor seja um de seus elementos. Outra propriedade essencial trata da comparação entre dois conjuntos relacionados por inclusão. Se $A$ é não vazio, está contido em $B$ e $B$ é limitado superiormente, então o supremo de $A$ é menor ou igual ao supremo de $B$. Simbolicamente, dados $A \neq \emptyset$, $A \subseteq B$ e $B$ limitado superiormente, vale $\sup A \leq \sup B$. Isso significa que a inclusão de conjuntos preserva a ordem entre os respectivos supremos, mantendo o supremo do subconjunto $A$ menor ou igual ao do conjunto $B$.

| Propriedade | Condições sobre os conjuntos | Relação resultante |
| :--- | :--- | :--- |
| Relação entre ínfimo e supremo | $A \neq \emptyset$ e $A$ limitado inferiormente | $\inf A = -\sup(-A)$ |
| Pertinência do supremo | Intervalo aberto $(0, 1)$ | $\sup(0, 1) = 1 \notin (0, 1)$ |
| Monotonicidade por inclusão | $A \neq \emptyset$, $A \subseteq B$ e $B$ limitado superiormente | $\sup A \leq \sup B$ |

As três propriedades reunidas na tabela sintetizam o comportamento do supremo quanto à inversão de sinal, à pertinência e à inclusão de conjuntos.

## Supremo

Uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. Em termos formais, dizemos que um número $M$ é uma cota superior de $A$ quando $M \ge x$ para todo $x \in A$. Isso significa que nenhum elemento pertencente ao conjunto $A$ pode superar o valor de $M$. Assim, qualquer número que seja maior ou igual a todos os elementos de $A$ desempenha o papel de cota superior desse conjunto. Ao estudar o supremo de um conjunto, é importante observar a sua unicidade. Um conjunto tem no máximo um supremo. Dessa forma, se um conjunto possui um supremo, esse valor é único e não pode haver dois supremos distintos para o mesmo conjunto. Em outras palavras, a quantidade de supremos que um conjunto pode ter é zero ou um, nunca mais do que isso. De modo análogo ao estudo das cotas superiores, podemos considerar as cotas inferiores de um conjunto $A$. O ínfimo de $A$ é a maior das cotas inferiores de $A$, isto é, dos números menores ou iguais a todo elemento de $A$. Formalmente, um número $m$ é uma cota inferior de $A$ se $m \le x$ para todo $x \in A$. Entre todas as cotas inferiores possíveis para o conjunto $A$, o ínfimo é justamente aquela que assume o maior valor. Portanto, se $L$ é o ínfimo de $A$, então $L$ é maior ou igual a qualquer outra cota inferior $m$ de $A$, além de satisfazer $L \le x$ para todo $x \in A$.

| Conceito | Definição ou propriedade | Condição formal |
| :--- | :--- | :--- |
| Cota superior de $A$ | Número maior ou igual a todo elemento de $A$ | $M \ge x$ para todo $x \in A$ |
| Cota inferior de $A$ | Número menor ou igual a todo elemento de $A$ | $m \le x$ para todo $x \in A$ |
| Ínfimo de $A$ | Maior das cotas inferiores de $A$ | $L \le x$ para todo $x \in A$ e $L \ge m$ |
| Supremo de $A$ | Um conjunto tem no máximo um supremo | Unicidade do supremo |

A tabela acima reúne os conceitos apresentados e suas respectivas condições. Com base nesses três pontos, estabelecemos o significado de cota superior, a definição de ínfimo a partir das cotas inferiores e a unicidade do supremo de um conjunto.
