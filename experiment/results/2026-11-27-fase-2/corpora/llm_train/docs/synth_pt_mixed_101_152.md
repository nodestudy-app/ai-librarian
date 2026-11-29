## Distribuição normal

A distribuição normal é um dos modelos mais utilizados na estatística, e uma técnica fundamental associada a ela é a padronização. Padronizar uma variável normal consiste em subtrair a média e dividir pelo desvio padrão, ou seja, transformar a variável original $X$ em $Z = (X - \mu)/\sigma$. O resultado dessa transformação é a normal padrão, uma normal com média $0$ e desvio padrão $1$. Isso é extremamente útil porque permite trabalhar com uma única distribuição de referência, independentemente dos valores originais da média e do desvio padrão.

- Padronizar uma variável normal significa subtrair a média e dividir pelo desvio padrão.
- O resultado da padronização é a normal padrão.
- Na normal, cerca de 95% da probabilidade fica a menos de 1,96 desvio padrão da média.

A última propriedade conecta-se diretamente à padronização: como a variável padronizada $Z$ segue a normal padrão, temos $P(-1{,}96 \leq Z \leq 1{,}96) \approx 0{,}95$. Em termos da variável original, isso significa que aproximadamente 95% da probabilidade está contida no intervalo de $\mu - 1{,}96\sigma$ a $\mu + 1{,}96\sigma$. Assim, padronizar e conhecer esse valor de referência caminham juntos na prática estatística.

## Intervalo de confiança

Quando a variância da população é desconhecida e a amostra é retirada de uma população normal, o procedimento adequado utiliza a distribuição $t$ de Student com $n - 1$ graus de liberdade. Isso significa que a construção do intervalo de confiança para a média depende diretamente do tamanho da amostra, pois os graus de liberdade são determinados por $n - 1$. A tabela a seguir resume essas duas situações.

| Situação | Ferramenta utilizada |
| --- | --- |
| Variância desconhecida, população normal | Distribuição $t$ de Student com $n - 1$ graus de liberdade |
| Intervalo de confiança para uma proporção | Erro padrão estimado $\sqrt{\hat{p}(1 - \hat{p})/n}$ |

No caso de uma proporção, o intervalo de confiança emprega o erro padrão estimado $\sqrt{\hat{p}(1 - \hat{p})/n}$, em que $\hat{p}$ representa a proporção amostral. Observe que esse erro padrão depende tanto da proporção observada quanto do tamanho $n$ da amostra. Assim, tanto no caso da média com variância desconhecida quanto no caso da proporção, a construção do intervalo de confiança se apoia em quantidades estimadas a partir da amostra, seja pelos graus de liberdade $n - 1$ da distribuição $t$ de Student, seja pelo erro padrão estimado $\sqrt{\hat{p}(1 - \hat{p})/n}$.

## Elasticidade

A elasticidade-preço da demanda mede a intensidade com que a quantidade demandada reage a variações no preço, e ela pode ser calculada por $E_p = \frac{\Delta Q / Q}{\Delta P / P}$. Quando $|E_p| > 1$, a demanda é elástica; quando $|E_p| < 1$, ela é inelástica. Dois resultados importantes sobre a elasticidade estão resumidos na tabela a seguir.

| Situação analisada | Resultado |
| --- | --- |
| Comparação entre horizontes de tempo | A demanda costuma ser mais elástica no longo prazo do que no curto prazo |
| Demanda inelástica e aumento de preço | Um aumento de preço aumenta a receita total |

A primeira linha da tabela mostra que a resposta da quantidade demandada a mudanças de preço não é imediata: com o passar do tempo, os consumidores conseguem se ajustar melhor, o que torna a demanda mais elástica no longo prazo do que no curto prazo. A segunda linha conecta a elasticidade à receita total, dada por $R = P \times Q$. Se a demanda é inelástica, a variação percentual da quantidade é menor do que a variação percentual do preço. Nesse caso, portanto, um aumento de preço aumenta a receita total, pois a queda na quantidade demandada não compensa o ganho obtido em cada unidade vendida. Esses dois resultados são complementares: o primeiro destaca a dimensão temporal da elasticidade, enquanto o segundo mostra sua consequência direta sobre a receita.

## Juros compostos

Nos juros simples, os juros de cada período incidem apenas sobre o capital inicial. Isso significa que, a cada período, o valor dos juros é calculado sempre sobre a mesma base, que é o capital aplicado no início da operação, e não sobre o montante acumulado. Essa característica diferencia os juros simples de outros regimes de capitalização, pois a base de cálculo permanece constante ao longo do tempo. O rendimento gerado em cada período é, portanto, sempre o mesmo, independentemente de quantos períodos já tenham se passado desde a aplicação inicial. Uma ferramenta útil para estimar o crescimento de um capital é a regra do 72. Pela regra do 72, o tempo para dobrar o capital é aproximadamente 72 dividido pela taxa percentual por período. Assim, se conhecemos a taxa de juros cobrada ou oferecida por período, podemos obter rapidamente uma estimativa de quantos períodos são necessários para que o valor aplicado inicialmente se torne o dobro. Essa regra é especialmente prática porque dispensa cálculos elaborados: basta realizar uma divisão simples entre o número 72 e a taxa percentual por período para obter uma boa aproximação do tempo de duplicação do capital.
