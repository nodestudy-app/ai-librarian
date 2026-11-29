## Polinômio de Taylor

O polinômio de Taylor de uma função $f(x)$ em torno de um ponto $a$ é construído a partir das derivadas da função avaliadas nesse ponto, e a ideia central é aproximar $f$ por um polinômio cujos coeficientes seguem o padrão

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(a)}{k!}(x-a)^k.$$

Quando tomamos $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin, pois o desenvolvimento passa a ser feito em torno da origem. Nesse caso, a expressão se simplifica para

$$P_n(x) = \sum_{k=0}^{n} \frac{f^{(k)}(0)}{k!}x^k.$$

Para ver como isso funciona na prática, consideremos a função $f(x) = e^x$. Como a derivada de $e^x$ é ela própria, temos $f^{(k)}(0) = e^0 = 1$ para todo $k$, e cada coeficiente do polinômio de Maclaurin vale $1/k!$. Fazendo o grau do polinômio crescer indefinidamente, obtemos a série de Maclaurin de $e^x$, que é a soma de $x$ elevado a $n$ sobre $n$ fatorial, para $n$ de zero ao infinito:

$$e^x = \sum_{n=0}^{\infty} \frac{x^n}{n!} = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \cdots.$$

Um comportamento diferente aparece com a função $f(x) = \operatorname{sen}(x)$. Suas derivadas em $0$ alternam entre $0$, $1$ e $-1$, de modo que todos os coeficientes das potências pares se anulam. Por essa razão, a série de Maclaurin de $\operatorname{sen}(x)$ contém apenas potências ímpares de $x$, como se observa nos primeiros termos

$$\operatorname{sen}(x) = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \cdots.$$

Assim, os polinômios de Maclaurin fornecem aproximações polinomiais que, ao serem levadas ao limite, recuperam essas séries.

## Limites

O conceito de limite é fundamental para o estudo do comportamento das funções próximas de um ponto. Nesta seção, apresentamos duas ideias essenciais: uma propriedade operacional dos limites e a noção de continuidade.

- O limite da soma de duas funções é a soma dos limites, quando ambos existem, ou seja, se $\lim_{x \to a} f(x)$ e $\lim_{x \to a} g(x)$ existem, então $\lim_{x \to a} [f(x) + g(x)] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x)$.
- Uma função $f$ é contínua em $a$ quando o limite $\lim_{x \to a} f(x)$ existe e é igual a $f(a)$.

A primeira afirmação mostra que, sob a condição de que os limites das funções envolvidas existam individualmente, podemos calcular o limite da soma simplesmente somando os limites obtidos. Essa propriedade simplifica bastante o cálculo de limites de expressões mais complexas, permitindo decompor o problema em partes menores. Já a segunda afirmação conecta o limite com o valor da função no ponto. A continuidade em $a$ exige que o limite exista e coincida com $f(a)$, garantindo que a função não apresente saltos ou comportamentos abruptos naquele ponto.

## Trabalho e energia

Nesta seção, estudamos a relação entre trabalho e energia, dois conceitos fundamentais da mecânica. O ponto central é o teorema trabalho-energia, que afirma que o trabalho da força resultante é igual à variação da energia cinética. Em símbolos, podemos escrever $W_{\text{resultante}} = \Delta E_c$, em que $\Delta E_c$ representa a variação da energia cinética da partícula. Esse teorema conecta a dinâmica do movimento com uma grandeza escalar, o que muitas vezes simplifica a análise de problemas. Quando as forças que atuam sobre o sistema são apenas forças conservativas, ou seja, na ausência de forças dissipativas, a energia mecânica total se conserva. Isso significa que a soma da energia cinética com a energia potencial permanece constante ao longo do movimento, permitindo trocas entre essas duas formas de energia sem perda do valor total. Para medir trabalho e energia, utilizamos o joule como unidade no Sistema Internacional. Um joule é o trabalho realizado por uma força de um newton ao longo de um metro, o que corresponde a $1\,\text{J} = 1\,\text{N} \cdot 1\,\text{m}$. Em resumo, os pontos essenciais desta seção são:

- O teorema trabalho-energia diz que o trabalho da força resultante é igual à variação da energia cinética.
- Na ausência de forças dissipativas, a energia mecânica total se conserva.
- Um joule é o trabalho realizado por uma força de um newton ao longo de um metro.

Com esses resultados, você terá as ferramentas básicas para analisar situações em que forças realizam trabalho sobre corpos em movimento.

## Elasticidade

A elasticidade-preço da demanda mede a sensibilidade da quantidade demandada a variações no preço, e ela pode ser calculada por $E = \frac{\Delta Q / Q}{\Delta P / P}$. Quando a demanda é inelástica, ou seja, quando $|E| < 1$, os consumidores reagem pouco às mudanças de preço. Nesse caso, um aumento de preço aumenta a receita total, pois a queda na quantidade vendida é proporcionalmente menor do que o ganho percentual no preço. A resposta da demanda também depende do horizonte de tempo considerado. A demanda costuma ser mais elástica no longo prazo do que no curto prazo, já que consumidores têm mais tempo para ajustar seus hábitos e encontrar substitutos. A tabela a seguir resume essas relações.

| Situação | Elasticidade | Efeito sobre a receita total |
| --- | --- | --- |
| Demanda inelástica | $|E| < 1$ | Aumento de preço aumenta a receita total |
| Longo prazo comparado ao curto prazo | Demanda mais elástica no longo prazo | Consumidores se ajustam mais ao longo do tempo |

Em síntese, o comportamento da receita total diante de mudanças de preço depende diretamente do grau de elasticidade da demanda, e esse grau tende a se alterar conforme o horizonte de tempo analisado.
