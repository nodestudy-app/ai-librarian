## Teste de hipóteses

O teste de hipóteses é uma ferramenta de decisão estatística, mas é fundamental compreender o que a decisão tomada realmente significa. A seguir, resumimos o ponto central que deve ficar claro sobre a conclusão de um teste.

| Situação | Interpretação correta |
|---|---|
| Rejeitar $H_0$ | A amostra forneceu evidência contra a hipótese nula |
| Não rejeitar $H_0$ | Não houve evidência suficiente contra a hipótese nula, o que não prova que ela é verdadeira |

Note que a linha final da tabela contém a mensagem essencial: não rejeitar a hipótese nula não prova que ela é verdadeira. Isso ocorre porque a ausência de evidência contra $H_0$ apenas indica que os dados observados são compatíveis com ela, e não que ela seja a afirmação correta sobre a população. Portanto, ao comunicar resultados de um teste, evite afirmar que a hipótese nula foi aceita ou demonstrada como verdadeira.

## Teste de hipóteses

Para compreender o nível de significância, partimos do erro do tipo I, que ocorre quando rejeitamos a hipótese nula sendo ela verdadeira. Todo teste de hipóteses está sujeito a esse risco, e precisamos de uma forma de controlá-lo. A probabilidade de cometer esse erro é dada por

$$\alpha = P(\text{rejeitar } H_0 \mid H_0 \text{ é verdadeira}).$$

O nível de significância é justamente a probabilidade máxima de erro do tipo I que o teste admite. Assim, ao fixar um valor para $\alpha$, o pesquisador estabelece o limite tolerável para esse risco antes de realizar o teste. Valores usuais são $0{,}05$ e $0{,}01$, o que significa que o procedimento admite, no máximo, essa probabilidade de rejeitar $H_0$ incorretamente. Dessa forma, o nível de significância funciona como o parâmetro que delimita a região de rejeição do teste, garantindo que a chance de erro do tipo I não ultrapasse o valor escolhido.

## Teste de hipóteses

O teste de hipóteses está sujeito a dois tipos de erro. O erro do tipo II consiste em não rejeitar a hipótese nula quando ela é falsa. Esse erro é complementar ao erro do tipo I, que ocorre quando rejeitamos a hipótese nula verdadeira. Enquanto o erro do tipo I está diretamente controlado pelo nível de significância escolhido, o erro do tipo II exige atenção em situações em que a hipótese nula é de fato falsa, mas os dados não fornecem evidência suficiente para rejeitá-la. Um cuidado importante surge quando realizamos múltiplos testes de hipóteses. Fazer muitos testes ao mesmo nível de 5% aumenta a chance de pelo menos um falso positivo, ou seja, de rejeitar incorretamente pelo menos uma hipótese nula verdadeira. Isso acontece porque, a cada teste adicional, acumula-se uma nova oportunidade de cometer um erro do tipo I, de modo que a probabilidade de pelo menos um deles ocorrer cresce com o número de testes realizados. Portanto, ao interpretar resultados de testes de hipóteses, é essencial considerar tanto o risco de não rejeitar uma hipótese nula falsa quanto o risco acumulado de falsos positivos quando muitos testes são conduzidos simultaneamente ao mesmo nível de significância.

## Teste de hipóteses

O teste de hipóteses é um procedimento estatístico que permite avaliar afirmações sobre uma população a partir de dados amostrais. Nele, formulam-se duas hipóteses concorrentes: a hipótese nula, que representa a situação de ausência de efeito, e a hipótese alternativa, que representa o que se pretende demonstrar. A ferramenta central para a tomada de decisão é o p-valor. O p-valor é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula. Assim, ele quantifica o quanto os dados observados são compatíveis com a hipótese nula. Um p-valor pequeno indica que o resultado observado seria improvável caso a hipótese nula fosse verdadeira, o que fornece evidência contra ela. Um p-valor grande, por outro lado, indica que os dados são razoavelmente compatíveis com a hipótese nula, não oferecendo evidência suficiente para rejeitá-la.
