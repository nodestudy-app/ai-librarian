## Estimators

Estimators are central to statistical analysis, and several core properties describe how they behave. First, an estimator is unbiased when its expectation equals the parameter being estimated. If $\hat{\theta}$ denotes an estimator of a parameter $\theta$, this condition is written as $E(\hat{\theta}) = \theta$. In other words, the expected value of an unbiased estimator matches the target parameter $\theta$ itself. Next, we consider how the variance of the sample mean behaves as the sample size $n$ changes. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$. Writing $\bar{X}$ for the sample mean, this property states that $\text{Var}(\bar{X}) = \sigma^2 / n$. Thus, for $n$ independent and identically distributed observations each having variance $\sigma^2$, dividing $\sigma^2$ by $n$ gives the variance of $\bar{X}$.

- An estimator $\hat{\theta}$ is unbiased when $E(\hat{\theta}) = \theta$.
- The sample mean $\bar{X}$ of $n$ independent and identically distributed observations with variance $\sigma^2$ has variance $\sigma^2 / n$.
- An estimator whose mean squared error tends to zero as the sample size grows is consistent.
- By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$.

Beyond unbiasedness and the variance of the sample mean, consistency describes how an estimator behaves as more observations are collected. An estimator whose mean squared error tends to zero as the sample size grows is consistent. If $\text{MSE}(\hat{\theta}) \to 0$ as $n \to \infty$, then $\hat{\theta}$ is a consistent estimator of $\theta$. In this way, consistency is characterized by the mean squared error approaching zero as the sample size increases. Finally, maximum likelihood estimation satisfies an invariance property under transformations of the parameter. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. That is, applying a function $g$ to the maximum likelihood estimator $\hat{\theta}$ yields the maximum likelihood estimator of the transformed parameter $g(\theta)$. Together, unbiasedness, the variance of the sample mean, consistency, and the invariance of maximum likelihood form the key points summarized above.

## Estimators

The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. In formal notation, for an estimator $\hat{\theta}$ of a parameter $\theta$, the mean squared error is written as $E[(\hat{\theta} - \theta)^2]$. This quantity represents the expected value of the square of the difference $\hat{\theta} - \theta$. Evaluating this expectation expresses how the estimator relates to the target parameter. The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. If $S^2$ denotes the sample variance computed with denominator $n - 1$, then the sample standard deviation is $S = \sqrt{S^2}$. When $S$ is used to estimate the population standard deviation $\sigma$, the resulting estimator is biased. Even though the sample variance uses $n - 1$ in its denominator, taking its square root yields a biased estimator of $\sigma$. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. Under this approach, each sample moment is set equal to its matching population moment. Solving the resulting system of equations produces the parameter estimates.

| Concept | Description | Key Expression |
| :--- | :--- | :--- |
| Mean squared error | Expectation of the squared difference between estimator and parameter | $E[(\hat{\theta} - \theta)^2]$ |
| Sample standard deviation | Square root of sample variance with denominator $n - 1$; biased for $\sigma$ | $S = \sqrt{S^2}$ |
| Method of moments | Equating sample moments to population moments and solving | Sample moment = Population moment |

Together, these three facts describe how an estimator's squared error is formulated, how the sample standard deviation behaves as a biased estimator, and how the method of moments constructs parameter estimates.

## Estimators

In the study of estimators, unbiasedness is a central property. The sample mean is an unbiased estimator of the population mean. In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, then $E[\bar{X}] = \mu$. This means that the expected value of the sample mean equals the population mean. Consequently, the sample mean does not systematically overestimate or underestimate the population mean. When an unbiased estimator is already available, it can be refined using a sufficient statistic. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Let $\hat{\theta}$ be an unbiased estimator of $\theta$ and let $T$ be a sufficient statistic, so that the improved estimator is $E[\hat{\theta} \mid T]$. This new estimator remains unbiased, meaning $E[E[\hat{\theta} \mid T]] = \theta$. At the same time, its variance satisfies $\operatorname{Var}(E[\hat{\theta} \mid T]) \le \operatorname{Var}(\hat{\theta})$. Thus, conditioning on a sufficient statistic preserves unbiasedness while never increasing the variance of the estimator.

- The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$, so $E[\bar{X}] = \mu$.
- By the Rao-Blackwell theorem, conditioning an unbiased estimator $\hat{\theta}$ on a sufficient statistic $T$ yields an unbiased estimator $E[\hat{\theta} \mid T]$ with variance less than or equal to that of $\hat{\theta}$.
- The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ is biased downward.

The choice of denominator also matters when estimating variance. The sample variance with denominator $n - 1$ is unbiased; with denominator $n$ it is biased downward. Specifically, if $S^2 = \frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2$ denotes the sample variance with denominator $n - 1$ and $\sigma^2$ denotes the population variance, then $E[S^2] = \sigma^2$. By contrast, the version with denominator $n$, given by $\hat{\sigma}^2 = \frac{1}{n} \sum_{i=1}^{n} (X_i - \bar{X})^2$, has expectation $E[\hat{\sigma}^2] < \sigma^2$. Therefore, dividing by $n$ yields an estimator whose expected value is strictly below the population variance, whereas dividing by $n - 1$ removes this downward bias.

## Estimators

A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. In formal notation, let $X$ denote the sample, $\theta$ denote the parameter, and $T(X)$ denote the statistic. Sufficiency means that the conditional distribution of $X$ given $T(X) = t$, written $P(X = x \mid T(X) = t)$, is the same for every value of $\theta$. In other words, once the value of $T(X)$ is known, the distribution of the remaining variation in the sample $X$ carries no dependence on $\theta$. The standard error of an estimator is the standard deviation of its sampling distribution. If $\hat{\theta}$ is an estimator of $\theta$, then $\hat{\theta}$ has a sampling distribution, and its standard error $\operatorname{SE}(\hat{\theta})$ is the standard deviation of that distribution.

$$\operatorname{SE}(\hat{\theta}) = \operatorname{SD}(\hat{\theta})$$

Thus, the standard error measures the spread of the sampling distribution of the estimator $\hat{\theta}$. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. Given observed data $x$ and a likelihood function $L(\theta; x)$ for the parameter $\theta$, the maximum likelihood estimator $\hat{\theta}_{\mathrm{MLE}}$ is the value of $\theta$ at which $L(\theta; x)$ attains its maximum.

$$
\hat{\theta}_{\mathrm{MLE}} = \arg\max_{\theta} L(\theta; x)
$$

In this way, the maximum likelihood estimator selects the parameter value that makes the observed data most likely under the likelihood function.
