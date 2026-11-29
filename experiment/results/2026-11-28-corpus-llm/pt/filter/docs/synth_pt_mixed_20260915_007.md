## Supremo

A noção de supremo desempenha um papel central no estudo dos números reais e permite estabelecer propriedades fundamentais dessa estrutura numérica. A propriedade arquimediana, consequência do axioma da completude, diz que o conjunto dos números naturais não é limitado superiormente em $\mathbb{R}$. Em outras palavras, para todo número real $x$, não ocorre que $n \leq x$ para todo $n \in \mathbb{N}$. Isso significa que nenhum elemento de $\mathbb{R}$ atua como cota superior para $\mathbb{N}$, pois a ausência de limitação superior decorre diretamente da completude dos reais. Outra propriedade importante relaciona os supremos de dois conjuntos quando um está contido no outro. Se $A$ é não vazio, está contido em $B$ e $B$ é limitado superiormente, então o supremo de $A$ é menor ou igual ao supremo de $B$. Em notação formal, se $A \neq \emptyset$, $A \subseteq B$ e $B$ é limitado superiormente, vale a desigualdade $\sup A \leq \sup B$. Como $A$ está contido em $B$ e $B$ possui cota superior, a mesma condição de limitação se aplica a $A$, garantindo que ambos tenham supremo e que o de $A$ não ultrapasse o de $B$. Por fim, cabe contrastar o comportamento dos números reais com o dos números racionais quanto à existência de supremo. Os racionais não têm a propriedade do supremo: existem subconjuntos de $\mathbb{Q}$ não vazios e limitados superiormente que não têm supremo em $\mathbb{Q}$. Ou seja, é possível tomar um conjunto $C \subseteq \mathbb{Q}$ com $C \neq \emptyset$ e limitado superiormente sem que exista $\sup C$ pertencente a $\mathbb{Q}$.

| Propriedade ou resultado | Condições | Conclusão |
| :--- | :--- | :--- |
| Propriedade arquimediana | Axioma da completude em $\mathbb{R}$ | $\mathbb{N}$ não é limitado superiormente em $\mathbb{R}$ |
| Monotonicidade do supremo | $A \neq \emptyset$, $A \subseteq B$ e $B$ limitado superiormente | $\sup A \leq \sup B$ |
| Ausência da propriedade do supremo em $\mathbb{Q}$ | Subconjunto não vazio de $\mathbb{Q}$ limitado superiormente | Pode não existir supremo em $\mathbb{Q}$ |

Esses três resultados sintetizam aspectos essenciais do supremo, articulando a completude de $\mathbb{R}$, a comparação entre conjuntos e a distinção em relação a $\mathbb{Q}$.

## Supremo

Ao trabalhar com conjuntos numéricos, uma propriedade importante relaciona o supremo à operação de adição entre seus elementos. Se $A$ e $B$ são conjuntos não vazios e limitados superiormente, o conjunto formado por todas as somas $a + b$, com $a \in A$ e $b \in B$, também possui um supremo bem determinado. Especificamente, o supremo do conjunto das somas $a + b$ é igual à soma do supremo de $A$ com o supremo de $B$. Em notação formal, se designarmos por $A + B$ o conjunto $\{a + b : a \in A, b \in B\}$, temos que $\sup(A + B) = \sup A + \sup B$. Dessa forma, o valor que limita superiormente de modo ótimo todas as somas possíveis coincide exatamente com a adição dos respectivos supremos individuais de $A$ e de $B$. Por definição, o ínfimo de um conjunto $A$ é a maior das cotas inferiores de $A$. Isso significa que, entre todos os números que são menores ou iguais a todo elemento pertencente a $A$, o ínfimo é o maior deles. Assim, um número $m$ atua como cota inferior de $A$ quando $m \le a$ para todo $a \in A$, e o ínfimo de $A$, denotado por $\inf A$, é precisamente o maior desses números $m$. Essa caracterização estabelece o ínfimo como o limite inferior mais ajustado possível para os elementos do conjunto $A$. Existe uma relação direta que permite expressar o ínfimo de um conjunto em termos de um supremo. Para um conjunto $A$ não vazio e limitado inferiormente, o ínfimo de $A$ é igual a menos o supremo do conjunto formado pelos opostos dos elementos de $A$. Em símbolos, considerando o conjunto $-A = \{-a : a \in A\}$, essa igualdade é escrita como $\inf A = -\sup(-A)$. Como cada elemento $a \in A$ corresponde ao seu oposto $-a \in -A$, a maior das cotas inferiores de $A$ coincide com o oposto do supremo de $-A$. Portanto, o cálculo do ínfimo de um conjunto limitado inferiormente reduz-se à determinação do supremo do conjunto dos seus opostos, seguido da troca de sinal.

