## Complexidade de algoritmos

A análise de complexidade de algoritmos busca descrever o comportamento do tempo de execução à medida que o tamanho da entrada cresce. Para isso, utiliza-se a notação assintótica, que se concentra no crescimento dominante do custo. Nessa notação, constantes multiplicativas e termos de menor ordem são ignorados. Isso significa que, ao expressar o custo de um algoritmo, apenas o termo de maior crescimento permanece relevante na notação final. A tabela a seguir organiza esses dois pontos fundamentais.

| Aspecto | O que estabelece |
| --- | --- |
| Notação assintótica | Constantes multiplicativas e termos de menor ordem são ignorados |
| Acesso a vetor | Acessar um elemento de um vetor pelo índice leva tempo constante, $O(1)$ |

O fato de o acesso a um elemento de um vetor pelo índice levar tempo constante, $O(1)$, é um exemplo direto de como a notação assintótica descreve o custo de uma operação. Como o tempo não depende do tamanho do vetor, o custo é expresso simplesmente como $O(1)$, sem qualquer dependência de uma variável de entrada. Assim, a ignorância de constantes e termos de menor ordem e o custo constante de acesso indexado a vetores se conectam: ambos mostram como a notação assintótica descreve o custo de operações de forma simplificada e focada no crescimento essencial.

## Ácidos e bases

O estudo dos ácidos e das bases ocupa lugar central na química das soluções aquosas, e duas ideias fundamentais organizam esse campo de conhecimento. A primeira delas diz respeito à escala de acidez. Em meio aquoso, as grandezas pH e pOH não são independentes: a 25 °C, a soma do pH e do pOH de uma solução aquosa é 14, ou seja, $\text{pH} + \text{pOH} = 14$. Esse resultado permite converter um valor no outro de imediato, de modo que conhecer o pH de uma solução a essa temperatura equivale a conhecer também o seu pOH. Assim, uma solução com pH igual a 3 terá, necessariamente, pOH igual a 11. A segunda ideia fundamental é a definição de Brønsted-Lowry, que caracteriza ácidos e bases pelo comportamento em relação ao próton. Segundo Brønsted-Lowry, um ácido é um doador de prótons e uma base é um receptor de prótons. Essa definição destaca a transferência de um próton de uma espécie a outra como o processo essencial da química ácido-base. Combinando as duas ideias, o estudante dispõe de um critério para classificar as espécies químicas envolvidas em uma reação e, ao mesmo tempo, de uma relação quantitativa que descreve o meio aquoso a 25 °C.

## Complexidade de algoritmos

A análise de complexidade de algoritmos busca medir o custo de execução em função do tamanho da entrada $n$. Entre as formas de análise, destaca-se a complexidade de pior caso, que considera a entrada mais desfavorável de cada tamanho. Isso significa que, para cada valor de $n$, avaliamos o instância que faz o algoritmo trabalhar ao máximo, garantindo um limite superior para o tempo de execução.

- O pior caso analisa, para cada tamanho $n$, a entrada mais desfavorável possível.
- A notação assintótica permite comparar classes de algoritmos, como $O(n \log n)$ e $O(n^2)$.
- Um algoritmo $O(n \log n)$ é assintoticamente mais rápido que um $O(n^2)$.

A comparação entre essas classes é fundamental na prática. Quando $n$ cresce, a diferença entre $n \log n$ e $n^2$ se torna cada vez maior, de modo que o algoritmo da classe $O(n \log n)$ eventualmente supera o da classe $O(n^2)$, independentemente das constantes envolvidas. É justamente por isso que dizemos que a superioridade é assintótica: ela se manifesta quando o tamanho da entrada tende a valores grandes. Assim, ao projetar soluções, o pior caso oferece uma garantia de desempenho, enquanto a análise assintótica orienta a escolha entre algoritmos de classes distintas.

## Ácidos e bases

O estudo dos ácidos e das bases envolve grandezas que permitem caracterizar a acidez de uma solução de forma quantitativa. A principal delas é o pH, definido como o logaritmo negativo, na base dez, da concentração de íons H⁺, ou seja, $\text{pH} = -\log_{10}[\text{H}^+]$. Essa definição mostra que pequenas variações de pH correspondem a variações significativas na concentração de íons hidrogênio, o que explica a importância de controlar essa grandeza em muitos contextos. Um recurso importante para esse controle é a solução tampão, cujo comportamento pode ser resumido nos pontos a seguir.

- Uma solução tampão resiste a variações de pH quando se adiciona um pouco de ácido ou de base.
- Essa resistência significa que o pH da solução se mantém praticamente estável mesmo após a introdução de pequenas quantidades de ácido ou de base.

Em outras palavras, mesmo que o sistema receba um pouco de ácido ou de base, seu pH permanece essencialmente inalterado. Essa estabilidade é valiosa justamente porque o pH depende da concentração de íons H⁺ de maneira logarítmica: sem um mecanismo de resistência, a adição de ácido ou de base alteraria essa concentração e, por consequência, o valor do pH. Assim, a definição do pH e o comportamento das soluções tampão se conectam naturalmente, pois o tampão atua preservando o valor de uma grandeza definida a partir da concentração de íons H⁺.
