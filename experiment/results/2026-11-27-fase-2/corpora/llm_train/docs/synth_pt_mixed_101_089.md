## Lógica proposicional

A lógica proposicional fornece a base sobre a qual construímos argumentos dedutivos rigorosos. Um dos métodos mais importantes de demonstração é a prova por absurdo, também chamada de redução ao absurdo. Nesse método, supomos que a afirmação que desejamos provar é falsa, ou seja, trabalhamos com a sua negação. A partir dessa hipótese, desenvolvemos uma cadeia de deduções válidas até chegar a uma contradição. Se a negação da afirmação leva a algo impossível, então a afirmação original deve ser verdadeira. Em símbolos, se da negação de $P$ derivamos uma contradição, escrevemos:

$$\neg P \Rightarrow (Q \land \neg Q)$$

e concluímos que $P$ é verdadeira. A contradição $Q \land \neg Q$ é impossível em lógica proposicional, pois uma proposição e sua negação não podem ser ambas verdadeiras. Assim, a prova por absurdo supõe a negação da afirmação e chega a uma contradição, o que valida a conclusão desejada.

## Lógica proposicional

A lógica proposicional fornece a base para raciocinar sobre enunciados matemáticos e suas relações lógicas. Um ponto central é a negação de quantificadores, que aparece com frequência em demonstrações e contraexemplos.

- A negação de "para todo $x$, $P(x)$" é "existe $x$ tal que não $P(x)$".
- Em símbolos, a negação de $\forall x\, P(x)$ é $\exists x\, \neg P(x)$.

Em outras palavras, para negar que uma propriedade vale universalmente, basta que exista um único elemento que a contradiz. Essa equivalência é essencial ao construir contraexemplos e ao manipular expressões quantificadas em provas.

## Lógica proposicional

Na lógica proposicional, toda condicional pode ser associada a outra sentença chamada contrapositiva. Dada uma condicional $p \rightarrow q$, sua contrapositiva é a condicional $\neg q \rightarrow \neg p$, em que o antecedente e o consequente originais são negados e trocados entre si. Um ponto fundamental é que essas duas sentenças são equivalentes, ou seja, $p \rightarrow q \equiv \neg q \rightarrow \neg p$. Isso significa que, sempre que a condicional original for verdadeira, sua contrapositiva também será verdadeira, e sempre que uma for falsa, a outra também será falsa. Essa equivalência é muito útil na prática, pois permite substituir uma condicional por sua contrapositiva sem alterar o valor lógico de uma argumentação. Assim, demonstrar $\neg q \rightarrow \neg p$ é exatamente o mesmo que demonstrar $p \rightarrow q$, o que muitas vezes simplifica o raciocínio.

## Lógica proposicional

Na lógica proposicional, uma fórmula é chamada de tautologia quando é verdadeira para qualquer valoração de suas variáveis. Isso significa que, não importa quais valores verdadeiros ou falsos sejam atribuídos às variáveis proposicionais, o resultado da fórmula será sempre verdadeiro. Para compreender melhor esse conceito, considere a condicional $p \rightarrow q$ e sua recíproca. A recíproca de $p \rightarrow q$ é obtida trocando-se o antecedente pelo consequente, ou seja,

$$q \rightarrow p.$$

Um ponto fundamental é que a recíproca $q \rightarrow p$ não é equivalente à implicação original $p \rightarrow q$. Em outras palavras, saber que $p \rightarrow q$ é verdadeiro não garante que $q \rightarrow p$ também seja verdadeiro, pois existem valorações das variáveis para as quais as duas fórmulas assumem valores de verdade distintos. Podemos verificar isso analisando a bicondicional que liga as duas fórmulas:

$$(p \rightarrow q) \leftrightarrow (q \rightarrow p).$$

Como essa expressão não é verdadeira para qualquer valoração de suas variáveis, ela não é uma tautologia, o que confirma que a implicação original e sua recíproca não são equivalentes. Assim, o conceito de tautologia fornece o critério pelo qual constatamos essa não equivalência.
