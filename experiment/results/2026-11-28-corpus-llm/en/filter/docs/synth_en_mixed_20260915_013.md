## Estimators

The study of estimators begins with how their accuracy behaves as more data become available. An estimator whose mean squared error tends to zero as the sample size grows is consistent. If $\hat{\theta}_n$ denotes an estimator based on a sample of size $n$, this means that $\hat{\theta}_n$ is consistent whenever its mean squared error approaches zero as $n$ increases.

$$
\operatorname{MSE}(\hat{\theta}_n) \to 0 \quad \text{as } n \to \infty
$$

In other words, consistency requires the mean squared error of the estimator to vanish in the limit of a growing sample size. To examine how sample size affects variability, consider the sample mean of $n$ independent and identically distributed observations, each with variance $\sigma^2$. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$. Writing $\bar{X}_n$ for this sample mean, its variance takes the following form.

$$
\operatorname{Var}(\bar{X}_n) = \frac{\sigma^2}{n}
$$

Because $n$ appears in the denominator, the variance $\sigma^2 / n$ decreases as the sample size $n$ grows and tends to zero as $n$ approaches infinity. Beyond how an estimator behaves as the sample size increases, one also considers how a statistic captures information about a parameter from the sample. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. If $X$ denotes the sample, $T(X)$ denotes the statistic, and $\theta$ denotes the parameter, then $T(X)$ is sufficient for $\theta$ when the conditional distribution of $X$ given $T(X)$ is free of $\theta$.

$$
P(X \mid T(X) = t, \theta) = P(X \mid T(X) = t)
$$

Once the value of a sufficient statistic is known, the remaining distribution of the sample carries no further dependence on the parameter.

## Estimators

The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. If $\hat{\theta}$ is an estimator of a parameter $\theta$, its mean squared error is written as $\operatorname{MSE}(\hat{\theta}) = \mathbb{E}[(\hat{\theta} - \theta)^2]$. In this expression, the difference $\hat{\theta} - \theta$ measures the deviation of the estimator from the parameter. Squaring that deviation ensures that both positive and negative differences contribute positively to the expectation. Taking the expected value then summarizes the average squared distance between $\hat{\theta}$ and $\theta$. While mean squared error evaluates estimators in general, specific estimators can exhibit bias. In particular, the sample standard deviation, which is the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. Denoting the sample variance with denominator $n - 1$ by $S^2$ and the population standard deviation by $\sigma$, the sample standard deviation is $S = \sqrt{S^2}$. When an estimator is unbiased, it can sometimes be improved without introducing bias. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Suppose $\hat{\theta}$ is an unbiased estimator of $\theta$, and let $T$ be a sufficient statistic. The theorem states that the conditional expectation $\tilde{\theta} = \mathbb{E}[\hat{\theta} \mid T]$ is also an unbiased estimator of $\theta$. Furthermore, the variance of $\tilde{\theta}$ satisfies $\operatorname{Var}(\tilde{\theta}) \le \operatorname{Var}(\hat{\theta})$. Thus, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while never increasing the variance.

## Estimators

The sample variance with denominator $n - 1$ is unbiased. By contrast, the sample variance with denominator $n$ is biased downward. Choosing between $n - 1$ and $n$ in the denominator therefore determines whether the sample variance is unbiased or biased downward. The standard error of an estimator is the standard deviation of its sampling distribution. In other words, the standard error measures the spread of the estimator's sampling distribution by taking its standard deviation. Another central concept in estimation is the maximum likelihood estimator, which is defined through the likelihood function. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. Equivalently, if $\theta$ denotes the parameter, the maximum likelihood estimator $\hat{\theta}$ is the value of $\theta$ at which the likelihood function of the observed data attains its maximum. Once the maximum likelihood estimator $\hat{\theta}$ of $\theta$ is known, it can be carried over to functions of $\theta$. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. This invariance property means that applying a function $g$ to the maximum likelihood estimator $\hat{\theta}$ yields the maximum likelihood estimator of the transformed parameter $g(\theta)$. The main points about these estimators can be summarized as follows:

- The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ is biased downward.
- The standard error of an estimator is the standard deviation of its sampling distribution.
- The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
- By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$.

Together, these four properties describe the bias of the sample variance, the definition of the standard error, the definition of the maximum likelihood estimator, and the invariance of maximum likelihood under transformations $g(\theta)$.

## Estimators

An estimator is unbiased when its expectation equals the parameter being estimated. In formal notation, if $\hat{\theta}$ is an estimator of a parameter $\theta$, then $\hat{\theta}$ is unbiased when $E[\hat{\theta}] = \theta$. This condition means that the expected value of the estimator matches the target parameter. When $E[\hat{\theta}] = \theta$ holds, the estimator satisfies the definition of unbiasedness. The sample mean is an unbiased estimator of the population mean. If $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property is written as $E[\bar{X}] = \mu$. Because its expectation equals the population mean, the sample mean meets the condition for being an unbiased estimator. Thus, the sample mean serves as an unbiased estimator of the parameter $\mu$. The table below organises these concepts and the estimation method.

| Concept or Method | Description | Formal Expression |
| --- | --- | --- |
| Unbiased estimator | Expectation equals the parameter being estimated | $E[\hat{\theta}] = \theta$ |
| Sample mean | Unbiased estimator of the population mean | $E[\bar{X}] = \mu$ |
| Method of moments | Equates sample moments to population moments and solves | $\hat{\mu}_k = \mu_k$ |

The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. In this approach, each sample moment is set equal to its corresponding population moment. Solving the resulting system of equations yields the parameter estimates. By matching sample moments to population moments and solving for the unknowns, the method of moments provides a direct way to estimate parameters.
