## A célula

A célula é a unidade estrutural e funcional dos seres vivos, e seu estudo começa pela distinção entre os dois grandes tipos de organização celular. Nas células procarióticas, o material genético fica disperso no citoplasma, pois elas não têm núcleo delimitado por membrana. Nas células eucarióticas, ao contrário, o núcleo é envolvido por uma membrana que o separa do restante da célula. Independentemente do tipo, toda célula precisa produzir proteínas, e essa tarefa cabe aos ribossomos, que são as estruturas responsáveis pela síntese proteica. Podemos representar a produção de proteínas de forma simplificada pela seguinte expressão:

$$\text{aminoácidos} \xrightarrow{\text{ribossomos}} \text{proteínas}$$

Essa equação deixa claro que os ribossomos atuam como o local onde os aminoácidos são organizados em proteínas. O número de proteínas produzidas pode ser pensado como proporcional à atividade dos ribossomos, o que se expressa por:

$$P = k \cdot R$$

em que $P$ representa a quantidade de proteínas sintetizadas, $R$ a atividade dos ribossomos e $k$ um fator de proporcionalidade. Além da produção de proteínas, algumas células realizam a produção de seu próprio alimento por meio da fotossíntese. Os cloroplastos, organelas presentes em plantas e algas, são as estruturas que realizam a fotossíntese. Assim, comparando os tipos celulares, observamos que a ausência de núcleo delimitado por membrana define as procarióticas, enquanto a presença de organelas membranosas, como os cloroplastos, caracteriza as eucarióticas. Em síntese, a célula organiza suas funções essenciais em estruturas específicas: o material genético no núcleo quando existe, a síntese de proteínas nos ribossomos e, nas plantas e algas, a fotossíntese nos cloroplastos.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com a mesma probabilidade de sucesso $p$. A probabilidade de obtermos exatamente $k$ sucessos nessas $n$ provas é dada por $P(X = k) = \binom{n}{k} \cdot p^k \cdot (1-p)^{n-k}$, em que $\binom{n}{k}$ conta de quantas maneiras os $k$ sucessos podem ser escolhidos entre as $n$ provas. Esse resultado combina a contagem das disposições possíveis dos sucessos com a probabilidade de cada disposição específica, que envolve $k$ fatores $p$ e $n-k$ fatores $1-p$. Além da probabilidade pontual, é importante conhecer a dispersão da distribuição. A variância de uma variável aleatória com distribuição binomial é $\operatorname{Var}(X) = n \cdot p \cdot (1-p)$, o que mostra que a variabilidade cresce com o número de provas, mas depende também de quão próximo $p$ está de $1/2$. Outra propriedade útil diz respeito à combinação de variáveis binomiais. Se $X_1, X_2, \ldots, X_m$ são variáveis binomiais independentes, todas com o mesmo parâmetro $p$, mas possivelmente com números de provas diferentes $n_1, n_2, \ldots, n_m$, então a soma $X_1 + X_2 + \cdots + X_m$ também segue uma distribuição binomial, com o mesmo $p$ e com número de provas igual a $n_1 + n_2 + \cdots + n_m$. Em outras palavras, a soma de binomiais independentes com o mesmo $p$ é binomial, com $n$ igual à soma dos $n$ individuais. Essa propriedade é frequentemente útil quando agrupamos provas de diferentes fontes que compartilham a mesma probabilidade de sucesso.

## A célula

A célula é o local onde ocorrem processos fundamentais para a manutenção da vida, e compreender esses processos exige conhecer os mecanismos de transporte através da membrana e as reações metabólicas que geram energia. Um desses mecanismos é a osmose, na qual a água atravessa uma membrana semipermeável em direção ao meio mais concentrado em soluto. Podemos raciocinar sobre isso comparando a concentração de soluto nos dois lados da membrana. Se $C_1$ é a concentração de soluto no lado de dentro da célula e $C_2$ a concentração no meio externo, o movimento líquido de água ocorre de modo a atenuar a diferença entre elas, o que pode ser expresso por

$$\Delta C = C_2 - C_1$$

Quando $\Delta C > 0$, o meio externo é o mais concentrado em soluto, e a água flui para fora da célula; quando $\Delta C < 0$, a água flui para dentro. Em ambos os casos, a água se desloca sempre em direção ao meio mais concentrado em soluto, atravessando a membrana semipermeável. Quanto ao metabolismo energético, nas células eucarióticas o ciclo de Krebs e a cadeia respiratória ocorrem nas mitocôndrias. Assim, enquanto a osmose regula o movimento de água através da membrana, as mitocôndrias abrigam as reações responsáveis pela produção de energia, mostrando como estruturas celulares distintas participam de funções complementares.

## Complexidade de algoritmos

A análise de complexidade permite comparar o desempenho de algoritmos quando o tamanho da entrada cresce. Dois resultados fundamentais dessa análise estão resumidos na tabela a seguir.

| Propriedade | Enunciado |
|---|---|
| Comparação assintótica | Um algoritmo $O(n \log n)$ é assintoticamente mais rápido que um $O(n^2)$. |
| Acesso em vetor | Acessar um elemento de um vetor pelo índice leva tempo constante, $O(1)$. |

A comparação assintótica significa que, para entradas suficientemente grandes, o algoritmo $O(n \log n)$ tende a executar mais rapidamente que o $O(n^2)$, pois a função $n \log n$ cresce mais devagar que $n^2$. Já o acesso a um elemento de vetor pelo índice é uma operação que não depende do tamanho do vetor: custa sempre o mesmo tempo, caracterizando a complexidade constante $O(1)$. Em conjunto, esses dois resultados ilustram como a notação assintótica descreve tanto o crescimento do custo de algoritmos inteiros quanto o custo de operações elementares sobre estruturas de dados.
