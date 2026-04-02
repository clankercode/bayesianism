# Hypothesis-Space Winner Reversal: Proof and Examples

## 1. Setup

A Bayesian agent holds a hypothesis space $\mathcal{H}$ with prior distribution $P$ and updates on evidence $E$ via Bayes' theorem.

**Definition (Winner).** Hypothesis $H_i$ *wins* given evidence $E$ if $P(H_i \mid E) > P(H_j \mid E)$ for all $j \neq i$.

**Definition (Winner Reversal).** Suppose an agent with hypothesis space $\{H_1, H_2\}$ updates on $E$ and $H_1$ wins. A *winner reversal* occurs if expanding the space to $\{H_1, H_2, H_3\}$ (with some prior redistribution) causes $H_2$ to win — not $H_3$, but the original loser.

We ask: under what conditions is winner reversal possible?

---

## 2. Impossibility Theorem (Fixed Prior Ratio)

**Theorem 1.** *Let $\{H_1, H_2\}$ be a hypothesis space with priors $P(H_1), P(H_2)$ and likelihoods $P(E \mid H_1), P(E \mid H_2)$. Suppose $H_1$ wins: $P(H_1 \mid E) > P(H_2 \mid E)$. Now expand to $\{H_1, H_2, H_3\}$ with new priors $P'(H_1), P'(H_2), P'(H_3)$ satisfying:*

$$\frac{P'(H_1)}{P'(H_2)} = \frac{P(H_1)}{P(H_2)}$$

*Then $H_1$ still wins against $H_2$: $P'(H_1 \mid E) > P'(H_2 \mid E)$. This holds regardless of $P'(H_3)$, $P(E \mid H_3)$, or the absolute values of $P'(H_1)$ and $P'(H_2)$.*

**Proof.** The posterior ratio between any two hypotheses depends only on the likelihood ratio and the prior ratio:

$$\frac{P'(H_1 \mid E)}{P'(H_2 \mid E)} 
= \frac{P(E \mid H_1) \cdot P'(H_1)}{P(E \mid H_2) \cdot P'(H_2)} 
= \frac{P(E \mid H_1)}{P(E \mid H_2)} \cdot \frac{P'(H_1)}{P'(H_2)}$$

The likelihoods $P(E \mid H_i)$ are properties of the individual hypotheses and the evidence — they do not depend on the hypothesis space. By assumption, $P'(H_1)/P'(H_2) = P(H_1)/P(H_2)$. Therefore:

$$\frac{P'(H_1 \mid E)}{P'(H_2 \mid E)} = \frac{P(E \mid H_1)}{P(E \mid H_2)} \cdot \frac{P(H_1)}{P(H_2)} = \frac{P(H_1 \mid E)}{P(H_2 \mid E)} > 1$$

The last inequality holds because $H_1$ wins in the original space. **QED.** $\square$

**Corollary.** Proportional redistribution (taking the same fraction from each prior to fund $H_3$) preserves the prior ratio and therefore cannot cause winner reversal.

**Remark.** Theorem 1 says that $H_3$'s prior, likelihood, and very existence are irrelevant to the $H_1$-vs-$H_2$ contest — as long as the prior ratio is preserved. The third hypothesis only affects absolute posterior values (by changing the normalising constant $P'(E)$), not the relative ordering between $H_1$ and $H_2$.

---

## 3. Winner Reversal Under Asymmetric Redistribution

**Theorem 2.** *For any pair of hypotheses $\{H_1, H_2\}$ where $H_1$ wins, there exists a hypothesis $H_3$ and a prior redistribution such that $H_2$ wins in $\{H_1, H_2, H_3\}$ and $H_3$ does not win.*

**Proof (constructive).** Let $R = P(E \mid H_1) / P(E \mid H_2)$ be the likelihood ratio and $r = P(H_1) / P(H_2)$ the prior ratio. Since $H_1$ wins, $Rr > 1$.

Choose any $H_3$ with $P(E \mid H_3)$ small enough that $H_3$ will not win (e.g., $P(E \mid H_3) = 0$). Set new priors:

$$P'(H_1) = \varepsilon, \quad P'(H_2) = \frac{\varepsilon}{R} + \delta, \quad P'(H_3) = 1 - P'(H_1) - P'(H_2)$$

for small $\varepsilon > 0$ and $\delta > 0$. Then:

