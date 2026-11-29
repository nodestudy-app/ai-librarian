## A célula

A divisão celular é o processo pelo qual as células se reproduzem, e ela ocorre de duas formas principais: a mitose e a meiose.

- Na mitose, uma célula se divide em duas células filhas com o mesmo número de cromossomos da célula original.
- Na meiose, o processo produz quatro células com metade do número de cromossomos da célula original.

Essas duas formas de divisão cumprem papéis distintos no organismo. Na mitose, cada célula filha recebe uma cópia completa do material genético, de modo que o número de cromossomos é preservado de uma geração celular para a outra. Já na meiose, o número de cromossomos é reduzido à metade, e o resultado não são duas, mas quatro células produzidas a partir da célula original. Podemos comparar os dois processos observando o número de células resultantes e a quantidade de cromossomos que elas carregam. Se uma célula original possui $n$ cromossomos, as duas células filhas da mitose também possuem $n$ cromossomos cada, enquanto as quatro células produzidas pela meiose possuem $n/2$ cromossomos cada. Essa diferença entre manter e reduzir o número de cromossomos é o ponto central que distingue a mitose da meiose.

## Determinante

O determinante é um valor numérico associado a uma matriz quadrada, e seu cálculo pode ser bastante simplificado em certos casos especiais. Dois desses casos merecem destaque, pois aparecem com frequência na resolução de exercícios e na análise de sistemas lineares. O primeiro caso envolve matrizes triangulares, isto é, aquelas em que todos os elementos acima ou abaixo da diagonal principal são nulos. Nessa situação, o cálculo do determinante se reduz a uma simples multiplicação.

| Caso | Condição da matriz | Resultado do determinante |
| --- | --- | --- |
| Matriz triangular | Elementos acima ou abaixo da diagonal principal nulos | Produto dos elementos da diagonal |
| Duas linhas iguais | A matriz possui duas linhas idênticas | Determinante igual a zero |

Como mostra a tabela, se $A$ é uma matriz triangular, então $\det(A)$ é o produto dos elementos da diagonal principal. Isso torna o cálculo imediato, bastando multiplicar os termos da diagonal, sem necessidade de expansões por cofatores. O segundo caso estabelece uma condição que leva diretamente ao valor nulo: se uma matriz tem duas linhas iguais, seu determinante é zero. Essa observação é útil para identificar rapidamente matrizes singulares, pois basta inspecionar as linhas e verificar se duas delas coincidem. Em conjunto, esses dois resultados permitem agilizar o cálculo de determinantes e reconhecer situações em que o valor obtido é necessariamente nulo.

## A célula

A célula é a unidade básica dos seres vivos, e sua delimitação em relação ao meio externo é feita pela membrana plasmática. Essa estrutura é fundamental para a organização celular, pois separa o conteúdo interno da célula do ambiente que a cerca. Podemos destacar os seguintes componentes:

- A membrana plasmática é formada por uma bicamada de fosfolipídios.
- Nessa bicamada, há proteínas inseridas.

Os fosfolipídios se organizam em duas camadas, formando a base estrutural da membrana, enquanto as proteínas estão inseridas nessa bicamada, conferindo-lhe diversas funcionalidades. A compreensão dessa organização é essencial para entender como a célula interage com o meio, controlando a entrada e a saída de substâncias. Assim, a membrana plasmática, com sua bicamada de fosfolipídios e proteínas associadas, constitui o elemento que define os limites da célula e participa ativamente de suas trocas com o exterior.

## Distribuição binomial

Uma propriedade importante da distribuição binomial é a sua estabilidade sob adição de variáveis independentes com o mesmo parâmetro de sucesso. Sejam $X \sim \text{Bin}(n_1, p)$ e $Y \sim \text{Bin}(n_2, p)$ variáveis aleatórias independentes. Podemos interpretar $X$ como o número de sucessos em $n_1$ provas de Bernoulli e $Y$ como o número de sucessos em $n_2$ provas de Bernoulli, todas independentes e com a mesma probabilidade $p$. A soma $X + Y$ conta então o número de sucessos em $n_1 + n_2$ provas de Bernoulli independentes com probabilidade $p$, logo

$$X + Y \sim \text{Bin}(n_1 + n_2, \, p).$$

De modo geral, a soma de binomiais independentes com o mesmo $p$ é binomial, com parâmetro $n$ igual à soma dos $n$ das parcelas:

$$\sum_{i=1}^{k} X_i \sim \text{Bin}\!\left(\sum_{i=1}^{k} n_i, \, p\right).$$
