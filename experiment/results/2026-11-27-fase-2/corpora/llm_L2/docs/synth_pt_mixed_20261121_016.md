## Regressão linear

A regressão linear é frequentemente utilizada para estudar a relação entre variáveis quantitativas, e a correlação mede a força e a direção da associação linear entre elas. Um ponto essencial deve ficar claro desde o início:

- Correlação entre duas variáveis não implica que uma cause a outra.
- A associação observada entre as variáveis não autoriza, por si só, qualquer conclusão de causa e efeito.

Isso significa que, mesmo que duas variáveis apresentem correlação forte, não se pode concluir que mudanças em uma delas provocam mudanças na outra. A associação observada pode surgir por outras razões, sem que exista relação de causa e efeito entre as variáveis estudadas. Portanto, ao interpretar resultados de uma análise de regressão, é preciso cuidado: a existência de correlação indica apenas que as variáveis variam juntas de alguma forma, e não que uma delas seja a causa da outra.

## Algoritmos de ordenação

Ordenar uma sequência de elementos é uma das tarefas mais fundamentais da computação, e os algoritmos que realizam essa tarefa podem ser classificados de acordo com a técnica que utilizam. Quando a única informação disponível para decidir a posição relativa de dois elementos é o resultado de uma comparação entre eles, dizemos que o algoritmo é baseado em comparações. Para essa classe de algoritmos, existe um limite inferior fundamental: toda ordenação baseada em comparações faz $\Omega(n \log n)$ comparações no pior caso. Esse resultado decorre do fato de que existem $n!$ permutações possíveis da entrada, e cada comparação pode reduzir o espaço de possibilidades em no máximo um fator de dois, exigindo assim $\log_2(n!) = \Omega(n \log n)$ comparações. Consequentemente, algoritmos como o merge sort e o heap sort, que realizam $O(n \log n)$ comparações, são assintoticamente ótimos dentro do modelo de comparações, pois nenhum algoritmo dessa classe pode fazer menos que $\Omega(n \log n)$ comparações no pior caso.

## Circuitos elétricos

Considere um circuito elétrico formado por uma fonte de tensão e resistores conectados em série, de modo que todos os elementos sejam percorridos pela mesma corrente. Em um circuito em série, a corrente é a mesma em todos os elementos, pois não há nós intermediários pelos quais a carga possa se dividir. Essa observação é o ponto de partida para analisar o comportamento das tensões no circuito. A ferramenta fundamental para essa análise é a lei das malhas de Kirchhoff. Pela lei das malhas de Kirchhoff, a soma das tensões ao longo de uma malha fechada é zero. Aplicando essa lei a um circuito com uma fonte de tensão $V$ e $n$ resistores em série, obtemos

$$V - \sum_{k=1}^{n} V_k = 0,$$

em que $V_k$ é a tensão sobre o $k$-ésimo resistor. Como a mesma corrente $i$ atravessa cada resistor, cada tensão parcial pode ser escrita em termos da resistência correspondente, o que permite reescrever a equação da malha como

$$V = \sum_{k=1}^{n} R_k \, i = i \sum_{k=1}^{n} R_k.$$

Esse resultado mostra que o circuito inteiro se comporta, do ponto de vista da fonte, como um único resistor cuja resistência é a soma das resistências individuais. Em outras palavras, resistores em série somam suas resistências, e a resistência equivalente do circuito é dada por

$$R_{\text{eq}} = \sum_{k=1}^{n} R_k.$$

Assim, os três fatos se conectam de forma natural: a igualdade da corrente em todos os elementos decorre da conexão em série, a lei das malhas relaciona a tensão da fonte às tensões parciais, e a combinação dessas ideias produz a soma das resistências como resistência equivalente.

## Algoritmos de ordenação

Um algoritmo de ordenação é estável quando preserva a ordem relativa de elementos com chaves iguais. Essa noção é importante porque, em muitos contextos, os registros possuem informações adicionais além da chave pela qual se ordena. Se dois elementos têm a mesma chave, a estabilidade garante que aquele que aparecia antes na entrada permanece antes na saída. Para entender por que isso pode ser desejável, suponha que uma sequência já ordenada por uma chave secundária seja reordenada por uma chave primária. Se o algoritmo for estável, a ordenação anterior permanece preservada dentro de cada grupo de chaves iguais, pois a ordem relativa dos elementos não se altera. De forma geral, se $i < j$ e as chaves satisfazem $k_i = k_j$, então, após a ordenação estável, o elemento de índice $i$ ainda precede o de índice $j$ na saída.

$$\text{se } i < j \text{ e } k_i = k_j, \text{ então } \pi(i) < \pi(j)$$

na permutação $\pi$ que descreve a saída. Já o counting sort segue uma estratégia diferente dos algoritmos baseados em comparações: ele ordena inteiros de um intervalo pequeno em tempo linear sem comparar elementos. Em vez de decidir a posição de cada elemento por meio de comparações, ele explora o conhecimento prévio do intervalo dos valores para determinar diretamente onde cada um deve ficar na saída.
