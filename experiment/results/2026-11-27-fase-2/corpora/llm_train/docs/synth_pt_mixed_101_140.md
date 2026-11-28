## Polinômio de Taylor

O polinômio de Taylor de grau $n$ de uma função em torno do ponto $a$ serve como uma aproximação local muito boa dessa função. A qualidade dessa aproximação pode ser resumida na comparação entre o erro cometido e a distância do ponto $a$.

| Aspecto | O que ocorre perto do ponto $a$ |
|---|---|
| Erro do polinômio de grau $n$ | É muito menor que $|x - a|^n$ |
| Comportamento quando $x$ se aproxima de $a$ | O erro se torna desprezível em comparação com $|x - a|^n$ |

Em outras palavras, para $x$ próximo de $a$, o erro do polinômio de Taylor de grau $n$ é muito menor que $|x - a|^n$. Essa comparação mostra que, quanto mais próximo $x$ estiver de $a$, mais precisa se torna a aproximação fornecida pelo polinômio.

## Integral definida

A integral definida permite extrair informações importantes sobre uma função $f$ em um intervalo $[a, b]$. Duas dessas informações são o valor médio da função e o comportamento da integral diante de combinações lineares de funções. O quadro a seguir organiza essas duas ideias.

| Conceito | Enunciado |
| --- | --- |
| Valor médio | O valor médio de $f$ em $[a, b]$ é dado por $\dfrac{1}{b-a}\int_a^b f(x)\,dx$, ou seja, a integral de $f$ nesse intervalo dividida por $b - a$. |
| Linearidade | A integral definida é linear: $\int_a^b \bigl(a f(x) + b g(x)\bigr)\,dx = a\int_a^b f(x)\,dx + b\int_a^b g(x)\,dx$. |

Observe que o valor médio descreve de maneira resumida o comportamento de $f$ no intervalo, pois condensa toda a informação da integral em um único número, obtido pela divisão por $b - a$. Já a linearidade mostra como a integral se comporta quando trabalhamos com uma combinação do tipo $af + bg$, em que a integral resultante é $a$ vezes a integral de $f$ mais $b$ vezes a integral de $g$.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta fundamental da inferência estatística, pois fornece uma faixa de valores plausíveis para um parâmetro desconhecido.

- O intervalo é construído a partir de um nível de confiança, que expressa o grau de certeza desejado no procedimento.
- Aumentar o nível de confiança, mantido o tamanho da amostra, alarga o intervalo.
- Esse alargamento ocorre porque maior confiança exige uma margem de erro maior em torno da estimativa pontual.

Assim, existe uma relação direta entre o nível de confiança escolhido e a largura do intervalo resultante. Quando o pesquisador deseja mais certeza de que o parâmetro está contido na faixa, o preço a pagar é um intervalo menos preciso, ou seja, mais largo. Por outro lado, mantendo o mesmo tamanho de amostra, não é possível aumentar a confiança sem sacrificar a precisão da estimativa. Essa troca entre confiança e precisão deve sempre ser considerada na interpretação dos resultados.

## Polinômio de Taylor

O polinômio de Taylor é uma ferramenta fundamental para aproximar funções por polinômios. Dada uma função $f$ e um ponto $a$, constrói-se um polinômio de grau $n$ em torno de $a$ que serve como aproximação local de $f$. Os pontos essenciais deste conceito são:

- O polinômio de Taylor de grau $n$ de $f$ em torno de $a$ tem o mesmo valor que $f$ no ponto $a$, ou seja, coincide com a função nesse ponto.
- Além disso, suas derivadas até a ordem $n$ também coincidem com as derivadas de $f$ no ponto $a$.
- Quando o ponto central é $a = 0$, o polinômio de Taylor recebe o nome especial de polinômio de Maclaurin.

Essa coincidência de valor e derivadas em $a$ é justamente o que caracteriza o polinômio de Taylor: ele é o polinômio de grau $n$ que melhor "cola" na função nas vizinhanças do ponto $a$, no sentido de compartilhar seu comportamento local até a ordem $n$. O caso de Maclaurin, com $a = 0$, é particularmente importante por ser o caso central em torno da origem, muito usado em desenvolvimentos em série e em cálculos aproximados.
