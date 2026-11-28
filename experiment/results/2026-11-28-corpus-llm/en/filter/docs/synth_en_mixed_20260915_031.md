## Supremum

An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $u$ is an upper bound of $A$ if $u \ge a$ for all $a \in A$. Equivalently, every element $a$ in $A$ satisfies $a \le u$. This condition characterizes what it means for a number to bound the set $A$ from above. When two non-empty sets $A$ and $B$ are both bounded above, we can consider the set of all sums $a + b$, where $a \in A$ and $b \in B$. For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. Writing $A + B = \{a + b : a \in A, b \in B\}$, this states that $\sup(A + B) = \sup A + \sup B$. In other words, taking the supremum of the sum of two non-empty sets bounded above yields the same result as adding their individual suprema. A related property connects the infimum of a set to the supremum of the set formed by its negatives. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. Denoting the set of negatives by $-A = \{-a : a \in A\}$, this relation is written as $\inf A = -\sup(-A)$. That is, for any non-empty set $A$ bounded below, one obtains $\inf A$ by negating $\sup(-A)$.

- An upper bound of a set $A$ is a number $u$ such that $u \ge a$ for every $a \in A$.
- For non-empty sets $A$ and $B$ bounded above, $\sup(A + B) = \sup A + \sup B$, where $A + B = \{a + b : a \in A, b \in B\}$.
- For a non-empty set $A$ bounded below, $\inf A = -\sup(-A)$, where $-A = \{-a : a \in A\}$.

Together, these three statements summarize how upper bounds, sums of suprema, and infima via negatives are related.

## Supremum

A set has at most one supremum. In other words, if a set $A$ has a supremum, that supremum is unique. If $s_1$ and $s_2$ are both suprema of $A$, then $s_1 = s_2$. Because of this uniqueness, we may refer to the supremum of $A$ and denote it by $\sup A$ whenever it exists. However, a supremum need not exist in every number system, even under natural conditions. The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above that have no supremum in $\mathbb{Q}$. Equivalently, there exists a subset $A \subseteq \mathbb{Q}$ with $A \neq \emptyset$ such that $A$ is bounded above, yet no element of $\mathbb{Q}$ is the supremum of $A$.

| Concept | Characterization | Key Property |
| --- | --- | --- |
| Supremum ($\sup A$) | Unique when it exists | At most one per set; may not exist in $\mathbb{Q}$ for non-empty subsets bounded above |
| Lower bound of $A$ | Number $m$ with $m \le a$ for all $a \in A$ | Provides the basis for the infimum |
| Infimum ($\inf A$) | Greatest of the lower bounds of $A$ | Satisfies $m \le \inf A \le a$ for any lower bound $m$ and all $a \in A$ |

Alongside the supremum, we consider the infimum of a set $A$. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. Specifically, a number $m$ is a lower bound of $A$ when $m \le a$ for every $a \in A$. Among all such lower bounds, the infimum $\inf A$ is the largest, so $\inf A \le a$ for all $a \in A$ and $m \le \inf A$ for every lower bound $m$ of $A$.

## Supremum

The supremum of a set $A$ is the least of the upper bounds of $A$. In other words, $\sup A$ is an upper bound of $A$ that is less than or equal to every other upper bound of $A$. This characterization identifies $\sup A$ among all upper bounds of $A$. The supremum of a set need not belong to the set itself. For example, the open interval $(0, 1)$ has supremum $1$, even though $1 \notin (0, 1)$. Thus, $\sup A$ can lie outside $A$ while still serving as the least of the upper bounds of $A$.

| Concept | Property |
| :--- | :--- |
| Supremum of $A$ | The least of the upper bounds of $A$ |
| Membership | $\sup A$ need not belong to $A$, as in $\sup(0, 1) = 1$ |
| Increasing bounded sequence | Converges to the supremum of the set of its terms |

The supremum also describes the limit of certain sequences. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. If $(a_n)$ is an increasing sequence that is bounded above, then $(a_n)$ converges to $\sup\{a_n\}$. In this way, the least of the upper bounds of the set of terms is the limit of the sequence.

## Supremum

Suppose that $A$ is a non-empty set, $A$ is contained in $B$, and $B$ is bounded above. Then the supremum of $A$ is less than or equal to the supremum of $B$. In formal notation, if $\emptyset \neq A \subseteq B$ and $B$ is bounded above, then $\sup A \le \sup B$. This order relation between suprema allows us to compare the suprema of nested sets. Consider a bounded sequence $(x_k)$ and, for each index $n$, the set of terms with index at least $n$. Because $(x_k)$ is bounded, this set of tail terms is non-empty and bounded above for every $n$. Moreover, as $n$ grows, the set of terms with index at least $n + 1$ is non-empty and contained in the set of terms with index at least $n$. By the previous result, the supremum of the terms with index at least $n + 1$ is less than or equal to the supremum of the terms with index at least $n$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$.

$$
\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left( \sup_{k \ge n} x_k \right)
$$

Not every subset of the real numbers $\mathbb{R}$ is bounded above, however. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in $\mathbb{R}$. Stated another way, there is no real number $M$ such that $n \le M$ for every natural number $n \in \mathbb{N}$.

$$
\forall M \in \mathbb{R}, \; \exists n \in \mathbb{N} \text{ such that } n > M
$$

Consequently, the set $\mathbb{N}$ has no upper bound in $\mathbb{R}$ and cannot be treated in the same way as the bounded sets above.
