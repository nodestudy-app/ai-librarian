## Expectation

The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. In formal notation, if $X$ is a continuous random variable with probability density $f(x)$, its expectation $E[X]$ is given by the following integral.

$$
E[X] = \int_{-\infty}^{\infty} x f(x) \, dx
$$

Here, the integration runs over the entire real line from minus infinity to infinity, weighting each value $x$ by its probability density $f(x)$. This integral summarizes how expectation is defined for a continuous random variable. When we consider two random variables $X$ and $Y$, we can examine the variance of their sum, $X + Y$. The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. In other words, the variance of the sum of $X$ and $Y$ equals the sum of their individual variances plus twice their covariance.

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
$$

This expression shows how the variance of $X + Y$ depends on both the individual variances $\text{Var}(X)$ and $\text{Var}(Y)$ and the covariance term $2\text{Cov}(X, Y)$. The covariance term in the variance of a sum leads naturally to the relationship between independence and covariance. Independent variables have zero covariance, but zero covariance does not imply independence. That is, if $X$ and $Y$ are independent, then $\text{Cov}(X, Y) = 0$. Substituting $\text{Cov}(X, Y) = 0$ into the formula for the variance of a sum gives $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$. However, the converse does not hold, because knowing that $\text{Cov}(X, Y) = 0$ is not enough to conclude that $X$ and $Y$ are independent.

## Supremum

The concept of a supremum is central to the study of ordered sets. A set has at most one supremum. In other words, if a set possesses a supremum, that supremum is unique. Suppose a set $S$ has two suprema, $u$ and $v$. Since a set has at most one supremum, we must have $u = v$. Thus, we can speak of the supremum of a set whenever it exists, writing $\sup S$ without ambiguity. However, not every ordered system guarantees that a supremum exists. The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above that have no supremum in $\mathbb{Q}$. Even when a non-empty subset of $\mathbb{Q}$ has an upper bound in $\mathbb{Q}$, there may be no least upper bound within $\mathbb{Q}$ itself. This shows that being non-empty and bounded above is not enough to ensure a supremum in the rational numbers.

- A set has at most one supremum, so $\sup A$ is unique when it exists.
- The rationals $\mathbb{Q}$ lack the least-upper-bound property, because some non-empty subsets of $\mathbb{Q}$ that are bounded above have no supremum in $\mathbb{Q}$.
- The infimum of a set $A$, written $\inf A$, is the greatest of the lower bounds of $A$, meaning the greatest number less than or equal to every element of $A$.
- For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$, that is, $\inf A = -\sup(-A)$.

Alongside the supremum, we consider the infimum of a set $A$. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. If $m$ is a lower bound of $A$, then $m \le a$ for all $a \in A$, and $\inf A$ is the largest such $m$. This notion is directly connected to the supremum through negation. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. Writing $-A = \{-a : a \in A\}$, this relationship is expressed as $\inf A = -\sup(-A)$.

## Limiting reagent

When a reaction involves a solute dissolved in a solution, determining how much of that substance is present requires knowing both its concentration and the volume used. Specifically, the amount of a solute in solution is the product of its molar concentration and the volume of the solution. In symbolic form, if $n$ denotes the amount of solute, $c$ denotes its molar concentration, and $V$ denotes the volume of the solution, this relationship is written as $n = cV$. Because the amount of solute depends directly on both factors, increasing either the molar concentration or the volume increases the amount of solute available, provided the other factor does not decrease proportionally. Conversely, two solutions with different concentrations and different volumes can still contain the exact same amount of solute if the product $cV$ is the same in both cases. Thus, neither the concentration alone nor the volume alone determines the amount of a solute in solution; only their product does. Once the reagents are combined and the reaction proceeds, the total quantity of matter in a closed system remains accounted for. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. Using $m_{\text{products}}$ for the mass of the products formed, $m_{\text{leftover}}$ for the mass of the leftover reagent, and $m_{\text{initial}}$ for the total mass of the initial reagents, this conservation relationship is expressed as $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. Furthermore, if any reagent remains unconsumed at the end, the mass of the products formed is strictly less than the total mass of the initial reagents by an amount equal to $m_{\text{leftover}}$. The presence of that leftover mass is directly tied to which reagent is in excess. The excess reagent remains at the end of the reaction, which explains leftover material in the vessel. Because the excess reagent is not completely consumed when the reaction finishes, it persists in the reaction vessel alongside the products that were formed. Consequently, the leftover reagent accounts for the difference between the total mass of the initial reagents and the mass of the products formed in a closed system. Understanding why material remains in the vessel therefore comes down to recognizing that the excess reagent is still present after the reaction has ended. Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments. In other words, no substance is inherently the limiting reagent by virtue of its chemical identity alone. Instead, whether a given reagent is limiting or in excess is fixed entirely by the amounts of the reagents brought together in a particular experiment. As a result, changing the amounts mixed in a new experiment with the very same substances can reverse which reagent is limiting and which reagent remains as leftover material at the end.

## Cauchy sequences

Every convergent sequence in $\mathbb{R}$ is Cauchy. This property is central to the study of convergence in $\mathbb{R}$. In $\mathbb{R}$ every Cauchy sequence converges; this is equivalent to the completeness of $\mathbb{R}$. Together, these two facts establish that in $\mathbb{R}$ a sequence converges if and only if it is Cauchy. The same type of condition extends to series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that for all $n > m \ge N$,

$$
\left|\sum_{k=m+1}^{n} a_k\right| < \varepsilon
$$

Whenever this condition holds, the series converges, and conversely, every convergent series satisfies this bound for every positive $\varepsilon$. A corresponding criterion applies to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. Stated symbolically, for every $\varepsilon > 0$ there exists an index $N$ such that for all $n, m \ge N$ and every $x$ in the set,

$$
|f_n(x) - f_m(x)| < \varepsilon
$$

Thus, uniform convergence on a set is equivalent to the existence of a single index beyond which the difference $|f_n(x) - f_m(x)|$ remains less than $\varepsilon$ for every $x$ in that set.
