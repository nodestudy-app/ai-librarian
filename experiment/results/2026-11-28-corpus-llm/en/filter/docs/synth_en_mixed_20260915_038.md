## Limiting reagent

The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance. In symbolic notation, this relationship is written as $n = m / M$, where $n$ is the amount of substance in moles, $m$ is the mass of the sample, and $M$ is the molar mass of the substance. Equivalently, dividing the sample mass by the molar mass yields the number of moles present in the sample. From this relation, it also follows that the mass of a sample equals the amount of substance in moles multiplied by its molar mass, or $m = n \cdot M$. Similarly, the molar mass of the substance can be expressed as the mass of the sample divided by the amount of substance in moles, $M = m / n$. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. Using symbols, if $n_{\text{left}}$ denotes the remaining amount of excess reagent, $n_{\text{initial}}$ denotes its initial amount, and $n_{\text{reacted}}$ denotes the amount that reacts with all of the limiting reagent, then $n_{\text{left}} = n_{\text{initial}} - n_{\text{reacted}}$. In other words, subtracting the quantity consumed by the limiting reagent from the starting quantity gives the leftover amount of the excess reagent. It follows directly that the initial amount of the excess reagent is the sum of the amount that reacts and the amount left over, $n_{\text{initial}} = n_{\text{reacted}} + n_{\text{left}}$.

| Quantity | Formula | Description |
| --- | --- | --- |
| Amount of substance | $n = m / M$ | Mass divided by molar mass |
| Excess reagent left over | $n_{\text{left}} = n_{\text{initial}} - n_{\text{reacted}}$ | Initial amount minus amount reacted |
| Percent yield | $\%\,\text{yield} = (\text{actual yield} / \text{theoretical yield}) \times 100$ | Actual yield divided by theoretical yield, times 100 |

The percent yield is the actual yield divided by the theoretical yield, multiplied by 100. In formulaic terms, this is written as $\%\,\text{yield} = (\text{actual yield} / \text{theoretical yield}) \times 100$. Stated differently, one takes the ratio of the actual yield to the theoretical yield and multiplies that ratio by 100 to obtain the percent yield. Rearranging this expression shows that the actual yield equals the theoretical yield multiplied by the percent yield divided by 100. Together, these three relationships connect the moles of a sample, the remaining excess reagent, and the percent yield.

## Estimators

Consider $n$ independent and identically distributed observations, each with variance $\sigma^2$. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$.

$$
\operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}
$$

In this expression, $\bar{X}$ denotes the sample mean of the $n$ observations, and $\sigma^2$ denotes their common variance. Thus, the variance of the sample mean equals the variance $\sigma^2$ divided by $n$. Next, we consider what it means for an estimator to be unbiased. An estimator is unbiased when its expectation equals the parameter being estimated.

$$
E[\hat{\theta}] = \theta
$$

Here, $\hat{\theta}$ represents the estimator, $E[\hat{\theta}]$ represents its expectation, and $\theta$ represents the parameter being estimated. Whenever this equality holds, the estimator is unbiased for that parameter. Finally, we examine the sample standard deviation as an estimator of the population standard deviation. The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation.

$$
s = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2}
$$

Because it is a biased estimator, its expectation does not equal the population standard deviation being estimated.

$$
E[s] \neq \sigma
$$

Therefore, the sample standard deviation $s$, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of $\sigma$.

## Limiting reagent

The limiting reagent is the one consumed first and it sets the maximum amount of product. Because it is exhausted before any other reactant, the reaction cannot continue once the limiting reagent is used up. Consequently, the limiting reagent sets the maximum amount of product that can form. When a reagent is supplied in solution, its quantity must be determined from the properties of that solution. The amount of a solute in solution is the product of its molar concentration and the volume of the solution. In formal notation, the amount of solute $n$ is given by $n = cV$, where $c$ is the molar concentration and $V$ is the volume of the solution. Therefore, knowing both the molar concentration and the volume allows one to find the amount of dissolved reagent available for reaction. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. If $m_{\text{products}}$ denotes the mass of the products formed, $m_{\text{leftover}}$ denotes the mass of the leftover reagent, and $m_{\text{initial}}$ denotes the total mass of the initial reagents, then $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. Thus, the total mass before the reaction and the total mass after the reaction remain equal, even though the limiting reagent is completely consumed and another reagent is left over.

| Concept | Key relationship | Governing condition |
| --- | --- | --- |
| Limiting reagent | Sets the maximum amount of product | Consumed first |
| Solute in solution | $n = cV$ | Product of molar concentration and volume |
| Conservation of mass | $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$ | Closed system |
| Actual yield | Falls below the theoretical yield | Incomplete reactions, side reactions, and isolation losses |

Although the limiting reagent sets the maximum amount of product, the quantity recovered in practice is typically smaller. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product. In other words, if $Y_{\text{actual}}$ is the actual yield and $Y_{\text{theoretical}}$ is the theoretical yield, one generally observes $Y_{\text{actual}} < Y_{\text{theoretical}}$. Together, these factors explain why the recovered amount of product rarely reaches the theoretical maximum.

## Cauchy sequences

In $\mathbb{R}$, every Cauchy sequence converges. This property is equivalent to the completeness of $\mathbb{R}$. In other words, saying that $\mathbb{R}$ is complete means that every Cauchy sequence in $\mathbb{R}$ has a limit in $\mathbb{R}$, and conversely, the convergence of every Cauchy sequence in $\mathbb{R}$ establishes the completeness of $\mathbb{R}$. Thus, within the real numbers, the convergence of all Cauchy sequences and completeness are equivalent. Moving from $\mathbb{R}$ to metric spaces, every closed subset of a complete metric space is itself complete with the same metric. If a metric space is complete and a subset is closed in it, then equipping that subset with the same metric yields a complete space. Completeness is therefore inherited by closed subsets when the metric is kept unchanged. The Cauchy idea also applies to sequences of functions through the Cauchy criterion for uniform convergence. By this criterion, a sequence of functions $(f_n)$ converges uniformly on a set if and only if, for every $\epsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. Equivalently, uniform convergence on a set holds precisely when, given any positive $\epsilon$, one can find an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ holds simultaneously for every $x$ in that set. Because the condition is both necessary and sufficient, it characterizes uniform convergence on the set. Finally, consecutive differences tending to zero is not enough for a sequence to be Cauchy. Even if the difference between successive terms approaches zero, a sequence may still fail to be Cauchy. The partial sums of the harmonic series are a counterexample to the claim that consecutive differences tending to zero suffices. They show that a condition on adjacent terms alone does not guarantee the Cauchy property.
