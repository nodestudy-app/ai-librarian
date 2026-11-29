## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ ensaios independentes, cada um com probabilidade de sucesso $p$. Neste texto, organizamos três resultados fundamentais sobre essa distribuição em uma tabela, para facilitar a consulta e a memorização.

| Resultado | Expressão | Comentário |
| --- | --- | --- |
| Probabilidade de exatamente $k$ sucessos | $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$ | Combina o número de maneiras de escolher os $k$ sucessos com as probabilidades de cada configuração |
| Variância da binomial | $n \cdot p \cdot (1 - p)$ | Mede a dispersão do número de sucessos em torno da média |
| Condição de variância máxima | $p = 1/2$ | A variância atinge seu maior valor quando sucesso e fracasso são igualmente prováveis |

Comecemos pela probabilidade pontual. A chance de obtermos exatamente $k$ sucessos é dada por $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$, em que o fator $C(n, k)$ conta as combinações possíveis de posições dos sucessos, enquanto $p^k$ e $(1 - p)^{n - k}$ trazem as probabilidades dos sucessos e dos fracassos. Já a variância resume o quanto os resultados costumam se afastar do valor esperado. Para uma variável binomial, a variância vale $n \cdot p \cdot (1 - p)$, de modo que ela cresce com o número de ensaios e depende da probabilidade de sucesso. Vale destacar que a variância da binomial é máxima quando $p = 1/2$. Isso significa que a incerteza sobre o número de sucessos é maior na situação em que sucesso e fracasso têm a mesma chance de ocorrer, e diminui à medida que $p$ se aproxima de $0$ ou de $1$. Em resumo, a tabela acima reúne a fórmula da probabilidade de exatamente $k$ sucessos, a expressão da variância $n \cdot p \cdot (1 - p)$ e o fato de que essa variância é máxima em $p = 1/2$.

## Elasticidade

A elasticidade-preço da demanda mede a sensibilidade da quantidade demandada a variações no preço do bem, sendo calculada como $E_p = \frac{\Delta Q / Q}{\Delta P / P}$. Quando o valor absoluto dessa medida é maior que um, a demanda é considerada elástica, e quando é menor que um, a demanda é inelástica. O caso em que a elasticidade é exatamente igual a um, em valor absoluto, recebe o nome de elasticidade unitária. Esse ponto tem grande relevância prática, pois é nele que a receita total, dada por $RT = P \times Q$, atinge seu valor máximo. A intuição é simples: se a demanda é elástica, uma redução de preço eleva a receita total, enquanto, se a demanda é inelástica, um aumento de preço produz o mesmo efeito. Portanto, a receita total cresce à medida que o preço se aproxima do ponto de elasticidade unitária, e a partir dele passa a diminuir, o que caracteriza esse ponto como o de receita máxima. Além da elasticidade-preço, a elasticidade-renda relaciona variações na renda do consumidor a variações na quantidade demandada, sendo expressa por $E_R = \frac{\Delta Q / Q}{\Delta R / R}$. Para os chamados bens inferiores, um aumento na renda do consumidor reduz a quantidade demandada, de modo que a elasticidade-renda é negativa para esses bens. Isso contrasta com os bens normais, para os quais a demanda aumenta com a renda. Um aspecto temporal importante é que a demanda costuma ser mais elástica no longo prazo do que no curto prazo. Isso ocorre porque, com mais tempo, os consumidores conseguem ajustar seus hábitos, substituir produtos e encontrar alternativas, tornando sua resposta às variações de preço mais acentuada.

## Estequiometria

A estequiometria é o ramo da química que permite relacionar as quantidades de reagentes e de produtos em uma transformação química. Para fazer essas relações, é fundamental dominar o conce de mol, que funciona como a unidade de contagem da matéria. Um mol contém aproximadamente $6{,}022 \times 10^{23}$ entidades, o número de Avogadro. Essas entidades podem ser átomos, moléculas, íons ou outras partículas elementares. Assim, quando uma equação química indica quantos mols de cada espécie participam da reação, o número de Avogadro traduz essa proporção em um número enorme de partículas reais. Outra informação essencial para os cálculos estequiométricos envolve os gases. Nas condições normais de temperatura e pressão, um mol de gás ideal ocupa cerca de $22{,}4$ litros. Esse volume molar permite converter diretamente o volume medido de um gás em quantidade de matéria, sem necessidade de conhecer a massa molar da substância. A tabela a seguir organiza esses três conceitos fundamentais.

| Conceito | Informação principal | Utilidade nos cálculos |
|---|---|---|
| Número de Avogadro | Um mol contém aproximadamente $6{,}022 \times 10^{23}$ entidades | Converte quantidade de matéria em número de partículas |
| Volume molar | Nas condições normais de temperatura e pressão, um mol de gás ideal ocupa cerca de $22{,}4$ litros | Converte volume de gás em quantidade de matéria |
| Reagente limitante | É o que se esgota primeiro e determina a quantidade máxima de produto | Define até onde a reação pode ocorrer |

O reagente limitante é o que se esgota primeiro e determina a quantidade máxima de produto. Isso significa que, mesmo havendo excesso dos demais reagentes, a reação cessa quando o limitante é consumido. Por essa razão, os cálculos estequiométricos sempre devem identificar o reagente limitante antes de calcular a quantidade de produto formada.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ ensaios independentes, cada um com probabilidade de sucesso $p$. Três propriedades fundamentais dessa distribuição merecem destaque.

- Com $n$ grande e $p$ pequeno, a binomial é aproximada pela distribuição de Poisson de parâmetro $n \cdot p$.
- A distribuição de Bernoulli é a binomial com $n = 1$.
- A média de uma variável binomial é $n \cdot p$.

A primeira propriedade é muito útil na prática, pois situações com muitos ensaios e probabilidade de sucesso pequena, como o número de acidentes em um grande conjunto de eventos raros, podem ser tratadas com a aproximação de Poisson, evitando cálculos binomiais trabalhosos. O parâmetro da Poisson correspondente é o produto $n \cdot p$, que representa justamente o número esperado de sucessos. A segunda propriedade mostra que a binomial generaliza a distribuição de Bernoulli: quando há apenas um ensaio, ou seja, $n = 1$, a variável só pode assumir os valores correspondentes a zero ou um sucesso, e a binomial se reduz à Bernoulli. Assim, a Bernoulli pode ser vista como um caso particular da binomial. A terceira propriedade fornece o valor esperado da distribuição de forma direta: basta multiplicar o número de ensaios $n$ pela probabilidade de sucesso $p$ para obter a média $n \cdot p$. Essa fórmula simples é consistente com a aproximação mencionada anteriormente, já que o parâmetro da Poisson aproximadora é exatamente essa média. Combinadas, essas três propriedades facilitam tanto o cálculo prático quanto a compreensão do comportamento da distribuição binomial em diferentes situações.
