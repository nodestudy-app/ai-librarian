## Esperança

Para constantes $a$ e $b$, a variância de uma transformação linear satisfaz $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, de modo que somar uma constante não muda a variância. Essa propriedade mostra que o deslocamento causado pela adição de $b$ não altera a dispersão da variável aleatória $X$. Por outro lado, a multiplicação pela constante $a$ escala a variância pelo quadrado desse fator, conforme expresso na igualdade acima.

$$
\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)
$$

Assim, quando se considera apenas a soma de uma constante $b$ à variável $X$, a variância permanece exatamente a mesma. Passando à relação conjunta entre duas variáveis aleatórias, a covariância de $X$ e $Y$ é a esperança do produto dos desvios de cada variável em relação à sua média. Em notação formal, escreve-se a covariância entre $X$ e $Y$ como a esperança do produto $(X - E[X])(Y - E[Y])$.

$$
\mathrm{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]
$$

Cada fator dentro da esperança representa o desvio de uma das variáveis em torno de seu respectivo valor esperado. Por fim, no caso contínuo, a esperança de uma variável aleatória contínua é a integral, em toda a reta, de $x$ multiplicado pela densidade de probabilidade. Representando a densidade de probabilidade por $f(x)$, essa definição assume a forma integral sobre todo o conjunto dos números reais.

$$
E[X] = \int_{-\infty}^{\infty} x f(x) \, dx
$$

Nessa expressão, o valor $x$ é ponderado pela função densidade $f(x)$ ao longo de toda a reta real. Assim, a integração de $x f(x)$ de menos infinito a mais infinito fornece a esperança da variável aleatória contínua.

## Leis dos gases

A lei dos gases ideais relaciona pressão, volume, quantidade de matéria e temperatura por $PV = nRT$. Nessa expressão, $P$ representa a pressão, $V$ representa o volume, $n$ indica a quantidade de matéria e $T$ indica a temperatura. A equação mostra que o produto da pressão pelo volume é igual ao produto da quantidade de matéria, da constante $R$ e da temperatura. Assim, o comportamento de um gás ideal fica descrito pela relação direta entre essas grandezas. Quando há uma mistura de gases, a análise considera a contribuição individual de cada componente. A pressão parcial de um gás numa mistura é a pressão que ele exerceria sozinho no mesmo volume e temperatura. Ou seja, cada gás presente na mistura apresenta uma pressão parcial correspondente àquela que teria caso ocupasse isoladamente o recipiente nas mesmas condições de volume e temperatura. Dessa forma, a descrição de um componente na mistura remete diretamente ao seu comportamento isolado sob o mesmo $V$ e o mesmo $T$.

- A lei dos gases ideais estabelece a relação $PV = nRT$ entre pressão, volume, quantidade de matéria e temperatura.
- A pressão parcial de um gás em uma mistura equivale à pressão que esse gás exerceria sozinho no mesmo volume e na mesma temperatura.
- A lei de Graham determina que a taxa de efusão de um gás é inversamente proporcional à raiz quadrada da sua massa molar.
- A equação de van der Waals corrige a lei dos gases ideais ao incluir um termo para as atrações entre as moléculas e outro para o volume ocupado pelas próprias moléculas.

Além das relações de estado e de mistura, o estudo dos gases aborda a efusão. Pela lei de Graham, a taxa de efusão de um gás é inversamente proporcional à raiz quadrada da sua massa molar. Em termos matemáticos, se $M$ representa a massa molar, a taxa de efusão varia na razão inversa de $\sqrt{M}$. Isso significa que, quanto maior for a massa molar do gás, menor será a sua taxa de efusão, e vice-versa. Por fim, quando se busca ajustar o modelo ideal, recorre-se a uma formulação corrigida. A equação de van der Waals corrige a lei dos gases ideais com um termo para as atrações entre as moléculas e outro para o volume que as próprias moléculas ocupam. Desse modo, a expressão original $PV = nRT$ recebe dois termos de correção distintos, um voltado às atrações entre as moléculas e outro ao volume ocupado pelas próprias moléculas. Essas quatro relações formam o conjunto básico para descrever o comportamento dos gases nesta seção.

