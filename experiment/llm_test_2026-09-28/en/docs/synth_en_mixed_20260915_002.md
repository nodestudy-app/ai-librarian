## Cauchy sequences

A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart. In the language of symbols, a sequence $(x_n)$ is Cauchy when, for every $\epsilon > 0$, there exists an integer $N$ such that any two terms $x_n$ and $x_m$ satisfy $|x_n - x_m| < \epsilon$ whenever $n, m > N$. This condition captures the idea that the terms of the sequence ultimately cluster together arbitrarily closely. One might naturally expect such sequences of elements to settle toward an internal limiting value within the set from which the terms are chosen. Nevertheless, this internal convergence does not always take place. In the rationals there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of the square root of $2$. Each term in that sequence of truncated decimal values is an ordinary rational number, and the terms satisfy the requirement that pairs become less than any chosen positive epsilon apart. The sequence as a whole fails to converge to an element of the rational numbers themselves. Thus, being Cauchy ensures that the elements eventually bunch tightly together, but it does not guarantee that their eventual destination belongs to the underlying collection of rational numbers.

## Expectation

When working with a random variable, we often want to summarize its overall behavior through single numerical values. The most fundamental of these summaries is the expectation, which represents the central location or mean value of the variable. Beyond knowing the center of a distribution, we also need to quantify how much the values tend to spread out around that center. The variance serves this purpose by measuring dispersion through the framework of expectation itself.

- The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
- The variance is the expectation of the squared deviation from the mean.

Together, these two concepts capture the central tendency and the variability of a random variable. The expectation identifies the mean, providing the exact reference point needed to determine the deviations of the possible outcomes. The variance then uses the concept of expectation once again to evaluate the average squared magnitude of those deviations. Understanding expectation is therefore essential, as the definition of variance directly relies on taking an expected value. Both metrics function in tandem to describe the basic shape and dispersion of the underlying probability distribution.

## Supremum

When working within the real numbers, we frequently need to identify the exact boundaries of a given set. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. Whenever a set has at least one such bound, we say that the set is bounded above. Among all the possible numbers that exceed or match every element of the set, one value occupies a central role in mathematical analysis. The supremum of $A$ is the least of the upper bounds of $A$. This means that the supremum belongs to the collection of upper bounds and is smaller than or equal to every other number in that collection. Because it serves as the minimal upper bound, the supremum provides the tightest possible ceiling for the elements of the set.

| Mathematical Concept | Defining Condition |
| :--- | :--- |
| Upper bound of a set $A$ | A number greater than or equal to every element of $A$ |
| Supremum of a set $A$ | The least of the upper bounds of $A$ |

A fundamental question is whether such a minimal bound is always guaranteed to exist as a real number. The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. This foundational principle ensures that no gaps exist within the real number system when we consider sets with an upper ceiling. If a non-empty subset of the real numbers possesses an upper bound, the completeness axiom guarantees that the least of the upper bounds also belongs to $\mathbb{R}$. The existence of an upper bound together with the presence of at least one element is sufficient to secure the existence of the supremum.

## Estimators

To evaluate a candidate estimator, we often examine its performance across repeated samples. Consider a sample $X_1, \dots, X_n$ drawn from a population with mean $\mu$. We calculate the sample mean as $\bar{X} = \frac{1}{n} \sum_{i=1}^n X_i$. By applying the linearity of the expectation operator, we evaluate the expected value of this estimator directly:

$$
\mathbb{E}[\bar{X}] = \mathbb{E}\left[\frac{1}{n}\sum_{i=1}^n X_i\right] = \frac{1}{n}\sum_{i=1}^n \mathbb{E}[X_i] = \frac{1}{n}(n\mu) = \mu
$$

Because this expected value equals the true population parameter, the sample mean is an unbiased estimator of the population mean. Beyond such exact finite-sample properties, we also study the behavior of an estimator as the sample size increases. Consistency means the estimator converges in probability to the parameter as n grows. This asymptotic requirement ensures that the probability of observing any non-negligible estimation error vanishes in sufficiently large datasets. Taken together, unbiasedness and consistency characterize how an estimator targets the true parameter both on average and in the large-sample limit.
