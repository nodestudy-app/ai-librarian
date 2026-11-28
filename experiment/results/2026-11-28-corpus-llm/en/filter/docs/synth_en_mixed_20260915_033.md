## Cauchy sequences

Every Cauchy sequence of real numbers is bounded. In other words, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound $M$ such that $|x_n| \le M$ for all $n$. This boundedness property holds for every Cauchy sequence in $\mathbb{R}$ without exception. Beyond being bounded, in $\mathbb{R}$ every Cauchy sequence converges; this is equivalent to the completeness of $\mathbb{R}$. That is, every Cauchy sequence $(x_n)$ in $\mathbb{R}$ has a limit $x \in \mathbb{R}$ with $x_n \to x$, and this convergence property is equivalent to $\mathbb{R}$ being complete. Together, these two facts show that any Cauchy sequence of real numbers is both bounded and convergent in $\mathbb{R}$.

| Property or result | Setting | Statement |
| --- | --- | --- |
| Boundedness | $\mathbb{R}$ | Every Cauchy sequence of real numbers is bounded. |
| Completeness | $\mathbb{R}$ | Every Cauchy sequence in $\mathbb{R}$ converges, which is equivalent to the completeness of $\mathbb{R}$. |
| Construction of $\mathbb{R}$ | $\mathbb{Q}$ | Real numbers can be constructed as equivalence classes of Cauchy sequences of rationals whose difference tends to zero. |
| Banach fixed-point theorem | Non-empty complete metric space | Every contraction of a non-empty complete metric space into itself has exactly one fixed point. |

The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero. Specifically, if $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{Q}$, they belong to the same equivalence class when $a_n - b_n \to 0$. In this way, each real number corresponds to an equivalence class of Cauchy sequences of rational numbers. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. If $X$ is a non-empty complete metric space and $T : X \to X$ is a contraction, then there is a unique $x \in X$ such that $T(x) = x$. Thus, completeness is central to both the convergence of Cauchy sequences in $\mathbb{R}$ and the existence and uniqueness of fixed points for contractions on complete metric spaces.

## Cauchy sequences

A sequence $(a_n)$ is Cauchy when, for every $\varepsilon > 0$, there is an index $N$ beyond which any two terms are less than $\varepsilon$ apart. In symbols, this condition requires that $|a_m - a_n| < \varepsilon$ whenever both $m > N$ and $n > N$. Because the bound $\varepsilon$ can be chosen arbitrarily small, the terms must eventually cluster together within any prescribed tolerance.

- A sequence is Cauchy if for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilon$ for all $m, n > N$.
- A contractive sequence, in which $|a_{n+1} - a_n| \le c |a_n - a_{n-1}|$ for some fixed factor $0 \le c < 1$, is always Cauchy.
- Having consecutive differences $|a_{n+1} - a_n|$ tend to zero does not guarantee that a sequence is Cauchy, as shown by the partial sums of the harmonic series.

A contractive sequence satisfies the Cauchy condition because the distance between consecutive terms shrinks by at least a fixed factor $c < 1$ at each step. By applying this inequality repeatedly, the step size $|a_{n+1} - a_n|$ is bounded by $c^{n-1} |a_2 - a_1|$, so consecutive gaps decay geometrically. When we bound the distance $|a_m - a_n|$ between any two terms with $m > n$ by summing the consecutive differences between them, the resulting sum is controlled by a geometric factor that can be made smaller than any $\varepsilon > 0$ for large $n$. Thus, shrinking consecutive steps by a fixed factor strictly less than $1$ forces all terms beyond a suitable index to lie within $\varepsilon$ of one another. By contrast, consecutive differences tending to zero is not enough for a sequence to be Cauchy. Even if $|a_{n+1} - a_n|$ approaches zero as $n$ grows, the accumulated distance $|a_m - a_n|$ between terms that are far apart need not become arbitrarily small. The partial sums of the harmonic series provide a counterexample to this tempting assumption.

## Cauchy sequences

Every convergent sequence in $\mathbb{R}$ is Cauchy. This property is central to the study of convergence in analysis. Whenever a sequence in $\mathbb{R}$ converges, it must be a Cauchy sequence. A similar characterization applies to infinite series through the Cauchy criterion for series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\epsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\epsilon$. In other words, the convergence of a series is equivalent to the condition that, given any $\epsilon > 0$, we can find an index $N$ such that for all indices $m \ge n > N$, the sum of the terms from $n$ to $m$ satisfies

$$
\left| \sum_{k=n}^{m} a_k \right| < \epsilon.
$$

Thus, the absolute value of any finite block of consecutive terms beyond $N$ remains strictly smaller than $\epsilon$. Conversely, if every such sum of consecutive terms beyond some index has absolute value less than $\epsilon$ for every positive $\epsilon$, then the series converges. The Cauchy criterion also extends to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\epsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. That is, for any $\epsilon > 0$, there exists an index $N$ such that for all $n, m > N$ and every $x$ in the set,

$$
|f_n(x) - f_m(x)| < \epsilon.
$$

This condition is both necessary and sufficient for the sequence of functions $(f_n)$ to converge uniformly on the given set. If the inequality holds for all $x$ in the set beyond a single index $N$ for each positive $\epsilon$, then uniform convergence on that set is guaranteed.

## Cauchy sequences

The study of Cauchy sequences relies on several fundamental properties of completeness and convergence. Every closed subset of a complete metric space is itself complete with the same metric. In other words, if $(X, d)$ is a complete metric space and $F \subseteq X$ is a closed subset, then $(F, d)$ is also a complete metric space. Completeness is therefore inherited by any closed subset when the original metric $d$ is restricted to that subset. Another key property connects the convergence of a Cauchy sequence to the behavior of its subsequences. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. Specifically, if $(x_n)$ is a Cauchy sequence and a subsequence $(x_{n_k})$ converges to a limit $L$, then the entire sequence $(x_n)$ converges to $L$ as well. Thus, finding a single convergent subsequence is enough to establish the convergence of the full Cauchy sequence and determine its limit.

- Every closed subset $F$ of a complete metric space $(X, d)$ is complete with the same metric $d$.
- A Cauchy sequence $(x_n)$ that possesses a subsequence $(x_{n_k})$ converging to $L$ must itself converge to $L$.
- The product $(a_n b_n)$ of two Cauchy sequences $(a_n)$ and $(b_n)$ of real numbers is also a Cauchy sequence.

When working with real numbers, Cauchy sequences also behave well under multiplication. The product of two Cauchy sequences of real numbers is a Cauchy sequence. That is, if $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then their termwise product $(a_n b_n)$ is a Cauchy sequence in $\mathbb{R}$. Together, these three properties provide essential tools for working with Cauchy sequences in metric spaces and in the real numbers.