## Supremo

O estudo do supremo desempenha um papel central na compreensão do comportamento de sequências e conjuntos limitados. O limite superior de uma sequência limitada é o limite, quando $n$ cresce, do supremo dos termos de índice maior ou igual a $n$. Em notação formal, para uma sequência limitada $(a_n)$, esse limite superior é expresso pela relação a seguir.

$$
\limsup_{n \to \infty} a_n = \lim_{n \to \infty} \sup_{k \ge n} a_k
$$

Para cada índice $n$, toma-se o supremo apenas dos termos $a_k$ cujo índice $k$ é maior ou igual a $n$. À medida que $n$ cresce, acompanha-se a evolução desse supremo até o seu valor limite. A noção de supremo também determina diretamente a convergência de certas sequências. Toda sequência crescente e limitada superiormente converge para o supremo do conjunto de seus termos. Assim, se $(b_n)$ é uma sequência crescente e limitada superiormente, o seu limite coincide com o supremo do conjunto formado por seus elementos.

$$
\lim_{n \to \infty} b_n = \sup \{ b_n \}
$$

Esse resultado mostra que o valor limite da sequência é exatamente o supremo do conjunto de todos os seus termos. Além da análise de sequências, é importante observar quando o supremo integra o próprio conjunto considerado. Quando o supremo de um conjunto pertence a ele, o supremo é o máximo do conjunto. Formalmente, para um conjunto $A$, a condição de pertinência $\sup A \in A$ implica diretamente a igualdade $\sup A = \max A$.

## Supremo

Uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. Em termos formais, um número $M$ é uma cota superior de $A$ quando, para todo elemento $x \in A$, vale a desigualdade $x \leq M$. Isso significa que nenhum elemento pertencente ao conjunto $A$ pode superar $M$. Qualquer número que satisfaça essa condição para todos os elementos de $A$ é uma cota superior desse conjunto. A partir da noção de cota superior, define-se o supremo de um conjunto. O supremo de $A$ é a menor das cotas superiores de $A$. Em outras palavras, um número $s$ é o supremo de $A$ se $s$ é uma cota superior de $A$ e se $s \leq M$ para toda cota superior $M$ de $A$. Portanto, entre todas as cotas superiores de $A$, o supremo ocupa a posição mínima. Ele é o menor número que ainda é maior ou igual a todo elemento de $A$. Essa condição de ser a menor das cotas superiores garante a unicidade desse número. Um conjunto tem no máximo um supremo. De fato, suponha que $s_1$ e $s_2$ sejam ambos supremos de um mesmo conjunto $A$. Como $s_1$ é a menor das cotas superiores de $A$ e $s_2$ é uma cota superior de $A$, segue que $s_1 \leq s_2$. Da mesma forma, como $s_2$ é a menor das cotas superiores de $A$ e $s_1$ é uma cota superior de $A$, conclui-se que $s_2 \leq s_1$. Logo, $s_1 = s_2$, o que mostra que um conjunto não pode ter mais de um supremo.
