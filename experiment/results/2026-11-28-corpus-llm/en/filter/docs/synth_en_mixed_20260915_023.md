## Estimators

An estimator is unbiased when its expectation equals the parameter being estimated. In formal notation, if $\hat{\theta}$ is an estimator of a parameter $\theta$, then $\hat{\theta}$ is unbiased when $E[\hat{\theta}] = \theta$. Stated differently, the expected value of an unbiased estimator matches the true parameter value rather than differing from it. This property provides a direct way to compare an estimator's expectation with the target parameter. Another key property concerns how an estimator behaves as the sample size increases. An estimator whose mean squared error tends to zero as the sample size grows is consistent. If $\hat{\theta}_n$ denotes an estimator based on a sample of size $n$, this condition means that the mean squared error of $\hat{\theta}_n$ approaches $0$ as $n$ grows. In other words, as more observations are included in the sample, the mean squared error shrinks toward zero, which establishes consistency. When working with the sample mean specifically, its variance follows a simple formula. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2 / n$. If $\bar{X}$ represents the sample mean of $n$ independent and identically distributed observations each having variance $\sigma^2$, then $\operatorname{Var}(\bar{X}) = \sigma^2 / n$. Notice that as the sample size $n$ grows, the ratio $\sigma^2 / n$ decreases, which connects naturally to how estimator behavior changes with sample size.

| Property or Rule | Formal Statement |
| --- | --- |
| Unbiasedness | $E[\hat{\theta}] = \theta$ |
| Consistency | Mean squared error of $\hat{\theta}_n$ tends to $0$ as $n$ grows |
| Variance of the sample mean | $\operatorname{Var}(\bar{X}) = \sigma^2 / n$ for $n$ i.i.d. observations with variance $\sigma^2$ |
| Invariance of maximum likelihood | If $\hat{\theta}$ is the MLE of $\theta$, then $g(\hat{\theta})$ is the MLE of $g(\theta)$ |

Beyond expectation, variance, and mean squared error, maximum likelihood estimators satisfy an invariance property under transformations. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. Thus, whenever $\hat{\theta}$ is the maximum likelihood estimator for $\theta$, applying a function $g$ directly to $\hat{\theta}$ yields the maximum likelihood estimator $g(\hat{\theta})$ for the transformed parameter $g(\theta)$. Together, these four results characterize unbiasedness, consistency, the variance of the sample mean, and the invariance of maximum likelihood.

## Estimators

When estimating the population variance $\sigma^2$ from a sample of size $n$, the choice of denominator determines whether the estimator is unbiased. The sample variance with denominator $n - 1$, denoted $s^2$, is an unbiased estimator of the population variance.

$$
E[s^2] = \sigma^2
$$

By contrast, the sample variance with denominator $n$, denoted $\hat{\sigma}^2$, is biased downward.

$$ E[\hat{\sigma}^2] < \sigma^2 $$

Using $n - 1$ in the denominator corrects this downward bias. A related estimator is the sample standard deviation, $s$, which is defined as the square root of the sample variance with denominator $n - 1$.

$$
s = \sqrt{s^2}
$$

Although $s^2$ is unbiased for $\sigma^2$, the sample standard deviation $s$ is a biased estimator of the population standard deviation $\sigma$.

$$
E[s] \neq \sigma
$$

Thus, unbiasedness for the variance does not carry over to its square root. Beyond examining the bias of specific estimators, we can also construct estimators systematically using the method of moments. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. For a $k$-th moment, this procedure sets the sample moment $m_k$ equal to the population moment $\mu_k(\theta)$ expressed in terms of the unknown parameter $\theta$.

$$
m_k = \mu_k(\theta)
$$

Equating the sample moments to the corresponding population moments gives a system of equations. Solving these equations for the parameters yields the method of moments estimators.

## Estimators

In this section, we examine three foundational ideas concerning estimators, their bias, and their variance.

- The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
- The sample mean is an unbiased estimator of the population mean.
- By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.

The first concept addresses how to choose a parameter value based on the data at hand. Specifically, the maximum likelihood estimator $\hat{\theta}$ is the parameter value $\theta$ that maximizes the likelihood function $L(\theta; x)$ of the observed data $x$. In other words, among all possible parameter values, the maximum likelihood estimator selects the one under which the likelihood function of the observed data attains its highest value. We can express this relationship as $\hat{\theta} = \arg\max_{\theta} L(\theta; x)$. Moving from how an estimator is chosen to how it behaves on average, we consider the sample mean. The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$. This means that the expected value of the sample mean equals the population mean, which is written as $E[\bar{X}] = \mu$. Because its expectation matches the target parameter, the sample mean does not systematically overestimate or underestimate the population mean. Finally, we turn to a result that relates unbiasedness to variance reduction. By the Rao-Blackwell theorem, if $\hat{\theta}$ is an unbiased estimator of $\theta$ and $T$ is a sufficient statistic, then the conditional expectation $E[\hat{\theta} \mid T]$ is also an unbiased estimator of $\theta$ with smaller or equal variance. In formal terms, $E[E[\hat{\theta} \mid T]] = \theta$ and $\text{Var}(E[\hat{\theta} \mid T]) \le \text{Var}(\hat{\theta})$. Thus, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while ensuring that the variance does not increase.

## Estimators

The standard error of an estimator is the standard deviation of its sampling distribution. In other words, if an estimator $\hat{\theta}$ has a sampling distribution, its standard error is the standard deviation of that distribution, written $\text{SE}(\hat{\theta}) = \text{SD}(\hat{\theta})$. Because it is a standard deviation, the standard error characterizes the spread of the estimator's sampling distribution. This quantity is central to the study of estimators. Turning from spread alone to overall distance from the target, the mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. Formally, for an estimator $\hat{\theta}$ and a parameter $\theta$, the mean squared error is given by $\text{MSE}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2]$. Thus, the mean squared error evaluates the expected value of $(\hat{\theta} - \theta)^2$ rather than the standard deviation of $\hat{\theta}$ itself.

| Concept | Definition | Notation |
| --- | --- | --- |
| Standard error | Standard deviation of the estimator's sampling distribution | $\text{SE}(\hat{\theta}) = \text{SD}(\hat{\theta})$ |
| Mean squared error | Expectation of the squared difference between the estimator and the parameter | $\text{MSE}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2]$ |
| Sufficiency | Conditional distribution of the sample given the statistic does not depend on the parameter | $P(X \mid T(X), \theta) = P(X \mid T(X))$ |

A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. If $X$ denotes the sample, $T(X)$ denotes the statistic, and $\theta$ denotes the parameter, this condition means that the conditional distribution of $X$ given $T(X)$ is free of $\theta$. In this way, once the value of the sufficient statistic $T(X)$ is known, the distribution of the sample $X$ carries no dependence on $\theta$.
