## Espaços vetoriais

Para entender o que é uma base de um espaço vetorial, começamos pela noção de independência linear. Um conjunto de vetores é linearmente independente quando a única combinação linear deles que dá o vetor nulo tem todos os coeficientes nulos. Em símbolos, dados os vetores $v_1, v_2, \ldots, v_n$, o conjunto é linearmente independente quando a igualdade

$$a_1 v_1 + a_2 v_2 + \cdots + a_n v_n = 0$$

só é possível se $a_1 = a_2 = \cdots = a_n = 0$. Essa condição garante que nenhum vetor do conjunto pode ser escrito como combinação dos demais, pois, se isso acontecesse, bastaria mover esse vetor para o outro lado da igualdade para obter uma combinação linear nula com algum coeficiente não nulo. A independência linear, porém, não basta para descrever completamente um espaço vetorial: é preciso também que os vetores consigam gerar todos os elementos do espaço. É exatamente isso que caracteriza uma base. Uma base de um espaço vetorial é um conjunto linearmente independente que gera o espaço. Assim, todo vetor do espaço pode ser escrito de modo único como combinação linear dos vetores da base, e a unicidade decorre justamente da independência linear. Quando o espaço vetorial tem dimensão finita, as bases apresentam uma propriedade notável de consistência. Todas as bases de um espaço vetorial de dimensão finita têm o mesmo número de elementos, chamado dimensão. Por isso, a dimensão é um invariante do espaço: não importa qual base escolhemos para trabalhá-lo, o número de vetores que a compõem será sempre o mesmo, e esse número mede, de certa forma, o "tamanho" do espaço.

## Custos de produção

O custo marginal é o aumento do custo total ao produzir uma unidade a mais. Em termos práticos, ele mede o quanto a produção se torna mais cara quando a firma decide ampliar sua quantidade produzida em exatamente uma unidade. Se o custo total é representado por $C(q)$, o custo marginal pode ser pensado como a variação $C(q+1) - C(q)$. A relação entre o custo marginal e o custo médio é um dos resultados mais importantes da teoria dos custos. A curva de custo marginal corta a curva de custo médio no ponto mínimo do custo médio. Isso significa que, enquanto o custo marginal estiver abaixo do custo médio, produzir uma unidade adicional puxa a média para baixo, e, quando o custo marginal estiver acima do custo médio, a unidade adicional empurra a média para cima. O cruzamento das duas curvas ocorre, portanto, exatamente onde o custo médio deixa de cair e passa a subir. A tabela a seguir resume os dois conceitos centrais desta seção.

| Conceito | Definição | Propriedade relevante |
| --- | --- | --- |
| Custo marginal | Aumento do custo total ao produzir uma unidade a mais | Mede o custo da unidade adicional de produção |
| Custo médio | Curva que representa o custo por unidade produzida | É cortada pela curva de custo marginal em seu ponto mínimo |

Compreender esse ponto de interseção ajuda a identificar o nível de produção em que o custo por unidade é o menor possível.

## Espaços vetoriais

Um espaço vetorial é formado por vetores que podem ser combinados linearmente, e a noção de independência linear é central para entender sua estrutura. Em $\mathbb{R}^3$, quatro vetores quaisquer são sempre linearmente dependentes. Isso pode ser visto montando uma matriz cujas colunas são esses quatro vetores.

$$A = \begin{bmatrix} v_1 & v_2 & v_3 & v_4 \end{bmatrix}$$

Como essa matriz tem quatro colunas e apenas três linhas, o sistema homogêneo $A\mathbf{x} = \mathbf{0}$ possui mais incógnitas do que equações, o que garante soluções não triviais. A existência de uma combinação linear nula não trivial entre os quatro vetores significa exatamente que eles são linearmente dependentes. Para analisar essa situação de forma sistemática, recorre-se ao posto de uma matriz. O posto de uma matriz é o número máximo de colunas linearmente independentes. Assim, ao calcular o posto da matriz formada pelos quatro vetores de $\mathbb{R}^3$, obtemos um valor que não pode ultrapassar três, pois não é possível encontrar mais de três colunas linearmente independentes nesse caso. O posto funciona, portanto, como uma medida precisa da independência linear: ele revela quantas colunas da matriz podem ser mantidas sem que nenhuma seja combinação linear das demais, conectando diretamente a estrutura algébrica da matriz com a dependência dos vetores que a compõem.

## Custos de produção

Para compreender a estrutura dos custos de uma firma, é fundamental distinguir entre o curto prazo e o longo prazo. No longo prazo, todos os custos são variáveis, pois a empresa tem tempo suficiente para ajustar todos os seus fatores de produção. Isso significa que não existem custos fixos quando o horizonte de análise se estende o bastante para modificar qualquer insumo empregado. Outro conceito central é o custo de oportunidade, que mede o valor da melhor alternativa abandonada para usar determinado recurso. Em outras palavras, ao empregar um recurso em um uso específico, o custo relevante não é apenas o gasto monetário, mas aquilo de que se abre mão ao não utilizá-lo na sua melhor destaque alternativa. A tabela a seguir organiza esses dois conceitos fundamentais.

| Conceito | Definição |
|---|---|
| Custos no longo prazo | No longo prazo todos os custos são variáveis |
| Custo de oportunidade | O valor da melhor alternativa abandonada para usar o recurso |

Observe que os dois conceitos se conectam na análise das decisões da firma. Como no longo prazo todos os custos são variáveis, a empresa pode reavaliar o emprego de cada recurso, comparando seu uso atual com o valor da melhor alternativa abandonada para usá-lo.
