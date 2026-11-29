## Limites

Um dos limites mais importantes do cálculo envolve a razão entre o seno e a própria variável. Quando $x$ tende a zero, o valor de $\frac{\sen(x)}{x}$ se aproxima de $1$, resultado que aparece com frequência em diversas situações. Para organizar esses dois resultados fundamentais, veja o quadro a seguir.

| Resultado | Enunciado |
|---|---|
| Limite fundamental | $\lim_{x \to 0} \frac{\sen(x)}{x} = 1$ |
| Limite da soma | Se $\lim_{x \to a} f(x)$ e $\lim_{x \to a} g(x)$ existem, então $\lim_{x \to a} [f(x) + g(x)] = \lim_{x \to a} f(x) + \lim_{x \to a} g(x)$ |

O primeiro resultado é conhecido como limite fundamental trigonométrico e deve ser memorizado, pois será usado em vários momentos do curso. O segundo resultado mostra que o operador de limite respeita a operação de adição entre funções. Vale destacar que a propriedade da soma exige uma condição: os dois limites envolvidos devem existir. Quando essa condição é satisfeita, podemos simplesmente calcular o limite de cada função separadamente e depois somar os valores obtidos, o que torna muitos cálculos mais simples e diretos.

## Limites

Ao estudar limites, é fundamental reconhecer situações em que uma simples substituição não resolve o problema. O caso mais clássico é o da expressão $0/0$, que merece atenção especial. A tabela a seguir resume o que ocorre com essa expressão no contexto de limites.

| Expressão | Classificação | Possíveis desdobramentos |
| --- | --- | --- |
| $0/0$ | Indeterminação | O limite pode valer qualquer número |
| $0/0$ | Indeterminação | O limite pode não existir |

O que isso significa na prática? Quando, ao calcular um limite, obtemos $0/0$, não podemos concluir nada diretamente, pois essa forma não determina um valor. A expressão $0/0$ é uma indeterminação: o limite pode valer qualquer número ou não existir. Por isso, diante de $0/0$, é preciso investigar mais a fundo o comportamento da função, sem supor de antemão que o limite exista ou tenha um valor específico.

## Limites

O estudo de limites começa com a ideia de aproximação: em vez de perguntar quanto vale uma função em um ponto, perguntamos para onde ela tende quando a variável se aproxima desse ponto. Para que essa pergunta tenha resposta, é preciso olhar os dois lados do ponto. Um limite existe quando os limites laterais à esquerda e à direita existem e são iguais. Em símbolos, escrevemos

$$\lim_{x \to a^-} f(x) = \lim_{x \to a^+} f(x) = L,$$

e somente nessa situação dizemos que $\lim_{x \to a} f(x) = L$. Uma consequência importante dessa definição é que o limite de uma função em um ponto não depende do valor da função nesse ponto. A função pode até não estar definida no ponto, ou ter ali um valor diferente do limite, e ainda assim o limite existe e permanece o mesmo, pois ele descreve o comportamento nas vizinhanças do ponto, não no ponto em si. Quando os limites laterais não podem ser calculados diretamente, o teorema do confronto oferece um caminho. Pelo teorema do confronto, se $g(x) \leq f(x) \leq h(x)$ e $g$ e $h$ tendem ao mesmo limite $L$, então $f$ também tende a $L$. A intuição é simples: se $f$ fica presa entre duas funções que convergem para o mesmo valor, ela não tem outra escolha a não ser convergir para esse mesmo valor. Assim, a existência do limite exige a igualdade dos limites laterais, seu valor independe do valor da função no ponto, e o teorema do confronto permite determiná-lo por comparação com funções vizinhas.

## Limites

O estudo dos limites está diretamente ligado à noção de continuidade de uma função em um ponto. Para compreender essa relação, é útil organizar os elementos envolvidos na definição de continuidade em $a$.

| Elemento | Condição exigida |
|---|---|
| Limite de $f(x)$ com $x$ tendendo a $a$ | Deve existir |
| Valor da função no ponto | $\lim_{x \to a} f(x) = f(a)$ |

A tabela mostra que duas condições devem ser verificadas simultaneamente para que a função seja contínua em $a$. Primeiro, é necessário que o limite de $f(x)$ com $x$ tendendo a $a$ exista. Segundo, esse limite deve ser igual a $f(a)$, ou seja, $\lim_{x \to a} f(x) = f(a)$. Quando ambas as condições são satisfeitas, dizemos que $f$ é contínua em $a$. Assim, a continuidade em um ponto exige a coincidência entre o comportamento da função nas vizinhanças de $a$ e o valor da função nesse ponto.
