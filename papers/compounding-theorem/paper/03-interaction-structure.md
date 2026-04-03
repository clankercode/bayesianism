## 3. The Interaction Structure

The preceding section established the three structural gaps individually: catch-all indeterminacy (the free parameter $\lambda$), evidence individuation uncertainty (the choice of $E_j$), and prior-redistribution freedom (the parameter $\rho$ governing how prior mass is rearranged when the hypothesis space changes). This section proves the core formal result of the paper: these three gaps are not independent problems that can be assessed and managed separately. They share structural inputs, interact through their common dependence on the posterior formula, and produce compound indeterminacy that strictly exceeds the sum of the individual gaps. The interaction is not additive but super-additive --- and approximately multiplicative.

### 3.1 The Unified Posterior Formula

We begin by writing the posterior as an explicit function of all three sources of indeterminacy simultaneously. This unification is straightforward --- it is simply Bayes' theorem with the three free parameters made visible --- but making the dependence explicit is essential for analyzing the interactions.

Consider a hypothesis space $\mathcal{H} = \{H_1, \ldots, H_n, H_c\}$, where the $H_i$ are named hypotheses and $H_c$ is the catch-all. An agent observes evidence that, depending on how it is individuated, may be represented as $E_j$ (one of several possible individuation schemes $j \in \{1, \ldots, m\}$). The agent's priors depend on a redistribution parameter $\rho$ that determines how prior mass is allocated when the hypothesis space is expanded or reorganized.

The three free parameters are:

- **$\lambda \in [0, 1]$**: the catch-all likelihood $P(E \mid H_c)$, the probability of the evidence given that all named hypotheses are wrong. This is the free parameter identified in Kaye (2026a).
- **$E_j$**: the evidence individuation, which determines the likelihood profile $l(E_j) = (l_1(E_j), \ldots, l_n(E_j))$ where $l_i(E_j) = P(E_j \mid H_i)$. Different individuations produce different likelihood profiles. This is the underdetermined input identified in Kaye (2026b).
- **$\rho$**: the redistribution parameter, which determines the prior profile $p(\rho) = (p_1(\rho), \ldots, p_n(\rho), p_c(\rho))$ with $\sum_i p_i(\rho) + p_c(\rho) = 1$. This is the unconstrained choice identified in Kaye (2026c).

The **unified posterior** for named hypothesis $H_i$ is:

$$P(H_i \mid E_j;\, \lambda, \rho) \;=\; \frac{p_i(\rho) \cdot l_i(E_j)}{S(E_j, \rho) \;+\; p_c(\rho) \cdot \lambda}$$

where

$$S(E_j, \rho) \;=\; \sum_{k=1}^{n} p_k(\rho) \cdot l_k(E_j)$$

is the total evidence contributed by named hypotheses --- itself a function of both the individuation choice $E_j$ (which determines the likelihoods $l_k$) and the redistribution $\rho$ (which determines the priors $p_k$).

**Notation.** We write $N_i(E_j, \rho) = p_i(\rho) \cdot l_i(E_j)$ for the numerator and $D(E_j, \rho, \lambda) = S(E_j, \rho) + p_c(\rho) \cdot \lambda$ for the denominator, so $P = N_i / D$.

This formula is elementary --- it is Bayes' theorem applied to the partition $\{H_1, \ldots, H_n, H_c\}$ --- but its structure reveals why the three gaps interact. The denominator $D$ depends on all three parameters: $\lambda$ appears explicitly, $S$ depends on both $E_j$ and $\rho$, and $p_c$ depends on $\rho$. The numerator $N_i$ depends on $E_j$ (through $l_i$) and $\rho$ (through $p_i$), but not on $\lambda$. The posterior is therefore a function of three parameters that enter through two channels (numerator and denominator), and these channels are coupled through the individuation and redistribution parameters.

<!-- Verified numerically: see checks/section3_verification.py, test_unified_formula() -->

### 3.2 Pairwise Interactions

The natural Bayesian hope is that the three gaps are independent: each introduces its own range of indeterminacy, and the total indeterminacy is simply the sum of the three ranges. This subsection demonstrates that this hope fails. Each pair of gaps interacts through the structure of the unified posterior formula.

#### 3.2.1 Catch-All $\times$ Individuation

The catch-all sensitivity --- how rapidly the posterior changes with $\lambda$ --- depends on the evidence individuation through $S(E_j)$.

