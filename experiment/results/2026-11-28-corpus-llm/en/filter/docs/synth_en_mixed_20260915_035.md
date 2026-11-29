## Expectation

By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is at most the expectation of $g(X)$. The inequality compares two quantities: the value $g(E[X])$ obtained by first taking the expectation and then applying $g$, and the value $E[g(X)]$ obtained by first applying $g$ and then taking the expectation. Because $g$ is convex, the first quantity never exceeds the second. This relationship holds for every convex function $g$ and provides a fundamental bound involving expectations. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\text{Var}(X)$ divided by $t^2$. In formal notation, for any $t > 0$, $P(|X - E[X]| \ge t) \le \frac{\text{Var}(X)}{t^2}$. This bound limits how likely it is for the distance $|X - E[X]|$ between $X$ and its mean $E[X]$ to be at least $t$. Specifically, the upper bound is given by the ratio of $\text{Var}(X)$ to $t^2$, which is defined whenever $t$ is positive. Thus, Chebyshev's inequality expresses a direct upper limit on the probability of a deviation of size at least $t$ from the mean in terms of $\text{Var}(X)$ and $t^2$. Expectation is linear: $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. This means that the expectation of a linear combination $aX + bY$ equals the same linear combination of the individual expectations $E[X]$ and $E[Y]$. The property holds for any constants $a$ and $b$. In particular, scaling a variable by a constant $a$ scales its expectation by $a$, and adding $bY$ adds $bE[Y]$ to the result. Together, these three properties—Jensen's inequality, Chebyshev's inequality, and linearity—form the core statements about expectation presented here.

## Expectation

The expectation of a discrete random variable is the sum of its values weighted by their probabilities. For a discrete random variable $X$ taking values $x$ with probabilities $P(X = x)$, this quantity is written as $E[X] = \sum_x x P(X = x)$. In other words, each possible value of the discrete random variable is multiplied by its corresponding probability, and these products are summed. Building on the notion of expectation, the variance is the expectation of the squared deviation from the mean. Taking the expectation of this squared deviation gives the variance, $\text{Var}(X) = E[(X - \mu)^2]$. Thus, variance applies the expectation operation to the squared difference between a random variable and its mean.

| Quantity | Verbal description | Formula |
| --- | --- | --- |
| Expectation | Sum of values weighted by their probabilities | $E[X] = \sum_x x P(X = x)$ |
| Variance | Expectation of the squared deviation from the mean | $\text{Var}(X) = E[(X - \mu)^2]$ |
| Correlation coefficient | Covariance divided by the product of the standard deviations | $\rho_{X,Y} = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$ |

While variance describes a single random variable, the correlation coefficient relates two random variables. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. Using $\text{Cov}(X, Y)$ for the covariance and $\sigma_X$ and $\sigma_Y$ for the standard deviations of $X$ and $Y$, the correlation coefficient is $\rho_{X,Y} = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Regardless of the variables considered, this ratio satisfies $-1 \le \rho_{X,Y} \le 1$. Together, these three quantities—expectation, variance, and the correlation coefficient—form a connected set of definitions.

## Expectation

The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. In formal notation, if $f(x)$ denotes the probability density, this expectation is written as $\int_{-\infty}^{\infty} x f(x)\,dx$. For constants $a$ and $b$, the variance satisfies $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, so adding a constant does not change the variance. Specifically, when $a = 1$, the formula gives $\operatorname{Var}(X + b) = 1^2 \operatorname{Var}(X) = \operatorname{Var}(X)$, confirming that shifting by $b$ leaves the variance unchanged. Meanwhile, scaling $X$ by $a$ multiplies the variance by $a^2$. Independent variables have zero covariance, but zero covariance does not imply independence. That is, independence guarantees that the covariance is $0$, whereas a covariance of $0$ is not enough to conclude that the variables are independent. Because the converse fails, zero covariance is strictly weaker than independence. The table below organizes these three properties and their mathematical expressions.

| Concept | Statement | Key Expression |
| :--- | :--- | :--- |
| Continuous expectation | Integral over the whole real line of $x$ times the probability density | $\int_{-\infty}^{\infty} x f(x)\,dx$ |
| Variance under linear transformation | Scaling by $a$ multiplies variance by $a^2$, while adding $b$ leaves it unchanged | $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ |
| Covariance and independence | Independence implies zero covariance, but the converse does not hold | $\operatorname{Cov}(X, Y) = 0$ |

Together, these results summarize how expectation, variance under linear transformations, and the relationship between covariance and independence behave.

## Expectation

By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X | Y]]$. In other words, taking the expectation of the conditional expectation of $X$ given $Y$ recovers the expectation of $X$ itself.

$$
E[X] = E[E[X | Y]]
$$

This relationship expresses $E[X]$ by first conditioning on $Y$ and then taking the expectation of the resulting conditional expectation. Turning to the joint behavior of $X$ and $Y$, the covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. That is, for $X$ and $Y$, we consider the deviation of $X$ from its mean and the deviation of $Y$ from its mean, multiply these two deviations together, and take the expectation of their product. This quantity is denoted by $\text{Cov}(X, Y)$. Using covariance, we can express the variance of the sum of $X$ and $Y$. The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
$$

Thus, the variance of $X + Y$ equals the variance of $X$ plus the variance of $Y$ plus twice the covariance of $X$ and $Y$. Together, these expressions connect the expectation of $X$ via conditioning on $Y$, the covariance of $X$ and $Y$, and the variance of their sum.