$$\frac{P'(H_1 \mid E)}{P'(H_2 \mid E)} = R \cdot \frac{\varepsilon}{\varepsilon/R + \delta} = \frac{R\varepsilon}{\varepsilon/R + \delta} = \frac{R^2 \varepsilon}{\varepsilon + R\delta}$$

As $\delta \to 0^+$ this approaches $R^2 \varepsilon / \varepsilon = R^2 > 1$ (no flip). But for $\delta$ large enough relative to $\varepsilon$:

$$\frac{R^2 \varepsilon}{\varepsilon + R\delta} < 1 \quad \iff \quad \delta > \frac{(R^2 - 1)\varepsilon}{R}$$

So choosing $\delta > (R^2 - 1)\varepsilon / R$ gives $P'(H_2 \mid E) > P'(H_1 \mid E)$. Since $P(E \mid H_3) = 0$, we have $P'(H_3 \mid E) = 0$, so $H_3$ does not win. **QED.** $\square$

---

## 4. Example 1: New Hypothesis with Asymmetric Redistribution

### Setup

A scientist is deciding between two theories about a phenomenon:

| | $H_1$ (Theory A) | $H_2$ (Theory B) |
|---|---|---|
| Prior | 0.60 | 0.40 |
| $P(E \mid H_i)$ | 0.50 | 0.30 |

### Case 1: Two Hypotheses

$$P(H_1 \mid E) = \frac{0.50 \times 0.60}{0.50 \times 0.60 + 0.30 \times 0.40} = \frac{0.30}{0.42} \approx 0.714$$

$$P(H_2 \mid E) = \frac{0.30 \times 0.40}{0.42} = \frac{0.12}{0.42} \approx 0.286$$

**Winner: $H_1$ (Theory A), with posterior ratio 2.5.**

### Case 2: Add $H_3$ with Asymmetric Redistribution

A colleague suggests a third theory $H_3$. The scientist reconsiders and assigns:

| | $H_1$ | $H_2$ | $H_3$ |
|---|---|---|---|
| Prior | 0.20 | 0.40 | 0.40 |
| $P(E \mid H_i)$ | 0.50 | 0.30 | 0.10 |

The scientist took most of $H_3$'s prior mass from $H_1$ (perhaps reasoning that $H_3$ competes more with $H_1$ than with $H_2$).

$$P'(H_1 \mid E) = \frac{0.50 \times 0.20}{0.50 \times 0.20 + 0.30 \times 0.40 + 0.10 \times 0.40} = \frac{0.10}{0.26} \approx 0.385$$

$$P'(H_2 \mid E) = \frac{0.12}{0.26} \approx 0.462$$

$$P'(H_3 \mid E) = \frac{0.04}{0.26} \approx 0.154$$

**Winner: $H_2$ (Theory B). $H_3$ loses. The winner has reversed.**

### What happened

The prior ratio flipped from $P(H_1)/P(H_2) = 1.5$ to $P'(H_1)/P'(H_2) = 0.5$. The likelihood ratio $P(E \mid H_1) / P(E \mid H_2) = 5/3 \approx 1.67$ was not strong enough to overcome this change. The Bayes factor was overwhelmed by the prior shift.

The evidence did not change. The likelihoods did not change. Only the *decision about how to allocate prior mass to a new hypothesis* changed the winner.

---

## 5. Example 2: Subdivision (Medical Diagnosis)

### Setup

A doctor is evaluating a patient with symptoms. Two hypotheses:

| | $H_1$ (Disease) | $H_2$ (Healthy) |
|---|---|---|
| Prior | 0.40 | 0.60 |
| $P(\text{symptoms} \mid H_i)$ | 0.80 | 0.30 |

### Case 1: Two Hypotheses

$$P(H_1 \mid E) = \frac{0.80 \times 0.40}{0.80 \times 0.40 + 0.30 \times 0.60} = \frac{0.32}{0.50} = 0.640$$

$$P(H_2 \mid E) = \frac{0.18}{0.50} = 0.360$$

**Winner: $H_1$ (Disease), posterior ratio ≈ 1.78.**

### Case 2: Subdivide the Disease Hypothesis

A specialist notes there are two variants of the disease: Variant A (which causes these symptoms) and Variant B (which causes different symptoms). The doctor splits $H_1$:

| | $H_{1A}$ (Variant A) | $H_{1B}$ (Variant B) | $H_2$ (Healthy) |
|---|---|---|---|
| Prior | 0.20 | 0.20 | 0.60 |
| $P(\text{symptoms} \mid H_i)$ | 0.85 | 0.15 | 0.30 |

