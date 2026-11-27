# Probabilidade: variáveis aleatórias discretas

## Ensaio de Bernoulli

Um ensaio de Bernoulli é um experimento com exatamente dois resultados possíveis, convencionalmente
chamados sucesso e fracasso, com probabilidade $p$ de sucesso. Se $X$ vale $1$ no sucesso e $0$ no
fracasso, então $E(X) = p$ e $\mathrm{Var}(X) = p(1-p)$, resultado que segue de $X^2 = X$.

## Distribuição binomial

Repetindo $n$ ensaios de Bernoulli independentes e de mesma probabilidade $p$, a variável $X$ que
conta o número de sucessos tem distribuição binomial. Sua função de probabilidade é

$$P(X = k) = \binom{n}{k} p^k (1-p)^{n-k}, \qquad k = 0, 1, \ldots, n.$$

O coeficiente binomial conta de quantas maneiras os $k$ sucessos podem se distribuir entre os $n$
ensaios. Valem $E(X) = np$ e $\mathrm{Var}(X) = np(1-p)$. A independência entre os ensaios é
essencial: sem ela a contagem de arranjos deixa de valer.

## Esperança e variância

A esperança de uma variável discreta é $E(X) = \sum_k k \, P(X = k)$, uma média dos valores
ponderada pelas probabilidades. A esperança é linear, isto é, $E(aX + bY) = aE(X) + bE(Y)$, mesmo
quando $X$ e $Y$ não são independentes.

A variância é $\mathrm{Var}(X) = E(X^2) - [E(X)]^2$. Diferentemente da esperança, ela só é aditiva
para variáveis independentes, e sob multiplicação por constante vale
$\mathrm{Var}(aX) = a^2 \mathrm{Var}(X)$.
