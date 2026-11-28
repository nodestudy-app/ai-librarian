## Indução matemática

A indução matemática é um método de demonstração muito útil para estabelecer fórmulas envolvendo somas de inteiros positivos. Duas fórmulas clássicas que podem ser organizadas lado a lado são apresentadas na tabela a seguir.

| Afirmação | Fórmula |
|---|---|
| Soma dos $n$ primeiros inteiros positivos | $\frac{n(n+1)}{2}$ |
| Soma dos $n$ primeiros números ímpares | $n^2$ |

A primeira fórmula diz que, ao somarmos $1 + 2 + 3 + \cdots + n$, o resultado é $\frac{n(n+1)}{2}$. Já a segunda fórmula diz que a soma $1 + 3 + 5 + \cdots + (2n-1)$ vale exatamente $n^2$. Essas duas identidades estão conectadas, pois ambas descrevem somas de sequências de inteiros positivos e produzem expressões fechadas em função de $n$. A indução matemática permite verificar cada uma delas de maneira sistemática: prova-se o caso inicial e, em seguida, mostra-se que a validade para um certo $n$ implica a validade para o próximo. Assim, a soma dos $n$ primeiros inteiros positivos e a soma dos $n$ primeiros números ímpares ficam completamente justificadas para todo $n$ positivo.

## Indução matemática

A indução matemática possui uma variante conhecida como indução forte, que se distingue pela hipótese adotada no passo indutivo. Nela, supõe-se que a afirmação vale para todos os valores até $n$, e não apenas para o valor $n$ isoladamente. Essa hipótese mais ampla pode ser resumida na tabela a seguir.

| Tipo de indução | Hipótese do passo indutivo |
| --- | --- |
| Indução forte | Supõe-se que a afirmação vale para todos os valores até $n$ |
| Consequência da hipótese forte | Dispensa-se restringir a suposição a um único valor anterior |

A tabela deixa claro que, na indução forte, a suposição cobre todo o intervalo de valores anteriores a $n$, o que caracteriza essa variante do método. Independentemente da variante utilizada, a base da indução é indispensável. Sem a base, um passo indutivo correto não prova nada, pois o argumento indutivo apenas mostra que a validade da afirmação em certos valores implica sua validade em valores seguintes. Assim, mesmo que o passo indutivo esteja correto, ele permanece vazio se não houver um ponto de partida estabelecido pela base. A base e o passo indutivo funcionam, portanto, de modo complementar: a hipótese forte do passo indutivo só tem conteúdo quando a base garante o início do processo.

## Indução matemática

A indução matemática é um método de demonstração em que uma prova por indução mostra a base, em geral $n = 1$, e o passo de $n$ para $n + 1$. Isso significa que primeiro verificamos a propriedade para o caso inicial e, em seguida, mostramos que, se ela vale para um inteiro $n$, então vale também para $n + 1$. O quadro a seguir organiza esses dois elementos centrais do método.

| Elemento da prova | O que consiste | Papel no argumento |
| --- | --- | --- |
| Base | Mostrar a propriedade para $n = 1$, em geral | Ponto de partida da indução |
| Passo | Deduzir a propriedade para $n + 1$ a partir de $n$ | Garante a propagação do resultado |

A justificativa lógica desse método está ligada à ordem dos inteiros positivos. O princípio da boa ordenação diz que todo conjunto não vazio de inteiros positivos tem um menor elemento. Assim, a base e o passo, juntos, permitem concluir que a propriedade vale para todos os inteiros positivos, e a boa ordenação fornece o fundamento sobre o qual essa conclusão se apoia.

## Indução matemática

A indução matemática é uma técnica de demonstração em que se prova uma afirmação para todos os números naturais em dois momentos complementares. O primeiro momento é a base, e o segundo é o passo indutivo, que garante a transição de um caso para o seguinte. No passo indutivo, supõe-se que a afirmação vale para $n$, e essa suposição recebe o nome de hipótese de indução. A partir dela, mostra-se que a afirmação também vale para o número seguinte, fechando o argumento. A estrutura do método pode ser resumida na tabela a seguir.

| Etapa | O que se faz | Papel no argumento |
| --- | --- | --- |
| Base | Verifica-se a afirmação para o primeiro natural | Ponto de partida da demonstração |
| Passo indutivo | Supõe-se que a afirmação vale para $n$, a hipótese de indução, e prova-se para o caso seguinte | Garante a propagação da afirmação |

Um exemplo clássico do uso dessa técnica é a desigualdade $2^n > n$, que a indução permite provar para todo $n$ natural. Nesse caso, a hipótese de indução assume que $2^n > n$ vale para um certo $n$, e o passo indutivo usa essa suposição para estabelecer o resultado no caso seguinte, mostrando assim que a desigualdade $2^n > n$ é válida para todo $n$ natural.
