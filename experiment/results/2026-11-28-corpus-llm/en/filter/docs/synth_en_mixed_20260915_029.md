## Supremum

The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. In other words, if $A \subset \mathbb{R}$ is non-empty and bounded above, then the supremum of $A$, denoted $\sup A$, exists as an element of $\mathbb{R}$. This fundamental property ensures that $\mathbb{R}$ contains a supremum for every such set. Once existence is guaranteed by the completeness axiom, a natural question is whether a set can have more than one supremum. A set has at most one supremum. That is, if a set $A$ has a supremum, that supremum is unique. If $s_1$ and $s_2$ are both suprema of the same set $A$, then it must be the case that $s_1 = s_2$. Together with the completeness axiom, this uniqueness means that every non-empty set bounded above in $\mathbb{R}$ has a single, well-defined supremum, $\sup A$. Having established existence and uniqueness, we can also consider whether the supremum belongs to the set itself. When the supremum of a set belongs to it, the supremum is the maximum of the set. Expressed in symbols, if $s = \sup A$ and $s \in A$, then $s = \max A$. In this case, the unique supremum of $A$ is not merely a real number associated with $A$, but an actual element of $A$ that serves as its maximum. Thus, the completeness axiom guarantees the existence of $\sup A$ for non-empty sets bounded above in $\mathbb{R}$, uniqueness ensures there is at most one such value, and membership in the set identifies it as the maximum.

## Supremum

The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. In other words, a number $m$ is a lower bound of $A$ if $m \le x$ for every $x \in A$, and the infimum of $A$, denoted $\inf A$, is the largest among all such numbers $m$. Thus, $\inf A$ is itself a lower bound of $A$, meaning $\inf A \le x$ for all $x \in A$. Moreover, if $m$ is any lower bound of $A$, then $m \le \inf A$. This characterization captures the idea of a greatest lower bound directly from the ordering of the numbers. Closely related to the study of bounds is the Archimedean property, which is a consequence of the completeness axiom. The Archimedean property states that the set of natural numbers, $\mathbb{N}$, is not bounded above in $\mathbb{R}$. This means that there is no real number $M \in \mathbb{R}$ such that $n \le M$ for every natural number $n \in \mathbb{N}$. Equivalently, for any real number $M \in \mathbb{R}$, one can always find a natural number $n \in \mathbb{N}$ that exceeds it, so that $M < n$. Because the natural numbers have no upper bound in $\mathbb{R}$, they grow without any ceiling in the real number system. Returning to lower bounds, one can relate the infimum of a set to a supremum. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we write $-A = \{-x : x \in A\}$ for the set of negatives of the elements of $A$, this relationship is expressed as $\inf A = -\sup(-A)$. Because $A$ is non-empty, the set $-A$ is also non-empty. Furthermore, if $m$ is a lower bound of $A$, so that $m \le x$ for all $x \in A$, then $-x \le -m$ for all $x \in A$, which shows that $-m$ is an upper bound of $-A$. Therefore, the greatest lower bound of $A$ corresponds to the negative of the least upper bound of $-A$.

## Supremum

The supremum of a set $A$ is the least of the upper bounds of $A$. In other words, if we consider all upper bounds of $A$, the supremum is the smallest among them. We denote the supremum of $A$ by $\sup A$.

$$
\sup A = \min \{ u : u \text{ is an upper bound of } A \}
$$

This notion of a least upper bound provides the foundation for analyzing the behavior of sequences. Consider an increasing sequence $(x_n)$ that is bounded above. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. That is, if we form the set $\{ x_k : k \ge 1 \}$ of all terms of the sequence, the sequence approaches the least upper bound of this set as its index grows.

$$
\lim_{n \to \infty} x_n = \sup \{ x_k : k \ge 1 \}
$$

This result shows that an increasing sequence bounded above always has a limit, and that limit is precisely the supremum of its terms. We can now turn to a bounded sequence $(a_n)$, which need not be increasing. For each index $n$, we consider the set of terms with index at least $n$, namely $\{ a_k : k \ge n \}$, and take its supremum, $\sup_{k \ge n} a_k$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$.

$$
\limsup_{n \to \infty} a_n = \lim_{n \to \infty} \left( \sup_{k \ge n} a_k \right)
$$

In this way, the limit superior is obtained by taking the supremum of the tail of the sequence from index $n$ onward and then letting $n$ grow.

## Supremum

The concept of a supremum is central to the study of bounded sets. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $u$ is an upper bound of $A$ if $a \le u$ for all $a \in A$. In other words, no element of $A$ can exceed an upper bound of $A$. This condition characterizes what it means for a number to lie at or above all members of the set. Building on this idea, we can compare the suprema of two sets when one is contained in the other. If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equal to the supremum of $B$. Symbolically, if $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$. Because every element of $A$ also belongs to $B$, any upper bound of $B$ is greater than or equal to every element of $A$, and therefore is also an upper bound of $A$. Consequently, the supremum of $A$ cannot exceed the supremum of $B$.

- An upper bound of a set $A$ is a number $u$ such that $a \le u$ for all $a \in A$.
- If $A$ is non-empty, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$.
- For non-empty sets $A$ and $B$ that are bounded above, the supremum of the set of sums $a + b$ is $\sup A + \sup B$.

Finally, we consider how the supremum behaves when two sets are combined by addition. For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. Written in notation, if $A$ and $B$ are non-empty and bounded above, and $A + B = \{a + b : a \in A, b \in B\}$, then $\sup(A + B) = \sup A + \sup B$. Restated, taking the supremum of all pairwise sums from $A$ and $B$ yields the exact same value as adding the supremum of $A$ and the supremum of $B$ together. Together, these three facts describe how upper bounds, set inclusion, and addition interact with the supremum.
