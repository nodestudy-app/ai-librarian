## Cauchy sequences

A sequence in mathematics is said to be *Cauchy* when its terms eventually become arbitrarily close to one another. Specifically, for any given positive number $\epsilon$, there exists an index $N$ such that for all $m, n \geq N$, the distance between the $m$-th and $n$-th terms of the sequence is less than $\epsilon$. This property captures the intuition that the sequence "settles down" in its behavior, even if it does not yet have a clear limit within the space under consideration. The rational numbers $\mathbb{Q}$ provide a striking example of how this concept behaves. While many Cauchy sequences in $\mathbb{Q}$ do converge to a rational limit, there exist others that do not. A classic instance is the sequence of decimal approximations of $\sqrt{2}$, such as $1, 1.4, 1.41, 1.414, 1.4142, \dots$, which is Cauchy in $\mathbb{Q}$ but fails to converge to any rational number. This demonstrates that the set of rationals is *incomplete* with respect to the Cauchy criterion: not every Cauchy sequence in $\mathbb{Q}$ has a limit within $\mathbb{Q}$ itself. The existence of such non-convergent Cauchy sequences in $\mathbb{Q}$ highlights a fundamental limitation of the rational numbers as a metric space. A sequence may satisfy the Cauchy condition—meaning its terms cluster ever more tightly—without actually reaching a fixed point in the space. This observation was crucial in the development of the real numbers $\mathbb{R}$, where the Cauchy criterion becomes both necessary and sufficient for convergence. In $\mathbb{R}$, every Cauchy sequence converges to a real limit, ensuring that the space is complete in a way that $\mathbb{Q}$ is not.

## Expectation

- The expectation of a discrete random variable is calculated as the sum of all possible values, each multiplied by its probability of occurrence. This weighted sum ensures that outcomes with higher probabilities contribute more significantly to the overall average, distinguishing it from a simple arithmetic mean.
- For a discrete random variable \( X \) with possible values \( x_i \) and corresponding probabilities \( p_i \), the expectation \( E[X] \) is given by:

\[
E[X] = \sum x_i \cdot p_i.
\]

This formula reflects how each outcome’s likelihood influences its contribution to the expected value.

- While expectation describes the central tendency of a random variable, it does not account for how spread out the values are around this average. To measure this dispersion, we use the concept of *variance*, which quantifies the expected squared deviation from the mean.
- The variance of \( X \) is defined as the expectation of the squared difference between \( X \) and its mean \( \mu \), expressed as:

\[
\text{Var}(X) = E\left[(X - \mu)^2\right].
\]

Squaring the deviations ensures that all contributions to variability are positive, and taking the expectation averages these squared differences across the distribution.

- These two measures—expectation and variance—together provide a concise summary of a random variable’s behavior. Expectation locates the "center" of the distribution, while variance captures its "width," offering insight into both typical values and their variability.

## Supremum

The concept of the *supremum* is fundamental in real analysis, providing a precise way to describe the "least upper bound" of a set. To understand it, we first need to clarify what an *upper bound* is and how the *completeness axiom* of the real numbers ensures that every bounded set has such a bound.

| **Term**               | **Definition**                                                                                                                                                                                                 |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Upper bound of *A*    | A number \( M \) such that for every \( x \in A \), \( x \leq M \). In other words, \( M \) is greater than or equal to every element of the set.                                                           |
| Supremum of *A*       | The *least* upper bound of *A*, meaning it is the smallest number that satisfies the condition of being an upper bound. If \( \alpha \) is the supremum, then \( \alpha \leq M \) for any other upper bound \( M \). |

The existence of a supremum for every non-empty set bounded above is not automatic—it relies on the *completeness axiom* of the real numbers. This axiom states that every non-empty subset of \( \mathbb{R} \) that is bounded above must have a supremum within \( \mathbb{R} \). Without this property, the real numbers would lack certain essential features, such as the ability to define limits or continuity rigorously. For instance, consider the set \( A = \{ x \in \mathbb{R} \mid x < 2 \} \). While \( A \) is not bounded above by any finite number (since for any proposed upper bound \( M \), there exists an \( x \in A \) such that \( M < x < 2 \)), the supremum of \( A \) is still well-defined as \( 2 \). This is because \( 2 \) is the smallest number that is greater than or equal to every element of \( A \), even though \( 2 \) itself is not in \( A \). The distinction between an *upper bound* and the *supremum* is crucial. An upper bound is simply a number that exceeds all elements of the set, but it may not be the smallest such number. The supremum, however, is the *minimal* upper bound, ensuring that no smaller number can serve as an upper bound. This minimality is what makes the supremum a unique and well-defined concept. In practice, the supremum often coincides with the *maximum* of a set when the set contains its least upper bound. For example, if \( B = [0, 1] \), then the supremum of \( B \) is \( 1 \), which is also the maximum of \( B \). However, if \( C = (0, 1) \), the supremum remains \( 1 \), but \( C \) has no maximum because \( 1 \) is not included in the set. This illustrates why the supremum is a more general and flexible tool than the maximum. The completeness axiom guarantees that such a supremum always exists in \( \mathbb{R} \), provided the set is non-empty and bounded above. This property is what distinguishes \( \mathbb{R} \) from other number systems, such as the rational numbers \( \mathbb{Q} \), where bounded sets may not have a supremum within the system itself. The real numbers, by virtue of their completeness, provide a robust framework for analysis, ensuring that limits, integrals, and other foundational concepts are well-behaved.

## Estimators

The sample mean is a fundamental tool in statistical inference, serving as an estimator of the population mean. To understand why it is useful, consider its properties. An estimator is called *unbiased* if its expected value equals the true parameter it estimates. For the sample mean, this property holds because the expected value of the average of $n$ independent and identically distributed (i.i.d.) observations is exactly the population mean, $\mu$. This can be shown by taking the expectation of the sample mean:

$$
\mathbb{E}\left[\bar{X}\right] = \mathbb{E}\left[\frac{1}{n}\sum_{i=1}^n X_i\right] = \frac{1}{n}\sum_{i=1}^n \mathbb{E}\left[X_i\right] = \frac{1}{n}\sum_{i=1}^n \mu = \mu.
$$

Thus, the sample mean is an unbiased estimator of $\mu$, meaning it does not systematically over- or underestimate the true value on average. Another key property of estimators is *consistency*, which describes how the estimator behaves as the sample size grows. An estimator is consistent if it converges in probability to the true parameter as $n \to \infty$. For the sample mean, this follows from the Law of Large Numbers, which guarantees that the sample mean converges to the population mean with probability one. In practical terms, this means that as more data is collected, the sample mean becomes a more reliable approximation of $\mu$. The convergence in probability can be expressed formally as:

$$
\bar{X} \xrightarrow{p} \mu \quad \text{as} \quad n \to \infty.
$$

This property ensures that, for large enough samples, the sample mean will be arbitrarily close to the true population mean, reinforcing its role as a dependable estimator. The combination of unbiasedness and consistency makes the sample mean a cornerstone of statistical estimation, providing both theoretical justification and practical utility in inference.
