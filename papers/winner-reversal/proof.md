# Hypothesis-Space Winner Reversal: Proof and Examples

## 1. Setup

A Bayesian agent holds a hypothesis space $\mathcal{H}$ with prior distribution $P$ and updates on evidence $E$ via Bayes' theorem.

**Definition (Winner).** Hypothesis $H_i$ *wins* given evidence $E$ if $P(H_i \mid E) > P(H_j \mid E)$ for all $j \neq i$. (We set aside the measure-zero case of exact ties.)

**Definition (Winner Reversal).** Suppose an agent with hypothesis space $\{H_1, H_2\}$ updates on $E$ and $H_1$ wins. A *winner reversal* occurs if expanding the space to $\{H_1, H_2, H_3\}$ (with some prior redistribution) causes $H_2$ to win — not $H_3$, but the original loser.

We ask: under what conditions is winner reversal possible?

**Thesis.** Bayesian epistemology claims that an agent's posterior beliefs are uniquely determined by her prior beliefs and the evidence. We show this claim is false when the hypothesis space is open to expansion. The posterior ranking of existing hypotheses depends on an additional input — how prior mass is redistributed when new hypotheses enter the space — that the Bayesian framework does not constrain. Different redistribution choices yield different winners for the same evidence, making the winning hypothesis an artefact of a non-evidential modelling decision rather than a consequence of the evidence.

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