$H_1$'s original prior of 0.40 is split equally between the two variants. $H_2$ is unchanged.

$$P'(H_{1A} \mid E) = \frac{0.85 \times 0.20}{0.85 \times 0.20 + 0.15 \times 0.20 + 0.30 \times 0.60} = \frac{0.17}{0.38} \approx 0.447$$

$$P'(H_{1B} \mid E) = \frac{0.03}{0.38} \approx 0.079$$

$$P'(H_2 \mid E) = \frac{0.18}{0.38} \approx 0.474$$

**Winner: $H_2$ (Healthy). $H_{1B}$ loses badly. The winner has reversed.**

### The Consistency Question

A Bayesian may object: if the original composite likelihood was $P(E \mid H_1) = 0.80$, then consistent subdivision requires $P(E \mid H_{1A}) \cdot P(H_{1A} \mid H_1) + P(E \mid H_{1B}) \cdot P(H_{1B} \mid H_1) = 0.80$. With a 50/50 split, the sub-likelihoods should average to 0.80. But our example uses $0.85$ and $0.15$, which average to $0.50$ — implying the composite was really $0.50$, not $0.80$.

This objection deserves a direct response. There are two cases to consider:

**Case A: Consistent decomposition.** If the sub-likelihoods are constrained to average to $0.80$ (e.g., $P(E \mid H_{1A}) = 0.95$, $P(E \mid H_{1B}) = 0.65$), then the aggregated posterior $P'(H_{1A} \mid E) + P'(H_{1B} \mid E)$ is *mathematically guaranteed* to equal the original $P(H_1 \mid E) = 0.640$. No reversal at the composite level. The Bayesian can always "undo" the subdivision by re-aggregating.

However, the *individual* sub-hypothesis $H_{1A}$ can still lose to $H_2$ even under consistent decomposition — and for decisions that distinguish between variants (e.g., which treatment to prescribe), the individual comparison is what matters. The composite may win, but the best specific explanation may lose. This is a granularity-dependence problem: the answer depends on the level of description.

**Case B: Refinement supersedes the old composite.** The more realistic case is that the original $P(E \mid H_1) = 0.80$ was an *estimate made under ignorance* of the disease's internal structure. Once the doctor learns there are two variants — one that causes exactly these symptoms, one that causes different symptoms — the fine-grained likelihoods ($0.85$ and $0.15$) are the more accurate assessments. The old composite $0.80$ was a blurred average that reflected the doctor's ignorance, not a fact that should constrain future reasoning. Demanding that the sub-likelihoods average to the old composite gets the epistemology backwards: it would require calibrating new, better-informed estimates to match an old, less-informed one.

Under Case B, the reversal is genuine. The refinement reveals that "Disease" was never a single hypothesis with likelihood $0.80$ — it was a mixture of two very different situations, and the composite likelihood was an artefact of coarse-grained thinking. Once decomposed, the disease prior is split while the healthy prior remains intact, and the better-informed likelihoods no longer support the disease hypothesis as strongly.

### What happened

Subdivision split the disease prior in half but kept the healthy prior intact. The prior ratio changed from $P(H_1)/P(H_2) = 0.667$ to $P'(H_{1A})/P'(H_2) = 0.333$ — halved. The likelihood advantage of $H_{1A}$ over $H_2$ ($0.85/0.30 \approx 2.83$) was not large enough to compensate for this prior shift.

The deeper lesson: this redistribution is not arbitrary. It follows directly from the structure of the subdivision. The doctor didn't choose to penalise the disease hypothesis — they simply refined their understanding of it. And under the refinement view (Case B), the updated likelihoods correctly reflect that the original composite was an overestimate of the disease's evidential fit.

---

## 6. Example 3: Ecological Mechanism Decomposition

This example demonstrates winner reversal through a subdivision that is routine scientific practice — decomposing a causal hypothesis into its constituent mechanisms.

### Setup

Ecologists are investigating a sharp decline in a native bird population concentrated in lowland areas. Two competing hypotheses:

| | $H_1$ (Invasive predator) | $H_2$ (Climate-driven habitat loss) |
|---|---|---|
| Prior | 0.55 | 0.45 |
| $P(E \mid H_i)$ | 0.70 | 0.50 |

where $E$ = "decline is sharply concentrated in lowland areas."

