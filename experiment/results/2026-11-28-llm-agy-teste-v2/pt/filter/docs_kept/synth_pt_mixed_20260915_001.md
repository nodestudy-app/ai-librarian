## Sequências de Cauchy

Uma sequência é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual quaisquer dois termos distam menos que $\varepsilon$. Em notação formal, para uma sequência $(x_n)$, isso significa que para todo $\varepsilon > 0$ existe $N$ tal que, se $m, n \ge N$, então $d(x_m, x_n) < \varepsilon$. Em outras palavras, os termos da sequência tornam-se arbitrariamente próximos uns dos outros à medida que os índices avançam. Essa condição caracteriza o comportamento interno da sequência a partir de um certo ponto. Embora os termos se aproximem entre si, nem sempre há um limite no mesmo conjunto. Nos números racionais, existem sequências de Cauchy que não convergem em $\mathbb{Q}$. Um caso clássico desse fenômeno ocorre com as aproximações decimais de $\sqrt{2}$. Essas aproximações formam uma sequência de Cauchy em $\mathbb{Q}$, pois a distância entre dois termos quaisquer torna-se menor que qualquer $\varepsilon > 0$ a partir de um índice adequado, mas o limite não pertence a $\mathbb{Q}$. Pelo teorema do ponto fixo de Banach, toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo. Ou seja, se $T: X \to X$ é uma contração em um espaço métrico completo e não vazio $X$, existe um único $x \in X$ tal que $T(x) = x$. A completude e o fato de o espaço ser não vazio asseguram, assim, a existência e a unicidade desse ponto. O produto de duas sequências de Cauchy de números reais é uma sequência de Cauchy. Se $(a_n)$ e $(b_n)$ são sequências de Cauchy em $\mathbb{R}$, então a sequência $(a_n b_n)$ também satisfaz a condição de Cauchy, isto é, para todo $\varepsilon > 0$, existe um índice a partir do qual $|a_m b_m - a_n b_n| < \varepsilon$.

| Tópico | Enunciado principal |
| :--- | :--- |
| Definição | Para todo $\varepsilon > 0$, existe um índice a partir do qual dois termos quaisquer distam menos que $\varepsilon$. |
| Racionais | Existem sequências de Cauchy em $\mathbb{Q}$ que não convergem em $\mathbb{Q}$, como as aproximações decimais de $\sqrt{2}$. |
| Teorema do ponto fixo de Banach | Toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo. |
| Produto nos reais | O produto de duas sequências de Cauchy de números reais é uma sequência de Cauchy. |

A tabela acima sintetiza as quatro propriedades apresentadas nesta seção sobre sequências de Cauchy.

## Sequências de Cauchy

Se uma sequência de Cauchy possui uma subsequência convergente, então a sequência inteira converge para o mesmo limite. Em outras palavras, em uma sequência de Cauchy $(x_n)$, basta que uma subsequência convirja para um limite $L$ para que toda a sequência também convirja para $L$. Formalmente, se $(x_n)$ é de Cauchy e existe uma subsequência $(x_{n_k})$ tal que $x_{n_k} \to L$, então $x_n \to L$. Esse comportamento mostra que a presença de uma subsequência convergente determina o destino de toda a sequência de Cauchy. Por outro lado, a diferença entre termos consecutivos tender a zero não basta para uma sequência ser de Cauchy. Mesmo que $|x_{n+1} - x_n| \to 0$, isso não garante que a sequência $(x_n)$ seja de Cauchy. As somas parciais da série harmônica fornecem um contraexemplo clássico para essa situação. Nelas, a diferença entre termos consecutivos tende a zero, mas a sequência das somas parciais não é de Cauchy.

| Propriedade ou critério | Condição envolvida | Conclusão |
| --- | --- | --- |
| Subsequência convergente | Sequência de Cauchy com subsequência convergente | A sequência inteira converge para o mesmo limite |
| Diferença entre consecutivos | $|x_{n+1} - x_n| \to 0$ | Não basta para ser de Cauchy (contraexemplo: somas parciais da série harmônica) |
| Critério de Cauchy para séries | Para todo $\varepsilon > 0$, existe $N$ com $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$ para $n \ge m \ge N$ | A série converge (se e somente se) |

Passando ao contexto das séries, o critério de Cauchy para séries estabelece uma equivalência precisa para a convergência. Pelo critério de Cauchy para séries, uma série $\sum a_k$ converge se e somente se, para todo épsilon positivo, existe um índice a partir do qual qualquer soma de termos consecutivos tem módulo menor que épsilon. Em notação formal, para todo $\varepsilon > 0$, existe um índice $N$ tal que, para quaisquer índices $n \ge m \ge N$, vale $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$. Dessa forma, a convergência da série equivale exatamente ao controle arbitrariamente pequeno dessas somas de termos consecutivos.

