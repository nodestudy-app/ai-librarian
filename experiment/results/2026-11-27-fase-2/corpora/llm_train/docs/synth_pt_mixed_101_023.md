## Séries numéricas

As séries numéricas podem convergir ou divergir, e exemplos clássicos ilustram bem esses comportamentos distintos.

| Série | Comportamento | Observação |
| --- | --- | --- |
| $\sum_{n=1}^{\infty} \frac{1}{n^2}$ | Converge | Sua soma é $\frac{\pi^2}{6}$ |
| $\sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{n}$ | Converge | Não converge absolutamente |

A primeira série da tabela, cujo termo geral é $\frac{1}{n^2}$, é um exemplo importante de série convergente, e o valor exato de sua soma, $\frac{\pi^2}{6}$, mostra que a convergência pode ser descrita de maneira precisa. Já a série harmônica alternada, cujo termo geral envolve o sinal $(-1)^{n+1}$, também converge, o que evidencia que a alternância de sinais pode garantir convergência mesmo quando a série de termos positivos correspondente não a teria. Entretanto, a convergência da série harmônica alternada não é absoluta, pois a série obtida a partir de seus valores absolutos não converge. Esse caso ilustra a distinção entre convergência simples e convergência absoluta: uma série pode convergir sem que a série de seus valores absolutos convirja. Assim, esses dois exemplos complementares mostram que a análise da convergência exige atenção tanto ao comportamento dos termos quanto à possível influência dos sinais alternados.

## Séries numéricas

Uma série numérica é uma soma infinita de termos $a_1 + a_2 + a_3 + \cdots$, e a primeira pergunta que se faz sobre ela é se essa soma converge para um valor finito. Uma observação fundamental é que, se a série converge, então seu termo geral tende a zero, ou seja,

$$\lim_{n \to \infty} a_n = 0.$$

Isso acontece porque a soma parcial $S_n$ se aproxima de um limite $S$, e o termo $a_n = S_n - S_{n-1}$, sendo diferença de duas quantidades que convergem para o mesmo valor, deve se anular. O resultado contrário, porém, não vale: o termo geral tender a zero não garante a convergência da série. Em outras palavras, a condição $\lim_{n \to \infty} a_n = 0$ é necessária, mas não é suficiente. Assim, se o termo geral não tende a zero, a série diverge imediatamente; mas se ele tende a zero, ainda é preciso investigar mais para decidir se a série converge ou não. Um caso em que essa análise pode ser feita completamente é o da série geométrica, cuja razão entre termos consecutivos é uma constante $r$. A série geométrica de razão $r$ converge exatamente quando $|r| < 1$, e nesse caso sua soma é o primeiro termo dividido por $1 - r$.

## Séries numéricas

Uma série numérica é estudada por meio da sequência de suas somas parciais. Se denotarmos por $S_n$ a soma dos $n$ primeiros termos, obtemos uma sequência $(S_n)$ que resume o comportamento acumulado da série à medida que mais termos são somados.

- A série converge quando a sequência de suas somas parciais tem limite finito.
- Isso significa que existe um número real $L$ tal que $\lim_{n \to \infty} S_n = L$, e nesse caso dizemos que $L$ é a soma da série.

Em outras palavras, para decidir se uma série converge, basta examinar o comportamento das somas parciais $S_n$ quando $n$ cresce indefinidamente. Se essas somas se aproximam de um valor finito, a convergência fica caracterizada, e todo o estudo da série se apoia nessa análise do limite de $(S_n)$.

## Séries numéricas

Nesta seção, estudamos dois resultados importantes sobre a convergência de séries numéricas. O primeiro deles estabelece uma relação entre dois tipos de convergência:

- Toda série absolutamente convergente é convergente.
- O teste da razão garante convergência quando o limite de $|a_{n+1}/a_n|$ é menor que $1$.

Esses dois fatos se conectam de maneira natural no estudo de séries. Quando aplicamos o teste da razão a uma série $\sum a_n$ e obtemos $\lim_{n \to \infty} |a_{n+1}/a_n| < 1$, a série converge. Como o teste da razão trabalha com valores absolutos dos termos, ele nos fornece informações sobre a série de módulos $\sum |a_n|$. Assim, quando o teste da razão garante convergência, temos que a série é absolutamente convergente. Pelo primeiro fato listado, toda série absolutamente convergente é convergente, de modo que a convergência absoluta implica a convergência da série original. Em resumo, o teste da razão, quando seu limite é menor que $1$, assegura a convergência absoluta, e a convergência absoluta, por sua vez, assegura a convergência. Essa cadeia de implicações é uma ferramenta poderosa e muito utilizada na análise de séries numéricas.
