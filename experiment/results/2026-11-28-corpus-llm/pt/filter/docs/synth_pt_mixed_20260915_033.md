## Sequências de Cauchy

Toda sequência de Cauchy de números reais é limitada. Essa propriedade garante que os termos de uma sequência de Cauchy em $\mathbb{R}$ não se afastam indefinidamente, permanecendo restritos a um conjunto limitado. Assim, antes mesmo de analisar a convergência, sabe-se que qualquer sequência de Cauchy real possui essa limitação. Além de ser limitada, toda sequência de Cauchy em $\mathbb{R}$ converge para algum número real. Essa propriedade de convergência equivale exatamente à completude de $\mathbb{R}$. Dizer que $\mathbb{R}$ é completo significa, portanto, afirmar que toda sequência de Cauchy de números reais tem um limite em $\mathbb{R}$. Essa relação com a completude também se manifesta na própria construção do conjunto $\mathbb{R}$. Os números reais podem ser construídos como classes de sequências de Cauchy de números racionais. Nessa construção, duas sequências de Cauchy de racionais $(x_n)$ e $(y_n)$ são consideradas equivalentes quando a diferença entre elas tende a zero, isto é, quando $x_n - y_n \to 0$. Cada classe de equivalência formada por essas sequências representa, assim, um número real. Pelo teorema do ponto fixo de Banach, toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo. Em outras palavras, se um espaço métrico é completo e não vazio, qualquer contração definida dele nele próprio possui um único ponto fixo. A tabela a seguir organiza esses quatro resultados sobre sequências de Cauchy e completude.

| Tópico | Enunciado principal |
| --- | --- |
| Limitação em $\mathbb{R}$ | Toda sequência de Cauchy de números reais é limitada. |
| Completude de $\mathbb{R}$ | Em $\mathbb{R}$, toda sequência de Cauchy converge, o que equivale à completude de $\mathbb{R}$. |
| Construção de $\mathbb{R}$ | Os números reais são classes de sequências de Cauchy de racionais, equivalentes quando $x_n - y_n \to 0$. |
| Teorema do ponto fixo de Banach | Toda contração de um espaço métrico completo e não vazio em si mesmo tem exatamente um ponto fixo. |

## Sequências de Cauchy

O estudo das sequências de Cauchy é fundamental para a análise matemática. Uma sequência $(x_n)$ é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual dois termos quaisquer distam menos que $\varepsilon$. Em termos formais, isso significa que, para todo $\varepsilon > 0$, existe $N$ tal que, sempre que $m, n \ge N$, vale $|x_n - x_m| < \varepsilon$. Em outras palavras, os termos da sequência tornam-se arbitrariamente próximos uns dos outros à medida que os índices avançam. Essa condição exige que a proximidade valha entre quaisquer dois termos além do índice $N$, e não apenas entre termos vizinhos.

- Uma sequência é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice a partir do qual $|x_n - x_m| < \varepsilon$ para quaisquer $m, n$ maiores ou iguais a esse índice.
- Toda sequência contrativa, na qual a distância entre termos consecutivos encolhe pelo menos por um fator fixo $c < 1$ a cada passo, é de Cauchy.
- A condição de a diferença entre termos consecutivos tender a zero não é suficiente para garantir que a sequência seja de Cauchy, sendo as somas parciais da série harmônica um contraexemplo.

Considere agora o caso das sequências contrativas. Uma sequência é contrativa quando existe uma constante fixa $0 \le c < 1$ tal que $|x_{n+2} - x_{n+1}| \le c |x_{n+1} - x_n|$ para todo $n$. Como a distância entre termos consecutivos diminui pelo menos por esse fator fixo menor que $1$ a cada passo, o afastamento acumulado entre dois termos quaisquer também pode ser controlado. Por essa razão, toda sequência contrativa satisfaz a definição e é, portanto, uma sequência de Cauchy. Por outro lado, nem toda sequência em que termos consecutivos se aproximam entre si é de Cauchy. A diferença $|x_{n+1} - x_n|$ tender a zero quando $n$ cresce não basta para assegurar que $|x_n - x_m|$ fique pequeno para quaisquer $m$ e $n$ grandes. As somas parciais da série harmônica ilustram exatamente essa limitação e servem como contraexemplo. Nessa sequência, a distância entre termos consecutivos vai a zero, mas ainda assim ela não é de Cauchy.

