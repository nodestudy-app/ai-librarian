## Termodinâmica

A Termodinâmica estuda as trocas de energia entre sistemas e o ambiente, e algumas transformações gasosas possuem comportamentos muito particulares que convém organizar com clareza.

| Transformação | Característica fundamental | Consequência |
| --- | --- | --- |
| Adiabática | Não há troca de calor com o ambiente | O sistema não recebe nem cede calor durante o processo |
| Isotérmica (gás ideal) | A temperatura permanece constante | A energia interna não varia |
| Espontaneidade do calor | O calor flui do corpo mais quente para o mais frio | O fluxo térmico ocorre naturalmente nesse sentido |

Em uma transformação adiabática não há troca de calor com o ambiente. Isso significa que, durante todo o processo, o gás permanece termicamente isolado, de modo que qualquer variação de energia se deve apenas ao trabalho trocado com o meio externo. Essa característica torna a transformação adiabática um caso limite importante para a análise dos sistemas térmicos. Já em uma transformação isotérmica de um gás ideal, a energia interna não varia. Como a temperatura é mantida constante ao longo de todo o processo, a energia interna do gás ideal permanece inalterada, e o calor recebido ou cedido compensa exatamente o trabalho realizado. Assim, a energia interna funciona como um indicador do estado térmico do gás ideal nessa transformação. Além dessas transformações, é essencial compreender o sentido natural das trocas de calor entre corpos. O calor flui espontaneamente do corpo mais quente para o mais frio. Por isso, quando dois corpos com temperaturas diferentes são colocados em contato, o fluxo térmico se estabelece sempre do mais quente em direção ao mais frio, sem necessidade de qualquer agente externo. Esse comportamento espontâneo do calor é a base para entender o equilíbrio térmico e orienta a interpretação das transformações adiabáticas e isotérmicas apresentadas na tabela acima.

## Indução matemática

A indução matemática é um método de demonstração que se apoia em duas etapas complementares: a base e o passo indutivo.

- A base da indução estabelece o ponto de partida da demonstração, verificando o caso inicial da propriedade.
- O passo indutivo mostra que, se a propriedade vale para um caso, então ela vale para o caso seguinte.
- Sem a base, um passo indutivo correto não prova nada.

Essa última observação merece destaque, pois é um erro comum entre estudantes acreditar que um passo indutivo bem escrito, por si só, encerra a demonstração. O passo indutivo apenas garante a transmissão da propriedade de um caso para o seguinte, mas é a base que ancora esse encadeamento em um ponto de partida verdadeiro. Sem esse ponto de partida, a cadeia de implicações não tem onde começar, e a demonstração permanece incompleta, por mais correto que seja o argumento indutivo apresentado.

## Séries numéricas

As séries numéricas são objetos centrais do estudo do cálculo, e um dos exemplos mais importantes para compreender a noção de divergência é a série harmônica, cuja soma dos termos é dada por $\sum_{n=1}^{\infty} \frac{1}{n}$.

- A série harmônica é a série cujo termo geral é $\frac{1}{n}$, ou seja, $\sum_{n=1}^{\infty} \frac{1}{n} = 1 + \frac{1}{2} + \frac{1}{3} + \frac{1}{4} + \cdots$.
- Embora os termos $\frac{1}{n}$ tendam a zero quando $n$ cresce, isso não garante que a soma seja finita.
- De fato, a série harmônica diverge, isto é, sua soma parcial cresce sem limite, não se aproximando de nenhum número finito.

Esse resultado é surpreendente à primeira vista, pois os termos se tornam cada vez menores. A divergência da série harmônica mostra que a condição de o termo geral tender a zero não é suficiente para garantir a convergência de uma série.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta central para aproximar funções suaves por polinômios, e a qualidade dessa aproximação pode ser entendida por meio de exemplos clássicos. Vale destacar os seguintes pontos:

- A série de Maclaurin de $e^x$ é a soma de $\dfrac{x^n}{n!}$, para $n$ de $0$ ao infinito.
- Perto do ponto $a$, o erro de um polinômio de Taylor de grau $n$ é muito menor que $|x - a|^n$.
- A série de Maclaurin de $\sin(x)$ contém apenas potências ímpares de $x$.

A série de Maclaurin é o caso particular do polinômio de Taylor centrado em $a = 0$, e o exemplo da exponencial mostra como uma função inteira pode ser representada por uma soma infinita de termos cada vez menores, já que o fatorial no denominador cresce rapidamente. Já a informação sobre o erro explica por que a aproximação é boa: quando $x$ está próximo de $a$, a quantidade $|x - a|^n$ é muito pequena, e o erro, sendo muito menor que ela, torna-se desprezível para fins práticos. Isso justifica o uso dos polinômios de Taylor em cálculos numéricos e em aplicações de física e engenharia. Por fim, a série de $\sin(x)$ ilustra uma estrutura especial: como apenas potências ímpares de $x$ aparecem, a série reflete o comportamento da função seno de maneira característica, e cada termo contribui com uma dessas potências ímpares.
