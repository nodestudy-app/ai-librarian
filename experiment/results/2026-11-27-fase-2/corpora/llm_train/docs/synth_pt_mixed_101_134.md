## Complexidade de algoritmos

A análise de complexidade busca estimar quanto tempo um algoritmo gasta em função do tamanho $n$ da entrada. A notação $O$ descreve o comportamento assintótico desse tempo, ou seja, como ele cresce quando $n$ aumenta. O caso dos laços aninhados é um exemplo típico dessa análise, como mostra a tabela a seguir.

| Estrutura do algoritmo | Tempo resultante |
|---|---|
| Laço simples sobre $n$ elementos | proporcional a $n$ |
| Dois laços aninhados sobre $n$ elementos | $O(n^2)$ |

Quando um laço externo percorre os $n$ elementos e, para cada um deles, um laço interno também percorre os $n$ elementos, o trabalho total se acumula em cada iteração do laço externo. Dois laços aninhados sobre $n$ elementos levam tempo $O(n^2)$, pois o laço interno executa $n$ vezes para cada uma das $n$ execuções do laço externo. Esse crescimento quadrático é o ponto central a reter: a estrutura de laços aninhados determina diretamente a ordem de magnitude do tempo de execução.

## Espaços vetoriais

Um espaço vetorial de dimensão finita pode ser descrito por meio de suas bases, que são conjuntos de vetores que geram o espaço de modo independente. Um resultado fundamental da teoria garante que, escolhidas quaisquer duas bases de um mesmo espaço vetorial de dimensão finita, elas terão necessariamente o mesmo número de elementos. Esse número comum a todas as bases recebe o nome de dimensão do espaço vetorial. Assim, a dimensão é uma característica intrínseca do espaço, e não depende da base escolhida para representá-lo. Por exemplo, se uma base de um espaço possui três vetores, qualquer outra base desse mesmo espaço também possuirá exatamente três vetores, e diremos que a dimensão do espaço é $3$. As transformações lineares são funções entre espaços vetoriais que preservam as operações de soma e de produto por escalar. Dada uma transformação linear $T: V \to W$, é natural perguntar quais vetores do espaço de partida são levados ao vetor nulo do espaço de chegada. O núcleo de uma transformação linear é justamente o conjunto dos vetores levados ao vetor nulo, ou seja, $\text{nuc}(T) = \{v \in V : T(v) = 0\}$. O núcleo é, portanto, um subconjunto do domínio da transformação, e seu estudo está intimamente ligado à noção de dimensão dos espaços envolvidos.

## Complexidade de algoritmos

A análise de algoritmos busca descrever o custo de execução de um algoritmo em função do tamanho $n$ da entrada. Para isso, utiliza-se a notação assintótica, que descreve o comportamento do custo quando $n$ cresce sem limite. Nessa notação, constantes multiplicativas e termos de menor ordem são ignorados, de modo que, por exemplo, uma função como $3n^2 + 5n + 2$ é tratada simplesmente como $O(n^2)$. Essa simplificação permite comparar algoritmos pelo seu ritmo de crescimento, e não por detalhes de implementação. A tabela a seguir organiza os pontos essenciais desta seção.

| Aspecto | Enunciado | Consequência prática |
|---|---|---|
| Notação assintótica | Constantes multiplicativas e termos de menor ordem são ignorados | A comparação entre algoritmos depende apenas da ordem de crescimento |
| Acesso a vetor | Acessar um elemento de um vetor pelo índice leva tempo constante, $O(1)$ | O tempo dessa operação não depende do tamanho do vetor |
| Comparação de ordens | Um algoritmo $O(n \log n)$ é assintoticamente mais rápido que um $O(n^2)$ | Para entradas grandes, a diferença de crescimento domina qualquer constante |

O acesso a um elemento de um vetor pelo índice merece destaque, pois leva tempo constante, isto é, $O(1)$. Isso significa que, independentemente de o vetor ter dez ou dez milhões de posições, o tempo para localizar um elemento conhecendo seu índice é o mesmo. Essa operação é um exemplo natural de custo constante que a notação assintótica captura de forma direta. Já a comparação entre ordens de crescimento mostra o efeito prático de ignorar constantes e termos menores. Um algoritmo $O(n \log n)$ é assintoticamente mais rápido que um $O(n^2)$, pois $n \log n$ cresce mais lentamente que $n^2$ quando $n$ tende ao infinito. Assim, mesmo que constantes ocultas favoreçam temporariamente o algoritmo quadrático para entradas pequenas, o algoritmo $O(n \log n)$ se torna mais rápido à medida que o tamanho da entrada aumenta.

## Regressão linear

A regressão linear busca descrever a relação entre uma variável resposta e um conjunto de variáveis explicativas por meio de uma função linear nos coeficientes. O método dos mínimos quadrados escolhe os coeficientes que minimizam a soma dos quadrados dos resíduos, ou seja, as diferenças entre os valores observados e os valores ajustados pelo modelo. Para um modelo com coeficientes $\beta_0, \beta_1, \ldots, \beta_p$, os estimadores são obtidos resolvendo o problema de minimização

$$\min_{\beta_0, \beta_1, \ldots, \beta_p} \sum_{i=1}^{n} \left( y_i - \beta_0 - \beta_1 x_{i1} - \cdots - \beta_p x_{ip} \right)^2.$$

Ao derivar essa soma em relação a cada coeficiente e igualar as derivadas a zero, obtém-se um sistema de equações cuja solução fornece os coeficientes de mínimo quadrático. Quanto menor a soma dos quadrados dos resíduos, mais próximos os valores ajustados estão dos valores observados. Um ponto de atenção no ajuste é a relação entre as próprias variáveis explicativas. Quando existe multicolinearidade forte entre regressores, as colunas da matriz de planejamento tornam-se quase dependentes entre si, e isso aumenta a variância das estimativas dos coeficientes. Com variâncias grandes, os coeficientes estimados tornam-se instáveis, podendo variar muito diante de pequenas mudanças nos dados, o que dificulta a interpretação dos efeitos individuais dos regressores. Por fim, é essencial distinguir associação de causalidade. A correlação entre duas variáveis não implica que uma cause a outra, pois a relação observada pode decorrer de fatores comuns ou até do acaso. Assim, mesmo um modelo linear bem ajustado, com resíduos pequenos, descreve associação, e não relação de causa e efeito entre as variáveis.