## Sequências de Cauchy

Toda sequência convergente em $\mathbb{R}$ é de Cauchy. O mesmo princípio de proximidade entre termos aplica-se ao estudo das somas infinitas. Pelo critério de Cauchy para séries, uma série converge se e somente se, para todo $\varepsilon$ positivo, existe um índice a partir do qual qualquer soma de termos consecutivos tem módulo menor que $\varepsilon$. Considerando uma série $\sum a_k$, essa condição equivalente afirma que, dado $\varepsilon > 0$, é possível encontrar um índice $N$ de modo que, para quaisquer índices $m \ge n \ge N$, tem-se a seguinte relação:

$$
\left| \sum_{k=n}^{m} a_k \right| < \varepsilon
$$

Essa equivalência garante que a convergência de uma série é totalmente caracterizada pelo controle do módulo de suas somas parciais consecutivas. Quando passamos de sequências numéricas para sequências de funções definidas em um mesmo domínio, o critério adapta-se para exigir um controle simultâneo em todos os pontos. Pelo critério de Cauchy para convergência uniforme, uma sequência de funções converge uniformemente num conjunto se e somente se, para todo $\varepsilon$ positivo, existe um índice a partir do qual $|f_n(x) - f_m(x)| < \varepsilon$ para todo $x$ do conjunto. Ou seja, dado $\varepsilon > 0$, existe um índice $N$ que depende apenas de $\varepsilon$, e não do ponto $x$, tal que a condição abaixo é satisfeita para todos os índices $n, m \ge N$ e para todo $x$ pertencente ao conjunto:

$$
|f_n(x) - f_m(x)| < \varepsilon
$$

Dessa forma, o critério de Cauchy estabelece uma caracterização completa da convergência uniforme por meio da proximidade uniforme entre quaisquer dois termos suficientemente avançados da sequência de funções.

## Sequências de Cauchy

O estudo das sequências de Cauchy é fundamental para a análise de espaços métricos e dos números reais. Todo subconjunto fechado de um espaço métrico completo é, com a mesma métrica, um espaço completo. Em notação formal, se $(X, d)$ é um espaço métrico completo e $F \subseteq X$ é um subconjunto fechado, então $(F, d)$ também constitui um espaço completo. Dessa forma, a propriedade de completude do espaço ambiente $X$ é preservada em qualquer parte fechada $F$ quando se mantém a métrica original $d$. Se uma sequência de Cauchy tem uma subsequência convergente, então a sequência inteira converge para o mesmo limite. Ou seja, dada uma sequência de Cauchy $(x_n)$, caso exista uma subsequência $(x_{n_k})$ tal que $x_{n_k} \to L$, conclui-se necessariamente que $x_n \to L$. Basta, portanto, identificar um único limite para uma subsequência convergente para garantir a convergência de toda a sequência original $(x_n)$ para esse mesmo valor $L$.

- Todo subconjunto fechado $F$ de um espaço métrico completo $(X, d)$ forma, com a mesma métrica $d$, um espaço completo.
- Se uma sequência de Cauchy $(x_n)$ possui uma subsequência $(x_{n_k})$ convergente para $L$, então toda a sequência $(x_n)$ converge para $L$.
- O produto de duas sequências de Cauchy de números reais resulta em uma sequência de Cauchy.

Por fim, no contexto específico dos números reais, essa classe de sequências apresenta estabilidade sob a operação de multiplicação. O produto de duas sequências de Cauchy de números reais é uma sequência de Cauchy. Assim, se $(a_n)$ e $(b_n)$ são duas sequências de Cauchy em $\mathbb{R}$, a sequência formada pelos produtos termo a termo $(a_n b_n)$ também é uma sequência de Cauchy. Em conjunto, essas três propriedades sintetizam aspectos centrais da completude e da convergência de sequências de Cauchy.
