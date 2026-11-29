## Supremum

The Archimedean property is a consequence of the completeness axiom. It states that the set of natural numbers $\mathbb{N}$ is not bounded above in $\mathbb{R}$. In other words, no real number serves as an upper bound for $\mathbb{N}$. For every $x \in \mathbb{R}$, there exists $n \in \mathbb{N}$ such that $n > x$. This property is central to the study of the real numbers and their order structure. Next, consider how the supremum behaves with respect to set inclusion. If $A$ is non-empty, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$. Because $A$ is contained in $B$, any upper bound of $B$ is also an upper bound of $A$. Consequently, the least upper bound of $A$ cannot exceed the least upper bound of $B$. Monotonicity of the supremum under inclusion follows directly from these conditions.

| Property or Result | Key Condition | Conclusion |
| --- | --- | --- |
| Archimedean property | Completeness axiom holds in $\mathbb{R}$ | $\mathbb{N}$ is not bounded above in $\mathbb{R}$ |
| Monotonicity of supremum | $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above | $\sup A \le \sup B$ |
| Failure in $\mathbb{Q}$ | Non-empty subset of $\mathbb{Q}$ bounded above | No supremum in $\mathbb{Q}$ need exist |

In contrast to the real numbers, the rationals lack the least-upper-bound property. Specifically, there are non-empty subsets of $\mathbb{Q}$ that are bounded above yet have no supremum in $\mathbb{Q}$. A subset of $\mathbb{Q}$ may therefore have upper bounds in $\mathbb{Q}$ without possessing a least upper bound within $\mathbb{Q}$. This contrast highlights the difference between $\mathbb{Q}$ and $\mathbb{R}$ regarding completeness.

## Supremum

Consider two non-empty sets $A$ and $B$ that are bounded above. When we form the set of all sums $a + b$, where $a \in A$ and $b \in B$, we can denote this set by $A + B = \{a + b : a \in A, b \in B\}$. For any such non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. In formal notation, this identity is written as $\sup(A + B) = \sup A + \sup B$. In other words, taking the supremum of the pointwise sums of elements from $A$ and $B$ yields the exact same value as adding the supremum of $A$ to the supremum of $B$. This property shows how the supremum interacts with the addition of sets. Alongside the supremum, we consider the corresponding concept for lower bounds, known as the infimum. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. A number $m$ is a lower bound of $A$ when $m \le a$ for all $a \in A$. Among all such numbers $m$ that lie at or below every element of $A$, the infimum, denoted $\inf A$, is the largest one. Equivalently, $\inf A$ is a lower bound of $A$, and any other lower bound $m$ of $A$ satisfies $m \le \inf A$. Thus, the infimum captures the tightest possible lower bound for the set $A$. The infimum of a set is directly connected to the supremum through negation. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we denote the set of negated elements by $-A = \{-a : a \in A\}$, this relationship is expressed as $\inf A = -\sup(-A)$. Therefore, finding the greatest lower bound of $A$ corresponds to finding the least upper bound of $-A$ and changing its sign.

## Supremum

When the supremum of a set belongs to it, the supremum is the maximum of the set. If $S$ is a set and its supremum $\sup S$ is an element of $S$, then $\sup S$ is the maximum of $S$.

$$
\sup S \in S \implies \sup S = \max S.
$$

Consider now an increasing sequence $(a_n)$ that is bounded above, and let $A$ be the set of its terms. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. Thus, the sequence $(a_n)$ converges to $\sup A$, which we write as:

$$
\lim_{n \to \infty} a_n = \sup A.
$$

In other words, as the index grows, the terms of the increasing and bounded-above sequence approach the supremum of the set of all its terms. If this supremum happens to belong to the set $A$, then it is also the maximum of that set. We now turn to the limit superior of a bounded sequence $(x_n)$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. For each $n$, we take the supremum of the terms with index at least $n$, written as $\sup_{k \ge n} x_k$. The limit superior of $(x_n)$ is then the limit of these suprema as $n$ grows:

$$
\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left( \sup_{k \ge n} x_k \right).
$$

Restating this, we first form the supremum of all terms from index $n$ onward, and then take the limit of those suprema as $n$ increases.

## Supremum

An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $u$ is an upper bound of $A$ when $a \le u$ for all $a \in A$. Equivalently, every element $a$ in $A$ satisfies $a \le u$, so no element of $A$ exceeds $u$. Any number that is at least as large as every member of $A$ serves as an upper bound of $A$. This notion of an upper bound of $A$ provides the basis for describing the supremum of $A$. The supremum of $A$ is the least of the upper bounds of $A$. That is, a number $s$ is the supremum of $A$ if $s$ is an upper bound of $A$ and $s \le u$ for every upper bound $u$ of $A$. Because $s$ is itself an upper bound of $A$, every element $a \in A$ satisfies $a \le s$. At the same time, no upper bound of $A$ can be strictly smaller than $s$, since $s$ is less than or equal to all upper bounds of $A$. In other words, among all numbers that are greater than or equal to every element of $A$, the supremum of $A$ is the smallest one. A set has at most one supremum. This uniqueness follows directly from the fact that the supremum of $A$ is the least of the upper bounds of $A$. Suppose that $s_1$ and $s_2$ are both suprema of the same set $A$. Since $s_1$ is the least of the upper bounds of $A$ and $s_2$ is an upper bound of $A$, it must be that $s_1 \le s_2$. Likewise, since $s_2$ is the least of the upper bounds of $A$ and $s_1$ is an upper bound of $A$, it must also be that $s_2 \le s_1$. Thus, a set has at most one supremum.
