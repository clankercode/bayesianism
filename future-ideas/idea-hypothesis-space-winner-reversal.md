# Hypothesis-Space Winner Reversal

## Status

- State: linked to active paper
- Paper: papers/winner-reversal/paper

## Summary

When a Bayesian agent with hypotheses {H1, H2} updates on evidence E and concludes H1 is most probable, can expanding the hypothesis space to {H1, H2, H3} cause H2 to win instead — not H3, but the original loser? We prove this is **impossible if the prior ratio P(H1)/P(H2) is preserved**, but **trivially achievable under any redistribution that changes the ratio**. Since Bayesianism provides no principled rule for redistributing priors when new hypotheses enter the space, this exposes a structural fragility: the identity of the winning hypothesis among the *original* candidates is sensitive to hypothesis-space decisions that are external to the evidence. We demonstrate this with both genuinely new hypotheses and hypothesis subdivision, accompanied by a computational demo.

## Detailed Description

### The Core Question

Consider a Bayesian with two hypotheses:
- **Case 1:** Hypothesis space = {H1, H2}, priors P(H1), P(H2). After updating on evidence E, the agent concludes P(H1|E) > P(H2|E).
- **Case 2:** Hypothesis space = {H1, H2, H3}, priors P'(H1), P'(H2), P'(H3). After updating on the *same* evidence E, does the agent now find P'(H2|E) > P'(H1|E) > P'(H3|E)?

That is: does adding H3 reverse the winner between H1 and H2, with H3 itself not even winning?

### The Impossibility Result (Fixed Prior Ratio)

The posterior ratio is:

$$\frac{P(H_1|E)}{P(H_2|E)} = \frac{P(E|H_1)}{P(E|H_2)} \cdot \frac{P(H_1)}{P(H_2)}$$

The likelihood ratio P(E|H1)/P(E|H2) is a property of the hypotheses and the evidence — it does not depend on the hypothesis space. Therefore, if P'(H1)/P'(H2) = P(H1)/P(H2), then P'(H1|E)/P'(H2|E) = P(H1|E)/P(H2|E), and the winner cannot flip. **QED.**

This means H3's presence, its likelihood P(E|H3), and its prior P'(H3) are all irrelevant to the H1-vs-H2 ordering, *as long as the prior ratio is preserved*.

### The Flip Under Redistribution

When H3 enters the space, the agent must assign P'(H3) > 0. Since priors must sum to 1, this requires reducing P'(H1) + P'(H2) < P(H1) + P(H2). There is no unique Bayesian prescription for *how* to redistribute:

- **Proportional redistribution:** Take the same fraction from each. This preserves the ratio, so no flip.
- **Asymmetric redistribution:** Take more from H1 than H2 (or vice versa). This changes the ratio and *can* flip the winner.

**Example (New Hypothesis):**
- Case 1: P(H1) = 0.6, P(H2) = 0.4. Likelihoods: P(E|H1) = 0.3, P(E|H2) = 0.5.
  - Posterior ratio: (0.3 × 0.6) / (0.5 × 0.4) = 0.18/0.20 = 0.9. So P(H2|E) > P(H1|E). Wait — H2 already wins here. Let me fix:
  - P(E|H1) = 0.5, P(E|H2) = 0.3.
  - Posterior ratio: (0.5 × 0.6) / (0.3 × 0.4) = 0.30/0.12 = 2.5. **H1 wins.**
- Case 2: Add H3. Redistribute asymmetrically: P'(H1) = 0.2, P'(H2) = 0.4, P'(H3) = 0.4. P(E|H3) = 0.1.
  - P'(H1|E) ∝ 0.5 × 0.2 = 0.10
  - P'(H2|E) ∝ 0.3 × 0.4 = 0.12
  - P'(H3|E) ∝ 0.1 × 0.4 = 0.04
  - After normalizing: P'(H1|E) ≈ 0.385, P'(H2|E) ≈ 0.462, P'(H3|E) ≈ 0.154. **H2 wins. H3 loses.**

The flip occurred because the redistribution disproportionately penalized H1's prior.

### The Subdivision Variant

