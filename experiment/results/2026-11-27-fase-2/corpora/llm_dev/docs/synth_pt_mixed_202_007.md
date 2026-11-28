## Séries numéricas

Uma série numérica é formada pela soma dos termos de uma sequência, e o estudo de sua convergência depende do comportamento das somas parciais.

- A $n$-ésima soma parcial é $S_n = a_1 + a_2 + \cdots + a_n$.
- Uma série converge quando a sequência de suas somas parciais tem limite finito.

Em outras palavras, se a sequência $(S_n)$ se aproxima de um número real $S$ à medida que $n$ cresce, dizemos que a série converge para $S$. Caso esse limite finito não exista, a série não converge. Assim, todo o estudo das séries numéricas se apoia na análise do limite das somas parciais, que traduz a ideia de somar infinitos termos e verificar se o resultado se aproxima de um valor bem definido.

## Séries numéricas

Entre os exemplos mais importantes de séries numéricas está a série harmônica, cuja soma dos termos $1/n$ é um caso clássico de estudo. Embora os termos $1/n$ tendam a zero quando $n$ cresce, a série harmônica diverge, ou seja, a soma de seus termos não se aproxima de um valor finito. Esse comportamento mostra que a tendência dos termos a zero não é suficiente para garantir a convergência de uma série. Outro exemplo fundamental é a série geométrica, cujos termos sucessivos são obtidos multiplicando-se o termo anterior por uma razão fixa $r$. Nesse caso, o comportamento da série depende diretamente do valor da razão. A série geométrica de razão $r$ converge exatamente quando $|r| < 1$, e diverge quando $|r| \geq 1$. Quando a condição $|r| < 1$ é satisfeita, a soma da série geométrica é dada pelo primeiro termo dividido por $1 - r$. Comparando os dois exemplos, percebe-se que séries podem convergir ou divergir por razões bastante distintas. A série harmônica diverge mesmo com termos decrescentes, enquanto a série geométrica converge sempre que sua razão tiver módulo menor que $1$, com soma explicitamente determinada pelo primeiro termo e pela razão.

## Séries numéricas

As séries numéricas ocupam lugar central no estudo do cálculo, e um dos resultados mais importantes sobre sua convergência diz respeito às séries absolutamente convergentes.

- Toda série absolutamente convergente é convergente.
- Em símbolos, se a série $\sum_{n=1}^{\infty} |a_n|$ converge, então a série $\sum_{n=1}^{\infty} a_n$ também converge.

Esse resultado estabelece uma relação forte entre dois conceitos: quando conseguimos mostrar que a série dos valores absolutos converge, obtemos gratuitamente a convergência da série original. Na prática, isso é muito útil, pois estudar a série dos valores absolutos nos permite aplicar testes pensados para séries de termos não negativos. Assim, em vez de lidar diretamente com termos de sinais variados, analisamos uma situação mais simples e concluímos a convergência desejada.

## Séries numéricas

Nesta seção, discutimos dois resultados importantes sobre a convergência de séries numéricas. O primeiro deles é o teste da razão, um critério muito útil para verificar se uma série converge. Ele garante a convergência quando o limite de $|a_{n+1}/a_n|$ é menor que $1$. Em outras palavras, se esse limite existe e é estritamente inferior a $1$, podemos concluir que a série converge. O segundo resultado envolve a série harmônica alternada, que é um exemplo clássico de convergência condicional. Essa série converge, embora não convirja absolutamente. Isso significa que a série em si tem soma finita, mas a série obtida a partir dos valores absolutos de seus termos não converge. A tabela a seguir organiza esses dois resultados:

| Resultado | Conclusão |
| --- | --- |
| Teste da razão | Garante convergência quando o limite de $\|a_{n+1}/a_n\|$ é menor que $1$ |
| Série harmônica alternada | Converge, embora não convirja absolutamente |

Observe que os dois resultados tratam de aspectos distintos da convergência: o teste da razão fornece um critério prático de decisão, enquanto a série harmônica alternada ilustra que a convergência pode ocorrer mesmo sem convergência absoluta.
