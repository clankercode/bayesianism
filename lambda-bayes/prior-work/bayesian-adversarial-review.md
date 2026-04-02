# Adversarial Review: "The Bayesian Incompatibility Web"

## Reviewer perspective

This review is written from the perspective of a committed Bayesian epistemologist who believes the framework is fundamentally sound. The goal is to identify every weakness, overstatement, and missed Bayesian response — but also to honestly acknowledge where the arguments bite.

---

## 1. The hexalemma formulation is rigged by equivocation

The most serious structural problem with the paper is that the six "commitments" are stated at a level of strength that no sophisticated Bayesian actually endorses simultaneously. The hexalemma proves inconsistency of a position nobody holds.

### Specific equivocations

**On (P) Probabilism.** The paper states this as requiring *countable additivity*. But a substantial tradition (de Finetti, Dubins, Savage) endorses only *finite additivity*. Conflicts 1 and 9 evaporate under finite additivity. The paper mentions this as a "repair" but doesn't acknowledge that finite additivity is a mainstream Bayesian position, not a desperate patch. De Finetti held it from the beginning — it's not a concession forced by the incompatibility web.

**Bayesian response:** A finitely-additive Bayesian simply never faces Conflict 1 or 9. The "impossibility" of regularity + countable additivity in uncountable spaces is an impossibility of one specific formulation, not of probabilism as such.

**On (R) Regularity.** Many Bayesians do NOT endorse regularity. Williamson and Hájek argue for it, but the mainstream position (Howson & Urbach, Earman, most working Bayesian statisticians) is that probability 0 for certain contingent propositions is acceptable, and you handle conditioning on measure-zero events via Popper functions or limits. The paper treats regularity as a core Bayesian commitment, but it's actually a minority position.

**Bayesian response:** Drop R. Conflicts 1, 9, and 10 disappear. The hexalemma collapses to at most a trilemma among the remaining commitments.

**On (S) Space completeness.** This is formulated as "the hypothesis space contains the true hypothesis." But standard Bayesian practice is *model-based*: you work within a model class and evaluate relative fit. The claim is not "one of these hypotheses is literally true" but "these hypotheses provide useful approximations, and Bayesian machinery identifies the best approximation." Box's dictum — "all models are wrong, but some are useful" — is the actual working assumption.

**Bayesian response:** S-as-stated is a strawman. Replace it with S': "the hypothesis space is rich enough for the Bayesian machinery to be useful for the problem at hand." Under S', the catch-all is irrelevant for practical inference. The paper's entire cascade (§3) originates from S failing, so if S was never the real commitment, the cascade doesn't start.

**On (G) Convergence.** The paper states this as "posteriors converge to the truth with probability 1." But there are many convergence concepts: weak merging, strong merging, convergence in distribution, convergence in KL divergence, etc. Conflicts 7 and 8 attack specific convergence theorems under specific conditions. A Bayesian who endorses convergence as a general aspiration (rather than a universal guarantee) is not refuted by showing edge cases where specific theorems fail.

**Bayesian response:** G should be "Bayesian updating is truth-tracking under broad conditions" rather than "convergence is guaranteed universally." Under this weaker reading, Conflicts 7 and 8 show limitations of specific theorems, not failures of the enterprise.

### Impact on the hexalemma

If a sophisticated Bayesian endorses: finite-additivity probabilism (P'), no regularity (¬R), model-relative completeness (S'), and convergence-as-aspiration (G'), then Conflicts 1, 3, 7, 8, 9, and 10 don't apply as stated. The remaining conflicts are 2 (old evidence), 4 (language dependence), 5 (catch-all), 6 (MaxEnt vs conditionalization), and 11-12 (aggregation, confirmation measures). These are genuine problems but they don't form a hexalemma — they're a collection of known difficulties, most of which have well-studied responses.

**Verdict: The hexalemma as stated is formally valid but attacks a position that's stronger than what most Bayesians actually hold. The paper needs to either (a) argue that the strong versions are genuinely required, or (b) reformulate the hexalemma with weaker, more defensible versions and show the conflicts still hold.**

---

## 2. Individual conflict assessments

### Conflict 1 (P + R): Valid but narrow

The proof is correct. But its scope is narrower than presented. It applies only when countable additivity is required AND regularity is required AND the space is uncountable. Drop any one condition and the conflict vanishes. Since two of the three conditions are contestable, this is a genuine impossibility result for a specific conjunction, not a deep problem for Bayesianism as such.

**Severity: Minor.** Most Bayesians already accept P=0 for some contingent propositions.

### Conflict 2 (C + old evidence): Genuine but has good responses

The proof is correct and the problem is real. However, the Garber solution (conditionalize on "H entails E") is more robust than the paper acknowledges. The objection that it "requires logical non-omniscience" is real but manageable — Garber's framework requires non-omniscience about specific logical connections, not about arbitrary tautologies. This is psychologically realistic (scientists genuinely don't know all the logical consequences of their theories) and can be made formally precise using a partition over logical discovery events.