### Case 1: Two Hypotheses

$$P(H_1 \mid E) = \frac{0.70 \times 0.55}{0.70 \times 0.55 + 0.50 \times 0.45} = \frac{0.385}{0.610} \approx 0.631$$

$$P(H_2 \mid E) = \frac{0.225}{0.610} \approx 0.369$$

**Winner: $H_1$ (Invasive predator), posterior ratio ≈ 1.71.**

### Case 2: Decompose the Predation Mechanism

The ecologists refine their understanding: the invasive predator could cause decline via two distinct mechanisms:

- $H_{1A}$ — **Direct predation** (predator eats the birds)
- $H_{1B}$ — **Nesting competition** (predator occupies nesting sites)

This is standard ecology — distinguishing predation from competition is one of the most basic causal decompositions in the field. The sub-priors split $H_1$'s mass: $P'(H_{1A}) = 0.30$, $P'(H_{1B}) = 0.25$. $H_2$ keeps its prior of 0.45.

The key insight is that these mechanisms predict *different spatial patterns*:

- **Direct predation** predicts *uniform* decline across elevations (predators range widely), so lowland concentration is surprising: $P(E \mid H_{1A}) = 0.35$.
- **Nesting competition** somewhat fits lowland concentration (nesting sites may be more contested at lower elevations): $P(E \mid H_{1B}) = 0.55$.
- **Climate/habitat loss** continues to predict lowland concentration moderately well: $P(E \mid H_2) = 0.50$.

| | $H_{1A}$ (Predation) | $H_{1B}$ (Competition) | $H_2$ (Climate) |
|---|---|---|---|
| Prior | 0.30 | 0.25 | 0.45 |
| $P(E \mid H_i)$ | 0.35 | 0.55 | 0.50 |

$$P'(H_{1A} \mid E) = \frac{0.35 \times 0.30}{0.35 \times 0.30 + 0.55 \times 0.25 + 0.50 \times 0.45} = \frac{0.105}{0.4675} \approx 0.225$$

$$P'(H_{1B} \mid E) = \frac{0.1375}{0.4675} \approx 0.294$$

$$P'(H_2 \mid E) = \frac{0.225}{0.4675} \approx 0.481$$

**Winner: $H_2$ (Climate). Neither predation mechanism wins. The winner has reversed.**

### What happened

Before decomposition, "invasive predator" had a composite likelihood of 0.70 that blended two mechanisms with very different predictions. Once separated, direct predation fits the spatial evidence *poorly* (0.35) while nesting competition fits it only *moderately* (0.55). Neither sub-mechanism matches the composite's apparent strength.

Meanwhile, $H_2$ (climate) kept its full prior of 0.45, while the predator prior was split 0.30/0.25. The prior ratio $P'(H_{1A})/P'(H_2)$ dropped from 1.22 to 0.67 — a halving — while the best sub-mechanism's likelihood advantage over climate ($0.55/0.50 = 1.1$) was nowhere near enough to compensate.

The ecologists didn't choose to penalise the predator hypothesis. They performed a routine scientific refinement — asking *how* the predator causes decline — and the answer changed *whether* the predator is the leading explanation at all.

---

## 7. The Philosophical Upshot

Theorem 1 shows that winner reversal is impossible under proportional redistribution (which preserves the prior ratio). Theorem 2 shows it is possible under *any* redistribution that changes the ratio. The gap between these two results is the problem:

1. **There is no unique Bayesian prescription for redistribution.** When a new hypothesis enters the space, Bayesian theory says you must assign it a positive prior, but does not say how. Different choices yield different winners.

2. **Subdivision naturally breaks proportionality.** When $H_1$ is split into $H_{1A}$ and $H_{1B}$, the prior mass of $H_1$ is divided while $H_2$ keeps its full share. This is not a strange or adversarial redistribution — it is the obvious consequence of refinement.

3. **The winner depends on a non-evidential choice.** The same agent, with the same evidence, the same likelihoods for the original hypotheses, and the same initial credences, can reach opposite conclusions depending on whether they subdivide a hypothesis or not.

4. **"Just use proportional redistribution" is not a solution.** Proportional redistribution preserves the prior ratio by construction, but:
   - It is not a standard Bayesian commitment.
   - It conflicts with subdivision (which is inherently non-proportional).
   - It has no deeper justification — why should a new hypothesis take probability from existing ones in proportion to their current values?

