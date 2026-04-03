## 4. Computational Demonstration

### Thesis

The compounding result is not a theoretical curiosity confined to adversarial parameter choices. In a realistic scientific scenario with individually moderate gap sizes, the compound indeterminacy is large enough to underdetermine the practical approval verdict under the paper's chosen decision rule.

### 4.1 Scenario: Drug Efficacy Assessment

We construct a scenario designed to be generous to the Bayesian. A pharmaceutical trial evaluates whether Drug D is effective, with moderately positive evidence $E$ (a clinical trial showing benefit).

**Hypothesis space.** The agent considers:

- $H_D$: Drug D works via the proposed mechanism (prior: 0.35)
- $H_N$: Drug D does not work (prior: 0.40)
- $H_C$: The catch-all — some unconceived mechanism is operative (prior: 0.25)

**Evidence.** The trial produces moderately positive results:

- $P(E \mid H_D) = 0.75$ (positive trial is likely if drug works)
- $P(E \mid H_N) = 0.30$ (positive trial is possible but unlikely if drug doesn't work)

**Baseline.** With the catch-all likelihood fixed at $P(E \mid H_C) = 0.40$ (a moderate value), the standard Bayesian update gives $P(H_D \mid E) = 0.544$. This is above the 0.50 decision threshold for drug approval — the drug would be approved.

The baseline is intentionally near the decision threshold. The practical question here is not whether compounding can overturn cases where the evidence is already overwhelming; it is whether individually moderate structural gaps become action-relevant precisely in the regime where Bayesian posteriors are supposed to guide borderline scientific and policy decisions. A scenario with a baseline near 0.50 is therefore the right stress test for decision relevance, not a hidden concession.

We now introduce each structural gap, calibrated to produce individually moderate indeterminacy.

### 4.2 Individual Gap Analysis

**Gap 1: Catch-all indeterminacy.** The catch-all likelihood $P(E \mid H_C)$ is unknown. We allow it to range over $[0.15, 0.65]$ — a generous bound reflecting that unconceived mechanisms might predict the trial result with anywhere from low to moderate-high probability. Under this range, $P(H_D \mid E) \in [0.482, 0.625]$, a spread of **14.3 percentage points**. The lower end falls slightly below the 0.50 decision threshold, so even the catch-all gap alone can flip the decision in this deliberately near-threshold scenario.

**Gap 2: Evidence individuation.** The trial evidence includes multiple endpoints (primary efficacy, secondary biomarker, patient-reported outcomes). These endpoints share a common cause (the drug's biological effect, if it works). An agent who treats them as independent updates more aggressively than one who treats them as a single composite observation. We model this by allowing the effective evidence count to range from 1.0 (fully correlated, single update) to 2.5 (partially independent, stronger update). Under this range, $P(H_D \mid E) \in [0.544, 0.791]$, a spread of **24.7 percentage points**. The drug is approved at every value (the individuation gap inflates confidence), but the range is substantial.

**A note on the individuation model.** Section 3 analyses individuation through discrete likelihood profiles: different individuations produce different likelihood vectors. The demo uses a specific sub-case: the effective evidence count $k$, which raises base likelihoods to the power $k$. This is the companion paper's double-counting model (Kaye 2026b, Section 3) --- an agent who treats $k$ correlated observations as independent updates as if $\text{lik}^k$ were the effective likelihood. Each $k$ produces a distinct likelihood profile in Section 3's sense, so the formal interaction results apply to this parameterisation as they do to any individuation that changes the likelihood profile.

**Gap 3: Prior redistribution.** After the trial, a reviewer conceives a new mechanism $H_M$ (the drug works, but via an off-target pathway) with its own prior (0.15) and likelihood $P(E \mid H_M) = 0.45$. How is $H_M$'s prior mass obtained? We allow the fraction taken from $H_D$ to range from 0 (all from $H_N$ and $H_C$) to 0.80 (mostly from $H_D$). Under this range, $P(H_D \mid E) \in [0.383, 0.526]$, a spread of **14.2 percentage points**. At the lower end, the drug falls below the decision threshold — the redistribution gap can reverse the approval decision.

**Summary of individual gaps:**

| Gap | Posterior range | Spread (pp) | Decision reversal? |
|-----|----------------|-------------|-------------------|
| Catch-all only | [0.482, 0.625] | 14.3 | Yes (slightly, near threshold) |
| Individuation only | [0.544, 0.791] | 24.7 | No |
| Redistribution only | [0.383, 0.526] | 14.2 | Yes (at extremes) |
| **Sum (additive)** | — | **53.3** | — |

Each gap individually produces moderate indeterminacy. A defender might reasonably argue that 14–25 percentage points, while not negligible, is the kind of uncertainty that domain expertise and sensitivity analysis can manage. The point of the example is that once the baseline sits in the practically important near-threshold regime, these individually manageable gaps can jointly become action-reversing.

### 4.3 Compound Analysis

When all three gaps vary simultaneously, the agent faces a three-dimensional parameter space: $(\lambda, k, \rho)$ where $\lambda$ is the catch-all likelihood, $k$ is the effective evidence count, and $\rho$ is the redistribution fraction. The posterior $P(H_D \mid E_k; \lambda, \rho)$ is computed by:

1. Applying the redistribution to obtain new priors as a function of $\rho$
2. Computing the posterior with catch-all likelihood $\lambda$
3. Raising likelihoods to the power $k$ (the effective evidence count)

Sweeping over the full parameter space $(\lambda, k, \rho) \in [0.15, 0.65] \times [1.0, 2.5] \times [0.0, 0.80]$:

$$P(H_D \mid E; \lambda, k, \rho) \in [0.339, 0.821]$$

The compound spread is **48.2 percentage points**. The posterior ranges from a clear rejection (0.339 — well below the 0.50 threshold) to a confident approval (0.821 — well above it). The same drug, with the same trial data, is anywhere from 34% to 82% likely to work. **Under the paper's 0.50 approval rule, the drug approval decision is underdetermined by the evidence and the Bayesian framework together.**

### 4.4 Analysis of the Compound Result

**A note on metrics.** Section 3 proves monotonicity for the ratio-metric setup and then reports a computationally verified super-additive pattern for *relative* indeterminacy --- the ratio of the posterior range's width to its minimum value. The computational demo reports *absolute* spread in percentage points. Absolute spread is sub-additive (48.2 pp < 53.3 pp sum) because the posterior is bounded in $[0, 1]$: when individual ranges push against the boundaries, they overlap and compress, preventing the absolute spread from exceeding 1. The cross-terms in the ratio formulation explain why a multiplicative guide is the natural analytical comparison, while the tested Section 3 scenarios show the empirical super-additive pattern for relative indeterminacy. In short: the sub-additivity of absolute spread is a ceiling artefact of bounded probability; the tested super-additivity of relative indeterminacy reflects the interaction pattern Section 3 studies. Both metrics tell the same qualitative story --- the compound is worse than the defender expects --- but the distinction matters for quantitative claims.

The compound absolute spread (48.2 pp) is slightly less than the additive prediction (53.3 pp). This sub-additivity reflects the $[0,1]$ boundedness, not independence. On the absolute-spread metric that lower number is better than the additive baseline, but it still leaves the one-gap-at-a-time repair picture in trouble because the gaps cannot be addressed independently. Fixing the catch-all problem (by some hypothetical method) would not reduce the compound indeterminacy by the full 14.3 pp, because the catch-all interacts with the other gaps. The gaps are structurally entangled.

More precisely, the compound range $[0.339, 0.821]$ has several notable properties:

1. **It spans the decision threshold.** No single gap reliably crosses 0.50 from both sides, but the compound does. This means the three "manageable" problems are collectively enough to underdetermine the approval decision under the chosen threshold.

2. **It is wider than any individual gap.** The compound spread (48.2 pp) exceeds the largest individual gap (24.7 pp, individuation) by a factor of nearly 2. The interactions contribute meaningfully.

3. **It includes both extremes.** At the low end ($P(H_D \mid E) = 0.339$), the drug is clearly rejected under the 0.50 rule. At the high end ($P(H_D \mid E) = 0.821$), the drug is confidently approved. A Bayesian agent therefore cannot determine the approval verdict under that threshold from the baseline specification alone; enough additional constraint on the three structural gaps would be needed to keep the posterior on one side of the threshold.

### 4.5 Sensitivity Analysis

To test robustness, we scale all three gaps simultaneously by a factor $s$ and measure the compound-to-additive ratio. The scaling is anchored so that $s = 1.00$ reproduces the main worked case above. This is a bounded scaling experiment rather than a perfectly homothetic one: the catch-all interval is clipped to $[0.01, 0.99]$, and the redistribution scan is capped at 0.95.

| Scale $s$ | CA spread | Ind spread | Red spread | Additive | Compound | Ratio |
|-----------|----------|-----------|-----------|----------|----------|-------|
| 0.50 | 7.1 pp | 13.7 pp | 6.7 pp | 27.6 pp | 25.7 pp | 0.93 |
| 0.75 | 10.7 pp | 19.6 pp | 10.4 pp | 40.7 pp | 37.8 pp | 0.93 |
| 1.00 | 14.3 pp | 24.7 pp | 14.2 pp | 53.3 pp | 48.2 pp | 0.91 |
| 1.25 | 18.1 pp | 29.0 pp | 17.3 pp | 64.3 pp | 55.9 pp | 0.87 |
| 1.50 | 22.0 pp | 32.5 pp | 17.3 pp | 71.7 pp | 59.6 pp | 0.83 |

Two patterns emerge. First, the compound indeterminacy is large at every scale — even at $s = 0.50$ (halving each individual gap), the compound is 25.7 pp. Second, the ratio of compound to additive *decreases* at larger scales. This is the ceiling effect: as individual gaps grow, the posterior is increasingly compressed against the $[0, 1]$ boundaries, so the compound cannot grow proportionally. Part of the flattening at larger scales is also due to the bounded scaling: the redistribution range is capped at 0.95, which explains why the redistribution spread plateaus at 17.3 pp for $s \geq 1.25$ rather than continuing to grow. The overall lesson is unchanged: the gaps are structurally entangled, and a Bayesian defender cannot treat them as independent while also claiming they are small.

### 4.6 Verification

The computational demonstration is implemented in `demos/demo_compounding.py`. All numerical results reported in this section were produced by that script and verified by direct computation. The script uses deterministic grid evaluation rather than Monte Carlo sampling and produces publication-quality plots. Running the script reproduces every number in this section.

<!-- All numbers verified: run .venv/bin/python papers/compounding-theorem/demos/demo_compounding.py -->

### Section Conclusion

The computational demonstration confirms the compounding result in a realistic scenario. Each individual structural gap produces moderate indeterminacy (14–25 pp) that a Bayesian defender might characterize as manageable. The compound indeterminacy (48 pp) spans the paper's approval threshold, underdetermining the drug approval decision in the worked case. The sub-additivity of the compound (compound < sum of individuals) reveals structural entanglement between the gaps: constraining one gap does not buy the full standalone reduction because of interaction terms. The sensitivity analysis shows the result is robust across a range of individual gap sizes. The "each problem is small in practice" defense fails not because individual problems are large, but because they interact.
