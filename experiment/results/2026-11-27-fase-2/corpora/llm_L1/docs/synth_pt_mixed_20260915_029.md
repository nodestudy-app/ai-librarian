## Lógica proposicional

A lógica proposicional fornece ferramentas importantes para raciocinar sobre afirmações e suas relações. Neste texto, reunimos três resultados fundamentais que o estudante deve dominar: a relação entre uma implicação e sua recíproca, as leis de De Morgan e o método de prova por absurdo. A tabela a seguir organiza esses três conteúdos centrais.

| Conteúdo | Enunciado | Observação |
| --- | --- | --- |
| Recíproca de uma implicação | A recíproca de $p \rightarrow q$ é $q \rightarrow p$ | A recíproca não é equivalente à implicação original |
| Leis de De Morgan | $\neg(p \land q)$ equivale a $\neg p \lor \neg q$ | Trata-se de uma equivalência lógica |
| Prova por absurdo | Supõe-se a negação da afirmação e chega-se a uma contradição | Método de demonstração |

Comecemos pela recíproca. Dada uma implicação da forma $p \rightarrow q$, sua recíproca é obtida trocando as posições do antecedente e do consequente, resultando em $q \rightarrow p$. É essencial destacar que a recíproca não é equivalente à implicação original, ou seja, o fato de $p \rightarrow q$ ser verdadeira não garante que $q \rightarrow p$ também o seja. Em seguida, temos as leis de De Morgan, que descrevem como a negação interage com os conectivos. Segundo essas leis, a negação da conjunção $\neg(p \land q)$ equivale à disjunção das negações, isto é, $\neg p \lor \neg q$. Essa equivalência permite transformar expressões lógicas em formas alternativas mais convenientes para a análise. Por fim, a prova por absurdo é uma estratégia de demonstração em que se supõe a negação da afirmação que se deseja provar. A partir dessa suposição, desenvolve-se o raciocínio até chegar a uma contradição. Como a contradição não pode ser verdadeira, conclui-se que a suposição era impossível, o que estabelece a afirmação original. Esses três conteúdos se complementam no estudo da lógica e das demonstrações matemáticas.

## Lógica proposicional

A lógica proposicional e de predicados exige cuidado ao negar afirmações quantificadas. Quando trabalhamos com quantificadores, a negação de uma sentença universal segue um padrão preciso, que pode ser organizado na tabela a seguir.

| Sentença original | Sentença negada |
| --- | --- |
| Para todo $x$, $P(x)$ | Existe $x$ tal que não $P(x)$ |
| $\forall x,\; P(x)$ | $\exists x,\; \neg P(x)$ |

A leitura da tabela mostra que, para negar que uma propriedade $P(x)$ vale para todos os $x$, basta afirmar que existe algum $x$ para o qual $P(x)$ falha. Em símbolos, isso corresponde à equivalência $\neg(\forall x,\; P(x)) \Leftrightarrow \exists x,\; \neg P(x)$, em que o quantificador universal se transforma em existencial e a negação passa a atuar sobre a própria propriedade.

## Lógica proposicional

A lógica proposicional estuda fórmulas construídas a partir de variáveis proposicionais, como $p$ e $q$, e conectivos lógicos. Um dos conectivos mais importantes é a implicação, denotada por $p \rightarrow q$, que se lê "se $p$, então $q$". Dada uma implicação $p \rightarrow q$, podemos formar sua contrapositiva, que é a fórmula $\neg q \rightarrow \neg p$. Um argumento simples mostra por que as duas são equivalentes: suponha que $p \rightarrow q$ seja verdadeira e que $\neg q$ também seja verdadeira. Se $p$ fosse verdadeira, então $q$ teria de ser verdadeira, o que contradiz $\neg q$; logo, $p$ deve ser falsa, ou seja, $\neg p$ é verdadeira. O raciocínio inverso é análogo, e portanto vale a equivalência

$$p \rightarrow q \equiv \neg q \rightarrow \neg p.$$

Essa equivalência é muito útil, pois permite substituir uma implicação por sua contrapositiva sem alterar o valor lógico da fórmula. Outro resultado central é a regra de inferência conhecida como modus ponens. Ela permite deduzir a conclusão $q$ a partir das premissas $p$ e $p \rightarrow q$. Em símbolos, o esquema do modus ponens é

$$\frac{p \quad p \rightarrow q}{q}.$$

A justificativa é direta: se a implicação $p \rightarrow q$ é verdadeira e a hipótese $p$ também é verdadeira, então a conclusão $q$ não pode ser falsa, pois isso tornaria a implicação falsa. Para avaliar fórmulas, atribuímos valores lógicos às suas variáveis por meio de uma valoração. Uma tautologia é uma fórmula verdadeira para qualquer valoração de suas variáveis, ou seja, sua coluna de valores lógicos contém apenas o valor verdadeiro, independentemente de como as variáveis sejam valoradas.

## Lógica proposicional

A lógica proposicional estuda proposições, que são sentenças que podem ser classificadas como verdadeiras ou falsas, e as relações lógicas que podem ser estabelecidas entre elas. Entre essas relações, destaca-se a implicação, representada por $p \rightarrow q$, que se lê "se $p$, então $q$". O valor lógico dessa relação depende dos valores das proposições $p$ e $q$ que a compõem. Uma implicação $p \rightarrow q$ só é falsa quando $p$ é verdadeira e $q$ é falsa. Em todas as demais combinações de valores lógicos, a implicação é verdadeira. Esse critério é fundamental para a análise de argumentos, pois permite identificar com precisão em que situação uma condicional deixa de ser válida. Assim, ao avaliar uma implicação, basta verificar se a hipótese $p$ é verdadeira e a conclusão $q$ é falsa: se isso ocorrer, a implicação é falsa; caso contrário, ela é verdadeira.