This connects to the catch-all hypothesis problem (Shimony 1970; Earman 1992): the catch-all absorbs all unconceived alternatives, and when a new hypothesis is "extracted" from it, the redistribution of the catch-all's mass is underdetermined. Winner reversal is the concrete, decision-relevant consequence of that underdetermination.

---

## 8. An Impossibility Theorem for Hypothesis Birth

The tension between ordering preservation and natural subdivision can be stated as a formal impossibility, analogous in structure to Arrow's impossibility theorem for social choice.

**Definition (Hypothesis-Birth Rule).** A *hypothesis-birth rule* $R$ is a function that, given a prior distribution $P$ over $\{H_1, \ldots, H_n\}$ and a new hypothesis $H_{n+1}$, produces a new prior distribution $P'$ over $\{H_1, \ldots, H_n, H_{n+1}\}$.

**Theorem 3 (Impossibility of Well-Behaved Hypothesis Birth).** *No hypothesis-birth rule can simultaneously satisfy the following three properties:*

**(a) Ordering Preservation.** *If $P(H_i \mid E) > P(H_j \mid E)$ before expansion, then $P'(H_i \mid E) > P'(H_j \mid E)$ after expansion, for all evidence $E$ and all pairs $i, j \leq n$.*

**(b) Naturality Under Subdivision.** *If $H_{n+1}$ arises from subdividing $H_k$ (i.e., $H_k$ is replaced by $H_k'$ and $H_{n+1}$ where $H_k = H_k' \cup H_{n+1}$), then $P'(H_k') + P'(H_{n+1}) = P(H_k)$ and $P'(H_j) = P(H_j)$ for all $j \neq k$.*

**(c) Non-Triviality.** *The new hypothesis receives positive prior: $P'(H_{n+1}) > 0$.*

**Proof.** Suppose $H_1$ is subdivided into $H_1'$ and $H_{n+1}$. By (b), $P'(H_1') + P'(H_{n+1}) = P(H_1)$ and $P'(H_2) = P(H_2)$. By (c), $P'(H_{n+1}) > 0$, so $P'(H_1') < P(H_1)$.

Therefore:

$$\frac{P'(H_1')}{P'(H_2)} = \frac{P(H_1) - P'(H_{n+1})}{P(H_2)} < \frac{P(H_1)}{P(H_2)}$$

By Theorem 1, ordering preservation requires the prior ratio to be preserved: $P'(H_1')/P'(H_2) = P(H_1)/P(H_2)$. But we have just shown $P'(H_1')/P'(H_2) < P(H_1)/P(H_2)$. Contradiction. **QED.** $\square$

**Remark.** Each axiom is individually reasonable:
- **(a)** says that learning about a new possibility shouldn't reverse your ranking of existing theories — a natural "stability" requirement.
- **(b)** says that subdivision is a refinement, not new information — the total prior mass for the subdivided hypothesis should be conserved, and unrelated hypotheses should be untouched.
- **(c)** says the new hypothesis is genuinely entertained.

Yet no rule satisfies all three. The Bayesian must choose which to abandon:
- Abandoning **(a)** means accepting that conceiving a new hypothesis can reverse your existing conclusions — the winner reversal problem.
- Abandoning **(b)** means treating subdivision as if it provides new evidence about unrelated hypotheses — epistemically bizarre.
- Abandoning **(c)** means refusing to entertain new possibilities — dogmatic.

This is a trilemma with no good exit, analogous to the way Arrow's theorem forces a choice between desirable properties of voting systems. The Bayesian framework, which works beautifully in a closed world with a fixed hypothesis space, has no principled way to handle the open-world operation of hypothesis birth.

### Connection to Social Choice Theory

The structural parallel to Arrow's Independence of Irrelevant Alternatives (IIA) is direct: adding a "candidate" ($H_3$) that does not win can change which of the existing "candidates" wins. In social choice, Arrow showed this is unavoidable for any voting rule satisfying certain axioms. Here, we show the analogous phenomenon is unavoidable for any hypothesis-birth rule satisfying ordering preservation, naturality, and non-triviality.

The key disanalogy is that Arrow's theorem concerns *aggregation* of multiple preference orderings, while Theorem 3 concerns *expansion* of a single probability space. The impossibility arises not from the difficulty of combining different perspectives, but from the under-determination of how to redistribute credence when the possibility space grows. The impossibility is upstream of Bayes' theorem — in the input (the prior), not the rule.
