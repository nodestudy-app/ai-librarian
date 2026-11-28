## Espaços vetoriais

Um resultado fundamental sobre dependência linear em $\mathbb{R}^3$ diz respeito à quantidade máxima de vetores linearmente independentes nesse espaço.

| Afirmação | Interpretação |
|---|---|
| Em $\mathbb{R}^3$, quatro vetores quaisquer são sempre linearmente dependentes | Não importa quais sejam os quatro vetores escolhidos, sempre existem escalares não todos nulos que combinam linearmente esses vetores dando o vetor nulo |
| Consequência prática | Para verificar dependência de quatro vetores em $\mathbb{R}^3$, basta saber que são quatro, sem necessidade de cálculo adicional |

Esse resultado decorre do fato de que a dimensão de $\mathbb{R}^3$ é três, de modo que qualquer conjunto com mais de três vetores não pode ser linearmente independente. Assim, dado um conjunto $\{v_1, v_2, v_3, v_4\}$ com vetores em $\mathbb{R}^3$, a dependência linear é garantida de antemão. Em particular, mesmo que os quatro vetores sejam distintos ou apontem em direções variadas, a dependência permanece assegurada.

## Autovalores e autovetores

Para uma matriz quadrada $A$, o ponto de partida do estudo dos autovalores é o polinômio característico, dado por $\det(A - \lambda I)$. Os autovalores de $A$ são exatamente as raízes desse polinômio. Assim, encontrar os autovalores significa resolver a equação característica $\det(A - \lambda I) = 0$.

| Conceito | Definição | Propriedade relacionada |
|---|---|---|
| Autovalores | Raízes do polinômio característico $\det(A - \lambda I)$ | Contados com multiplicidade, sua soma é o traço |
| Traço | Soma dos elementos da diagonal principal | Igual à soma dos autovalores com multiplicidade |

A tabela acima resume a conexão central desta seção: a soma dos autovalores de uma matriz, contados com multiplicidade, é igual ao seu traço. Isso significa que, se um autovalor aparece com multiplicidade maior que um, ele deve ser contado tantas vezes quanto sua multiplicidade ao se fazer essa soma. Em resumo, o polinômio característico $\det(A - \lambda I)$ fornece os autovalores como raízes, e a soma desses autovalores, com multiplicidade, coincide com o traço da matriz $A$.

## Espaços vetoriais

Nesta seção, estudamos um conceito central para a compreensão da estrutura de espaços vetoriais: o posto de uma matriz. Esse conceito está diretamente ligado à noção de independência linear entre colunas. Os pontos fundamentais são:

- O posto de uma matriz é o número máximo de colunas linearmente independentes.
- Em outras palavras, o posto indica quantas colunas da matriz podem ser escolhidas de modo a formar um conjunto linearmente independente.

A partir dessa definição, podemos interpretar o posto como uma medida da independência linear presente nas colunas de uma matriz. Se o posto coincide com o número total de colunas, então todas elas são linearmente independentes entre si. Se o posto é menor que o número de colunas, então existe um limite para a independência linear, dado justamente pelo valor do posto. Assim, o posto conecta a estrutura de espaços vetoriais com a representação matricial.

## Teorema central do limite

O teorema central do limite é um dos resultados mais importantes da estatística. Ele afirma que a média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal. Isso vale independentemente do formato da distribuição original das variáveis. A qualidade dessa aproximação, porém, depende do número de variáveis envolvidas, geralmente denotado por $n$. O teorema não fixa um valor único de $n$ que funcione em todas as situações, pois a velocidade com que a aproximação se torna boa varia conforme a forma da distribuição original. Quanto mais assimétrica a distribuição original, maior o $n$ necessário para a aproximação normal ser boa. A tabela a seguir resume esses dois aspectos do teorema.

| Aspecto | O que o teorema diz |
|---|---|
| Forma da distribuição da média | A média de muitas variáveis independentes e identicamente distribuídas tem distribuição aproximadamente normal. |
| Tamanho da amostra necessário | Quanto mais assimétrica a distribuição original, maior o $n$ necessário para a aproximação normal ser boa. |

Em resumo, o teorema central do limite garante a aproximação normal para a média de muitas variáveis independentes e identicamente distribuídas, e o grau de assimetria da distribuição original determina quão grande deve ser o $n$ para que essa aproximação seja satisfatória.
