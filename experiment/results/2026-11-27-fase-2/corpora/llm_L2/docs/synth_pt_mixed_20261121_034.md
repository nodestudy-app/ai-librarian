## Intervalo de confiança

O intervalo de confiança é uma ferramenta fundamental da inferência estatística, pois permite expressar a incerteza associada à estimação de um parâmetro populacional. Quando a variância da população é conhecida, é possível construir um intervalo de confiança para a média de forma direta. Nesse caso, o intervalo de 95% para a média é dado pela média amostral mais ou menos $1{,}96 \cdot \sigma/\sqrt{n}$, ou seja, os limites do intervalo são $\bar{x} \pm 1{,}96 \cdot \sigma/\sqrt{n}$. O valor $1{,}96$ corresponde ao quantil da distribuição normal padrão associado ao nível de confiança de 95%, enquanto o termo $\sigma/\sqrt{n}$ representa o erro padrão da média amostral. Assim, quanto maior o tamanho da amostra $n$, menor a amplitude do intervalo, refletindo maior precisão na estimação da média populacional.

## Política monetária

A política monetária atua, em sua forma convencional, por meio da manipulação da taxa de juros para influenciar o consumo e o investimento da economia. Quando a autoridade monetária reduz os juros, o custo do crédito cai e o gasto agregado tende a se expandir, o que permite estimular a atividade em períodos de recessão. Esse mecanismo, porém, encontra um limite importante em situações em que a taxa de juros já se encontra próxima de zero. Nesse cenário, conhecido como armadilha da liquidez, a política monetária convencional perde força, pois não há mais espaço relevante para reduções adicionais dos juros que estimulem a demanda. Assim, mesmo que o banco central deseje injetar estímulo na economia, a ferramenta tradicional se mostra ineficaz quando os juros estão no piso, uma vez que a redução marginal da taxa não altera de forma significativa as decisões de gastar e investir dos agentes.

## Números complexos

Nesta seção, veremos duas propriedades fundamentais dos números complexos que aparecem com frequência no estudo de polinômios e equações algébricas. A primeira envolve a noção de conjugado de um número complexo. Se $z = a + bi$, seu conjugado é $\overline{z} = a - bi$. O produto de um número complexo pelo seu conjugado é o quadrado do seu módulo, ou seja, $z \cdot \overline{z} = |z|^2$. Em termos de $a$ e $b$, isso significa que $(a + bi)(a - bi) = a^2 + b^2$. A segunda propriedade diz respeito aos polinômios com coeficientes reais. As raízes complexas não reais de um polinômio de coeficientes reais aparecem em pares conjugados. Assim, se $z$ é raiz não real de um polinômio com coeficientes reais, então $\overline{z}$ também é raiz desse polinômio. A tabela a seguir resume essas duas propriedades.

| Propriedade | Enunciado |
|---|---|
| Produto pelo conjugado | O produto de um número complexo pelo seu conjugado é o quadrado do seu módulo: $z \cdot \overline{z} = \|z\|^2$ |
| Raízes de polinômios reais | As raízes complexas não reais de um polinômio de coeficientes reais aparecem em pares conjugados |

Observe que as duas propriedades estão relacionadas: é justamente a estrutura de par conjugado que garante que, ao multiplicar um polinômio pelos fatores correspondentes a uma raiz não real e ao seu conjugado, os coeficientes permaneçam reais.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental da análise matemática, pois permite aproximar funções suficientemente suaves por meio de polinômios construídos a partir das derivadas da função em um ponto de referência $a$. A ideia central consiste em tomar as derivadas da função no ponto $a$ e usá-las para montar um polinômio que reproduz o comportamento local da função. Quanto maior o grau do polinômio, melhor tende a ser a aproximação obtida nas vizinhanças do ponto escolhido. Quando o ponto de referência é $a = 0$, o polinômio de Taylor recebe o nome de polinômio de Maclaurin. Trata-se, portanto, de um caso particular do polinômio de Taylor, no qual todas as derivadas são avaliadas na origem. Um exemplo clássico de aplicação desse conceito é a função exponencial. A série de Maclaurin de $e^x$ é a soma de $\frac{x^n}{n!}$, para $n$ de zero ao infinito, ou seja, $\sum_{n=0}^{\infty} \frac{x^n}{n!}$. Esse resultado mostra como a função exponencial pode ser representada por uma soma infinita de termos polinomiais, e os polinômios de Maclaurin correspondentes, obtidos ao truncar a série em um grau finito, fornecem aproximações cada vez mais precisas de $e^x$ próximo da origem.
