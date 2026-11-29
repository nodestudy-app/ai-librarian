## Séries numéricas

Um resultado central no estudo de séries numéricas relaciona a convergência absoluta com a convergência simples. A ideia é que o comportamento da série dos valores absolutos fornece informações decisivas sobre a série original.

| Tipo de série | O que se pode afirmar |
|---|---|
| Absolutamente convergente | É convergente |
| Convergente (sem hipótese adicional) | Não se conclui convergência absoluta |

O conteúdo do quadro resume o teorema fundamental: toda série absolutamente convergente é convergente. Em símbolos, se a série $\sum_{n=1}^{\infty} |a_n|$ converge, então a série $\sum_{n=1}^{\infty} a_n$ também converge. Esse critério é muito útil na prática, pois permite estudar a convergência de uma série por meio da série de seus módulos. Assim, quando conseguimos provar a convergência absoluta, obtemos gratuitamente a convergência da série original, sem precisar de uma análise separada.

## Séries numéricas

As séries numéricas são objetos centrais do estudo do cálculo, e um dos resultados mais célebres a esse respeito diz respeito à série cujo termo geral é $1/n^2$.

- A série $\sum_{n=1}^{\infty} 1/n^2$ converge, e a sua soma vale $\pi^2/6$.
- Se uma série converge, então o seu termo geral tende a zero.
- A recíproca, porém, é falsa: o fato de o termo geral tender a zero não garante a convergência da série.

O primeiro item acima fornece um exemplo notável de série convergente cuja soma pode ser calculada explicitamente, e o valor $\pi^2/6$ mostra como séries podem estar relacionadas a constantes fundamentais da matemática. Já os dois últimos itens estabelecem uma condição necessária, mas não suficiente, para a convergência. Em outras palavras, se o termo geral de uma série não tende a zero, podemos concluir imediatamente que a série diverge. Contudo, quando o termo geral tende a zero, nada podemos afirmar apenas com essa informação: a série pode convergir ou divergir, sendo necessário recorrer a outros critérios para decidir. Essa distinção entre condição necessária e condição suficiente é fundamental para o uso correto dos testes de convergência.

## Séries numéricas

Nesta seção, estudamos dois critérios fundamentais para determinar a convergência de séries numéricas.

- O teste da razão garante convergência quando o limite de $|a_{n+1}/a_n|$ é menor que $1$.
- A série geométrica de razão $r$ converge exatamente quando $|r| < 1$, e então sua soma é o primeiro termo dividido por $1 - r$.

O teste da razão é uma ferramenta poderosa porque se aplica a uma grande variedade de séries. Para utilizá-lo, calculamos o limite da razão entre termos consecutivos em módulo, ou seja, $\lim |a_{n+1}/a_n|$. Se esse limite for menor que $1$, a série converge; caso o limite seja maior que $1$, o teste garante divergência. Já a série geométrica tem um comportamento completamente caracterizado. Sua convergência depende exclusivamente da razão $r$: ela converge exatamente quando $|r| < 1$. Nesse caso, a soma da série é dada por $a/(1-r)$, onde $a$ é o primeiro termo. Por exemplo, se $a = 1$ e $r = 1/2$, a soma vale $1/(1 - 1/2) = 2$. Esses dois resultados se complementam: enquanto o teste da razão fornece uma condição suficiente para convergência, a série geométrica possui um critério exato, que caracteriza completamente quando ela converge ou diverge.

## Séries numéricas

As séries numéricas apresentam comportamentos distintos quanto à convergência, e dois exemplos clássicos ilustram bem essa diferença.

| Série | Comportamento |
| --- | --- |
| Série harmônica, $\sum_{n=1}^{\infty} \frac{1}{n}$ | Diverge |
| Série harmônica alternada | Converge, mas não converge absolutamente |

A série harmônica, definida como a soma de $\frac{1}{n}$, é o exemplo mais conhecido de série divergente, apesar de seus termos tenderem a zero. Já a série harmônica alternada apresenta um comportamento diferente: ela converge, embora não convirja absolutamente. Esses dois resultados se conectam de maneira interessante. A divergência da série harmônica mostra que a tendência dos termos a zero não é suficiente para garantir a convergência de uma série. Por outro lado, a série harmônica alternada, obtida a partir da harmônica pela alternância de sinais, converge justamente porque essa alternância introduz cancelamentos que a harmônica original não possui. O caso da série harmônica alternada também evidencia que a convergência pode ocorrer sem que haja convergência absoluta, ou seja, a soma dos valores absolutos de seus termos não converge. De fato, ao tomar os valores absolutos dos termos da série harmônica alternada, recuperamos precisamente a série harmônica, que, como vimos, diverge. Assim, esses dois exemplos se complementam: um mostra a divergência, e o outro mostra uma convergência que não é absoluta.
