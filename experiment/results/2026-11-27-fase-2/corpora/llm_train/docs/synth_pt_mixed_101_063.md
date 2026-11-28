## Complexidade de algoritmos

A análise de algoritmos busca descrever o crescimento do tempo de execução à medida que a entrada aumenta. Para isso, utiliza-se a notação assintótica, que captura o comportamento do algoritmo em escalas grandes de entrada. Nesse tipo de notação, alguns elementos do tempo de execução não são levados em conta, pois não afetam a taxa de crescimento dominante. A tabela a seguir resume como cada aspecto é tratado.

| Aspecto do tempo de execução | Tratamento na notação assintótica |
| --- | --- |
| Constantes multiplicativas | São ignoradas |
| Termos de menor ordem | São ignorados |

Ignorar constantes multiplicativas e termos de menor ordem significa que apenas o termo de maior crescimento permanece na expressão final. Assim, a notação assintótica descreve a ordem de magnitude do custo, e não um valor exato de tempo. Essa simplificação é útil na prática, pois permite classificar algoritmos de forma direta. Um exemplo clássico é a estrutura de laços: quando dois laços aninhados percorrem $n$ elementos cada um, o tempo total de execução é $O(n^2)$. O produto dos números de iterações dos dois laços determina essa ordem quadrática de crescimento.

## Complexidade de algoritmos

A complexidade de algoritmos é um tema central no estudo de estruturas de dados, pois permite comparar o custo das operações conforme o volume de dados cresce. Entre as operações mais comuns está o acesso a elementos de um vetor, cujo desempenho pode ser analisado da seguinte forma.

- Acessar um elemento de um vetor pelo índice leva tempo constante, ou seja, $O(1)$.
- Esse custo não depende do tamanho do vetor, pois o índice permite calcular diretamente a posição do elemento na memória.

Em outras palavras, buscar o elemento de índice $i$ em um vetor de mil posições exige o mesmo esforço que em um vetor de um milhão de posições. A notação $O(1)$ expressa justamente essa constância: o tempo da operação permanece limitado por uma constante, independentemente de quantos elementos o vetor contenha. Por isso, o acesso indexado é considerado uma operação de referência quando se deseja o menor custo possível de recuperação de dados.

## Complexidade de algoritmos

A análise de complexidade permite comparar o desempenho de algoritmos à medida que o tamanho da entrada cresce. Quando dois algoritmos têm ordens de crescimento diferentes, essa comparação revela qual deles escala melhor. Um algoritmo O(n log n) é assintoticamente mais rápido que um O(n²), pois, para entradas grandes, a função $n \log n$ cresce bem mais lentamente que $n^2$. Isso significa que, a partir de um certo tamanho de entrada, o algoritmo quadrático se torna inevitavelmente mais lento, independentemente das constantes envolvidas em cada implementação. Essa diferença tem consequências práticas importantes. Um algoritmo com complexidade $O(n \log n)$ consegue processar entradas muito maiores em tempo razoável, enquanto um algoritmo $O(n^2)$ rapidamente se torna inviável à medida que os dados aumentam. Por isso, a notação assintótica é uma ferramenta fundamental para escolher entre abordagens distintas para um mesmo problema. Outro resultado importante envolve a operação de busca. A busca binária em um vetor ordenado leva tempo $O(\log n)$, o que a torna extremamente eficiente mesmo para vetores muito grandes. Esse custo logarítmico é possível porque, a cada passo, o algoritmo reduz pela metade o espaço de busca, aproveitando o fato de que o vetor está ordenado.

## Complexidade de algoritmos

A análise de algoritmos busca medir quanto recurso um algoritmo consome à medida que a entrada cresce. Para isso, utilizamos a notação O grande, que é a ferramenta central desse estudo.

- A notação O grande descreve um limite superior assintótico para o crescimento do custo de um algoritmo.
- Esse limite é assintótico porque se refere ao comportamento do custo quando o tamanho da entrada tende a valores muito grandes.
- Ele é um limite superior porque garante que o custo do algoritmo não cresce mais rápido do que a função indicada, até constantes multiplicativas.

Em outras palavras, dizer que um algoritmo tem custo $O(f(n))$ significa que, para entradas suficientemente grandes, o custo real fica limitado por um múltiplo de $f(n)$. Assim, a notação O grande permite comparar algoritmos de forma abstrata, ignorando detalhes de implementação e focando na taxa de crescimento do custo.
