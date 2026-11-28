## Distribuição normal

A distribuição normal é descrita por sua função densidade de probabilidade, dada por

$$f(x) = \frac{1}{\sigma\sqrt{2\pi}}\, e^{-\frac{(x-\mu)^2}{2\sigma^2}}.$$

Para entender o comportamento dessa função longe da média, observe que o expoente contém o termo $-\frac{(x-\mu)^2}{2\sigma^2}$, que se torna um número negativo de grande magnitude quando $x$ se afasta de $\mu$. Mesmo assim, a função exponencial nunca se anula, pois $e^{t} > 0$ para qualquer valor real de $t$. Logo, a densidade da normal nunca chega a zero, embora fique muito pequena longe da média. Isso significa que, por mais distante que um valor esteja do centro da distribuição, a curva normal ainda permanece acima do eixo horizontal, apenas com altura desprezível.

## Limites

O estudo dos limites ganha grande simplicidade quando podemos decompor expressões complicadas em partes menores. A primeira ideia fundamental neste sentido é que, se duas funções possuem limites em um ponto, então o limite da soma delas nesse ponto é a soma dos limites, desde que ambos existam. Em símbolos, se $\lim_{x \to a} f(x) = L$ e $\lim_{x \to a} g(x) = M$, ambos existindo, então $\lim_{x \to a} [f(x) + g(x)] = L + M$. Essa propriedade permite calcular limites de funções compostas por várias parcelas simplesmente tratando cada parcela separadamente e somando os resultados obtidos. É importante notar, porém, que a condição de existência dos dois limites não pode ser dispensada, pois é ela que garante a validade do procedimento. Outro resultado notável, muito utilizado em diversas aplicações, envolve uma função trigonométrica. O limite de $\frac{\sin(x)}{x}$ quando $x$ tende a zero é igual a $1$, ou seja, $\lim_{x \to 0} \frac{\sin(x)}{x} = 1$. Esse valor pode parecer surpreendente à primeira vista, já que substituir diretamente $x = 0$ produziria uma divisão por zero, mas a análise do comportamento da função nas proximidades de zero revela que ela se aproxima de $1$.

## Teste de hipóteses

O teste de hipóteses é um procedimento estatístico que auxilia na tomada de decisões a partir de dados amostrais. Nele, formulamos uma hipótese nula, denotada por $H_0$, e uma hipótese alternativa, e usamos a evidência dos dados para decidir entre rejeitar ou não rejeitar $H_0$. Os pontos essenciais deste conteúdo são:

- O p-valor é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula.
- O erro do tipo II é não rejeitar a hipótese nula quando ela é falsa.
- Não rejeitar a hipótese nula não prova que ela é verdadeira.

O p-valor, portanto, deve ser interpretado sempre à luz da hipótese nula: ele quantifica a probabilidade de se obter um resultado tão ou mais extremo que o observado, supondo verdadeira a hipótese nula. Um p-valor pequeno indica que o resultado observado seria improvável se $H_0$ fosse verdadeira, o que leva à rejeição da hipótese nula. Já o erro do tipo II ocorre quando não rejeitamos a hipótese nula quando ela é falsa, ou seja, quando os dados não fornecem evidência suficiente contra $H_0$, embora ela seja de fato falsa. Esse tipo de erro está associado à decisão de não rejeitar. Por fim, é fundamental compreender que não rejeitar a hipótese nula não prova que ela é verdadeira. A ausência de evidência contra $H_0$ não equivale a uma demonstração de sua veracidade; significa apenas que os dados amostrais não foram suficientes para rejeitá-la. Dessa forma, a conclusão de um teste deve ser sempre formulada com cautela, reconhecendo a possibilidade de erro do tipo II e o papel do p-valor como medida de evidência.

## Derivada

A derivada é uma das ferramentas centrais do cálculo, e existem regras que permitem calculá-la de forma eficiente em diversas situações. Quando temos uma função que é o produto de duas outras funções, não podemos simplesmente derivar cada fator separadamente, e é nesse ponto que entra a regra do produto. A regra do produto diz que a derivada de $f \cdot g$ é $f' \cdot g + f \cdot g'$. Em outras palavras, derivamos a primeira função mantendo a segunda, somamos ao resultado de manter a primeira função e derivar a segunda. Essa estrutura de soma de dois termos é o que caracteriza a regra. Observe que cada termo da fórmula contém exatamente uma derivada e uma função sem derivar, o que garante que ambos os fatores do produto sejam levados em conta. Com essa regra, é possível diferenciar produtos de funções conhecidas de maneira direta e organizada.
