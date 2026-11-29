## Cauchy sequences

A sequence is Cauchy when, for every positive $\epsilon$, there is an index beyond which any two terms are less than $\epsilon$ apart. In formal notation, for a sequence $(a_n)$ and any $\epsilon > 0$, there exists an index $N$ such that $|a_n - a_m| < \epsilon$ whenever $n, m > N$. This condition captures the idea that the terms of the sequence eventually cluster arbitrarily close to one another. Whether a Cauchy sequence actually has a limit, however, depends on the number system in which the sequence is considered. In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each term in that sequence of decimal approximations is a rational number, and the terms grow arbitrarily close to one another as the index increases. Yet the sequence fails to converge within $\mathbb{Q}$. Thus, being Cauchy is not enough to guarantee convergence when working only in the rationals. In $\mathbb{R}$, by contrast, every Cauchy sequence converges, and this property is equivalent to the completeness of $\mathbb{R}$. Whenever a sequence of real numbers satisfies the Cauchy condition that its terms become arbitrarily close beyond some index, it is guaranteed to have a limit in $\mathbb{R}$. Conversely, the completeness of $\mathbb{R}$ is equivalent to the statement that no Cauchy sequence of real numbers fails to converge. The behaviour of Cauchy sequences across these settings, together with the corresponding criterion for functions, is summarised in the table below.

| Setting | Condition | Outcome |
| --- | --- | --- |
| Sequence in $\mathbb{Q}$ | Terms eventually within $\epsilon$ | Need not converge in $\mathbb{Q}$ (e.g. decimal approximations of $\sqrt{2}$) |
| Sequence in $\mathbb{R}$ | Terms eventually within $\epsilon$ | Always converges in $\mathbb{R}$ (equivalent to completeness) |
| Sequence of functions on a set | $|f_n(x) - f_m(x)| < \epsilon$ for all $x$ beyond some index | Converges uniformly on the set |

By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\epsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. In other words, uniform convergence on a set holds precisely when, given any $\epsilon > 0$, one can find an index $N$ such that $|f_n(x) - f_m(x)| < \epsilon$ holds simultaneously for all $x$ in the set whenever $n, m > N$. Because the condition is an if-and-only-if statement, any sequence of functions that converges uniformly on a set must satisfy this bound, and any sequence of functions satisfying this bound must converge uniformly on that set. Taken together, these four facts show how the Cauchy condition governs convergence for sequences of numbers in $\mathbb{Q}$ and $\mathbb{R}$ as well as for sequences of functions.

## Expectation

The variance is the expectation of the squared deviation from the mean. In formal notation, the variance of a random variable $X$ is written as $\text{Var}(X) = E[(X - E[X])^2]$. This expression measures how far $X$ spreads from its mean $E[X]$ by squaring each deviation before taking the expectation. When $X$ is transformed linearly by constants $a$ and $b$, its variance scales in a specific way. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Expectation also interacts with convex functions through a fundamental inequality. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, evaluating a convex function $g$ at the expectation of $X$ never exceeds the expectation of $g(X)$. This relation compares the function of an average with the average of the function. When considering two random variables together, covariance and independence are related, though not equivalent. Independent variables have zero covariance, but zero covariance does not imply independence. Thus, while independence guarantees that the covariance is zero, observing zero covariance alone is not enough to conclude that the variables are independent.

- The variance of $X$ is the expectation of its squared deviation from the mean, $\text{Var}(X) = E[(X - E[X])^2]$.
- For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, meaning that adding a constant $b$ leaves the variance unchanged.
- By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
- Independent variables have zero covariance, but zero covariance does not imply independence.

Together, these properties describe how variance behaves under linear transformations, how expectation relates to convex functions, and how independence relates to covariance.

## Gas laws

The ideal gas law relates pressure, volume, amount of substance, and temperature through a single equation. In standard notation, this relationship is written as $PV = nRT$.

$$
PV = nRT
$$

In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance, and $T$ denotes temperature. Rearranging the equation shows how these four quantities depend on one another. For instance, solving for pressure gives $P = \frac{nRT}{V}$, which expresses pressure directly in terms of amount of substance, temperature, and volume. Similarly, solving for volume yields $V = \frac{nRT}{P}$. These equivalent forms all express the same underlying relationship among the variables of an ideal gas. While the ideal gas law provides a foundational description, real gases do not always follow it exactly. Specifically, real gases deviate from ideal behaviour at high pressure and low temperature. Under these conditions, the simple relation $PV = nRT$ no longer holds with complete accuracy. At high pressure and low temperature, the behaviour of a real gas departs from what the ideal gas equation predicts. Recognizing these limits is essential when applying the ideal gas equation to real systems. Another important relationship governing gases concerns how rapidly a gas effuses. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. If $r$ represents the rate of effusion and $M$ represents the molar mass, this proportionality can be written as $r \propto \frac{1}{\sqrt{M}}$.

$$
r \propto \frac{1}{\sqrt{M}}
$$

Because the rate is inversely proportional to $\sqrt{M}$, a gas with a larger molar mass has a smaller rate of effusion. Conversely, a gas with a smaller molar mass has a larger rate of effusion. Taken together, the ideal gas law, the conditions under which real gases deviate from it, and Graham's law form a connected set of principles describing gas behaviour.

## Limiting reagent

When analyzing a chemical reaction, determining which reactant controls the outcome is essential. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. If $n_i$ denotes the number of moles of reagent $i$ and $\nu_i$ denotes its stoichiometric coefficient, you compute the ratio $n_i / \nu_i$ for each reagent. Comparing these ratios reveals which reagent is the limiting reagent. The theoretical yield is computed from the limiting reagent, never from the reagent in excess. Using the reagent in excess to calculate the theoretical yield would be incorrect, because only the limiting reagent determines the theoretical yield. When reagents are provided as solutions, you first need the amount of each solute before comparing stoichiometric ratios. The amount of a solute in solution is the product of its molar concentration and the volume of the solution. In symbols, the amount of solute $n$ is given by $n = C \cdot V$, where $C$ is the molar concentration and $V$ is the volume of the solution. Multiplying the molar concentration by the volume of the solution gives the number of moles of solute available for the reaction. You can then divide this amount $n$ by the stoichiometric coefficient $\nu$ to identify the limiting reagent. The key points for these calculations can be summarized as follows:

- To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient, $n_i / \nu_i$.
- The amount of a solute in solution is the product of its molar concentration and the volume of the solution, $n = C \cdot V$.
- The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
- In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.

Alongside the amount of products, a reaction in a closed system also accounts for any reagent that remains unreacted. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. If $m_{\text{products}}$ is the mass of the products formed, $m_{\text{leftover}}$ is the mass of the leftover reagent, and $m_{\text{initial}}$ is the total mass of the initial reagents, then $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. Because mass is conserved in a closed system, the sum of the product mass and the leftover reagent mass must match the total initial mass of the reagents. Together, these relationships connect the initial amounts of reagents, the identification of the limiting reagent, the theoretical yield, and the conservation of mass.
