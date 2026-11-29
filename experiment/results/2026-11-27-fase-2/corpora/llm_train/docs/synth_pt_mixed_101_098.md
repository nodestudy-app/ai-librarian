## Equilíbrio químico

O equilíbrio químico é um estado dinâmico em que as velocidades das reações direta e inversa se tornam iguais, e o estudo de como esse estado responde a perturbações externas é fundamental para o controle de processos químicos. Quando se aumenta a concentração de um reagente, o sistema responde consumindo parte dessa substância adicionada, o que desloca o equilíbrio no sentido dos produtos. Esse comportamento mostra que a composição da mistura em equilíbrio depende diretamente das quantidades relativas das espécies presentes, de modo que manipular as concentrações é uma estratégia eficaz para favorecer a formação dos produtos desejados. Outro fator importante é a presença de um catalisador, que acelera a chegada ao equilíbrio sem alterar sua posição. Isso ocorre porque o catalisador atua igualmente sobre as velocidades das reações direta e inversa, permitindo que o sistema atinja o estado de equilíbrio em um tempo menor, mas sem modificar as proporções finais entre reagentes e produtos. Assim, o catalisador é uma ferramenta valiosa quando se deseja apenas tornar o processo mais rápido, sem alterar o rendimento do equilíbrio. Nas reações gasosas, a pressão também exerce influência sobre a posição de equilíbrio. Quando se aumenta a pressão reduzindo o volume do recipiente, o equilíbrio se desloca para o lado com menos mols de gás, pois o sistema busca diminuir o número total de moléculas gasosas e, com isso, aliviar o efeito da perturbação. Essa relação entre pressão, volume e deslocamento do equilíbrio permite ajustar as condições experimentais para favorecer o lado da reação de maior interesse industrial ou laboratorial.

## Algoritmos de ordenação

Os algoritmos de ordenação podem ser comparados quanto ao tempo de execução e ao uso de memória. O heapsort se destaca por ordenar em tempo $O(n \log n)$ usando memória adicional constante, o que o torna um algoritmo de ordenação in-place. Para entender esse limite de tempo, observe que a construção do heap custa tempo linear e que cada uma das $n$ extrações do elemento máximo custa $O(\log n)$, pois a altura do heap é $O(\log n)$. Logo, o tempo total satisfaz

$$
T(n) = O(n) + n \cdot O(\log n) = O(n \log n).
$$

Como o heapsort rearranja os elementos dentro do próprio vetor, apenas um número constante de variáveis auxiliares é necessário, o que explica o uso de memória adicional constante. Outra propriedade importante para classificar algoritmos de ordenação é a estabilidade. Um algoritmo de ordenação é estável quando preserva a ordem relativa de elementos com chaves iguais. Essa noção é relevante quando os registros possuem chaves iguais mas campos adicionais distintos, pois a estabilidade garante que a ordem previamente estabelecida entre esses registros não seja alterada pela ordenação.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta que permite conectar a estimação de parâmetros à tomada de decisão estatística, pois a relação entre intervalos de confiança e testes de hipóteses é direta e complementar.

- Um intervalo de 95% para a diferença entre duas médias que não contém zero corresponde a rejeitar a igualdade das médias ao nível de 5%.
- Com variância conhecida, o intervalo de 95% para a média é a média amostral mais ou menos $1{,}96 \cdot \sigma/\sqrt{n}$.

A primeira afirmação mostra que construir um intervalo de confiança e realizar um teste de hipóteses são procedimentos equivalentes: se o valor zero, que representa a hipótese nula de igualdade das médias, fica fora do intervalo, então o teste rejeita essa hipótese exatamente ao nível de 5%. Em outras palavras, a decisão do teste pode ser lida diretamente do intervalo, sem necessidade de refazer os cálculos. A segunda afirmação fornece a forma explícita do intervalo quando o desvio-padrão populacional $\sigma$ é conhecido. Nesse caso, o centro do intervalo é a média amostral, e a margem de erro é dada por $1{,}96 \cdot \sigma/\sqrt{n}$, que diminui à medida que o tamanho da amostra $n$ aumenta. Assim, amostras maiores produzem intervalos mais estreitos e, consequentemente, decisões mais precisas ao aplicar a equivalência com o teste descrita acima.

## Algoritmos de ordenação

Entre os algoritmos de ordenação, é importante distinguir aqueles baseados em comparação daqueles que exploram propriedades específicas dos dados. O counting sort é um exemplo do segundo grupo: ele ordena inteiros de um intervalo pequeno em tempo linear, sem comparar elementos entre si. Isso significa que sua eficiência não está sujeita ao limite típico dos algoritmos por comparação, pois o método explora diretamente a estrutura dos valores para posicioná-los na saída. A tabela a seguir resume esses dois algoritmos.

| Algoritmo | Estratégia | Complexidade |
| --- | --- | --- |
| Counting sort | Ordena inteiros de um intervalo pequeno sem comparar elementos | Tempo linear |
| Quicksort | Baseado em comparação e divisão do problema | Tempo médio $O(n \log n)$, pior caso $O(n^2)$ |

O quicksort, por sua vez, é um algoritmo baseado em comparação amplamente utilizado na prática. Seu tempo médio de execução é $O(n \log n)$, o que o torna muito eficiente na maioria das entradas reais. Contudo, seu pior caso tem complexidade $O(n^2)$, o que pode ocorrer dependendo da escolha dos pivôs e da distribuição dos dados. Ao comparar os dois, percebe-se que o counting sort consegue tempo linear justamente por não comparar elementos, enquanto o quicksort aceita qualquer tipo de dado comparável, mas paga com o risco do pior caso quadrático.
