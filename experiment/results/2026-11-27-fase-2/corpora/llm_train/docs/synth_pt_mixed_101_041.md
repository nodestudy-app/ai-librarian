## Espaços vetoriais

Nesta seção, estudamos dois resultados fundamentais sobre espaços vetoriais. O primeiro diz respeito à noção de subespaço vetorial. Para que um subconjunto de um espaço vetorial seja considerado um subespaço vetorial, ele precisa satisfazer três condições básicas:

- conter o vetor nulo;
- ser fechado para a soma, ou seja, a soma de dois vetores do subconjunto deve pertencer ao subconjunto;
- ser fechado para a multiplicação por escalar, ou seja, o produto de um vetor do subconjunto por um escalar qualquer deve pertencer ao subconjunto.

Essas três condições garantem que as operações do espaço vetorial maior, quando restritas ao subconjunto, preservem a estrutura de espaço vetorial. O segundo resultado envolve a noção de dependência linear em $\mathbb{R}^3$. Nele, vale a seguinte propriedade: quatro vetores quaisquer são sempre linearmente dependentes. Isso significa que, ao tomarmos quatro vetores em $\mathbb{R}^3$, sempre existirá uma combinação linear não trivial entre eles que resulta no vetor nulo. Em conjunto, esses resultados mostram como a estrutura algébrica dos espaços vetoriais impõe restrições tanto na formação de subespaços quanto nas relações de dependência linear entre vetores.

## Espaços vetoriais

Para começar o estudo dos espaços vetoriais, é fundamental compreender dois conceitos que aparecem constantemente nesse tema: o posto de uma matriz e o núcleo de uma transformação linear. O posto de uma matriz é o número máximo de colunas linearmente independentes. Em outras palavras, dado um conjunto de colunas da matriz, o posto mede até que ponto elas carregam informação genuína, sem que uma possa ser escrita como combinação das demais. Quanto maior o posto, mais colunas independentes a matriz possui. Já o núcleo de uma transformação linear é o conjunto dos vetores levados ao vetor nulo. Assim, se aplicamos a transformação a um vetor e obtemos o vetor nulo como resultado, esse vetor pertence ao núcleo. O núcleo reúne, portanto, todos os vetores que a transformação "apaga", enviando-os para a origem. Esses dois conceitos se conectam naturalmente no estudo de espaços vetoriais, pois ambos descrevem aspectos estruturais de objetos da álgebra linear: o posto caracteriza a matriz por meio de suas colunas independentes, enquanto o núcleo caracteriza a transformação linear pelos vetores que ela anula. Dominar essas noções é um passo essencial para avançar no estudo dos espaços vetoriais.

## Espaços vetoriais

Os espaços vetoriais são estruturas fundamentais da álgebra linear, e compreendê-los exige dominar alguns conceitos centrais.

- Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos.
- O teorema do núcleo e da imagem diz que a dimensão do domínio é a soma das dimensões do núcleo e da imagem.

A noção de independência linear permite distinguir conjuntos de vetores que carregam informação genuína daqueles em que algum vetor pode ser escrito a partir dos outros. Em símbolos, a condição é que $\sum_i c_i v_i = 0$ implique $c_i = 0$ para todo $i$. Já o teorema do núcleo e da imagem conecta uma transformação linear $T: V \to W$ com as dimensões envolvidas: se $n$ é a dimensão do domínio, $k$ a dimensão do núcleo e $r$ a dimensão da imagem, então $n = k + r$. Esse resultado é frequentemente chamado de teorema do rank, pois relaciona a dimensão do domínio com a do núcleo (também chamado de kernel) e a da imagem (o rank da transformação). Em conjunto, esses dois resultados fornecem as ferramentas básicas para analisar estruturas de vetores e transformações entre espaços vetoriais.

## Espaços vetoriais

O estudo dos espaços vetoriais depende de duas noções centrais, que podem ser organizadas na tabela a seguir.

| Conceito | Definição | Papel na teoria |
| --- | --- | --- |
| Base | Conjunto linearmente independente que gera o espaço | Permite descrever todo o espaço a partir de seus elementos |
| Dimensão | Número de elementos de uma base | Invariante que caracteriza o espaço de dimensão finita |

Uma base de um espaço vetorial é um conjunto linearmente independente que gera o espaço. Isso significa que a base reúne duas propriedades complementares: a independência linear garante que nenhum elemento do conjunto é redundante, enquanto a condição de geração assegura que todo vetor do espaço pode ser obtido a partir dela. Quando o espaço é de dimensão finita, vale um resultado fundamental: todas as bases desse espaço têm o mesmo número de elementos. Esse número comum é chamado de dimensão do espaço. Assim, a dimensão é um dado intrínseco do espaço vetorial e não depende da escolha particular da base utilizada para calculá-la. Em resumo, a base fornece uma descrição eficiente do espaço, e a dimensão traduz essa descrição em um único número, válido para qualquer base do espaço de dimensão finita.