The counterfactual approach (Howson) is also more defensible than the paper suggests. While there's no unique counterfactual prior, there are often natural candidates (the prior the scientific community held before E was established).

**Severity: Moderate.** Real problem, but multiple partial solutions exist. The paper presents these solutions less charitably than warranted.

### Conflict 3 (S + historical record): The weakest link

This is an *empirical* argument, not a mathematical one. The paper calls it "established" but Stanford's argument is deeply contested. Bayesians (and others) have responded:

1. **Magnus (2010):** The historical pattern is selection-biased — we remember the revolutions, not the cases where the hypothesis space was adequate.
2. **Devitt (2011):** Stanford's induction over the history of science is itself subject to the same underdetermination worries he raises.
3. **Saatsi (2009):** Structural realism shows that the *structural content* of old theories is often preserved in their successors. The "unconceived alternative" isn't as alien as Stanford implies.

The paper treats Stanford's argument as settled. It is not. A Bayesian can reasonably respond: "Yes, hypothesis spaces are sometimes incomplete. This is why we update our hypothesis spaces over time. The Bayesian framework handles this through model expansion, not through permanent catch-all anxiety."

**Severity: Contested.** The paper's cascade depends on treating this as firmly established. If it's merely "sometimes true," the cascade is correspondingly weakened.

### Conflict 5 (S + D, catch-all): Overstated

The "proof" that P(E|Hc) is "formally unconstrained within [0,1]" is too quick. The proof's clause (c) — "knowledge about conceived theories does not determine what unconceived theories predict" — is false in many practical cases. Here's why:

If you have a physical theory that predicts E with probability 0.95, and you know the evidence is governed by physical law, then any unconceived alternative must ALSO be a physical theory. Physical theories don't predict arbitrary things — they're constrained by conservation laws, symmetries, dimensional analysis, etc. The catch-all likelihood is constrained by the *domain* of the catch-all, even if the specific theories within it are unknown.

