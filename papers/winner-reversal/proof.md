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

A doctor is evaluating a patient with mild symptoms:

| | $H_1$ (Disease) | $H_2$ (Healthy) |
|---|---|---|
| Prior | 0.30 | 0.70 |
| $P(\text{symptoms} \mid H_i)$ | 0.80 | 0.40 |

### Case 1: Two Hypotheses

$$P(H_1 \mid E) = \frac{0.80 \times 0.30}{0.80 \times 0.30 + 0.40 \times 0.70} = \frac{0.24}{0.52} \approx 0.462$$

$$P(H_2 \mid E) = \frac{0.28}{0.52} \approx 0.538$$

$H_2$ (healthy) has a slight edge, but $H_1$ (disease) is close. The likelihood ratio favours disease (2.0), but the prior favours healthy (2.33), and the prior wins slightly.

Actually, let's adjust to make $H_1$ win initially:

| | $H_1$ (Disease) | $H_2$ (Healthy) |
|---|---|---|
| Prior | 0.40 | 0.60 |
| $P(\text{symptoms} \mid H_i)$ | 0.80 | 0.30 |

$$P(H_1 \mid E) = \frac{0.80 \times 0.40}{0.80 \times 0.40 + 0.30 \times 0.60} = \frac{0.32}{0.50} = 0.640$$

$$P(H_2 \mid E) = \frac{0.18}{0.50} = 0.360$$

**Winner: $H_1$ (Disease), posterior ratio ≈ 1.78.**

### Case 2: Subdivide the Disease Hypothesis

A specialist notes there are two variants of the disease: Variant A (which causes these symptoms) and Variant B (which causes different symptoms). The doctor splits $H_1$:

| | $H_{1A}$ (Variant A) | $H_{1B}$ (Variant B) | $H_2$ (Healthy) |
|---|---|---|---|
| Prior | 0.20 | 0.20 | 0.60 |
| $P(\text{symptoms} \mid H_i)$ | 0.90 | 0.15 | 0.30 |

Note: $H_1$'s original prior of 0.40 is split equally between the two variants. The original $P(E \mid H_1) = 0.80$ was an average over both variants; now separated, Variant A has higher likelihood (0.90) while Variant B has much lower (0.15, since these aren't its symptoms). $H_2$ is unchanged.

$$P'(H_{1A} \mid E) = \frac{0.90 \times 0.20}{0.90 \times 0.20 + 0.15 \times 0.20 + 0.30 \times 0.60} = \frac{0.18}{0.39} \approx 0.462$$

$$P'(H_{1B} \mid E) = \frac{0.03}{0.39} \approx 0.077$$

$$P'(H_2 \mid E) = \frac{0.18}{0.39} \approx 0.462$$

The disease hypothesis is now *tied* with healthy — and that's with Variant A getting a *higher* likelihood than the original composite disease hypothesis. If we're slightly less generous to Variant A (say, $P(E \mid H_{1A}) = 0.85$):

$$P'(H_{1A} \mid E) = \frac{0.17}{0.38} \approx 0.447, \quad P'(H_2 \mid E) = \frac{0.18}{0.38} \approx 0.474$$

**Winner: $H_2$ (Healthy). $H_{1B}$ loses badly. The winner has reversed.**

### What happened

Subdivision split the disease prior in half but kept the healthy prior intact. The prior ratio changed from $P(H_1)/P(H_2) = 0.667$ to $P'(H_{1A})/P'(H_2) = 0.333$ — halved. The likelihood advantage of $H_{1A}$ over $H_2$ was not doubled (it went from 2.67 to ~2.83), so the prior shift dominated.

The crucial point: this redistribution is not arbitrary. It follows directly from the structure of the subdivision. The doctor didn't choose to penalise the disease hypothesis — they simply refined their understanding of it.

---

## 6. The Philosophical Upshot

Theorem 1 shows that winner reversal is impossible under proportional redistribution (which preserves the prior ratio). Theorem 2 shows it is possible under *any* redistribution that changes the ratio. The gap between these two results is the problem:

1. **There is no unique Bayesian prescription for redistribution.** When a new hypothesis enters the space, Bayesian theory says you must assign it a positive prior, but does not say how. Different choices yield different winners.

2. **Subdivision naturally breaks proportionality.** When $H_1$ is split into $H_{1A}$ and $H_{1B}$, the prior mass of $H_1$ is divided while $H_2$ keeps its full share. This is not a strange or adversarial redistribution — it is the obvious consequence of refinement.

3. **The winner depends on a non-evidential choice.** The same agent, with the same evidence, the same likelihoods for the original hypotheses, and the same initial credences, can reach opposite conclusions depending on whether they subdivide a hypothesis or not.

4. **"Just use proportional redistribution" is not a solution.** Proportional redistribution preserves the prior ratio by construction, but:
   - It is not a standard Bayesian commitment.
   - It conflicts with subdivision (which is inherently non-proportional).
   - It has no deeper justification — why should a new hypothesis take probability from existing ones in proportion to their current values?

This connects to the catch-all hypothesis problem (Shimony 1970; Earman 1992): the catch-all absorbs all unconceived alternatives, and when a new hypothesis is "extracted" from it, the redistribution of the catch-all's mass is underdetermined. Winner reversal is the concrete, decision-relevant consequence of that underdetermination.
