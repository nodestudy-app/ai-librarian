## Expectation

The variance of a random variable is the expectation of the squared deviation from the mean. In formal notation, for a random variable $X$ with mean $\mathbb{E}[X]$, this quantity is written as follows.

$$
\mathrm{Var}(X) = \mathbb{E}\left[(X - \mathbb{E}[X])^2\right]
$$

This definition measures how far the values of $X$ spread out from its average value by squaring each difference before taking the expectation. To find the variance of the sum of two random variables $X$ and $Y$, we apply the same definition to the combined variable $X + Y$. The variance of $X + Y$ is therefore the expectation of the squared deviation of $X + Y$ from its mean.

$$
\mathrm{Var}(X + Y) = \mathbb{E}\left[((X + Y) - \mathbb{E}[X + Y])^2\right]
$$

Expanding the square produces the squared deviation of $X$, the squared deviation of $Y$, and twice the product of their deviations. Thus, the variance of a sum is $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$.

$$
\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)
$$

This relationship shows that the variance of a sum depends not only on the individual variances, but also on the covariance term $\mathrm{Cov}(X, Y)$. When $X$ and $Y$ are independent variables, they have zero covariance, so $\mathrm{Cov}(X, Y) = 0$. In that case, the covariance term vanishes from the formula for the variance of the sum. However, the converse does not hold: zero covariance does not imply independence. Two variables can have $\mathrm{Cov}(X, Y) = 0$ while still failing to be independent. Therefore, independent variables have zero covariance, but zero covariance does not imply independence.

## Expectation

The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In formal notation, if a discrete random variable $X$ takes values $x$ with corresponding probabilities $P(X = x)$, its expectation is written as $E[X] = \sum_x x P(X = x)$. Each possible value $x$ is multiplied by the probability $P(X = x)$ that the variable takes that value, and these products are summed over all possible values. This weighted sum represents the mean of the discrete random variable $X$. Understanding this expectation is essential because it provides the foundation for measuring how two random variables vary together. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Denoting the mean of $X$ by $\mu_X$ and the mean of $Y$ by $\mu_Y$, the deviation of each variable from its mean is given by $X - \mu_X$ and $Y - \mu_Y$, respectively. The covariance, written as $\operatorname{Cov}(X, Y)$, is therefore defined by the formula $\operatorname{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$. In other words, one takes the difference between each variable and its mean, multiplies those two deviations together, and then computes the expectation of that product. While covariance captures this joint variation, it can be scaled by the standard deviations of the individual variables to obtain a bounded measure. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. If $\sigma_X$ and $\sigma_Y$ denote the standard deviations of $X$ and $Y$, the correlation coefficient $\rho_{X,Y}$ is expressed as $\rho_{X,Y} = \frac{\operatorname{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Substituting the definition of covariance into this ratio gives $\rho_{X,Y} = \frac{E[(X - \mu_X)(Y - \mu_Y)]}{\sigma_X \sigma_Y}$. Because of this normalization by the product $\sigma_X \sigma_Y$, the resulting value $\rho_{X,Y}$ is always constrained to the interval $-1 \le \rho_{X,Y} \le 1$. Together, these three concepts build from the expectation of a single discrete variable to the covariance and correlation between two variables.

## Expectation

The study of expectation brings together several core relationships that describe the average behavior of random variables. By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X \mid Y]]$. In other words, taking the expected value of $X$ directly produces the same result as first taking its conditional expectation given $Y$ and then taking the expectation of that quantity. This relationship links the unconditional mean of $X$ to its conditional mean with respect to another variable $Y$. The following key points summarize the main results for this section:

- By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectation of $X$ given $Y$, so $E[X] = E[E[X \mid Y]]$.
- The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density.
- By Chebyshev's inequality, for any positive $t$, the probability that $X$ deviates from its mean by at least $t$ is at most $\operatorname{Var}(X)$ divided by $t^2$.

Specifically, the expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. Every value $x$ across the entire real line contributes to this integral in proportion to the probability density at $x$. Beyond computing the mean itself, we can also bound how far a random variable can stray from its mean. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\operatorname{Var}(X)$ divided by $t^2$. Equivalently, for any $t > 0$, the chance that $X$ lies at a distance of $t$ or more from its mean cannot exceed $\operatorname{Var}(X) / t^2$. Together, these three results characterize how expectation is computed, conditioned, and used to bound deviations from the mean.

## Expectation

Expectation is linear, meaning that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.

$$
E[aX + bY] = aE[X] + bE[Y]
$$

In other words, the expectation of a weighted sum of $X$ and $Y$ equals the same weighted sum of their individual expectations. Scaling $X$ by $a$ and $Y$ by $b$ before taking the expectation therefore yields the same result as taking $E[X]$ and $E[Y]$ first, scaling them by $a$ and $b$, and adding the two terms together. While expectation distributes over linear combinations, it behaves differently under convex functions. By Jensen's inequality, for every convex function $g$, $g(E[X]) \leq E[g(X)]$.

$$
g(E[X]) \leq E[g(X)]
$$

Stated in words, applying a convex function $g$ to the expectation of $X$ produces a value that is less than or equal to the expectation of $g(X)$. Thus, evaluating $g$ at $E[X]$ never exceeds the expected value of $g(X)$ for any convex function $g$. Having seen how expectation behaves under linear combinations and convex functions, we can also state how variance behaves under a linear transformation. For constants $a$ and $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, so adding a constant does not change the variance.

$$
\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)
$$

Multiplying $X$ by the constant $a$ scales the variance by $a^2$, whereas the additive constant $b$ drops out completely. Adding a constant $b$ to $aX$ therefore leaves the variance unchanged at $a^2 \operatorname{Var}(X)$.
