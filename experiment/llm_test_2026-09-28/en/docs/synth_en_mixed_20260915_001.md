## Cauchy sequences

A sequence $(a_n)$ is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart. Formally, this means that for every $\varepsilon > 0$, there exists an index $N$ such that for all integers $m, n > N$, the terms satisfy a precise bound:

$$
|a_m - a_n| < \varepsilon
$$

We can examine this property within the rational numbers $\mathbb{Q}$. In the rationals there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of the square root of $2$. To see this, let $(a_n)$ be the sequence of truncated decimal expansions of the square root of $2$, where each term is rational, beginning with $a_1 = 1.4$, $a_2 = 1.41$, and $a_3 = 1.414$. For any chosen index $N$, if both $m$ and $n$ exceed $N$, the rational values $a_m$ and $a_n$ agree through their first $N$ decimal places. The absolute difference between any two such terms is bounded by the magnitude of that shared decimal position:

$$
|a_m - a_n| < 10^{-N}
$$

Given any $\varepsilon > 0$, we can choose $N$ large enough so that $10^{-N} \le \varepsilon$, ensuring the sequence is Cauchy. However, because the square root of $2$ is not a rational number, this sequence of rational decimal approximations fails to converge in $\mathbb{Q}$.

## Cauchy sequences

In the real numbers $\mathbb{R}$, there is an intimate relationship between sequences that converge and sequences that satisfy the Cauchy criterion. Every convergent sequence in $\mathbb{R}$ is Cauchy. Conversely, in $\mathbb{R}$ every Cauchy sequence converges. This convergence of all Cauchy sequences in $\mathbb{R}$ is equivalent to the completeness of $\mathbb{R}$. Together, these results establish that within the real number system, being a Cauchy sequence is identical to being a convergent sequence.

| Sequence type in $\mathbb{R}$ | Implication | Resulting sequence type in $\mathbb{R}$ | Connection to the real number system |
| --- | --- | --- | --- |
| Convergent sequence | implies | Cauchy sequence | Holds directly for all convergent sequences in $\mathbb{R}$ |
| Cauchy sequence | implies | Convergent sequence | Equivalent to the completeness of $\mathbb{R}$ |

Because every convergent sequence in $\mathbb{R}$ is Cauchy, convergence guarantees the Cauchy property. Because in $\mathbb{R}$ every Cauchy sequence converges, the Cauchy property likewise guarantees convergence. This means that a sequence in $\mathbb{R}$ converges if and only if it is a Cauchy sequence. The fact that every Cauchy sequence in $\mathbb{R}$ converges reflects the fundamental nature of the real line, as this behavior is equivalent to the completeness of $\mathbb{R}$. Through this equivalence, the completeness of $\mathbb{R}$ ensures that no Cauchy sequences fail to reach a limit in $\mathbb{R}$.

## Cauchy sequences

When studying the behavior of sequences, Cauchy sequences play an essential role in understanding convergence across different number systems. The relationship between convergence and the Cauchy property highlights fundamental differences between the rational numbers and the real numbers. In the real numbers $\mathbb{R}$, sequences that settle down to a limiting value exhibit this characteristic internal clustering. However, passing to a smaller set of numbers like the rationals $\mathbb{Q}$ can prevent a sequence from arriving at an internal limit. The following core points summarize this behavior:

- Every convergent sequence in $\mathbb{R}$ is Cauchy.
- In the rationals there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of the square root of $2$.

These facts illustrate that the Cauchy condition reliably reflects convergence in the real numbers, yet it cannot ensure that a limit exists if one restricts attention entirely to the rational numbers. While every sequence of real numbers that converges is automatically Cauchy, a sequence of rational numbers may have terms that cluster arbitrarily close together without their target value belonging to the set of rational numbers. Consequently, decimal approximations of the square root of $2$ form a Cauchy sequence within the rationals that nonetheless fails to converge in $\mathbb{Q}$.

## Cauchy sequences

A central topic in real analysis is the behavior of sequences whose elements become arbitrarily close to one another. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart. This condition focuses entirely on the internal clustering of the terms without referencing an external limiting value. In the real numbers, this internal clustering guarantees that the sequence actually approaches a destination within the set. Specifically, in $\mathbb{R}$ every Cauchy sequence converges, and this behavior is fundamentally intertwined with the foundational structure of the real continuum. Indeed, the statement that every Cauchy sequence converges in $\mathbb{R}$ is equivalent to the completeness of $\mathbb{R}$.

| Concept | Mathematical formulation or equivalent property |
| :--- | :--- |
| Cauchy sequence | For every $\epsilon > 0$, there exists an index $N$ such that any two terms $x_n$ and $x_m$ with $n, m > N$ satisfy $|x_n - x_m| < \epsilon$. |
| Convergence in $\mathbb{R}$ | In $\mathbb{R}$ every Cauchy sequence converges. |
| Structural equivalence | The convergence of every Cauchy sequence in $\mathbb{R}$ is equivalent to the completeness of $\mathbb{R}$. |

Understanding these statements reveals how proximity between individual terms relates to the broader setting in which those terms live. Because a sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart, one can identify convergence purely through term comparisons. Furthermore, knowing that every Cauchy sequence converges in $\mathbb{R}$ precisely because of the completeness of $\mathbb{R}$ confirms that the real line contains no missing points.