## Sequências de Cauchy

O estudo das sequências de Cauchy desempenha um papel central na análise matemática. Em $\mathbb{R}$, toda sequência de Cauchy de números reais é limitada. Em termos formais, se $(x_n)$ é uma sequência de Cauchy em $\mathbb{R}$, então existe um número real $M > 0$ tal que $|x_n| \le M$ para todo índice $n$. Assim, os termos da sequência não se afastam indefinidamente, permanecendo restritos a um intervalo limitado da reta real. Além de ser limitada, toda sequência de Cauchy em $\mathbb{R}$ converge. Isso significa que, para toda sequência de Cauchy $(x_n)$ em $\mathbb{R}$, existe um limite $L \in \mathbb{R}$ tal que

$$
\lim_{n \to \infty} x_n = L
$$

Essa propriedade equivale à completude de $\mathbb{R}$, pois garante que toda sequência de Cauchy de números reais possui seu limite no próprio conjunto $\mathbb{R}$. Dessa forma, a convergência das sequências de Cauchy traduz diretamente a completude da reta real. Essa relação entre sequências de Cauchy e completude estende-se também para subconjuntos de espaços métricos completos. Todo subconjunto fechado de um espaço métrico completo é, com a mesma métrica, um espaço completo. Para acompanhar esse argumento, considere um espaço métrico completo $X$ munido de sua métrica $d$ e um subconjunto fechado $F \subseteq X$. Tome uma sequência de Cauchy $(x_n)$ em $F$ com relação à mesma métrica $d$. Como $F$ está contido em $X$, a sequência $(x_n)$ também é uma sequência de Cauchy em $X$. Pela completude de $X$, a sequência $(x_n)$ converge para algum ponto $x \in X$, isto é,

$$
\lim_{n \to \infty} d(x_n, x) = 0
$$

Como $F$ é fechado em $X$, o ponto limite $x$ pertence necessariamente a $F$. Logo, toda sequência de Cauchy em $F$ converge para um elemento de $F$ segundo a mesma métrica $d$. Conclui-se, portanto, que $F$ é, com a mesma métrica, um espaço completo.

## Sequências de Cauchy

Toda sequência convergente em $\mathbb{R}$ é de Cauchy. Isso significa que, sempre que uma sequência numérica real possui um limite, ela automaticamente satisfaz a condição de Cauchy. Em outras palavras, a convergência de uma sequência em $\mathbb{R}$ garante que ela seja de Cauchy. Portanto, não existe sequência convergente em $\mathbb{R}$ que deixe de ser de Cauchy. Esse resultado estabelece uma ligação direta entre o comportamento convergente de sequências reais e a propriedade de Cauchy. Além do contexto das sequências numéricas, a mesma ideia se estende às sequências de funções por meio do critério de Cauchy para convergência uniforme. Pelo critério de Cauchy para convergência uniforme, uma sequência de funções $(f_n)$ converge uniformemente num conjunto $A$ se, e somente se, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual $|f_n(x) - f_m(x)| < \varepsilon$ para todo $x \in A$ e para todos $n, m \ge N$. Essa equivalência mostra que a convergência uniforme de uma sequência de funções num conjunto ocorre exatamente quando a diferença $|f_n(x) - f_m(x)|$ se torna menor que qualquer $\varepsilon$ positivo, de modo simultâneo para todo $x$ desse conjunto, a partir de certo índice. Assim, para verificar se uma sequência de funções converge uniformemente num conjunto, basta examinar se a distância $|f_n(x) - f_m(x)|$ fica uniformemente abaixo de $\varepsilon$ para índices suficientemente grandes. Da mesma forma, se uma sequência de funções converge uniformemente nesse conjunto, então, dado qualquer $\varepsilon > 0$, existe um índice a partir do qual $|f_n(x) - f_m(x)| < \varepsilon$ vale para todo $x$ do conjunto. Outro caso importante em que a propriedade de Cauchy aparece é o das sequências contrativas. Uma sequência contrativa, em que a distância entre termos consecutivos encolhe pelo menos por um fator fixo menor que $1$ a cada passo, é de Cauchy. Ou seja, quando a distância entre dois termos sucessivos da sequência é reduzida, em cada etapa, por no mínimo uma razão constante menor do que $1$, a sequência resultante é necessariamente de Cauchy. Dessa maneira, a condição de contração sobre termos consecutivos assegura que a sequência inteira seja de Cauchy.
