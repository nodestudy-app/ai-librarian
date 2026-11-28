## Estimadores

Um estimador cujo erro quadrático médio tende a zero quando o tamanho da amostra cresce é consistente. Em outras palavras, à medida que o número de observações aumenta, o erro quadrático médio desse estimador aproxima-se de zero, caracterizando a consistência. Denotando o tamanho da amostra por $n$ e o erro quadrático médio do estimador por $\text{EQM}$, essa propriedade expressa-se pelo limite a seguir.

$$
\lim_{n \to \infty} \text{EQM} = 0
$$

Esse comportamento assintótico é central para avaliar a qualidade de um estimador quando se dispõe de amostras cada vez maiores. Passando a um critério específico de obtenção de estimadores, o estimador de máxima verossimilhança é o valor do parâmetro que maximiza a função de verossimilhança dos dados observados. Assim, dados os valores observados na amostra, busca-se o ponto no espaço paramétrico em que a função de verossimilhança atinge o seu valor máximo. Representando o parâmetro por $\theta$ e a função de verossimilhança dos dados observados por $L(\theta)$, o estimador de máxima verossimilhança $\hat{\theta}$ é definido pela expressão abaixo.

$$
\hat{\theta} = \arg\max_{\theta} L(\theta)
$$

Desse modo, a escolha do estimador recai diretamente sobre o valor de $\theta$ que torna os dados observados mais verossímeis segundo $L(\theta)$. Por fim, considerando a média amostral, a variância da média amostral de $n$ observações independentes e identicamente distribuídas com variância $\sigma^2$ é $\sigma^2$ dividido por $n$. Representando a média amostral por $\bar{X}$, a variância de $\bar{X}$ para $n$ observações independentes e identicamente distribuídas com variância individual $\sigma^2$ escreve-se conforme a equação a seguir.

$$
\text{Var}(\bar{X}) = \frac{\sigma^2}{n}
$$

Nessa expressão, a variância da média amostral é diretamente proporcional à variância $\sigma^2$ de cada observação e inversamente proporcional ao tamanho da amostra $n$. Consequentemente, quando $n$ cresce, o denominador aumenta e a razão $\frac{\sigma^2}{n}$ diminui, reduzindo a variância da média amostral.

## Sequências de Cauchy

O estudo das sequências de Cauchy ocupa um lugar central na análise matemática. Toda sequência de Cauchy de números reais é limitada. Em outras palavras, se $(x_n)$ é uma sequência de Cauchy em $\mathbb{R}$, então existe um número real $M > 0$ tal que $|x_n| \le M$ para todo $n \in \mathbb{N}$. Essa limitação garante que os termos da sequência não se afastam indefinidamente. Além disso, se uma sequência de Cauchy tem uma subsequência convergente, então a sequência inteira converge para o mesmo limite. Formalmente, se $(x_n)$ é uma sequência de Cauchy e $(x_{n_k})$ é uma subsequência tal que $\lim_{k \to \infty} x_{n_k} = L$, então $\lim_{n \to \infty} x_n = L$. Desse modo, basta identificar o limite de uma única subsequência convergente para determinar o comportamento de toda a sequência de Cauchy. Nos números racionais existem sequências de Cauchy que não convergem em $\mathbb{Q}$, como as aproximações decimais de $\sqrt{2}$.

| Propriedade | Enunciado resumido | Conjunto numérico |
| :--- | :--- | :--- |
| Limitação | Toda sequência de Cauchy é limitada | $\mathbb{R}$ |
| Convergência por subsequência | Se uma subsequência converge para $L$, a sequência inteira converge para $L$ | $\mathbb{R}$ |
| Falha de convergência | Existem sequências de Cauchy que não convergem, como as aproximações decimais de $\sqrt{2}$ | $\mathbb{Q}$ |

A tabela acima organiza os três resultados fundamentais sobre o comportamento dessas sequências. Juntos, esses fatos mostram que ser de Cauchy implica limitação nos reais e que a convergência pode ser herdada de uma subsequência, mas não é garantida dentro dos racionais.

## Estimadores

O estudo dos estimadores reúne propriedades fundamentais para avaliar como características populacionais são representadas a partir de dados amostrais. Um primeiro resultado básico estabelece que a média amostral é um estimador não viesado da média populacional. Em termos equivalentes, o valor esperado da média amostral coincide com a média da população que se deseja estimar. Essa propriedade garante que, em média, a média amostral não superestima nem subestima o parâmetro populacional correspondente. Para avançar na análise de estimadores, é necessário considerar o papel desempenhado pelas estatísticas suficientes. Uma estatística é suficiente para um parâmetro quando a distribuição condicional da amostra, dada a estatística, não depende do parâmetro. Isso significa que, uma vez conhecido o valor da estatística suficiente, a distribuição condicional dos dados amostrais permanece a mesma para qualquer valor do parâmetro. Dessa forma, toda a dependência da distribuição amostral em relação ao parâmetro está contida nessa estatística. Esse conceito conecta-se diretamente a um resultado clássico sobre a redução da variância de estimadores não viesados. Pelo teorema de Rao-Blackwell, a esperança condicional de um estimador não viesado dada uma estatística suficiente é um estimador não viesado com variância menor ou igual. Assim, ao condicionar um estimador não viesado inicial a uma estatística suficiente, obtém-se um novo estimador que preserva a ausência de viés. Além disso, a variância desse novo estimador nunca excede a variância do estimador original.