for small $\varepsilon > 0$ and $\delta > 0$ (choosing $\varepsilon$ small enough that $P'(H_3) = 1 - \varepsilon - \varepsilon/R - \delta > 0$). Then:

$$\frac{P'(H_1 \mid E)}{P'(H_2 \mid E)} = R \cdot \frac{\varepsilon}{\varepsilon/R + \delta} = \frac{R\varepsilon}{\varepsilon/R + \delta} = \frac{R^2 \varepsilon}{\varepsilon + R\delta}$$

As $\delta \to 0^+$ this approaches $R^2$. If $R > 1$ (the likelihood ratio itself favours $H_1$), then $R^2 > 1$ and there is no flip at this limit. If $R < 1$ (so $H_1$ wins only because of its prior advantage), then $R^2 < 1$ and the reversal already holds without any $\delta$. In either case, for $\delta$ large enough:

$$\frac{R^2 \varepsilon}{\varepsilon + R\delta} < 1 \quad \iff \quad \delta > \frac{(R^2 - 1)\varepsilon}{R}$$

(When $R < 1$, the right-hand side is negative, so any positive $\delta$ suffices.) Choosing such $\delta$ gives $P'(H_2 \mid E) > P'(H_1 \mid E)$. Since $P(E \mid H_3) = 0$, we have $P'(H_3 \mid E) = 0$, so $H_3$ does not win. **QED.** $\square$

---

## 4. Example 1: Ecological Mechanism Decomposition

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

### The consistency question

The sub-likelihoods here are inconsistent with the original composite. The weighted average is approximately $(0.35 \times 0.30 + 0.55 \times 0.25) / 0.55 \approx 0.44$, not the stated $0.70$. A Bayesian may object that the "reversal" is partly an artefact of changing the evidence, not just the structure. We address this objection with two cases.

**Consistent decomposition:** With sub-likelihoods that average to 0.70 — specifically $P(E \mid H_{1A}) = 0.60$ and $P(E \mid H_{1B}) = 0.82$ (weighted average: $0.60 \times \frac{30}{55} + 0.82 \times \frac{25}{55} = 0.70$) — the composite predator posterior is guaranteed to equal the original $0.631$. No reversal at the composite level.

But at the individual level, **both** sub-mechanisms lose to climate:

$$P'(H_{1A} \mid E) = \frac{0.60 \times 0.30}{0.610} = 0.295, \quad P'(H_{1B} \mid E) = \frac{0.82 \times 0.25}{0.610} = 0.336, \quad P'(H_2 \mid E) = \frac{0.50 \times 0.45}{0.610} = 0.369$$

Climate wins over every individual predator mechanism ($0.369 > 0.336 > 0.295$), even though the likelihoods are fully consistent with the original composite and the "Invasive Predator" composite posterior ($0.295 + 0.336 = 0.631$) is unchanged. In conservation policy — where funding decisions target specific mechanisms, not abstract composites — this individual-level reversal is decision-relevant.

**Refinement view (inconsistent decomposition):** The original 0.70 was an overconfident estimate blending a mechanism that fits the data poorly (direct predation, 0.35) with one that fits moderately (competition, 0.55). The decomposition reveals the composite was inflated by ignorance. Under this view the reversal is genuine.

### What happened

The prior ratio $P'(H_{1A})/P'(H_2)$ dropped from $0.55/0.45 = 1.22$ to $0.30/0.45 = 0.67$ — a decrease by a factor of about $1.8$ — while the best sub-mechanism's likelihood advantage over climate ($0.55/0.50 = 1.1$) was nowhere near enough to compensate.

The ecologists didn't choose to penalise the predator hypothesis. They performed a routine scientific refinement — asking *how* the predator causes decline — and the answer changed *whether* the predator is the leading explanation at all.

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

However, the *individual* sub-hypothesis $H_{1A}$ can still lose to $H_2$ even under consistent decomposition. Concretely: with $P(E \mid H_{1A}) = 0.85$ and $P(E \mid H_{1B}) = 0.75$ (averaging to $0.80$):

$$P'(H_{1A} \mid E) = \frac{0.85 \times 0.20}{0.85 \times 0.20 + 0.75 \times 0.20 + 0.30 \times 0.60} = \frac{0.170}{0.500} = 0.340$$

$$P'(H_{1B} \mid E) = \frac{0.150}{0.500} = 0.300, \quad P'(H_2 \mid E) = \frac{0.180}{0.500} = 0.360$$

**Healthy wins at the individual level** ($0.360 > 0.340 > 0.300$), even though the composite Disease posterior is exactly $0.340 + 0.300 = 0.640$ — unchanged from the original. The likelihoods are fully consistent, the composite is preserved, and yet no individual disease variant beats Healthy.

For decisions that distinguish between variants (e.g., which treatment to prescribe), the individual comparison is what matters. A doctor who must choose between "treat for Variant A," "treat for Variant B," or "no treatment" faces a situation where the best specific disease explanation loses to Healthy — even though "Disease" in the abstract still leads. This is a granularity-dependence problem: the answer depends on the level of description, and the Bayesian framework provides no guidance on which level is appropriate. A Bayesian might respond: "when the composite leads, run further tests to discriminate variants before choosing a treatment." But the decision to run further tests is itself informed by the current posteriors — and those posteriors are granularity-dependent. The problem is not resolved, only deferred.

**Case B: Refinement supersedes the old composite.** The more realistic case is that the original $P(E \mid H_1) = 0.80$ was an *estimate made under ignorance* of the disease's internal structure. Once the doctor learns there are two variants — one that causes exactly these symptoms, one that causes different symptoms — the fine-grained likelihoods ($0.85$ and $0.15$) are the more accurate assessments. The old composite $0.80$ was a blurred average that reflected the doctor's ignorance, not a fact that should constrain future reasoning. Demanding that the sub-likelihoods average to the old composite gets the epistemology backwards: it would require calibrating new, better-informed estimates to match an old, less-informed one.

Under Case B, the reversal is genuine. The refinement reveals that "Disease" was never a single hypothesis with likelihood $0.80$ — it was a mixture of two very different situations, and the composite likelihood was an artefact of coarse-grained thinking. Once decomposed, the disease prior is split while the healthy prior remains intact, and the better-informed likelihoods no longer support the disease hypothesis as strongly.

A Bayesian may respond: if the disease likelihood was an overestimate due to ignorance, why not suspect the same of $H_2$'s likelihood? Perhaps "Healthy" also conceals variants with different likelihoods. This is a fair point, but it strengthens the critique rather than weakening it: if *all* composite likelihoods are suspect, then *all* Bayesian conclusions drawn from coarse-grained hypothesis spaces are provisional — and refinement of *any* hypothesis can overturn them. The Bayesian cannot know in advance which refinements will be benign and which will reverse the winner.

### What happened

Subdivision split the disease prior in half but kept the healthy prior intact. The prior ratio changed from $P(H_1)/P(H_2) = 0.667$ to $P'(H_{1A})/P'(H_2) = 0.333$ — halved. The likelihood advantage of $H_{1A}$ over $H_2$ ($0.85/0.30 \approx 2.83$) was not large enough to compensate for this prior shift.

The deeper lesson: this redistribution is not arbitrary. It follows directly from the structure of the subdivision. The doctor didn't choose to penalise the disease hypothesis — they simply refined their understanding of it. And under the refinement view (Case B), the updated likelihoods correctly reflect that the original composite was an overestimate of the disease's evidential fit.

---

## 6. Example 3: New Hypothesis with Asymmetric Redistribution

This example strips away the complexity of subdivision to show the reversal mechanism in its purest form: a genuinely new hypothesis enters the space, and the redistribution of prior mass determines the winner.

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

The prior ratio flipped from $P(H_1)/P(H_2) = 1.5$ to $P'(H_1)/P'(H_2) = 0.5$. The likelihood ratio $P(E \mid H_1) / P(E \mid H_2) = 5/3 \approx 1.67$ was not strong enough to overcome this change.

The evidence did not change. The likelihoods did not change. Only the *decision about how to allocate prior mass to a new hypothesis* changed the winner. This is winner reversal in its purest form: two agents who agree on all likelihoods and on the original priors for $H_1$ and $H_2$, but disagree on how to fund $H_3$, reach opposite conclusions from the same evidence.

---

## 7. The Philosophical Upshot

Theorem 1 shows that winner reversal is impossible under proportional redistribution (which preserves the prior ratio). Theorem 2 shows it is possible under *any* redistribution that changes the ratio. The gap between these two results is the problem:

1. **There is no unique Bayesian prescription for redistribution.** When a new hypothesis enters the space, Bayesian theory says you must assign it a positive prior, but does not say how. Different choices yield different winners.

2. **Subdivision naturally breaks proportionality.** When $H_1$ is split into $H_{1A}$ and $H_{1B}$, the prior mass of $H_1$ is divided while $H_2$ keeps its full share. This is not a strange or adversarial redistribution — it is the obvious consequence of refinement.

3. **The winner depends on a non-evidential choice.** In the new-hypothesis case (Example 1), the same agent, with the same evidence, the same likelihoods, and the same initial credences about $H_1$ and $H_2$, reaches opposite conclusions depending on how prior mass is redistributed to $H_3$. In the subdivision cases (Examples 2 and 3), the agent's likelihoods change as refinement reveals the internal structure of a composite hypothesis — but the prior split is still a non-evidential modelling choice that determines the winner.

4. **"Just use proportional redistribution" is not a solution.** Proportional redistribution preserves the prior ratio by construction, but:
   - It is not a standard Bayesian commitment.
   - It conflicts with subdivision (which is inherently non-proportional).
   - It has no deeper justification — why should a new hypothesis take probability from existing ones in proportion to their current values?

This connects to the catch-all hypothesis problem (Shimony 1970; Earman 1992): the catch-all absorbs all unconceived alternatives, and when a new hypothesis is "extracted" from it, the redistribution of the catch-all's mass is underdetermined. Winner reversal is the concrete, decision-relevant consequence of that underdetermination.

5. **Consistent decomposition does not escape the problem.** Even when the sub-likelihoods are constrained to average to the original composite — neutralising the objection that the decomposition "changed the evidence" — individual sub-hypotheses can still lose to the competing hypothesis (as demonstrated in the consistent-decomposition examples in Sections 4 and 5). The composite wins, but no specific mechanism within it does. A Bayesian who insists on aggregating back to the composite is refusing to reason at the level of description that matters for decisions.

---

## 8. Preempting Bayesian Objections

Beyond the rebuttals addressed in the examples above, three important Bayesian responses deserve explicit treatment.

### 8.1 The Dutch Book Argument

**Objection:** A Bayesian might argue that any prior redistribution inconsistent with the agent's genuine beliefs exposes her to a Dutch book — a set of bets that guarantees loss. If her genuine comparative assessment is $P(H_1)/P(H_2) = 1.5$, then setting it to $0.5$ to "fund" $H_3$ is irrational by the agent's own lights. Winner reversal only occurs when the agent irrationally changes her comparative assessment.

**Response:** The Dutch book argument (de Finetti 1937) assumes a *fixed* algebra of events. It establishes that, given a fixed set of propositions, the agent's credences must satisfy the probability axioms on pain of sure loss. But it says nothing about what happens when the algebra *changes* — i.e., when new propositions (hypotheses) are added. The very question at issue — how to set priors over an expanded hypothesis space — is one the Dutch book framework does not address. De Finetti's coherence theorem tells the agent that her new priors must sum to 1 and be non-negative; it does not tell her how to distribute mass among the hypotheses.

Moreover, the Dutch book argument presupposes that the agent *has* genuine beliefs about the expanded space. But in the case of a genuinely new hypothesis — one the agent has never considered — there is no pre-existing credence to be coherent with. The agent must form new beliefs from scratch, and the Dutch book framework provides no constraint on how this is done. Winner reversal exploits exactly this gap: the step from a closed-world prior to an open-world prior is unconstrained by coherence.

### 8.2 The Likelihoodist Comparison

**Objection:** Every framework for theory choice faces framing effects. The sensitivity of the winner to the hypothesis space is not unique to Bayesianism.

**Response:** This is false for at least one prominent alternative. In a likelihoodist framework (Royall 1997; Sober 2008), the evidence for $H_1$ over $H_2$ is measured by the likelihood ratio $P(E \mid H_1) / P(E \mid H_2)$. This ratio is a property of the two hypotheses and the evidence alone — it does not depend on the hypothesis space, the priors, or the existence of any other hypothesis. Adding $H_3$ cannot change the likelihood ratio between $H_1$ and $H_2$.

In the Bayesian framework, by contrast, the posterior ratio $P(H_1 \mid E) / P(H_2 \mid E)$ depends on the prior ratio, which depends on how mass is distributed across the full hypothesis space. Winner reversal is a *specifically Bayesian* pathology, not a generic framing effect. It arises because Bayesianism requires priors that sum to 1 over the full space, creating a coupling between the assessment of $H_1$ vs $H_2$ and the treatment of $H_3$.

A Bayesian may counter that likelihoodism cannot support decisions — it says which hypothesis the evidence *favours*, but not which to *believe* or *act on*. This is fair, but it concedes the point: the Bayesian posterior, which is supposed to provide precisely this decision-relevant output, is sensitive to hypothesis-space choices in a way that the evidential input (the likelihood ratio) is not. The winner reversal is introduced by the Bayesian machinery, not by the evidence.

### 8.3 "Revision, Not Paradox"

**Objection:** In the subdivision examples (especially ecology), the reversal reflects a *correct* epistemic revision. The original composite likelihood of 0.70 was an overconfident estimate that blended a bad mechanism with a mediocre one. The subdivision revealed this error. The reversal is Bayesian reasoning working as designed — learning that a hypothesis was weaker than previously thought.

**Response:** This objection is strongest in the inconsistent-decomposition case (Case B), where the sub-likelihoods genuinely supersede the old composite. In this framing, the reversal is desirable: the agent has learned something and updated accordingly.

But the objection fails for the consistent-decomposition case (Case A). When the sub-likelihoods are constrained to average to the original composite — so the total evidential weight of the disease/predator hypothesis is *unchanged* — the reversal at the individual level cannot be explained as "learning the hypothesis was weaker." The evidence is the same, the total weight is the same, and yet the winner at the decision-relevant level has changed. What changed is only the *internal structure* of one hypothesis, which should be irrelevant to the comparison with an unrelated alternative.

The consistent-decomposition examples in Sections 4 and 5 are the crucial response to this objection: they show winner reversal that *cannot* be explained away as epistemic improvement, because no likelihood has been revised.

### 8.4 The Hierarchical Bayesian Defense

**Objection:** A hierarchical Bayesian can absorb subdivision as internal structure within a hypothesis. Model the situation with a top-level parameter $\theta \in \{\text{Disease}, \text{Healthy}\}$ and, conditional on Disease, a lower-level parameter $\phi \in \{A, B\}$ selecting the variant. The top-level posterior $P(\theta = \text{Disease} \mid E)$ is computed by marginalizing over $\phi$, recovering the original composite posterior. The ranking of Disease vs. Healthy is immune to how the sub-hypotheses are structured.

**Response:** This objection is correct about the mathematics but misses the point in three ways.

First, hierarchical modeling *is* the aggregation strategy — it does not resolve the granularity-dependence problem but merely embeds it in standard Bayesian machinery. The consistent-decomposition examples in Sections 4 and 5 already concede that re-aggregating preserves the original ranking. The problem is that the composite level is not always the decision-relevant level. A doctor choosing between "treat for Variant A," "treat for Variant B," and "no treatment" cannot act on the marginal $P(\theta = \text{Disease} \mid E)$; she needs the sub-hypothesis posteriors, where the reversal persists.

Second, the hierarchical model must itself specify a prior over the lower-level parameter: $P(\phi = A \mid \theta = \text{Disease})$. This is precisely the underdetermined redistribution problem, relocated one level down. Different choices of this conditional prior yield different sub-hypothesis posteriors and different treatment decisions. The hierarchy does not eliminate the non-evidential degree of freedom — it renames it.

Third, deciding *what counts* as the top level is itself a modelling choice. A different analyst might place Variant A and Variant B at the top level alongside Healthy, treating them as three competing explanations rather than two-with-internal-structure. Both analysts are hierarchical Bayesians in good standing; they simply chose different hierarchies, and their winners can differ.

### 8.5 "The Agent Has Simply Changed Her Mind"

**Objection:** Winner reversal requires altering the prior ratio $P(H_1)/P(H_2)$. But a different prior ratio just *is* a different epistemic state: the agent has revised her view of the relative plausibility of $H_1$ versus $H_2$. Different epistemic states yielding different posteriors is not a paradox — it is Bayesianism working as intended.

This is perhaps the most natural first response, and it is partly right. But the two cases must be distinguished.

**New-hypothesis case (Example 3).** Grant that introducing $H_3$ changes the agent's state. The critique's point is not that the prior ratio changes, but that the *direction* of change is unconstrained by anything in the evidence or the original assessment of $H_1$ versus $H_2$. Two agents who agree on all likelihoods, agree on $P(H_1)/P(H_2)$, and even agree that $H_3$ deserves consideration can reach *opposite* winners depending solely on how they distribute prior mass to $H_3$. The evidence does not adjudicate between them. The winner is determined by a modelling choice orthogonal to the data — precisely the prior-dependence the paper diagnoses.

**Subdivision case (Examples 1 and 2).** Here the defence does not apply at all. The agent has *not* changed her mind about $H_1$ versus $H_2$. She still assigns Disease prior 0.40 and Healthy prior 0.60 — her relative assessment is unchanged. She has merely refined Disease into clinical variants, a purely representational act. Yet the individual-level winner reverses. No belief revision has occurred; the reversal is an artefact of the partition, not of any new conviction.

---

## 9. A Converse to Theorem 1

Theorem 1 shows that preserving the prior ratio is *sufficient* to prevent winner reversal. The converse — that preserving the prior ratio is *necessary* — is also true:

**Theorem 1' (Converse).** *If $P'(H_1)/P'(H_2) \neq P(H_1)/P(H_2)$, then there exists evidence $E$ such that the posterior ordering of $H_1$ and $H_2$ is reversed.*

**Proof.** Suppose $P'(H_1)/P'(H_2) < P(H_1)/P(H_2)$ (the case $>$ is symmetric). Let $r = P(H_1)/P(H_2)$ and $r' = P'(H_1)/P'(H_2)$, so $r' < r$. Choose evidence $E$ with likelihood ratio $L = P(E \mid H_1)/P(E \mid H_2)$ satisfying $1/r < L < 1/r'$. Then $Lr > 1$ (so $H_1$ wins in the original space) but $Lr' < 1$ (so $H_2$ wins in the expanded space). Such an $L$ exists because $1/r < 1/r'$. **QED.** $\square$

Together, Theorems 1 and 1' establish: **the prior ratio is preserved if and only if the posterior ordering is preserved for all possible evidence.**

---

## 10. An Impossibility Theorem for Hypothesis Birth

The tension between ordering preservation and natural subdivision can be stated as a formal impossibility, analogous in structure to Arrow's impossibility theorem for social choice.

**Definition (Hypothesis-Birth Rule).** A *hypothesis-birth rule* $R$ is a function that, given a prior distribution $P$ over $\{H_1, \ldots, H_n\}$ and a new hypothesis $H_{n+1}$, produces a new prior distribution $P'$ over the expanded space.

We consider two operations: *addition* (a genuinely new hypothesis enters, with $H_1, \ldots, H_n$ unchanged) and *subdivision* (an existing hypothesis $H_k$ is split into $H_k'$ and $H_{n+1}$, with $H_k = H_k' \cup H_{n+1}$).

**Theorem 3 (Impossibility of Well-Behaved Hypothesis Birth).** *No hypothesis-birth rule can simultaneously satisfy the following three properties:*

**(a) Ordering Preservation Under Addition.** *When a genuinely new hypothesis $H_{n+1}$ is added (not a subdivision), the posterior ordering of $H_1, \ldots, H_n$ is preserved for all evidence $E$: if $P(H_i \mid E) > P(H_j \mid E)$ before, then $P'(H_i \mid E) > P'(H_j \mid E)$ after.*

**(b) Naturality Under Subdivision.** *If $H_{n+1}$ arises from subdividing $H_k$, then $P'(H_k') + P'(H_{n+1}) = P(H_k)$ and $P'(H_j) = P(H_j)$ for all $j \neq k$.*

