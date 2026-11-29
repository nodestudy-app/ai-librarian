## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com a mesma probabilidade de sucesso $p$. Sua função de probabilidade é dada por $P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}$, para $k = 0, 1, \ldots, n$.

- A distribuição de Bernoulli corresponde a um único ensaio, com dois resultados possíveis: sucesso, com probabilidade $p$, e fracasso, com probabilidade $1-p$.
- A distribuição de Bernoulli é a binomial com $n = 1$, pois quando há apenas uma prova, o número de sucessos só pode ser $0$ ou $1$, exatamente como na Bernoulli.
- Nesse caso particular, a função de probabilidade da binomial se reduz a $P(X = 1) = p$ e $P(X = 0) = 1-p$, que são justamente as probabilidades da Bernoulli.

Essa conexão mostra que a Bernoulli é o caso mais simples da família binomial, servindo de base para a soma de provas independentes que caracteriza a binomial geral.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em uma sequência de $n$ provas independentes, cada uma com probabilidade de sucesso $p$. Duas propriedades importantes dessa distribuição envolvem a média e o comportamento da soma de variáveis binomiais. A primeira propriedade diz respeito ao valor esperado. A média de uma variável binomial é $n \cdot p$, ou seja, basta multiplicar o número de provas pela probabilidade de sucesso em cada uma delas. A segunda propriedade trata da adição de variáveis binomiais. A soma de binomiais independentes com o mesmo $p$ é binomial, com $n$ igual à soma dos $n$ das variáveis originais. A tabela a seguir resume essas duas propriedades.

| Propriedade | Enunciado |
| --- | --- |
| Média | A média de uma variável binomial é $n \cdot p$. |
| Soma de binomiais | A soma de binomiais independentes com o mesmo $p$ é binomial, com $n$ igual à soma dos $n$. |

Observe que a fórmula da média, $n \cdot p$, é diretamente proporcional tanto ao número de provas quanto à probabilidade de sucesso. Já a propriedade da soma mostra que a família binomial é fechada sob adição, desde que as variáveis sejam independentes e compartilhem o mesmo parâmetro $p$. Essas duas propriedades serão úteis nos próximos capítulos.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com probabilidade de sucesso $p$. A probabilidade de obtermos exatamente $k$ sucessos é dada por $C(n, k) \cdot p^k \cdot (1 - p)^{n - k}$, em que $C(n, k)$ é o número de combinações de $n$ elementos tomados $k$ a $k$. Essa fórmula reflete a estrutura do experimento: escolhemos quais $k$ provas produzem os sucessos, multiplicamos pela probabilidade dos $k$ sucessos e pela probabilidade dos $n - k$ fracassos restantes. Somando-se essa expressão para todos os valores possíveis de $k$, recuperamos a distribuição completa da variável aleatória. Um aspecto importante dessa distribuição diz respeito à sua dispersão. A variância da binomial é máxima quando $p = 1/2$, ou seja, quando sucesso e fracasso são igualmente prováveis. À medida que $p$ se afasta desse valor central, aproximando-se de $0$ ou de $1$, a variância diminui, pois o resultado de cada prova torna-se cada vez mais previsível. Há ainda uma conexão clássica entre a binomial e outra distribuição importante. Quando $n$ é grande e $p$ é pequeno, a binomial é aproximada pela distribuição de Poisson de parâmetro $n \cdot p$. Essa aproximação é útil porque evita cálculos combinatórios pesados, substituindo-os por fórmulas mais simples, e é especialmente relevante em situações em que eventos raros são observados ao longo de muitas repetições. Em resumo, a fórmula de probabilidade pontual, o comportamento da variância em função de $p$ e a aproximação pela distribuição de Poisson constituem ferramentas essenciais para o estudo e a aplicação prática da distribuição binomial.

## Distribuição binomial

A distribuição binomial descreve o número de sucessos em $n$ provas independentes, cada uma com probabilidade de sucesso $p$.

- Uma variável binomial conta o número de sucessos em $n$ provas, com probabilidade $p$ de sucesso em cada uma.
- A variância de uma variável binomial é $n \cdot p \cdot (1 - p)$.

A variância mede a dispersão dos valores da variável em torno de sua média, e no caso binomial ela depende diretamente do número de provas $n$ e da probabilidade $p$. O fator $(1 - p)$, que representa a probabilidade de fracasso, faz com que a variância seja máxima quando $p$ está próximo de $0{,}5$ e diminui quando $p$ se aproxima de $0$ ou de $1$. Assim, conhecer $n$ e $p$ é suficiente para determinar a variância da distribuição binomial.
