## Expectation

O estudo do valor esperado é fundamental para a análise probabilística de modelos teóricos e práticos. Ao trabalhar com distribuições de probabilidade, é essencial compreender tanto a média de uma variável isolada quanto a forma como pares de variáveis se comportam em conjunto. Esses conceitos ajudam a caracterizar o centro de uma distribuição e a natureza das relações entre diferentes medidas.

- A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades.
- Variáveis independentes têm covariância zero, mas covariância zero não implica independência.

A determinação da esperança matemática, calculada com base nos pesos probabilísticos de cada resultado possível, estabelece o ponto de equilíbrio de uma variável aleatória discreta. Por sua vez, a análise conjunta frequentemente investiga a independência e a covariância associada a essas grandezas. Embora a independência entre as variáveis garanta a ausência de covariância, a recíproca não se sustenta de maneira geral, de modo que uma covariância nula não permite afirmar a independência entre elas. A correta interpretação dessas propriedades evita conclusões equivocadas sobre o comportamento conjunto dos dados observados.

## Gas laws

O comportamento dos sistemas gasosos pode ser descrito e compreendido por meio de relações fundamentais entre suas grandezas físicas. A lei dos gases ideais relaciona pressão, volume, quantidade de matéria e temperatura por $PV = nRT$. Essa equação estabelece a proporcionalidade direta e inversa entre esses parâmetros em um determinado estado físico. Quando diferentes substâncias gasosas coexistem no mesmo recipiente, a influência individual de cada componente também pode ser avaliada isoladamente nessas mesmas condições. Nesse contexto de sistemas combinados, a pressão parcial de um gás numa mistura é a pressão que ele exerceria sozinho no mesmo volume e temperatura.

| Conceito | Descrição |
| :--- | :--- |
| Lei dos gases ideais | Relaciona pressão, volume, quantidade de matéria e temperatura por $PV = nRT$ |
| Pressão parcial | É a pressão que um gás exerceria sozinho no mesmo volume e temperatura |

Dessa maneira, a relação matemática $PV = nRT$ organiza as propriedades termodinâmicas básicas de um gás. Simultaneamente, a ideia de exercer essa força de forma isolada delimita perfeitamente o impacto próprio de cada constituinte molecular. Com esses princípios, a análise física das variáveis de estado e da composição volumétrica e térmica permanece totalmente integrada.

## Supremum

Considere um conjunto $A$ formado por números reais para o qual desejamos analisar a existência de limitantes. Uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. Dessa maneira, quando dizemos que um número $M$ cumpre esse papel, estabelecemos formalmente que cada elemento $x$ pertencente a $A$ deve respeitar essa restrição de grandeza.

$$
\forall x \in A, \quad x \le M
$$

A reunião de todos os valores que satisfazem essa exigência compõe o conjunto de todas as cotas superiores de $A$. Se esse conjunto de limitantes for não vazio, podemos nos concentrar na identificação do seu elemento mínimo. O supremo de $A$ é a menor das cotas superiores de $A$. Denotando o supremo de $A$ por $S$, a condição de ser cota superior impõe primeiramente que nenhum elemento de $A$ supere $S$. Ao mesmo tempo, a minimalidade de $S$ no conjunto das cotas superiores garante que nenhum número estritamente inferior a ele consiga ser maior ou igual a todo elemento de $A$.

$$
S \le M
$$

Portanto, o valor $S$ atua simultaneamente como limitante superior do conjunto original e como o menor elemento da classe de todas as cotas superiores $M$ associadas a $A$. Essa caracterização articula diretamente o conceito de cota com a definição do supremo.

## Cauchy sequences

Uma sequência é de Cauchy quando, para todo $\epsilon$ positivo, existe um índice a partir do qual dois termos quaisquer distam menos que $\epsilon$. Em termos formais, uma sequência $(x_n)$ satisfaz essa condição se, dado qualquer $\epsilon > 0$, existe um número natural $N$ tal que, para quaisquer índices $m$ e $n$ maiores que $N$, a distância entre eles é arbitrariamente pequena:

$$
|x_n - x_m| < \epsilon.
$$

Ao investigarmos o comportamento dessas sequências nos diferentes conjuntos numéricos, observamos distinções fundamentais quanto à existência de seus limites. Nos racionais existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de raiz de $2$. Com efeito, ao tomarmos sucessivas aproximações decimais de $\sqrt{2}$, como $1{,}4$, $1{,}41$, $1{,}414$ e assim sucessivamente, obtemos termos que pertencem todos a $\mathbb{Q}$. Para dois índices suficientemente grandes $n$ e $m$, a diferença entre essas aproximações torna-se menor do que qualquer valor de $\epsilon$ previamente fixado. Apesar de ser uma sequência genuinamente de Cauchy formada inteiramente por números racionais, ela não converge em $\mathbb{Q}$, pois seu limite não é um número racional. Essa limitação conceitual deixa de existir quando expandimos o universo de trabalho para a reta real. Em $\mathbb{R}$, toda sequência de Cauchy converge; isso equivale à completude de $\mathbb{R}$. Dessa forma, o fato de que qualquer sequência de Cauchy possui necessariamente um limite pertencente ao próprio corpo numérico é exatamente a propriedade que estabelece a completude de $\mathbb{R}$, superando as falhas observadas em $\mathbb{Q}$.
