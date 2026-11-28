## Séries numéricas

Considere uma série $\sum a_n$ com soma parcial $S_n = a_1 + a_2 + \cdots + a_n$. Se a série converge para um valor $S$, então a diferença entre duas somas parciais consecutivas pode ser escrita como

$$a_n = S_n - S_{n-1} \to S - S = 0.$$

Esse argumento mostra que, se uma série converge, então seu termo geral tende a zero. Em símbolos, $\sum a_n$ convergente implica $a_n \to 0$. É fundamental perceber que a recíproca não vale: o termo geral tender a zero não garante a convergência da série. Em outras palavras, a condição $a_n \to 0$ é apenas necessária, e não suficiente, para a convergência. Um termo geral que tende a zero pode ainda assim produzir uma série divergente, de modo que esse teste só permite descartar convergência quando $a_n \not\to 0$. Um resultado forte relacionado à convergência envolve o valor absoluto do termo geral. Quando a série dos valores absolutos converge, dizemos que a série é absolutamente convergente, isto é, $\sum |a_n|$ converge. Vale a pena destacar o teorema central desta discussão: toda série absolutamente convergente é convergente. Assim, se conseguirmos provar que

$$\sum_{n=1}^{\infty} |a_n|$$

converge, concluímos automaticamente que $\sum a_n$ também converge, sem necessidade de análise adicional do sinal dos termos.

## A célula

A célula é a unidade básica dos seres vivos, e dois processos fundamentais que ocorrem com as células são a mitose e a osmose. Na mitose, uma célula se divide em duas células filhas com o mesmo número de cromossomos da célula original. Já na osmose, a água atravessa uma membrana semipermeável em direção ao meio mais concentrado em soluto. Esses dois processos mostram como a célula realiza funções essenciais: a mitose garante a reprodução celular mantendo a constância do número de cromossomos, enquanto a osmose descreve o movimento da água através da membrana celular conforme a concentração de soluto.

## Séries numéricas

Uma das séries mais conhecidas é a série harmônica alternada, cuja forma geral pode ser escrita como

$$\sum_{n=1}^{\infty} \frac{(-1)^{n+1}}{n} = 1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \cdots$$

Um resultado importante sobre essa série é que ela converge, embora não convirja absolutamente. Para entender por que a convergência absoluta falha, basta observar que a série dos módulos dos termos é

$$\sum_{n=1}^{\infty} \left| \frac{(-1)^{n+1}}{n} \right| = \sum_{n=1}^{\infty} \frac{1}{n},$$

que é justamente a série harmônica, sabidamente divergente. Já o teste da razão é uma ferramenta útil para analisar a convergência de séries de termos gerais $a_n$. Ele garante convergência quando o limite de $|a_{n+1}/a_n|$ é menor que $1$. Em símbolos, se

$$\lim_{n \to \infty} \left| \frac{a_{n+1}}{a_n} \right| = L < 1,$$

então a série $\sum a_n$ converge. Vale notar que, para a série harmônica alternada, o teste da razão fornece $L = 1$, de modo que ele não decide a questão. Isso mostra que a convergência dessa série precisa ser estabelecida por outros critérios, ainda que ela de fato convirja sem convergir absolutamente.

## Teste de hipóteses

O teste de hipóteses é um procedimento estatístico que permite decidir, a partir de dados amostrais, se uma hipótese nula deve ser rejeitada ou não. Nesse processo, dois conceitos fundamentais merecem destaque: o nível de significância e o poder do teste. O nível de significância é a probabilidade máxima de erro do tipo I que o teste admite. Em outras palavras, ele estabelece um limite para a chance de rejeitar a hipótese nula quando, na verdade, ela é verdadeira. Esse limite é escolhido pelo pesquisador antes da realização do teste e costuma ser representado pela letra grega alfa, isto é, $\alpha$. Já o poder de um teste é a probabilidade de rejeitar a hipótese nula quando ela é falsa. Assim, o poder mede a capacidade do teste de detectar corretamente que a hipótese nula não é verdadeira, sendo um indicador da qualidade do procedimento. Um teste com maior poder é, portanto, mais eficaz em identificar situações em que a hipótese nula deve ser de fato rejeitada. Esses dois conceitos se complementam na avaliação de um teste de hipóteses. Enquanto o nível de significância controla a probabilidade máxima de um erro do tipo I, o poder expressa a probabilidade de uma decisão correta quando a hipótese nula é falsa.
