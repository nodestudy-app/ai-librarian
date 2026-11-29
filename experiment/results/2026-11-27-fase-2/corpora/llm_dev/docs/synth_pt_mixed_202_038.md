## Indução matemática

A indução matemática é um método de demonstração muito útil para provar afirmações sobre os números naturais. Um exemplo clássico é a afirmação de que a soma dos $n$ primeiros números ímpares é $n^2$. Para demonstrar essa afirmação, primeiro verificamos que ela vale para $n = 1$, pois $1 = 1^2$. Em seguida vem o passo indutivo, no qual supõe-se que a afirmação vale para $n$; essa suposição é a chamada hipótese de indução. Ou seja, admitimos que

$$1 + 3 + 5 + \cdots + (2n-1) = n^2.$$

Usando a hipótese de indução, somamos o próximo número ímpar, $2n+1$, a ambos os lados:

$$1 + 3 + 5 + \cdots + (2n-1) + (2n+1) = n^2 + 2n + 1 = (n+1)^2.$$

O resultado é exatamente a afirmação original com $n$ substituído por $n+1$, o que mostra que, se a afirmação vale para $n$, então ela também vale para $n+1$. Como a afirmação vale para $n = 1$ e o passo indutivo garante que vale para cada sucessor, concluímos, pelo princípio da indução matemática, que a soma dos $n$ primeiros números ímpares é $n^2$ para todo $n \geq 1$.

## Custos de produção

Para compreender a formação dos custos de uma empresa, é fundamental distinguir entre duas medidas básicas: o custo marginal e o custo médio. O custo marginal é o aumento do custo total ao produzir uma unidade a mais. Em termos matemáticos, ele pode ser expresso como a razão entre a variação do custo total e a variação da quantidade, isto é, $CMg = \Delta CT / \Delta Q$. Já o custo médio é o custo total dividido pela quantidade produzida, o que se escreve como $CMe = CT / Q$. Essas duas medidas respondem a perguntas diferentes: o custo marginal indica quanto a empresa gasta adicionalmente ao expandir a produção em uma unidade, enquanto o custo médio indica quanto, em média, cada unidade produzida custou. A tabela a seguir organiza e compara esses dois conceitos.

| Conceito | Definição | Expressão |
|---|---|---|
| Custo marginal | Aumento do custo total ao produzir uma unidade a mais | $CMg = \Delta CT / \Delta Q$ |
| Custo médio | Custo total dividido pela quantidade produzida | $CMe = CT / Q$ |

A distinção entre esses conceitos se conecta também ao horizonte de tempo considerado na análise. No longo prazo todos os custos são variáveis. Isso significa que, quando a empresa tem tempo suficiente para ajustar todos os seus insumos, não existe nenhuma despesa que permaneça fixa independentemente do nível de produção. Essa característica do longo prazo contrasta com a análise de curto prazo, na qual alguns custos podem não variar com a quantidade produzida. Portanto, ao estudar custos de produção, o estudante deve sempre considerar qual medida está sendo utilizada, marginal ou média, e em qual horizonte de tempo a análise se insere, pois essas escolhas determinam a interpretação adequada dos resultados.

## Algoritmos de ordenação

Entre os algoritmos de ordenação, o quicksort é um dos mais utilizados por sua eficiência na prática. Seu tempo médio de execução é $O(n \log n)$, o que o torna muito rápido para entradas grandes. Contudo, seu pior caso tem custo $O(n^2)$, o que pode ocorrer quando as escolhas de pivô são desfavoráveis. Para entender a diferença entre esses dois cenários, considere que o quicksort particiona o vetor em torno de um pivô e resolve recursivamente as duas metades. No caso médio, o particionamento divide o problema em partes equilibradas, e o custo total satisfaz a recorrência

$$
T(n) = 2\,T(n/2) + O(n),
$$

cuja solução é $T(n) = O(n \log n)$. Já no pior caso, o particionamento é totalmente desequilibrado, deixando um lado com $n-1$ elementos, de modo que

$$
T(n) = T(n-1) + O(n),
$$

o que resulta em $T(n) = O(n^2)$. Existe também uma abordagem fundamentalmente diferente, que evita comparações entre elementos: o counting sort. Esse algoritmo ordena inteiros pertencentes a um intervalo pequeno em tempo linear, sem comparar elementos entre si. Ele explora o conhecimento prévio do intervalo dos valores para posicionar cada número diretamente em sua posição correta, alcançando assim um custo que cresce linearmente com o tamanho da entrada.

## Custos de produção

Para entender a estrutura dos custos de produção no curto prazo, comece separando os custos em duas categorias: fixos e variáveis. O custo fixo não varia com a quantidade produzida no curto prazo. Isso significa que, mesmo quando a produção é igual a zero, a firma ainda incorre nesse custo, de modo que ele permanece constante enquanto a quantidade $Q$ muda. O custo variável, por sua vez, acompanha a produção, e o custo total é a soma das duas parcelas:

$$CT(Q) = CF + CV(Q)$$

A partir do custo total definimos o custo marginal, que mede o acréscimo de custo gerado por uma pequena variação na quantidade produzida:

$$CMg(Q) = \frac{d\,CT(Q)}{dQ}$$

Como o custo fixo é constante, ele desaparece ao derivar, e o custo marginal depende apenas do comportamento do custo variável. O custo médio é obtido dividindo o custo total pela quantidade, $CTMe(Q) = CT(Q)/Q$, e sua relação com o custo marginal é fundamental. A curva de custo marginal corta a curva de custo médio no ponto mínimo do custo médio. A intuição é simples: enquanto o custo marginal está abaixo do custo médio, cada unidade adicional puxa a média para baixo; quando o custo marginal supera o custo médio, cada unidade adicional empurra a média para cima. Portanto, o cruzamento das duas curvas ocorre exatamente onde a média deixa de cair e começa a subir, isto é, em seu ponto mínimo.