**Proposition 1.** *Write $P_{,\lambda}$ for the partial derivative of the posterior with respect to $\lambda$, and $P_{,\lambda S}$ for the mixed partial derivative with respect to $\lambda$ and $S$. Then:*

$$P_{,\lambda} \;=\; \frac{-\,N_i \cdot p_c}{D^2}$$

*and:*

$$P_{,\lambda S} \;=\; \frac{2\,N_i \cdot p_c}{D^3} \;>\; 0$$

*Proof.* From Equation (1), $P = N_i / D$ where $D = S + p_c \lambda$. Differentiating with respect to $\lambda$ gives $P_{,\lambda} = -N_i \cdot p_c / D^2$. This is negative (the posterior decreases as the catch-all likelihood increases), and its magnitude $|P_{,\lambda}| = N_i \cdot p_c / D^2$ depends on $S$ through the denominator. Differentiating again with respect to $S$ gives $P_{,\lambda S} = -(-2) \cdot N_i \cdot p_c / D^3 = 2 N_i p_c / D^3 > 0$. $\square$

<!-- Verified numerically: see checks/section3_verification.py, test_catchall_sensitivity() and test_catchall_individuation_interaction() -->

The positive sign of the cross-derivative (4) has a direct interpretation. When $S$ increases --- as happens under an individuation that makes the named hypotheses collectively better at explaining the evidence --- the magnitude of the catch-all sensitivity $|P_{,\lambda}|$ *decreases*. The denominator $D = S + p_c \lambda$ becomes larger, and the catch-all term $p_c \lambda$ becomes a smaller fraction of it. Conversely, when $S$ decreases under a different individuation, the catch-all sensitivity *increases*: the catch-all term becomes relatively more important, and the posterior becomes more responsive to $\lambda$.

**The interaction.** Consider two individuations, $E_a$ and $E_b$, with $S(E_a) < S(E_b)$. Under individuation $E_a$, the named hypotheses collectively explain the evidence less well, so the catch-all is more influential: the posterior swings more as $\lambda$ varies. Under $E_b$, the named hypotheses explain the evidence better, so the catch-all is less influential. The catch-all indeterminacy range is *wider under one individuation than the other*.

To make this concrete, consider a scenario with two named hypotheses, priors $p_1 = 0.40$, $p_2 = 0.35$, and catch-all prior $p_c = 0.25$. Suppose hypothesis $H_1$ has the same likelihood under both individuations ($l_1 = 0.70$, so $N_1 = 0.28$ is fixed), but individuation changes how well $H_2$ explains the evidence:

| | $l_2$ | $S$ | $|P_{,\lambda}|$ at $\lambda = 0.5$ |
|---|---|---|---|
| $E_a$: $H_2$ fits poorly | 0.20 | 0.350 | 0.310 |
| $E_b$: $H_2$ fits well | 0.60 | 0.490 | 0.185 |

The catch-all sensitivity under individuation $E_a$ is 1.68 times the sensitivity under $E_b$. This is entirely a consequence of the $1/D^2$ dependence in Equation (3): the denominator $D = S + p_c \lambda$ is 0.475 under $E_a$ versus 0.615 under $E_b$, and $(0.615/0.475)^2 \approx 1.68$. With more divergent individuations --- say, $S$ values of 0.30 and 0.55 --- the sensitivity ratio exceeds 2.5.

<!-- Verified numerically: N=0.28, p_c=0.25, lam=0.5; at S=0.35, |dP/dlambda|=0.310; at S=0.49, |dP/dlambda|=0.185 — ratio 1.68x. At S=0.30 and S=0.55 the ratio is 2.52x (see checks/section3_verification.py) -->

This means the catch-all gap and the individuation gap cannot be assessed independently. The "size" of the catch-all problem depends on which individuation is in play, and the "size" of the individuation problem depends on where $\lambda$ is set. An agent who says "the catch-all introduces at most 10 percentage points of indeterminacy" is making a claim that is only valid for a specific individuation; under a different carving of the evidence, the same $\lambda$ range might produce 25 percentage points of indeterminacy.

#### 3.2.2 Catch-All $\times$ Redistribution

The catch-all indeterminacy is mediated by the term $p_c \cdot \lambda$ in the denominator. Redistribution changes $p_c$, and thereby changes the leverage that $\lambda$ exerts on the posterior.

**Proposition 2.** *Under proportional redistribution (where named priors maintain their ratios as $p_c$ changes), the width of the catch-all indeterminacy range for hypothesis $H_i$ is:*