**(c) Non-Triviality.** *The new hypothesis receives positive prior: $P'(H_{n+1}) > 0$.*

**Proof.** By Theorems 1 and 1', axiom (a) is equivalent to requiring proportional redistribution: when a new hypothesis is added, $P'(H_i)/P'(H_j) = P(H_i)/P(H_j)$ for all $i, j \leq n$. This means prior mass is taken from existing hypotheses in proportion to their current values.

Now consider subdivision of $H_k$ in a space with at least three hypotheses $\{H_1, H_2, H_k\}$ where $H_k$ is subdivided. By axiom (b), $P'(H_1) = P(H_1)$ and $P'(H_2) = P(H_2)$ — unrelated hypotheses are untouched. But this is *non-proportional* redistribution: all of $H_{n+1}$'s prior mass comes from $H_k$, while $H_1$ and $H_2$ contribute nothing. For the $H_1$-vs-$H_k'$ comparison:

$$\frac{P'(H_k')}{P'(H_1)} = \frac{P(H_k) - P'(H_{n+1})}{P(H_1)} < \frac{P(H_k)}{P(H_1)}$$

By Theorem 1', this change in the prior ratio means there exists evidence $E$ for which the ordering between $H_k'$ and $H_1$ reverses. (Since axiom (a) requires preservation *for all* evidence, a single such $E$ suffices to show that axiom (a) is violated if it were applied to subdivision.)

