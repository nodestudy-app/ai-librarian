## Intervalo de confiança

Considere um intervalo de confiança para uma média, cuja largura é determinada pela margem de erro multiplicada por dois. A margem de erro de um intervalo de confiança é metade de sua largura, ou seja, se o intervalo é $[\bar{x} - E,\; \bar{x} + E]$, então sua largura é $2E$.

$$L = 2E = 2 \, z \frac{\sigma}{\sqrt{n}}$$

Para um nível de confiança fixo, a margem de erro é proporcional a $1/\sqrt{n}$, onde $n$ é o tamanho da amostra. Suponha que desejamos reduzir a largura $L$ pela metade. Como a largura é proporcional a $1/\sqrt{n}$, devemos ter $\sqrt{n}$ dobrado.

$$\frac{1}{\sqrt{n'}} = \frac{1}{2\sqrt{n}} \quad \Longrightarrow \quad n' = 4n$$

Portanto, para reduzir pela metade a largura do intervalo é preciso quadruplicar o tamanho da amostra. Esse resultado mostra que ganhos de precisão tornam-se cada vez mais custosos: cada redução pela metade da largura exige uma amostra quatro vezes maior que a anterior. Em termos práticos, a margem de erro, sendo metade da largura, reduz-se na mesma proporção, de modo que quadruplicar $n$ também corta a margem de erro pela metade.

## Estequiometria

A estequiometria é a parte da química que estuda as relações quantitativas entre as substâncias que participam de uma reação. Para compreender essas relações, é fundamental dominar o conceito de mol, que é a unidade de contagem usada para medir a quantidade de matéria. Um mol contém aproximadamente $6{,}022 \times 10^{23}$ entidades, que podem ser átomos, moléculas ou íons, e esse valor é conhecido como número de Avogadro. Quando escrevemos uma reação química, precisamos representá-la por meio de uma equação balanceada, na qual o número de átomos de cada elemento é o mesmo nos dois lados. Os coeficientes de uma equação balanceada dão a proporção em mols entre reagentes e produtos, o que permite calcular quanto de cada substância é consumido ou formado. Assim, se os coeficientes indicam uma relação como $2:1:2$, isso significa que dois mols de um reagente reagem com um mol de outro para produzir dois mols de produto. Essa proporção em mols pode ser convertida em volume quando trabalhamos com gases. Nas condições normais de temperatura e pressão, um mol de gás ideal ocupa cerca de $22{,}4$ litros, o que faz com que os volumes gasosos, medidos nessas condições, guardem entre si a mesma proporção dos coeficientes da equação. Dessa forma, o número de Avogadro, os coeficientes estequiométricos e o volume molar dos gases se conectam para permitir prever quantitativamente o que ocorre em uma transformação química, seja em termos de número de partículas, de quantidade de matéria ou de volume.

## Circuitos elétricos

Os circuitos elétricos podem ser analisados por meio de relações fundamentais entre grandezas como tensão, corrente e resistência. A base dessa análise é a lei de Ohm, que diz que a tensão em um resistor é a resistência vezes a corrente, ou seja, $V = R \cdot i$. Essa relação permite calcular qualquer uma das três grandezas quando as outras duas são conhecidas em um resistor. Além da lei de Ohm, a forma como os elementos são conectados no circuito determina o comportamento das grandezas elétricas. A tabela a seguir organiza as principais regras apresentadas nesta seção.

| Conceito | Enunciado | Consequência prática |
| --- | --- | --- |
| Lei de Ohm | A tensão em um resistor é a resistência vezes a corrente | Permite obter $V$, $R$ ou $i$ conhecendo as outras duas grandezas |
| Circuito em série | A corrente é a mesma em todos os elementos | Todos os elementos do circuito são percorridos pela mesma corrente |
| Circuito em paralelo | A tensão é a mesma em todos os ramos | Todos os ramos ficam submetidos à mesma tensão |

Observe que a lei de Ohm se aplica a cada resistor individualmente, independentemente de como o circuito esteja montado. Já as regras de série e paralelo descrevem o que acontece com a corrente e com a tensão conforme o tipo de conexão entre os elementos. Em um circuito em série, como a corrente é a mesma em todos os elementos, basta medir a corrente em um ponto do caminho para conhecê-la em todo o circuito. Em um circuito em paralelo, como a tensão é a mesma em todos os ramos, cada ramo compartilha o mesmo valor de tensão entre seus terminais. Combinando a lei de Ohm com essas regras de conexão, o estudante consegue relacionar tensão, corrente e resistência em cada elemento do circuito.

## Grafos

Um grafo é formado por um conjunto de vértices e um conjunto de arestas que ligam pares de vértices. Podemos representar essa estrutura formalmente escrevendo $G = (V, E)$, em que $V$ é o conjunto de vértices e $E$ é o conjunto de arestas, cada uma ligando um par de vértices. Quando as arestas recebem valores numéricos, chamados de pesos, surge naturalmente a questão de encontrar caminhos de custo mínimo entre vértices. O algoritmo de Dijkstra encontra caminhos mínimos em grafos com pesos não negativos. A ideia central do algoritmo é manter, para cada vértice $v$, uma estimativa de distância $d(v)$, inicializada com $d(s) = 0$ para a origem $s$ e $d(v) = \infty$ para os demais vértices. A cada passo, escolhe-se o vértice ainda não processado de menor estimativa e relaxam-se suas arestas, ou seja, para cada aresta $(u, v)$ verifica-se se

$$d(u) + w(u, v) < d(v),$$

e, em caso afirmativo, atualiza-se $d(v) = d(u) + w(u, v)$. A condição de que os pesos sejam não negativos é essencial para a correção desse procedimento, pois garante que, quando um vértice é escolhido com a menor estimativa, essa estimativa já corresponde à distância mínima a partir da origem. Assim, a definição do grafo como pares de vértices ligados por arestas e a restrição de pesos não negativos sustentam o funcionamento do algoritmo de Dijkstra.
