## Indução matemática

A indução matemática é um método de demonstração em que se prova primeiro um caso base e depois um passo indutivo. Uma variação importante desse método é a indução forte, que se diferencia da indução simples pela hipótese utilizada no passo indutivo. Na indução forte, supõe-se que a afirmação vale para todos os valores até $n$, e não apenas para o valor imediatamente anterior. Essa hipótese mais ampla torna o método especialmente útil quando o passo indutivo precisa combinar informações de vários casos anteriores. Um ponto essencial do método é o papel do caso base. Sem a base, um passo indutivo correto não prova nada, pois o passo indutivo apenas mostra que a verdade da afirmação se transmite de um caso para o seguinte, sem garantir que exista um primeiro caso verdadeiro de onde a transmissão parta. Assim, base e passo indutivo são componentes complementares e igualmente necessários. A tabela a seguir organiza esses aspectos do método.

| Aspecto | O que caracteriza | Papel na demonstração |
| --- | --- | --- |
| Indução forte | Supõe-se que a afirmação vale para todos os valores até $n$ | Fornece uma hipótese indutiva mais ampla para o passo indutivo |
| Caso base | Ponto de partida da demonstração | Sem ele, um passo indutivo correto não prova nada |
| Exemplo clássico | A soma dos $n$ primeiros números ímpares é $n^2$ | Ilustra uma afirmação demonstrável por indução |

Um exemplo típico de afirmação provada por indução é que a soma dos $n$ primeiros números ímpares é $n^2$, ou seja, $1 + 3 + 5 + \cdots + (2n-1) = n^2$. Nesse tipo de demonstração, o caso base verifica a afirmação para $n = 1$, e o passo indutivo, apoiado na hipótese, estende a validade aos valores seguintes. Compreender a diferença entre a indução simples e a forte, bem como a indispensabilidade da base, é fundamental para aplicar o método com rigor.

## Intervalo de confiança

O intervalo de confiança é uma ferramenta central da inferência estatística, e sua largura depende diretamente da quantidade de informação disponível na amostra. A relação entre a precisão do intervalo e o tamanho da amostra pode ser resumida na tabela a seguir.

| Aspecto | Resultado |
|---|---|
| Largura do intervalo | Para reduzir pela metade a largura do intervalo é preciso quadruplicar o tamanho da amostra. |
| Intervalo de 95% para a média (variância conhecida) | O intervalo é a média amostral mais ou menos $1{,}96 \cdot \sigma / \sqrt{n}$. |

Observe que a expressão $1{,}96 \cdot \sigma / \sqrt{n}$ é a margem de erro do intervalo de 95% quando a variância é conhecida, e é ela que determina a largura total, pois o intervalo se estende simetricamente para cima e para baixo a partir da média amostral nessa quantidade. Como a margem de erro é proporcional a $1/\sqrt{n}$, diminuir a margem pela metade exige multiplicar $n$ por um fator de quatro, o que explica por que reduzir a largura do intervalo pela metade requer quadruplicar o tamanho da amostra. Em resumo, ganhos de precisão são cada vez mais caros: cada redução pela metade da largura do intervalo de 95%, dado por $\bar{x} \pm 1{,}96 \cdot \sigma / \sqrt{n}$, custa quatro vezes mais dados.

## Indução matemática

A indução matemática é um método de demonstração muito útil quando queremos estabelecer uma afirmação válida para todos os números naturais. Um exemplo clássico do uso desse método é a desigualdade que relaciona potências de dois com os próprios naturais, como resumimos a seguir.

| Afirmação | Método | Conclusão |
| --- | --- | --- |
| $2^n > n$ | indução matemática | vale para todo $n$ natural |
| desigualdade | demonstração | $2^n$ é maior que $n$ para todo $n \in \mathbb{N}$ |

O que a tabela organiza é justamente o resultado que a indução permite provar: $2^n > n$ para todo número natural $n$. Em outras palavras, a indução fornece o caminho para demonstrar que $2$ elevado a $n$ é maior que $n$, qualquer que seja o natural $n$ considerado. Assim, a potência $2^n$ sempre supera o valor de $n$ no conjunto dos naturais.

## Leis de Newton

As leis de Newton constituem a base da mecânica clássica e descrevem a relação entre as forças que atuam sobre um corpo e o movimento que ele realiza. Antes de aplicá-las, é importante compreender em que condições elas são válidas e como alguns conceitos fundamentais se relacionam. Um ponto essencial é o referencial adotado para descrever o movimento. As leis de Newton valem em referenciais inerciais, ou seja, naqueles em que um corpo livre de forças permanece em repouso ou em movimento retilíneo uniforme. Em referenciais não inerciais, essas leis não podem ser aplicadas diretamente. Outro conceito fundamental é o peso. O peso de um corpo é sua massa vezes a aceleração da gravidade local, o que pode ser escrito como $P = m \cdot g$. Note que a massa é uma propriedade do corpo, enquanto o peso depende do valor de $g$ no local considerado, podendo variar de um ponto a outro. Essas ideias se conectam quando analisamos o movimento circular uniforme. Nesse tipo de movimento, embora a velocidade tenha módulo constante, sua direção muda continuamente, o que exige a ação de uma força resultante. Em um movimento circular uniforme, a força resultante aponta para o centro da trajetória, sendo responsável por manter o corpo descrevendo o círculo. Em resumo, os pontos-chave desta seção são:

- As leis de Newton valem em referenciais inerciais.
- O peso de um corpo é sua massa vezes a aceleração da gravidade local, ou seja, $P = m \cdot g$.
- Em um movimento circular uniforme, a força resultante aponta para o centro da trajetória.

Dominar esses três pontos é fundamental para resolver os problemas de dinâmica que serão propostos ao longo do curso.
