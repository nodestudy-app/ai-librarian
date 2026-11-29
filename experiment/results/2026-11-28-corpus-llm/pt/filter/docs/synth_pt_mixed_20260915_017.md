## Estimadores

O estudo dos estimadores envolve propriedades fundamentais que permitem avaliar seu comportamento em relação ao parâmetro de interesse. Entre essas propriedades, destacam-se o não viesamento, a variância da média amostral, a consistência e a invariância da máxima verossimilhança. Um estimador é não viesado quando sua esperança é igual ao parâmetro estimado. Em notação formal, se $\hat{\theta}$ é um estimador do parâmetro $\theta$, dizemos que $\hat{\theta}$ é não viesado quando $E(\hat{\theta}) = \theta$. Essa igualdade indica que o valor esperado do estimador coincide exatamente com o parâmetro que se deseja estimar. Ao analisar a dispersão de um estimador específico, a variância da média amostral desempenha um papel central. A variância da média amostral de $n$ observações independentes e identicamente distribuídas com variância $\sigma^2$ é $\sigma^2$ dividido por $n$. Denotando a média amostral por $\bar{X}$, essa relação expressa-se como $\text{Var}(\bar{X}) = \sigma^2 / n$. Assim, a variância da média amostral depende diretamente da variância individual $\sigma^2$ das observações e inversamente do tamanho amostral $n$. Além do não viesamento e da variância, é importante observar o comportamento do estimador à medida que a amostra aumenta. Um estimador cujo erro quadrático médio tende a zero quando o tamanho da amostra cresce é consistente. Formalmente, se o erro quadrático médio de $\hat{\theta}_n$, denotado por $\text{EQM}(\hat{\theta}_n)$, satisfaz $\lim_{n \to \infty} \text{EQM}(\hat{\theta}_n) = 0$, então $\hat{\theta}_n$ é um estimador consistente. Essa condição garante a consistência do estimador a partir da convergência de seu erro quadrático médio para zero com o crescimento de $n$. Por fim, no contexto da estimação por máxima verossimilhança, há uma propriedade que relaciona um estimador a funções do parâmetro. Pela invariância da máxima verossimilhança, se $\hat{\theta}$ é o estimador de máxima verossimilhança de $\theta$, então $g(\hat{\theta})$ é o estimador de máxima verossimilhança de $g(\theta)$. Dessa forma, basta aplicar a função $g$ diretamente ao estimador $\hat{\theta}$ para obter o estimador de máxima verossimilhança correspondente a $g(\theta)$. Os pontos principais sobre esses estimadores podem ser resumidos a seguir.

- Um estimador $\hat{\theta}$ é não viesado para $\theta$ quando $E(\hat{\theta}) = \theta$.
- A variância da média amostral $\bar{X}$ de $n$ observações independentes e identicamente distribuídas com variância $\sigma^2$ é $\sigma^2 / n$.
- Um estimador cujo erro quadrático médio tende a zero quando o tamanho da amostra $n$ cresce é consistente.
- Pela invariância da máxima verossimilhança, se $\hat{\theta}$ é o estimador de máxima verossimilhança de $\theta$, então $g(\hat{\theta})$ é o estimador de máxima verossimilhança de $g(\theta)$.

Em conjunto, essas quatro propriedades sintetizam o comportamento esperado, a dispersão da média amostral, a consistência e a invariância sob transformações na estimação de parâmetros.

## Estimadores

O estudo de estimadores envolve a avaliação de sua precisão por meio de medidas específicas. O erro quadrático médio de um estimador é a esperança do quadrado da diferença entre o estimador e o parâmetro. Em notação formal, para um estimador $\hat{\theta}$ de um parâmetro $\theta$, essa medida é dada por $E[(\hat{\theta} - \theta)^2]$. Dessa forma, considera-se o desvio entre o valor estimado e o valor verdadeiro do parâmetro, elevando essa diferença ao quadrado antes de tomar o valor esperado. A análise dessa grandeza permite expressar matematicamente a proximidade esperada entre $\hat{\theta}$ e $\theta$. Além da avaliação do erro, é necessário observar o comportamento de estimadores específicos da dispersão. O desvio-padrão amostral, raiz quadrada da variância amostral com denominador $n - 1$, é um estimador viesado do desvio-padrão populacional. Representando a variância amostral por $S^2$, obtida com o divisor $n - 1$, o desvio-padrão amostral corresponde a $S = \sqrt{S^2}$. Mesmo utilizando o denominador $n - 1$ na variância amostral, a extração da raiz quadrada resulta em um estimador que apresenta viés em relação ao desvio-padrão da população. Para obter estimadores de parâmetros populacionais, existem procedimentos sistemáticos de construção. O método dos momentos estima os parâmetros igualando os momentos amostrais aos momentos populacionais correspondentes e resolvendo as equações. Nesse procedimento, cada momento da amostra é equiparado ao seu respectivo momento populacional, formando um sistema de equações em função dos parâmetros desconhecidos. A solução dessas equações fornece diretamente as estimativas buscadas para os parâmetros.

