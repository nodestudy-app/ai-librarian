## Leis dos gases

Para analisar o comportamento de um gás, considera-se o fator de compressibilidade $Z$, definido pela razão $Z = \frac{PV}{nRT}$. Para um gás ideal, o fator de compressibilidade vale $1$. Quando se trata de um gás real, o afastamento de $Z$ em relação ao valor $1$ mede o desvio desse gás em relação ao comportamento ideal.

$$
Z = \frac{PV}{nRT}
$$

A partir dessa expressão, verifica-se que, no caso ideal em que $Z = 1$, a razão $\frac{PV}{nT}$ iguala-se à constante dos gases $R$.

$$
Z = 1 \implies \frac{PV}{nT} = R
$$

A constante dos gases $R$ vale aproximadamente $8{,}314\text{ J}$ por mol por kelvin. Esse valor aproximado de $8{,}314\text{ J}$ por mol por kelvin fixa a constante de proporcionalidade que aparece no denominador do fator de compressibilidade. Ao considerar uma mistura gasosa, torna-se necessário caracterizar a contribuição de cada gás presente no sistema. A pressão parcial de um gás numa mistura é a pressão que ele exerceria sozinho no mesmo volume e temperatura. Dessa forma, se um componente da mistura ocupasse isoladamente o mesmo volume $V$ à mesma temperatura $T$, a pressão produzida por ele nessa condição corresponderia exatamente à sua pressão parcial.

## Reagente limitante

A identificação do reagente limitante em um processo químico está diretamente ligada às condições específicas de cada preparação. Qual reagente é o limitante depende das quantidades misturadas, e não da identidade das substâncias, de modo que a mesma reação pode ter limitantes diferentes em experimentos diferentes. Isso significa que nenhuma substância carrega em si mesma o papel fixo de limitante. Quando se altera a proporção entre os reagentes adicionados ao sistema, o papel de limitante pode passar de uma substância para outra, mesmo que a transformação química seja exatamente a mesma. Portanto, ao analisar uma reação, não basta conhecer quais são as substâncias envolvidas. É necessário considerar as quantidades efetivamente reunidas em cada experimento particular para saber qual reagente será o limitante naquela situação. Além da determinação do reagente limitante, a análise quantitativa de um experimento envolve a comparação entre o que se espera obter e o que realmente se obtém ao final. O rendimento real costuma ficar abaixo do teórico por causa de reações incompletas, reações paralelas e perdas na separação do produto. Em outras palavras, a quantidade de produto efetivamente obtida na prática tende a ser menor do que a quantidade máxima prevista teoricamente. Cada um desses três fatores contribui para essa diferença entre o resultado prático e o valor teórico. Quando a reação não se completa, parte dos reagentes deixa de se converter no produto desejado. Da mesma forma, a ocorrência de reações paralelas desvia parte do material, enquanto perdas durante a separação reduzem a quantidade final recolhida do produto. Ao avaliar as quantidades misturadas em um experimento, é preciso considerar que a comparação direta de massas não define o reagente limitante. O reagente presente em menor massa não é necessariamente o reagente limitante. Assim, observar apenas qual substância foi adicionada em menor massa não permite concluir qual delas será a limitante na reação. Mesmo que um reagente esteja em menor massa em relação a outro, ele pode não atuar como o reagente limitante daquele experimento. Dessa forma, a menor massa não funciona como critério suficiente para identificar o reagente limitante. Em conjunto, essas ideias mostram que a análise de uma reação exige atenção às quantidades misturadas, sem presumir que a menor massa defina o limitante, e reconhecendo que o rendimento real tende a ficar abaixo do teórico.

## Esperança

