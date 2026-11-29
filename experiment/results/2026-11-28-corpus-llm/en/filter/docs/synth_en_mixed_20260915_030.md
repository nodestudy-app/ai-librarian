## Estimators

An estimator whose mean squared error tends to zero as the sample size grows is consistent. In formal notation, if $\hat{\theta}_n$ is an estimator of a parameter $\theta$ based on a sample of size $n$, then $\hat{\theta}_n$ is consistent when its mean squared error $\operatorname{MSE}(\hat{\theta}_n)$ satisfies $\lim_{n \to \infty} \operatorname{MSE}(\hat{\theta}_n) = 0$. Stated in other words, as the sample size $n$ increases without bound, the mean squared error of a consistent estimator approaches zero. Consider the sample mean $\bar{X}_n$ of $n$ independent and identically distributed observations, each with variance $\sigma^2$. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$. We can write this relationship as a display equation.

$$
\operatorname{Var}(\bar{X}_n) = \frac{\sigma^2}{n}
$$

As the sample size $n$ grows, the denominator increases while $\sigma^2$ remains fixed, so $\frac{\sigma^2}{n}$ tends to zero.

$$
\lim_{n \to \infty} \frac{\sigma^2}{n} = 0
$$

This shows how the variance of the sample mean decreases as more independent and identically distributed observations are included. Another central concept in estimation is the maximum likelihood estimator. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. If $L(\theta)$ denotes the likelihood function of the observed data as a function of the parameter $\theta$, then the maximum likelihood estimator $\hat{\theta}_{\mathrm{MLE}}$ is the value of $\theta$ that maximizes $L(\theta)$.

$$
\hat{\theta}_{\mathrm{MLE}} = \arg\max_{\theta} L(\theta)
$$

In other words, among all possible parameter values, the maximum likelihood estimator is the one that achieves the highest value of the likelihood function for the observed data.

## Cauchy sequences

Every Cauchy sequence of real numbers is bounded. In other words, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real number $M > 0$ such that $|x_n| \le M$ for all $n$. This boundedness property is a fundamental feature of Cauchy sequences in the real numbers. When a Cauchy sequence $(x_n)$ also has a convergent subsequence $(x_{n_k})$ converging to a limit $L$, the whole sequence $(x_n)$ converges to that same limit $L$. That is, if $\lim_{k \to \infty} x_{n_k} = L$ for a Cauchy sequence $(x_n)$, then $\lim_{n \to \infty} x_n = L$ as well. Thus, the convergence of a single subsequence is enough to ensure that the entire Cauchy sequence shares the same limit.

| Property of a Cauchy sequence | What it states |
| --- | --- |
| Boundedness in $\mathbb{R}$ | Every Cauchy sequence of real numbers is bounded. |
| Convergent subsequence | If a Cauchy sequence has a convergent subsequence, the whole sequence converges to the same limit. |
| Failure to converge in $\mathbb{Q}$ | In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. |

However, being a Cauchy sequence does not guarantee convergence within the rational numbers $\mathbb{Q}$. In $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each term of these decimal approximations of $\sqrt{2}$ is a rational number, and the sequence is Cauchy, yet it has no limit in $\mathbb{Q}$. Taken together, these three facts describe how Cauchy sequences behave with respect to boundedness, subsequences, and convergence in $\mathbb{Q}$.

## Estimators

Estimators are central to statistical inference, and several foundational results govern how they behave and how they can be constructed. The sample mean is an unbiased estimator of the population mean. If $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property means that $E[\bar{X}] = \mu$. In other words, the expected value of the sample mean equals the population mean. Beyond unbiasedness, another key property concerns how much information a statistic retains about an unknown parameter. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. Formally, if $T(X)$ is a statistic and $\theta$ is the parameter, then $T(X)$ is sufficient for $\theta$ when the conditional distribution of $X$ given $T(X) = t$ is free of $\theta$. Once the value of a sufficient statistic is known, the conditional distribution of the sample carries no dependence on the parameter itself. This notion of sufficiency connects directly to variance reduction for unbiased estimators. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Specifically, if $\hat{\theta}$ is an unbiased estimator of $\theta$ and $T$ is a sufficient statistic for $\theta$, then the conditional expectation $E[\hat{\theta} \mid T]$ is also an unbiased estimator of $\theta$. Moreover, the variance of $E[\hat{\theta} \mid T]$ is less than or equal to the variance of $\hat{\theta}$, so $\text{Var}(E[\hat{\theta} \mid T]) \le \text{Var}(\hat{\theta})$. Because $T$ is sufficient, the conditional distribution of the sample given $T$ does not depend on $\theta$, which ensures that $E[\hat{\theta} \mid T]$ does not depend on $\theta$ either. Maximum likelihood estimation provides another fundamental property when transforming parameters. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. Thus, applying a function $g$ to the maximum likelihood estimator of $\theta$ yields the maximum likelihood estimator of the transformed parameter $g(\theta)$. The following key points summarize these four results:

- The sample mean is an unbiased estimator of the population mean.
- A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
- By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
- By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$.

Together, these properties characterize unbiasedness, sufficiency, variance reduction, and transformation invariance in the study of estimators.

## Limiting reagent

To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. If $n_i$ represents the moles of reagent $i$ and $\nu_i$ represents its stoichiometric coefficient, the ratio $n_i / \nu_i$ is computed for each reagent present. Comparing these ratios determines which reagent is limiting, because the reagent with the smallest value of $n_i / \nu_i$ is the limiting reagent. This comparison places the available amounts of all reagents on a common stoichiometric basis. Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments. Because the ratio $n_i / \nu_i$ varies with the number of moles $n_i$ introduced into the vessel, changing the initial quantities can change which reagent gives the smallest ratio. Even when the chemical equation and its stoichiometric coefficients $\nu_i$ remain unchanged, altering the amounts mixed from one experiment to another can shift the identity of the limiting reagent. Consequently, no substance is inherently the limiting reagent for a given reaction; rather, the limiting reagent is determined by the specific quantities combined in each experiment.

| Quantity or Concept | Governing Relation | Key Condition or Cause |
| :--- | :--- | :--- |
| Limiting reagent | Compare $n_i / \nu_i$ across all reagents | Depends on amounts mixed, not substance identity |
| Mass balance | $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$ | Holds in a closed system by conservation of mass |
| Reaction yield | $Y_{\text{actual}} < Y_{\text{theoretical}}$ (usually) | Incomplete reactions, side reactions, and isolation losses |

In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. Written in symbols, if $m_{\text{products}}$ is the mass of the products formed, $m_{\text{leftover}}$ is the mass of the leftover reagent, and $m_{\text{initial}}$ is the total mass of the initial reagents, then $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. In a closed system, conservation of mass ensures that the total mass of the initial reagents is accounted for by the mass of the products formed together with the mass of the leftover reagent. This mass balance links the initial reagents to both the products formed and the leftover reagent. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product. If $Y_{\text{actual}}$ denotes the actual yield and $Y_{\text{theoretical}}$ denotes the theoretical yield, it is usually true that $Y_{\text{actual}} < Y_{\text{theoretical}}$. Each of these three factors—incomplete reactions, side reactions, and losses during product isolation—reduces the amount of product ultimately obtained relative to the theoretical yield. Taken together, these relationships describe how the limiting reagent, the conservation of mass, and the factors affecting yield govern the outcome of a chemical reaction.
