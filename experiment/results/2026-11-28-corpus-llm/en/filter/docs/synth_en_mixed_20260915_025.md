## Cauchy sequences

Let $(X, d)$ be a complete metric space, and let $F \subseteq X$ be a closed subset. Equipped with the same metric $d$, the subset $F$ is itself a complete metric space. Indeed, if $(x_n)$ is a Cauchy sequence in $F$, then $(x_n)$ is also a Cauchy sequence in $X$. Because $(X, d)$ is complete, $(x_n)$ converges to a limit $x \in X$. Since $F$ is closed in $X$ and every term $x_n$ belongs to $F$, this limit $x$ must belong to $F$. Thus $(x_n)$ converges in $F$, which shows that $(F, d)$ is complete. Turning to the condition for a sequence to be Cauchy, having consecutive differences tend to zero is not enough. In symbols, a sequence $(s_n)$ can satisfy the following limit without being a Cauchy sequence.

$$
\lim_{n \to \infty} |s_{n+1} - s_n| = 0
$$

The partial sums of the harmonic series provide a counterexample to this condition. For this sequence, the $n$-th partial sum $H_n$ is given by the following formula, and the difference between consecutive terms tends to zero as $n$ grows.

$$
H_n = \sum_{k=1}^{n} \frac{1}{k}
$$

Nevertheless, the sequence $(H_n)$ is not Cauchy. Even when a sequence is genuinely Cauchy, it need not converge within the space where its terms lie. In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$. The decimal approximations of the square root of 2 form such a sequence. Each term in this sequence of decimal approximations is a rational number, and the sequence itself is Cauchy. However, this sequence does not converge in $\mathbb{Q}$.

## Cauchy sequences

A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that for all $m, n \ge N$,

$$
|a_m - a_n| < \varepsilon.
$$

This condition captures the idea that the terms of the sequence eventually cluster arbitrarily close to one another. Every convergent sequence in $\mathbb{R}$ is Cauchy. Thus, convergence in $\mathbb{R}$ always implies the Cauchy condition. Conversely, in $\mathbb{R}$ every Cauchy sequence converges, and this property is equivalent to the completeness of $\mathbb{R}$. Combining these two facts, a sequence in $\mathbb{R}$ converges if and only if it is Cauchy. This equivalence is central to the study of real sequences because it characterizes convergence purely in terms of the sequence itself, without needing to identify a limit in advance. The same idea applies directly to infinite series. By the Cauchy criterion for series, a series $\sum a_k$ converges if and only if, for every positive $\varepsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that whenever $m > n \ge N$,

$$
\left| \sum_{k=n+1}^{m} a_k \right| < \varepsilon.
$$

Because the difference between two partial sums of a series is a sum of consecutive terms, this criterion states that a series converges if and only if its sequence of partial sums is Cauchy.

## Cauchy sequences

The study of Cauchy sequences centers on several fundamental properties that describe how these sequences behave and interact with convergence and completeness. In particular, the relationship between a Cauchy sequence and its subsequences provides a direct way to establish convergence for the entire sequence. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. In formal terms, if $(x_n)$ is a Cauchy sequence and $(x_{n_k})$ is a subsequence of $(x_n)$ such that $x_{n_k} \to L$, then $x_n \to L$ as well. This means that once a single subsequence is known to approach a limit, the entire Cauchy sequence must approach that exact same limit. Beyond convergence through subsequences, Cauchy sequences of real numbers also satisfy a basic boundedness property. Every Cauchy sequence of real numbers is bounded. Specifically, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound $M$ such that $|x_n| \le M$ for all $n$. Thus, no Cauchy sequence of real numbers can grow without bound. In the broader setting of complete metric spaces, these ideas connect naturally to the behavior of contractions. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. If $(X, d)$ is a non-empty complete metric space and $T \colon X \to X$ is a contraction, then there is a unique point $x \in X$ satisfying $T(x) = x$. In other words, such a mapping cannot have zero fixed points, nor can it have two or more distinct fixed points. The key points of this section can be summarized as follows:

- If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
- Every Cauchy sequence of real numbers is bounded.
- By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.

Together, these three results capture the core behavior of Cauchy sequences, their boundedness in the real numbers, and the uniqueness of fixed points for contractions on non-empty complete metric spaces.

## Cauchy sequences

By the Cauchy criterion for uniform convergence, a sequence of functions $(f_n)$ converges uniformly on a set $S$ if and only if, for every $\varepsilon > 0$, there is an index $N$ such that $|f_n(x) - f_m(x)| < \varepsilon$ whenever $n, m \ge N$ and $x \in S$. In other words, the values $f_n(x)$ and $f_m(x)$ become arbitrarily close to each other simultaneously for every $x$ in the set once both indices pass $N$. This equivalence characterizes uniform convergence on a set solely through the mutual closeness of the functions in the sequence. Next, we consider sequences whose consecutive terms move closer together at a steady rate. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor $c < 1$ at each step, is Cauchy. That is, if $|x_{n+1} - x_n| \le c |x_n - x_{n-1}|$ for a fixed $c$ with $0 \le c < 1$, then the sequence $(x_n)$ is a Cauchy sequence. Because the step sizes shrink by at least the factor $c < 1$ at every step, the sequence satisfies the Cauchy property. Finally, the Cauchy property is preserved under multiplication of real sequences. The product of two Cauchy sequences of real numbers is a Cauchy sequence. Specifically, if $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, then the sequence $(a_n b_n)$ formed by their termwise products is also a Cauchy sequence.

| Topic | Condition | Conclusion |
| --- | --- | --- |
| Uniform convergence on a set $S$ | For every $\varepsilon > 0$, there is an index $N$ with $|f_n(x) - f_m(x)| < \varepsilon$ for all $n, m \ge N$ and $x \in S$ | The sequence $(f_n)$ converges uniformly on $S$ (and conversely) |
| Contractive sequence | Distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step | The sequence is Cauchy |
| Product of real sequences | $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers | The product sequence $(a_n b_n)$ is a Cauchy sequence |

Together, these three results summarize how uniform convergence, contractive steps, and termwise products relate to the Cauchy condition.