Now the key tension. A Bayesian might respond: "Axiom (a) governs additions, axiom (b) governs subdivisions. These are different operations, so I can accept both without conflict — proportional redistribution for additions, natural redistribution for subdivisions."

But this escape requires a *sharp, principled distinction* between "addition" and "subdivision" — and no such distinction exists in general. When a biologist discovers that what was classified as one species is actually two, is the second species a "genuinely new hypothesis" or a "subdivision of the old species hypothesis"? When a physicist proposes that dark matter consists of two particle types rather than one, is each type "new" or a "subdivision"? In practice, many hypothesis-birth events are simultaneously describable as additions and subdivisions.

If the agent classifies the event as an addition, axiom (a) requires proportional redistribution. If the agent classifies it as a subdivision, axiom (b) requires non-proportional redistribution. Different classifications produce different prior distributions, and by Theorem 1', different classifications can produce different winners. The *classification itself* — addition or subdivision — is a non-evidential choice that determines the outcome.

More precisely: consider two Bayesian agents who agree on all priors, likelihoods, and evidence, but disagree on whether $H_{n+1}$ is a "new hypothesis" or a "subdivision of $H_k$." By axioms (a) and (b) respectively, they will assign different priors and can reach opposite conclusions about which existing hypothesis wins. The same framework that demands they agree on the update rule (Bayes' theorem) provides no guidance on this prior classification. **QED.** $\square$

**Remark on the quantifier in axiom (a).** Axiom (a) requires ordering preservation *for all evidence $E$*, which is what makes Theorem 1' applicable (a single counterexample $E$ suffices to violate the "for all" quantifier). A Bayesian might prefer a weaker axiom requiring preservation only for the *actually observed* evidence. Under this weaker version, Theorem 3 does not hold — there may exist non-proportional redistribution rules that preserve ordering for particular evidence. We adopt the "for all" version because a hypothesis-birth rule must be specified *before* seeing the evidence; a rule that preserves ordering for some evidence but not others is not a general principle but an ad hoc adjustment.

**Remark.** Each axiom is individually reasonable:
- **(a)** says that adding a genuinely new hypothesis shouldn't reverse your ranking of existing, unchanged theories — a natural stability requirement.
- **(b)** says that subdivision is a refinement, not new information — the total prior mass for the subdivided hypothesis should be conserved, and unrelated hypotheses should be untouched.
- **(c)** says the new hypothesis is genuinely entertained.

The result is not a strict logical impossibility (since the axioms have non-overlapping domains), but rather a **classification dilemma**: the axioms are jointly satisfiable only if every hypothesis-birth event can be unambiguously classified as "addition" or "subdivision," and different classifications yield different winners. The Bayesian framework provides no guidance on this classification, adding yet another non-evidential, framework-external choice on which the winner depends.

This dilemma is analogous to the way Arrow's theorem forces a choice between desirable properties of voting systems. The Bayesian framework, which works beautifully in a closed world with a fixed hypothesis space, has no principled way to handle the open-world operation of hypothesis birth.

### Connection to Social Choice Theory

The structural parallel to Arrow's Independence of Irrelevant Alternatives (IIA) is direct: adding a "candidate" ($H_3$) that does not win can change which of the existing "candidates" wins. In social choice, Arrow showed this is unavoidable for any voting rule satisfying certain axioms. Here, we show the analogous phenomenon is unavoidable for any hypothesis-birth rule satisfying ordering preservation, naturality, and non-triviality.

The key disanalogy is that Arrow's theorem concerns *aggregation* of multiple preference orderings, while Theorem 3 concerns *expansion* of a single probability space. The impossibility arises not from the difficulty of combining different perspectives, but from the under-determination of how to redistribute credence when the possibility space grows. The impossibility is upstream of Bayes' theorem — in the input (the prior), not the rule.

---

## References

- de Finetti, Bruno (1937). "La prévision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincaré* 7: 1–68. English translation: "Foresight: Its Logical Laws, Its Subjective Sources," in H. E. Kyburg Jr. and H. E. Smokler (eds.), *Studies in Subjective Probability*, Wiley, 1964, pp. 93–158. [DOI (reprint): 10.1007/978-1-4612-0919-5_10](https://doi.org/10.1007/978-1-4612-0919-5_10)

- Earman, John (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press. ISBN: 0-262-05046-3. Ch. 1 (the catch-all problem), Ch. 3 (prior probabilities).

- Royall, Richard (1997). *Statistical Evidence: A Likelihood Paradigm*. Chapman & Hall. [DOI: 10.1201/9780203738665](https://doi.org/10.1201/9780203738665)

- Shimony, Abner (1970). "Scientific Inference." In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories*, pp. 79–172. University of Pittsburgh Press. [DOI: 10.2307/jj.12570393.7](https://doi.org/10.2307/jj.12570393.7)

- Sober, Elliott (2008). *Evidence and Evolution: The Logic Behind the Science*. Cambridge University Press. [DOI: 10.1017/CBO9780511806285](https://doi.org/10.1017/CBO9780511806285)
