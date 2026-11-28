## Intervalo de confiança

Um intervalo de confiança é construído a partir de um estimador pontual, ao qual se soma e se subtrai uma quantidade chamada margem de erro. Como o intervalo é obtido subtraindo e somando essa mesma quantidade ao centro, a margem de erro corresponde exatamente à metade da largura total do intervalo. No caso em que a variância da população é conhecida, a construção do intervalo de 95% para a média segue diretamente da distribuição amostral da média. O centro do intervalo é a média amostral $\bar{x}$, e a margem de erro é dada por $1{,}96 \cdot \sigma/\sqrt{n}$, em que $\sigma$ é o desvio padrão populacional e $n$ é o tamanho da amostra. Assim, escrevemos:

$$\left( \bar{x} - 1{,}96\,\frac{\sigma}{\sqrt{n}},\; \bar{x} + 1{,}96\,\frac{\sigma}{\sqrt{n}} \right)$$

A largura desse intervalo é a diferença entre o limite superior e o limite inferior, ou seja, $2 \cdot 1{,}96\,\sigma/\sqrt{n}$. Tomando metade dessa largura, recuperamos justamente a margem de erro $1{,}96\,\sigma/\sqrt{n}$, o que confirma a relação geral entre margem de erro e largura descrita acima.

## Números complexos

Os números complexos têm a forma $a + bi$, em que $a$ e $b$ são números reais e $i$ é a unidade imaginária. Nesta seção, organizamos dois resultados fundamentais sobre esses números, apresentados na tabela a seguir.

| Resultado | Enunciado |
| --- | --- |
| Conjugado | O conjugado de $a + bi$ é $a - bi$. |
| Teorema fundamental da álgebra | Todo polinômio não constante de coeficientes complexos tem pelo menos uma raiz complexa. |

O conjugado é obtido trocando-se o sinal da parte imaginária, de modo que o conjugado de $a + bi$ é $a - bi$. Essa operação será usada com frequência nos cálculos do curso. O teorema fundamental da álgebra garante que, se um polinômio tem coeficientes complexos e não é constante, então ele possui pelo menos uma raiz complexa. Em outras palavras, nenhum polinômio não constante de coeficientes complexos fica sem raiz no conjunto dos números complexos. Esse resultado é central para o estudo de equações polinomiais, pois assegura a existência de soluções dentro desse conjunto.

## Integral definida

A integral definida possui propriedades que facilitam seu cálculo e interpretação, e duas delas merecem destaque: a propriedade aditiva e o valor médio de uma função.

- A integral de $f$ entre $a$ e $c$ é a soma das integrais de $a$ a $b$ e de $b$ a $c$, ou seja, $\int_a^c f(x)\,dx = \int_a^b f(x)\,dx + \int_b^c f(x)\,dx$.
- O valor médio de $f$ em $[a, b]$ é a integral de $f$ nesse intervalo dividida por $b - a$, isto é, $\dfrac{1}{b-a}\int_a^b f(x)\,dx$.

A propriedade aditiva permite dividir um intervalo de integração em subintervalos menores. Assim, se conhecemos as integrais de $f$ em $[a, b]$ e em $[b, c]$, obtemos diretamente a integral em $[a, c]$ somando esses dois resultados, desde que $b$ pertença ao intervalo $[a, c]$. Já o valor médio associa um número único à função no intervalo considerado. Ele é obtido dividindo a integral de $f$ em $[a, b]$ pelo comprimento do intervalo, $b - a$. Esse número representa o valor típico de $f$ no intervalo, distribuindo uniformemente o total acumulado pela integral ao longo de $[a, b]$.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta que traduz a incerteza estatística em termos práticos, e seu comportamento depende diretamente das escolhas feitas pelo analista. A relação entre o nível de confiança e a largura do intervalo é fundamental para a interpretação dos resultados. A tabela a seguir resume como o nível de confiança afeta o intervalo e como o intervalo se conecta ao teste de hipóteses.

| Aspecto | Comportamento |
| --- | --- |
| Aumentar o nível de confiança, mantido o tamanho da amostra | Alarga o intervalo |
| Intervalo de 95% para a diferença entre duas médias que não contém zero | Corresponde a rejeitar a igualdade das médias ao nível de 5% |

Observe que, ao aumentar o nível de confiança mantendo o tamanho da amostra fixo, o intervalo se torna mais largo, refletindo a maior garantia exigida na estimativa. Essa mesma lógica conecta a estimação por intervalos à testagem de hipóteses. Quando construímos um intervalo de 95% para a diferença entre duas médias e ele não contém zero, isso corresponde a rejeitar a igualdade das médias ao nível de 5%. Assim, a posição do zero em relação ao intervalo resume a decisão do teste de forma direta e intuitiva.
