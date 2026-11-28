## Sequências de Cauchy

Uma sequência contrativa, em que a distância entre termos consecutivos encolhe pelo menos por um fator fixo menor que $1$ a cada passo, é de Cauchy. Se $(x_n)$ é uma sequência desse tipo em um espaço métrico com distância $d$ e fator fixo $c$ menor que $1$, então $d(x_{n+1}, x_n) \le c \, d(x_n, x_{n-1})$ vale a cada passo. Como essa razão se repete a cada novo índice, a distância entre termos consecutivos diminui de maneira controlada pelo fator $c$. Por isso, toda sequência contrativa satisfaz a condição de ser uma sequência de Cauchy. Nos racionais, porém, existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de $\sqrt{2}$. Mesmo que os termos de uma sequência em $\mathbb{Q}$ se aproximem uns dos outros no sentido de Cauchy, o limite pode não pertencer ao conjunto dos racionais. O caso das aproximações decimais de $\sqrt{2}$ mostra que uma sequência de Cauchy formada apenas por números racionais pode deixar de convergir dentro de $\mathbb{Q}$. Assim, o conjunto $\mathbb{Q}$ apresenta sequências de Cauchy sem limite em $\mathbb{Q}$. Em $\mathbb{R}$, toda sequência de Cauchy converge, e isso equivale à completude de $\mathbb{R}$. Diferentemente do que ocorre em $\mathbb{Q}$, nenhuma sequência de Cauchy de números reais fica sem limite em $\mathbb{R}$. Dizer que toda sequência de Cauchy em $\mathbb{R}$ converge é exatamente o mesmo que afirmar que $\mathbb{R}$ é completo.

| Situação ou espaço | Comportamento das sequências de Cauchy |
| --- | --- |
| Sequência contrativa | A distância entre termos consecutivos encolhe por um fator fixo menor que $1$, logo é de Cauchy |
| Conjunto $\mathbb{Q}$ | Existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de $\sqrt{2}$ |
| Conjunto $\mathbb{R}$ | Toda sequência de Cauchy converge em $\mathbb{R}$, o que equivale à completude de $\mathbb{R}$ |
| Subconjunto fechado de espaço métrico completo | Com a mesma métrica, forma um espaço completo |

Além de $\mathbb{R}$, a completude se preserva em subconjuntos fechados de espaços métricos completos. Todo subconjunto fechado de um espaço métrico completo é, com a mesma métrica, um espaço completo. Se $F$ é um subconjunto fechado de um espaço métrico completo $X$, então $F$, munido da mesma métrica de $X$, constitui também um espaço completo. Desse modo, a propriedade de completude de $X$ é herdada por cada subconjunto fechado $F$ quando se mantém a mesma métrica.

## Sequências de Cauchy

Ao estudar sequências de Cauchy, é importante observar que a diferença entre termos consecutivos tender a zero não basta para que uma sequência seja de Cauchy. Em outras palavras, mesmo que a distância entre termos adjacentes se torne arbitrariamente pequena à medida que o índice cresce, isso não garante a condição de Cauchy. As somas parciais da série harmônica oferecem um contraexemplo para essa situação. Nesse caso, a diferença entre termos consecutivos tende a zero, mas a sequência das somas parciais não é de Cauchy.

- A diferença entre termos consecutivos tender a zero não basta para uma sequência ser de Cauchy, como mostram as somas parciais da série harmônica.
- Pelo teorema do ponto fixo de Banach, toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo.
- Pelo critério de Cauchy para séries, uma série converge se e somente se, para todo $\varepsilon > 0$, existe um índice a partir do qual qualquer soma de termos consecutivos tem módulo menor que $\varepsilon$.

No contexto de espaços métricos completos, destaca-se o teorema do ponto fixo de Banach. Segundo esse resultado, toda contração de um espaço métrico completo e não vazio em si mesmo possui exatamente um ponto fixo. Isso significa que, sob uma contração definida em um espaço métrico completo e não vazio para si próprio, existe um ponto fixo e esse ponto é único. Por fim, a ideia de Cauchy também se expressa diretamente no estudo de séries por meio do critério de Cauchy para séries. Pelo critério de Cauchy para séries, uma série converge se e somente se, para todo $\varepsilon > 0$, existe um índice a partir do qual qualquer soma de termos consecutivos tem módulo menor que $\varepsilon$. Em outros termos, a convergência da série equivale a garantir que, a partir de um certo índice, todas as somas finitas de termos consecutivos tenham módulo inferior a qualquer $\varepsilon$ positivo dado. Dessa forma, o critério caracteriza a convergência de uma série apenas pelo comportamento das somas de seus termos consecutivos.

