## Expectation

Expectation is linear, which means that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. In other words, the expectation of a linear combination of $X$ and $Y$ equals the same linear combination of their individual expectations. Each variable's expectation is scaled by its corresponding constant, $a$ or $b$, and the two scaled expectations are then summed. Because this property holds for any constants $a$ and $b$, it provides a direct rule for evaluating expectations of weighted sums. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Using $E[X]$ and $E[Y]$ for the respective means of $X$ and $Y$, the deviations from their means are $X - E[X]$ and $Y - E[Y]$. Multiplying these two deviations together gives the product $(X - E[X])(Y - E[Y])$, and taking the expectation of this product yields $E[(X - E[X])(Y - E[Y])]$. Thus, the covariance of $X$ and $Y$ is expressed as $E[(X - E[X])(Y - E[Y])]$. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. This inequality relates the value of a convex function $g$ evaluated at the expectation $E[X]$ to the expectation of the transformed variable $g(X)$. Specifically, applying $g$ after taking the expectation $E[X]$ produces a value that is less than or equal to taking the expectation of $g(X)$ directly. Because the result holds for every convex function $g$, it establishes a general bound between $g(E[X])$ and $E[g(X)]$.

## Gas laws

By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. In other words, as the molar mass of a gas increases, its rate of effusion decreases in proportion to the reciprocal of the square root of that molar mass. Conversely, a gas with a smaller molar mass has a larger value for the reciprocal of the square root of its molar mass, so its rate of effusion is greater. If we denote the rate of effusion by $r$ and the molar mass by $M$, this inverse proportionality can be written directly as a mathematical relation.

$$
r \propto \frac{1}{\sqrt{M}}
$$

From this relation, comparing two gases with different molar masses shows that the ratio of their effusion rates equals the inverse ratio of the square roots of their molar masses. This relationship characterizes how molar mass governs the rate of effusion. Moving from effusion to the equation of state of gases, the ideal gas law can be modified to account for real molecular properties. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. One correction term accounts for the attractive forces acting between molecules, while the other correction term accounts for the finite volume occupied by the molecules themselves. Together, these two terms adjust the ideal gas law so that it reflects both intermolecular attractions and molecular volume. To quantify how much a real gas differs from the ideal model, we use a dedicated ratio. The compressibility factor $Z = PV/(nRT)$ equals $1$ for an ideal gas, and its departure from $1$ measures how far a real gas deviates from ideal behaviour.

$$
Z = \frac{PV}{nRT}
$$

When a gas behaves ideally, the product $PV$ equals $nRT$, which gives $Z = 1$ directly from the definition. When a gas does not behave ideally, $PV$ differs from $nRT$, so $Z$ departs from $1$. The greater the difference between $Z$ and $1$, the further the real gas deviates from ideal behaviour. In this way, the compressibility factor provides a direct measure of non-ideal behaviour relative to the ideal gas reference value of $1$.

## Estimators

An estimator $\hat{\theta}$ is unbiased when its expectation equals the parameter being estimated, written as $E(\hat{\theta}) = \theta$. In other words, the expected value of an unbiased estimator matches the target parameter $\theta$ exactly. When $E(\hat{\theta}) \neq \theta$, the estimator does not satisfy this condition and is therefore biased. A concrete instance of this distinction arises with the sample standard deviation. The sample standard deviation $S$, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation $\sigma$. Thus, taking the square root of the sample variance with denominator $n - 1$ yields an estimator $S$ whose expectation does not equal the population standard deviation $\sigma$, so $E(S) \neq \sigma$. By the condition for unbiasedness, $S$ is not an unbiased estimator of $\sigma$. The following key points summarize these properties of estimators along with the notion of sufficiency:

- An estimator $\hat{\theta}$ is unbiased when $E(\hat{\theta}) = \theta$, meaning its expectation equals the parameter being estimated.
- The sample standard deviation $S$, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation $\sigma$.
- A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$, given $T(X)$, does not depend on $\theta$.

Sufficiency captures a different relationship between a statistic and the parameter $\theta$. Specifically, a statistic $T(X)$ is sufficient for $\theta$ when the conditional distribution of the sample $X$, given the statistic $T(X)$, does not depend on $\theta$. Stated differently, once the value of $T(X)$ is given, the conditional distribution of the sample $X$ is free of $\theta$. Together, unbiasedness and sufficiency characterize distinct aspects of how estimators and statistics relate to the parameter being estimated.

## Supremum

To study bounds of a set $A$, we begin with the notion of an upper bound. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In symbols, a number $u$ is an upper bound of $A$ when $a \le u$ holds for every $a \in A$. When we consider the supremum of a set, a fundamental property is its uniqueness. A set has at most one supremum. That is, a set cannot have two distinct suprema, so if a supremum exists, it is uniquely determined. Moreover, the supremum of a set need not belong to the set; the open interval $(0, 1)$ has supremum $1$. Here, $1$ is the supremum of $(0, 1)$ even though $1 \notin (0, 1)$. This shows that the supremum of a set $A$ does not have to be an element of $A$ itself. The key points concerning bounds, the supremum, and the infimum are summarized below.

- An upper bound of a set $A$ is a number $u$ such that $a \le u$ for every $a \in A$.
- A set has at most one supremum, meaning that its supremum, when it exists, is unique.
- The supremum of a set need not belong to the set, as illustrated by the open interval $(0, 1)$, which has supremum $1$.
- The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$.

Alongside upper bounds and the supremum, we also consider lower bounds and the infimum of $A$. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. In other words, a number $l$ is a lower bound of $A$ when $l \le a$ for every $a \in A$, and the infimum of $A$ is the greatest among all such lower bounds $l$.
