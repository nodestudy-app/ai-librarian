## Cauchy sequences

Uma sequência é de Cauchy quando, para todo epsilon positivo, existe um índice a partir do qual dois termos quaisquer distam menos que epsilon. Podemos formalizar essa condição considerando uma sequência $(x_n)$ e analisando a proximidade mútua entre seus elementos para índices suficientemente grandes. A exigência central é que, fixado arbitrariamente $\epsilon > 0$, encontramos um número natural $N$ que delimita essa aproximação para todos os termos subsequentes.

$$
\forall \epsilon > 0, \, \exists N \in \mathbb{N} \text{ tal que } m, n \ge N \implies |x_m - x_n| < \epsilon
$$

Ao trabalhar com essa noção em diferentes conjuntos numéricos, a existência do limite dentro do próprio conjunto torna-se uma questão fundamental. Nos racionais existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de raiz de 2. Tomando a sequência das aproximações truncadas desse valor, seus termos tornam-se progressivamente mais próximos entre si à medida que o número de casas decimais consideradas aumenta. Dessa forma, a diferença entre dois termos quaisquer decresce arbitrariamente após um índice adequado, satisfazendo a relação dada pela desigualdade anterior. Contudo, como o valor que essas aproximações determinam não é uma fração de inteiros, o processo não atinge nenhum elemento pertencente ao conjunto original. Assim, os termos dessa construção agrupam-se conforme o critério de proximidade estabelecido, mas falham em possuir um ponto de convergência no próprio $\mathbb{Q}$.

## Cauchy sequences

O estudo das sequências de Cauchy no corpo dos números reais revela uma conexão fundamental com o comportamento de convergência. Em $\mathbb{R}$, toda sequência convergente é de Cauchy, o que estabelece que a aproximação de um limite acarreta a aproximação mútua entre os termos da própria sequência. Além disso, em $\mathbb{R}$, toda sequência de Cauchy converge. Esse fato de que toda sequência de Cauchy possui limite no próprio conjunto equivale à completude de $\mathbb{R}$. Dessa forma, dentro da reta real, a condição intrínseca de Cauchy e a existência de um ponto de convergência tornam-se noções totalmente correspondentes.

| Tipo de sequência em $\mathbb{R}$ | Propriedade garantida | Relação com o espaço |
| :--- | :--- | :--- |
| Sequência de Cauchy | Converge | Equivale à completude de $\mathbb{R}$ |
| Sequência convergente | É de Cauchy | Característica inerente aos termos em $\mathbb{R}$ |

A tabela acima sintetiza a equivalência mútua observada entre essas duas classes de sequências no universo real. Como toda sequência convergente em $\mathbb{R}$ é de Cauchy e, reciprocamente, toda sequência de Cauchy converge em $\mathbb{R}$, ambas as ideias descrevem os mesmos objetos nesse contexto. A garantia simultânea desses dois sentidos consolida o papel central desempenhado pela completude do conjunto dos números reais na análise de sequências.

## Cauchy sequences

O estudo do comportamento assintótico nos permite analisar a proximidade mútua dos termos ao longo de uma sequência. Em diferentes conjuntos numéricos, essa noção nos ajuda a investigar a própria estrutura do espaço onde os elementos estão situados. Ao compararmos os números racionais e os números reais sob essa perspectiva métrica, identificamos distinções fundamentais na dinâmica de convergência.

- Nos racionais existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de raiz de $2$.
- Toda sequência convergente em $\mathbb{R}$ é de Cauchy.

Essa relação ilustra como a convergência nos números reais acarreta necessariamente a propriedade intrínseca de Cauchy para seus elementos. Por outro lado, o comportamento observado nas aproximações decimais de $\sqrt{2}$ evidencia que o conjunto dos racionais abriga sequências com termos arbitrariamente próximos entre si que falham em convergir dentro do próprio $\mathbb{Q}$. Assim, a transição entre esses conjuntos evidencia que a presença dessa propriedade de proximidade nem sempre garante a existência de um limite no universo numérico considerado.

## Cauchy sequences

O conceito de sequência de Cauchy descreve o comportamento no qual os elementos de uma sucessão se aproximam mutuamente à medida que os índices avançam. Dizemos que uma sequência de números reais $(x_n)$ é de Cauchy quando, para todo $\epsilon > 0$, existe um índice $N$ a partir do qual dois termos quaisquer $x_n$ e $x_m$, com $n, m \ge N$, distam menos que $\epsilon$, satisfazendo $|x_n - x_m| < \epsilon$. Essa condição interna de proximidade mútua entre os termos desempenha um papel central na análise matemática estrutural da reta.

| Conceito | Descrição formal ou significado |
| :--- | :--- |
| Sequência de Cauchy | Para todo $\epsilon > 0$, existe um índice a partir do qual dois termos quaisquer distam menos que $\epsilon$. |
| Convergência em $\mathbb{R}$ | Toda sequência de Cauchy converge no conjunto dos números reais. |
| Completude de $\mathbb{R}$ | Propriedade que equivale ao fato de que toda sequência de Cauchy em $\mathbb{R}$ converge. |

No corpo dos números reais $\mathbb{R}$, toda sequência de Cauchy converge para um limite real. A garantia de que toda sequência de Cauchy converge em $\mathbb{R}$ equivale diretamente à completude de $\mathbb{R}$. Dessa maneira, a convergência de qualquer sequência de Cauchy e a completude do conjunto $\mathbb{R}$ expressam exatamente a mesma característica essencial desse espaço numérico.
