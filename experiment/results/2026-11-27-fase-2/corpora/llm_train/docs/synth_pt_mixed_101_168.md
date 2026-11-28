## Ácidos e bases

A acidez ou basicidade de uma solução aquosa pode ser caracterizada por meio de grandezas como o pH e o pOH, que resumem informações importantes sobre o meio. A tabela a seguir organiza os valores de referência válidos a 25 °C.

| Temperatura | Tipo de solução | Valor de referência |
| --- | --- | --- |
| 25 °C | Solução neutra | pH 7 |
| 25 °C | Qualquer solução aquosa | $\text{pH} + \text{pOH} = 14$ |

A primeira linha mostra que, a 25 °C, uma solução neutra tem pH 7, o que serve de ponto de comparação para classificar outras soluções. A segunda linha apresenta uma relação geral: a 25 °C, a soma do pH e do pOH de uma solução aquosa é 14, ou seja, $\text{pH} + \text{pOH} = 14$. Essas duas informações se conectam naturalmente. Como a solução neutra a 25 °C tem pH 7, e como a soma $\text{pH} + \text{pOH}$ vale 14 nessa temperatura, o pOH correspondente à neutralidade é $14 - 7 = 7$. Assim, conhecendo um dos dois valores, o outro pode ser obtido diretamente pela soma igual a 14, o que torna essas relações úteis no estudo das soluções aquosas a 25 °C.

## Valor presente líquido

O valor presente líquido é uma ferramenta fundamental para a análise de projetos de investimento. Ele mede o valor que um projeto agrega ou subtrai da riqueza dos seus investidores, considerando o valor do dinheiro no tempo. O cálculo consiste em trazer todos os fluxos de caixa do projeto para o presente, utilizando uma taxa de desconto apropriada, e somá-los ao investimento inicial. Assim, um projeto com valor presente líquido positivo cria valor à taxa de desconto usada. Isso significa que, se o resultado do cálculo for maior que zero, o projeto gera retornos superiores ao custo de capital adotado na análise, justificando sua aceitação. Por outro lado, quando o valor presente líquido é negativo, o projeto destrói valor àquela mesma taxa, indicando que os recursos poderiam ser empregados de forma mais vantajosa em outra alternativa com risco equivalente.

## Lógica proposicional

Na lógica proposicional, é comum trabalharmos com implicações e com proposições quantificadas, e duas transformações aparecem com frequência: a formação da recíproca e a negação de uma proposição quantificada. A tabela a seguir resume essas duas operações.

| Operação | Forma original | Resultado | Observação |
|---|---|---|---|
| Recíproca | $p \to q$ | $q \to p$ | Não é equivalente à implicação original |
| Negação de quantificador | para todo $x$, $P(x)$ | existe $x$ tal que não $P(x)$ | Troca o quantificador e nega a propriedade |

A recíproca de uma implicação $p \to q$ é a proposição $q \to p$, obtida trocando entre si o antecedente e o consequente. É essencial notar que a recíproca $q \to p$ não é equivalente à implicação original $p \to q$, de modo que a verdade de uma não garante a verdade da outra. Já a negação de uma proposição quantificada universalmente segue um padrão análogo de transformação. A negação de "para todo $x$, $P(x)$" é "existe $x$ tal que não $P(x)$". Assim, para negar a proposição original, troca-se o quantificador "para todo" pelo quantificador "existe" e nega-se a propriedade $P(x)$. Dominar essas duas transformações evita confusões frequentes: confundir uma implicação com sua recíproca e negar incorretamente uma proposição quantificada.

## Teste de hipóteses

O teste de hipóteses é uma ferramenta poderosa, mas é fundamental interpretar corretamente o seu resultado. Um erro comum é tratar a decisão de não rejeitar a hipótese nula como uma confirmação de que ela é verdadeira.

- Não rejeitar a hipótese nula não prova que ela é verdadeira; significa apenas que os dados não forneceram evidência suficiente contra ela.
- A ausência de evidência contra $H_0$ não equivale a evidência a favor de $H_0$.
- Fazer muitos testes ao mesmo nível de 5% aumenta a chance de pelo menos um falso positivo.

Essa última observação merece atenção especial. Quando um único teste é realizado ao nível de 5%, há 5% de chance de rejeitar a hipótese nula quando ela é verdadeira. Se vários testes independentes forem conduzidos, cada um ao nível de 5%, a probabilidade de que pelo menos um deles produza um falso positivo cresce com o número de testes. Por exemplo, com $m$ testes independentes, essa probabilidade é $1 - 0{,}95^m$, que rapidamente se torna grande. Assim, tanto a interpretação de um resultado não significativo quanto a prática de testes múltiplos exigem cautela: não rejeitar $H_0$ não a valida, e a multiplicação de testes ao mesmo nível de 5% inflaciona o risco de pelo menos um erro do tipo I.