| Conceito | Descrição | Expressão ou procedimento |
| --- | --- | --- |
| Erro quadrático médio | Esperança do quadrado da diferença entre estimador e parâmetro | $E[(\hat{\theta} - \theta)^2]$ |
| Desvio-padrão amostral | Raiz quadrada da variância amostral com denominador $n - 1$; estimador viesado | $S = \sqrt{S^2}$ |
| Método dos momentos | Igualar momentos amostrais aos populacionais correspondentes | Resolver as equações obtidas |

Esses elementos sintetizam a avaliação do erro quadrático médio, a propriedade do desvio-padrão amostral e o procedimento do método dos momentos.

## Estimadores

No estudo de estimadores, a média amostral ocupa um papel central na estimação da média populacional. A média amostral é um estimador não viesado da média populacional. Em notação formal, para uma média populacional $\mu$ e uma média amostral $\bar{X}$, essa propriedade significa que $E[\bar{X}] = \mu$. Dessa forma, o valor esperado da média obtida na amostra coincide exatamente com o parâmetro populacional que se deseja estimar. Além da ausência de viés, a relação entre estimadores não viesados e a variância pode ser analisada por meio do teorema de Rao-Blackwell. Pelo teorema de Rao-Blackwell, a esperança condicional de um estimador não viesado dada uma estatística suficiente é um estimador não viesado com variância menor ou igual. Se $T$ é um estimador não viesado de um parâmetro $\theta$ e $S$ é uma estatística suficiente, o estimador condicional $E[T \mid S]$ mantém a ausência de viés, isto é, $E[E[T \mid S]] = \theta$. Ao mesmo tempo, a variância desse novo estimador satisfaz $\text{Var}(E[T \mid S]) \le \text{Var}(T)$. Ao passar da média para a variância, a escolha do denominador na fórmula amostral determina se o estimador apresenta viés. A variância amostral com denominador $n - 1$ é não viesada; com denominador $n$, é viesada para baixo. Assim, considerando o denominador $n - 1$, o valor esperado da variância amostral coincide com a variância populacional $\sigma^2$. Por outro lado, ao utilizar o denominador $n$, o valor esperado do estimador resulta sistematicamente menor do que $\sigma^2$.

- A média amostral $\bar{X}$ é um estimador não viesado da média populacional $\mu$, com $E[\bar{X}] = \mu$.
- Pelo teorema de Rao-Blackwell, a esperança condicional $E[T \mid S]$ de um estimador não viesado $T$ dada uma estatística suficiente $S$ é também não viesada e possui variância menor ou igual à de $T$.
- A variância amostral com denominador $n - 1$ é não viesada para a variância populacional $\sigma^2$, enquanto a variância amostral com denominador $n$ é viesada para baixo.

Esses três resultados sintetizam propriedades fundamentais sobre viés e variância na teoria dos estimadores.

## Estimadores

Uma estatística $T(X)$ é suficiente para um parâmetro $\theta$ quando a distribuição condicional da amostra $X$, dada a estatística $T(X) = t$, não depende do parâmetro $\theta$. Em outras palavras, uma vez conhecido o valor da estatística, a distribuição condicional dos dados amostrais permanece a mesma para qualquer valor possível do parâmetro. Formalmente, essa condição expressa-se pela igualdade entre a probabilidade condicional da amostra e uma função que não envolve $\theta$:

$$
P_\theta(X = x \mid T(X) = t) = h(x, t)
$$

Nessa expressão, a função $h(x, t)$ depende apenas da amostra observada $x$ e do valor $t$ da estatística, sem qualquer dependência de $\theta$. Assim, toda a dependência da distribuição da amostra em relação ao parâmetro está contida na própria estatística suficiente. O erro-padrão de um estimador é o desvio-padrão da sua distribuição amostral. Ou seja, trata-se da medida de dispersão associada à distribuição de probabilidade que o estimador assume ao longo das possíveis amostras. Em notação formal, o erro-padrão de $\hat{\theta}$, denotado por $\text{EP}(\hat{\theta})$, corresponde ao desvio-padrão $\text{DP}(\hat{\theta})$ dessa distribuição amostral:

$$
\text{EP}(\hat{\theta}) = \text{DP}(\hat{\theta})
$$

Dessa forma, o erro-padrão quantifica diretamente o desvio-padrão da distribuição amostral do estimador considerado. O estimador de máxima verossimilhança é o valor do parâmetro que maximiza a função de verossimilhança dos dados observados. Em outros termos, dentre os possíveis valores do parâmetro $\theta$, escolhe-se aquele que torna os dados observados mais verossímeis segundo a função de verossimilhança $L(\theta; x)$. Formalmente, o estimador de máxima verossimilhança $\hat{\theta}_{\text{MV}}$ satisfaz:

$$
\hat{\theta}_{\text{MV}} = \arg\max_{\theta} L(\theta; x)
$$

Portanto, a obtenção desse estimador resume-se a encontrar o ponto de máximo da função de verossimilhança associada à amostra observada.
