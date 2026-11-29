## Estimators

The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. Let $\theta = (\theta_1, \dots, \theta_k)$ denote the unknown parameters, let $\mu_r'(\theta)$ denote the $r$-th population moment, and let $m_r$ denote the corresponding $r$-th sample moment. Under this approach, each sample moment is set equal to its population counterpart, forming the system of equations given below.

$$
m_r = \mu_r'(\theta)
$$

Solving these equations for the parameters yields the method of moments estimates $\hat{\theta}$. In this way, the procedure directly links observable sample quantities to the theoretical moments of the distribution. The sample mean is an unbiased estimator of the population mean. Let $\bar{X}$ denote the sample mean and let $\mu$ denote the population mean. Unbiasedness means that the expected value of the sample mean equals the population mean.

$$
E[\bar{X}] = \mu
$$

Because this equality holds, the sample mean neither systematically overestimates nor systematically underestimates the population mean. Beyond unbiasedness, another key property of a statistic concerns how it captures information about a parameter from the sample. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. Let $X = (X_1, \dots, X_n)$ denote the sample, let $T(X)$ denote a statistic, and let $\theta$ denote the parameter. The condition for sufficiency can be written in terms of the conditional distribution of $X$ given $T(X)$.

$$
P(X = x \mid T(X) = t, \theta) = P(X = x \mid T(X) = t)
$$

In other words, once the value of the statistic $T(X)$ is known, the conditional distribution of the sample $X$ is free of $\theta$. Whenever this condition is satisfied, the statistic is sufficient for the parameter.

## Gas laws

When studying gases, we begin with how mixtures of ideal gases behave and then examine how real gases depart from ideal behaviour. By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its components. In other words, each component in an ideal gas mixture contributes its own partial pressure, and adding all of those individual contributions together yields the total pressure of the mixture. This relationship is central to describing gas mixtures before considering how real gases differ from ideal ones. To account for real gases, the van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. One correction term accounts for the attractive forces acting between the molecules, while the other correction term accounts for the physical volume that the molecules themselves take up. Together, these two terms adjust the ideal gas law so that it reflects these molecular features of real gases. To quantify how much a real gas differs from an ideal gas, we use the compressibility factor. The compressibility factor $Z = PV/(nRT)$ equals $1$ for an ideal gas, and its departure from $1$ measures how far a real gas deviates from ideal behaviour. We can write this definition as

$$
Z = \frac{PV}{nRT}
$$

For an ideal gas, this ratio takes the exact value

$$
Z = 1
$$

Whenever a real gas does not behave ideally, the value of $Z$ moves away from $1$. The size of this departure from $1$ directly indicates the extent to which the real gas deviates from ideal behaviour. Thus, comparing $Z$ against $1$ provides a clear measure of non-ideal behaviour alongside the corrections captured by the van der Waals equation.

## Estimators

By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Let $\hat{\theta}$ be an unbiased estimator of a parameter $\theta$, and let $T$ be a sufficient statistic. Taking the conditional expectation of $\hat{\theta}$ given $T$ yields a new estimator $\tilde{\theta} = E[\hat{\theta} \mid T]$. This new estimator remains unbiased for $\theta$. Furthermore, its variance is no larger than the variance of the original estimator $\hat{\theta}$.

$$
\operatorname{Var}\!\left(E[\hat{\theta} \mid T]\right) \le \operatorname{Var}(\hat{\theta})
$$

In other words, conditioning an unbiased estimator on a sufficient statistic never increases its variance and preserves unbiasedness. Another central approach to estimation relies directly on the likelihood of the observed data. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. If $L(\theta; x)$ denotes the likelihood function for parameter $\theta$ given the observed data $x$, then the maximum likelihood estimator $\hat{\theta}_{\text{MLE}}$ is the value of $\theta$ that achieves the largest value of $L(\theta; x)$.

$$
\hat{\theta}_{\text{MLE}} = \arg\max_{\theta} L(\theta; x)
$$

Thus, among all possible parameter values, the maximum likelihood estimator selects the one under which the observed data have the highest likelihood. An estimator whose mean squared error tends to zero as the sample size grows is consistent. Let $\hat{\theta}_n$ denote an estimator based on a sample of size $n$. If the mean squared error of $\hat{\theta}_n$ approaches zero as $n$ grows without bound, then $\hat{\theta}_n$ is a consistent estimator.

$$
\lim_{n \to \infty} \operatorname{MSE}(\hat{\theta}_n) = 0
$$

In this way, a vanishing mean squared error as the sample size increases ensures consistency.

## Gas laws

The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. In other words, when a gas is part of a mixture, its partial pressure $P_i$ equals the pressure it would produce by itself in the same container at the same temperature. This concept is central to the study of gas mixtures. The temperature in the ideal gas equation is always absolute, in kelvin. That is, the symbol $T$ always represents an absolute temperature measured in kelvin. Using the same absolute temperature $T$ for both a mixture and each individual gas keeps the description consistent. The absolute temperature $T$ also determines how fast gas molecules move. The root-mean-square speed of the molecules of a gas is the square root of $3RT$ divided by the molar mass. Writing $v_{\text{rms}}$ for the root-mean-square speed and $M$ for the molar mass gives the following equation.

$$
v_{\text{rms}} = \sqrt{\frac{3RT}{M}}
$$

In this formula, $v_{\text{rms}}$ is directly proportional to $\sqrt{T}$ and inversely proportional to $\sqrt{M}$. When the absolute temperature $T$ is held fixed, the quantity $3RT$ is constant, so $v_{\text{rms}}$ varies inversely with the square root of the molar mass $M$. The same inverse-square-root dependence on molar mass appears in the process of effusion. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. If $r$ denotes the rate of effusion and $M$ denotes the molar mass, this law can be written as follows.

$$
r \propto \frac{1}{\sqrt{M}}
$$

Restated, a gas with a larger molar mass has a smaller rate of effusion, scaling as $1/\sqrt{M}$. Taken together, these relationships show that at a given absolute temperature $T$ in kelvin, both the root-mean-square speed $v_{\text{rms}}$ and the rate of effusion $r$ are inversely proportional to $\sqrt{M}$.
