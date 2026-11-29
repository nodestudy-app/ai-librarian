## Sequências de Cauchy

Uma sequência é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice a partir do qual dois termos quaisquer distam menos que $\varepsilon$. Em termos formais, essa condição exige que exista um índice $N$ tal que, sempre que $m, n \ge N$, a distância entre os termos de índices $m$ e $n$ seja estritamente menor que $\varepsilon$. Dessa forma, os termos da sequência tornam-se arbitrariamente próximos uns dos outros à medida que os índices avançam. O comportamento dessas sequências depende diretamente do conjunto numérico em que estão inseridas. Nos racionais, existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de $\sqrt{2}$. Assim, a condição de Cauchy não garante a existência de limite dentro de $\mathbb{Q}$. Em contraste, em $\mathbb{R}$, toda sequência de Cauchy converge; isso equivale à completude de $\mathbb{R}$. Sempre que uma sequência de números reais satisfaz a condição de aproximação mútua entre seus termos para todo $\varepsilon > 0$, existe um número real que é seu limite.

| Contexto | Condição de Cauchy | Comportamento |
| :--- | :--- | :--- |
| Sequência numérica geral | Para todo $\varepsilon > 0$, termos após certo índice distam menos que $\varepsilon$ | Aproximação mútua entre termos |
| Números racionais ($\mathbb{Q}$) | Aproximações decimais de $\sqrt{2}$ | Existem sequências de Cauchy que não convergem em $\mathbb{Q}$ |
| Números reais ($\mathbb{R}$) | Toda sequência de Cauchy | Converge em $\mathbb{R}$, o que equivale à completude de $\mathbb{R}$ |
| Sequência de funções | Para todo $\varepsilon > 0$, $|f_n(x) - f_m(x)| < \varepsilon$ para todo $x$ do conjunto | Equivale à convergência uniforme no conjunto |

A mesma ideia estende-se do estudo de sequências numéricas para o de sequências de funções definidas em um conjunto. Pelo critério de Cauchy para convergência uniforme, uma sequência de funções converge uniformemente num conjunto se e somente se, para todo $\varepsilon > 0$, existe um índice a partir do qual $|f_n(x) - f_m(x)| < \varepsilon$ para todo $x$ do conjunto. Note-se que o mesmo índice deve servir simultaneamente para todos os pontos $x$ do conjunto considerado, assegurando que a diferença entre $f_n(x)$ e $f_m(x)$ permaneça menor que $\varepsilon$ em todo o domínio. Como se trata de uma equivalência, a convergência uniforme implica essa desigualdade e, reciprocamente, a validade da desigualdade para todo $\varepsilon > 0$ garante a convergência uniforme da sequência de funções no conjunto.

## Esperança

A variância é a esperança do quadrado do desvio em relação à média. Em termos formais, sendo $E[X]$ a média de $X$, o desvio em relação à média é dado por $X - E[X]$. Ao elevar esse desvio ao quadrado e tomar a esperança dessa quantidade, obtém-se $\text{Var}(X) = E[(X - E[X])^2]$. Essa formulação mostra que a variância corresponde à esperança dos desvios quadráticos em torno de $E[X]$. Além da definição direta, é importante observar como a variância se comporta diante de constantes. Para constantes $a$ e $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, de modo que somar uma constante não muda a variância. Quando se soma a constante $b$, a variância de $X + b$ permanece igual a $\text{Var}(X)$. Por outro lado, a multiplicação pela constante $a$ altera a variância pelo fator $a^2$. Assim, o termo constante $b$ não modifica o valor de $\text{Var}(aX + b)$.

- A variância é a esperança do quadrado do desvio em relação à média, expressa por $\text{Var}(X) = E[(X - E[X])^2]$.
- Para constantes $a$ e $b$, vale $\text{Var}(aX + b) = a^2 \text{Var}(X)$, de modo que somar uma constante não muda a variância.
- Pela desigualdade de Jensen, para toda função convexa $g$ vale $g(E[X]) \le E[g(X)]$.
- Variáveis independentes têm covariância zero, mas covariância zero não implica independência.

Outro resultado central é a desigualdade de Jensen. Pela desigualdade de Jensen, para toda função convexa $g$ vale $g(E[X]) \le E[g(X)]$. Essa relação compara o valor da função convexa $g$ aplicado à esperança $E[X]$ com a esperança da função aplicada a $X$, isto é, $E[g(X)]$. Dessa forma, $g(E[X])$ é sempre menor ou igual a $E[g(X)]$ para qualquer função convexa $g$. Por fim, convém destacar a relação entre independência e covariância. Variáveis independentes têm covariância zero, mas covariância zero não implica independência. Isso significa que a independência garante que a covariância seja igual a zero. Contudo, a recíproca não é verdadeira, pois covariância zero não permite concluir que as variáveis sejam independentes.

