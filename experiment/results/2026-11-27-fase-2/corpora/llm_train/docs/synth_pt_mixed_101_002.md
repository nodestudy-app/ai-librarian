## Teste de hipóteses

O conceito de poder é central na avaliação da qualidade de um procedimento de teste de hipóteses. Para compreendê-lo, considere que um teste pode terminar com a rejeição ou não da hipótese nula, e que a hipótese nula pode ser verdadeira ou falsa. O erro de interesse aqui é o caso em que a hipótese nula é falsa e desejamos detectar corretamente essa situação rejeitando-a. Assim, se denotarmos por $\pi(\theta)$ a probabilidade de rejeição da hipótese nula quando o verdadeiro parâmetro é $\theta$, o poder do teste, para um valor alternativo $\theta_1$, é dado por

$$
\text{Poder}(\theta_1) = P(\text{rejeitar } H_0 \mid \theta = \theta_1).
$$

Em outras palavras, o poder de um teste é a probabilidade de rejeitar a hipótese nula quando ela é falsa. Quanto maior essa probabilidade, melhor o teste consegue distinguir a hipótese nula de alternativas falsas.

## Probabilidade condicional

A probabilidade condicional surge naturalmente quando queremos atualizar a probabilidade de um evento $A$ após saber que outro evento $B$ ocorreu, e ela se conecta a duas noções centrais: a independência e a lei da probabilidade total. Comecemos pela independência. Dois eventos são independentes quando $P(A \text{ e } B) = P(A) \cdot P(B)$. Intuitivamente, isso significa que a ocorrência de um dos eventos não altera a probabilidade do outro. Note que essa é uma condição sobre as probabilidades dos eventos, e não uma propriedade óbvia de situações do mundo real: é preciso verificá-la, e não simplesmente supô-la. Um contraste importante aparece com eventos mutuamente exclusivos. Se dois eventos são mutuamente exclusivos e têm probabilidade positiva, eles nunca são independentes. De fato, a exclusividade mútua faz com que a ocorrência de um evento garanta a não ocorrência do outro, o que é incompatível com a igualdade que define a independência. A lei da probabilidade total, por sua vez, permite calcular a probabilidade de um evento $A$ quando trabalhamos com uma partição de eventos $B_i$, isto é, quando o espaço amostral é dividido em partes que cobrem todos os casos possíveis. Nessa situação, $P(A)$ é a soma de $P(A|B_i) \cdot P(B_i)$ sobre os eventos da partição:

$$P(A) = \sum_i P(A|B_i) \cdot P(B_i).$$

A ideia por trás dessa fórmula é decompor o evento $A$ conforme o cenário $B_i$ que ocorre: em cada cenário, contribuímos com a probabilidade condicional de $A$ dado $B_i$, ponderada pela probabilidade de que esse cenário aconteça. Assim, a probabilidade total de $A$ é obtida somando todas essas contribuições, o que torna a lei uma ferramenta fundamental para organizar cálculos em problemas com informações parciais.

## Teste de hipóteses

O teste de hipóteses é um procedimento estatístico que auxilia na tomada de decisões sobre afirmações a respeito de populações, com base em dados amostrais. Nele, formulam-se duas hipóteses complementares: a hipótese nula, geralmente representada por $H_0$, e a hipótese alternativa, representada por $H_1$. A partir dos dados observados, decide-se rejeitar ou não rejeitar a hipótese nula, sempre com um certo grau de incerteza envolvido na conclusão. É fundamental compreender que não rejeitar a hipótese nula não prova que ela é verdadeira. Essa decisão indica apenas que os dados disponíveis não forneceram evidência suficiente contra ela, o que pode ocorrer, por exemplo, por limitações da amostra ou do próprio teste. Assim, a ausência de rejeição deve ser interpretada com cautela, como uma falta de evidência contrária, e não como uma confirmação da hipótese nula.

## Derivada

O estudo das derivadas começa com a definição fundamental do conceito. A derivada de $f$ em $a$ é o limite da razão $\frac{f(a+h) - f(a)}{h}$ quando $h$ tende a zero. Essa definição expressa a ideia de taxa de variação instantânea por meio de um processo de limite. Para organizar o conteúdo desta seção, a tabela a seguir resume os dois resultados centrais que devem ser memorizados.

| Conceito | Enunciado |
|---|---|
| Definição de derivada | A derivada de $f$ em $a$ é o limite da razão $\frac{f(a+h) - f(a)}{h}$ quando $h$ tende a zero. |
| Regra do produto | A derivada de $f \cdot g$ é $f' \cdot g + f \cdot g'$. |

A primeira linha da tabela apresenta a definição, que serve de base para todo o cálculo diferencial. A segunda linha apresenta a regra do produto, que permite derivar o produto de duas funções sem precisar expandir a razão de diferenças diretamente. Observe como os dois conteúdos se conectam: a definição fornece o fundamento conceitual, enquanto a regra do produto é uma consequência prática dessa definição. Ao derivar $f \cdot g$, aplicamos $f' \cdot g + f \cdot g'$, obtendo o resultado de forma rápida e sistemática. Dominar tanto a definição quanto a regra do produto é essencial para avançar no estudo do cálculo.
