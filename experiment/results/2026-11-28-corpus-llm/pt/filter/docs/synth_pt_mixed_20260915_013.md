## Estimadores

A análise de estimadores ocupa um lugar central no estudo da inferência estatística. Um estimador cujo erro quadrático médio tende a zero quando o tamanho da amostra cresce é consistente. Em outras palavras, à medida que o tamanho da amostra $n$ aumenta indefinidamente, a aproximação dada pelo estimador converge no sentido do erro quadrático médio. Formalmente, para um estimador $T_n$ de um parâmetro $\theta$, essa propriedade significa que o seu erro quadrático médio satisfaz

$$
\lim_{n \to \infty} \mathrm{EQM}(T_n) = 0.
$$

Quando essa condição se verifica, diz-se que $T_n$ é um estimador consistente para $\theta$. Dessa forma, o comportamento assintótico do erro quadrático médio fornece um critério direto para caracterizar a consistência de um estimador. Para examinar um caso concreto desse comportamento da dispersão amostral, considera-se agora a média amostral. A variância da média amostral de $n$ observações independentes e identicamente distribuídas com variância $\sigma^2$ é $\sigma^2$ dividido por $n$. Sejam $X_1, X_2, \dots, X_n$ essas $n$ observações independentes e identicamente distribuídas, cada uma com variância $\sigma^2$, e seja $\bar{X}_n$ a sua média amostral. A expressão que descreve a variância dessa média é dada por

$$
\mathrm{Var}(\bar{X}_n) = \frac{\sigma^2}{n}.
$$

Observa-se diretamente dessa relação que, quando o tamanho da amostra $n$ cresce, o denominador aumenta e a variância da média amostral diminui na mesma proporção. Assim, a dispersão da média amostral em torno do seu valor esperado reduz-se à medida que mais observações são incorporadas à amostra. Além da consistência e da variância da média amostral, outra propriedade fundamental na caracterização de estimadores é a suficiência. Uma estatística é suficiente para um parâmetro quando a distribuição condicional da amostra, dada a estatística, não depende do parâmetro. Seja $T(X)$ uma estatística calculada a partir da amostra $X = (X_1, \dots, X_n)$ e seja $\theta$ o parâmetro de interesse. A condição de suficiência estabelece que a distribuição condicional de $X$ dado $T(X) = t$ é livre de $\theta$. Em outras palavras, uma vez conhecido o valor da estatística suficiente, a distribuição condicional da amostra completa não traz nenhuma variação adicional associada ao parâmetro. Portanto, a relação entre a amostra e o parâmetro $\theta$ fica inteiramente refletida na estatística suficiente.

## Estimadores

O erro quadrático médio de um estimador é a esperança do quadrado da diferença entre o estimador e o parâmetro. Em notação formal, essa quantidade é expressa por $E[(\hat{\theta} - \theta)^2]$. Dessa forma, considera-se o valor esperado do desvio quadrático entre o estimador e o parâmetro de interesse. Essa medida fornece um critério fundamental para a análise de estimadores. Ao passar para a estimação de medidas de dispersão, observa-se uma propriedade importante do desvio-padrão amostral. O desvio-padrão amostral, raiz quadrada da variância amostral com denominador $n - 1$, é um estimador viesado do desvio-padrão populacional. Se $S^2$ representa a variância amostral com denominador $n - 1$ e $\sigma$ denota o desvio-padrão populacional, então $S = \sqrt{S^2}$ é um estimador viesado de $\sigma$. Ou seja, mesmo utilizando o denominador $n - 1$ na variância amostral, a extração da raiz quadrada produz um estimador que possui viés na estimação do desvio-padrão populacional. Quando se busca aprimorar estimadores que não possuem viés, um resultado central orienta esse processo. Pelo teorema de Rao-Blackwell, a esperança condicional de um estimador não viesado dada uma estatística suficiente é um estimador não viesado com variância menor ou igual. Seja $\hat{\theta}$ um estimador não viesado de $\theta$ e seja $T$ uma estatística suficiente. O estimador definido pela esperança condicional $E[\hat{\theta} \mid T]$ permanece não viesado para $\theta$. Além disso, a variância de $E[\hat{\theta} \mid T]$ é menor ou igual à variância do estimador original $\hat{\theta}$. Assim, o teorema de Rao-Blackwell garante a obtenção de um estimador não viesado cuja variância não supera a do estimador inicial.

