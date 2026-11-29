## Valor presente líquido

O valor presente líquido é uma ferramenta central para avaliar investimentos, pois compara o valor do dinheiro no tempo. Para calcular o valor presente de um fluxo futuro, aplica-se a fórmula $VP = \frac{FV}{(1+i)^n}$, em que $FV$ é o valor futuro, $i$ é a taxa de desconto e $n$ é o número de períodos. Um aspecto fundamental dessa relação é que aumentar a taxa de desconto reduz o valor presente de fluxos futuros positivos. Isso ocorre porque a taxa aparece no denominador da expressão: quanto maior for $i$, maior será o fator $(1+i)^n$ e, consequentemente, menor será o resultado da divisão. Esse efeito é especialmente relevante em horizontes longos, já que a taxa é elevada à potência $n$, ampliando seu impacto sobre o valor presente. Assim, a escolha da taxa de desconto influencia diretamente a avaliação de qualquer fluxo de caixa futuro.

## Distribuição normal

A distribuição normal é o modelo mais importante da estatística, e compreendê-la exige atenção a três ideias centrais que se conectam entre si.

- A normal é completamente determinada por dois parâmetros: a média $\mu$ e a variância $\sigma^2$.
- A normal padrão é o caso especial com média zero e variância um.
- Na normal, cerca de 95% da probabilidade fica a menos de 1,96 desvio padrão da média.

Comecemos pelos parâmetros. Uma normal fica determinada por dois parâmetros, a média e a variância, escritos como $\mu$ e $\sigma^2$. Isso significa que, conhecendo esses dois valores, conhecemos inteiramente a distribuição: a média localiza o centro da curva, enquanto a variância controla a sua dispersão. Não há nenhum outro parâmetro a fixar, o que torna o modelo surpreendentemente simples de descrever. Entre todas as normais, uma delas merece destaque. A normal padrão tem média zero e variância um, ou seja, $\mu = 0$ e $\sigma^2 = 1$. Ela serve como referência para o estudo das demais, pois qualquer normal pode ser relacionada a ela por meio da padronização, em que um valor $x$ é convertido em $z = (x - \mu)/\sigma$. A terceira ideia quantifica a concentração da probabilidade. Na normal, cerca de 95% da probabilidade fica a menos de 1,96 desvio padrão da média, isto é, no intervalo de $\mu - 1{,}96\,\sigma$ a $\mu + 1{,}96\,\sigma$. Note como esse enunciado envolve exatamente os dois parâmetros vistos antes: a média dá o centro do intervalo e o desvio padrão, que é a raiz quadrada da variância, dá a sua extensão. Assim, os três fatos se complementam na caracterização do modelo.

## Valor presente líquido

O valor presente líquido (VPL) é um dos critérios mais utilizados na avaliação de projetos de investimento, pois considera todos os fluxos de caixa ao longo da vida do projeto, descontados a uma taxa adequada. Ele é obtido somando-se o investimento inicial, com sinal negativo, aos fluxos de caixa futuros trazidos a valor presente, conforme a expressão $VPL = -C_0 + \sum_{t=1}^{n} \frac{FC_t}{(1+i)^t}$.

- O VPL mede o ganho líquido do projeto em valores da data zero.
- Um projeto é aceitável quando o VPL é maior ou igual a zero.
- Entre projetos mutuamente excludentes, prefere-se o de maior VPL.

É importante contrastar o VPL com o critério do payback. O payback ignora os fluxos que ocorrem depois da recuperação do investimento, o que pode levar à rejeição de projetos rentáveis no longo prazo. O VPL, por sua vez, incorpora todos os fluxos, oferecendo uma visão completa da capacidade do projeto de gerar valor.

## Probabilidade condicional

A probabilidade condicional é essencial para interpretar corretamente resultados de testes, especialmente em situações de diagnóstico médico. Quando a doença é rara, até um teste com alta sensibilidade e especificidade pode ter a maioria dos positivos falsos. Isso acontece porque a probabilidade de a doença ocorrer na população é muito pequena, e o número de falsos positivos pode superar o de verdadeiros positivos.

| Situação | Consequência |
|---|---|
| Doença rara, teste com alta sensibilidade e especificidade | A maioria dos positivos pode ser falsa |
| Confusão entre $P(A\mid B)$ e $P(B\mid A)$ | Falácia do promotor |

Em geral, $P(A\mid B)$ é diferente de $P(B\mid A)$, e confundir as duas é a falácia do promotor. Essa falácia recebe esse nome porque ocorre em contextos judiciais, quando se interpreta uma probabilidade condicional no sentido errado. Assim, tanto no diagnóstico de doenças raras quanto na leitura de probabilidades condicionais, a ordem do condicionamento importa e deve ser respeitada com cuidado.