## Sequências de Cauchy

Uma sequência é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual dois termos quaisquer distam menos que $\varepsilon$. Em termos formais, para todo $\varepsilon > 0$, há um índice $N$ tal que, se $m, n \ge N$, então $|a_n - a_m| < \varepsilon$. Essa condição exige que todos os termos suficientemente avançados fiquem arbitrariamente próximos uns dos outros, e não apenas os termos vizinhos. De fato, a diferença entre termos consecutivos tender a zero não basta para uma sequência ser de Cauchy. Ou seja, ter $|a_{n+1} - a_n| \to 0$ não garante que $|a_n - a_m|$ se torne menor que $\varepsilon$ para quaisquer $m$ e $n$ grandes. As somas parciais da série harmônica são um contraexemplo clássico desse fenômeno.

- Uma sequência é de Cauchy quando, para todo $\varepsilon > 0$, existe um índice a partir do qual $|a_n - a_m| < \varepsilon$ para quaisquer $m$ e $n$ acima desse índice.
- A condição $|a_{n+1} - a_n| \to 0$ não é suficiente para que a sequência seja de Cauchy, como mostram as somas parciais da série harmônica.
- Os números reais podem ser construídos como classes de sequências de Cauchy de racionais, em que duas sequências são equivalentes quando a diferença entre elas tende a zero.
- Pelo critério de Cauchy para convergência uniforme, uma sequência de funções $(f_n)$ converge uniformemente num conjunto $A$ se e somente se, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual $|f_n(x) - f_m(x)| < \varepsilon$ para todo $x \in A$.

Além de caracterizar o comportamento interno de uma sequência, esse conceito permite construir o conjunto dos números reais a partir dos racionais. Os números reais podem ser obtidos como classes de equivalência de sequências de Cauchy de números racionais. Nessa construção, duas sequências de Cauchy de racionais são equivalentes quando a diferença entre elas tende a zero. Assim, sequências distintas que se aproximam entre si no limite representam o mesmo número real. A mesma ideia se estende naturalmente para sequências de funções definidas em um conjunto. Pelo critério de Cauchy para convergência uniforme, uma sequência de funções $(f_n)$ converge uniformemente em um conjunto $A$ se e somente se, para todo $\varepsilon > 0$, existe um índice $N$ a partir do qual $|f_n(x) - f_m(x)| < \varepsilon$ para todo $x \in A$. Nesse critério, o índice $N$ depende apenas de $\varepsilon$ e vale simultaneamente para todos os pontos $x$ do conjunto considerado. Dessa forma, a proximidade uniforme entre quaisquer duas funções de índices suficientemente grandes equivale à convergência uniforme da sequência.

## Leis dos gases

No estudo dos gases, a temperatura na equação dos gases ideais é sempre absoluta, em kelvin. Essa grandeza, representada por $T$, é sempre expressa em kelvin na equação dos gases ideais. Na mesma equação, a constante dos gases $R$ vale aproximadamente $8{,}314\ \text{J}$ por mol por kelvin. Esse valor numérico é escrito em notação matemática como $R \approx 8{,}314\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$. Pela teoria cinética dos gases, a energia cinética média de translação de uma molécula é três meios de $k$ vezes a temperatura absoluta, em que $k$ é a constante de Boltzmann. Em notação matemática, essa energia cinética média de translação é expressa pela equação a seguir.

$$
E_c = \frac{3}{2} k T
$$

Nessa expressão, $E_c$ representa a energia cinética média de translação de uma molécula, $k$ é a constante de Boltzmann e $T$ é a temperatura absoluta em kelvin. Observa-se, portanto, que a energia cinética média de translação depende diretamente da temperatura absoluta $T$. Como $k$ é uma constante, qualquer aumento ou redução em $T$ altera proporcionalmente o valor de $E_c$. Por fim, gases reais desviam do comportamento ideal em alta pressão e baixa temperatura. Nessas condições de pressão elevada e temperatura reduzida, as aproximações do modelo ideal deixam de se aplicar com exatidão.