## Estimadores

A variância amostral com denominador $n - 1$ é não viesada, enquanto a variância amostral com denominador $n$ é viesada para baixo. Quando se divide por $n - 1$, o estimador não apresenta viés, ao passo que o uso do denominador $n$ resulta em um viés para baixo. Além da análise de viés, é importante caracterizar a variabilidade de um estimador. O erro-padrão de um estimador é o desvio-padrão da sua distribuição amostral. Em outras palavras, a dispersão da distribuição amostral de um estimador é expressa pelo seu erro-padrão. Outro conceito central nesse contexto é o método da máxima verossimilhança. O estimador de máxima verossimilhança é o valor do parâmetro que maximiza a função de verossimilhança dos dados observados. Assim, dado um parâmetro $\theta$, o estimador de máxima verossimilhança $\hat{\theta}$ corresponde ao valor que maximiza a função de verossimilhança obtida a partir das observações. Pela invariância da máxima verossimilhança, se $\hat{\theta}$ é o estimador de máxima verossimilhança de $\theta$, então $g(\hat{\theta})$ é o estimador de máxima verossimilhança de $g(\theta)$. Dessa maneira, a aplicação de uma função $g$ ao estimador $\hat{\theta}$ fornece diretamente o estimador de máxima verossimilhança para $g(\theta)$. Os pontos principais sobre esses estimadores podem ser resumidos da seguinte forma:

- A variância amostral com denominador $n - 1$ é não viesada, ao passo que a variância amostral com denominador $n$ é viesada para baixo.
- O erro-padrão de um estimador é o desvio-padrão da sua distribuição amostral.
- O estimador de máxima verossimilhança é o valor do parâmetro que maximiza a função de verossimilhança dos dados observados.
- Pela invariância da máxima verossimilhança, se $\hat{\theta}$ é o estimador de máxima verossimilhança de $\theta$, então $g(\hat{\theta})$ é o estimador de máxima verossimilhança de $g(\theta)$.

Essas propriedades sintetizam os aspectos essenciais dos estimadores apresentados nesta seção.

## Estimadores

O estudo dos estimadores ocupa um lugar central na inferência estatística. Um estimador é não viesado quando sua esperança é igual ao parâmetro estimado. Em notação formal, se $\hat{\theta}$ representa um estimador do parâmetro $\theta$, a ausência de viés é expressa pela igualdade $E(\hat{\theta}) = \theta$. Dessa forma, o valor esperado do estimador coincide exatamente com o valor do parâmetro que se deseja estimar. A média amostral é um estimador não viesado da média populacional. Representando a média amostral por $\bar{X}$ e a média populacional por $\mu$, essa propriedade significa que a esperança da média amostral é igual à média populacional. Aplicando a definição de estimador não viesado a esse caso específico, obtém-se a relação $E(\bar{X}) = \mu$. Assim, a média amostral satisfaz o critério de ausência de viés em relação à média da população. Para obter estimadores de parâmetros populacionais, utiliza-se também o método dos momentos. O método dos momentos estima os parâmetros igualando os momentos amostrais aos momentos populacionais correspondentes e resolvendo as equações. Nesse procedimento, cada momento da amostra é igualado ao respectivo momento da população, formando um sistema de equações em função dos parâmetros desconhecidos. A solução dessas equações fornece os estimadores dos parâmetros populacionais pelo método dos momentos.

| Conceito | Descrição | Expressão ou procedimento |
| --- | --- | --- |
| Estimador não viesado | Esperança igual ao parâmetro estimado | $E(\hat{\theta}) = \theta$ |
| Média amostral | Estimador não viesado da média populacional | $E(\bar{X}) = \mu$ |
| Método dos momentos | Igualação de momentos para estimar parâmetros | Igualar momentos amostrais aos populacionais e resolver as equações |

A tabela anterior sintetiza os três pontos apresentados sobre estimadores e suas respectivas formulações. Cada elemento destaca como os parâmetros populacionais se relacionam com as quantidades obtidas a partir da amostra.
