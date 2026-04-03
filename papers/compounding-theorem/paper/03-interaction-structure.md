## 3. The Interaction Structure

The preceding section established the three structural gaps individually: catch-all indeterminacy (the free parameter $\lambda$), evidence individuation uncertainty (the choice of $E_j$), and prior-redistribution freedom (the parameter $\rho$ governing how prior mass is rearranged when the hypothesis space changes). This section establishes the paper's core structural result: these three gaps are not independent problems that can be assessed and managed separately. They share structural inputs, interact through their common dependence on the posterior formula, and in the tested configurations produce compound indeterminacy that exceeds the simple additive prediction. The interaction is not additive and is closely tracked by a multiplicative guide in the ratio metric.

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

*Proof.* By the Posterior Indeterminacy Theorem (Kaye 2026a, Corollary 1), the catch-all indeterminacy width is $W_c = N_i \cdot p_c / [S(S + p_c)]$. Treating $S$ as fixed (the regime where only $p_c$ varies while named likelihoods are held constant), write $W_{c,p_c}$ for the derivative of $W_c$ with respect to $p_c$. Then $W_{c,p_c} = N_i / (S + p_c)^2 > 0$. Under the sum-to-one constraint where increasing $p_c$ requires decreasing named priors (and hence $S$), numerical verification confirms the monotonicity still holds. $\square$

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

More precisely: redistribution involves choosing new priors $p_i(\rho)$ for the original hypotheses after a space expansion. Even if two agents agree on a formally proportional rule in the narrow sense used elsewhere in the paper --- preserving prior ratios or taking the same fraction from each existing prior --- they can still disagree about whether that rule is the appropriate one to apply after the expansion. That judgment depends on whether the decomposition looks substantively informative, which depends on the likelihoods, which in turn depend on the individuation.

The upshot is that individuation and redistribution are not independent dimensions of freedom. A redistribution that is conservative under one individuation may be radical under another. This coupling does not reduce the total indeterminacy --- it makes the two sources of indeterminacy *correlated*, which changes their joint effect and adds another dependence structure to track. The formal compounding result below relies primarily on the two derivative-based interactions above together with the full-system scan over parameter configurations; Section 3.2.3 explains why the remaining pair is philosophically coupled even when not cast in the same differential form.

### 3.3 The Three-Way Interaction

The pairwise interactions of Section 3.2 show that no two gaps can be assessed independently. The three-way interaction shows that even knowing all three pairwise interactions does not fully capture the compound indeterminacy.

The mechanism is a causal chain through the unified posterior formula: redistribution changes $p_c(\rho)$, which scales the catch-all term $p_c \cdot \lambda$ in the denominator, which changes the denominator $D = S(E_j, \rho) + p_c(\rho) \cdot \lambda$, which interacts with the individuation's effect on $S(E_j)$.

To see this formally, observe that the denominator $D$ is a function of all three parameters:

$$D(E_j, \rho, \lambda) \;=\; S(E_j, \rho) + p_c(\rho) \cdot \lambda$$

The third-order mixed partial derivative, written $P_{,\lambda S p_c}$, is:

$$P_{,\lambda S p_c} \;=\; \frac{2 N_i}{D^3} - \frac{6 N_i \cdot p_c \cdot \lambda}{D^4}$$

