## Limites

O estudo de limites envolve algumas propriedades fundamentais que facilitam o cálculo e a compreensão do comportamento das funções próximas a um ponto. Nesta seção, apresentamos três resultados essenciais que serão usados constantemente ao longo do curso.

- Pelo teorema do confronto, se $g(x) \leq f(x) \leq h(x)$ e $g$ e $h$ tendem ao mesmo limite $L$, então $f$ também tende a $L$.
- O limite da soma de duas funções é a soma dos limites, quando ambos existem.
- Um limite existe quando os limites laterais à esquerda e à direita existem e são iguais.

O teorema do confronto, também conhecido como teorema do sanduíche, é especialmente útil quando a função $f$ é difícil de analisar diretamente, mas pode ser "espremida" entre duas funções $g$ e $h$ mais simples. Se essas duas funções se aproximam do mesmo valor $L$ quando $x$ se aproxima do ponto de interesse, a função intermediária $f$ não tem outra escolha a não ser se aproximar também de $L$. Já a propriedade da soma permite decompor limites de expressões mais complexas: se conhecemos separadamente os limites de duas funções, o limite da soma delas é simplesmente a soma desses valores, desde que ambos os limites existam. Essa ideia se conecta naturalmente à prática de calcular limites de polinômios e outras expressões termo a termo. Por fim, a relação entre limites laterais e a existência do limite é um critério fundamental. Antes de afirmar que um limite existe, é preciso verificar o comportamento da função pelos dois lados do ponto: os limites laterais à esquerda e à direita devem existir e coincidir. Se eles forem diferentes, o limite naquele ponto não existe.

## Limites

Para compreender o comportamento de uma função em torno de um ponto, é fundamental relacionar a noção de limite com a noção de continuidade. A tabela a seguir organiza essas duas ideias centrais.

| Conceito | Enunciado |
| --- | --- |
| Continuidade em um ponto | Uma função é contínua em $a$ quando o limite de $f(x)$ com $x$ tendendo a $a$ existe e é igual a $f(a)$. |
| Limite notável | O limite de $\frac{\operatorname{sen}(x)}{x}$ quando $x$ tende a zero é igual a $1$. |

A definição de continuidade exige que três elementos coincidam: o valor da função no ponto, a existência do limite nesse ponto e a igualdade entre ambos. Assim, dizer que $f$ é contínua em $a$ significa que $\lim_{x \to a} f(x) = f(a)$, ou seja, o comportamento da função nas vizinhanças de $a$ reproduz exatamente o valor que ela assume em $a$. Já o limite notável $\lim_{x \to 0} \frac{\operatorname{sen}(x)}{x} = 1$ descreve uma situação em que a razão entre o seno e a própria variável se aproxima de $1$ quando $x$ se aproxima de zero. Note que, nesse caso, a função não está definida em $x = 0$, mas o limite existe, o que mostra que a existência do limite não depende do valor da função no ponto.

## Limites

O conceito de limite é fundamental no estudo do Cálculo. Dizemos que o limite de $f(x)$ quando $x$ tende a $a$ é $L$ quando $f(x)$ fica tão perto de $L$ quanto se queira para $x$ suficientemente perto de $a$, com $x$ diferente de $a$. É importante notar que a condição $x$ diferente de $a$ é essencial nessa definição: o comportamento da função no ponto $a$ em si não é considerado, mas apenas o comportamento de $f(x)$ para valores de $x$ próximos de $a$. Um caso que merece atenção especial é o quociente entre zero e zero. A expressão $0/0$ é uma indeterminação: o limite pode valer qualquer número ou não existir. Isso significa que, ao nos depararmos com essa forma durante o cálculo de um limite, não podemos concluir nada diretamente a partir dela, pois ela não determina um valor por si só. Justamente por isso, a definição de limite apresentada acima é tão útil: ela nos permite analisar o comportamento de $f(x)$ quando $x$ se aproxima de $a$ sem que precisemos avaliar a função exatamente nesse ponto, o que é particularmente relevante em situações de indeterminação como a forma $0/0$.

## Limites

Para compreender o conceito de limite, é fundamental perceber que o limite de uma função em um ponto não depende do valor da função nesse ponto. De fato, ao calcularmos

$$\lim_{x \to a} f(x),$$

estamos nos perguntando para qual valor $f(x)$ se aproxima quando $x$ se aproxima de $a$, ou seja, quando $x$ assume valores próximos de $a$, mas diferentes de $a$. Isso significa que o comportamento da função no próprio ponto $a$ não entra em consideração. O valor $f(a)$ pode até mesmo não existir, ou pode ser completamente diferente do limite, e ainda assim o limite permanece o mesmo. Portanto, ao avaliar um limite, analisamos apenas a vizinhança do ponto, excluindo o ponto em si, pois o limite de uma função em um ponto não depende do valor da função nesse ponto.
