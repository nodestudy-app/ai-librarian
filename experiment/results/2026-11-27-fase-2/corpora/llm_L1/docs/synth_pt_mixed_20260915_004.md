## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta central do cálculo para aproximar funções por polinômios. Dada uma função $f$ e um ponto $a$, o polinômio de Taylor de grau $n$ de $f$ em torno de $a$ é construído de modo a reproduzir o comportamento local da função nesse ponto. A tabela a seguir resume as propriedades fundamentais que caracterizam esse polinômio e um exemplo clássico de série associada.

| Propriedade | Enunciado |
| --- | --- |
| Ajuste no ponto $a$ | O polinômio de Taylor de grau $n$ de $f$ em torno de $a$ tem o mesmo valor e as mesmas derivadas até a ordem $n$ que $f$ no ponto $a$. |
| Estrutura da série de Maclaurin de $\sin(x)$ | A série de Maclaurin de $\sin(x)$ contém apenas potências ímpares de $x$. |

A primeira propriedade da tabela mostra por que o polinômio de Taylor é uma boa aproximação local: em $x = a$, ele coincide com $f$ não apenas no valor, mas também em todas as derivadas até a ordem $n$, ou seja, $P_n^{(k)}(a) = f^{(k)}(a)$ para $k = 0, 1, \dots, n$. A segunda propriedade ilustra como a estrutura de uma função se reflete em sua série. Como a série de Maclaurin é o caso particular do polinômio de Taylor em torno de $a = 0$, o fato de ela conter apenas potências ímpares de $x$ está de acordo com o comportamento da função seno.

## Limites

Um dos limites mais importantes do cálculo é o limite de $\frac{\sen(x)}{x}$ quando $x$ tende a zero, cujo valor é igual a $1$. Esse resultado é frequentemente utilizado em situações envolvendo funções trigonométricas, pois permite simplificar expressões nas quais aparecem razões entre o seno de um ângulo e o próprio ângulo. É importante observar que a variável $x$ deve estar medida em radianos para que o valor do limite seja exatamente $1$. Podemos escrever esse resultado de forma resumida como $\lim_{x \to 0} \frac{\sen(x)}{x} = 1$. Esse limite é um exemplo clássico de situação em que a substituição direta do valor ao qual a variável tende produziria uma indeterminação do tipo $\frac{0}{0}$, mas o comportamento da função nas proximidades de zero é perfeitamente definido e converge para o valor $1$.

## Polinômio de Taylor

Seja $f$ uma função com derivada em um ponto $a$. Queremos aproximar $f$ por um polinômio de grau 1 que coincida com $f$ em $a$ e cuja derivada coincida com $f'(a)$. Escrevemos

$$p_1(x) = f(a) + f'(a)(x-a).$$

De fato, temos $p_1(a) = f(a)$ e $p_1'(x) = f'(a)$, de modo que as condições desejadas são satisfeitas. Esse polinômio é exatamente a reta tangente ao gráfico de $f$ no ponto $a$, pois sua inclinação é $f'(a)$ e ele passa pelo ponto $(a, f(a))$. Assim, o polinômio de Taylor de grau 1 é a reta tangente ao gráfico de $f$ no ponto $a$. Essa observação mostra que a aproximação de primeira ordem nada mais é do que a linearização da função em torno de $a$.

## Limites

O estudo de limites se apoia em algumas ideias fundamentais que organizam todo o cálculo com funções. A primeira delas diz respeito ao comportamento de somas: o limite da soma de duas funções é a soma dos limites, quando ambos existem. Em símbolos, se $\lim_{x \to a} f(x)$ e $\lim_{x \to a} g(x)$ existem, então $\lim_{x \to a} [f(x) + g(x)] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x)$. Essa propriedade permite calcular limites de expressões mais complexas a partir de limites de parcelas mais simples, desde que cada parcela tenha limite bem definido no ponto em questão. Uma segunda ideia, igualmente importante, é que o limite de uma função em um ponto não depende do valor da função nesse ponto. O que interessa é o comportamento da função nas vizinhanças do ponto, e não o valor que ela assume exatamente nele. Por isso, uma função pode até não estar definida em um ponto e, ainda assim, ter limite nesse ponto. Por fim, a noção de limite lateral completa o quadro. Um limite existe quando os limites laterais à esquerda e à direita existem e são iguais. Escrevendo $\lim_{x \to a^-} f(x)$ para o limite lateral à esquerda e $\lim_{x \to a^+} f(x)$ para o limite lateral à direita, temos que $\lim_{x \to a} f(x)$ existe exatamente quando $\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x)$. Podemos resumir os pontos essenciais desta seção da seguinte forma:

- O limite da soma de duas funções é a soma dos limites, quando ambos existem, isto é, $\lim_{x \to a} [f(x) + g(x)] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x)$.
- O limite de uma função em um ponto não depende do valor da função nesse ponto, mas sim do comportamento da função em sua vizinhança.
- Um limite existe quando os limites laterais à esquerda e à direita existem e são iguais, ou seja, quando $\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x)$.

Essas três ideias se conectam: os limites laterais garantem a existência do limite, o valor no ponto é irrelevante para essa existência, e, uma vez existindo, o limite da soma pode ser obtido somando-se os limites das parcelas.
