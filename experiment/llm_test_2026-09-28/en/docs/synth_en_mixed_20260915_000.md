## Expectation

In probability theory, expectation serves as a foundational concept that quantifies the central tendency of a random variable. When analyzing random variables, it is essential to consider both their individual average behaviors and how pairs of variables interact with one another. The following core points summarize these fundamental principles of expectation and association:

- The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
- Independent variables have zero covariance, but zero covariance does not imply independence.

The calculation of expectation establishes a baseline measure by scaling each possible outcome by the likelihood that it occurs. Moving from individual variables to pairs, covariance relies on expectation to describe the linear relationship between them. Independence represents a much stronger condition than the mere absence of linear correlation. While independent variables inherently show no linear co-movement, having an absence of linear association does not rule out other forms of dependence. Understanding this directional asymmetry prevents assuming that uncorrelated variables are entirely detached from one another. Together, these concepts form a basis for evaluating individual distributions and the structural connections between random variables.

## Gas laws

The study of gases connects macroscopic measurements through quantitative relationships. The ideal gas law relates pressure, volume, amount of substance and temperature through $PV = nRT$. When multiple gases share a container, individual contributions must be considered alongside the collective state. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. Understanding these physical properties requires tracking how state variables apply to an entire sample or to each constituent species.

| Concept | Applicable conditions | Defined relationship or property |
| --- | --- | --- |
| Ideal gas law | Total gas sample | The ideal gas law relates pressure, volume, amount of substance and temperature through $PV = nRT$. |
| Partial pressure | Individual gas component in a mixture | The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. |

These principles govern how gaseous substances behave as a unified system and as distinct components within that system. The ideal gas law relates pressure, volume, amount of substance and temperature through $PV = nRT$, providing the foundation for analyzing a sample. Meanwhile, the partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature, resolving the role of individual parts.

## Supremum

We begin by considering a set $A$ of real numbers and examining how values may limit its elements from above. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In mathematical terms, a real number $M$ serves as an upper bound of the set $A$ precisely when the inequality holds for all members of the set:

$$x \le M \quad \text{for all } x \in A$$

A set can possess many such numbers that satisfy this condition, and collecting all of them together forms the totality of the upper bounds of $A$. To identify a single canonical value that caps the set as tightly as possible, we look for the minimum of all these restricting values. The supremum of $A$ is the least of the upper bounds of $A$. If we let $s$ denote the supremum of $A$, this number must first be an upper bound itself, meaning that it is greater than or equal to every element of $A$. Furthermore, among every possible number $M$ that is also an upper bound of $A$, the value $s$ is the smallest:

$$s \le M$$

Through this relation, the supremum represents the uniquely determined least upper bound for the given set $A$.

## Cauchy sequences

A sequence $(x_n)$ is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart. To express this condition symbolically, we require that for every $\varepsilon > 0$, there exists an integer $N$ such that the following holds:

$$
m, n > N \implies |x_m - x_n| < \varepsilon
$$

This formal requirement captures the intrinsic clustering of the terms of the sequence independently of any specified limit. The behavior of these sequences depends crucially on the underlying number system in which their terms lie. In the rationals there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of the square root of 2. We can see this by letting $(x_n)$ be the sequence of truncated decimal approximations to $\sqrt{2}$, where each term $x_n$ is rational. For any chosen $\varepsilon > 0$, we find an index $N$ such that $10^{-N} < \varepsilon$. Because any two terms $x_m$ and $x_n$ beyond $N$ agree through their first $N$ decimal places, their difference satisfies the following bound:

$$
|x_m - x_n| < 10^{-N} < \varepsilon
$$

The terms therefore form a valid Cauchy sequence within the rational numbers. However, the values approach $\sqrt{2}$, so the sequence cannot converge to any rational number. The real numbers resolve this failure through their fundamental structure. In $\mathbb{R}$ every Cauchy sequence converges; this is equivalent to the completeness of $\mathbb{R}$.