- A média amostral é um estimador não viesado da média populacional.
- Uma estatística é suficiente para um parâmetro quando a distribuição condicional da amostra, dada a estatística, não depende do parâmetro.
- Pelo teorema de Rao-Blackwell, a esperança condicional de um estimador não viesado dada uma estatística suficiente é um estimador não viesado com variância menor ou igual.
- Pela invariância da máxima verossimilhança, se $\hat{\theta}$ é o estimador de máxima verossimilhança de $\theta$, então $g(\hat{\theta})$ é o estimador de máxima verossimilhança de $g(\theta)$.

Por fim, o último ponto trata da transformação de estimadores obtidos por máxima verossimilhança. Pela invariância da máxima verossimilhança, se $\hat{\theta}$ é o estimador de máxima verossimilhança de $\theta$, então $g(\hat{\theta})$ é o estimador de máxima verossimilhança de $g(\theta)$. Em outras palavras, ao aplicar uma função $g$ ao parâmetro $\theta$, o estimador de máxima verossimilhança correspondente resulta da aplicação da mesma função $g$ ao estimador $\hat{\theta}$. Essas propriedades sintetizam relações centrais entre ausência de viés, suficiência, redução de variância e invariância na teoria dos estimadores.

## Reagente limitante

A determinação de qual substância limita uma transformação química exige a comparação proporcional das quantidades presentes no início do processo. Para identificar o limitante, dividem-se os mols de cada reagente pelo respectivo coeficiente estequiométrico. Se $n_i$ representa a quantidade em mols de um reagente e $\nu_i$ indica o seu coeficiente estequiométrico, a razão $n_i / \nu_i$ permite comparar os participantes em igualdade de condições. A comparação dos valores obtidos nessa divisão permite identificar o reagente limitante. Dessa forma, a análise estequiométrica estabelece uma regra direta para reconhecer o componente limitante a partir dos dados iniciais. Essa condição de limitação, contudo, não depende de características fixas dos compostos envolvidos. Qual reagente é o limitante depende das quantidades misturadas, e não da identidade das substâncias, de modo que a mesma reação pode ter limitantes diferentes em experimentos diferentes. Alterar as quantidades misturadas modifica o valor das razões $n_i / \nu_i$ e pode fazer com que outro reagente seja o limitante. Assim, a identificação do limitante precisa ser feita para cada mistura específica, pois a identidade química dos reagentes não fixa qual deles estará em menor proporção estequiométrica. Além da identificação de qual reagente se esgota, o acompanhamento das massas ao longo do processo também segue uma relação específica em um sistema fechado. Num sistema fechado, pela conservação da massa, a massa dos produtos formados mais a do reagente que sobrou é igual à massa total dos reagentes iniciais. Representando por $m_{\text{produtos}}$ a massa dos produtos, por $m_{\text{sobra}}$ a massa do reagente não consumido e por $m_{\text{iniciais}}$ a massa total dos reagentes de partida, tem-se $m_{\text{produtos}} + m_{\text{sobra}} = m_{\text{iniciais}}$. Mesmo que parte de um reagente permaneça sem reagir ao final, toda a matéria inicial continua contabilizada no conjunto formado pelos produtos e pelo excedente. Na prática experimental, a quantidade de produto obtida raramente coincide com o máximo previsto pelo cálculo estequiométrico. O rendimento real costuma ficar abaixo do teórico por causa de reações incompletas, reações paralelas e perdas na separação do produto. Quando a conversão não se completa, quando ocorrem caminhos químicos alternativos ou quando parte do material se perde durante o isolamento, a massa efetivamente recuperada torna-se menor que a esperada. Por esse motivo, o rendimento observado em um experimento reflete tanto a eficiência da transformação quanto os efeitos práticos do processo de obtenção.

| Aspecto analisado | Relação ou condição envolvida | Consequência direta |
| :--- | :--- | :--- |
| Identificação do limitante | Razão $n_i / \nu_i$ para cada reagente | O menor quociente indica o limitante |
| Dependência experimental | Quantidades misturadas em cada ensaio | A mesma reação muda de limitante conforme a mistura |
| Conservação em sistema fechado | $m_{\text{produtos}} + m_{\text{sobra}} = m_{\text{iniciais}}$ | A massa total permanece igual antes e depois |
| Rendimento real | Reações incompletas, paralelas e perdas na separação | O valor obtido fica abaixo do rendimento teórico |

A tabela organiza os quatro pontos essenciais para compreender como as quantidades iniciais, a conservação da massa e as perdas experimentais se articulam na análise do reagente limitante.
