## Espaços vetoriais

O estudo de espaços vetoriais envolve resultados que relacionam dimensões de subespaços e de conjuntos de vetores. Dois desses resultados são reunidos na tabela a seguir.

| Resultado | Enunciado |
| --- | --- |
| Teorema do núcleo e da imagem | A dimensão do domínio é a soma das dimensões do núcleo e da imagem. |
| Dependência em $\mathbb{R}^3$ | Quatro vetores quaisquer em $\mathbb{R}^3$ são sempre linearmente dependentes. |

O teorema do núcleo e da imagem fornece uma relação de contagem entre dimensões: se conhecemos a dimensão do núcleo e a dimensão da imagem, basta somá-las para obter a dimensão do domínio. Em símbolos, a relação é $\dim(\text{domínio}) = \dim(\text{núcleo}) + \dim(\text{imagem})$. Já o resultado sobre dependência em $\mathbb{R}^3$ mostra que, nesse espaço, qualquer conjunto de quatro vetores não pode ser linearmente independente. Isso significa que, ao tomar quatro vetores quaisquer em $\mathbb{R}^3$, é sempre possível encontrar uma combinação linear não trivial entre eles, ou seja, existe uma relação da forma $a_1 v_1 + a_2 v_2 + a_3 v_3 + a_4 v_4 = 0$ com pelo menos um coeficiente não nulo. Os dois resultados, portanto, tratam de questões dimensionais: um deles conecta as dimensões associadas a uma transformação, e o outro limita o tamanho de conjuntos linearmente independentes em $\mathbb{R}^3$.

## Espaços vetoriais

Para começar, considere um espaço vetorial de dimensão finita e duas bases quaisquer dele, digamos $B_1$ e $B_2$. Como cada base é um conjunto de vetores que gera o espaço e é linearmente independente, podemos relacionar os elementos de $B_1$ com os de $B_2$ por meio de uma transformação linear invertível entre os espaços gerados por cada base. Se $B_1$ possui $m$ elementos e $B_2$ possui $n$ elementos, essa correspondência invertível implica que

$$m = n.$$

Esse argumento pode ser repetido para quaisquer duas bases do espaço, de modo que nenhuma delas pode ter quantidade de elementos diferente de outra. Todas as bases de um espaço vetorial de dimensão finita têm o mesmo número de elementos, chamado dimensão. Assim, a dimensão é um invariante do espaço: não depende da base escolhida para descrevê-lo.

## Espaços vetoriais

Para entender o núcleo de uma transformação linear, considere uma transformação $T: V \to W$. O núcleo de $T$ é o conjunto dos vetores de $V$ que são levados ao vetor nulo de $W$, ou seja, todos os vetores $v$ tais que $T(v) = 0$. Essa noção se conecta com a dependência linear da seguinte maneira. Suponha que tenhamos um conjunto de vetores $v_1, v_2, \dots, v_n$ e uma combinação linear deles igual ao vetor nulo:

$$a_1 v_1 + a_2 v_2 + \cdots + a_n v_n = 0.$$

O conjunto é linearmente independente quando a única combinação linear que dá o vetor nulo é aquela em que todos os coeficientes são nulos, isto é, $a_1 = a_2 = \cdots = a_n = 0$. Assim, a independência linear impõe que nenhuma outra escolha de coeficientes, além da trivial, produza o vetor nulo. Essas duas ideias, o núcleo como conjunto dos vetores levados ao vetor nulo e a independência linear como exigência de coeficientes todos nulos na combinação que resulta no vetor nulo, são fundamentais para o estudo dos espaços vetoriais.

## Espaços vetoriais

Um espaço vetorial pode ser compreendido por meio de seus conjuntos de vetores, e a noção de base é central nesse estudo. A tabela a seguir resume os elementos envolvidos nessa definição.

| Conceito | Papel na definição de base |
| --- | --- |
| Independência linear | A base deve ser um conjunto linearmente independente |
| Geração do espaço | A base deve gerar o espaço vetorial |

Uma base de um espaço vetorial é, portanto, um conjunto linearmente independente que gera o espaço. Isso significa que as duas condições da tabela devem valer simultaneamente: a independência linear garante que não há redundância entre os vetores do conjunto, enquanto a propriedade de geração assegura que todo o espaço é alcançado por combinações desses vetores. Assim, quando um conjunto satisfaz ao mesmo tempo essas duas exigências, ele merece ser chamado de base do espaço vetorial em questão.
