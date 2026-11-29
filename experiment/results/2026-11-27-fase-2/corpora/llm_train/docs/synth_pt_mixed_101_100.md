## Distribuição normal

A distribuição normal é um dos modelos mais utilizados para descrever variáveis contínuas, e três ideias centrais a seu respeito organizam o estudo desta seção. A primeira ideia é a padronização. Dada uma variável com distribuição normal de média $\mu$ e desvio padrão $\sigma$, padronizar essa variável consiste em subtrair a média e dividir pelo desvio padrão, ou seja, trabalhar com $Z = (X - \mu)/\sigma$. O resultado desse procedimento é uma variável com distribuição normal padrão, de média $0$ e desvio padrão $1$. A tabela a seguir resume as três ideias desta seção.

| Ideia | Enunciado |
|---|---|
| Padronização | Subtrair a média e dividir pelo desvio padrão dá a normal padrão. |
| Regra dos 1,96 desvios | Cerca de 95% da probabilidade fica a menos de 1,96 desvio padrão da média. |
| Caudas da densidade | A densidade nunca chega a zero, embora fique muito pequena longe da média. |

A segunda ideia quantifica a concentração de probabilidade em torno da média. Na distribuição normal, cerca de 95% da probabilidade fica a menos de 1,96 desvio padrão da média, isto é, no intervalo de $\mu - 1{,}96\,\sigma$ a $\mu + 1{,}96\,\sigma$. Esse valor de 1,96 é justamente o que conecta a padronização à prática: como a normal padrão tem média $0$ e desvio padrão $1$, o intervalo central de 95% nela vai de $-1{,}96$ a $1{,}96$, e a padronização permite transportar essa informação para qualquer normal. A terceira ideia diz respeito ao comportamento da densidade nas caudas. A densidade da normal nunca chega a zero, embora fique muito pequena longe da média. Em outras palavras, por mais distante da média que se escolha um ponto, a curva ainda apresenta altura positiva, ainda que desprezível na prática.

## Números complexos

Os números complexos podem ser escritos na forma $a + bi$, em que $a$ e $b$ são números reais e $i$ é a unidade imaginária. Para um número nessa forma, o módulo é dado por $\sqrt{a^2 + b^2}$, que corresponde à distância do ponto $(a, b)$ até a origem no plano complexo. Essa medida de tamanho será útil quando considerarmos a multiplicação de complexos. Além da forma $a + bi$, um número complexo pode ser descrito na forma polar, por meio de um módulo e de um argumento, que é um ângulo. Nessa representação, a operação de multiplicação adquire uma interpretação geométrica muito simples: ao multiplicar dois números complexos na forma polar, multiplicam-se os módulos e somam-se os argumentos. Assim, o produto tem módulo igual ao produto dos módulos dos fatores e argumento igual à soma dos argumentos dos fatores. Essa regra torna a forma polar especialmente conveniente para efetuar produtos, pois reduz a multiplicação a operações simples sobre módulos e ângulos. Os números complexos também possuem uma propriedade fundamental no estudo de equações polinomiais. Pelo teorema fundamental da álgebra, todo polinômio não constante de coeficientes complexos tem pelo menos uma raiz complexa. Em outras palavras, não é necessário sair do conjunto dos números complexos para encontrar raízes de polinômios com coeficientes complexos, pois uma raiz desse tipo sempre existe. Esse resultado garante que o conjunto dos números complexos é suficiente para a resolução de equações polinomiais desse tipo, e ele se conecta naturalmente às operações vistas antes, já que as raízes de um polinômio são números complexos sujeitos às mesmas regras de módulo, argumento e multiplicação apresentadas nesta seção.

## Teorema fundamental do cálculo

O teorema fundamental do cálculo conecta derivadas e integrais e permite calcular derivadas de funções definidas por integrais com limites variáveis. Suponha que $f$ seja contínua e que $g$ seja derivável. Queremos derivar a função dada pela integral de $f$ de $a$ até $g(x)$. Pela regra da cadeia, escrevemos a derivada como o limite da taxa de variação do limite superior multiplicada pela derivada da integral em relação ao próprio limite superior. Assim, obtemos

$$\frac{d}{dx}\int_{a}^{g(x)} f(t)\,dt = f(g(x))\cdot g'(x).$$

Esse resultado mostra que, para derivar uma integral cujo limite superior é uma função derivável, basta avaliar a função integranda no limite superior e multiplicar pela derivada desse limite superior. O teorema fundamental também traz uma consequência importante sobre primitivas. Se duas funções são primitivas de uma mesma função em um intervalo, então elas diferem por uma constante. De fato, a diferença entre as duas primitivas tem derivada nula em todo ponto do intervalo, e isso garante que essa diferença é constante. Em resumo, a derivada da integral com limite superior $g(x)$ é $f(g(x))\cdot g'(x)$, e primitivas de uma mesma função em um intervalo diferem apenas por uma constante.

## Distribuição normal

A distribuição normal é o modelo de probabilidade mais importante da estatística, e suas propriedades fundamentais decorrem diretamente de sua forma de sino. A curva da distribuição normal é simétrica em torno da média $\mu$, o que significa que os lados esquerdo e direito são imagens espelhadas um do outro. Essa simetria implica que a média coincide com a mediana e com a moda, pois todos os três se situam exatamente no ponto central da distribuição, onde a densidade atinge seu valor máximo. Para compreender a concentração de probabilidade em torno do centro, considere uma normal com média $\mu$ e desvio padrão $\sigma$. A probabilidade de uma observação ficar a menos de um desvio padrão da média é dada por

$$P(\mu - \sigma < X < \mu + \sigma) \approx 0{,}68.$$

Ou seja, cerca de 68% da probabilidade fica a menos de um desvio padrão da média, o que mostra que a maior parte dos valores se agrupa na região central da curva. Esse resultado é uma consequência direta da forma específica da densidade normal, que decai rapidamente à medida que nos afastamos de $\mu$. Um caso particular merece destaque: a normal padrão, que corresponde à distribuição normal com média zero e variância um. Qualquer normal pode ser transformada na normal padrão por meio da padronização

$$Z = \frac{X - \mu}{\sigma},$$

e a distribuição de $Z$ é exatamente a normal padrão. Assim, a simetria em torno da média, a coincidência entre média, mediana e moda, a concentração de aproximadamente 68% da probabilidade dentro de um desvio padrão e o caso especial da normal padrão formam o conjunto básico de propriedades necessárias para trabalhar com esse modelo.
