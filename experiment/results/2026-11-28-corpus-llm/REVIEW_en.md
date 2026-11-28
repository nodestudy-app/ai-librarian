# Revisão manual: llm:agy:gemini-4-hydrogen-low#0da5626820ad (en)

Seed 20260915, 40 documentos de 4 páginas, densidade mixed, banco `99f08e941bee`, filtro `codex:gpt-6-luna`, gerado em 2026-11-28. 493 de 513 perguntas aceitas (taxa de rejeição 0.039).

| tópico | perguntas | aceitas | taxa de rejeição | veredictos |
|---|---|---|---|---|
| cauchy_sequences | 111 | 109 | 0.018 | ACCEPT 109, ANSWERED_ELSEWHERE 2 |
| estimators | 98 | 95 | 0.0306 | ACCEPT 95, ANSWERED_ELSEWHERE 3 |
| expectation | 108 | 108 | 0.0 | ACCEPT 108 |
| gas_laws | 40 | 38 | 0.05 | ACCEPT 38, ANSWERED_ELSEWHERE 1, NOT_DEDUCIBLE 1 |
| limiting_reagent | 43 | 40 | 0.0698 | ACCEPT 40, ANSWERED_ELSEWHERE 2, NOT_DEDUCIBLE 1 |
| supremum | 95 | 85 | 0.1053 | ACCEPT 85, ANSWERED_ELSEWHERE 10 |
| (factual) | 495 | 475 | 0.0404 | ACCEPT 475, ANSWERED_ELSEWHERE 18, NOT_DEDUCIBLE 2 |
| (multi_hop) | 18 | 18 | 0.0 | ACCEPT 18 |

| estrutura | seções | atendidas | pedidas duas vezes |
|---|---|---|---|
| derivation | 42 | 42 | 1 |
| list | 45 | 45 | 0 |
| prose | 35 | 35 | 0 |
| table | 38 | 38 | 1 |

Regra 2: 160 páginas checadas, 87 passaram de primeira, 72 tiveram frases reparadas, 2 foram refeitas do zero (70 das 73 que falharam passaram depois), 3 páginas irrecuperáveis, 3 documentos excluídos do corpus.

## synth_en_mixed_20260915_001 (shallow)

### Página 1: Cauchy sequences (table, atendida)

Fatos declarados:

1. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
2. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
3. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
4. The product of two Cauchy sequences of real numbers is a Cauchy sequence.

> A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In other words, given any $\varepsilon > 0$, one can find an index $N$ such that for all indices $m, n > N$, the distance between the terms $x_m$ and $x_n$ satisfies $|x_m - x_n| < \varepsilon$. This condition captures the idea that the terms of the sequence become arbitrarily close to one another as the index grows. Rather than comparing terms to a external limit, the criterion compares terms of the sequence directly to each other. In the rationals, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each decimal approximation of $\sqrt{2}$ is a rational number, and the successive approximations form a sequence in $\mathbb{Q}$ whose terms get arbitrarily close to one another. This sequence satisfies the Cauchy condition, yet it does not converge to a limit within $\mathbb{Q}$. Thus, being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence in $\mathbb{Q}$.
>
> | Fact | Setting | Key Statement |
> | --- | --- | --- |
> | Cauchy criterion | Sequence | For every $\varepsilon > 0$, terms beyond some index are less than $\varepsilon$ apart |
> | Non-convergence in $\mathbb{Q}$ | Rational numbers | Decimal approximations of $\sqrt{2}$ form a Cauchy sequence that does not converge in $\mathbb{Q}$ |
> | Banach fixed-point theorem | Non-empty complete metric space | Every contraction into itself has exactly one fixed point |
> | Product closure | Real numbers | The product of two Cauchy sequences is a Cauchy sequence |
>
> By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. If $X$ is a non-empty complete metric space and $T: X \to X$ is a contraction, then there exists a unique point $x \in X$ such that $T(x) = x$. This result guarantees both the existence and the uniqueness of a fixed point under a contraction on a non-empty complete metric space. Finally, the product of two Cauchy sequences of real numbers is a Cauchy sequence. If $(a_n)$ and $(b_n)$ are both Cauchy sequences of real numbers, then the sequence $(a_n b_n)$ formed by multiplying their corresponding terms is also Cauchy. For any $\varepsilon > 0$, there is therefore an index beyond which any two terms $a_m b_m$ and $a_n b_n$ are less than $\varepsilon$ apart. Together, these facts summarize the definition of Cauchy sequences, their behavior in $\mathbb{Q}$, their algebraic closure under multiplication in the reals, and the fixed-point guarantee of the Banach fixed-point theorem.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are…
2. [fact:1] In other words, given any $\varepsilon > 0$, one can find an index $N$ such that for all indices $m, n > N$, …
3. [fact:1] This condition captures the idea that the terms of the sequence become arbitrarily close to one another as th…
4. [fact:1] Rather than comparing terms to a external limit, the criterion compares terms of the sequence directly to eac…
5. [fact:2] In the rationals, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approx…
6. [fact:2] Each decimal approximation of $\sqrt{2}$ is a rational number, and the successive approximations form a seque…
7. [fact:2] This sequence satisfies the Cauchy condition, yet it does not converge to a limit within $\mathbb{Q}$.
8. [fact:2] Thus, being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence in $\mathbb{Q}$.
9. [fact:1,2,3,4] | Fact | Setting | Key Statement | | --- | --- | --- | | Cauchy criterion | Sequence | For every $\varepsilon…
10. [fact:3] By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exa…
11. [fact:3] If $X$ is a non-empty complete metric space and $T: X \to X$ is a contraction, then there exists a unique poi…
12. [fact:3] This result guarantees both the existence and the uniqueness of a fixed point under a contraction on a non-em…
13. [fact:4] Finally, the product of two Cauchy sequences of real numbers is a Cauchy sequence.
14. [fact:4] If $(a_n)$ and $(b_n)$ are both Cauchy sequences of real numbers, then the sequence $(a_n b_n)$ formed by mul…
15. [fact:1,4] For any $\varepsilon > 0$, there is therefore an index beyond which any two terms $a_m b_m$ and $a_n b_n$ are…
16. [fact:1,2,3,4] Together, these facts summarize the definition of Cauchy sequences, their behavior in $\mathbb{Q}$, their alg…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 7) → reparo 1 (7 reescrita) → checagem PASS.
- reparo 1, frase 7 "Because $\sqrt{2}$ is not a rational number, this sequence has no limit within $\mathbb{Q}$ itself, even thou…": reescrita como "This sequence satisfies the Cauchy condition, yet it does not converge to a limit within $\mathbb{Q}$."

### Página 2: Cauchy sequences (table, atendida)

Fatos declarados:

1. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
2. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.
3. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.

> The study of Cauchy sequences reveals how convergence behaves through subsequences, consecutive differences, and infinite series. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. In formal notation, if $(x_n)$ is a Cauchy sequence and a subsequence $(x_{n_k})$ converges to a limit $L$, then the entire sequence $(x_n)$ converges to $L$ as well. Restated, the existence of a single convergent subsequence is enough to force every term of a Cauchy sequence toward that same limit. However, a weaker condition on adjacent terms does not guarantee the Cauchy property. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample. That is, having $|x_{n+1} - x_n|$ approach zero does not ensure that $(x_n)$ is a Cauchy sequence. The sequence of partial sums of the harmonic series demonstrates this gap, since its consecutive differences tend to zero even though the sequence of partial sums fails to be Cauchy. When we turn from general sequences to infinite series, a direct equivalence characterizes convergence. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon. In symbols, a series $\sum a_k$ converges if and only if for every $\varepsilon > 0$, there exists an index $N$ such that $|\sum_{k=m}^{n} a_k| < \varepsilon$ whenever $n \ge m > N$. Thus, convergence of a series holds precisely when every finite block of consecutive terms beyond a suitable index has absolute value smaller than any prescribed $\varepsilon > 0$.
>
> | Result | Condition | Conclusion |
> | --- | --- | --- |
> | Subsequence convergence | A Cauchy sequence has a convergent subsequence | The whole sequence converges to the same limit |
> | Consecutive differences | Consecutive differences tend to zero | Not enough to be Cauchy, as shown by the partial sums of the harmonic series |
> | Cauchy criterion for series | For every $\varepsilon > 0$, an index bounds all later consecutive sums below $\varepsilon$ in absolute value | Holds if and only if the series converges |
>
> Together, these three facts summarize how Cauchy sequences interact with subsequences, consecutive differences, and the convergence of series.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of Cauchy sequences reveals how convergence behaves through subsequences, consecutive differences, …
2. [fact:1] If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
3. [fact:1] In formal notation, if $(x_n)$ is a Cauchy sequence and a subsequence $(x_{n_k})$ converges to a limit $L$, t…
4. [fact:1] Restated, the existence of a single convergent subsequence is enough to force every term of a Cauchy sequence…
5. [fact:2] However, a weaker condition on adjacent terms does not guarantee the Cauchy property.
6. [fact:2] Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the ha…
7. [fact:2] That is, having $|x_{n+1} - x_n|$ approach zero does not ensure that $(x_n)$ is a Cauchy sequence.
8. [fact:2] The sequence of partial sums of the harmonic series demonstrates this gap, since its consecutive differences …
9. [fact:3] When we turn from general sequences to infinite series, a direct equivalence characterizes convergence.
10. [fact:3] By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is a…
11. [fact:3] In symbols, a series $\sum a_k$ converges if and only if for every $\varepsilon > 0$, there exists an index $…
12. [fact:3] Thus, convergence of a series holds precisely when every finite block of consecutive terms beyond a suitable …
13. [fact:1,2,3] | Result | Condition | Conclusion | | --- | --- | --- | | Subsequence convergence | A Cauchy sequence has a c…
14. [link] Together, these three facts summarize how Cauchy sequences interact with subsequences, consecutive difference…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 8) → reparo 1 (8 removida) → checagem PASS → página refeita do zero (structure lost) → checagem PASS.
- reparo 1, frase 8 "| Statement | Condition | Conclusion | | :--- | :--- | :--- | | Subsequence convergence | A Cauchy sequence $…": removida

### Página 3: Cauchy sequences (derivation, atendida)

Fatos declarados:

1. In R every Cauchy sequence converges; this is equivalent to the completeness of R.
2. Every closed subset of a complete metric space is itself complete with the same metric.
3. Every Cauchy sequence of real numbers is bounded.

> In $\mathbb{R}$, every Cauchy sequence converges. This property is equivalent to the completeness of $\mathbb{R}$. That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a limit $x \in \mathbb{R}$ to which the sequence converges.
>
> $$
> \lim_{n \to \infty} x_n = x \in \mathbb{R}
> $$
>
> Conversely, the completeness of $\mathbb{R}$ means that no Cauchy sequence of real numbers fails to converge in $\mathbb{R}$. A corresponding completeness property holds in general metric spaces. Every closed subset of a complete metric space is itself complete with the same metric. Let $(X, d)$ be a complete metric space and let $F \subseteq X$ be a closed subset. When $F$ is equipped with the same metric $d$, the resulting metric space $(F, d)$ is complete. Any Cauchy sequence in $F$ is also a Cauchy sequence in $X$, so it converges to a limit in $X$, and since $F$ is closed, that limit lies in $F$. Returning to real sequences, every Cauchy sequence of real numbers is bounded. If $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, its terms remain within a bounded range. There exists a bound $M$ such that every term of the sequence satisfies the following inequality.
>
> $$
> |x_n| \le M
> $$
>
> Thus, every Cauchy sequence in $\mathbb{R}$ is both bounded and convergent.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] In $\mathbb{R}$, every Cauchy sequence converges.
2. [fact:1] This property is equivalent to the completeness of $\mathbb{R}$.
3. [fact:1] That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a limit $x \in \mathbb{R}$ to whi…
4. [fact:1] $$ \lim_{n \to \infty} x_n = x \in \mathbb{R} $$
5. [fact:1] Conversely, the completeness of $\mathbb{R}$ means that no Cauchy sequence of real numbers fails to converge …
6. [link] A corresponding completeness property holds in general metric spaces.
7. [fact:2] Every closed subset of a complete metric space is itself complete with the same metric.
8. [fact:2] Let $(X, d)$ be a complete metric space and let $F \subseteq X$ be a closed subset.
9. [fact:2] When $F$ is equipped with the same metric $d$, the resulting metric space $(F, d)$ is complete.
10. [fact:2] Any Cauchy sequence in $F$ is also a Cauchy sequence in $X$, so it converges to a limit in $X$, and since $F$…
11. [fact:3] Returning to real sequences, every Cauchy sequence of real numbers is bounded.
12. [fact:3] If $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, its terms remain within a bounded range.
13. [fact:3] There exists a bound $M$ such that every term of the sequence satisfies the following inequality.
14. [fact:3] $$ |x_n| \le M $$
15. [fact:1,3] Thus, every Cauchy sequence in $\mathbb{R}$ is both bounded and convergent.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Cauchy sequences (prose, atendida)

Fatos declarados:

1. Every convergent sequence in R is Cauchy.
2. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
3. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than 1 at each step, is Cauchy.

> Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a sequence of real numbers converges, it must satisfy the Cauchy property. This fundamental relationship connects the convergence of a sequence in $\mathbb{R}$ directly to its Cauchy behavior. Whenever a sequence in $\mathbb{R}$ is known to converge, we can immediately conclude that it is a Cauchy sequence. Understanding this connection is central to the study of sequences. The Cauchy property also extends to sequences of functions through the Cauchy criterion for uniform convergence. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every $\epsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. Equivalently, uniform convergence of a sequence of functions $(f_n)$ on a set holds precisely when, given any positive $\epsilon$, one can find an index $N$ such that for all $n, m \ge N$ and all $x$ in the set, $|f_n(x) - f_m(x)| < \epsilon$. This equivalence means that the condition $|f_n(x) - f_m(x)| < \epsilon$ holding uniformly for all $x$ in the set beyond some index is both necessary and sufficient for uniform convergence on that set. Beyond convergent sequences and sequences of functions, another important class of sequences is also guaranteed to be Cauchy. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step, is Cauchy. That is, if there is a fixed factor less than $1$ such that the distance between each pair of consecutive terms is at most that factor times the distance between the preceding pair of consecutive terms, then the sequence is a Cauchy sequence. Thus, the contractive condition alone ensures that the sequence is Cauchy.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Every convergent sequence in $\mathbb{R}$ is Cauchy.
2. [fact:1] In other words, if a sequence of real numbers converges, it must satisfy the Cauchy property.
3. [fact:1] This fundamental relationship connects the convergence of a sequence in $\mathbb{R}$ directly to its Cauchy b…
4. [fact:1] Whenever a sequence in $\mathbb{R}$ is known to converge, we can immediately conclude that it is a Cauchy seq…
5. [link] Understanding this connection is central to the study of sequences.
6. [fact:2] The Cauchy property also extends to sequences of functions through the Cauchy criterion for uniform convergen…
7. [fact:2] By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and …
8. [fact:2] Equivalently, uniform convergence of a sequence of functions $(f_n)$ on a set holds precisely when, given any…
9. [fact:2] This equivalence means that the condition $|f_n(x) - f_m(x)| < \epsilon$ holding uniformly for all $x$ in the…
10. [fact:3] Beyond convergent sequences and sequences of functions, another important class of sequences is also guarante…
11. [fact:3] A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor le…
12. [fact:3] That is, if there is a fixed factor less than $1$ such that the distance between each pair of consecutive ter…
13. [fact:3] Thus, the contractive condition alone ensures that the sequence is Cauchy.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: For every positive \(\varepsilon\), there is an index \(N\) such that for all \(m,n>N\), the terms satisfy \(|x_m-x_n|<\varepsilon\).
- **ACCEPT** (factual, páginas [1]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The decimal approximations of \(\sqrt{2}\) form a Cauchy sequence in \(\mathbb{Q}\) that does not converge in \(\mathbb{Q}\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Banach fixed-point theorem guarantee about a contraction on a non-empty complete metric space? Resposta do filtro: Every contraction on a non-empty complete metric space has exactly one fixed point.
- **ACCEPT** (factual, páginas [1]). Pergunta: When two Cauchy sequences of real numbers are multiplied, is the resulting sequence also a Cauchy sequence? Resposta do filtro: Yes. The product of two Cauchy sequences of real numbers is a Cauchy sequence.
- **ACCEPT** (factual, páginas [2]). Pergunta: If one subsequence of a Cauchy sequence converges, what can we say about the convergence of the entire sequence? Resposta do filtro: The entire sequence converges to the same limit as the subsequence.
- **ACCEPT** (factual, páginas [2]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series are a counterexample.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every \(\varepsilon > 0\), there is an index \(N\) such that \(\left|\sum_{k=m}^{n} a_k\right| < \varepsilon\) whenever \(n \ge m > N\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in \(\mathbb{R}\) converges to a limit in \(\mathbb{R}\); this is equivalent to the completeness of \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [4]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: A sequence of functions \((f_n)\) converges uniformly on a set if and only if, for every \(\epsilon>0\), there is an index \(N\) such that for all \(n,m\ge N\) and every \(x\) in the set, \(|f_n(x)-f_m(x)|<\epsilon\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is a contractive sequence, and is it Cauchy? Resposta do filtro: A contractive sequence has consecutive-term distances that shrink at each step by at least a fixed factor less than 1. It is Cauchy.

## synth_en_mixed_20260915_002 (dense)

### Página 1: Cauchy sequences (list, atendida)

Fatos declarados:

1. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
2. Every convergent sequence in R is Cauchy.
3. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
4. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.

> A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart. In formal notation, a sequence $(a_n)$ is Cauchy if for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilon$ whenever $m, n > N$. This condition captures the idea that the terms of the sequence eventually become arbitrarily close to one another. Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a real sequence $(a_n)$ converges, then for every $\varepsilon > 0$ there is an index $N$ beyond which any two terms $a_m$ and $a_n$ satisfy $|a_m - a_n| < \varepsilon$. The Cauchy property also characterizes the convergence of series. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon. Writing the series as $\sum a_k$, this means that the series converges if and only if for every $\varepsilon > 0$ there exists an index $N$ such that $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$ for all $n \ge m > N$. Equivalently, the condition holds in both directions: convergence of the series guarantees arbitrarily small consecutive finite sums beyond some index, and arbitrarily small consecutive finite sums beyond some index guarantee convergence.
>
> - A sequence $(a_n)$ is Cauchy if for every $\varepsilon > 0$ there is an index $N$ such that $|a_m - a_n| < \varepsilon$ for all $m, n > N$.
> - Every convergent sequence in $\mathbb{R}$ is Cauchy.
> - By the Cauchy criterion for series, $\sum a_k$ converges if and only if for every $\varepsilon > 0$ there is an index $N$ such that $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$ for all $n \ge m > N$.
> - By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
>
> Finally, a central result in complete metric spaces is the Banach fixed-point theorem. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. That is, if $T: X \to X$ is a contraction on a non-empty complete metric space $X$, then there exists a unique point $x \in X$ such that $T(x) = x$. Together, these results summarize the core conditions for Cauchy sequences, the Cauchy criterion for series, and the uniqueness and existence of fixed points for contractions.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less …
2. [fact:3] In formal notation, a sequence $(a_n)$ is Cauchy if for every $\varepsilon > 0$ there exists an index $N$ suc…
3. [fact:3] This condition captures the idea that the terms of the sequence eventually become arbitrarily close to one an…
4. [fact:2] Every convergent sequence in $\mathbb{R}$ is Cauchy.
5. [fact:2] In other words, if a real sequence $(a_n)$ converges, then for every $\varepsilon > 0$ there is an index $N$ …
6. [fact:1] The Cauchy property also characterizes the convergence of series.
7. [fact:1] By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is a…
8. [fact:1] Writing the series as $\sum a_k$, this means that the series converges if and only if for every $\varepsilon …
9. [fact:1] Equivalently, the condition holds in both directions: convergence of the series guarantees arbitrarily small …
10. [fact:3] - A sequence $(a_n)$ is Cauchy if for every $\varepsilon > 0$ there is an index $N$ such that $|a_m - a_n| < …
11. [fact:2] - Every convergent sequence in $\mathbb{R}$ is Cauchy.
12. [fact:1] - By the Cauchy criterion for series, $\sum a_k$ converges if and only if for every $\varepsilon > 0$ there i…
13. [fact:4] - By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has e…
14. [link] Finally, a central result in complete metric spaces is the Banach fixed-point theorem.
15. [fact:4] By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exa…
16. [fact:4] That is, if $T: X \to X$ is a contraction on a non-empty complete metric space $X$, then there exists a uniqu…
17. [fact:1,2,3,4] Together, these results summarize the core conditions for Cauchy sequences, the Cauchy criterion for series, …

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Expectation (derivation, atendida)

Fatos declarados:

1. Independent variables have zero covariance, but zero covariance does not imply independence.
2. By Chebyshev's inequality, the probability that X deviates from its mean by at least t, for positive t, is at most Var(X) divided by t².
3. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
4. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].

> The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. In formal notation, this quantity is written as follows:
>
> $$
> \text{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]
> $$
>
> Here, $X - E[X]$ represents the deviation of $X$ from its mean $E[X]$, and $Y - E[Y]$ represents the deviation of $Y$ from its mean $E[Y]$. This relationship between two variables connects directly to the concept of independence. Independent variables have zero covariance, but zero covariance does not imply independence. In other words, if $X$ and $Y$ are independent, then $\text{Cov}(X, Y) = 0$. However, finding that $E[(X - E[X])(Y - E[Y])] = 0$ does not allow us to conclude that $X$ and $Y$ are independent. Zero covariance is therefore a necessary condition for independence, rather than a sufficient one. Beyond relationships between pairs of variables, we can also bound how far a single variable $X$ deviates from its mean. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\text{Var}(X)$ divided by $t^2$. For any $t > 0$, this bound is expressed formally as:
>
> $$
> P(|X - E[X]| \ge t) \le \frac{\text{Var}(X)}{t^2}
> $$
>
> The event $|X - E[X]| \ge t$ captures all outcomes where the distance between $X$ and its mean $E[X]$ is at least $t$. Chebyshev's inequality guarantees that the probability of this event cannot exceed the ratio of $\text{Var}(X)$ to $t^2$. Another fundamental bound involving expectation applies when a convex function acts on a random variable. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. We can state this inequality in display form as:
>
> $$
> g(E[X]) \le E[g(X)]
> $$
>
> Restated in words, evaluating a convex function $g$ at the expectation of $X$ produces a value that is at most the expectation of $g(X)$. Together, these results describe key properties of expectation, covariance, and deviation bounds.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean.
2. [fact:3] In formal notation, this quantity is written as follows:
3. [fact:3] $$ \text{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])] $$
4. [fact:3] Here, $X - E[X]$ represents the deviation of $X$ from its mean $E[X]$, and $Y - E[Y]$ represents the deviatio…
5. [link] This relationship between two variables connects directly to the concept of independence.
6. [fact:1] Independent variables have zero covariance, but zero covariance does not imply independence.
7. [fact:1] In other words, if $X$ and $Y$ are independent, then $\text{Cov}(X, Y) = 0$.
8. [fact:1] However, finding that $E[(X - E[X])(Y - E[Y])] = 0$ does not allow us to conclude that $X$ and $Y$ are indepe…
9. [fact:1] Zero covariance is therefore a necessary condition for independence, rather than a sufficient one.
10. [link] Beyond relationships between pairs of variables, we can also bound how far a single variable $X$ deviates fro…
11. [fact:2] By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$,…
12. [fact:2] For any $t > 0$, this bound is expressed formally as:
13. [fact:2] $$ P(|X - E[X]| \ge t) \le \frac{\text{Var}(X)}{t^2} $$
14. [fact:2] The event $|X - E[X]| \ge t$ captures all outcomes where the distance between $X$ and its mean $E[X]$ is at l…
15. [fact:2] Chebyshev's inequality guarantees that the probability of this event cannot exceed the ratio of $\text{Var}(X…
16. [link] Another fundamental bound involving expectation applies when a convex function acts on a random variable.
17. [fact:4] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
18. [fact:4] We can state this inequality in display form as:
19. [fact:4] $$ g(E[X]) \le E[g(X)] $$
20. [fact:4] Restated in words, evaluating a convex function $g$ at the expectation of $X$ produces a value that is at mos…
21. [link] Together, these results describe key properties of expectation, covariance, and deviation bounds.

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 5) → reparo 1 (5 removida) → checagem PASS.
- reparo 1, frase 5 "Taking the expectation of their product gives a measure of how the two variables vary together.": removida

### Página 3: Supremum (derivation, atendida)

Fatos declarados:

1. An upper bound of a set A is a number greater than or equal to every element of A.
2. The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.
3. When the supremum of a set belongs to it, the supremum is the maximum of the set.
4. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.

> An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In symbols, a number $u$ is an upper bound of $A$ when $a \le u$ for all $a \in A$. This condition means that no element of the set $A$ can exceed the number $u$. Every element of $A$ lies at or below $u$, so $u$ bounds the entire set from above. When the supremum of a set belongs to it, the supremum is the maximum of the set. If we write $\sup A$ for the supremum of $A$, then the condition $\sup A \in A$ means that $\sup A$ is the maximum of $A$. In that case, the supremum is not merely associated with the set from outside, but is itself an element of $A$. Next, consider two non-empty sets $A$ and $B$ that are both bounded above. For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. Writing $A + B = \{a + b : a \in A, b \in B\}$ for the set of all such sums, this identity takes the following form.
>
> $$
> \sup(A + B) = \sup A + \sup B
> $$
>
> We can see how upper bounds behave under this addition. If $u$ is an upper bound of $A$ and $v$ is an upper bound of $B$, then $a \le u$ for every $a \in A$ and $b \le v$ for every $b \in B$. Adding these two inequalities gives $a + b \le u + v$ for every $a \in A$ and $b \in B$. Thus, $u + v$ is greater than or equal to every element of $A + B$, so $u + v$ is an upper bound of $A + B$. The supremum of the sum set $A + B$ matches the sum of the individual suprema, $\sup A + \sup B$. Finally, the supremum also appears in the study of sequences. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. For a bounded sequence $(x_k)$, we first take the supremum of the terms $x_k$ with $k \ge n$, and then take the limit as $n$ grows.
>
> $$
> \limsup_{n \to \infty} x_n = \lim_{n \to \infty} \sup_{k \ge n} x_k
> $$
>
> As $n$ increases, the collection of terms with index at least $n$ is evaluated through its supremum, and the limit of these suprema as $n$ grows defines the limit superior of the bounded sequence.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
2. [fact:1] In symbols, a number $u$ is an upper bound of $A$ when $a \le u$ for all $a \in A$.
3. [fact:1] This condition means that no element of the set $A$ can exceed the number $u$.
4. [fact:1] Every element of $A$ lies at or below $u$, so $u$ bounds the entire set from above.
5. [fact:3] When the supremum of a set belongs to it, the supremum is the maximum of the set.
6. [fact:3] If we write $\sup A$ for the supremum of $A$, then the condition $\sup A \in A$ means that $\sup A$ is the ma…
7. [fact:3] In that case, the supremum is not merely associated with the set from outside, but is itself an element of $A…
8. [link] Next, consider two non-empty sets $A$ and $B$ that are both bounded above.
9. [fact:4] For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the supre…
10. [fact:4] Writing $A + B = \{a + b : a \in A, b \in B\}$ for the set of all such sums, this identity takes the followin…
11. [fact:4] $$ \sup(A + B) = \sup A + \sup B $$
12. [link] We can see how upper bounds behave under this addition.
13. [fact:1] If $u$ is an upper bound of $A$ and $v$ is an upper bound of $B$, then $a \le u$ for every $a \in A$ and $b \…
14. [fact:4] Adding these two inequalities gives $a + b \le u + v$ for every $a \in A$ and $b \in B$.
15. [fact:4] Thus, $u + v$ is greater than or equal to every element of $A + B$, so $u + v$ is an upper bound of $A + B$.
16. [fact:4] The supremum of the sum set $A + B$ matches the sum of the individual suprema, $\sup A + \sup B$.
17. [link] Finally, the supremum also appears in the study of sequences.
18. [fact:2] The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index …
19. [fact:2] For a bounded sequence $(x_k)$, we first take the supremum of the terms $x_k$ with $k \ge n$, and then take t…
20. [fact:2] $$ \limsup_{n \to \infty} x_n = \lim_{n \to \infty} \sup_{k \ge n} x_k $$
21. [fact:2] As $n$ increases, the collection of terms with index at least $n$ is evaluated through its supremum, and the …

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 4: Estimators (list, atendida)

Fatos declarados:

1. The sample mean is an unbiased estimator of the population mean.
2. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
3. Consistency means the estimator converges in probability to the parameter as n grows.
4. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.

> The sample mean is an unbiased estimator of the population mean. In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property states that $\mathbb{E}[\bar{X}] = \mu$. That is, the expected value of the sample mean equals the population mean it estimates. This relationship holds regardless of the specific value of $\mu$, making the sample mean a central estimator in statistical analysis. Moving from expectation to information, a statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. If $X$ represents the sample, $T(X)$ is a statistic, and $\theta$ is the parameter, then $T(X)$ is sufficient for $\theta$ when the conditional distribution of $X$ given $T(X)$ is free of $\theta$. In other words, once the value of the statistic $T(X)$ is known, the distribution of the sample $X$ carries no further dependence on $\theta$.
>
> - The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$, meaning $\mathbb{E}[\bar{X}] = \mu$.
> - A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$ given $T(X)$ does not depend on $\theta$.
> - Consistency means that an estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as the sample size $n$ grows.
> - The sample standard deviation $S$, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation $\sigma$.
>
> Consistency means the estimator converges in probability to the parameter as $n$ grows. Writing $\hat{\theta}_n$ for an estimator based on a sample of size $n$ and $\theta$ for the parameter, consistency means that $\hat{\theta}_n \xrightarrow{p} \theta$ as $n \to \infty$. Equivalently, as $n$ increases, the estimator $\hat{\theta}_n$ gets arbitrarily close to $\theta$ in probability. The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. Specifically, if $S = \sqrt{S^2}$ denotes the sample standard deviation obtained from the sample variance $S^2$ with denominator $n - 1$, and $\sigma$ denotes the population standard deviation, then $\mathbb{E}[S] \neq \sigma$ in general. Thus, taking the square root of the sample variance with denominator $n - 1$ yields a biased estimator of $\sigma$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The sample mean is an unbiased estimator of the population mean.
2. [fact:1] In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property…
3. [fact:1] That is, the expected value of the sample mean equals the population mean it estimates.
4. [fact:1] This relationship holds regardless of the specific value of $\mu$, making the sample mean a central estimator…
5. [fact:2] Moving from expectation to information, a statistic is sufficient for a parameter when the conditional distri…
6. [fact:2] If $X$ represents the sample, $T(X)$ is a statistic, and $\theta$ is the parameter, then $T(X)$ is sufficient…
7. [fact:2] In other words, once the value of the statistic $T(X)$ is known, the distribution of the sample $X$ carries n…
8. [fact:1] - The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$, meaning $\mathbb{E}[\bar{X…
9. [fact:2] - A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $…
10. [fact:3] - Consistency means that an estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as …
11. [fact:4] - The sample standard deviation $S$, defined as the square root of the sample variance with denominator $n - …
12. [fact:3] Consistency means the estimator converges in probability to the parameter as $n$ grows.
13. [fact:3] Writing $\hat{\theta}_n$ for an estimator based on a sample of size $n$ and $\theta$ for the parameter, consi…
14. [fact:3] Equivalently, as $n$ increases, the estimator $\hat{\theta}_n$ gets arbitrarily close to $\theta$ in probabil…
15. [fact:4] The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased e…
16. [fact:4] Specifically, if $S = \sqrt{S^2}$ denotes the sample standard deviation obtained from the sample variance $S^…
17. [fact:4] Thus, taking the square root of the sample variance with denominator $n - 1$ yields a biased estimator of $\s…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 12, 16) → reparo 1 (12 removida, 16 removida) → checagem PASS.
- reparo 1, frase 12 "While unbiasedness and sufficiency concern finite samples, consistency describes the behavior of an estimator…": removida
- reparo 1, frase 16 "Finally, not every common estimator shares the unbiasedness of the sample mean.": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series \(\sum a_k\) converges if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that \(\left|\sum_{k=m}^{n}a_k\right|<\varepsilon\) for all \(n\ge m>N\).
- **ACCEPT** (factual, páginas [1]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: A sequence \((a_n)\) is Cauchy if for every \(\varepsilon > 0\) there is an index \(N\) such that \(|a_m-a_n|<\varepsilon\) for all \(m,n>N\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Banach fixed-point theorem guarantee about a contraction on a non-empty complete metric space? Resposta do filtro: Every contraction of a non-empty complete metric space into itself has exactly one fixed point.
- **ACCEPT** (factual, páginas [2]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [2]). Pergunta: What bound does Chebyshev's inequality give on the probability that X is at least a positive distance t away from its mean? Resposta do filtro: \(P(|X - E[X]| \ge t) \le \frac{\mathrm{Var}(X)}{t^2}\), for \(t>0\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: \(\mathrm{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: g(E[X]) ≤ E[g(X)].
- **ACCEPT** (factual, páginas [3]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: A number \(u\) is an upper bound of a set \(A\) if every element \(a \in A\) satisfies \(a \le u\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the limit superior of a bounded sequence? Resposta do filtro: The limit, as \(n\) grows, of the supremum of the terms \(x_k\) with \(k \ge n\).
- **ACCEPT** (factual, páginas [3]). Pergunta: When is the supremum of a set also its maximum? Resposta do filtro: When the supremum belongs to the set.
- **ACCEPT** (factual, páginas [3]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: \(\sup A + \sup B\)
- **ACCEPT** (factual, páginas [4]). Pergunta: Is the sample mean unbiased when estimating the population mean? Resposta do filtro: Yes. The sample mean is an unbiased estimator of the population mean.
- **ACCEPT** (factual, páginas [4]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: The conditional distribution of the sample given the statistic does not depend on the parameter.
- **ACCEPT** (factual, páginas [4]). Pergunta: What does consistency mean for an estimator? Resposta do filtro: Consistency means the estimator converges in probability to the parameter as the sample size grows.
- **ACCEPT** (factual, páginas [4]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (multi_hop, páginas [1, 2]). Pergunta: What does the Cauchy criterion say about when a series converges, and how are independence and zero covariance related for variables? Resposta do filtro: A series \(\sum a_k\) converges if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that \(\left|\sum_{k=m}^{n}a_k\right|<\varepsilon\) whenever \(n\ge m>N\). Independent variables have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (multi_hop, páginas [2, 3]). Pergunta: What is the relationship between independence and zero covariance for variables, and what makes a number an upper bound of a set? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not imply independence. A number \(u\) is an upper bound of a set \(A\) if every \(a \in A\) satisfies \(a \le u\).
- **ACCEPT** (multi_hop, páginas [3, 4]). Pergunta: What is an upper bound of a set, and what is an unbiased estimator of the population mean? Resposta do filtro: An upper bound of a set is a number greater than or equal to every element of the set. The sample mean is an unbiased estimator of the population mean: \(\mathbb{E}[\bar{X}] = \mu\).

## synth_en_mixed_20260915_003 (shallow)

### Página 1: Supremum (derivation, atendida)

Fatos declarados:

1. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.
2. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
3. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in R.

> For non-empty sets $A$ and $B$ that are bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. If we denote the set of all such sums by $A + B = \{a + b : a \in A, b \in B\}$, this property can be written in formal notation.
>
> $$
> \sup(A + B) = \sup A + \sup B
> $$
>
> In other words, taking the supremum of a sum of two bounded-above, non-empty sets gives the exact same value as adding their individual suprema together. Since $A$ and $B$ are both non-empty and bounded above, $\sup A$ and $\sup B$ both exist, and their sum $\sup A + \sup B$ is therefore well-defined. For any $a \in A$ and $b \in B$, we have $a \le \sup A$ and $b \le \sup B$, so $a + b \le \sup A + \sup B$, which shows that $\sup A + \sup B$ is an upper bound for $A + B$. Conversely, because $\sup(A + B)$ is the least upper bound of $A + B$, it follows that $\sup(A + B) \le \sup A + \sup B$, and the reverse inequality $\sup A + \sup B \le \sup(A + B)$ establishes the equality. The notion of supremum also governs the convergence of monotone sequences. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. If $(x_n)$ is an increasing sequence bounded above and $S = \{x_n : n \in \mathbb{N}\}$ is the set of its terms, then the limit of $(x_n)$ is $\sup S$.
>
> $$
> \lim_{n \to \infty} x_n = \sup \{x_n : n \in \mathbb{N}\}
> $$
>
> Restated, an increasing sequence cannot fail to converge as long as its terms remain below some upper bound, and its limit is precisely the least upper bound of those terms. Because the sequence is increasing and bounded above, the set of its terms is non-empty and bounded above, so $\sup S$ exists and the sequence approaches it. Finally, the completeness of the real numbers yields a fundamental property of the natural numbers. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in $\mathbb{R}$. In other words, there is no real number $M$ such that $n \le M$ for every $n \in \mathbb{N}$.
>
> $$
> \forall M \in \mathbb{R}, \ \exists n \in \mathbb{N} \text{ such that } n > M
> $$
>
> Equivalently, no matter how large a real number is chosen, one can always find a natural number that exceeds it. This property follows directly from the completeness axiom and confirms that $\mathbb{N}$ has no upper bound in $\mathbb{R}$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] For non-empty sets $A$ and $B$ that are bounded above, the supremum of the set of sums $a + b$ is the sum of …
2. [fact:1] If we denote the set of all such sums by $A + B = \{a + b : a \in A, b \in B\}$, this property can be written…
3. [fact:1] $$ \sup(A + B) = \sup A + \sup B $$
4. [fact:1] In other words, taking the supremum of a sum of two bounded-above, non-empty sets gives the exact same value …
5. [fact:1] Since $A$ and $B$ are both non-empty and bounded above, $\sup A$ and $\sup B$ both exist, and their sum $\sup…
6. [fact:1] For any $a \in A$ and $b \in B$, we have $a \le \sup A$ and $b \le \sup B$, so $a + b \le \sup A + \sup B$, w…
7. [fact:1] Conversely, because $\sup(A + B)$ is the least upper bound of $A + B$, it follows that $\sup(A + B) \le \sup …
8. [link] The notion of supremum also governs the convergence of monotone sequences.
9. [fact:2] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
10. [fact:2] If $(x_n)$ is an increasing sequence bounded above and $S = \{x_n : n \in \mathbb{N}\}$ is the set of its ter…
11. [fact:2] $$ \lim_{n \to \infty} x_n = \sup \{x_n : n \in \mathbb{N}\} $$
12. [fact:2] Restated, an increasing sequence cannot fail to converge as long as its terms remain below some upper bound, …
13. [fact:2] Because the sequence is increasing and bounded above, the set of its terms is non-empty and bounded above, so…
14. [fact:3] Finally, the completeness of the real numbers yields a fundamental property of the natural numbers.
15. [fact:3] The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is no…
16. [fact:3] In other words, there is no real number $M$ such that $n \le M$ for every $n \in \mathbb{N}$.
17. [fact:3] $$ \forall M \in \mathbb{R}, \ \exists n \in \mathbb{N} \text{ such that } n > M $$
18. [fact:3] Equivalently, no matter how large a real number is chosen, one can always find a natural number that exceeds …
19. [fact:3] This property follows directly from the completeness axiom and confirms that $\mathbb{N}$ has no upper bound …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Supremum (table, atendida)

Fatos declarados:

1. The supremum of A is the least of the upper bounds of A.
2. The completeness axiom states that every non-empty set bounded above has a supremum in R.
3. The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.

> The supremum of a set $A$ is the least of the upper bounds of $A$. In other words, if we consider all upper bounds of $A$, the supremum $\sup A$ is the smallest among them. Any number that is an upper bound of $A$ is therefore at least as large as $\sup A$. At the same time, $\sup A$ itself is an upper bound of $A$, so no element of $A$ exceeds $\sup A$. This single value captures the tightest possible upper bound for the set $A$. The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. Whenever a subset $A$ of $\mathbb{R}$ is non-empty and possesses at least one upper bound, the axiom guarantees that $\sup A$ exists as a real number. Thus, the completeness axiom ensures that the process of taking the supremum of a non-empty, bounded-above set always yields a well-defined element of $\mathbb{R}$.
>
> | Concept | Statement | Notation |
> | --- | --- | --- |
> | Supremum of $A$ | The least of the upper bounds of $A$ | $\sup A$ |
> | Completeness axiom | Every non-empty set bounded above has a supremum in $\mathbb{R}$ | $\sup A \in \mathbb{R}$ |
> | Limit superior | The limit, as $n$ grows, of the supremum of terms with index at least $n$ | $\limsup_{n \to \infty} a_n$ |
>
> Building on the notion of a supremum, we can describe the long-term upper behavior of a bounded sequence $(a_n)$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. In notation, this is written as $\limsup_{n \to \infty} a_n = \lim_{n \to \infty} \sup_{k \ge n} a_k$. For each $n$, the expression $\sup_{k \ge n} a_k$ takes the least upper bound of the tail consisting of all terms $a_k$ with $k \ge n$. Because the sequence $(a_n)$ is bounded, each tail set is non-empty and bounded above, so by the completeness axiom its supremum $\sup_{k \ge n} a_k$ exists in $\mathbb{R}$. Taking the limit of these tail suprema as $n$ grows then produces the limit superior of the sequence.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The supremum of a set $A$ is the least of the upper bounds of $A$.
2. [fact:1] In other words, if we consider all upper bounds of $A$, the supremum $\sup A$ is the smallest among them.
3. [fact:1] Any number that is an upper bound of $A$ is therefore at least as large as $\sup A$.
4. [fact:1] At the same time, $\sup A$ itself is an upper bound of $A$, so no element of $A$ exceeds $\sup A$.
5. [fact:1] This single value captures the tightest possible upper bound for the set $A$.
6. [fact:2] The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$.
7. [fact:2] Whenever a subset $A$ of $\mathbb{R}$ is non-empty and possesses at least one upper bound, the axiom guarante…
8. [fact:2] Thus, the completeness axiom ensures that the process of taking the supremum of a non-empty, bounded-above se…
9. [fact:1,2,3] | Concept | Statement | Notation | | --- | --- | --- | | Supremum of $A$ | The least of the upper bounds of $…
10. [link] Building on the notion of a supremum, we can describe the long-term upper behavior of a bounded sequence $(a_…
11. [fact:3] The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index …
12. [fact:3] In notation, this is written as $\limsup_{n \to \infty} a_n = \lim_{n \to \infty} \sup_{k \ge n} a_k$.
13. [fact:3] For each $n$, the expression $\sup_{k \ge n} a_k$ takes the least upper bound of the tail consisting of all t…
14. [fact:2,3] Because the sequence $(a_n)$ is bounded, each tail set is non-empty and bounded above, so by the completeness…
15. [fact:3] Taking the limit of these tail suprema as $n$ grows then produces the limit superior of the sequence.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 8) → reparo 1 (8 removida) → checagem PASS.
- reparo 1, frase 8 "Without this axiom, a non-empty set bounded above might fail to have a least upper bound in $\mathbb{R}$.": removida

### Página 3: Supremum (table, atendida)

Fatos declarados:

1. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.
2. The supremum of a set need not belong to the set; the open interval (0, 1) has supremum 1.
3. If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.

> For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. In symbols, if $-A = \{-x : x \in A\}$, then $\inf A = -\sup(-A)$. This relationship connects the infimum of $A$ directly to the supremum of $-A$. Because $A$ is non-empty and bounded below, the infimum of $A$ is obtained by negating the supremum of the negated set $-A$. Thus, the infimum of a non-empty set bounded below can always be expressed in terms of a supremum. The supremum of a set need not belong to the set itself. For instance, the open interval $(0, 1)$ has supremum $1$, even though $1$ is not an element of $(0, 1)$. In notation, $\sup(0, 1) = 1$ while $1 \notin (0, 1)$. This example shows that the supremum of a set can lie outside the set. Consequently, belonging to the set is not a requirement for a number to be its supremum. If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equal to the supremum of $B$. Formally, when $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, we have $\sup A \leq \sup B$. In other words, enlarging a bounded-above set cannot decrease its supremum, and passing to a non-empty subset cannot increase it. This property compares the suprema of two sets whenever one non-empty set is contained in another set that is bounded above.
>
> | Property | Condition | Result |
> | --- | --- | --- |
> | Infimum via supremum | $A \neq \emptyset$, $A$ bounded below | $\inf A = -\sup(-A)$ |
> | Membership of supremum | Open interval $(0, 1)$ | $\sup(0, 1) = 1$ and $1 \notin (0, 1)$ |
> | Monotonicity of supremum | $A \neq \emptyset$, $A \subseteq B$, $B$ bounded above | $\sup A \leq \sup B$ |
>
> Together, these three facts summarize how the supremum relates to the infimum, to set membership, and to set inclusion.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the …
2. [fact:1] In symbols, if $-A = \{-x : x \in A\}$, then $\inf A = -\sup(-A)$.
3. [fact:1] This relationship connects the infimum of $A$ directly to the supremum of $-A$.
4. [fact:1] Because $A$ is non-empty and bounded below, the infimum of $A$ is obtained by negating the supremum of the ne…
5. [fact:1] Thus, the infimum of a non-empty set bounded below can always be expressed in terms of a supremum.
6. [fact:2] The supremum of a set need not belong to the set itself.
7. [fact:2] For instance, the open interval $(0, 1)$ has supremum $1$, even though $1$ is not an element of $(0, 1)$.
8. [fact:2] In notation, $\sup(0, 1) = 1$ while $1 \notin (0, 1)$.
9. [fact:2] This example shows that the supremum of a set can lie outside the set.
10. [fact:2] Consequently, belonging to the set is not a requirement for a number to be its supremum.
11. [fact:3] If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equ…
12. [fact:3] Formally, when $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, we have $\sup A \leq \sup B$.
13. [fact:3] In other words, enlarging a bounded-above set cannot decrease its supremum, and passing to a non-empty subset…
14. [fact:3] This property compares the suprema of two sets whenever one non-empty set is contained in another set that is…
15. [fact:1,2,3] | Property | Condition | Result | | --- | --- | --- | | Infimum via supremum | $A \neq \emptyset$, $A$ bounde…
16. [link] Together, these three facts summarize how the supremum relates to the infimum, to set membership, and to set …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Supremum (table, atendida)

Fatos declarados:

1. A set has at most one supremum.
2. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
3. An upper bound of a set A is a number greater than or equal to every element of A.

> An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In other words, a number $u$ is an upper bound of $A$ if $x \le u$ for all $x \in A$. Every element of $A$ lies at or below any upper bound of $A$. This condition characterizes what it means for a number to bound $A$ from above. A set has at most one supremum. That is, if a set $A$ has a supremum, that supremum is unique, so there cannot be two distinct suprema of $A$. In formal terms, if both $s_1$ and $s_2$ are suprema of $A$, then $s_1 = s_2$. The uniqueness of the supremum is a fundamental property for the study of bounded sets. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. A lower bound of $A$ is a number $l$ such that $l \le x$ for all $x \in A$. Among all such numbers $l$ that are less than or equal to every element of $A$, the infimum of $A$ is the greatest one. Thus, if $m$ is the infimum of $A$, then $m \le x$ for all $x \in A$, and $l \le m$ for every lower bound $l$ of $A$.
>
> | Concept | Characterization | Key Property |
> | --- | --- | --- |
> | Upper bound of $A$ | A number $u$ with $x \le u$ for all $x \in A$ | Bounds $A$ from above |
> | Supremum of $A$ | — | At most one exists for a given set |
> | Infimum of $A$ | The greatest number $m$ with $m \le x$ for all $x \in A$ | Greatest of the lower bounds of $A$ |
>
> Together, these facts describe upper bounds, the uniqueness of the supremum, and the infimum as the greatest lower bound of a set $A$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
2. [fact:3] In other words, a number $u$ is an upper bound of $A$ if $x \le u$ for all $x \in A$.
3. [fact:3] Every element of $A$ lies at or below any upper bound of $A$.
4. [fact:3] This condition characterizes what it means for a number to bound $A$ from above.
5. [fact:1] A set has at most one supremum.
6. [fact:1] That is, if a set $A$ has a supremum, that supremum is unique, so there cannot be two distinct suprema of $A$.
7. [fact:1] In formal terms, if both $s_1$ and $s_2$ are suprema of $A$, then $s_1 = s_2$.
8. [link] The uniqueness of the supremum is a fundamental property for the study of bounded sets.
9. [fact:2] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
10. [fact:2] A lower bound of $A$ is a number $l$ such that $l \le x$ for all $x \in A$.
11. [fact:2] Among all such numbers $l$ that are less than or equal to every element of $A$, the infimum of $A$ is the gre…
12. [fact:2] Thus, if $m$ is the infimum of $A$, then $m \le x$ for all $x \in A$, and $l \le m$ for every lower bound $l$…
13. [fact:1,2,3] | Concept | Characterization | Key Property | | --- | --- | --- | | Upper bound of $A$ | A number $u$ with $x…
14. [link] Together, these facts describe upper bounds, the uniqueness of the supremum, and the infimum as the greatest …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: The sum of the suprema of A and B: \(\sup(A+B)=\sup A+\sup B\).
- **ACCEPT** (factual, páginas [1]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Archimedean property state about the set of natural numbers in R, and which axiom does it follow from? Resposta do filtro: The natural numbers are not bounded above in \(\mathbb{R}\); the Archimedean property follows from the completeness axiom.
- **ACCEPT** (factual, páginas [2]). Pergunta: Which upper bound of A is its supremum? Resposta do filtro: The least upper bound of \(A\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the completeness axiom state? Resposta do filtro: Every non-empty set bounded above has a supremum in \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the limit superior of a bounded sequence? Resposta do filtro: The limit, as \(n\) grows, of the supremum of the terms with index at least \(n\): \(\displaystyle \lim_{n\to\infty}\sup_{k\ge n} a_k\).
- **ACCEPT** (factual, páginas [3]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: \(\inf A = -\sup(-A)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Does the supremum of a set always have to be an element of the set, and what is an example? Resposta do filtro: No. The open interval \((0,1)\) has supremum \(1\), but \(1\notin(0,1)\).
- **ANSWERED_ELSEWHERE** (factual, páginas [3], também respondida pela página 2). Pergunta: If a non-empty set A is a subset of a bounded-above set B, how does the supremum of A relate to the supremum of B? Resposta do filtro: \(\sup A \leq \sup B\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How many suprema can a set have? Resposta do filtro: A set can have at most one supremum.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A lower bound \(l\) satisfies \(l \le x\) for every \(x \in A\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: An upper bound of a set \(A\) is a number greater than or equal to every element of \(A\).

## synth_en_mixed_20260915_004 (dense)

### Página 1: Gas laws (table, atendida)

Fatos declarados:

1. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
2. The ideal gas law relates pressure, volume, amount of substance and temperature through PV = nRT.
3. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.
4. The temperature in the ideal gas equation is always absolute, in kelvin.

> The study of gases relies on fundamental relationships that describe how macroscopic properties behave and interact. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. In formal notation, if $r$ represents the rate of effusion and $M$ denotes the molar mass, this relationship is written as $r \propto 1/\sqrt{M}$. Consequently, a gas with a smaller molar mass has a higher rate of effusion than a gas with a larger molar mass. Because the proportionality involves the square root of the molar mass, any change in $M$ affects the effusion rate $r$ inversely through $\sqrt{M}$. While Graham's law addresses effusion, the state of a gas is described by another central relationship. The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = nRT$. In this expression, $P$ stands for pressure, $V$ stands for volume, $n$ stands for the amount of substance, and $T$ stands for temperature. The equation $PV = nRT$ binds these four state variables together into a single mathematical statement.
>
> | Law or Concept | Key Variables | Mathematical Expression or Condition |
> | :--- | :--- | :--- |
> | Graham's law | Rate of effusion ($r$), molar mass ($M$) | $r \propto 1/\sqrt{M}$ |
> | Ideal gas law | Pressure ($P$), volume ($V$), amount of substance ($n$), temperature ($T$) | $PV = nRT$ |
> | Temperature scale | Absolute temperature ($T$) | Always in kelvin |
> | Partial pressure | Pressure of a component in a mixture | Pressure exerted alone at the same $V$ and $T$ |
>
> When using the ideal gas law, the scale chosen for temperature is strictly fixed. The temperature in the ideal gas equation is always absolute, in kelvin. Therefore, the variable $T$ in $PV = nRT$ must always be expressed as an absolute temperature in kelvin rather than on any other scale. When multiple gases are present together, pressure is considered for each individual component. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. This means that to determine the partial pressure of one gas in a mixture, one considers only that gas occupying the identical volume $V$ at the identical temperature $T$. Together, these four principles provide a coherent framework for describing gas effusion, state variables, temperature requirements, and gas mixtures.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of gases relies on fundamental relationships that describe how macroscopic properties behave and in…
2. [fact:1] By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
3. [fact:1] In formal notation, if $r$ represents the rate of effusion and $M$ denotes the molar mass, this relationship …
4. [fact:1] Consequently, a gas with a smaller molar mass has a higher rate of effusion than a gas with a larger molar ma…
5. [fact:1] Because the proportionality involves the square root of the molar mass, any change in $M$ affects the effusio…
6. [link] While Graham's law addresses effusion, the state of a gas is described by another central relationship.
7. [fact:2] The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = n…
8. [fact:2] In this expression, $P$ stands for pressure, $V$ stands for volume, $n$ stands for the amount of substance, a…
9. [fact:2] The equation $PV = nRT$ binds these four state variables together into a single mathematical statement.
10. [fact:1,2,3,4] | Law or Concept | Key Variables | Mathematical Expression or Condition | | :--- | :--- | :--- | | Graham's l…
11. [fact:4] When using the ideal gas law, the scale chosen for temperature is strictly fixed.
12. [fact:4] The temperature in the ideal gas equation is always absolute, in kelvin.
13. [fact:4] Therefore, the variable $T$ in $PV = nRT$ must always be expressed as an absolute temperature in kelvin rathe…
14. [fact:3] When multiple gases are present together, pressure is considered for each individual component.
15. [fact:3] The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temper…
16. [fact:3] This means that to determine the partial pressure of one gas in a mixture, one considers only that gas occupy…
17. [link] Together, these four principles provide a coherent framework for describing gas effusion, state variables, te…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 8) → reparo 1 (8 reescrita) → checagem PASS.
- reparo 1, frase 8 "In this expression, $P$ stands for pressure, $V$ stands for volume, $n$ stands for the amount of substance, $…": reescrita como "In this expression, $P$ stands for pressure, $V$ stands for volume, $n$ stands for the amount of substance, a…"

### Página 2: Cauchy sequences (table, atendida)

Fatos declarados:

1. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
2. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
3. Every Cauchy sequence of real numbers is bounded.
4. Every convergent sequence in R is Cauchy.

> Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a sequence of real numbers converges, then it necessarily satisfies the Cauchy property. This gives a direct link between convergence and the Cauchy condition for real sequences. Alongside convergence, boundedness is another property shared by all such sequences in the real numbers. Every Cauchy sequence of real numbers is bounded. Thus, no Cauchy sequence in $\mathbb{R}$ can be unbounded. Together, these two facts show that any convergent sequence in $\mathbb{R}$ is Cauchy and that every Cauchy sequence of real numbers is bounded. The situation in the rational numbers $\mathbb{Q}$ is different with respect to convergence. In the rationals there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Even though those decimal approximations of the square root of $2$ form a Cauchy sequence in $\mathbb{Q}$, they do not have a limit in $\mathbb{Q}$. This contrast highlights that being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence within $\mathbb{Q}$.
>
> | Setting or object | Property stated |
> | :--- | :--- |
> | Convergent sequence in $\mathbb{R}$ | Every convergent sequence in $\mathbb{R}$ is Cauchy |
> | Cauchy sequence of real numbers | Every Cauchy sequence of real numbers is bounded |
> | Cauchy sequence in $\mathbb{Q}$ | Some Cauchy sequences in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$, do not converge in $\mathbb{Q}$ |
> | Series | Converges if and only if for every $\varepsilon > 0$ there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$ |
>
> The table above summarises the properties of Cauchy sequences in $\mathbb{R}$ and $\mathbb{Q}$ alongside the corresponding criterion for series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. Formally, for a series $\sum a_k$, convergence holds if and only if for every $\varepsilon > 0$ there exists an index $N$ such that for all $n \ge m > N$, the finite sum of consecutive terms satisfies $|a_m + a_{m+1} + \dots + a_n| < \varepsilon$. Equivalently, a series fails to converge if and only if there is some $\varepsilon > 0$ for which arbitrarily far along the series one can find a block of consecutive terms whose sum has absolute value at least $\varepsilon$. This criterion gives both a necessary and a sufficient condition for the convergence of a series in terms of its finite blocks of consecutive terms.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] Every convergent sequence in $\mathbb{R}$ is Cauchy.
2. [fact:4] In other words, if a sequence of real numbers converges, then it necessarily satisfies the Cauchy property.
3. [fact:4] This gives a direct link between convergence and the Cauchy condition for real sequences.
4. [fact:3,4] Alongside convergence, boundedness is another property shared by all such sequences in the real numbers.
5. [fact:3] Every Cauchy sequence of real numbers is bounded.
6. [fact:3] Thus, no Cauchy sequence in $\mathbb{R}$ can be unbounded.
7. [fact:3,4] Together, these two facts show that any convergent sequence in $\mathbb{R}$ is Cauchy and that every Cauchy s…
8. [fact:2,4] The situation in the rational numbers $\mathbb{Q}$ is different with respect to convergence.
9. [fact:2] In the rationals there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approxi…
10. [fact:2] Even though those decimal approximations of the square root of $2$ form a Cauchy sequence in $\mathbb{Q}$, th…
11. [fact:2] This contrast highlights that being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence within $…
12. [fact:1,2,3,4] | Setting or object | Property stated | | :--- | :--- | | Convergent sequence in $\mathbb{R}$ | Every converg…
13. [fact:1,2,3,4] The table above summarises the properties of Cauchy sequences in $\mathbb{R}$ and $\mathbb{Q}$ alongside the …
14. [fact:1] By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, ther…
15. [fact:1] Formally, for a series $\sum a_k$, convergence holds if and only if for every $\varepsilon > 0$ there exists …
16. [fact:1] Equivalently, a series fails to converge if and only if there is some $\varepsilon > 0$ for which arbitrarily…
17. [fact:1] This criterion gives both a necessary and a sufficient condition for the convergence of a series in terms of …

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 3: Gas laws (list, atendida)

Fatos declarados:

1. Real gases deviate from ideal behaviour at high pressure and low temperature.
2. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of k times the absolute temperature, where k is the Boltzmann constant.
3. The root-mean-square speed of the molecules of a gas is the square root of 3RT divided by the molar mass.
4. The gas constant R is approximately 8.314 J per mole per kelvin.

> Real gases deviate from ideal behaviour at high pressure and low temperature. When pressure is high and temperature is low, real gases deviate from ideal behaviour. This departure from ideal behaviour occurs specifically under those two conditions of high pressure and low temperature.
>
> - Real gases deviate from ideal behaviour at high pressure and low temperature.
> - According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is $\frac{3}{2}kT$, where $k$ is the Boltzmann constant and $T$ is the absolute temperature.
> - The root-mean-square speed of the molecules of a gas is $\sqrt{\frac{3RT}{M}}$, where $R$ is the gas constant, $T$ is the absolute temperature, and $M$ is the molar mass.
> - The gas constant $R$ is approximately $8.314\text{ J mol}^{-1}\text{ K}^{-1}$.
>
> According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of $k$ times the absolute temperature, where $k$ is the Boltzmann constant. In formal notation, this mean translational kinetic energy is written as $\frac{3}{2}kT$, where $k$ is the Boltzmann constant and $T$ is the absolute temperature. This expression shows that the average translational kinetic energy of a single molecule depends directly on the product of the Boltzmann constant $k$ and the absolute temperature $T$. Alongside the mean translational kinetic energy, the kinetic description also characterizes molecular speed. The root-mean-square speed of the molecules of a gas is the square root of $3RT$ divided by the molar mass. Using standard symbols, the root-mean-square speed is given by $\sqrt{\frac{3RT}{M}}$, where $R$ is the gas constant, $T$ is the absolute temperature, and $M$ is the molar mass. In this formula, the factor $3RT$ appears in the numerator and the molar mass $M$ appears in the denominator inside the square root. The quantity $R$ in the expression for root-mean-square speed is the gas constant. The gas constant $R$ is approximately $8.314$ J per mole per kelvin. In unit notation, this value is written as $R \approx 8.314\text{ J mol}^{-1}\text{ K}^{-1}$. Together, these relationships and the value of $R$ summarize the key quantitative descriptions of gas behaviour presented here.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Real gases deviate from ideal behaviour at high pressure and low temperature.
2. [fact:1] When pressure is high and temperature is low, real gases deviate from ideal behaviour.
3. [fact:1] This departure from ideal behaviour occurs specifically under those two conditions of high pressure and low t…
4. [fact:1] - Real gases deviate from ideal behaviour at high pressure and low temperature.
5. [fact:2] - According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is $\frac{3}{…
6. [fact:2,3,4] - The root-mean-square speed of the molecules of a gas is $\sqrt{\frac{3RT}{M}}$, where $R$ is the gas consta…
7. [fact:4] - The gas constant $R$ is approximately $8.314\text{ J mol}^{-1}\text{ K}^{-1}$.
8. [fact:2] According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves…
9. [fact:2] In formal notation, this mean translational kinetic energy is written as $\frac{3}{2}kT$, where $k$ is the Bo…
10. [fact:2] This expression shows that the average translational kinetic energy of a single molecule depends directly on …
11. [link] Alongside the mean translational kinetic energy, the kinetic description also characterizes molecular speed.
12. [fact:3] The root-mean-square speed of the molecules of a gas is the square root of $3RT$ divided by the molar mass.
13. [fact:2,3,4] Using standard symbols, the root-mean-square speed is given by $\sqrt{\frac{3RT}{M}}$, where $R$ is the gas c…
14. [fact:3] In this formula, the factor $3RT$ appears in the numerator and the molar mass $M$ appears in the denominator …
15. [fact:4] The quantity $R$ in the expression for root-mean-square speed is the gas constant.
16. [fact:4] The gas constant $R$ is approximately $8.314$ J per mole per kelvin.
17. [fact:4] In unit notation, this value is written as $R \approx 8.314\text{ J mol}^{-1}\text{ K}^{-1}$.
18. [link] Together, these relationships and the value of $R$ summarize the key quantitative descriptions of gas behavio…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1, 3, 9) → reparo 1 (1 removida, 3 reescrita, 9 removida) → checagem PASS.
- reparo 1, frase 1 "The study of gas laws examines how gases behave under different physical conditions.": removida
- reparo 1, frase 3 "When pressure is high or temperature is low, the behaviour of a real gas no longer matches the ideal model.": reescrita como "When pressure is high and temperature is low, real gases deviate from ideal behaviour."
- reparo 1, frase 9 "To describe the motion of individual molecules, we turn to the kinetic theory of gases.": removida

### Página 4: Expectation (prose, atendida)

Fatos declarados:

1. Independent variables have zero covariance, but zero covariance does not imply independence.
2. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
3. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].

> Independent random variables always have zero covariance, so $\operatorname{Cov}(X, Y) = 0$ whenever $X$ and $Y$ are independent. However, the converse does not hold, because zero covariance does not imply that the variables are independent. In other words, two variables can have $\operatorname{Cov}(X, Y) = 0$ while still failing to be independent. Independence is therefore a stronger condition than having zero covariance. Knowing that $\operatorname{Cov}(X, Y) = 0$ is not enough on its own to conclude that $X$ and $Y$ are independent. The correlation coefficient between two variables is defined as their covariance divided by the product of their standard deviations. In standard notation, the correlation coefficient is $\rho = \operatorname{Cov}(X, Y) / (\sigma_X \sigma_Y)$, where $\sigma_X$ and $\sigma_Y$ denote the standard deviations of $X$ and $Y$. By this definition, the correlation coefficient always lies between $-1$ and $1$, meaning $-1 \le \rho \le 1$. Since $\rho$ is obtained by dividing the covariance by $\sigma_X \sigma_Y$, it follows from the previous fact that independent variables have zero correlation, while zero correlation does not imply independence. Thus, $\rho = 0$ whenever $\operatorname{Cov}(X, Y) = 0$, but $\rho = 0$ does not guarantee that $X$ and $Y$ are independent. Another fundamental result concerning expectation is Jensen's inequality. By Jensen's inequality, for every convex function $g$, the inequality $g(E[X]) \le E[g(X)]$ holds. This means that evaluating a convex function $g$ at the expectation $E[X]$ never exceeds the expectation of $g(X)$. Equivalently, $E[g(X)]$ is always at least as large as $g(E[X])$ whenever $g$ is convex. Together, these results describe key relationships between expectation, covariance, correlation, and convex functions.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Independent random variables always have zero covariance, so $\operatorname{Cov}(X, Y) = 0$ whenever $X$ and …
2. [fact:1] However, the converse does not hold, because zero covariance does not imply that the variables are independen…
3. [fact:1] In other words, two variables can have $\operatorname{Cov}(X, Y) = 0$ while still failing to be independent.
4. [fact:1] Independence is therefore a stronger condition than having zero covariance.
5. [fact:1] Knowing that $\operatorname{Cov}(X, Y) = 0$ is not enough on its own to conclude that $X$ and $Y$ are indepen…
6. [fact:2] The correlation coefficient between two variables is defined as their covariance divided by the product of th…
7. [fact:2] In standard notation, the correlation coefficient is $\rho = \operatorname{Cov}(X, Y) / (\sigma_X \sigma_Y)$,…
8. [fact:2] By this definition, the correlation coefficient always lies between $-1$ and $1$, meaning $-1 \le \rho \le 1$.
9. [fact:1,2] Since $\rho$ is obtained by dividing the covariance by $\sigma_X \sigma_Y$, it follows from the previous fact…
10. [fact:1,2] Thus, $\rho = 0$ whenever $\operatorname{Cov}(X, Y) = 0$, but $\rho = 0$ does not guarantee that $X$ and $Y$ …
11. [link] Another fundamental result concerning expectation is Jensen's inequality.
12. [fact:3] By Jensen's inequality, for every convex function $g$, the inequality $g(E[X]) \le E[g(X)]$ holds.
13. [fact:3] This means that evaluating a convex function $g$ at the expectation $E[X]$ never exceeds the expectation of $…
14. [fact:3] Equivalently, $E[g(X)]$ is always at least as large as $g(E[X])$ whenever $g$ is convex.
15. [link] Together, these results describe key relationships between expectation, covariance, correlation, and convex f…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: According to Graham's law, how is a gas's rate of effusion related to its molar mass? Resposta do filtro: The rate of effusion is inversely proportional to the square root of the gas’s molar mass.
- **ACCEPT** (factual, páginas [1]). Pergunta: What equation does the ideal gas law use to connect pressure, volume, amount of substance, and temperature? Resposta do filtro: PV = nRT
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the partial pressure of a gas in a mixture defined? Resposta do filtro: The pressure it would exert alone at the same volume and temperature.
- **ACCEPT** (factual, páginas [1]). Pergunta: What scale and unit must be used for temperature in the ideal gas equation? Resposta do filtro: Absolute temperature in kelvin.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that for all \(n\ge m>N\), \(\left|a_m+a_{m+1}+\dots+a_n\right|<\varepsilon\).
- **ACCEPT** (factual, páginas [2]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The decimal approximations of \(\sqrt{2}\) form a Cauchy sequence in \(\mathbb{Q}\) but do not converge in \(\mathbb{Q}\).
- **ACCEPT** (factual, páginas [2]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [2]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ACCEPT** (factual, páginas [3]). Pergunta: At what pressures and temperatures do real gases stop behaving ideally? Resposta do filtro: High pressure and low temperature
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the kinetic theory of gases say about a molecule's mean translational kinetic energy in terms of absolute temperature? Resposta do filtro: The mean translational kinetic energy is \(\frac{3}{2}kT\), where \(k\) is the Boltzmann constant and \(T\) is the absolute temperature.
- **ACCEPT** (factual, páginas [3]). Pergunta: How do you calculate the root-mean-square speed of gas molecules? Resposta do filtro: Calculate it using \(v_{\mathrm{rms}}=\sqrt{\frac{3RT}{M}}\), where \(R\) is the gas constant, \(T\) the absolute temperature, and \(M\) the molar mass.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the approximate value of the gas constant R? Resposta do filtro: 8.314 J mol⁻¹ K⁻¹
- **ACCEPT** (factual, páginas [4]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables always have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is \(\rho = \operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)\), where \(\sigma_X\) and \(\sigma_Y\) are the standard deviations of \(X\) and \(Y\). It ranges from \(-1\) to \(1\), inclusive.
- **ACCEPT** (factual, páginas [4]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: g(E[X]) ≤ E[g(X]).

## synth_en_mixed_20260915_005 (shallow)

### Página 1: Expectation (derivation, atendida)

Fatos declarados:

1. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
2. The variance is the expectation of the squared deviation from the mean.
3. Independent variables have zero covariance, but zero covariance does not imply independence.

> The variance of a random variable is the expectation of the squared deviation from the mean. In formal notation, for a random variable $X$ with mean $\mathbb{E}[X]$, this quantity is written as follows.
>
> $$
> \mathrm{Var}(X) = \mathbb{E}\left[(X - \mathbb{E}[X])^2\right]
> $$
>
> This definition measures how far the values of $X$ spread out from its average value by squaring each difference before taking the expectation. To find the variance of the sum of two random variables $X$ and $Y$, we apply the same definition to the combined variable $X + Y$. The variance of $X + Y$ is therefore the expectation of the squared deviation of $X + Y$ from its mean.
>
> $$
> \mathrm{Var}(X + Y) = \mathbb{E}\left[((X + Y) - \mathbb{E}[X + Y])^2\right]
> $$
>
> Expanding the square produces the squared deviation of $X$, the squared deviation of $Y$, and twice the product of their deviations. Thus, the variance of a sum is $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$.
>
> $$
> \mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)
> $$
>
> This relationship shows that the variance of a sum depends not only on the individual variances, but also on the covariance term $\mathrm{Cov}(X, Y)$. When $X$ and $Y$ are independent variables, they have zero covariance, so $\mathrm{Cov}(X, Y) = 0$. In that case, the covariance term vanishes from the formula for the variance of the sum. However, the converse does not hold: zero covariance does not imply independence. Two variables can have $\mathrm{Cov}(X, Y) = 0$ while still failing to be independent. Therefore, independent variables have zero covariance, but zero covariance does not imply independence.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The variance of a random variable is the expectation of the squared deviation from the mean.
2. [fact:2] In formal notation, for a random variable $X$ with mean $\mathbb{E}[X]$, this quantity is written as follows.
3. [fact:2] $$ \mathrm{Var}(X) = \mathbb{E}\left[(X - \mathbb{E}[X])^2\right] $$
4. [fact:2] This definition measures how far the values of $X$ spread out from its average value by squaring each differe…
5. [fact:1] To find the variance of the sum of two random variables $X$ and $Y$, we apply the same definition to the comb…
6. [fact:1] The variance of $X + Y$ is therefore the expectation of the squared deviation of $X + Y$ from its mean.
7. [fact:1] $$ \mathrm{Var}(X + Y) = \mathbb{E}\left[((X + Y) - \mathbb{E}[X + Y])^2\right] $$
8. [fact:1] Expanding the square produces the squared deviation of $X$, the squared deviation of $Y$, and twice the produ…
9. [fact:1] Thus, the variance of a sum is $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)…
10. [fact:1] $$ \mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y) $$
11. [fact:1] This relationship shows that the variance of a sum depends not only on the individual variances, but also on …
12. [fact:3] When $X$ and $Y$ are independent variables, they have zero covariance, so $\mathrm{Cov}(X, Y) = 0$.
13. [fact:1,3] In that case, the covariance term vanishes from the formula for the variance of the sum.
14. [fact:3] However, the converse does not hold: zero covariance does not imply independence.
15. [fact:3] Two variables can have $\mathrm{Cov}(X, Y) = 0$ while still failing to be independent.
16. [fact:3] Therefore, independent variables have zero covariance, but zero covariance does not imply independence.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 8, 10) → reparo 1 (8 removida, 10 removida) → checagem PASS.
- reparo 1, frase 8 "Grouping the terms for $X$ and $Y$ inside the square separates the deviation of $X$ from its mean and the dev…": removida
- reparo 1, frase 10 "Taking the expectation of these terms gives the variance of $X$, the variance of $Y$, and twice the covarianc…": removida

### Página 2: Expectation (prose, atendida)

Fatos declarados:

1. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
2. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
3. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.

> The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In formal notation, if a discrete random variable $X$ takes values $x$ with corresponding probabilities $P(X = x)$, its expectation is written as $E[X] = \sum_x x P(X = x)$. Each possible value $x$ is multiplied by the probability $P(X = x)$ that the variable takes that value, and these products are summed over all possible values. This weighted sum represents the mean of the discrete random variable $X$. Understanding this expectation is essential because it provides the foundation for measuring how two random variables vary together. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Denoting the mean of $X$ by $\mu_X$ and the mean of $Y$ by $\mu_Y$, the deviation of each variable from its mean is given by $X - \mu_X$ and $Y - \mu_Y$, respectively. The covariance, written as $\operatorname{Cov}(X, Y)$, is therefore defined by the formula $\operatorname{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]$. In other words, one takes the difference between each variable and its mean, multiplies those two deviations together, and then computes the expectation of that product. While covariance captures this joint variation, it can be scaled by the standard deviations of the individual variables to obtain a bounded measure. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. If $\sigma_X$ and $\sigma_Y$ denote the standard deviations of $X$ and $Y$, the correlation coefficient $\rho_{X,Y}$ is expressed as $\rho_{X,Y} = \frac{\operatorname{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Substituting the definition of covariance into this ratio gives $\rho_{X,Y} = \frac{E[(X - \mu_X)(Y - \mu_Y)]}{\sigma_X \sigma_Y}$. Because of this normalization by the product $\sigma_X \sigma_Y$, the resulting value $\rho_{X,Y}$ is always constrained to the interval $-1 \le \rho_{X,Y} \le 1$. Together, these three concepts build from the expectation of a single discrete variable to the covariance and correlation between two variables.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. [fact:3] In formal notation, if a discrete random variable $X$ takes values $x$ with corresponding probabilities $P(X …
3. [fact:3] Each possible value $x$ is multiplied by the probability $P(X = x)$ that the variable takes that value, and t…
4. [fact:3] This weighted sum represents the mean of the discrete random variable $X$.
5. [link] Understanding this expectation is essential because it provides the foundation for measuring how two random v…
6. [fact:2] The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean.
7. [fact:2] Denoting the mean of $X$ by $\mu_X$ and the mean of $Y$ by $\mu_Y$, the deviation of each variable from its m…
8. [fact:2] The covariance, written as $\operatorname{Cov}(X, Y)$, is therefore defined by the formula $\operatorname{Cov…
9. [fact:2] In other words, one takes the difference between each variable and its mean, multiplies those two deviations …
10. [fact:1,2] While covariance captures this joint variation, it can be scaled by the standard deviations of the individual…
11. [fact:1] The correlation coefficient is the covariance divided by the product of the standard deviations, and it alway…
12. [fact:1] If $\sigma_X$ and $\sigma_Y$ denote the standard deviations of $X$ and $Y$, the correlation coefficient $\rho…
13. [fact:1,2] Substituting the definition of covariance into this ratio gives $\rho_{X,Y} = \frac{E[(X - \mu_X)(Y - \mu_Y)]…
14. [fact:1] Because of this normalization by the product $\sigma_X \sigma_Y$, the resulting value $\rho_{X,Y}$ is always …
15. [link] Together, these three concepts build from the expectation of a single discrete variable to the covariance and…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Expectation (list, atendida)

Fatos declarados:

1. By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].
2. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.
3. By Chebyshev's inequality, the probability that X deviates from its mean by at least t, for positive t, is at most Var(X) divided by t².

> The study of expectation brings together several core relationships that describe the average behavior of random variables. By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X \mid Y]]$. In other words, taking the expected value of $X$ directly produces the same result as first taking its conditional expectation given $Y$ and then taking the expectation of that quantity. This relationship links the unconditional mean of $X$ to its conditional mean with respect to another variable $Y$. The following key points summarize the main results for this section:
>
> - By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectation of $X$ given $Y$, so $E[X] = E[E[X \mid Y]]$.
> - The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density.
> - By Chebyshev's inequality, for any positive $t$, the probability that $X$ deviates from its mean by at least $t$ is at most $\operatorname{Var}(X)$ divided by $t^2$.
>
> Specifically, the expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. Every value $x$ across the entire real line contributes to this integral in proportion to the probability density at $x$. Beyond computing the mean itself, we can also bound how far a random variable can stray from its mean. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\operatorname{Var}(X)$ divided by $t^2$. Equivalently, for any $t > 0$, the chance that $X$ lies at a distance of $t$ or more from its mean cannot exceed $\operatorname{Var}(X) / t^2$. Together, these three results characterize how expectation is computed, conditioned, and used to bound deviations from the mean.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of expectation brings together several core relationships that describe the average behavior of ran…
2. [fact:1] By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of …
3. [fact:1] In other words, taking the expected value of $X$ directly produces the same result as first taking its condit…
4. [fact:1] This relationship links the unconditional mean of $X$ to its conditional mean with respect to another variabl…
5. [link] The following key points summarize the main results for this section:
6. [fact:1] - By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectati…
7. [fact:2] - The expectation of a continuous random variable is the integral over the whole real line of $x$ times the p…
8. [fact:3] - By Chebyshev's inequality, for any positive $t$, the probability that $X$ deviates from its mean by at leas…
9. [fact:2] Specifically, the expectation of a continuous random variable is the integral over the whole real line of $x$…
10. [fact:2] Every value $x$ across the entire real line contributes to this integral in proportion to the probability den…
11. [link] Beyond computing the mean itself, we can also bound how far a random variable can stray from its mean.
12. [fact:3] By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$,…
13. [fact:3] Equivalently, for any $t > 0$, the chance that $X$ lies at a distance of $t$ or more from its mean cannot exc…
14. [link] Together, these three results characterize how expectation is computed, conditioned, and used to bound deviat…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 9) → reparo 1 (9 removida) → checagem PASS.
- reparo 1, frase 9 "For a continuous random variable, the expectation is defined through integration rather than conditioning.": removida

### Página 4: Expectation (derivation, atendida)

Fatos declarados:

1. Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.
2. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
3. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.

> Expectation is linear, meaning that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
>
> $$
> E[aX + bY] = aE[X] + bE[Y]
> $$
>
> In other words, the expectation of a weighted sum of $X$ and $Y$ equals the same weighted sum of their individual expectations. Scaling $X$ by $a$ and $Y$ by $b$ before taking the expectation therefore yields the same result as taking $E[X]$ and $E[Y]$ first, scaling them by $a$ and $b$, and adding the two terms together. While expectation distributes over linear combinations, it behaves differently under convex functions. By Jensen's inequality, for every convex function $g$, $g(E[X]) \leq E[g(X)]$.
>
> $$
> g(E[X]) \leq E[g(X)]
> $$
>
> Stated in words, applying a convex function $g$ to the expectation of $X$ produces a value that is less than or equal to the expectation of $g(X)$. Thus, evaluating $g$ at $E[X]$ never exceeds the expected value of $g(X)$ for any convex function $g$. Having seen how expectation behaves under linear combinations and convex functions, we can also state how variance behaves under a linear transformation. For constants $a$ and $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, so adding a constant does not change the variance.
>
> $$
> \operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)
> $$
>
> Multiplying $X$ by the constant $a$ scales the variance by $a^2$, whereas the additive constant $b$ drops out completely. Adding a constant $b$ to $aX$ therefore leaves the variance unchanged at $a^2 \operatorname{Var}(X)$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Expectation is linear, meaning that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
2. [fact:1] $$ E[aX + bY] = aE[X] + bE[Y] $$
3. [fact:1] In other words, the expectation of a weighted sum of $X$ and $Y$ equals the same weighted sum of their indivi…
4. [fact:1] Scaling $X$ by $a$ and $Y$ by $b$ before taking the expectation therefore yields the same result as taking $E…
5. [fact:1,2] While expectation distributes over linear combinations, it behaves differently under convex functions.
6. [fact:2] By Jensen's inequality, for every convex function $g$, $g(E[X]) \leq E[g(X)]$.
7. [fact:2] $$ g(E[X]) \leq E[g(X)] $$
8. [fact:2] Stated in words, applying a convex function $g$ to the expectation of $X$ produces a value that is less than …
9. [fact:2] Thus, evaluating $g$ at $E[X]$ never exceeds the expected value of $g(X)$ for any convex function $g$.
10. [link] Having seen how expectation behaves under linear combinations and convex functions, we can also state how var…
11. [fact:3] For constants $a$ and $b$, $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, so adding a constant doe…
12. [fact:3] $$ \operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X) $$
13. [fact:3] Multiplying $X$ by the constant $a$ scales the variance by $a^2$, whereas the additive constant $b$ drops out…
14. [fact:3] Adding a constant $b$ to $aX$ therefore leaves the variance unchanged at $a^2 \operatorname{Var}(X)$.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: \(\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)\)
- **ACCEPT** (factual, páginas [1]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: \(\mathrm{Var}(X)=\mathbb{E}\left[(X-\mathbb{E}[X])^2\right]\)
- **ACCEPT** (factual, páginas [1]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is the covariance divided by the product of the variables’ standard deviations: \[ \rho_{X,Y}=\frac{\operatorname{Cov}(X,Y)}{\sigma_X\sigma_Y}. \] It ranges from \(-1\) to \(1\), inclusive.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: \(\operatorname{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: The expectation is calculated by multiplying each possible value by its probability and summing those products: \(E[X] = \sum_x xP(X=x)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the law of total expectation state about the relationship between the expectation of X and the conditional expectation of X given Y? Resposta do filtro: \(E[X] = E[E[X \mid Y]]\): the expectation of \(X\) equals the expectation of its conditional expectation given \(Y\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: It is the integral over the whole real line of \(x\) times the probability density.
- **ACCEPT** (factual, páginas [3]). Pergunta: What bound does Chebyshev's inequality give on the probability that X is at least a positive distance t away from its mean? Resposta do filtro: \(\operatorname{Var}(X)/t^2\)
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the linearity property of expectation? Resposta do filtro: The expectation of a weighted sum is the same weighted sum of the individual expectations: \(E[aX+bY]=aE[X]+bE[Y]\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: \(g(E[X]) \leq E[g(X)]\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\). Adding a constant does not change the variance.

## synth_en_mixed_20260915_006 (dense)

### Página 1: Estimators (derivation, atendida)

Fatos declarados:

1. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.
2. The sample mean is an unbiased estimator of the population mean.
3. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.

> The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. Let $\theta = (\theta_1, \dots, \theta_k)$ denote the unknown parameters, let $\mu_r'(\theta)$ denote the $r$-th population moment, and let $m_r$ denote the corresponding $r$-th sample moment. Under this approach, each sample moment is set equal to its population counterpart, forming the system of equations given below.
>
> $$
> m_r = \mu_r'(\theta)
> $$
>
> Solving these equations for the parameters yields the method of moments estimates $\hat{\theta}$. In this way, the procedure directly links observable sample quantities to the theoretical moments of the distribution. The sample mean is an unbiased estimator of the population mean. Let $\bar{X}$ denote the sample mean and let $\mu$ denote the population mean. Unbiasedness means that the expected value of the sample mean equals the population mean.
>
> $$
> E[\bar{X}] = \mu
> $$
>
> Because this equality holds, the sample mean neither systematically overestimates nor systematically underestimates the population mean. Beyond unbiasedness, another key property of a statistic concerns how it captures information about a parameter from the sample. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. Let $X = (X_1, \dots, X_n)$ denote the sample, let $T(X)$ denote a statistic, and let $\theta$ denote the parameter. The condition for sufficiency can be written in terms of the conditional distribution of $X$ given $T(X)$.
>
> $$
> P(X = x \mid T(X) = t, \theta) = P(X = x \mid T(X) = t)
> $$
>
> In other words, once the value of the statistic $T(X)$ is known, the conditional distribution of the sample $X$ is free of $\theta$. Whenever this condition is satisfied, the statistic is sufficient for the parameter.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
2. [fact:1] Let $\theta = (\theta_1, \dots, \theta_k)$ denote the unknown parameters, let $\mu_r'(\theta)$ denote the $r$…
3. [fact:1] Under this approach, each sample moment is set equal to its population counterpart, forming the system of equ…
4. [fact:1] $$ m_r = \mu_r'(\theta) $$
5. [fact:1] Solving these equations for the parameters yields the method of moments estimates $\hat{\theta}$.
6. [fact:1] In this way, the procedure directly links observable sample quantities to the theoretical moments of the dist…
7. [fact:2] The sample mean is an unbiased estimator of the population mean.
8. [fact:2] Let $\bar{X}$ denote the sample mean and let $\mu$ denote the population mean.
9. [fact:2] Unbiasedness means that the expected value of the sample mean equals the population mean.
10. [fact:2] $$ E[\bar{X}] = \mu $$
11. [fact:2] Because this equality holds, the sample mean neither systematically overestimates nor systematically underest…
12. [link] Beyond unbiasedness, another key property of a statistic concerns how it captures information about a paramet…
13. [fact:3] A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statisti…
14. [fact:3] Let $X = (X_1, \dots, X_n)$ denote the sample, let $T(X)$ denote a statistic, and let $\theta$ denote the par…
15. [fact:3] The condition for sufficiency can be written in terms of the conditional distribution of $X$ given $T(X)$.
16. [fact:3] $$ P(X = x \mid T(X) = t, \theta) = P(X = x \mid T(X) = t) $$
17. [fact:3] In other words, once the value of the statistic $T(X)$ is known, the conditional distribution of the sample $…
18. [fact:3] Whenever this condition is satisfied, the statistic is sufficient for the parameter.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 7) → reparo 1 (7 removida) → checagem PASS.
- reparo 1, frase 7 "A fundamental estimator obtained from the first sample moment is the sample mean.": removida

### Página 2: Gas laws (derivation, atendida)

Fatos declarados:

1. By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its components.
2. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy.
3. The compressibility factor Z = PV/(nRT) equals 1 for an ideal gas, and its departure from 1 measures how far a real gas deviates from ideal behaviour.

> When studying gases, we begin with how mixtures of ideal gases behave and then examine how real gases depart from ideal behaviour. By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its components. In other words, each component in an ideal gas mixture contributes its own partial pressure, and adding all of those individual contributions together yields the total pressure of the mixture. This relationship is central to describing gas mixtures before considering how real gases differ from ideal ones. To account for real gases, the van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. One correction term accounts for the attractive forces acting between the molecules, while the other correction term accounts for the physical volume that the molecules themselves take up. Together, these two terms adjust the ideal gas law so that it reflects these molecular features of real gases. To quantify how much a real gas differs from an ideal gas, we use the compressibility factor. The compressibility factor $Z = PV/(nRT)$ equals $1$ for an ideal gas, and its departure from $1$ measures how far a real gas deviates from ideal behaviour. We can write this definition as
>
> $$
> Z = \frac{PV}{nRT}
> $$
>
> For an ideal gas, this ratio takes the exact value
>
> $$
> Z = 1
> $$
>
> Whenever a real gas does not behave ideally, the value of $Z$ moves away from $1$. The size of this departure from $1$ directly indicates the extent to which the real gas deviates from ideal behaviour. Thus, comparing $Z$ against $1$ provides a clear measure of non-ideal behaviour alongside the corrections captured by the van der Waals equation.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] When studying gases, we begin with how mixtures of ideal gases behave and then examine how real gases depart …
2. [fact:1] By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its co…
3. [fact:1] In other words, each component in an ideal gas mixture contributes its own partial pressure, and adding all o…
4. [link] This relationship is central to describing gas mixtures before considering how real gases differ from ideal o…
5. [fact:2] To account for real gases, the van der Waals equation corrects the ideal gas law with one term for the attrac…
6. [fact:2] One correction term accounts for the attractive forces acting between the molecules, while the other correcti…
7. [fact:2] Together, these two terms adjust the ideal gas law so that it reflects these molecular features of real gases.
8. [fact:3] To quantify how much a real gas differs from an ideal gas, we use the compressibility factor.
9. [fact:3] The compressibility factor $Z = PV/(nRT)$ equals $1$ for an ideal gas, and its departure from $1$ measures ho…
10. [link] We can write this definition as
11. [fact:3] $$ Z = \frac{PV}{nRT} $$
12. [fact:3] For an ideal gas, this ratio takes the exact value
13. [fact:3] $$ Z = 1 $$
14. [fact:3] Whenever a real gas does not behave ideally, the value of $Z$ moves away from $1$.
15. [fact:3] The size of this departure from $1$ directly indicates the extent to which the real gas deviates from ideal b…
16. [fact:2,3] Thus, comparing $Z$ against $1$ provides a clear measure of non-ideal behaviour alongside the corrections cap…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6) → reparo 1 (6 removida) → checagem PASS.
- reparo 1, frase 6 "Rather than treating gas particles as having no interactions and no size, this equation modifies the ideal ga…": removida

### Página 3: Estimators (derivation, atendida)

Fatos declarados:

1. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
2. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
3. An estimator whose mean squared error tends to zero as the sample size grows is consistent.

> By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Let $\hat{\theta}$ be an unbiased estimator of a parameter $\theta$, and let $T$ be a sufficient statistic. Taking the conditional expectation of $\hat{\theta}$ given $T$ yields a new estimator $\tilde{\theta} = E[\hat{\theta} \mid T]$. This new estimator remains unbiased for $\theta$. Furthermore, its variance is no larger than the variance of the original estimator $\hat{\theta}$.
>
> $$
> \operatorname{Var}\!\left(E[\hat{\theta} \mid T]\right) \le \operatorname{Var}(\hat{\theta})
> $$
>
> In other words, conditioning an unbiased estimator on a sufficient statistic never increases its variance and preserves unbiasedness. Another central approach to estimation relies directly on the likelihood of the observed data. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. If $L(\theta; x)$ denotes the likelihood function for parameter $\theta$ given the observed data $x$, then the maximum likelihood estimator $\hat{\theta}_{\text{MLE}}$ is the value of $\theta$ that achieves the largest value of $L(\theta; x)$.
>
> $$
> \hat{\theta}_{\text{MLE}} = \arg\max_{\theta} L(\theta; x)
> $$
>
> Thus, among all possible parameter values, the maximum likelihood estimator selects the one under which the observed data have the highest likelihood. An estimator whose mean squared error tends to zero as the sample size grows is consistent. Let $\hat{\theta}_n$ denote an estimator based on a sample of size $n$. If the mean squared error of $\hat{\theta}_n$ approaches zero as $n$ grows without bound, then $\hat{\theta}_n$ is a consistent estimator.
>
> $$
> \lim_{n \to \infty} \operatorname{MSE}(\hat{\theta}_n) = 0
> $$
>
> In this way, a vanishing mean squared error as the sample size increases ensures consistency.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statist…
2. [fact:1] Let $\hat{\theta}$ be an unbiased estimator of a parameter $\theta$, and let $T$ be a sufficient statistic.
3. [fact:1] Taking the conditional expectation of $\hat{\theta}$ given $T$ yields a new estimator $\tilde{\theta} = E[\ha…
4. [fact:1] This new estimator remains unbiased for $\theta$.
5. [fact:1] Furthermore, its variance is no larger than the variance of the original estimator $\hat{\theta}$.
6. [fact:1] $$ \operatorname{Var}\!\left(E[\hat{\theta} \mid T]\right) \le \operatorname{Var}(\hat{\theta}) $$
7. [fact:1] In other words, conditioning an unbiased estimator on a sufficient statistic never increases its variance and…
8. [link] Another central approach to estimation relies directly on the likelihood of the observed data.
9. [fact:2] The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observe…
10. [fact:2] If $L(\theta; x)$ denotes the likelihood function for parameter $\theta$ given the observed data $x$, then th…
11. [fact:2] $$ \hat{\theta}_{\text{MLE}} = \arg\max_{\theta} L(\theta; x) $$
12. [fact:2] Thus, among all possible parameter values, the maximum likelihood estimator selects the one under which the o…
13. [fact:3] An estimator whose mean squared error tends to zero as the sample size grows is consistent.
14. [fact:3] Let $\hat{\theta}_n$ denote an estimator based on a sample of size $n$.
15. [fact:3] If the mean squared error of $\hat{\theta}_n$ approaches zero as $n$ grows without bound, then $\hat{\theta}_…
16. [fact:3] $$ \lim_{n \to \infty} \operatorname{MSE}(\hat{\theta}_n) = 0 $$
17. [fact:3] In this way, a vanishing mean squared error as the sample size increases ensures consistency.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 13) → reparo 1 (13 removida) → checagem PASS.
- reparo 1, frase 13 "Beyond properties at a fixed sample size, we can examine how an estimator behaves as more data become availab…": removida

### Página 4: Gas laws (derivation, atendida)

Fatos declarados:

1. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.
2. The temperature in the ideal gas equation is always absolute, in kelvin.
3. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
4. The root-mean-square speed of the molecules of a gas is the square root of 3RT divided by the molar mass.

> The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. In other words, when a gas is part of a mixture, its partial pressure $P_i$ equals the pressure it would produce by itself in the same container at the same temperature. This concept is central to the study of gas mixtures. The temperature in the ideal gas equation is always absolute, in kelvin. That is, the symbol $T$ always represents an absolute temperature measured in kelvin. Using the same absolute temperature $T$ for both a mixture and each individual gas keeps the description consistent. The absolute temperature $T$ also determines how fast gas molecules move. The root-mean-square speed of the molecules of a gas is the square root of $3RT$ divided by the molar mass. Writing $v_{\text{rms}}$ for the root-mean-square speed and $M$ for the molar mass gives the following equation.
>
> $$
> v_{\text{rms}} = \sqrt{\frac{3RT}{M}}
> $$
>
> In this formula, $v_{\text{rms}}$ is directly proportional to $\sqrt{T}$ and inversely proportional to $\sqrt{M}$. When the absolute temperature $T$ is held fixed, the quantity $3RT$ is constant, so $v_{\text{rms}}$ varies inversely with the square root of the molar mass $M$. The same inverse-square-root dependence on molar mass appears in the process of effusion. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. If $r$ denotes the rate of effusion and $M$ denotes the molar mass, this law can be written as follows.
>
> $$
> r \propto \frac{1}{\sqrt{M}}
> $$
>
> Restated, a gas with a larger molar mass has a smaller rate of effusion, scaling as $1/\sqrt{M}$. Taken together, these relationships show that at a given absolute temperature $T$ in kelvin, both the root-mean-square speed $v_{\text{rms}}$ and the rate of effusion $r$ are inversely proportional to $\sqrt{M}$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temper…
2. [fact:1] In other words, when a gas is part of a mixture, its partial pressure $P_i$ equals the pressure it would prod…
3. [link] This concept is central to the study of gas mixtures.
4. [fact:2] The temperature in the ideal gas equation is always absolute, in kelvin.
5. [fact:2] That is, the symbol $T$ always represents an absolute temperature measured in kelvin.
6. [fact:1,2] Using the same absolute temperature $T$ for both a mixture and each individual gas keeps the description cons…
7. [fact:4] The absolute temperature $T$ also determines how fast gas molecules move.
8. [fact:4] The root-mean-square speed of the molecules of a gas is the square root of $3RT$ divided by the molar mass.
9. [fact:4] Writing $v_{\text{rms}}$ for the root-mean-square speed and $M$ for the molar mass gives the following equati…
10. [fact:4] $$ v_{\text{rms}} = \sqrt{\frac{3RT}{M}} $$
11. [fact:4] In this formula, $v_{\text{rms}}$ is directly proportional to $\sqrt{T}$ and inversely proportional to $\sqrt…
12. [fact:4] When the absolute temperature $T$ is held fixed, the quantity $3RT$ is constant, so $v_{\text{rms}}$ varies i…
13. [fact:3,4] The same inverse-square-root dependence on molar mass appears in the process of effusion.
14. [fact:3] By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
15. [fact:3] If $r$ denotes the rate of effusion and $M$ denotes the molar mass, this law can be written as follows.
16. [fact:3] $$ r \propto \frac{1}{\sqrt{M}} $$
17. [fact:3] Restated, a gas with a larger molar mass has a smaller rate of effusion, scaling as $1/\sqrt{M}$.
18. [fact:3,4] Taken together, these relationships show that at a given absolute temperature $T$ in kelvin, both the root-me…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 4) → reparo 1 (4 removida) → checagem PASS.
- reparo 1, frase 4 "To describe the state of a gas or a mixture of gases, the temperature must be expressed on the proper scale.": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: It estimates parameters by equating each sample moment to its corresponding population moment, then solving the equations.
- **ACCEPT** (factual, páginas [1]). Pergunta: Is the sample mean unbiased when estimating the population mean? Resposta do filtro: Yes. Its expected value equals the population mean.
- **ACCEPT** (factual, páginas [1]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does Dalton's law state about the total pressure of a mixture of ideal gases? Resposta do filtro: The total pressure is the sum of the partial pressures of its components.
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the van der Waals equation modify the ideal gas law? Resposta do filtro: It adds one correction term for attractions between molecules and another for the volume the molecules occupy.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the compressibility factor defined, what value does it take for an ideal gas, and what does its difference from that value indicate about a real gas? Resposta do filtro: The compressibility factor is \(Z = \frac{PV}{nRT}\). For an ideal gas, \(Z=1\). For a real gas, how far \(Z\) departs from 1 indicates the extent of its deviation from ideal behaviour.
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Rao-Blackwell theorem say about taking the conditional expectation of an unbiased estimator given a sufficient statistic? Resposta do filtro: It remains unbiased and has variance no larger than the original estimator.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The maximum likelihood estimator is the parameter value that maximizes the likelihood of the observed data.
- **ACCEPT** (factual, páginas [3]). Pergunta: What can we conclude about an estimator if its mean squared error approaches zero as the sample size increases? Resposta do filtro: It is a consistent estimator.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the partial pressure of a gas in a mixture defined? Resposta do filtro: The pressure it would exert alone at the same volume and temperature.
- **ACCEPT** (factual, páginas [4]). Pergunta: What scale and unit must be used for temperature in the ideal gas equation? Resposta do filtro: The absolute temperature scale, measured in kelvin.
- **ACCEPT** (factual, páginas [4]). Pergunta: According to Graham's law, how is a gas's rate of effusion related to its molar mass? Resposta do filtro: A gas’s rate of effusion is inversely proportional to the square root of its molar mass.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you calculate the root-mean-square speed of gas molecules? Resposta do filtro: Use \(v_{\text{rms}}=\sqrt{\frac{3RT}{M}}\), where \(T\) is the absolute temperature in kelvin and \(M\) is the molar mass.

## synth_en_mixed_20260915_007 (shallow)

### Página 1: Supremum (table, atendida)

Fatos declarados:

1. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in R.
2. If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.
3. The rationals lack the least-upper-bound property: there are non-empty subsets of Q bounded above that have no supremum in Q.

> The Archimedean property is a consequence of the completeness axiom. It states that the set of natural numbers $\mathbb{N}$ is not bounded above in $\mathbb{R}$. In other words, no real number serves as an upper bound for $\mathbb{N}$. For every $x \in \mathbb{R}$, there exists $n \in \mathbb{N}$ such that $n > x$. This property is central to the study of the real numbers and their order structure. Next, consider how the supremum behaves with respect to set inclusion. If $A$ is non-empty, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$. Because $A$ is contained in $B$, any upper bound of $B$ is also an upper bound of $A$. Consequently, the least upper bound of $A$ cannot exceed the least upper bound of $B$. Monotonicity of the supremum under inclusion follows directly from these conditions.
>
> | Property or Result | Key Condition | Conclusion |
> | --- | --- | --- |
> | Archimedean property | Completeness axiom holds in $\mathbb{R}$ | $\mathbb{N}$ is not bounded above in $\mathbb{R}$ |
> | Monotonicity of supremum | $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above | $\sup A \le \sup B$ |
> | Failure in $\mathbb{Q}$ | Non-empty subset of $\mathbb{Q}$ bounded above | No supremum in $\mathbb{Q}$ need exist |
>
> In contrast to the real numbers, the rationals lack the least-upper-bound property. Specifically, there are non-empty subsets of $\mathbb{Q}$ that are bounded above yet have no supremum in $\mathbb{Q}$. A subset of $\mathbb{Q}$ may therefore have upper bounds in $\mathbb{Q}$ without possessing a least upper bound within $\mathbb{Q}$. This contrast highlights the difference between $\mathbb{Q}$ and $\mathbb{R}$ regarding completeness.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The Archimedean property is a consequence of the completeness axiom.
2. [fact:1] It states that the set of natural numbers $\mathbb{N}$ is not bounded above in $\mathbb{R}$.
3. [fact:1] In other words, no real number serves as an upper bound for $\mathbb{N}$.
4. [fact:1] For every $x \in \mathbb{R}$, there exists $n \in \mathbb{N}$ such that $n > x$.
5. [link] This property is central to the study of the real numbers and their order structure.
6. [link] Next, consider how the supremum behaves with respect to set inclusion.
7. [fact:2] If $A$ is non-empty, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$.
8. [fact:2] Because $A$ is contained in $B$, any upper bound of $B$ is also an upper bound of $A$.
9. [fact:2] Consequently, the least upper bound of $A$ cannot exceed the least upper bound of $B$.
10. [fact:2] Monotonicity of the supremum under inclusion follows directly from these conditions.
11. [fact:1,2,3] | Property or Result | Key Condition | Conclusion | | --- | --- | --- | | Archimedean property | Completeness…
12. [fact:3] In contrast to the real numbers, the rationals lack the least-upper-bound property.
13. [fact:3] Specifically, there are non-empty subsets of $\mathbb{Q}$ that are bounded above yet have no supremum in $\ma…
14. [fact:3] A subset of $\mathbb{Q}$ may therefore have upper bounds in $\mathbb{Q}$ without possessing a least upper bou…
15. [fact:3] This contrast highlights the difference between $\mathbb{Q}$ and $\mathbb{R}$ regarding completeness.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Supremum (prose, atendida)

Fatos declarados:

1. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.
2. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
3. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.

> Consider two non-empty sets $A$ and $B$ that are bounded above. When we form the set of all sums $a + b$, where $a \in A$ and $b \in B$, we can denote this set by $A + B = \{a + b : a \in A, b \in B\}$. For any such non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. In formal notation, this identity is written as $\sup(A + B) = \sup A + \sup B$. In other words, taking the supremum of the pointwise sums of elements from $A$ and $B$ yields the exact same value as adding the supremum of $A$ to the supremum of $B$. This property shows how the supremum interacts with the addition of sets. Alongside the supremum, we consider the corresponding concept for lower bounds, known as the infimum. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. A number $m$ is a lower bound of $A$ when $m \le a$ for all $a \in A$. Among all such numbers $m$ that lie at or below every element of $A$, the infimum, denoted $\inf A$, is the largest one. Equivalently, $\inf A$ is a lower bound of $A$, and any other lower bound $m$ of $A$ satisfies $m \le \inf A$. Thus, the infimum captures the tightest possible lower bound for the set $A$. The infimum of a set is directly connected to the supremum through negation. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we denote the set of negated elements by $-A = \{-a : a \in A\}$, this relationship is expressed as $\inf A = -\sup(-A)$. Therefore, finding the greatest lower bound of $A$ corresponds to finding the least upper bound of $-A$ and changing its sign.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Consider two non-empty sets $A$ and $B$ that are bounded above.
2. [fact:1] When we form the set of all sums $a + b$, where $a \in A$ and $b \in B$, we can denote this set by $A + B = \…
3. [fact:1] For any such non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of …
4. [fact:1] In formal notation, this identity is written as $\sup(A + B) = \sup A + \sup B$.
5. [fact:1] In other words, taking the supremum of the pointwise sums of elements from $A$ and $B$ yields the exact same …
6. [link] This property shows how the supremum interacts with the addition of sets.
7. [link] Alongside the supremum, we consider the corresponding concept for lower bounds, known as the infimum.
8. [fact:2] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
9. [fact:2] A number $m$ is a lower bound of $A$ when $m \le a$ for all $a \in A$.
10. [fact:2] Among all such numbers $m$ that lie at or below every element of $A$, the infimum, denoted $\inf A$, is the l…
11. [fact:2] Equivalently, $\inf A$ is a lower bound of $A$, and any other lower bound $m$ of $A$ satisfies $m \le \inf A$.
12. [fact:2] Thus, the infimum captures the tightest possible lower bound for the set $A$.
13. [fact:3] The infimum of a set is directly connected to the supremum through negation.
14. [fact:3] For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the …
15. [fact:3] If we denote the set of negated elements by $-A = \{-a : a \in A\}$, this relationship is expressed as $\inf …
16. [fact:3] Therefore, finding the greatest lower bound of $A$ corresponds to finding the least upper bound of $-A$ and c…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 16) → reparo 1 (16 removida) → checagem PASS.
- reparo 1, frase 16 "To see how this aligns with the notion of lower bounds, note that a number $m$ is less than or equal to every…": removida

### Página 3: Supremum (derivation, atendida)

Fatos declarados:

1. The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.
2. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
3. When the supremum of a set belongs to it, the supremum is the maximum of the set.

> When the supremum of a set belongs to it, the supremum is the maximum of the set. If $S$ is a set and its supremum $\sup S$ is an element of $S$, then $\sup S$ is the maximum of $S$.
>
> $$
> \sup S \in S \implies \sup S = \max S.
> $$
>
> Consider now an increasing sequence $(a_n)$ that is bounded above, and let $A$ be the set of its terms. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. Thus, the sequence $(a_n)$ converges to $\sup A$, which we write as:
>
> $$
> \lim_{n \to \infty} a_n = \sup A.
> $$
>
> In other words, as the index grows, the terms of the increasing and bounded-above sequence approach the supremum of the set of all its terms. If this supremum happens to belong to the set $A$, then it is also the maximum of that set. We now turn to the limit superior of a bounded sequence $(x_n)$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. For each $n$, we take the supremum of the terms with index at least $n$, written as $\sup_{k \ge n} x_k$. The limit superior of $(x_n)$ is then the limit of these suprema as $n$ grows:
>
> $$
> \limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left( \sup_{k \ge n} x_k \right).
> $$
>
> Restating this, we first form the supremum of all terms from index $n$ onward, and then take the limit of those suprema as $n$ increases.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] When the supremum of a set belongs to it, the supremum is the maximum of the set.
2. [fact:3] If $S$ is a set and its supremum $\sup S$ is an element of $S$, then $\sup S$ is the maximum of $S$.
3. [fact:3] $$ \sup S \in S \implies \sup S = \max S. $$
4. [fact:2] Consider now an increasing sequence $(a_n)$ that is bounded above, and let $A$ be the set of its terms.
5. [fact:2] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
6. [fact:2] Thus, the sequence $(a_n)$ converges to $\sup A$, which we write as:
7. [fact:2] $$ \lim_{n \to \infty} a_n = \sup A. $$
8. [fact:2] In other words, as the index grows, the terms of the increasing and bounded-above sequence approach the supre…
9. [fact:3] If this supremum happens to belong to the set $A$, then it is also the maximum of that set.
10. [link] We now turn to the limit superior of a bounded sequence $(x_n)$.
11. [fact:1] The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index …
12. [fact:1] For each $n$, we take the supremum of the terms with index at least $n$, written as $\sup_{k \ge n} x_k$.
13. [fact:1] The limit superior of $(x_n)$ is then the limit of these suprema as $n$ grows:
14. [fact:1] $$ \limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left( \sup_{k \ge n} x_k \right). $$
15. [fact:1] Restating this, we first form the supremum of all terms from index $n$ onward, and then take the limit of tho…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Supremum (prose, atendida)

Fatos declarados:

1. A set has at most one supremum.
2. The supremum of A is the least of the upper bounds of A.
3. An upper bound of a set A is a number greater than or equal to every element of A.

> An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $u$ is an upper bound of $A$ when $a \le u$ for all $a \in A$. Equivalently, every element $a$ in $A$ satisfies $a \le u$, so no element of $A$ exceeds $u$. Any number that is at least as large as every member of $A$ serves as an upper bound of $A$. This notion of an upper bound of $A$ provides the basis for describing the supremum of $A$. The supremum of $A$ is the least of the upper bounds of $A$. That is, a number $s$ is the supremum of $A$ if $s$ is an upper bound of $A$ and $s \le u$ for every upper bound $u$ of $A$. Because $s$ is itself an upper bound of $A$, every element $a \in A$ satisfies $a \le s$. At the same time, no upper bound of $A$ can be strictly smaller than $s$, since $s$ is less than or equal to all upper bounds of $A$. In other words, among all numbers that are greater than or equal to every element of $A$, the supremum of $A$ is the smallest one. A set has at most one supremum. This uniqueness follows directly from the fact that the supremum of $A$ is the least of the upper bounds of $A$. Suppose that $s_1$ and $s_2$ are both suprema of the same set $A$. Since $s_1$ is the least of the upper bounds of $A$ and $s_2$ is an upper bound of $A$, it must be that $s_1 \le s_2$. Likewise, since $s_2$ is the least of the upper bounds of $A$ and $s_1$ is an upper bound of $A$, it must also be that $s_2 \le s_1$. Thus, a set has at most one supremum.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
2. [fact:3] In formal notation, a number $u$ is an upper bound of $A$ when $a \le u$ for all $a \in A$.
3. [fact:3] Equivalently, every element $a$ in $A$ satisfies $a \le u$, so no element of $A$ exceeds $u$.
4. [fact:3] Any number that is at least as large as every member of $A$ serves as an upper bound of $A$.
5. [link] This notion of an upper bound of $A$ provides the basis for describing the supremum of $A$.
6. [fact:2] The supremum of $A$ is the least of the upper bounds of $A$.
7. [fact:2,3] That is, a number $s$ is the supremum of $A$ if $s$ is an upper bound of $A$ and $s \le u$ for every upper bo…
8. [fact:2,3] Because $s$ is itself an upper bound of $A$, every element $a \in A$ satisfies $a \le s$.
9. [fact:2] At the same time, no upper bound of $A$ can be strictly smaller than $s$, since $s$ is less than or equal to …
10. [fact:2,3] In other words, among all numbers that are greater than or equal to every element of $A$, the supremum of $A$…
11. [fact:1] A set has at most one supremum.
12. [fact:1,2] This uniqueness follows directly from the fact that the supremum of $A$ is the least of the upper bounds of $…
13. [fact:1] Suppose that $s_1$ and $s_2$ are both suprema of the same set $A$.
14. [fact:1,2] Since $s_1$ is the least of the upper bounds of $A$ and $s_2$ is an upper bound of $A$, it must be that $s_1 …
15. [fact:1,2] Likewise, since $s_2$ is the least of the upper bounds of $A$ and $s_1$ is an upper bound of $A$, it must als…
16. [fact:1] Thus, a set has at most one supremum.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 16) → reparo 1 (16 reescrita) → checagem PASS.
- reparo 1, frase 16 "Together, $s_1 \le s_2$ and $s_2 \le s_1$ imply that $s_1 = s_2$, so a set cannot have two distinct suprema.": reescrita como "Thus, a set has at most one supremum."

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Archimedean property state about the set of natural numbers in R, and which axiom does it follow from? Resposta do filtro: The Archimedean property states that the natural numbers are not bounded above in \(\mathbb{R}\), and it follows from the completeness axiom.
- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 4). Pergunta: If a non-empty set A is a subset of a bounded-above set B, how does the supremum of A relate to the supremum of B? Resposta do filtro: \(\sup A \le \sup B\)
- **ACCEPT** (factual, páginas [1]). Pergunta: Do the rational numbers have the least-upper-bound property, meaning every non-empty subset of Q that is bounded above has a supremum in Q? Resposta do filtro: No. The rational numbers lack the least-upper-bound property.
- **ACCEPT** (factual, páginas [2]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: \(\sup(A+B)=\sup A+\sup B\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A number \(m\) is a lower bound of \(A\) if \(m \le a\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [2]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: \(\inf A = -\sup(-A)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the limit superior of a bounded sequence? Resposta do filtro: The limit, as \(n\) grows, of the supremum of the terms with index at least \(n\).
- **ACCEPT** (factual, páginas [3]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ACCEPT** (factual, páginas [3]). Pergunta: When is the supremum of a set also its maximum? Resposta do filtro: When the supremum belongs to the set.
- **ACCEPT** (factual, páginas [4]). Pergunta: How many suprema can a set have? Resposta do filtro: A set has at most one supremum.
- **ANSWERED_ELSEWHERE** (factual, páginas [4], também respondida pela página 1). Pergunta: Which upper bound of A is its supremum? Resposta do filtro: The least upper bound of A.
- **ACCEPT** (factual, páginas [4]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: A number is an upper bound of a set if it is greater than or equal to every element of the set.

## synth_en_mixed_20260915_008 (dense)

### Página 1: Cauchy sequences (table, atendida)

Fatos declarados:

1. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
2. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
3. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
4. In R every Cauchy sequence converges; this is equivalent to the completeness of R.

> A sequence is Cauchy when, for every positive $\epsilon$, there is an index beyond which any two terms are less than $\epsilon$ apart. In formal notation, for a sequence $(a_n)$ and any $\epsilon > 0$, there exists an index $N$ such that $|a_n - a_m| < \epsilon$ whenever $n, m > N$. This condition captures the idea that the terms of the sequence eventually cluster arbitrarily close to one another. Whether a Cauchy sequence actually has a limit, however, depends on the number system in which the sequence is considered. In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each term in that sequence of decimal approximations is a rational number, and the terms grow arbitrarily close to one another as the index increases. Yet the sequence fails to converge within $\mathbb{Q}$. Thus, being Cauchy is not enough to guarantee convergence when working only in the rationals. In $\mathbb{R}$, by contrast, every Cauchy sequence converges, and this property is equivalent to the completeness of $\mathbb{R}$. Whenever a sequence of real numbers satisfies the Cauchy condition that its terms become arbitrarily close beyond some index, it is guaranteed to have a limit in $\mathbb{R}$. Conversely, the completeness of $\mathbb{R}$ is equivalent to the statement that no Cauchy sequence of real numbers fails to converge. The behaviour of Cauchy sequences across these settings, together with the corresponding criterion for functions, is summarised in the table below.
>
> | Setting | Condition | Outcome |
> | --- | --- | --- |
> | Sequence in $\mathbb{Q}$ | Terms eventually within $\epsilon$ | Need not converge in $\mathbb{Q}$ (e.g. decimal approximations of $\sqrt{2}$) |
> | Sequence in $\mathbb{R}$ | Terms eventually within $\epsilon$ | Always converges in $\mathbb{R}$ (equivalent to completeness) |
> | Sequence of functions on a set | $|f_n(x) - f_m(x)| < \epsilon$ for all $x$ beyond some index | Converges uniformly on the set |
>
> By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\epsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. In other words, uniform convergence on a set holds precisely when, given any $\epsilon > 0$, one can find an index $N$ such that $|f_n(x) - f_m(x)| < \epsilon$ holds simultaneously for all $x$ in the set whenever $n, m > N$. Because the condition is an if-and-only-if statement, any sequence of functions that converges uniformly on a set must satisfy this bound, and any sequence of functions satisfying this bound must converge uniformly on that set. Taken together, these four facts show how the Cauchy condition governs convergence for sequences of numbers in $\mathbb{Q}$ and $\mathbb{R}$ as well as for sequences of functions.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] A sequence is Cauchy when, for every positive $\epsilon$, there is an index beyond which any two terms are le…
2. [fact:3] In formal notation, for a sequence $(a_n)$ and any $\epsilon > 0$, there exists an index $N$ such that $|a_n …
3. [fact:3] This condition captures the idea that the terms of the sequence eventually cluster arbitrarily close to one a…
4. [fact:2,4] Whether a Cauchy sequence actually has a limit, however, depends on the number system in which the sequence i…
5. [fact:2] In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the d…
6. [fact:2,3] Each term in that sequence of decimal approximations is a rational number, and the terms grow arbitrarily clo…
7. [fact:2] Yet the sequence fails to converge within $\mathbb{Q}$.
8. [fact:2] Thus, being Cauchy is not enough to guarantee convergence when working only in the rationals.
9. [fact:4] In $\mathbb{R}$, by contrast, every Cauchy sequence converges, and this property is equivalent to the complet…
10. [fact:3,4] Whenever a sequence of real numbers satisfies the Cauchy condition that its terms become arbitrarily close be…
11. [fact:4] Conversely, the completeness of $\mathbb{R}$ is equivalent to the statement that no Cauchy sequence of real n…
12. [fact:1,2,3,4] The behaviour of Cauchy sequences across these settings, together with the corresponding criterion for functi…
13. [fact:1,2,3,4] | Setting | Condition | Outcome | | --- | --- | --- | | Sequence in $\mathbb{Q}$ | Terms eventually within $\…
14. [fact:1] By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and …
15. [fact:1] In other words, uniform convergence on a set holds precisely when, given any $\epsilon > 0$, one can find an …
16. [fact:1] Because the condition is an if-and-only-if statement, any sequence of functions that converges uniformly on a…
17. [fact:1,2,3,4] Taken together, these four facts show how the Cauchy condition governs convergence for sequences of numbers i…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 7) → reparo 1 (7 reescrita) → checagem PASS.
- reparo 1, frase 7 "Yet the sequence fails to converge within $\mathbb{Q}$ because $\sqrt{2}$ is not a rational number.": reescrita como "Yet the sequence fails to converge within $\mathbb{Q}$."

### Página 2: Expectation (list, atendida)

Fatos declarados:

1. The variance is the expectation of the squared deviation from the mean.
2. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
3. Independent variables have zero covariance, but zero covariance does not imply independence.
4. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.

> The variance is the expectation of the squared deviation from the mean. In formal notation, the variance of a random variable $X$ is written as $\text{Var}(X) = E[(X - E[X])^2]$. This expression measures how far $X$ spreads from its mean $E[X]$ by squaring each deviation before taking the expectation. When $X$ is transformed linearly by constants $a$ and $b$, its variance scales in a specific way. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Expectation also interacts with convex functions through a fundamental inequality. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, evaluating a convex function $g$ at the expectation of $X$ never exceeds the expectation of $g(X)$. This relation compares the function of an average with the average of the function. When considering two random variables together, covariance and independence are related, though not equivalent. Independent variables have zero covariance, but zero covariance does not imply independence. Thus, while independence guarantees that the covariance is zero, observing zero covariance alone is not enough to conclude that the variables are independent.
>
> - The variance of $X$ is the expectation of its squared deviation from the mean, $\text{Var}(X) = E[(X - E[X])^2]$.
> - For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, meaning that adding a constant $b$ leaves the variance unchanged.
> - By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
> - Independent variables have zero covariance, but zero covariance does not imply independence.
>
> Together, these properties describe how variance behaves under linear transformations, how expectation relates to convex functions, and how independence relates to covariance.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The variance is the expectation of the squared deviation from the mean.
2. [fact:1] In formal notation, the variance of a random variable $X$ is written as $\text{Var}(X) = E[(X - E[X])^2]$.
3. [fact:1] This expression measures how far $X$ spreads from its mean $E[X]$ by squaring each deviation before taking th…
4. [fact:4] When $X$ is transformed linearly by constants $a$ and $b$, its variance scales in a specific way.
5. [fact:4] For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the…
6. [fact:2] Expectation also interacts with convex functions through a fundamental inequality.
7. [fact:2] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
8. [fact:2] In other words, evaluating a convex function $g$ at the expectation of $X$ never exceeds the expectation of $…
9. [fact:2] This relation compares the function of an average with the average of the function.
10. [fact:3] When considering two random variables together, covariance and independence are related, though not equivalen…
11. [fact:3] Independent variables have zero covariance, but zero covariance does not imply independence.
12. [fact:3] Thus, while independence guarantees that the covariance is zero, observing zero covariance alone is not enoug…
13. [fact:1] - The variance of $X$ is the expectation of its squared deviation from the mean, $\text{Var}(X) = E[(X - E[X]…
14. [fact:4] - For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, meaning that adding a constant $b$ lea…
15. [fact:2] - By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
16. [fact:3] - Independent variables have zero covariance, but zero covariance does not imply independence.
17. [fact:2,3,4] Together, these properties describe how variance behaves under linear transformations, how expectation relate…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6) → reparo 1 (6 removida) → checagem PASS.
- reparo 1, frase 6 "Multiplying $X$ by $a$ multiplies the squared deviation from the mean by $a^2$, whereas shifting $X$ by $b$ s…": removida

### Página 3: Gas laws (derivation, atendida)

Fatos declarados:

1. The ideal gas law relates pressure, volume, amount of substance and temperature through PV = nRT.
2. Real gases deviate from ideal behaviour at high pressure and low temperature.
3. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.

> The ideal gas law relates pressure, volume, amount of substance, and temperature through a single equation. In standard notation, this relationship is written as $PV = nRT$.
>
> $$
> PV = nRT
> $$
>
> In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance, and $T$ denotes temperature. Rearranging the equation shows how these four quantities depend on one another. For instance, solving for pressure gives $P = \frac{nRT}{V}$, which expresses pressure directly in terms of amount of substance, temperature, and volume. Similarly, solving for volume yields $V = \frac{nRT}{P}$. These equivalent forms all express the same underlying relationship among the variables of an ideal gas. While the ideal gas law provides a foundational description, real gases do not always follow it exactly. Specifically, real gases deviate from ideal behaviour at high pressure and low temperature. Under these conditions, the simple relation $PV = nRT$ no longer holds with complete accuracy. At high pressure and low temperature, the behaviour of a real gas departs from what the ideal gas equation predicts. Recognizing these limits is essential when applying the ideal gas equation to real systems. Another important relationship governing gases concerns how rapidly a gas effuses. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. If $r$ represents the rate of effusion and $M$ represents the molar mass, this proportionality can be written as $r \propto \frac{1}{\sqrt{M}}$.
>
> $$
> r \propto \frac{1}{\sqrt{M}}
> $$
>
> Because the rate is inversely proportional to $\sqrt{M}$, a gas with a larger molar mass has a smaller rate of effusion. Conversely, a gas with a smaller molar mass has a larger rate of effusion. Taken together, the ideal gas law, the conditions under which real gases deviate from it, and Graham's law form a connected set of principles describing gas behaviour.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The ideal gas law relates pressure, volume, amount of substance, and temperature through a single equation.
2. [fact:1] In standard notation, this relationship is written as $PV = nRT$.
3. [fact:1] $$ PV = nRT $$
4. [fact:1] In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance, and $T$ de…
5. [fact:1] Rearranging the equation shows how these four quantities depend on one another.
6. [fact:1] For instance, solving for pressure gives $P = \frac{nRT}{V}$, which expresses pressure directly in terms of a…
7. [fact:1] Similarly, solving for volume yields $V = \frac{nRT}{P}$.
8. [fact:1] These equivalent forms all express the same underlying relationship among the variables of an ideal gas.
9. [fact:2] While the ideal gas law provides a foundational description, real gases do not always follow it exactly.
10. [fact:2] Specifically, real gases deviate from ideal behaviour at high pressure and low temperature.
11. [fact:2] Under these conditions, the simple relation $PV = nRT$ no longer holds with complete accuracy.
12. [fact:2] At high pressure and low temperature, the behaviour of a real gas departs from what the ideal gas equation pr…
13. [link] Recognizing these limits is essential when applying the ideal gas equation to real systems.
14. [link] Another important relationship governing gases concerns how rapidly a gas effuses.
15. [fact:3] By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
16. [fact:3] If $r$ represents the rate of effusion and $M$ represents the molar mass, this proportionality can be written…
17. [fact:3] $$ r \propto \frac{1}{\sqrt{M}} $$
18. [fact:3] Because the rate is inversely proportional to $\sqrt{M}$, a gas with a larger molar mass has a smaller rate o…
19. [fact:3] Conversely, a gas with a smaller molar mass has a larger rate of effusion.
20. [link] Taken together, the ideal gas law, the conditions under which real gases deviate from it, and Graham's law fo…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 4, 12) → reparo 1 (4 reescrita, 12 reescrita) → checagem FAIL (frases new: 13) → reparo 2 (13 removida) → checagem PASS.
- reparo 1, frase 4 "In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance, $T$ denote…": reescrita como "In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance, and $T$ de…"
- reparo 1, frase 12 "As pressure increases or temperature decreases, the behaviour of a real gas departs from what the ideal gas e…": reescrita como "At high pressure and low temperature, the behaviour of a real gas departs from what the ideal gas equation pr…"
- reparo 2, frase 13 "Consequently, the ideal gas law serves as an accurate description only when conditions are away from high pre…": removida

### Página 4: Limiting reagent (list, atendida)

Fatos declarados:

1. The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
2. The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
3. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.
4. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.

> When analyzing a chemical reaction, determining which reactant controls the outcome is essential. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. If $n_i$ denotes the number of moles of reagent $i$ and $\nu_i$ denotes its stoichiometric coefficient, you compute the ratio $n_i / \nu_i$ for each reagent. Comparing these ratios reveals which reagent is the limiting reagent. The theoretical yield is computed from the limiting reagent, never from the reagent in excess. Using the reagent in excess to calculate the theoretical yield would be incorrect, because only the limiting reagent determines the theoretical yield. When reagents are provided as solutions, you first need the amount of each solute before comparing stoichiometric ratios. The amount of a solute in solution is the product of its molar concentration and the volume of the solution. In symbols, the amount of solute $n$ is given by $n = C \cdot V$, where $C$ is the molar concentration and $V$ is the volume of the solution. Multiplying the molar concentration by the volume of the solution gives the number of moles of solute available for the reaction. You can then divide this amount $n$ by the stoichiometric coefficient $\nu$ to identify the limiting reagent. The key points for these calculations can be summarized as follows:
>
> - To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient, $n_i / \nu_i$.
> - The amount of a solute in solution is the product of its molar concentration and the volume of the solution, $n = C \cdot V$.
> - The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
> - In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.
>
> Alongside the amount of products, a reaction in a closed system also accounts for any reagent that remains unreacted. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. If $m_{\text{products}}$ is the mass of the products formed, $m_{\text{leftover}}$ is the mass of the leftover reagent, and $m_{\text{initial}}$ is the total mass of the initial reagents, then $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. Because mass is conserved in a closed system, the sum of the product mass and the leftover reagent mass must match the total initial mass of the reagents. Together, these relationships connect the initial amounts of reagents, the identification of the limiting reagent, the theoretical yield, and the conservation of mass.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] When analyzing a chemical reaction, determining which reactant controls the outcome is essential.
2. [fact:4] To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
3. [fact:4] If $n_i$ denotes the number of moles of reagent $i$ and $\nu_i$ denotes its stoichiometric coefficient, you c…
4. [fact:4] Comparing these ratios reveals which reagent is the limiting reagent.
5. [fact:1] The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
6. [fact:1] Using the reagent in excess to calculate the theoretical yield would be incorrect, because only the limiting …
7. [fact:2,4] When reagents are provided as solutions, you first need the amount of each solute before comparing stoichiome…
8. [fact:2] The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
9. [fact:2] In symbols, the amount of solute $n$ is given by $n = C \cdot V$, where $C$ is the molar concentration and $V…
10. [fact:2] Multiplying the molar concentration by the volume of the solution gives the number of moles of solute availab…
11. [fact:2,4] You can then divide this amount $n$ by the stoichiometric coefficient $\nu$ to identify the limiting reagent.
12. [link] The key points for these calculations can be summarized as follows:
13. [fact:4] - To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient, $n_i …
14. [fact:2] - The amount of a solute in solution is the product of its molar concentration and the volume of the solution…
15. [fact:1] - The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
16. [fact:3] - In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reag…
17. [fact:3] Alongside the amount of products, a reaction in a closed system also accounts for any reagent that remains un…
18. [fact:3] In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagen…
19. [fact:3] If $m_{\text{products}}$ is the mass of the products formed, $m_{\text{leftover}}$ is the mass of the leftove…
20. [fact:3] Because mass is conserved in a closed system, the sum of the product mass and the leftover reagent mass must …
21. [link] Together, these relationships connect the initial amounts of reagents, the identification of the limiting rea…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 5) → reparo 1 (5 removida) → checagem PASS.
- reparo 1, frase 5 "Once the limiting reagent is identified, the remaining calculations follow directly from it.": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: For every \(\epsilon>0\), there exists an index \(N\) such that \(|f_n(x)-f_m(x)|<\epsilon\) for every \(x\) in the set whenever \(n,m>N\). This condition holds if and only if the sequence converges uniformly on the set.
- **ACCEPT** (factual, páginas [1]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The text gives the decimal approximations of √2 as an example.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: A sequence \((a_n)\) is Cauchy if, for every \(\epsilon>0\), there is an index \(N\) such that \(|a_n-a_m|<\epsilon\) whenever \(n,m>N\).
- **ACCEPT** (factual, páginas [1]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in \(\mathbb{R}\) converges in \(\mathbb{R}\), and this property is equivalent to the completeness of \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: The variance of \(X\) is the expectation of its squared deviation from the mean: \(\mathrm{Var}(X)=E[(X-E[X])^2]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: \(g(E[X]) \le E[g(X)]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: For constants \(a\) and \(b\), \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\). Adding a constant \(b\) leaves the variance unchanged.
- **ACCEPT** (factual, páginas [3]). Pergunta: What equation does the ideal gas law use to connect pressure, volume, amount of substance, and temperature? Resposta do filtro: \(PV = nRT\)
- **ACCEPT** (factual, páginas [3]). Pergunta: At what pressures and temperatures do real gases stop behaving ideally? Resposta do filtro: At high pressure and low temperature.
- **ACCEPT** (factual, páginas [3]). Pergunta: According to Graham's law, how is a gas's rate of effusion related to its molar mass? Resposta do filtro: A gas’s rate of effusion is inversely proportional to the square root of its molar mass.
- **ACCEPT** (factual, páginas [4]). Pergunta: Should you use the limiting reagent or the reagent in excess when calculating the theoretical yield? Resposta do filtro: Use the limiting reagent.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you calculate the amount of solute in a solution using its molar concentration and volume? Resposta do filtro: Multiply the molar concentration by the solution’s volume: \(n = C \cdot V\).
- **ACCEPT** (factual, páginas [4]). Pergunta: In a closed system, what is the relationship between the total mass of the starting reagents and the combined mass of the products and any remaining reagent? Resposta do filtro: The total mass of the starting reagents equals the combined mass of the products and any remaining reagent.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you determine the limiting reagent? Resposta do filtro: Divide the moles of each reagent by its stoichiometric coefficient, then compare the ratios.
- **ACCEPT** (multi_hop, páginas [1, 2]). Pergunta: What does the Cauchy criterion for uniform convergence say about when a sequence of functions converges uniformly on a set, and how is the variance defined in terms of expectation? Resposta do filtro: A sequence of functions converges uniformly on a set if and only if, for every \(\epsilon>0\), there is an index \(N\) such that \(|f_n(x)-f_m(x)|<\epsilon\) for every \(x\) in the set whenever \(n,m>N\). The variance is \(\mathrm{Var}(X)=E[(X-E[X])^2]\).
- **ACCEPT** (multi_hop, páginas [2, 3]). Pergunta: What is the definition of variance in terms of expectation, and how does the ideal gas law relate pressure, volume, amount of substance, and temperature? Resposta do filtro: The variance of \(X\) is the expectation of its squared deviation from its mean: \(\mathrm{Var}(X)=E[(X-E[X])^2]\). The ideal gas law relates pressure, volume, amount of substance, and temperature as \(PV=nRT\).
- **ACCEPT** (multi_hop, páginas [3, 4]). Pergunta: How does the ideal gas law connect pressure, volume, amount of substance, and temperature, and which reagent is used to calculate the theoretical yield? Resposta do filtro: The ideal gas law connects them as \(PV=nRT\). The theoretical yield is calculated from the limiting reagent.

## synth_en_mixed_20260915_009 (shallow)

### Página 1: Expectation (derivation, atendida)

Fatos declarados:

1. By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].
2. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
3. The variance is the expectation of the squared deviation from the mean.

> By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X | Y]]$.
>
> $$
> E[X] = E[E[X | Y]]
> $$
>
> In other words, taking the expectation of the conditional expectation of $X$ given $Y$ recovers the expectation of $X$ itself. This relationship expresses $E[X]$ by first conditioning on $Y$ and then taking the expectation over $Y$. To examine how two variables vary together around their expectations, we turn to covariance. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Using $E[X]$ and $E[Y]$ for the means of $X$ and $Y$, the deviation of $X$ from its mean is $X - E[X]$, and the deviation of $Y$ from its mean is $Y - E[Y]$. Multiplying these two deviations together and taking the expectation gives the formula for the covariance of $X$ and $Y$.
>
> $$
> \operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]
> $$
>
> Thus, the covariance of $X$ and $Y$ measures the expected product of their respective deviations from their means. A closely related quantity arises when we consider the deviation of a single variable from its mean. The variance is the expectation of the squared deviation from the mean. For a variable $X$ with mean $E[X]$, the deviation from its mean is $X - E[X]$, and squaring this deviation yields $(X - E[X])^2$. Taking the expectation of this squared deviation gives the variance of $X$.
>
> $$
> \operatorname{Var}(X) = E[(X - E[X])^2]
> $$
>
> Notice that setting $Y = X$ in the product $(X - E[X])(Y - E[Y])$ produces $(X - E[X])(X - E[X])$, which equals $(X - E[X])^2$. Therefore, taking the expectation of that product gives $E[(X - E[X])^2]$, showing that the variance of $X$ is the covariance of $X$ with itself.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of …
2. [fact:1] $$ E[X] = E[E[X | Y]] $$
3. [fact:1] In other words, taking the expectation of the conditional expectation of $X$ given $Y$ recovers the expectati…
4. [fact:1] This relationship expresses $E[X]$ by first conditioning on $Y$ and then taking the expectation over $Y$.
5. [fact:2] To examine how two variables vary together around their expectations, we turn to covariance.
6. [fact:2] The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean.
7. [fact:2] Using $E[X]$ and $E[Y]$ for the means of $X$ and $Y$, the deviation of $X$ from its mean is $X - E[X]$, and t…
8. [fact:2] Multiplying these two deviations together and taking the expectation gives the formula for the covariance of …
9. [fact:2] $$ \operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])] $$
10. [fact:2] Thus, the covariance of $X$ and $Y$ measures the expected product of their respective deviations from their m…
11. [link] A closely related quantity arises when we consider the deviation of a single variable from its mean.
12. [fact:3] The variance is the expectation of the squared deviation from the mean.
13. [fact:3] For a variable $X$ with mean $E[X]$, the deviation from its mean is $X - E[X]$, and squaring this deviation y…
14. [fact:3] Taking the expectation of this squared deviation gives the variance of $X$.
15. [fact:3] $$ \operatorname{Var}(X) = E[(X - E[X])^2] $$
16. [fact:2] Notice that setting $Y = X$ in the product $(X - E[X])(Y - E[Y])$ produces $(X - E[X])(X - E[X])$, which equa…
17. [fact:2,3] Therefore, taking the expectation of that product gives $E[(X - E[X])^2]$, showing that the variance of $X$ i…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Expectation (list, atendida)

Fatos declarados:

1. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
2. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
3. Independent variables have zero covariance, but zero covariance does not imply independence.

> Expectation interacts with functions and algebraic transformations in structured ways. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, applying a convex function to the expectation of $X$ yields a value that is at most the expectation of $g(X)$. This inequality relates the value of $g$ at the expectation $E[X]$ to the expected value of the transformed variable $g(X)$.
>
> - For every convex function $g$, Jensen's inequality gives $g(E[X]) \le E[g(X)]$.
> - For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance.
> - Independent variables have zero covariance, but zero covariance does not imply independence.
>
> Turning to how variance behaves under linear changes, consider scaling a variable $X$ by a constant $a$ and shifting it by a constant $b$. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Specifically, if $a = 1$, then $\text{Var}(X + b) = 1^2 \text{Var}(X) = \text{Var}(X)$, which shows directly that adding $b$ leaves the variance unchanged. Meanwhile, multiplying $X$ by $a$ scales the variance by $a^2$. Finally, covariance and independence are related, though they are not equivalent. Independent variables have zero covariance, but zero covariance does not imply independence. Thus, if two variables are independent, their covariance is zero. However, knowing that two variables have zero covariance is not enough to conclude that they are independent.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Expectation interacts with functions and algebraic transformations in structured ways.
2. [fact:1] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
3. [fact:1] In other words, applying a convex function to the expectation of $X$ yields a value that is at most the expec…
4. [fact:1] This inequality relates the value of $g$ at the expectation $E[X]$ to the expected value of the transformed v…
5. [fact:1] - For every convex function $g$, Jensen's inequality gives $g(E[X]) \le E[g(X)]$.
6. [fact:2] - For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change t…
7. [fact:3] - Independent variables have zero covariance, but zero covariance does not imply independence.
8. [link] Turning to how variance behaves under linear changes, consider scaling a variable $X$ by a constant $a$ and s…
9. [fact:2] For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the…
10. [fact:2] Specifically, if $a = 1$, then $\text{Var}(X + b) = 1^2 \text{Var}(X) = \text{Var}(X)$, which shows directly …
11. [fact:2] Meanwhile, multiplying $X$ by $a$ scales the variance by $a^2$.
12. [fact:3] Finally, covariance and independence are related, though they are not equivalent.
13. [fact:3] Independent variables have zero covariance, but zero covariance does not imply independence.
14. [fact:3] Thus, if two variables are independent, their covariance is zero.
15. [fact:3] However, knowing that two variables have zero covariance is not enough to conclude that they are independent.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Expectation (prose, atendida)

Fatos declarados:

1. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
2. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
3. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.

> The variance of a sum of two random variables is given by $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$. In other words, the variance of $X + Y$ equals the sum of the individual variances $\mathrm{Var}(X)$ and $\mathrm{Var}(Y)$ together with twice the covariance $\mathrm{Cov}(X, Y)$. This identity expresses how the variance of the sum depends on the individual variances and the covariance between $X$ and $Y$. Notice that $\mathrm{Var}(X + Y)$ is not simply $\mathrm{Var}(X) + \mathrm{Var}(Y)$ in general, because the term $2\mathrm{Cov}(X, Y)$ must also be included. Thus, $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$, and $\mathrm{Cov}(X, Y)$ determine $\mathrm{Var}(X + Y)$ through this formula. Closely related to covariance is the correlation coefficient, which is the covariance divided by the product of the standard deviations. Using $\mathrm{Cov}(X, Y)$ for the covariance and $\sigma_X$ and $\sigma_Y$ for the standard deviations of $X$ and $Y$, the correlation coefficient is $\rho = \frac{\mathrm{Cov}(X, Y)}{\sigma_X \sigma_Y}$. A key property of this ratio is that it always lies between $-1$ and $1$, meaning $-1 \le \rho \le 1$. In other words, dividing the covariance by the product of the standard deviations produces a value bounded below by $-1$ and above by $1$. This boundedness holds for the correlation coefficient whenever it is formed from the covariance and the standard deviations. Turning to a single continuous random variable, its expectation is the integral over the whole real line of $x$ times the probability density. If $f(x)$ denotes the probability density of the continuous random variable $X$, then its expectation is written as $E[X] = \int_{-\infty}^{\infty} x f(x)\,dx$. Here the integration runs over the entire real line, from $-\infty$ to $\infty$, and the integrand is the product of $x$ and the probability density $f(x)$. Stated once more, to obtain the expectation of a continuous random variable, one multiplies $x$ by the probability density and integrates over all real values. Together, these three results describe the variance of a sum, the correlation coefficient, and the expectation of a continuous random variable.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The variance of a sum of two random variables is given by $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Va…
2. [fact:1] In other words, the variance of $X + Y$ equals the sum of the individual variances $\mathrm{Var}(X)$ and $\ma…
3. [fact:1] This identity expresses how the variance of the sum depends on the individual variances and the covariance be…
4. [fact:1] Notice that $\mathrm{Var}(X + Y)$ is not simply $\mathrm{Var}(X) + \mathrm{Var}(Y)$ in general, because the t…
5. [fact:1] Thus, $\mathrm{Var}(X)$, $\mathrm{Var}(Y)$, and $\mathrm{Cov}(X, Y)$ determine $\mathrm{Var}(X + Y)$ through …
6. [fact:2] Closely related to covariance is the correlation coefficient, which is the covariance divided by the product …
7. [fact:2] Using $\mathrm{Cov}(X, Y)$ for the covariance and $\sigma_X$ and $\sigma_Y$ for the standard deviations of $X…
8. [fact:2] A key property of this ratio is that it always lies between $-1$ and $1$, meaning $-1 \le \rho \le 1$.
9. [fact:2] In other words, dividing the covariance by the product of the standard deviations produces a value bounded be…
10. [fact:2] This boundedness holds for the correlation coefficient whenever it is formed from the covariance and the stan…
11. [fact:3] Turning to a single continuous random variable, its expectation is the integral over the whole real line of $…
12. [fact:3] If $f(x)$ denotes the probability density of the continuous random variable $X$, then its expectation is writ…
13. [fact:3] Here the integration runs over the entire real line, from $-\infty$ to $\infty$, and the integrand is the pro…
14. [fact:3] Stated once more, to obtain the expectation of a continuous random variable, one multiplies $x$ by the probab…
15. [link] Together, these three results describe the variance of a sum, the correlation coefficient, and the expectatio…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Expectation (prose, atendida)

Fatos declarados:

1. By Chebyshev's inequality, the probability that X deviates from its mean by at least t, for positive t, is at most Var(X) divided by t².
2. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
3. Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.

> The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In other words, each possible value of the discrete random variable is multiplied by the probability that the variable takes that value, and these products are summed together. For a discrete random variable $X$ taking values $x$ with probabilities $P(X = x)$, its expectation $E[X]$ is given by $\sum_{x} x P(X = x)$. This weighted sum combines all values of $X$ according to their respective probabilities. Having established how the expectation of a single discrete random variable is formed, we can next examine how expectation behaves when variables are scaled and combined. Expectation is linear, meaning that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. This property states that the expectation of a linear combination of two random variables $X$ and $Y$ equals the same linear combination of their individual expectations. Specifically, multiplying $X$ by a constant $a$ and $Y$ by a constant $b$ before taking the expectation of their sum produces the same result as multiplying $E[X]$ by $a$, multiplying $E[Y]$ by $b$, and adding the two resulting terms. Because $a$ and $b$ can be any constants, this linearity relation holds regardless of the specific constant values chosen. While expectation describes this weighted average and its linear combinations, we can also bound how far a random variable deviates from its mean. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\operatorname{Var}(X)$ divided by $t^2$. In formal notation, for any $t > 0$, this inequality states that $P(|X - E[X]| \ge t) \le \operatorname{Var}(X) / t^2$. Here, the deviation of $X$ from its mean is measured by the absolute difference $|X - E[X]|$, and the probability that this difference is at least $t$ cannot exceed the ratio $\operatorname{Var}(X) / t^2$. Equivalently, the bound $\operatorname{Var}(X) / t^2$ places an upper limit on how likely it is for $X$ to lie at a distance of $t$ or more from its mean when $t$ is positive.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. [fact:2] In other words, each possible value of the discrete random variable is multiplied by the probability that the…
3. [fact:2] For a discrete random variable $X$ taking values $x$ with probabilities $P(X = x)$, its expectation $E[X]$ is…
4. [fact:2] This weighted sum combines all values of $X$ according to their respective probabilities.
5. [link] Having established how the expectation of a single discrete random variable is formed, we can next examine ho…
6. [fact:3] Expectation is linear, meaning that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
7. [fact:3] This property states that the expectation of a linear combination of two random variables $X$ and $Y$ equals …
8. [fact:3] Specifically, multiplying $X$ by a constant $a$ and $Y$ by a constant $b$ before taking the expectation of th…
9. [fact:3] Because $a$ and $b$ can be any constants, this linearity relation holds regardless of the specific constant v…
10. [link] While expectation describes this weighted average and its linear combinations, we can also bound how far a ra…
11. [fact:1] By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$,…
12. [fact:1] In formal notation, for any $t > 0$, this inequality states that $P(|X - E[X]| \ge t) \le \operatorname{Var}(…
13. [fact:1] Here, the deviation of $X$ from its mean is measured by the absolute difference $|X - E[X]|$, and the probabi…
14. [fact:1] Equivalently, the bound $\operatorname{Var}(X) / t^2$ places an upper limit on how likely it is for $X$ to li…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What does the law of total expectation state about the relationship between the expectation of X and the conditional expectation of X given Y? Resposta do filtro: The expectation of \(X\) equals the expectation of the conditional expectation of \(X\) given \(Y\): \(E[X] = E[E[X \mid Y]]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: \(\operatorname{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: The variance of \(X\) is \(E[(X - E[X])^2]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: g(E[X]) ≤ E[g(X)]
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\). Adding a constant does not change the variance.
- **ACCEPT** (factual, páginas [2]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: \(\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)\)
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is \(\rho=\frac{\mathrm{Cov}(X,Y)}{\sigma_X\sigma_Y}\), and it ranges from \(-1\) to \(1\), inclusive.
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: \(E[X] = \int_{-\infty}^{\infty} x f(x)\,dx\), where \(f(x)\) is the probability density of \(X\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What bound does Chebyshev's inequality give on the probability that X is at least a positive distance t away from its mean? Resposta do filtro: \(P(|X - E[X]| \ge t) \le \operatorname{Var}(X)/t^2\), for \(t>0\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: The expectation is the sum of each possible value multiplied by its probability: \(E[X] = \sum_x xP(X=x)\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the linearity property of expectation? Resposta do filtro: \(E[aX + bY] = aE[X] + bE[Y]\) for any constants \(a\) and \(b\).

## synth_en_mixed_20260915_010 (dense)

### Página 1: Expectation (list, atendida)

Fatos declarados:

1. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
2. By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].
3. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
4. Independent variables have zero covariance, but zero covariance does not imply independence.

> In this section, we examine four fundamental relationships involving expectation, variance, covariance, and correlation. These results describe how random variables relate to one another and how their expectations and variances behave together. By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X \mid Y]]$. In other words, taking the expected value of the conditional expectation $E[X \mid Y]$ recovers the overall expectation $E[X]$. This identity connects the unconditional expectation of $X$ directly to its conditional expectation given another variable $Y$. When considering the sum of two random variables $X$ and $Y$, the variance of the sum is given by $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. This formula shows that the variance of $X + Y$ equals the sum of the individual variances $\text{Var}(X)$ and $\text{Var}(Y)$ plus twice the covariance $\text{Cov}(X, Y)$.
>
> - By the law of total expectation, $E[X] = E[E[X \mid Y]]$.
> - The variance of a sum satisfies $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
> - Independent variables have zero covariance, $\text{Cov}(X, Y) = 0$, although zero covariance does not imply independence.
> - The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$.
>
> Independent variables always have zero covariance, meaning that $\text{Cov}(X, Y) = 0$ whenever $X$ and $Y$ are independent. However, the converse does not hold, because zero covariance does not imply independence. From the variance of a sum formula, when $\text{Cov}(X, Y) = 0$, the expression $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$ reduces to $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$. Even when this happens, the variables need not be independent. Finally, the correlation coefficient is defined by dividing the covariance by the product of the standard deviations. The correlation coefficient always lies between $-1$ and $1$. Together, these four properties summarize key connections between expectation, variance, covariance, and correlation.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] In this section, we examine four fundamental relationships involving expectation, variance, covariance, and c…
2. [link] These results describe how random variables relate to one another and how their expectations and variances be…
3. [fact:2] By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of …
4. [fact:2] In other words, taking the expected value of the conditional expectation $E[X \mid Y]$ recovers the overall e…
5. [fact:2] This identity connects the unconditional expectation of $X$ directly to its conditional expectation given ano…
6. [fact:3] When considering the sum of two random variables $X$ and $Y$, the variance of the sum is given by $\text{Var}…
7. [fact:3] This formula shows that the variance of $X + Y$ equals the sum of the individual variances $\text{Var}(X)$ an…
8. [fact:2] - By the law of total expectation, $E[X] = E[E[X \mid Y]]$.
9. [fact:3] - The variance of a sum satisfies $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
10. [fact:4] - Independent variables have zero covariance, $\text{Cov}(X, Y) = 0$, although zero covariance does not imply…
11. [fact:1] - The correlation coefficient is the covariance divided by the product of the standard deviations, and it alw…
12. [fact:4] Independent variables always have zero covariance, meaning that $\text{Cov}(X, Y) = 0$ whenever $X$ and $Y$ a…
13. [fact:4] However, the converse does not hold, because zero covariance does not imply independence.
14. [fact:3] From the variance of a sum formula, when $\text{Cov}(X, Y) = 0$, the expression $\text{Var}(X + Y) = \text{Va…
15. [fact:4] Even when this happens, the variables need not be independent.
16. [fact:1] Finally, the correlation coefficient is defined by dividing the covariance by the product of the standard dev…
17. [fact:1] The correlation coefficient always lies between $-1$ and $1$.
18. [link] Together, these four properties summarize key connections between expectation, variance, covariance, and corr…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 8) → reparo 1 (8 removida) → checagem FAIL (frases new: 17) → reparo 2 (17 reescrita) → checagem PASS.
- reparo 1, frase 8 "Thus, the covariance term accounts for how the two variables vary together when forming the variance of their…": removida
- reparo 2, frase 17 "Unlike covariance, the correlation coefficient always lies between $-1$ and $1$.": reescrita como "The correlation coefficient always lies between $-1$ and $1$."

### Página 2: Limiting reagent (list, atendida)

Fatos declarados:

1. The limiting reagent is the one consumed first and it sets the maximum amount of product.
2. The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
3. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.

> In a chemical process, the limiting reagent is the one consumed first, and it sets the maximum amount of product. Once this reagent is completely used up, no additional product can be formed. Therefore, the limiting reagent determines the upper bound on how much product the reaction can generate.
>
> - The limiting reagent is the one consumed first and sets the maximum amount of product.
> - The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
> - To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
>
> Because the limiting reagent sets the maximum amount of product, the theoretical yield is computed from the limiting reagent, never from the reagent in excess. Using the reagent in excess would not give the correct theoretical yield, since that reagent is not the one consumed first. Only the limiting reagent governs the calculation of the theoretical yield. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. If $n_i$ denotes the moles of reagent $i$ and $\nu_i$ denotes its stoichiometric coefficient, this comparison uses the ratio $n_i / \nu_i$ for each reagent. Thus, the ratio $n_i / \nu_i$ is used to identify the limiting reagent. This ratio provides the direct basis for finding which reagent is consumed first and for computing the theoretical yield from it.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] In a chemical process, the limiting reagent is the one consumed first, and it sets the maximum amount of prod…
2. [fact:1] Once this reagent is completely used up, no additional product can be formed.
3. [fact:1] Therefore, the limiting reagent determines the upper bound on how much product the reaction can generate.
4. [fact:1] - The limiting reagent is the one consumed first and sets the maximum amount of product.
5. [fact:2] - The theoretical yield is computed from the limiting reagent, never from the reagent in excess.
6. [fact:3] - To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
7. [fact:1,2] Because the limiting reagent sets the maximum amount of product, the theoretical yield is computed from the l…
8. [fact:1,2] Using the reagent in excess would not give the correct theoretical yield, since that reagent is not the one c…
9. [fact:2] Only the limiting reagent governs the calculation of the theoretical yield.
10. [fact:3] To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
11. [fact:3] If $n_i$ denotes the moles of reagent $i$ and $\nu_i$ denotes its stoichiometric coefficient, this comparison…
12. [fact:3] Thus, the ratio $n_i / \nu_i$ is used to identify the limiting reagent.
13. [fact:1,2,3] This ratio provides the direct basis for finding which reagent is consumed first and for computing the theore…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 12) → reparo 1 (12 reescrita) → checagem PASS.
- reparo 1, frase 12 "The reagent with the smallest value of $n_i / \nu_i$ is the limiting reagent, while any other reagent is in e…": reescrita como "Thus, the ratio $n_i / \nu_i$ is used to identify the limiting reagent."

### Página 3: Cauchy sequences (prose, atendida)

Fatos declarados:

1. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
2. Every Cauchy sequence of real numbers is bounded.
3. The product of two Cauchy sequences of real numbers is a Cauchy sequence.
4. Every convergent sequence in R is Cauchy.

> A sequence $(x_n)$ is Cauchy when, for every $\varepsilon > 0$, there is an index $N$ beyond which any two terms are less than $\varepsilon$ apart. In formal notation, for every $\varepsilon > 0$, there exists an index $N$ such that for all indices $m, n > N$, the distance between the terms satisfies $|x_m - x_n| < \varepsilon$. In other words, no matter how small a positive number $\varepsilon$ is chosen, all terms of the sequence from some point onward lie within $\varepsilon$ of one another. Instead of comparing terms to a fixed target, this condition requires that the terms eventually cluster arbitrarily close to each other. Because the threshold $N$ depends on $\varepsilon$, a smaller choice of $\varepsilon$ may require moving further along the sequence before the distance between any two terms stays below $\varepsilon$. Every Cauchy sequence of real numbers is bounded. That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then its terms cannot grow without bound or escape arbitrarily far in either direction. In symbols, there exists a real number $M > 0$ such that $|x_n| \le M$ for every index $n$. This follows from the Cauchy condition because, once $\varepsilon > 0$ is fixed, all terms beyond the corresponding index $N$ lie within $\varepsilon$ of $x_{N+1}$, while the finitely many terms up to index $N$ can only reach a finite maximum distance. Thus, the entire sequence is confined to a bounded region of $\mathbb{R}$. The product of two Cauchy sequences of real numbers is a Cauchy sequence. Specifically, if $(x_n)$ and $(y_n)$ are both Cauchy sequences in $\mathbb{R}$, then the sequence $(x_n y_n)$ also satisfies the Cauchy condition. To see why this holds from the given facts, note that $(x_n)$ and $(y_n)$ are both bounded, so there is a bound $M > 0$ with $|x_n| \le M$ and $|y_n| \le M$ for all $n$. For any indices $m$ and $n$, the difference $|x_m y_m - x_n y_n|$ can be written as $|x_m (y_m - y_n) + y_n (x_m - x_n)|$, which is at most $M |y_m - y_n| + M |x_m - x_n|$. Since both $|x_m - x_n|$ and $|y_m - y_n|$ can be made arbitrarily small beyond a sufficiently large index, the difference $|x_m y_m - x_n y_n|$ is also less than any given $\varepsilon > 0$ beyond that index. Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a sequence $(x_n)$ of real numbers converges, then for every $\varepsilon > 0$ there is an index beyond which any two terms are less than $\varepsilon$ apart. This connection shows that convergence in $\mathbb{R}$ automatically brings the terms of the sequence arbitrarily close to one another. Consequently, the Cauchy property is a necessary condition for any sequence in $\mathbb{R}$ to converge.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A sequence $(x_n)$ is Cauchy when, for every $\varepsilon > 0$, there is an index $N$ beyond which any two te…
2. [fact:1] In formal notation, for every $\varepsilon > 0$, there exists an index $N$ such that for all indices $m, n > …
3. [fact:1] In other words, no matter how small a positive number $\varepsilon$ is chosen, all terms of the sequence from…
4. [fact:1] Instead of comparing terms to a fixed target, this condition requires that the terms eventually cluster arbit…
5. [fact:1] Because the threshold $N$ depends on $\varepsilon$, a smaller choice of $\varepsilon$ may require moving furt…
6. [fact:2] Every Cauchy sequence of real numbers is bounded.
7. [fact:2] That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then its terms cannot grow without bound or escape …
8. [fact:2] In symbols, there exists a real number $M > 0$ such that $|x_n| \le M$ for every index $n$.
9. [fact:2] This follows from the Cauchy condition because, once $\varepsilon > 0$ is fixed, all terms beyond the corresp…
10. [fact:2] Thus, the entire sequence is confined to a bounded region of $\mathbb{R}$.
11. [fact:3] The product of two Cauchy sequences of real numbers is a Cauchy sequence.
12. [fact:3] Specifically, if $(x_n)$ and $(y_n)$ are both Cauchy sequences in $\mathbb{R}$, then the sequence $(x_n y_n)$…
13. [fact:2,3] To see why this holds from the given facts, note that $(x_n)$ and $(y_n)$ are both bounded, so there is a bou…
14. [fact:3] For any indices $m$ and $n$, the difference $|x_m y_m - x_n y_n|$ can be written as $|x_m (y_m - y_n) + y_n (…
15. [fact:3] Since both $|x_m - x_n|$ and $|y_m - y_n|$ can be made arbitrarily small beyond a sufficiently large index, t…
16. [fact:4] Every convergent sequence in $\mathbb{R}$ is Cauchy.
17. [fact:4] In other words, if a sequence $(x_n)$ of real numbers converges, then for every $\varepsilon > 0$ there is an…
18. [fact:4] This connection shows that convergence in $\mathbb{R}$ automatically brings the terms of the sequence arbitra…
19. [fact:4] Consequently, the Cauchy property is a necessary condition for any sequence in $\mathbb{R}$ to converge.

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 19) → reparo 1 (19 removida) → checagem PASS.
- reparo 1, frase 19 "If $(x_n)$ converges to a limit $L$, then beyond some index all terms are within $\varepsilon / 2$ of $L$, an…": removida

### Página 4: Limiting reagent (list, atendida)

Fatos declarados:

1. The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
2. The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
3. The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents and products, not between their masses.

> Determining how reagents relate in a chemical process begins with expressing each quantity as an amount of substance. The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance. In symbolic form, if $n$ denotes the amount of substance in moles, $m$ denotes the mass of the sample, and $M$ denotes the molar mass of the substance, then $n = m / M$. Equivalently, the mass of the sample equals the product of the amount of substance and the molar mass, written as $m = n \cdot M$. This relation converts a measured mass into the corresponding amount of substance in moles. When a substance is dissolved in a solution rather than weighed as a pure sample, its amount of substance is obtained from the solution's concentration and volume. The amount of a solute in solution is the product of its molar concentration and the volume of the solution. Using $n$ for the amount of solute, $c$ for its molar concentration, and $V$ for the volume of the solution, this relation is written as $n = c \cdot V$. Rearranging this formula shows that the molar concentration is the amount of solute divided by the volume of the solution, $c = n / V$. Both this relation and the mass-based relation yield the amount of substance in moles.
>
> - The amount of substance in a sample, in moles, equals its mass divided by its molar mass, $n = m / M$.
> - The amount of a solute in solution equals the product of its molar concentration and the volume of the solution, $n = c \cdot V$.
> - The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents and products, rather than the ratio between their masses.
>
> Once the amounts of substance are known, they can be compared using the balanced chemical equation. The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents and products, not between their masses. Because the coefficients apply directly to amounts of substance, masses must first be converted into moles using molar mass before comparing reagents and products. Similarly, for solutes in solution, the amount of substance must be found from molar concentration and volume before applying the equation's coefficients. Together, these three relations connect mass, solution concentration and volume, and the coefficients of a balanced chemical equation through the amount of substance.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] Determining how reagents relate in a chemical process begins with expressing each quantity as an amount of su…
2. [fact:1] The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
3. [fact:1] In symbolic form, if $n$ denotes the amount of substance in moles, $m$ denotes the mass of the sample, and $M…
4. [fact:1] Equivalently, the mass of the sample equals the product of the amount of substance and the molar mass, writte…
5. [fact:1] This relation converts a measured mass into the corresponding amount of substance in moles.
6. [fact:2] When a substance is dissolved in a solution rather than weighed as a pure sample, its amount of substance is …
7. [fact:2] The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
8. [fact:2] Using $n$ for the amount of solute, $c$ for its molar concentration, and $V$ for the volume of the solution, …
9. [fact:2] Rearranging this formula shows that the molar concentration is the amount of solute divided by the volume of …
10. [fact:1,2] Both this relation and the mass-based relation yield the amount of substance in moles.
11. [fact:1] - The amount of substance in a sample, in moles, equals its mass divided by its molar mass, $n = m / M$.
12. [fact:2] - The amount of a solute in solution equals the product of its molar concentration and the volume of the solu…
13. [fact:3] - The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagent…
14. [fact:3] Once the amounts of substance are known, they can be compared using the balanced chemical equation.
15. [fact:3] The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents …
16. [fact:1,3] Because the coefficients apply directly to amounts of substance, masses must first be converted into moles us…
17. [fact:2,3] Similarly, for solutes in solution, the amount of substance must be found from molar concentration and volume…
18. [fact:1,2,3] Together, these three relations connect mass, solution concentration and volume, and the coefficients of a ba…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is the covariance divided by the product of the standard deviations, and it ranges from −1 to 1.
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the law of total expectation state about the relationship between the expectation of X and the conditional expectation of X given Y? Resposta do filtro: The expectation of \(X\) equals the expectation of its conditional expectation given \(Y\): \(E[X] = E[E[X \mid Y]]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: \(\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)\)
- **ACCEPT** (factual, páginas [1]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables always have zero covariance. Zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the limiting reagent? Resposta do filtro: The limiting reagent is the one consumed first and sets the maximum amount of product.
- **ACCEPT** (factual, páginas [2]). Pergunta: Should you use the limiting reagent or the reagent in excess when calculating the theoretical yield? Resposta do filtro: Use the limiting reagent.
- **ACCEPT** (factual, páginas [2]). Pergunta: How do you determine the limiting reagent? Resposta do filtro: Divide the moles of each reagent by its stoichiometric coefficient, then compare the ratios.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: For every \(\varepsilon>0\), there exists an index \(N\) such that for all \(m,n>N\), \(|x_m-x_n|<\varepsilon\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [3]). Pergunta: When two Cauchy sequences of real numbers are multiplied, is the resulting sequence also a Cauchy sequence? Resposta do filtro: Yes. The product of two Cauchy sequences of real numbers is a Cauchy sequence.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you find the number of moles in a sample? Resposta do filtro: Divide the sample’s mass by its molar mass: \(n = m/M\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you calculate the amount of solute in a solution using its molar concentration and volume? Resposta do filtro: Multiply the molar concentration by the volume of the solution: \(n = c \cdot V\).
- **ACCEPT** (factual, páginas [4]). Pergunta: Do the coefficients in a balanced chemical equation represent the ratio of masses or the ratio of amounts of substance for the reagents and products? Resposta do filtro: The coefficients represent the ratio of amounts of substance.

## synth_en_mixed_20260915_011 (shallow)

### Página 1: Supremum (prose, atendida)

Fatos declarados:

1. The supremum of a set need not belong to the set; the open interval (0, 1) has supremum 1.
2. A set has at most one supremum.
3. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.

> The supremum of a set need not belong to the set itself. If $S$ is a set with supremum $s$, it is possible that $s \notin S$. The open interval $(0, 1)$ illustrates this property directly, as $(0, 1)$ has supremum $1$. Here, the supremum of $(0, 1)$ is $\sup(0, 1) = 1$, yet $1 \notin (0, 1)$. Thus, a set can have a supremum that lies outside the set. Another fundamental property is that a set has at most one supremum. In other words, if a set $S$ has a supremum, that supremum is unique. There cannot be two distinct values $s_1$ and $s_2$ that both serve as the supremum of the same set $S$. If $s_1$ and $s_2$ are both suprema of $S$, then necessarily $s_1 = s_2$. Consequently, whenever the supremum of a set exists, we may refer to it as the supremum of that set without ambiguity. For instance, $1$ is the unique supremum of the open interval $(0, 1)$. The supremum also plays a central role in the behavior of sequences. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. More specifically, if $(a_n)$ is an increasing sequence that is bounded above, and $S$ is the set of its terms, then $\lim a_n = \sup S$. Because the sequence is increasing and bounded above, it approaches the unique supremum of the set of its terms. As the previous property guarantees that a set has at most one supremum, the limit $\sup S$ is uniquely determined. Together, these properties characterize how the supremum behaves for sets and for increasing sequences that are bounded above.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The supremum of a set need not belong to the set itself.
2. [fact:1] If $S$ is a set with supremum $s$, it is possible that $s \notin S$.
3. [fact:1] The open interval $(0, 1)$ illustrates this property directly, as $(0, 1)$ has supremum $1$.
4. [fact:1] Here, the supremum of $(0, 1)$ is $\sup(0, 1) = 1$, yet $1 \notin (0, 1)$.
5. [fact:1] Thus, a set can have a supremum that lies outside the set.
6. [fact:2] Another fundamental property is that a set has at most one supremum.
7. [fact:2] In other words, if a set $S$ has a supremum, that supremum is unique.
8. [fact:2] There cannot be two distinct values $s_1$ and $s_2$ that both serve as the supremum of the same set $S$.
9. [fact:2] If $s_1$ and $s_2$ are both suprema of $S$, then necessarily $s_1 = s_2$.
10. [fact:2] Consequently, whenever the supremum of a set exists, we may refer to it as the supremum of that set without a…
11. [fact:1,2] For instance, $1$ is the unique supremum of the open interval $(0, 1)$.
12. [link] The supremum also plays a central role in the behavior of sequences.
13. [fact:3] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
14. [fact:3] More specifically, if $(a_n)$ is an increasing sequence that is bounded above, and $S$ is the set of its term…
15. [fact:2,3] Because the sequence is increasing and bounded above, it approaches the unique supremum of the set of its ter…
16. [fact:2,3] As the previous property guarantees that a set has at most one supremum, the limit $\sup S$ is uniquely deter…
17. [link] Together, these properties characterize how the supremum behaves for sets and for increasing sequences that a…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6) → reparo 1 (6 removida) → checagem PASS.
- reparo 1, frase 6 "Because the supremum need not be an element of the set, one must distinguish between the supremum of a set an…": removida

### Página 2: Supremum (list, atendida)

Fatos declarados:

1. The completeness axiom states that every non-empty set bounded above has a supremum in R.
2. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.
3. The supremum of A is the least of the upper bounds of A.

> The supremum of a set $A$ is the least of the upper bounds of $A$. In other words, among all upper bounds of $A$, the supremum is the smallest one. This means that $\sup A$ is itself an upper bound of $A$, and it is less than or equal to every other upper bound of $A$. If $u$ is any upper bound of $A$, then $\sup A \le u$. Thus, the supremum is uniquely characterized as the minimum of the set of all upper bounds of $A$. The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. Whenever a subset of $\mathbb{R}$ has at least one element and is bounded above, the existence of its supremum in $\mathbb{R}$ is guaranteed by this axiom. Without the requirement that the set be non-empty and bounded above, the completeness axiom does not apply. Together, these two facts establish both what the supremum of a set is and when a subset of $\mathbb{R}$ is guaranteed to have one.
>
> - The supremum of $A$ is the least of the upper bounds of $A$.
> - The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$.
> - For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$.
>
> For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we write $-A = \{-a : a \in A\}$ for the set of negatives of the elements of $A$, this relationship is expressed as $\inf A = -\sup(-A)$. Since $A$ is non-empty, the set $-A$ is also non-empty. Because $A$ is bounded below, the set $-A$ is bounded above. By the completeness axiom, $-A$ therefore has a supremum in $\mathbb{R}$. Consequently, $-\sup(-A)$ is well-defined in $\mathbb{R}$, giving the infimum of $A$ directly from the supremum of $-A$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] The supremum of a set $A$ is the least of the upper bounds of $A$.
2. [fact:3] In other words, among all upper bounds of $A$, the supremum is the smallest one.
3. [fact:3] This means that $\sup A$ is itself an upper bound of $A$, and it is less than or equal to every other upper b…
4. [fact:3] If $u$ is any upper bound of $A$, then $\sup A \le u$.
5. [fact:3] Thus, the supremum is uniquely characterized as the minimum of the set of all upper bounds of $A$.
6. [fact:1] The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$.
7. [fact:1] Whenever a subset of $\mathbb{R}$ has at least one element and is bounded above, the existence of its supremu…
8. [fact:1] Without the requirement that the set be non-empty and bounded above, the completeness axiom does not apply.
9. [fact:1,3] Together, these two facts establish both what the supremum of a set is and when a subset of $\mathbb{R}$ is g…
10. [fact:3] - The supremum of $A$ is the least of the upper bounds of $A$.
11. [fact:1] - The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$.
12. [fact:2] - For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by th…
13. [fact:2] For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the …
14. [fact:2] If we write $-A = \{-a : a \in A\}$ for the set of negatives of the elements of $A$, this relationship is exp…
15. [fact:2] Since $A$ is non-empty, the set $-A$ is also non-empty.
16. [fact:2] Because $A$ is bounded below, the set $-A$ is bounded above.
17. [fact:1] By the completeness axiom, $-A$ therefore has a supremum in $\mathbb{R}$.
18. [fact:1,2] Consequently, $-\sup(-A)$ is well-defined in $\mathbb{R}$, giving the infimum of $A$ directly from the suprem…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Supremum (prose, atendida)

Fatos declarados:

1. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.
2. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in R.
3. If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.

> For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. In formal notation, if $A$ and $B$ are non-empty subsets of $\mathbb{R}$ that are bounded above, and we denote their set of sums by $A + B = \{a + b : a \in A, b \in B\}$, then $\sup(A + B) = \sup A + \sup B$. Equivalently, taking the supremum distributes over the addition of two non-empty sets that are each bounded above. The least upper bound of all pairwise sums formed from an element of $A$ and an element of $B$ therefore coincides with the sum of the individual least upper bounds $\sup A$ and $\sup B$. This additive behavior is a fundamental property of the supremum when combining bounded sets. Another key result concerning upper bounds is the Archimedean property. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in $\mathbb{R}$. Stated in terms of the set $\mathbb{N}$ of natural numbers, there is no real number that serves as an upper bound for $\mathbb{N}$. In other words, $\mathbb{N}$ has no upper bound in the real numbers $\mathbb{R}$, and this fact follows directly from the completeness axiom. Because $\mathbb{N}$ is not bounded above in $\mathbb{R}$, the completeness axiom guarantees this unboundedness of the natural numbers within the real line. When comparing two sets by inclusion, the supremum respects the subset relation. If $A$ is non-empty, contained in $B$ and $B$ is bounded above, then the supremum of $A$ is less than or equal to the supremum of $B$. In symbols, if $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, then $\sup A \leq \sup B$. Put differently, a non-empty subset of a set that is bounded above cannot have a supremum larger than that of the containing set. Thus, enlarging a non-empty bounded set to a larger bounded set $B$ can only keep the supremum the same or increase it, never decrease it.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the supre…
2. [fact:1] In formal notation, if $A$ and $B$ are non-empty subsets of $\mathbb{R}$ that are bounded above, and we denot…
3. [fact:1] Equivalently, taking the supremum distributes over the addition of two non-empty sets that are each bounded a…
4. [fact:1] The least upper bound of all pairwise sums formed from an element of $A$ and an element of $B$ therefore coin…
5. [link] This additive behavior is a fundamental property of the supremum when combining bounded sets.
6. [link] Another key result concerning upper bounds is the Archimedean property.
7. [fact:2] The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is no…
8. [fact:2] Stated in terms of the set $\mathbb{N}$ of natural numbers, there is no real number that serves as an upper b…
9. [fact:2] In other words, $\mathbb{N}$ has no upper bound in the real numbers $\mathbb{R}$, and this fact follows direc…
10. [fact:2] Because $\mathbb{N}$ is not bounded above in $\mathbb{R}$, the completeness axiom guarantees this unboundedne…
11. [fact:3] When comparing two sets by inclusion, the supremum respects the subset relation.
12. [fact:3] If $A$ is non-empty, contained in $B$ and $B$ is bounded above, then the supremum of $A$ is less than or equa…
13. [fact:3] In symbols, if $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, then $\sup A \leq \sup B$.
14. [fact:3] Put differently, a non-empty subset of a set that is bounded above cannot have a supremum larger than that of…
15. [fact:3] Thus, enlarging a non-empty bounded set to a larger bounded set $B$ can only keep the supremum the same or in…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Supremum (prose, atendida)

Fatos declarados:

1. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
2. The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.
3. An upper bound of a set A is a number greater than or equal to every element of A.

> An upper bound of a set $A$ is a number that is greater than or equal to every element of $A$. In other words, a number $M$ is an upper bound of $A$ whenever $x \le M$ holds for every $x \in A$. Equivalently, every element $x$ belonging to $A$ satisfies $x \le M$, so no element of $A$ exceeds $M$. Thus, to say that $M$ is an upper bound of $A$ is simply to say that $M$ is at least as large as each member of $A$. This notion of an upper bound provides a basic way to describe how a set is bounded from above. Turning from upper bounds to lower bounds, the infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. Here, a lower bound of $A$ is a number $m$ such that $m \le x$ for every element $x \in A$. Among all such numbers $m$ that are less than or equal to every element of $A$, the infimum of $A$, denoted $\inf A$, is the largest one. In other words, $\inf A$ is itself a lower bound of $A$, and any other lower bound $m$ of $A$ satisfies $m \le \inf A$. Thus, the infimum captures the greatest number that lies below or at every element of the set $A$. For a bounded sequence $(a_k)$, the limit superior is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. Specifically, for each index $n$, one considers the terms $a_k$ with $k \ge n$ and takes their supremum, $\sup_{k \ge n} a_k$. The limit superior of the bounded sequence, written $\limsup_{n \to \infty} a_n$, is then the limit of these suprema as $n$ grows, namely $\lim_{n \to \infty} \sup_{k \ge n} a_k$. In other words, as $n$ increases, one repeatedly takes the supremum over the tail of the sequence starting at index $n$, and the limit of those values gives the limit superior. Together, these ideas—upper bounds, the infimum, and the limit superior—form a coherent set of tools for describing bounds on sets and bounded sequences.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] An upper bound of a set $A$ is a number that is greater than or equal to every element of $A$.
2. [fact:3] In other words, a number $M$ is an upper bound of $A$ whenever $x \le M$ holds for every $x \in A$.
3. [fact:3] Equivalently, every element $x$ belonging to $A$ satisfies $x \le M$, so no element of $A$ exceeds $M$.
4. [fact:3] Thus, to say that $M$ is an upper bound of $A$ is simply to say that $M$ is at least as large as each member …
5. [link] This notion of an upper bound provides a basic way to describe how a set is bounded from above.
6. [fact:1] Turning from upper bounds to lower bounds, the infimum of $A$ is the greatest of the lower bounds of $A$, tha…
7. [fact:1] Here, a lower bound of $A$ is a number $m$ such that $m \le x$ for every element $x \in A$.
8. [fact:1] Among all such numbers $m$ that are less than or equal to every element of $A$, the infimum of $A$, denoted $…
9. [fact:1] In other words, $\inf A$ is itself a lower bound of $A$, and any other lower bound $m$ of $A$ satisfies $m \l…
10. [fact:1] Thus, the infimum captures the greatest number that lies below or at every element of the set $A$.
11. [fact:2] For a bounded sequence $(a_k)$, the limit superior is the limit, as $n$ grows, of the supremum of the terms w…
12. [fact:2] Specifically, for each index $n$, one considers the terms $a_k$ with $k \ge n$ and takes their supremum, $\su…
13. [fact:2] The limit superior of the bounded sequence, written $\limsup_{n \to \infty} a_n$, is then the limit of these …
14. [fact:2] In other words, as $n$ increases, one repeatedly takes the supremum over the tail of the sequence starting at…
15. [link] Together, these ideas—upper bounds, the infimum, and the limit superior—form a coherent set of tools for desc…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: Does the supremum of a set always have to be an element of the set, and what is an example? Resposta do filtro: No. The open interval \((0,1)\) has supremum \(1\), but \(1\notin(0,1)\).
- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 2). Pergunta: How many suprema can a set have? Resposta do filtro: At most one.
- **ACCEPT** (factual, páginas [1]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the completeness axiom state? Resposta do filtro: Every non-empty set bounded above has a supremum in ℝ.
- **ACCEPT** (factual, páginas [2]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: The infimum equals minus the supremum of the set of its negated elements: \(\inf A = -\sup(-A)\).
- **ACCEPT** (factual, páginas [2]). Pergunta: Which upper bound of A is its supremum? Resposta do filtro: The supremum of \(A\) is the least (smallest) upper bound of \(A\).
- **ACCEPT** (factual, páginas [3]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: \(\sup A + \sup B\)
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Archimedean property state about the set of natural numbers in R, and which axiom does it follow from? Resposta do filtro: The Archimedean property states that the natural numbers are not bounded above in \(\mathbb{R}\), and it follows from the completeness axiom.
- **ANSWERED_ELSEWHERE** (factual, páginas [3], também respondida pela página 2). Pergunta: If a non-empty set A is a subset of a bounded-above set B, how does the supremum of A relate to the supremum of B? Resposta do filtro: \(\sup A \leq \sup B\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A lower bound \(m\) satisfies \(m \le x\) for every \(x \in A\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the limit superior of a bounded sequence? Resposta do filtro: The limit superior is the limit, as \(n\) grows, of the supremum of the sequence terms with index at least \(n\): \(\lim_{n\to\infty}\sup_{k\ge n}a_k\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: A number is an upper bound of a set if it is greater than or equal to every element of the set.

## synth_en_mixed_20260915_013 (shallow)

### Página 1: Estimators (derivation, atendida)

Fatos declarados:

1. An estimator whose mean squared error tends to zero as the sample size grows is consistent.
2. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
3. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.

> The study of estimators begins with how their accuracy behaves as more data become available. An estimator whose mean squared error tends to zero as the sample size grows is consistent. If $\hat{\theta}_n$ denotes an estimator based on a sample of size $n$, this means that $\hat{\theta}_n$ is consistent whenever its mean squared error approaches zero as $n$ increases.
>
> $$
> \operatorname{MSE}(\hat{\theta}_n) \to 0 \quad \text{as } n \to \infty
> $$
>
> In other words, consistency requires the mean squared error of the estimator to vanish in the limit of a growing sample size. To examine how sample size affects variability, consider the sample mean of $n$ independent and identically distributed observations, each with variance $\sigma^2$. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$. Writing $\bar{X}_n$ for this sample mean, its variance takes the following form.
>
> $$
> \operatorname{Var}(\bar{X}_n) = \frac{\sigma^2}{n}
> $$
>
> Because $n$ appears in the denominator, the variance $\sigma^2 / n$ decreases as the sample size $n$ grows and tends to zero as $n$ approaches infinity. Beyond how an estimator behaves as the sample size increases, one also considers how a statistic captures information about a parameter from the sample. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. If $X$ denotes the sample, $T(X)$ denotes the statistic, and $\theta$ denotes the parameter, then $T(X)$ is sufficient for $\theta$ when the conditional distribution of $X$ given $T(X)$ is free of $\theta$.
>
> $$
> P(X \mid T(X) = t, \theta) = P(X \mid T(X) = t)
> $$
>
> Once the value of a sufficient statistic is known, the remaining distribution of the sample carries no further dependence on the parameter.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of estimators begins with how their accuracy behaves as more data become available.
2. [fact:1] An estimator whose mean squared error tends to zero as the sample size grows is consistent.
3. [fact:1] If $\hat{\theta}_n$ denotes an estimator based on a sample of size $n$, this means that $\hat{\theta}_n$ is c…
4. [fact:1] $$ \operatorname{MSE}(\hat{\theta}_n) \to 0 \quad \text{as } n \to \infty $$
5. [fact:1] In other words, consistency requires the mean squared error of the estimator to vanish in the limit of a grow…
6. [fact:2] To examine how sample size affects variability, consider the sample mean of $n$ independent and identically d…
7. [fact:2] The variance of the sample mean of $n$ independent and identically distributed observations with variance $\s…
8. [fact:2] Writing $\bar{X}_n$ for this sample mean, its variance takes the following form.
9. [fact:2] $$ \operatorname{Var}(\bar{X}_n) = \frac{\sigma^2}{n} $$
10. [fact:2] Because $n$ appears in the denominator, the variance $\sigma^2 / n$ decreases as the sample size $n$ grows an…
11. [link] Beyond how an estimator behaves as the sample size increases, one also considers how a statistic captures inf…
12. [fact:3] A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statisti…
13. [fact:3] If $X$ denotes the sample, $T(X)$ denotes the statistic, and $\theta$ denotes the parameter, then $T(X)$ is s…
14. [fact:3] $$ P(X \mid T(X) = t, \theta) = P(X \mid T(X) = t) $$
15. [fact:3] Once the value of a sufficient statistic is known, the remaining distribution of the sample carries no furthe…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Estimators (prose, atendida)

Fatos declarados:

1. The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter.
2. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.
3. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.

> The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. If $\hat{\theta}$ is an estimator of a parameter $\theta$, its mean squared error is written as $\operatorname{MSE}(\hat{\theta}) = \mathbb{E}[(\hat{\theta} - \theta)^2]$. In this expression, the difference $\hat{\theta} - \theta$ measures the deviation of the estimator from the parameter. Squaring that deviation ensures that both positive and negative differences contribute positively to the expectation. Taking the expected value then summarizes the average squared distance between $\hat{\theta}$ and $\theta$. While mean squared error evaluates estimators in general, specific estimators can exhibit bias. In particular, the sample standard deviation, which is the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. Denoting the sample variance with denominator $n - 1$ by $S^2$ and the population standard deviation by $\sigma$, the sample standard deviation is $S = \sqrt{S^2}$. When an estimator is unbiased, it can sometimes be improved without introducing bias. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Suppose $\hat{\theta}$ is an unbiased estimator of $\theta$, and let $T$ be a sufficient statistic. The theorem states that the conditional expectation $\tilde{\theta} = \mathbb{E}[\hat{\theta} \mid T]$ is also an unbiased estimator of $\theta$. Furthermore, the variance of $\tilde{\theta}$ satisfies $\operatorname{Var}(\tilde{\theta}) \le \operatorname{Var}(\hat{\theta})$. Thus, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while never increasing the variance.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The mean squared error of an estimator is the expectation of the squared difference between the estimator and…
2. [fact:1] If $\hat{\theta}$ is an estimator of a parameter $\theta$, its mean squared error is written as $\operatornam…
3. [fact:1] In this expression, the difference $\hat{\theta} - \theta$ measures the deviation of the estimator from the p…
4. [fact:1] Squaring that deviation ensures that both positive and negative differences contribute positively to the expe…
5. [fact:1] Taking the expected value then summarizes the average squared distance between $\hat{\theta}$ and $\theta$.
6. [link] While mean squared error evaluates estimators in general, specific estimators can exhibit bias.
7. [fact:2] In particular, the sample standard deviation, which is the square root of the sample variance with denominato…
8. [fact:2] Denoting the sample variance with denominator $n - 1$ by $S^2$ and the population standard deviation by $\sig…
9. [fact:3] When an estimator is unbiased, it can sometimes be improved without introducing bias.
10. [fact:3] By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statist…
11. [fact:3] Suppose $\hat{\theta}$ is an unbiased estimator of $\theta$, and let $T$ be a sufficient statistic.
12. [fact:3] The theorem states that the conditional expectation $\tilde{\theta} = \mathbb{E}[\hat{\theta} \mid T]$ is als…
13. [fact:3] Furthermore, the variance of $\tilde{\theta}$ satisfies $\operatorname{Var}(\tilde{\theta}) \le \operatorname…
14. [fact:3] Thus, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while never increas…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6, 10, 11) → reparo 1 (6 removida, 10 removida, 11 removida) → checagem PASS.
- reparo 1, frase 6 "This quantity provides a direct way to evaluate how close an estimator is to the parameter it estimates.": removida
- reparo 1, frase 10 "Because $S$ is a biased estimator of $\sigma$, its expectation $\mathbb{E}[S]$ is not equal to $\sigma$ in ge…": removida
- reparo 1, frase 11 "Even with the denominator $n - 1$ inside the sample variance, taking the square root yields an estimator whos…": removida

### Página 3: Estimators (list, atendida)

Fatos declarados:

1. The sample variance with denominator n minus 1 is unbiased; with denominator n it is biased downward.
2. The standard error of an estimator is the standard deviation of its sampling distribution.
3. By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).
4. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.

> The sample variance with denominator $n - 1$ is unbiased. By contrast, the sample variance with denominator $n$ is biased downward. Choosing between $n - 1$ and $n$ in the denominator therefore determines whether the sample variance is unbiased or biased downward. The standard error of an estimator is the standard deviation of its sampling distribution. In other words, the standard error measures the spread of the estimator's sampling distribution by taking its standard deviation. Another central concept in estimation is the maximum likelihood estimator, which is defined through the likelihood function. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. Equivalently, if $\theta$ denotes the parameter, the maximum likelihood estimator $\hat{\theta}$ is the value of $\theta$ at which the likelihood function of the observed data attains its maximum. Once the maximum likelihood estimator $\hat{\theta}$ of $\theta$ is known, it can be carried over to functions of $\theta$. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. This invariance property means that applying a function $g$ to the maximum likelihood estimator $\hat{\theta}$ yields the maximum likelihood estimator of the transformed parameter $g(\theta)$. The main points about these estimators can be summarized as follows:
>
> - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ is biased downward.
> - The standard error of an estimator is the standard deviation of its sampling distribution.
> - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
> - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$.
>
> Together, these four properties describe the bias of the sample variance, the definition of the standard error, the definition of the maximum likelihood estimator, and the invariance of maximum likelihood under transformations $g(\theta)$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The sample variance with denominator $n - 1$ is unbiased.
2. [fact:1] By contrast, the sample variance with denominator $n$ is biased downward.
3. [fact:1] Choosing between $n - 1$ and $n$ in the denominator therefore determines whether the sample variance is unbia…
4. [fact:2] The standard error of an estimator is the standard deviation of its sampling distribution.
5. [fact:2] In other words, the standard error measures the spread of the estimator's sampling distribution by taking its…
6. [fact:4] Another central concept in estimation is the maximum likelihood estimator, which is defined through the likel…
7. [fact:4] The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observe…
8. [fact:4] Equivalently, if $\theta$ denotes the parameter, the maximum likelihood estimator $\hat{\theta}$ is the value…
9. [fact:3] Once the maximum likelihood estimator $\hat{\theta}$ of $\theta$ is known, it can be carried over to function…
10. [fact:3] By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, t…
11. [fact:3] This invariance property means that applying a function $g$ to the maximum likelihood estimator $\hat{\theta}…
12. [link] The main points about these estimators can be summarized as follows:
13. [fact:1] - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ …
14. [fact:2] - The standard error of an estimator is the standard deviation of its sampling distribution.
15. [fact:4] - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the obser…
16. [fact:3] - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$,…
17. [link] Together, these four properties describe the bias of the sample variance, the definition of the standard erro…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1, 5) → reparo 1 (1 removida, 5 removida) → checagem PASS.
- reparo 1, frase 1 "In statistical inference, estimators are used to approximate unknown quantities from data, and their properti…": removida
- reparo 1, frase 5 "Beyond bias, an estimator also has variability across repeated samples, which is captured by its sampling dis…": removida

### Página 4: Estimators (table, atendida)

Fatos declarados:

1. The sample mean is an unbiased estimator of the population mean.
2. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.
3. An estimator is unbiased when its expectation equals the parameter being estimated.

> An estimator is unbiased when its expectation equals the parameter being estimated. In formal notation, if $\hat{\theta}$ is an estimator of a parameter $\theta$, then $\hat{\theta}$ is unbiased when $E[\hat{\theta}] = \theta$. This condition means that the expected value of the estimator matches the target parameter. When $E[\hat{\theta}] = \theta$ holds, the estimator satisfies the definition of unbiasedness. The sample mean is an unbiased estimator of the population mean. If $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property is written as $E[\bar{X}] = \mu$. Because its expectation equals the population mean, the sample mean meets the condition for being an unbiased estimator. Thus, the sample mean serves as an unbiased estimator of the parameter $\mu$. The table below organises these concepts and the estimation method.
>
> | Concept or Method | Description | Formal Expression |
> | --- | --- | --- |
> | Unbiased estimator | Expectation equals the parameter being estimated | $E[\hat{\theta}] = \theta$ |
> | Sample mean | Unbiased estimator of the population mean | $E[\bar{X}] = \mu$ |
> | Method of moments | Equates sample moments to population moments and solves | $\hat{\mu}_k = \mu_k$ |
>
> The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. In this approach, each sample moment is set equal to its corresponding population moment. Solving the resulting system of equations yields the parameter estimates. By matching sample moments to population moments and solving for the unknowns, the method of moments provides a direct way to estimate parameters.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] An estimator is unbiased when its expectation equals the parameter being estimated.
2. [fact:3] In formal notation, if $\hat{\theta}$ is an estimator of a parameter $\theta$, then $\hat{\theta}$ is unbiase…
3. [fact:3] This condition means that the expected value of the estimator matches the target parameter.
4. [fact:3] When $E[\hat{\theta}] = \theta$ holds, the estimator satisfies the definition of unbiasedness.
5. [fact:1] The sample mean is an unbiased estimator of the population mean.
6. [fact:1] If $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property is written as $E[\b…
7. [fact:1,3] Because its expectation equals the population mean, the sample mean meets the condition for being an unbiased…
8. [fact:1] Thus, the sample mean serves as an unbiased estimator of the parameter $\mu$.
9. [link] The table below organises these concepts and the estimation method.
10. [fact:1,2,3] | Concept or Method | Description | Formal Expression | | --- | --- | --- | | Unbiased estimator | Expectatio…
11. [fact:2] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
12. [fact:2] In this approach, each sample moment is set equal to its corresponding population moment.
13. [fact:2] Solving the resulting system of equations yields the parameter estimates.
14. [fact:2] By matching sample moments to population moments and solving for the unknowns, the method of moments provides…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What can we conclude about an estimator if its mean squared error approaches zero as the sample size increases? Resposta do filtro: It is consistent.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: \(\sigma^2/n\)
- **ACCEPT** (factual, páginas [1]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the mean squared error of an estimator defined? Resposta do filtro: The mean squared error is the expected squared difference between the estimator and the parameter: \(\operatorname{MSE}(\hat{\theta})=\mathbb{E}[(\hat{\theta}-\theta)^2]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Rao-Blackwell theorem say about taking the conditional expectation of an unbiased estimator given a sufficient statistic? Resposta do filtro: The conditional expectation is also an unbiased estimator and has variance less than or equal to the original estimator’s variance.
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the bias of the sample variance depend on whether the denominator is n minus 1 or n? Resposta do filtro: With denominator \(n-1\), the sample variance is unbiased; with denominator \(n\), it is biased downward.
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the standard error of an estimator defined? Resposta do filtro: The standard error of an estimator is the standard deviation of its sampling distribution.
- **ACCEPT** (factual, páginas [3]). Pergunta: If theta-hat is the maximum likelihood estimator of theta, what does the invariance of maximum likelihood say about the maximum likelihood estimator of g(theta)? Resposta do filtro: \(g(\hat{\theta})\) is the maximum likelihood estimator of \(g(\theta)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The parameter value that maximizes the likelihood function of the observed data.
- **ACCEPT** (factual, páginas [4]). Pergunta: Is the sample mean unbiased when estimating the population mean? Resposta do filtro: Yes. The text states that the sample mean is an unbiased estimator of the population mean.
- **ACCEPT** (factual, páginas [4]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: It equates sample moments to the corresponding population moments and solves the resulting equations for the parameter estimates.
- **ACCEPT** (factual, páginas [4]). Pergunta: What makes an estimator unbiased? Resposta do filtro: An estimator is unbiased when its expected value equals the parameter being estimated.

## synth_en_mixed_20260915_014 (dense)

### Página 1: Gas laws (table, atendida)

Fatos declarados:

1. The ideal gas law relates pressure, volume, amount of substance and temperature through PV = nRT.
2. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of k times the absolute temperature, where k is the Boltzmann constant.
3. The root-mean-square speed of the molecules of a gas is the square root of 3RT divided by the molar mass.
4. By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its components.

> The study of gases begins with the macroscopic relationship among their state variables. The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = nRT$. In this expression, $P$ stands for pressure, $V$ for volume, $n$ for amount of substance, and $T$ for temperature. This single equation binds all four quantities together so that the product of pressure and volume equals the product of the amount of substance, $R$, and temperature. Rearranging the relation shows that pressure is directly proportional to the amount of substance and temperature when volume is held fixed, and inversely proportional to volume when the other quantities remain unchanged. To connect these macroscopic variables to molecular motion, we turn to the microscopic description provided by kinetic theory. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of $k$ times the absolute temperature, where $k$ is the Boltzmann constant. Expressed in symbols, this average translational kinetic energy is $\frac{3}{2}kT$. This relation shows that the mean translational kinetic energy of a single molecule depends solely on the absolute temperature $T$ and the Boltzmann constant $k$. Consequently, any change in the absolute temperature produces a proportional change in the mean translational kinetic energy of the molecules. The table below summarizes the key relationships and formulas for the gas laws presented in this section.
>
> | Concept | Description | Formula |
> | :--- | :--- | :--- |
> | Ideal gas law | Relates pressure, volume, amount of substance, and temperature | $PV = nRT$ |
> | Mean translational kinetic energy | Average translational kinetic energy of a molecule | $\frac{3}{2}kT$ |
> | Root-mean-square speed | Molecular speed from temperature and molar mass | $\sqrt{\frac{3RT}{M}}$ |
> | Dalton's law | Total pressure of a mixture of ideal gases | $P_{\text{total}} = \sum_i P_i$ |
>
> Building on the temperature dependence of molecular energy, we can also express the characteristic speed of the molecules. The root-mean-square speed of the molecules of a gas is the square root of $3RT$ divided by the molar mass. Written in mathematical notation, this speed is $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$, where $M$ represents the molar mass. From this formula, the root-mean-square speed increases with the square root of the temperature $T$ and decreases with the square root of the molar mass $M$. Thus, at a given temperature, molecules with a smaller molar mass have a higher root-mean-square speed than those with a larger molar mass. By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its components. In symbolic form, the total pressure is $P_{\text{total}} = P_1 + P_2 + \dots + P_i$, or equivalently $P_{\text{total}} = \sum_i P_i$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of gases begins with the macroscopic relationship among their state variables.
2. [fact:1] The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = n…
3. [fact:1] In this expression, $P$ stands for pressure, $V$ for volume, $n$ for amount of substance, and $T$ for tempera…
4. [fact:1] This single equation binds all four quantities together so that the product of pressure and volume equals the…
5. [fact:1] Rearranging the relation shows that pressure is directly proportional to the amount of substance and temperat…
6. [link] To connect these macroscopic variables to molecular motion, we turn to the microscopic description provided b…
7. [fact:2] According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves…
8. [fact:2] Expressed in symbols, this average translational kinetic energy is $\frac{3}{2}kT$.
9. [fact:2] This relation shows that the mean translational kinetic energy of a single molecule depends solely on the abs…
10. [fact:2] Consequently, any change in the absolute temperature produces a proportional change in the mean translational…
11. [link] The table below summarizes the key relationships and formulas for the gas laws presented in this section.
12. [fact:1,2,3,4] | Concept | Description | Formula | | :--- | :--- | :--- | | Ideal gas law | Relates pressure, volume, amount…
13. [link] Building on the temperature dependence of molecular energy, we can also express the characteristic speed of t…
14. [fact:3] The root-mean-square speed of the molecules of a gas is the square root of $3RT$ divided by the molar mass.
15. [fact:3] Written in mathematical notation, this speed is $v_{\text{rms}} = \sqrt{\frac{3RT}{M}}$, where $M$ represents…
16. [fact:3] From this formula, the root-mean-square speed increases with the square root of the temperature $T$ and decre…
17. [fact:3] Thus, at a given temperature, molecules with a smaller molar mass have a higher root-mean-square speed than t…
18. [fact:4] By Dalton's law, the total pressure of a mixture of ideal gases is the sum of the partial pressures of its co…
19. [fact:4] In symbolic form, the total pressure is $P_{\text{total}} = P_1 + P_2 + \dots + P_i$, or equivalently $P_{\te…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 3, 18, 21) → reparo 1 (3 reescrita, 18 removida, 21 removida) → checagem PASS.
- reparo 1, frase 3 "In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance, and $T$ de…": reescrita como "In this expression, $P$ stands for pressure, $V$ for volume, $n$ for amount of substance, and $T$ for tempera…"
- reparo 1, frase 18 "When more than one ideal gas is present in the same container, their individual contributions combine to give…": removida
- reparo 1, frase 21 "Each component contributes its own partial pressure independently, and adding all of these partial pressures …": removida

### Página 2: Estimators (prose, atendida)

Fatos declarados:

1. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
2. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
3. By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).

> Let $\bar{X}$ denote the sample mean of $n$ independent and identically distributed observations, each having variance $\sigma^2$. The variance of this sample mean is $\sigma^2 / n$. In other words, when $n$ independent and identically distributed observations each have variance $\sigma^2$, the variance of their sample mean equals $\sigma^2$ divided by $n$. Expressed in formal notation, $\operatorname{Var}(\bar{X}) = \sigma^2 / n$. This relationship describes how the variance of the sample mean depends on the observation variance $\sigma^2$ and the sample size $n$. Turning to another property of estimators, a statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. That is, once the value of a sufficient statistic is known, the conditional distribution of the sample given that statistic remains the same regardless of the value of the parameter. If $T$ denotes a statistic and $\theta$ denotes a parameter, $T$ is sufficient for $\theta$ when the conditional distribution of the sample given $T$ does not depend on $\theta$. Sufficiency thus characterizes when the conditional distribution of the sample, given a statistic, is free of the parameter. Finally, maximum likelihood estimation satisfies an invariance property. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. Equivalently, whenever $\hat{\theta}$ is the maximum likelihood estimator of the parameter $\theta$, applying a function $g$ to $\hat{\theta}$ yields $g(\hat{\theta})$ as the maximum likelihood estimator of $g(\theta)$. In this way, the maximum likelihood estimator of $g(\theta)$ is obtained directly as $g(\hat{\theta})$ from the maximum likelihood estimator $\hat{\theta}$ of $\theta$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Let $\bar{X}$ denote the sample mean of $n$ independent and identically distributed observations, each having…
2. [fact:1] The variance of this sample mean is $\sigma^2 / n$.
3. [fact:1] In other words, when $n$ independent and identically distributed observations each have variance $\sigma^2$, …
4. [fact:1] Expressed in formal notation, $\operatorname{Var}(\bar{X}) = \sigma^2 / n$.
5. [fact:1] This relationship describes how the variance of the sample mean depends on the observation variance $\sigma^2…
6. [fact:2] Turning to another property of estimators, a statistic is sufficient for a parameter when the conditional dis…
7. [fact:2] That is, once the value of a sufficient statistic is known, the conditional distribution of the sample given …
8. [fact:2] If $T$ denotes a statistic and $\theta$ denotes a parameter, $T$ is sufficient for $\theta$ when the conditio…
9. [fact:2] Sufficiency thus characterizes when the conditional distribution of the sample, given a statistic, is free of…
10. [fact:3] Finally, maximum likelihood estimation satisfies an invariance property.
11. [fact:3] By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, t…
12. [fact:3] Equivalently, whenever $\hat{\theta}$ is the maximum likelihood estimator of the parameter $\theta$, applying…
13. [fact:3] In this way, the maximum likelihood estimator of $g(\theta)$ is obtained directly as $g(\hat{\theta})$ from t…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Gas laws (derivation, atendida)

Fatos declarados:

1. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.
2. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy.
3. Real gases deviate from ideal behaviour at high pressure and low temperature.
4. The gas constant R is approximately 8.314 J per mole per kelvin.

> The gas constant $R$ is approximately $8.314\ \text{J}$ per mole per kelvin. In formal notation, this constant is written as $R \approx 8.314\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. If a component gas in a mixture has partial pressure $P_i$, then $P_i$ equals the pressure that this gas would produce if it occupied the same volume $V$ by itself at the same temperature $T$. Real gases deviate from ideal behaviour at high pressure and low temperature. Under conditions of high pressure and low temperature, the ideal gas law no longer describes the behaviour of a real gas accurately. To account for this deviation, the ideal relation must be modified. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. In this corrected form, one term adjusts the pressure for attractions between molecules, and a second term adjusts the volume for the volume the molecules themselves occupy.
>
> $$
> \left(P + \frac{a n^2}{V^2}\right)(V - n b) = n R T
> $$
>
> Here, the term $\frac{a n^2}{V^2}$ represents the correction for attractions between molecules, while $n b$ represents the correction for the volume the molecules themselves occupy. When both correction terms are negligible, the van der Waals equation reduces to the ideal gas law, $PV = nRT$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] The gas constant $R$ is approximately $8.314\ \text{J}$ per mole per kelvin.
2. [fact:4] In formal notation, this constant is written as $R \approx 8.314\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{…
3. [fact:1] The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temper…
4. [fact:1] If a component gas in a mixture has partial pressure $P_i$, then $P_i$ equals the pressure that this gas woul…
5. [fact:3] Real gases deviate from ideal behaviour at high pressure and low temperature.
6. [fact:3] Under conditions of high pressure and low temperature, the ideal gas law no longer describes the behaviour of…
7. [fact:2,3] To account for this deviation, the ideal relation must be modified.
8. [fact:2] The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and…
9. [fact:2] In this corrected form, one term adjusts the pressure for attractions between molecules, and a second term ad…
10. [fact:2] $$ \left(P + \frac{a n^2}{V^2}\right)(V - n b) = n R T $$
11. [fact:2] Here, the term $\frac{a n^2}{V^2}$ represents the correction for attractions between molecules, while $n b$ r…
12. [fact:2] When both correction terms are negligible, the van der Waals equation reduces to the ideal gas law, $PV = nRT…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 3, 4, 5, 8, 9, 10, 12, 13, 15, 16, 17, 18) → reparo 1 (3 removida, 4 removida, 5 removida, 8 removida, 9 removida, 10 removida, 12 removida, 13 removida, 15 removida, 16 removida, 17 removida, 18 removida) → checagem PASS → página refeita do zero (structure lost) → checagem FAIL (frases new: 3, 6, 7, 8, 17) → reparo 1 (3 removida, 6 removida, 7 removida, 8 removida, 17 removida) → checagem PASS.
- reparo 1, frase 3 "This constant $R$ relates pressure, volume, amount of substance, and temperature in the ideal gas law.": removida
- reparo 1, frase 4 "$$ P V = n R T $$": removida
- reparo 1, frase 5 "In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance in moles, a…": removida
- reparo 1, frase 8 "For a component $i$ in the mixture, its partial pressure $P_i$ satisfies the ideal gas relation under those s…": removida
- reparo 1, frase 9 "$$ P_i V = n_i R T $$": removida
- reparo 1, frase 10 "Here, $P_i$ is the partial pressure of component $i$ and $n_i$ is its amount in moles, while $V$, $T$, and $R…": removida
- reparo 1, frase 12 "At high pressure and at low temperature, the assumptions behind the idealised relation no longer hold, so the…": removida
- reparo 1, frase 13 "Because of this departure, a more accurate description is needed when pressure is high or temperature is low.": removida
- reparo 1, frase 15 "Specifically, the pressure term is adjusted to include the effect of intermolecular attractions, and the volu…": removida
- reparo 1, frase 16 "$$ \left(P + \frac{a n^2}{V^2}\right)(V - n b) = n R T $$": removida
- reparo 1, frase 17 "In this corrected equation, the first modified factor accounts for the attractions between molecules, and the…": removida
- reparo 1, frase 18 "When both correction terms are negligible, the van der Waals equation reduces back to the ideal gas law.": removida
- reparo 1, frase 3 "This constant appears in the ideal gas law, which relates pressure $P$, volume $V$, amount of gas $n$, and te…": removida
- reparo 1, frase 6 "Applying the ideal gas law to that single gas at volume $V$ and temperature $T$ gives its partial pressure di…": removida
- reparo 1, frase 7 "$$ P_i V = n_i R T $$": removida
- reparo 1, frase 8 "In this expression, $n_i$ denotes the amount of that gas in moles, and $R$ is the gas constant of approximate…": removida
- reparo 1, frase 17 "In this way, the van der Waals equation extends the ideal gas law to the high-pressure and low-temperature re…": removida

### Página 4: Estimators (list, atendida)

Fatos declarados:

1. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.
2. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.
3. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.

> The sample standard deviation, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. Specifically, if $S = \sqrt{S^2}$ denotes the sample standard deviation where $S^2$ is the sample variance with denominator $n - 1$, then $S$ does not equal the population standard deviation $\sigma$ on average. In other words, taking the square root of the sample variance with denominator $n - 1$ yields an estimator whose expected value differs from the true population standard deviation.
>
> - The sample standard deviation, which is the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation.
> - The method of moments estimates unknown parameters by equating the sample moments to the corresponding population moments and solving the resulting equations.
> - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
>
> To obtain parameter estimates systematically, one approach is the method of moments. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. That is, for each moment order, we set the sample moment equal to the population moment, which is a function of the unknown parameters, and solve this system of equations for the parameters. The solutions to these equations provide the method of moments estimators of the parameters. Another fundamental approach to parameter estimation is maximum likelihood estimation. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. If $L(\theta)$ denotes the likelihood function of the observed data as a function of the parameter $\theta$, then the maximum likelihood estimator $\hat{\theta}$ is the value of $\theta$ that achieves the maximum of $L(\theta)$. Together, these concepts highlight both the properties of specific estimators and the main methods used to construct them.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The sample standard deviation, defined as the square root of the sample variance with denominator $n - 1$, is…
2. [fact:1] Specifically, if $S = \sqrt{S^2}$ denotes the sample standard deviation where $S^2$ is the sample variance wi…
3. [fact:1] In other words, taking the square root of the sample variance with denominator $n - 1$ yields an estimator wh…
4. [fact:1] - The sample standard deviation, which is the square root of the sample variance with denominator $n - 1$, is…
5. [fact:2] - The method of moments estimates unknown parameters by equating the sample moments to the corresponding popu…
6. [fact:3] - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the obser…
7. [link] To obtain parameter estimates systematically, one approach is the method of moments.
8. [fact:2] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
9. [fact:2] That is, for each moment order, we set the sample moment equal to the population moment, which is a function …
10. [fact:2] The solutions to these equations provide the method of moments estimators of the parameters.
11. [link] Another fundamental approach to parameter estimation is maximum likelihood estimation.
12. [fact:3] The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observe…
13. [fact:3] If $L(\theta)$ denotes the likelihood function of the observed data as a function of the parameter $\theta$, …
14. [link] Together, these concepts highlight both the properties of specific estimators and the main methods used to co…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1) → reparo 1 (1 removida) → checagem PASS.
- reparo 1, frase 1 "In statistical estimation, we use sample quantities to estimate unknown population parameters.": removida

### Perguntas

- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 3). Pergunta: What equation does the ideal gas law use to connect pressure, volume, amount of substance, and temperature? Resposta do filtro: PV = nRT
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the kinetic theory of gases say about a molecule's mean translational kinetic energy in terms of absolute temperature? Resposta do filtro: The mean translational kinetic energy is \(\frac{3}{2}kT\), where \(T\) is the absolute temperature and \(k\) is the Boltzmann constant.
- **NOT_DEDUCIBLE** (factual, páginas [1]). Pergunta: How do you calculate the root-mean-square speed of gas molecules? Resposta do filtro: \(v_{\text{rms}}=\sqrt{\frac{3RT}{M}}\), where \(R\) is the gas constant, \(T\) is temperature, and \(M\) is molar mass.
- **ACCEPT** (factual, páginas [1]). Pergunta: What does Dalton's law state about the total pressure of a mixture of ideal gases? Resposta do filtro: The total pressure is the sum of the partial pressures of its components.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: σ²/n
- **ACCEPT** (factual, páginas [2]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
- **ACCEPT** (factual, páginas [2]). Pergunta: If theta-hat is the maximum likelihood estimator of theta, what does the invariance of maximum likelihood say about the maximum likelihood estimator of g(theta)? Resposta do filtro: \(g(\hat{\theta})\) is the maximum likelihood estimator of \(g(\theta)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the partial pressure of a gas in a mixture defined? Resposta do filtro: The pressure the gas would exert alone at the same volume and temperature.
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the van der Waals equation modify the ideal gas law? Resposta do filtro: It adds a pressure correction for attractions between molecules and subtracts a volume correction for the space the molecules occupy.
- **ACCEPT** (factual, páginas [3]). Pergunta: At what pressures and temperatures do real gases stop behaving ideally? Resposta do filtro: At high pressure and low temperature.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the approximate value of the gas constant R? Resposta do filtro: \(R \approx 8.314\ \text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}\)
- **ACCEPT** (factual, páginas [4]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [4]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: By equating the sample moments to the corresponding population moments and solving the resulting equations for the parameters.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.

## synth_en_mixed_20260915_015 (shallow)

### Página 1: Cauchy sequences (table, atendida)

Fatos declarados:

1. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than 1 at each step, is Cauchy.
2. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
3. In R every Cauchy sequence converges; this is equivalent to the completeness of R.
4. Every closed subset of a complete metric space is itself complete with the same metric.

> A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step, is Cauchy. Formally, if $(x_n)$ is a sequence in a metric space with distance $d$ and there exists a constant $c$ with $0 \le c < 1$ such that $d(x_{n+2}, x_{n+1}) \le c \, d(x_{n+1}, x_n)$ for all $n$, then $(x_n)$ is a Cauchy sequence. In other words, requiring that consecutive gaps decrease by a fixed factor strictly below $1$ at every step guarantees the Cauchy property. This gives a direct way to recognize that a sequence is Cauchy simply by comparing consecutive terms. However, being Cauchy does not guarantee convergence within every space. In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Thus, a Cauchy sequence of rational numbers can fail to have a rational limit. The situation in the real numbers $\mathbb{R}$ is different. In $\mathbb{R}$, every Cauchy sequence converges, and this property is equivalent to the completeness of $\mathbb{R}$. That is, saying that $\mathbb{R}$ is complete means precisely that every Cauchy sequence of real numbers has a limit in $\mathbb{R}$. Unlike $\mathbb{Q}$, the real numbers leave no gaps for Cauchy sequences to miss.
>
> | Setting or property | Behavior of Cauchy sequences |
> | :--- | :--- |
> | Contractive sequence ($d(x_{n+2}, x_{n+1}) \le c \, d(x_{n+1}, x_n)$, $c < 1$) | Always Cauchy |
> | Rational numbers $\mathbb{Q}$ | Not all Cauchy sequences converge in $\mathbb{Q}$ (e.g., decimal approximations of $\sqrt{2}$) |
> | Real numbers $\mathbb{R}$ | Every Cauchy sequence converges (equivalent to completeness of $\mathbb{R}$) |
> | Closed subset of a complete metric space | Complete with the same metric |
>
> The completeness of a space also passes to certain subsets. Every closed subset of a complete metric space is itself complete with the same metric. If $F$ is a closed subset of a complete metric space $(X, d)$, then $(F, d)$ is also a complete metric space. In particular, any Cauchy sequence in $F$ converges to a point in $F$ when $F$ is closed in a complete metric space.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor le…
2. [fact:1] Formally, if $(x_n)$ is a sequence in a metric space with distance $d$ and there exists a constant $c$ with $…
3. [fact:1] In other words, requiring that consecutive gaps decrease by a fixed factor strictly below $1$ at every step g…
4. [fact:1] This gives a direct way to recognize that a sequence is Cauchy simply by comparing consecutive terms.
5. [fact:2] However, being Cauchy does not guarantee convergence within every space.
6. [fact:2] In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the d…
7. [fact:2] Thus, a Cauchy sequence of rational numbers can fail to have a rational limit.
8. [link] The situation in the real numbers $\mathbb{R}$ is different.
9. [fact:3] In $\mathbb{R}$, every Cauchy sequence converges, and this property is equivalent to the completeness of $\ma…
10. [fact:3] That is, saying that $\mathbb{R}$ is complete means precisely that every Cauchy sequence of real numbers has …
11. [fact:3] Unlike $\mathbb{Q}$, the real numbers leave no gaps for Cauchy sequences to miss.
12. [fact:1,2,3,4] | Setting or property | Behavior of Cauchy sequences | | :--- | :--- | | Contractive sequence ($d(x_{n+2}, x_…
13. [fact:4] The completeness of a space also passes to certain subsets.
14. [fact:4] Every closed subset of a complete metric space is itself complete with the same metric.
15. [fact:4] If $F$ is a closed subset of a complete metric space $(X, d)$, then $(F, d)$ is also a complete metric space.
16. [fact:4] In particular, any Cauchy sequence in $F$ converges to a point in $F$ when $F$ is closed in a complete metric…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 7) → reparo 1 (7 removida) → checagem PASS.
- reparo 1, frase 7 "Each decimal approximation of $\sqrt{2}$ is a rational number, and the sequence of these approximations is Ca…": removida

### Página 2: Cauchy sequences (list, atendida)

Fatos declarados:

1. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.
2. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
3. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.

> In the study of Cauchy sequences, it is important to distinguish between consecutive terms growing arbitrarily close and the full Cauchy condition. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample. Even if the distance between adjacent terms approaches zero, the sequence may still fail to be Cauchy. In particular, the partial sums of the harmonic series illustrate that consecutive differences vanishing does not guarantee that a sequence is Cauchy.
>
> - Consecutive differences tending to zero is not enough for a sequence to be Cauchy, as shown by the partial sums of the harmonic series.
> - By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
> - By the Cauchy criterion for series, a series converges if and only if, for every $\epsilon > 0$, there is an index $N$ beyond which any sum of consecutive terms has absolute value less than $\epsilon$.
>
> Another central result in this setting is the Banach fixed-point theorem. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. That is, if a mapping is a contraction from a non-empty complete metric space into itself, there exists a unique fixed point. Both existence and uniqueness of the fixed point are guaranteed by the theorem under these hypotheses. The Cauchy framework also characterizes the convergence of series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\epsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\epsilon$. Equivalently, for a series $\sum a_k$, convergence holds if and only if for every $\epsilon > 0$ there exists an index $N$ such that $|\sum_{k=m}^{n} a_k| < \epsilon$ whenever $n \ge m > N$. This criterion provides both a necessary and a sufficient condition for the convergence of a series.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] In the study of Cauchy sequences, it is important to distinguish between consecutive terms growing arbitraril…
2. [fact:1] Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the ha…
3. [fact:1] Even if the distance between adjacent terms approaches zero, the sequence may still fail to be Cauchy.
4. [fact:1] In particular, the partial sums of the harmonic series illustrate that consecutive differences vanishing does…
5. [fact:1] - Consecutive differences tending to zero is not enough for a sequence to be Cauchy, as shown by the partial …
6. [fact:2] - By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has e…
7. [fact:3] - By the Cauchy criterion for series, a series converges if and only if, for every $\epsilon > 0$, there is a…
8. [link] Another central result in this setting is the Banach fixed-point theorem.
9. [fact:2] By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exa…
10. [fact:2] That is, if a mapping is a contraction from a non-empty complete metric space into itself, there exists a uni…
11. [fact:2] Both existence and uniqueness of the fixed point are guaranteed by the theorem under these hypotheses.
12. [link] The Cauchy framework also characterizes the convergence of series.
13. [fact:3] By the Cauchy criterion for series, a series converges if and only if, for every positive $\epsilon$, there i…
14. [fact:3] Equivalently, for a series $\sum a_k$, convergence holds if and only if for every $\epsilon > 0$ there exists…
15. [fact:3] This criterion provides both a necessary and a sufficient condition for the convergence of a series.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Cauchy sequences (table, atendida)

Fatos declarados:

1. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
2. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
3. Every convergent sequence in R is Cauchy.

> A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index $N$ beyond which any two terms are less than $\varepsilon$ apart. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilon$ whenever $m, n > N$. In other words, as the indices grow past $N$, the distance between any pair of terms $a_m$ and $a_n$ becomes smaller than the prescribed positive tolerance $\varepsilon$. This condition describes the behaviour of terms relative to one another. Every convergent sequence in $\mathbb{R}$ is Cauchy. If a sequence $(a_n)$ in $\mathbb{R}$ converges, then for any $\varepsilon > 0$ there is an index $N$ such that $|a_m - a_n| < \varepsilon$ for all $m, n > N$. Thus, convergence in $\mathbb{R}$ guarantees the Cauchy property. This gives a direct link between convergent sequences in $\mathbb{R}$ and the Cauchy condition. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. Suppose $(a_n)$ is Cauchy and has a subsequence $(a_{n_k})$ that converges to a limit $L$. Then the entire sequence $(a_n)$ also converges to $L$. In this way, the convergence of a single subsequence determines the convergence and the limit of the whole Cauchy sequence.
>
> | Property | Condition | Conclusion |
> | --- | --- | --- |
> | Cauchy sequence | For every $\varepsilon > 0$, there is $N$ with $|a_m - a_n| < \varepsilon$ for $m, n > N$ | Terms beyond $N$ are less than $\varepsilon$ apart |
> | Convergent sequence in $\mathbb{R}$ | Sequence converges in $\mathbb{R}$ | The sequence is Cauchy |
> | Cauchy sequence with convergent subsequence | Sequence is Cauchy and a subsequence converges to $L$ | The whole sequence converges to $L$ |
>
> Together, these three facts describe how the Cauchy condition relates to convergence in $\mathbb{R}$ and to convergent subsequences. Every convergent sequence in $\mathbb{R}$ satisfies the Cauchy condition, and any Cauchy sequence with a convergent subsequence converges to that same limit.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index $N$ beyond which any t…
2. [fact:1] In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilo…
3. [fact:1] In other words, as the indices grow past $N$, the distance between any pair of terms $a_m$ and $a_n$ becomes …
4. [fact:1] This condition describes the behaviour of terms relative to one another.
5. [fact:3] Every convergent sequence in $\mathbb{R}$ is Cauchy.
6. [fact:3] If a sequence $(a_n)$ in $\mathbb{R}$ converges, then for any $\varepsilon > 0$ there is an index $N$ such th…
7. [fact:3] Thus, convergence in $\mathbb{R}$ guarantees the Cauchy property.
8. [link] This gives a direct link between convergent sequences in $\mathbb{R}$ and the Cauchy condition.
9. [fact:2] If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
10. [fact:2] Suppose $(a_n)$ is Cauchy and has a subsequence $(a_{n_k})$ that converges to a limit $L$.
11. [fact:2] Then the entire sequence $(a_n)$ also converges to $L$.
12. [fact:2] In this way, the convergence of a single subsequence determines the convergence and the limit of the whole Ca…
13. [fact:1,2,3] | Property | Condition | Conclusion | | --- | --- | --- | | Cauchy sequence | For every $\varepsilon > 0$, th…
14. [fact:1,2,3] Together, these three facts describe how the Cauchy condition relates to convergence in $\mathbb{R}$ and to c…
15. [fact:2,3] Every convergent sequence in $\mathbb{R}$ satisfies the Cauchy condition, and any Cauchy sequence with a conv…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Cauchy sequences (list, atendida)

Fatos declarados:

1. The product of two Cauchy sequences of real numbers is a Cauchy sequence.
2. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
3. Every Cauchy sequence of real numbers is bounded.

> The following properties describe how Cauchy sequences behave, both for real numbers and for sequences of functions. Every Cauchy sequence of real numbers is bounded. In other words, if $(a_n)$ is a Cauchy sequence of real numbers, its terms cannot grow without bound. This boundedness property is a key feature of Cauchy sequences of real numbers.
>
> - Every Cauchy sequence of real numbers is bounded.
> - The product of two Cauchy sequences of real numbers is a Cauchy sequence.
> - By the Cauchy criterion for uniform convergence, a sequence of functions $(f_n)$ converges uniformly on a set if and only if, for every $\varepsilon > 0$, there is an index $N$ such that $|f_n(x) - f_m(x)| < \varepsilon$ for all $n, m > N$ and every $x$ in the set.
>
> When we combine two Cauchy sequences of real numbers by multiplying them, the resulting sequence preserves the Cauchy property. Specifically, the product of two Cauchy sequences of real numbers is a Cauchy sequence. If $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, then the product sequence $(a_n b_n)$ is also a Cauchy sequence. Because both $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, each of them is bounded. A related condition applies to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. Equivalently, uniform convergence of $(f_n)$ on a set holds if and only if, given any $\varepsilon > 0$, one can find an index $N$ such that $|f_n(x) - f_m(x)| < \varepsilon$ holds simultaneously for every $x$ in the set whenever the indices $n$ and $m$ lie beyond $N$. Together, these results summarize the behavior of Cauchy sequences of real numbers and the Cauchy criterion for uniform convergence.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The following properties describe how Cauchy sequences behave, both for real numbers and for sequences of fun…
2. [fact:3] Every Cauchy sequence of real numbers is bounded.
3. [fact:3] In other words, if $(a_n)$ is a Cauchy sequence of real numbers, its terms cannot grow without bound.
4. [link] This boundedness property is a key feature of Cauchy sequences of real numbers.
5. [fact:3] - Every Cauchy sequence of real numbers is bounded.
6. [fact:1] - The product of two Cauchy sequences of real numbers is a Cauchy sequence.
7. [fact:2] - By the Cauchy criterion for uniform convergence, a sequence of functions $(f_n)$ converges uniformly on a s…
8. [fact:1] When we combine two Cauchy sequences of real numbers by multiplying them, the resulting sequence preserves th…
9. [fact:1] Specifically, the product of two Cauchy sequences of real numbers is a Cauchy sequence.
10. [fact:1] If $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, then the product sequence $(a_n b_n)$ is also a …
11. [fact:3] Because both $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, each of them is bounded.
12. [link] A related condition applies to sequences of functions on a set.
13. [fact:2] By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and …
14. [fact:2] Equivalently, uniform convergence of $(f_n)$ on a set holds if and only if, given any $\varepsilon > 0$, one …
15. [link] Together, these results summarize the behavior of Cauchy sequences of real numbers and the Cauchy criterion f…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is a contractive sequence, and is it Cauchy? Resposta do filtro: A contractive sequence has consecutive-term distances that shrink by a fixed factor \(c<1\) at each step. Yes, it is Cauchy.
- **ACCEPT** (factual, páginas [1]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. Decimal approximations of √2 form a Cauchy sequence that does not converge in ℚ.
- **ACCEPT** (factual, páginas [1]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in \(\mathbb{R}\) converges to a limit in \(\mathbb{R}\); this property is equivalent to the completeness of \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [1]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes. A closed subset of a complete metric space is complete under the same metric.
- **ACCEPT** (factual, páginas [2]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series are a counterexample.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Banach fixed-point theorem guarantee about a contraction on a non-empty complete metric space? Resposta do filtro: It has exactly one fixed point.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every \(\epsilon>0\), there is an index \(N\) such that \(\left|\sum_{k=m}^{n}a_k\right|<\epsilon\) whenever \(n\ge m>N\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: A sequence \((a_n)\) is Cauchy if, for every \(\varepsilon>0\), there is an index \(N\) such that \(|a_m-a_n|<\varepsilon\) whenever \(m,n>N\).
- **ACCEPT** (factual, páginas [3]). Pergunta: If one subsequence of a Cauchy sequence converges, what can we say about the convergence of the entire sequence? Resposta do filtro: The entire sequence converges to the same limit as the subsequence.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in ℝ is Cauchy.
- **ACCEPT** (factual, páginas [4]). Pergunta: When two Cauchy sequences of real numbers are multiplied, is the resulting sequence also a Cauchy sequence? Resposta do filtro: Yes. The product of two Cauchy sequences of real numbers is a Cauchy sequence.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: A sequence of functions converges uniformly on a set if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that \(|f_n(x)-f_m(x)|<\varepsilon\) for all \(n,m>N\) and every \(x\) in the set.
- **ACCEPT** (factual, páginas [4]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.

## synth_en_mixed_20260915_016 (dense)

### Página 1: Expectation (derivation, atendida)

Fatos declarados:

1. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
2. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
3. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.

> The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. In formal notation, for a continuous random variable $X$ with probability density $f(x)$, this expectation $E[X]$ is written as an integral over all real numbers.
>
> $$
> E[X] = \int_{-\infty}^{\infty} x f(x) \, dx
> $$
>
> Each value $x$ is weighted by the probability density at that point, and integrating over the entire real line combines these weighted values into a single expectation. Building on the idea of expectation, we can examine how two random variables $X$ and $Y$ vary together. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. If we denote the means of $X$ and $Y$ by $\mu_X$ and $\mu_Y$, the deviation of each variable from its mean is $(X - \mu_X)$ and $(Y - \mu_Y)$, respectively. Multiplying these two deviations together and taking the expectation gives the formal expression for covariance.
>
> $$
> \text{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]
> $$
>
> In other words, covariance measures the expected product of how far $X$ and $Y$ lie from their respective means. We now turn to how scaling and shifting a random variable $X$ affects its variance. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Adding the constant $b$ leaves the variance unchanged, whereas multiplying $X$ by the constant $a$ scales the variance by $a^2$.
>
> $$
> \text{Var}(aX + b) = a^2 \text{Var}(X)
> $$
>
> Thus, the additive constant $b$ drops out completely, while the multiplicative constant $a$ enters only through its square.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] The expectation of a continuous random variable is the integral over the whole real line of $x$ times the pro…
2. [fact:3] In formal notation, for a continuous random variable $X$ with probability density $f(x)$, this expectation $E…
3. [fact:3] $$ E[X] = \int_{-\infty}^{\infty} x f(x) \, dx $$
4. [fact:3] Each value $x$ is weighted by the probability density at that point, and integrating over the entire real lin…
5. [link] Building on the idea of expectation, we can examine how two random variables $X$ and $Y$ vary together.
6. [fact:2] The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean.
7. [fact:2] If we denote the means of $X$ and $Y$ by $\mu_X$ and $\mu_Y$, the deviation of each variable from its mean is…
8. [fact:2] Multiplying these two deviations together and taking the expectation gives the formal expression for covarian…
9. [fact:2] $$ \text{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)] $$
10. [fact:2] In other words, covariance measures the expected product of how far $X$ and $Y$ lie from their respective mea…
11. [link] We now turn to how scaling and shifting a random variable $X$ affects its variance.
12. [fact:1] For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the…
13. [fact:1] Adding the constant $b$ leaves the variance unchanged, whereas multiplying $X$ by the constant $a$ scales the…
14. [fact:1] $$ \text{Var}(aX + b) = a^2 \text{Var}(X) $$
15. [fact:1] Thus, the additive constant $b$ drops out completely, while the multiplicative constant $a$ enters only throu…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Gas laws (list, atendida)

Fatos declarados:

1. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
2. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy.
3. The ideal gas law relates pressure, volume, amount of substance and temperature through PV = nRT.
4. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.

> The study of gases relies on a set of fundamental relationships that connect their macroscopic properties and molecular behavior. The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = nRT$. Rearranging $PV = nRT$ allows any one of these four variables to be determined when the other three are known. For example, solving for pressure gives $P = nRT / V$, which shows how pressure depends on the amount of substance, temperature, and volume. While the ideal gas law provides a baseline description, the van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. Specifically, one correction term accounts for intermolecular attractions, and a second correction term accounts for the finite volume occupied by the molecules themselves. By including both of these terms, the van der Waals equation modifies the ideal gas law to reflect these two molecular factors. When considering more than one gas together, the partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. In other words, each component of a gas mixture has a partial pressure equal to the pressure that component would produce if it occupied the same volume $V$ at the same temperature $T$ by itself. This concept allows the pressure contribution of an individual gas in a mixture to be treated in the same terms as a single gas at the same $V$ and $T$. Finally, by Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. If the rate of effusion is written as $\text{rate}$ and the molar mass as $M$, this relationship states that $\text{rate} \propto 1 / \sqrt{M}$. Consequently, a gas with a larger molar mass $M$ has a smaller value of $1 / \sqrt{M}$ and therefore a lower rate of effusion.
>
> - The ideal gas law relates pressure, volume, amount of substance, and temperature through $PV = nRT$.
> - The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy.
> - The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.
> - By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
>
> Together, these four statements summarize how pressure, volume, amount of substance, temperature, molecular interactions, molecular volume, gas mixtures, and effusion rates are described within this framework.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of gases relies on a set of fundamental relationships that connect their macroscopic properties and…
2. [fact:3] The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = n…
3. [fact:3] Rearranging $PV = nRT$ allows any one of these four variables to be determined when the other three are known.
4. [fact:3] For example, solving for pressure gives $P = nRT / V$, which shows how pressure depends on the amount of subs…
5. [fact:2] While the ideal gas law provides a baseline description, the van der Waals equation corrects the ideal gas la…
6. [fact:2] Specifically, one correction term accounts for intermolecular attractions, and a second correction term accou…
7. [fact:2] By including both of these terms, the van der Waals equation modifies the ideal gas law to reflect these two …
8. [fact:4] When considering more than one gas together, the partial pressure of a gas in a mixture is the pressure it wo…
9. [fact:4] In other words, each component of a gas mixture has a partial pressure equal to the pressure that component w…
10. [fact:4] This concept allows the pressure contribution of an individual gas in a mixture to be treated in the same ter…
11. [fact:1] Finally, by Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its m…
12. [fact:1] If the rate of effusion is written as $\text{rate}$ and the molar mass as $M$, this relationship states that …
13. [fact:1] Consequently, a gas with a larger molar mass $M$ has a smaller value of $1 / \sqrt{M}$ and therefore a lower …
14. [fact:3] - The ideal gas law relates pressure, volume, amount of substance, and temperature through $PV = nRT$.
15. [fact:2] - The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules a…
16. [fact:4] - The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temp…
17. [fact:1] - By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar ma…
18. [link] Together, these four statements summarize how pressure, volume, amount of substance, temperature, molecular i…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 3) → reparo 1 (3 removida) → checagem PASS.
- reparo 1, frase 3 "In this expression, $P$ denotes pressure, $V$ denotes volume, $n$ denotes the amount of substance, and $T$ de…": removida

### Página 3: Cauchy sequences (list, atendida)

Fatos declarados:

1. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
2. The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero.
3. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
4. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.

> A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In other words, no matter how small a positive threshold $\varepsilon > 0$ is chosen, all terms from some index onward lie within $\varepsilon$ of one another. Using formal notation for a sequence $(a_n)$, this condition states that for every $\varepsilon > 0$ there exists an index $N$ such that $|a_n - a_m| < \varepsilon$ whenever $n, m > N$. Notice that this requirement compares every pair of terms beyond the index $N$, rather than only adjacent terms. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample. Even if the distance $|a_{n+1} - a_n|$ between successive terms approaches zero, the gap $|a_n - a_m|$ between terms that are far apart can still fail to stay below $\varepsilon$. The partial sums of the harmonic series illustrate this failure directly, because their consecutive differences tend to zero while the sequence of partial sums itself is not Cauchy.
>
> - A sequence is Cauchy when, for every $\varepsilon > 0$, there is an index beyond which any two terms are less than $\varepsilon$ apart.
> - Consecutive differences tending to zero do not guarantee that a sequence is Cauchy, as shown by the partial sums of the harmonic series.
> - The real numbers can be constructed as equivalence classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero.
> - By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every $\varepsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set.
>
> The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero. Under this construction, each real number corresponds to an equivalence class of Cauchy sequences of rational numbers. Two Cauchy sequences of rationals belong to the same class precisely when the difference between their corresponding terms tends to zero. The Cauchy condition also extends naturally from sequences of numbers to sequences of functions. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. In this criterion, the same index must work simultaneously for all $x$ in the set, so that $|f_n(x) - f_m(x)| < \varepsilon$ holds uniformly across the entire set for all sufficiently large $n$ and $m$. Conversely, whenever that uniform bound holds for every $\varepsilon > 0$, the sequence of functions converges uniformly on the set.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are…
2. [fact:3] In other words, no matter how small a positive threshold $\varepsilon > 0$ is chosen, all terms from some ind…
3. [fact:3] Using formal notation for a sequence $(a_n)$, this condition states that for every $\varepsilon > 0$ there ex…
4. [fact:3] Notice that this requirement compares every pair of terms beyond the index $N$, rather than only adjacent ter…
5. [fact:4] Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the ha…
6. [fact:3,4] Even if the distance $|a_{n+1} - a_n|$ between successive terms approaches zero, the gap $|a_n - a_m|$ betwee…
7. [fact:4] The partial sums of the harmonic series illustrate this failure directly, because their consecutive differenc…
8. [fact:3] - A sequence is Cauchy when, for every $\varepsilon > 0$, there is an index beyond which any two terms are le…
9. [fact:4] - Consecutive differences tending to zero do not guarantee that a sequence is Cauchy, as shown by the partial…
10. [fact:2] - The real numbers can be constructed as equivalence classes of Cauchy sequences of rationals, where two sequ…
11. [fact:1] - By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if an…
12. [fact:2] The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equi…
13. [fact:2] Under this construction, each real number corresponds to an equivalence class of Cauchy sequences of rational…
14. [fact:2] Two Cauchy sequences of rationals belong to the same class precisely when the difference between their corres…
15. [link] The Cauchy condition also extends naturally from sequences of numbers to sequences of functions.
16. [fact:1] By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and …
17. [fact:1] In this criterion, the same index must work simultaneously for all $x$ in the set, so that $|f_n(x) - f_m(x)|…
18. [fact:1] Conversely, whenever that uniform bound holds for every $\varepsilon > 0$, the sequence of functions converge…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 4: Gas laws (derivation, atendida)

Fatos declarados:

1. The temperature in the ideal gas equation is always absolute, in kelvin.
2. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of k times the absolute temperature, where k is the Boltzmann constant.
3. Real gases deviate from ideal behaviour at high pressure and low temperature.
4. The gas constant R is approximately 8.314 J per mole per kelvin.

> The temperature in the ideal gas equation is always absolute, in kelvin. We denote this absolute temperature by $T$, and every expression that follows uses $T$ in kelvin. Using any other temperature scale would not represent the absolute temperature required by the ideal gas equation. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of $k$ times the absolute temperature, where $k$ is the Boltzmann constant. In symbols, this mean translational kinetic energy is written as follows.
>
> $$
> \bar{E}_k = \frac{3}{2} k T
> $$
>
> Because $k$ is a constant, the mean translational kinetic energy of a molecule is directly proportional to the absolute temperature $T$ in kelvin. As $T$ increases, the mean translational kinetic energy increases in the same proportion, and as $T$ decreases, the mean translational kinetic energy decreases. The gas constant $R$ is approximately $8.314\text{ J}$ per mole per kelvin. In standard notation, this value is written as follows.
>
> $$
> R \approx 8.314\text{ J mol}^{-1}\text{ K}^{-1}
> $$
>
> The unit of $R$ matches the kelvin scale used for the absolute temperature $T$ in the ideal gas equation. Real gases deviate from ideal behaviour at high pressure and low temperature. At low temperature, the absolute temperature $T$ is small, and therefore the mean translational kinetic energy $\frac{3}{2} k T$ is also small. Under both high pressure and low temperature, real gases depart from the ideal behaviour described by the ideal gas equation.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The temperature in the ideal gas equation is always absolute, in kelvin.
2. [fact:1] We denote this absolute temperature by $T$, and every expression that follows uses $T$ in kelvin.
3. [fact:1] Using any other temperature scale would not represent the absolute temperature required by the ideal gas equa…
4. [fact:2] According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves…
5. [link] In symbols, this mean translational kinetic energy is written as follows.
6. [fact:2] $$ \bar{E}_k = \frac{3}{2} k T $$
7. [fact:1,2] Because $k$ is a constant, the mean translational kinetic energy of a molecule is directly proportional to th…
8. [fact:2] As $T$ increases, the mean translational kinetic energy increases in the same proportion, and as $T$ decrease…
9. [fact:4] The gas constant $R$ is approximately $8.314\text{ J}$ per mole per kelvin.
10. [link] In standard notation, this value is written as follows.
11. [fact:4] $$ R \approx 8.314\text{ J mol}^{-1}\text{ K}^{-1} $$
12. [fact:1,4] The unit of $R$ matches the kelvin scale used for the absolute temperature $T$ in the ideal gas equation.
13. [fact:3] Real gases deviate from ideal behaviour at high pressure and low temperature.
14. [fact:1,2,3] At low temperature, the absolute temperature $T$ is small, and therefore the mean translational kinetic energ…
15. [fact:3] Under both high pressure and low temperature, real gases depart from the ideal behaviour described by the ide…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 9, 14) → reparo 1 (9 removida, 14 removida) → checagem PASS.
- reparo 1, frase 9 "Alongside the Boltzmann constant $k$, the ideal gas equation uses the gas constant $R$.": removida
- reparo 1, frase 14 "While the ideal gas equation and the kinetic theory of gases describe ideal behaviour, real gases do not alwa…": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\text{Var}(aX+b)=a^2\text{Var}(X)\). Adding a constant does not change the variance.
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: \(\mathrm{Cov}(X,Y)=E[(X-\mu_X)(Y-\mu_Y)]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: The expectation is \(E[X] = \int_{-\infty}^{\infty} x f(x)\,dx\), where \(f(x)\) is the probability density.
- **ACCEPT** (factual, páginas [2]). Pergunta: According to Graham's law, how is a gas's rate of effusion related to its molar mass? Resposta do filtro: The rate of effusion is inversely proportional to the square root of the gas’s molar mass.
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the van der Waals equation modify the ideal gas law? Resposta do filtro: It adds one correction term for intermolecular attractions and another for the finite volume occupied by the molecules.
- **ACCEPT** (factual, páginas [2]). Pergunta: What equation does the ideal gas law use to connect pressure, volume, amount of substance, and temperature? Resposta do filtro: \(PV = nRT\)
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the partial pressure of a gas in a mixture defined? Resposta do filtro: The pressure it would exert alone at the same volume and temperature.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: For every \(\varepsilon>0\), there is an index \(N\) such that \(|f_n(x)-f_m(x)|<\varepsilon\) for every \(x\) in the set whenever \(n,m>N\). A sequence of functions converges uniformly on the set if and only if this condition holds.
- **ACCEPT** (factual, páginas [3]). Pergunta: How are the real numbers built from Cauchy sequences of rational numbers, and when are two such sequences considered equivalent? Resposta do filtro: The real numbers are constructed as equivalence classes of Cauchy sequences of rational numbers. Two such sequences are equivalent when the difference between their corresponding terms tends to zero.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: For every positive ε, there is an index beyond which any two terms of the sequence are less than ε apart.
- **ACCEPT** (factual, páginas [3]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series are a counterexample.
- **ACCEPT** (factual, páginas [4]). Pergunta: What scale and unit must be used for temperature in the ideal gas equation? Resposta do filtro: Kelvin (K), the absolute temperature scale.
- **ACCEPT** (factual, páginas [4]). Pergunta: What does the kinetic theory of gases say about a molecule's mean translational kinetic energy in terms of absolute temperature? Resposta do filtro: The mean translational kinetic energy is three halves of the Boltzmann constant times the absolute temperature: \(\bar{E}_k = \frac{3}{2}kT\).
- **ACCEPT** (factual, páginas [4]). Pergunta: At what pressures and temperatures do real gases stop behaving ideally? Resposta do filtro: At high pressures and low temperatures.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the approximate value of the gas constant R? Resposta do filtro: 8.314 J mol⁻¹ K⁻¹

## synth_en_mixed_20260915_017 (shallow)

### Página 1: Estimators (list, atendida)

Fatos declarados:

1. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
2. An estimator whose mean squared error tends to zero as the sample size grows is consistent.
3. By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).
4. An estimator is unbiased when its expectation equals the parameter being estimated.

> Estimators are central to statistical analysis, and several core properties describe how they behave. First, an estimator is unbiased when its expectation equals the parameter being estimated. If $\hat{\theta}$ denotes an estimator of a parameter $\theta$, this condition is written as $E(\hat{\theta}) = \theta$. In other words, the expected value of an unbiased estimator matches the target parameter $\theta$ itself. Next, we consider how the variance of the sample mean behaves as the sample size $n$ changes. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$. Writing $\bar{X}$ for the sample mean, this property states that $\text{Var}(\bar{X}) = \sigma^2 / n$. Thus, for $n$ independent and identically distributed observations each having variance $\sigma^2$, dividing $\sigma^2$ by $n$ gives the variance of $\bar{X}$.
>
> - An estimator $\hat{\theta}$ is unbiased when $E(\hat{\theta}) = \theta$.
> - The sample mean $\bar{X}$ of $n$ independent and identically distributed observations with variance $\sigma^2$ has variance $\sigma^2 / n$.
> - An estimator whose mean squared error tends to zero as the sample size grows is consistent.
> - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$.
>
> Beyond unbiasedness and the variance of the sample mean, consistency describes how an estimator behaves as more observations are collected. An estimator whose mean squared error tends to zero as the sample size grows is consistent. If $\text{MSE}(\hat{\theta}) \to 0$ as $n \to \infty$, then $\hat{\theta}$ is a consistent estimator of $\theta$. In this way, consistency is characterized by the mean squared error approaching zero as the sample size increases. Finally, maximum likelihood estimation satisfies an invariance property under transformations of the parameter. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. That is, applying a function $g$ to the maximum likelihood estimator $\hat{\theta}$ yields the maximum likelihood estimator of the transformed parameter $g(\theta)$. Together, unbiasedness, the variance of the sample mean, consistency, and the invariance of maximum likelihood form the key points summarized above.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Estimators are central to statistical analysis, and several core properties describe how they behave.
2. [fact:4] First, an estimator is unbiased when its expectation equals the parameter being estimated.
3. [fact:4] If $\hat{\theta}$ denotes an estimator of a parameter $\theta$, this condition is written as $E(\hat{\theta})…
4. [fact:4] In other words, the expected value of an unbiased estimator matches the target parameter $\theta$ itself.
5. [link] Next, we consider how the variance of the sample mean behaves as the sample size $n$ changes.
6. [fact:1] The variance of the sample mean of $n$ independent and identically distributed observations with variance $\s…
7. [fact:1] Writing $\bar{X}$ for the sample mean, this property states that $\text{Var}(\bar{X}) = \sigma^2 / n$.
8. [fact:1] Thus, for $n$ independent and identically distributed observations each having variance $\sigma^2$, dividing …
9. [fact:4] - An estimator $\hat{\theta}$ is unbiased when $E(\hat{\theta}) = \theta$.
10. [fact:1] - The sample mean $\bar{X}$ of $n$ independent and identically distributed observations with variance $\sigma…
11. [fact:2] - An estimator whose mean squared error tends to zero as the sample size grows is consistent.
12. [fact:3] - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$,…
13. [link] Beyond unbiasedness and the variance of the sample mean, consistency describes how an estimator behaves as mo…
14. [fact:2] An estimator whose mean squared error tends to zero as the sample size grows is consistent.
15. [fact:2] If $\text{MSE}(\hat{\theta}) \to 0$ as $n \to \infty$, then $\hat{\theta}$ is a consistent estimator of $\the…
16. [fact:2] In this way, consistency is characterized by the mean squared error approaching zero as the sample size incre…
17. [fact:3] Finally, maximum likelihood estimation satisfies an invariance property under transformations of the paramete…
18. [fact:3] By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, t…
19. [fact:3] That is, applying a function $g$ to the maximum likelihood estimator $\hat{\theta}$ yields the maximum likeli…
20. [link] Together, unbiasedness, the variance of the sample mean, consistency, and the invariance of maximum likelihoo…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Estimators (table, atendida)

Fatos declarados:

1. The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter.
2. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.
3. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.

> The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. In formal notation, for an estimator $\hat{\theta}$ of a parameter $\theta$, the mean squared error is written as $E[(\hat{\theta} - \theta)^2]$. This quantity represents the expected value of the square of the difference $\hat{\theta} - \theta$. Evaluating this expectation expresses how the estimator relates to the target parameter. The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. If $S^2$ denotes the sample variance computed with denominator $n - 1$, then the sample standard deviation is $S = \sqrt{S^2}$. When $S$ is used to estimate the population standard deviation $\sigma$, the resulting estimator is biased. Even though the sample variance uses $n - 1$ in its denominator, taking its square root yields a biased estimator of $\sigma$. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. Under this approach, each sample moment is set equal to its matching population moment. Solving the resulting system of equations produces the parameter estimates.
>
> | Concept | Description | Key Expression |
> | :--- | :--- | :--- |
> | Mean squared error | Expectation of the squared difference between estimator and parameter | $E[(\hat{\theta} - \theta)^2]$ |
> | Sample standard deviation | Square root of sample variance with denominator $n - 1$; biased for $\sigma$ | $S = \sqrt{S^2}$ |
> | Method of moments | Equating sample moments to population moments and solving | Sample moment = Population moment |
>
> Together, these three facts describe how an estimator's squared error is formulated, how the sample standard deviation behaves as a biased estimator, and how the method of moments constructs parameter estimates.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The mean squared error of an estimator is the expectation of the squared difference between the estimator and…
2. [fact:1] In formal notation, for an estimator $\hat{\theta}$ of a parameter $\theta$, the mean squared error is writte…
3. [fact:1] This quantity represents the expected value of the square of the difference $\hat{\theta} - \theta$.
4. [link] Evaluating this expectation expresses how the estimator relates to the target parameter.
5. [fact:2] The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased e…
6. [fact:2] If $S^2$ denotes the sample variance computed with denominator $n - 1$, then the sample standard deviation is…
7. [fact:2] When $S$ is used to estimate the population standard deviation $\sigma$, the resulting estimator is biased.
8. [fact:2] Even though the sample variance uses $n - 1$ in its denominator, taking its square root yields a biased estim…
9. [fact:3] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
10. [fact:3] Under this approach, each sample moment is set equal to its matching population moment.
11. [fact:3] Solving the resulting system of equations produces the parameter estimates.
12. [fact:1,2,3] | Concept | Description | Key Expression | | :--- | :--- | :--- | | Mean squared error | Expectation of the s…
13. [fact:1,2,3] Together, these three facts describe how an estimator's squared error is formulated, how the sample standard …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Estimators (list, atendida)

Fatos declarados:

1. The sample mean is an unbiased estimator of the population mean.
2. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
3. The sample variance with denominator n minus 1 is unbiased; with denominator n it is biased downward.

> In the study of estimators, unbiasedness is a central property. The sample mean is an unbiased estimator of the population mean. In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, then $E[\bar{X}] = \mu$. This means that the expected value of the sample mean equals the population mean. Consequently, the sample mean does not systematically overestimate or underestimate the population mean. When an unbiased estimator is already available, it can be refined using a sufficient statistic. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Let $\hat{\theta}$ be an unbiased estimator of $\theta$ and let $T$ be a sufficient statistic, so that the improved estimator is $E[\hat{\theta} \mid T]$. This new estimator remains unbiased, meaning $E[E[\hat{\theta} \mid T]] = \theta$. At the same time, its variance satisfies $\operatorname{Var}(E[\hat{\theta} \mid T]) \le \operatorname{Var}(\hat{\theta})$. Thus, conditioning on a sufficient statistic preserves unbiasedness while never increasing the variance of the estimator.
>
> - The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$, so $E[\bar{X}] = \mu$.
> - By the Rao-Blackwell theorem, conditioning an unbiased estimator $\hat{\theta}$ on a sufficient statistic $T$ yields an unbiased estimator $E[\hat{\theta} \mid T]$ with variance less than or equal to that of $\hat{\theta}$.
> - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ is biased downward.
>
> The choice of denominator also matters when estimating variance. The sample variance with denominator $n - 1$ is unbiased; with denominator $n$ it is biased downward. Specifically, if $S^2 = \frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2$ denotes the sample variance with denominator $n - 1$ and $\sigma^2$ denotes the population variance, then $E[S^2] = \sigma^2$. By contrast, the version with denominator $n$, given by $\hat{\sigma}^2 = \frac{1}{n} \sum_{i=1}^{n} (X_i - \bar{X})^2$, has expectation $E[\hat{\sigma}^2] < \sigma^2$. Therefore, dividing by $n$ yields an estimator whose expected value is strictly below the population variance, whereas dividing by $n - 1$ removes this downward bias.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] In the study of estimators, unbiasedness is a central property.
2. [fact:1] The sample mean is an unbiased estimator of the population mean.
3. [fact:1] In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, then $E[\bar{…
4. [fact:1] This means that the expected value of the sample mean equals the population mean.
5. [fact:1] Consequently, the sample mean does not systematically overestimate or underestimate the population mean.
6. [fact:2] When an unbiased estimator is already available, it can be refined using a sufficient statistic.
7. [fact:2] By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statist…
8. [fact:2] Let $\hat{\theta}$ be an unbiased estimator of $\theta$ and let $T$ be a sufficient statistic, so that the im…
9. [fact:2] This new estimator remains unbiased, meaning $E[E[\hat{\theta} \mid T]] = \theta$.
10. [fact:2] At the same time, its variance satisfies $\operatorname{Var}(E[\hat{\theta} \mid T]) \le \operatorname{Var}(\…
11. [fact:2] Thus, conditioning on a sufficient statistic preserves unbiasedness while never increasing the variance of th…
12. [fact:1] - The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$, so $E[\bar{X}] = \mu$.
13. [fact:2] - By the Rao-Blackwell theorem, conditioning an unbiased estimator $\hat{\theta}$ on a sufficient statistic $…
14. [fact:3] - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ …
15. [fact:3] The choice of denominator also matters when estimating variance.
16. [fact:3] The sample variance with denominator $n - 1$ is unbiased; with denominator $n$ it is biased downward.
17. [fact:3] Specifically, if $S^2 = \frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2$ denotes the sample variance with de…
18. [fact:3] By contrast, the version with denominator $n$, given by $\hat{\sigma}^2 = \frac{1}{n} \sum_{i=1}^{n} (X_i - \…
19. [fact:3] Therefore, dividing by $n$ yields an estimator whose expected value is strictly below the population variance…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 18) → reparo 1 (18 reescrita) → checagem PASS.
- reparo 1, frase 18 "By contrast, the version with denominator $n$, given by $\hat{\sigma}^2 = \frac{1}{n} \sum_{i=1}^{n} (X_i - \…": reescrita como "By contrast, the version with denominator $n$, given by $\hat{\sigma}^2 = \frac{1}{n} \sum_{i=1}^{n} (X_i - \…"

### Página 4: Estimators (derivation, atendida)

Fatos declarados:

1. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
2. The standard error of an estimator is the standard deviation of its sampling distribution.
3. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.

> A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. In formal notation, let $X$ denote the sample, $\theta$ denote the parameter, and $T(X)$ denote the statistic. Sufficiency means that the conditional distribution of $X$ given $T(X) = t$, written $P(X = x \mid T(X) = t)$, is the same for every value of $\theta$. In other words, once the value of $T(X)$ is known, the distribution of the remaining variation in the sample $X$ carries no dependence on $\theta$. The standard error of an estimator is the standard deviation of its sampling distribution. If $\hat{\theta}$ is an estimator of $\theta$, then $\hat{\theta}$ has a sampling distribution, and its standard error $\operatorname{SE}(\hat{\theta})$ is the standard deviation of that distribution.
>
> $$\operatorname{SE}(\hat{\theta}) = \operatorname{SD}(\hat{\theta})$$
>
> Thus, the standard error measures the spread of the sampling distribution of the estimator $\hat{\theta}$. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. Given observed data $x$ and a likelihood function $L(\theta; x)$ for the parameter $\theta$, the maximum likelihood estimator $\hat{\theta}_{\mathrm{MLE}}$ is the value of $\theta$ at which $L(\theta; x)$ attains its maximum.
>
> $$
> \hat{\theta}_{\mathrm{MLE}} = \arg\max_{\theta} L(\theta; x)
> $$
>
> In this way, the maximum likelihood estimator selects the parameter value that makes the observed data most likely under the likelihood function.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statisti…
2. [fact:1] In formal notation, let $X$ denote the sample, $\theta$ denote the parameter, and $T(X)$ denote the statistic.
3. [fact:1] Sufficiency means that the conditional distribution of $X$ given $T(X) = t$, written $P(X = x \mid T(X) = t)$…
4. [fact:1] In other words, once the value of $T(X)$ is known, the distribution of the remaining variation in the sample …
5. [fact:2] The standard error of an estimator is the standard deviation of its sampling distribution.
6. [fact:2] If $\hat{\theta}$ is an estimator of $\theta$, then $\hat{\theta}$ has a sampling distribution, and its stand…
7. [fact:2] $$\operatorname{SE}(\hat{\theta}) = \operatorname{SD}(\hat{\theta})$$
8. [fact:2] Thus, the standard error measures the spread of the sampling distribution of the estimator $\hat{\theta}$.
9. [fact:3] The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observe…
10. [fact:3] Given observed data $x$ and a likelihood function $L(\theta; x)$ for the parameter $\theta$, the maximum like…
11. [fact:3] $$ \hat{\theta}_{\mathrm{MLE}} = \arg\max_{\theta} L(\theta; x) $$
12. [fact:3] In this way, the maximum likelihood estimator selects the parameter value that makes the observed data most l…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 7, 8) → reparo 1 (7 removida, 8 reescrita) → checagem PASS.
- reparo 1, frase 7 "Equivalently, the standard error is the square root of the variance of the sampling distribution of $\hat{\th…": removida
- reparo 1, frase 8 "$$ \operatorname{SE}(\hat{\theta}) = \operatorname{SD}(\hat{\theta}) = \sqrt{\operatorname{Var}(\hat{\theta})…": reescrita como "$$\operatorname{SE}(\hat{\theta}) = \operatorname{SD}(\hat{\theta})$$"

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: σ² / n
- **ACCEPT** (factual, páginas [1]). Pergunta: What can we conclude about an estimator if its mean squared error approaches zero as the sample size increases? Resposta do filtro: It is a consistent estimator.
- **ACCEPT** (factual, páginas [1]). Pergunta: If theta-hat is the maximum likelihood estimator of theta, what does the invariance of maximum likelihood say about the maximum likelihood estimator of g(theta)? Resposta do filtro: g(θ̂) is the maximum likelihood estimator of g(θ).
- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 3). Pergunta: What makes an estimator unbiased? Resposta do filtro: Its expectation equals the parameter being estimated: \(E(\hat{\theta})=\theta\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the mean squared error of an estimator defined? Resposta do filtro: The mean squared error is the expected squared difference between the estimator and the parameter: \(E[(\hat{\theta}-\theta)^2]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: The method of moments estimates parameters by equating sample moments to their corresponding population moments and solving the resulting equations.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is the sample mean unbiased when estimating the population mean? Resposta do filtro: Yes. The text states that the sample mean is an unbiased estimator of the population mean.
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Rao-Blackwell theorem say about taking the conditional expectation of an unbiased estimator given a sufficient statistic? Resposta do filtro: It yields an unbiased estimator with variance less than or equal to that of the original estimator.
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the bias of the sample variance depend on whether the denominator is n minus 1 or n? Resposta do filtro: With denominator \(n-1\), the sample variance is unbiased. With denominator \(n\), it is biased downward: its expected value is strictly below the population variance.
- **ACCEPT** (factual, páginas [4]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic is sufficient when the conditional distribution of the sample given the statistic does not depend on the parameter.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the standard error of an estimator defined? Resposta do filtro: The standard error of an estimator is the standard deviation of its sampling distribution.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.

## synth_en_mixed_20260915_019 (shallow)

### Página 1: Expectation (prose, atendida)

Fatos declarados:

1. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.
2. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
3. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].

> The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. If $X$ is a continuous random variable with probability density $f(x)$, its expectation $E[X]$ is written as $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$. In this expression, the product $x f(x)$ is integrated across all real values of $x$ from $-\infty$ to $\infty$. Thus, computing the expectation for a continuous random variable amounts to evaluating this integral over the entire real line. While the continuous case relies on integration, the discrete case replaces the integral with a summation. The expectation of a discrete random variable is the sum of its values weighted by their probabilities. When $X$ is a discrete random variable, each possible value $x$ is multiplied by its corresponding probability $P(X = x)$ before summing. In formal notation, this expectation is given by $E[X] = \sum_{x} x P(X = x)$, where the sum runs over the values of $X$. Each value contributes to the total in proportion to its probability weight. Together, these two formulations characterize the expectation $E[X]$ for both continuous and discrete random variables. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. This inequality relates the value of a convex function at the expectation of a random variable to the expectation of the transformed variable $g(X)$. Specifically, applying $g$ after taking the expectation $E[X]$ yields a result that is less than or equal to taking the expectation of $g(X)$ directly. The relation $g(E[X]) \le E[g(X)]$ holds for any convex function $g$. In both the continuous and discrete settings, Jensen's inequality provides a direct comparison between $g(E[X])$ and $E[g(X)]$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The expectation of a continuous random variable is the integral over the whole real line of $x$ times the pro…
2. [fact:1] If $X$ is a continuous random variable with probability density $f(x)$, its expectation $E[X]$ is written as …
3. [fact:1] In this expression, the product $x f(x)$ is integrated across all real values of $x$ from $-\infty$ to $\inft…
4. [fact:1] Thus, computing the expectation for a continuous random variable amounts to evaluating this integral over the…
5. [fact:1,2] While the continuous case relies on integration, the discrete case replaces the integral with a summation.
6. [fact:2] The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
7. [fact:2] When $X$ is a discrete random variable, each possible value $x$ is multiplied by its corresponding probabilit…
8. [fact:2] In formal notation, this expectation is given by $E[X] = \sum_{x} x P(X = x)$, where the sum runs over the va…
9. [fact:2] Each value contributes to the total in proportion to its probability weight.
10. [fact:1,2] Together, these two formulations characterize the expectation $E[X]$ for both continuous and discrete random …
11. [fact:3] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
12. [fact:3] This inequality relates the value of a convex function at the expectation of a random variable to the expecta…
13. [fact:3] Specifically, applying $g$ after taking the expectation $E[X]$ yields a result that is less than or equal to …
14. [fact:3] The relation $g(E[X]) \le E[g(X)]$ holds for any convex function $g$.
15. [fact:3] In both the continuous and discrete settings, Jensen's inequality provides a direct comparison between $g(E[X…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Expectation (list, atendida)

Fatos declarados:

1. Independent variables have zero covariance, but zero covariance does not imply independence.
2. The variance is the expectation of the squared deviation from the mean.
3. By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].

> Expectation is a central concept for summarizing random quantities and their relationships. The variance is the expectation of the squared deviation from the mean. In other words, if $X$ has mean $E[X]$, its variance is given by $E[(X - E[X])^2]$. This quantity measures how much $X$ deviates from its average value on a squared scale. Taking the expectation of the squared difference $(X - E[X])^2$ places the notion of spread directly in terms of expectation. Expectation also governs how random variables relate to one another, both through covariance and through conditioning. Independent variables have zero covariance, but zero covariance does not imply independence. That is, whenever two variables are independent, their covariance is equal to zero. However, knowing that the covariance between two variables is zero is not enough to conclude that they are independent. By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$: $E[X] = E[E[X \mid Y]]$. This law expresses the overall expectation $E[X]$ as the expected value of the conditional expectation $E[X \mid Y]$. In this way, the expectation of $X$ can be obtained by first taking the conditional expectation of $X$ given $Y$ and then taking the expectation of that result.
>
> - The variance of a random variable is the expectation of its squared deviation from the mean, $E[(X - E[X])^2]$.
> - Independent variables have zero covariance, but zero covariance does not imply independence.
> - By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectation of $X$ given $Y$, written $E[X] = E[E[X \mid Y]]$.
>
> Together, these three results connect expectation to spread, to covariance and independence, and to conditional expectation. Each of them expresses a fundamental relationship built directly on the concept of expectation.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Expectation is a central concept for summarizing random quantities and their relationships.
2. [fact:2] The variance is the expectation of the squared deviation from the mean.
3. [fact:2] In other words, if $X$ has mean $E[X]$, its variance is given by $E[(X - E[X])^2]$.
4. [fact:2] This quantity measures how much $X$ deviates from its average value on a squared scale.
5. [fact:2] Taking the expectation of the squared difference $(X - E[X])^2$ places the notion of spread directly in terms…
6. [link] Expectation also governs how random variables relate to one another, both through covariance and through cond…
7. [fact:1] Independent variables have zero covariance, but zero covariance does not imply independence.
8. [fact:1] That is, whenever two variables are independent, their covariance is equal to zero.
9. [fact:1] However, knowing that the covariance between two variables is zero is not enough to conclude that they are in…
10. [fact:3] By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of …
11. [fact:3] This law expresses the overall expectation $E[X]$ as the expected value of the conditional expectation $E[X \…
12. [fact:3] In this way, the expectation of $X$ can be obtained by first taking the conditional expectation of $X$ given …
13. [fact:2] - The variance of a random variable is the expectation of its squared deviation from the mean, $E[(X - E[X])^…
14. [fact:1] - Independent variables have zero covariance, but zero covariance does not imply independence.
15. [fact:3] - By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectati…
16. [link] Together, these three results connect expectation to spread, to covariance and independence, and to condition…
17. [link] Each of them expresses a fundamental relationship built directly on the concept of expectation.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Expectation (list, atendida)

Fatos declarados:

1. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
2. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
3. Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.

> Expectation is a linear operator, meaning that for any variables $X$ and $Y$ and any constants $a$ and $b$, we have $E[aX + bY] = aE[X] + bE[Y]$. In other words, the expectation of a linear combination of two variables equals the same linear combination of their individual expectations. This property allows us to separate the expectation of a weighted sum into the weighted sum of separate expectations. Because $a$ and $b$ can be any constants, this linearity holds regardless of how the variables are scaled or combined. Building on the concept of expectation, we can examine how two variables $X$ and $Y$ relate through their covariance. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Using formal notation, if we write the means of $X$ and $Y$ as $E[X]$ and $E[Y]$, the deviations from their means are $X - E[X]$ and $Y - E[Y]$. The covariance is therefore given by $\text{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]$. This expression captures the expected value of the product of those two deviations.
>
> - Expectation is linear, so $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
> - The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean, written as $E[(X - E[X])(Y - E[Y])]$.
> - The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$.
>
> From the covariance, we can form the correlation coefficient. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. If we denote the standard deviations of $X$ and $Y$ by $\sigma_X$ and $\sigma_Y$, the correlation coefficient is $\frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Dividing the covariance by the product of the standard deviations ensures that the resulting value is bounded. Specifically, this ratio always remains between $-1$ and $1$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] Expectation is a linear operator, meaning that for any variables $X$ and $Y$ and any constants $a$ and $b$, w…
2. [fact:3] In other words, the expectation of a linear combination of two variables equals the same linear combination o…
3. [fact:3] This property allows us to separate the expectation of a weighted sum into the weighted sum of separate expec…
4. [fact:3] Because $a$ and $b$ can be any constants, this linearity holds regardless of how the variables are scaled or …
5. [link] Building on the concept of expectation, we can examine how two variables $X$ and $Y$ relate through their cov…
6. [fact:2] The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean.
7. [fact:2] Using formal notation, if we write the means of $X$ and $Y$ as $E[X]$ and $E[Y]$, the deviations from their m…
8. [fact:2] The covariance is therefore given by $\text{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]$.
9. [fact:2] This expression captures the expected value of the product of those two deviations.
10. [fact:3] - Expectation is linear, so $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
11. [fact:2] - The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean,…
12. [fact:1] - The correlation coefficient is the covariance divided by the product of the standard deviations, and it alw…
13. [link] From the covariance, we can form the correlation coefficient.
14. [fact:1] The correlation coefficient is the covariance divided by the product of the standard deviations, and it alway…
15. [fact:1] If we denote the standard deviations of $X$ and $Y$ by $\sigma_X$ and $\sigma_Y$, the correlation coefficient…
16. [fact:1] Dividing the covariance by the product of the standard deviations ensures that the resulting value is bounded.
17. [fact:1] Specifically, this ratio always remains between $-1$ and $1$.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Expectation (table, atendida)

Fatos declarados:

1. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
2. By Chebyshev's inequality, the probability that X deviates from its mean by at least t, for positive t, is at most Var(X) divided by t².
3. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).

> Variance properties help us understand how random variables behave under linear transformations, deviations from the mean, and addition. For constants $a$ and $b$, $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, so adding a constant does not change the variance. In other words, shifting a random variable $X$ by a constant $b$ leaves its variance unchanged, while multiplying $X$ by a constant $a$ scales the variance by $a^2$. Setting $a = 1$ in $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$ gives $\mathrm{Var}(X + b) = \mathrm{Var}(X)$, which confirms directly that adding $b$ has no effect on the variance. Similarly, setting $b = 0$ yields $\mathrm{Var}(aX) = a^2 \mathrm{Var}(X)$, isolating the scaling effect of the multiplicative constant $a$. Next, we consider how variance bounds the probability of large deviations from the mean. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\mathrm{Var}(X)$ divided by $t^2$. In formal notation, for any $t > 0$, this bound is written as $P(|X - E[X]| \ge t) \le \frac{\mathrm{Var}(X)}{t^2}$. This inequality shows that the upper bound on the tail probability grows smaller as $t$ increases, because $t^2$ appears in the denominator. At the same time, a smaller variance $\mathrm{Var}(X)$ produces a tighter upper bound on $P(|X - E[X]| \ge t)$ for any fixed positive $t$. Finally, we examine how variance behaves when two random variables are added together. The variance of a sum is $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$. This formula expresses the variance of $X + Y$ in terms of the individual variances $\mathrm{Var}(X)$ and $\mathrm{Var}(Y)$ together with twice the covariance $\mathrm{Cov}(X, Y)$. The table below summarizes these three core variance results.
>
> | Result | Formula | Key takeaway |
> | --- | --- | --- |
> | Linear transformation | $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$ | Adding $b$ does not change variance |
> | Chebyshev's inequality | $P(\|X - E[X]\| \ge t) \le \frac{\mathrm{Var}(X)}{t^2}$ | Bounds deviation probability for $t > 0$ |
> | Variance of a sum | $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$ | Includes twice the covariance term |
>
> Together, these three results characterize how variance responds to scaling, shifting, bounding deviations, and summing random variables.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Variance properties help us understand how random variables behave under linear transformations, deviations f…
2. [fact:1] For constants $a$ and $b$, $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, so adding a constant does not change…
3. [fact:1] In other words, shifting a random variable $X$ by a constant $b$ leaves its variance unchanged, while multipl…
4. [fact:1] Setting $a = 1$ in $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$ gives $\mathrm{Var}(X + b) = \mathrm{Var}(X)$…
5. [fact:1] Similarly, setting $b = 0$ yields $\mathrm{Var}(aX) = a^2 \mathrm{Var}(X)$, isolating the scaling effect of t…
6. [link] Next, we consider how variance bounds the probability of large deviations from the mean.
7. [fact:2] By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$,…
8. [fact:2] In formal notation, for any $t > 0$, this bound is written as $P(|X - E[X]| \ge t) \le \frac{\mathrm{Var}(X)}…
9. [fact:2] This inequality shows that the upper bound on the tail probability grows smaller as $t$ increases, because $t…
10. [fact:2] At the same time, a smaller variance $\mathrm{Var}(X)$ produces a tighter upper bound on $P(|X - E[X]| \ge t)…
11. [link] Finally, we examine how variance behaves when two random variables are added together.
12. [fact:3] The variance of a sum is $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$.
13. [fact:3] This formula expresses the variance of $X + Y$ in terms of the individual variances $\mathrm{Var}(X)$ and $\m…
14. [link] The table below summarizes these three core variance results.
15. [fact:1,2,3] | Result | Formula | Key takeaway | | --- | --- | --- | | Linear transformation | $\mathrm{Var}(aX + b) = a^2…
16. [link] Together, these three results characterize how variance responds to scaling, shifting, bounding deviations, a…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: For a continuous random variable \(X\) with density \(f(x)\), its expectation is \(E[X] = \int_{-\infty}^{\infty} x f(x)\,dx\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: Sum each possible value multiplied by its probability: \(E[X] = \sum_x xP(X=x)\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: g(E[X]) ≤ E[g(X)]
- **ACCEPT** (factual, páginas [2]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables always have zero covariance, but zero covariance does not mean they are independent.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: The variance is the expectation of the squared deviation from the mean: \(E[(X-E[X])^2]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the law of total expectation state about the relationship between the expectation of X and the conditional expectation of X given Y? Resposta do filtro: \(E[X] = E[E[X \mid Y]]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is the covariance divided by the product of the standard deviations, and it ranges from −1 to 1.
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: The covariance of \(X\) and \(Y\) is \(E[(X-E[X])(Y-E[Y])]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the linearity property of expectation? Resposta do filtro: \(E[aX+bY]=aE[X]+bE[Y]\) for any constants \(a\) and \(b\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\). Adding a constant does not change the variance: \(\mathrm{Var}(X+b)=\mathrm{Var}(X)\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What bound does Chebyshev's inequality give on the probability that X is at least a positive distance t away from its mean? Resposta do filtro: \(P(|X - E[X]| \ge t) \le \frac{\mathrm{Var}(X)}{t^2}\), for \(t>0\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: \(\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)\)

## synth_en_mixed_20260915_020 (dense)

### Página 1: Expectation (list, atendida)

Fatos declarados:

1. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
3. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
4. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).

> The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In formal notation, for a discrete random variable $X$ taking values $x_i$ with corresponding probabilities $p(x_i)$, the expectation is $E[X] = \sum_i x_i p(x_i)$. Each possible value of the variable contributes to the sum in proportion to the probability of its occurrence. This weighted sum provides a central summary of the distribution of a discrete random variable. When considering how two random variables relate to one another, several key properties connect expectation, variance, and covariance.
>
> - The expectation of a discrete random variable is the sum of its values weighted by their probabilities, written as $E[X] = \sum_i x_i p(x_i)$.
> - The variance of a sum of two random variables $X$ and $Y$ is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
> - The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$.
> - By Jensen's inequality, for every convex function $g$, $g(E[X]) \leq E[g(X)]$.
>
> The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. This identity shows that the variance of the sum $X + Y$ equals the sum of the individual variances $\text{Var}(X)$ and $\text{Var}(Y)$ plus twice the covariance $\text{Cov}(X, Y)$. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. If $\sigma_X$ and $\sigma_Y$ denote the standard deviations of $X$ and $Y$, then the correlation coefficient $\rho$ is $\rho = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Thus, the correlation coefficient is always bounded between $-1$ and $1$. Finally, expectation interacts in a fundamental way with convex functions. By Jensen's inequality, for every convex function $g$, $g(E[X]) \leq E[g(X)]$. In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is less than or equal to the expectation of the transformed variable $g(X)$. This inequality holds for every convex function $g$, completing the core relationships among expectation, variance, covariance, correlation, and convexity.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. [fact:1] In formal notation, for a discrete random variable $X$ taking values $x_i$ with corresponding probabilities $…
3. [fact:1] Each possible value of the variable contributes to the sum in proportion to the probability of its occurrence.
4. [link] This weighted sum provides a central summary of the distribution of a discrete random variable.
5. [link] When considering how two random variables relate to one another, several key properties connect expectation, …
6. [fact:1] - The expectation of a discrete random variable is the sum of its values weighted by their probabilities, wri…
7. [fact:4] - The variance of a sum of two random variables $X$ and $Y$ is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var…
8. [fact:2] - The correlation coefficient is the covariance divided by the product of the standard deviations, and it alw…
9. [fact:3] - By Jensen's inequality, for every convex function $g$, $g(E[X]) \leq E[g(X)]$.
10. [fact:4] The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
11. [fact:4] This identity shows that the variance of the sum $X + Y$ equals the sum of the individual variances $\text{Va…
12. [fact:2] The correlation coefficient is the covariance divided by the product of the standard deviations, and it alway…
13. [fact:2] If $\sigma_X$ and $\sigma_Y$ denote the standard deviations of $X$ and $Y$, then the correlation coefficient …
14. [fact:2] Thus, the correlation coefficient is always bounded between $-1$ and $1$.
15. [link] Finally, expectation interacts in a fundamental way with convex functions.
16. [fact:3] By Jensen's inequality, for every convex function $g$, $g(E[X]) \leq E[g(X)]$.
17. [fact:3] In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is less than or …
18. [fact:3] This inequality holds for every convex function $g$, completing the core relationships among expectation, var…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 15) → reparo 1 (15 removida) → checagem FAIL (frases new: 12) → reparo 2 (12 removida) → checagem PASS.
- reparo 1, frase 15 "Because of this normalization by the product of the standard deviations, the value of $\rho$ satisfies $-1 \l…": removida
- reparo 2, frase 12 "Understanding how the covariance term enters the variance of a sum leads naturally to a normalized measure of…": removida

### Página 2: Estimators (prose, atendida)

Fatos declarados:

1. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
2. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.
3. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.

> A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$, given the statistic $T(X)$, does not depend on $\theta$. In other words, once the value of the sufficient statistic is known, the conditional distribution of the observed sample $X$ given $T(X) = t$ is free of the parameter $\theta$. Expressed in terms of conditional distributions, the distribution of $X \mid T(X) = t$ remains the same regardless of the value of $\theta$. Thus, conditioning on $T(X)$ removes any dependence of the sample's conditional distribution on the parameter $\theta$. Having stated when a statistic is sufficient for a parameter, we now turn to a method for estimating parameters. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. Specifically, if a distribution depends on parameters $\theta_1, \dots, \theta_k$, one sets the sample moments equal to the corresponding population moments, which depend on those parameters. Solving this system of equations for the parameters yields the method of moments estimators. In this way, the parameters are estimated directly from the match between the sample moments and the corresponding population moments. While the method of moments provides a way to obtain estimators, a specific estimator may still be biased, as in the case of the sample standard deviation. The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. In notation, if $S^2$ denotes the sample variance with denominator $n - 1$, then the sample standard deviation is $S = \sqrt{S^2}$. When $S$ is used to estimate the population standard deviation $\sigma$, it is a biased estimator of $\sigma$. That is, taking the square root of the sample variance with denominator $n - 1$ yields an estimator $S$ that is biased for the population standard deviation $\sigma$. Together, these facts describe how estimators are characterized by sufficiency, constructed by the method of moments, and subject to bias in the case of the sample standard deviation.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$…
2. [fact:1] In other words, once the value of the sufficient statistic is known, the conditional distribution of the obse…
3. [fact:1] Expressed in terms of conditional distributions, the distribution of $X \mid T(X) = t$ remains the same regar…
4. [fact:1] Thus, conditioning on $T(X)$ removes any dependence of the sample's conditional distribution on the parameter…
5. [link] Having stated when a statistic is sufficient for a parameter, we now turn to a method for estimating paramete…
6. [fact:2] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
7. [fact:2] Specifically, if a distribution depends on parameters $\theta_1, \dots, \theta_k$, one sets the sample moment…
8. [fact:2] Solving this system of equations for the parameters yields the method of moments estimators.
9. [fact:2] In this way, the parameters are estimated directly from the match between the sample moments and the correspo…
10. [fact:2,3] While the method of moments provides a way to obtain estimators, a specific estimator may still be biased, as…
11. [fact:3] The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased e…
12. [fact:3] In notation, if $S^2$ denotes the sample variance with denominator $n - 1$, then the sample standard deviatio…
13. [fact:3] When $S$ is used to estimate the population standard deviation $\sigma$, it is a biased estimator of $\sigma$.
14. [fact:3] That is, taking the square root of the sample variance with denominator $n - 1$ yields an estimator $S$ that …
15. [link] Together, these facts describe how estimators are characterized by sufficiency, constructed by the method of …

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 12) → reparo 1 (12 reescrita) → checagem PASS.
- reparo 1, frase 12 "In notation, if $S^2 = \frac{1}{n-1}\sum_{i=1}^n (X_i - \bar{X})^2$ is the sample variance with denominator $…": reescrita como "In notation, if $S^2$ denotes the sample variance with denominator $n - 1$, then the sample standard deviatio…"

### Página 3: Expectation (derivation, atendida)

Fatos declarados:

1. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
2. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.
3. Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.
4. Independent variables have zero covariance, but zero covariance does not imply independence.

> The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. In formal notation, for a continuous random variable $X$ with probability density $f(x)$, this expectation is written as follows.
>
> $$
> E[X] = \int_{-\infty}^{\infty} x f(x) \, dx
> $$
>
> Here, the integral extends over the entire real line, multiplying each value $x$ by the probability density at $x$. This integral representation provides the foundation for working with expectations of continuous random variables. Expectation is linear: $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. That is, the expectation of a linear combination of two random variables equals the same linear combination of their individual expectations.
>
> $$
> E[aX + bY] = aE[X] + bE[Y]
> $$
>
> Because this holds for any constants $a$ and $b$, scaling a random variable by a constant scales its expectation by that same constant, and adding two scaled random variables yields the sum of their scaled expectations. Linearity is central to the study of expectation because it allows expectations of combined quantities to be broken down into simpler parts. Turning from expectation to variance, we have a related scaling property. For constants $a$ and $b$, $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, so adding a constant does not change the variance.
>
> $$
> \mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)
> $$
>
> In other words, multiplying a random variable by a constant $a$ multiplies its variance by the square of that constant, $a^2$. Meanwhile, shifting the random variable by adding a constant $b$ leaves the variance completely unchanged. Thus, only the multiplicative factor $a$ affects the variance, while the additive constant $b$ has no effect. Finally, we consider how two random variables relate to one another through independence and covariance. Independent variables have zero covariance, but zero covariance does not imply independence. In other words, if two random variables are independent, their covariance is necessarily zero. However, observing that two random variables have zero covariance is not enough to conclude that they are independent. Therefore, independence guarantees zero covariance, whereas the converse does not hold in general.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The expectation of a continuous random variable is the integral over the whole real line of $x$ times the pro…
2. [fact:2] In formal notation, for a continuous random variable $X$ with probability density $f(x)$, this expectation is…
3. [fact:2] $$ E[X] = \int_{-\infty}^{\infty} x f(x) \, dx $$
4. [fact:2] Here, the integral extends over the entire real line, multiplying each value $x$ by the probability density a…
5. [link] This integral representation provides the foundation for working with expectations of continuous random varia…
6. [fact:3] Expectation is linear: $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
7. [fact:3] That is, the expectation of a linear combination of two random variables equals the same linear combination o…
8. [fact:3] $$ E[aX + bY] = aE[X] + bE[Y] $$
9. [fact:3] Because this holds for any constants $a$ and $b$, scaling a random variable by a constant scales its expectat…
10. [fact:3] Linearity is central to the study of expectation because it allows expectations of combined quantities to be …
11. [link] Turning from expectation to variance, we have a related scaling property.
12. [fact:1] For constants $a$ and $b$, $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, so adding a constant does not change…
13. [fact:1] $$ \mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X) $$
14. [fact:1] In other words, multiplying a random variable by a constant $a$ multiplies its variance by the square of that…
15. [fact:1] Meanwhile, shifting the random variable by adding a constant $b$ leaves the variance completely unchanged.
16. [fact:1] Thus, only the multiplicative factor $a$ affects the variance, while the additive constant $b$ has no effect.
17. [link] Finally, we consider how two random variables relate to one another through independence and covariance.
18. [fact:4] Independent variables have zero covariance, but zero covariance does not imply independence.
19. [fact:4] In other words, if two random variables are independent, their covariance is necessarily zero.
20. [fact:4] However, observing that two random variables have zero covariance is not enough to conclude that they are ind…
21. [fact:4] Therefore, independence guarantees zero covariance, whereas the converse does not hold in general.

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 4: Supremum (prose, atendida)

Fatos declarados:

1. If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.
2. The supremum of a set need not belong to the set; the open interval (0, 1) has supremum 1.
3. A set has at most one supremum.
4. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.

> Suppose $A$ and $B$ are sets such that $A$ is non-empty, $A$ is contained in $B$, and $B$ is bounded above. Under these conditions, the supremum of $A$ is less than or equal to the supremum of $B$. In formal notation, if $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, then $\sup A \leq \sup B$. This relationship shows that enlarging a bounded-above set cannot decrease its supremum. Conversely, passing to a non-empty subset $A$ of a bounded-above set $B$ yields a supremum $\sup A$ that does not exceed $\sup B$. Because $A \subseteq B$, the supremum of $B$ serves as a bound that $\sup A$ cannot surpass. The supremum of a set need not belong to the set itself. As a concrete instance, the open interval $(0, 1)$ has supremum $1$. In symbols, $\sup (0, 1) = 1$, even though $1 \notin (0, 1)$. This example demonstrates that the supremum of a set can lie outside the set. Thus, when we determine the supremum of a set, we cannot assume that the value is one of its elements. The open interval $(0, 1)$ illustrates this distinction clearly, since its supremum $1$ is not contained in $(0, 1)$. A set has at most one supremum. In other words, if a set possesses a supremum, that supremum is unique. There cannot be two distinct values that both serve as the supremum of the same set. This uniqueness allows us to speak of the supremum of a set, rather than a supremum, whenever it exists. In notation, we may write $\sup A$ for the single supremum of a set $A$ without ambiguity. Finally, consider a non-empty set $A$ that is bounded below. The infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we denote the set of negatives by $-A = \{-a : a \in A\}$, this relation is written as $\inf A = -\sup(-A)$. Equivalently, $\sup(-A) = -\inf A$ for any non-empty set $A$ that is bounded below. This identity connects the infimum of $A$ directly to the supremum of $-A$ by negating the elements of $A$ and taking the negative of the resulting supremum.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Suppose $A$ and $B$ are sets such that $A$ is non-empty, $A$ is contained in $B$, and $B$ is bounded above.
2. [fact:1] Under these conditions, the supremum of $A$ is less than or equal to the supremum of $B$.
3. [fact:1] In formal notation, if $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, then $\sup A \leq \sup …
4. [fact:1] This relationship shows that enlarging a bounded-above set cannot decrease its supremum.
5. [fact:1] Conversely, passing to a non-empty subset $A$ of a bounded-above set $B$ yields a supremum $\sup A$ that does…
6. [fact:1] Because $A \subseteq B$, the supremum of $B$ serves as a bound that $\sup A$ cannot surpass.
7. [fact:2] The supremum of a set need not belong to the set itself.
8. [fact:2] As a concrete instance, the open interval $(0, 1)$ has supremum $1$.
9. [fact:2] In symbols, $\sup (0, 1) = 1$, even though $1 \notin (0, 1)$.
10. [fact:2] This example demonstrates that the supremum of a set can lie outside the set.
11. [fact:2] Thus, when we determine the supremum of a set, we cannot assume that the value is one of its elements.
12. [fact:2] The open interval $(0, 1)$ illustrates this distinction clearly, since its supremum $1$ is not contained in $…
13. [fact:3] A set has at most one supremum.
14. [fact:3] In other words, if a set possesses a supremum, that supremum is unique.
15. [fact:3] There cannot be two distinct values that both serve as the supremum of the same set.
16. [fact:3] This uniqueness allows us to speak of the supremum of a set, rather than a supremum, whenever it exists.
17. [fact:3] In notation, we may write $\sup A$ for the single supremum of a set $A$ without ambiguity.
18. [fact:4] Finally, consider a non-empty set $A$ that is bounded below.
19. [fact:4] The infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$.
20. [fact:4] If we denote the set of negatives by $-A = \{-a : a \in A\}$, this relation is written as $\inf A = -\sup(-A)…
21. [fact:4] Equivalently, $\sup(-A) = -\inf A$ for any non-empty set $A$ that is bounded below.
22. [fact:4] This identity connects the infimum of $A$ directly to the supremum of $-A$ by negating the elements of $A$ an…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: It is the sum of its values weighted by their probabilities: \(E[X] = \sum_i x_i p(x_i)\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is the covariance divided by the product of the standard deviations, and it ranges from −1 to 1.
- **ACCEPT** (factual, páginas [1]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: g(E[X]) ≤ E[g(X)]
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y)
- **ACCEPT** (factual, páginas [2]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: The conditional distribution of the sample given the statistic does not depend on the parameter.
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: It equates the sample moments to the corresponding population moments and solves the resulting equations for the parameters.
- **ACCEPT** (factual, páginas [2]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\). Adding a constant does not change the variance.
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: \(\displaystyle E[X]=\int_{-\infty}^{\infty} x f(x)\,dx\), where \(f(x)\) is the probability density of \(X\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the linearity property of expectation? Resposta do filtro: For any constants \(a\) and \(b\), \(E[aX+bY]=aE[X]+bE[Y]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [4]). Pergunta: If a non-empty set A is a subset of a bounded-above set B, how does the supremum of A relate to the supremum of B? Resposta do filtro: \(\sup A \leq \sup B\).
- **ACCEPT** (factual, páginas [4]). Pergunta: Does the supremum of a set always have to be an element of the set, and what is an example? Resposta do filtro: No. The open interval \((0,1)\) has supremum \(1\), even though \(1\notin(0,1)\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How many suprema can a set have? Resposta do filtro: A set has at most one supremum.
- **ACCEPT** (factual, páginas [4]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: \(\inf A = -\sup(-A)\).

## synth_en_mixed_20260915_021 (shallow)

### Página 1: Expectation (derivation, atendida)

Fatos declarados:

1. The variance is the expectation of the squared deviation from the mean.
2. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.
3. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).

> The variance is the expectation of the squared deviation from the mean. For a random variable $X$ with mean $\mu$, this quantity is written as $\text{Var}(X) = E[(X - \mu)^2]$.
>
> $$
> \text{Var}(X) = E[(X - \mu)^2]
> $$
>
> In other words, the variance is the expected value of the square of the difference between the random variable and its mean. To examine how two random variables behave together, we next consider the variance of their sum. The variance of a sum of two random variables $X$ and $Y$ is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
>
> $$
> \text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
> $$
>
> This formula states that the variance of the sum equals the sum of the individual variances plus twice the covariance between the two variables. Thus, the covariance term captures the joint contribution of $X$ and $Y$ to the variance of their sum. This leads naturally to a scaled measure of that relationship, the correlation coefficient. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. Denoting the correlation coefficient by $\rho$, the covariance by $\text{Cov}(X, Y)$, and the standard deviations by $\sigma_X$ and $\sigma_Y$, this relationship is expressed as $\rho = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$.
>
> $$
> -1 \le \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y} \le 1
> $$
>
> In other words, dividing the covariance by the product of the two standard deviations yields a value bounded below by $-1$ and above by $1$. Together, these three facts connect the expectation of squared deviations, the variance of a sum, and the bounded correlation coefficient.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The variance is the expectation of the squared deviation from the mean.
2. [fact:1] For a random variable $X$ with mean $\mu$, this quantity is written as $\text{Var}(X) = E[(X - \mu)^2]$.
3. [fact:1] $$ \text{Var}(X) = E[(X - \mu)^2] $$
4. [fact:1] In other words, the variance is the expected value of the square of the difference between the random variabl…
5. [link] To examine how two random variables behave together, we next consider the variance of their sum.
6. [fact:3] The variance of a sum of two random variables $X$ and $Y$ is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(…
7. [fact:3] $$ \text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y) $$
8. [fact:3] This formula states that the variance of the sum equals the sum of the individual variances plus twice the co…
9. [fact:3] Thus, the covariance term captures the joint contribution of $X$ and $Y$ to the variance of their sum.
10. [fact:2] This leads naturally to a scaled measure of that relationship, the correlation coefficient.
11. [fact:2] The correlation coefficient is the covariance divided by the product of the standard deviations, and it alway…
12. [fact:2] Denoting the correlation coefficient by $\rho$, the covariance by $\text{Cov}(X, Y)$, and the standard deviat…
13. [fact:2] $$ -1 \le \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y} \le 1 $$
14. [fact:2] In other words, dividing the covariance by the product of the two standard deviations yields a value bounded …
15. [link] Together, these three facts connect the expectation of squared deviations, the variance of a sum, and the bou…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Expectation (table, atendida)

Fatos declarados:

1. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
2. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
3. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].

> For constants $a$ and $b$, the variance of the linear transformation $aX + b$ satisfies $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant $b$ does not change the variance. Scaling the random variable $X$ by a constant $a$ multiplies its variance by $a^2$, while shifting $aX$ by $b$ leaves the variance unchanged. In particular, when $a = 1$, this relation gives $\text{Var}(X + b) = \text{Var}(X)$, which restates that adding a constant has no effect on the variance. This property is central to the study of how linear transformations affect dispersion. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Using $E$ for expectation, this means that the covariance of $X$ and $Y$ is $E[(X - E[X])(Y - E[Y])]$. Equivalently, one takes the deviation $X - E[X]$ of $X$ from its mean and the deviation $Y - E[Y]$ of $Y$ from its mean, multiplies them together, and then takes the expectation of that product.
>
> | Concept | Statement or Formula | Key Feature |
> | :--- | :--- | :--- |
> | Variance of $aX + b$ | $\text{Var}(aX + b) = a^2 \text{Var}(X)$ | Adding a constant $b$ does not change the variance |
> | Covariance of $X$ and $Y$ | $E[(X - E[X])(Y - E[Y])]$ | Expectation of the product of each variable's deviation from its mean |
> | Jensen's inequality | $g(E[X]) \le E[g(X)]$ | Holds for every convex function $g$ |
>
> Finally, expectation interacts with convex functions through a fundamental inequality. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is less than or equal to the expectation of $g(X)$. This relation holds universally whenever $g$ is convex, comparing the function evaluated at the mean with the mean of the transformed variable.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] For constants $a$ and $b$, the variance of the linear transformation $aX + b$ satisfies $\text{Var}(aX + b) =…
2. [fact:1] Scaling the random variable $X$ by a constant $a$ multiplies its variance by $a^2$, while shifting $aX$ by $b…
3. [fact:1] In particular, when $a = 1$, this relation gives $\text{Var}(X + b) = \text{Var}(X)$, which restates that add…
4. [link] This property is central to the study of how linear transformations affect dispersion.
5. [fact:2] The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean.
6. [fact:2] Using $E$ for expectation, this means that the covariance of $X$ and $Y$ is $E[(X - E[X])(Y - E[Y])]$.
7. [fact:2] Equivalently, one takes the deviation $X - E[X]$ of $X$ from its mean and the deviation $Y - E[Y]$ of $Y$ fro…
8. [fact:1,2,3] | Concept | Statement or Formula | Key Feature | | :--- | :--- | :--- | | Variance of $aX + b$ | $\text{Var}(…
9. [link] Finally, expectation interacts with convex functions through a fundamental inequality.
10. [fact:3] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
11. [fact:3] In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is less than or …
12. [fact:3] This relation holds universally whenever $g$ is convex, comparing the function evaluated at the mean with the…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 5) → reparo 1 (5 removida) → checagem PASS.
- reparo 1, frase 5 "Whereas variance describes the spread of a single variable, covariance captures how two variables vary togeth…": removida

### Página 3: Expectation (prose, atendida)

Fatos declarados:

1. Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.
2. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
3. Independent variables have zero covariance, but zero covariance does not imply independence.

> The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In other words, each possible value that the variable can take is multiplied by the probability of that value, and those products are summed together. If $X$ denotes a discrete random variable taking values $x$ with probabilities $P(X = x)$, its expectation $E[X]$ is given by $\sum_x x P(X = x)$. This weighted sum expresses the expectation directly in terms of the values of the variable and their corresponding probabilities. A central property of expectation is that it is linear. Specifically, for any random variables $X$ and $Y$ and any constants $a$ and $b$, the expectation satisfies $E[aX + bY] = aE[X] + bE[Y]$. Stated in words, the expectation of a linear combination of random variables equals the same linear combination of their individual expectations. Setting $b = 0$ shows that scaling a variable by a constant $a$ scales its expectation by $a$, giving $E[aX] = aE[X]$. Setting $a = 1$ and $b = 1$ shows that the expectation of a sum is the sum of the expectations, giving $E[X + Y] = E[X] + E[Y]$. When considering two random variables together, independence and covariance are connected in only one direction. Independent variables have zero covariance, but zero covariance does not imply independence. That is, if two random variables are independent, their covariance is necessarily equal to zero. However, observing that two variables have zero covariance is not enough to conclude that they are independent. Knowing that covariance is zero therefore does not guarantee independence between the variables.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. [fact:2] In other words, each possible value that the variable can take is multiplied by the probability of that value…
3. [fact:2] If $X$ denotes a discrete random variable taking values $x$ with probabilities $P(X = x)$, its expectation $E…
4. [fact:2] This weighted sum expresses the expectation directly in terms of the values of the variable and their corresp…
5. [fact:1] A central property of expectation is that it is linear.
6. [fact:1] Specifically, for any random variables $X$ and $Y$ and any constants $a$ and $b$, the expectation satisfies $…
7. [fact:1] Stated in words, the expectation of a linear combination of random variables equals the same linear combinati…
8. [fact:1] Setting $b = 0$ shows that scaling a variable by a constant $a$ scales its expectation by $a$, giving $E[aX] …
9. [fact:1] Setting $a = 1$ and $b = 1$ shows that the expectation of a sum is the sum of the expectations, giving $E[X +…
10. [fact:3] When considering two random variables together, independence and covariance are connected in only one directi…
11. [fact:3] Independent variables have zero covariance, but zero covariance does not imply independence.
12. [fact:3] That is, if two random variables are independent, their covariance is necessarily equal to zero.
13. [fact:3] However, observing that two variables have zero covariance is not enough to conclude that they are independen…
14. [fact:3] Knowing that covariance is zero therefore does not guarantee independence between the variables.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Expectation (list, atendida)

Fatos declarados:

1. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.
2. By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].
3. By Chebyshev's inequality, the probability that X deviates from its mean by at least t, for positive t, is at most Var(X) divided by t².

> Expectation is a central concept in the study of random variables. For a continuous random variable $X$ with probability density $f(x)$, the expectation of $X$ is the integral over the whole real line of $x$ times the probability density. In formal notation, this expectation is written as $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$. In other words, multiplying each value $x$ by the probability density at $x$ and integrating across all real numbers yields the expectation of the continuous random variable. When another random variable $Y$ is also present, the expectation of $X$ can be expressed through the conditional expectation of $X$ given $Y$. By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$: $E[X] = E[E[X \mid Y]]$. This identity relates the overall expectation of $X$ directly to the expectation of its conditional expectation. The key points of this section can be summarized as follows:
>
> - The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density, $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$.
> - By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectation of $X$ given $Y$, written $E[X] = E[E[X \mid Y]]$.
> - By Chebyshev's inequality, for any positive $t$, the probability that $X$ deviates from its mean by at least $t$ is at most $\operatorname{Var}(X)$ divided by $t^2$.
>
> Finally, Chebyshev's inequality gives an upper bound on how far a random variable $X$ can deviate from its mean. For any positive $t$, the probability that $X$ deviates from its mean $E[X]$ by at least $t$ is at most $\operatorname{Var}(X)$ divided by $t^2$. In symbols, this bound is stated as $P(|X - E[X]| \ge t) \le \frac{\operatorname{Var}(X)}{t^2}$ for $t > 0$. Together, these three results describe how expectation is computed for a continuous random variable, how it behaves under conditioning, and how deviations from the mean are bounded.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Expectation is a central concept in the study of random variables.
2. [fact:1] For a continuous random variable $X$ with probability density $f(x)$, the expectation of $X$ is the integral …
3. [fact:1] In formal notation, this expectation is written as $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$.
4. [fact:1] In other words, multiplying each value $x$ by the probability density at $x$ and integrating across all real …
5. [fact:2] When another random variable $Y$ is also present, the expectation of $X$ can be expressed through the conditi…
6. [fact:2] By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of …
7. [fact:2] This identity relates the overall expectation of $X$ directly to the expectation of its conditional expectati…
8. [link] The key points of this section can be summarized as follows:
9. [fact:1] - The expectation of a continuous random variable is the integral over the whole real line of $x$ times the p…
10. [fact:2] - By the law of total expectation, the expectation of $X$ equals the expectation of the conditional expectati…
11. [fact:3] - By Chebyshev's inequality, for any positive $t$, the probability that $X$ deviates from its mean by at leas…
12. [fact:3] Finally, Chebyshev's inequality gives an upper bound on how far a random variable $X$ can deviate from its me…
13. [fact:3] For any positive $t$, the probability that $X$ deviates from its mean $E[X]$ by at least $t$ is at most $\ope…
14. [fact:3] In symbols, this bound is stated as $P(|X - E[X]| \ge t) \le \frac{\operatorname{Var}(X)}{t^2}$ for $t > 0$.
15. [link] Together, these three results describe how expectation is computed for a continuous random variable, how it b…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: The variance is the expectation of the squared deviation from the mean: \(\mathrm{Var}(X)=E[(X-\mu)^2]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is the covariance divided by the product of the standard deviations, and it ranges from −1 to 1, inclusive.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y)
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\). Adding a constant does not change the variance.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: \(E[(X - E[X])(Y - E[Y])]\)
- **ACCEPT** (factual, páginas [2]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: \(g(E[X]) \le E[g(X)]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the linearity property of expectation? Resposta do filtro: For any random variables \(X\) and \(Y\) and constants \(a\) and \(b\), \(E[aX+bY]=aE[X]+bE[Y]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: Multiply each possible value by its probability, then sum the products: \(E[X] = \sum_x xP(X=x)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables always have zero covariance, but zero covariance does not mean they are independent.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: The expectation is \(E[X] = \int_{-\infty}^{\infty} x f(x)\,dx\), the integral of each value \(x\) times its probability density over the whole real line.
- **ACCEPT** (factual, páginas [4]). Pergunta: What does the law of total expectation state about the relationship between the expectation of X and the conditional expectation of X given Y? Resposta do filtro: The expectation of X equals the expectation of the conditional expectation of X given Y: \(E[X] = E[E[X \mid Y]]\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What bound does Chebyshev's inequality give on the probability that X is at least a positive distance t away from its mean? Resposta do filtro: \(P(|X-E[X]| \ge t) \le \frac{\operatorname{Var}(X)}{t^2}\), for \(t>0\).

## synth_en_mixed_20260915_022 (dense)

### Página 1: Cauchy sequences (list, atendida)

Fatos declarados:

1. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
2. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
3. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
4. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.

> Cauchy sequences appear in several settings, and their behavior reveals important features of convergence.
>
> - By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every $\epsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set.
> - In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$.
> - By the Cauchy criterion for series, a series converges if and only if, for every $\epsilon > 0$, there is an index beyond which any sum of consecutive terms has absolute value less than $\epsilon$.
> - Consecutive differences tending to zero is not enough for a sequence to be Cauchy, and the partial sums of the harmonic series provide a counterexample.
>
> To see how these ideas fit together, we can examine each one in turn. First, the Cauchy criterion for uniform convergence characterizes when a sequence of functions $(f_n)$ converges uniformly on a given set. Specifically, uniform convergence on the set holds if and only if, for every $\epsilon > 0$, there exists an index $N$ such that for all $n, m \ge N$ and every $x$ in the set, $|f_n(x) - f_m(x)| < \epsilon$. Notice that the same index $N$ must work simultaneously for all $x$ in the set. Next, a Cauchy sequence need not converge within the space of rational numbers $\mathbb{Q}$. There exist Cauchy sequences in $\mathbb{Q}$ that have no limit in $\mathbb{Q}$. The decimal approximations of $\sqrt{2}$ form such a sequence of rational numbers that fails to converge in $\mathbb{Q}$. For series, the Cauchy criterion gives a corresponding condition for convergence. A series converges if and only if, for every $\epsilon > 0$, there is an index beyond which any finite sum of consecutive terms has absolute value less than $\epsilon$. In other words, once we go far enough along the series, every block of consecutive terms sums to a value within $\epsilon$ of zero. Finally, it is not sufficient for consecutive differences of a sequence to tend to zero in order for the sequence to be Cauchy. Even if the difference between successive terms approaches zero, the sequence may still fail to be Cauchy. The partial sums of the harmonic series illustrate this, serving as a counterexample where consecutive differences tend to zero yet the sequence is not Cauchy.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Cauchy sequences appear in several settings, and their behavior reveals important features of convergence.
2. [fact:1] - By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if an…
3. [fact:2] - In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the…
4. [fact:3] - By the Cauchy criterion for series, a series converges if and only if, for every $\epsilon > 0$, there is a…
5. [fact:4] - Consecutive differences tending to zero is not enough for a sequence to be Cauchy, and the partial sums of …
6. [link] To see how these ideas fit together, we can examine each one in turn.
7. [fact:1] First, the Cauchy criterion for uniform convergence characterizes when a sequence of functions $(f_n)$ conver…
8. [fact:1] Specifically, uniform convergence on the set holds if and only if, for every $\epsilon > 0$, there exists an …
9. [fact:1] Notice that the same index $N$ must work simultaneously for all $x$ in the set.
10. [fact:2] Next, a Cauchy sequence need not converge within the space of rational numbers $\mathbb{Q}$.
11. [fact:2] There exist Cauchy sequences in $\mathbb{Q}$ that have no limit in $\mathbb{Q}$.
12. [fact:2] The decimal approximations of $\sqrt{2}$ form such a sequence of rational numbers that fails to converge in $…
13. [link] For series, the Cauchy criterion gives a corresponding condition for convergence.
14. [fact:3] A series converges if and only if, for every $\epsilon > 0$, there is an index beyond which any finite sum of…
15. [fact:3] In other words, once we go far enough along the series, every block of consecutive terms sums to a value with…
16. [fact:4] Finally, it is not sufficient for consecutive differences of a sequence to tend to zero in order for the sequ…
17. [fact:4] Even if the difference between successive terms approaches zero, the sequence may still fail to be Cauchy.
18. [fact:4] The partial sums of the harmonic series illustrate this, serving as a counterexample where consecutive differ…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Expectation (table, atendida)

Fatos declarados:

1. The variance is the expectation of the squared deviation from the mean.
2. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
3. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
4. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.

> The variance of a random variable $X$ is the expectation of the squared deviation from the mean. In formal notation, $\operatorname{Var}(X) = E[(X - E[X])^2]$. This expression takes the difference between $X$ and its mean $E[X]$, squares that deviation, and then takes the expectation of the result. Variance is central to the study of expectation because it summarizes how $X$ varies around $E[X]$ using a single expected value. When two random variables $X$ and $Y$ are considered together, their covariance is the expectation of the product of each variable's deviation from its mean. Formally, $\operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]$. Rather than squaring the deviation of a single variable, this expectation multiplies the deviation of $X$ from $E[X]$ by the deviation of $Y$ from $E[Y]$. Both variance and covariance are therefore expectations built from deviations around the mean. The variance of a sum of two random variables $X$ and $Y$ is given by $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$. This identity expresses the variance of $X + Y$ in terms of the individual variances $\operatorname{Var}(X)$ and $\operatorname{Var}(Y)$ together with twice their covariance $\operatorname{Cov}(X, Y)$. In other words, $\operatorname{Var}(X + Y)$ combines the expected squared deviations of $X$ and $Y$ from their respective means with twice the expected product of their deviations.
>
> | Concept or Result | Statement | Formula |
> | :--- | :--- | :--- |
> | Variance | Expectation of the squared deviation from the mean | $\operatorname{Var}(X) = E[(X - E[X])^2]$ |
> | Covariance | Expectation of the product of each variable's deviation from its mean | $\operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]$ |
> | Variance of a sum | Variance of $X + Y$ in terms of individual variances and covariance | $\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)$ |
> | Jensen's inequality | Expectation of a convex function compared with the function of the expectation | $g(E[X]) \le E[g(X)]$ |
>
> Finally, Jensen's inequality relates the expectation of a convex function of a random variable to the function evaluated at the expectation. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. This inequality states that applying a convex function $g$ to the mean $E[X]$ yields a value less than or equal to the expectation of $g(X)$. Together, these results show how expectation interacts with deviations, sums, and convex functions.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The variance of a random variable $X$ is the expectation of the squared deviation from the mean.
2. [fact:1] In formal notation, $\operatorname{Var}(X) = E[(X - E[X])^2]$.
3. [fact:1] This expression takes the difference between $X$ and its mean $E[X]$, squares that deviation, and then takes …
4. [fact:1] Variance is central to the study of expectation because it summarizes how $X$ varies around $E[X]$ using a si…
5. [fact:4] When two random variables $X$ and $Y$ are considered together, their covariance is the expectation of the pro…
6. [fact:4] Formally, $\operatorname{Cov}(X, Y) = E[(X - E[X])(Y - E[Y])]$.
7. [fact:4] Rather than squaring the deviation of a single variable, this expectation multiplies the deviation of $X$ fro…
8. [fact:1,4] Both variance and covariance are therefore expectations built from deviations around the mean.
9. [fact:2] The variance of a sum of two random variables $X$ and $Y$ is given by $\operatorname{Var}(X + Y) = \operatorn…
10. [fact:2] This identity expresses the variance of $X + Y$ in terms of the individual variances $\operatorname{Var}(X)$ …
11. [fact:1,2,4] In other words, $\operatorname{Var}(X + Y)$ combines the expected squared deviations of $X$ and $Y$ from thei…
12. [fact:1,2,3,4] | Concept or Result | Statement | Formula | | :--- | :--- | :--- | | Variance | Expectation of the squared de…
13. [fact:3] Finally, Jensen's inequality relates the expectation of a convex function of a random variable to the functio…
14. [fact:3] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
15. [fact:3] This inequality states that applying a convex function $g$ to the mean $E[X]$ yields a value less than or equ…
16. [link] Together, these results show how expectation interacts with deviations, sums, and convex functions.

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 3: Limiting reagent (table, atendida)

Fatos declarados:

1. The percent yield is the actual yield divided by the theoretical yield, multiplied by 100.
2. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product.
3. The amount of a solute in solution is the product of its molar concentration and the volume of the solution.

> The percent yield is the actual yield divided by the theoretical yield, multiplied by $100$. In symbolic form, this relationship is written as $\text{percent yield} = (\text{actual yield} / \text{theoretical yield}) \times 100$. Expressed another way, dividing the actual yield by the theoretical yield gives a fraction, and multiplying that fraction by $100$ converts it into a percentage. In practice, the actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions, and losses while isolating the product. Additionally, physical losses during the isolation of the product remove material that was formed, further lowering the measured output. Together, these three factors explain why the ratio of actual yield to theoretical yield is typically less than one, making the percent yield less than $100$.
>
> | Quantity | Relationship | Contributing Factors or Components |
> | :--- | :--- | :--- |
> | Percent yield | $(\text{actual yield} / \text{theoretical yield}) \times 100$ | Actual yield and theoretical yield |
> | Actual yield | Usually below theoretical yield | Incomplete reactions, side reactions, and isolation losses |
> | Amount of solute | $\text{molar concentration} \times \text{volume of solution}$ | Molar concentration and solution volume |
>
> The amount of a solute in solution is the product of its molar concentration and the volume of the solution. Using standard notation, if $c$ denotes the molar concentration and $V$ denotes the volume of the solution, then the amount of solute $n$ is given by $n = cV$. Equivalently, multiplying the molar concentration of a dissolved species by the total solution volume yields the amount of that solute present.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The percent yield is the actual yield divided by the theoretical yield, multiplied by $100$.
2. [fact:1] In symbolic form, this relationship is written as $\text{percent yield} = (\text{actual yield} / \text{theore…
3. [fact:1] Expressed another way, dividing the actual yield by the theoretical yield gives a fraction, and multiplying t…
4. [fact:2] In practice, the actual yield usually falls below the theoretical yield because of incomplete reactions, side…
5. [fact:2] Additionally, physical losses during the isolation of the product remove material that was formed, further lo…
6. [fact:1,2] Together, these three factors explain why the ratio of actual yield to theoretical yield is typically less th…
7. [fact:1,2,3] | Quantity | Relationship | Contributing Factors or Components | | :--- | :--- | :--- | | Percent yield | $(\…
8. [fact:3] The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
9. [fact:3] Using standard notation, if $c$ denotes the molar concentration and $V$ denotes the volume of the solution, t…
10. [fact:3] Equivalently, multiplying the molar concentration of a dissolved species by the total solution volume yields …

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1, 5, 7, 8, 12, 16) → reparo 1 (1 removida, 5 removida, 7 removida, 8 removida, 12 removida, 16 removida) → checagem PASS.
- reparo 1, frase 1 "Evaluating the outcome of a chemical process requires comparing the quantity of product actually obtained wit…": removida
- reparo 1, frase 5 "This ratio provides a direct measure of how closely the experimental result matches the theoretical expectati…": removida
- reparo 1, frase 7 "When a reaction does not proceed to completion, part of the starting material remains unreacted rather than f…": removida
- reparo 1, frase 8 "Side reactions divert reactants along competing pathways, which reduces the amount converted into the intende…": removida
- reparo 1, frase 12 "When reactants or products are handled in solution, quantifying the dissolved substance depends on two measur…": removida
- reparo 1, frase 16 "By combining this solution relationship with the yield expression, one can track both the quantity of solute …": removida

### Página 4: Estimators (list, atendida)

Fatos declarados:

1. An estimator whose mean squared error tends to zero as the sample size grows is consistent.
2. The standard error of an estimator is the standard deviation of its sampling distribution.
3. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
4. The sample variance with denominator n minus 1 is unbiased; with denominator n it is biased downward.

> An estimator whose mean squared error tends to zero as the sample size grows is consistent. In formal notation, an estimator $\hat{\theta}_n$ of a parameter $\theta$ is consistent when $\text{MSE}(\hat{\theta}_n) \to 0$ as $n \to \infty$. This means that as more observations are collected, the mean squared error of the estimator shrinks toward zero. Alongside consistency, it is also important to describe how much an estimator varies across repeated samples. The standard error of an estimator is the standard deviation of its sampling distribution. If $\hat{\theta}$ denotes an estimator, its standard error $\text{SE}(\hat{\theta})$ is the standard deviation of the distribution of $\hat{\theta}$. In other words, the standard error measures the spread of the sampling distribution of the estimator. Next, we consider the maximum likelihood estimator. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. Formally, if $L(\theta)$ denotes the likelihood function of the observed data as a function of the parameter $\theta$, the maximum likelihood estimator $\hat{\theta}_{\text{MLE}}$ is the value of $\theta$ that maximizes $L(\theta)$. Equivalently, $\hat{\theta}_{\text{MLE}} = \arg\max_{\theta} L(\theta)$ selects the parameter value under which the observed data achieve the highest likelihood. Another central topic in estimation concerns how the sample variance is defined and whether it is unbiased. The sample variance with denominator $n - 1$ is unbiased; with denominator $n$ it is biased downward. Specifically, dividing the sum of squared deviations by $n - 1$ yields an unbiased estimator, whereas dividing by $n$ produces an estimator that is biased downward. Thus, the choice between $n - 1$ and $n$ in the denominator directly determines whether the sample variance is unbiased or biased downward.
>
> - An estimator is consistent if its mean squared error tends to zero as the sample size $n$ grows.
> - The standard error of an estimator is the standard deviation of its sampling distribution.
> - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
> - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ is biased downward.
>
> Together, these four points summarize key concepts regarding consistency, standard error, maximum likelihood estimation, and the bias of the sample variance.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] An estimator whose mean squared error tends to zero as the sample size grows is consistent.
2. [fact:1] In formal notation, an estimator $\hat{\theta}_n$ of a parameter $\theta$ is consistent when $\text{MSE}(\hat…
3. [fact:1] This means that as more observations are collected, the mean squared error of the estimator shrinks toward ze…
4. [link] Alongside consistency, it is also important to describe how much an estimator varies across repeated samples.
5. [fact:2] The standard error of an estimator is the standard deviation of its sampling distribution.
6. [fact:2] If $\hat{\theta}$ denotes an estimator, its standard error $\text{SE}(\hat{\theta})$ is the standard deviatio…
7. [fact:2] In other words, the standard error measures the spread of the sampling distribution of the estimator.
8. [link] Next, we consider the maximum likelihood estimator.
9. [fact:3] The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observe…
10. [fact:3] Formally, if $L(\theta)$ denotes the likelihood function of the observed data as a function of the parameter …
11. [fact:3] Equivalently, $\hat{\theta}_{\text{MLE}} = \arg\max_{\theta} L(\theta)$ selects the parameter value under whi…
12. [link] Another central topic in estimation concerns how the sample variance is defined and whether it is unbiased.
13. [fact:4] The sample variance with denominator $n - 1$ is unbiased; with denominator $n$ it is biased downward.
14. [fact:4] Specifically, dividing the sum of squared deviations by $n - 1$ yields an unbiased estimator, whereas dividin…
15. [fact:4] Thus, the choice between $n - 1$ and $n$ in the denominator directly determines whether the sample variance i…
16. [fact:1] - An estimator is consistent if its mean squared error tends to zero as the sample size $n$ grows.
17. [fact:2] - The standard error of an estimator is the standard deviation of its sampling distribution.
18. [fact:3] - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the obser…
19. [fact:4] - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ …
20. [link] Together, these four points summarize key concepts regarding consistency, standard error, maximum likelihood …

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1, 9) → reparo 1 (1 removida, 9 reescrita) → checagem PASS.
- reparo 1, frase 1 "In statistical inference, several properties and methods are used to evaluate and construct estimators.": removida
- reparo 1, frase 9 "Turning from the properties of estimators to a method for finding them, one widely used approach relies on th…": reescrita como "Next, we consider the maximum likelihood estimator."

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: A sequence of functions \((f_n)\) converges uniformly on a set if and only if, for every \(\epsilon>0\), there is an index \(N\) such that for all \(n,m\ge N\) and every \(x\) in the set, \(|f_n(x)-f_m(x)|<\epsilon\).
- **ACCEPT** (factual, páginas [1]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The decimal approximations of \(\sqrt{2}\) form a Cauchy sequence in \(\mathbb{Q}\) that does not converge in \(\mathbb{Q}\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every \(\epsilon>0\), sufficiently far along the series every finite sum of consecutive terms has absolute value less than \(\epsilon\).
- **ACCEPT** (factual, páginas [1]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series are a counterexample.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: \(\operatorname{Var}(X) = E[(X - E[X])^2]\): the expectation of the squared deviation from the mean.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: \(\operatorname{Var}(X + Y) = \operatorname{Var}(X) + \operatorname{Var}(Y) + 2\operatorname{Cov}(X, Y)\)
- **ACCEPT** (factual, páginas [2]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: g(E[X]) ≤ E[g(X)]
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: \(\operatorname{Cov}(X,Y)=E[(X-E[X])(Y-E[Y])]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How do you calculate percent yield? Resposta do filtro: Percent yield = (actual yield ÷ theoretical yield) × 100.
- **ACCEPT** (factual, páginas [3]). Pergunta: Why is the actual yield typically less than the theoretical yield? Resposta do filtro: Incomplete reactions, side reactions, and losses during product isolation lower the actual yield.
- **ACCEPT** (factual, páginas [3]). Pergunta: How do you calculate the amount of solute in a solution using its molar concentration and volume? Resposta do filtro: Multiply the molar concentration by the volume of the solution: \(n = cV\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What can we conclude about an estimator if its mean squared error approaches zero as the sample size increases? Resposta do filtro: It is consistent.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the standard error of an estimator defined? Resposta do filtro: The standard error of an estimator is the standard deviation of its sampling distribution.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
- **ACCEPT** (factual, páginas [4]). Pergunta: How does the bias of the sample variance depend on whether the denominator is n minus 1 or n? Resposta do filtro: Using denominator \(n - 1\) gives an unbiased sample variance; using \(n\) makes it biased downward.
- **ACCEPT** (multi_hop, páginas [1, 2]). Pergunta: What does the Cauchy criterion for uniform convergence say about when a sequence of functions converges uniformly on a set, and how is the variance defined in terms of expectation? Resposta do filtro: A sequence of functions converges uniformly on a set if and only if, for every \(\epsilon>0\), there is an \(N\) such that for all \(n,m\ge N\) and every \(x\) in the set, \(|f_n(x)-f_m(x)|<\epsilon\). \(\operatorname{Var}(X)=E[(X-E[X])^2]\).
- **ACCEPT** (multi_hop, páginas [2, 3]). Pergunta: What is variance equal to, and how do you calculate percent yield? Resposta do filtro: Variance is the expectation of the squared deviation from the mean: \(\operatorname{Var}(X)=E[(X-E[X])^2]\). Percent yield is \((\text{actual yield}/\text{theoretical yield})\times 100\).
- **ACCEPT** (multi_hop, páginas [3, 4]). Pergunta: How is percent yield calculated, and when is an estimator consistent? Resposta do filtro: Percent yield is \((\text{actual yield} / \text{theoretical yield}) \times 100\). An estimator is consistent when its mean squared error tends to zero as the sample size grows.

## synth_en_mixed_20260915_023 (shallow)

### Página 1: Estimators (table, atendida)

Fatos declarados:

1. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
2. By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).
3. An estimator whose mean squared error tends to zero as the sample size grows is consistent.
4. An estimator is unbiased when its expectation equals the parameter being estimated.

> An estimator is unbiased when its expectation equals the parameter being estimated. In formal notation, if $\hat{\theta}$ is an estimator of a parameter $\theta$, then $\hat{\theta}$ is unbiased when $E[\hat{\theta}] = \theta$. Stated differently, the expected value of an unbiased estimator matches the true parameter value rather than differing from it. This property provides a direct way to compare an estimator's expectation with the target parameter. Another key property concerns how an estimator behaves as the sample size increases. An estimator whose mean squared error tends to zero as the sample size grows is consistent. If $\hat{\theta}_n$ denotes an estimator based on a sample of size $n$, this condition means that the mean squared error of $\hat{\theta}_n$ approaches $0$ as $n$ grows. In other words, as more observations are included in the sample, the mean squared error shrinks toward zero, which establishes consistency. When working with the sample mean specifically, its variance follows a simple formula. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2 / n$. If $\bar{X}$ represents the sample mean of $n$ independent and identically distributed observations each having variance $\sigma^2$, then $\operatorname{Var}(\bar{X}) = \sigma^2 / n$. Notice that as the sample size $n$ grows, the ratio $\sigma^2 / n$ decreases, which connects naturally to how estimator behavior changes with sample size.
>
> | Property or Rule | Formal Statement |
> | --- | --- |
> | Unbiasedness | $E[\hat{\theta}] = \theta$ |
> | Consistency | Mean squared error of $\hat{\theta}_n$ tends to $0$ as $n$ grows |
> | Variance of the sample mean | $\operatorname{Var}(\bar{X}) = \sigma^2 / n$ for $n$ i.i.d. observations with variance $\sigma^2$ |
> | Invariance of maximum likelihood | If $\hat{\theta}$ is the MLE of $\theta$, then $g(\hat{\theta})$ is the MLE of $g(\theta)$ |
>
> Beyond expectation, variance, and mean squared error, maximum likelihood estimators satisfy an invariance property under transformations. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. Thus, whenever $\hat{\theta}$ is the maximum likelihood estimator for $\theta$, applying a function $g$ directly to $\hat{\theta}$ yields the maximum likelihood estimator $g(\hat{\theta})$ for the transformed parameter $g(\theta)$. Together, these four results characterize unbiasedness, consistency, the variance of the sample mean, and the invariance of maximum likelihood.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] An estimator is unbiased when its expectation equals the parameter being estimated.
2. [fact:4] In formal notation, if $\hat{\theta}$ is an estimator of a parameter $\theta$, then $\hat{\theta}$ is unbiase…
3. [fact:4] Stated differently, the expected value of an unbiased estimator matches the true parameter value rather than …
4. [fact:4] This property provides a direct way to compare an estimator's expectation with the target parameter.
5. [link] Another key property concerns how an estimator behaves as the sample size increases.
6. [fact:3] An estimator whose mean squared error tends to zero as the sample size grows is consistent.
7. [fact:3] If $\hat{\theta}_n$ denotes an estimator based on a sample of size $n$, this condition means that the mean sq…
8. [fact:3] In other words, as more observations are included in the sample, the mean squared error shrinks toward zero, …
9. [link] When working with the sample mean specifically, its variance follows a simple formula.
10. [fact:1] The variance of the sample mean of $n$ independent and identically distributed observations with variance $\s…
11. [fact:1] If $\bar{X}$ represents the sample mean of $n$ independent and identically distributed observations each havi…
12. [fact:1] Notice that as the sample size $n$ grows, the ratio $\sigma^2 / n$ decreases, which connects naturally to how…
13. [fact:1,2,3,4] | Property or Rule | Formal Statement | | --- | --- | | Unbiasedness | $E[\hat{\theta}] = \theta$ | | Consist…
14. [fact:2] Beyond expectation, variance, and mean squared error, maximum likelihood estimators satisfy an invariance pro…
15. [fact:2] By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, t…
16. [fact:2] Thus, whenever $\hat{\theta}$ is the maximum likelihood estimator for $\theta$, applying a function $g$ direc…
17. [fact:1,2,3,4] Together, these four results characterize unbiasedness, consistency, the variance of the sample mean, and the…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Estimators (derivation, atendida)

Fatos declarados:

1. The sample variance with denominator n minus 1 is unbiased; with denominator n it is biased downward.
2. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.
3. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.

> When estimating the population variance $\sigma^2$ from a sample of size $n$, the choice of denominator determines whether the estimator is unbiased. The sample variance with denominator $n - 1$, denoted $s^2$, is an unbiased estimator of the population variance.
>
> $$
> E[s^2] = \sigma^2
> $$
>
> By contrast, the sample variance with denominator $n$, denoted $\hat{\sigma}^2$, is biased downward.
>
> $$ E[\hat{\sigma}^2] < \sigma^2 $$
>
> Using $n - 1$ in the denominator corrects this downward bias. A related estimator is the sample standard deviation, $s$, which is defined as the square root of the sample variance with denominator $n - 1$.
>
> $$
> s = \sqrt{s^2}
> $$
>
> Although $s^2$ is unbiased for $\sigma^2$, the sample standard deviation $s$ is a biased estimator of the population standard deviation $\sigma$.
>
> $$
> E[s] \neq \sigma
> $$
>
> Thus, unbiasedness for the variance does not carry over to its square root. Beyond examining the bias of specific estimators, we can also construct estimators systematically using the method of moments. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. For a $k$-th moment, this procedure sets the sample moment $m_k$ equal to the population moment $\mu_k(\theta)$ expressed in terms of the unknown parameter $\theta$.
>
> $$
> m_k = \mu_k(\theta)
> $$
>
> Equating the sample moments to the corresponding population moments gives a system of equations. Solving these equations for the parameters yields the method of moments estimators.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] When estimating the population variance $\sigma^2$ from a sample of size $n$, the choice of denominator deter…
2. [fact:1] The sample variance with denominator $n - 1$, denoted $s^2$, is an unbiased estimator of the population varia…
3. [fact:1] $$ E[s^2] = \sigma^2 $$
4. [fact:1] By contrast, the sample variance with denominator $n$, denoted $\hat{\sigma}^2$, is biased downward.
5. [fact:1] $$ E[\hat{\sigma}^2] < \sigma^2 $$
6. [fact:1] Using $n - 1$ in the denominator corrects this downward bias.
7. [fact:2] A related estimator is the sample standard deviation, $s$, which is defined as the square root of the sample …
8. [fact:2] $$ s = \sqrt{s^2} $$
9. [fact:1,2] Although $s^2$ is unbiased for $\sigma^2$, the sample standard deviation $s$ is a biased estimator of the pop…
10. [fact:2] $$ E[s] \neq \sigma $$
11. [fact:1,2] Thus, unbiasedness for the variance does not carry over to its square root.
12. [fact:3] Beyond examining the bias of specific estimators, we can also construct estimators systematically using the m…
13. [fact:3] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
14. [fact:3] For a $k$-th moment, this procedure sets the sample moment $m_k$ equal to the population moment $\mu_k(\theta…
15. [fact:3] $$ m_k = \mu_k(\theta) $$
16. [fact:3] Equating the sample moments to the corresponding population moments gives a system of equations.
17. [fact:3] Solving these equations for the parameters yields the method of moments estimators.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1, 6, 7, 13, 19) → reparo 1 (1 removida, 6 reescrita, 7 removida, 13 removida, 19 reescrita) → checagem PASS.
- reparo 1, frase 1 "Estimators allow us to approximate unknown population quantities from observed data.": removida
- reparo 1, frase 6 "$$ E[\hat{\sigma}^2] = \frac{n - 1}{n} \sigma^2 < \sigma^2 $$": reescrita como "$$ E[\hat{\sigma}^2] < \sigma^2 $$"
- reparo 1, frase 7 "Because $\hat{\sigma}^2 = \frac{n - 1}{n} s^2$, dividing by $n$ instead of $n - 1$ systematically underestima…": removida
- reparo 1, frase 13 "Taking the square root of an unbiased estimator of the variance does not yield an unbiased estimator of the s…": removida
- reparo 1, frase 19 "By matching as many sample moments to population moments as there are unknown parameters, we obtain a system …": reescrita como "Equating the sample moments to the corresponding population moments gives a system of equations."

### Página 3: Estimators (list, atendida)

Fatos declarados:

1. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
2. The sample mean is an unbiased estimator of the population mean.
3. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.

> In this section, we examine three foundational ideas concerning estimators, their bias, and their variance.
>
> - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
> - The sample mean is an unbiased estimator of the population mean.
> - By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
>
> The first concept addresses how to choose a parameter value based on the data at hand. Specifically, the maximum likelihood estimator $\hat{\theta}$ is the parameter value $\theta$ that maximizes the likelihood function $L(\theta; x)$ of the observed data $x$. In other words, among all possible parameter values, the maximum likelihood estimator selects the one under which the likelihood function of the observed data attains its highest value. We can express this relationship as $\hat{\theta} = \arg\max_{\theta} L(\theta; x)$. Moving from how an estimator is chosen to how it behaves on average, we consider the sample mean. The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$. This means that the expected value of the sample mean equals the population mean, which is written as $E[\bar{X}] = \mu$. Because its expectation matches the target parameter, the sample mean does not systematically overestimate or underestimate the population mean. Finally, we turn to a result that relates unbiasedness to variance reduction. By the Rao-Blackwell theorem, if $\hat{\theta}$ is an unbiased estimator of $\theta$ and $T$ is a sufficient statistic, then the conditional expectation $E[\hat{\theta} \mid T]$ is also an unbiased estimator of $\theta$ with smaller or equal variance. In formal terms, $E[E[\hat{\theta} \mid T]] = \theta$ and $\text{Var}(E[\hat{\theta} \mid T]) \le \text{Var}(\hat{\theta})$. Thus, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while ensuring that the variance does not increase.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] In this section, we examine three foundational ideas concerning estimators, their bias, and their variance.
2. [fact:1] - The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the obser…
3. [fact:2] - The sample mean is an unbiased estimator of the population mean.
4. [fact:3] - By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient stati…
5. [link] The first concept addresses how to choose a parameter value based on the data at hand.
6. [fact:1] Specifically, the maximum likelihood estimator $\hat{\theta}$ is the parameter value $\theta$ that maximizes …
7. [fact:1] In other words, among all possible parameter values, the maximum likelihood estimator selects the one under w…
8. [fact:1] We can express this relationship as $\hat{\theta} = \arg\max_{\theta} L(\theta; x)$.
9. [link] Moving from how an estimator is chosen to how it behaves on average, we consider the sample mean.
10. [fact:2] The sample mean $\bar{X}$ is an unbiased estimator of the population mean $\mu$.
11. [fact:2] This means that the expected value of the sample mean equals the population mean, which is written as $E[\bar…
12. [fact:2] Because its expectation matches the target parameter, the sample mean does not systematically overestimate or…
13. [link] Finally, we turn to a result that relates unbiasedness to variance reduction.
14. [fact:3] By the Rao-Blackwell theorem, if $\hat{\theta}$ is an unbiased estimator of $\theta$ and $T$ is a sufficient …
15. [fact:3] In formal terms, $E[E[\hat{\theta} \mid T]] = \theta$ and $\text{Var}(E[\hat{\theta} \mid T]) \le \text{Var}(…
16. [fact:3] Thus, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while ensuring that…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1) → reparo 1 (1 removida) → checagem PASS.
- reparo 1, frase 1 "Statistical inference relies on estimators to draw conclusions about unknown quantities from observed data.": removida

### Página 4: Estimators (table, atendida)

Fatos declarados:

1. The standard error of an estimator is the standard deviation of its sampling distribution.
2. The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter.
3. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.

> The standard error of an estimator is the standard deviation of its sampling distribution. In other words, if an estimator $\hat{\theta}$ has a sampling distribution, its standard error is the standard deviation of that distribution, written $\text{SE}(\hat{\theta}) = \text{SD}(\hat{\theta})$. Because it is a standard deviation, the standard error characterizes the spread of the estimator's sampling distribution. This quantity is central to the study of estimators. Turning from spread alone to overall distance from the target, the mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. Formally, for an estimator $\hat{\theta}$ and a parameter $\theta$, the mean squared error is given by $\text{MSE}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2]$. Thus, the mean squared error evaluates the expected value of $(\hat{\theta} - \theta)^2$ rather than the standard deviation of $\hat{\theta}$ itself.
>
> | Concept | Definition | Notation |
> | --- | --- | --- |
> | Standard error | Standard deviation of the estimator's sampling distribution | $\text{SE}(\hat{\theta}) = \text{SD}(\hat{\theta})$ |
> | Mean squared error | Expectation of the squared difference between the estimator and the parameter | $\text{MSE}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2]$ |
> | Sufficiency | Conditional distribution of the sample given the statistic does not depend on the parameter | $P(X \mid T(X), \theta) = P(X \mid T(X))$ |
>
> A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. If $X$ denotes the sample, $T(X)$ denotes the statistic, and $\theta$ denotes the parameter, this condition means that the conditional distribution of $X$ given $T(X)$ is free of $\theta$. In this way, once the value of the sufficient statistic $T(X)$ is known, the distribution of the sample $X$ carries no dependence on $\theta$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The standard error of an estimator is the standard deviation of its sampling distribution.
2. [fact:1] In other words, if an estimator $\hat{\theta}$ has a sampling distribution, its standard error is the standar…
3. [fact:1] Because it is a standard deviation, the standard error characterizes the spread of the estimator's sampling d…
4. [link] This quantity is central to the study of estimators.
5. [fact:2] Turning from spread alone to overall distance from the target, the mean squared error of an estimator is the …
6. [fact:2] Formally, for an estimator $\hat{\theta}$ and a parameter $\theta$, the mean squared error is given by $\text…
7. [fact:1,2] Thus, the mean squared error evaluates the expected value of $(\hat{\theta} - \theta)^2$ rather than the stan…
8. [fact:1,2,3] | Concept | Definition | Notation | | --- | --- | --- | | Standard error | Standard deviation of the estimato…
9. [fact:3] A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statisti…
10. [fact:3] If $X$ denotes the sample, $T(X)$ denotes the statistic, and $\theta$ denotes the parameter, this condition m…
11. [fact:3] In this way, once the value of the sufficient statistic $T(X)$ is known, the distribution of the sample $X$ c…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: \(\sigma^2/n\)
- **ACCEPT** (factual, páginas [1]). Pergunta: If theta-hat is the maximum likelihood estimator of theta, what does the invariance of maximum likelihood say about the maximum likelihood estimator of g(theta)? Resposta do filtro: \(g(\hat{\theta})\) is the maximum likelihood estimator of \(g(\theta)\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What can we conclude about an estimator if its mean squared error approaches zero as the sample size increases? Resposta do filtro: It is consistent.
- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 2). Pergunta: What makes an estimator unbiased? Resposta do filtro: Its expectation equals the parameter being estimated: \(E[\hat{\theta}] = \theta\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the bias of the sample variance depend on whether the denominator is n minus 1 or n? Resposta do filtro: With denominator \(n-1\), the sample variance is unbiased; with denominator \(n\), it is biased downward.
- **ACCEPT** (factual, páginas [2]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: It estimates parameters by equating sample moments to the corresponding population moments and solving the resulting equations.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The parameter value that maximizes the likelihood function of the observed data.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is the sample mean unbiased when estimating the population mean? Resposta do filtro: Yes. The sample mean is an unbiased estimator of the population mean.
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Rao-Blackwell theorem say about taking the conditional expectation of an unbiased estimator given a sufficient statistic? Resposta do filtro: It is an unbiased estimator with smaller or equal variance.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the standard error of an estimator defined? Resposta do filtro: The standard error of an estimator is the standard deviation of its sampling distribution.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the mean squared error of an estimator defined? Resposta do filtro: The mean squared error is the expectation of the squared difference between the estimator and the parameter: \(\mathrm{MSE}(\hat{\theta}) = E[(\hat{\theta}-\theta)^2]\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic is sufficient when the conditional distribution of the sample given the statistic does not depend on the parameter.

## synth_en_mixed_20260915_024 (dense)

### Página 1: Expectation (derivation, atendida)

Fatos declarados:

1. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
2. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.
3. Independent variables have zero covariance, but zero covariance does not imply independence.

> The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. In formal notation, if $X$ is a continuous random variable with probability density $f(x)$, its expectation $E[X]$ is given by the following integral.
>
> $$
> E[X] = \int_{-\infty}^{\infty} x f(x) \, dx
> $$
>
> Here, the integration runs over the entire real line from minus infinity to infinity, weighting each value $x$ by its probability density $f(x)$. This integral summarizes how expectation is defined for a continuous random variable. When we consider two random variables $X$ and $Y$, we can examine the variance of their sum, $X + Y$. The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. In other words, the variance of the sum of $X$ and $Y$ equals the sum of their individual variances plus twice their covariance.
>
> $$
> \text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
> $$
>
> This expression shows how the variance of $X + Y$ depends on both the individual variances $\text{Var}(X)$ and $\text{Var}(Y)$ and the covariance term $2\text{Cov}(X, Y)$. The covariance term in the variance of a sum leads naturally to the relationship between independence and covariance. Independent variables have zero covariance, but zero covariance does not imply independence. That is, if $X$ and $Y$ are independent, then $\text{Cov}(X, Y) = 0$. Substituting $\text{Cov}(X, Y) = 0$ into the formula for the variance of a sum gives $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y)$. However, the converse does not hold, because knowing that $\text{Cov}(X, Y) = 0$ is not enough to conclude that $X$ and $Y$ are independent.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The expectation of a continuous random variable is the integral over the whole real line of $x$ times the pro…
2. [fact:2] In formal notation, if $X$ is a continuous random variable with probability density $f(x)$, its expectation $…
3. [fact:2] $$ E[X] = \int_{-\infty}^{\infty} x f(x) \, dx $$
4. [fact:2] Here, the integration runs over the entire real line from minus infinity to infinity, weighting each value $x…
5. [fact:2] This integral summarizes how expectation is defined for a continuous random variable.
6. [link] When we consider two random variables $X$ and $Y$, we can examine the variance of their sum, $X + Y$.
7. [fact:1] The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
8. [fact:1] In other words, the variance of the sum of $X$ and $Y$ equals the sum of their individual variances plus twic…
9. [fact:1] $$ \text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y) $$
10. [fact:1] This expression shows how the variance of $X + Y$ depends on both the individual variances $\text{Var}(X)$ an…
11. [link] The covariance term in the variance of a sum leads naturally to the relationship between independence and cov…
12. [fact:3] Independent variables have zero covariance, but zero covariance does not imply independence.
13. [fact:3] That is, if $X$ and $Y$ are independent, then $\text{Cov}(X, Y) = 0$.
14. [fact:1,3] Substituting $\text{Cov}(X, Y) = 0$ into the formula for the variance of a sum gives $\text{Var}(X + Y) = \te…
15. [fact:3] However, the converse does not hold, because knowing that $\text{Cov}(X, Y) = 0$ is not enough to conclude th…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Supremum (list, atendida)

Fatos declarados:

1. A set has at most one supremum.
2. The rationals lack the least-upper-bound property: there are non-empty subsets of Q bounded above that have no supremum in Q.
3. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.
4. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.

> The concept of a supremum is central to the study of ordered sets. A set has at most one supremum. In other words, if a set possesses a supremum, that supremum is unique. Suppose a set $S$ has two suprema, $u$ and $v$. Since a set has at most one supremum, we must have $u = v$. Thus, we can speak of the supremum of a set whenever it exists, writing $\sup S$ without ambiguity. However, not every ordered system guarantees that a supremum exists. The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above that have no supremum in $\mathbb{Q}$. Even when a non-empty subset of $\mathbb{Q}$ has an upper bound in $\mathbb{Q}$, there may be no least upper bound within $\mathbb{Q}$ itself. This shows that being non-empty and bounded above is not enough to ensure a supremum in the rational numbers.
>
> - A set has at most one supremum, so $\sup A$ is unique when it exists.
> - The rationals $\mathbb{Q}$ lack the least-upper-bound property, because some non-empty subsets of $\mathbb{Q}$ that are bounded above have no supremum in $\mathbb{Q}$.
> - The infimum of a set $A$, written $\inf A$, is the greatest of the lower bounds of $A$, meaning the greatest number less than or equal to every element of $A$.
> - For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$, that is, $\inf A = -\sup(-A)$.
>
> Alongside the supremum, we consider the infimum of a set $A$. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. If $m$ is a lower bound of $A$, then $m \le a$ for all $a \in A$, and $\inf A$ is the largest such $m$. This notion is directly connected to the supremum through negation. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. Writing $-A = \{-a : a \in A\}$, this relationship is expressed as $\inf A = -\sup(-A)$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The concept of a supremum is central to the study of ordered sets.
2. [fact:1] A set has at most one supremum.
3. [fact:1] In other words, if a set possesses a supremum, that supremum is unique.
4. [fact:1] Suppose a set $S$ has two suprema, $u$ and $v$.
5. [fact:1] Since a set has at most one supremum, we must have $u = v$.
6. [fact:1] Thus, we can speak of the supremum of a set whenever it exists, writing $\sup S$ without ambiguity.
7. [fact:2] However, not every ordered system guarantees that a supremum exists.
8. [fact:2] The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above …
9. [fact:2] Even when a non-empty subset of $\mathbb{Q}$ has an upper bound in $\mathbb{Q}$, there may be no least upper …
10. [fact:2] This shows that being non-empty and bounded above is not enough to ensure a supremum in the rational numbers.
11. [fact:1] - A set has at most one supremum, so $\sup A$ is unique when it exists.
12. [fact:2] - The rationals $\mathbb{Q}$ lack the least-upper-bound property, because some non-empty subsets of $\mathbb{…
13. [fact:4] - The infimum of a set $A$, written $\inf A$, is the greatest of the lower bounds of $A$, meaning the greates…
14. [fact:3] - For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by th…
15. [link] Alongside the supremum, we consider the infimum of a set $A$.
16. [fact:4] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
17. [fact:4] If $m$ is a lower bound of $A$, then $m \le a$ for all $a \in A$, and $\inf A$ is the largest such $m$.
18. [fact:3] This notion is directly connected to the supremum through negation.
19. [fact:3] For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the …
20. [fact:3] Writing $-A = \{-a : a \in A\}$, this relationship is expressed as $\inf A = -\sup(-A)$.

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 5, 21) → reparo 1 (5 reescrita, 21 removida) → checagem PASS.
- reparo 1, frase 5 "Since $u$ is a supremum of $S$, it is at least as large as every other upper bound, and since $v$ is also a s…": reescrita como "Since a set has at most one supremum, we must have $u = v$."
- reparo 1, frase 21 "Because $A$ is non-empty and bounded below, $-A$ is non-empty and bounded above, so taking the negative of $\…": removida

### Página 3: Limiting reagent (prose, atendida)

Fatos declarados:

1. The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
2. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.
3. The excess reagent remains at the end of the reaction, which explains leftover material in the vessel.
4. Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments.

> When a reaction involves a solute dissolved in a solution, determining how much of that substance is present requires knowing both its concentration and the volume used. Specifically, the amount of a solute in solution is the product of its molar concentration and the volume of the solution. In symbolic form, if $n$ denotes the amount of solute, $c$ denotes its molar concentration, and $V$ denotes the volume of the solution, this relationship is written as $n = cV$. Because the amount of solute depends directly on both factors, increasing either the molar concentration or the volume increases the amount of solute available, provided the other factor does not decrease proportionally. Conversely, two solutions with different concentrations and different volumes can still contain the exact same amount of solute if the product $cV$ is the same in both cases. Thus, neither the concentration alone nor the volume alone determines the amount of a solute in solution; only their product does. Once the reagents are combined and the reaction proceeds, the total quantity of matter in a closed system remains accounted for. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. Using $m_{\text{products}}$ for the mass of the products formed, $m_{\text{leftover}}$ for the mass of the leftover reagent, and $m_{\text{initial}}$ for the total mass of the initial reagents, this conservation relationship is expressed as $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. Furthermore, if any reagent remains unconsumed at the end, the mass of the products formed is strictly less than the total mass of the initial reagents by an amount equal to $m_{\text{leftover}}$. The presence of that leftover mass is directly tied to which reagent is in excess. The excess reagent remains at the end of the reaction, which explains leftover material in the vessel. Because the excess reagent is not completely consumed when the reaction finishes, it persists in the reaction vessel alongside the products that were formed. Consequently, the leftover reagent accounts for the difference between the total mass of the initial reagents and the mass of the products formed in a closed system. Understanding why material remains in the vessel therefore comes down to recognizing that the excess reagent is still present after the reaction has ended. Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments. In other words, no substance is inherently the limiting reagent by virtue of its chemical identity alone. Instead, whether a given reagent is limiting or in excess is fixed entirely by the amounts of the reagents brought together in a particular experiment. As a result, changing the amounts mixed in a new experiment with the very same substances can reverse which reagent is limiting and which reagent remains as leftover material at the end.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] When a reaction involves a solute dissolved in a solution, determining how much of that substance is present …
2. [fact:1] Specifically, the amount of a solute in solution is the product of its molar concentration and the volume of …
3. [fact:1] In symbolic form, if $n$ denotes the amount of solute, $c$ denotes its molar concentration, and $V$ denotes t…
4. [fact:1] Because the amount of solute depends directly on both factors, increasing either the molar concentration or t…
5. [fact:1] Conversely, two solutions with different concentrations and different volumes can still contain the exact sam…
6. [fact:1] Thus, neither the concentration alone nor the volume alone determines the amount of a solute in solution; onl…
7. [fact:2] Once the reagents are combined and the reaction proceeds, the total quantity of matter in a closed system rem…
8. [fact:2] In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagen…
9. [fact:2] Using $m_{\text{products}}$ for the mass of the products formed, $m_{\text{leftover}}$ for the mass of the le…
10. [fact:2] Furthermore, if any reagent remains unconsumed at the end, the mass of the products formed is strictly less t…
11. [fact:3] The presence of that leftover mass is directly tied to which reagent is in excess.
12. [fact:3] The excess reagent remains at the end of the reaction, which explains leftover material in the vessel.
13. [fact:3] Because the excess reagent is not completely consumed when the reaction finishes, it persists in the reaction…
14. [fact:2,3] Consequently, the leftover reagent accounts for the difference between the total mass of the initial reagents…
15. [fact:3] Understanding why material remains in the vessel therefore comes down to recognizing that the excess reagent …
16. [fact:4] Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same re…
17. [fact:4] In other words, no substance is inherently the limiting reagent by virtue of its chemical identity alone.
18. [fact:4] Instead, whether a given reagent is limiting or in excess is fixed entirely by the amounts of the reagents br…
19. [fact:3,4] As a result, changing the amounts mixed in a new experiment with the very same substances can reverse which r…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 17) → reparo 1 (17 removida) → checagem FAIL (frases new: 10) → reparo 2 (10 removida) → checagem PASS.
- reparo 1, frase 17 "Finally, it is important to recognize what determines which substance is consumed first and which remains in …": removida
- reparo 2, frase 10 "It follows from this relation that the mass of the products formed cannot exceed the total mass of the initia…": removida

### Página 4: Cauchy sequences (derivation, atendida)

Fatos declarados:

1. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
2. In R every Cauchy sequence converges; this is equivalent to the completeness of R.
3. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
4. Every convergent sequence in R is Cauchy.

> Every convergent sequence in $\mathbb{R}$ is Cauchy. This property is central to the study of convergence in $\mathbb{R}$. In $\mathbb{R}$ every Cauchy sequence converges; this is equivalent to the completeness of $\mathbb{R}$. Together, these two facts establish that in $\mathbb{R}$ a sequence converges if and only if it is Cauchy. The same type of condition extends to series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that for all $n > m \ge N$,
>
> $$
> \left|\sum_{k=m+1}^{n} a_k\right| < \varepsilon
> $$
>
> Whenever this condition holds, the series converges, and conversely, every convergent series satisfies this bound for every positive $\varepsilon$. A corresponding criterion applies to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. Stated symbolically, for every $\varepsilon > 0$ there exists an index $N$ such that for all $n, m \ge N$ and every $x$ in the set,
>
> $$
> |f_n(x) - f_m(x)| < \varepsilon
> $$
>
> Thus, uniform convergence on a set is equivalent to the existence of a single index beyond which the difference $|f_n(x) - f_m(x)|$ remains less than $\varepsilon$ for every $x$ in that set.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] Every convergent sequence in $\mathbb{R}$ is Cauchy.
2. [link] This property is central to the study of convergence in $\mathbb{R}$.
3. [fact:2] In $\mathbb{R}$ every Cauchy sequence converges; this is equivalent to the completeness of $\mathbb{R}$.
4. [fact:2,4] Together, these two facts establish that in $\mathbb{R}$ a sequence converges if and only if it is Cauchy.
5. [fact:3] The same type of condition extends to series.
6. [fact:3] By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, ther…
7. [fact:3] In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that for all $n > m \ge N$,
8. [fact:3] $$ \left|\sum_{k=m+1}^{n} a_k\right| < \varepsilon $$
9. [fact:3] Whenever this condition holds, the series converges, and conversely, every convergent series satisfies this b…
10. [fact:1] A corresponding criterion applies to sequences of functions on a set.
11. [fact:1] By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and …
12. [fact:1] Stated symbolically, for every $\varepsilon > 0$ there exists an index $N$ such that for all $n, m \ge N$ and…
13. [fact:1] $$ |f_n(x) - f_m(x)| < \varepsilon $$
14. [fact:1] Thus, uniform convergence on a set is equivalent to the existence of a single index beyond which the differen…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y)
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: The expectation is \(E[X] = \int_{-\infty}^{\infty} x f(x)\,dx\), where \(f(x)\) is the probability density.
- **ACCEPT** (factual, páginas [1]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not imply independence.
- **ACCEPT** (factual, páginas [2]). Pergunta: How many suprema can a set have? Resposta do filtro: At most one.
- **ACCEPT** (factual, páginas [2]). Pergunta: Do the rational numbers have the least-upper-bound property, meaning every non-empty subset of Q that is bounded above has a supremum in Q? Resposta do filtro: No. The rationals lack the least-upper-bound property: some non-empty subsets of ℚ that are bounded above have no supremum in ℚ.
- **ACCEPT** (factual, páginas [2]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: \(\inf A = -\sup(-A)\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A lower bound is a number less than or equal to every element of \(A\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How do you calculate the amount of solute in a solution using its molar concentration and volume? Resposta do filtro: \(n = cV\): multiply the molar concentration by the solution volume.
- **ACCEPT** (factual, páginas [3]). Pergunta: In a closed system, what is the relationship between the total mass of the starting reagents and the combined mass of the products and any remaining reagent? Resposta do filtro: In a closed system, the total mass of the starting reagents equals the combined mass of the products and any remaining reagent.
- **ACCEPT** (factual, páginas [3]). Pergunta: Why is there leftover material in the vessel after a reaction? Resposta do filtro: The excess reagent is not completely consumed, so it remains in the vessel after the reaction ends.
- **ACCEPT** (factual, páginas [3]). Pergunta: What determines which reagent is the limiting reagent in a reaction, and can a given reaction have different limiting reagents across different experiments? Resposta do filtro: The amounts of the reagents mixed determine which one is limiting. The same reaction can have different limiting reagents in different experiments if the amounts mixed change.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: A sequence of functions converges uniformly on a set if and only if, for every \(\varepsilon>0\), there exists an index \(N\) such that for all \(n,m\ge N\) and every \(x\) in the set, \(|f_n(x)-f_m(x)|<\varepsilon\).
- **ACCEPT** (factual, páginas [4]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in \(\mathbb{R}\) converges; this is equivalent to the completeness of \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every positive \(\varepsilon\), there is an index \(N\) such that for all \(n>m\ge N\), \(\left|\sum_{k=m+1}^{n} a_k\right|<\varepsilon\).
- **ACCEPT** (factual, páginas [4]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in ℝ is Cauchy.
- **ACCEPT** (multi_hop, páginas [1, 2]). Pergunta: What is the variance of a sum, and how many suprema can a set have? Resposta do filtro: \(\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)+2\mathrm{Cov}(X,Y)\). A set has at most one supremum.
- **ACCEPT** (multi_hop, páginas [2, 3]). Pergunta: How many suprema can a set have, and how is the amount of a solute in a solution determined from its molar concentration and the volume of the solution? Resposta do filtro: A set has at most one supremum. The amount of solute is its molar concentration multiplied by the solution volume: \(n=cV\).
- **ACCEPT** (multi_hop, páginas [3, 4]). Pergunta: How do you determine the amount of a solute in a solution, and what does the Cauchy criterion for uniform convergence state about when a sequence of functions converges uniformly on a set? Resposta do filtro: The amount of solute is its molar concentration multiplied by the solution’s volume: \(n=cV\). A sequence of functions converges uniformly on a set if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that for all \(n,m\ge N\) and every \(x\) in the set, \(|f_n(x)-f_m(x)|<\varepsilon\).

## synth_en_mixed_20260915_025 (shallow)

### Página 1: Cauchy sequences (derivation, atendida)

Fatos declarados:

1. Every closed subset of a complete metric space is itself complete with the same metric.
2. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.
3. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.

> Let $(X, d)$ be a complete metric space, and let $F \subseteq X$ be a closed subset. Equipped with the same metric $d$, the subset $F$ is itself a complete metric space. Indeed, if $(x_n)$ is a Cauchy sequence in $F$, then $(x_n)$ is also a Cauchy sequence in $X$. Because $(X, d)$ is complete, $(x_n)$ converges to a limit $x \in X$. Since $F$ is closed in $X$ and every term $x_n$ belongs to $F$, this limit $x$ must belong to $F$. Thus $(x_n)$ converges in $F$, which shows that $(F, d)$ is complete. Turning to the condition for a sequence to be Cauchy, having consecutive differences tend to zero is not enough. In symbols, a sequence $(s_n)$ can satisfy the following limit without being a Cauchy sequence.
>
> $$
> \lim_{n \to \infty} |s_{n+1} - s_n| = 0
> $$
>
> The partial sums of the harmonic series provide a counterexample to this condition. For this sequence, the $n$-th partial sum $H_n$ is given by the following formula, and the difference between consecutive terms tends to zero as $n$ grows.
>
> $$
> H_n = \sum_{k=1}^{n} \frac{1}{k}
> $$
>
> Nevertheless, the sequence $(H_n)$ is not Cauchy. Even when a sequence is genuinely Cauchy, it need not converge within the space where its terms lie. In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$. The decimal approximations of the square root of 2 form such a sequence. Each term in this sequence of decimal approximations is a rational number, and the sequence itself is Cauchy. However, this sequence does not converge in $\mathbb{Q}$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Let $(X, d)$ be a complete metric space, and let $F \subseteq X$ be a closed subset.
2. [fact:1] Equipped with the same metric $d$, the subset $F$ is itself a complete metric space.
3. [fact:1] Indeed, if $(x_n)$ is a Cauchy sequence in $F$, then $(x_n)$ is also a Cauchy sequence in $X$.
4. [fact:1] Because $(X, d)$ is complete, $(x_n)$ converges to a limit $x \in X$.
5. [fact:1] Since $F$ is closed in $X$ and every term $x_n$ belongs to $F$, this limit $x$ must belong to $F$.
6. [fact:1] Thus $(x_n)$ converges in $F$, which shows that $(F, d)$ is complete.
7. [fact:2] Turning to the condition for a sequence to be Cauchy, having consecutive differences tend to zero is not enou…
8. [fact:2] In symbols, a sequence $(s_n)$ can satisfy the following limit without being a Cauchy sequence.
9. [fact:2] $$ \lim_{n \to \infty} |s_{n+1} - s_n| = 0 $$
10. [fact:2] The partial sums of the harmonic series provide a counterexample to this condition.
11. [fact:2] For this sequence, the $n$-th partial sum $H_n$ is given by the following formula, and the difference between…
12. [fact:2] $$ H_n = \sum_{k=1}^{n} \frac{1}{k} $$
13. [fact:2] Nevertheless, the sequence $(H_n)$ is not Cauchy.
14. [fact:3] Even when a sequence is genuinely Cauchy, it need not converge within the space where its terms lie.
15. [fact:3] In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$.
16. [fact:3] The decimal approximations of the square root of 2 form such a sequence.
17. [fact:3] Each term in this sequence of decimal approximations is a rational number, and the sequence itself is Cauchy.
18. [fact:3] However, this sequence does not converge in $\mathbb{Q}$.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 18) → reparo 1 (18 reescrita) → checagem PASS.
- reparo 1, frase 18 "However, its limit is $\sqrt{2}$, which does not belong to $\mathbb{Q}$, so the sequence does not converge in…": reescrita como "However, this sequence does not converge in $\mathbb{Q}$."

### Página 2: Cauchy sequences (derivation, atendida)

Fatos declarados:

1. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
2. In R every Cauchy sequence converges; this is equivalent to the completeness of R.
3. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
4. Every convergent sequence in R is Cauchy.

> A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that for all $m, n \ge N$,
>
> $$
> |a_m - a_n| < \varepsilon.
> $$
>
> This condition captures the idea that the terms of the sequence eventually cluster arbitrarily close to one another. Every convergent sequence in $\mathbb{R}$ is Cauchy. Thus, convergence in $\mathbb{R}$ always implies the Cauchy condition. Conversely, in $\mathbb{R}$ every Cauchy sequence converges, and this property is equivalent to the completeness of $\mathbb{R}$. Combining these two facts, a sequence in $\mathbb{R}$ converges if and only if it is Cauchy. This equivalence is central to the study of real sequences because it characterizes convergence purely in terms of the sequence itself, without needing to identify a limit in advance. The same idea applies directly to infinite series. By the Cauchy criterion for series, a series $\sum a_k$ converges if and only if, for every positive $\varepsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that whenever $m > n \ge N$,
>
> $$
> \left| \sum_{k=n+1}^{m} a_k \right| < \varepsilon.
> $$
>
> Because the difference between two partial sums of a series is a sum of consecutive terms, this criterion states that a series converges if and only if its sequence of partial sums is Cauchy.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two t…
2. [fact:3] In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that for all $m, n \ge N$,
3. [fact:3] $$ |a_m - a_n| < \varepsilon. $$
4. [fact:3] This condition captures the idea that the terms of the sequence eventually cluster arbitrarily close to one a…
5. [fact:4] Every convergent sequence in $\mathbb{R}$ is Cauchy.
6. [fact:4] Thus, convergence in $\mathbb{R}$ always implies the Cauchy condition.
7. [fact:2] Conversely, in $\mathbb{R}$ every Cauchy sequence converges, and this property is equivalent to the completen…
8. [fact:2,4] Combining these two facts, a sequence in $\mathbb{R}$ converges if and only if it is Cauchy.
9. [fact:2,3,4] This equivalence is central to the study of real sequences because it characterizes convergence purely in ter…
10. [link] The same idea applies directly to infinite series.
11. [fact:1] By the Cauchy criterion for series, a series $\sum a_k$ converges if and only if, for every positive $\vareps…
12. [fact:1] In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that whenever $m > n \ge N$,
13. [fact:1] $$ \left| \sum_{k=n+1}^{m} a_k \right| < \varepsilon. $$
14. [fact:1,3] Because the difference between two partial sums of a series is a sum of consecutive terms, this criterion sta…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6) → reparo 1 (6 removida) → checagem PASS.
- reparo 1, frase 6 "If a sequence $(a_n)$ in $\mathbb{R}$ converges to a limit $L$, then its terms eventually lie within $\vareps…": removida

### Página 3: Cauchy sequences (list, atendida)

Fatos declarados:

1. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
2. Every Cauchy sequence of real numbers is bounded.
3. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.

> The study of Cauchy sequences centers on several fundamental properties that describe how these sequences behave and interact with convergence and completeness. In particular, the relationship between a Cauchy sequence and its subsequences provides a direct way to establish convergence for the entire sequence. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. In formal terms, if $(x_n)$ is a Cauchy sequence and $(x_{n_k})$ is a subsequence of $(x_n)$ such that $x_{n_k} \to L$, then $x_n \to L$ as well. This means that once a single subsequence is known to approach a limit, the entire Cauchy sequence must approach that exact same limit. Beyond convergence through subsequences, Cauchy sequences of real numbers also satisfy a basic boundedness property. Every Cauchy sequence of real numbers is bounded. Specifically, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound $M$ such that $|x_n| \le M$ for all $n$. Thus, no Cauchy sequence of real numbers can grow without bound. In the broader setting of complete metric spaces, these ideas connect naturally to the behavior of contractions. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. If $(X, d)$ is a non-empty complete metric space and $T \colon X \to X$ is a contraction, then there is a unique point $x \in X$ satisfying $T(x) = x$. In other words, such a mapping cannot have zero fixed points, nor can it have two or more distinct fixed points. The key points of this section can be summarized as follows:
>
> - If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
> - Every Cauchy sequence of real numbers is bounded.
> - By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
>
> Together, these three results capture the core behavior of Cauchy sequences, their boundedness in the real numbers, and the uniqueness of fixed points for contractions on non-empty complete metric spaces.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of Cauchy sequences centers on several fundamental properties that describe how these sequences beh…
2. [fact:1] In particular, the relationship between a Cauchy sequence and its subsequences provides a direct way to estab…
3. [fact:1] If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
4. [fact:1] In formal terms, if $(x_n)$ is a Cauchy sequence and $(x_{n_k})$ is a subsequence of $(x_n)$ such that $x_{n_…
5. [fact:1] This means that once a single subsequence is known to approach a limit, the entire Cauchy sequence must appro…
6. [fact:2] Beyond convergence through subsequences, Cauchy sequences of real numbers also satisfy a basic boundedness pr…
7. [fact:2] Every Cauchy sequence of real numbers is bounded.
8. [fact:2] Specifically, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound $M$ such that $…
9. [fact:2] Thus, no Cauchy sequence of real numbers can grow without bound.
10. [link] In the broader setting of complete metric spaces, these ideas connect naturally to the behavior of contractio…
11. [fact:3] By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exa…
12. [fact:3] If $(X, d)$ is a non-empty complete metric space and $T \colon X \to X$ is a contraction, then there is a uni…
13. [fact:3] In other words, such a mapping cannot have zero fixed points, nor can it have two or more distinct fixed poin…
14. [link] The key points of this section can be summarized as follows:
15. [fact:1] - If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
16. [fact:2] - Every Cauchy sequence of real numbers is bounded.
17. [fact:3] - By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has e…
18. [fact:1,2,3] Together, these three results capture the core behavior of Cauchy sequences, their boundedness in the real nu…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Cauchy sequences (table, atendida)

Fatos declarados:

1. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
2. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than 1 at each step, is Cauchy.
3. The product of two Cauchy sequences of real numbers is a Cauchy sequence.

> By the Cauchy criterion for uniform convergence, a sequence of functions $(f_n)$ converges uniformly on a set $S$ if and only if, for every $\varepsilon > 0$, there is an index $N$ such that $|f_n(x) - f_m(x)| < \varepsilon$ whenever $n, m \ge N$ and $x \in S$. In other words, the values $f_n(x)$ and $f_m(x)$ become arbitrarily close to each other simultaneously for every $x$ in the set once both indices pass $N$. This equivalence characterizes uniform convergence on a set solely through the mutual closeness of the functions in the sequence. Next, we consider sequences whose consecutive terms move closer together at a steady rate. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor $c < 1$ at each step, is Cauchy. That is, if $|x_{n+1} - x_n| \le c |x_n - x_{n-1}|$ for a fixed $c$ with $0 \le c < 1$, then the sequence $(x_n)$ is a Cauchy sequence. Because the step sizes shrink by at least the factor $c < 1$ at every step, the sequence satisfies the Cauchy property. Finally, the Cauchy property is preserved under multiplication of real sequences. The product of two Cauchy sequences of real numbers is a Cauchy sequence. Specifically, if $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, then the sequence $(a_n b_n)$ formed by their termwise products is also a Cauchy sequence.
>
> | Topic | Condition | Conclusion |
> | --- | --- | --- |
> | Uniform convergence on a set $S$ | For every $\varepsilon > 0$, there is an index $N$ with $|f_n(x) - f_m(x)| < \varepsilon$ for all $n, m \ge N$ and $x \in S$ | The sequence $(f_n)$ converges uniformly on $S$ (and conversely) |
> | Contractive sequence | Distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step | The sequence is Cauchy |
> | Product of real sequences | $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers | The product sequence $(a_n b_n)$ is a Cauchy sequence |
>
> Together, these three results summarize how uniform convergence, contractive steps, and termwise products relate to the Cauchy condition.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] By the Cauchy criterion for uniform convergence, a sequence of functions $(f_n)$ converges uniformly on a set…
2. [fact:1] In other words, the values $f_n(x)$ and $f_m(x)$ become arbitrarily close to each other simultaneously for ev…
3. [fact:1] This equivalence characterizes uniform convergence on a set solely through the mutual closeness of the functi…
4. [fact:2] Next, we consider sequences whose consecutive terms move closer together at a steady rate.
5. [fact:2] A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor $c…
6. [fact:2] That is, if $|x_{n+1} - x_n| \le c |x_n - x_{n-1}|$ for a fixed $c$ with $0 \le c < 1$, then the sequence $(x…
7. [fact:2] Because the step sizes shrink by at least the factor $c < 1$ at every step, the sequence satisfies the Cauchy…
8. [fact:3] Finally, the Cauchy property is preserved under multiplication of real sequences.
9. [fact:3] The product of two Cauchy sequences of real numbers is a Cauchy sequence.
10. [fact:3] Specifically, if $(a_n)$ and $(b_n)$ are Cauchy sequences of real numbers, then the sequence $(a_n b_n)$ form…
11. [fact:1,2,3] | Topic | Condition | Conclusion | | --- | --- | --- | | Uniform convergence on a set $S$ | For every $\varep…
12. [link] Together, these three results summarize how uniform convergence, contractive steps, and termwise products rel…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes. Under the same metric, a closed subset of a complete metric space is complete.
- **ACCEPT** (factual, páginas [1]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series, \(H_n=\sum_{k=1}^{n}\frac{1}{k}\), have consecutive differences tending to zero but are not Cauchy.
- **ACCEPT** (factual, páginas [1]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The decimal approximations of the square root of 2 form a Cauchy sequence of rational numbers that does not converge in \(\mathbb{Q}\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every positive \(\varepsilon\), there is an index \(N\) such that whenever \(m>n\ge N\), \(\left|\sum_{k=n+1}^{m}a_k\right|<\varepsilon\).
- **ACCEPT** (factual, páginas [2]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in \(\mathbb{R}\) converges, and this property is equivalent to the completeness of \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: A sequence \((a_n)\) is Cauchy if, for every \(\varepsilon>0\), there exists an index \(N\) such that \(|a_m-a_n|<\varepsilon\) for all \(m,n\ge N\).
- **ACCEPT** (factual, páginas [2]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ANSWERED_ELSEWHERE** (factual, páginas [3], também respondida pela página 2). Pergunta: If one subsequence of a Cauchy sequence converges, what can we say about the convergence of the entire sequence? Resposta do filtro: The entire Cauchy sequence converges to the same limit as the subsequence.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Banach fixed-point theorem guarantee about a contraction on a non-empty complete metric space? Resposta do filtro: Every contraction of a non-empty complete metric space into itself has exactly one fixed point.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: A sequence of functions \((f_n)\) converges uniformly on \(S\) if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that \(|f_n(x)-f_m(x)|<\varepsilon\) for all \(n,m\ge N\) and \(x\in S\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is a contractive sequence, and is it Cauchy? Resposta do filtro: A contractive sequence has consecutive-term distances that shrink by at least a fixed factor \(c<1\) at each step. It is Cauchy.
- **ACCEPT** (factual, páginas [4]). Pergunta: When two Cauchy sequences of real numbers are multiplied, is the resulting sequence also a Cauchy sequence? Resposta do filtro: Yes. The product of two Cauchy sequences of real numbers is also a Cauchy sequence.

## synth_en_mixed_20260915_026 (dense)

### Página 1: Cauchy sequences (table, atendida)

Fatos declarados:

1. The product of two Cauchy sequences of real numbers is a Cauchy sequence.
2. Every closed subset of a complete metric space is itself complete with the same metric.
3. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.
4. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than 1 at each step, is Cauchy.

> Understanding how Cauchy sequences behave under operations and in different spaces is central to this topic. The product of two Cauchy sequences of real numbers is a Cauchy sequence. If $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then the sequence $(a_n b_n)$ is also Cauchy. In other words, multiplying two Cauchy sequences of real numbers term by term always yields another Cauchy sequence. Beyond algebraic operations on real sequences, completeness also interacts with subsets of metric spaces. Every closed subset of a complete metric space is itself complete with the same metric. Specifically, if $(X, d)$ is a complete metric space and $F \subseteq X$ is closed, then $(F, d)$ is a complete metric space. Thus, restricting the metric of a complete space to any closed subset preserves completeness. While complete spaces and closed subsets preserve completeness, care is needed when checking whether a sequence is Cauchy. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample. Even if $d(x_{n+1}, x_n) \to 0$ as $n \to \infty$, the sequence $(x_n)$ need not be Cauchy. In particular, the sequence of partial sums of the harmonic series has consecutive differences that tend to zero, yet it fails to be a Cauchy sequence. By contrast, a stronger condition on consecutive terms does guarantee the Cauchy property. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step, is Cauchy. That is, if there exists a constant $c$ with $0 < c < 1$ such that $d(x_{n+2}, x_{n+1}) \le c \, d(x_{n+1}, x_n)$ for all $n$, then $(x_n)$ is a Cauchy sequence. Requiring the step-by-step distances to decrease by at least a fixed ratio below $1$ is therefore sufficient to ensure that the sequence is Cauchy.
>
> | Property or Condition | Result |
> | --- | --- |
> | Product of two Cauchy sequences of real numbers | Forms a Cauchy sequence |
> | Closed subset of a complete metric space | Complete with the same metric |
> | Consecutive differences tending to zero | Not sufficient for a sequence to be Cauchy |
> | Contractive sequence (factor less than $1$) | Always a Cauchy sequence |
>
> Together, these results summarize how Cauchy sequences are preserved, how they can fail, and how a contractive condition guarantees them.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Understanding how Cauchy sequences behave under operations and in different spaces is central to this topic.
2. [fact:1] The product of two Cauchy sequences of real numbers is a Cauchy sequence.
3. [fact:1] If $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then the sequence $(a_n b_n)$ is also Cauchy.
4. [fact:1] In other words, multiplying two Cauchy sequences of real numbers term by term always yields another Cauchy se…
5. [link] Beyond algebraic operations on real sequences, completeness also interacts with subsets of metric spaces.
6. [fact:2] Every closed subset of a complete metric space is itself complete with the same metric.
7. [fact:2] Specifically, if $(X, d)$ is a complete metric space and $F \subseteq X$ is closed, then $(F, d)$ is a comple…
8. [fact:2] Thus, restricting the metric of a complete space to any closed subset preserves completeness.
9. [fact:2] While complete spaces and closed subsets preserve completeness, care is needed when checking whether a sequen…
10. [fact:3] Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the ha…
11. [fact:3] Even if $d(x_{n+1}, x_n) \to 0$ as $n \to \infty$, the sequence $(x_n)$ need not be Cauchy.
12. [fact:3] In particular, the sequence of partial sums of the harmonic series has consecutive differences that tend to z…
13. [fact:4] By contrast, a stronger condition on consecutive terms does guarantee the Cauchy property.
14. [fact:4] A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor le…
15. [fact:4] That is, if there exists a constant $c$ with $0 < c < 1$ such that $d(x_{n+2}, x_{n+1}) \le c \, d(x_{n+1}, x…
16. [fact:4] Requiring the step-by-step distances to decrease by at least a fixed ratio below $1$ is therefore sufficient …
17. [fact:1,2,3,4] | Property or Condition | Result | | --- | --- | | Product of two Cauchy sequences of real numbers | Forms a …
18. [link] Together, these results summarize how Cauchy sequences are preserved, how they can fail, and how a contractiv…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Estimators (list, atendida)

Fatos declarados:

1. Consistency means the estimator converges in probability to the parameter as n grows.
2. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
3. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
4. An estimator is unbiased when its expectation equals the parameter being estimated.

> In statistical estimation, several core properties characterize how an estimator behaves relative to the parameter it estimates. An estimator $\hat{\theta}$ is unbiased when its expectation equals the parameter $\theta$ being estimated, which is written as $E[\hat{\theta}] = \theta$. In other words, the expected value of the estimator matches the true parameter value. When this equality holds, the estimator is said to be unbiased for $\theta$. Another key property concerns how the estimator behaves as the sample size $n$ increases. Consistency means that the estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as $n$ grows. Equivalently, as $n$ becomes larger, the estimator approaches the parameter in probability. This asymptotic property describes the behavior of the estimator across increasing sample sizes. For the sample mean $\bar{X}$ specifically, its variance depends on the sample size and the variance of the individual observations. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$, or $\text{Var}(\bar{X}) = \sigma^2 / n$. Because the observations are independent and identically distributed with common variance $\sigma^2$, the variance of their mean scales inversely with $n$. As $n$ grows, the ratio $\sigma^2 / n$ decreases accordingly. A further property relates a statistic to the full sample and the parameter. A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$, given the statistic $T(X)$, does not depend on the parameter $\theta$. That is, once $T(X)$ is given, the conditional distribution of the sample is free of $\theta$. This condition defines what it means for a statistic to be sufficient for $\theta$.
>
> - An estimator $\hat{\theta}$ is unbiased when its expectation equals the parameter $\theta$, so $E[\hat{\theta}] = \theta$.
> - Consistency means the estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as $n$ grows.
> - For $n$ independent and identically distributed observations with variance $\sigma^2$, the variance of the sample mean $\bar{X}$ is $\sigma^2 / n$.
> - A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample given $T(X)$ does not depend on $\theta$.
>
> Together, these four properties summarize unbiasedness, consistency, the variance of the sample mean, and sufficiency for a parameter.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] In statistical estimation, several core properties characterize how an estimator behaves relative to the para…
2. [fact:4] An estimator $\hat{\theta}$ is unbiased when its expectation equals the parameter $\theta$ being estimated, w…
3. [fact:4] In other words, the expected value of the estimator matches the true parameter value.
4. [fact:4] When this equality holds, the estimator is said to be unbiased for $\theta$.
5. [link] Another key property concerns how the estimator behaves as the sample size $n$ increases.
6. [fact:1] Consistency means that the estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as $…
7. [fact:1] Equivalently, as $n$ becomes larger, the estimator approaches the parameter in probability.
8. [fact:1] This asymptotic property describes the behavior of the estimator across increasing sample sizes.
9. [fact:2] For the sample mean $\bar{X}$ specifically, its variance depends on the sample size and the variance of the i…
10. [fact:2] The variance of the sample mean of $n$ independent and identically distributed observations with variance $\s…
11. [fact:2] Because the observations are independent and identically distributed with common variance $\sigma^2$, the var…
12. [fact:2] As $n$ grows, the ratio $\sigma^2 / n$ decreases accordingly.
13. [link] A further property relates a statistic to the full sample and the parameter.
14. [fact:3] A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$…
15. [fact:3] That is, once $T(X)$ is given, the conditional distribution of the sample is free of $\theta$.
16. [fact:3] This condition defines what it means for a statistic to be sufficient for $\theta$.
17. [fact:4] - An estimator $\hat{\theta}$ is unbiased when its expectation equals the parameter $\theta$, so $E[\hat{\the…
18. [fact:1] - Consistency means the estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as $n$ …
19. [fact:2] - For $n$ independent and identically distributed observations with variance $\sigma^2$, the variance of the …
20. [fact:3] - A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample g…
21. [fact:1,2,3,4] Together, these four properties summarize unbiasedness, consistency, the variance of the sample mean, and suf…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 3: Cauchy sequences (prose, atendida)

Fatos declarados:

1. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
2. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
3. Every Cauchy sequence of real numbers is bounded.
4. Every convergent sequence in R is Cauchy.

> A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index $N$ beyond which any two terms are less than $\varepsilon$ apart. In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilon$ whenever $m, n > N$. This condition requires the terms of the sequence to get arbitrarily close to one another as the indices grow large. No matter how small a positive tolerance $\varepsilon$ is chosen, all terms after the threshold index $N$ lie within distance $\varepsilon$ of each other. Thus, the distance between any pair of sufficiently late terms can be made smaller than any given positive number. Every convergent sequence in $\mathbb{R}$ is Cauchy. In this way, convergence in the real numbers always implies the Cauchy property. This fundamental link shows that every sequence with a real limit automatically satisfies the mutual closeness condition of a Cauchy sequence. Every Cauchy sequence of real numbers is bounded. Because the terms of a Cauchy sequence $(a_n)$ eventually stay within any chosen positive distance of one another, the tail of the sequence cannot drift away without bound. Taking $\varepsilon = 1$ in the Cauchy condition gives an index $N$ such that every term $a_n$ with $n > N$ lies within distance $1$ of $a_{N+1}$, which keeps all terms beyond $N$ inside a bounded interval. Since there are only finitely many terms before or at index $N$, the entire sequence is contained within a bounded range. Consequently, no Cauchy sequence in $\mathbb{R}$ can be unbounded. In the rationals, however, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of the square root of $2$. This shows that the Cauchy property alone does not guarantee convergence when the sequence is restricted to $\mathbb{Q}$. Even though the terms become arbitrarily close to each other, the sequence fails to converge within the rational numbers.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] A sequence $(a_n)$ is Cauchy when, for every positive $\varepsilon$, there is an index $N$ beyond which any t…
2. [fact:2] In formal notation, for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilo…
3. [fact:2] This condition requires the terms of the sequence to get arbitrarily close to one another as the indices grow…
4. [fact:2] No matter how small a positive tolerance $\varepsilon$ is chosen, all terms after the threshold index $N$ lie…
5. [fact:2] Thus, the distance between any pair of sufficiently late terms can be made smaller than any given positive nu…
6. [fact:4] Every convergent sequence in $\mathbb{R}$ is Cauchy.
7. [fact:4] In this way, convergence in the real numbers always implies the Cauchy property.
8. [fact:2,4] This fundamental link shows that every sequence with a real limit automatically satisfies the mutual closenes…
9. [fact:3] Every Cauchy sequence of real numbers is bounded.
10. [fact:2,3] Because the terms of a Cauchy sequence $(a_n)$ eventually stay within any chosen positive distance of one ano…
11. [fact:2,3] Taking $\varepsilon = 1$ in the Cauchy condition gives an index $N$ such that every term $a_n$ with $n > N$ l…
12. [fact:3] Since there are only finitely many terms before or at index $N$, the entire sequence is contained within a bo…
13. [fact:3] Consequently, no Cauchy sequence in $\mathbb{R}$ can be unbounded.
14. [fact:1] In the rationals, however, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decim…
15. [fact:1] This shows that the Cauchy property alone does not guarantee convergence when the sequence is restricted to $…
16. [fact:1,2] Even though the terms become arbitrarily close to each other, the sequence fails to converge within the ratio…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 7, 8, 17, 18) → reparo 1 (7 removida, 8 removida, 17 removida, 18 removida) → checagem PASS.
- reparo 1, frase 7 "If a sequence $(a_n)$ of real numbers converges to a limit, its terms eventually gather arbitrarily close to …": removida
- reparo 1, frase 8 "Specifically, for any $\varepsilon > 0$, if the terms are within $\varepsilon / 2$ of the limit beyond some i…": removida
- reparo 1, frase 17 "Each decimal approximation is a rational number, and successive approximations grow arbitrarily close to one …": removida
- reparo 1, frase 18 "Yet the limit of these approximations is $\sqrt{2}$, which does not belong to $\mathbb{Q}$, so the sequence h…": removida

### Página 4: Expectation (list, atendida)

Fatos declarados:

1. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. Independent variables have zero covariance, but zero covariance does not imply independence.
3. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
4. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.

> Expectation is a central concept in the study of random variables. For a discrete random variable $X$, the expectation is the sum of its values weighted by their probabilities. In formal notation, if $X$ takes values $x$ with probabilities $P(X = x)$, then its expectation is $E[X] = \sum_x x P(X = x)$. Each possible value contributes to the sum in proportion to its probability. Thus, the discrete expectation combines every value of the variable with its corresponding probability weight. When turning from discrete to continuous random variables, the sum is replaced by an integral. The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. Using $f(x)$ for the probability density of a continuous random variable $X$, this expectation is written as $E[X] = \int_{-\infty}^{\infty} x f(x) \, dx$. Here, the integration runs over all real values from $-\infty$ to $\infty$, weighting each $x$ by the density $f(x)$. Both the discrete and continuous formulas therefore express expectation by weighting values by their probabilities or probability density.
>
> - For a discrete random variable, $E[X]$ is the sum of its values weighted by their probabilities.
> - For a continuous random variable, $E[X]$ is the integral over the whole real line of $x$ times the probability density.
> - Independent variables have zero covariance, though zero covariance does not imply independence.
> - By Jensen's inequality, $g(E[X]) \le E[g(X)]$ for every convex function $g$.
>
> Independent variables have zero covariance, but zero covariance does not imply independence. In symbols, if $X$ and $Y$ are independent, then $\operatorname{Cov}(X, Y) = 0$. However, knowing that $\operatorname{Cov}(X, Y) = 0$ is not enough to conclude that $X$ and $Y$ are independent. The implication holds in only one direction: independence guarantees zero covariance, whereas zero covariance leaves open whether the variables are independent. Finally, expectation interacts with convex functions in a specific way. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. This inequality compares two quantities: the function $g$ evaluated at the expectation $E[X]$, and the expectation of the transformed variable $g(X)$. For any convex function $g$, the value $g(E[X])$ never exceeds $E[g(X)]$. Together, these results summarize how expectation is computed for discrete and continuous variables, how it behaves for independent variables, and how it relates to convex functions.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Expectation is a central concept in the study of random variables.
2. [fact:1] For a discrete random variable $X$, the expectation is the sum of its values weighted by their probabilities.
3. [fact:1] In formal notation, if $X$ takes values $x$ with probabilities $P(X = x)$, then its expectation is $E[X] = \s…
4. [fact:1] Each possible value contributes to the sum in proportion to its probability.
5. [fact:1] Thus, the discrete expectation combines every value of the variable with its corresponding probability weight.
6. [fact:1,4] When turning from discrete to continuous random variables, the sum is replaced by an integral.
7. [fact:4] The expectation of a continuous random variable is the integral over the whole real line of $x$ times the pro…
8. [fact:4] Using $f(x)$ for the probability density of a continuous random variable $X$, this expectation is written as …
9. [fact:4] Here, the integration runs over all real values from $-\infty$ to $\infty$, weighting each $x$ by the density…
10. [fact:1,4] Both the discrete and continuous formulas therefore express expectation by weighting values by their probabil…
11. [fact:1] - For a discrete random variable, $E[X]$ is the sum of its values weighted by their probabilities.
12. [fact:4] - For a continuous random variable, $E[X]$ is the integral over the whole real line of $x$ times the probabil…
13. [fact:2] - Independent variables have zero covariance, though zero covariance does not imply independence.
14. [fact:3] - By Jensen's inequality, $g(E[X]) \le E[g(X)]$ for every convex function $g$.
15. [fact:2] Independent variables have zero covariance, but zero covariance does not imply independence.
16. [fact:2] In symbols, if $X$ and $Y$ are independent, then $\operatorname{Cov}(X, Y) = 0$.
17. [fact:2] However, knowing that $\operatorname{Cov}(X, Y) = 0$ is not enough to conclude that $X$ and $Y$ are independe…
18. [fact:2] The implication holds in only one direction: independence guarantees zero covariance, whereas zero covariance…
19. [link] Finally, expectation interacts with convex functions in a specific way.
20. [fact:3] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
21. [fact:3] This inequality compares two quantities: the function $g$ evaluated at the expectation $E[X]$, and the expect…
22. [fact:3] For any convex function $g$, the value $g(E[X])$ never exceeds $E[g(X)]$.
23. [fact:1,2,3,4] Together, these results summarize how expectation is computed for discrete and continuous variables, how it b…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 15) → reparo 1 (15 removida) → checagem PASS.
- reparo 1, frase 15 "Expectation also relates to how two random variables vary together through covariance.": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: When two Cauchy sequences of real numbers are multiplied, is the resulting sequence also a Cauchy sequence? Resposta do filtro: Yes. The product of two Cauchy sequences of real numbers is also a Cauchy sequence.
- **ACCEPT** (factual, páginas [1]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes. A closed subset of a complete metric space is complete under the same metric.
- **ACCEPT** (factual, páginas [1]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series have consecutive differences that approach zero but are not Cauchy.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is a contractive sequence, and is it Cauchy? Resposta do filtro: A contractive sequence has consecutive distances that shrink by at least a fixed factor \(c\), where \(0<c<1\): \(d(x_{n+2},x_{n+1}) \le c\,d(x_{n+1},x_n)\) for all \(n\). It is Cauchy.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does consistency mean for an estimator? Resposta do filtro: The estimator converges in probability to the parameter as the sample size grows.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: σ² / n
- **ACCEPT** (factual, páginas [2]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic \(T(X)\) is sufficient for a parameter \(\theta\) when the conditional distribution of the sample given \(T(X)\) does not depend on \(\theta\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What makes an estimator unbiased? Resposta do filtro: An estimator is unbiased when its expectation equals the parameter it estimates: \(E[\hat{\theta}] = \theta\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The decimal approximations of the square root of 2 are an example.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: For every positive ε, there is an index N such that |aₘ − aₙ| < ε whenever m, n > N.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: The sum of its values weighted by their probabilities.
- **ACCEPT** (factual, páginas [4]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not mean they are independent.
- **ACCEPT** (factual, páginas [4]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: g(E[X]) ≤ E[g(X)]
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: The expectation is the integral over the whole real line of \(x\) times its probability density: \(E[X] = \int_{-\infty}^{\infty} x f(x)\,dx\).

## synth_en_mixed_20260915_027 (shallow)

### Página 1: Supremum (derivation, atendida)

Fatos declarados:

1. If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.
2. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
3. A set has at most one supremum.

> A set has at most one supremum. In other words, if a set possesses a supremum, that supremum is unique and no two distinct values can both serve as the supremum of the same set. Suppose that $s_1$ and $s_2$ are both suprema of a set $A$. Because a set can have at most one supremum, it follows directly that
>
> $$s_1 = s_2.$$
>
> This uniqueness allows us to refer to the supremum of a set $A$ using the single notation $\sup A$. When comparing two sets, the supremum respects inclusion under the appropriate conditions. If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equal to the supremum of $B$. We can express this relationship in formal notation as
>
> $$A \neq \emptyset, \quad A \subseteq B, \quad B \text{ bounded above} \implies \sup A \leq \sup B.$$
>
> Restated, whenever a non-empty set $A$ is a subset of a set $B$ that is bounded above, the supremum of $A$ cannot exceed the supremum of $B$. Alongside the supremum, we also consider the infimum of a set. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. Specifically, a number $m$ is a lower bound of $A$ when $m \leq a$ for every $a \in A$. Among all such lower bounds, the infimum $\inf A$ is the largest, which we may write as
>
> $$\inf A = \max \{ m : m \leq a \text{ for all } a \in A \}.$$
>
> Thus, $\inf A$ is itself a lower bound of $A$, and any other number $m$ that satisfies $m \leq a$ for all $a \in A$ must satisfy $m \leq \inf A$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] A set has at most one supremum.
2. [fact:3] In other words, if a set possesses a supremum, that supremum is unique and no two distinct values can both se…
3. [fact:3] Suppose that $s_1$ and $s_2$ are both suprema of a set $A$.
4. [fact:3] Because a set can have at most one supremum, it follows directly that
5. [fact:3] $$s_1 = s_2.$$
6. [fact:3] This uniqueness allows us to refer to the supremum of a set $A$ using the single notation $\sup A$.
7. [fact:1] When comparing two sets, the supremum respects inclusion under the appropriate conditions.
8. [fact:1] If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equ…
9. [link] We can express this relationship in formal notation as
10. [fact:1] $$A \neq \emptyset, \quad A \subseteq B, \quad B \text{ bounded above} \implies \sup A \leq \sup B.$$
11. [fact:1] Restated, whenever a non-empty set $A$ is a subset of a set $B$ that is bounded above, the supremum of $A$ ca…
12. [link] Alongside the supremum, we also consider the infimum of a set.
13. [fact:2] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
14. [fact:2] Specifically, a number $m$ is a lower bound of $A$ when $m \leq a$ for every $a \in A$.
15. [fact:2] Among all such lower bounds, the infimum $\inf A$ is the largest, which we may write as
16. [fact:2] $$\inf A = \max \{ m : m \leq a \text{ for all } a \in A \}.$$
17. [fact:2] Thus, $\inf A$ is itself a lower bound of $A$, and any other number $m$ that satisfies $m \leq a$ for all $a …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Supremum (list, atendida)

Fatos declarados:

1. The supremum of a set need not belong to the set; the open interval (0, 1) has supremum 1.
2. The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.
3. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.

> The supremum of a set does not have to be an element of the set itself. For instance, the open interval $(0, 1)$ has supremum $1$, even though $1$ does not belong to $(0, 1)$. In symbols, $\sup (0, 1) = 1$ while $1 \notin (0, 1)$. This shows that a set can have a supremum without containing it. Next, consider a bounded sequence $(x_n)$. Its limit superior is the limit, as $n$ grows, of the supremum of the terms with index at least $n$. In notation, $\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \sup \{x_k : k \ge n\}$. Here, for each $n$, we take the supremum over all terms $x_k$ with $k \ge n$, and then let $n$ grow.
>
> - The supremum of a set need not belong to the set, as seen with $\sup (0, 1) = 1$.
> - For a bounded sequence $(x_n)$, $\limsup_{n \to \infty} x_n$ is $\lim_{n \to \infty} \sup \{x_k : k \ge n\}$.
> - For non-empty sets $A$ and $B$ bounded above, $\sup \{a + b : a \in A, b \in B\} = \sup A + \sup B$.
>
> Finally, let $A$ and $B$ be non-empty sets that are bounded above. We can form the set of all sums $a + b$ with $a \in A$ and $b \in B$, written as $\{a + b : a \in A, b \in B\}$. The supremum of this set of sums is equal to the sum of the suprema of $A$ and $B$. In symbols, $\sup \{a + b : a \in A, b \in B\} = \sup A + \sup B$. Together, these three properties illustrate how the supremum behaves for sets, sequences, and sums of sets.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The supremum of a set does not have to be an element of the set itself.
2. [fact:1] For instance, the open interval $(0, 1)$ has supremum $1$, even though $1$ does not belong to $(0, 1)$.
3. [fact:1] In symbols, $\sup (0, 1) = 1$ while $1 \notin (0, 1)$.
4. [fact:1] This shows that a set can have a supremum without containing it.
5. [link] Next, consider a bounded sequence $(x_n)$.
6. [fact:2] Its limit superior is the limit, as $n$ grows, of the supremum of the terms with index at least $n$.
7. [fact:2] In notation, $\limsup_{n \to \infty} x_n = \lim_{n \to \infty} \sup \{x_k : k \ge n\}$.
8. [fact:2] Here, for each $n$, we take the supremum over all terms $x_k$ with $k \ge n$, and then let $n$ grow.
9. [fact:1] - The supremum of a set need not belong to the set, as seen with $\sup (0, 1) = 1$.
10. [fact:2] - For a bounded sequence $(x_n)$, $\limsup_{n \to \infty} x_n$ is $\lim_{n \to \infty} \sup \{x_k : k \ge n\}…
11. [fact:3] - For non-empty sets $A$ and $B$ bounded above, $\sup \{a + b : a \in A, b \in B\} = \sup A + \sup B$.
12. [fact:3] Finally, let $A$ and $B$ be non-empty sets that are bounded above.
13. [fact:3] We can form the set of all sums $a + b$ with $a \in A$ and $b \in B$, written as $\{a + b : a \in A, b \in B\…
14. [fact:3] The supremum of this set of sums is equal to the sum of the suprema of $A$ and $B$.
15. [fact:3] In symbols, $\sup \{a + b : a \in A, b \in B\} = \sup A + \sup B$.
16. [link] Together, these three properties illustrate how the supremum behaves for sets, sequences, and sums of sets.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Supremum (list, atendida)

Fatos declarados:

1. An upper bound of a set A is a number greater than or equal to every element of A.
2. The supremum of A is the least of the upper bounds of A.
3. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.

> To understand the supremum, we first need the notion of an upper bound for a set $A$. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $M$ is an upper bound of $A$ if $x \le M$ for all $x \in A$. In other words, no element of $A$ exceeds an upper bound of $A$. Every element belonging to $A$ is either strictly less than $M$ or equal to $M$. The supremum of $A$ is the least of the upper bounds of $A$. That is, if $S$ is the supremum of $A$, then $S$ is itself an upper bound of $A$, and $S \le M$ for every upper bound $M$ of $A$. We often denote the supremum of $A$ by $\sup A$. Because $\sup A$ is an upper bound of $A$, we have $x \le \sup A$ for every $x \in A$. Furthermore, no number smaller than $\sup A$ can be an upper bound of $A$, since $\sup A$ is the least of all upper bounds of $A$. This characterization connects the supremum directly to the infimum when we reverse the signs of the elements in a set.
>
> - An upper bound of a set $A$ is a number $M$ such that $x \le M$ for every $x \in A$.
> - The supremum of $A$, written $\sup A$, is the least of the upper bounds of $A$.
> - For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set $\{-x : x \in A\}$.
>
> For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we write $-A = \{-x : x \in A\}$ for the set of negatives of the elements of $A$, this relationship is expressed as $\inf A = -\sup(-A)$. In other words, to find the infimum of a non-empty set $A$ that is bounded below, one can negate every element of $A$, take the supremum of the resulting set $-A$, and then negate that supremum. Thus, the infimum of $A$ is determined directly by the supremum of $-A$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] To understand the supremum, we first need the notion of an upper bound for a set $A$.
2. [fact:1] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
3. [fact:1] In formal notation, a number $M$ is an upper bound of $A$ if $x \le M$ for all $x \in A$.
4. [fact:1] In other words, no element of $A$ exceeds an upper bound of $A$.
5. [fact:1] Every element belonging to $A$ is either strictly less than $M$ or equal to $M$.
6. [fact:2] The supremum of $A$ is the least of the upper bounds of $A$.
7. [fact:2] That is, if $S$ is the supremum of $A$, then $S$ is itself an upper bound of $A$, and $S \le M$ for every upp…
8. [fact:2] We often denote the supremum of $A$ by $\sup A$.
9. [fact:1,2] Because $\sup A$ is an upper bound of $A$, we have $x \le \sup A$ for every $x \in A$.
10. [fact:2] Furthermore, no number smaller than $\sup A$ can be an upper bound of $A$, since $\sup A$ is the least of all…
11. [fact:3] This characterization connects the supremum directly to the infimum when we reverse the signs of the elements…
12. [fact:1] - An upper bound of a set $A$ is a number $M$ such that $x \le M$ for every $x \in A$.
13. [fact:2] - The supremum of $A$, written $\sup A$, is the least of the upper bounds of $A$.
14. [fact:3] - For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set $\{-x : x \i…
15. [fact:3] For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the …
16. [fact:3] If we write $-A = \{-x : x \in A\}$ for the set of negatives of the elements of $A$, this relationship is exp…
17. [fact:3] In other words, to find the infimum of a non-empty set $A$ that is bounded below, one can negate every elemen…
18. [fact:3] Thus, the infimum of $A$ is determined directly by the supremum of $-A$.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6) → reparo 1 (6 removida) → checagem PASS.
- reparo 1, frase 6 "Once a set has such a bound, we can compare all of its upper bounds to find the smallest one among them.": removida

### Página 4: Supremum (derivation, atendida)

Fatos declarados:

1. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
2. The rationals lack the least-upper-bound property: there are non-empty subsets of Q bounded above that have no supremum in Q.
3. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in R.

> Every increasing sequence that is bounded above converges to the supremum of the set of its terms. In formal notation, if $(a_n)$ is an increasing sequence that is bounded above, then $(a_n)$ converges and its limit is the supremum of the set of its terms:
>
> $$
> \lim_{n \to \infty} a_n = \sup \{a_n\}
> $$
>
> Equivalently, any sequence whose terms never decrease and remain below some upper bound must approach the least upper bound of those terms. Because this convergence depends on the existence of a supremum, it is natural to ask whether every number system guarantees that suprema exist. The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above that have no supremum in $\mathbb{Q}$. Stated in symbols, there exists a non-empty subset $S \subseteq \mathbb{Q}$ that is bounded above, yet $S$ has no supremum in $\mathbb{Q}$. In other words, a non-empty set of rational numbers can have an upper bound without possessing a least upper bound within $\mathbb{Q}$. By contrast, the real numbers $\mathbb{R}$ are governed by the completeness axiom, which yields a key consequence for the natural numbers. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in $\mathbb{R}$. In formal notation, there is no real number $M \in \mathbb{R}$ such that $n \le M$ for all $n \in \mathbb{N}$, which can be written as:
>
> $$
> \forall M \in \mathbb{R}, \exists n \in \mathbb{N} \text{ such that } n > M
> $$
>
> This means that no matter how large a real number is chosen, it cannot serve as an upper bound for $\mathbb{N}$ in $\mathbb{R}$. Together, these properties show how the supremum governs the convergence of increasing bounded-above sequences, distinguishes $\mathbb{R}$ from $\mathbb{Q}$, and ensures that $\mathbb{N}$ is unbounded above in $\mathbb{R}$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
2. [fact:1] In formal notation, if $(a_n)$ is an increasing sequence that is bounded above, then $(a_n)$ converges and it…
3. [fact:1] $$ \lim_{n \to \infty} a_n = \sup \{a_n\} $$
4. [fact:1] Equivalently, any sequence whose terms never decrease and remain below some upper bound must approach the lea…
5. [fact:1] Because this convergence depends on the existence of a supremum, it is natural to ask whether every number sy…
6. [fact:2] The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above …
7. [fact:2] Stated in symbols, there exists a non-empty subset $S \subseteq \mathbb{Q}$ that is bounded above, yet $S$ ha…
8. [fact:2] In other words, a non-empty set of rational numbers can have an upper bound without possessing a least upper …
9. [fact:3] By contrast, the real numbers $\mathbb{R}$ are governed by the completeness axiom, which yields a key consequ…
10. [fact:3] The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is no…
11. [fact:3] In formal notation, there is no real number $M \in \mathbb{R}$ such that $n \le M$ for all $n \in \mathbb{N}$…
12. [fact:3] $$ \forall M \in \mathbb{R}, \exists n \in \mathbb{N} \text{ such that } n > M $$
13. [fact:3] This means that no matter how large a real number is chosen, it cannot serve as an upper bound for $\mathbb{N…
14. [fact:1,2,3] Together, these properties show how the supremum governs the convergence of increasing bounded-above sequence…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 3). Pergunta: If a non-empty set A is a subset of a bounded-above set B, how does the supremum of A relate to the supremum of B? Resposta do filtro: \(\sup A \leq \sup B\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A number \(m\) is a lower bound of \(A\) if \(m \leq a\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How many suprema can a set have? Resposta do filtro: At most one.
- **ACCEPT** (factual, páginas [2]). Pergunta: Does the supremum of a set always have to be an element of the set, and what is an example? Resposta do filtro: No. For example, \(\sup(0,1)=1\), but \(1\notin(0,1)\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the limit superior of a bounded sequence? Resposta do filtro: The limit of the suprema of the terms \(x_k\) with \(k \ge n\), as \(n\) grows.
- **ACCEPT** (factual, páginas [2]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: \(\sup A + \sup B\)
- **ACCEPT** (factual, páginas [3]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: An upper bound of a set \(A\) is a number greater than or equal to every element of \(A\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Which upper bound of A is its supremum? Resposta do filtro: The least upper bound of \(A\).
- **ACCEPT** (factual, páginas [3]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: The infimum equals minus the supremum of the set of its negated elements: \(\inf A = -\sup(-A)\).
- **ACCEPT** (factual, páginas [4]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ACCEPT** (factual, páginas [4]). Pergunta: Do the rational numbers have the least-upper-bound property, meaning every non-empty subset of Q that is bounded above has a supremum in Q? Resposta do filtro: No. The rational numbers lack the least-upper-bound property.
- **ACCEPT** (factual, páginas [4]). Pergunta: What does the Archimedean property state about the set of natural numbers in R, and which axiom does it follow from? Resposta do filtro: The natural numbers are not bounded above in \(\mathbb{R}\); the Archimedean property follows from the completeness axiom.

## synth_en_mixed_20260915_028 (dense)

### Página 1: Expectation (prose, atendida)

Fatos declarados:

1. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.
2. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
3. Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.

> Expectation is linear, which means that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. In other words, the expectation of a linear combination of $X$ and $Y$ equals the same linear combination of their individual expectations. Each variable's expectation is scaled by its corresponding constant, $a$ or $b$, and the two scaled expectations are then summed. Because this property holds for any constants $a$ and $b$, it provides a direct rule for evaluating expectations of weighted sums. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. Using $E[X]$ and $E[Y]$ for the respective means of $X$ and $Y$, the deviations from their means are $X - E[X]$ and $Y - E[Y]$. Multiplying these two deviations together gives the product $(X - E[X])(Y - E[Y])$, and taking the expectation of this product yields $E[(X - E[X])(Y - E[Y])]$. Thus, the covariance of $X$ and $Y$ is expressed as $E[(X - E[X])(Y - E[Y])]$. By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. This inequality relates the value of a convex function $g$ evaluated at the expectation $E[X]$ to the expectation of the transformed variable $g(X)$. Specifically, applying $g$ after taking the expectation $E[X]$ produces a value that is less than or equal to taking the expectation of $g(X)$ directly. Because the result holds for every convex function $g$, it establishes a general bound between $g(E[X])$ and $E[g(X)]$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] Expectation is linear, which means that $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
2. [fact:3] In other words, the expectation of a linear combination of $X$ and $Y$ equals the same linear combination of …
3. [fact:3] Each variable's expectation is scaled by its corresponding constant, $a$ or $b$, and the two scaled expectati…
4. [fact:3] Because this property holds for any constants $a$ and $b$, it provides a direct rule for evaluating expectati…
5. [fact:1] The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean.
6. [fact:1] Using $E[X]$ and $E[Y]$ for the respective means of $X$ and $Y$, the deviations from their means are $X - E[X…
7. [fact:1] Multiplying these two deviations together gives the product $(X - E[X])(Y - E[Y])$, and taking the expectatio…
8. [fact:1] Thus, the covariance of $X$ and $Y$ is expressed as $E[(X - E[X])(Y - E[Y])]$.
9. [fact:2] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
10. [fact:2] This inequality relates the value of a convex function $g$ evaluated at the expectation $E[X]$ to the expecta…
11. [fact:2] Specifically, applying $g$ after taking the expectation $E[X]$ produces a value that is less than or equal to…
12. [fact:2] Because the result holds for every convex function $g$, it establishes a general bound between $g(E[X])$ and …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Gas laws (derivation, atendida)

Fatos declarados:

1. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
2. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy.
3. The compressibility factor Z = PV/(nRT) equals 1 for an ideal gas, and its departure from 1 measures how far a real gas deviates from ideal behaviour.

> By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. In other words, as the molar mass of a gas increases, its rate of effusion decreases in proportion to the reciprocal of the square root of that molar mass. Conversely, a gas with a smaller molar mass has a larger value for the reciprocal of the square root of its molar mass, so its rate of effusion is greater. If we denote the rate of effusion by $r$ and the molar mass by $M$, this inverse proportionality can be written directly as a mathematical relation.
>
> $$
> r \propto \frac{1}{\sqrt{M}}
> $$
>
> From this relation, comparing two gases with different molar masses shows that the ratio of their effusion rates equals the inverse ratio of the square roots of their molar masses. This relationship characterizes how molar mass governs the rate of effusion. Moving from effusion to the equation of state of gases, the ideal gas law can be modified to account for real molecular properties. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. One correction term accounts for the attractive forces acting between molecules, while the other correction term accounts for the finite volume occupied by the molecules themselves. Together, these two terms adjust the ideal gas law so that it reflects both intermolecular attractions and molecular volume. To quantify how much a real gas differs from the ideal model, we use a dedicated ratio. The compressibility factor $Z = PV/(nRT)$ equals $1$ for an ideal gas, and its departure from $1$ measures how far a real gas deviates from ideal behaviour.
>
> $$
> Z = \frac{PV}{nRT}
> $$
>
> When a gas behaves ideally, the product $PV$ equals $nRT$, which gives $Z = 1$ directly from the definition. When a gas does not behave ideally, $PV$ differs from $nRT$, so $Z$ departs from $1$. The greater the difference between $Z$ and $1$, the further the real gas deviates from ideal behaviour. In this way, the compressibility factor provides a direct measure of non-ideal behaviour relative to the ideal gas reference value of $1$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.
2. [fact:1] In other words, as the molar mass of a gas increases, its rate of effusion decreases in proportion to the rec…
3. [fact:1] Conversely, a gas with a smaller molar mass has a larger value for the reciprocal of the square root of its m…
4. [fact:1] If we denote the rate of effusion by $r$ and the molar mass by $M$, this inverse proportionality can be writt…
5. [fact:1] $$ r \propto \frac{1}{\sqrt{M}} $$
6. [fact:1] From this relation, comparing two gases with different molar masses shows that the ratio of their effusion ra…
7. [fact:1] This relationship characterizes how molar mass governs the rate of effusion.
8. [fact:2] Moving from effusion to the equation of state of gases, the ideal gas law can be modified to account for real…
9. [fact:2] The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and…
10. [fact:2] One correction term accounts for the attractive forces acting between molecules, while the other correction t…
11. [fact:2] Together, these two terms adjust the ideal gas law so that it reflects both intermolecular attractions and mo…
12. [fact:3] To quantify how much a real gas differs from the ideal model, we use a dedicated ratio.
13. [fact:3] The compressibility factor $Z = PV/(nRT)$ equals $1$ for an ideal gas, and its departure from $1$ measures ho…
14. [fact:3] $$ Z = \frac{PV}{nRT} $$
15. [fact:3] When a gas behaves ideally, the product $PV$ equals $nRT$, which gives $Z = 1$ directly from the definition.
16. [fact:3] When a gas does not behave ideally, $PV$ differs from $nRT$, so $Z$ departs from $1$.
17. [fact:3] The greater the difference between $Z$ and $1$, the further the real gas deviates from ideal behaviour.
18. [fact:3] In this way, the compressibility factor provides a direct measure of non-ideal behaviour relative to the idea…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 10) → reparo 1 (10 removida) → checagem PASS.
- reparo 1, frase 10 "Rather than treating gas molecules as non-interacting points with no volume, the van der Waals equation intro…": removida

### Página 3: Estimators (list, atendida)

Fatos declarados:

1. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.
2. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
3. An estimator is unbiased when its expectation equals the parameter being estimated.

> An estimator $\hat{\theta}$ is unbiased when its expectation equals the parameter being estimated, written as $E(\hat{\theta}) = \theta$. In other words, the expected value of an unbiased estimator matches the target parameter $\theta$ exactly. When $E(\hat{\theta}) \neq \theta$, the estimator does not satisfy this condition and is therefore biased. A concrete instance of this distinction arises with the sample standard deviation. The sample standard deviation $S$, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation $\sigma$. Thus, taking the square root of the sample variance with denominator $n - 1$ yields an estimator $S$ whose expectation does not equal the population standard deviation $\sigma$, so $E(S) \neq \sigma$. By the condition for unbiasedness, $S$ is not an unbiased estimator of $\sigma$. The following key points summarize these properties of estimators along with the notion of sufficiency:
>
> - An estimator $\hat{\theta}$ is unbiased when $E(\hat{\theta}) = \theta$, meaning its expectation equals the parameter being estimated.
> - The sample standard deviation $S$, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation $\sigma$.
> - A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$, given $T(X)$, does not depend on $\theta$.
>
> Sufficiency captures a different relationship between a statistic and the parameter $\theta$. Specifically, a statistic $T(X)$ is sufficient for $\theta$ when the conditional distribution of the sample $X$, given the statistic $T(X)$, does not depend on $\theta$. Stated differently, once the value of $T(X)$ is given, the conditional distribution of the sample $X$ is free of $\theta$. Together, unbiasedness and sufficiency characterize distinct aspects of how estimators and statistics relate to the parameter being estimated.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] An estimator $\hat{\theta}$ is unbiased when its expectation equals the parameter being estimated, written as…
2. [fact:3] In other words, the expected value of an unbiased estimator matches the target parameter $\theta$ exactly.
3. [fact:3] When $E(\hat{\theta}) \neq \theta$, the estimator does not satisfy this condition and is therefore biased.
4. [link] A concrete instance of this distinction arises with the sample standard deviation.
5. [fact:1] The sample standard deviation $S$, defined as the square root of the sample variance with denominator $n - 1$…
6. [fact:1,3] Thus, taking the square root of the sample variance with denominator $n - 1$ yields an estimator $S$ whose ex…
7. [fact:1,3] By the condition for unbiasedness, $S$ is not an unbiased estimator of $\sigma$.
8. [link] The following key points summarize these properties of estimators along with the notion of sufficiency:
9. [fact:3] - An estimator $\hat{\theta}$ is unbiased when $E(\hat{\theta}) = \theta$, meaning its expectation equals the…
10. [fact:1] - The sample standard deviation $S$, the square root of the sample variance with denominator $n - 1$, is a bi…
11. [fact:2] - A statistic $T(X)$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $…
12. [link] Sufficiency captures a different relationship between a statistic and the parameter $\theta$.
13. [fact:2] Specifically, a statistic $T(X)$ is sufficient for $\theta$ when the conditional distribution of the sample $…
14. [fact:2] Stated differently, once the value of $T(X)$ is given, the conditional distribution of the sample $X$ is free…
15. [link] Together, unbiasedness and sufficiency characterize distinct aspects of how estimators and statistics relate …

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1) → reparo 1 (1 removida) → checagem PASS.
- reparo 1, frase 1 "In statistical inference, estimators are evaluated according to how their distributions relate to the unknown…": removida

### Página 4: Supremum (list, atendida)

Fatos declarados:

1. A set has at most one supremum.
2. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
3. An upper bound of a set A is a number greater than or equal to every element of A.
4. The supremum of a set need not belong to the set; the open interval (0, 1) has supremum 1.

> To study bounds of a set $A$, we begin with the notion of an upper bound. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In symbols, a number $u$ is an upper bound of $A$ when $a \le u$ holds for every $a \in A$. When we consider the supremum of a set, a fundamental property is its uniqueness. A set has at most one supremum. That is, a set cannot have two distinct suprema, so if a supremum exists, it is uniquely determined. Moreover, the supremum of a set need not belong to the set; the open interval $(0, 1)$ has supremum $1$. Here, $1$ is the supremum of $(0, 1)$ even though $1 \notin (0, 1)$. This shows that the supremum of a set $A$ does not have to be an element of $A$ itself. The key points concerning bounds, the supremum, and the infimum are summarized below.
>
> - An upper bound of a set $A$ is a number $u$ such that $a \le u$ for every $a \in A$.
> - A set has at most one supremum, meaning that its supremum, when it exists, is unique.
> - The supremum of a set need not belong to the set, as illustrated by the open interval $(0, 1)$, which has supremum $1$.
> - The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$.
>
> Alongside upper bounds and the supremum, we also consider lower bounds and the infimum of $A$. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. In other words, a number $l$ is a lower bound of $A$ when $l \le a$ for every $a \in A$, and the infimum of $A$ is the greatest among all such lower bounds $l$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] To study bounds of a set $A$, we begin with the notion of an upper bound.
2. [fact:3] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
3. [fact:3] In symbols, a number $u$ is an upper bound of $A$ when $a \le u$ holds for every $a \in A$.
4. [fact:1] When we consider the supremum of a set, a fundamental property is its uniqueness.
5. [fact:1] A set has at most one supremum.
6. [fact:1] That is, a set cannot have two distinct suprema, so if a supremum exists, it is uniquely determined.
7. [fact:4] Moreover, the supremum of a set need not belong to the set; the open interval $(0, 1)$ has supremum $1$.
8. [fact:4] Here, $1$ is the supremum of $(0, 1)$ even though $1 \notin (0, 1)$.
9. [fact:4] This shows that the supremum of a set $A$ does not have to be an element of $A$ itself.
10. [link] The key points concerning bounds, the supremum, and the infimum are summarized below.
11. [fact:3] - An upper bound of a set $A$ is a number $u$ such that $a \le u$ for every $a \in A$.
12. [fact:1] - A set has at most one supremum, meaning that its supremum, when it exists, is unique.
13. [fact:4] - The supremum of a set need not belong to the set, as illustrated by the open interval $(0, 1)$, which has s…
14. [fact:2] - The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal t…
15. [link] Alongside upper bounds and the supremum, we also consider lower bounds and the infimum of $A$.
16. [fact:2] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
17. [fact:2] In other words, a number $l$ is a lower bound of $A$ when $l \le a$ for every $a \in A$, and the infimum of $…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: \(E[(X - E[X])(Y - E[Y])]\)
- **ACCEPT** (factual, páginas [1]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: \(g(E[X]) \le E[g(X)]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the linearity property of expectation? Resposta do filtro: \(E[aX+bY]=aE[X]+bE[Y]\) for any constants \(a\) and \(b\).
- **ACCEPT** (factual, páginas [2]). Pergunta: According to Graham's law, how is a gas's rate of effusion related to its molar mass? Resposta do filtro: Its rate of effusion is inversely proportional to the square root of its molar mass.
- **ACCEPT** (factual, páginas [2]). Pergunta: How does the van der Waals equation modify the ideal gas law? Resposta do filtro: It adds correction terms for intermolecular attractions and the volume occupied by the molecules themselves.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the compressibility factor defined, what value does it take for an ideal gas, and what does its difference from that value indicate about a real gas? Resposta do filtro: The compressibility factor is \(Z = \frac{PV}{nRT}\). It equals 1 for an ideal gas; the greater its difference from 1, the further a real gas deviates from ideal behaviour.
- **ACCEPT** (factual, páginas [3]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [3]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic \(T(X)\) is sufficient for \(\theta\) when the conditional distribution of the sample \(X\), given \(T(X)\), does not depend on \(\theta\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What makes an estimator unbiased? Resposta do filtro: An estimator is unbiased when its expectation equals the parameter being estimated: \(E(\hat{\theta}) = \theta\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How many suprema can a set have? Resposta do filtro: A set has at most one supremum.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is the greatest of its lower bounds. A lower bound \(l\) satisfies \(l \le a\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: A number \(u\) is an upper bound of a set \(A\) if \(a \le u\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [4]). Pergunta: Does the supremum of a set always have to be an element of the set, and what is an example? Resposta do filtro: No. The open interval \((0,1)\) has supremum \(1\), even though \(1\notin(0,1)\).
- **ACCEPT** (multi_hop, páginas [1, 2]). Pergunta: How is the covariance of two variables defined in terms of expectation, and how does Graham's law relate a gas's effusion rate to its molar mass? Resposta do filtro: The covariance of \(X\) and \(Y\) is \(E[(X-E[X])(Y-E[Y])]\). Graham’s law states that a gas’s effusion rate \(r\) is inversely proportional to the square root of its molar mass \(M\): \(r \propto 1/\sqrt{M}\).
- **ACCEPT** (multi_hop, páginas [2, 3]). Pergunta: How does Graham's law relate the rate of effusion of a gas to its molar mass, and is the sample standard deviation—the square root of the sample variance with denominator n minus 1—a biased estimator of the population standard deviation? Resposta do filtro: Graham’s law states that the rate of effusion is inversely proportional to the square root of molar mass. Yes, the sample standard deviation defined using denominator \(n-1\) is a biased estimator of the population standard deviation.
- **ACCEPT** (multi_hop, páginas [3, 4]). Pergunta: Is the sample standard deviation, defined as the square root of the sample variance with denominator n minus 1, a biased estimator of the population standard deviation, and how many suprema can a set have? Resposta do filtro: Yes. The sample standard deviation is biased, and a set has at most one supremum.

## synth_en_mixed_20260915_029 (shallow)

### Página 1: Supremum (prose, atendida)

Fatos declarados:

1. The completeness axiom states that every non-empty set bounded above has a supremum in R.
2. A set has at most one supremum.
3. When the supremum of a set belongs to it, the supremum is the maximum of the set.

> The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. In other words, if $A \subset \mathbb{R}$ is non-empty and bounded above, then the supremum of $A$, denoted $\sup A$, exists as an element of $\mathbb{R}$. This fundamental property ensures that $\mathbb{R}$ contains a supremum for every such set. Once existence is guaranteed by the completeness axiom, a natural question is whether a set can have more than one supremum. A set has at most one supremum. That is, if a set $A$ has a supremum, that supremum is unique. If $s_1$ and $s_2$ are both suprema of the same set $A$, then it must be the case that $s_1 = s_2$. Together with the completeness axiom, this uniqueness means that every non-empty set bounded above in $\mathbb{R}$ has a single, well-defined supremum, $\sup A$. Having established existence and uniqueness, we can also consider whether the supremum belongs to the set itself. When the supremum of a set belongs to it, the supremum is the maximum of the set. Expressed in symbols, if $s = \sup A$ and $s \in A$, then $s = \max A$. In this case, the unique supremum of $A$ is not merely a real number associated with $A$, but an actual element of $A$ that serves as its maximum. Thus, the completeness axiom guarantees the existence of $\sup A$ for non-empty sets bounded above in $\mathbb{R}$, uniqueness ensures there is at most one such value, and membership in the set identifies it as the maximum.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$.
2. [fact:1] In other words, if $A \subset \mathbb{R}$ is non-empty and bounded above, then the supremum of $A$, denoted $…
3. [fact:1] This fundamental property ensures that $\mathbb{R}$ contains a supremum for every such set.
4. [link] Once existence is guaranteed by the completeness axiom, a natural question is whether a set can have more tha…
5. [fact:2] A set has at most one supremum.
6. [fact:2] That is, if a set $A$ has a supremum, that supremum is unique.
7. [fact:2] If $s_1$ and $s_2$ are both suprema of the same set $A$, then it must be the case that $s_1 = s_2$.
8. [fact:1,2] Together with the completeness axiom, this uniqueness means that every non-empty set bounded above in $\mathb…
9. [link] Having established existence and uniqueness, we can also consider whether the supremum belongs to the set its…
10. [fact:3] When the supremum of a set belongs to it, the supremum is the maximum of the set.
11. [fact:3] Expressed in symbols, if $s = \sup A$ and $s \in A$, then $s = \max A$.
12. [fact:2,3] In this case, the unique supremum of $A$ is not merely a real number associated with $A$, but an actual eleme…
13. [fact:1,2,3] Thus, the completeness axiom guarantees the existence of $\sup A$ for non-empty sets bounded above in $\mathb…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 3) → reparo 1 (3 removida) → checagem PASS.
- reparo 1, frase 3 "Neither the emptiness condition nor the upper-bound condition can be omitted, for the axiom guarantees existe…": removida

### Página 2: Supremum (prose, atendida)

Fatos declarados:

1. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
2. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in R.
3. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.

> The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. In other words, a number $m$ is a lower bound of $A$ if $m \le x$ for every $x \in A$, and the infimum of $A$, denoted $\inf A$, is the largest among all such numbers $m$. Thus, $\inf A$ is itself a lower bound of $A$, meaning $\inf A \le x$ for all $x \in A$. Moreover, if $m$ is any lower bound of $A$, then $m \le \inf A$. This characterization captures the idea of a greatest lower bound directly from the ordering of the numbers. Closely related to the study of bounds is the Archimedean property, which is a consequence of the completeness axiom. The Archimedean property states that the set of natural numbers, $\mathbb{N}$, is not bounded above in $\mathbb{R}$. This means that there is no real number $M \in \mathbb{R}$ such that $n \le M$ for every natural number $n \in \mathbb{N}$. Equivalently, for any real number $M \in \mathbb{R}$, one can always find a natural number $n \in \mathbb{N}$ that exceeds it, so that $M < n$. Because the natural numbers have no upper bound in $\mathbb{R}$, they grow without any ceiling in the real number system. Returning to lower bounds, one can relate the infimum of a set to a supremum. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. If we write $-A = \{-x : x \in A\}$ for the set of negatives of the elements of $A$, this relationship is expressed as $\inf A = -\sup(-A)$. Because $A$ is non-empty, the set $-A$ is also non-empty. Furthermore, if $m$ is a lower bound of $A$, so that $m \le x$ for all $x \in A$, then $-x \le -m$ for all $x \in A$, which shows that $-m$ is an upper bound of $-A$. Therefore, the greatest lower bound of $A$ corresponds to the negative of the least upper bound of $-A$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
2. [fact:1] In other words, a number $m$ is a lower bound of $A$ if $m \le x$ for every $x \in A$, and the infimum of $A$…
3. [fact:1] Thus, $\inf A$ is itself a lower bound of $A$, meaning $\inf A \le x$ for all $x \in A$.
4. [fact:1] Moreover, if $m$ is any lower bound of $A$, then $m \le \inf A$.
5. [link] This characterization captures the idea of a greatest lower bound directly from the ordering of the numbers.
6. [fact:2] Closely related to the study of bounds is the Archimedean property, which is a consequence of the completenes…
7. [fact:2] The Archimedean property states that the set of natural numbers, $\mathbb{N}$, is not bounded above in $\math…
8. [fact:2] This means that there is no real number $M \in \mathbb{R}$ such that $n \le M$ for every natural number $n \i…
9. [fact:2] Equivalently, for any real number $M \in \mathbb{R}$, one can always find a natural number $n \in \mathbb{N}$…
10. [fact:2] Because the natural numbers have no upper bound in $\mathbb{R}$, they grow without any ceiling in the real nu…
11. [link] Returning to lower bounds, one can relate the infimum of a set to a supremum.
12. [fact:3] For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the …
13. [fact:3] If we write $-A = \{-x : x \in A\}$ for the set of negatives of the elements of $A$, this relationship is exp…
14. [fact:3] Because $A$ is non-empty, the set $-A$ is also non-empty.
15. [fact:3] Furthermore, if $m$ is a lower bound of $A$, so that $m \le x$ for all $x \in A$, then $-x \le -m$ for all $x…
16. [fact:3] Therefore, the greatest lower bound of $A$ corresponds to the negative of the least upper bound of $-A$.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Supremum (derivation, atendida)

Fatos declarados:

1. The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.
2. The supremum of A is the least of the upper bounds of A.
3. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.

> The supremum of a set $A$ is the least of the upper bounds of $A$. In other words, if we consider all upper bounds of $A$, the supremum is the smallest among them. We denote the supremum of $A$ by $\sup A$.
>
> $$
> \sup A = \min \{ u : u \text{ is an upper bound of } A \}
> $$
>
> This notion of a least upper bound provides the foundation for analyzing the behavior of sequences. Consider an increasing sequence $(x_n)$ that is bounded above. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. That is, if we form the set $\{ x_k : k \ge 1 \}$ of all terms of the sequence, the sequence approaches the least upper bound of this set as its index grows.
>
> $$
> \lim_{n \to \infty} x_n = \sup \{ x_k : k \ge 1 \}
> $$
>
> This result shows that an increasing sequence bounded above always has a limit, and that limit is precisely the supremum of its terms. We can now turn to a bounded sequence $(a_n)$, which need not be increasing. For each index $n$, we consider the set of terms with index at least $n$, namely $\{ a_k : k \ge n \}$, and take its supremum, $\sup_{k \ge n} a_k$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$.
>
> $$
> \limsup_{n \to \infty} a_n = \lim_{n \to \infty} \left( \sup_{k \ge n} a_k \right)
> $$
>
> In this way, the limit superior is obtained by taking the supremum of the tail of the sequence from index $n$ onward and then letting $n$ grow.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The supremum of a set $A$ is the least of the upper bounds of $A$.
2. [fact:2] In other words, if we consider all upper bounds of $A$, the supremum is the smallest among them.
3. [fact:2] We denote the supremum of $A$ by $\sup A$.
4. [fact:2] $$ \sup A = \min \{ u : u \text{ is an upper bound of } A \} $$
5. [link] This notion of a least upper bound provides the foundation for analyzing the behavior of sequences.
6. [fact:3] Consider an increasing sequence $(x_n)$ that is bounded above.
7. [fact:3] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
8. [fact:3] That is, if we form the set $\{ x_k : k \ge 1 \}$ of all terms of the sequence, the sequence approaches the l…
9. [fact:3] $$ \lim_{n \to \infty} x_n = \sup \{ x_k : k \ge 1 \} $$
10. [fact:3] This result shows that an increasing sequence bounded above always has a limit, and that limit is precisely t…
11. [fact:1] We can now turn to a bounded sequence $(a_n)$, which need not be increasing.
12. [fact:1] For each index $n$, we consider the set of terms with index at least $n$, namely $\{ a_k : k \ge n \}$, and t…
13. [fact:1] The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index …
14. [fact:1] $$ \limsup_{n \to \infty} a_n = \lim_{n \to \infty} \left( \sup_{k \ge n} a_k \right) $$
15. [fact:1] In this way, the limit superior is obtained by taking the supremum of the tail of the sequence from index $n$…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Supremum (list, atendida)

Fatos declarados:

1. If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.
2. An upper bound of a set A is a number greater than or equal to every element of A.
3. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.

> The concept of a supremum is central to the study of bounded sets. An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $u$ is an upper bound of $A$ if $a \le u$ for all $a \in A$. In other words, no element of $A$ can exceed an upper bound of $A$. This condition characterizes what it means for a number to lie at or above all members of the set. Building on this idea, we can compare the suprema of two sets when one is contained in the other. If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equal to the supremum of $B$. Symbolically, if $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$. Because every element of $A$ also belongs to $B$, any upper bound of $B$ is greater than or equal to every element of $A$, and therefore is also an upper bound of $A$. Consequently, the supremum of $A$ cannot exceed the supremum of $B$.
>
> - An upper bound of a set $A$ is a number $u$ such that $a \le u$ for all $a \in A$.
> - If $A$ is non-empty, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$.
> - For non-empty sets $A$ and $B$ that are bounded above, the supremum of the set of sums $a + b$ is $\sup A + \sup B$.
>
> Finally, we consider how the supremum behaves when two sets are combined by addition. For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. Written in notation, if $A$ and $B$ are non-empty and bounded above, and $A + B = \{a + b : a \in A, b \in B\}$, then $\sup(A + B) = \sup A + \sup B$. Restated, taking the supremum of all pairwise sums from $A$ and $B$ yields the exact same value as adding the supremum of $A$ and the supremum of $B$ together. Together, these three facts describe how upper bounds, set inclusion, and addition interact with the supremum.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The concept of a supremum is central to the study of bounded sets.
2. [fact:2] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
3. [fact:2] In formal notation, a number $u$ is an upper bound of $A$ if $a \le u$ for all $a \in A$.
4. [fact:2] In other words, no element of $A$ can exceed an upper bound of $A$.
5. [fact:2] This condition characterizes what it means for a number to lie at or above all members of the set.
6. [link] Building on this idea, we can compare the suprema of two sets when one is contained in the other.
7. [fact:1] If $A$ is non-empty, contained in $B$, and $B$ is bounded above, then the supremum of $A$ is less than or equ…
8. [fact:1] Symbolically, if $A \neq \emptyset$, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$.
9. [fact:1] Because every element of $A$ also belongs to $B$, any upper bound of $B$ is greater than or equal to every el…
10. [fact:1] Consequently, the supremum of $A$ cannot exceed the supremum of $B$.
11. [fact:2] - An upper bound of a set $A$ is a number $u$ such that $a \le u$ for all $a \in A$.
12. [fact:1] - If $A$ is non-empty, $A \subseteq B$, and $B$ is bounded above, then $\sup A \le \sup B$.
13. [fact:3] - For non-empty sets $A$ and $B$ that are bounded above, the supremum of the set of sums $a + b$ is $\sup A +…
14. [link] Finally, we consider how the supremum behaves when two sets are combined by addition.
15. [fact:3] For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the supre…
16. [fact:3] Written in notation, if $A$ and $B$ are non-empty and bounded above, and $A + B = \{a + b : a \in A, b \in B\…
17. [fact:3] Restated, taking the supremum of all pairwise sums from $A$ and $B$ yields the exact same value as adding the…
18. [link] Together, these three facts describe how upper bounds, set inclusion, and addition interact with the supremum.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What does the completeness axiom state? Resposta do filtro: Every non-empty set in \(\mathbb{R}\) that is bounded above has a supremum in \(\mathbb{R}\).
- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 3). Pergunta: How many suprema can a set have? Resposta do filtro: A set can have at most one supremum.
- **ACCEPT** (factual, páginas [1]). Pergunta: When is the supremum of a set also its maximum? Resposta do filtro: When the supremum belongs to the set.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A number \(m\) is a lower bound of \(A\) if \(m \le x\) for every \(x \in A\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Archimedean property state about the set of natural numbers in R, and which axiom does it follow from? Resposta do filtro: The natural numbers are not bounded above in \(\mathbb{R}\). The Archimedean property follows from the completeness axiom.
- **ACCEPT** (factual, páginas [2]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: \(\inf A = -\sup(-A)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the limit superior of a bounded sequence? Resposta do filtro: The limit superior is the limit, as \(n\) grows, of the supremum of the terms with index at least \(n\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Which upper bound of A is its supremum? Resposta do filtro: The least upper bound of \(A\).
- **ACCEPT** (factual, páginas [3]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ANSWERED_ELSEWHERE** (factual, páginas [4], também respondida pela página 3). Pergunta: If a non-empty set A is a subset of a bounded-above set B, how does the supremum of A relate to the supremum of B? Resposta do filtro: \(\sup A \le \sup B\)
- **ANSWERED_ELSEWHERE** (factual, páginas [4], também respondida pela página 2). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: An upper bound of a set \(A\) is a number \(u\) such that \(a \le u\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [4]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: The supremum is \(\sup A + \sup B\).

## synth_en_mixed_20260915_030 (dense)

### Página 1: Estimators (derivation, atendida)

Fatos declarados:

1. An estimator whose mean squared error tends to zero as the sample size grows is consistent.
2. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.
3. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.

> An estimator whose mean squared error tends to zero as the sample size grows is consistent. In formal notation, if $\hat{\theta}_n$ is an estimator of a parameter $\theta$ based on a sample of size $n$, then $\hat{\theta}_n$ is consistent when its mean squared error $\operatorname{MSE}(\hat{\theta}_n)$ satisfies $\lim_{n \to \infty} \operatorname{MSE}(\hat{\theta}_n) = 0$. Stated in other words, as the sample size $n$ increases without bound, the mean squared error of a consistent estimator approaches zero. Consider the sample mean $\bar{X}_n$ of $n$ independent and identically distributed observations, each with variance $\sigma^2$. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$. We can write this relationship as a display equation.
>
> $$
> \operatorname{Var}(\bar{X}_n) = \frac{\sigma^2}{n}
> $$
>
> As the sample size $n$ grows, the denominator increases while $\sigma^2$ remains fixed, so $\frac{\sigma^2}{n}$ tends to zero.
>
> $$
> \lim_{n \to \infty} \frac{\sigma^2}{n} = 0
> $$
>
> This shows how the variance of the sample mean decreases as more independent and identically distributed observations are included. Another central concept in estimation is the maximum likelihood estimator. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. If $L(\theta)$ denotes the likelihood function of the observed data as a function of the parameter $\theta$, then the maximum likelihood estimator $\hat{\theta}_{\mathrm{MLE}}$ is the value of $\theta$ that maximizes $L(\theta)$.
>
> $$
> \hat{\theta}_{\mathrm{MLE}} = \arg\max_{\theta} L(\theta)
> $$
>
> In other words, among all possible parameter values, the maximum likelihood estimator is the one that achieves the highest value of the likelihood function for the observed data.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] An estimator whose mean squared error tends to zero as the sample size grows is consistent.
2. [fact:1] In formal notation, if $\hat{\theta}_n$ is an estimator of a parameter $\theta$ based on a sample of size $n$…
3. [fact:1] Stated in other words, as the sample size $n$ increases without bound, the mean squared error of a consistent…
4. [fact:3] Consider the sample mean $\bar{X}_n$ of $n$ independent and identically distributed observations, each with v…
5. [fact:3] The variance of the sample mean of $n$ independent and identically distributed observations with variance $\s…
6. [link] We can write this relationship as a display equation.
7. [fact:3] $$ \operatorname{Var}(\bar{X}_n) = \frac{\sigma^2}{n} $$
8. [fact:3] As the sample size $n$ grows, the denominator increases while $\sigma^2$ remains fixed, so $\frac{\sigma^2}{n…
9. [fact:3] $$ \lim_{n \to \infty} \frac{\sigma^2}{n} = 0 $$
10. [fact:3] This shows how the variance of the sample mean decreases as more independent and identically distributed obse…
11. [link] Another central concept in estimation is the maximum likelihood estimator.
12. [fact:2] The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observe…
13. [fact:2] If $L(\theta)$ denotes the likelihood function of the observed data as a function of the parameter $\theta$, …
14. [fact:2] $$ \hat{\theta}_{\mathrm{MLE}} = \arg\max_{\theta} L(\theta) $$
15. [fact:2] In other words, among all possible parameter values, the maximum likelihood estimator is the one that achieve…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Cauchy sequences (table, atendida)

Fatos declarados:

1. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
2. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
3. Every Cauchy sequence of real numbers is bounded.

> Every Cauchy sequence of real numbers is bounded. In other words, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real number $M > 0$ such that $|x_n| \le M$ for all $n$. This boundedness property is a fundamental feature of Cauchy sequences in the real numbers. When a Cauchy sequence $(x_n)$ also has a convergent subsequence $(x_{n_k})$ converging to a limit $L$, the whole sequence $(x_n)$ converges to that same limit $L$. That is, if $\lim_{k \to \infty} x_{n_k} = L$ for a Cauchy sequence $(x_n)$, then $\lim_{n \to \infty} x_n = L$ as well. Thus, the convergence of a single subsequence is enough to ensure that the entire Cauchy sequence shares the same limit.
>
> | Property of a Cauchy sequence | What it states |
> | --- | --- |
> | Boundedness in $\mathbb{R}$ | Every Cauchy sequence of real numbers is bounded. |
> | Convergent subsequence | If a Cauchy sequence has a convergent subsequence, the whole sequence converges to the same limit. |
> | Failure to converge in $\mathbb{Q}$ | In the rationals $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. |
>
> However, being a Cauchy sequence does not guarantee convergence within the rational numbers $\mathbb{Q}$. In $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each term of these decimal approximations of $\sqrt{2}$ is a rational number, and the sequence is Cauchy, yet it has no limit in $\mathbb{Q}$. Taken together, these three facts describe how Cauchy sequences behave with respect to boundedness, subsequences, and convergence in $\mathbb{Q}$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] Every Cauchy sequence of real numbers is bounded.
2. [fact:3] In other words, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real number $M > 0$ such…
3. [link] This boundedness property is a fundamental feature of Cauchy sequences in the real numbers.
4. [fact:1] When a Cauchy sequence $(x_n)$ also has a convergent subsequence $(x_{n_k})$ converging to a limit $L$, the w…
5. [fact:1] That is, if $\lim_{k \to \infty} x_{n_k} = L$ for a Cauchy sequence $(x_n)$, then $\lim_{n \to \infty} x_n = …
6. [fact:1] Thus, the convergence of a single subsequence is enough to ensure that the entire Cauchy sequence shares the …
7. [fact:1,2,3] | Property of a Cauchy sequence | What it states | | --- | --- | | Boundedness in $\mathbb{R}$ | Every Cauchy…
8. [fact:2] However, being a Cauchy sequence does not guarantee convergence within the rational numbers $\mathbb{Q}$.
9. [fact:2] In $\mathbb{Q}$, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approxi…
10. [fact:2] Each term of these decimal approximations of $\sqrt{2}$ is a rational number, and the sequence is Cauchy, yet…
11. [fact:1,2,3] Taken together, these three facts describe how Cauchy sequences behave with respect to boundedness, subsequen…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Estimators (list, atendida)

Fatos declarados:

1. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
2. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
3. By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).
4. The sample mean is an unbiased estimator of the population mean.

> Estimators are central to statistical inference, and several foundational results govern how they behave and how they can be constructed. The sample mean is an unbiased estimator of the population mean. If $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property means that $E[\bar{X}] = \mu$. In other words, the expected value of the sample mean equals the population mean. Beyond unbiasedness, another key property concerns how much information a statistic retains about an unknown parameter. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter. Formally, if $T(X)$ is a statistic and $\theta$ is the parameter, then $T(X)$ is sufficient for $\theta$ when the conditional distribution of $X$ given $T(X) = t$ is free of $\theta$. Once the value of a sufficient statistic is known, the conditional distribution of the sample carries no dependence on the parameter itself. This notion of sufficiency connects directly to variance reduction for unbiased estimators. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Specifically, if $\hat{\theta}$ is an unbiased estimator of $\theta$ and $T$ is a sufficient statistic for $\theta$, then the conditional expectation $E[\hat{\theta} \mid T]$ is also an unbiased estimator of $\theta$. Moreover, the variance of $E[\hat{\theta} \mid T]$ is less than or equal to the variance of $\hat{\theta}$, so $\text{Var}(E[\hat{\theta} \mid T]) \le \text{Var}(\hat{\theta})$. Because $T$ is sufficient, the conditional distribution of the sample given $T$ does not depend on $\theta$, which ensures that $E[\hat{\theta} \mid T]$ does not depend on $\theta$ either. Maximum likelihood estimation provides another fundamental property when transforming parameters. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. Thus, applying a function $g$ to the maximum likelihood estimator of $\theta$ yields the maximum likelihood estimator of the transformed parameter $g(\theta)$. The following key points summarize these four results:
>
> - The sample mean is an unbiased estimator of the population mean.
> - A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
> - By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
> - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$.
>
> Together, these properties characterize unbiasedness, sufficiency, variance reduction, and transformation invariance in the study of estimators.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] Estimators are central to statistical inference, and several foundational results govern how they behave and …
2. [fact:4] The sample mean is an unbiased estimator of the population mean.
3. [fact:4] If $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, this property means that $E[\bar{…
4. [fact:4] In other words, the expected value of the sample mean equals the population mean.
5. [link] Beyond unbiasedness, another key property concerns how much information a statistic retains about an unknown …
6. [fact:2] A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statisti…
7. [fact:2] Formally, if $T(X)$ is a statistic and $\theta$ is the parameter, then $T(X)$ is sufficient for $\theta$ when…
8. [fact:2] Once the value of a sufficient statistic is known, the conditional distribution of the sample carries no depe…
9. [fact:1] This notion of sufficiency connects directly to variance reduction for unbiased estimators.
10. [fact:1] By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statist…
11. [fact:1] Specifically, if $\hat{\theta}$ is an unbiased estimator of $\theta$ and $T$ is a sufficient statistic for $\…
12. [fact:1] Moreover, the variance of $E[\hat{\theta} \mid T]$ is less than or equal to the variance of $\hat{\theta}$, s…
13. [fact:2] Because $T$ is sufficient, the conditional distribution of the sample given $T$ does not depend on $\theta$, …
14. [link] Maximum likelihood estimation provides another fundamental property when transforming parameters.
15. [fact:3] By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, t…
16. [fact:3] Thus, applying a function $g$ to the maximum likelihood estimator of $\theta$ yields the maximum likelihood e…
17. [link] The following key points summarize these four results:
18. [fact:4] - The sample mean is an unbiased estimator of the population mean.
19. [fact:2] - A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statis…
20. [fact:1] - By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient stati…
21. [fact:3] - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$,…
22. [fact:1,2,3,4] Together, these properties characterize unbiasedness, sufficiency, variance reduction, and transformation inv…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 4: Limiting reagent (table, atendida)

Fatos declarados:

1. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
2. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product.
3. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.
4. Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments.

> To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. If $n_i$ represents the moles of reagent $i$ and $\nu_i$ represents its stoichiometric coefficient, the ratio $n_i / \nu_i$ is computed for each reagent present. Comparing these ratios determines which reagent is limiting, because the reagent with the smallest value of $n_i / \nu_i$ is the limiting reagent. This comparison places the available amounts of all reagents on a common stoichiometric basis. Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments. Because the ratio $n_i / \nu_i$ varies with the number of moles $n_i$ introduced into the vessel, changing the initial quantities can change which reagent gives the smallest ratio. Even when the chemical equation and its stoichiometric coefficients $\nu_i$ remain unchanged, altering the amounts mixed from one experiment to another can shift the identity of the limiting reagent. Consequently, no substance is inherently the limiting reagent for a given reaction; rather, the limiting reagent is determined by the specific quantities combined in each experiment.
>
> | Quantity or Concept | Governing Relation | Key Condition or Cause |
> | :--- | :--- | :--- |
> | Limiting reagent | Compare $n_i / \nu_i$ across all reagents | Depends on amounts mixed, not substance identity |
> | Mass balance | $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$ | Holds in a closed system by conservation of mass |
> | Reaction yield | $Y_{\text{actual}} < Y_{\text{theoretical}}$ (usually) | Incomplete reactions, side reactions, and isolation losses |
>
> In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. Written in symbols, if $m_{\text{products}}$ is the mass of the products formed, $m_{\text{leftover}}$ is the mass of the leftover reagent, and $m_{\text{initial}}$ is the total mass of the initial reagents, then $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. In a closed system, conservation of mass ensures that the total mass of the initial reagents is accounted for by the mass of the products formed together with the mass of the leftover reagent. This mass balance links the initial reagents to both the products formed and the leftover reagent. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product. If $Y_{\text{actual}}$ denotes the actual yield and $Y_{\text{theoretical}}$ denotes the theoretical yield, it is usually true that $Y_{\text{actual}} < Y_{\text{theoretical}}$. Each of these three factors—incomplete reactions, side reactions, and losses during product isolation—reduces the amount of product ultimately obtained relative to the theoretical yield. Taken together, these relationships describe how the limiting reagent, the conservation of mass, and the factors affecting yield govern the outcome of a chemical reaction.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
2. [fact:1] If $n_i$ represents the moles of reagent $i$ and $\nu_i$ represents its stoichiometric coefficient, the ratio…
3. [fact:1] Comparing these ratios determines which reagent is limiting, because the reagent with the smallest value of $…
4. [fact:1] This comparison places the available amounts of all reagents on a common stoichiometric basis.
5. [fact:4] Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same re…
6. [fact:1,4] Because the ratio $n_i / \nu_i$ varies with the number of moles $n_i$ introduced into the vessel, changing th…
7. [fact:1,4] Even when the chemical equation and its stoichiometric coefficients $\nu_i$ remain unchanged, altering the am…
8. [fact:4] Consequently, no substance is inherently the limiting reagent for a given reaction; rather, the limiting reag…
9. [fact:1,2,3] | Quantity or Concept | Governing Relation | Key Condition or Cause | | :--- | :--- | :--- | | Limiting reage…
10. [fact:3] In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagen…
11. [fact:3] Written in symbols, if $m_{\text{products}}$ is the mass of the products formed, $m_{\text{leftover}}$ is the…
12. [fact:3] In a closed system, conservation of mass ensures that the total mass of the initial reagents is accounted for…
13. [fact:3] This mass balance links the initial reagents to both the products formed and the leftover reagent.
14. [fact:2] The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions an…
15. [fact:2] If $Y_{\text{actual}}$ denotes the actual yield and $Y_{\text{theoretical}}$ denotes the theoretical yield, i…
16. [fact:2] Each of these three factors—incomplete reactions, side reactions, and losses during product isolation—reduces…
17. [link] Taken together, these relationships describe how the limiting reagent, the conservation of mass, and the fact…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 12) → reparo 1 (12 reescrita) → checagem PASS.
- reparo 1, frase 12 "Because no mass enters or leaves a closed system, the total mass present before the reaction begins is accoun…": reescrita como "In a closed system, conservation of mass ensures that the total mass of the initial reagents is accounted for…"

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What can we conclude about an estimator if its mean squared error approaches zero as the sample size increases? Resposta do filtro: The estimator is consistent.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The parameter value that maximizes the likelihood function of the observed data.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: \(\operatorname{Var}(\bar{X}_n)=\frac{\sigma^2}{n}\).
- **ACCEPT** (factual, páginas [2]). Pergunta: If one subsequence of a Cauchy sequence converges, what can we say about the convergence of the entire sequence? Resposta do filtro: The entire Cauchy sequence converges to the same limit as the subsequence.
- **ACCEPT** (factual, páginas [2]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The decimal approximations of √2 form a Cauchy sequence of rational numbers that does not converge in Q.
- **ACCEPT** (factual, páginas [2]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Rao-Blackwell theorem say about taking the conditional expectation of an unbiased estimator given a sufficient statistic? Resposta do filtro: It is an unbiased estimator with variance less than or equal to the original estimator’s variance.
- **ACCEPT** (factual, páginas [3]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
- **ACCEPT** (factual, páginas [3]). Pergunta: If theta-hat is the maximum likelihood estimator of theta, what does the invariance of maximum likelihood say about the maximum likelihood estimator of g(theta)? Resposta do filtro: \(g(\hat{\theta})\) is the maximum likelihood estimator of \(g(\theta)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Is the sample mean unbiased when estimating the population mean? Resposta do filtro: Yes. The sample mean is an unbiased estimator of the population mean.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you determine the limiting reagent? Resposta do filtro: Divide the moles of each reagent by its stoichiometric coefficient. The reagent with the smallest ratio is the limiting reagent.
- **ACCEPT** (factual, páginas [4]). Pergunta: Why is the actual yield typically lower than the theoretical yield? Resposta do filtro: Incomplete reactions, side reactions, and losses during product isolation.
- **ACCEPT** (factual, páginas [4]). Pergunta: In a closed system, what is the relationship between the total mass of the starting reagents and the combined mass of the products and any remaining reagent? Resposta do filtro: The total mass of the starting reagents equals the combined mass of the products and any remaining reagent: \(m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What determines which reagent is the limiting reagent in a reaction, and can a given reaction have different limiting reagents across different experiments? Resposta do filtro: The limiting reagent is the one with the smallest ratio of moles to stoichiometric coefficient, \(n_i/\nu_i\). It depends on the amounts mixed, so the same reaction can have different limiting reagents in different experiments.

## synth_en_mixed_20260915_031 (shallow)

### Página 1: Supremum (list, atendida)

Fatos declarados:

1. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.
2. An upper bound of a set A is a number greater than or equal to every element of A.
3. For a non-empty set A bounded below, the infimum of A equals minus the supremum of the set formed by the negatives of the elements of A.

> An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In formal notation, a number $u$ is an upper bound of $A$ if $u \ge a$ for all $a \in A$. Equivalently, every element $a$ in $A$ satisfies $a \le u$. This condition characterizes what it means for a number to bound the set $A$ from above. When two non-empty sets $A$ and $B$ are both bounded above, we can consider the set of all sums $a + b$, where $a \in A$ and $b \in B$. For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. Writing $A + B = \{a + b : a \in A, b \in B\}$, this states that $\sup(A + B) = \sup A + \sup B$. In other words, taking the supremum of the sum of two non-empty sets bounded above yields the same result as adding their individual suprema. A related property connects the infimum of a set to the supremum of the set formed by its negatives. For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the negatives of the elements of $A$. Denoting the set of negatives by $-A = \{-a : a \in A\}$, this relation is written as $\inf A = -\sup(-A)$. That is, for any non-empty set $A$ bounded below, one obtains $\inf A$ by negating $\sup(-A)$.
>
> - An upper bound of a set $A$ is a number $u$ such that $u \ge a$ for every $a \in A$.
> - For non-empty sets $A$ and $B$ bounded above, $\sup(A + B) = \sup A + \sup B$, where $A + B = \{a + b : a \in A, b \in B\}$.
> - For a non-empty set $A$ bounded below, $\inf A = -\sup(-A)$, where $-A = \{-a : a \in A\}$.
>
> Together, these three statements summarize how upper bounds, sums of suprema, and infima via negatives are related.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
2. [fact:2] In formal notation, a number $u$ is an upper bound of $A$ if $u \ge a$ for all $a \in A$.
3. [fact:2] Equivalently, every element $a$ in $A$ satisfies $a \le u$.
4. [fact:2] This condition characterizes what it means for a number to bound the set $A$ from above.
5. [fact:1] When two non-empty sets $A$ and $B$ are both bounded above, we can consider the set of all sums $a + b$, wher…
6. [fact:1] For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the supre…
7. [fact:1] Writing $A + B = \{a + b : a \in A, b \in B\}$, this states that $\sup(A + B) = \sup A + \sup B$.
8. [fact:1] In other words, taking the supremum of the sum of two non-empty sets bounded above yields the same result as …
9. [fact:3] A related property connects the infimum of a set to the supremum of the set formed by its negatives.
10. [fact:3] For a non-empty set $A$ bounded below, the infimum of $A$ equals minus the supremum of the set formed by the …
11. [fact:3] Denoting the set of negatives by $-A = \{-a : a \in A\}$, this relation is written as $\inf A = -\sup(-A)$.
12. [fact:3] That is, for any non-empty set $A$ bounded below, one obtains $\inf A$ by negating $\sup(-A)$.
13. [fact:2] - An upper bound of a set $A$ is a number $u$ such that $u \ge a$ for every $a \in A$.
14. [fact:1] - For non-empty sets $A$ and $B$ bounded above, $\sup(A + B) = \sup A + \sup B$, where $A + B = \{a + b : a \…
15. [fact:3] - For a non-empty set $A$ bounded below, $\inf A = -\sup(-A)$, where $-A = \{-a : a \in A\}$.
16. [link] Together, these three statements summarize how upper bounds, sums of suprema, and infima via negatives are re…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 9, 10) → reparo 1 (9 removida, 10 removida) → checagem PASS.
- reparo 1, frase 9 "If $u$ is an upper bound of $A$ and $v$ is an upper bound of $B$, then $a \le u$ and $b \le v$ for all $a \in…": removida
- reparo 1, frase 10 "Thus, $u + v$ is an upper bound of the set of sums $a + b$.": removida

### Página 2: Supremum (table, atendida)

Fatos declarados:

1. A set has at most one supremum.
2. The rationals lack the least-upper-bound property: there are non-empty subsets of Q bounded above that have no supremum in Q.
3. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.

> A set has at most one supremum. In other words, if a set $A$ has a supremum, that supremum is unique. If $s_1$ and $s_2$ are both suprema of $A$, then $s_1 = s_2$. Because of this uniqueness, we may refer to the supremum of $A$ and denote it by $\sup A$ whenever it exists. However, a supremum need not exist in every number system, even under natural conditions. The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above that have no supremum in $\mathbb{Q}$. Equivalently, there exists a subset $A \subseteq \mathbb{Q}$ with $A \neq \emptyset$ such that $A$ is bounded above, yet no element of $\mathbb{Q}$ is the supremum of $A$.
>
> | Concept | Characterization | Key Property |
> | --- | --- | --- |
> | Supremum ($\sup A$) | Unique when it exists | At most one per set; may not exist in $\mathbb{Q}$ for non-empty subsets bounded above |
> | Lower bound of $A$ | Number $m$ with $m \le a$ for all $a \in A$ | Provides the basis for the infimum |
> | Infimum ($\inf A$) | Greatest of the lower bounds of $A$ | Satisfies $m \le \inf A \le a$ for any lower bound $m$ and all $a \in A$ |
>
> Alongside the supremum, we consider the infimum of a set $A$. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. Specifically, a number $m$ is a lower bound of $A$ when $m \le a$ for every $a \in A$. Among all such lower bounds, the infimum $\inf A$ is the largest, so $\inf A \le a$ for all $a \in A$ and $m \le \inf A$ for every lower bound $m$ of $A$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A set has at most one supremum.
2. [fact:1] In other words, if a set $A$ has a supremum, that supremum is unique.
3. [fact:1] If $s_1$ and $s_2$ are both suprema of $A$, then $s_1 = s_2$.
4. [fact:1] Because of this uniqueness, we may refer to the supremum of $A$ and denote it by $\sup A$ whenever it exists.
5. [fact:2] However, a supremum need not exist in every number system, even under natural conditions.
6. [fact:2] The rationals lack the least-upper-bound property: there are non-empty subsets of $\mathbb{Q}$ bounded above …
7. [fact:2] Equivalently, there exists a subset $A \subseteq \mathbb{Q}$ with $A \neq \emptyset$ such that $A$ is bounded…
8. [fact:1,2,3] | Concept | Characterization | Key Property | | --- | --- | --- | | Supremum ($\sup A$) | Unique when it exis…
9. [link] Alongside the supremum, we consider the infimum of a set $A$.
10. [fact:3] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
11. [fact:3] Specifically, a number $m$ is a lower bound of $A$ when $m \le a$ for every $a \in A$.
12. [fact:3] Among all such lower bounds, the infimum $\inf A$ is the largest, so $\inf A \le a$ for all $a \in A$ and $m …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Supremum (table, atendida)

Fatos declarados:

1. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
2. The supremum of A is the least of the upper bounds of A.
3. The supremum of a set need not belong to the set; the open interval (0, 1) has supremum 1.

> The supremum of a set $A$ is the least of the upper bounds of $A$. In other words, $\sup A$ is an upper bound of $A$ that is less than or equal to every other upper bound of $A$. This characterization identifies $\sup A$ among all upper bounds of $A$. The supremum of a set need not belong to the set itself. For example, the open interval $(0, 1)$ has supremum $1$, even though $1 \notin (0, 1)$. Thus, $\sup A$ can lie outside $A$ while still serving as the least of the upper bounds of $A$.
>
> | Concept | Property |
> | :--- | :--- |
> | Supremum of $A$ | The least of the upper bounds of $A$ |
> | Membership | $\sup A$ need not belong to $A$, as in $\sup(0, 1) = 1$ |
> | Increasing bounded sequence | Converges to the supremum of the set of its terms |
>
> The supremum also describes the limit of certain sequences. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. If $(a_n)$ is an increasing sequence that is bounded above, then $(a_n)$ converges to $\sup\{a_n\}$. In this way, the least of the upper bounds of the set of terms is the limit of the sequence.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The supremum of a set $A$ is the least of the upper bounds of $A$.
2. [fact:2] In other words, $\sup A$ is an upper bound of $A$ that is less than or equal to every other upper bound of $A…
3. [fact:2] This characterization identifies $\sup A$ among all upper bounds of $A$.
4. [fact:3] The supremum of a set need not belong to the set itself.
5. [fact:3] For example, the open interval $(0, 1)$ has supremum $1$, even though $1 \notin (0, 1)$.
6. [fact:2,3] Thus, $\sup A$ can lie outside $A$ while still serving as the least of the upper bounds of $A$.
7. [fact:1,2,3] | Concept | Property | | :--- | :--- | | Supremum of $A$ | The least of the upper bounds of $A$ | | Membershi…
8. [link] The supremum also describes the limit of certain sequences.
9. [fact:1] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
10. [fact:1] If $(a_n)$ is an increasing sequence that is bounded above, then $(a_n)$ converges to $\sup\{a_n\}$.
11. [fact:1,2] In this way, the least of the upper bounds of the set of terms is the limit of the sequence.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Supremum (derivation, atendida)

Fatos declarados:

1. The limit superior of a bounded sequence is the limit, as n grows, of the supremum of the terms with index at least n.
2. If A is non-empty, contained in B and B is bounded above, then the supremum of A is less than or equal to the supremum of B.
3. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in R.

> Suppose that $A$ is a non-empty set, $A$ is contained in $B$, and $B$ is bounded above. Then the supremum of $A$ is less than or equal to the supremum of $B$. In formal notation, if $\emptyset \neq A \subseteq B$ and $B$ is bounded above, then $\sup A \le \sup B$. This order relation between suprema allows us to compare the suprema of nested sets. Consider a bounded sequence $(x_k)$ and, for each index $n$, the set of terms with index at least $n$. Because $(x_k)$ is bounded, this set of tail terms is non-empty and bounded above for every $n$. Moreover, as $n$ grows, the set of terms with index at least $n + 1$ is non-empty and contained in the set of terms with index at least $n$. By the previous result, the supremum of the terms with index at least $n + 1$ is less than or equal to the supremum of the terms with index at least $n$. The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index at least $n$.
>
> $$
> \limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left( \sup_{k \ge n} x_k \right)
> $$
>
> Not every subset of the real numbers $\mathbb{R}$ is bounded above, however. The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is not bounded above in $\mathbb{R}$. Stated another way, there is no real number $M$ such that $n \le M$ for every natural number $n \in \mathbb{N}$.
>
> $$
> \forall M \in \mathbb{R}, \; \exists n \in \mathbb{N} \text{ such that } n > M
> $$
>
> Consequently, the set $\mathbb{N}$ has no upper bound in $\mathbb{R}$ and cannot be treated in the same way as the bounded sets above.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] Suppose that $A$ is a non-empty set, $A$ is contained in $B$, and $B$ is bounded above.
2. [fact:2] Then the supremum of $A$ is less than or equal to the supremum of $B$.
3. [fact:2] In formal notation, if $\emptyset \neq A \subseteq B$ and $B$ is bounded above, then $\sup A \le \sup B$.
4. [fact:2] This order relation between suprema allows us to compare the suprema of nested sets.
5. [fact:1] Consider a bounded sequence $(x_k)$ and, for each index $n$, the set of terms with index at least $n$.
6. [fact:1] Because $(x_k)$ is bounded, this set of tail terms is non-empty and bounded above for every $n$.
7. [fact:2] Moreover, as $n$ grows, the set of terms with index at least $n + 1$ is non-empty and contained in the set of…
8. [fact:2] By the previous result, the supremum of the terms with index at least $n + 1$ is less than or equal to the su…
9. [fact:1] The limit superior of a bounded sequence is the limit, as $n$ grows, of the supremum of the terms with index …
10. [fact:1] $$ \limsup_{n \to \infty} x_n = \lim_{n \to \infty} \left( \sup_{k \ge n} x_k \right) $$
11. [fact:3] Not every subset of the real numbers $\mathbb{R}$ is bounded above, however.
12. [fact:3] The Archimedean property, a consequence of the completeness axiom, says that the set of natural numbers is no…
13. [fact:3] Stated another way, there is no real number $M$ such that $n \le M$ for every natural number $n \in \mathbb{N…
14. [fact:3] $$ \forall M \in \mathbb{R}, \; \exists n \in \mathbb{N} \text{ such that } n > M $$
15. [fact:3] Consequently, the set $\mathbb{N}$ has no upper bound in $\mathbb{R}$ and cannot be treated in the same way a…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 4, 12) → reparo 1 (4 removida, 12 removida) → checagem PASS.
- reparo 1, frase 4 "$$ \emptyset \neq A \subseteq B \implies \sup A \le \sup B $$": removida
- reparo 1, frase 12 "In both of these settings, the existence of an upper bound is essential for taking a supremum.": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: The sum of the suprema of \(A\) and \(B\): \(\sup(A+B)=\sup A+\sup B\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: An upper bound of a set is a number greater than than or equal to every element of the set.
- **ACCEPT** (factual, páginas [1]). Pergunta: If a non-empty set is bounded below, how does its infimum relate to the supremum of the set of its negated elements? Resposta do filtro: The infimum equals the negative of the supremum of the set of its negated elements: \(\inf A = -\sup(-A)\).
- **ANSWERED_ELSEWHERE** (factual, páginas [2], também respondida pela página 3). Pergunta: How many suprema can a set have? Resposta do filtro: At most one.
- **ACCEPT** (factual, páginas [2]). Pergunta: Do the rational numbers have the least-upper-bound property, meaning every non-empty subset of Q that is bounded above has a supremum in Q? Resposta do filtro: No. The rational numbers lack the least-upper-bound property.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A lower bound \(m\) satisfies \(m \le a\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [3]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ACCEPT** (factual, páginas [3]). Pergunta: Which upper bound of A is its supremum? Resposta do filtro: The least upper bound of \(A\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Does the supremum of a set always have to be an element of the set, and what is an example? Resposta do filtro: No. For example, \(\sup(0,1)=1\), but \(1\notin(0,1)\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the limit superior of a bounded sequence? Resposta do filtro: The limit, as \(n\) grows, of the supremum of the terms with index at least \(n\).
- **ACCEPT** (factual, páginas [4]). Pergunta: If a non-empty set A is a subset of a bounded-above set B, how does the supremum of A relate to the supremum of B? Resposta do filtro: \(\sup A \le \sup B\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What does the Archimedean property state about the set of natural numbers in R, and which axiom does it follow from? Resposta do filtro: The set of natural numbers is not bounded above in ℝ; the Archimedean property follows from the completeness axiom.

## synth_en_mixed_20260915_032 (dense)

### Página 1: Expectation (prose, atendida)

Fatos declarados:

1. By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].
2. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
3. Independent variables have zero covariance, but zero covariance does not imply independence.
4. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).

> By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X \mid Y]]$. In other words, taking the expected value of the conditional expectation of $X$ given $Y$ yields the overall expectation of $X$. This identity expresses $E[X]$ by first conditioning on $Y$ to form $E[X \mid Y]$ and then taking the expectation of that quantity. Understanding how expectation behaves under conditioning leads naturally to examining how variance behaves under linear transformations. For constants $a$ and $b$, the variance of $aX + b$ satisfies $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, so adding a constant does not change the variance. Specifically, shifting $X$ by a constant $b$ leaves its variance unchanged, whereas scaling $X$ by a constant $a$ multiplies the variance by $a^2$. Setting $a = 1$ in $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$ gives $\mathrm{Var}(X + b) = \mathrm{Var}(X)$, which directly reflects that adding a constant has no effect on variance. Similarly, setting $b = 0$ shows that $\mathrm{Var}(aX) = a^2 \mathrm{Var}(X)$, isolating the effect of multiplying by $a$. Having seen how variance responds to constants, we next consider how covariance relates to independence. Independent variables have zero covariance, but zero covariance does not imply independence. That is, if $X$ and $Y$ are independent, then $\mathrm{Cov}(X, Y) = 0$. However, knowing that $\mathrm{Cov}(X, Y) = 0$ is not enough to conclude that $X$ and $Y$ are independent. This distinction is important when working with the variance of a sum of two variables. The variance of a sum is $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$. Thus, the variance of $X + Y$ equals the sum of the individual variances $\mathrm{Var}(X)$ and $\mathrm{Var}(Y)$ together with twice the covariance $\mathrm{Cov}(X, Y)$. When $X$ and $Y$ are independent, their covariance is zero, so the formula $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$ simplifies to $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$. Note that this simplification requires only $\mathrm{Cov}(X, Y) = 0$, which holds for independent variables even though zero covariance alone does not imply independence.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of …
2. [fact:1] In other words, taking the expected value of the conditional expectation of $X$ given $Y$ yields the overall …
3. [fact:1] This identity expresses $E[X]$ by first conditioning on $Y$ to form $E[X \mid Y]$ and then taking the expecta…
4. [link] Understanding how expectation behaves under conditioning leads naturally to examining how variance behaves un…
5. [fact:2] For constants $a$ and $b$, the variance of $aX + b$ satisfies $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$, s…
6. [fact:2] Specifically, shifting $X$ by a constant $b$ leaves its variance unchanged, whereas scaling $X$ by a constant…
7. [fact:2] Setting $a = 1$ in $\mathrm{Var}(aX + b) = a^2 \mathrm{Var}(X)$ gives $\mathrm{Var}(X + b) = \mathrm{Var}(X)$…
8. [fact:2] Similarly, setting $b = 0$ shows that $\mathrm{Var}(aX) = a^2 \mathrm{Var}(X)$, isolating the effect of multi…
9. [link] Having seen how variance responds to constants, we next consider how covariance relates to independence.
10. [fact:3] Independent variables have zero covariance, but zero covariance does not imply independence.
11. [fact:3] That is, if $X$ and $Y$ are independent, then $\mathrm{Cov}(X, Y) = 0$.
12. [fact:3] However, knowing that $\mathrm{Cov}(X, Y) = 0$ is not enough to conclude that $X$ and $Y$ are independent.
13. [link] This distinction is important when working with the variance of a sum of two variables.
14. [fact:4] The variance of a sum is $\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)$.
15. [fact:4] Thus, the variance of $X + Y$ equals the sum of the individual variances $\mathrm{Var}(X)$ and $\mathrm{Var}(…
16. [fact:3,4] When $X$ and $Y$ are independent, their covariance is zero, so the formula $\mathrm{Var}(X + Y) = \mathrm{Var…
17. [fact:3,4] Note that this simplification requires only $\mathrm{Cov}(X, Y) = 0$, which holds for independent variables e…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Estimators (derivation, atendida)

Fatos declarados:

1. An estimator is unbiased when its expectation equals the parameter being estimated.
2. By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).
3. The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter.

> When evaluating an estimator $\hat{\theta}$ for an unknown parameter $\theta$, a central property to examine is whether it is unbiased. An estimator is unbiased when its expectation equals the parameter being estimated. In formal notation, this condition is written as
>
> $$
> \mathbb{E}[\hat{\theta}] = \theta.
> $$
>
> If this equality holds, then on average the estimator hits the target parameter $\theta$ without systematic overestimation or underestimation. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. Thus, once the maximum likelihood estimator $\hat{\theta}$ is obtained, applying the function $g$ directly to $\hat{\theta}$ yields the maximum likelihood estimator $g(\hat{\theta})$ for the transformed parameter $g(\theta)$. The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. Expressed symbolically, the mean squared error is given by
>
> $$
> \mathrm{MSE}(\hat{\theta}) = \mathbb{E}\left[(\hat{\theta} - \theta)^2\right].
> $$
>
> When the estimator $\hat{\theta}$ is unbiased, we may substitute $\theta = \mathbb{E}[\hat{\theta}]$ from the unbiasedness condition directly into this expression. This substitution gives
>
> $$
> \mathrm{MSE}(\hat{\theta}) = \mathbb{E}\left[(\hat{\theta} - \mathbb{E}[\hat{\theta}])^2\right].
> $$
>
> Together, unbiasedness, the invariance of maximum likelihood, and the mean squared error provide a coherent basis for describing and evaluating estimators.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] When evaluating an estimator $\hat{\theta}$ for an unknown parameter $\theta$, a central property to examine …
2. [fact:1] An estimator is unbiased when its expectation equals the parameter being estimated.
3. [link] In formal notation, this condition is written as
4. [fact:1] $$ \mathbb{E}[\hat{\theta}] = \theta. $$
5. [fact:1] If this equality holds, then on average the estimator hits the target parameter $\theta$ without systematic o…
6. [fact:2] By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, t…
7. [fact:2] Thus, once the maximum likelihood estimator $\hat{\theta}$ is obtained, applying the function $g$ directly to…
8. [fact:3] The mean squared error of an estimator is the expectation of the squared difference between the estimator and…
9. [link] Expressed symbolically, the mean squared error is given by
10. [fact:3] $$ \mathrm{MSE}(\hat{\theta}) = \mathbb{E}\left[(\hat{\theta} - \theta)^2\right]. $$
11. [fact:1,3] When the estimator $\hat{\theta}$ is unbiased, we may substitute $\theta = \mathbb{E}[\hat{\theta}]$ from the…
12. [link] This substitution gives
13. [fact:1,3] $$ \mathrm{MSE}(\hat{\theta}) = \mathbb{E}\left[(\hat{\theta} - \mathbb{E}[\hat{\theta}])^2\right]. $$
14. [link] Together, unbiasedness, the invariance of maximum likelihood, and the mean squared error provide a coherent b…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6, 9) → reparo 1 (6 removida, 9 removida) → checagem PASS.
- reparo 1, frase 6 "In many problems, we are interested not only in $\theta$ itself, but also in a function of that parameter, $g…": removida
- reparo 1, frase 9 "To assess how close an estimator $\hat{\theta}$ is to the parameter $\theta$, we also consider its mean squar…": removida

### Página 3: Cauchy sequences (prose, atendida)

Fatos declarados:

1. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
2. The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero.
3. Every closed subset of a complete metric space is itself complete with the same metric.

> By the Cauchy criterion for series, a series $\sum a_k$ converges if and only if, for every $\varepsilon > 0$, there exists an index $N$ such that any finite sum of consecutive terms beyond $N$ has absolute value less than $\varepsilon$. In symbols, for every $\varepsilon > 0$, there is an index $N$ such that whenever $m \ge n > N$, we have $|\sum_{k=n}^{m} a_k| < \varepsilon$. This equivalence means that convergence of the series is completely characterized by the smallness of these tail sums. Both directions hold: if the series converges, then every such sum of consecutive terms beyond a sufficiently large index is bounded in absolute value by $\varepsilon$, and conversely, if such an index exists for every $\varepsilon > 0$, then the series converges. The real numbers can be constructed as equivalence classes of Cauchy sequences of rational numbers, where two sequences are equivalent when their difference tends to zero. Specifically, if $(x_n)$ and $(y_n)$ are Cauchy sequences of rationals, they belong to the same class if and only if $x_n - y_n \to 0$. Each real number is thus represented by a collection of Cauchy sequences of rationals that all differ from one another by quantities tending to zero. In this construction, two different Cauchy sequences of rationals represent the same real number precisely when their termwise difference approaches zero. In a complete metric space $(X, d)$, every closed subset $F \subseteq X$ is itself complete with the same metric $d$. That is, restricting the metric $d$ from $X$ to the closed subset $F$ yields a complete metric space $(F, d)$. No new metric is needed for $F$ to be complete, because the original metric of the ambient space already makes $F$ complete whenever $F$ is closed in $X$. Together, these three results illustrate how Cauchy sequences govern convergence of series, the construction of the real numbers, and the completeness of closed subsets.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] By the Cauchy criterion for series, a series $\sum a_k$ converges if and only if, for every $\varepsilon > 0$…
2. [fact:1] In symbols, for every $\varepsilon > 0$, there is an index $N$ such that whenever $m \ge n > N$, we have $|\s…
3. [fact:1] This equivalence means that convergence of the series is completely characterized by the smallness of these t…
4. [fact:1] Both directions hold: if the series converges, then every such sum of consecutive terms beyond a sufficiently…
5. [fact:2] The real numbers can be constructed as equivalence classes of Cauchy sequences of rational numbers, where two…
6. [fact:2] Specifically, if $(x_n)$ and $(y_n)$ are Cauchy sequences of rationals, they belong to the same class if and …
7. [fact:2] Each real number is thus represented by a collection of Cauchy sequences of rationals that all differ from on…
8. [fact:2] In this construction, two different Cauchy sequences of rationals represent the same real number precisely wh…
9. [fact:3] In a complete metric space $(X, d)$, every closed subset $F \subseteq X$ is itself complete with the same met…
10. [fact:3] That is, restricting the metric $d$ from $X$ to the closed subset $F$ yields a complete metric space $(F, d)$.
11. [fact:3] No new metric is needed for $F$ to be complete, because the original metric of the ambient space already make…
12. [link] Together, these three results illustrate how Cauchy sequences govern convergence of series, the construction …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Supremum (prose, atendida)

Fatos declarados:

1. An upper bound of a set A is a number greater than or equal to every element of A.
2. The infimum of A is the greatest of the lower bounds of A, that is, of the numbers less than or equal to every element of A.
3. For non-empty sets A and B bounded above, the supremum of the set of sums a + b is the sum of the suprema of A and B.
4. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.

> An upper bound of a set $A$ is a number greater than or equal to every element of $A$. In other words, a number $M$ is an upper bound of $A$ whenever $a \le M$ holds for every $a \in A$. No element of the set $A$ can exceed such a number $M$. If $M$ satisfies this inequality for all elements $a$ in $A$, then $M$ bounds the set $A$ from above. Thus, the condition $a \le M$ for all $a \in A$ characterizes what it means for $M$ to be an upper bound of $A$. Analogously, a lower bound of a set $A$ is a number less than or equal to every element of $A$. That is, a number $m$ is a lower bound of $A$ when $m \le a$ holds for every $a \in A$. The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to every element of $A$. If $L$ denotes the infimum of $A$, then $L$ is itself a lower bound of $A$, so $L \le a$ for all $a \in A$. Moreover, because $L$ is the greatest among all lower bounds of $A$, any number $m$ satisfying $m \le a$ for all $a \in A$ must also satisfy $m \le L$. For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the suprema of $A$ and $B$. More precisely, if we consider the set $A + B = \{a + b : a \in A, b \in B\}$, then $\sup(A + B) = \sup A + \sup B$. Here $A$ and $B$ are both non-empty and bounded above, so each set has elements and upper bounds. Taking an arbitrary element $a$ from $A$ and an arbitrary element $b$ from $B$ produces the sum $a + b$ in $A + B$. The supremum of all such sums $a + b$ equals the sum of the supremum of $A$ and the supremum of $B$. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. Let $(x_n)$ be an increasing sequence such that the set of its terms $\{x_n\}$ is bounded above. Because the set of terms $\{x_n\}$ is bounded above, there exists a number $M$ such that $x_n \le M$ for every term $x_n$ in the sequence. Under these two conditions, the sequence $(x_n)$ converges, and its limit is $\sup \{x_n\}$. In other words, as the sequence progresses, its terms approach the supremum of the set of all its terms.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] An upper bound of a set $A$ is a number greater than or equal to every element of $A$.
2. [fact:1] In other words, a number $M$ is an upper bound of $A$ whenever $a \le M$ holds for every $a \in A$.
3. [fact:1] No element of the set $A$ can exceed such a number $M$.
4. [fact:1] If $M$ satisfies this inequality for all elements $a$ in $A$, then $M$ bounds the set $A$ from above.
5. [fact:1] Thus, the condition $a \le M$ for all $a \in A$ characterizes what it means for $M$ to be an upper bound of $…
6. [fact:2] Analogously, a lower bound of a set $A$ is a number less than or equal to every element of $A$.
7. [fact:2] That is, a number $m$ is a lower bound of $A$ when $m \le a$ holds for every $a \in A$.
8. [fact:2] The infimum of $A$ is the greatest of the lower bounds of $A$, that is, of the numbers less than or equal to …
9. [fact:2] If $L$ denotes the infimum of $A$, then $L$ is itself a lower bound of $A$, so $L \le a$ for all $a \in A$.
10. [fact:2] Moreover, because $L$ is the greatest among all lower bounds of $A$, any number $m$ satisfying $m \le a$ for …
11. [fact:3] For non-empty sets $A$ and $B$ bounded above, the supremum of the set of sums $a + b$ is the sum of the supre…
12. [fact:3] More precisely, if we consider the set $A + B = \{a + b : a \in A, b \in B\}$, then $\sup(A + B) = \sup A + \…
13. [fact:1,3] Here $A$ and $B$ are both non-empty and bounded above, so each set has elements and upper bounds.
14. [fact:3] Taking an arbitrary element $a$ from $A$ and an arbitrary element $b$ from $B$ produces the sum $a + b$ in $A…
15. [fact:3] The supremum of all such sums $a + b$ equals the sum of the supremum of $A$ and the supremum of $B$.
16. [fact:4] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
17. [fact:4] Let $(x_n)$ be an increasing sequence such that the set of its terms $\{x_n\}$ is bounded above.
18. [fact:1,4] Because the set of terms $\{x_n\}$ is bounded above, there exists a number $M$ such that $x_n \le M$ for ever…
19. [fact:4] Under these two conditions, the sequence $(x_n)$ converges, and its limit is $\sup \{x_n\}$.
20. [fact:4] In other words, as the sequence progresses, its terms approach the supremum of the set of all its terms.

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 17) → reparo 1 (17 reescrita) → checagem PASS.
- reparo 1, frase 17 "Let $(x_n)$ be an increasing sequence, meaning its terms satisfy $x_n \le x_{n+1}$, and suppose that the set …": reescrita como "Let $(x_n)$ be an increasing sequence such that the set of its terms $\{x_n\}$ is bounded above."

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: What does the law of total expectation state about the relationship between the expectation of X and the conditional expectation of X given Y? Resposta do filtro: \(E[X] = E[E[X \mid Y]]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\). Adding a constant does not change the variance.
- **ACCEPT** (factual, páginas [1]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not mean that the variables are independent.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: \(\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y) + 2\mathrm{Cov}(X, Y)\)
- **ACCEPT** (factual, páginas [2]). Pergunta: What makes an estimator unbiased? Resposta do filtro: An estimator is unbiased when its expectation equals the parameter being estimated: \(\mathbb{E}[\hat{\theta}] = \theta\).
- **ACCEPT** (factual, páginas [2]). Pergunta: If theta-hat is the maximum likelihood estimator of theta, what does the invariance of maximum likelihood say about the maximum likelihood estimator of g(theta)? Resposta do filtro: g(θ̂) is the maximum likelihood estimator of g(θ).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the mean squared error of an estimator defined? Resposta do filtro: The mean squared error is the expectation of the squared difference between the estimator and the parameter: \(\mathrm{MSE}(\hat{\theta})=\mathbb{E}[(\hat{\theta}-\theta)^2]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series \(\sum a_k\) converges if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that \(\left|\sum_{k=n}^{m} a_k\right|<\varepsilon\) whenever \(m\ge n>N\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How are the real numbers built from Cauchy sequences of rational numbers, and when are two such sequences considered equivalent? Resposta do filtro: The real numbers are constructed as equivalence classes of Cauchy sequences of rational numbers. Two sequences are equivalent if and only if their termwise difference tends to zero.
- **ACCEPT** (factual, páginas [3]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes. A closed subset of a complete metric space is complete under the same metric.
- **ACCEPT** (factual, páginas [4]). Pergunta: What does it mean for a number to be an upper bound of a set? Resposta do filtro: A number \(M\) is an upper bound of a set \(A\) if \(a \le M\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the infimum of A, and what characterizes the lower bounds of A? Resposta do filtro: The infimum of \(A\) is its greatest lower bound. A number \(m\) is a lower bound of \(A\) if \(m \le a\) for every \(a \in A\).
- **ACCEPT** (factual, páginas [4]). Pergunta: If A and B are non-empty sets that are bounded above, what is the supremum of the set of all sums a + b? Resposta do filtro: \(\sup(A+B)=\sup A+\sup B\).
- **ACCEPT** (factual, páginas [4]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ACCEPT** (multi_hop, páginas [1, 2]). Pergunta: What does the law of total expectation state about the expectation of X, and when is an estimator unbiased? Resposta do filtro: The law of total expectation states that \(E[X] = E[E[X \mid Y]]\). An estimator \(\hat{\theta}\) is unbiased when \(E[\hat{\theta}] = \theta\).
- **ACCEPT** (multi_hop, páginas [2, 3]). Pergunta: What does it mean for an estimator to be unbiased, and what is the Cauchy criterion for the convergence of a series? Resposta do filtro: An estimator \(\hat{\theta}\) is unbiased when its expectation equals the parameter being estimated: \(\mathbb{E}[\hat{\theta}] = \theta\). By the Cauchy criterion, a series \(\sum a_k\) converges if and only if, for every \(\varepsilon > 0\), there is an index \(N\) such that whenever \(m \ge n > N\), \(\left|\sum_{k=n}^{m} a_k\right| < \varepsilon\).
- **ACCEPT** (multi_hop, páginas [3, 4]). Pergunta: What does the Cauchy criterion for series state about when a series converges, and what is an upper bound of a set? Resposta do filtro: A series \(\sum a_k\) converges if and only if, for every \(\varepsilon>0\), there is an index \(N\) such that \(\left|\sum_{k=n}^{m}a_k\right|<\varepsilon\) whenever \(m\ge n>N\). An upper bound of a set \(A\) is a number \(M\) such that \(a\le M\) for every \(a\in A\).

## synth_en_mixed_20260915_033 (shallow)

### Página 1: Cauchy sequences (table, atendida)

Fatos declarados:

1. In R every Cauchy sequence converges; this is equivalent to the completeness of R.
2. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
3. The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero.
4. Every Cauchy sequence of real numbers is bounded.

> Every Cauchy sequence of real numbers is bounded. In other words, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound $M$ such that $|x_n| \le M$ for all $n$. This boundedness property holds for every Cauchy sequence in $\mathbb{R}$ without exception. Beyond being bounded, in $\mathbb{R}$ every Cauchy sequence converges; this is equivalent to the completeness of $\mathbb{R}$. That is, every Cauchy sequence $(x_n)$ in $\mathbb{R}$ has a limit $x \in \mathbb{R}$ with $x_n \to x$, and this convergence property is equivalent to $\mathbb{R}$ being complete. Together, these two facts show that any Cauchy sequence of real numbers is both bounded and convergent in $\mathbb{R}$.
>
> | Property or result | Setting | Statement |
> | --- | --- | --- |
> | Boundedness | $\mathbb{R}$ | Every Cauchy sequence of real numbers is bounded. |
> | Completeness | $\mathbb{R}$ | Every Cauchy sequence in $\mathbb{R}$ converges, which is equivalent to the completeness of $\mathbb{R}$. |
> | Construction of $\mathbb{R}$ | $\mathbb{Q}$ | Real numbers can be constructed as equivalence classes of Cauchy sequences of rationals whose difference tends to zero. |
> | Banach fixed-point theorem | Non-empty complete metric space | Every contraction of a non-empty complete metric space into itself has exactly one fixed point. |
>
> The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero. Specifically, if $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{Q}$, they belong to the same equivalence class when $a_n - b_n \to 0$. In this way, each real number corresponds to an equivalence class of Cauchy sequences of rational numbers. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. If $X$ is a non-empty complete metric space and $T : X \to X$ is a contraction, then there is a unique $x \in X$ such that $T(x) = x$. Thus, completeness is central to both the convergence of Cauchy sequences in $\mathbb{R}$ and the existence and uniqueness of fixed points for contractions on complete metric spaces.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] Every Cauchy sequence of real numbers is bounded.
2. [fact:4] In other words, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound $M$ such that…
3. [fact:4] This boundedness property holds for every Cauchy sequence in $\mathbb{R}$ without exception.
4. [fact:1] Beyond being bounded, in $\mathbb{R}$ every Cauchy sequence converges; this is equivalent to the completeness…
5. [fact:1] That is, every Cauchy sequence $(x_n)$ in $\mathbb{R}$ has a limit $x \in \mathbb{R}$ with $x_n \to x$, and t…
6. [fact:1,4] Together, these two facts show that any Cauchy sequence of real numbers is both bounded and convergent in $\m…
7. [fact:1,2,3,4] | Property or result | Setting | Statement | | --- | --- | --- | | Boundedness | $\mathbb{R}$ | Every Cauchy …
8. [fact:3] The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equi…
9. [fact:3] Specifically, if $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{Q}$, they belong to the same equivalenc…
10. [fact:3] In this way, each real number corresponds to an equivalence class of Cauchy sequences of rational numbers.
11. [fact:2] By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exa…
12. [fact:2] If $X$ is a non-empty complete metric space and $T : X \to X$ is a contraction, then there is a unique $x \in…
13. [fact:1,2] Thus, completeness is central to both the convergence of Cauchy sequences in $\mathbb{R}$ and the existence a…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Cauchy sequences (list, atendida)

Fatos declarados:

1. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
2. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than 1 at each step, is Cauchy.
3. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.

> A sequence $(a_n)$ is Cauchy when, for every $\varepsilon > 0$, there is an index $N$ beyond which any two terms are less than $\varepsilon$ apart. In symbols, this condition requires that $|a_m - a_n| < \varepsilon$ whenever both $m > N$ and $n > N$. Because the bound $\varepsilon$ can be chosen arbitrarily small, the terms must eventually cluster together within any prescribed tolerance.
>
> - A sequence is Cauchy if for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \varepsilon$ for all $m, n > N$.
> - A contractive sequence, in which $|a_{n+1} - a_n| \le c |a_n - a_{n-1}|$ for some fixed factor $0 \le c < 1$, is always Cauchy.
> - Having consecutive differences $|a_{n+1} - a_n|$ tend to zero does not guarantee that a sequence is Cauchy, as shown by the partial sums of the harmonic series.
>
> A contractive sequence satisfies the Cauchy condition because the distance between consecutive terms shrinks by at least a fixed factor $c < 1$ at each step. By applying this inequality repeatedly, the step size $|a_{n+1} - a_n|$ is bounded by $c^{n-1} |a_2 - a_1|$, so consecutive gaps decay geometrically. When we bound the distance $|a_m - a_n|$ between any two terms with $m > n$ by summing the consecutive differences between them, the resulting sum is controlled by a geometric factor that can be made smaller than any $\varepsilon > 0$ for large $n$. Thus, shrinking consecutive steps by a fixed factor strictly less than $1$ forces all terms beyond a suitable index to lie within $\varepsilon$ of one another. By contrast, consecutive differences tending to zero is not enough for a sequence to be Cauchy. Even if $|a_{n+1} - a_n|$ approaches zero as $n$ grows, the accumulated distance $|a_m - a_n|$ between terms that are far apart need not become arbitrarily small. The partial sums of the harmonic series provide a counterexample to this tempting assumption.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A sequence $(a_n)$ is Cauchy when, for every $\varepsilon > 0$, there is an index $N$ beyond which any two te…
2. [fact:1] In symbols, this condition requires that $|a_m - a_n| < \varepsilon$ whenever both $m > N$ and $n > N$.
3. [fact:1] Because the bound $\varepsilon$ can be chosen arbitrarily small, the terms must eventually cluster together w…
4. [fact:1] - A sequence is Cauchy if for every $\varepsilon > 0$ there exists an index $N$ such that $|a_m - a_n| < \var…
5. [fact:2] - A contractive sequence, in which $|a_{n+1} - a_n| \le c |a_n - a_{n-1}|$ for some fixed factor $0 \le c < 1…
6. [fact:3] - Having consecutive differences $|a_{n+1} - a_n|$ tend to zero does not guarantee that a sequence is Cauchy,…
7. [fact:2] A contractive sequence satisfies the Cauchy condition because the distance between consecutive terms shrinks …
8. [fact:2] By applying this inequality repeatedly, the step size $|a_{n+1} - a_n|$ is bounded by $c^{n-1} |a_2 - a_1|$, …
9. [fact:2] When we bound the distance $|a_m - a_n|$ between any two terms with $m > n$ by summing the consecutive differ…
10. [fact:2] Thus, shrinking consecutive steps by a fixed factor strictly less than $1$ forces all terms beyond a suitable…
11. [fact:3] By contrast, consecutive differences tending to zero is not enough for a sequence to be Cauchy.
12. [fact:3] Even if $|a_{n+1} - a_n|$ approaches zero as $n$ grows, the accumulated distance $|a_m - a_n|$ between terms …
13. [fact:3] The partial sums of the harmonic series provide a counterexample to this tempting assumption.

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 3, 15) → reparo 1 (3 removida, 15 removida) → checagem PASS.
- reparo 1, frase 3 "Instead of comparing terms to a single target value, this criterion measures how close the terms of the seque…": removida
- reparo 1, frase 15 "In that sequence, each new term adds a smaller increment than the last, yet the total distance between well-s…": removida

### Página 3: Cauchy sequences (derivation, atendida)

Fatos declarados:

1. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
2. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
3. Every convergent sequence in R is Cauchy.

> Every convergent sequence in $\mathbb{R}$ is Cauchy. This property is central to the study of convergence in analysis. Whenever a sequence in $\mathbb{R}$ converges, it must be a Cauchy sequence. A similar characterization applies to infinite series through the Cauchy criterion for series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\epsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\epsilon$. In other words, the convergence of a series is equivalent to the condition that, given any $\epsilon > 0$, we can find an index $N$ such that for all indices $m \ge n > N$, the sum of the terms from $n$ to $m$ satisfies
>
> $$
> \left| \sum_{k=n}^{m} a_k \right| < \epsilon.
> $$
>
> Thus, the absolute value of any finite block of consecutive terms beyond $N$ remains strictly smaller than $\epsilon$. Conversely, if every such sum of consecutive terms beyond some index has absolute value less than $\epsilon$ for every positive $\epsilon$, then the series converges. The Cauchy criterion also extends to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\epsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. That is, for any $\epsilon > 0$, there exists an index $N$ such that for all $n, m > N$ and every $x$ in the set,
>
> $$
> |f_n(x) - f_m(x)| < \epsilon.
> $$
>
> This condition is both necessary and sufficient for the sequence of functions $(f_n)$ to converge uniformly on the given set. If the inequality holds for all $x$ in the set beyond a single index $N$ for each positive $\epsilon$, then uniform convergence on that set is guaranteed.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] Every convergent sequence in $\mathbb{R}$ is Cauchy.
2. [link] This property is central to the study of convergence in analysis.
3. [fact:3] Whenever a sequence in $\mathbb{R}$ converges, it must be a Cauchy sequence.
4. [link] A similar characterization applies to infinite series through the Cauchy criterion for series.
5. [fact:2] By the Cauchy criterion for series, a series converges if and only if, for every positive $\epsilon$, there i…
6. [fact:2] In other words, the convergence of a series is equivalent to the condition that, given any $\epsilon > 0$, we…
7. [fact:2] $$ \left| \sum_{k=n}^{m} a_k \right| < \epsilon. $$
8. [fact:2] Thus, the absolute value of any finite block of consecutive terms beyond $N$ remains strictly smaller than $\…
9. [fact:2] Conversely, if every such sum of consecutive terms beyond some index has absolute value less than $\epsilon$ …
10. [fact:1] The Cauchy criterion also extends to sequences of functions on a set.
11. [fact:1] By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and …
12. [fact:1] That is, for any $\epsilon > 0$, there exists an index $N$ such that for all $n, m > N$ and every $x$ in the …
13. [fact:1] $$ |f_n(x) - f_m(x)| < \epsilon. $$
14. [fact:1] This condition is both necessary and sufficient for the sequence of functions $(f_n)$ to converge uniformly o…
15. [fact:1] If the inequality holds for all $x$ in the set beyond a single index $N$ for each positive $\epsilon$, then u…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Cauchy sequences (list, atendida)

Fatos declarados:

1. Every closed subset of a complete metric space is itself complete with the same metric.
2. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
3. The product of two Cauchy sequences of real numbers is a Cauchy sequence.

> The study of Cauchy sequences relies on several fundamental properties of completeness and convergence. Every closed subset of a complete metric space is itself complete with the same metric. In other words, if $(X, d)$ is a complete metric space and $F \subseteq X$ is a closed subset, then $(F, d)$ is also a complete metric space. Completeness is therefore inherited by any closed subset when the original metric $d$ is restricted to that subset. Another key property connects the convergence of a Cauchy sequence to the behavior of its subsequences. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. Specifically, if $(x_n)$ is a Cauchy sequence and a subsequence $(x_{n_k})$ converges to a limit $L$, then the entire sequence $(x_n)$ converges to $L$ as well. Thus, finding a single convergent subsequence is enough to establish the convergence of the full Cauchy sequence and determine its limit.
>
> - Every closed subset $F$ of a complete metric space $(X, d)$ is complete with the same metric $d$.
> - A Cauchy sequence $(x_n)$ that possesses a subsequence $(x_{n_k})$ converging to $L$ must itself converge to $L$.
> - The product $(a_n b_n)$ of two Cauchy sequences $(a_n)$ and $(b_n)$ of real numbers is also a Cauchy sequence.
>
> When working with real numbers, Cauchy sequences also behave well under multiplication. The product of two Cauchy sequences of real numbers is a Cauchy sequence. That is, if $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then their termwise product $(a_n b_n)$ is a Cauchy sequence in $\mathbb{R}$. Together, these three properties provide essential tools for working with Cauchy sequences in metric spaces and in the real numbers.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] The study of Cauchy sequences relies on several fundamental properties of completeness and convergence.
2. [fact:1] Every closed subset of a complete metric space is itself complete with the same metric.
3. [fact:1] In other words, if $(X, d)$ is a complete metric space and $F \subseteq X$ is a closed subset, then $(F, d)$ …
4. [fact:1] Completeness is therefore inherited by any closed subset when the original metric $d$ is restricted to that s…
5. [link] Another key property connects the convergence of a Cauchy sequence to the behavior of its subsequences.
6. [fact:2] If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
7. [fact:2] Specifically, if $(x_n)$ is a Cauchy sequence and a subsequence $(x_{n_k})$ converges to a limit $L$, then th…
8. [fact:2] Thus, finding a single convergent subsequence is enough to establish the convergence of the full Cauchy seque…
9. [fact:1] - Every closed subset $F$ of a complete metric space $(X, d)$ is complete with the same metric $d$.
10. [fact:2] - A Cauchy sequence $(x_n)$ that possesses a subsequence $(x_{n_k})$ converging to $L$ must itself converge t…
11. [fact:3] - The product $(a_n b_n)$ of two Cauchy sequences $(a_n)$ and $(b_n)$ of real numbers is also a Cauchy sequen…
12. [fact:3] When working with real numbers, Cauchy sequences also behave well under multiplication.
13. [fact:3] The product of two Cauchy sequences of real numbers is a Cauchy sequence.
14. [fact:3] That is, if $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then their termwise product $(a_n b_n)$…
15. [link] Together, these three properties provide essential tools for working with Cauchy sequences in metric spaces a…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in ℝ converges to a limit in ℝ, and this property is equivalent to ℝ being complete.
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Banach fixed-point theorem guarantee about a contraction on a non-empty complete metric space? Resposta do filtro: Every contraction of a non-empty complete metric space into itself has exactly one fixed point.
- **ACCEPT** (factual, páginas [1]). Pergunta: How are the real numbers constructed from Cauchy sequences of rational numbers, and when are two such sequences considered equivalent? Resposta do filtro: Real numbers are constructed as equivalence classes of Cauchy sequences of rational numbers. Two such sequences \((a_n)\) and \((b_n)\) are equivalent when \(a_n-b_n\to 0\).
- **ACCEPT** (factual, páginas [1]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: A sequence \((a_n)\) is Cauchy if, for every \(\varepsilon>0\), there exists an index \(N\) such that \(|a_m-a_n|<\varepsilon\) for all \(m,n>N\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What is a contractive sequence, and is it Cauchy? Resposta do filtro: A contractive sequence satisfies \(|a_{n+1}-a_n| \le c|a_n-a_{n-1}|\) for some fixed \(0 \le c < 1\). It is always Cauchy.
- **ACCEPT** (factual, páginas [2]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series are a counterexample.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: For every \(\epsilon>0\), there is an index \(N\) such that for all \(n,m>N\) and every \(x\) in the set, \(|f_n(x)-f_m(x)|<\epsilon\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every \(\epsilon>0\), there is an index \(N\) such that for all \(m \ge n > N\), \(\left|\sum_{k=n}^{m} a_k\right|<\epsilon\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ACCEPT** (factual, páginas [4]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes. Every closed subset of a complete metric space is complete under the same metric.
- **ANSWERED_ELSEWHERE** (factual, páginas [4], também respondida pela página 1). Pergunta: If one subsequence of a Cauchy sequence converges, what can we say about the convergence of the entire sequence? Resposta do filtro: The entire sequence converges to the same limit as the subsequence.
- **ACCEPT** (factual, páginas [4]). Pergunta: When two Cauchy sequences of real numbers are multiplied, is the resulting sequence also a Cauchy sequence? Resposta do filtro: Yes. The termwise product of two Cauchy sequences of real numbers is also a Cauchy sequence.

## synth_en_mixed_20260915_034 (dense)

### Página 1: Gas laws (derivation, atendida)

Fatos declarados:

1. The compressibility factor Z = PV/(nRT) equals 1 for an ideal gas, and its departure from 1 measures how far a real gas deviates from ideal behaviour.
2. The gas constant R is approximately 8.314 J per mole per kelvin.
3. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.

> To describe how gases behave, we begin with the compressibility factor $Z$, which is defined as $Z = PV/(nRT)$. For an ideal gas, this ratio $Z$ equals $1$.
>
> $$
> Z = \frac{PV}{nRT} = 1
> $$
>
> When a real gas is considered instead, $Z$ may differ from $1$. The departure of $Z$ from $1$ measures how far a real gas deviates from ideal behaviour. In other words, the closer $Z$ is to $1$, the more closely the real gas follows ideal behaviour, whereas a larger difference from $1$ indicates a greater deviation. In the expression $Z = PV/(nRT)$, the quantity $R$ is the gas constant. The gas constant $R$ is approximately $8.314\text{ J}$ per mole per kelvin. Because $R$ appears directly in $Z = PV/(nRT)$, its value links the product $PV$ to $nT$ in the ratio. We can also consider a mixture of gases at a given volume and temperature. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. That is, if we isolate one gas from the mixture while keeping the volume and temperature unchanged, the pressure it exerts by itself is its partial pressure. Applying the compressibility factor to that single gas at the same volume and temperature, its pressure $P_i$ satisfies the same relation $Z = P_i V / (n_i R T)$ when it is alone. If the gas behaves ideally, so that $Z = 1$, this relation becomes $P_i V / (n_i R T) = 1$.
>
> $$
> P_i = \frac{n_i R T}{V}
> $$

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] To describe how gases behave, we begin with the compressibility factor $Z$, which is defined as $Z = PV/(nRT)…
2. [fact:1] For an ideal gas, this ratio $Z$ equals $1$.
3. [fact:1] $$ Z = \frac{PV}{nRT} = 1 $$
4. [fact:1] When a real gas is considered instead, $Z$ may differ from $1$.
5. [fact:1] The departure of $Z$ from $1$ measures how far a real gas deviates from ideal behaviour.
6. [fact:1] In other words, the closer $Z$ is to $1$, the more closely the real gas follows ideal behaviour, whereas a la…
7. [fact:2] In the expression $Z = PV/(nRT)$, the quantity $R$ is the gas constant.
8. [fact:2] The gas constant $R$ is approximately $8.314\text{ J}$ per mole per kelvin.
9. [fact:1] Because $R$ appears directly in $Z = PV/(nRT)$, its value links the product $PV$ to $nT$ in the ratio.
10. [link] We can also consider a mixture of gases at a given volume and temperature.
11. [fact:3] The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temper…
12. [fact:3] That is, if we isolate one gas from the mixture while keeping the volume and temperature unchanged, the press…
13. [fact:1,3] Applying the compressibility factor to that single gas at the same volume and temperature, its pressure $P_i$…
14. [fact:1,3] If the gas behaves ideally, so that $Z = 1$, this relation becomes $P_i V / (n_i R T) = 1$.
15. [fact:1,3] $$ P_i = \frac{n_i R T}{V} $$

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 9, 17) → reparo 1 (9 removida, 17 removida) → checagem PASS.
- reparo 1, frase 9 "Using this approximate value of $8.314\text{ J}$ per mole per kelvin allows the denominator $nRT$ to be evalu…": removida
- reparo 1, frase 17 "Thus, the partial pressure of the gas in the mixture is given by the same expression as the pressure it would…": removida

### Página 2: Limiting reagent (prose, atendida)

Fatos declarados:

1. Which reagent is limiting depends on the amounts mixed, not on the identity of the substances, so the same reaction can have different limiting reagents in different experiments.
2. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product.
3. The reagent present in the smaller mass is not necessarily the limiting reagent.

> In any chemical process, determining which reagent is limiting depends entirely on the amounts mixed rather than on the identity of the substances involved. Because the identity of the reactants alone does not fix which one will run out first, the same reaction can have different limiting reagents in different experiments. One experiment may be limited by one reactant simply because of the proportions chosen, whereas another experiment using the exact same substances can be limited by a different reactant when those proportions change. Thus, identifying the limiting reagent is always a question of the specific quantities combined in a given trial. Whenever the amounts mixed vary from one run to another, the identity of the limiting reagent can vary with them. Once a reaction has been carried out, the actual yield usually falls below the theoretical yield. This shortfall occurs because of incomplete reactions, side reactions, and losses while isolating the product. Incomplete reactions, side reactions, and losses while isolating the product usually cause the actual yield to fall below the theoretical yield. As a result, the amount of product obtained in practice is ordinarily less than the maximum amount predicted. When comparing the amounts mixed, it is also important to note that the reagent present in the smaller mass is not necessarily the limiting reagent. A smaller mass by itself does not guarantee that a substance will be the one that limits the reaction. Relying solely on which reactant has the smaller mass can therefore lead to the wrong conclusion about which reagent is limiting. Instead, one must remember that having the smaller mass does not automatically make a reagent the limiting reagent.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] In any chemical process, determining which reagent is limiting depends entirely on the amounts mixed rather t…
2. [fact:1] Because the identity of the reactants alone does not fix which one will run out first, the same reaction can …
3. [fact:1] One experiment may be limited by one reactant simply because of the proportions chosen, whereas another exper…
4. [fact:1] Thus, identifying the limiting reagent is always a question of the specific quantities combined in a given tr…
5. [fact:1] Whenever the amounts mixed vary from one run to another, the identity of the limiting reagent can vary with t…
6. [fact:2] Once a reaction has been carried out, the actual yield usually falls below the theoretical yield.
7. [fact:2] This shortfall occurs because of incomplete reactions, side reactions, and losses while isolating the product.
8. [fact:2] Incomplete reactions, side reactions, and losses while isolating the product usually cause the actual yield t…
9. [fact:2] As a result, the amount of product obtained in practice is ordinarily less than the maximum amount predicted.
10. [fact:3] When comparing the amounts mixed, it is also important to note that the reagent present in the smaller mass i…
11. [fact:3] A smaller mass by itself does not guarantee that a substance will be the one that limits the reaction.
12. [fact:3] Relying solely on which reactant has the smaller mass can therefore lead to the wrong conclusion about which …
13. [fact:3] Instead, one must remember that having the smaller mass does not automatically make a reagent the limiting re…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 8) → reparo 1 (8 reescrita) → checagem PASS.
- reparo 1, frase 8 "Even when the limiting reagent is known, these three factors—reactions that do not go to completion, competin…": reescrita como "Incomplete reactions, side reactions, and losses while isolating the product usually cause the actual yield t…"

### Página 3: Expectation (prose, atendida)

Fatos declarados:

1. The variance is the expectation of the squared deviation from the mean.
2. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
3. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
4. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.

> The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In formal notation, if a discrete random variable $X$ takes values $x$ with corresponding probabilities $P(X = x)$, its expectation is written as $E[X] = \sum_{x} x P(X = x)$. Each possible value of the variable contributes to this sum in proportion to how likely it is to occur. Thus, the expectation provides a probability-weighted summary of the values that the discrete random variable can take. Because every value is multiplied by its probability before summing, values with higher probability carry greater weight in determining $E[X]$. Building on the idea of expectation, we can describe how spread out a random variable is around its average. The variance is the expectation of the squared deviation from the mean. If we denote the mean of $X$ by $\mu = E[X]$, the deviation from the mean is $X - \mu$, and squaring this deviation gives $(X - \mu)^2$. Taking the expectation of this squared quantity yields the variance, written as $\text{Var}(X) = E[(X - \mu)^2]$, or equivalently $\text{Var}(X) = E[(X - E[X])^2]$. By squaring the deviation before taking the expectation, the variance measures the expected squared distance of the random variable from its mean. When we combine two random variables by adding them together, their variances do not simply add in isolation. The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. In this expression, the variance of $X + Y$ equals the sum of the individual variances $\text{Var}(X)$ and $\text{Var}(Y)$ together with twice the covariance $\text{Cov}(X, Y)$. The presence of the $2\text{Cov}(X, Y)$ term shows that the variance of the sum depends on both the individual variances and the covariance between $X$ and $Y$. Finally, we can examine how scaling and shifting a random variable by constants affect its variance. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Multiplying the random variable $X$ by the constant $a$ scales the variance by the square of that constant, $a^2$. Meanwhile, adding the constant $b$ leaves the variance completely unchanged, which is why $\text{Var}(X + b) = \text{Var}(X)$ when $a = 1$. Together, these properties show that the variance is unaffected by constant shifts and scales quadratically when a random variable is multiplied by a constant.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. [fact:2] In formal notation, if a discrete random variable $X$ takes values $x$ with corresponding probabilities $P(X …
3. [fact:2] Each possible value of the variable contributes to this sum in proportion to how likely it is to occur.
4. [fact:2] Thus, the expectation provides a probability-weighted summary of the values that the discrete random variable…
5. [fact:2] Because every value is multiplied by its probability before summing, values with higher probability carry gre…
6. [fact:1] Building on the idea of expectation, we can describe how spread out a random variable is around its average.
7. [fact:1] The variance is the expectation of the squared deviation from the mean.
8. [fact:1] If we denote the mean of $X$ by $\mu = E[X]$, the deviation from the mean is $X - \mu$, and squaring this dev…
9. [fact:1] Taking the expectation of this squared quantity yields the variance, written as $\text{Var}(X) = E[(X - \mu)^…
10. [fact:1] By squaring the deviation before taking the expectation, the variance measures the expected squared distance …
11. [fact:3] When we combine two random variables by adding them together, their variances do not simply add in isolation.
12. [fact:3] The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
13. [fact:3] In this expression, the variance of $X + Y$ equals the sum of the individual variances $\text{Var}(X)$ and $\…
14. [fact:3] The presence of the $2\text{Cov}(X, Y)$ term shows that the variance of the sum depends on both the individua…
15. [fact:4] Finally, we can examine how scaling and shifting a random variable by constants affect its variance.
16. [fact:4] For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the…
17. [fact:4] Multiplying the random variable $X$ by the constant $a$ scales the variance by the square of that constant, $…
18. [fact:4] Meanwhile, adding the constant $b$ leaves the variance completely unchanged, which is why $\text{Var}(X + b) …
19. [fact:4] Together, these properties show that the variance is unaffected by constant shifts and scales quadratically w…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 4: Limiting reagent (derivation, atendida)

Fatos declarados:

1. The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
2. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent.
3. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.
4. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.

> The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance. In formal notation, if $m$ denotes the mass of the sample and $M$ denotes the molar mass of the substance, the amount of substance $n$ in moles is given by the ratio of $m$ to $M$.
>
> $$n = \frac{m}{M}$$
>
> Expressing each reagent in moles from its mass and molar mass provides the starting quantities needed to compare the reagents. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. For a reagent $i$ present in an amount $n_i$ with stoichiometric coefficient $\nu_i$, this calculation yields the ratio $n_i / \nu_i$.
>
> $$\frac{n_i}{\nu_i}$$
>
> Evaluating this ratio for every reagent allows us to determine which reagent is the limiting reagent. Once the limiting reagent is identified, we can determine how much of the excess reagent remains. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. If $n_{\text{excess, initial}}$ represents the initial amount of the excess reagent and $n_{\text{excess, reacted}}$ represents the amount that reacts with all of the limiting reagent, the leftover amount $n_{\text{excess, left}}$ is their difference.
>
> $$n_{\text{excess, left}} = n_{\text{excess, initial}} - n_{\text{excess, reacted}}$$
>
> This expression gives the amount of excess reagent remaining after all of the limiting reagent has reacted. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. Letting $m_{\text{products}}$ be the mass of the products formed, $m_{\text{leftover}}$ be the mass of the leftover reagent, and $m_{\text{initial}}$ be the total mass of the initial reagents, this balance is written as follows.
>
> $$m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$$
>
> Taken together, these steps link the molar amounts of the initial reagents, the identification of the limiting reagent, the leftover excess reagent, and the conservation of mass in a closed system.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
2. [fact:1] In formal notation, if $m$ denotes the mass of the sample and $M$ denotes the molar mass of the substance, th…
3. [fact:1] $$n = \frac{m}{M}$$
4. [fact:1,4] Expressing each reagent in moles from its mass and molar mass provides the starting quantities needed to comp…
5. [fact:4] To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
6. [fact:4] For a reagent $i$ present in an amount $n_i$ with stoichiometric coefficient $\nu_i$, this calculation yields…
7. [fact:4] $$\frac{n_i}{\nu_i}$$
8. [fact:4] Evaluating this ratio for every reagent allows us to determine which reagent is the limiting reagent.
9. [fact:2] Once the limiting reagent is identified, we can determine how much of the excess reagent remains.
10. [fact:2] The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the lim…
11. [fact:2] If $n_{\text{excess, initial}}$ represents the initial amount of the excess reagent and $n_{\text{excess, rea…
12. [fact:2] $$n_{\text{excess, left}} = n_{\text{excess, initial}} - n_{\text{excess, reacted}}$$
13. [fact:2] This expression gives the amount of excess reagent remaining after all of the limiting reagent has reacted.
14. [fact:3] In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagen…
15. [fact:3] Letting $m_{\text{products}}$ be the mass of the products formed, $m_{\text{leftover}}$ be the mass of the le…
16. [fact:3] $$m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$$
17. [link] Taken together, these steps link the molar amounts of the initial reagents, the identification of the limitin…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How is the compressibility factor defined, what value does it take for an ideal gas, and what does its difference from that value indicate about a real gas? Resposta do filtro: The compressibility factor is \(Z = \frac{PV}{nRT}\). For an ideal gas, \(Z=1\). For a real gas, the farther \(Z\) is from 1, the greater its deviation from ideal behaviour.
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the approximate value of the gas constant R? Resposta do filtro: Approximately 8.314 J per mole per kelvin.
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the partial pressure of a gas in a mixture defined? Resposta do filtro: The pressure it would exert alone at the same volume and temperature.
- **ANSWERED_ELSEWHERE** (factual, páginas [2], também respondida pela página 4). Pergunta: Does the same reaction always have the same limiting reagent, or what determines which one it is? Resposta do filtro: The same reaction does not always have the same limiting reagent. It depends on the amounts and proportions of the reagents mixed in each trial.
- **ACCEPT** (factual, páginas [2]). Pergunta: Why is the actual yield typically less than the theoretical yield? Resposta do filtro: Incomplete reactions, side reactions, and losses while isolating the product usually cause the actual yield to be less than the theoretical yield.
- **ACCEPT** (factual, páginas [2]). Pergunta: Is the reagent with less mass always the limiting reagent? Resposta do filtro: No. A smaller mass by itself does not guarantee that a reagent is limiting.
- **ACCEPT** (factual, páginas [3]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: \(\text{Var}(X) = E[(X - E[X])^2]\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: Multiply each possible value by its probability and sum the products: \(E[X] = \sum_x xP(X=x)\).
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\mathrm{Var}(aX+b)=a^2\mathrm{Var}(X)\). Adding a constant does not change the variance.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you find the number of moles in a sample? Resposta do filtro: Divide the sample’s mass by the substance’s molar mass.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you determine how much excess reagent remains? Resposta do filtro: Subtract the amount of excess reagent that reacts with all of the limiting reagent from its initial amount.
- **ACCEPT** (factual, páginas [4]). Pergunta: In a closed system, what is the relationship between the total mass of the starting reagents and the combined mass of the products and any remaining reagent? Resposta do filtro: The total mass of the starting reagents equals the combined mass of the products and the leftover reagent.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you determine the limiting reagent? Resposta do filtro: Convert each reagent’s mass to moles by dividing by its molar mass. Then divide each reagent’s moles by its stoichiometric coefficient and evaluate the ratios to identify the limiting reagent.

## synth_en_mixed_20260915_035 (shallow)

### Página 1: Expectation (prose, atendida)

Fatos declarados:

1. By Jensen's inequality, for every convex function g, g(E[X]) ≤ E[g(X)].
2. By Chebyshev's inequality, the probability that X deviates from its mean by at least t, for positive t, is at most Var(X) divided by t².
3. Expectation is linear: E[aX + bY] = aE[X] + bE[Y] for any constants a and b.

> By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$. In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is at most the expectation of $g(X)$. The inequality compares two quantities: the value $g(E[X])$ obtained by first taking the expectation and then applying $g$, and the value $E[g(X)]$ obtained by first applying $g$ and then taking the expectation. Because $g$ is convex, the first quantity never exceeds the second. This relationship holds for every convex function $g$ and provides a fundamental bound involving expectations. By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$, is at most $\text{Var}(X)$ divided by $t^2$. In formal notation, for any $t > 0$, $P(|X - E[X]| \ge t) \le \frac{\text{Var}(X)}{t^2}$. This bound limits how likely it is for the distance $|X - E[X]|$ between $X$ and its mean $E[X]$ to be at least $t$. Specifically, the upper bound is given by the ratio of $\text{Var}(X)$ to $t^2$, which is defined whenever $t$ is positive. Thus, Chebyshev's inequality expresses a direct upper limit on the probability of a deviation of size at least $t$ from the mean in terms of $\text{Var}(X)$ and $t^2$. Expectation is linear: $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$. This means that the expectation of a linear combination $aX + bY$ equals the same linear combination of the individual expectations $E[X]$ and $E[Y]$. The property holds for any constants $a$ and $b$. In particular, scaling a variable by a constant $a$ scales its expectation by $a$, and adding $bY$ adds $bE[Y]$ to the result. Together, these three properties—Jensen's inequality, Chebyshev's inequality, and linearity—form the core statements about expectation presented here.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] By Jensen's inequality, for every convex function $g$, $g(E[X]) \le E[g(X)]$.
2. [fact:1] In other words, applying a convex function $g$ to the expectation $E[X]$ yields a value that is at most the e…
3. [fact:1] The inequality compares two quantities: the value $g(E[X])$ obtained by first taking the expectation and then…
4. [fact:1] Because $g$ is convex, the first quantity never exceeds the second.
5. [fact:1] This relationship holds for every convex function $g$ and provides a fundamental bound involving expectations.
6. [fact:2] By Chebyshev's inequality, the probability that $X$ deviates from its mean by at least $t$, for positive $t$,…
7. [fact:2] In formal notation, for any $t > 0$, $P(|X - E[X]| \ge t) \le \frac{\text{Var}(X)}{t^2}$.
8. [fact:2] This bound limits how likely it is for the distance $|X - E[X]|$ between $X$ and its mean $E[X]$ to be at lea…
9. [fact:2] Specifically, the upper bound is given by the ratio of $\text{Var}(X)$ to $t^2$, which is defined whenever $t…
10. [fact:2] Thus, Chebyshev's inequality expresses a direct upper limit on the probability of a deviation of size at leas…
11. [fact:3] Expectation is linear: $E[aX + bY] = aE[X] + bE[Y]$ for any constants $a$ and $b$.
12. [fact:3] This means that the expectation of a linear combination $aX + bY$ equals the same linear combination of the i…
13. [fact:3] The property holds for any constants $a$ and $b$.
14. [fact:3] In particular, scaling a variable by a constant $a$ scales its expectation by $a$, and adding $bY$ adds $bE[Y…
15. [link] Together, these three properties—Jensen's inequality, Chebyshev's inequality, and linearity—form the core sta…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Expectation (table, atendida)

Fatos declarados:

1. The variance is the expectation of the squared deviation from the mean.
2. The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
3. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between −1 and 1.

> The expectation of a discrete random variable is the sum of its values weighted by their probabilities. For a discrete random variable $X$ taking values $x$ with probabilities $P(X = x)$, this quantity is written as $E[X] = \sum_x x P(X = x)$. In other words, each possible value of the discrete random variable is multiplied by its corresponding probability, and these products are summed. Building on the notion of expectation, the variance is the expectation of the squared deviation from the mean. Taking the expectation of this squared deviation gives the variance, $\text{Var}(X) = E[(X - \mu)^2]$. Thus, variance applies the expectation operation to the squared difference between a random variable and its mean.
>
> | Quantity | Verbal description | Formula |
> | --- | --- | --- |
> | Expectation | Sum of values weighted by their probabilities | $E[X] = \sum_x x P(X = x)$ |
> | Variance | Expectation of the squared deviation from the mean | $\text{Var}(X) = E[(X - \mu)^2]$ |
> | Correlation coefficient | Covariance divided by the product of the standard deviations | $\rho_{X,Y} = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$ |
>
> While variance describes a single random variable, the correlation coefficient relates two random variables. The correlation coefficient is the covariance divided by the product of the standard deviations, and it always lies between $-1$ and $1$. Using $\text{Cov}(X, Y)$ for the covariance and $\sigma_X$ and $\sigma_Y$ for the standard deviations of $X$ and $Y$, the correlation coefficient is $\rho_{X,Y} = \frac{\text{Cov}(X, Y)}{\sigma_X \sigma_Y}$. Regardless of the variables considered, this ratio satisfies $-1 \le \rho_{X,Y} \le 1$. Together, these three quantities—expectation, variance, and the correlation coefficient—form a connected set of definitions.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The expectation of a discrete random variable is the sum of its values weighted by their probabilities.
2. [fact:2] For a discrete random variable $X$ taking values $x$ with probabilities $P(X = x)$, this quantity is written …
3. [fact:2] In other words, each possible value of the discrete random variable is multiplied by its corresponding probab…
4. [fact:1] Building on the notion of expectation, the variance is the expectation of the squared deviation from the mean.
5. [fact:1] Taking the expectation of this squared deviation gives the variance, $\text{Var}(X) = E[(X - \mu)^2]$.
6. [fact:1] Thus, variance applies the expectation operation to the squared difference between a random variable and its …
7. [fact:1,2,3] | Quantity | Verbal description | Formula | | --- | --- | --- | | Expectation | Sum of values weighted by the…
8. [fact:1,3] While variance describes a single random variable, the correlation coefficient relates two random variables.
9. [fact:3] The correlation coefficient is the covariance divided by the product of the standard deviations, and it alway…
10. [fact:3] Using $\text{Cov}(X, Y)$ for the covariance and $\sigma_X$ and $\sigma_Y$ for the standard deviations of $X$ …
11. [fact:3] Regardless of the variables considered, this ratio satisfies $-1 \le \rho_{X,Y} \le 1$.
12. [link] Together, these three quantities—expectation, variance, and the correlation coefficient—form a connected set …

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 4) → reparo 1 (4 removida) → checagem FAIL (frases new: 5) → reparo 2 (5 removida) → checagem PASS.
- reparo 1, frase 4 "This weighted sum provides the foundation for describing other summary quantities of a random variable.": removida
- reparo 2, frase 5 "If $\mu = E[X]$ denotes the mean of a random variable $X$, the deviation from the mean is $X - \mu$, and its …": removida

### Página 3: Expectation (table, atendida)

Fatos declarados:

1. Independent variables have zero covariance, but zero covariance does not imply independence.
2. For constants a and b, Var(aX + b) = a² Var(X), so adding a constant does not change the variance.
3. The expectation of a continuous random variable is the integral over the whole real line of x times the probability density.

> The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. In formal notation, if $f(x)$ denotes the probability density, this expectation is written as $\int_{-\infty}^{\infty} x f(x)\,dx$. For constants $a$ and $b$, the variance satisfies $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, so adding a constant does not change the variance. Specifically, when $a = 1$, the formula gives $\operatorname{Var}(X + b) = 1^2 \operatorname{Var}(X) = \operatorname{Var}(X)$, confirming that shifting by $b$ leaves the variance unchanged. Meanwhile, scaling $X$ by $a$ multiplies the variance by $a^2$. Independent variables have zero covariance, but zero covariance does not imply independence. That is, independence guarantees that the covariance is $0$, whereas a covariance of $0$ is not enough to conclude that the variables are independent. Because the converse fails, zero covariance is strictly weaker than independence. The table below organizes these three properties and their mathematical expressions.
>
> | Concept | Statement | Key Expression |
> | :--- | :--- | :--- |
> | Continuous expectation | Integral over the whole real line of $x$ times the probability density | $\int_{-\infty}^{\infty} x f(x)\,dx$ |
> | Variance under linear transformation | Scaling by $a$ multiplies variance by $a^2$, while adding $b$ leaves it unchanged | $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$ |
> | Covariance and independence | Independence implies zero covariance, but the converse does not hold | $\operatorname{Cov}(X, Y) = 0$ |
>
> Together, these results summarize how expectation, variance under linear transformations, and the relationship between covariance and independence behave.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] The expectation of a continuous random variable is the integral over the whole real line of $x$ times the pro…
2. [fact:3] In formal notation, if $f(x)$ denotes the probability density, this expectation is written as $\int_{-\infty}…
3. [fact:2] For constants $a$ and $b$, the variance satisfies $\operatorname{Var}(aX + b) = a^2 \operatorname{Var}(X)$, s…
4. [fact:2] Specifically, when $a = 1$, the formula gives $\operatorname{Var}(X + b) = 1^2 \operatorname{Var}(X) = \opera…
5. [fact:2] Meanwhile, scaling $X$ by $a$ multiplies the variance by $a^2$.
6. [fact:1] Independent variables have zero covariance, but zero covariance does not imply independence.
7. [fact:1] That is, independence guarantees that the covariance is $0$, whereas a covariance of $0$ is not enough to con…
8. [fact:1] Because the converse fails, zero covariance is strictly weaker than independence.
9. [link] The table below organizes these three properties and their mathematical expressions.
10. [fact:1,2,3] | Concept | Statement | Key Expression | | :--- | :--- | :--- | | Continuous expectation | Integral over the …
11. [link] Together, these results summarize how expectation, variance under linear transformations, and the relationshi…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 3) → reparo 1 (3 removida) → checagem PASS.
- reparo 1, frase 3 "Integrating $x f(x)$ across all real values from $-\infty$ to $\infty$ captures the entire distribution in a …": removida

### Página 4: Expectation (derivation, atendida)

Fatos declarados:

1. The variance of a sum is Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y).
2. By the law of total expectation, the expectation of X is the expectation of the conditional expectation of X given Y: E[X] = E[E[X | Y]].
3. The covariance of X and Y is the expectation of the product of each variable's deviation from its mean.

> By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of $X$ given $Y$, written as $E[X] = E[E[X | Y]]$. In other words, taking the expectation of the conditional expectation of $X$ given $Y$ recovers the expectation of $X$ itself.
>
> $$
> E[X] = E[E[X | Y]]
> $$
>
> This relationship expresses $E[X]$ by first conditioning on $Y$ and then taking the expectation of the resulting conditional expectation. Turning to the joint behavior of $X$ and $Y$, the covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. That is, for $X$ and $Y$, we consider the deviation of $X$ from its mean and the deviation of $Y$ from its mean, multiply these two deviations together, and take the expectation of their product. This quantity is denoted by $\text{Cov}(X, Y)$. Using covariance, we can express the variance of the sum of $X$ and $Y$. The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
>
> $$
> \text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)
> $$
>
> Thus, the variance of $X + Y$ equals the variance of $X$ plus the variance of $Y$ plus twice the covariance of $X$ and $Y$. Together, these expressions connect the expectation of $X$ via conditioning on $Y$, the covariance of $X$ and $Y$, and the variance of their sum.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] By the law of total expectation, the expectation of $X$ is the expectation of the conditional expectation of …
2. [fact:2] In other words, taking the expectation of the conditional expectation of $X$ given $Y$ recovers the expectati…
3. [fact:2] $$ E[X] = E[E[X | Y]] $$
4. [fact:2] This relationship expresses $E[X]$ by first conditioning on $Y$ and then taking the expectation of the result…
5. [fact:3] Turning to the joint behavior of $X$ and $Y$, the covariance of $X$ and $Y$ is the expectation of the product…
6. [fact:3] That is, for $X$ and $Y$, we consider the deviation of $X$ from its mean and the deviation of $Y$ from its me…
7. [fact:1] This quantity is denoted by $\text{Cov}(X, Y)$.
8. [fact:1] Using covariance, we can express the variance of the sum of $X$ and $Y$.
9. [fact:1] The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$.
10. [fact:1] $$ \text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y) $$
11. [fact:1] Thus, the variance of $X + Y$ equals the variance of $X$ plus the variance of $Y$ plus twice the covariance o…
12. [link] Together, these expressions connect the expectation of $X$ via conditioning on $Y$, the covariance of $X$ and…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How are g(E[X]) and E[g(X)] related for a convex function g? Resposta do filtro: For every convex function \(g\), \(g(E[X]) \le E[g(X)]\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What bound does Chebyshev's inequality give on the probability that X is at least a positive distance t away from its mean? Resposta do filtro: \(P(|X - E[X]| \ge t) \le \frac{\mathrm{Var}(X)}{t^2}\), for \(t>0\).
- **ACCEPT** (factual, páginas [1]). Pergunta: What is the linearity property of expectation? Resposta do filtro: \(E[aX+bY]=aE[X]+bE[Y]\) for any constants \(a\) and \(b\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is variance defined in terms of expectation? Resposta do filtro: Variance is the expectation of the squared deviation from the mean: \(\mathrm{Var}(X)=E[(X-\mu)^2]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the expectation of a discrete random variable calculated? Resposta do filtro: Each possible value is multiplied by its corresponding probability, and the products are summed: \(E[X] = \sum_x xP(X=x)\).
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the correlation coefficient defined, and what range of values can it take? Resposta do filtro: The correlation coefficient is the covariance divided by the product of the variables’ standard deviations, and it ranges from −1 to 1 inclusive.
- **ACCEPT** (factual, páginas [3]). Pergunta: Do independent variables always have zero covariance, and does having zero covariance mean that they are independent? Resposta do filtro: Independent variables have zero covariance, but zero covariance does not mean they are independent.
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the variance of aX + b relate to the variance of X for constants a and b, and how does adding a constant affect the variance? Resposta do filtro: \(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\). Adding a constant \(b\) leaves the variance unchanged.
- **ACCEPT** (factual, páginas [3]). Pergunta: How is the expectation of a continuous random variable defined? Resposta do filtro: It is the integral over the whole real line of \(x\) times the probability density: \(\int_{-\infty}^{\infty} x f(x)\,dx\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the formula for the variance of the sum X + Y? Resposta do filtro: Var(X + Y) = Var(X) + Var(Y) + 2Cov(X, Y)
- **ACCEPT** (factual, páginas [4]). Pergunta: What does the law of total expectation state about the relationship between the expectation of X and the conditional expectation of X given Y? Resposta do filtro: \(E[X] = E[E[X \mid Y]]\).
- **ACCEPT** (factual, páginas [4]). Pergunta: How is the covariance of X and Y defined? Resposta do filtro: The covariance of \(X\) and \(Y\) is the expectation of the product of their deviations from their respective means.

## synth_en_mixed_20260915_036 (dense)

### Página 1: Supremum (list, atendida)

Fatos declarados:

1. Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
2. The completeness axiom states that every non-empty set bounded above has a supremum in R.
3. A set has at most one supremum.

> The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. In other words, whenever $S \subseteq \mathbb{R}$ is non-empty and bounded above, there exists a supremum $\sup S \in \mathbb{R}$. Furthermore, a set has at most one supremum. Together with the completeness axiom, this means that any non-empty set bounded above in $\mathbb{R}$ has a unique supremum.
>
> - The completeness axiom guarantees that every non-empty set bounded above has a supremum in $\mathbb{R}$.
> - A set has at most one supremum.
> - Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
>
> To see how uniqueness combines with existence, suppose a non-empty set $S \subseteq \mathbb{R}$ is bounded above. By the completeness axiom, $S$ has a supremum in $\mathbb{R}$. Since a set has at most one supremum, this supremum is unique, so we may refer to the supremum of $S$. These properties also govern the behavior of sequences. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. Let $(a_n)$ be an increasing sequence that is bounded above, and let $S = \{a_n : n \in \mathbb{N}\}$ be the set of its terms. Because $(a_n)$ is bounded above, the set $S$ is bounded above, and $S$ is non-empty. By the completeness axiom, $S$ has a supremum $\sup S$ in $\mathbb{R}$, and because a set has at most one supremum, $\sup S$ is unique. The sequence $(a_n)$ then converges to $\sup S$, that is, $\lim_{n \to \infty} a_n = \sup S$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$.
2. [fact:2] In other words, whenever $S \subseteq \mathbb{R}$ is non-empty and bounded above, there exists a supremum $\s…
3. [fact:3] Furthermore, a set has at most one supremum.
4. [fact:2,3] Together with the completeness axiom, this means that any non-empty set bounded above in $\mathbb{R}$ has a u…
5. [fact:2] - The completeness axiom guarantees that every non-empty set bounded above has a supremum in $\mathbb{R}$.
6. [fact:3] - A set has at most one supremum.
7. [fact:1] - Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
8. [fact:2] To see how uniqueness combines with existence, suppose a non-empty set $S \subseteq \mathbb{R}$ is bounded ab…
9. [fact:2] By the completeness axiom, $S$ has a supremum in $\mathbb{R}$.
10. [fact:2,3] Since a set has at most one supremum, this supremum is unique, so we may refer to the supremum of $S$.
11. [link] These properties also govern the behavior of sequences.
12. [fact:1] Every increasing sequence that is bounded above converges to the supremum of the set of its terms.
13. [fact:1] Let $(a_n)$ be an increasing sequence that is bounded above, and let $S = \{a_n : n \in \mathbb{N}\}$ be the …
14. [fact:1] Because $(a_n)$ is bounded above, the set $S$ is bounded above, and $S$ is non-empty.
15. [fact:2,3] By the completeness axiom, $S$ has a supremum $\sup S$ in $\mathbb{R}$, and because a set has at most one sup…
16. [fact:1] The sequence $(a_n)$ then converges to $\sup S$, that is, $\lim_{n \to \infty} a_n = \sup S$.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 2: Limiting reagent (table, atendida)

Fatos declarados:

1. The percent yield is the actual yield divided by the theoretical yield, multiplied by 100.
2. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product.
3. The limiting reagent is the one consumed first and it sets the maximum amount of product.
4. The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.

> The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance. In symbolic form, if $n$ represents the amount of substance in moles, $m$ represents the mass of the sample, and $M$ represents the molar mass of the substance, then $n = m / M$. This relation expresses the mole count directly as the ratio of sample mass to molar mass. Rearranging the same relation shows that the mass of a sample equals the amount of substance multiplied by its molar mass, $m = n \cdot M$. Once the amounts of the reactants are known, one reactant governs how far the process can proceed. The limiting reagent is the one consumed first, and it sets the maximum amount of product. Because this reagent is exhausted before any other, no additional product can form after it is used up. In practice, the quantity of product actually recovered rarely matches this theoretical maximum. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions, and losses while isolating the product. Losses during isolation further reduce the recovered amount of product below the theoretical limit.
>
> | Quantity or Concept | Description |
> | --- | --- |
> | Amount of substance ($n$) | Mass ($m$) divided by molar mass ($M$), given by $n = m / M$ |
> | Limiting reagent | The reactant consumed first, setting the maximum amount of product |
> | Actual yield | Usually falls below the theoretical yield due to incomplete reactions, side reactions, and isolation losses |
> | Percent yield | Actual yield divided by theoretical yield, multiplied by $100$ |
>
> To compare the recovered outcome against the theoretical maximum, the two yields are combined into a single ratio. The percent yield is the actual yield divided by the theoretical yield, multiplied by $100$. Using $Y_{\text{actual}}$ for the actual yield and $Y_{\text{theoretical}}$ for the theoretical yield, this is written as $\text{Percent yield} = (Y_{\text{actual}} / Y_{\text{theoretical}}) \times 100$. Because the actual yield usually falls below the theoretical yield, the ratio $Y_{\text{actual}} / Y_{\text{theoretical}}$ is typically less than $1$, so the percent yield is typically below $100$. Together, these relations connect the mass of a sample, the limiting reagent that caps product formation, and the percent yield that measures the recovered product.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
2. [fact:4] In symbolic form, if $n$ represents the amount of substance in moles, $m$ represents the mass of the sample, …
3. [fact:4] This relation expresses the mole count directly as the ratio of sample mass to molar mass.
4. [fact:4] Rearranging the same relation shows that the mass of a sample equals the amount of substance multiplied by it…
5. [fact:3] Once the amounts of the reactants are known, one reactant governs how far the process can proceed.
6. [fact:3] The limiting reagent is the one consumed first, and it sets the maximum amount of product.
7. [fact:3] Because this reagent is exhausted before any other, no additional product can form after it is used up.
8. [fact:2,3] In practice, the quantity of product actually recovered rarely matches this theoretical maximum.
9. [fact:2] The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions, a…
10. [fact:2] Losses during isolation further reduce the recovered amount of product below the theoretical limit.
11. [fact:1,2,3,4] | Quantity or Concept | Description | | --- | --- | | Amount of substance ($n$) | Mass ($m$) divided by molar…
12. [fact:1] To compare the recovered outcome against the theoretical maximum, the two yields are combined into a single r…
13. [fact:1] The percent yield is the actual yield divided by the theoretical yield, multiplied by $100$.
14. [fact:1] Using $Y_{\text{actual}}$ for the actual yield and $Y_{\text{theoretical}}$ for the theoretical yield, this i…
15. [fact:1,2] Because the actual yield usually falls below the theoretical yield, the ratio $Y_{\text{actual}} / Y_{\text{t…
16. [link] Together, these relations connect the mass of a sample, the limiting reagent that caps product formation, and…

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1, 9, 12) → reparo 1 (1 removida, 9 removida, 12 removida) → checagem PASS.
- reparo 1, frase 1 "Determining how much product a chemical process can form begins with quantifying the starting materials.": removida
- reparo 1, frase 9 "Consequently, the quantity of product corresponding to complete consumption of the limiting reagent defines t…": removida
- reparo 1, frase 12 "Incomplete reactions leave some of the limiting reagent unreacted, whereas side reactions divert reactants in…": removida

### Página 3: Estimators (list, atendida)

Fatos declarados:

1. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.
2. The sample variance with denominator n minus 1 is unbiased; with denominator n it is biased downward.
3. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.

> A foundational approach for constructing such estimators is the method of moments. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. In other words, one matches each theoretical moment of the distribution to its empirical counterpart computed from the sample. Setting up this system of equations and solving for the unknown parameters yields the method of moments estimators. When estimating dispersion from a sample of size $n$, the choice of denominator directly affects the bias of the estimator. Specifically, the sample variance with denominator $n - 1$ is unbiased, whereas with denominator $n$ it is biased downward. Dividing by $n - 1$ rather than $n$ produces an estimator whose expected value equals the true variance. By contrast, using $n$ in the denominator systematically underestimates the variance on average. Alongside estimating variance, it is essential to understand how the variability of the sample mean behaves as the sample size changes. The variance of the sample mean $\bar{X}$ of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2 / n$. Formally, this relationship is written as $\text{Var}(\bar{X}) = \sigma^2 / n$. The key properties of these estimators can be summarized as follows:
>
> - The method of moments estimates parameters by equating sample moments to the corresponding population moments and solving the resulting equations.
> - The sample variance with denominator $n - 1$ is unbiased, while the sample variance with denominator $n$ is biased downward.
> - For $n$ independent and identically distributed observations with variance $\sigma^2$, the variance of the sample mean is $\sigma^2 / n$.
>
> Together, these three results characterize how moments are used to form estimators, how the denominator governs the bias of the sample variance, and how the variance of the sample mean scales inversely with $n$.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] A foundational approach for constructing such estimators is the method of moments.
2. [fact:1] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
3. [fact:1] In other words, one matches each theoretical moment of the distribution to its empirical counterpart computed…
4. [fact:1] Setting up this system of equations and solving for the unknown parameters yields the method of moments estim…
5. [fact:2] When estimating dispersion from a sample of size $n$, the choice of denominator directly affects the bias of …
6. [fact:2] Specifically, the sample variance with denominator $n - 1$ is unbiased, whereas with denominator $n$ it is bi…
7. [fact:2] Dividing by $n - 1$ rather than $n$ produces an estimator whose expected value equals the true variance.
8. [fact:2] By contrast, using $n$ in the denominator systematically underestimates the variance on average.
9. [link] Alongside estimating variance, it is essential to understand how the variability of the sample mean behaves a…
10. [fact:3] The variance of the sample mean $\bar{X}$ of $n$ independent and identically distributed observations with va…
11. [fact:3] Formally, this relationship is written as $\text{Var}(\bar{X}) = \sigma^2 / n$.
12. [link] The key properties of these estimators can be summarized as follows:
13. [fact:1] - The method of moments estimates parameters by equating sample moments to the corresponding population momen…
14. [fact:2] - The sample variance with denominator $n - 1$ is unbiased, while the sample variance with denominator $n$ is…
15. [fact:3] - For $n$ independent and identically distributed observations with variance $\sigma^2$, the variance of the …
16. [fact:1,2,3] Together, these three results characterize how moments are used to form estimators, how the denominator gover…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 1) → reparo 1 (1 removida) → checagem PASS.
- reparo 1, frase 1 "In statistical inference, estimators provide systematic ways to approximate unknown quantities from observed …": removida

### Página 4: Limiting reagent (derivation, atendida)

Fatos declarados:

1. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent.
2. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
3. The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
4. The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents and products, not between their masses.

> The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents and products, not between their masses. In other words, these stoichiometric coefficients relate the numbers of moles of the participating species rather than their masses. When comparing two reagents $A$ and $B$ with stoichiometric coefficients $\nu_A$ and $\nu_B$, the equation fixes the ratio of the amounts of substance that react. This means that mass ratios cannot be read directly from the balanced equation. Before applying those stoichiometric ratios, one must know the initial amount of each reagent present. For a solute in solution, the amount of substance is the product of its molar concentration and the volume of the solution. If a solute has molar concentration $c$ and the solution has volume $V$, its amount of substance $n$ is given by the following relation.
>
> $$
> n = c V
> $$
>
> Once the amounts of substance of the reagents are known, we can determine which reagent limits the reaction. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. For reagents $A$ and $B$ with initial amounts $n_A$ and $n_B$ and stoichiometric coefficients $\nu_A$ and $\nu_B$, we compare the two quotients $\frac{n_A}{\nu_A}$ and $\frac{n_B}{\nu_B}$. After identifying the limiting reagent, we can find how much of the excess reagent remains at the end of the reaction. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. If $A$ is the limiting reagent and $B$ is in excess, the amount of $B$ that reacts with all of $A$ is determined by the stoichiometric ratio $\frac{\nu_B}{\nu_A}$ multiplied by $n_A$. Subtracting this reacted amount from the initial amount $n_B$ gives the leftover amount of the excess reagent.
>
> $$
> n_{B,\text{left}} = n_B - \frac{\nu_B}{\nu_A} n_A
> $$
>
> This final expression completes the calculation of the remaining excess reagent from the initial amounts and the balanced equation.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents …
2. [fact:4] In other words, these stoichiometric coefficients relate the numbers of moles of the participating species ra…
3. [fact:4] When comparing two reagents $A$ and $B$ with stoichiometric coefficients $\nu_A$ and $\nu_B$, the equation fi…
4. [fact:4] This means that mass ratios cannot be read directly from the balanced equation.
5. [fact:2] Before applying those stoichiometric ratios, one must know the initial amount of each reagent present.
6. [fact:3] For a solute in solution, the amount of substance is the product of its molar concentration and the volume of…
7. [fact:3] If a solute has molar concentration $c$ and the solution has volume $V$, its amount of substance $n$ is given…
8. [fact:3] $$ n = c V $$
9. [fact:2] Once the amounts of substance of the reagents are known, we can determine which reagent limits the reaction.
10. [fact:2] To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient.
11. [fact:2] For reagents $A$ and $B$ with initial amounts $n_A$ and $n_B$ and stoichiometric coefficients $\nu_A$ and $\n…
12. [link] After identifying the limiting reagent, we can find how much of the excess reagent remains at the end of the …
13. [fact:1] The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the lim…
14. [fact:4] If $A$ is the limiting reagent and $B$ is in excess, the amount of $B$ that reacts with all of $A$ is determi…
15. [fact:1] Subtracting this reacted amount from the initial amount $n_B$ gives the leftover amount of the excess reagent.
16. [fact:1,4] $$ n_{B,\text{left}} = n_B - \frac{\nu_B}{\nu_A} n_A $$
17. [link] This final expression completes the calculation of the remaining excess reagent from the initial amounts and …

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 9) → reparo 1 (9 removida) → checagem FAIL (frases new: 12) → reparo 2 (12 removida) → checagem PASS.
- reparo 1, frase 9 "Thus, multiplying the molar concentration by the solution volume yields the number of moles of solute availab…": removida
- reparo 2, frase 12 "Whichever reagent gives the smaller quotient is the limiting reagent, while the other is in excess.": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: If an increasing sequence is bounded above, does it converge, and what does it converge to? Resposta do filtro: Yes. It converges to the supremum of the set of its terms.
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the completeness axiom state? Resposta do filtro: Every non-empty set bounded above has a supremum in \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [1]). Pergunta: How many suprema can a set have? Resposta do filtro: At most one.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is percent yield calculated? Resposta do filtro: Percent yield = (actual yield ÷ theoretical yield) × 100.
- **ACCEPT** (factual, páginas [2]). Pergunta: Why is the actual yield typically lower than the theoretical yield? Resposta do filtro: Incomplete reactions, side reactions, and losses while isolating the product.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the limiting reagent? Resposta do filtro: The limiting reagent is the reactant consumed first, setting the maximum amount of product.
- **ACCEPT** (factual, páginas [2]). Pergunta: How do you find the number of moles in a sample? Resposta do filtro: Divide the sample’s mass by the substance’s molar mass: \(n = m / M\).
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: By equating sample moments to the corresponding population moments and solving the resulting equations.
- **ACCEPT** (factual, páginas [3]). Pergunta: How does the bias of the sample variance depend on whether the denominator is n minus 1 or n? Resposta do filtro: With denominator \(n-1\), the sample variance is unbiased; with denominator \(n\), it is biased downward.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: σ² / n
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you determine how much of the excess reagent remains? Resposta do filtro: Subtract from its initial amount the amount that reacts with all of the limiting reagent. If \(A\) is limiting and \(B\) is in excess: \(n_{B,\text{left}} = n_B - \frac{\nu_B}{\nu_A}n_A\).
- **NOT_DEDUCIBLE** (factual, páginas [4]). Pergunta: How do you determine the limiting reagent? Resposta do filtro: Divide the initial amount of substance of each reagent by its stoichiometric coefficient; the reagent with the smaller quotient is the limiting reagent.
- **ACCEPT** (factual, páginas [4]). Pergunta: How do you calculate the amount of solute in a solution using its molar concentration and volume? Resposta do filtro: \(n = cV\): multiply the molar concentration by the solution volume.
- **ACCEPT** (factual, páginas [4]). Pergunta: Do the coefficients in a balanced chemical equation represent the ratio of masses or the ratio of amounts of substance for the reagents and products? Resposta do filtro: They represent the ratio of amounts of substance, not masses.

## synth_en_mixed_20260915_037 (shallow)

### Página 1: Cauchy sequences (derivation, atendida)

Fatos declarados:

1. Every closed subset of a complete metric space is itself complete with the same metric.
2. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point.
3. The product of two Cauchy sequences of real numbers is a Cauchy sequence.

> Let $(X, d)$ be a complete metric space, and let $F \subseteq X$ be a closed subset. Every closed subset of a complete metric space is itself complete with the same metric. In other words, $(F, d)$ is a complete metric space when equipped with the same metric $d$. Because $F$ is closed in $X$, any Cauchy sequence in $(F, d)$ is also a Cauchy sequence in $(X, d)$ and therefore converges in $X$ to a limit that belongs to $F$. Thus, every Cauchy sequence in $F$ has its limit in $F$, which means $(F, d)$ is complete. This completeness property is central when working with contractions on metric spaces. By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exactly one fixed point. That is, for a non-empty complete metric space $(X, d)$ and a contraction $T : X \to X$, there exists a unique element $x \in X$ such that
>
> $$
> T(x) = x
> $$
>
> If $F \subseteq X$ is a non-empty closed subset that is mapped into itself by $T$, then $(F, d)$ is complete by the first property, so the Banach fixed-point theorem applies to $T$ on $F$ as well. Consequently, $T$ has a unique fixed point in $F$. Turning to sequences of real numbers, the product of two Cauchy sequences of real numbers is a Cauchy sequence. If $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then the sequence $(a_n b_n)$ is also a Cauchy sequence in $\mathbb{R}$. Because $(a_n)$ and $(b_n)$ are Cauchy sequences, both $b_n - b_m$ and $a_n - a_m$ become arbitrarily small for sufficiently large $m$ and $n$, and the product sequence $(a_n b_n)$ is therefore Cauchy. Together, these three results describe how completeness behaves under closed subsets, contractions, and products of real Cauchy sequences.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Let $(X, d)$ be a complete metric space, and let $F \subseteq X$ be a closed subset.
2. [fact:1] Every closed subset of a complete metric space is itself complete with the same metric.
3. [fact:1] In other words, $(F, d)$ is a complete metric space when equipped with the same metric $d$.
4. [fact:1] Because $F$ is closed in $X$, any Cauchy sequence in $(F, d)$ is also a Cauchy sequence in $(X, d)$ and there…
5. [fact:1] Thus, every Cauchy sequence in $F$ has its limit in $F$, which means $(F, d)$ is complete.
6. [link] This completeness property is central when working with contractions on metric spaces.
7. [fact:2] By the Banach fixed-point theorem, every contraction of a non-empty complete metric space into itself has exa…
8. [fact:2] That is, for a non-empty complete metric space $(X, d)$ and a contraction $T : X \to X$, there exists a uniqu…
9. [fact:2] $$ T(x) = x $$
10. [fact:1,2] If $F \subseteq X$ is a non-empty closed subset that is mapped into itself by $T$, then $(F, d)$ is complete …
11. [fact:2] Consequently, $T$ has a unique fixed point in $F$.
12. [fact:3] Turning to sequences of real numbers, the product of two Cauchy sequences of real numbers is a Cauchy sequenc…
13. [fact:3] If $(a_n)$ and $(b_n)$ are Cauchy sequences in $\mathbb{R}$, then the sequence $(a_n b_n)$ is also a Cauchy s…
14. [fact:3] Because $(a_n)$ and $(b_n)$ are Cauchy sequences, both $b_n - b_m$ and $a_n - a_m$ become arbitrarily small f…
15. [link] Together, these three results describe how completeness behaves under closed subsets, contractions, and produ…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 14, 15) → reparo 1 (14 removida, 15 removida) → checagem PASS.
- reparo 1, frase 14 "To see this in notation, for any indices $m$ and $n$, the difference between terms of the product sequence ca…": removida
- reparo 1, frase 15 "$$ a_n b_n - a_m b_m = a_n (b_n - b_m) + b_m (a_n - a_m) $$": removida

### Página 2: Cauchy sequences (table, atendida)

Fatos declarados:

1. A sequence is Cauchy when, for every positive epsilon, there is an index beyond which any two terms are less than epsilon apart.
2. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.
3. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.

> A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In other words, no matter how small a positive distance $\varepsilon$ is chosen, one can find a threshold index such that every pair of terms appearing after that index differs by less than $\varepsilon$. If the terms of the sequence are denoted by $a_n$, this condition requires that for every $\varepsilon > 0$, there exists an index $N$ such that $|a_n - a_m| < \varepsilon$ whenever $n > N$ and $m > N$. Notice that this condition compares any two terms beyond the index $N$, rather than comparing terms only to their immediate neighbours. This distinction matters because consecutive differences tending to zero is not enough for a sequence to be Cauchy. Even if the distance between each term and the next one becomes arbitrarily small as the index grows, two terms that are far apart in the sequence need not be close to each other. The partial sums of the harmonic series are a counterexample to the idea that vanishing consecutive differences guarantee the Cauchy property. In that sequence, the difference between consecutive partial sums tends to zero, yet the sequence fails to be Cauchy because terms sufficiently far apart do not stay within an arbitrary positive $\varepsilon$ of one another.
>
> | Concept | Condition | Key feature |
> | --- | --- | --- |
> | Cauchy sequence | For every $\varepsilon > 0$, there is an index beyond which any two terms are less than $\varepsilon$ apart | Applies to all pairs of terms past the index |
> | Vanishing consecutive differences | Consecutive terms grow arbitrarily close | Not sufficient for a sequence to be Cauchy, as shown by the partial sums of the harmonic series |
> | Cauchy criterion for uniform convergence | For every $\varepsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set | Equivalent to uniform convergence of a sequence of functions on the set |
>
> The same idea extends from sequences of numbers to sequences of functions on a set. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. Equivalently, for each $\varepsilon > 0$, a single index $N$ works simultaneously for every $x$ in the set, ensuring that $|f_n(x) - f_m(x)| < \varepsilon$ whenever $n > N$ and $m > N$. Because the criterion is an if-and-only-if statement, it both characterizes uniform convergence and provides a condition that holds whenever a sequence of functions converges uniformly on that set.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are…
2. [fact:1] In other words, no matter how small a positive distance $\varepsilon$ is chosen, one can find a threshold ind…
3. [fact:1] If the terms of the sequence are denoted by $a_n$, this condition requires that for every $\varepsilon > 0$, …
4. [fact:1] Notice that this condition compares any two terms beyond the index $N$, rather than comparing terms only to t…
5. [fact:2] This distinction matters because consecutive differences tending to zero is not enough for a sequence to be C…
6. [fact:2] Even if the distance between each term and the next one becomes arbitrarily small as the index grows, two ter…
7. [fact:2] The partial sums of the harmonic series are a counterexample to the idea that vanishing consecutive differenc…
8. [fact:1,2] In that sequence, the difference between consecutive partial sums tends to zero, yet the sequence fails to be…
9. [fact:1,2,3] | Concept | Condition | Key feature | | --- | --- | --- | | Cauchy sequence | For every $\varepsilon > 0$, th…
10. [link] The same idea extends from sequences of numbers to sequences of functions on a set.
11. [fact:3] By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and …
12. [fact:3] Equivalently, for each $\varepsilon > 0$, a single index $N$ works simultaneously for every $x$ in the set, e…
13. [fact:3] Because the criterion is an if-and-only-if statement, it both characterizes uniform convergence and provides …

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Cauchy sequences (table, atendida)

Fatos declarados:

1. In the rationals there are Cauchy sequences that do not converge in Q, such as the decimal approximations of the square root of 2.
2. Every convergent sequence in R is Cauchy.
3. By the Cauchy criterion for series, a series converges if and only if, for every positive epsilon, there is an index beyond which any sum of consecutive terms has absolute value less than epsilon.
4. Every Cauchy sequence of real numbers is bounded.

> Every convergent sequence in $\mathbb{R}$ is Cauchy. In other words, if a sequence $(x_n)$ of real numbers converges to a limit in $\mathbb{R}$, then $(x_n)$ is a Cauchy sequence. This property links convergence in the real numbers to the Cauchy condition. Furthermore, every Cauchy sequence of real numbers is bounded. That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound that constrains all terms of $(x_n)$. Combining this with the previous fact, it follows that every convergent sequence in $\mathbb{R}$ is also bounded. However, the situation in the rationals is different from that in $\mathbb{R}$. In the rationals, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$. Each decimal approximation of $\sqrt{2}$ is a rational number, yet the sequence of these approximations has no limit in $\mathbb{Q}$. This shows that being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence in $\mathbb{Q}$.
>
> | Property | Domain | Statement |
> | --- | --- | --- |
> | Convergence implies Cauchy | $\mathbb{R}$ | Every convergent sequence in $\mathbb{R}$ is Cauchy. |
> | Cauchy implies bounded | $\mathbb{R}$ | Every Cauchy sequence of real numbers is bounded. |
> | Cauchy without convergence | $\mathbb{Q}$ | There are Cauchy sequences in $\mathbb{Q}$, such as the decimal approximations of $\sqrt{2}$, that do not converge in $\mathbb{Q}$. |
> | Cauchy criterion for series | Series | A series converges if and only if, for every $\varepsilon > 0$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. |
>
> The Cauchy condition also applies to series through the Cauchy criterion for series. By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, there is an index beyond which any sum of consecutive terms has absolute value less than $\varepsilon$. Formally, for a series $\sum a_k$ and any $\varepsilon > 0$, there exists an index $N$ such that $\left|\sum_{k=m}^{n} a_k\right| < \varepsilon$ whenever $n \ge m > N$. This criterion characterizes the convergence of a series entirely in terms of the absolute values of its finite sums of consecutive terms.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:2] Every convergent sequence in $\mathbb{R}$ is Cauchy.
2. [fact:2] In other words, if a sequence $(x_n)$ of real numbers converges to a limit in $\mathbb{R}$, then $(x_n)$ is a…
3. [link] This property links convergence in the real numbers to the Cauchy condition.
4. [fact:4] Furthermore, every Cauchy sequence of real numbers is bounded.
5. [fact:4] That is, if $(x_n)$ is a Cauchy sequence in $\mathbb{R}$, then there exists a real bound that constrains all …
6. [fact:2,4] Combining this with the previous fact, it follows that every convergent sequence in $\mathbb{R}$ is also boun…
7. [link] However, the situation in the rationals is different from that in $\mathbb{R}$.
8. [fact:1] In the rationals, there are Cauchy sequences that do not converge in $\mathbb{Q}$, such as the decimal approx…
9. [fact:1] Each decimal approximation of $\sqrt{2}$ is a rational number, yet the sequence of these approximations has n…
10. [fact:1] This shows that being a Cauchy sequence in $\mathbb{Q}$ does not guarantee convergence in $\mathbb{Q}$.
11. [fact:1,2,3,4] | Property | Domain | Statement | | --- | --- | --- | | Convergence implies Cauchy | $\mathbb{R}$ | Every con…
12. [link] The Cauchy condition also applies to series through the Cauchy criterion for series.
13. [fact:3] By the Cauchy criterion for series, a series converges if and only if, for every positive $\varepsilon$, ther…
14. [fact:3] Formally, for a series $\sum a_k$ and any $\varepsilon > 0$, there exists an index $N$ such that $\left|\sum_…
15. [fact:3] This criterion characterizes the convergence of a series entirely in terms of the absolute values of its fini…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 4: Cauchy sequences (table, atendida)

Fatos declarados:

1. In R every Cauchy sequence converges; this is equivalent to the completeness of R.
2. A contractive sequence, in which the distance between consecutive terms shrinks by at least a fixed factor less than 1 at each step, is Cauchy.
3. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.

> In $\mathbb{R}$, every Cauchy sequence converges. This property is equivalent to the completeness of $\mathbb{R}$. That is, saying that all Cauchy sequences in $\mathbb{R}$ have a limit in $\mathbb{R}$ says the same thing as saying that $\mathbb{R}$ is complete. A specific kind of sequence that satisfies the Cauchy condition is a contractive sequence. In a contractive sequence $(x_n)$, the distance between consecutive terms shrinks by at least a fixed factor less than $1$ at each step. In symbols, there is a constant $c$ with $0 < c < 1$ such that $|x_{n+2} - x_{n+1}| \le c |x_{n+1} - x_n|$ for every step. Because the gap between successive terms shrinks by at least this fixed factor, any contractive sequence is Cauchy. Combined with the completeness of $\mathbb{R}$, it follows that every contractive sequence in $\mathbb{R}$ also converges.
>
> | Property or Condition | Key Relationship | Consequence |
> | --- | --- | --- |
> | Cauchy sequence in $\mathbb{R}$ | Equivalent to the completeness of $\mathbb{R}$ | Converges in $\mathbb{R}$ |
> | Contractive sequence | $\|x_{n+2} - x_{n+1}\| \le c \|x_{n+1} - x_n\|$ with $0 < c < 1$ | Is Cauchy |
> | Cauchy sequence with a convergent subsequence | Subsequence converges to a limit $L$ | Whole sequence converges to $L$ |
>
> Another way to establish convergence is through subsequences. If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit. In other words, if $(x_n)$ is Cauchy and some subsequence $(x_{n_k})$ converges to a limit $L$, then $(x_n)$ itself converges to $L$. Once a single subsequence settles on $L$, the entire Cauchy sequence must share that same limit.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] In $\mathbb{R}$, every Cauchy sequence converges.
2. [fact:1] This property is equivalent to the completeness of $\mathbb{R}$.
3. [fact:1] That is, saying that all Cauchy sequences in $\mathbb{R}$ have a limit in $\mathbb{R}$ says the same thing as…
4. [fact:2] A specific kind of sequence that satisfies the Cauchy condition is a contractive sequence.
5. [fact:2] In a contractive sequence $(x_n)$, the distance between consecutive terms shrinks by at least a fixed factor …
6. [fact:2] In symbols, there is a constant $c$ with $0 < c < 1$ such that $|x_{n+2} - x_{n+1}| \le c |x_{n+1} - x_n|$ fo…
7. [fact:2] Because the gap between successive terms shrinks by at least this fixed factor, any contractive sequence is C…
8. [fact:1,2] Combined with the completeness of $\mathbb{R}$, it follows that every contractive sequence in $\mathbb{R}$ al…
9. [fact:1,2,3] | Property or Condition | Key Relationship | Consequence | | --- | --- | --- | | Cauchy sequence in $\mathbb{…
10. [fact:3] Another way to establish convergence is through subsequences.
11. [fact:3] If a Cauchy sequence has a convergent subsequence, then the whole sequence converges to the same limit.
12. [fact:3] In other words, if $(x_n)$ is Cauchy and some subsequence $(x_{n_k})$ converges to a limit $L$, then $(x_n)$ …
13. [fact:3] Once a single subsequence settles on $L$, the entire Cauchy sequence must share that same limit.

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes. Every closed subset of a complete metric space is complete under the same metric.
- **ACCEPT** (factual, páginas [1]). Pergunta: What does the Banach fixed-point theorem guarantee about a contraction on a non-empty complete metric space? Resposta do filtro: It has exactly one fixed point.
- **ACCEPT** (factual, páginas [1]). Pergunta: When two Cauchy sequences of real numbers are multiplied, is the resulting sequence also a Cauchy sequence? Resposta do filtro: Yes. The product of two Cauchy sequences of real numbers is a Cauchy sequence.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the definition of a Cauchy sequence? Resposta do filtro: For every positive \(\varepsilon\), there is an index \(N\) such that \(|a_n-a_m|<\varepsilon\) whenever \(n>N\) and \(m>N\).
- **ACCEPT** (factual, páginas [2]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series have consecutive differences that tend to zero, but the sequence is not Cauchy.
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: For every \(\varepsilon>0\), there is an index \(N\) such that \(|f_n(x)-f_m(x)|<\varepsilon\) for every \(x\) in the set whenever \(n>N\) and \(m>N\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Does every Cauchy sequence of rational numbers converge in Q, and if not, what is an example? Resposta do filtro: No. The decimal approximations of \(\sqrt{2}\) form a Cauchy sequence of rational numbers that does not converge in \(\mathbb{Q}\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Is a convergent sequence of real numbers always a Cauchy sequence? Resposta do filtro: Yes. Every convergent sequence in \(\mathbb{R}\) is Cauchy.
- **ACCEPT** (factual, páginas [3]). Pergunta: What does the Cauchy criterion for series state about when a series converges? Resposta do filtro: A series converges if and only if, for every \(\varepsilon>0\), there is an index beyond which every sum of consecutive terms has absolute value less than \(\varepsilon\).
- **ACCEPT** (factual, páginas [3]). Pergunta: Is any Cauchy sequence of real numbers necessarily bounded? Resposta do filtro: Yes. Every Cauchy sequence of real numbers is bounded.
- **ACCEPT** (factual, páginas [4]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in \(\mathbb{R}\) converges, and this property is equivalent to the completeness of \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [4]). Pergunta: What is a contractive sequence, and is it Cauchy? Resposta do filtro: A contractive sequence has consecutive-term distances that shrink by a fixed factor \(c\), where \(0<c<1\): \(|x_{n+2}-x_{n+1}|\le c|x_{n+1}-x_n|\) at every step. Yes, every contractive sequence is Cauchy.
- **ACCEPT** (factual, páginas [4]). Pergunta: If one subsequence of a Cauchy sequence converges, what can we say about the convergence of the entire sequence? Resposta do filtro: The entire Cauchy sequence converges to the same limit.

## synth_en_mixed_20260915_038 (dense)

### Página 1: Limiting reagent (table, atendida)

Fatos declarados:

1. The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
2. The percent yield is the actual yield divided by the theoretical yield, multiplied by 100.
3. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent.

> The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance. In symbolic notation, this relationship is written as $n = m / M$, where $n$ is the amount of substance in moles, $m$ is the mass of the sample, and $M$ is the molar mass of the substance. Equivalently, dividing the sample mass by the molar mass yields the number of moles present in the sample. From this relation, it also follows that the mass of a sample equals the amount of substance in moles multiplied by its molar mass, or $m = n \cdot M$. Similarly, the molar mass of the substance can be expressed as the mass of the sample divided by the amount of substance in moles, $M = m / n$. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. Using symbols, if $n_{\text{left}}$ denotes the remaining amount of excess reagent, $n_{\text{initial}}$ denotes its initial amount, and $n_{\text{reacted}}$ denotes the amount that reacts with all of the limiting reagent, then $n_{\text{left}} = n_{\text{initial}} - n_{\text{reacted}}$. In other words, subtracting the quantity consumed by the limiting reagent from the starting quantity gives the leftover amount of the excess reagent. It follows directly that the initial amount of the excess reagent is the sum of the amount that reacts and the amount left over, $n_{\text{initial}} = n_{\text{reacted}} + n_{\text{left}}$.
>
> | Quantity | Formula | Description |
> | --- | --- | --- |
> | Amount of substance | $n = m / M$ | Mass divided by molar mass |
> | Excess reagent left over | $n_{\text{left}} = n_{\text{initial}} - n_{\text{reacted}}$ | Initial amount minus amount reacted |
> | Percent yield | $\%\,\text{yield} = (\text{actual yield} / \text{theoretical yield}) \times 100$ | Actual yield divided by theoretical yield, times 100 |
>
> The percent yield is the actual yield divided by the theoretical yield, multiplied by 100. In formulaic terms, this is written as $\%\,\text{yield} = (\text{actual yield} / \text{theoretical yield}) \times 100$. Stated differently, one takes the ratio of the actual yield to the theoretical yield and multiplies that ratio by 100 to obtain the percent yield. Rearranging this expression shows that the actual yield equals the theoretical yield multiplied by the percent yield divided by 100. Together, these three relationships connect the moles of a sample, the remaining excess reagent, and the percent yield.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance.
2. [fact:1] In symbolic notation, this relationship is written as $n = m / M$, where $n$ is the amount of substance in mo…
3. [fact:1] Equivalently, dividing the sample mass by the molar mass yields the number of moles present in the sample.
4. [fact:1] From this relation, it also follows that the mass of a sample equals the amount of substance in moles multipl…
5. [fact:1] Similarly, the molar mass of the substance can be expressed as the mass of the sample divided by the amount o…
6. [fact:3] The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the lim…
7. [fact:3] Using symbols, if $n_{\text{left}}$ denotes the remaining amount of excess reagent, $n_{\text{initial}}$ deno…
8. [fact:3] In other words, subtracting the quantity consumed by the limiting reagent from the starting quantity gives th…
9. [fact:3] It follows directly that the initial amount of the excess reagent is the sum of the amount that reacts and th…
10. [fact:1,2,3] | Quantity | Formula | Description | | --- | --- | --- | | Amount of substance | $n = m / M$ | Mass divided b…
11. [fact:2] The percent yield is the actual yield divided by the theoretical yield, multiplied by 100.
12. [fact:2] In formulaic terms, this is written as $\%\,\text{yield} = (\text{actual yield} / \text{theoretical yield}) \…
13. [fact:2] Stated differently, one takes the ratio of the actual yield to the theoretical yield and multiplies that rati…
14. [fact:2] Rearranging this expression shows that the actual yield equals the theoretical yield multiplied by the percen…
15. [link] Together, these three relationships connect the moles of a sample, the remaining excess reagent, and the perc…

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 6, 12) → reparo 1 (6 removida, 12 removida) → checagem PASS.
- reparo 1, frase 6 "When reactants are combined, one substance may be present in excess relative to the limiting reagent.": removida
- reparo 1, frase 12 "The efficiency of a reaction is expressed through its percent yield.": removida

### Página 2: Estimators (derivation, atendida)

Fatos declarados:

1. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
2. An estimator is unbiased when its expectation equals the parameter being estimated.
3. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.

> Consider $n$ independent and identically distributed observations, each with variance $\sigma^2$. The variance of the sample mean of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2$ divided by $n$.
>
> $$
> \operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n}
> $$
>
> In this expression, $\bar{X}$ denotes the sample mean of the $n$ observations, and $\sigma^2$ denotes their common variance. Thus, the variance of the sample mean equals the variance $\sigma^2$ divided by $n$. Next, we consider what it means for an estimator to be unbiased. An estimator is unbiased when its expectation equals the parameter being estimated.
>
> $$
> E[\hat{\theta}] = \theta
> $$
>
> Here, $\hat{\theta}$ represents the estimator, $E[\hat{\theta}]$ represents its expectation, and $\theta$ represents the parameter being estimated. Whenever this equality holds, the estimator is unbiased for that parameter. Finally, we examine the sample standard deviation as an estimator of the population standard deviation. The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation.
>
> $$
> s = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2}
> $$
>
> Because it is a biased estimator, its expectation does not equal the population standard deviation being estimated.
>
> $$
> E[s] \neq \sigma
> $$
>
> Therefore, the sample standard deviation $s$, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of $\sigma$.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] Consider $n$ independent and identically distributed observations, each with variance $\sigma^2$.
2. [fact:1] The variance of the sample mean of $n$ independent and identically distributed observations with variance $\s…
3. [fact:1] $$ \operatorname{Var}(\bar{X}) = \frac{\sigma^2}{n} $$
4. [fact:1] In this expression, $\bar{X}$ denotes the sample mean of the $n$ observations, and $\sigma^2$ denotes their c…
5. [fact:1] Thus, the variance of the sample mean equals the variance $\sigma^2$ divided by $n$.
6. [link] Next, we consider what it means for an estimator to be unbiased.
7. [fact:2] An estimator is unbiased when its expectation equals the parameter being estimated.
8. [fact:2] $$ E[\hat{\theta}] = \theta $$
9. [fact:2] Here, $\hat{\theta}$ represents the estimator, $E[\hat{\theta}]$ represents its expectation, and $\theta$ rep…
10. [fact:2] Whenever this equality holds, the estimator is unbiased for that parameter.
11. [link] Finally, we examine the sample standard deviation as an estimator of the population standard deviation.
12. [fact:3] The sample standard deviation, the square root of the sample variance with denominator $n - 1$, is a biased e…
13. [fact:3] $$ s = \sqrt{\frac{1}{n - 1} \sum_{i=1}^{n} (X_i - \bar{X})^2} $$
14. [fact:2,3] Because it is a biased estimator, its expectation does not equal the population standard deviation being esti…
15. [fact:2,3] $$ E[s] \neq \sigma $$
16. [fact:3] Therefore, the sample standard deviation $s$, defined as the square root of the sample variance with denomina…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 3: Limiting reagent (table, atendida)

Fatos declarados:

1. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product.
2. The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
3. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents.
4. The limiting reagent is the one consumed first and it sets the maximum amount of product.

> The limiting reagent is the one consumed first and it sets the maximum amount of product. Because it is exhausted before any other reactant, the reaction cannot continue once the limiting reagent is used up. Consequently, the limiting reagent sets the maximum amount of product that can form. When a reagent is supplied in solution, its quantity must be determined from the properties of that solution. The amount of a solute in solution is the product of its molar concentration and the volume of the solution. In formal notation, the amount of solute $n$ is given by $n = cV$, where $c$ is the molar concentration and $V$ is the volume of the solution. Therefore, knowing both the molar concentration and the volume allows one to find the amount of dissolved reagent available for reaction. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. If $m_{\text{products}}$ denotes the mass of the products formed, $m_{\text{leftover}}$ denotes the mass of the leftover reagent, and $m_{\text{initial}}$ denotes the total mass of the initial reagents, then $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$. Thus, the total mass before the reaction and the total mass after the reaction remain equal, even though the limiting reagent is completely consumed and another reagent is left over.
>
> | Concept | Key relationship | Governing condition |
> | --- | --- | --- |
> | Limiting reagent | Sets the maximum amount of product | Consumed first |
> | Solute in solution | $n = cV$ | Product of molar concentration and volume |
> | Conservation of mass | $m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$ | Closed system |
> | Actual yield | Falls below the theoretical yield | Incomplete reactions, side reactions, and isolation losses |
>
> Although the limiting reagent sets the maximum amount of product, the quantity recovered in practice is typically smaller. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions and losses while isolating the product. In other words, if $Y_{\text{actual}}$ is the actual yield and $Y_{\text{theoretical}}$ is the theoretical yield, one generally observes $Y_{\text{actual}} < Y_{\text{theoretical}}$. Together, these factors explain why the recovered amount of product rarely reaches the theoretical maximum.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:4] The limiting reagent is the one consumed first and it sets the maximum amount of product.
2. [fact:4] Because it is exhausted before any other reactant, the reaction cannot continue once the limiting reagent is …
3. [fact:4] Consequently, the limiting reagent sets the maximum amount of product that can form.
4. [fact:2] When a reagent is supplied in solution, its quantity must be determined from the properties of that solution.
5. [fact:2] The amount of a solute in solution is the product of its molar concentration and the volume of the solution.
6. [fact:2] In formal notation, the amount of solute $n$ is given by $n = cV$, where $c$ is the molar concentration and $…
7. [fact:2] Therefore, knowing both the molar concentration and the volume allows one to find the amount of dissolved rea…
8. [fact:3] In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagen…
9. [fact:3] If $m_{\text{products}}$ denotes the mass of the products formed, $m_{\text{leftover}}$ denotes the mass of t…
10. [fact:3,4] Thus, the total mass before the reaction and the total mass after the reaction remain equal, even though the …
11. [fact:1,2,3,4] | Concept | Key relationship | Governing condition | | --- | --- | --- | | Limiting reagent | Sets the maximu…
12. [fact:1,4] Although the limiting reagent sets the maximum amount of product, the quantity recovered in practice is typic…
13. [fact:1] The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions an…
14. [fact:1] In other words, if $Y_{\text{actual}}$ is the actual yield and $Y_{\text{theoretical}}$ is the theoretical yi…
15. [fact:1,4] Together, these factors explain why the recovered amount of product rarely reaches the theoretical maximum.

Cobertura: 4 de 4 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 3, 4, 11, 17) → reparo 1 (3 reescrita, 4 removida, 11 removida, 17 removida) → checagem PASS.
- reparo 1, frase 3 "Consequently, the maximum amount of product that can form is determined entirely by the initial quantity of t…": reescrita como "Consequently, the limiting reagent sets the maximum amount of product that can form."
- reparo 1, frase 4 "Any other reagent present in a greater amount than needed remains partially unconsumed after the reaction sto…": removida
- reparo 1, frase 11 "This balance holds because no matter enters or leaves a closed system during the process.": removida
- reparo 1, frase 17 "Incomplete reactions leave some of the limiting reagent unreacted, side reactions divert reagents into unwant…": removida

### Página 4: Cauchy sequences (prose, atendida)

Fatos declarados:

1. In R every Cauchy sequence converges; this is equivalent to the completeness of R.
2. Every closed subset of a complete metric space is itself complete with the same metric.
3. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive epsilon, there is an index beyond which |f_n(x) − f_m(x)| < epsilon for every x in the set.
4. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample.

> In $\mathbb{R}$, every Cauchy sequence converges. This property is equivalent to the completeness of $\mathbb{R}$. In other words, saying that $\mathbb{R}$ is complete means that every Cauchy sequence in $\mathbb{R}$ has a limit in $\mathbb{R}$, and conversely, the convergence of every Cauchy sequence in $\mathbb{R}$ establishes the completeness of $\mathbb{R}$. Thus, within the real numbers, the convergence of all Cauchy sequences and completeness are equivalent. Moving from $\mathbb{R}$ to metric spaces, every closed subset of a complete metric space is itself complete with the same metric. If a metric space is complete and a subset is closed in it, then equipping that subset with the same metric yields a complete space. Completeness is therefore inherited by closed subsets when the metric is kept unchanged. The Cauchy idea also applies to sequences of functions through the Cauchy criterion for uniform convergence. By this criterion, a sequence of functions $(f_n)$ converges uniformly on a set if and only if, for every $\epsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ for every $x$ in the set. Equivalently, uniform convergence on a set holds precisely when, given any positive $\epsilon$, one can find an index beyond which $|f_n(x) - f_m(x)| < \epsilon$ holds simultaneously for every $x$ in that set. Because the condition is both necessary and sufficient, it characterizes uniform convergence on the set. Finally, consecutive differences tending to zero is not enough for a sequence to be Cauchy. Even if the difference between successive terms approaches zero, a sequence may still fail to be Cauchy. The partial sums of the harmonic series are a counterexample to the claim that consecutive differences tending to zero suffices. They show that a condition on adjacent terms alone does not guarantee the Cauchy property.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] In $\mathbb{R}$, every Cauchy sequence converges.
2. [fact:1] This property is equivalent to the completeness of $\mathbb{R}$.
3. [fact:1] In other words, saying that $\mathbb{R}$ is complete means that every Cauchy sequence in $\mathbb{R}$ has a l…
4. [fact:1] Thus, within the real numbers, the convergence of all Cauchy sequences and completeness are equivalent.
5. [fact:2] Moving from $\mathbb{R}$ to metric spaces, every closed subset of a complete metric space is itself complete …
6. [fact:2] If a metric space is complete and a subset is closed in it, then equipping that subset with the same metric y…
7. [fact:2] Completeness is therefore inherited by closed subsets when the metric is kept unchanged.
8. [link] The Cauchy idea also applies to sequences of functions through the Cauchy criterion for uniform convergence.
9. [fact:3] By this criterion, a sequence of functions $(f_n)$ converges uniformly on a set if and only if, for every $\e…
10. [fact:3] Equivalently, uniform convergence on a set holds precisely when, given any positive $\epsilon$, one can find …
11. [fact:3] Because the condition is both necessary and sufficient, it characterizes uniform convergence on the set.
12. [fact:4] Finally, consecutive differences tending to zero is not enough for a sequence to be Cauchy.
13. [fact:4] Even if the difference between successive terms approaches zero, a sequence may still fail to be Cauchy.
14. [fact:4] The partial sums of the harmonic series are a counterexample to the claim that consecutive differences tendin…
15. [fact:4] They show that a condition on adjacent terms alone does not guarantee the Cauchy property.

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: How do you find the number of moles in a sample? Resposta do filtro: Divide the sample’s mass by its molar mass.
- **ACCEPT** (factual, páginas [1]). Pergunta: How do you calculate the percent yield? Resposta do filtro: Percent yield = (actual yield ÷ theoretical yield) × 100.
- **ANSWERED_ELSEWHERE** (factual, páginas [1], também respondida pela página 3). Pergunta: How do you find how much of the excess reagent remains after reacting with the limiting reagent? Resposta do filtro: Subtract the amount that reacts from the excess reagent’s initial amount: \(n_{\text{left}} = n_{\text{initial}} - n_{\text{reacted}}\).
- **ACCEPT** (factual, páginas [2]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: \(\sigma^2/n\)
- **ACCEPT** (factual, páginas [2]). Pergunta: What makes an estimator unbiased? Resposta do filtro: Its expectation equals the parameter being estimated.
- **ACCEPT** (factual, páginas [2]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [3]). Pergunta: Why is the actual yield typically less than the theoretical yield? Resposta do filtro: Incomplete reactions, side reactions, and losses while isolating the product.
- **ACCEPT** (factual, páginas [3]). Pergunta: How do you calculate the amount of solute in a solution using its molar concentration and volume? Resposta do filtro: n = cV: multiply the molar concentration by the volume of the solution.
- **ACCEPT** (factual, páginas [3]). Pergunta: In a closed system, what is the relationship between the total mass of the starting reagents and the combined mass of the products and any remaining reagent? Resposta do filtro: In a closed system, the total mass of the starting reagents equals the combined mass of the products and any remaining reagent.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the limiting reagent? Resposta do filtro: The limiting reagent is the one consumed first; it sets the maximum amount of product.
- **ACCEPT** (factual, páginas [4]). Pergunta: Do all Cauchy sequences in R converge, and how does this relate to the completeness of R? Resposta do filtro: Yes. Every Cauchy sequence in \(\mathbb{R}\) converges, and this is equivalent to the completeness of \(\mathbb{R}\).
- **ACCEPT** (factual, páginas [4]). Pergunta: Is a closed subset of a complete metric space also complete under the same metric? Resposta do filtro: Yes. Every closed subset of a complete metric space is complete under the same metric.
- **ACCEPT** (factual, páginas [4]). Pergunta: What is the Cauchy criterion for uniform convergence of a sequence of functions on a set? Resposta do filtro: A sequence of functions \((f_n)\) converges uniformly on a set if and only if, for every \(\epsilon>0\), there is an index beyond which \(|f_n(x)-f_m(x)|<\epsilon\) for every \(x\) in the set.
- **ACCEPT** (factual, páginas [4]). Pergunta: If the difference between consecutive terms of a sequence approaches zero, does that guarantee the sequence is Cauchy, and if not, what is a counterexample? Resposta do filtro: No. The partial sums of the harmonic series are a counterexample.

## synth_en_mixed_20260915_039 (shallow)

### Página 1: Estimators (list, atendida)

Fatos declarados:

1. By the invariance of maximum likelihood, if theta-hat is the maximum likelihood estimator of theta, then g(theta-hat) is the maximum likelihood estimator of g(theta).
2. The sample standard deviation, the square root of the sample variance with denominator n minus 1, is a biased estimator of the population standard deviation.
3. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations.
4. The standard error of an estimator is the standard deviation of its sampling distribution.

> In the study of statistical estimation, several core principles describe how estimators behave and how they are constructed. By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$. In other words, applying a function $g$ to the maximum likelihood estimator $\hat{\theta}$ directly yields the maximum likelihood estimator of the transformed parameter $g(\theta)$. This property means that once $\hat{\theta}$ is obtained as the maximum likelihood estimator of $\theta$, no separate maximization is needed to find the maximum likelihood estimator of $g(\theta)$, since it is simply $g(\hat{\theta})$.
>
> - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, then $g(\hat{\theta})$ is the maximum likelihood estimator of $g(\theta)$.
> - The sample standard deviation, defined as the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation.
> - The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the resulting equations.
> - The standard error of an estimator is the standard deviation of its sampling distribution.
>
> Regarding dispersion, the sample standard deviation, which is the square root of the sample variance with denominator $n - 1$, is a biased estimator of the population standard deviation. Even though the sample variance uses $n - 1$ in the denominator, taking its square root produces an estimator that is biased for the population standard deviation. Thus, the square root of the sample variance with denominator $n - 1$ does not serve as an unbiased estimator of the population standard deviation. Another approach to constructing estimators is the method of moments. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. Specifically, one sets each sample moment equal to its corresponding population moment and solves this system of equations for the parameters. The resulting solutions are the method of moments estimates of those parameters. Finally, to describe the variability of an estimator, one considers its standard error. The standard error of an estimator is the standard deviation of its sampling distribution. That is, if we consider the sampling distribution of an estimator, its standard deviation is precisely what is called the standard error of that estimator.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] In the study of statistical estimation, several core principles describe how estimators behave and how they a…
2. [fact:1] By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$, t…
3. [fact:1] In other words, applying a function $g$ to the maximum likelihood estimator $\hat{\theta}$ directly yields th…
4. [fact:1] This property means that once $\hat{\theta}$ is obtained as the maximum likelihood estimator of $\theta$, no …
5. [fact:1] - By the invariance of maximum likelihood, if $\hat{\theta}$ is the maximum likelihood estimator of $\theta$,…
6. [fact:2] - The sample standard deviation, defined as the square root of the sample variance with denominator $n - 1$, …
7. [fact:3] - The method of moments estimates the parameters by equating the sample moments to the corresponding populati…
8. [fact:4] - The standard error of an estimator is the standard deviation of its sampling distribution.
9. [fact:2] Regarding dispersion, the sample standard deviation, which is the square root of the sample variance with den…
10. [fact:2] Even though the sample variance uses $n - 1$ in the denominator, taking its square root produces an estimator…
11. [fact:2] Thus, the square root of the sample variance with denominator $n - 1$ does not serve as an unbiased estimator…
12. [link] Another approach to constructing estimators is the method of moments.
13. [fact:3] The method of moments estimates the parameters by equating the sample moments to the corresponding population…
14. [fact:3] Specifically, one sets each sample moment equal to its corresponding population moment and solves this system…
15. [fact:3] The resulting solutions are the method of moments estimates of those parameters.
16. [fact:4] Finally, to describe the variability of an estimator, one considers its standard error.
17. [fact:4] The standard error of an estimator is the standard deviation of its sampling distribution.
18. [fact:4] That is, if we consider the sampling distribution of an estimator, its standard deviation is precisely what i…

Cobertura: 4 de 4 fatos com frase fact:<k>.

### Página 2: Estimators (prose, atendida)

Fatos declarados:

1. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance.
2. The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter.
3. The sample mean is an unbiased estimator of the population mean.

> The sample mean is an unbiased estimator of the population mean. In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, then $\bar{X}$ estimates $\mu$ without bias. This means that the expected value of the sample mean equals the population mean, which is written as $E[\bar{X}] = \mu$. Thus, when estimating the population mean $\mu$, the sample mean $\bar{X}$ provides an unbiased estimator. The mean squared error of an estimator is the expectation of the squared difference between the estimator and the parameter. If $\hat{\theta}$ is an estimator of a parameter $\theta$, its mean squared error is given by $\text{MSE}(\hat{\theta}) = E[(\hat{\theta} - \theta)^2]$. In this expression, $\hat{\theta} - \theta$ represents the difference between the estimator and the parameter, and squaring this difference before taking the expectation yields the mean squared error. When an unbiased estimator is already available, it can be improved using a sufficient statistic. By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statistic is an unbiased estimator with smaller or equal variance. Let $\hat{\theta}$ be an unbiased estimator of a parameter $\theta$, and let $T$ be a sufficient statistic. According to the Rao-Blackwell theorem, the conditional expectation $\tilde{\theta} = E[\hat{\theta} \mid T]$ is also an unbiased estimator of $\theta$. Furthermore, the variance of this new estimator $\tilde{\theta}$ is smaller than or equal to the variance of the original estimator $\hat{\theta}$, which can be written as $\text{Var}(\tilde{\theta}) \le \text{Var}(\hat{\theta})$. In this way, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while never increasing the variance.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:3] The sample mean is an unbiased estimator of the population mean.
2. [fact:3] In formal notation, if $\bar{X}$ denotes the sample mean and $\mu$ denotes the population mean, then $\bar{X}…
3. [fact:3] This means that the expected value of the sample mean equals the population mean, which is written as $E[\bar…
4. [fact:3] Thus, when estimating the population mean $\mu$, the sample mean $\bar{X}$ provides an unbiased estimator.
5. [fact:2] The mean squared error of an estimator is the expectation of the squared difference between the estimator and…
6. [fact:2] If $\hat{\theta}$ is an estimator of a parameter $\theta$, its mean squared error is given by $\text{MSE}(\ha…
7. [fact:2] In this expression, $\hat{\theta} - \theta$ represents the difference between the estimator and the parameter…
8. [fact:1] When an unbiased estimator is already available, it can be improved using a sufficient statistic.
9. [fact:1] By the Rao-Blackwell theorem, the conditional expectation of an unbiased estimator given a sufficient statist…
10. [fact:1] Let $\hat{\theta}$ be an unbiased estimator of a parameter $\theta$, and let $T$ be a sufficient statistic.
11. [fact:1] According to the Rao-Blackwell theorem, the conditional expectation $\tilde{\theta} = E[\hat{\theta} \mid T]$…
12. [fact:1] Furthermore, the variance of this new estimator $\tilde{\theta}$ is smaller than or equal to the variance of …
13. [fact:1] In this way, conditioning an unbiased estimator on a sufficient statistic preserves unbiasedness while never …

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 5) → reparo 1 (5 removida) → checagem PASS.
- reparo 1, frase 5 "To evaluate how close an estimator is to the parameter it estimates, one considers the mean squared error.": removida

### Página 3: Estimators (table, atendida)

Fatos declarados:

1. An estimator is unbiased when its expectation equals the parameter being estimated.
2. The variance of the sample mean of n independent and identically distributed observations with variance sigma² is sigma² divided by n.
3. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data.

> An estimator is unbiased when its expectation equals the parameter being estimated. In formal notation, an estimator $\hat{\theta}$ of a parameter $\theta$ is unbiased if $E[\hat{\theta}] = \theta$. Equivalently, the expected value of an unbiased estimator matches the parameter it is intended to estimate. When working with a sample of $n$ independent and identically distributed observations, each with variance $\sigma^2$, the variance of the sample mean is $\sigma^2$ divided by $n$. Writing $\bar{X}$ for the sample mean, this relationship is expressed as $\operatorname{Var}(\bar{X}) = \sigma^2 / n$. The variance of the sample mean therefore depends directly on the observation variance $\sigma^2$ and the number of observations $n$. The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observed data. If $L(\theta)$ represents the likelihood function of the observed data for a parameter $\theta$, then the maximum likelihood estimator is the value of $\theta$ that maximizes $L(\theta)$. Among all candidate values of the parameter, this estimator is the one that achieves the highest value of the likelihood function for the data at hand. The table below summarizes these three concepts alongside their formal notation.
>
> | Concept | Description | Notation |
> | --- | --- | --- |
> | Unbiased estimator | An estimator whose expectation equals the parameter being estimated | $E[\hat{\theta}] = \theta$ |
> | Variance of the sample mean | Variance of the mean of $n$ independent and identically distributed observations with variance $\sigma^2$ | $\operatorname{Var}(\bar{X}) = \sigma^2 / n$ |
> | Maximum likelihood estimator | Parameter value that maximizes the likelihood function of the observed data | $\arg\max_{\theta} L(\theta)$ |
>
> Together, these three statements characterize unbiasedness, the variance of the sample mean, and maximum likelihood estimation.

Regra 2: PASS na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [fact:1] An estimator is unbiased when its expectation equals the parameter being estimated.
2. [fact:1] In formal notation, an estimator $\hat{\theta}$ of a parameter $\theta$ is unbiased if $E[\hat{\theta}] = \th…
3. [fact:1] Equivalently, the expected value of an unbiased estimator matches the parameter it is intended to estimate.
4. [fact:2] When working with a sample of $n$ independent and identically distributed observations, each with variance $\…
5. [fact:2] Writing $\bar{X}$ for the sample mean, this relationship is expressed as $\operatorname{Var}(\bar{X}) = \sigm…
6. [fact:2] The variance of the sample mean therefore depends directly on the observation variance $\sigma^2$ and the num…
7. [fact:3] The maximum likelihood estimator is the parameter value that maximizes the likelihood function of the observe…
8. [fact:3] If $L(\theta)$ represents the likelihood function of the observed data for a parameter $\theta$, then the max…
9. [fact:3] Among all candidate values of the parameter, this estimator is the one that achieves the highest value of the…
10. [link] The table below summarizes these three concepts alongside their formal notation.
11. [fact:1,2,3] | Concept | Description | Notation | | --- | --- | --- | | Unbiased estimator | An estimator whose expectatio…
12. [link] Together, these three statements characterize unbiasedness, the variance of the sample mean, and maximum like…

Cobertura: 3 de 3 fatos com frase fact:<k>.

### Página 4: Estimators (list, atendida)

Fatos declarados:

1. A statistic is sufficient for a parameter when the conditional distribution of the sample, given the statistic, does not depend on the parameter.
2. The sample variance with denominator n minus 1 is unbiased; with denominator n it is biased downward.
3. Consistency means the estimator converges in probability to the parameter as n grows.

> When evaluating estimators, three foundational properties characterize how a statistic relates to an unknown parameter $\theta$. A statistic $T$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$, given the statistic $T$, does not depend on $\theta$. In other words, once $T$ is known, the conditional distribution of the data $X$ given $T$ contains no further dependence on $\theta$. This means that the conditional law of $X$ given $T = t$ is the same across all possible values of the parameter $\theta$.
>
> - A statistic $T$ is sufficient for $\theta$ when the conditional distribution of the sample $X$ given $T$ does not depend on $\theta$.
> - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ is biased downward.
> - Consistency means that an estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as the sample size $n$ grows.
>
> Turning to the estimation of variance, the choice of denominator directly determines whether the estimator is unbiased. The sample variance with denominator $n - 1$ is unbiased. By contrast, the sample variance with denominator $n$ is biased downward. Consequently, using denominator $n$ yields a downward bias, whereas using denominator $n - 1$ is unbiased. Finally, we consider how an estimator behaves as more observations become available. Consistency means that the estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as $n$ grows. Formally, as $n \to \infty$, $\hat{\theta}_n \xrightarrow{p} \theta$. In other words, as the sample size $n$ increases, the estimator $\hat{\theta}_n$ converges in probability toward $\theta$. Together, sufficiency, unbiasedness of the sample variance with denominator $n - 1$, and consistency provide key criteria for understanding how estimators relate to the parameters they target.

Regra 2: FAIL na primeira checagem, PASS na última.

Rótulos por frase (última checagem):
1. [link] When evaluating estimators, three foundational properties characterize how a statistic relates to an unknown …
2. [fact:1] A statistic $T$ is sufficient for a parameter $\theta$ when the conditional distribution of the sample $X$, g…
3. [fact:1] In other words, once $T$ is known, the conditional distribution of the data $X$ given $T$ contains no further…
4. [fact:1] This means that the conditional law of $X$ given $T = t$ is the same across all possible values of the parame…
5. [fact:1] - A statistic $T$ is sufficient for $\theta$ when the conditional distribution of the sample $X$ given $T$ do…
6. [fact:2] - The sample variance with denominator $n - 1$ is unbiased, whereas the sample variance with denominator $n$ …
7. [fact:3] - Consistency means that an estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as …
8. [fact:2] Turning to the estimation of variance, the choice of denominator directly determines whether the estimator is…
9. [fact:2] The sample variance with denominator $n - 1$ is unbiased.
10. [fact:2] By contrast, the sample variance with denominator $n$ is biased downward.
11. [fact:2] Consequently, using denominator $n$ yields a downward bias, whereas using denominator $n - 1$ is unbiased.
12. [link] Finally, we consider how an estimator behaves as more observations become available.
13. [fact:3] Consistency means that the estimator $\hat{\theta}_n$ converges in probability to the parameter $\theta$ as $…
14. [fact:3] Formally, as $n \to \infty$, $\hat{\theta}_n \xrightarrow{p} \theta$.
15. [fact:3] In other words, as the sample size $n$ increases, the estimator $\hat{\theta}_n$ converges in probability tow…
16. [fact:1,2,3] Together, sufficiency, unbiasedness of the sample variance with denominator $n - 1$, and consistency provide …

Cobertura: 3 de 3 fatos com frase fact:<k>.
Histórico: checagem FAIL (frases new: 11) → reparo 1 (11 removida) → checagem PASS.
- reparo 1, frase 11 "Because $n$ is strictly larger than $n - 1$, dividing by $n$ produces a smaller value than dividing by $n - 1…": removida

### Perguntas

- **ACCEPT** (factual, páginas [1]). Pergunta: If theta-hat is the maximum likelihood estimator of theta, what does the invariance of maximum likelihood say about the maximum likelihood estimator of g(theta)? Resposta do filtro: g(θ-hat) is the maximum likelihood estimator of g(θ).
- **ACCEPT** (factual, páginas [1]). Pergunta: When you take the square root of the sample variance using n minus 1 in the denominator, is the resulting sample standard deviation a biased or unbiased estimator of the population standard deviation? Resposta do filtro: Biased.
- **ACCEPT** (factual, páginas [1]). Pergunta: How does the method of moments estimate parameters? Resposta do filtro: The method of moments estimates parameters by equating sample moments to the corresponding population moments and solving the resulting equations.
- **ACCEPT** (factual, páginas [1]). Pergunta: How is the standard error of an estimator defined? Resposta do filtro: The standard error of an estimator is the standard deviation of its sampling distribution.
- **ACCEPT** (factual, páginas [2]). Pergunta: What does the Rao-Blackwell theorem say about taking the conditional expectation of an unbiased estimator given a sufficient statistic? Resposta do filtro: It is an unbiased estimator with variance less than or equal to that of the original estimator.
- **ACCEPT** (factual, páginas [2]). Pergunta: How is the mean squared error of an estimator defined? Resposta do filtro: The mean squared error is the expected squared difference between the estimator and the parameter: \(\text{MSE}(\hat{\theta}) = E[(\hat{\theta}-\theta)^2]\).
- **ACCEPT** (factual, páginas [2]). Pergunta: Is the sample mean unbiased when estimating the population mean? Resposta do filtro: Yes. The sample mean is an unbiased estimator of the population mean.
- **ANSWERED_ELSEWHERE** (factual, páginas [3], também respondida pela página 2). Pergunta: What makes an estimator unbiased? Resposta do filtro: An estimator is unbiased when its expectation equals the parameter being estimated.
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the variance of the sample mean for n independent and identically distributed observations when each observation has variance sigma²? Resposta do filtro: σ² / n
- **ACCEPT** (factual, páginas [3]). Pergunta: What is the maximum likelihood estimator? Resposta do filtro: The parameter value that maximizes the likelihood function of the observed data.
- **ACCEPT** (factual, páginas [4]). Pergunta: What makes a statistic sufficient for a parameter? Resposta do filtro: A statistic is sufficient for a parameter when the conditional distribution of the sample given the statistic does not depend on that parameter.
- **ACCEPT** (factual, páginas [4]). Pergunta: How does the bias of the sample variance depend on whether the denominator is n minus 1 or n? Resposta do filtro: The sample variance with denominator \(n-1\) is unbiased; with denominator \(n\), it is biased downward.
- **ACCEPT** (factual, páginas [4]). Pergunta: What does consistency mean for an estimator? Resposta do filtro: Consistency means that an estimator \(\hat{\theta}_n\) converges in probability to the parameter \(\theta\) as the sample size \(n\) grows.

## Documentos excluídos pela regra 2

Uma página não se recuperou (reparo das frases new ou página refeita); o documento não está no corpus (sem perguntas, sem páginas acima).

### synth_en_mixed_20260915_000, Gas laws (synth_en_mixed_20260915_000:s01)

Motivo: rule 2: 1 sentence(s) beyond the facts still after 2 repair(s).

Frases new na última checagem:
- "Equivalently, for two gases at the same temperature, the ratio of their effusion rates equals the square root of the inverse ratio of their molar masses."
Histórico: checagem FAIL (frases new: 10, 11, 12, 20) → reparo 1 (10 removida, 11 removida, 12 removida, 20 reescrita) → checagem FAIL (frases new: 3, 4, 17, 23) → reparo 2 (3 removida, 4 removida, 17 reescrita, 23 removida) → checagem FAIL (frases new: 19).

> Ideal gas behaviour provides a useful baseline, yet real gases depart from this model under certain conditions. Real gases deviate from ideal behaviour at high pressure and low temperature. The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. This correction modifies both the pressure and the volume in the ideal gas relation. In formal notation, the van der Waals equation is written as follows.
>
> $$
> \left(P + \frac{an^2}{V^2}\right)(V - nb) = nRT
> $$
>
> Here, the term $\frac{an^2}{V^2}$ accounts for intermolecular attractions, while the term $nb$ accounts for the volume occupied by the molecules themselves. While the van der Waals equation describes macroscopic deviations, the kinetic theory of gases connects temperature to molecular motion. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of $k$ times the absolute temperature, where $k$ is the Boltzmann constant. This relationship can be expressed in formal notation as a direct proportionality to the absolute temperature $T$.
>
> $$
> \bar{E}_k = \frac{3}{2} k T
> $$
>
> In this expression, $\bar{E}_k$ denotes the mean translational kinetic energy of a single molecule. Because $k$ is a constant, the mean translational kinetic energy depends solely on the absolute temperature $T$. Consequently, at a given temperature, molecules of different gases share the same mean translational kinetic energy. Another relation concerns the rate of effusion of a gas. By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. In formal notation, if $r$ represents the rate of effusion and $M$ represents the molar mass, this relationship is written as follows.
>
> $$
> r \propto \frac{1}{\sqrt{M}}
> $$
>
> Equivalently, for two gases at the same temperature, the ratio of their effusion rates equals the square root of the inverse ratio of their molar masses.
>
> $$
> \frac{r_1}{r_2} = \sqrt{\frac{M_2}{M_1}}
> $$

### synth_en_mixed_20260915_012, Limiting reagent (synth_en_mixed_20260915_012:s00)

Motivo: rule 2: 1 sentence(s) beyond the facts still after 2 repair(s).

Frases new na última checagem:
- "Because it is exhausted before any other reactant, the reaction cannot continue once it is gone."
Histórico: checagem FAIL (frases new: 11) → reparo 1 (11 removida) → checagem FAIL (frases new: 11) → reparo 2 (11 removida) → checagem FAIL (frases new: 2).

> When a chemical reaction proceeds, the limiting reagent is the reactant that is consumed first. Because it is exhausted before any other reactant, the reaction cannot continue once it is gone. Consequently, the limiting reagent sets the maximum amount of product that can be formed. Any other reactant present in the reaction mixture is not completely used up when the limiting reagent runs out. Understanding which reactant is limiting is central to determining how much product a reaction can yield. If we denote the maximum amount of product by $n_{\text{product},\max}$, its value is determined directly by the amount of the limiting reagent. When reactants are supplied as solutions, their amounts must be determined from their concentration and volume. Specifically, the amount of a solute in solution is the product of its molar concentration and the volume of the solution. In symbolic form, if $n$ represents the amount of solute, $c$ its molar concentration, and $V$ the volume of the solution, then $n = cV$. This relationship allows us to find the initial amount of any dissolved reactant before the reaction begins. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. If we write $n_{\text{excess, left}}$ for the remaining amount, $n_{\text{excess, initial}}$ for the initial amount, and $n_{\text{excess, reacted}}$ for the amount that reacts with all of the limiting reagent, this relation is expressed as $n_{\text{excess, left}} = n_{\text{excess, initial}} - n_{\text{excess, reacted}}$. When the excess reagent is also a solute in solution, its initial amount can be found using $n_{\text{excess, initial}} = cV$. Subtracting the amount consumed by the limiting reagent then gives the exact amount of excess reagent remaining at the end of the reaction.

### synth_en_mixed_20260915_018, Limiting reagent (synth_en_mixed_20260915_018:s00)

Motivo: rule 2: 3 sentence(s) beyond the facts still after 2 repair(s).

Frases new na última checagem:
- "Because any of these factors reduces the recovered product, the actual yield rarely matches the theoretical yield."
- "This relationship determines the amount of solute available in a solution from its concentration and volume."
- "Once the limiting reagent is completely consumed, the amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent."
Histórico: checagem FAIL (frases new: 3) → reparo 1 (3 reescrita) → checagem FAIL (frases new: 2, 5, 12) → reparo 2 (2 reescrita, 5 reescrita, 12 removida) → checagem FAIL (frases new: 4, 8, 9).

> In chemical reactions, the actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions, and losses while isolating the product. That is, the actual yield, $y_{\text{actual}}$, is typically less than the theoretical yield, $y_{\text{theoretical}}$, so that $y_{\text{actual}} < y_{\text{theoretical}}$. Three factors account for this difference: incomplete reactions, side reactions, and losses while isolating the product. Because any of these factors reduces the recovered product, the actual yield rarely matches the theoretical yield. For a solute in solution, its amount is the product of its molar concentration and the volume of the solution. In symbols, if $n$ denotes the amount of solute, $c$ its molar concentration, and $V$ the volume of the solution, then $n = cV$. Equivalently, multiplying the molar concentration by the solution volume gives the total amount of dissolved solute present. This relationship determines the amount of solute available in a solution from its concentration and volume. Once the limiting reagent is completely consumed, the amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. Using $n_{\text{excess, remaining}}$ for the remaining amount of excess reagent, $n_{\text{excess, initial}}$ for its initial amount, and $n_{\text{excess, reacted}}$ for the amount that reacts with all of the limiting reagent, this relation is written as $n_{\text{excess, remaining}} = n_{\text{excess, initial}} - n_{\text{excess, reacted}}$. In other words, subtracting the quantity consumed by the limiting reagent from the starting quantity yields the unreacted excess.