Example: P(Mercury precesses 43"/century | Hc) is NOT unconstrained in [0,1]. Any physical theory of gravity must predict *some* precession value. The distribution over predictions within the catch-all is not uniform over all possible values — it's concentrated around values consistent with known physics.

The paper conflates "we don't know the specific value" with "any value is equally admissible." The first is true; the second is not.

**Severity: Significant.** The catch-all likelihood is indeed indeterminate, but the interval of indeterminacy is often much narrower than [0,1]. The paper's quantitative analysis (§5) uses the full [0,1] range, which overstates the problem.

### Conflict 6 (MaxEnt + C): Valid but limited scope

Seidenfeld's result is correct and devastating for MaxEnt specifically. But most Bayesians don't use MaxEnt. The subjective Bayesian tradition (de Finetti, Savage, Howson & Urbach) never endorsed it. The conflict is between MaxEnt and conditionalization, not between "objective priors" and conditionalization in general.

Reference priors (Bernardo, Berger) are a different approach to objective priors that don't face Seidenfeld's problem. The paper doesn't discuss these.

**Severity: Moderate for MaxEnt specifically; minor for Bayesianism generally.**

### Conflict 7 (G + open S): Genuine and important

Sterkenburg and de Heide's result is the strongest technical result cited. It genuinely shows that opening the hypothesis space (the natural response to Conflict 3) breaks convergence guarantees. This is a real problem that Bayesians have not adequately addressed.

However, the paper understates the "forward-looking" repair: it achieves strong merger under constraints that, while strong, are not obviously unrealistic. The paper says the constraints "may not describe actual scientific practice" but doesn't demonstrate this.

**Severity: High.** This is the paper's strongest point.

### Conflict 8 (G + subjective D): Valid but well-known

The three limitations of washing-out theorems are well-established and widely acknowledged by Bayesians themselves. Earman (1992) devotes chapters to them. The question is whether these limitations are *fatal* or merely show that convergence is conditional rather than universal.

Belot's orgulity argument is interesting but controversial. Huttegger (2015) and Cisewski et al. (2018) have responded. The paper cites Huttegger, Walsh, and Zaffora Blando (2024) in the original survey as extending Belot, but that work is not discussed here.

**Severity: Moderate.** Real limitations, but the Bayesian position is that conditional convergence is still meaningful and useful.

---

## 3. Assessment of the cascade (§3)

The cascade diagram is the paper's most novel contribution and its most problematic. The logical structure depends on:

1. S fails (Stanford) — contested (see above)
2. Repairing S requires a catch-all — true
3. Catch-all makes D fail — overstated (see Conflict 5 assessment)
4. Each repair generates further failures — partially true

The cascade is valid *if* you accept the strong versions of each commitment and *if* you accept Stanford's argument. Under weaker, more realistic versions, the cascade is much less dramatic:

- S' (model-relative completeness) doesn't require a catch-all in most practical cases
- D' (approximate determinacy) is satisfied when physical constraints narrow the catch-all range
- G' (conditional convergence) holds within well-specified model classes

A Bayesian could reasonably say: "The cascade shows that an idealized, universal Bayesian epistemology is impossible. I never claimed otherwise. I claim Bayesian methods are the best available tool for specific well-posed inference problems. Your hexalemma is irrelevant to that claim."

**This is the strongest Bayesian objection to the entire paper.** It amounts to: "You've proven the impossibility of something I didn't need."

---

## 4. Assessment of the diagnostic (§5)

### The Mercury example is loaded

The priors used (P(H_GR) = 0.2, P(H_N) = 0.3, u = 0.4) assign 40% of probability mass to the catch-all. This is extraordinarily high. In 1915, the physics community had been working on gravity for centuries. The realistic catch-all mass for "some completely different theory of gravity that nobody has thought of" was plausibly much lower — maybe 5-10%.

With u = 0.1:
- P(H_GR|E) ∈ (0.198/0.351, 0.198/0.251) = (0.564, 0.789)

Now GR is robustly above 0.5 even in the worst case. The confirmation IS robust to the catch-all with more defensible priors.

With u = 0.05:
- P(H_GR|E) ∈ (0.198/0.301, 0.198/0.251) = (0.658, 0.789)

Even more robust.

**The paper's quantitative conclusion depends entirely on the chosen catch-all mass, which is itself the quantity in dispute.** If you already accept that the catch-all deserves 40% mass, you've already accepted that Bayesian confirmation is fragile — the diagnostic just quantifies what you assumed.

### The general result is correct but trivially true

The paper shows that robust confirmation (surviving any catch-all scenario) requires ℓᵢpᵢ > (D+u)/2, which needs both high likelihood and high prior. This is presented as a deep result, but it's essentially: "If you think there's a good chance the truth is something you haven't thought of, then you can't be very confident in any specific theory." This is trivially true and not specific to Bayesianism — it's true of ANY framework for uncertain inference.

---

## 5. Novelty assessment

### What's genuinely new

1. **The cascade diagram.** The directed graph showing how repairs propagate failures is a useful visualization not present in prior work. Even if the individual conflicts are well-known, the systematic mapping of repair-failure cycles is a contribution.

2. **The quantitative diagnostic.** Applying λ-Bayesianism to specific historical cases is new (though the numbers are contestable).

3. **The formal hexalemma statement.** Stating the six commitments and proving their joint inconsistency as a single theorem is new, even though the ingredients aren't.

### What's not new

The individual conflicts are all well-established (as the paper correctly acknowledges). Earman's *Bayes or Bust* (1992) covers Conflicts 2, 4, 5, 6, 8 and parts of 7. Norton's various papers cover Conflicts 4 and 5. The regularity-additivity tension (Conflicts 1, 9) is standard in the foundations of probability literature.

### Overall novelty

**This is closer to "known material reorganized with one new structural insight (the cascade)" than to "a serious new contribution."** The hexalemma itself is somewhat artificial because it depends on formulating the commitments at precisely the right strength — too strong and nobody holds them, too weak and they're consistent. The paper has not found that sweet spot.

---

## 6. Highest-value directions

### Directions that would STRENGTHEN the incompatibility argument

1. **Prove the cascade holds under weakened commitments.** The single most important improvement would be to reformulate P', R', S', G', D' at the weakest level any self-described Bayesian would accept, and show the conflicts still hold. This would block the "nobody holds those positions" objection. Specifically: can you get a trilemma or quadrilemma from just P' (finite additivity), C, S' (model-relative), G' (conditional convergence), and D' (approximate determinacy)?

2. **Formalize the domain-constrained catch-all.** My objection to Conflict 5 was that physical constraints narrow the catch-all range. If you could show that even with domain constraints, the catch-all interval is still wide enough to flip standard confirmation judgments in realistic cases, that would be much more convincing than the current proof, which uses the full [0,1] range.

3. **Multiple historical case studies with sensitivity analysis.** The Mercury example is one case with made-up priors. Running 10+ cases with carefully reconstructed historical priors, and showing what catch-all mass is needed to break each confirmation, would be far more compelling. If the threshold is consistently low (u < 0.1 breaks things), that's strong evidence. If it's consistently high (u > 0.4 needed), the Bayesian can shrug.

4. **Connect to Belot-style topological arguments.** The paper mentions Belot's orgulity result in the survey but doesn't use it in the incompatibility web. Showing that catch-all convergence failure is *topologically typical* (comeager) even when it has measure zero would strengthen Conflict 11 considerably.

### Directions that would provide GENUINE BAYESIAN RESPONSES

5. **Develop the "model-relative" defense formally.** If the Bayesian claim is really S' (model-relative completeness) rather than S (absolute completeness), then what convergence guarantees survive? Is there a version of Doob's theorem that says "the posterior converges to the best approximation within the model class"? (This exists in the Bayesian statistics literature — misspecified model convergence results by Berk 1966, Kleijn & van der Vaart 2006.) If so, the Bayesian has a coherent response: "I don't need absolute truth, I need the best available model. Bayesian updating gives me that."

6. **Explore structured catch-alls with physical constraints.** Instead of treating the catch-all as a black box, model it as "theories consistent with known symmetries / conservation laws / dimensional constraints." How narrow does the catch-all likelihood interval become? If physical constraints reduce the effective uncertainty to a small residual, the practical damage from Conflict 5 is limited.

7. **Truth-convergence for rectangular λ-Bayesianism.** v3 of the λ-Bayesianism paper flagged this as Priority A. If you can prove that rectangular process λ-Bayesianism achieves weak merger once the true hypothesis is conceived, that would simultaneously be a contribution to Bayesian epistemology and a partial resolution of Conflict 7.

---

## 7. Overall assessment

**Score: Useful reorganization with one genuinely new structural insight, but oversells its results.**

The paper correctly identifies a real web of tensions in Bayesian epistemology. The cascade structure is a genuine contribution to how we visualize and reason about these tensions. But the hexalemma is stated at a level of strength that makes it formally correct yet philosophically resistible — a sophisticated Bayesian can escape by weakening any of several commitments, and in most cases, this weakening is already standard Bayesian practice rather than a concession forced by the paper.

To become a serious contribution, the paper needs to either:

(a) Prove that the conflicts survive under weakened commitments that no Bayesian can plausibly reject, or
(b) Shift the framing from "Bayesianism is inconsistent" to "Bayesianism requires substantive assumptions it cannot internally justify, and here is the precise map of which assumptions are needed where." The second framing is actually better supported by the paper's own analysis and harder to dismiss.

The strongest material in the paper is Conflict 7 (Sterkenburg–de Heide on open-minded convergence), the cascade from S-failure through the catch-all to convergence failure, and the diagnostic framework for measuring catch-all sensitivity. The weakest material is the Mercury example (loaded priors), the regularity conflicts (most Bayesians don't care), and the treatment of Stanford as settled (it isn't).
