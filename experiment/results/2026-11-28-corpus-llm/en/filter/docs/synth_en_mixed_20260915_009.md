## Expectation

By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X | Y]]$.

$$
E[X] = E[E[X | Y]]
$$

In other words, taking the expectation of the conditional expectation of $X$ given $Y$ recovers the expectation of $X$ itself. This relationship expresses $E[X]$ by first conditioning on $Y$ and then taking the expectation over $Y$. To examine how two variables vary together around their expectations, we turn to covariance. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Using $E[X]$ and $E[Y]$ for the means of $X$ and $Y$, the deviation of $X$ from its mean is $X - E[X]$, and the deviation of $Y$ from its mean is $Y - E[Y]$. Multiplying these two deviations together and taking the expectation gives the formula for the covariance of $X$ and $Y$.

$$
\operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]
$$

Thus, the covariance of $X$ and $Y$ measures the expected product of their respective deviations from their means. A closely related quantity arises when we consider the deviation of a single variable from its mean. The variance is the expectation of the squared deviation from the mean. For a variable $X$ with mean $E[X]$, the deviation from its mean is $X - E[X]$, and squaring this deviation yields $(X - E[X])^2$. Taking the expectation of this squared deviation gives the variance of $X$.

$$
\operatorname{Var}(X) = E[(X - E[X])^2]
$$

Notice that setting $Y = X$ in the product $(X - E[X])(Y - E[Y])$ produces $(X - E[X])(X - E[X])$, which equals $(X - E[X])^2$. Therefore, taking the expectation of that product gives $E[(X - E[X])^2]$, showing that the variance of $X$ is the covariance of $X$ with itself.

## Expectation

Expectation interacts with functions and algebraic transformations in structured ways. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, applying a convex function to the expectation of $X$ yields a value that is at most the expectation of $g(X)$. This inequality relates the value of $g$ at the expectation $E[X]$ to the expected value of the transformed variable $g(X)$.

- For every convex function $g$, Jensen's inequality gives $g(E[X]) \le E[g(X)]$.
- For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance.
- Independent variables have zero covariance, but zero covariance does not imply independence.

Turning to how variance behaves under linear changes, consider scaling a variable $X$ by a constant $a$ and shifting it by a constant $b$. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Specifically, if $a = 1$, then $\text{Var}(X + b) = 1^2 \text{Var}(X) = \text{Var}(X)$, which shows directly that adding $b$ leaves the variance unchanged. Meanwhile, multiplying $X$ by $a$ scales the variance by $a^2$. Finally, covariance and independence are related, though they are not equivalent. Independent variables have zero covariance, but zero covariance does not imply independence. Thus, if two variables are independent, their covariance is zero. However, knowing that two variables have zero covariance is not enough to conclude that they are independent.

## Expectation

The variance of a sum of two random variables is given by $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$. In other words, the variance of $X + Y$ equals the sum of the individual variances $\mathrm{Var}(X)$ and $\mathrm{Var}(Y)$ together with twice the covariance $\mathrm{Cov}(X, Y)$. This identity expresses how the variance of the sum depends on the individual variances and the covariance between $X$ and $Y$. Notice that $\mathrm{Var}(X + Y)$ is not simply $\mathrm{Var}(X) + \mathrm{Var}(Y)$ in general, because the term $2\mathrm{Cov}(X, Y)$ must also be included. Thus, $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$, and $\mathrm{Cov}(X, Y)$ determine $\mathrm{Var}(X + Y)$ through this formula. Closely related to covariance is the correlation coefficient, which is the covariance divided by the product of the standard deviations. Using $\mathrm{Cov}(X, Y)$ for the covariance and $\sigma_X$ and $\sigma_Y$ for the standard deviations of $X$ and $Y$, the correlation coefficient is $\rho = \frac{\mathrm{Cov}(X, Y)}{\sigma_X \sigma_Y}$. A key property of this ratio is that it always lies between $-1$ and $1$, meaning $-1 \le \rho \le 1$. In other words, dividing the covariance by the product of the standard deviations produces a value bounded below by $-1$ and above by $1$. This boundedness holds for the correlation coefficient whenever it is formed from the covariance and the standard deviations. Turning to a single continuous random variable, its expectation is the integral over the whole real line of $x$ times the probability density. If $f(x)$ denotes the probability density of the continuous random variable $X$, then its expectation is written as $E[X] = \int_{-\infty}^{\infty} x f(x)\,dx$. Here the integration runs over the entire real line, from $-\infty$ to $\infty$, and the integrand is the product of $x$ and the probability density $f(x)$. Stated once more, to obtain the expectation of a continuous random variable, one multiplies $x$ by the probability density and integrates over all real values. Together, these three results describe the variance of a sum, the correlation coefficient, and the expectation of a continuous random variable.

## Expectation

The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In other words, each possible value of the discrete random variable is multiplied by the probability that the variable takes that value, and these products are summed together. For a discrete random variable $X$ taking values $x$ with probabilities $P(X = x)$, its expectation $E[X]$ is given by $\sum_{x} x P(X = x)$. This weighted sum combines all values of $X$ according to their respective probabilities. Having established how the expectation of a single discrete random variable is formed, we can next examine how expectation behaves when variables are scaled and combined. Expectation is linear, meaning that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. This property states that the expectation of a linear combination of two random variables $X$ and $Y$ equals the same linear combination of their individual expectations. Specifically, multiplying $X$ by a constant $a$ and $Y$ by a constant $b$ before taking the expectation of their sum produces the same result as multiplying $E[X]$ by $a$, multiplying $E[Y]$ by $b$, and adding the two resulting terms. Because $a$ and $b$ can be any constants, this linearity relation holds regardless of the specific constant values chosen. While expectation describes this weighted average and its linear combinations, we can also bound how far a random variable deviates from its mean. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\operatorname{Var}(X)$ divided by $t^2$. In formal notation, for any $t > 0$, this inequality states that $P(|X - E[X]| \ge t) \le \operatorname{Var}(X) / t^2$. Here, the deviation of $X$ from its mean is measured by the absolute difference $|X - E[X]|$, and the probability that this difference is at least $t$ cannot exceed the ratio $\operatorname{Var}(X) / t^2$. Equivalently, the bound $\operatorname{Var}(X) / t^2$ places an upper limit on how likely it is for $X$ to lie at a distance of $t$ or more from its mean when $t$ is positive.
