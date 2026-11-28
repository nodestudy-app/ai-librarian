## Supremum

For non-empty sets $A$ and $B$ that are bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. If we denote the set of all such sums by $A + B = \{a + b : a \in A, b \in B\}$, this property can be written in formal notation.

$$
\sup(A + B) = \sup A + \sup B
$$

In other words, taking the supremum of a sum of two bounded-above, non-empty sets gives the exact same value as adding their individual suprema together. Since $A$ and $B$ are both non-empty and bounded above, $\sup A$ and $\sup B$ both exist, and their sum $\sup A + \sup B$ is therefore well-defined. For any $a \in A$ and $b \in B$, we have $a \le \sup A$ and $b \le \sup B$, so $a + b \le \sup A + \sup B$, which shows that $\sup A + \sup B$ is an upper bound for $A + B$. Conversely, because $\sup(A + B)$ is the least upper bound of $A + B$, it follows that $\sup(A + B) \le \sup A + \sup B$, and the reverse inequality $\sup A + \sup B \le \sup(A + B)$ establishes the equality. The notion of supremum also governs the convergence of monotone sequences. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. If $(x_n)$ is an increasing sequence bounded above and $S = \{x_n : n \in \mathbb{N}\}$ is the set of its terms, then the limit of $(x_n)$ is $\sup S$.

$$
\lim_{n \to \infty} x_n = \sup \{x_n : n \in \mathbb{N}\}
$$

Restated, an increasing sequence cannot fail to converge as long as its terms remain below some upper bound, and its limit is precisely the least upper bound of those terms. Because the sequence is increasing and bounded above, the set of its terms is non-empty and bounded above, so $\sup S$ exists and the sequence approaches it. Finally, the completeness of the real numbers yields a fundamental property of the natural numbers. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in $\mathbb{R}$. In other words, there is no real number $M$ such that $n \le M$ for every $n \in \mathbb{N}$.

$$
\forall M \in \mathbb{R}, \ \exists n \in \mathbb{N} \text{ such that } n > M
$$

Equivalently, no matter how large a real number is chosen, one can always find a natural number that exceeds it. This property follows directly from the completeness axiom and confirms that $\mathbb{N}$ has no upper bound in $\mathbb{R}$.

## Supremum

The supremum of a set $A$ is the least of the upper bounds of $A$. In other words, if we consider all upper bounds of $A$, the supremum $\sup A$ is the smallest among them. Any number that is an upper bound of $A$ is therefore at least as large as $\sup A$. At the same time, $\sup A$ itself is an upper bound of $A$, so no element of $A$ exceeds $\sup A$. This single value captures the tightest possible upper bound for the set $A$. The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. Whenever a subset $A$ of $\mathbb{R}$ is non-empty and possesses at least one upper bound, the axiom guarantees that $\sup A$ exists as a real number. Thus, the completeness axiom ensures that the process of taking the supremum of a non-empty, bounded-above set always yields a well-defined element of $\mathbb{R}$.

| Concept | Statement | Notation |
| --- | --- | --- |
| Supremum of $A$ | The least of the upper bounds of $A$ | $\sup A$ |
| Completeness axiom | Every non-empty set bounded above has a supremum in $\mathbb{R}$ | $\sup A \in \mathbb{R}$ |
| Limit superior | The limit, as $n$ grows, of the supremum of terms with index at least $n$ | $\limsup_{n \to \infty} a_n$ |

Building on the notion of a supremum, we can describe the long-term upper behavior of a bounded sequence $(a_n)$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. In notation, this is written as $\limsup_{n \to \infty} a_n = \lim_{n \to \infty} \sup_{k \ge n} a_k$. For each $n$, the expression $\sup_{k \ge n} a_k$ takes the least upper bound of the tail consisting of all terms $a_k$ with $k \ge n$. Because the sequence $(a_n)$ is bounded, each tail set is non-empty and bounded above, so by the completeness axiom its supremum $\sup_{k \ge n} a_k$ exists in $\mathbb{R}$. Taking the limit of these tail suprema as $n$ grows then produces the limit superior of the sequence.

## Supremum

For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. In symbols, if $-A = \{-x : x \in A\}$, then $\inf A = -\sup(-A)$. This relationship connects the infimum of $A$ directly to the supremum of $-A$. Because $A$ is non-empty and bounded below, the infimum of $A$ is obtained by negating the supremum of the negated set $-A$. Thus, the infimum of a non-empty set bounded below can always be expressed in terms of a supremum. The supremum of a set need not belong to the set itself. For instance, the open interval $(0, 1)$ has supremum $1$, even though $1$ is not an element of $(0, 1)$. In notation, $\sup(0, 1) = 1$ while $1 \notin (0, 1)$. This example shows that the supremum of a set can lie outside the set. Consequently, belonging to the set is not a requirement for a number to be its supremum. If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equal to the supremum of $B$. Formally, when $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, we have $\sup A \leq \sup B$. In other words, enlarging a bounded-above set cannot decrease its supremum, and passing to a non-empty subset cannot increase it. This property compares the suprema of two sets whenever one non-empty set is contained in another set that is bounded above.

| Property | Condition | Result |
| --- | --- | --- |
| Infimum via supremum | $A \neq \emptyset$, $A$ bounded below | $\inf A = -\sup(-A)$ |
| Membership of supremum | Open interval $(0, 1)$ | $\sup(0, 1) = 1$ and $1 \notin (0, 1)$ |
| Monotonicity of supremum | $A \neq \emptyset$, $A \subseteq B$, $B$ bounded above | $\sup A \leq \sup B$ |

Together, these three facts summarize how the supremum relates to the infimum, to set membership, and to set inclusion.

## Supremum

An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In other words, a number $u$ is an upper bound of $A$ if $x \le u$ for all $x \in A$. Every element of $A$ lies at or below any upper bound of $A$. This condition characterizes what it means for a number to bound $A$ from above. A set has at most one supremum. That is, if a set $A$ has a supremum, that supremum is unique, so there cannot be two distinct suprema of $A$. In formal terms, if both $s_1$ and $s_2$ are suprema of $A$, then $s_1 = s_2$. The uniqueness of the supremum is a fundamental property for the study of bounded sets. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. A lower bound of $A$ is a number $l$ such that $l \le x$ for all $x \in A$. Among all such numbers $l$ that are less than or equal to every element of $A$, the infimum of $A$ is the greatest one. Thus, if $m$ is the infimum of $A$, then $m \le x$ for all $x \in A$, and $l \le m$ for every lower bound $l$ of $A$.

| Concept | Characterization | Key Property |
| --- | --- | --- |
| Upper bound of $A$ | A number $u$ with $x \le u$ for all $x \in A$ | Bounds $A$ from above |
| Supremum of $A$ | — | At most one exists for a given set |
| Infimum of $A$ | The greatest number $m$ with $m \le x$ for all $x \in A$ | Greatest of the lower bounds of $A$ |

Together, these facts describe upper bounds, the uniqueness of the supremum, and the infimum as the greatest lower bound of a set $A$.
