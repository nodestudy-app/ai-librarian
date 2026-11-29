## Expectation

The expectation of a discrete random variable is defined as the sum of its values weighted by their probabilities. This weighted sum combines each possible value of the variable with the probability of that value occurring.

- The expectation of a discrete random variable equals the sum of its values, each multiplied by its corresponding probability.
- When two variables are independent, their covariance is zero.
- Having zero covariance does not imply that the variables are independent.

When considering two variables together, independence guarantees that their covariance is zero. However, this relationship only works in one direction. Observing a covariance of zero is not enough to conclude that the variables are independent, because zero covariance does not imply independence.

## Gas laws

The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = nRT$. This relation brings together those four quantities.

| Concept | Statement |
| --- | --- |
| Ideal gas law | Relates pressure, volume, amount of substance, and temperature through $PV = nRT$ |
| Partial pressure | The pressure a gas in a mixture would exert alone at the same volume and temperature |

When a gas is in a mixture, its partial pressure is the pressure it would exert alone at the same volume and temperature. These two statements summarize the ideal gas law and the partial pressure of a gas in a mixture.

## Supremum

To characterize the supremum of a set $A$, we begin with the notion of an upper bound of $A$. An upper bound of $A$ is a number that is greater than or equal to every element of $A$. In symbols, a number $u$ is an upper bound of $A$ when

$$
u \ge a \quad \text{for every } a \in A.
$$

Every element of $A$ is therefore bounded above by $u$, and $u$ itself is at least as large as each element in $A$. Now consider the collection of all such upper bounds of $A$. Among all numbers that are greater than or equal to every element of $A$, we look for the smallest one. The supremum of $A$ is defined as the least of the upper bounds of $A$. Thus, a number $s$ is the supremum of $A$ when $s$ is an upper bound of $A$ and $s$ is less than or equal to every upper bound $u$ of $A$:

$$
s \le u \quad \text{for every upper bound } u \text{ of } A.
$$

Combining these two requirements gives the complete characterization of the supremum of $A$. First, $s$ must be greater than or equal to every element of $A$, so that $s$ belongs to the upper bounds of $A$. Second, $s$ must be the least among all upper bounds of $A$, meaning no upper bound of $A$ is smaller than $s$.

## Cauchy sequences

A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. We can write this condition for a sequence $(a_n)$ as follows:

$$
\forall \varepsilon > 0, \ \exists N \text{ such that } m, n > N \implies |a_m - a_n| < \varepsilon.
$$

In other words, as we move further along the sequence, its terms become arbitrarily close to one another. This property alone, however, does not guarantee that a sequence converges within a given number system. In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$. A clear example is given by the decimal approximations of $\sqrt{2}$. Each term in that sequence is a rational number, and the terms grow arbitrarily close to one another, yet the sequence has no limit in $\mathbb{Q}$. The situation changes completely when we work in the real numbers $\mathbb{R}$. In $\mathbb{R}$, every Cauchy sequence converges. This property is equivalent to the completeness of $\mathbb{R}$. Thus, while a Cauchy sequence in $\mathbb{Q}$ may fail to have a rational limit, every Cauchy sequence in $\mathbb{R}$ is guaranteed to converge to a real number.
