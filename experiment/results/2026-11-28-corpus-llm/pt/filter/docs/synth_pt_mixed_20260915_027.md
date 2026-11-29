## Supremo

Um conjunto tem no máximo um supremo. Ou seja, se um conjunto $A$ possui um supremo, esse valor é único e pode ser denotado por $\sup A$. Caso dois números representem o supremo de $A$, eles devem coincidir.

$$
s_1 = \sup A \quad \text{e} \quad s_2 = \sup A \implies s_1 = s_2
$$

Essa unicidade garante que a notação $\sup A$ designa um único número sempre que o supremo existe. Considere agora dois conjuntos $A$ e $B$ tais que $A$ é não vazio, $A \subset B$ e $B$ é limitado superiormente. Nessas condições, o supremo de $A$ é menor ou igual ao supremo de $B$. Em termos formais, a relação entre os dois supremos escreve-se como uma desigualdade.

$$
A \neq \emptyset, \; A \subset B \text{ e } B \text{ limitado superiormente} \implies \sup A \le \sup B
$$

Dessa forma, ao passar de um conjunto $A$ para um conjunto $B$ que o contém e é limitado superiormente, o supremo não diminui. A inclusão $A \subset B$ preserva a ordem entre $\sup A$ e $\sup B$. De modo análogo ao estudo das cotas, o ínfimo de $A$ é a maior das cotas inferiores de $A$, isto é, dos números menores ou iguais a todo elemento de $A$. Um número $c$ é uma cota inferior de $A$ quando $c \le x$ para todo $x \in A$. Entre todos os números $c$ que satisfazem essa condição, o ínfimo de $A$, denotado por $\inf A$, é o maior deles.

$$
\inf A = \max \{ c : c \le x \text{ para todo } x \in A \}
$$

Assim, qualquer cota inferior de $A$ é menor ou igual a $\inf A$, enquanto $\inf A$ permanece menor ou igual a todo elemento de $A$.

## Supremo

O estudo do supremo desempenha um papel central na análise matemática. A seguir, reunimos três propriedades fundamentais que caracterizam esse comportamento.

- O supremo de um conjunto não precisa pertencer ao próprio conjunto, como mostra o intervalo aberto $(0, 1)$, cujo supremo é $1$.
- O limite superior de uma sequência limitada corresponde ao limite, quando $n$ cresce, do supremo dos termos com índice maior ou igual a $n$.
- Dados dois conjuntos $A$ e $B$ não vazios e limitados superiormente, o supremo do conjunto formado pelas somas $a + b$ coincide com a soma do supremo de $A$ com o supremo de $B$.

Em primeiro lugar, convém destacar que o supremo não é necessariamente um elemento do conjunto considerado. No caso do intervalo aberto $(0, 1)$, temos $\sup (0, 1) = 1$, embora o número $1$ não faça parte desse intervalo. Isso mostra que o supremo pode estar fora do conjunto que ele limita. Em segundo lugar, a noção de supremo também aparece na definição do limite superior de uma sequência limitada $(x_n)$. Para cada índice $n$, toma-se o supremo dos termos $x_k$ tais que $k \ge n$, isto é, $\sup_{k \ge n} x_k$. Quando $n$ cresce, o limite desse supremo fornece exatamente o limite superior da sequência, expresso por $\limsup x_n = \lim_{n \to \infty} \sup_{k \ge n} x_k$. Por fim, o supremo preserva a operação de soma entre conjuntos não vazios e limitados superiormente. Se $A$ e $B$ satisfazem essas condições, então o conjunto $A + B = \{a + b : a \in A, b \in B\}$ tem supremo dado por $\sup(A + B) = \sup A + \sup B$. Dessa forma, calcular o supremo das somas equivale a somar os supremos individuais de $A$ e de $B$. Essas três ideias sintetizam o comportamento essencial do supremo em diferentes contextos.

## Supremo

O estudo do supremo apoia-se diretamente na noção de cota superior de um conjunto. Uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. Em termos formais, um número $M$ é cota superior de $A$ quando $x \le M$ para todo $x \in A$. Dessa forma, qualquer elemento pertencente a $A$ não ultrapassa o valor de $M$. A partir das cotas superiores de $A$, define-se o supremo desse conjunto. O supremo de $A$ é a menor das cotas superiores de $A$. Indica-se esse valor por $\sup A$, que é simultaneamente uma cota superior de $A$ e menor ou igual a qualquer outra cota superior do conjunto. Assim, se $M$ é uma cota superior de $A$, tem-se $\sup A \le M$. Os pontos principais dessa relação podem ser reunidos a seguir.

- Uma cota superior de um conjunto $A$ é um número $M$ tal que $x \le M$ para todo $x \in A$.
- O supremo de $A$, denotado por $\sup A$, é a menor das cotas superiores de $A$.
- Para um conjunto $A$ não vazio e limitado inferiormente, o ínfimo de $A$ é igual a menos o supremo do conjunto formado pelos opostos dos elementos de $A$.

Essa última relação conecta diretamente o ínfimo ao supremo por meio da troca de sinal dos elementos. Para um conjunto $A$ não vazio e limitado inferiormente, o ínfimo de $A$ é igual a menos o supremo do conjunto formado pelos opostos dos elementos de $A$. Se denotarmos por $-A$ o conjunto dos opostos $-x$ para cada $x \in A$, essa igualdade escreve-se como $\inf A = -\sup(-A)$. Com isso, a determinação do ínfimo de $A$ reduz-se ao cálculo do supremo de $-A$ seguido da mudança de sinal.

## Supremo

O comportamento de sequências monótonas está diretamente ligado à existência de cotas superiores e ao conceito de supremo. Toda sequência crescente e limitada superiormente converge para o supremo do conjunto de seus termos. Em termos formais, se $(a_n)$ é uma sequência crescente e limitada superiormente, então existe $L = \sup\{a_n : n \in \mathbb{N}\}$ tal que

$$
\lim_{n \to \infty} a_n = \sup\{a_n : n \in \mathbb{N}\}.
$$

Isso significa que, à medida que o índice $n$ cresce, os termos $a_n$ aproximam-se arbitrariamente do menor limitante superior do conjunto formado por eles. Assim, a limitação superior garante não apenas que a sequência não cresce indefinidamente, mas também que seu limite coincide exatamente com esse supremo. No entanto, a existência do supremo não é garantida em qualquer conjunto numérico. Os racionais não têm a propriedade do supremo: existem subconjuntos de $\mathbb{Q}$ não vazios e limitados superiormente que não têm supremo em $\mathbb{Q}$. Ou seja, é possível tomar um subconjunto $A \subset \mathbb{Q}$, com $A \neq \emptyset$ e limitado superiormente, para o qual não existe elemento em $\mathbb{Q}$ que seja o seu menor limitante superior. A propriedade arquimediana, consequência do axioma da completude, diz que o conjunto dos números naturais não é limitado superiormente em $\mathbb{R}$. Formalmente, para qualquer número real $x \in \mathbb{R}$, existe um número natural $n \in \mathbb{N}$ tal que

$$
n > x.
$$
