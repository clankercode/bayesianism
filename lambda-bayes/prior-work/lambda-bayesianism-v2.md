# λ-Bayesianism: Partial-Order Credences for Open Hypothesis Spaces

## Revision notes

This is v2, incorporating a critical self-review. Major changes from v1:

- **New Theorem (§3):** The k free parameters from k evidence steps collapse to a SINGLE effective parameter Λ = ∏λₜ. The dimensionality growth problem was illusory. This is arguably the strongest technical result.
- **Fixed:** The range of λ. λ = 0 is incoherent and Theorem 3 (catch-all never dominates) depended on it. With corrected range, the theorem changes.
- **Fixed:** Overstated claims about regularity and old evidence.
- **New (§6):** Structured catch-alls — allowing multiple catch-all components with different λ ranges.
- **New (§7):** Decision-theoretic integration — Γ-maximin and robust expected utility.
- **New (§8):** The independence assumption and when it fails.
- **New (§10):** Full scorecard comparing λ-Bayesianism against classical Bayesianism across all known problem areas.
- **Honest assessment of the strongest classical Bayesian objection.**

---

## 0. Motivation

Standard Bayesianism requires computing:

$$P(H_i|E) = \frac{P(E|H_i) \cdot P(H_i)}{\sum_j P(E|H_j) \cdot P(H_j) + P(E|H_c) \cdot P(H_c)}$$

where Hc is the catch-all hypothesis (the disjunction of all unconceived alternatives). The term P(E|Hc) — the catch-all likelihood — is indeterminate: it refers to the averaged prediction of all unconceived theories, weighted by an unknown internal distribution.

Standard Bayesianism treats this as a missing *value*. We propose it is a missing *type*: the catch-all likelihood is not an unknown real number but a fundamentally different kind of mathematical object — a free parameter that induces a partial order over hypotheses rather than a total order.

**What this document is:** A formal framework that extends Bayesian epistemology to handle open hypothesis spaces, where the set of conceived hypotheses is acknowledged to be incomplete.

**What this document is not:** A replacement for Bayesianism. The framework reduces to standard Bayesianism when the catch-all is absent or negligible.

---

## 1. The λ-Calculus: Parameterized Posteriors

### Setup

A **credence state** is a tuple (p₁, ..., pₙ, u) where:

- pᵢ = P(Hᵢ) ≥ 0 for each conceived hypothesis Hᵢ
- u = P(Hc) ≥ 0 for the catch-all
- Σᵢ pᵢ + u = 1

For conceived hypotheses, the likelihoods ℓᵢ = P(E|Hᵢ) are known reals in [0,1]. For the catch-all, we introduce a **free parameter** λ = P(E|Hc).

### The range of λ

**v1 used λ ∈ [0,1]. This was wrong.**

λ = 0 means P(E|Hc) = 0: every unconceived theory assigns zero probability to the observed evidence. Since the catch-all contains infinitely many theories — including arbitrarily many that will predict any given E — this is incoherent. Some unconceived theory will predict E.

λ = 1 means P(E|Hc) = 1: the catch-all predicts E with certainty. For binary evidence, this means the weighted average prediction across ALL unconceived theories is 1 — i.e., no unconceived theory predicts ¬E. This is also implausible.

**Corrected range:** λ ∈ (0, 1). We leave the range open at both endpoints. For practical computation, we use λ ∈ [ε, 1−ε] for small ε, acknowledging that ε itself is undetermined.

For most of what follows, the exact bounds don't matter — we care about which conclusions hold for ALL λ in the range vs. only SOME λ. We'll use the notation λ ∈ I where I ⊂ (0,1) is a (possibly improper) interval representing our constraints on the catch-all.

When I = (0,1), we're maximally ignorant about the catch-all. Narrower I represents structural knowledge about what kinds of theories the catch-all might contain.

### Update rule

Given evidence E, define the **conceived evidence mass**:

$$D = \sum_j \ell_j \cdot p_j$$

This is a known real number. The posteriors are functions of λ:

$$p_i'(\lambda) = \frac{\ell_i \cdot p_i}{D + \lambda u}$$

$$u'(\lambda) = \frac{\lambda u}{D + \lambda u}$$

These are well-defined for all λ ∈ (0,1) since D + λu > 0.

### Interval posteriors

$$P(H_i|E) \in \left[\frac{\ell_i p_i}{D + \lambda^+ u},\;\frac{\ell_i p_i}{D + \lambda^- u}\right]$$

