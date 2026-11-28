## Teste de hipóteses

O teste de hipóteses é uma ferramenta estatística em que se toma uma decisão sobre a hipótese nula a partir dos dados observados. É fundamental compreender o significado exato dessa decisão, como mostra a tabela a seguir.

| Decisão | Interpretação correta |
|---|---|
| Rejeitar a hipótese nula | Os dados fornecem evidência contra ela |
| Não rejeitar a hipótese nula | Não há evidência suficiente contra ela, mas isso não prova que ela é verdadeira |

A distinção entre as duas linhas da tabela é essencial para evitar interpretações equivocadas dos resultados. Quando o teste não rejeita a hipótese nula, o resultado indica apenas ausência de evidência contrária, e não confirmação da hipótese. Assim, não rejeitar a hipótese nula não prova que ela é verdadeira. Essa limitação decorre da própria lógica do procedimento, que está construído para controlar a evidência contra a hipótese nula, e não para estabelecê-la como verdadeira.

## Teste de hipóteses

O teste de hipóteses envolve a possibilidade de erros na decisão estatística. O erro do tipo I é rejeitar a hipótese nula quando ela é verdadeira. Esse erro é um dos conceitos centrais que o pesquisador precisa considerar ao interpretar os resultados do teste. A tabela a seguir organiza esses dois conceitos fundamentais.

| Conceito | Definição |
| --- | --- |
| Erro do tipo I | Rejeitar a hipótese nula quando ela é verdadeira |
| p-valor | Probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula |

O p-valor merece atenção especial, pois é frequentemente mal interpretado. Ele é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula. Em notação, se $T$ é a estatística de teste, o p-valor é $P(T \geq t_{obs} \mid H_0 \text{ verdadeira})$. A conexão entre os dois conceitos fica clara quando pensamos na decisão final do teste. Como o erro do tipo I é rejeitar a hipótese nula quando ela é verdadeira, e o p-valor é a probabilidade de observar um resultado tão ou mais extremo que o obtido, supondo verdadeira a hipótese nula, um p-valor pequeno indica que os dados observados seriam improváveis sob a hipótese nula. Assim, rejeitar $H_0$ com base em um p-valor pequeno é justamente a situação em que o erro do tipo I poderia ocorrer.

## Teste de hipóteses

O teste de hipóteses está sujeito a dois tipos de erro, e compreender como eles se relacionam é essencial para interpretar corretamente os resultados. O erro do tipo II é não rejeitar a hipótese nula quando ela é falsa, ou seja, deixar de detectar um efeito que realmente existe. A tabela a seguir resume os três pontos centrais desta seção.

| Aspecto | Enunciado |
|---|---|
| Erro do tipo II | Não rejeitar a hipótese nula quando ela é falsa. |
| Efeito de diminuir o nível de significância | Com a amostra fixa, diminuir o nível de significância aumenta a probabilidade de erro do tipo II. |
| Testes múltiplos | Fazer muitos testes ao mesmo nível de 5% aumenta a chance de pelo menos um falso positivo. |

A relação entre os dois primeiros pontos merece atenção. Quando reduzimos o nível de significância $\alpha$, tornamos mais exigente a rejeição da hipótese nula. Com a amostra fixa, essa exigência adicional tem um custo: aumenta a probabilidade de erro do tipo II, isto é, a chance de não rejeitar a hipótese nula justamente quando ela é falsa. Em outras palavras, com os mesmos dados, proteger mais contra o erro do tipo I abre mais espaço para o erro do tipo II. O terceiro ponto trata de uma situação diferente, mas igualmente relevante. Fazer muitos testes ao mesmo nível de 5% aumenta a chance de pelo menos um falso positivo. Isso ocorre porque cada teste carrega sua própria probabilidade de erro do tipo I, e a acumulação dessas chances ao longo de muitos testes eleva a probabilidade de que ao menos um deles sinalize um efeito inexistente. Assim, tanto a escolha do nível de significância quanto a quantidade de testes realizados devem ser consideradas com cuidado na prática estatística.

## Teste de hipóteses

O teste de hipóteses é um procedimento estatístico que permite tomar decisões sobre afirmações a respeito de parâmetros populacionais a partir de dados amostrais. Ao conduzir um teste, é fundamental compreender duas noções que caracterizam seu desempenho: o poder e o nível de significância. Os pontos essenciais são:

- O poder de um teste é a probabilidade de rejeitar a hipótese nula quando ela é falsa.
- O nível de significância é a probabilidade máxima de erro do tipo I que o teste admite.

O poder mede a capacidade do teste de detectar que a hipótese nula não é verdadeira, pois rejeitar $H_0$ quando ela é falsa é exatamente a decisão correta nessa situação. Quanto maior essa probabilidade, melhor o teste cumpre seu papel de identificar a condição alternativa. Já o nível de significância estabelece um limite para o erro do tipo I, que ocorre quando se rejeita a hipótese nula sendo ela verdadeira. Ao fixar esse valor, o pesquisador controla o risco máximo que está disposto a correr de cometer esse erro. Assim, poder e nível de significância se complementam na avaliação de um teste: um se refere à rejeição correta de $H_0$ falsa, e o outro ao controle do erro ao rejeitar $H_0$ verdadeira.
