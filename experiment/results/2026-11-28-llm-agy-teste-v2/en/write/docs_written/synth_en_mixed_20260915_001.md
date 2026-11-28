## Cauchy sequences

A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In other words, given any $\varepsilon > 0$, one can find an index $N$ such that for all indices $m, n > N$, the distance between the terms $x_m$ and $x_n$ satisfies $|x_m - x_n| < \varepsilon$. This condition captures the idea that the terms of the sequence become arbitrarily close to one another as the index grows. Rather than comparing terms to a external limit, the criterion compares terms of the sequence directly to each other. In the rationals, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each decimal approximation of $\sqrt{2}$ is a rational number, and the successive approximations form a sequence in $\mathbb{Q}$ whose terms get arbitrarily close to one another. This sequence satisfies the Cauchy condition, yet it does not converge to a limit within $\mathbb{Q}$. Thus, being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence in $\mathbb{Q}$.

| Fact | Setting | Key Statement |
| --- | --- | --- |
| Cauchy criterion | Sequence | For every $\varepsilon > 0$, terms beyond some index are less than $\varepsilon$ apart |
| Non-convergence in $\mathbb{Q}$ | Rational numbers | Decimal approximations of $\sqrt{2}$ form a Cauchy sequence that does not converge in $\mathbb{Q}$ |
| Banach fixed-point theorem | Non-empty complete metric space | Every contraction into itself has exactly one fixed point |
| Product closure | Real numbers | The product of two Cauchy sequences is a Cauchy sequence |

By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. If $X$ is a non-empty complete metric space and $T: X \to X$ is a contraction, then there exists a unique point $x \in X$ such that $T(x) = x$. This result guarantees both the existence and the uniqueness of a fixed point under a contraction on a non-empty complete metric space. Finally, the product of two Cauchy sequences of real numbers is a Cauchy sequence. If $(a_n)$ and $(b_n)$ are both Cauchy sequences of real numbers, then the sequence $(a_n b_n)$ formed by multiplying their corresponding terms is also Cauchy. For any $\varepsilon > 0$, there is therefore an index beyond which any two terms $a_m b_m$ and $a_n b_n$ are less than $\varepsilon$ apart. Together, these facts summarize the definition of Cauchy sequences, their behavior in $\mathbb{Q}$, their algebraic closure under multiplication in the reals, and the fixed-point guarantee of the Banach fixed-point theorem.

## Cauchy sequences

The study of Cauchy sequences reveals how convergence behaves through subsequences, consecutive differences, and infinite series. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. In formal notation, if $(x_n)$ is a Cauchy sequence and a subsequence $(x_{n_k})$ converges to a limit $L$, then the entire sequence $(x_n)$ converges to $L$ as well. Restated, the existence of a single convergent subsequence is enough to force every term of a Cauchy sequence toward that same limit. However, a weaker condition on adjacent terms does not guarantee the Cauchy property. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample. That is, having $|x_{n+1} - x_n|$ approach zero does not ensure that $(x_n)$ is a Cauchy sequence. The sequence of partial sums of the harmonic series demonstrates this gap, since its consecutive differences tend to zero even though the sequence of partial sums fails to be Cauchy. When we turn from general sequences to infinite series, a direct equivalence characterizes convergence. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon. In symbols, a series $\sum a_k$ converges if and only if for every $\varepsilon > 0$, there exists an index $N$ such that $|\sum_{k=m}^{n} a_k| < \varepsilon$ whenever $n \ge m > N$. Thus, convergence of a series holds precisely when every finite block of consecutive terms beyond a suitable index has absolute value smaller than any prescribed $\varepsilon > 0$.

| Result | Condition | Conclusion |
| --- | --- | --- |
| Subsequence convergence | A Cauchy sequence has a convergent subsequence | The whole sequence converges to the same limit |
| Consecutive differences | Consecutive differences tend to zero | Not enough to be Cauchy, as shown by the partial sums of the harmonic series |
| Cauchy criterion for series | For every $\varepsilon > 0$, an index bounds all later consecutive sums below $\varepsilon$ in absolute value | Holds if and only if the series converges |

Together, these three facts summarize how Cauchy sequences interact with subsequences, consecutive differences, and the convergence of series.

## Cauchy sequences

In $\mathbb{R}$, every Cauchy sequence converges. This property is equivalent to the completeness of $\mathbb{R}$. That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a limit $x \in \mathbb{R}$ to which the sequence converges.

$$
\lim_{n \to \infty} x_n = x \in \mathbb{R}
$$

Conversely, the completeness of $\mathbb{R}$ means that no Cauchy sequence of real numbers fails to converge in $\mathbb{R}$. A corresponding completeness property holds in general metric spaces. Every closed subset of a complete metric space is itself complete with the same metric. Let $(X, d)$ be a complete metric space and let $F \subseteq X$ be a closed subset. When $F$ is equipped with the same metric $d$, the resulting metric space $(F, d)$ is complete. Any Cauchy sequence in $F$ is also a Cauchy sequence in $X$, so it converges to a limit in $X$, and since $F$ is closed, that limit lies in $F$. Returning to real sequences, every Cauchy sequence of real numbers is bounded. If $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, its terms remain within a bounded range. There exists a bound $M$ such that every term of the sequence satisfies the following inequality.

$$
|x_n| \le M
$$

Thus, every Cauchy sequence in $\mathbb{R}$ is both bounded and convergent.

## Cauchy sequences

Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a sequence of real numbers converges, it must satisfy the Cauchy property. This fundamental relationship connects the convergence of a sequence in $\mathbb{R}$ directly to its Cauchy behavior. Whenever a sequence in $\mathbb{R}$ is known to converge, we can immediately conclude that it is a Cauchy sequence. Understanding this connection is central to the study of sequences. The Cauchy property also extends to sequences of functions through the Cauchy criterion for uniform convergence. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every $\epsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. Equivalently, uniform convergence of a sequence of functions $(f_n)$ on a set holds precisely when, given any positive $\epsilon$, one can find an index $N$ such that for all $n, m \ge N$ and all $x$ in the set, $|f_n(x) - f_m(x)| < \epsilon$. This equivalence means that the condition $|f_n(x) - f_m(x)| < \epsilon$ holding uniformly for all $x$ in the set beyond some index is both necessary and sufficient for uniform convergence on that set. Beyond convergent sequences and sequences of functions, another important class of sequences is also guaranteed to be Cauchy. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step, is Cauchy. That is, if there is a fixed factor less than $1$ such that the distance between each pair of consecutive terms is at most that factor times the distance between the preceding pair of consecutive terms, then the sequence is a Cauchy sequence. Thus, the contractive condition alone ensures that the sequence is Cauchy.
