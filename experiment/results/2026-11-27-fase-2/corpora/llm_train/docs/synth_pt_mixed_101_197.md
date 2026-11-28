## Séries numéricas

Nesta seção, estudamos alguns resultados fundamentais sobre a convergência de séries numéricas, que serão usados repetidamente ao longo do curso. O primeiro resultado estabelece uma relação importante entre convergência absoluta e convergência simples.

- Toda série absolutamente convergente é convergente.

Esse teorema é muito útil na prática: quando queremos decidir se uma série converge, podemos primeiro verificar se ela converge absolutamente, pois isso já garante a convergência da série original. Um exemplo clássico de série convergente é a série de termos $1/n^2$. De fato, a série $\sum_{n=1}^{\infty} 1/n^2$ converge, e sua soma é $\pi^2/6$. Esse resultado, conhecido por conectar a série com o número $\pi$, mostra que uma soma infinita de termos positivos pode resultar em um valor finito e bem definido. É essencial, porém, compreender o que a convergência de uma série implica sobre seus termos, e também o que não pode ser concluído.

- Se uma série converge, seu termo geral tende a zero.
- O termo geral tender a zero não garante a convergência.

Em outras palavras, a condição de que o termo geral tende a zero é necessária, mas não é suficiente para a convergência. Assim, ao verificar que o termo geral de uma série tende a zero, não podemos concluir que a série converge; precisamos de outros critérios para isso. Por outro lado, se o termo geral não tende a zero, a série não pode convergir. Esses três resultados formam a base do estudo de séries: a relação entre convergência absoluta e convergência, o exemplo clássico da série de $1/n^2$ com soma $\pi^2/6$, e o cuidado necessário com a condição do termo geral tender a zero.

## Séries numéricas

Uma série numérica é estudada por meio de suas somas parciais, que formam uma sequência à medida que somamos sucessivamente os termos da série. O critério fundamental para decidir se uma série converge consiste em examinar o comportamento dessa sequência de somas parciais. Uma série converge quando a sequência de suas somas parciais tem limite finito. Em outras palavras, se, ao acrescentarmos mais e mais termos, as somas parciais se aproximam de um valor fixo e finito, então a série é convergente, e esse limite é o valor da soma da série. Entre as séries numéricas, a série geométrica ocupa um lugar de destaque, e sua convergência pode ser caracterizada de maneira completa pela razão $r$. A série geométrica de razão $r$ converge exatamente quando $|r| < 1$. Isso significa que, se a razão satisfizer $|r| < 1$, a série converge, e, se $|r| \geq 1$, a série não converge. Quando a série geométrica converge, ou seja, quando $|r| < 1$, sua soma é o primeiro termo dividido por $1 - r$. Assim, conhecendo o primeiro termo e a razão, podemos determinar a soma da série geométrica sempre que a condição $|r| < 1$ estiver satisfeita.

## Séries numéricas

As séries numéricas são somas infinitas de termos, e um dos exemplos mais importantes é a série harmônica, cuja soma dos termos é $\sum_{n=1}^{\infty} \frac{1}{n}$. Embora os termos $\frac{1}{n}$ tendam a zero quando $n$ cresce, isso não garante que a soma total seja finita. O quadro a seguir resume a situação da série harmônica.

| Série | Termo geral | Comportamento |
|---|---|---|
| Série harmônica | $\frac{1}{n}$ | Diverge |
| Soma parcial | $\sum_{k=1}^{N} \frac{1}{k}$ | Cresce sem limite quando $N \to \infty$ |

A conclusão central é que a série harmônica, soma de $\frac{1}{n}$, diverge. Isso significa que, por mais que se somem termos cada vez menores, o total acumulado não se aproxima de um número finito, e sim cresce indefinidamente. Portanto, ao estudar séries numéricas, é essencial lembrar que a série harmônica é o exemplo clássico de divergência.

## Séries numéricas

Nas séries numéricas, um dos critérios mais úteis para decidir se uma série converge é o teste da razão. Ele garante a convergência quando o limite de $|a_{n+1}/a_n|$ é menor que $1$. O quadro a seguir resume esse critério e o contraste com um caso clássico de convergência condicional.

| Critério | Condição | Conclusão |
| --- | --- | --- |
| Teste da razão | $\lim |a_{n+1}/a_n| < 1$ | A série converge |
| Série harmônica alternada | $\sum (-1)^{n+1}/n$ | Converge, mas não absolutamente |

Observe que os dois resultados se complementam no estudo da convergência. O teste da razão fornece uma garantia direta de convergência quando a razão entre termos consecutivos, em módulo, tem limite menor que $1$. Já a série harmônica alternada mostra uma situação diferente: ela converge, embora não convirja absolutamente. Isso significa que a convergência pode ocorrer mesmo quando a série dos módulos não converge, e por isso ela é um exemplo importante de convergência condicional. Em resumo, o teste da razão assegura convergência sob a condição de que $\lim |a_{n+1}/a_n| < 1$, enquanto a série harmônica alternada ilustra que uma série pode convergir sem convergir absolutamente.
