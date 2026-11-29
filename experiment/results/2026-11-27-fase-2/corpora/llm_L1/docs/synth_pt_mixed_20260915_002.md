## Teorema central do limite

O teorema central do limite afirma que, sob condições adequadas, a média de muitas variáveis aleatórias independentes e identicamente distribuídas se aproxima de uma distribuição normal quando o número de variáveis cresce. Uma das condições usuais é que as variáveis tenham variância finita. Para ver por que isso importa, considere a média amostral $\bar{X}_n$ e sua variância:

$$\operatorname{Var}(\bar{X}_n) = \frac{\operatorname{Var}(X)}{n}.$$

Se $\operatorname{Var}(X)$ é infinita, essa expressão não faz sentido e o argumento que leva à normal se desfaz. É exatamente o que ocorre com a distribuição de Cauchy: ela não tem variância finita e por isso não obedece ao teorema central do limite. De fato, a média de variáveis de Cauchy independentes continua tendo distribuição de Cauchy, e não se aproxima de uma normal.

## Genética mendeliana

A genética mendeliana descreve como os caracteres hereditários são transmitidos dos pais para os filhos por meio dos gametas. Para compreender esse processo, é fundamental conhecer as proporções que surgem nos cruzamentos entre indivíduos heterozigotos. Os pontos essenciais são os seguintes:

- No cruzamento de dois heterozigotos $Aa$, a proporção fenotípica esperada é 3 dominantes para 1 recessivo.
- No cruzamento de dois heterozigotos $Aa$, a proporção genotípica esperada é 1 $AA$, 2 $Aa$ e 1 $aa$.
- Genes ligados no mesmo cromossomo tendem a ir juntos para os gametas e não se distribuem independentemente, como prevê a segunda lei de Mendel.

Quando dois indivíduos heterozigotos $Aa$ são cruzados, os gametas produzidos carregam os alelos $A$ ou $a$, e a combinação aleatória desses gametas gera descendência com proporção genotípica de 1 $AA$, 2 $Aa$ e 1 $aa$. Como os genótipos $AA$ e $Aa$ expressam o fenótipo dominante, enquanto apenas o genótipo $aa$ expressa o fenótipo recessivo, a proporção fenotípica observada é de 3 dominantes para 1 recessivo. Essas proporções refletem a segregação independente prevista pela segunda lei de Mendel, que assume que os genes considerados se distribuem livremente para os gametas. Essa distribuição independente, porém, não vale para todos os genes. Genes ligados no mesmo cromossomo tendem a ir juntos para os gametas e, portanto, não se distribuem independentemente, como prevê a segunda lei de Mendel. Assim, a ligação gênica constitui uma exceção importante ao comportamento esperado, e as proporções clássicas de 3:1 e de 1:2:1 se aplicam plenamente quando a segregação independente de fato ocorre.

## Complexidade de algoritmos

A análise de complexidade de algoritmos busca estimar quanto tempo um algoritmo leva para executar em função do tamanho da entrada, geralmente denotado por $n$. Um padrão muito comum aparece quando um laço que percorre $n$ elementos contém, em seu interior, outro laço que também percorre $n$ elementos. Nesse caso, para cada uma das $n$ iterações do laço externo, o laço interno executa $n$ passos, totalizando $n \times n$ operações. Dois laços aninhados sobre $n$ elementos levam tempo $O(n^2)$. Essa notação indica que o tempo de execução cresce quadraticamente com o tamanho da entrada, o que significa que dobrar $n$ faz o tempo ficar aproximadamente quatro vezes maior. Por isso, ao projetar algoritmos, é importante reconhecer esse padrão de laços aninhados, pois ele sinaliza um custo quadrático que pode se tornar proibitivo para entradas grandes.

## Equilíbrio químico

O equilíbrio químico pode ser perturbado por mudanças nas condições do sistema, e uma das perturbações mais importantes em reações envolvendo gases é a variação da pressão.

- Em reações gasosas, aumentar a pressão reduzindo o volume desloca o equilíbrio para o lado com menos mols de gás.
- Em reações gasosas, aumentar a pressão reduzindo o volume faz com que o sistema responda favorecendo o sentido da reação que produz menos mols de gás.

Esse comportamento ocorre porque a redução do volume comprime as moléculas gasosas em um espaço menor, e o sistema responde de modo a aliviar essa compressão. Ao deslocar-se para o lado com menos mols de gás, o equilíbrio diminui o número total de partículas gasosas presentes no recipiente. Assim, se uma reação gasosa possui mais mols de gás nos reagentes do que nos produtos, o aumento da pressão favorece a formação dos produtos. Por outro lado, se os reagentes apresentam menos mols de gás, o deslocamento ocorre no sentido oposto, favorecendo os reagentes. Quando o número de mols de gás é igual nos dois lados, a mudança de pressão não provoca deslocamento do equilíbrio.
