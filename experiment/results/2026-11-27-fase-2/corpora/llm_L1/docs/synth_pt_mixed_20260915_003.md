## Limites

Ao estudar limites, é fundamental compreender que o limite de uma função em um ponto não depende do valor da função nesse ponto. Isso significa que a função pode nem sequer estar definida no ponto em questão, e ainda assim o limite pode existir perfeitamente. O que importa é o comportamento da função nas vizinhanças do ponto, ou seja, os valores que a função assume quando a variável se aproxima desse ponto, por qualquer que seja o valor (ou a inexistência de valor) da função exatamente nele. Essa observação está diretamente ligada a uma situação muito comum no cálculo de limites: o aparecimento da expressão $0/0$. Trata-se de uma indeterminação, e não de um valor proibido ou de um erro em si. Quando, ao substituir o ponto diretamente na função, obtemos $0/0$, nada podemos concluir de imediato sobre o limite.

- O limite de uma função em um ponto não depende do valor da função nesse ponto.
- A expressão $0/0$ é uma indeterminação: o limite pode valer qualquer número ou não existir.

Em outras palavras, diante de uma indeterminação do tipo $0/0$, é preciso investigar mais, pois o resultado pode ser qualquer número real, ou o limite pode simplesmente não existir.

## Limites

O estudo de limites envolve algumas ferramentas e propriedades fundamentais que aparecem constantemente no cálculo. Nesta seção, reunimos três resultados essenciais: o teorema do confronto, a relação entre limite e continuidade, e a propriedade do limite da soma.

- Pelo teorema do confronto, se $g(x) \leq f(x) \leq h(x)$ e $g$ e $h$ tendem ao mesmo limite $L$, então $f$ também tende a $L$.
- Uma função é contínua em $a$ quando o limite de $f(x)$ com $x$ tendendo a $a$ existe e é igual a $f(a)$, ou seja, $\lim_{x \to a} f(x) = f(a)$.
- O limite da soma de duas funções é a soma dos limites, quando ambos existem: $\lim_{x \to a} [f(x) + g(x)] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x)$.

O teorema do confronto, também conhecido como teorema do sanduíche, é especialmente útil quando a função $f$ é difícil de avaliar diretamente, mas pode ser "espremida" entre duas funções $g$ e $h$ cujo comportamento conhecemos. Se ambas se aproximam do mesmo valor $L$, não há espaço para que $f$ siga outro caminho: ela também converge para $L$. Já a noção de continuidade conecta o conceito de limite com o valor da função em um ponto. Dizer que $f$ é contínua em $a$ significa que, ao nos aproximarmos de $a$, os valores de $f(x)$ se aproximam exatamente de $f(a)$. Em outras palavras, não há "salto" no gráfico naquele ponto, e o limite coincide com o valor da função. Por fim, a propriedade da soma permite calcular limites de expressões mais complexas de forma gradual, separando a função em partes mais simples. Se cada parcela possui limite definido, basta somá-los para obter o limite do todo, o que torna o cálculo muito mais organizado e sistemático.

## Limites

O conceito de limite é fundamental no estudo do cálculo, e uma de suas propriedades mais importantes é a relação entre o limite de uma função e seus limites laterais. Um limite existe quando os limites laterais à esquerda e à direita existem e são iguais. Em outras palavras, para que o limite de uma função em um ponto esteja bem definido, é necessário que a função se aproxime do mesmo valor tanto quando a variável se aproxima do ponto por valores menores quanto por valores maiores. Um exemplo clássico e muito útil é o limite trigonométrico a seguir:

$$\lim_{x \to 0} \frac{\operatorname{sen}(x)}{x} = 1$$

Esse resultado é obtido por meio de argumentos geométricos e do teorema do sanduíche, comparando as áreas de triângulos e de um setor circular. Note que, embora a função $\frac{\operatorname{sen}(x)}{x}$ não esteja definida em $x = 0$, o limite nesse ponto existe e vale $1$. Esse limite é frequentemente utilizado na resolução de problemas que envolvem funções trigonométricas, servindo como base para a derivada das funções seno e cosseno. Compreender a existência de limites por meio dos limites laterais e conhecer esse resultado fundamental são passos essenciais para avançar no estudo do cálculo diferencial.

## Limites

O conceito de limite descreve o comportamento de uma função $f(x)$ quando a variável $x$ se aproxima de um valor $a$. A definição formal estabelece que o limite de $f(x)$ quando $x$ tende a $a$ é $L$ quando $f(x)$ fica tão perto de $L$ quanto se queira para $x$ suficientemente perto de $a$, com $x$ diferente de $a$. A tabela a seguir organiza os elementos essenciais dessa definição.

| Elemento | Papel na definição |
|---|---|
| $x$ tende a $a$ | $x$ fica suficientemente perto de $a$ |
| $x \neq a$ | o valor de $f$ no ponto $a$ não é considerado |
| $f(x)$ fica tão perto de $L$ quanto se queira | proximidade de $f(x)$ em relação ao limite $L$ |

Observe que a condição $x$ diferente de $a$ garante que o limite descreve a tendência da função, e não o valor da função no próprio ponto. Assim, a ideia central é que a proximidade entre $f(x)$ e $L$ pode ser tornada tão grande quanto se deseje, bastando que $x$ se aproxime o suficiente de $a$.
