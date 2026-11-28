## Lógica proposicional

A lógica proposicional fornece ferramentas importantes para a construção e a verificação de argumentos matemáticos. Entre essas ferramentas, destaca-se o método de demonstração conhecido como prova por absurdo, que será resumido a seguir.

- Uma prova por absurdo supõe a negação da afirmação que se deseja demonstrar e, a partir dessa hipótese, desenvolve raciocínios até chegar a uma contradição.
- A negação de "para todo $x$, $P(x)$" é "existe $x$ tal que não $P(x)$".

A segunda regra é especialmente útil quando trabalhamos com provas por absurdo envolvendo afirmações quantificadas. Se a afirmação a ser provada tem a forma "para todo $x$, $P(x)$", então a suposição inicial da prova por absurdo será justamente sua negação, ou seja, "existe $x$ tal que não $P(x)$". Ao deduzir uma contradição a partir dessa suposição, concluímos que ela não pode ser verdadeira, o que estabelece a afirmação original. Assim, conhecer a forma correta de negar uma proposição quantificada é um passo essencial para aplicar o método do absurdo de maneira adequada, pois garante que a hipótese assumida seja realmente a negação daquilo que se pretende provar.

## Lógica proposicional

A implicação é uma das conectivas fundamentais da lógica proposicional, e compreender quando ela é verdadeira ou falsa é essencial para o raciocínio lógico.

- A implicação $p \rightarrow q$ só é falsa quando $p$ é verdadeira e $q$ é falsa.
- Em todos os demais casos, ou seja, quando $p$ é falsa (independentemente do valor de $q$) ou quando ambas são verdadeiras, a implicação é verdadeira.
- A recíproca de $p \rightarrow q$ é a proposição $q \rightarrow p$, obtida pela troca de posição entre antecedente e consequente.
- A recíproca $q \rightarrow p$ não é equivalente à implicação original $p \rightarrow q$.

O primeiro ponto merece atenção especial: muitos estudantes estranham o fato de uma implicação com antecedente falso ser verdadeira, mas a definição é clara — apenas a situação em que $p$ é verdadeira e $q$ é falsa torna $p \rightarrow q$ falsa. Já o segundo ponto é uma fonte comum de erros: como $q \rightarrow p$ não é equivalente a $p \rightarrow q$, não se pode substituir uma pela outra em argumentos. A verdade da implicação original não garante a verdade de sua recíproca, e é por isso que as duas proposições devem sempre ser tratadas como entidades distintas.

## Lógica proposicional

A lógica proposicional oferece ferramentas para transformar e comparar proposições compostas, preservando seus valores de verdade. Um ponto essencial é a relação entre uma condicional e sua contrapositiva. A contrapositiva de $p \rightarrow q$ é $\neg q \rightarrow \neg p$, e as duas são equivalentes. Isso significa que, sempre que uma delas for verdadeira, a outra também será, o que permite substituir uma pela outra em demonstrações. Outro recurso fundamental são as leis de De Morgan, que descrevem como a negação interage com os conectivos. Pelas leis de De Morgan, $\neg(p \wedge q)$ equivale a $\neg p \vee \neg q$. Em outras palavras, negar uma conjunção é o mesmo que afirmar a disjunção das negações.

- A contrapositiva de $p \rightarrow q$ é $\neg q \rightarrow \neg p$, e as duas são equivalentes.
- Pelas leis de De Morgan, $\neg(p \wedge q)$ equivale a $\neg p \vee \neg q$.

Esses dois resultados são amplamente utilizados na manipulação de proposições. A equivalência entre $p \rightarrow q$ e $\neg q \rightarrow \neg p$ facilita argumentos em que a forma contrapositiva é mais natural, enquanto a lei de De Morgan apresentada permite reescrever negações de conjunções em termos de disjunções, simplificando expressões lógicas.

## Lógica proposicional

A lógica proposicional fornece regras de inferência que permitem obter novas fórmulas a partir de fórmulas já conhecidas. A mais básica dessas regras é o modus ponens, que deduz $q$ a partir de $p$ e de $p \rightarrow q$. Ou seja, se sabemos que a proposição $p$ é verdadeira e que a implicação $p \rightarrow q$ também é verdadeira, então podemos concluir que $q$ é verdadeira. Podemos justificar essa regra verificando se a fórmula que expressa o argumento é sempre verdadeira. Considere a fórmula:

$$\bigl(p \wedge (p \rightarrow q)\bigr) \rightarrow q$$

Essa fórmula é uma tautologia, isto é, uma fórmula verdadeira para qualquer valoração de suas variáveis. De fato, não existe nenhuma atribuição de valores verdade a $p$ e $q$ que torne o antecedente verdadeiro e o consequente falso, pois quando $p$ e $p \rightarrow q$ são ambos verdadeiros, $q$ necessariamente o é. É justamente porque essa fórmula é uma tautologia que o modus ponens é um modo de inferência válido: a validade do argumento corresponde à tautologia da fórmula que o representa. Assim, sempre que as premissas $p$ e $p \rightarrow q$ forem verdadeiras, a conclusão $q$ será verdadeira em qualquer valoração, o que garante a correção do raciocínio.
