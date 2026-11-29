## Expectation

The variance is the expectation of the squared deviation from the mean. For a random variable $X$ with mean $\mu$, this quantity is written as $\text{Var}(X) = E[(X - \mu)^2]$.

$$
\text{Var}(X) = E[(X - \mu)^2]
$$

In other words, the variance is the expected value of the square of the difference between the random variable and its mean. To examine how two random variables behave together, we next consider the variance of their sum. The variance of a sum of two random variables $X$ and $Y$ is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.

$$
\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
$$

This formula states that the variance of the sum equals the sum of the individual variances plus twice the covariance between the two variables. Thus, the covariance term captures the joint contribution of $X$ and $Y$ to the variance of their sum. This leads naturally to a scaled measure of that relationship, the correlation coefficient. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. Denoting the correlation coefficient by $\rho$, the covariance by $\text{Cov}(X, Y)$, and the standard deviations by $\sigma_X$ and $\sigma_Y$, this relationship is expressed as $\rho = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$.

$$
-1 \le \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y} \le 1
$$

In other words, dividing the covariance by the product of the two standard deviations yields a value bounded below by $-1$ and above by $1$. Together, these three facts connect the expectation of squared deviations, the variance of a sum, and the bounded correlation coefficient.

## Expectation

For constants $a$ and $b$, the variance of the linear transformation $aX + b$ satisfies $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant $b$ does not change the variance. Scaling the random variable $X$ by a constant $a$ multiplies its variance by $a^2$, while shifting $aX$ by $b$ leaves the variance unchanged. In particular, when $a = 1$, this relation gives $\text{Var}(X + b) = \text{Var}(X)$, which restates that adding a constant has no effect on the variance. This property is central to the study of how linear transformations affect dispersion. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Using $E$ for expectation, this means that the covariance of $X$ and $Y$ is $E[(X - E[X])(Y - E[Y])]$. Equivalently, one takes the deviation $X - E[X]$ of $X$ from its mean and the deviation $Y - E[Y]$ of $Y$ from its mean, multiplies them together, and then takes the expectation of that product.

| Concept | Statement or Formula | Key Feature |
| :--- | :--- | :--- |
| Variance of $aX + b$ | $\text{Var}(aX + b) = a^2 \text{Var}(X)$ | Adding a constant $b$ does not change the variance |
| Covariance of $X$ and $Y$ | $E[(X - E[X])(Y - E[Y])]$ | Expectation of the product of each variable's deviation from its mean |
| Jensen's inequality | $g(E[X]) \le E[g(X)]$ | Holds for every convex function $g$ |

Finally, expectation interacts with convex functions through a fundamental inequality. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is less than or equal to the expectation of $g(X)$. This relation holds universally whenever $g$ is convex, comparing the function evaluated at the mean with the mean of the transformed variable.

## Expectation

The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In other words, each possible value that the variable can take is multiplied by the probability of that value, and those products are summed together. If $X$ denotes a discrete random variable taking values $x$ with probabilities $P(X = x)$, its expectation $E[X]$ is given by $\sum_x x P(X = x)$. This weighted sum expresses the expectation directly in terms of the values of the variable and their corresponding probabilities. A central property of expectation is that it is linear. Specifically, for any random variables $X$ and $Y$ and any constants $a$ and $b$, the expectation satisfies $E[aX + bY] = aE[X] + bE[Y]$. Stated in words, the expectation of a linear combination of random variables equals the same linear combination of their individual expectations. Setting $b = 0$ shows that scaling a variable by a constant $a$ scales its expectation by $a$, giving $E[aX] = aE[X]$. Setting $a = 1$ and $b = 1$ shows that the expectation of a sum is the sum of the expectations, giving $E[X + Y] = E[X] + E[Y]$. When considering two random variables together, independence and covariance are connected in only one direction. Independent variables have zero covariance, but zero covariance does not imply independence. That is, if two random variables are independent, their covariance is necessarily equal to zero. However, observing that two variables have zero covariance is not enough to conclude that they are independent. Knowing that covariance is zero therefore does not guarantee independence between the variables.

## Expectation

Expectation is a central concept in the study of random variables. For a continuous random variable $X$ with probability density $f(x)$, the expectation of $X$ is the integral over the whole real line of $x$ times the probability density. In formal notation, this expectation is written as $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$. In other words, multiplying each value $x$ by the probability density at $x$ and integrating across all real numbers yields the expectation of the continuous random variable. When another random variable $Y$ is also present, the expectation of $X$ can be expressed through the conditional expectation of $X$ given $Y$. By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$: $E[X] = E[E[X \mid Y]]$. This identity relates the overall expectation of $X$ directly to the expectation of its conditional expectation. The key points of this section can be summarized as follows:

- The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density, $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$.
- By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectation of $X$ given $Y$, written $E[X] = E[E[X \mid Y]]$.
- By Chebyshev's inequality, for any positive $t$, the probability that $X$ deviates from its mean by at least $t$ is at most $\operatorname{Var}(X)$ divided by $t^2$.

Finally, Chebyshev's inequality gives an upper bound on how far a random variable $X$ can deviate from its mean. For any positive $t$, the probability that $X$ deviates from its mean $E[X]$ by at least $t$ is at most $\operatorname{Var}(X)$ divided by $t^2$. In symbols, this bound is stated as $P(|X - E[X]| \ge t) \le \frac{\operatorname{Var}(X)}{t^2}$ for $t > 0$. Together, these three results describe how expectation is computed for a continuous random variable, how it behaves under conditioning, and how deviations from the mean are bounded.
