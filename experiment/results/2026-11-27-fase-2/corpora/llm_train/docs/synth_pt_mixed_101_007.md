## Indução matemática

A indução matemática é um método de demonstração que se aplica a proposições que dependem de um número natural $n$. A ideia central é mostrar que a proposição vale para todos os valores de $n$ a partir de um ponto inicial. Uma prova por indução é composta de duas etapas complementares. Na primeira etapa, chamada de base da indução, verifica-se diretamente que a proposição é verdadeira para o menor valor possível de $n$, que em geral é $n = 1$. Na segunda etapa, chamada de passo de indução, assume-se que a proposição vale para um certo $n$ e demonstra-se que, sob essa hipótese, ela também vale para $n + 1$. Quando a base e o passo estão estabelecidos, a validade da proposição para $n = 1$ se propaga, pelo passo, para $n = 2$, depois para $n = 3$, e assim sucessivamente, cobrindo todos os naturais.

## Indução matemática

A indução matemática é um método de demonstração muito útil para estabelecer fórmulas que valem para todo inteiro positivo $n$. Um exemplo clássico é a fórmula para a soma dos $n$ primeiros inteiros positivos, que apresentamos a seguir.

| Enunciado | Fórmula |
|---|---|
| Soma dos $n$ primeiros inteiros positivos | $1 + 2 + \cdots + n = n(n + 1)/2$ |
| Forma compacta da soma | $\sum_{k=1}^{n} k = n(n + 1)/2$ |

A fórmula afirma que, ao somarmos todos os inteiros de $1$ até $n$, o resultado é $n(n + 1)/2$. Essa expressão é o ponto de partida natural para uma demonstração por indução, pois podemos verificar o caso inicial $n = 1$ e depois mostrar que, se a fórmula vale para $n$, ela também vale para $n + 1$. Assim, a validade da fórmula $n(n + 1)/2$ fica garantida para todos os inteiros positivos.

## Indução matemática

A indução matemática é um método de demonstração usado para provar que uma afirmação vale para todos os inteiros positivos, ou a partir de certo inteiro em diante. A estrutura da demonstração tem duas partes principais, que devem ser compreendidas em conjunto:

- A base da indução, em que se verifica diretamente que a afirmação vale para o primeiro valor de $n$ considerado, tipicamente $n = 1$.
- O passo indutivo, em que se supõe que a afirmação vale para $n$ e se mostra que, sob essa suposição, ela também vale para $n + 1$.

No passo indutivo, supõe-se que a afirmação vale para $n$, e essa suposição recebe o nome de hipótese de indução. É a partir dela que se trabalha para estabelecer o caso seguinte, $n + 1$. Em outras palavras, o passo indutivo não precisa provar a afirmação do nada: ele apenas precisa mostrar que a verdade do caso $n$ implica a verdade do caso $n + 1$. Um ponto merece atenção especial: sem a base, um passo indutivo correto não prova nada. Por mais bem construído que seja o argumento que leva de $n$ a $n + 1$, ele apenas estabelece uma implicação condicional. Se nenhum caso inicial for verificado, não há ponto de partida a partir do qual a cadeia de implicações possa começar a valer, e a demonstração fica incompleta. O fundamento que garante a validade do método é o princípio da boa ordenação, que diz que todo conjunto não vazio de inteiros positivos tem um menor elemento. É esse princípio que assegura que, tendo a base verificada e o passo indutivo correto, a afirmação vale para todos os inteiros positivos a partir da base.

## Indução matemática

A indução matemática é um método de demonstração muito utilizado para provar afirmações sobre os números naturais. A ideia central é mostrar que uma propriedade vale para o primeiro valor de $n$ e, em seguida, demonstrar que, se ela vale para um valor, então também vale para o seguinte. Com esse método, é possível provar que $2^n > n$ para todo $n$ natural, ou seja, que a potência de base $2$ sempre supera o próprio expoente. Existem variações desse método, e uma das mais importantes é a indução forte, também chamada de indução completa. Na indução forte, supõe-se que a afirmação vale para todos os valores até $n$, e não apenas para o valor imediatamente anterior. Essa hipótese mais ampla torna o argumento mais flexível, pois permite usar qualquer caso anterior já estabelecido para concluir o caso seguinte. Assim, tanto na forma simples quanto na forma forte, o método de indução se apoia na passagem de casos conhecidos para casos novos. É justamente com esse recurso que se demonstra, de maneira rigorosa, que $2^n > n$ para todo número natural $n$.
