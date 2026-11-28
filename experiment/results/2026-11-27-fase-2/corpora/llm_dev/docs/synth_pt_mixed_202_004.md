## Genética mendeliana

Os estudos de Gregor Mendel estabeleceram os fundamentos da hereditariedade e continuam sendo a base para a compreensão dos padrões de transmissão das características. Pela primeira lei de Mendel, cada característica é determinada por um par de fatores que se separam na formação dos gametas. Isso significa que cada gameta recebe apenas um dos fatores do par, e a união dos gametas na fecundação restaura a combinação de dois fatores no novo indivíduo. Quando os dois fatores de um par são iguais, o indivíduo é homozigoto; quando são diferentes, é heterozigoto. No cruzamento de dois heterozigotos $Aa$, a proporção fenotípica esperada é 3 dominantes para 1 recessivo. Essa proporção clássica decorre da separação dos fatores na formação dos gametas e da combinação aleatória deles na fecundação, de modo que os genótipos $AA$ e $Aa$ expressam o caráter dominante, enquanto apenas o genótipo $aa$ expressa o caráter recessivo. A segunda lei de Mendel, por sua vez, trata da distribuição independente dos fatores, afirmando que genes diferentes se separam de modo independente na formação dos gametas. Essa previsão, contudo, tem limites: genes ligados no mesmo cromossomo tendem a ir juntos para os gametas e não se distribuem independentemente, como prevê a segunda lei de Mendel. A ligação gênica faz com que certas combinações de alelos sejam transmitidas com maior frequência do que o esperado pela segregação independente, desviando as proporções observadas nos descendentes daquelas previstas pela segunda lei. Assim, a primeira lei explica a separação dos fatores de um mesmo par, a proporção 3:1 dos heterozigotos ilustra sua consequência fenotípica e a ligação gênica mostra a situação em que a segunda lei não se aplica plenamente.

## Números complexos

Os números complexos surgem quando queremos resolver equações como $x^2 + 1 = 0$, que não possuem solução nos números reais. Para isso, introduzimos a unidade imaginária $i$, definida pela propriedade fundamental

$$i^2 = -1.$$

Com essa unidade, todo número complexo pode ser escrito na forma $a + bi$, em que $a$ e $b$ são números reais, chamados respectivamente de parte real e parte imaginária. A partir dessa representação, é natural perguntar como medir o "tamanho" de um número complexo. Essa medida é o módulo, que generaliza a noção de valor absoluto dos reais. Para um número complexo $z = a + bi$, o módulo é dado por

$$|z| = \sqrt{a^2 + b^2}.$$

Observe que, quando $b = 0$, essa expressão se reduz a $\sqrt{a^2}$, que é exatamente o valor absoluto do número real $a$. Isso mostra que o módulo é uma extensão consistente de uma ideia já conhecida. Geometricamente, a fórmula corresponde ao comprimento do segmento que liga a origem ao ponto de coordenadas $(a, b)$ no plano, aplicando o teorema de Pitágoras aos catetos $a$ e $b$. Assim, a unidade imaginária $i$, com $i^2 = -1$, e o módulo $|a + bi| = \sqrt{a^2 + b^2}$ formam a base para trabalhar com números complexos.

## Genética mendeliana

A genética mendeliana descreve como os fatores hereditários, hoje chamados de genes, são transmitidos dos pais para os filhos. Cada indivíduo possui duas cópias de um gene, uma herdada de cada progenitor, e essas cópias podem ser iguais ou diferentes entre si. Os pontos essenciais deste estudo são os seguintes.

- Cada gene pode apresentar formas alternativas, denominadas alelos, que ocupam a mesma posição nos cromossomos homólogos.
- Um alelo dominante se manifesta mesmo em heterozigose, ou seja, quando está presente em apenas uma das cópias do gene.
- O alelo que não se manifesta nessa condição é chamado de recessivo, pois sua expressão fica mascarada pela presença do dominante.

Assim, quando um indivíduo possui dois alelos diferentes, o fenótipo observado corresponde ao efeito do alelo dominante. Essa relação entre dominância e recessividade é a base para compreender os padrões de herança estudados por Mendel.

## Indução matemática

A indução matemática apoia-se em um princípio fundamental sobre os números inteiros positivos. O princípio da boa ordenação diz que todo conjunto não vazio de inteiros positivos tem um menor elemento. Para ver como esse princípio se conecta com a indução, suponha que uma propriedade $P(n)$ valha para $n = 1$ e que, sempre que vale para $n$, vale também para $n + 1$. Se a propriedade falhasse para algum inteiro positivo, o conjunto

$$S = \{\, n \in \mathbb{Z}_{+} : P(n) \text{ não vale} \,\}$$

seria não vazio. Pela boa ordenação, $S$ teria um menor elemento $m$. Como $P(1)$ vale, temos $m > 1$, logo $m - 1 \notin S$, ou seja, $P(m-1)$ vale. Mas então $P(m)$ também valeria, contradição. Assim, a boa ordenação garante a validade do argumento indutivo.
