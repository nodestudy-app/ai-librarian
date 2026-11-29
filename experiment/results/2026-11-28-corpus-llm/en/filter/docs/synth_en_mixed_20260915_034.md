## Gas laws

To describe how gases behave, we begin with the compressibility factor $Z$, which is defined as $Z = PV/(nRT)$. For an ideal gas, this ratio $Z$ equals $1$.

$$
Z = \frac{PV}{nRT} = 1
$$

When a real gas is considered instead, $Z$ may differ from $1$. The departure of $Z$ from $1$ measures how far a real gas deviates from ideal behaviour. In other words, the closer $Z$ is to $1$, the more closely the real gas follows ideal behaviour, whereas a larger difference from $1$ indicates a greater deviation. In the expression $Z = PV/(nRT)$, the quantity $R$ is the gas constant. The gas constant $R$ is approximately $8.314\text{ J}$ per mole per kelvin. Because $R$ appears directly in $Z = PV/(nRT)$, its value links the product $PV$ to $nT$ in the ratio. We can also consider a mixture of gases at a given volume and temperature. The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. That is, if we isolate one gas from the mixture while keeping the volume and temperature unchanged, the pressure it exerts by itself is its partial pressure. Applying the compressibility factor to that single gas at the same volume and temperature, its pressure $P_i$ satisfies the same relation $Z = P_i V / (n_i R T)$ when it is alone. If the gas behaves ideally, so that $Z = 1$, this relation becomes $P_i V / (n_i R T) = 1$.

$$
P_i = \frac{n_i R T}{V}
$$

## Limiting reagent

In any chemical process, determining which reagent is limiting depends entirely on the amounts mixed rather than on the identity of the substances involved. Because the identity of the reactants alone does not fix which one will run out first, the same reaction can have different limiting reagents in different experiments. One experiment may be limited by one reactant simply because of the proportions chosen, whereas another experiment using the exact same substances can be limited by a different reactant when those proportions change. Thus, identifying the limiting reagent is always a question of the specific quantities combined in a given trial. Whenever the amounts mixed vary from one run to another, the identity of the limiting reagent can vary with them. Once a reaction has been carried out, the actual yield usually falls below the theoretical yield. This shortfall occurs because of incomplete reactions, side reactions, and losses while isolating the product. Incomplete reactions, side reactions, and losses while isolating the product usually cause the actual yield to fall below the theoretical yield. As a result, the amount of product obtained in practice is ordinarily less than the maximum amount predicted. When comparing the amounts mixed, it is also important to note that the reagent present in the smaller mass is not necessarily the limiting reagent. A smaller mass by itself does not guarantee that a substance will be the one that limits the reaction. Relying solely on which reactant has the smaller mass can therefore lead to the wrong conclusion about which reagent is limiting. Instead, one must remember that having the smaller mass does not automatically make a reagent the limiting reagent.

## Expectation

The expectation of a discrete random variable is the sum of its values weighted by their probabilities. In formal notation, if a discrete random variable $X$ takes values $x$ with corresponding probabilities $P(X = x)$, its expectation is written as $E[X] = \sum_{x} x P(X = x)$. Each possible value of the variable contributes to this sum in proportion to how likely it is to occur. Thus, the expectation provides a probability-weighted summary of the values that the discrete random variable can take. Because every value is multiplied by its probability before summing, values with higher probability carry greater weight in determining $E[X]$. Building on the idea of expectation, we can describe how spread out a random variable is around its average. The variance is the expectation of the squared deviation from the mean. If we denote the mean of $X$ by $\mu = E[X]$, the deviation from the mean is $X - \mu$, and squaring this deviation gives $(X - \mu)^2$. Taking the expectation of this squared quantity yields the variance, written as $\text{Var}(X) = E[(X - \mu)^2]$, or equivalently $\text{Var}(X) = E[(X - E[X])^2]$. By squaring the deviation before taking the expectation, the variance measures the expected squared distance of the random variable from its mean. When we combine two random variables by adding them together, their variances do not simply add in isolation. The variance of a sum is $\text{Var}(X + Y) = \text{Var}(X) + \text{Var}(Y) + 2\text{Cov}(X, Y)$. In this expression, the variance of $X + Y$ equals the sum of the individual variances $\text{Var}(X)$ and $\text{Var}(Y)$ together with twice the covariance $\text{Cov}(X, Y)$. The presence of the $2\text{Cov}(X, Y)$ term shows that the variance of the sum depends on both the individual variances and the covariance between $X$ and $Y$. Finally, we can examine how scaling and shifting a random variable by constants affect its variance. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Multiplying the random variable $X$ by the constant $a$ scales the variance by the square of that constant, $a^2$. Meanwhile, adding the constant $b$ leaves the variance completely unchanged, which is why $\text{Var}(X + b) = \text{Var}(X)$ when $a = 1$. Together, these properties show that the variance is unaffected by constant shifts and scales quadratically when a random variable is multiplied by a constant.

## Limiting reagent

The amount of substance in a sample, in moles, is its mass divided by the molar mass of the substance. In formal notation, if $m$ denotes the mass of the sample and $M$ denotes the molar mass of the substance, the amount of substance $n$ in moles is given by the ratio of $m$ to $M$.

$$n = \frac{m}{M}$$

Expressing each reagent in moles from its mass and molar mass provides the starting quantities needed to compare the reagents. To identify the limiting reagent, divide the moles of each reagent by its stoichiometric coefficient. For a reagent $i$ present in an amount $n_i$ with stoichiometric coefficient $\nu_i$, this calculation yields the ratio $n_i / \nu_i$.

$$\frac{n_i}{\nu_i}$$

Evaluating this ratio for every reagent allows us to determine which reagent is the limiting reagent. Once the limiting reagent is identified, we can determine how much of the excess reagent remains. The amount of excess reagent left over is its initial amount minus the amount that reacts with all of the limiting reagent. If $n_{\text{excess, initial}}$ represents the initial amount of the excess reagent and $n_{\text{excess, reacted}}$ represents the amount that reacts with all of the limiting reagent, the leftover amount $n_{\text{excess, left}}$ is their difference.

$$n_{\text{excess, left}} = n_{\text{excess, initial}} - n_{\text{excess, reacted}}$$

This expression gives the amount of excess reagent remaining after all of the limiting reagent has reacted. In a closed system, by conservation of mass, the mass of the products formed plus that of the leftover reagent equals the total mass of the initial reagents. Letting $m_{\text{products}}$ be the mass of the products formed, $m_{\text{leftover}}$ be the mass of the leftover reagent, and $m_{\text{initial}}$ be the total mass of the initial reagents, this balance is written as follows.

$$m_{\text{products}} + m_{\text{leftover}} = m_{\text{initial}}$$

Taken together, these steps link the molar amounts of the initial reagents, the identification of the limiting reagent, the leftover excess reagent, and the conservation of mass in a closed system.
