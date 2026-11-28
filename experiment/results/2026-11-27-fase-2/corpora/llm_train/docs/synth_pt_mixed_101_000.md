## Lógica proposicional

A lógica proposicional estuda as relações entre proposições e as formas válidas de raciocínio que delas decorrem. Nesse contexto, a implicação é uma das conectivas fundamentais, e sua tabela-verdade revela um comportamento que muitas vezes surpreende os estudantes. De fato, uma implicação $p \rightarrow q$ só é falsa quando $p$ é verdadeira e $q$ é falsa. Em todos os demais casos, isto é, quando $p$ é falsa ou quando ambas são verdadeiras, a implicação é verdadeira. Essa característica da implicação está intimamente ligada às regras de inferência, que permitem obter novas proposições a partir de proposições conhecidas. Entre elas, destaca-se o modus ponens, que deduz $q$ a partir de $p$ e de $p \rightarrow q$. Note que essa regra é perfeitamente coerente com a tabela-verdade da implicação: se $p$ é verdadeira e a implicação também o é, então $q$ não pode ser falsa, pois isso tornaria a implicação falsa, contradizendo a hipótese. Além das regras de inferência, a manipulação algébrica das proposições conta com equivalências lógicas de grande utilidade. As leis de De Morgan são um exemplo clássico, pois relacionam a negação da conjunção com a disjunção das negações. Segundo essas leis, $\neg(p \land q)$ equivale a $\neg p \lor \neg q$. Em outras palavras, negar que duas proposições sejam ambas verdadeiras equivale a afirmar que pelo menos uma delas é falsa. Em síntese, a tabela-verdade da implicação, as leis de De Morgan e o modus ponens formam um conjunto de ferramentas básicas e complementares. Enquanto a primeira descreve o valor lógico da condicional, as segundas permitem transformar expressões e derivar conclusões válidas, sustentando grande parte do raciocínio formal desenvolvido na matemática.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo estabelece a conexão entre os dois operadores centrais do cálculo, a derivada e a integral, mostrando que são processos inversos um do outro. Para compreender bem esse resultado, é importante recordar o conceito de primitiva: uma função $F$ é primitiva de $f$ quando $F'(x) = f(x)$ em um intervalo. A integral indefinida de $f$ representa a família de todas as primitivas de $f$. Em símbolos, escrevemos $\int f(x)\,dx = F(x) + C$, em que $F$ é uma primitiva qualquer de $f$ e $C$ é uma constante real arbitrária, chamada constante de integração. A presença dessa constante reflete o fato de que, se uma função é primitiva de $f$, então qualquer outra função obtida dela pela soma de uma constante também o é. Assim, a integral indefinida não descreve uma única função, mas toda uma família de funções que diferem entre si apenas por constantes, e é justamente esse conjunto que o teorema fundamental do cálculo relaciona ao processo de derivação.

## Balanço patrimonial

O balanço patrimonial é a demonstração que organiza os elementos patrimoniais de uma entidade em grupos que facilitam a análise da sua situação financeira. Entre as análises possíveis, destaca-se o índice de liquidez corrente, que é obtido pela divisão do ativo circulante pelo passivo circulante, ou seja, $LC = \frac{AC}{PC}$. Esse quociente compara o que a empresa possui no curto prazo com o que ela deve no mesmo horizonte, servindo de referência para avaliar a capacidade de pagamento das obrigações vencíveis. Para interpretar bem o índice, é essencial entender o que compõe o numerador: o ativo circulante inclui itens que devem virar caixa em até doze meses. Assim, contas como direitos a receber e estoques com realização rápida integram esse grupo, pois sua conversão em dinheiro ocorre dentro do prazo de um ano. A tabela a seguir resume os três pontos centrais deste texto.

| Conceito | Conteúdo |
| --- | --- |
| Índice de liquidez corrente | É o ativo circulante dividido pelo passivo circulante |
| Ativo circulante | Inclui itens que devem virar caixa em até doze meses |
| Efeito de receitas e despesas | Receitas aumentam o patrimônio líquido e despesas o reduzem |

Além da leitura da liquidez, o balanço também se conecta à formação do resultado, porque as operações da empresa alteram continuamente seus capitais. Nesse sentido, as receitas aumentam o patrimônio líquido, enquanto as despesas o reduzem, refletindo o impacto econômico das atividades no capital da entidade. Compreender essas relações permite ao estudante enxergar o balanço patrimonial não como uma simples lista de contas, mas como um instrumento que articula posição financeira de curto prazo e evolução do patrimônio. Dominar esses três fundamentos é, portanto, o primeiro passo para análises contábeis mais aprofundadas.

## Complexidade de algoritmos

Para analisar o custo de um algoritmo à medida que o tamanho da entrada $n$ cresce, utilizamos a notação O grande. Essa notação descreve um limite superior assintótico para o crescimento do custo de um algoritmo, ou seja, ela caracteriza o comportamento do custo quando $n$ tende ao infinito, ignorando fatores constantes e termos de ordem menor. Formalmente, dizemos que uma função de custo $f(n)$ é $O(g(n))$ quando existem constantes positivas $c$ e $n_0$ tais que

$$f(n) \leq c \cdot g(n) \quad \text{para todo } n \geq n_0.$$

Essa definição torna preciso o sentido de limite superior assintótico: a partir de um certo ponto, o custo do algoritmo não cresce mais rápido do que um múltiplo constante de $g(n)$. Com essa notação em mãos, podemos comparar algoritmos de forma assintótica. Considere a razão entre os custos de um algoritmo quadrático e de um algoritmo de complexidade $O(n \log n)$:

$$\lim_{n \to \infty} \frac{n \log n}{n^2} = \lim_{n \to \infty} \frac{\log n}{n} = 0.$$

Como essa razão tende a zero, o custo $n \log n$ cresce estritamente mais devagar que $n^2$. Concluímos, portanto, que um algoritmo $O(n \log n)$ é assintoticamente mais rápido que um $O(n^2)$, independentemente das constantes envolvidas.
