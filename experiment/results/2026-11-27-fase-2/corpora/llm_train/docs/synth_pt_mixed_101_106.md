## Números complexos

Os números complexos introduzem a unidade imaginária $i$, que satisfaz $i^2 = -1$. Essa relação é o ponto de partida para toda a aritmética com números complexos, pois permite trabalhar com raízes de números negativos de maneira consistente. A partir dela, cada número complexo pode ser escrito na forma $a + bi$, com $a$ e $b$ reais. A tabela a seguir resume as duas propriedades fundamentais desta seção.

| Propriedade | Enunciado | Interpretação |
|---|---|---|
| Unidade imaginária | $i^2 = -1$ | Define o comportamento de $i$ nas operações |
| Produto pelo conjugado | $z \cdot \overline{z} = \lvert z \rvert^2$ | Liga o conjugado ao módulo do número |

Observe que a primeira propriedade descreve a unidade imaginária isoladamente, enquanto a segunda envolve um número complexo $z$ e seu conjugado $\overline{z}$. O produto de um número complexo pelo seu conjugado é o quadrado do seu módulo, o que fornece uma forma direta de calcular $\lvert z \rvert^2$ sem extrair raízes. Assim, as duas propriedades se complementam: uma fixa o valor de $i^2$, e a outra conecta a operação de conjugação à noção de módulo.

## Teorema central do limite

O teorema central do limite afirma que, para amostras grandes, a média amostral $\bar{X}$ se comporta aproximadamente como uma normal, mesmo que a população não seja normal. Se a população tem média $\mu$ e variância $\sigma^2$, então, para $n$ grande, vale aproximadamente

$$\bar{X} \sim N\!\left(\mu, \frac{\sigma^2}{n}\right).$$

Padronizando, obtemos

$$\frac{\bar{X}-\mu}{\sigma/\sqrt{n}} \approx N(0,1).$
Desse resultado segue que
$$P\!\left(\bar{X} - z_{\alpha/2}\frac{\sigma}{\sqrt{n}} \le \mu \le \bar{X} + z_{\alpha/2}\frac{\sigma}{\sqrt{n}}\right) \approx 1-\alpha,$$

o que fornece um intervalo de confiança aproximado para a média. Assim, o teorema central do limite justifica intervalos de confiança aproximados para a média com amostras grandes, pois garante que a probabilidade de cobertura do intervalo é aproximadamente a nominal mesmo sem normalidade populacional.

## Limites

O conceito de limite é central no estudo do cálculo, pois permite descrever o comportamento de uma função quando a variável se aproxima de um determinado ponto. Uma das características mais importantes desse conceito é que o limite de uma função em um ponto não depende do valor da função nesse ponto. Em outras palavras, ao calcular $\lim_{x \to a} f(x)$, não é necessário conhecer, nem mesmo utilizar, o valor $f(a)$; a função pode até não estar definida em $a$, e ainda assim o limite pode existir. Isso significa que o limite descreve a tendência da função nas vizinhanças do ponto, e não o que acontece exatamente nele. Essa ideia se combina com as operações entre funções por meio de propriedades aritméticas do limite. Entre elas, destaca-se que o limite da soma de duas funções é a soma dos limites, quando ambos existem. Simbolicamente, se $\lim_{x \to a} f(x)$ e $\lim_{x \to a} g(x)$ existem, então $\lim_{x \to a} [f(x) + g(x)] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x)$. Observe que a hipótese da existência dos dois limites é essencial para que a propriedade possa ser aplicada.

## Teorema central do limite

A lei dos grandes números afirma que a média amostral converge para a média populacional à medida que o tamanho da amostra cresce. Essa convergência, porém, não descreve como os valores da média amostral flutuam em torno desse limite. É exatamente essa flutuação que o teorema central do limite descreve, complementando a lei dos grandes números. Para entender o resultado, considere variáveis aleatórias $X_1, X_2, \ldots, X_n$ independentes e identicamente distribuídas, com média $\mu$ e variância $\sigma^2$ finita. A exigência de variância finita é essencial: o teorema central do limite exige que as variáveis tenham variância finita, e sem essa hipótese o argumento a seguir não se aplica. A média amostral é dada por

$$\bar{X}_n = \frac{X_1 + X_2 + \cdots + X_n}{n}.$$

Subtraindo a média populacional e escalando pelo desvio padrão da média, obtemos a quantidade padronizada

$$Z_n = \frac{\bar{X}_n - \mu}{\sigma / \sqrt{n}}.$$

O teorema central do limite diz que, para $n$ grande, a distribuição de $Z_n$ se aproxima da distribuição normal padrão. Em outras palavras, a média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal, independentemente da forma da distribuição comum das variáveis originais. Assim, as duas leis se complementam: a lei dos grandes números garante que a média amostral se aproxima da média populacional, enquanto o teorema central do limite diz que a média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal, descrevendo a forma da flutuação em torno dela.
