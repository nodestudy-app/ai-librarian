## Lógica proposicional

A lógica proposicional fornece ferramentas para transformar e manipular afirmações de modo rigoroso. Duas dessas ferramentas são as leis de De Morgan e o método de prova por absurdo, que se conectam naturalmente quando trabalhamos com negações de afirmações compostas. Pelas leis de De Morgan, a negação de uma conjunção pode ser reescrita como a disjunção das negações. Em símbolos, temos

$$\neg(p \land q) \equiv \neg p \lor \neg q.$$

Essa equivalência é muito útil quando precisamos negar uma afirmação do tipo "p e q", pois ela mostra que basta que pelo menos uma das partes falhe. Já uma prova por absurdo consiste em supor a negação da afirmação que se deseja demonstrar e, a partir dessa hipótese, chegar a uma contradição. Quando a contradição aparece, concluímos que a suposição era impossível e, portanto, a afirmação original é verdadeira. As duas ideias se combinam com frequência: ao iniciar uma prova por absurdo, muitas vezes precisamos negar uma hipótese composta, e é exatamente aí que a equivalência de De Morgan entra, permitindo reescrever corretamente a negação antes de prosseguir com o argumento.

## Lógica proposicional

Na lógica proposicional, é fundamental distinguir fórmulas cujo valor lógico depende das variáveis daquelas que são sempre verdadeiras. Uma tautologia é uma fórmula verdadeira para qualquer valoração de suas variáveis, ou seja, independentemente dos valores atribuídos, o resultado da fórmula é sempre verdadeiro. Esse conceito está diretamente ligado à noção de equivalência entre fórmulas, pois duas fórmulas são equivalentes quando a bicondicional que as une é uma tautologia. Um exemplo clássico envolve a condicional e sua contrapositiva, como organizado na tabela a seguir.

| Fórmula | Expressão | Relação entre elas |
|---|---|---|
| Condicional | $p \rightarrow q$ | Equivalente à contrapositiva |
| Contrapositiva | $\neg q \rightarrow \neg p$ | Equivalente à condicional |

A contrapositiva de $p \rightarrow q$ é $\neg q \rightarrow \neg p$, e as duas são equivalentes. Isso significa que, para qualquer valoração das variáveis $p$ e $q$, as duas fórmulas assumem sempre o mesmo valor lógico, de modo que a bicondicional $\left(p \rightarrow q\right) \leftrightarrow \left(\neg q \rightarrow \neg p\right)$ é uma tautologia. Assim, sempre que uma condicional for verdadeira, sua contrapositiva também será, e sempre que uma for falsa, a outra também será.

## Lógica proposicional

A lógica proposicional fornece regras de inferência que permitem obter conclusões válidas a partir de premissas conhecidas. Entre essas regras, uma das mais importantes é o *modus ponens*, que deduz $q$ a partir de $p$ e de $p \rightarrow q$.

- O *modus ponens* recebe como premissas uma proposição $p$ e a implicação $p \rightarrow q$, e conclui $q$.
- A validade dessa regra está ligada ao comportamento da implicação, que só é falsa quando $p$ é verdadeira e $q$ é falsa.

De fato, se $p$ e $p \rightarrow q$ são ambas verdadeiras, a única situação em que a implicação seria falsa — a de $p$ verdadeira e $q$ falsa — fica descartada. Logo, $q$ não pode ser falsa, e a conclusão $q$ se impõe necessariamente. Assim, o *modus ponens* expressa o raciocínio elementar de que, quando uma afirmação vale e ela implica uma consequência, essa consequência também vale. A restrição de que a implicação $p \rightarrow q$ só é falsa quando $p$ é verdadeira e $q$ é falsa é justamente o que garante que, conhecidos $p$ e $p \rightarrow q$ como verdadeiros, a dedução de $q$ pelo *modus ponens* é sempre correta.

## Lógica proposicional

Na lógica proposicional, dada uma implicação da forma $p \rightarrow q$, é possível construir sua recíproca, que é a proposição $q \rightarrow p$. A recíproca troca as posições do antecedente e do consequente, mas isso não preserva o valor lógico da proposição original. De fato, a recíproca $q \rightarrow p$ não é equivalente à implicação original $p \rightarrow q$, ou seja, há casos em que uma é verdadeira e a outra é falsa. Esse cuidado é importante, por exemplo, quando se deseja demonstrar uma implicação: provar a recíproca não substitui a demonstração da proposição original. A lógica quantificada também exige atenção com as negações. Considere uma proposição do tipo "para todo $x$, $P(x)$", que afirma que a propriedade $P$ vale para todos os elementos do universo em questão. A negação dessa proposição é "existe $x$ tal que não $P(x)$", ou seja, para negar uma afirmação universal basta exibir um contraexemplo. Em símbolos, temos que a negação de $\forall x\, P(x)$ é $\exists x\, \neg P(x)$. Assim, tanto no estudo das implicações quanto no das quantificadores, a manipulação correta de recíprocas e negações é essencial para raciocinar com rigor.
