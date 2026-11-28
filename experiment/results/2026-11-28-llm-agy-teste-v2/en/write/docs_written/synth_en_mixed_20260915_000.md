## Expectation

By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, which is written as $E[X] = E[E[X \mid Y]]$. In other words, taking the expectation of the conditional expectation of $X$ given $Y$ recovers the unconditional expectation of $X$. This relation expresses $E[X]$ as the outer expectation of the inner conditional expectation $E[X \mid Y]$. Thus, the law of total expectation connects the overall expectation of $X$ to its conditional expectation given another random variable $Y$. Expectation is also linear, meaning that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. Equivalently, the expectation of a linear combination of $X$ and $Y$ equals the same linear combination of their individual expectations. When $b = 0$, this property gives $E[aX] = aE[X]$, and when $a = 1$ and $b = 1$, it gives $E[X + Y] = E[X] + E[Y]$. Linearity therefore allows constants to be pulled out of an expectation and sums inside an expectation to be split apart. Moving from expectations to deviations from the mean, Chebyshev's inequality bounds the probability of large deviations using the variance. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\operatorname{Var}(X)$ divided by $t^2$. In symbols, this states that for any $t > 0$, the probability that $|X - E[X]| \ge t$ is at most $\operatorname{Var}(X) / t^2$. This bound depends only on the variance $\operatorname{Var}(X)$ and the positive threshold $t$. As a result, Chebyshev's inequality provides an upper bound on how likely $X$ is to lie at distance at least $t$ from its mean. Finally, variance transforms in a specific way under scaling and shifting by constants. For constants $a$ and $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, so adding a constant does not change the variance. In particular, setting $a = 1$ shows that $\operatorname{Var}(X + b) = \operatorname{Var}(X)$, confirming that shifting $X$ by $b$ leaves the variance unchanged. On the other hand, setting $b = 0$ gives $\operatorname{Var}(aX) = a^2 \operatorname{Var}(X)$, which shows that scaling $X$ by $a$ multiplies the variance by $a^2$. Together, these two effects explain why $\operatorname{Var}(aX + b)$ depends on $a^2$ and $\operatorname{Var}(X)$, while $b$ drops out completely.

## Gas laws

Ideal gas behaviour provides a useful baseline, yet real gases depart from this model under certain conditions. Real gases deviate from ideal behaviour at high pressure and low temperature. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. This correction modifies both the pressure and the volume in the ideal gas relation. In formal notation, the van der Waals equation is written as follows.

$$
\left(P + \frac{an^2}{V^2}\right)(V - nb) = nRT
$$

Here, the term $\frac{an^2}{V^2}$ accounts for intermolecular attractions, while the term $nb$ accounts for the volume occupied by the molecules themselves. While the van der Waals equation describes macroscopic deviations, the kinetic theory of gases connects temperature to molecular motion. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of $k$ times the absolute temperature, where $k$ is the Boltzmann constant. This relationship can be expressed in formal notation as a direct proportionality to the absolute temperature $T$.

$$
\bar{E}_k = \frac{3}{2} k T
$$

In this expression, $\bar{E}_k$ denotes the mean translational kinetic energy of a single molecule. Because $k$ is a constant, the mean translational kinetic energy depends solely on the absolute temperature $T$. Consequently, at a given temperature, molecules of different gases share the same mean translational kinetic energy. Another relation concerns the rate of effusion of a gas. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. In formal notation, if $r$ represents the rate of effusion and $M$ represents the molar mass, this relationship is written as follows.

$$
r \propto \frac{1}{\sqrt{M}}
$$

Equivalently, for two gases at the same temperature, the ratio of their effusion rates equals the square root of the inverse ratio of their molar masses.

$$
\frac{r_1}{r_2} = \sqrt{\frac{M_2}{M_1}}
$$

## Supremum

The study of bounds on sets of numbers reveals important structural properties of number systems and set operations.

- The rational numbers $\mathbb{Q}$ lack the least-upper-bound property, meaning that there exist non-empty subsets of $\mathbb{Q}$ that are bounded above yet have no supremum in $\mathbb{Q}$.
- For any two non-empty sets $A$ and $B$ that are bounded above, the supremum of the set of sums $\{a + b : a \in A, b \in B\}$ is equal to $\sup A + \sup B$.
- The infimum of a set $A$ is the greatest of the lower bounds of $A$, which are the numbers less than or equal to every element of $A$.

The first property shows that being non-empty and bounded above is not enough to guarantee the existence of a least upper bound within the rationals. Specifically, one can find a non-empty subset of $\mathbb{Q}$ that has an upper bound in $\mathbb{Q}$, while no rational number serves as its least upper bound. Thus, the least-upper-bound property fails to hold in $\mathbb{Q}$. When suprema do exist for two non-empty sets $A$ and $B$ that are bounded above, they interact predictably with addition. If we form the sumset $A + B = \{a + b : a \in A, b \in B\}$, its supremum satisfies $\sup(A + B) = \sup A + \sup B$. In other words, taking the supremum of the pairwise sums of elements from $A$ and $B$ yields the exact same value as adding the supremum of $A$ and the supremum of $B$. Alongside the supremum, the infimum provides the corresponding concept for lower bounds. A number is a lower bound of $A$ if it is less than or equal to every element of $A$. Among all such lower bounds of $A$, the infimum of $A$, denoted $\inf A$, is the greatest one.

## Cauchy sequences

Cauchy sequences play a central role in analysis, linking the structure of metric spaces, the construction of the real numbers, and the convergence of series. Every closed subset of a complete metric space is itself complete with the same metric. If $(X, d)$ is a complete metric space and $F \subseteq X$ is closed, then $(F, d)$ is also a complete metric space. In other words, completeness is preserved when passing from a complete metric space to any of its closed subsets without changing the metric. The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero. More precisely, two Cauchy sequences $(a_n)$ and $(b_n)$ of rational numbers belong to the same equivalence class if and only if $a_n - b_n \to 0$. Each such equivalence class represents a real number, so the set of real numbers arises directly from Cauchy sequences of rationals under this equivalence relation. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon. Equivalently, a series $\sum a_k$ converges if and only if for every $\varepsilon > 0$ there exists an index $N$ such that $|\sum_{k=m}^{n} a_k| < \varepsilon$ whenever $n \ge m > N$. This criterion characterizes the convergence of a series solely through the behaviour of its finite sums of consecutive terms.

| Topic | Core Statement | Formal Expression |
| --- | --- | --- |
| Closed subsets | A closed subset of a complete metric space is complete with the same metric. | If $(X, d)$ is complete and $F \subseteq X$ is closed, then $(F, d)$ is complete. |
| Real numbers | Real numbers are equivalence classes of rational Cauchy sequences whose difference tends to zero. | $(a_n) \sim (b_n) \iff a_n - b_n \to 0$. |
| Series convergence | A series converges iff beyond some index any sum of consecutive terms has absolute value less than $\varepsilon$. | $\forall \varepsilon > 0,\ \exists N:\ n \ge m > N \implies \left|\sum_{k=m}^{n} a_k\right| < \varepsilon$. |

Together, these three results show how Cauchy sequences govern completeness in metric spaces, the construction of the real numbers, and the convergence of series.