This expression simplifies to $2 N_i (D - 3 p_c \lambda) / D^4$, which is non-zero whenever $D \neq 3 p_c \lambda$, confirming the existence of a genuine three-way interaction. The sign depends on whether $S > 2 p_c \lambda$ (equivalently, whether the named hypotheses' evidence contribution exceeds twice the catch-all term): when it does, the three-way interaction is positive (the gaps reinforce each other); when $S < 2 p_c \lambda$, the sign reverses. In many modeled scenarios where the named hypotheses collectively account for a substantial portion of the evidence, the positive case arises, but the sign is not uniform across the full parameter space.

<!-- Verified numerically: see checks/section3_thirdorder.py — formula confirmed, sign depends on S vs 2*p_c*lambda -->

The three-way interaction means that the compound indeterminacy cannot be decomposed as "catch-all effect + individuation effect + redistribution effect + pairwise corrections." There is an additional three-way correction term. Its magnitude is small relative to the pairwise terms (typically 1--4% of the total compound indeterminacy), but its existence is theoretically significant: it means the three gaps form a genuinely coupled system, not a collection of pairwise-interacting components.

### 3.4 Analytical Result and Computational Pattern

We now separate what is proved analytically from what is established computationally. The analytical result concerns monotonicity and the location of extrema. The stronger super-additivity claim is reported as a computational finding over the parameter ranges studied in this paper, not as a universal theorem.

**Setup.** Fix a hypothesis $H_i$ and define the **relative indeterminacy** $\Delta$ of a gap as

$$\Delta \;=\; \frac{P_{\max} - P_{\min}}{P_{\min}}$$

where $P_{\max}$ and $P_{\min}$ are the maximum and minimum posteriors for $H_i$ over the relevant parameter range. We use relative indeterminacy rather than absolute width because the ratio form reveals the interaction structure more clearly. Throughout this subsection we assume the named priors and likelihoods are strictly positive across the tested ranges, so that $P_{\min} > 0$ and the ratio metric is well-defined.

Define:

- $\Delta_c$: relative indeterminacy from catch-all alone ($\lambda$ varies, $E_j$ and $\rho$ fixed at reference values)
- $\Delta_e$: relative indeterminacy from individuation alone ($E_j$ varies, $\lambda$ and $\rho$ fixed at reference values)
- $\Delta_r$: relative indeterminacy from redistribution alone ($\rho$ varies, $\lambda$ and $E_j$ fixed at reference values)
- $\Delta_{\text{total}}$: relative indeterminacy when all three vary simultaneously

#### Proposition

**Proposition 3.4 (Monotonicity and Corner Attainment).** *Let $P(H_i \mid E_j;\, \lambda, \rho)$ be the unified posterior for a named hypothesis $H_i$, with $\lambda \in [\lambda_{\min}, \lambda_{\max}]$, $E_j \in \{E_1, \ldots, E_m\}$, and $\rho$ corresponding to $p_c \in [p_{c,\min}, p_{c,\max}]$ under proportional redistribution among named hypotheses. If $N_i > 0$, $p_c > 0$, and $\lambda > 0$, then $P$ is strictly decreasing in $\lambda$ and strictly decreasing in $p_c$. Consequently, the extrema of $P$ over the full parameter set are achieved at corners of the parameter cube $[\lambda_{\min}, \lambda_{\max}] \times \{E_1, \ldots, E_m\} \times [p_{c,\min}, p_{c,\max}]$.*

*Proof.* Monotonicity in $\lambda$ follows from Equation (3): $P_{,\lambda} = -N_i \cdot p_c / D^2 < 0$ whenever $N_i > 0$ and $p_c > 0$.

Under proportional redistribution, when $p_c$ changes, the named priors scale proportionally. Let $\alpha = (1 - p_c') / (1 - p_c)$ be the scaling factor. Then $N_i' = \alpha N_i$, $S' = \alpha S$, and $p_c' = 1 - \alpha(1 - p_c)$, so

$$P' = \frac{\alpha \, N_i}{\alpha \, S + p_c' \lambda}.$$

Rearranging the denominator gives $P' = \alpha N_i / \{\alpha [S - (1-p_c)\lambda] + \lambda\}$. Differentiating with respect to $\alpha$ yields

$$\frac{d}{d\alpha} P' = \frac{N_i \cdot \lambda}{(\alpha [S - (1-p_c)\lambda] + \lambda)^2} > 0.$$

Since $\alpha$ decreases as $p_c'$ increases, $P$ is strictly decreasing in $p_c'$. Because the two continuous parameters move monotonically and individuation is drawn from a finite set, the extrema over the full parameter set occur at corners of the parameter cube. $\square$

<!-- Verified numerically: see checks/section3_thirdorder.py — analytical derivative confirmed, monotonicity confirmed for p_c in [0.01, 0.60] -->

#### Computational Findings

The stronger claim needed by the paper's dialectic is not merely that extrema occur at corners, but that the compound relative indeterminacy in the tested scenarios exceeds the simple additive prediction. We report that as a computational finding rather than as a general theorem.

Across the 256 parameter configurations checked in `checks/section3_superadditivity.py`, we find:

$$\Delta_{\text{total}} \;>\; \Delta_c + \Delta_e + \Delta_r,$$

with no violations in the tested grid and a minimum ratio

$$\Delta_{\text{total}} / (\Delta_c + \Delta_e + \Delta_r) = 1.13.$$

<!-- Verified numerically: see checks/section3_superadditivity.py — 0 violations out of 256 scenarios, min ratio 1.13 -->

We also find that the multiplicative expression

$$ (1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1 $$

tracks the actual compound relative indeterminacy closely across the same grid. The ratio

$$\Delta_{\text{total}} / [(1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1]$$

falls in the range $[0.93, 1.00]$ in the tested scenarios.

<!-- Verified numerically: see checks/section3_superadditivity.py — ratio ranges from 0.935 to 0.993 -->

These findings do not establish a universal upper bound or a universal super-additivity theorem. What they establish is narrower but still important for the present paper: once the interaction structure of Sections 3.2--3.3 is in place, the tested configurations consistently produce compound relative indeterminacy that exceeds the additive prediction and is closely tracked by the multiplicative guide.

#### A Concrete Example

To illustrate the pattern concretely, consider a scenario with three named hypotheses ($H_1$, $H_2$, $H_3$) and a catch-all, where:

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

The multiplicative guide is empirically tight in the limited sense relevant here: across the tested parameter ranges, it tracks the actual compound relative indeterminacy to within a factor of 0.93--1.00. The gap between the actual compound and the multiplicative prediction arises because the reference-value ratios $R_c$, $R_e$, $R_r$ do not exactly coincide with the stepwise ratios encountered at the extrema. For the purposes of the paper's argument, this approximate tightness is sufficient: the multiplicative expansion gives a prediction that is accurate to within 7% of the actual compound indeterminacy across the test grid, and the precise fraction of the total attributable to cross-terms consistently lies in the range 13--24%.

#### Objection: The Gaps Operate on Different Inputs and Don't Interact

A Bayesian defender might argue that the three gaps concern different aspects of the inference --- the catch-all is about the hypothesis space, individuation is about the evidence, and redistribution is about the priors --- and that since they target different components, they should not interact. On this view, one could manage the catch-all problem independently of the individuation problem, and the total indeterminacy should be the sum of the individual contributions.

#### Response

This objection confuses the *source* of the indeterminacy with its *location* in the posterior formula. While the three gaps originate from different epistemological problems --- the catch-all from the exhaustiveness requirement, individuation from the evidence-specification requirement, redistribution from the prior-assignment requirement --- they all converge on the same formula: $P = N_i / D$. The denominator $D = S(E_j, \rho) + p_c(\rho) \cdot \lambda$ is a function of all three parameters simultaneously. There is no way to isolate $\lambda$'s effect from $S$'s effect in the denominator, because they are summed together. When $S$ is small (unfavorable individuation), $p_c \lambda$ dominates the denominator and $\lambda$'s effect is amplified. When $p_c$ is large (unfavorable redistribution), the same amplification occurs. The interaction is a mathematical consequence of the posterior formula, not an artifact of our analysis.

The corner analysis and comparative ratio calculations make this vivid. The catch-all step ratio at the worst-case redistribution ($p_{c,\max}$) differs from the catch-all step ratio at the reference redistribution. The order in which you conceptually "fix" the gaps matters, and the sensitivity of each gap depends on the current settings of the others. This is exactly what it means for the gaps to interact.

### Summary

Section 3 has established the core structural result: the three Bayesian structural gaps interact pairwise and three-way through the structure of the posterior formula. Analytically, we proved monotonicity and corner attainment. Computationally, we found that the tested configurations produce compound relative indeterminacy that is super-additive and approximately multiplicative. The pairwise interactions contribute 13--24% of the total compound indeterminacy, and the three-way interaction contributes an additional 1--4%. The total compound indeterminacy exceeds the additive prediction by at least 13% (in ratio terms) across the tested grid, with the excess growing as the individual gaps grow.

The implication for the "each problem is small in practice" defense is direct. Even if a Bayesian succeeds in bounding each individual gap to a "tolerable" 15--20% relative indeterminacy, the compound indeterminacy in the tested cases is not 45--60% (the additive prediction) but approximately 52--73% (the multiplicative guide) --- and the actual compound falls between these bounds, closer to the multiplicative end. The gaps cannot be managed independently because their effects interact through their shared dependence on the posterior formula.

Section 4 will demonstrate this compounding computationally in a realistic scientific scenario, confirming that the interaction pattern described here is achieved by parameter settings that are not contrived but fall within the range of values used in the individual papers' analyses.

### References

- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
