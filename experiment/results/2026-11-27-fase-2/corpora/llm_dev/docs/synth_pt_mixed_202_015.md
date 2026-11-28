## Teste de hipóteses

O teste de hipóteses exige cuidado com a interpretação dos resultados obtidos. Dois pontos merecem destaque, pois são frequentemente mal compreendidos por quem está começando a estudar o assunto. O primeiro ponto diz respeito à realização de vários testes simultaneamente. Quando se faz muitos testes ao mesmo nível de 5%, aumenta a chance de pelo menos um falso positivo. Isso significa que a probabilidade de cometer um erro do tipo primeiro tipo não fica restrita a um único teste isolado, mas se acumula à medida que o número de testes cresce. O segundo ponto trata da conclusão quando o teste não leva à rejeição. Não rejeitar a hipótese nula não prova que ela é verdadeira. A ausência de evidência contra a hipótese nula é diferente de uma confirmação de sua veracidade. A tabela a seguir resume esses dois cuidados essenciais.

| Situação | Consequência |
| --- | --- |
| Fazer muitos testes ao mesmo nível de 5% | Aumenta a chance de pelo menos um falso positivo |
| Não rejeitar a hipótese nula | Não prova que ela é verdadeira |

Em resumo, tanto a multiplicidade de testes quanto a não rejeição da hipótese nula exigem cautela na interpretação, para que as conclusões extraídas dos dados não sejam exageradas.

## Teste de hipóteses

No estudo do teste de hipóteses, é fundamental compreender os erros que podem ocorrer ao tomar uma decisão estatística. O erro do tipo I é rejeitar a hipótese nula quando ela é verdadeira. Esse tipo de erro representa uma conclusão incorreta em que o pesquisador afirma a existência de um efeito que, na realidade, não existe. A tabela a seguir organiza esse conceito.

| Conceito | Definição |
| --- | --- |
| Erro do tipo I | Rejeitar a hipótese nula quando ela é verdadeira |
| Hipótese nula | Hipótese que, quando verdadeira, não deve ser rejeitada |

Observe que o erro do tipo I está diretamente ligado à decisão de rejeição da hipótese nula. Quando essa hipótese é verdadeira e o teste leva à sua rejeição, comete-se exatamente o erro descrito acima. Dessa forma, compreender o erro do tipo I é essencial para interpretar corretamente os resultados de um teste de hipóteses.

## Teste de hipóteses

O teste de hipóteses envolve decisões que podem estar sujeitas a dois tipos de erro, e compreender como eles se relacionam é essencial para interpretar corretamente os resultados de um procedimento estatístico. O nível de significância é a probabilidade máxima de erro do tipo I que o teste admite. Já o poder de um teste é a probabilidade de rejeitar a hipótese nula quando ela é falsa. Esses dois conceitos estão diretamente ligados ao comportamento dos erros do teste, como resume a tabela a seguir.

| Conceito | Definição | Consequência prática |
| --- | --- | --- |
| Nível de significância | Probabilidade máxima de erro do tipo I que o teste admite | Controla o quanto se permite rejeitar a hipótese nula quando ela é verdadeira |
| Poder do teste | Probabilidade de rejeitar a hipótese nula quando ela é falsa | Mede a capacidade do teste de detectar que a hipótese nula não é verdadeira |
| Erro do tipo II | Ocorre quando não se rejeita a hipótese nula sendo ela falsa | Sua probabilidade aumenta quando o nível de significância diminui, com a amostra fixa |

A relação entre esses elementos merece atenção especial. Com a amostra fixa, diminuir o nível de significância aumenta a probabilidade de erro do tipo II. Isso significa que, ao tornar o critério de rejeição mais rigoroso, o teste passa a rejeitar a hipótese nula com menos frequência, o que reduz o poder de um teste, isto é, a probabilidade de rejeitar a hipótese nula quando ela é falsa. Portanto, ao escolher o nível de significância, que é a probabilidade máxima de erro do tipo I que o teste admite, o pesquisador deve considerar que, com a amostra fixa, diminuir o nível de significância aumenta a probabilidade de erro do tipo II.

## Teste de hipóteses

O teste de hipóteses é uma ferramenta para decidir, a partir de dados amostrais, se há evidência suficiente contra uma hipótese nula $H_0$. A peça central dessa decisão é o p-valor, que é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula. Em termos formais, se $T$ é a estatística de teste e $t_{\text{obs}}$ o valor observado, escrevemos

$$p = P(T \text{ tão ou mais extremo que } t_{\text{obs}} \mid H_0 \text{ verdadeira}).$$

Quanto menor esse valor, mais improvável é o dado observado sob $H_0$, e maior o incentivo para rejeitá-la. Ao tomar essa decisão, porém, podemos errar de duas maneiras. O erro do tipo II é não rejeitar a hipótese nula quando ela é falsa. Ou seja, o teste não detecta um efeito que de fato existe, e concluímos por manter $H_0$ mesmo que ela não descreva a realidade. Assim, o p-valor mede a força da evidência contra a hipótese nula, enquanto o erro do tipo II descreve a falha de não rejeitar uma hipótese nula que deveria ser rejeitada. Compreender esses dois conceitos é essencial para interpretar corretamente o resultado de qualquer teste estatístico.
