## Espaços vetoriais

Para que um conjunto seja considerado um subespaço vetorial, ele deve satisfazer condições específicas que garantem sua estrutura interna coerente com o espaço vetorial que o contém. A tabela a seguir organiza essas condições essenciais.

| Condição | Descrição |
| --- | --- |
| Conter o vetor nulo | O subespaço vetorial precisa conter o vetor nulo. |
| Fechamento para soma | A soma de dois elementos do subespaço deve permanecer no subespaço. |
| Fechamento para multiplicação por escalar | A multiplicação de um elemento do subespaço por um escalar deve resultar em um elemento do subespaço. |

Essas três exigências trabalham em conjunto para caracterizar um subespaço vetorial. A presença do vetor nulo assegura que o conjunto não seja vazio, enquanto as propriedades de fechamento garantem que as operações realizadas dentro do subespaço não produzam elementos externos a ele.

## Estequiometria

A estequiometria é o ramo da química que lida com as relações quantitativas entre as substâncias que participam de uma reação. Para trabalhar com essas relações, é fundamental saber expressar a composição de um composto de forma adequada. A fórmula mínima dá a proporção mais simples entre os átomos de um composto, indicando quantos átomos de cada elemento existem na menor razão de números inteiros possível. A partir das fórmulas, podemos quantificar a matéria por meio do conceito de mol. Um mol contém aproximadamente $6{,}022 \times 10^{23}$ entidades, o número de Avogadro. Essas entidades podem ser átomos, moléculas, íons ou outras partículas elementares, e é essa contagem que permite conectar a escala microscópica à escala macroscópica das massas medidas em laboratório. Quando uma reação é realizada, é natural comparar a quantidade de produto obtida com a quantidade que se esperava obter. O rendimento real, medido experimentalmente, geralmente difere do rendimento teórico, calculado a partir da estequiometria da reação. Para expressar essa comparação de forma padronizada, define-se o rendimento percentual pela razão entre esses dois valores, multiplicada por cem:

$$\text{Rendimento percentual} = \frac{\text{rendimento real}}{\text{rendimento teórico}} \times 100$$

Observe como esses três conceitos se articulam em um mesmo problema prático. Primeiro, a fórmula mínima descreve a proporção entre os átomos da substância de interesse. Em seguida, o número de Avogadro permite converter essa proporção em quantidades de mols, que são a linguagem natural das contas estequiométricas. Por fim, o rendimento percentual avalia o resultado experimental da reação, comparando o que foi efetivamente produzido com o que a teoria previa. Assim, a descrição da composição, a contagem das entidades e a avaliação do desempenho da reação formam um conjunto coerente de ferramentas para o estudo quantitativo das transformações químicas.

## Monopólio

O monopólio é a estrutura de mercado em que uma única empresa é a ofertante de um bem ou serviço sem substitutos próximos. Nessa situação, o monopolista enfrenta toda a curva de demanda do mercado e, portanto, tem poder para influenciar o preço por meio da quantidade que produz. A decisão de produção do monopolista segue o princípio fundamental de que ele maximiza o lucro produzindo onde a receita marginal é igual ao custo marginal, ou seja, no ponto em que $RMg = CMg$. Como a receita marginal de um monopolista é menor que o preço, ele cobrará um valor superior ao custo marginal na quantidade escolhida. Um caso particularmente importante é o monopólio natural, que surge quando uma única empresa atende o mercado com custo médio menor que várias empresas. Isso ocorre tipicamente quando existem economias de escala tão expressivas que a produção concentrada em uma só firma é mais eficiente do que a produção dividida entre múltiplas concorrentes. Exemplos comuns incluem serviços de utilidade pública, como distribuição de água e energia elétrica. Nesses casos, a duplicação de infraestrutura elevaria os custos totais do setor, de modo que a presença de um único produtor com custos médios decrescentes se mostra a forma mais econômica de organizar o mercado.

## Algoritmos de ordenação

Os algoritmos de ordenação são um dos tópicos centrais no estudo de estruturas de dados, e dois deles merecem destaque pela eficiência que apresentam. Entre os pontos principais, podemos listar:

- O heapsort ordena em tempo $O(n \log n)$ usando memória adicional constante.
- O merge sort divide o vetor ao meio, ordena cada metade e intercala as duas, em tempo $O(n \log n)$.

O heapsort é interessante porque alcança a complexidade $O(n \log n)$ sem precisar de espaço extra proporcional ao tamanho da entrada, pois sua memória adicional é constante. Isso o torna uma escolha natural quando os recursos de armazenamento são limitados. Já o merge sort segue uma estratégia divisão e conquista: ele divide o vetor ao meio, ordena cada metade e, por fim, intercala as duas metades ordenadas. Essa abordagem também garante o tempo $O(n \log n)$. Comparando os dois, ambos asseguram a mesma ordem de complexidade no tempo, mas diferem no uso de memória: o heapsort trabalha com memória adicional constante, enquanto o merge sort, ao dividir e intercalar, requer estrutura auxiliar para as operações de intercalação. Assim, a escolha entre eles depende do contexto e das restrições de cada aplicação.
