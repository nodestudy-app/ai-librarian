## Indução matemática

A indução matemática é um método de demonstração muito útil quando queremos estabelecer uma afirmação válida para todos os números naturais. Um exemplo clássico do uso desse método é a desigualdade que relaciona potências de dois com os próprios naturais, como resumimos a seguir.

| Afirmação | Método | Conclusão |
| --- | --- | --- |
| $2^n > n$ | indução matemática | vale para todo $n$ natural |
| desigualdade | demonstração | $2^n$ é maior que $n$ para todo $n \in \mathbb{N}$ |

O que a tabela organiza é justamente o resultado que a indução permite provar: $2^n > n$ para todo número natural $n$. Em outras palavras, a indução fornece o caminho para demonstrar que $2$ elevado a $n$ é maior que $n$, qualquer que seja o natural $n$ considerado. Assim, a potência $2^n$ sempre supera o valor de $n$ no conjunto dos naturais.

## Séries numéricas

As séries numéricas são objetos centrais no estudo de sequências infinitas de somas, e um dos instrumentos mais úteis para decidir sobre sua convergência é o teste da razão. Esse teste compara termos consecutivos da série por meio do limite da razão entre eles, isto é, o limite de $|a_{n+1}/a_n|$ quando $n$ tende ao infinito.

- O teste da razão garante convergência quando o limite de $|a_{n+1}/a_n|$ é menor que $1$.
- Quando esse limite é menor que $1$, os termos da série decrescem geometricamente em módulo, o que assegura a convergência.

Esse critério é especialmente prático porque envolve apenas o comportamento de termos vizinhos, dispensando comparações com outras séries conhecidas. Ele fornece, portanto, uma garantia direta de convergência a partir de um único limite calculado. É importante, porém, distinguir entre convergência simples e convergência absoluta. Um exemplo clássico dessa distinção é a série harmônica alternada, cujos termos alternam de sinal enquanto decrescem em módulo. A série harmônica alternada converge, embora não convirja absolutamente. Isso mostra que a convergência de uma série pode ocorrer mesmo quando a série dos módulos dos termos não converge, e o teste da razão, quando aplicável, ajuda a identificar situações em que a convergência de fato se verifica.

## Indução matemática

A indução matemática é uma técnica de demonstração muito utilizada para provar afirmações sobre os números naturais. Na forma mais comum, chamada de indução simples, verifica-se o caso base e, em seguida, mostra-se que, se a afirmação vale para um certo $n$, então ela também vale para $n+1$. Os pontos essenciais desta seção são os seguintes:

- Na indução forte, supõe-se que a afirmação vale para todos os valores até $n$, e não apenas para o valor $n$ isoladamente.
- O princípio da boa ordenação diz que todo conjunto não vazio de inteiros positivos tem um menor elemento.

A diferença central da indução forte está na hipótese de indução: em vez de assumir apenas que a propriedade vale para $n$, assumimos que ela vale para todos os valores até $n$, o que oferece mais material para trabalhar na demonstração do passo seguinte. Essa hipótese mais ampla é especialmente útil quando o passo indutivo precisa recorrer a casos anteriores variados. Já o princípio da boa ordenação estabelece que todo conjunto não vazio de inteiros positivos tem um menor elemento. Esse princípio está intimamente relacionado à indução, pois ambos expressam propriedades fundamentais da estrutura dos números naturais e podem ser usados de forma equivalente em demonstrações.

## Séries numéricas

As séries numéricas são um dos temas centrais do estudo do cálculo, e dois exemplos clássicos ilustram de forma notável como o comportamento de uma série pode ser contraintuitivo.

- A série harmônica, dada pela soma dos termos $1/n$ para $n$ variando de 1 em diante, diverge, ou seja, sua soma parcial cresce sem limite.
- Já a série cujos termos são $1/n^2$ converge, e sua soma vale exatamente $\pi^2/6$.

O contraste entre esses dois resultados é instrutivo. Embora os termos $1/n$ tendam a zero, isso não basta para garantir a convergência: a série harmônica diverge justamente porque seus termos não decrescem rápido o suficiente. Ao elevar o denominador ao quadrado, os termos $1/n^2$ tornam-se suficientemente pequenos, e a série passa a convergir. O valor da soma da série de $1/n^2$ é particularmente notável, pois envolve o número $\pi$, que não aparece de forma óbvia em uma soma de frações racionais. Esse resultado mostra que a soma de uma série convergente pode ser um número irracional e transcendente, ligando o estudo das séries a outras áreas da matemática. Em resumo, a comparação entre $\sum 1/n$ e $\sum 1/n^2$ ensina que a convergência depende da velocidade com que os termos decrescem, e não apenas do fato de eles tenderem a zero.
