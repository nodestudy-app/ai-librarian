## Espaços vetoriais

Uma transformação linear $T: V \to W$ possui dois subespaços associados que resumem seu comportamento: o núcleo e a imagem. O núcleo de uma transformação linear é o conjunto dos vetores levados ao vetor nulo, ou seja, $T(v) = 0$. Já a imagem é formada pelos vetores de $W$ que são alcançados pela transformação. A relação entre esses dois subespaços e o domínio é descrita pelo teorema do núcleo e da imagem, também conhecido como teorema do rank-nullity. Ele estabelece uma ligação precisa entre as dimensões envolvidas, como mostra a tabela a seguir.

| Conceito | Descrição |
| --- | --- |
| Núcleo | Conjunto dos vetores levados ao vetor nulo pela transformação |
| Imagem | Conjunto dos vetores do contradomínio atingidos pela transformação |
| Teorema do núcleo e da imagem | A dimensão do domínio é a soma das dimensões do núcleo e da imagem |

Em símbolos, o teorema afirma que $\dim(V) = \dim(\ker T) + \dim(\operatorname{Im} T)$. Esse resultado permite, por exemplo, determinar a dimensão da imagem quando conhecemos a dimensão do domínio e a do núcleo.

## Espaços vetoriais

Um espaço vetorial é uma estrutura fundamental da álgebra linear, e os subespaços vetoriais são conjuntos que herdam a estrutura do espaço maior em que estão contidos. Para que um subconjunto de um espaço vetorial seja considerado um subespaço vetorial, ele precisa conter o vetor nulo e ser fechado para soma e para multiplicação por escalar. Isso significa que, ao somar dois vetores do subconjunto ou multiplicar um vetor do subconjunto por um escalar qualquer, o resultado deve permanecer no subconjunto. A noção de independência linear também está presente no estudo desses espaços. Em $\mathbb{R}^3$, quatro vetores quaisquer são sempre linearmente dependentes. Esse fato decorre do fato de que o espaço $\mathbb{R}^3$ tem dimensão três, de modo que não é possível encontrar mais de três vetores linearmente independentes nesse ambiente. Assim, ao trabalhar com subespaços de $\mathbb{R}^3$, é importante lembrar tanto os critérios que garantem que um conjunto é um subespaço vetorial quanto as limitações quanto à independência linear. Verificar a presença do vetor nulo e o fechamento das operações é o caminho para identificar subespaços, enquanto a dependência de conjuntos com quatro vetores orienta a análise de geradores e bases.

## Espaços vetoriais

Nesta seção, estudamos dois conceitos fundamentais que aparecem com frequência no estudo de espaços vetoriais: o posto de uma matriz e a independência linear de um conjunto de vetores.

- O posto de uma matriz é o número máximo de colunas linearmente independentes.
- Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos.

A noção de independência linear é a base para entender o posto. Dados vetores $v_1, v_2, \ldots, v_n$, eles são linearmente independentes se, sempre que uma combinação linear como $a_1 v_1 + a_2 v_2 + \cdots + a_n v_n$ for igual ao vetor nulo, todos os coeficientes $a_1, a_2, \ldots, a_n$ forem necessariamente nulos. Em outras palavras, não existe uma combinação linear não trivial desses vetores que produza o vetor nulo. Com esse conceito em mãos, o posto de uma matriz pode ser interpretado como a maior quantidade de colunas dessa matriz que formam um conjunto linearmente independente. Assim, os dois conceitos se conectam: a independência linear das colunas determina o valor do posto, que mede até onde as colunas da matriz continuam trazendo informação linearmente independente entre si.

## Espaços vetoriais

Os espaços vetoriais de dimensão finita possuem uma estrutura que pode ser completamente descrita por meio de suas bases. Para organizar as ideias centrais deste estudo, destacamos os seguintes pontos:

- Uma base de um espaço vetorial é um conjunto linearmente independente que gera o espaço.
- Todas as bases de um espaço vetorial de dimensão finita têm o mesmo número de elementos, chamado dimensão.

A primeira afirmação significa que, em uma base, nenhum vetor pode ser escrito como combinação linear dos demais, e, ao mesmo tempo, todo vetor do espaço pode ser obtido como combinação linear dos vetores da base. A segunda afirmação estabelece que, se um espaço admite uma base com $n$ vetores, qualquer outra base desse espaço também terá exatamente $n$ vetores, e dizemos que a dimensão do espaço é $n$. Essas duas ideias se conectam de maneira natural: a base fornece um conjunto de vetores capazes de gerar todo o espaço, enquanto a dimensão mede, por meio do número de elementos de qualquer base, o tamanho desse espaço. Dessa forma, conhecer uma base de um espaço vetorial de dimensão finita permite compreender sua estrutura, pois o número fixo de elementos compartilhado por todas as bases garante que a dimensão é uma característica intrínseca do espaço, e não uma propriedade de uma base particular escolhida.