A esperança de uma variável aleatória discreta é a soma dos valores ponderados por suas probabilidades. Em termos formais, para uma variável aleatória discreta $X$ que assume valores $x$ com probabilidades $P(X = x)$, a esperança é dada por $E(X) = \sum x P(X = x)$. Cada valor possível de $X$ contribui para essa soma na proporção direta da sua probabilidade de ocorrência. Desse modo, a esperança reúne todos os valores da variável aleatória discreta em uma única quantidade, ponderando cada um deles pelo seu respectivo peso probabilístico. Essa formulação é fundamental para a análise das variáveis aleatórias discretas e serve de base para a compreensão de outras medidas associadas a elas. A partir do conceito de esperança, é possível caracterizar a variância de uma variável aleatória. A variância é a esperança do quadrado do desvio em relação à média. Se denotarmos a média por $\mu = E(X)$, o desvio de $X$ em relação à média é dado por $X - \mu$, e o quadrado desse desvio é $(X - \mu)^2$. Assim, a variância de $X$, representada por $\mathrm{Var}(X)$, expressa-se como $\mathrm{Var}(X) = E[(X - \mu)^2]$. Ao tomar a esperança do quadrado do desvio em relação à média, a variância resume como os desvios quadráticos se distribuem em torno de $\mu$. Com essa definição estabelecida, podemos examinar como a variância se comporta quando combinamos variáveis aleatórias ou as submetemos a transformações com constantes. Quando consideramos duas variáveis aleatórias $X$ e $Y$, a variância de uma soma é $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$. Essa expressão mostra que a variância da soma $X + Y$ não se limita à soma das variâncias individuais $\mathrm{Var}(X)$ e $\mathrm{Var}(Y)$. Além das variâncias de cada variável isoladamente, a fórmula incorpora o termo $2\mathrm{Cov}(X, Y)$, que envolve a covariância entre $X$ e $Y$. Portanto, para determinar $\mathrm{Var}(X + Y)$, é necessário somar $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$ e o dobro de $\mathrm{Cov}(X, Y)$. Essa relação evidencia como a variância da soma depende tanto das variâncias individuais quanto do termo conjunto $2\mathrm{Cov}(X, Y)$. Por fim, convém analisar o efeito de constantes sobre a variância de uma variável aleatória. Para constantes $a$ e $b$, $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, de modo que somar uma constante não muda a variância. Nessa expressão, a constante multiplicativa $a$ aparece elevada ao quadrado multiplicando $\mathrm{Var}(X)$, enquanto a constante aditiva $b$ não figura no resultado final. Isso significa que adicionar $b$ à variável $aX$ deixa a variância inalterada, mantendo-a igual a $\mathrm{Var}(aX) = a^2 \mathrm{Var}(X)$. Em síntese, multiplicar $X$ por $a$ multiplica a variância por $a^2$, ao passo que somar $b$ não produz qualquer alteração na variância.

## Reagente limitante

A quantidade de matéria de uma amostra, em mols, é a sua massa dividida pela massa molar da substância. Em termos formais, sendo $n$ a quantidade de matéria, $m$ a massa da amostra e $M$ a massa molar da substância, essa relação é expressa pela razão entre as duas grandezas.

$$
n = \frac{m}{M}
$$

Essa expressão permite converter a massa medida de qualquer reagente na correspondente quantidade em mols. Para identificar o limitante, dividem-se os mols de cada reagente pelo respectivo coeficiente estequiométrico. Se $n_i$ representa a quantidade de matéria em mols de um reagente e $\nu_i$ o seu coeficiente estequiométrico na equação da reação, calcula-se o quociente correspondente para cada reagente.

$$
q_i = \frac{n_i}{\nu_i}
$$

Esses quocientes permitem identificar o reagente limitante. Uma vez identificado o reagente limitante, determina-se a parcela não consumida do reagente que está em excesso. A quantidade que sobra do reagente em excesso é a quantidade inicial dele menos a que reage com todo o reagente limitante. Denotando por $n_{\text{sobra}}$ a quantidade restante, por $n_{\text{inicial}}$ a quantidade inicial do reagente em excesso e por $n_{\text{reage}}$ a quantidade que reage com todo o reagente limitante, obtém-se a diferença direta entre essas quantidades.

$$
n_{\text{sobra}} = n_{\text{inicial}} - n_{\text{reage}}
$$

Dessa forma, o consumo completo do reagente limitante fixa exatamente a fração do reagente em excesso que permanece sem reagir ao final do processo. Por fim, o balanço global das massas relaciona todos os materiais presentes antes e depois da reação. Num sistema fechado, pela conservação da massa, a massa dos produtos formados mais a do reagente que sobrou é igual à massa total dos reagentes iniciais. Representando por $m_{\text{produtos}}$ a massa dos produtos formados, por $m_{\text{sobra}}$ a massa do reagente que sobrou e por $m_{\text{iniciais}}$ a massa total dos reagentes iniciais, a igualdade resume o balanço completo do sistema.

$$
m_{\text{produtos}} + m_{\text{sobra}} = m_{\text{iniciais}}
$$

Assim, a soma das massas finais no sistema fechado corresponde integralmente à massa total dos reagentes presentes no início da reação.