## Leis dos gases

A lei dos gases ideais estabelece uma relação direta entre a pressão, o volume, a quantidade de matéria e a temperatura de um gás. Essa relação é expressa matematicamente pela equação que reúne essas quatro grandezas fundamentais.

$$
PV = nRT
$$

Nessa expressão, $P$ representa a pressão, $V$ indica o volume, $n$ corresponde à quantidade de matéria e $T$ designa a temperatura. Isolando a pressão, obtém-se $P = \frac{nRT}{V}$, o que mostra que a pressão varia diretamente com a quantidade de matéria e a temperatura e inversamente com o volume. Da mesma forma, ao isolar o volume, tem-se $V = \frac{nRT}{P}$, evidenciando como o volume responde às variações de pressão, quantidade de matéria e temperatura. Embora a equação $PV = nRT$ descreva o modelo ideal, os gases reais nem sempre seguem exatamente essa relação em todas as condições. Em particular, os gases reais desviam do comportamento ideal quando submetidos a alta pressão e baixa temperatura. Nessas condições, a igualdade $PV = nRT$ deixa de representar com precisão a relação entre pressão, volume, quantidade de matéria e temperatura. Assim, a aplicabilidade da lei dos gases ideais depende diretamente das condições de pressão e temperatura às quais o gás está submetido. Além das relações expressas pela lei dos gases ideais, a lei de Graham descreve como a taxa de efusão de um gás depende da sua massa molar. Segundo essa lei, a taxa de efusão de um gás é inversamente proporcional à raiz quadrada da sua massa molar. Representando a taxa de efusão por $r$ e a massa molar por $M$, essa proporcionalidade inversa pode ser escrita em forma algébrica.

$$
r \propto \frac{1}{\sqrt{M}}
$$

Dessa relação decorre que, quanto maior for a massa molar $M$ de um gás, menor será a sua taxa de efusão $r$. Inversamente, um gás com massa molar menor apresenta uma taxa de efusão maior, mantendo-se a dependência com $\frac{1}{\sqrt{M}}$.

## Reagente limitante

Para identificar o limitante, dividem-se os mols de cada reagente pelo respectivo coeficiente estequiométrico. Representando a quantidade de matéria de um reagente por $n$ e o seu coeficiente estequiométrico por $\nu$, essa razão é dada por $n / \nu$. Ao comparar o valor de $n / \nu$ obtido para cada reagente, determina-se qual deles atua como o reagente limitante. Quando os reagentes se encontram dissolvidos, é necessário obter primeiro a quantidade de matéria presente em cada solução antes de efetuar essa divisão. A quantidade de matéria de um soluto em solução é o produto da sua concentração em quantidade de matéria pelo volume da solução. Em notação simbólica, sendo $c$ a concentração em quantidade de matéria e $V$ o volume da solução, a quantidade de matéria $n$ do soluto é expressa por $n = c \cdot V$. Dessa forma, substituindo $n$ pelo produto $c \cdot V$, a razão para identificar o limitante passa a ser $(c \cdot V) / \nu$. Após a identificação do reagente limitante, torna-se possível estabelecer quanto produto pode ser formado na reação. O rendimento teórico é calculado a partir do reagente limitante, nunca do reagente em excesso. Como o cálculo do rendimento teórico depende exclusivamente do reagente limitante, a quantidade do reagente em excesso não determina o máximo de produto que se pode obter. Além da quantidade de produto, também é possível relacionar as massas totais antes e depois da reação. Num sistema fechado, pela conservação da massa, a massa dos produtos formados mais a do reagente que sobrou é igual à massa total dos reagentes iniciais. Denotando a massa total dos reagentes iniciais por $m_{\text{inicial}}$, a massa dos produtos formados por $m_{\text{produtos}}$ e a massa do reagente que sobrou por $m_{\text{sobra}}$, tem-se $m_{\text{produtos}} + m_{\text{sobra}} = m_{\text{inicial}}$. Os pontos principais dessa análise podem ser resumidos a seguir:

- Para identificar o limitante, dividem-se os mols de cada reagente pelo respectivo coeficiente estequiométrico, ou seja, calcula-se $n / \nu$.
- A quantidade de matéria de um soluto em solução é o produto da sua concentração em quantidade de matéria pelo volume da solução ($n = c \cdot V$).
- O rendimento teórico é calculado a partir do reagente limitante, nunca do reagente em excesso.
- Num sistema fechado, pela conservação da massa, a massa dos produtos formados mais a do reagente que sobrou é igual à massa total dos reagentes iniciais ($m_{\text{produtos}} + m_{\text{sobra}} = m_{\text{inicial}}$).
