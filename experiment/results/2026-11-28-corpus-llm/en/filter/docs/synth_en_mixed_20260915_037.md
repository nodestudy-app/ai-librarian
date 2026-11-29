## Cauchy sequences

Let $(X, d)$ be a complete metric space, and let $F \subseteq X$ be a closed subset. Every closed subset of a complete metric space is itself complete with the same metric. In other words, $(F, d)$ is a complete metric space when equipped with the same metric $d$. Because $F$ is closed in $X$, any Cauchy sequence in $(F, d)$ is also a Cauchy sequence in $(X, d)$ and therefore converges in $X$ to a limit that belongs to $F$. Thus, every Cauchy sequence in $F$ has its limit in $F$, which means $(F, d)$ is complete. This completeness property is central when working with contractions on metric spaces. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. That is, for a non-empty complete metric space $(X, d)$ and a contraction $T : X \to X$, there exists a unique element $x \in X$ such that

$$
T(x) = x
$$

If $F \subseteq X$ is a non-empty closed subset that is mapped into itself by $T$, then $(F, d)$ is complete by the first property, so the Banach fixed-point theorem applies to $T$ on $F$ as well. Consequently, $T$ has a unique fixed point in $F$. Turning to sequences of real numbers, the product of two Cauchy sequences of real numbers is a Cauchy sequence. If $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then the sequence $(a_n b_n)$ is also a Cauchy sequence in $\mathbb{R}$. Because $(a_n)$ and $(b_n)$ are Cauchy sequences, both $b_n - b_m$ and $a_n - a_m$ become arbitrarily small for sufficiently large $m$ and $n$, and the product sequence $(a_n b_n)$ is therefore Cauchy. Together, these three results describe how completeness behaves under closed subsets, contractions, and products of real Cauchy sequences.

## Cauchy sequences

A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In other words, no matter how small a positive distance $\varepsilon$ is chosen, one can find a threshold index such that every pair of terms appearing after that index differs by less than $\varepsilon$. If the terms of the sequence are denoted by $a_n$, this condition requires that for every $\varepsilon > 0$, there exists an index $N$ such that $|a_n - a_m| < \varepsilon$ whenever $n > N$ and $m > N$. Notice that this condition compares any two terms beyond the index $N$, rather than comparing terms only to their immediate neighbours. This distinction matters because consecutive differences tending to zero is not enough for a sequence to be Cauchy. Even if the distance between each term and the next one becomes arbitrarily small as the index grows, two terms that are far apart in the sequence need not be close to each other. The partial sums of the harmonic series are a counterexample to the idea that vanishing consecutive differences guarantee the Cauchy property. In that sequence, the difference between consecutive partial sums tends to zero, yet the sequence fails to be Cauchy because terms sufficiently far apart do not stay within an arbitrary positive $\varepsilon$ of one another.

| Concept | Condition | Key feature |
| --- | --- | --- |
| Cauchy sequence | For every $\varepsilon > 0$, there is an index beyond which any two terms are less than $\varepsilon$ apart | Applies to all pairs of terms past the index |
| Vanishing consecutive differences | Consecutive terms grow arbitrarily close | Not sufficient for a sequence to be Cauchy, as shown by the partial sums of the harmonic series |
| Cauchy criterion for uniform convergence | For every $\varepsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set | Equivalent to uniform convergence of a sequence of functions on the set |

The same idea extends from sequences of numbers to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. Equivalently, for each $\varepsilon > 0$, a single index $N$ works simultaneously for every $x$ in the set, ensuring that $|f_n(x) - f_m(x)| < \varepsilon$ whenever $n > N$ and $m > N$. Because the criterion is an if-and-only-if statement, it both characterizes uniform convergence and provides a condition that holds whenever a sequence of functions converges uniformly on that set.

## Cauchy sequences

Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a sequence $(x_n)$ of real numbers converges to a limit in $\mathbb{R}$, then $(x_n)$ is a Cauchy sequence. This property links convergence in the real numbers to the Cauchy condition. Furthermore, every Cauchy sequence of real numbers is bounded. That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound that constrains all terms of $(x_n)$. Combining this with the previous fact, it follows that every convergent sequence in $\mathbb{R}$ is also bounded. However, the situation in the rationals is different from that in $\mathbb{R}$. In the rationals, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each decimal approximation of $\sqrt{2}$ is a rational number, yet the sequence of these approximations has no limit in $\mathbb{Q}$. This shows that being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence in $\mathbb{Q}$.

| Property | Domain | Statement |
| --- | --- | --- |
| Convergence implies Cauchy | $\mathbb{R}$ | Every convergent sequence in $\mathbb{R}$ is Cauchy. |
| Cauchy implies bounded | $\mathbb{R}$ | Every Cauchy sequence of real numbers is bounded. |
| Cauchy without convergence | $\mathbb{Q}$ | There are Cauchy sequences in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$, that do not converge in $\mathbb{Q}$. |
| Cauchy criterion for series | Series | A series converges if and only if, for every $\varepsilon > 0$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. |

The Cauchy condition also applies to series through the Cauchy criterion for series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. Formally, for a series $\sum a_k$ and any $\varepsilon > 0$, there exists an index $N$ such that $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$ whenever $n \ge m > N$. This criterion characterizes the convergence of a series entirely in terms of the absolute values of its finite sums of consecutive terms.

## Cauchy sequences

In $\mathbb{R}$, every Cauchy sequence converges. This property is equivalent to the completeness of $\mathbb{R}$. That is, saying that all Cauchy sequences in $\mathbb{R}$ have a limit in $\mathbb{R}$ says the same thing as saying that $\mathbb{R}$ is complete. A specific kind of sequence that satisfies the Cauchy condition is a contractive sequence. In a contractive sequence $(x_n)$, the distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step. In symbols, there is a constant $c$ with $0 < c < 1$ such that $|x_{n+2} - x_{n+1}| \le c |x_{n+1} - x_n|$ for every step. Because the gap between successive terms shrinks by at least this fixed factor, any contractive sequence is Cauchy. Combined with the completeness of $\mathbb{R}$, it follows that every contractive sequence in $\mathbb{R}$ also converges.

| Property or Condition | Key Relationship | Consequence |
| --- | --- | --- |
| Cauchy sequence in $\mathbb{R}$ | Equivalent to the completeness of $\mathbb{R}$ | Converges in $\mathbb{R}$ |
| Contractive sequence | $\|x_{n+2} - x_{n+1}\| \le c \|x_{n+1} - x_n\|$ with $0 < c < 1$ | Is Cauchy |
| Cauchy sequence with a convergent subsequence | Subsequence converges to a limit $L$ | Whole sequence converges to $L$ |

Another way to establish convergence is through subsequences. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. In other words, if $(x_n)$ is Cauchy and some subsequence $(x_{n_k})$ converges to a limit $L$, then $(x_n)$ itself converges to $L$. Once a single subsequence settles on $L$, the entire Cauchy sequence must share that same limit.
