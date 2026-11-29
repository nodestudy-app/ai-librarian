## Oferta e demanda

A oferta e a demanda são as forças fundamentais que determinam o preço e a quantidade de equilíbrio em um mercado. A curva de demanda relaciona o preço de um bem à quantidade que os consumidores desejam comprar, e seu comportamento é regido pela lei da demanda. A lei da demanda estabelece que, tudo o mais constante, a quantidade demandada cai quando o preço sobe. Em termos matemáticos, isso significa que a derivada da quantidade demandada em relação ao preço é negativa, isto é, $\frac{\partial Q_d}{\partial P} < 0$. Essa relação inversa reflete o comportamento típico dos consumidores, que reduzem o consumo de um bem quando ele se torna mais caro. O equilíbrio de mercado ocorre no ponto em que a quantidade demandada iguala a quantidade ofertada, ou seja, $Q_d(P^*) = Q_s(P^*)$, onde $P^*$ é o preço de equilíbrio. A partir desse conceito, é possível analisar os efeitos de intervenções governamentais nos preços. Quando o governo impõe um preço máximo fixado abaixo do equilíbrio, gera-se escassez. Isso acontece porque, a esse preço mais baixo, a quantidade demandada supera a quantidade ofertada, e o mercado não consegue mais se limpar, deixando parte da demanda sem atendimento.

## Lógica proposicional

A lógica proposicional fornece ferramentas essenciais para raciocinar sobre afirmações matemáticas e sobre as relações entre elas. Neste texto, organizamos três resultados fundamentais que aparecem repetidamente na prática da demonstração: a negação de um quantificador universal, a estrutura da prova por absurdo e uma das leis de De Morgan. A tabela a seguir resume esses três fatos e os conecta aos contextos em que costumam ser empregados.

| Fato | Enunciado | Papel no raciocínio |
|---|---|---|
| Negação do universal | A negação de "para todo $x$, $P(x)$" é "existe $x$ tal que não $P(x)$". | Permite negar afirmações quantificadas de forma correta. |
| Prova por absurdo | Uma prova por absurdo supõe a negação da afirmação e chega a uma contradição. | Estratégia clássica de demonstração. |
| Lei de De Morgan | Pela lei de De Morgan, $\neg(p \land q)$ equivale a $\neg p \lor \neg q$. | Conecta os conectivos "e" e "ou" sob negação. |

Observe que o primeiro fato mostra como a negação interage com os quantificadores: ao negar "para todo $x$, $P(x)$", obtemos "existe $x$ tal que não $P(x)$". Esse tipo de manipulação é indispensável quando preparamos uma prova por absurdo, pois, segundo o segundo fato, tal prova consiste exatamente em supor a negação da afirmação desejada e chegar a uma contradição. Assim, saber negar corretamente uma afirmação quantificada é um passo natural dentro dessa estratégia. No nível dos conectivos lógicos, o terceiro fato apresenta uma das leis de De Morgan: $\neg(p \land q)$ equivale a $\neg p \lor \neg q$. Essa equivalência desempenha, para as proposições compostas por "e" e "ou", um papel análogo ao do primeiro fato para os quantificadores, pois ambos descrevem como a negação transforma uma estrutura lógica em outra. Em conjunto, os três fatos oferecem uma base consistente para negar afirmações, seja quantificadas, seja compostas por conectivos, e para conduzir provas por absurdo com segurança.

## Espaços vetoriais

Um espaço vetorial é uma estrutura algébrica em que é possível somar vetores e multiplicá-los por escalares, respeitando certas propriedades. Dentro desse contexto, um conceito central é o de dependência e independência linear. Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos. Em outras palavras, se $a_1 v_1 + a_2 v_2 + \cdots + a_n v_n = 0$ implica $a_1 = a_2 = \cdots = a_n = 0$, então os vetores $v_1, v_2, \ldots, v_n$ são linearmente independentes. Essa noção permite caracterizar bases e dimensões de espaços e subespaços vetoriais. A independência linear também se conecta ao estudo de transformações lineares entre espaços vetoriais. Para uma transformação linear $T: V \to W$, destacam-se dois subespaços importantes: o núcleo, formado pelos vetores de $V$ levados ao vetor nulo, e a imagem, formada pelos vetores de $W$ que são atingidos por $T$. O teorema do núcleo e da imagem diz que a dimensão do domínio é a soma das dimensões do núcleo e da imagem. Assim, escrevendo $\dim(V) = \dim(\ker T) + \dim(\text{Im } T)$, percebe-se que a dimensão do espaço de partida se decompõe exatamente nessas duas parcelas.

## Lógica proposicional

A condicional $p \rightarrow q$ pode ser transformada em outra condicional logicamente equivalente, chamada contrapositiva. Para obter a contrapositiva, negamos o consequente e o antecedente, invertendo suas posições: o consequente negado torna-se o antecedente, e o antecedente negado torna-se o consequente. Assim, a contrapositiva de $p \rightarrow q$ é $\neg q \rightarrow \neg p$.

$$p \rightarrow q \equiv \neg q \rightarrow \neg p$$

Essa equivalência pode ser verificada por meio de uma cadeia de equivalências conhecidas.

$$p \rightarrow q \equiv \neg p \vee q \equiv q \vee \neg p \equiv \neg(\neg q) \vee \neg p \equiv \neg q \rightarrow \neg p$$

Na primeira etapa, usamos a equivalência que expressa a condicional por meio da disjunção; em seguida, aplicamos a comutatividade do $\vee$; depois, a dupla negação; por fim, voltamos à forma condicional. Portanto, $p \rightarrow q$ e $\neg q \rightarrow \neg p$ são equivalentes, e provar uma delas é o mesmo que provar a outra.
