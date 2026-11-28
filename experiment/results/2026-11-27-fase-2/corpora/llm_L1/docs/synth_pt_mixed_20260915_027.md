## Limites

Nesta seção, estudamos dois resultados fundamentais sobre limites de funções. O primeiro deles é um limite clássico, muito utilizado em diversos contextos do Cálculo. Ele afirma que o limite de $\frac{\sin(x)}{x}$ quando $x$ tende a zero é igual a $1$. Em notação, escrevemos $\lim_{x \to 0} \frac{\sin(x)}{x} = 1$. O segundo resultado diz respeito ao comportamento dos limites em relação à operação de soma. Ele estabelece que o limite da soma de duas funções é a soma dos limites, quando ambos existem. Assim, se conhecemos separadamente o limite de cada função, podemos obter o limite da soma somando os valores encontrados.

- O limite de $\frac{\sin(x)}{x}$ quando $x$ tende a zero é igual a $1$.
- O limite da soma de duas funções é a soma dos limites, quando ambos existem.

Esses dois resultados se complementam no estudo de limites. O primeiro fornece o valor de um limite específico de grande importância, enquanto o segundo permite combinar limites já conhecidos para obter novos valores. Juntos, eles constituem ferramentas essenciais para o cálculo com funções.

## Limites

O conceito de limite é central no estudo do cálculo, pois descreve o comportamento de uma função quando a variável se aproxima de um determinado ponto. Ao analisar o limite de uma função $f$ em um ponto $a$, procuramos entender para qual valor $f(x)$ se aproxima quando $x$ se aproxima de $a$. É fundamental compreender que o limite de uma função em um ponto não depende do valor da função nesse ponto. Isso significa que, para calcular $\lim_{x \to a} f(x)$, não precisamos saber quanto vale $f(a)$, e nem mesmo é necessário que a função esteja definida em $a$. O limite descreve uma tendência de aproximação, e não o comportamento pontual da função. Assim, o valor que a função assume exatamente no ponto é irrelevante para a determinação do limite naquele ponto.

## Limites

Para compreender o comportamento de uma função em torno de um ponto, é fundamental saber quando o limite pode ser considerado existente. A ideia central é que um limite existe quando os limites laterais à esquerda e à direita existem e são iguais. Em outras palavras, a aproximação de $x$ por valores menores que $a$ e a aproximação por valores maiores que $a$ devem conduzir ao mesmo resultado. A tabela a seguir organiza esses dois conceitos fundamentais.

| Conceito | Condição |
|---|---|
| Existência do limite | Os limites laterais à esquerda e à direita existem e são iguais |
| Continuidade em $a$ | O limite de $f(x)$ com $x$ tendendo a $a$ existe e é igual a $f(a)$ |

Observe que os dois critérios estão conectados: a existência do limite é um requisito para a continuidade. Assim, quando o limite de $f(x)$ com $x$ tendendo a $a$ existe e é igual a $f(a)$, dizemos que a função é contínua em $a$. Isso significa que, além de os limites laterais coincidirem, o valor da função no ponto também deve corresponder a esse limite comum.

## Limites

O conceito de limite descreve o comportamento de uma função $f(x)$ quando a variável $x$ se aproxima de um valor $a$. Dizemos que o limite de $f(x)$ quando $x$ tende a $a$ é igual a $L$ quando $f(x)$ fica tão perto de $L$ quanto se queira para $x$ suficientemente perto de $a$, com $x$ diferente de $a$. Essa exigência de que $x$ seja diferente de $a$ é essencial: o limite investiga o comportamento da função nas vizinhanças do ponto, e não necessariamente no próprio ponto. Assim, mesmo que $f(a)$ não esteja definida, o limite pode perfeitamente existir. Um cuidado importante surge quando, ao calcular limites, nos deparamos com a expressão $\frac{0}{0}$. Trata-se de uma indeterminação: o limite pode valer qualquer número ou não existir. Isso significa que, ao obter esse resultado, não podemos concluir nada diretamente sobre o valor do limite, sendo necessário prosseguir com a análise da função para determinar seu comportamento próximo ao ponto em questão.
