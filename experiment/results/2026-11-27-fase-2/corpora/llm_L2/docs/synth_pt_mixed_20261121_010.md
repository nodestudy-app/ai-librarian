## Elasticidade

A elasticidade-renda mede a variação percentual da quantidade demandada de um bem em resposta a uma variação percentual da renda do consumidor.

$$E_r = \frac{\Delta Q / Q}{\Delta R / R}$$

Em que $Q$ é a quantidade demandada e $R$ é a renda. Quando a renda do consumidor aumenta, a demanda por determinados bens pode crescer de forma mais que proporcional. Isso ocorre porque esses bens estão associados a um padrão de consumo que só se torna acessível à medida que a renda se eleva. Bens de luxo têm elasticidade-renda maior que um. Assim, um aumento de $1\%$ na renda gera um aumento de mais de $1\%$ na quantidade demandada desses bens.

$$E_r > 1 \implies \frac{\Delta Q}{Q} > \frac{\Delta R}{R}$$

Essa característica distingue os bens de luxo de outros bens cuja demanda responde menos que proporcionalmente às variações da renda.

## Autovalores e autovetores

Nesta seção, apresentamos dois resultados que relacionam os autovalores de uma matriz com quantidades já conhecidas dela: o determinante e o traço. O primeiro resultado diz respeito ao produto dos autovalores, enquanto o segundo se refere à sua soma. Em ambos os casos, é essencial que os autovalores sejam contados com multiplicidade, ou seja, que um autovalor que aparece mais de uma vez seja considerado tantas vezes quantas forem as suas repetições. A tabela a seguir organiza esses dois fatos.

| Quantidade considerada | Resultado correspondente |
| --- | --- |
| Produto dos autovalores, contados com multiplicidade | É igual ao determinante da matriz |
| Soma dos autovalores, contados com multiplicidade | É igual ao traço da matriz |

Assim, se uma matriz $A$ possui autovalores $\lambda_1, \lambda_2, \ldots, \lambda_n$, contados com multiplicidade, então o determinante de $A$ é dado por $\lambda_1 \lambda_2 \cdots \lambda_n$, e o traço de $A$ é dado por $\lambda_1 + \lambda_2 + \cdots + \lambda_n$. Esses dois fatos são úteis porque permitem obter informações sobre o determinante e o traço de uma matriz diretamente a partir dos seus autovalores, sem necessidade de cálculos adicionais.

## Elasticidade

A elasticidade é um conceito central para entender como consumidores e produtores reagem a mudanças de preço. Em sua forma mais comum, a elasticidade-preço da demanda é definida como a variação percentual da quantidade dividida pela variação percentual do preço, isto é, $E_p = \dfrac{\Delta Q\%}{\Delta P\%}$. Essa medida permite classificar a demanda como elástica, inelástica ou de elasticidade unitária, dependendo do valor obtido. A relação entre elasticidade e receita total é um dos pontos mais importantes da teoria. A receita total é máxima no ponto de elasticidade unitária, ou seja, quando o valor absoluto da elasticidade é igual a $1$. A tabela a seguir organiza esses conceitos fundamentais.

| Conceito | Definição ou propriedade | Implicação |
| --- | --- | --- |
| Elasticidade-preço da demanda | Variação percentual da quantidade dividida pela variação percentual do preço | Mede a sensibilidade da quantidade demandada ao preço |
| Receita total | Máxima no ponto de elasticidade unitária | Quando $|E_p| = 1$, a receita atinge seu valor máximo |
| Horizonte temporal | A demanda costuma ser mais elástica no longo prazo do que no curto prazo | O tempo disponível amplia as possibilidades de ajuste dos consumidores |

Observe que a elasticidade não é uma propriedade estática, pois depende do horizonte de tempo considerado. A demanda costuma ser mais elástica no longo prazo do que no curto prazo, já que os agentes econômicos dispõem de mais tempo para adaptar seus hábitos de consumo e buscar substitutos. Essa distinção temporal é essencial para a análise econômica aplicada. Em síntese, a elasticidade-preço da demanda é a variação percentual da quantidade dividida pela variação percentual do preço, a receita total é máxima no ponto de elasticidade unitária e a demanda costuma ser mais elástica no longo prazo do que no curto prazo. Dominar essas três ideias é fundamental para os próximos capítulos.

## Integral definida

A integral definida de uma função $f$ em um intervalo $[a, b]$ possui uma interpretação geométrica muito importante. Quando $f$ é uma função não negativa, a integral definida entre $a$ e $b$ representa a área sob o gráfico de $f$ nesse intervalo, ou seja, a região limitada pelo gráfico da função, pelo eixo $x$ e pelas retas verticais $x = a$ e $x = b$. Além dessa interpretação, o estudo das integrais conta com técnicas que facilitam o cálculo de antiderivadas. Uma das mais importantes é a integração por partes, que se baseia na regra do produto para derivadas. Essa técnica diz que a integral de $u \, dv$ é igual a $uv$ menos a integral de $v \, du$. Em símbolos, temos $\int u \, dv = uv - \int v \, du$. A escolha adequada de $u$ e $dv$ é o que torna o método eficaz, pois o objetivo é que a nova integral $\int v \, du$ seja mais simples de calcular do que a original. Assim, a integração por partes transforma um problema de integração em outro potencialmente mais fácil, sendo especialmente útil quando a função a integrar resulta do produto de tipos de funções diferentes.
