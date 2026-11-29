## Supremum

A set has at most one supremum. In other words, if a set possesses a supremum, that supremum is unique and no two distinct values can both serve as the supremum of the same set. Suppose that $s_1$ and $s_2$ are both suprema of a set $A$. Because a set can have at most one supremum, it follows directly that

$$s_1 = s_2.$$

This uniqueness allows us to refer to the supremum of a set $A$ using the single notation $\sup A$. When comparing two sets, the supremum respects inclusion under the appropriate conditions. If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equal to the supremum of $B$. We can express this relationship in formal notation as

$$A \neq \emptyset, \quad A \subseteq B, \quad B \text{ bounded above} \implies \sup A \leq \sup B.$$

Restated, whenever a non-empty set $A$ is a subset of a set $B$ that is bounded above, the supremum of $A$ cannot exceed the supremum of $B$. Alongside the supremum, we also consider the infimum of a set. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. Specifically, a number $m$ is a lower bound of $A$ when $m \leq a$ for every $a \in A$. Among all such lower bounds, the infimum $\inf A$ is the largest, which we may write as

$$\inf A = \max \{ m : m \leq a \text{ for all } a \in A \}.$$

Thus, $\inf A$ is itself a lower bound of $A$, and any other number $m$ that satisfies $m \leq a$ for all $a \in A$ must satisfy $m \leq \inf A$.

## Supremum

The supremum of a set does not have to be an element of the set itself. For instance, the open interval $(0, 1)$ has supremum $1$, even though $1$ does not belong to $(0, 1)$. In symbols, $\sup (0, 1) = 1$ while $1 \notin (0, 1)$. This shows that a set can have a supremum without containing it. Next, consider a bounded sequence $(x_n)$. Its limit superior is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. In notation, $\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \sup \{x_k : k \ge n\}$. Here, for each $n$, we take the supremum over all terms $x_k$ with $k \ge n$, and then let $n$ grow.

- The supremum of a set need not belong to the set, as seen with $\sup (0, 1) = 1$.
- For a bounded sequence $(x_n)$, $\limsup_{n \to \infty} x_n$ is $\lim_{n \to \infty} \sup \{x_k : k \ge n\}$.
- For non-empty sets $A$ and $B$ bounded above, $\sup \{a + b : a \in A, b \in B\} = \sup A + \sup B$.

Finally, let $A$ and $B$ be non-empty sets that are bounded above. We can form the set of all sums $a + b$ with $a \in A$ and $b \in B$, written as $\{a + b : a \in A, b \in B\}$. The supremum of this set of sums is equal to the sum of the suprema of $A$ and $B$. In symbols, $\sup \{a + b : a \in A, b \in B\} = \sup A + \sup B$. Together, these three properties illustrate how the supremum behaves for sets, sequences, and sums of sets.

## Supremum

To understand the supremum, we first need the notion of an upper bound for a set $A$. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $M$ is an upper bound of $A$ if $x \le M$ for all $x \in A$. In other words, no element of $A$ exceeds an upper bound of $A$. Every element belonging to $A$ is either strictly less than $M$ or equal to $M$. The supremum of $A$ is the least of the upper bounds of $A$. That is, if $S$ is the supremum of $A$, then $S$ is itself an upper bound of $A$, and $S \le M$ for every upper bound $M$ of $A$. We often denote the supremum of $A$ by $\sup A$. Because $\sup A$ is an upper bound of $A$, we have $x \le \sup A$ for every $x \in A$. Furthermore, no number smaller than $\sup A$ can be an upper bound of $A$, since $\sup A$ is the least of all upper bounds of $A$. This characterization connects the supremum directly to the infimum when we reverse the signs of the elements in a set.

- An upper bound of a set $A$ is a number $M$ such that $x \le M$ for every $x \in A$.
- The supremum of $A$, written $\sup A$, is the least of the upper bounds of $A$.
- For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set $\{-x : x \in A\}$.

For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we write $-A = \{-x : x \in A\}$ for the set of negatives of the elements of $A$, this relationship is expressed as $\inf A = -\sup(-A)$. In other words, to find the infimum of a non-empty set $A$ that is bounded below, one can negate every element of $A$, take the supremum of the resulting set $-A$, and then negate that supremum. Thus, the infimum of $A$ is determined directly by the supremum of $-A$.

## Supremum

Every increasing sequence that is bounded above converges to the supremum of the set of its terms. In formal notation, if $(a_n)$ is an increasing sequence that is bounded above, then $(a_n)$ converges and its limit is the supremum of the set of its terms:

$$
\lim_{n \to \infty} a_n = \sup \{a_n\}
$$

Equivalently, any sequence whose terms never decrease and remain below some upper bound must approach the least upper bound of those terms. Because this convergence depends on the existence of a supremum, it is natural to ask whether every number system guarantees that suprema exist. The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above that have no supremum in $\mathbb{Q}$. Stated in symbols, there exists a non-empty subset $S \subseteq \mathbb{Q}$ that is bounded above, yet $S$ has no supremum in $\mathbb{Q}$. In other words, a non-empty set of rational numbers can have an upper bound without possessing a least upper bound within $\mathbb{Q}$. By contrast, the real numbers $\mathbb{R}$ are governed by the completeness axiom, which yields a key consequence for the natural numbers. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in $\mathbb{R}$. In formal notation, there is no real number $M \in \mathbb{R}$ such that $n \le M$ for all $n \in \mathbb{N}$, which can be written as:

$$
\forall M \in \mathbb{R}, \exists n \in \mathbb{N} \text{ such that } n > M
$$

This means that no matter how large a real number is chosen, it cannot serve as an upper bound for $\mathbb{N}$ in $\mathbb{R}$. Together, these properties show how the supremum governs the convergence of increasing bounded-above sequences, distinguishes $\mathbb{R}$ from $\mathbb{Q}$, and ensures that $\mathbb{N}$ is unbounded above in $\mathbb{R}$.
