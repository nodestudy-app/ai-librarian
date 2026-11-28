## Indução matemática

A indução matemática exige que a prova comece pela base, ou seja, pela verificação do primeiro caso. Por exemplo, para provar uma propriedade $P(n)$ para todo $n \geq 1$, devemos primeiro confirmar que

$$P(1) \text{ é verdadeira}.$$

Só então o passo indutivo assume $P(k)$ e deduz $P(k+1)$, encadeando os casos um a um. O ponto central é o seguinte: sem a base, um passo indutivo correto não prova nada. O passo indutivo apenas mostra que a verdade se transmite de um caso para o seguinte, mas, sem um ponto de partida verificado, essa transmissão não tem de onde começar. Assim, mesmo que a implicação

$$P(k) \Rightarrow P(k+1)$$

esteja perfeitamente demonstrada, ela permanece vazia enquanto nenhuma base for estabelecida. A base é o que dá conteúdo ao encadeamento lógico e torna a indução completa.

## Indução matemática

A indução matemática é um método de demonstração que permite provar que uma afirmação vale para todos os números naturais. Na forma mais comum, verifica-se primeiro o caso base e, em seguida, mostra-se que, se a afirmação vale para um certo valor de $n$, então ela também vale para $n + 1$. Existe, porém, uma variante importante desse método, chamada indução forte. Na indução forte, supõe-se que a afirmação vale para todos os valores até $n$, e não apenas para o valor imediatamente anterior. Essa hipótese mais ampla torna o método útil em situações em que o passo indutivo depende de mais de um caso anterior. Um exemplo clássico de resultado que se demonstra por indução é a fórmula para a soma dos primeiros inteiros positivos. A soma dos $n$ primeiros inteiros positivos é $n(n + 1)/2$. Essa fórmula pode ser verificada para $n = 1$ e, em seguida, provada para todos os demais valores por meio do princípio da indução, seja na forma simples, seja na forma forte.

## Indução matemática

A indução matemática é um método de demonstração muito utilizado para provar afirmações sobre os números naturais. A ideia central é mostrar que uma propriedade vale para todos os naturais a partir de um número reduzido de verificações bem escolhidas.

- Uma prova por indução mostra a base, em geral $n = 1$, e o passo de $n$ para $n + 1$.
- Na base, verifica-se diretamente que a afirmação é verdadeira para o primeiro valor de $n$, que costuma ser $n = 1$.
- No passo, supõe-se que a afirmação vale para um certo $n$ e demonstra-se que, sob essa hipótese, ela também vale para $n + 1$.

Completados esses dois momentos, a afirmação fica estabelecida para todos os naturais a partir da base, pois cada caso se apoia no anterior por meio do passo.

## Indução matemática

A indução matemática é uma técnica de demonstração que aplicaremos a seguir para provar que a soma dos $n$ primeiros números ímpares é $n^2$. Primeiro, verificamos o caso base: para $n = 1$, a soma é $1$, e $1^2 = 1$, o que confirma a afirmação. No passo indutivo, supõe-se que a afirmação vale para $n$, a chamada hipótese de indução. Assim, admitimos que

$$1 + 3 + 5 + \cdots + (2n - 1) = n^2.$$

Devemos então mostrar que a afirmação vale para $n + 1$. Usando a hipótese de indução, escrevemos

$$1 + 3 + 5 + \cdots + (2n - 1) + (2n + 1) = n^2 + (2n + 1) = (n + 1)^2.$$

O resultado é exatamente a afirmação com $n$ substituído por $n + 1$, pois a soma dos $n + 1$ primeiros números ímpares é $(n + 1)^2$. Como o caso base vale e o passo indutivo está estabelecido, concluímos, pelo princípio da indução matemática, que a soma dos $n$ primeiros números ímpares é $n^2$ para todo $n$ natural positivo.
