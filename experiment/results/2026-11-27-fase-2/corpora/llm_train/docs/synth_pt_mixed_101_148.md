## Determinante

O determinante é uma função que associa a cada matriz quadrada um único número real, e seu estudo se apoia em algumas propriedades fundamentais que simplificam bastante os cálculos. A primeira delas diz respeito às matrizes triangulares, isto é, aquelas em que todos os elementos acima ou abaixo da diagonal principal são nulos. Nesse caso, o determinante é simplesmente o produto dos elementos da diagonal, de modo que, para uma matriz triangular $A$, vale $\det(A) = a_{11} \cdot a_{22} \cdots a_{nn}$. Essa observação é muito útil porque, ao resolver um sistema ou calcular um determinante, é comum transformar uma matriz qualquer em uma matriz equivalente por meio de operações elementares. Entre essas operações, uma das mais importantes é a troca de duas linhas. Quando trocamos duas linhas de uma matriz, o sinal do determinante é invertido: se o determinante original era $\det(A)$, após a troca ele passa a ser $-\det(A)$. Outra propriedade central envolve a multiplicação de matrizes. Se $A$ e $B$ são matrizes quadradas de mesma ordem, então o determinante do produto é igual ao produto dos determinantes, ou seja, $\det(AB) = \det(A) \cdot \det(B)$. Essas três propriedades se combinam de maneira natural. Por exemplo, ao reduzir uma matriz à forma triangular por trocas de linhas, basta contar quantas trocas foram feitas, calcular o produto da diagonal e ajustar o sinal conforme o número de trocas realizadas. Da mesma forma, a propriedade do produto permite fatorar determinantes de matrizes que se decompõem em fatores mais simples, evitando cálculos longos e trabalhosos.

## Estequiometria

A estequiometria é a parte da química que permite relacionar as quantidades de substâncias que participam de uma reação. Para fazer essas relações, é fundamental conhecer o conceito de mol e as grandezas que descrevem a quantidade de matéria. Os pontos essenciais deste estudo são:

- A massa molar de uma substância é a massa de um mol dela, em gramas por mol.
- Nas condições normais de temperatura e pressão, um mol de gás ideal ocupa cerca de 22,4 litros.

A massa molar, expressa em $g/mol$, é a grandeza que conecta a massa medida em balança com a quantidade de matéria em mols. Assim, conhecendo a massa molar $M$ de uma substância, podemos calcular o número de mols $n$ contido em uma massa $m$ por meio de $n = m/M$. Já para as substâncias no estado gasoso, o volume ocupado também pode ser relacionado com a quantidade de matéria. Nas condições normais de temperatura e pressão, um mol de gás ideal ocupa cerca de 22,4 litros, o que permite converter entre volume e número de mols usando a relação $n = V/22{,}4$, com $V$ em litros. Com essas duas ferramentas, massa molar e volume molar de gases, é possível acompanhar as transformações químicas quantitativamente, prevendo quanto de cada substância é consumido ou produzido.

## Política monetária

A política monetária utiliza diversos instrumentos para controlar a liquidez da economia, e dois aspectos merecem destaque: o efeito do depósito compulsório sobre o multiplicador monetário e o caráter defasado dos efeitos da política sobre a inflação.

| Instrumento ou efeito | Consequência |
|---|---|
| Aumento do depósito compulsório | Reduz o multiplicador monetário |
| Efeito da política monetária sobre a inflação | Ocorre com defasagens de vários meses |

Quando o banco central aumenta o depósito compulsório, uma parcela maior dos depósitos fica retida como reservas, o que reduz o multiplicador monetário $m = \frac{1}{c + r}$, em que $r$ representa o coeficiente de reservas. Com um multiplicador menor, a mesma base monetária gera menos meios de pagamento, restringindo a liquidez do sistema. Por outro lado, os efeitos da política monetária não são imediatos: a inflação responde às decisões de política com defasagens de vários meses. Isso significa que o banco central precisa agir de forma antecipada, pois os resultados das medidas atuais só se manifestarão no futuro. Em conjunto, esses dois pontos mostram que a política monetária opera por meio de canais quantitativos, como o multiplicador, e que sua eficácia depende do reconhecimento dos atrasos com que a inflação reage.

## Determinante

O determinante é um número associado a uma matriz quadrada, e no caso de matrizes $2 \times 2$ ele possui uma expressão simples e muito útil.

- Para uma matriz $2 \times 2$ com linhas $(a, b)$ e $(c, d)$, o determinante é dado por $ad - bc$.
- Em módulo, o determinante de uma matriz $2 \times 2$ é a área do paralelogramo gerado por suas colunas.

A primeira afirmação fornece a forma de calcular o determinante: basta multiplicar os elementos da diagonal principal e subtrair o produto dos elementos da diagonal secundária, obtendo $ad - bc$. A segunda afirmação dá uma interpretação geométrica desse número. Se tomarmos as duas colunas da matriz como vetores, eles geram um paralelogramo, e o valor absoluto do determinante mede exatamente a área desse paralelogramo. Essas duas ideias se conectam de maneira natural: a fórmula algébrica $ad - bc$ não é apenas um cálculo formal, mas codifica uma quantidade geométrica concreta. Assim, sempre que encontrarmos um determinante de matriz $2 \times 2$, podemos pensá-lo tanto como o número $ad - bc$ quanto, em módulo, como a área do paralelogramo formado pelas colunas da matriz.
