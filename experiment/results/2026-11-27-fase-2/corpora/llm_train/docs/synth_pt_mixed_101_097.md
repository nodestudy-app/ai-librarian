## Limites

O conceito de limite descreve o comportamento de uma função quando a variável se aproxima de um determinado ponto, e não o valor que a função assume nesse ponto. Em outras palavras, o limite de uma função em um ponto não depende do valor da função nesse ponto. Isso significa que a função pode nem sequer estar definida no ponto em questão, e ainda assim o limite pode existir perfeitamente. Também pode acontecer de a função estar definida no ponto, mas com um valor completamente diferente do limite, sem que isso afete o resultado do cálculo. Essa observação é fundamental quando nos deparamos com expressões do tipo $\frac{0}{0}$ ao substituir diretamente o ponto na função. A expressão $\frac{0}{0}$ é uma indeterminação: o limite pode valer qualquer número ou não existir. Por isso, ao obter tal expressão em uma primeira substituição, não podemos concluir nada sobre o limite sem uma análise mais cuidadosa da função. A indeterminação apenas sinaliza que é preciso investigar o comportamento da função na vizinhança do ponto, pois o resultado pode ser qualquer valor real ou simplesmente não existir. Quando lidamos com combinações de funções, existem regras que facilitam o cálculo dos limites. Uma delas diz respeito à operação de adição: o limite da soma de duas funções é a soma dos limites, quando ambos existem. Assim, se conhecemos separadamente o limite de cada função envolvida, podemos somá-los para obter o limite da função resultante. Essa propriedade, que exige a existência dos dois limites individuais, permite decompor problemas mais complexos em partes mais simples de serem tratadas.

## Limites

O estudo de limites envolve tanto casos notáveis quanto critérios de existência que devem ser verificados com cuidado. O caso notável mais conhecido é o limite da função $f(x) = \frac{\sin(x)}{x}$ quando $x$ tende a zero, cujo valor é igual a $1$. Esse resultado é fundamental em Cálculo e aparece com frequência em situações envolvendo funções trigonométricas. Além de calcular valores, é essencial saber quando um limite existe. A tabela a seguir organiza esses dois aspectos centrais do conteúdo.

| Aspecto | Enunciado |
| --- | --- |
| Limite notável | O limite de $\frac{\sin(x)}{x}$ quando $x$ tende a zero é igual a $1$. |
| Critério de existência | Um limite existe quando os limites laterais à esquerda e à direita existem e são iguais. |

O critério de existência mostra que o comportamento da função nos dois lados do ponto deve coincidir para que o limite possa ser atribuído. Se os limites laterais à esquerda e à direita existem e são iguais, então o limite existe. Caso eles não existam ou apresentem valores diferentes, o limite não existe. Assim, o cálculo de limites notáveis, como o de $\frac{\sin(x)}{x}$, deve sempre vir acompanhado da verificação das condições de existência.

## Limites

O conceito de limite é fundamental para a compreensão do comportamento de uma função nas proximidades de um ponto. Intuitivamente, estudamos para qual valor se aproxima $f(x)$ quando $x$ se aproxima de $a$, sem necessariamente atingir esse ponto. Esse conceito se conecta diretamente com a noção de continuidade. Uma função é contínua em $a$ quando o limite de $f(x)$ com $x$ tendendo a $a$ existe e é igual a $f(a)$. Em outras palavras, a continuidade em um ponto exige que o valor da função nesse ponto coincida com o limite das aproximações, de modo que não haja saltos ou interrupções no gráfico. Para calcular limites que não podem ser obtidos diretamente, dispomos de uma ferramenta importante: o teorema do confronto. Pelo teorema do confronto, se $g(x) \leq f(x) \leq h(x)$ e $g$ e $h$ tendem ao mesmo limite $L$, então $f$ também tende a $L$. A ideia por trás desse resultado é que, se a função está "espremida" entre duas funções que convergem para o mesmo valor, ela é forçada a convergir para esse mesmo valor. Assim, o limite permite formalizar a noção de proximidade, a continuidade traduz essa noção em uma propriedade precisa da função em um ponto, e o teorema do confronto oferece um método prático de determinação de limites.

## Limites

A ideia central do conceito de limite é a de aproximação. Dizemos que o limite de $f(x)$ quando $x$ tende a $a$ é $L$ quando $f(x)$ fica tão perto de $L$ quanto se queira para $x$ suficientemente perto de $a$, com $x$ diferente de $a$. Para tornar isso preciso, suponha que, dado qualquer grau de proximidade desejado em relação a $L$, tenhamos

$$|f(x) - L| < \varepsilon$$

sempre que $x$ estiver suficientemente próximo de $a$, ou seja, quando $0 < |x - a| < \delta$ para um $\delta$ adequado. Observe que a condição $x \neq a$ é essencial: o valor de $f$ no ponto $a$ não interfere no limite, pois o que importa é o comportamento de $f(x)$ à medida que $x$ se aproxima de $a$, e não o valor da função exatamente nesse ponto.
