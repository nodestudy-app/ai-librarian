## Séries numéricas

O estudo das séries numéricas começa com a noção de convergência. Uma série converge quando a sequência de suas somas parciais tem limite finito. Em outras palavras, ao adicionarmos os termos sucessivamente, as somas parciais $S_n$ devem se aproximar de um valor finito bem definido. Esse critério é o ponto de partida para analisar qualquer série. A tabela a seguir resume dois exemplos importantes de séries e seus comportamentos.

| Série | Condição de convergência | Soma no caso convergente |
| --- | --- | --- |
| Geométrica de razão $r$ | Converge exatamente quando $\|r\| < 1$ | Primeiro termo dividido por $1 - r$ |
| Harmônica alternada | Converge, mas não converge absolutamente | — |

A série geométrica de razão $r$ é o exemplo mais clássico de série com soma conhecida. Ela converge exatamente quando $|r| < 1$, e nesse caso sua soma é o primeiro termo dividido por $1 - r$. Quando a razão não satisfaz essa condição, a série não converge, de modo que a desigualdade $|r| < 1$ é ao mesmo tempo necessária e suficiente para a convergência. Já a série harmônica alternada apresenta um comportamento mais sutil. Ela converge, embora não convirja absolutamente. Isso significa que a soma de seus termos existe e é finita, mas a série obtida a partir dos valores absolutos dos termos não se encaixa no critério de convergência descrito acima. Assim, a harmônica alternada ilustra que a convergência de uma série pode ocorrer mesmo sem a convergência absoluta, e que a análise pela sequência de somas parciais permanece essencial em situações desse tipo.

## Trabalho e energia

Nesta seção, estudaremos a relação entre o trabalho realizado sobre um corpo e a energia associada ao seu movimento. Esses conceitos permitem descrever o comportamento de um corpo sem recorrer diretamente às leis do movimento, oferecendo uma visão mais global da dinâmica. Os pontos essenciais são:

- O teorema trabalho-energia diz que o trabalho da força resultante é igual à variação da energia cinética.
- A energia cinética de um corpo é metade da massa vezes o quadrado da velocidade, ou seja, $E_c = \frac{1}{2} m v^2$.
- Na ausência de forças dissipativas, a energia mecânica total se conserva.

O teorema trabalho-energia conecta duas grandezas fundamentais: o trabalho, que mede o efeito acumulado das forças ao longo de um deslocamento, e a energia cinética, que mede a energia associada ao movimento do corpo. Como a energia cinética é dada por $E_c = \frac{1}{2} m v^2$, uma variação na velocidade do corpo corresponde a uma variação dessa energia, e o teorema garante que essa variação é exatamente o trabalho da força resultante. Quando o corpo está sujeito apenas a forças não dissipativas, como as forças conservativas, a energia mecânica total permanece constante ao longo do movimento. Isso significa que a soma da energia cinética e da energia potencial não se altera, de modo que eventuais transformações entre essas formas de energia se compensam. Essa conservação da energia mecânica total é um resultado poderoso, pois permite relacionar estados do sistema em instantes diferentes sem analisar detalhadamente o caminho percorrido entre eles.

## Autovalores e autovetores

Nesta seção, apresentamos dois resultados fundamentais sobre autovalores e autovetores, que serão úteis em todo o restante do curso. O primeiro resultado relaciona os autovalores de uma matriz com o seu traço, que é a soma dos elementos da diagonal principal. Ele afirma que a soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço. Em símbolos, se $\lambda_1, \lambda_2, \dots, \lambda_n$ são os autovalores de $A$, contados com multiplicidade, então $\lambda_1 + \lambda_2 + \dots + \lambda_n = \operatorname{tr}(A)$. O segundo resultado diz respeito à independência linear de autovetores: autovetores associados a autovalores distintos são linearmente independentes. Isso significa que, se tomarmos um autovetor para cada autovalor distinto de uma matriz, o conjunto formado por esses autovetores será linearmente independente. A tabela a seguir organiza os dois resultados.

| Resultado | Enunciado |
|---|---|
| Soma dos autovalores | A soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço. |
| Independência linear | Autovetores associados a autovalores distintos são linearmente independentes. |

Observe que o primeiro resultado é de natureza espectral, envolvendo os autovalores e o traço, enquanto o segundo é de natureza vetorial, envolvendo os autovetores. Juntos, eles fornecem informações importantes sobre a estrutura de uma matriz a partir de seus autovalores e autovetores.

## Séries numéricas

Uma das séries mais conhecidas na análise matemática é a série harmônica, cuja soma geral é dada por $1/n$. Embora os termos dessa série tendam a zero quando $n$ cresce, isso não é suficiente para garantir a convergência. De fato, a série harmônica diverge, ou seja, a soma de seus termos cresce sem limite à medida que tomamos mais parcelas. Esse resultado costuma surpreender, pois mostra que termos cada vez menores podem ainda assim produzir uma soma infinita. A divergência da série harmônica serve de alerta: o comportamento dos termos individuais não determina sozinho o comportamento da soma total. Um contraste interessante aparece quando consideramos a série cuja soma geral é $1/n^2$. Nesse caso, os termos decrescem com velocidade suficiente para que a soma total seja finita. A série de $1/n^2$ converge, e sua soma é $\pi^2/6$. A comparação entre essas duas séries ilustra como uma pequena mudança no expoente do denominador altera completamente o comportamento da soma. Enquanto a série harmônica diverge, a série de $1/n^2$ converge para o valor exato $\pi^2/6$, mostrando que a velocidade de decrescimento dos termos é decisiva para a convergência.