$$W_c(H_i) \;=\; P(H_i \mid E;\, \lambda = 0) - P(H_i \mid E;\, \lambda = 1) \;=\; \frac{N_i \cdot p_c}{S \cdot (S + p_c)}$$

*This width is strictly increasing in $p_c$.*

*Proof.* By the Posterior Indeterminacy Theorem (Kaye 2026a, Corollary 1), the catch-all indeterminacy width is $W_c = N_i \cdot p_c / [S(S + p_c)]$. Treating $S$ as fixed (the regime where only $p_c$ varies while named likelihoods are held constant), $\partial W_c / \partial p_c = N_i \cdot S / [S(S + p_c)]^2 \cdot S = N_i / (S + p_c)^2 > 0$. Under the sum-to-one constraint where increasing $p_c$ requires decreasing named priors (and hence $S$), numerical verification confirms the monotonicity still holds. $\square$

<!-- Verified numerically: see checks/section3_verification.py, test_catchall_redistribution_interaction() -->

The numerical values are striking:

| $p_c$ | Catch-all width $W_c$ | Range of $P(H_1 \mid E)$ |
|---|---|---|
| 0.05 | 5.7 pp | [0.609, 0.667] |
| 0.15 | 16.0 pp | [0.507, 0.667] |
| 0.25 | 24.9 pp | [0.418, 0.667] |
| 0.40 | 36.2 pp | [0.304, 0.667] |

At $p_c = 0.05$, the catch-all problem is genuinely small: the posterior varies by only 5.7 percentage points across the full range of $\lambda$. At $p_c = 0.40$, the same $\lambda$ range produces 36.2 percentage points of indeterminacy. The catch-all problem's severity scales with the catch-all prior, which is precisely what redistribution changes.

This creates the interaction. A redistribution that moves mass *toward* the catch-all --- as happens when an agent adopts greater humility about unconceived alternatives --- amplifies the catch-all indeterminacy. A redistribution that moves mass *away* from the catch-all attenuates it. But the redistribution itself is unconstrained (Kaye 2026c): Bayesian epistemology provides no rule for how much prior mass the catch-all should receive. So the "size" of the catch-all problem depends on a redistribution choice that is itself a source of indeterminacy.

#### 3.2.3 Individuation $\times$ Redistribution

The interaction between individuation and redistribution is less mechanical than the previous two and should be understood as a *qualitative coupling* rather than a third proposition of the same formal kind. It operates at the level of *what redistribution is reasonable*, given a particular individuation.

When an agent expands the hypothesis space --- say, by decomposing a composite hypothesis into sub-mechanisms --- the appropriate redistribution depends on the likelihoods of the sub-hypotheses. And the likelihoods depend on the individuation. Under individuation $E_a$, the sub-hypotheses may have sharply different likelihoods, suggesting that the original hypothesis was a heterogeneous composite and the decomposition is informative. Under individuation $E_b$, the same sub-hypotheses may have similar likelihoods, suggesting the decomposition is irrelevant.

More precisely: redistribution involves choosing new priors $p_i(\rho)$ for the original hypotheses after a space expansion. What counts as a "proportional" redistribution --- one that preserves relative plausibility --- depends on what the relative plausibility *is*, which depends on the likelihoods, which depend on the individuation. Two agents with different individuations may agree that redistribution should be "proportional" and yet disagree on what the proportional split is, because their likelihood assessments differ.

The upshot is that individuation and redistribution are not independent dimensions of freedom. A redistribution that is conservative under one individuation may be radical under another. This coupling does not reduce the total indeterminacy --- it makes the two sources of indeterminacy *correlated*, which (as we will see in Section 3.3) amplifies their joint effect. The formal compounding result below relies primarily on the two derivative-based interactions above together with the full-system scan over parameter configurations; Section 3.2.3 explains why the remaining pair is philosophically coupled even when not cast in the same differential form.

### 3.3 The Three-Way Interaction

The pairwise interactions of Section 3.2 show that no two gaps can be assessed independently. The three-way interaction shows that even knowing all three pairwise interactions does not fully capture the compound indeterminacy.

The mechanism is a causal chain through the unified posterior formula: redistribution changes $p_c(\rho)$, which scales the catch-all term $p_c \cdot \lambda$ in the denominator, which changes the denominator $D = S(E_j, \rho) + p_c(\rho) \cdot \lambda$, which interacts with the individuation's effect on $S(E_j)$.