## Sequências de Cauchy

Uma sequência $(x_n)$ é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual dois termos quaisquer $x_m$ e $x_n$, com $m, n \ge N$, distam menos que $\varepsilon$, isto é, $|x_m - x_n| < \varepsilon$. Em outras palavras, os termos da sequência tornam-se arbitrariamente próximos uns dos outros a partir de um certo ponto. Essa condição exige que a distância entre quaisquer dois termos após o índice inicial permaneça estritamente menor que a tolerância $\varepsilon$ escolhida. Toda sequência convergente em $\mathbb{R}$ é de Cauchy. Isso significa que, se uma sequência real $(x_n)$ converge para um limite, então para todo $\varepsilon > 0$ existe um índice a partir do qual quaisquer dois de seus termos distam menos que $\varepsilon$. A convergência em $\mathbb{R}$ garante, portanto, que a distância $|x_m - x_n|$ pode ser feita menor que qualquer $\varepsilon$ positivo para índices suficientemente grandes.

| Propriedade | Condição | Implicação |
| --- | --- | --- |
| Definição de Cauchy | Para todo $\varepsilon > 0$, existe $N$ com $|x_m - x_n| < \varepsilon$ para $m, n \ge N$ | Os termos ficam arbitrariamente próximos entre si |
| Convergência em $\mathbb{R}$ | A sequência $(x_n)$ é convergente em $\mathbb{R}$ | A sequência $(x_n)$ é de Cauchy |
| Subsequência convergente | $(x_n)$ é de Cauchy e possui subsequência convergente para $L$ | A sequência inteira $(x_n)$ converge para $L$ |

Se uma sequência de Cauchy tem uma subsequência convergente, então a sequência inteira converge para o mesmo limite. Assim, caso $(x_n)$ seja de Cauchy e possua uma subsequência que converge para $L$, toda a sequência $(x_n)$ também converge para $L$. Esse fato mostra que a proximidade entre todos os termos a partir de um índice faz com que a sequência acompanhe o limite de sua subsequência. Dessa forma, os resultados apresentados articulam a definição de sequência de Cauchy com o comportamento de sequências convergentes em $\mathbb{R}$ e de suas subsequências.

## Sequências de Cauchy

O estudo das sequências de Cauchy reúne propriedades fundamentais para a análise matemática. Entre essas propriedades, destaca-se o fato de que toda sequência de Cauchy de números reais é limitada. Isso significa que, para uma sequência de Cauchy $(a_n)$ de números reais, existe um número real positivo $M$ tal que $|a_n| \le M$ para todo índice $n$. Essa limitação garante que os termos da sequência não crescem indefinidamente em módulo. Além disso, o comportamento dessas sequências se preserva sob a operação de multiplicação. O produto de duas sequências de Cauchy de números reais é uma sequência de Cauchy. Assim, se $(a_n)$ e $(b_n)$ são sequências de Cauchy de números reais, então a sequência formada pelos produtos $a_n b_n$ também é uma sequência de Cauchy.

- Toda sequência de Cauchy de números reais é limitada.
- O produto de duas sequências de Cauchy de números reais também é uma sequência de Cauchy.
- Pelo critério de Cauchy para convergência uniforme, uma sequência de funções $(f_n)$ converge uniformemente num conjunto $A$ se, e somente se, para todo $\epsilon > 0$, existe um índice $N$ tal que $|f_n(x) - f_m(x)| < \epsilon$ para todos $n, m \ge N$ e para todo $x \in A$.

O conceito também se estende ao contexto de sequências de funções por meio de uma caracterização precisa. Pelo critério de Cauchy para convergência uniforme, uma sequência de funções converge uniformemente num conjunto se e somente se, para todo $\epsilon > 0$, existe um índice a partir do qual $|f_n(x) - f_m(x)| < \epsilon$ para todo $x$ do conjunto. Em outras palavras, a proximidade uniforme entre quaisquer dois termos suficientemente avançados da sequência de funções equivale à sua convergência uniforme nesse conjunto. Dessa forma, o critério oferece uma condição necessária e suficiente para a convergência uniforme no conjunto considerado.