where λ⁻ and λ⁺ are the infimum and supremum of I. With I = (0,1), the interval is approximately (ℓᵢpᵢ/(D+u), ℓᵢpᵢ/D). The width of this interval — ℓᵢpᵢu·(1/(D(D+u))) — is directly proportional to the catch-all mass u. As u → 0 (catch-all negligible), intervals collapse to points and we recover standard Bayesianism.

---

## 2. The Partial Order: Robust Ranking vs. Confusion

### Definition

Given evidence E and credence state (p₁, ..., pₙ, u), define:

- Hᵢ ≻_E Hⱼ ("robustly dominates") iff pᵢ'(λ) > pⱼ'(λ) for all λ ∈ I
- Hᵢ ∼_E Hⱼ ("tied") iff pᵢ'(λ) = pⱼ'(λ) for all λ ∈ I
- Hᵢ ‖ Hⱼ ("confused with") iff neither robustly dominates and they're not tied

### Theorem 1: Conceived hypotheses are never confused with each other

For any two conceived hypotheses Hᵢ, Hⱼ with nonzero priors and likelihoods:

$$\frac{p_i'(\lambda)}{p_j'(\lambda)} = \frac{\ell_i p_i}{\ell_j p_j}$$

The denominators (D + λu) cancel. The ratio is constant in λ. Therefore one always dominates the other (or they're tied), regardless of the catch-all's likelihood.

This is the framework's cleanest result: **the catch-all's indeterminacy never infects the relative ordering of conceived hypotheses.** All the "confusion" (in the CGT sense of incomparability) is between conceived hypotheses and the catch-all.

**Note on what this means and doesn't mean:** This does NOT mean the catch-all is irrelevant to comparing conceived hypotheses. The *absolute* posterior of each conceived hypothesis depends on λ — it determines how much probability mass goes to the catch-all vs. the conceived hypotheses collectively. What Theorem 1 says is that the *relative ranking* among conceived hypotheses is λ-independent. If H₁ beats H₂, it beats H₂ regardless of what the catch-all does.

### Theorem 2 (Revised): The confusion zone between conceived hypotheses and the catch-all

Hᵢ ≻ Hc iff pᵢ'(λ) > u'(λ) for all λ ∈ I.

We need ℓᵢpᵢ > λu for all λ ∈ I. With I = (ε, 1−ε), this requires:

$$\ell_i p_i > (1 - \varepsilon) \cdot u$$

For large ε (narrow I), this is easy to satisfy. For small ε (wide I, maximum ignorance), a conceived hypothesis must have very high support relative to the catch-all mass.

### Theorem 3 (Revised): The catch-all CAN robustly dominate weak conceived hypotheses

v1 claimed this was impossible. That relied on λ = 0 being in the range, giving u'(0) = 0 and making the catch-all trivially defeatable.

With I = (ε, 1−ε), the catch-all robustly dominates Hᵢ iff u'(λ) > pᵢ'(λ) for all λ ∈ I, which requires:

$$\lambda u > \ell_i p_i \quad \text{for all } \lambda \in I$$

The hardest case is λ = ε (smallest value), requiring ε·u > ℓᵢpᵢ.

So: if a conceived hypothesis has very low support (ℓᵢpᵢ < ε·u), the catch-all robustly dominates it. **This means the framework can express "this conceived hypothesis is so bad that even the unknown alternatives are certainly better" — which is epistemically correct and was missing from v1.**

### The confusion zone

The full picture: for a conceived hypothesis Hᵢ with support sᵢ = ℓᵢpᵢ:

| Condition | Relation to catch-all |
|---|---|
| sᵢ > (1−ε)·u | Hᵢ ≻ Hc (robustly better) |
| ε·u < sᵢ < (1−ε)·u | Hᵢ ‖ Hc (confused) |
| sᵢ < ε·u | Hc ≻ Hᵢ (catch-all robustly better) |

The confusion zone has width proportional to u·(1−2ε). Maximum ignorance (ε → 0) makes the confusion zone as wide as possible. Structural knowledge about the catch-all (narrower I, larger ε) shrinks it.

---

## 3. The Collapse Theorem: k Parameters → 1

This is the most important technical result, and v1 missed it entirely.

### Statement

**Theorem 4 (Collapse).** After k evidence steps E₁, ..., Eₖ with individual catch-all parameters λ₁, ..., λₖ, the posterior for any hypothesis depends on the λ-vector ONLY through the product Λ = ∏ₜ λₜ.

Specifically:

$$p_i^{(k)}(\Lambda) = \frac{L_i \cdot p_i}{D_{\text{total}} + \Lambda \cdot u}$$

$$u^{(k)}(\Lambda) = \frac{\Lambda \cdot u}{D_{\text{total}} + \Lambda \cdot u}$$

where Lᵢ = ∏ₜ ℓᵢ^(t) is the cumulative likelihood for Hᵢ, and D_total = Σⱼ Lⱼ · pⱼ is the total conceived evidence mass across all k steps.

### Proof by induction

**Base case (k=1):** 

p_i'(λ₁) = ℓᵢ¹·pᵢ / (D₁ + λ₁u) and u'(λ₁) = λ₁u / (D₁ + λ₁u).

With L_i = ℓᵢ¹, D_total = D₁, Λ = λ₁, the formula holds. ✓

**Inductive step (k → k+1):**

Assume after k steps:

$$p_i^{(k)}(\Lambda_k) = \frac{L_i^{(k)} p_i}{D_k + \Lambda_k u} \qquad u^{(k)}(\Lambda_k) = \frac{\Lambda_k u}{D_k + \Lambda_k u}$$

where L_i^(k) = ∏ₜ₌₁ᵏ ℓᵢ^(t), D_k = Σⱼ L_j^(k) pⱼ, Λ_k = ∏ₜ₌₁ᵏ λₜ.

Evidence E_{k+1} arrives with likelihoods ℓᵢ^(k+1) and catch-all parameter λ_{k+1}. Apply the update rule:

$$p_i^{(k+1)} = \frac{\ell_i^{(k+1)} \cdot p_i^{(k)}(\Lambda_k)}{D_{k+1}^*(\Lambda_k) + \lambda_{k+1} \cdot u^{(k)}(\Lambda_k)}$$

Computing the denominator terms:

$$D_{k+1}^*(\Lambda_k) = \sum_j \ell_j^{(k+1)} \cdot \frac{L_j^{(k)} p_j}{D_k + \Lambda_k u} = \frac{\sum_j L_j^{(k+1)} p_j}{D_k + \Lambda_k u} = \frac{D_{k+1}}{D_k + \Lambda_k u}$$

$$\lambda_{k+1} \cdot u^{(k)}(\Lambda_k) = \frac{\lambda_{k+1} \Lambda_k u}{D_k + \Lambda_k u}$$

So the full denominator is:

$$\frac{D_{k+1} + \Lambda_{k+1} u}{D_k + \Lambda_k u}$$

And the posterior:

$$p_i^{(k+1)} = \frac{\ell_i^{(k+1)} L_i^{(k)} p_i / (D_k + \Lambda_k u)}{(D_{k+1} + \Lambda_{k+1} u) / (D_k + \Lambda_k u)} = \frac{L_i^{(k+1)} p_i}{D_{k+1} + \Lambda_{k+1} u}$$

which is exactly the claimed form with k+1 substituted. ✓

The catch-all posterior follows similarly:

$$u^{(k+1)} = \frac{\lambda_{k+1} \Lambda_k u / (D_k + \Lambda_k u)}{(D_{k+1} + \Lambda_{k+1} u) / (D_k + \Lambda_k u)} = \frac{\Lambda_{k+1} u}{D_{k+1} + \Lambda_{k+1} u}$$ ✓

### Consequences

**1. No dimensionality growth.** After any amount of evidence, the posterior is parameterized by a single real Λ ∈ I^k (the k-fold product of the interval I). If I = (ε, 1−ε), then Λ ∈ (εᵏ, (1−ε)ᵏ). The interval for Λ shrinks toward 0 as k grows, which means the catch-all's effective parameter range compresses toward the low end.

**2. The catch-all is progressively discounted — but never eliminated.** Since Λ = ∏λₜ and each λₜ < 1, Λ → 0 as k → ∞. This means u^(k)(Λ) → 0 for any fixed Λ sequence. The catch-all's posterior shrinks geometrically with evidence. But it never reaches exactly 0 (since Λ > 0), and the INTERVAL of possible posteriors for conceived hypotheses never fully collapses.

**3. Rate of catch-all discount.** If each λₜ ∈ [ε, 1−ε], then after k steps:
- Λ_max = (1−ε)ᵏ (catch-all most competitive)
- Λ_min = εᵏ (catch-all least competitive)

The catch-all's maximum possible posterior is u(1−ε)ᵏ / (D_total + u(1−ε)ᵏ), which decays geometrically in k. This means: **with enough evidence, the catch-all becomes negligible even in the worst case, as long as ε > 0.**

**4. But the discount rate depends on ε, which is unknown.** The framework's convergence to standard Bayesianism (u^(k) → 0) is governed by (1−ε)ᵏ. If ε is very small (we're very ignorant about the catch-all's range), convergence is very slow. This honestly represents the fact that without structural knowledge about unconceived alternatives, evidence alone doesn't tell you how seriously to take them.

### What the collapse reveals: an implicit independence assumption

The collapse Λ = ∏λₜ embeds a specific structural assumption: **the catch-all's predictions about successive evidence items are multiplicatively separable.** This is equivalent to saying: conditioned on being "in the catch-all," the evidence items are independent.

This is unrealistic. If the catch-all contains a theory that predicts both E₁ and E₂ with high probability, its predictions about E₁ and E₂ are correlated. The product ∏λₜ understates the catch-all's performance when evidence is patterned (as it typically is in science).

This matters and we address it in §8 (Structured Catch-Alls and Correlated Predictions).

---

## 4. Hypothesis Space Expansion

When a new hypothesis H_{n+1} is "conceived" (shaved off the catch-all), the state transforms without any evidence having arrived.

### The ratio-preservation rule

Before expansion: (p₁, ..., pₙ, u)
After expansion: (p₁, ..., pₙ, p_{n+1}, u')

Constraints:
- pᵢ unchanged for all i = 1, ..., n (ratio preservation among old hypotheses)
- p_{n+1} + u' = u (mass comes from catch-all only)
- p_{n+1} = μ·u for some μ ∈ (0, 1) (the expansion parameter)

**The expansion parameter μ is genuinely free** — the framework has no principled way to determine it, just as standard Bayesianism has no principled way to determine priors. The difference is that μ only governs how catch-all mass is redistributed; it doesn't affect the relative ordering of previously conceived hypotheses.

### Expansion + replay as a complete procedure

When H_{n+1} is conceived and you want to incorporate past evidence E₁, ..., Eₖ:

1. Expand: set p_{n+1} = μu, u' = (1−μ)u
2. Compute likelihoods: L_{n+1} = ∏ₜ P(Eₜ|H_{n+1})
3. Compute the new D_total' = D_total + L_{n+1}·p_{n+1}
4. Apply the collapse theorem with the new space

This IS well-defined — you can compute exact (interval-valued) posteriors. The old evidence problem doesn't arise because you're not trying to conditionalize on already-known evidence; you're computing posteriors from a fresh expansion of the space. The price is the free parameter μ.

### Comparison with the old evidence problem

In standard Bayesianism, conceiving H_{n+1} after observing E requires P(H_{n+1}|E) = P(H_{n+1}) (no confirmation from old evidence). In λ-Bayesianism, the expansion + replay procedure yields:

$$p_{n+1}^{(k)}(\Lambda) = \frac{L_{n+1} \cdot \mu u}{D_{\text{total}}' + \Lambda (1-\mu) u}$$

This is NOT equal to μu = p_{n+1}'s initial value. The evidence does affect the posterior — through L_{n+1}. If the new hypothesis retrodicts the old evidence well (high L_{n+1}), it gains; if poorly, it loses.

**This is a genuine improvement over classical Bayesianism.** The old evidence provides differential confirmation of newly conceived hypotheses. The improvement is conditional on accepting μ as a free parameter, which is arguably no worse than accepting arbitrary priors.

---

## 5. Multi-Step Example

To make the framework concrete, let's trace through a small scenario.

**Setup:** Two conceived hypotheses (H₁, H₂) and a catch-all (Hc), with initial priors:

p₁ = 0.3, p₂ = 0.3, u = 0.4

Three binary evidence observations arrive. We use I = [0.1, 0.9] (moderate uncertainty about catch-all).

**Step 1: E₁ observed.** Likelihoods: ℓ₁¹ = 0.8, ℓ₂¹ = 0.3.

- D₁ = 0.8·0.3 + 0.3·0.3 = 0.33
- p₁'(Λ) = 0.24 / (0.33 + 0.4Λ)
- p₂'(Λ) = 0.09 / (0.33 + 0.4Λ)
- u'(Λ) = 0.4Λ / (0.33 + 0.4Λ)
- With Λ₁ ∈ [0.1, 0.9]:
  - P(H₁|E₁) ∈ [0.24/0.69, 0.24/0.37] = [0.348, 0.649]
  - P(H₂|E₁) ∈ [0.09/0.69, 0.09/0.37] = [0.130, 0.243]
  - P(Hc|E₁) ∈ [0.04/0.37, 0.36/0.69] = [0.108, 0.522]
- Ratio p₁'/p₂' = 0.24/0.09 = 2.67, constant in Λ. H₁ ≻ H₂ robustly.
- H₁ vs Hc: At Λ=0.9, p₁' = 0.348, u' = 0.522. So H₁ ‖ Hc (confused).
- H₂ vs Hc: At Λ=0.9, p₂' = 0.130, u' = 0.522. H₂ ‖ Hc (confused).

**Step 2: E₂ observed.** ℓ₁² = 0.9, ℓ₂² = 0.2.

- L₁ = 0.8·0.9 = 0.72, L₂ = 0.3·0.2 = 0.06
- D_total = 0.72·0.3 + 0.06·0.3 = 0.234
- After 2 steps, Λ ∈ [0.1², 0.9²] = [0.01, 0.81]:
  - P(H₁|E₁,E₂) ∈ [0.216/0.558, 0.216/0.238] = [0.387, 0.908]
  - P(H₂|E₁,E₂) ∈ [0.018/0.558, 0.018/0.238] = [0.032, 0.076]
  - P(Hc|E₁,E₂) ∈ [0.004/0.238, 0.324/0.558] = [0.017, 0.581]
- H₁ vs Hc: At Λ=0.81, p₁' = 0.387, u' = 0.581. Still confused.
- But at Λ=0.01, p₁' = 0.908, u' = 0.017. H₁ dominates.

**Step 3: E₃ observed.** ℓ₁³ = 0.7, ℓ₂³ = 0.5.

- L₁ = 0.72·0.7 = 0.504, L₂ = 0.06·0.5 = 0.030
- D_total = 0.504·0.3 + 0.030·0.3 = 0.1602
- Λ ∈ [0.001, 0.729]:
  - P(H₁|all) ∈ [0.1512/0.452, 0.1512/0.1606] = [0.335, 0.941]
  - The interval for H₁ is wide, but its LOWER bound is 0.335 even in worst case.
  - H₂ is negligible: [0.009/0.452, 0.009/0.1606] = [0.020, 0.056]

Notice: H₁ robustly dominates H₂ at every step (ratio = L₁p₁/L₂p₂ = 0.1512/0.009 = 16.8). The only ambiguity is between H₁ and the catch-all. After 3 pieces of evidence, the catch-all's maximum credible posterior is 0.581 (when Λ = 0.729). Whether H₁ is "good enough" to act on depends on the decision context — see §7.

---

## 6. Structured Catch-Alls

### Motivation

The single catch-all Hc lumps together all unconceived alternatives. In practice, we often have structural intuitions: "it's probably some variant of quantum theory I haven't worked out" vs. "maybe physics is totally different from what we think." These suggest different catch-all components with different likely prediction profiles.

### Formal extension

Replace the single catch-all with m catch-all components:

(p₁, ..., pₙ, u₁, ..., uₘ)

where Σpᵢ + Σuⱼ = 1. Each catch-all component Hc_j has its own parameter λⱼ ∈ Iⱼ, where different Iⱼ can reflect different structural knowledge.

Example:
- Hc₁ = "some quantum gravity theory" → I₁ = [0.3, 0.8] (we expect it to predict similar things to our conceived quantum theories)
- Hc₂ = "something completely different" → I₂ = [0.01, 0.99] (maximally uncertain)

### Update rule generalizes naturally

$$p_i'(\vec{\lambda}) = \frac{\ell_i p_i}{D + \sum_j \lambda_j u_j}$$

$$u_j'(\vec{\lambda}) = \frac{\lambda_j u_j}{D + \sum_k \lambda_k u_k}$$

### Collapse theorem extends

**Theorem 5 (Generalized Collapse).** With m catch-all components and k evidence steps, the posterior depends on the λ-history only through m effective parameters Λⱼ = ∏ₜ λⱼ^(t), one per catch-all component.

The proof is identical in structure to Theorem 4. After k steps:

$$p_i^{(k)}(\vec{\Lambda}) = \frac{L_i p_i}{D_{\text{total}} + \sum_j \Lambda_j u_j}$$

So the effective parameter count is m (number of catch-all components), not k (amount of evidence). **Evidence does not increase the dimensionality of ignorance. Structural complexity of the hypothesis space does.**

This is a satisfying result: m catch-all components give m dimensions of irreducible uncertainty. Each dimension has its own convergence rate governed by its interval Iⱼ.

---

## 7. Decision-Theoretic Integration

### The problem

With interval-valued posteriors, expected utility is also interval-valued. For action a with utility U(a, Hᵢ) under hypothesis Hᵢ:

$$EU(a) \in \left[\sum_i P_{\min}(H_i) \cdot U(a, H_i), \; \sum_i P_{\max}(H_i) \cdot U(a, H_i)\right]$$

Wait — this isn't quite right. The min and max posteriors for different hypotheses aren't simultaneously achievable (they correspond to different Λ values, and the posteriors must sum to 1). The correct formulation:

$$EU(a, \Lambda) = \sum_i p_i^{(k)}(\Lambda) \cdot U(a, H_i) + u^{(k)}(\Lambda) \cdot U(a, H_c)$$

This is a function of the single parameter Λ (by the collapse theorem). The expected utility interval is:

$$EU(a) \in [\min_{\Lambda \in I^k} EU(a, \Lambda), \; \max_{\Lambda \in I^k} EU(a, \Lambda)]$$

### When decisions are robust

Action a robustly dominates action b iff EU(a, Λ) > EU(b, Λ) for all Λ ∈ I^k. Since EU is a linear function of the posteriors, which are rational functions of Λ, this is computationally tractable.

### When decisions are confused

If the EU intervals for two actions overlap, neither robustly dominates. The framework identifies exactly which decisions are catch-all-sensitive (the ordering depends on what the unconceived alternatives actually are) and which are catch-all-proof (the ordering holds regardless).

For confused decisions, standard approaches from decision theory under ambiguity apply:

- **Γ-maximin (Gilboa & Schmeidler 1989):** Choose the action that maximizes the worst-case EU. In our framework: max_a min_Λ EU(a, Λ).
- **Hurwicz criterion:** Weighted average of best and worst case.
- **Minimax regret:** Minimize the maximum regret across Λ values.

The framework's contribution is making the ambiguity *precisely parameterized* — the decision-maker knows the ambiguity comes from the catch-all, knows its dimensionality (one Λ per catch-all component), and can trace any decision sensitivity back to specific assumptions about unconceived alternatives.

### The catch-all utility problem

Computing EU requires U(a, Hc) — the utility of action a if some unconceived theory is true. This is often as problematic as P(E|Hc). The framework can parameterize it: let U(a, Hc) = ν ∈ [ν⁻, ν⁺], adding another dimension of ambiguity. But this is genuinely harder to bound than the likelihood parameter.

For many practical decisions, a natural bound exists: U(a, Hc) ∈ [min_i U(a, Hᵢ), max_i U(a, Hᵢ)] (the utility under the catch-all is bounded by the range of utilities under conceived hypotheses). This is plausible when the decision's payoff structure doesn't depend on which specific theory is true.

---

## 8. The Independence Assumption and Correlated Predictions

### The problem

The collapse theorem (§3) shows posteriors depend on Λ = ∏λₜ. This effectively treats the catch-all's predictions about successive evidence items as multiplicatively independent. But unconceived theories have *correlated* predictions — a theory that predicts E₁ well probably predicts related E₂ well too.

This correlation means the "true" effective parameter space is more constrained than [Λ_min, Λ_max]. Specifically: if the catch-all contains a theory that matches all the evidence, then λₜ ≈ 1 for all t, giving Λ ≈ 1. The product Λ = ∏λₜ with independent λₜ allows scenarios like λ₁ = 0.99, λ₂ = 0.01, which corresponds to "the catch-all predicted E₁ very well but E₂ very badly" — possible but unlikely if the catch-all is dominated by a single good theory.

### A correlation model

Model the catch-all as containing a dominant theory H* with fixed likelihood profile (ℓ*₁, ..., ℓ*ₖ), plus noise. Then the effective parameters are:

$$\lambda_t \approx \ell^*_t \cdot w + \bar{\ell} \cdot (1 - w)$$

where w ∈ [0,1] is the weight of the dominant theory within the catch-all and ℓ̄ is the average prediction of the remaining theories. The λ values are now correlated through the shared parameters (ℓ*₁, ..., ℓ*ₖ, w).

In this model, Λ = ∏λₜ is NOT the right effective parameter. Instead, the posteriors trace out a lower-dimensional manifold in posterior space as (ℓ*₁, ..., ℓ*ₖ, w) varies.

### Practical implication

The uncorrelated Λ = ∏λₜ model is CONSERVATIVE — it gives wider intervals than the correlated model. This is because allowing independent λₜ's includes scenarios (like alternating high/low) that a correlated model would exclude.

If you want tighter intervals, you need to model the catch-all's internal correlation structure. The framework supports this: replace the interval I^k with a constraint set C ⊂ (0,1)^k on the λ-vector, compute posteriors over C, and the results are guaranteed to be tighter than the uncorrelated version.

The uncorrelated version (using the collapse to Λ) is the "safe default" — it never understates the catch-all's influence.

---

## 9. Critical Self-Assessment

### The strongest objection a classical Bayesian could make

"λ-Bayesianism is just sensitivity analysis on P(E|Hc), which any competent Bayesian already does. You've formalized the obvious: when you don't know a parameter, your conclusions depend on it. The partial order is the set of conclusions robust to this parameter. This is perfectly fine Bayesian bookkeeping, but calling it a new framework oversells it — especially since the only confusion arises at the conceived/catch-all boundary, exactly where we already knew the problem was."

**Response:** This objection has real force. The framework IS a structured form of sensitivity analysis. The question is whether the structure adds value. We claim it does:

1. The collapse theorem is non-obvious — it was missed in v1 and shows that sequential evidence doesn't compound the ambiguity (it compounds through a single parameter).
2. The clean separation in Theorem 1 (conceived hypotheses never confused with each other) is a substantive structural result, not just bookkeeping.
3. The expansion + replay procedure for old evidence is more than sensitivity analysis — it provides a concrete computational pathway that standard Bayesianism lacks.
4. The decision-theoretic integration precisely identifies which decisions are catch-all-sensitive, which goes beyond "we should be uncertain about the catch-all."

But we should be honest: the framework doesn't resolve any deep philosophical problem. It *parameterizes* the catch-all problem rather than solving it. The philosophical question "what should P(E|Hc) be?" becomes "what should I be?" — which is a lateral move, not a solution.

### Other issues acknowledged

**The framework doesn't help with the prior problem.** Priors over conceived hypotheses are still required, still unjustified, and still determine the relative ordering (Theorem 1). The framework adds machinery only at the catch-all boundary.

**The regularity claim (v1) was overstated.** The framework operates with finitely many hypotheses, which sidesteps the regularity-additivity trilemma rather than dissolving it. An individual unconceived hypothesis H₇ inside the catch-all still effectively has probability 0, since we can't extract it. The catch-all's positive mass is a collective regularity, not individual.

**The CGT connection remains metaphorical.** The partial order structure mirrors CGT's outcome classes, but without a working algebra (multiplication of fuzzy values for Bayesian updating), the connection is structural rather than computational. We retain the CGT language for its conceptual value but don't claim a deep mathematical unification.

---

## 10. Scorecard: λ-Bayesianism vs. Classical Bayesianism

### Problems where λ-Bayesianism improves on classical Bayesianism

| Problem | Classical Bayesianism | λ-Bayesianism | Improvement |
|---|---|---|---|
| **Catch-all likelihood** | Must assign a specific P(E\|Hc) — arbitrary | Parameterizes it, propagates uncertainty | Honest representation of irreducible ignorance |
| **Old evidence** | P(H_new\|E) = P(H_new) when E is known — no confirmation | Expansion + replay gives differential confirmation via cumulative likelihoods | Concrete computational procedure; old evidence can confirm new theories |
| **Convergence to false certainty** | Can converge to certainty in wrong conceived H when truth is in catch-all | Interval posteriors never collapse; catch-all maintains positive mass | Provably prevents false certainty |
| **Unconceived alternatives** (Stanford) | No representation of systematic incompleteness | Catch-all with parameterized uncertainty explicitly represents incompleteness | Makes the problem visible in every calculation |
| **Decision robustness** | Single EU, no indication of catch-all sensitivity | Interval EU, precise identification of which decisions are robust | Actionable distinction between robust and ambiguous decisions |

### Problems where both frameworks perform equally

| Problem | Status |
|---|---|
| **Grue / language dependence** | Both reduce to priors. λ-Bayesianism correctly diagnoses this as outside its scope |
| **Comparing conceived hypotheses** | Theorem 1: the relative ordering is identical (λ-independent). Both frameworks give the same ranking |
| **Dutch book arguments** | λ-Bayesianism is consistent with probabilism for each fixed Λ. Doesn't help with pragmatic-epistemic gap |

### Problems where classical Bayesianism performs better

| Problem | Classical Bayesianism | λ-Bayesianism | Cost |
|---|---|---|---|
| **Point-valued posteriors** | Produces a unique number P(H\|E) | Produces an interval. Cannot give a unique answer | Loss of precision (but arguably this precision was false) |
| **Convergence guarantees** | Doob's theorem, Blackwell-Dubins: with shared support, convergence to truth guaranteed (P-a.s.) | No convergence theorem. The catch-all prevents convergence by design | Cannot prove beliefs will converge, even asymptotically |
| **Computational simplicity** | One number per hypothesis | An interval per hypothesis, parameterized by Λ and possibly μ | Modest increase in complexity (but the collapse theorem helps enormously) |
| **Prior problem** | At least provides a framework (subjective, objective, MaxEnt) for discussing priors | Adds μ-parameters for expansion with NO framework for discussing them | Adds a new free parameter with even less guidance |

### Problems neither framework solves

| Problem | Status |
|---|---|
| **Prior justification** | Neither can non-circularly justify priors over conceived hypotheses |
| **Regularity-additivity trilemma** | Both face it in infinite spaces. λ-Bayesianism sidesteps it in practice but doesn't resolve the mathematics |
| **When to conceive new hypotheses** | Neither provides guidance on hypothesis generation |
| **Catch-all internal structure** | Neither can characterize what's inside the catch-all. λ-Bayesianism parameterizes the ignorance; classical Bayesianism papers over it |

---

## 11. Open Problems

### Mathematical

1. **Correlated catch-all predictions (§8):** Develop the correlation model formally. Under what conditions does the effective parameter space collapse from k dimensions to d << k? Can the correlation structure be learned from evidence?

2. **Game-valued credences:** Find a restricted class of combinatorial games closed under a Bayes-like multiplicative update. The class should include real numbers (for conceived hypotheses) and fuzzy values (for catch-alls), with the update operation preserving the class.

3. **Convergence conditions:** Under what structural assumptions on the catch-all does the interval posterior converge to a point? Presumably this requires the catch-all to shrink (via successive expansions that eventually "conceive of" the true theory). Formalize the conditions.

4. **Multiple agents:** When two λ-Bayesian agents with different I intervals and different priors observe the same evidence, under what conditions do their partial orders agree? This is the λ-Bayesian analogue of the merging-of-opinions question.

5. **Relationship to Dempster-Shafer:** Make the connection to belief functions precise. Are λ-Bayesian intervals a special case of DS belief functions? If so, which axioms of DS theory do they satisfy?

### Philosophical

6. **Is the catch-all a hypothesis?** The framework treats Hc as a member of the hypothesis space. But it's not a hypothesis in the usual sense — it makes no predictions, has no content, and can't be tested. Should it be formalized differently (e.g., as a "background" against which hypotheses are evaluated)?

7. **Expansion dynamics:** The framework separates evidence updates from hypothesis expansion. But in practice, new hypotheses are often conceived *because* of evidence (anomalies, surprises). Is there a principled way to connect the two? Could a λ-value far from 0.5 (evidence surprising to all conceived hypotheses AND the catch-all's expected behavior) serve as a trigger for expansion?

8. **The μ problem vs. the prior problem:** Is the expansion parameter μ any more or less problematic than priors? An argument that it's less problematic: μ only governs catch-all redistribution, doesn't affect conceived ratios, and is automatically diluted by subsequent evidence. An argument that it's more problematic: we have even less intuition about μ than about priors.

### Computational

9. **Efficient interval computation:** For large hypothesis spaces and long evidence histories, computing the interval endpoints for every hypothesis may be expensive. But the collapse theorem helps: everything reduces to optimizing over a single Λ (or m Λ's for m catch-all components), which is a one-dimensional (or m-dimensional) optimization problem.

10. **Software implementation:** Build a reference implementation that takes a hypothesis space, evidence stream, and I intervals as input, and produces: interval posteriors, the partial order, the confusion zone, and robust decision recommendations. This would make the framework practical.

---

## Appendix A: Notation Summary

| Symbol | Meaning |
|---|---|
| Hᵢ | Conceived hypothesis i |
| Hc | Catch-all hypothesis (disjunction of all unconceived alternatives) |
| pᵢ | Prior probability of Hᵢ |
| u | Prior probability of Hc |
| ℓᵢ^(t) | Likelihood P(Eₜ\|Hᵢ) at evidence step t |
| Lᵢ | Cumulative likelihood ∏ₜ ℓᵢ^(t) |
| D_total | Conceived evidence mass Σⱼ Lⱼ pⱼ |
| λₜ | Catch-all likelihood parameter at step t |
| Λ | Effective catch-all parameter ∏ₜ λₜ |
| I | Interval constraint on individual λₜ |
| μ | Expansion parameter (fraction of catch-all assigned to new hypothesis) |
| ≻ | Robust dominance (holds for all Λ) |
| ‖ | Confusion (ordering depends on Λ) |

## Appendix B: Key Results Summary

| # | Name | Statement |
|---|---|---|
| Thm 1 | Conceived Independence | Relative ordering of conceived hypotheses is λ-independent |
| Thm 2 | Confusion Zone | Hᵢ is confused with Hc iff ε·u < ℓᵢpᵢ < (1-ε)·u |
| Thm 3 | Catch-all Dominance | With λ ∈ (ε, 1-ε), catch-all CAN robustly dominate weak hypotheses |
| Thm 4 | Collapse | k evidence steps → single effective parameter Λ = ∏λₜ |
| Thm 5 | Generalized Collapse | m catch-all components → m effective parameters |
| — | No False Certainty | Interval posteriors never collapse while u > 0 |
| — | Old Evidence | Expansion + replay gives differential confirmation |
| — | Reduction | Framework reduces to standard Bayesianism when u = 0 |
