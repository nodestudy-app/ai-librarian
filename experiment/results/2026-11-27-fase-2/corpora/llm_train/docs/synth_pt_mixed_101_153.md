## Lógica proposicional

A lógica proposicional estuda as relações entre proposições e como elas podem ser transformadas de maneira equivalente. Neste contexto, dois pontos merecem destaque: a recíproca de uma implicação e as leis de De Morgan.

- A recíproca de uma implicação $p \rightarrow q$ é a implicação $q \rightarrow p$, obtida trocando-se as posições do antecedente e do consequente.
- A recíproca $q \rightarrow p$ não é equivalente à implicação original $p \rightarrow q$.
- Pela primeira lei de De Morgan, a negação de uma conjunção, $\neg(p \wedge q)$, equivale à disjunção das negações, $\neg p \vee \neg q$.

É importante não confundir uma implicação com sua recíproca: como $p \rightarrow q$ e $q \rightarrow p$ não são equivalentes, a verdade de uma não garante a verdade da outra. Já as leis de De Morgan fornecem equivalências legítimas, permitindo reescrever a negação de uma conjunção como uma disjunção de negações sem alterar o valor lógico da expressão. Assim, ao trabalhar com proposições compostas, é essencial distinguir transformações que preservam a equivalência, como as de De Morgan, de operações como a formação da recíproca, que resultam em uma proposição logicamente distinta da original.

## Lógica proposicional

A lógica proposicional e a lógica de predicados lidam com a negação de afirmações quantificadas, e é essencial saber como essa operação se comporta quando aplicada a um quantificador universal. A tabela a seguir organiza a afirmação central deste tópico.

| Afirmação original | Sua negação |
|---|---|
| Para todo $x$, $P(x)$ | Existe $x$ tal que não $P(x)$ |
| $\forall x,\; P(x)$ | $\exists x$ tal que $\neg P(x)$ |

Como a tabela mostra, negar que uma propriedade vale para todos os elementos leva à existência de algum elemento para o qual ela falha. Em símbolos, escrevemos $\neg \forall x,\; P(x) \equiv \exists x,\; \neg P(x)$. Observe que a negação troca o quantificador universal pelo existencial e aplica a negação à propriedade $P(x)$ em si. Essa equivalência é a ferramenta correta para refutar afirmações do tipo "para todo $x$, $P(x)$".

## Lógica proposicional

A lógica proposicional utiliza fórmulas construídas a partir de variáveis proposicionais e conectivos lógicos, e a valoração de uma fórmula consiste em atribuir valores verdadeiros ou falsos a suas variáveis para determinar o valor da fórmula como um todo. Dentro desse contexto, destaca-se o conceito de tautologia.

- Uma tautologia é uma fórmula verdadeira para qualquer valoração de suas variáveis.
- Isso significa que, quaisquer que sejam os valores atribuídos às variáveis proposicionais, o resultado da valoração da fórmula será sempre verdadeiro.

Em outras palavras, a verdade de uma tautologia não depende de como suas variáveis sejam valoradas: ela se mantém verdadeira em todas as linhas de sua tabela-verdade. Por essa razão, as tautologias são frequentemente associadas a formas de raciocínio que preservam a verdade, independentemente do conteúdo específico das proposições envolvidas. Reconhecer se uma dada fórmula é ou não uma tautologia é, portanto, uma tarefa central no estudo da lógica proposicional.

## Lógica proposicional

A lógica proposicional fornece as ferramentas básicas para raciocinar sobre afirmações que podem ser verdadeiras ou falsas. Neste texto, destacamos dois pontos centrais: o funcionamento da prova por absurdo e a condição de falsidade da implicação.

- Uma prova por absurdo supõe a negação da afirmação que se deseja demonstrar e, a partir dessa hipótese, chega a uma contradição.
- Uma implicação $p \rightarrow q$ só é falsa quando $p$ é verdadeira e $q$ é falsa.

A prova por absurdo é um método indireto: em vez de mostrar diretamente que a afirmação vale, admite-se que ela não vale e desenvolve-se o raciocínio até encontrar uma contradição. Como a contradição não pode ser aceita, conclui-se que a suposição inicial era impossível, o que estabelece a afirmação original. Já a implicação $p \rightarrow q$ merece atenção especial, pois seu comportamento é assimétrico. Ela é verdadeira em todos os casos, exceto um único: quando $p$ é verdadeira e $q$ é falsa. Em outras palavras, a única maneira de uma promessa do tipo "se $p$, então $q$" falhar é ter $p$ verdadeira e $q$ falsa ao mesmo tempo. Dominar esses dois pontos é essencial, pois eles aparecem constantemente na construção e na análise de argumentos matemáticos.
