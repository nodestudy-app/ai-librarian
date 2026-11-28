## Cauchy sequences

A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step, is Cauchy. Formally, if $(x_n)$ is a sequence in a metric space with distance $d$ and there exists a constant $c$ with $0 \le c < 1$ such that $d(x_{n+2}, x_{n+1}) \le c \, d(x_{n+1}, x_n)$ for all $n$, then $(x_n)$ is a Cauchy sequence. In other words, requiring that consecutive gaps decrease by a fixed factor strictly below $1$ at every step guarantees the Cauchy property. This gives a direct way to recognize that a sequence is Cauchy simply by comparing consecutive terms. However, being Cauchy does not guarantee convergence within every space. In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Thus, a Cauchy sequence of rational numbers can fail to have a rational limit. The situation in the real numbers $\mathbb{R}$ is different. In $\mathbb{R}$, every Cauchy sequence converges, and this property is equivalent to the completeness of $\mathbb{R}$. That is, saying that $\mathbb{R}$ is complete means precisely that every Cauchy sequence of real numbers has a limit in $\mathbb{R}$. Unlike $\mathbb{Q}$, the real numbers leave no gaps for Cauchy sequences to miss.

| Setting or property | Behavior of Cauchy sequences |
| :--- | :--- |
| Contractive sequence ($d(x_{n+2}, x_{n+1}) \le c \, d(x_{n+1}, x_n)$, $c < 1$) | Always Cauchy |
| Rational numbers $\mathbb{Q}$ | Not all Cauchy sequences converge in $\mathbb{Q}$ (e.g., decimal approximations of $\sqrt{2}$) |
| Real numbers $\mathbb{R}$ | Every Cauchy sequence converges (equivalent to completeness of $\mathbb{R}$) |
| Closed subset of a complete metric space | Complete with the same metric |

The completeness of a space also passes to certain subsets. Every closed subset of a complete metric space is itself complete with the same metric. If $F$ is a closed subset of a complete metric space $(X, d)$, then $(F, d)$ is also a complete metric space. In particular, any Cauchy sequence in $F$ converges to a point in $F$ when $F$ is closed in a complete metric space.

## Cauchy sequences

In the study of Cauchy sequences, it is important to distinguish between consecutive terms growing arbitrarily close and the full Cauchy condition. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample. Even if the distance between adjacent terms approaches zero, the sequence may still fail to be Cauchy. In particular, the partial sums of the harmonic series illustrate that consecutive differences vanishing does not guarantee that a sequence is Cauchy.

- Consecutive differences tending to zero is not enough for a sequence to be Cauchy, as shown by the partial sums of the harmonic series.
- By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
- By the Cauchy criterion for series, a series converges if and only if, for every $\epsilon > 0$, there is an index $N$ beyond which any sum of consecutive terms has absolute value less than $\epsilon$.

Another central result in this setting is the Banach fixed-point theorem. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. That is, if a mapping is a contraction from a non-empty complete metric space into itself, there exists a unique fixed point. Both existence and uniqueness of the fixed point are guaranteed by the theorem under these hypotheses. The Cauchy framework also characterizes the convergence of series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\epsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\epsilon$. Equivalently, for a series $\sum a_k$, convergence holds if and only if for every $\epsilon > 0$ there exists an index $N$ such that $|\sum_{k=m}^{n} a_k| < \epsilon$ whenever $n \ge m > N$. This criterion provides both a necessary and a sufficient condition for the convergence of a series.

## Cauchy sequences

A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index $N$ beyond which any two terms are less than $\varepsilon$ apart. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilon$ whenever $m, n > N$. In other words, as the indices grow past $N$, the distance between any pair of terms $a_m$ and $a_n$ becomes smaller than the prescribed positive tolerance $\varepsilon$. This condition describes the behaviour of terms relative to one another. Every convergent sequence in $\mathbb{R}$ is Cauchy. If a sequence $(a_n)$ in $\mathbb{R}$ converges, then for any $\varepsilon > 0$ there is an index $N$ such that $|a_m - a_n| < \varepsilon$ for all $m, n > N$. Thus, convergence in $\mathbb{R}$ guarantees the Cauchy property. This gives a direct link between convergent sequences in $\mathbb{R}$ and the Cauchy condition. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. Suppose $(a_n)$ is Cauchy and has a subsequence $(a_{n_k})$ that converges to a limit $L$. Then the entire sequence $(a_n)$ also converges to $L$. In this way, the convergence of a single subsequence determines the convergence and the limit of the whole Cauchy sequence.

| Property | Condition | Conclusion |
| --- | --- | --- |
| Cauchy sequence | For every $\varepsilon > 0$, there is $N$ with $|a_m - a_n| < \varepsilon$ for $m, n > N$ | Terms beyond $N$ are less than $\varepsilon$ apart |
| Convergent sequence in $\mathbb{R}$ | Sequence converges in $\mathbb{R}$ | The sequence is Cauchy |
| Cauchy sequence with convergent subsequence | Sequence is Cauchy and a subsequence converges to $L$ | The whole sequence converges to $L$ |

Together, these three facts describe how the Cauchy condition relates to convergence in $\mathbb{R}$ and to convergent subsequences. Every convergent sequence in $\mathbb{R}$ satisfies the Cauchy condition, and any Cauchy sequence with a convergent subsequence converges to that same limit.

## Cauchy sequences

The following properties describe how Cauchy sequences behave, both for real numbers and for sequences of functions. Every Cauchy sequence of real numbers is bounded. In other words, if $(a_n)$ is a Cauchy sequence of real numbers, its terms cannot grow without bound. This boundedness property is a key feature of Cauchy sequences of real numbers.

- Every Cauchy sequence of real numbers is bounded.
- The product of two Cauchy sequences of real numbers is a Cauchy sequence.
- By the Cauchy criterion for uniform convergence, a sequence of functions $(f_n)$ converges uniformly on a set if and only if, for every $\varepsilon > 0$, there is an index $N$ such that $|f_n(x) - f_m(x)| < \varepsilon$ for all $n, m > N$ and every $x$ in the set.

When we combine two Cauchy sequences of real numbers by multiplying them, the resulting sequence preserves the Cauchy property. Specifically, the product of two Cauchy sequences of real numbers is a Cauchy sequence. If $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, then the product sequence $(a_n b_n)$ is also a Cauchy sequence. Because both $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, each of them is bounded. A related condition applies to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. Equivalently, uniform convergence of $(f_n)$ on a set holds if and only if, given any $\varepsilon > 0$, one can find an index $N$ such that $|f_n(x) - f_m(x)| < \varepsilon$ holds simultaneously for every $x$ in the set whenever the indices $n$ and $m$ lie beyond $N$. Together, these results summarize the behavior of Cauchy sequences of real numbers and the Cauchy criterion for uniform convergence.
