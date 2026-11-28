## Custos de produção

A distinção entre curto e longo prazo é fundamental para a análise dos custos de produção. No curto prazo, o custo fixo não varia com a quantidade produzida, permanecendo constante independentemente do nível de output da firma. A tabela a seguir organiza essa distinção entre os horizontes de análise.

| Horizonte | Comportamento dos custos |
|---|---|
| Curto prazo | O custo fixo não varia com a quantidade produzida |
| Longo prazo | Todos os custos são variáveis |

No longo prazo, por outro lado, todos os custos são variáveis, pois a firma tem tempo suficiente para ajustar todos os seus fatores de produção. Isso significa que a rigidez observada no curto prazo desaparece quando o horizonte de planejamento se amplia. A conexão entre os dois fatos evidencia que a classificação de um custo como fixo ou variável depende do horizonte temporal considerado. Um custo que não se altera com a produção no curto prazo torna-se ajustável quando a firma pode reorganizar integralmente sua estrutura. Assim, a análise de custos deve sempre levar em conta o prazo em questão, pois é ele que determina quais custos podem ou não variar com a quantidade produzida.

## Teoria dos jogos

A Teoria dos jogos estuda situações em que o resultado para cada participante depende das escolhas de todos. O conceito central desta seção é o de estratégia estritamente dominante.

| Conceito | Definição |
| --- | --- |
| Estratégia | Plano de ação disponível a um jogador. |
| Estratégia estritamente dominante | Aquela que rende mais que qualquer outra, seja qual for a escolha dos demais. |

Uma estratégia é estritamente dominante quando rende mais que qualquer outra, seja qual for a escolha dos demais. Em outras palavras, se um jogador dispõe de tal estratégia, ela produz uma recompensa maior do que a de cada alternativa, independentemente do que os outros jogadores decidam fazer. A comparação é feita entre as recompensas obtidas, e a superioridade deve valer para toda combinação possível de escolhas dos demais jogadores. Assim, a dominância estrita é uma propriedade que não depende do comportamento dos adversários, pois a estratégia dominante permanece superior em qualquer circunstância prevista pelo jogo.

## Complexidade de algoritmos

A análise de complexidade de algoritmos permite estimar quanto tempo um algoritmo leva para ser executado em função do tamanho $n$ da entrada. A notação $O$ descreve o comportamento assintótico desse tempo, ou seja, como ele cresce quando $n$ aumenta. Um exemplo clássico é a busca binária. Quando o vetor está ordenado, é possível descartar metade dos elementos a cada comparação, e por isso a busca binária em um vetor ordenado leva tempo $O(\log n)$. Esse crescimento lento torna o método muito eficiente mesmo para entradas grandes. Em contraste, considere um algoritmo com dois laços aninhados, cada um percorrendo $n$ elementos. Para cada iteração do laço externo, o laço interno executa $n$ passos, de modo que dois laços aninhados sobre $n$ elementos levam tempo $O(n^2)$. O tempo cresce, portanto, de forma quadrática com o tamanho da entrada. Comparar essas duas ordens de grandeza mostra a importância da complexidade: enquanto $O(\log n)$ cresce muito lentamente, $O(n^2)$ cresce rapidamente, o que faz uma grande diferença no desempenho prático dos algoritmos.

## Regressão linear

A regressão linear é uma das ferramentas mais fundamentais da estatística e do aprendizado de máquina, mas sua correta interpretação exige atenção a alguns pontos essenciais que afetam a qualidade das estimativas obtidas.

- O $R^2$ é a fração da variância de $y$ explicada pelo modelo, servindo como medida do ajuste.
- A omissão de uma variável relevante correlacionada com os regressores causa viés nos coeficientes estimados.
- A multicolinearidade forte entre regressores aumenta a variância das estimativas dos coeficientes.

Comecemos pelo $R^2$, também chamado de coeficiente de determinação. Ele mede a qualidade do ajuste do modelo: um valor próximo de 1 indica que o modelo consegue explicar grande parte da variabilidade da resposta, enquanto um valor próximo de 0 indica que o modelo explica pouca coisa. Em termos práticos, ao relatar resultados de uma regressão, o $R^2$ é a primeira medida que se olha para avaliar o quão bem o modelo se ajusta aos dados. Um problema sério que pode comprometer a interpretação dos coeficientes é a omissão de variáveis relevantes. Se uma variável que realmente afeta a resposta for deixada de fora do modelo e, além disso, for correlacionada com os regressores incluídos, os coeficientes estimados ficarão enviesados. Isso significa que as estimativas não terão, em média, os valores verdadeiros dos parâmetros, mesmo com muitas observações disponíveis. Outro problema comum é a multicolinearidade, que ocorre quando os regressores são fortemente correlacionados entre si. Nesse caso, torna-se difícil separar o efeito individual de cada variável, e a consequência direta é o aumento da variância das estimativas dos coeficientes, tornando-os menos precisos e menos confiáveis. Em resumo, ao ajustar um modelo de regressão linear, deve-se sempre examinar o $R^2$ para avaliar o ajuste, incluir todas as variáveis relevantes para evitar viés e verificar a correlação entre os regressores para controlar a variância das estimativas.
