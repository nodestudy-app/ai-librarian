## Supremum

The completeness axiom states that every non-empty set bounded above has a supremum in $\mathbb{R}$. In other words, whenever $S \subseteq \mathbb{R}$ is non-empty and bounded above, there exists a supremum $\sup S \in \mathbb{R}$. Furthermore, a set has at most one supremum. Together with the completeness axiom, this means that any non-empty set bounded above in $\mathbb{R}$ has a unique supremum.

- The completeness axiom guarantees that every non-empty set bounded above has a supremum in $\mathbb{R}$.
- A set has at most one supremum.
- Every increasing sequence that is bounded above converges to the supremum of the set of its terms.

To see how uniqueness combines with existence, suppose a non-empty set $S \subseteq \mathbb{R}$ is bounded above. By the completeness axiom, $S$ has a supremum in $\mathbb{R}$. Since a set has at most one supremum, this supremum is unique, so we may refer to the supremum of $S$. These properties also govern the behavior of sequences. Every increasing sequence that is bounded above converges to the supremum of the set of its terms. Let $(a_n)$ be an increasing sequence that is bounded above, and let $S = \{a_n : n \in \mathbb{N}\}$ be the set of its terms. Because $(a_n)$ is bounded above, the set $S$ is bounded above, and $S$ is non-empty. By the completeness axiom, $S$ has a supremum $\sup S$ in $\mathbb{R}$, and because a set has at most one supremum, $\sup S$ is unique. The sequence $(a_n)$ then converges to $\sup S$, that is, $\lim_{n \to \infty} a_n = \sup S$.

## Limiting reagent

The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance. In symbolic form, if $n$ represents the amount of substance in moles, $m$ represents the mass of the sample, and $M$ represents the molar mass of the substance, then $n = m / M$. This relation expresses the mole count directly as the ratio of sample mass to molar mass. Rearranging the same relation shows that the mass of a sample equals the amount of substance multiplied by its molar mass, $m = n \cdot M$. Once the amounts of the reactants are known, one reactant governs how far the process can proceed. The limiting reagent is the one consumed first, and it sets the maximum amount of product. Because this reagent is exhausted before any other, no additional product can form after it is used up. In practice, the quantity of product actually recovered rarely matches this theoretical maximum. The actual yield usually falls below the theoretical yield because of incomplete reactions, side reactions, and losses while isolating the product. Losses during isolation further reduce the recovered amount of product below the theoretical limit.

| Quantity or Concept | Description |
| --- | --- |
| Amount of substance ($n$) | Mass ($m$) divided by molar mass ($M$), given by $n = m / M$ |
| Limiting reagent | The reactant consumed first, setting the maximum amount of product |
| Actual yield | Usually falls below the theoretical yield due to incomplete reactions, side reactions, and isolation losses |
| Percent yield | Actual yield divided by theoretical yield, multiplied by $100$ |

To compare the recovered outcome against the theoretical maximum, the two yields are combined into a single ratio. The percent yield is the actual yield divided by the theoretical yield, multiplied by $100$. Using $Y_{\text{actual}}$ for the actual yield and $Y_{\text{theoretical}}$ for the theoretical yield, this is written as $\text{Percent yield} = (Y_{\text{actual}} / Y_{\text{theoretical}}) \times 100$. Because the actual yield usually falls below the theoretical yield, the ratio $Y_{\text{actual}} / Y_{\text{theoretical}}$ is typically less than $1$, so the percent yield is typically below $100$. Together, these relations connect the mass of a sample, the limiting reagent that caps product formation, and the percent yield that measures the recovered product.

## Estimators

A foundational approach for constructing such estimators is the method of moments. The method of moments estimates the parameters by equating the sample moments to the corresponding population moments and solving the equations. In other words, one matches each theoretical moment of the distribution to its empirical counterpart computed from the sample. Setting up this system of equations and solving for the unknown parameters yields the method of moments estimators. When estimating dispersion from a sample of size $n$, the choice of denominator directly affects the bias of the estimator. Specifically, the sample variance with denominator $n - 1$ is unbiased, whereas with denominator $n$ it is biased downward. Dividing by $n - 1$ rather than $n$ produces an estimator whose expected value equals the true variance. By contrast, using $n$ in the denominator systematically underestimates the variance on average. Alongside estimating variance, it is essential to understand how the variability of the sample mean behaves as the sample size changes. The variance of the sample mean $\bar{X}$ of $n$ independent and identically distributed observations with variance $\sigma^2$ is $\sigma^2 / n$. Formally, this relationship is written as $\text{Var}(\bar{X}) = \sigma^2 / n$. The key properties of these estimators can be summarized as follows:

- The method of moments estimates parameters by equating sample moments to the corresponding population moments and solving the resulting equations.
- The sample variance with denominator $n - 1$ is unbiased, while the sample variance with denominator $n$ is biased downward.
- For $n$ independent and identically distributed observations with variance $\sigma^2$, the variance of the sample mean is $\sigma^2 / n$.

Together, these three results characterize how moments are used to form estimators, how the denominator governs the bias of the sample variance, and how the variance of the sample mean scales inversely with $n$.

## Limiting reagent

The coefficients of a balanced chemical equation give the ratio between the amounts of substance of reagents and products, not between their masses. In other words, these stoichiometric coefficients relate the numbers of moles of the participating species rather than their masses. When comparing two reagents $A$ and $B$ with stoichiometric coefficients $\nu_A$ and $\nu_B$, the equation fixes the ratio of the amounts of substance that react. This means that mass ratios cannot be read directly from the balanced equation. Before applying those stoichiometric ratios, one must know the initial amount of each reagent present. For a solute in solution, the amount of substance is the product of its molar concentration and the volume of the solution. If a solute has molar concentration $c$ and the solution has volume $V$, its amount of substance $n$ is given by the following relation.

$$
n = c V
$$

Once the amounts of substance of the reagents are known, we can determine which reagent limits the reaction. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. For reagents $A$ and $B$ with initial amounts $n_A$ and $n_B$ and stoichiometric coefficients $\nu_A$ and $\nu_B$, we compare the two quotients $\frac{n_A}{\nu_A}$ and $\frac{n_B}{\nu_B}$. After identifying the limiting reagent, we can find how much of the excess reagent remains at the end of the reaction. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. If $A$ is the limiting reagent and $B$ is in excess, the amount of $B$ that reacts with all of $A$ is determined by the stoichiometric ratio $\frac{\nu_B}{\nu_A}$ multiplied by $n_A$. Subtracting this reacted amount from the initial amount $n_B$ gives the leftover amount of the excess reagent.

$$
n_{B,\text{left}} = n_B - \frac{\nu_B}{\nu_A} n_A
$$

This final expression completes the calculation of the remaining excess reagent from the initial amounts and the balanced equation.
