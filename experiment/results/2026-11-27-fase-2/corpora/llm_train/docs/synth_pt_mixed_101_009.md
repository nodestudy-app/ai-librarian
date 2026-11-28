## Séries numéricas

As séries numéricas apresentam comportamentos que merecem atenção cuidadosa, especialmente quando comparamos a convergência simples com a convergência absoluta. Um exemplo clássico é a série harmônica alternada, cujo termo geral é $(-1)^{n+1}/n$. Essa série converge, embora não convirja absolutamente, pois a soma dos valores absolutos de seus termos cresce sem limite. Isso mostra que a convergência de uma série não depende apenas do tamanho de seus termos, mas também dos sinais que se alternam e promovem cancelamentos. A relação entre esses dois tipos de convergência é estabelecida por um resultado fundamental: toda série absolutamente convergente é convergente. Em outras palavras, se a série formada pelos módulos dos termos converge, então a série original também converge. O exemplo da série harmônica alternada demonstra que o recíproco não é verdadeiro, já que ela converge sem ser absolutamente convergente. Existe ainda uma condição necessária para a convergência que serve como primeiro teste de divergência. Se uma série converge, seu termo geral tende a zero. Contudo, o termo geral tender a zero não garante a convergência, como revela a série harmônica, cujos termos $1/n$ se aproximam de zero, mas cuja soma diverge. Portanto, a condição $a_n \to 0$ é necessária, porém não suficiente, para assegurar que a soma da série exista. Em resumo, ao analisar uma série, convém primeiro verificar se o termo geral tende a zero, pois, caso contrário, a série diverge imediatamente. Se tender, é preciso investigar mais, por exemplo examinando a convergência absoluta, que, quando presente, garante a convergência da série.

## Séries numéricas

O estudo de séries numéricas começa com a noção de convergência. Dizemos que uma série converge quando a sequência de suas somas parciais tem limite finito. Em outras palavras, ao adicionarmos os termos da série um a um, formamos as somas parciais $S_n$, e a série é convergente justamente quando essa sequência $S_n$ se aproxima de um valor finito à medida que $n$ cresce. Os pontos essenciais deste tópico são:

- Uma série converge quando a sequência de suas somas parciais tem limite finito.
- A série de $1/n^2$ converge e sua soma é $\pi^2/6$.

O segundo ponto ilustra bem o primeiro: para a série $\sum_{n=1}^{\infty} 1/n^2$, as somas parciais $S_n = \sum_{k=1}^{n} 1/k^2$ possuem limite finito, e esse limite é o valor exato $\pi^2/6$. Assim, a convergência da série se manifesta no comportamento da sequência das somas parciais, que se estabiliza em torno desse número. Note que o resultado é notável, pois liga uma soma infinita de termos racionais a um valor que envolve o número $\pi$.

## Séries numéricas

Séries numéricas são objetos centrais no estudo do cálculo, e saber decidir se uma série converge ou diverge é uma das tarefas mais importantes deste capítulo. Entre os critérios disponíveis, o teste da razão ocupa lugar de destaque pela sua simplicidade e amplitude de uso. Ele garante a convergência de uma série quando o limite de $|a_{n+1}/a_n|$ é menor que $1$. Em outras palavras, se esse limite existe e é estritamente inferior a $1$, podemos afirmar com segurança que a série correspondente converge. Um caso particularmente importante, que serve de referência para muitos outros testes, é o das séries geométricas. A série geométrica de razão $r$ converge exatamente quando $|r| < 1$, e então sua soma é o primeiro termo dividido por $1 - r$. Observe que a palavra "exatamente" é essencial aqui: se $|r| \geq 1$, a série não converge de forma alguma, não havendo exceções a essa regra. Note como os dois resultados se complementam. O teste da razão fornece uma condição suficiente para a convergência, enquanto o comportamento da série geométrica é completamente caracterizado pelo valor de $|r|$ em relação a $1$. Dominar esses dois instrumentos permite analisar uma grande variedade de séries numéricas com confiança.

## Séries numéricas

As séries numéricas são somas infinitas de termos, e um dos exemplos mais importantes é a série harmônica, cuja soma dos termos é $\sum_{n=1}^{\infty} \frac{1}{n}$. Embora os termos $\frac{1}{n}$ tendam a zero quando $n$ cresce, isso não garante que a soma total seja finita. O quadro a seguir resume a situação da série harmônica.

| Série | Termo geral | Comportamento |
|---|---|---|
| Série harmônica | $\frac{1}{n}$ | Diverge |
| Soma parcial | $\sum_{k=1}^{N} \frac{1}{k}$ | Cresce sem limite quando $N \to \infty$ |

A conclusão central é que a série harmônica, soma de $\frac{1}{n}$, diverge. Isso significa que, por mais que se somem termos cada vez menores, o total acumulado não se aproxima de um número finito, e sim cresce indefinidamente. Portanto, ao estudar séries numéricas, é essencial lembrar que a série harmônica é o exemplo clássico de divergência.
