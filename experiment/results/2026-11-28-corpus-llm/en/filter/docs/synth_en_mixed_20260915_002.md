## Cauchy sequences

A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart. In formal notation, a sequence $(a_n)$ is Cauchy if for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilon$ whenever $m, n > N$. This condition captures the idea that the terms of the sequence eventually become arbitrarily close to one another. Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a real sequence $(a_n)$ converges, then for every $\varepsilon > 0$ there is an index $N$ beyond which any two terms $a_m$ and $a_n$ satisfy $|a_m - a_n| < \varepsilon$. The Cauchy property also characterizes the convergence of series. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon. Writing the series as $\sum a_k$, this means that the series converges if and only if for every $\varepsilon > 0$ there exists an index $N$ such that $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$ for all $n \ge m > N$. Equivalently, the condition holds in both directions: convergence of the series guarantees arbitrarily small consecutive finite sums beyond some index, and arbitrarily small consecutive finite sums beyond some index guarantee convergence.

- A sequence $(a_n)$ is Cauchy if for every $\varepsilon > 0$ there is an index $N$ such that $|a_m - a_n| < \varepsilon$ for all $m, n > N$.
- Every convergent sequence in $\mathbb{R}$ is Cauchy.
- By the Cauchy criterion for series, $\sum a_k$ converges if and only if for every $\varepsilon > 0$ there is an index $N$ such that $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$ for all $n \ge m > N$.
- By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.

Finally, a central result in complete metric spaces is the Banach fixed-point theorem. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. That is, if $T: X \to X$ is a contraction on a non-empty complete metric space $X$, then there exists a unique point $x \in X$ such that $T(x) = x$. Together, these results summarize the core conditions for Cauchy sequences, the Cauchy criterion for series, and the uniqueness and existence of fixed points for contractions.

## Expectation

The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. In formal notation, this quantity is written as follows:

$$
\text{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]
$$

Here, $X - E[X]$ represents the deviation of $X$ from its mean $E[X]$, and $Y - E[Y]$ represents the deviation of $Y$ from its mean $E[Y]$. This relationship between two variables connects directly to the concept of independence. Independent variables have zero covariance, but zero covariance does not imply independence. In other words, if $X$ and $Y$ are independent, then $\text{Cov}(X, Y) = 0$. However, finding that $E[(X - E[X])(Y - E[Y])] = 0$ does not allow us to conclude that $X$ and $Y$ are independent. Zero covariance is therefore a necessary condition for independence, rather than a sufficient one. Beyond relationships between pairs of variables, we can also bound how far a single variable $X$ deviates from its mean. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\text{Var}(X)$ divided by $t^2$. For any $t > 0$, this bound is expressed formally as:

$$
P(|X - E[X]| \ge t) \le \frac{\text{Var}(X)}{t^2}
$$

The event $|X - E[X]| \ge t$ captures all outcomes where the distance between $X$ and its mean $E[X]$ is at least $t$. Chebyshev's inequality guarantees that the probability of this event cannot exceed the ratio of $\text{Var}(X)$ to $t^2$. Another fundamental bound involving expectation applies when a convex function acts on a random variable. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. We can state this inequality in display form as:

$$
g(E[X]) \le E[g(X)]
$$

Restated in words, evaluating a convex function $g$ at the expectation of $X$ produces a value that is at most the expectation of $g(X)$. Together, these results describe key properties of expectation, covariance, and deviation bounds.

## Supremum

An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In symbols, a number $u$ is an upper bound of $A$ when $a \le u$ for all $a \in A$. This condition means that no element of the set $A$ can exceed the number $u$. Every element of $A$ lies at or below $u$, so $u$ bounds the entire set from above. When the supremum of a set belongs to it, the supremum is the maximum of the set. If we write $\sup A$ for the supremum of $A$, then the condition $\sup A \in A$ means that $\sup A$ is the maximum of $A$. In that case, the supremum is not merely associated with the set from outside, but is itself an element of $A$. Next, consider two non-empty sets $A$ and $B$ that are both bounded above. For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. Writing $A + B = \{a + b : a \in A, b \in B\}$ for the set of all such sums, this identity takes the following form.

$$
\sup(A + B) = \sup A + \sup B
$$

We can see how upper bounds behave under this addition. If $u$ is an upper bound of $A$ and $v$ is an upper bound of $B$, then $a \le u$ for every $a \in A$ and $b \le v$ for every $b \in B$. Adding these two inequalities gives $a + b \le u + v$ for every $a \in A$ and $b \in B$. Thus, $u + v$ is greater than or equal to every element of $A + B$, so $u + v$ is an upper bound of $A + B$. The supremum of the sum set $A + B$ matches the sum of the individual suprema, $\sup A + \sup B$. Finally, the supremum also appears in the study of sequences. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. For a bounded sequence $(x_k)$, we first take the supremum of the terms $x_k$ with $k \ge n$, and then take the limit as $n$ grows.

$$
\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \sup_{k \ge n} x_k
$$

As $n$ increases, the collection of terms with index at least $n$ is evaluated through its supremum, and the limit of these suprema as $n$ grows defines the limit superior of the bounded sequence.

## Estimators

The sample mean is an unbiased estimator of the population mean. In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property states that $\mathbb{E}[\bar{X}] = \mu$. That is, the expected value of the sample mean equals the population mean it estimates. This relationship holds regardless of the specific value of $\mu$, making the sample mean a central estimator in statistical analysis. Moving from expectation to information, a statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. If $X$ represents the sample, $T(X)$ is a statistic, and $\theta$ is the parameter, then $T(X)$ is sufficient for $\theta$ when the conditional distribution of $X$ given $T(X)$ is free of $\theta$. In other words, once the value of the statistic $T(X)$ is known, the distribution of the sample $X$ carries no further dependence on $\theta$.

- The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$, meaning $\mathbb{E}[\bar{X}] = \mu$.
- A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$ given $T(X)$ does not depend on $\theta$.
- Consistency means that an estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as the sample size $n$ grows.
- The sample standard deviation $S$, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation $\sigma$.

Consistency means the estimator converges in probability to the parameter as $n$ grows. Writing $\hat{\theta}_n$ for an estimator based on a sample of size $n$ and $\theta$ for the parameter, consistency means that $\hat{\theta}_n \xrightarrow{p} \theta$ as $n \to \infty$. Equivalently, as $n$ increases, the estimator $\hat{\theta}_n$ gets arbitrarily close to $\theta$ in probability. The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. Specifically, if $S = \sqrt{S^2}$ denotes the sample standard deviation obtained from the sample variance $S^2$ with denominator $n - 1$, and $\sigma$ denotes the population standard deviation, then $\mathbb{E}[S] \neq \sigma$ in general. Thus, taking the square root of the sample variance with denominator $n - 1$ yields a biased estimator of $\sigma$.