A particularly natural route to asymmetric redistribution is **hypothesis subdivision**. If H1 is "the coin is biased" and we split it into H1' = "biased toward heads" and H3 = "biased toward tails," then H1's original prior mass gets divided between H1' and H3. Meanwhile H2 ("fair coin") retains its full prior. This automatically changes the ratio P'(H1')/P'(H2) relative to the original P(H1)/P(H2).

**Example (Subdivision):**
- Case 1: H1 = "biased coin" (prior 0.6), H2 = "fair coin" (prior 0.4).
  - Evidence E = "60 heads in 100 flips."
  - P(E|H1) ≈ high (say, average over biased coins), P(E|H2) ≈ moderate (binomial at p=0.5).
  - H1 wins.
- Case 2: Split H1 into H1' = "biased toward heads" (prior 0.3) and H3 = "biased toward tails" (prior 0.3). H2 keeps prior 0.4.
  - Now P(E|H3) is very low (biased toward tails but we saw mostly heads).
  - P(E|H1') is high, but P'(H1') = 0.3 < P'(H2) = 0.4.
  - If the likelihood advantage of H1' over H2 is modest, H2 can now win.
  - H3 loses badly (low likelihood × low prior).

The subdivision case is philosophically sharper because the redistribution isn't arbitrary — it follows from a seemingly innocuous refinement of the hypothesis space.

## Methodology

1. **Formal proof:** State and prove the impossibility theorem (fixed prior ratio ⟹ no winner reversal). This is essentially one line of algebra, but we frame it as a theorem for clarity.

2. **Worked numerical examples:** Two concrete scenarios with full numbers:
   - (a) Genuinely new H3 with asymmetric redistribution
   - (b) Subdivision of H1 into H1' and H3

3. **Computational demo (Python):** A script/visualization that:
   - Lets you set likelihoods for H1, H2, H3
   - Shows how different redistribution strategies (proportional, asymmetric, subdivision) affect posteriors
   - Highlights the "winner reversal zone" — the region of redistribution parameter space where the winner flips
   - Produces publication-quality plots suitable for inclusion in a paper

## Success Criteria

- **Strong result:** Clean impossibility proof for fixed ratios, plus compelling examples showing the flip is easy to trigger under realistic redistribution. The computational demo makes the flip visually obvious and lets readers explore the parameter space.
- **Partial result:** Proof and examples without the demo still make the point.
- **Failure mode:** If a Bayesian has a convincing, principled, unique rule for redistributing priors when new hypotheses enter — one that always preserves the original ordering — then the critique has a strong rebuttal. (We should steelman this possibility.)

## Key Challenges and Open Questions

- **Bayesian rebuttals:** A Bayesian might argue:
  - "Just use proportional redistribution" — but this is ad hoc; why not maximum entropy?
  - "The prior ratio should be preserved by fiat" — but this isn't a standard Bayesian commitment, and it conflicts with how priors are actually assigned in practice.
  - "Priors are personal, so different agents *should* get different answers" — but this concedes that the winning hypothesis is prior-dependent in a way that goes beyond the evidence.
  - "Use a catch-all hypothesis from the start" — but this just pushes the problem into how the catch-all's mass is distributed when it's decomposed.

- **How sharp is the subdivision case?** Can we find a natural example where a seemingly innocuous refinement (not a gerrymandered one) causes a flip?

- **Connection to existing critiques:** This relates to:
  - Glymour's "old evidence" problem (tangentially)
  - The catch-all hypothesis problem (Shimony 1970, Earman 1992)
  - Prior sensitivity in Bayesian model selection (general literature)
  - The "problem of the priors" broadly

- **Is this really new?** The catch-all hypothesis problem is well-known. Our contribution would be framing it specifically as "winner reversal" and showing the impossibility/possibility boundary (fixed ratio = safe, any other redistribution = vulnerable).

## Connections to Existing Work

- **Approach A ("Death by a Thousand Cuts"):** This could serve as one of the "cuts" — a specific, demonstrable failure mode with a clean impossibility/possibility boundary.
- **Approach C ("Bayesianism as Self-Undermining"):** If Bayesianism cannot provide a principled redistribution rule, and the winner depends on the redistribution, then Bayesian inference is sensitive to a non-evidential, non-principled choice — undermining the framework's claim to be a rational, evidence-driven epistemology.
- **Catch-All Collapse paper:** The existing paper on catch-all hypotheses is closely related. Winner reversal via redistribution is essentially the catch-all problem viewed from a different angle.

## Estimated Complexity

**Weekend project.** The proof is trivial. The examples require care but are straightforward. The Python demo is the main effort — maybe half a day for a clean interactive visualization. The philosophical framing and connection to existing literature adds another half day. Total: 1-2 days of focused work.
