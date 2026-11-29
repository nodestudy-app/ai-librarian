## Espaços vetoriais

Um dos conceitos fundamentais no estudo de espaços vetoriais é a noção de independência linear. Ela permite caracterizar conjuntos de vetores que carregam informações essenciais sobre a estrutura do espaço.

- Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos.
- Em símbolos, se $a_1 v_1 + a_2 v_2 + \cdots + a_n v_n = 0$, então a independência linear garante que $a_1 = a_2 = \cdots = a_n = 0$.

Essa condição expressa a ideia de que nenhuma relação não trivial entre os vetores do conjunto pode produzir o vetor nulo. Assim, a única maneira de obter $0$ como combinação linear dos vetores é escolhendo todos os coeficientes iguais a zero. A independência linear será usada repetidamente ao longo do curso, pois está diretamente ligada à noção de base e à representação de vetores em um espaço vetorial.

## Espaços vetoriais

Para entender o posto de uma matriz, começamos observando que cada coluna pode ser vista como um vetor. Considere uma matriz $A$ de ordem $m \times n$, cujas colunas são os vetores $a_1, a_2, \ldots, a_n$.

$$A = \begin{bmatrix} a_1 & a_2 & \cdots & a_n \end{bmatrix}$$

Esses vetores pertencem a um espaço vetorial, e nele podemos perguntar quantos deles são linearmente independentes. O posto de uma matriz é o número máximo de colunas linearmente independentes. Assim, se em uma matriz nenhuma coluna pode ser escrita como combinação linear das demais, o posto é igual ao número total de colunas. Já se algumas colunas forem combinações lineares de outras, elas não aumentam o posto, pois não contribuem com novas direções independentes. Dessa forma, o posto mede exatamente a quantidade de colunas que realmente trazem informação independente para a matriz.

## Espaços vetoriais

Um espaço vetorial de dimensão finita pode ser descrito por meio de suas bases, e é sobre elas que começamos nossa discussão.

| Conceito | Definição | Observação |
| --- | --- | --- |
| Dimensão | Número de elementos de uma base | Todas as bases de um espaço vetorial de dimensão finita têm o mesmo número de elementos |
| Núcleo de uma transformação linear | Conjunto dos vetores levados ao vetor nulo | Escrito como $\ker(T) = \{v : T(v) = 0\}$ |

A tabela resume os dois conceitos centrais desta seção. Em primeiro lugar, embora um espaço vetorial de dimensão finita admita diversas bases, todas elas compartilham uma mesma característica: o número de elementos. Esse número comum é chamado de dimensão do espaço, e é justamente por isso que faz sentido falar em dimensão como uma propriedade do espaço e não de uma base escolhida. Em segundo lugar, dada uma transformação linear $T$, seu núcleo é o conjunto dos vetores que são levados ao vetor nulo pela transformação. O núcleo reúne, portanto, todos os vetores $v$ para os quais $T(v) = 0$. Esses dois conceitos serão úteis ao longo do curso, pois a dimensão descreve o espaço em que trabalhamos, enquanto o núcleo descreve o comportamento de uma transformação linear definida nesse contexto.

## Espaços vetoriais

Um espaço vetorial é uma estrutura algébrica formada por um conjunto de vetores dotado de operações de soma e de multiplicação por escalar, que satisfaz um conjunto de axiomas. Dentro de um espaço vetorial, é possível identificar conjuntos que herdam a mesma estrutura, e é nesse ponto que surge a noção de subespaço vetorial. Para que um subconjunto de um espaço vetorial seja considerado um subespaço vetorial, ele precisa conter o vetor nulo e ser fechado para soma e para multiplicação por escalar. Em outras palavras, a soma de dois elementos do subconjunto deve pertencer ao subconjunto, e o produto de um elemento do subconjunto por um escalar também deve pertencer ao subconjunto. Os subespaços vetoriais aparecem naturalmente no estudo de transformações lineares, por meio do núcleo e da imagem. O teorema do núcleo e da imagem diz que a dimensão do domínio é a soma das dimensões do núcleo e da imagem. Esse resultado, também conhecido como teorema do rank, conecta a estrutura interna do domínio com o comportamento da transformação, mostrando que a dimensão "perdida" pelo núcleo é exatamente compensada pela dimensão da imagem.