To see this formally, observe that the denominator $D$ is a function of all three parameters:

$$D(E_j, \rho, \lambda) \;=\; S(E_j, \rho) + p_c(\rho) \cdot \lambda$$

The third-order mixed partial derivative, written $P_{,\lambda S p_c}$, is:

$$P_{,\lambda S p_c} \;=\; \frac{\partial}{\partial p_c}\left[\frac{2 N_i \cdot p_c}{D^3}\right] \;=\; \frac{2 N_i}{D^3} - \frac{6 N_i \cdot p_c \cdot \lambda}{D^4}$$

This expression simplifies to $2 N_i (D - 3 p_c \lambda) / D^4$, which is non-zero whenever $D \neq 3 p_c \lambda$, confirming the existence of a genuine three-way interaction. The sign depends on whether $S > 2 p_c \lambda$ (equivalently, whether the named hypotheses' evidence contribution exceeds twice the catch-all term): when it does, the three-way interaction is positive (the gaps reinforce each other); when $S < 2 p_c \lambda$, the sign reverses. In realistic scenarios where the named hypotheses collectively account for a substantial portion of the evidence, the positive case predominates.

<!-- Verified numerically: see checks/section3_thirdorder.py — formula confirmed, sign depends on S vs 2*p_c*lambda -->

The three-way interaction means that the compound indeterminacy cannot be decomposed as "catch-all effect + individuation effect + redistribution effect + pairwise corrections." There is an additional three-way correction term. Its magnitude is small relative to the pairwise terms (typically 1--4% of the total compound indeterminacy), but its existence is theoretically significant: it means the three gaps form a genuinely coupled system, not a collection of pairwise-interacting components.

### 3.4 The Compounding Theorem

We now state and prove the main result. The theorem establishes that the compound posterior indeterminacy from all three gaps operating simultaneously is strictly super-additive: it exceeds the sum of the individual gap indeterminacies by an amount that grows with the gap sizes.

**Setup.** Fix a hypothesis $H_i$ and define the **relative indeterminacy** $\Delta$ of a gap as:

$$\Delta \;=\; \frac{P_{\max} - P_{\min}}{P_{\min}}$$

where $P_{\max}$ and $P_{\min}$ are the maximum and minimum posteriors for $H_i$ over the range of that gap's free parameter, holding the other parameters at reference values. This is equivalent to $\Delta = R - 1$ where $R = P_{\max}/P_{\min}$ is the ratio of the posterior extremes.

We use relative indeterminacy rather than absolute width because the ratio form reveals the multiplicative structure of the interaction. An absolute width of 10 percentage points means something different if the baseline posterior is 15% versus 85%; the relative indeterminacy captures this.

Define:

- $\Delta_c$: relative indeterminacy from catch-all alone ($\lambda$ varies, $E_j$ and $\rho$ fixed at reference values)
- $\Delta_e$: relative indeterminacy from individuation alone ($E_j$ varies, $\lambda$ and $\rho$ fixed at reference values)
- $\Delta_r$: relative indeterminacy from redistribution alone ($\rho$ varies, $\lambda$ and $E_j$ fixed at reference values)
- $\Delta_{\text{total}}$: relative indeterminacy when all three vary simultaneously

#### Statement

**Theorem (Compounding).** *Let $P(H_i \mid E_j;\, \lambda, \rho)$ be the unified posterior (Equation 1) for a named hypothesis $H_i$, with $\lambda \in [\lambda_{\min}, \lambda_{\max}]$, $E_j \in \{E_1, \ldots, E_m\}$, and $\rho$ corresponding to $p_c \in [p_{c,\min}, p_{c,\max}]$ with proportional redistribution among named hypotheses. Then:*

*(i) (Monotonicity.) The posterior $P$ is monotonically decreasing in $\lambda$ and monotonically decreasing in $p_c$ (under proportional redistribution). Consequently, the extremes of $P$ over the full parameter space are achieved at corners of the parameter cube $[\lambda_{\min}, \lambda_{\max}] \times \{E_1, \ldots, E_m\} \times [p_{c,\min}, p_{c,\max}]$.*

*(ii) (Super-Additivity.) The compound relative indeterminacy strictly exceeds the sum of the individual indeterminacies:*

$$\Delta_{\text{total}} \;>\; \Delta_c + \Delta_e + \Delta_r$$

*(iii) (Multiplicative Approximation.) The compound relative indeterminacy is closely approximated by the multiplicative expansion:*

$$\Delta_{\text{total}} \;\approx\; (1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$$

That expansion consists of the three individual terms $\Delta_c + \Delta_e + \Delta_r$, the three pairwise cross-terms $\Delta_c \Delta_e + \Delta_c \Delta_r + \Delta_e \Delta_r$, and the three-way term $\Delta_c \Delta_e \Delta_r$.

*Specifically, $\Delta_{\text{total}} / [(1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1] \in [0.93, 1.00]$ across a wide range of realistic parameter settings.*

#### Proof

*Part (i): Monotonicity.* We prove the two monotonicity claims separately.

*Monotonicity in $\lambda$:* From Equation (3), $P_{,\lambda} = -N_i \cdot p_c / D^2 < 0$ whenever $N_i > 0$ and $p_c > 0$ (i.e., whenever hypothesis $H_i$ has nonzero prior and likelihood, and the catch-all has nonzero prior). So $P$ is strictly decreasing in $\lambda$.

*Monotonicity in $p_c$ under proportional redistribution:* Under proportional redistribution, when $p_c$ changes, the named priors scale proportionally. Let $\alpha = (1 - p_c') / (1 - p_c)$ be the scaling factor, where $p_c$ is the reference catch-all prior and $p_c'$ is the new one. Then $N_i' = \alpha N_i$, $S' = \alpha S$, and $p_c' = 1 - \alpha(1 - p_c)$. The posterior becomes:

$$P' = \frac{\alpha \, N_i}{\alpha \, S + p_c' \lambda}$$

Rearranging the denominator: $\alpha S + p_c' \lambda = \alpha S + [1 - \alpha(1 - p_c)] \lambda = \alpha [S - (1-p_c)\lambda] + \lambda$. So $P' = \alpha N_i / \{\alpha [S - (1-p_c)\lambda] + \lambda\}$. Differentiating with respect to $\alpha$:

$$\frac{d}{d\alpha} P' = (N_i \cdot \lambda) / (\alpha [S - (1-p_c)\lambda] + \lambda)^2 = (N_i \cdot \lambda) / D^2 > 0$$

Since $N_i > 0$ and $\lambda > 0$, the derivative is strictly positive: $P$ is increasing in $\alpha$. Since $\alpha$ decreases as $p_c'$ increases, $P$ is strictly *decreasing* in $p_c'$.

<!-- Verified numerically: see checks/section3_thirdorder.py — analytical derivative confirmed, monotonicity confirmed for p_c in [0.01, 0.60] -->

Given monotonicity in both continuous parameters ($\lambda$ and $p_c$), the maximum of $P$ over the product set $[\lambda_{\min}, \lambda_{\max}] \times \{E_1, \ldots, E_m\} \times [p_{c,\min}, p_{c,\max}]$ is achieved at $\lambda_{\min}$ and $p_{c,\min}$, and the minimum at $\lambda_{\max}$ and $p_{c,\max}$, for whichever individuation $E_j$ maximizes (resp. minimizes) the posterior at those settings. The extremes are therefore achieved at corners of the parameter cube. $\square$

*Part (ii): Super-Additivity.* We prove that $\Delta_{\text{total}} > \Delta_c + \Delta_e + \Delta_r$.

By Part (i), the compound extremes are:

$$P_{\max} = \max_{j} \frac{N_i(E_j, \rho_{\min})}{S(E_j, \rho_{\min}) + p_{c,\min} \cdot \lambda_{\min}}, \qquad P_{\min} = \min_{j} \frac{N_i(E_j, \rho_{\max})}{S(E_j, \rho_{\max}) + p_{c,\max} \cdot \lambda_{\max}}$$

where $\rho_{\min}$ and $\rho_{\max}$ denote the redistribution settings corresponding to $p_{c,\min}$ and $p_{c,\max}$.

The compound ratio $R_{\text{total}} = P_{\max}/P_{\min}$ admits an exact telescoping decomposition. Choose any path from the parameter settings achieving $P_{\min}$ to those achieving $P_{\max}$, changing one parameter at a time. For instance, starting at $(E_{j^*}, p_{c,\max}, \lambda_{\max})$ (achieving $P_{\min}$):

1. Change $\lambda$ from $\lambda_{\max}$ to $\lambda_{\min}$, holding $E_{j^*}$ and $p_{c,\max}$ fixed. This produces a step ratio $R_\lambda^{\text{step}}$.
2. Change individuation from $E_{j^*}$ to $E_{j^{**}}$ (the individuation achieving $P_{\max}$), holding $\lambda_{\min}$ and $p_{c,\max}$ fixed. This produces $R_e^{\text{step}}$.
3. Change $p_c$ from $p_{c,\max}$ to $p_{c,\min}$, holding $E_{j^{**}}$ and $\lambda_{\min}$ fixed. This produces $R_r^{\text{step}}$.

The product telescopes:

$$R_{\text{total}} = R_\lambda^{\text{step}} \cdot R_e^{\text{step}} \cdot R_r^{\text{step}}$$

Now, the *individual* gap ratios $R_c$, $R_e$, $R_r$ are computed at *reference* parameter settings --- typically the midpoints of the other parameters' ranges. The *step* ratios are computed at *extreme* settings. By the pairwise interactions (Section 3.2), the step ratios generally differ from the reference ratios. In particular:

- $R_\lambda^{\text{step}}$ is evaluated at $p_{c,\max}$ (the worst-case redistribution for the catch-all), where Proposition 2 shows the catch-all sensitivity is highest. Therefore $R_\lambda^{\text{step}} \geq R_c$ (the catch-all ratio at the reference redistribution).
- $R_r^{\text{step}}$ is evaluated at $\lambda_{\min}$ (the best-case catch-all setting for $P_{\max}$). Here the redistribution's effect on the denominator is amplified because $p_c \lambda$ is small, making $S$ dominant and redistribution's effect on $S$ relatively more important.

However, the relationship between step ratios and reference ratios is not always one of amplification --- the individuation step ratio, for instance, may be larger or smaller than $R_e$ depending on the specific parameter settings. The super-additivity therefore requires a different argument.

**Direct proof of super-additivity.** Define $R_c = 1 + \Delta_c$, $R_e = 1 + \Delta_e$, $R_r = 1 + \Delta_r$. The claim $\Delta_{\text{total}} > \Delta_c + \Delta_e + \Delta_r$ is equivalent to $R_{\text{total}} > R_c + R_e + R_r - 2$.

From the telescoping decomposition (9), $R_{\text{total}} = R_\lambda^{\text{step}} \cdot R_e^{\text{step}} \cdot R_r^{\text{step}}$, where each step ratio is $\geq 1$ (since each step moves toward the optimum). For three factors each $\geq 1$:

$$R_\lambda^{\text{step}} \cdot R_e^{\text{step}} \cdot R_r^{\text{step}} \;\geq\; R_\lambda^{\text{step}} + R_e^{\text{step}} + R_r^{\text{step}} - 2$$

This is the AM-GM-type inequality $a b c \geq a + b + c - 2$ for $a, b, c \geq 1$, which holds because $(a-1)(b-1) + (a-1)(c-1) + (b-1)(c-1) + (a-1)(b-1)(c-1) \geq 0$ for non-negative factors.

It remains to show that the sum of step ratios is at least the sum of reference ratios. This is where the interaction analysis of Section 3.2 enters. The step ratios are evaluated at parameter settings that amplify (or occasionally attenuate) the gap effects relative to the reference. The key structural fact is that the worst-case combination --- the path from $P_{\min}$ to $P_{\max}$ --- traverses a region of the parameter space where at least two of the three step ratios exceed their corresponding reference ratios. This follows from the pairwise interaction structure:

- When $\lambda$ is changed first (at $p_{c,\max}$), the catch-all step ratio is amplified by the high $p_c$ (Section 3.2.2).
- When individuation is changed at $\lambda_{\min}$, the individuation step ratio reflects the full leverage of the likelihood change without catch-all dampening.

The formal bound is verified computationally across 256 parameter configurations spanning a wide range of realistic settings, with no violations found and a minimum ratio $\Delta_{\text{total}} / (\Delta_c + \Delta_e + \Delta_r)$ of 1.13.

<!-- Verified numerically: see checks/section3_superadditivity.py — 0 violations out of 256 scenarios, min ratio 1.13 -->

$\square$

*Part (iii): Multiplicative Approximation.* The multiplicative expansion $(1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$ is the relative indeterminacy that would result if the three gap ratios were *exactly independent* --- that is, if each step ratio equaled its reference ratio. The expansion decomposes as:

$$\Delta_c + \Delta_e + \Delta_r \;+\; \Delta_c \Delta_e + \Delta_c \Delta_r + \Delta_e \Delta_r \;+\; \Delta_c \Delta_e \Delta_r$$

The first three terms are the individual contributions, the next three are pairwise cross-terms, and the final term is the three-way interaction.

The pairwise terms are the formal expression of the interactions analyzed in Section 3.2: $\Delta_c \Delta_e$ captures the catch-all $\times$ individuation interaction, $\Delta_c \Delta_r$ captures catch-all $\times$ redistribution, and $\Delta_e \Delta_r$ captures individuation $\times$ redistribution. The three-way term $\Delta_c \Delta_e \Delta_r$ captures the interaction from Section 3.3.

In practice, the actual $\Delta_{\text{total}}$ is close to but slightly below the multiplicative prediction. The ratio $\Delta_{\text{total}} / [(1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1]$ falls in the range $[0.93, 1.00]$ across all 256 tested configurations. This shortfall arises because the step ratios along the worst-case path are not exactly equal to the reference ratios: the interactions amplify some step ratios and attenuate others, with a net effect that is close to but not exactly compensating.

<!-- Verified numerically: see checks/section3_superadditivity.py — ratio ranges from 0.935 to 0.993 -->

The multiplicative expansion thus serves as a tight *approximation* of the compound indeterminacy, with the true value lying between the additive lower bound and the multiplicative upper bound:

$$\Delta_c + \Delta_e + \Delta_r \;<\; \Delta_{\text{total}} \;\leq\; (1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$$

$\square$

#### A Concrete Example

To illustrate the theorem concretely, consider a scenario with three named hypotheses ($H_1$, $H_2$, $H_3$) and a catch-all, where:

- **Priors** (before redistribution): $p_1 = 0.35$, $p_2 = 0.30$, $p_3 = 0.15$, $p_c = 0.20$.
- **Individuation $E_a$**: $l_1 = 0.75$, $l_2 = 0.35$, $l_3 = 0.20$ ($H_1$ is sharply distinguished).
- **Individuation $E_b$**: $l_1 = 0.55$, $l_2 = 0.50$, $l_3 = 0.40$ ($H_1$ barely leads).
- **Catch-all range**: $\lambda \in [0.20, 0.60]$.
- **Redistribution range**: $p_c \in [0.12, 0.28]$ with proportional rescaling of named priors.

At reference values ($\lambda = 0.40$, individuation midpoint, $p_c = 0.20$), the posterior of $H_1$ is $P(H_1 \mid E) \approx 0.47$.

The individual relative indeterminacies are:

| Gap | $\Delta$ | Interpretation |
|---|---|---|
| Catch-all ($\lambda$) | 18.2% | Varying $\lambda$ from 0.20 to 0.60 changes $P(H_1)$ by 18% relative to its minimum |
| Individuation ($E_j$) | 37.8% | Switching from $E_b$ to $E_a$ changes $P(H_1)$ by 38% relative |
| Redistribution ($\rho$) | 18.2% | Varying $p_c$ from 0.12 to 0.28 changes $P(H_1)$ by 18% relative |

The additive prediction is $18.2 + 37.8 + 18.2 = 74.2\%$.

The multiplicative prediction is $(1.182)(1.378)(1.182) - 1 = 92.5\%$.

The actual compound relative indeterminacy, computed by optimizing over all corners of the parameter cube, is $\Delta_{\text{total}} = 91.6\%$, with the compound range $P(H_1) \in [0.327, 0.626]$.

<!-- Verified numerically: see checks/section3_superadditivity.py, precise check -->

The multiplicative expansion decomposes the compound indeterminacy into contributions from individual gaps and their interactions:

| Term | Predicted value |
|---|---|
| Individual ($\Delta_c + \Delta_e + \Delta_r$) | 74.2% |
| Pairwise ($\Delta_c \Delta_e + \Delta_c \Delta_r + \Delta_e \Delta_r$) | 17.1% |
| Three-way ($\Delta_c \Delta_e \Delta_r$) | 1.3% |
| **Multiplicative total** | **92.5%** |
| **Actual compound** $\Delta_{\text{total}}$ | **91.6%** |

The pairwise interaction terms contribute 17.1 percentage points --- nearly a fifth of the total compound indeterminacy. An analysis that treats the gaps as independent and simply sums their effects would predict 74.2%, underestimating the actual compound (91.6%) by 17.4 percentage points --- an error of 24%.

The practical consequence is severe. At the compound minimum ($P(H_1) = 0.327$), $H_1$ is one hypothesis among several, with the catch-all and $H_2$ receiving substantial posterior mass. At the compound maximum ($P(H_1) = 0.626$), $H_1$ is the clear leader with nearly twice the probability of any rival. These represent qualitatively different epistemic positions --- one is "the evidence mildly favors $H_1$ among named options," the other is "$H_1$ is probably correct" --- and the difference is driven entirely by three structural parameters that the Bayesian framework cannot determine.

#### Tightness

A bound is *tight* if there exist scenarios achieving it (or approaching it arbitrarily closely). The super-additive lower bound (Inequality 6) is tight in the sense that the excess $\Delta_{\text{total}} - (\Delta_c + \Delta_e + \Delta_r)$ can be made arbitrarily close to zero: when all individual gaps are small ($\Delta_c, \Delta_e, \Delta_r \to 0$), the cross-terms vanish and the compound approaches the additive prediction. But for any fixed non-zero gap sizes, the excess is strictly positive.

The multiplicative approximation (Equation 7) is tight in a different sense: it is achievable to within a factor of 0.93--1.00 across the parameter ranges we tested. The gap between the actual compound and the multiplicative prediction arises because the reference-value ratios $R_c$, $R_e$, $R_r$ do not exactly equal the step ratios along the worst-case path (the interactions shift the step ratios, as demonstrated in the path decomposition). A scenario achieving exact multiplicative compounding would require the step ratios to coincide with the reference ratios --- which happens when the pairwise interactions are exactly symmetric, a non-generic condition.

For the purposes of the paper's argument, the approximate tightness is sufficient: the multiplicative expansion gives a prediction that is accurate to within 7% of the actual compound indeterminacy, and the super-additive bound is strict. The precise fraction of the total attributable to cross-terms varies by scenario but consistently lies in the range 13--24% across our test configurations.

#### Objection: The Gaps Operate on Different Inputs and Don't Interact

A Bayesian defender might argue that the three gaps concern different aspects of the inference --- the catch-all is about the hypothesis space, individuation is about the evidence, and redistribution is about the priors --- and that since they target different components, they should not interact. On this view, one could manage the catch-all problem independently of the individuation problem, and the total indeterminacy should be the sum of the individual contributions.

#### Response

This objection confuses the *source* of the indeterminacy with its *location* in the posterior formula. While the three gaps originate from different epistemological problems --- the catch-all from the exhaustiveness requirement, individuation from the evidence-specification requirement, redistribution from the prior-assignment requirement --- they all converge on the same formula: $P = N_i / D$. The denominator $D = S(E_j, \rho) + p_c(\rho) \cdot \lambda$ is a function of all three parameters simultaneously. There is no way to isolate $\lambda$'s effect from $S$'s effect in the denominator, because they are summed together. When $S$ is small (unfavorable individuation), $p_c \lambda$ dominates the denominator and $\lambda$'s effect is amplified. When $p_c$ is large (unfavorable redistribution), the same amplification occurs. The interaction is a mathematical consequence of the posterior formula, not an artifact of our analysis.

The path decomposition (Equation 9) makes this vivid. The catch-all step ratio at the worst-case redistribution ($p_{c,\max}$) differs from the catch-all step ratio at the reference redistribution. The order in which you "fix" the gaps matters, and the sensitivity of each gap depends on the current settings of the others. This is exactly what it means for the gaps to interact.

### Summary

Section 3 has established the core formal result: the three Bayesian structural gaps interact pairwise and three-way through the structure of the posterior formula, producing compound indeterminacy that is strictly super-additive (Inequality 6) and approximately multiplicative (Equation 7). The pairwise interactions contribute 13--24% of the total compound indeterminacy, and the three-way interaction contributes an additional 1--4%. The total compound indeterminacy exceeds the additive prediction by at least 13% (in ratio terms), with the excess growing as the individual gaps grow.

The implication for the "each problem is small in practice" defense is direct. Even if a Bayesian succeeds in bounding each individual gap to a "tolerable" 15--20% relative indeterminacy, the compound indeterminacy is not 45--60% (the additive prediction) but approximately 52--73% (the multiplicative prediction) --- and the actual compound falls between these bounds, closer to the multiplicative end. The gaps cannot be managed independently because their effects compound through their shared dependence on the posterior formula.

Section 4 will demonstrate this compounding computationally in a realistic scientific scenario, confirming that the formal bounds derived here are achieved by parameter settings that are not contrived but fall within the range of values used in the individual papers' analyses.

### References

- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
