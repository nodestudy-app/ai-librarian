## Cauchy sequences

O conceito de sequência de Cauchy desempenha um papel fundamental no estudo do comportamento intrínseco dos termos de uma sequência sem a necessidade de menção prévia a um possível ponto de convergência. Dizemos formalmente que uma sequência é de Cauchy quando, para todo $\epsilon > 0$, existe um índice a partir do qual dois termos quaisquer distam menos que $\epsilon$. Essa condição estabelece que os elementos da sequência se tornam arbitrariamente próximos uns dos outros à medida que os seus índices avançam. Em muitos contextos matemáticos, a expectativa natural seria que tal adensamento mútuo garantisse a aproximação de um valor pertencente ao próprio conjunto numérico considerado. No entanto, a validade dessa convergência depende intrinsecamente do universo numérico em que a sequência está situada. Quando nos restringimos ao conjunto dos números racionais, essa garantia deixa de existir de modo geral. Nos racionais existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de raiz de 2, denotada por $\sqrt{2}$. Nesse caso, embora cada aproximação seja um número racional e as distâncias mútuas entre os termos decaiam conforme a definição, o elemento para o qual os termos se dirigem não pertence a $\mathbb{Q}$. Esse fenômeno evidencia que satisfazer a condição de Cauchy em um dado conjunto não assegura que o limite correspondente esteja contido nele.

## Expectation

O estudo da probabilidade introduz medidas fundamentais para resumir o comportamento de variáveis aleatórias. A esperança matemática atua como um ponto de equilíbrio central dos valores assumidos por uma variável. A partir dela, torna-se possível investigar como os dados se distribuem em torno dessa medida de centro. A dispersão dos valores em relação ao centro é descrita por meio de outra grandeza estocástica diretamente ligada à média.

- A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades.
- A variância é a esperança do quadrado do desvio em relação à média.

A primeira definição estabelece a média como a média ponderada de todas as realizações numéricas possíveis da variável pelo peso de suas chances correspondentes. A segunda métrica baseia-se diretamente nesse primeiro conceito ao tomar a diferença de cada valor com a média, elevar essa distância ao quadrado e calcular a média resultante desse desvio quadrático. Assim, a esperança não apenas resume o centro da distribuição discreta, mas também serve como base direta para mensurar a variabilidade por meio da variância.

## Supremum

O estudo da reta real fundamenta-se em noções de ordem que organizam o comportamento dos subconjuntos de $\mathbb{R}$. Nesse contexto, uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. Essa condição estabelece que nenhum elemento pertencente a $A$ pode superar o valor atribuído a uma cota superior. Quando um conjunto admite pelo menos um elemento com essa característica, diz-se que ele é limitado superiormente. Entre os valores que desempenham esse papel delimitador, destaca-se um elemento com posição privilegiada. O supremo de $A$ é a menor das cotas superiores de $A$. Dessa forma, o supremo sintetiza a fronteira superior exata do conjunto, sendo menor ou igual a qualquer outra cota superior existente. A existência desse valor na reta não decorre de construções casuais, mas de um princípio basilar dos números reais. O axioma da completude afirma que todo conjunto não vazio e limitado superiormente possui supremo em $\mathbb{R}$. Esse axioma assegura que a reta real não contém lacunas onde deveria se localizar o menor limitante superior.

| Conceito | Caracterização matemática |
| :--- | :--- |
| Cota superior de $A$ | Uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. |
| Supremo de $A$ | O supremo de $A$ é a menor das cotas superiores de $A$. |
| Axioma da completude | O axioma da completude afirma que todo conjunto não vazio e limitado superiormente possui supremo em $\mathbb{R}$. |

Essas três ideias articulam-se de maneira contínua e lógica no desenvolvimento da análise matemática. A delimitação inicial é dada quando uma cota superior de um conjunto $A$ é um número maior ou igual a todo elemento de $A$. A partir da existência de tais limitantes, estabelece-se que o supremo de $A$ é a menor das cotas superiores de $A$. Por fim, o axioma da completude afirma que todo conjunto não vazio e limitado superiormente possui supremo em $\mathbb{R}$. Assim, a estrutura dos números reais garante que o supremo sempre existe para tais conjuntos.

## Estimators

Para avaliar a qualidade de um estimador pontual, analisamos propriedades fundamentais como a ausência de viés e a consistência. Seja uma amostra aleatória de tamanho $n$ proveniente de uma população com média populacional $\mu$. Definimos a média amostral $\bar{X}$ como a soma das observações dividida pelo tamanho amostral $n$. Ao calcularmos a esperança matemática da média amostral, aplicamos a linearidade da esperança sobre essa soma de variáveis aleatórias. Como a esperança de cada observação individual coincide com a média populacional $\mu$, obtemos a esperança da média amostral:

$$
E[\bar{X}] = E\left[ \frac{1}{n} \sum_{i=1}^n X_i \right] = \frac{1}{n} \sum_{i=1}^n E[X_i] = \frac{1}{n} (n\mu) = \mu
$$

Esse resultado demonstra diretamente que a média amostral é um estimador não viesado da média populacional. Além do comportamento do estimador em amostras finitas, investigamos o seu comportamento assintótico através da consistência. Consistência significa que o estimador converge em probabilidade para o parâmetro quando n cresce. Assim, enquanto a ausência de viés garante que o estimador acerta o parâmetro em média, a consistência assegura que ele se aproxima do valor verdadeiro com probabilidade crescente à medida que a amostra se expande.
