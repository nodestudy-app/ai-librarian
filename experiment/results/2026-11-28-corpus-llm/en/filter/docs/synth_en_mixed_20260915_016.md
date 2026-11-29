## Expectation

The expectation of a continuous random variable is the integral over the whole real line of $x$ times the probability density. In formal notation, for a continuous random variable $X$ with probability density $f(x)$, this expectation $E[X]$ is written as an integral over all real numbers.

$$
E[X] = \int_{-\infty}^{\infty} x f(x) \, dx
$$

Each value $x$ is weighted by the probability density at that point, and integrating over the entire real line combines these weighted values into a single expectation. Building on the idea of expectation, we can examine how two random variables $X$ and $Y$ vary together. The covariance of $X$ and $Y$ is the expectation of the product of each variable's deviation from its mean. If we denote the means of $X$ and $Y$ by $\mu_X$ and $\mu_Y$, the deviation of each variable from its mean is $(X - \mu_X)$ and $(Y - \mu_Y)$, respectively. Multiplying these two deviations together and taking the expectation gives the formal expression for covariance.

$$
\text{Cov}(X, Y) = E[(X - \mu_X)(Y - \mu_Y)]
$$

In other words, covariance measures the expected product of how far $X$ and $Y$ lie from their respective means. We now turn to how scaling and shifting a random variable $X$ affects its variance. For constants $a$ and $b$, $\text{Var}(aX + b) = a^2 \text{Var}(X)$, so adding a constant does not change the variance. Adding the constant $b$ leaves the variance unchanged, whereas multiplying $X$ by the constant $a$ scales the variance by $a^2$.

$$
\text{Var}(aX + b) = a^2 \text{Var}(X)
$$

Thus, the additive constant $b$ drops out completely, while the multiplicative constant $a$ enters only through its square.

## Gas laws

The study of gases relies on a set of fundamental relationships that connect their macroscopic properties and molecular behavior. The ideal gas law relates pressure, volume, amount of substance, and temperature through the equation $PV = nRT$. Rearranging $PV = nRT$ allows any one of these four variables to be determined when the other three are known. For example, solving for pressure gives $P = nRT / V$, which shows how pressure depends on the amount of substance, temperature, and volume. While the ideal gas law provides a baseline description, the van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy. Specifically, one correction term accounts for intermolecular attractions, and a second correction term accounts for the finite volume occupied by the molecules themselves. By including both of these terms, the van der Waals equation modifies the ideal gas law to reflect these two molecular factors. When considering more than one gas together, the partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature. In other words, each component of a gas mixture has a partial pressure equal to the pressure that component would produce if it occupied the same volume $V$ at the same temperature $T$ by itself. This concept allows the pressure contribution of an individual gas in a mixture to be treated in the same terms as a single gas at the same $V$ and $T$. Finally, by Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass. If the rate of effusion is written as $\text{rate}$ and the molar mass as $M$, this relationship states that $\text{rate} \propto 1 / \sqrt{M}$. Consequently, a gas with a larger molar mass $M$ has a smaller value of $1 / \sqrt{M}$ and therefore a lower rate of effusion.

- The ideal gas law relates pressure, volume, amount of substance, and temperature through $PV = nRT$.
- The van der Waals equation corrects the ideal gas law with one term for the attractions between molecules and another for the volume the molecules themselves occupy.
- The partial pressure of a gas in a mixture is the pressure it would exert alone at the same volume and temperature.
- By Graham's law, the rate of effusion of a gas is inversely proportional to the square root of its molar mass.

Together, these four statements summarize how pressure, volume, amount of substance, temperature, molecular interactions, molecular volume, gas mixtures, and effusion rates are described within this framework.

## Cauchy sequences

A sequence is Cauchy when, for every positive $\varepsilon$, there is an index beyond which any two terms are less than $\varepsilon$ apart. In other words, no matter how small a positive threshold $\varepsilon > 0$ is chosen, all terms from some index onward lie within $\varepsilon$ of one another. Using formal notation for a sequence $(a_n)$, this condition states that for every $\varepsilon > 0$ there exists an index $N$ such that $|a_n - a_m| < \varepsilon$ whenever $n, m > N$. Notice that this requirement compares every pair of terms beyond the index $N$, rather than only adjacent terms. Consecutive differences tending to zero is not enough for a sequence to be Cauchy; the partial sums of the harmonic series are a counterexample. Even if the distance $|a_{n+1} - a_n|$ between successive terms approaches zero, the gap $|a_n - a_m|$ between terms that are far apart can still fail to stay below $\varepsilon$. The partial sums of the harmonic series illustrate this failure directly, because their consecutive differences tend to zero while the sequence of partial sums itself is not Cauchy.

- A sequence is Cauchy when, for every $\varepsilon > 0$, there is an index beyond which any two terms are less than $\varepsilon$ apart.
- Consecutive differences tending to zero do not guarantee that a sequence is Cauchy, as shown by the partial sums of the harmonic series.
- The real numbers can be constructed as equivalence classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero.
- By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every $\varepsilon > 0$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set.

The real numbers can be constructed as classes of Cauchy sequences of rationals, where two sequences are equivalent when their difference tends to zero. Under this construction, each real number corresponds to an equivalence class of Cauchy sequences of rational numbers. Two Cauchy sequences of rationals belong to the same class precisely when the difference between their corresponding terms tends to zero. The Cauchy condition also extends naturally from sequences of numbers to sequences of functions. By the Cauchy criterion for uniform convergence, a sequence of functions converges uniformly on a set if and only if, for every positive $\varepsilon$, there is an index beyond which $|f_n(x) - f_m(x)| < \varepsilon$ for every $x$ in the set. In this criterion, the same index must work simultaneously for all $x$ in the set, so that $|f_n(x) - f_m(x)| < \varepsilon$ holds uniformly across the entire set for all sufficiently large $n$ and $m$. Conversely, whenever that uniform bound holds for every $\varepsilon > 0$, the sequence of functions converges uniformly on the set.

## Gas laws

The temperature in the ideal gas equation is always absolute, in kelvin. We denote this absolute temperature by $T$, and every expression that follows uses $T$ in kelvin. Using any other temperature scale would not represent the absolute temperature required by the ideal gas equation. According to the kinetic theory of gases, the mean translational kinetic energy of a molecule is three halves of $k$ times the absolute temperature, where $k$ is the Boltzmann constant. In symbols, this mean translational kinetic energy is written as follows.

$$
\bar{E}_k = \frac{3}{2} k T
$$

Because $k$ is a constant, the mean translational kinetic energy of a molecule is directly proportional to the absolute temperature $T$ in kelvin. As $T$ increases, the mean translational kinetic energy increases in the same proportion, and as $T$ decreases, the mean translational kinetic energy decreases. The gas constant $R$ is approximately $8.314\text{ J}$ per mole per kelvin. In standard notation, this value is written as follows.

$$
R \approx 8.314\text{ J mol}^{-1}\text{ K}^{-1}
$$

The unit of $R$ matches the kelvin scale used for the absolute temperature $T$ in the ideal gas equation. Real gases deviate from ideal behaviour at high pressure and low temperature. At low temperature, the absolute temperature $T$ is small, and therefore the mean translational kinetic energy $\frac{3}{2} k T$ is also small. Under both high pressure and low temperature, real gases depart from the ideal behaviour described by the ideal gas equation.
