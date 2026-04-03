# Trilemma B

## Statement

The candidate trilemma is:

- **Locality:** ordinary evidence should mostly update nearby claims,
- **Expandability:** the system must be able to widen its model when new explanatory bridges are discovered,
- **Prior stability:** earlier credences should not become wildly unstable merely because the conceptual frame widened.

The suspicion is that a Bayesian system can satisfy any two more easily than all three.

## Why It Looks Promising

This is the natural home for the catch-all interaction idea. If new explanatory bridges are discovered, then what was previously treated as residual mass in one local space may have to be reallocated into a neighboring domain. That threatens locality. But if the system refuses such spillover to preserve locality, it becomes too rigid to learn cross-domain structure. If it allows the spillover freely, earlier credences may become unstable under model expansion.

The `House` examples are useful here. In `Detox`, an apparently local disease update eventually becomes an environmental/toxicological update. In `Airborne`, the live model must widen to include a hidden building-level mechanism. The epistemic system needs to widen in the right cases without making every ordinary symptom a trigger for global belief revision.

## Strongest Bayesian Reply

The strongest reply is some version of:

- preserve local ratios among already-modeled hypotheses,
- represent openness through a catch-all or awareness-growth rule,
- let model expansion reallocate only the relevant residual mass,
- and insist that truly unrelated domains remain uncoupled unless the model says otherwise.

This is a real reply. The pressure point is whether Bayesianism itself determines when domains are "truly unrelated" and which residual mass is relevantly shared.

The current local toy work sharpens this. The cleanest surviving escape is now:

- **ratio-locality among old hypotheses**.

What the toy lemma kills is not every possible locality notion, but the stronger and more intuitive ones:

- absolute stability of old local hypotheses,
- bounded multiplicative shrinkage,
- and any positive lower-bound on retained old-block mass.

So the dispute is now better posed:

- the Bayesian can preserve comparative local structure,
- but not robust absolute local confidence.

## Theorem-Friendly or Dilemma-Friendly?

This looks like the most promising **theorem-friendly** candidate of the four, provided we keep the model small.

A toy result might show:

- if two local spaces share a higher-order residual mass,
- and if expansion turns part of that mass into an explicit cross-domain hypothesis,
- then preserving both strong locality and strong prior stability is impossible.

Even a clean impossibility for a simplified finite model would be valuable.

## Useful Toy Example

Space 1: medical explanations for cough.  
Space 2: environmental explanations for cough.  
Shared residual: "some uncaptured mechanism linking symptoms and surroundings."

At time `t1`, the medical model is used locally.  
At time `t2`, evidence of mold or a house-wide toxin appears.  
At time `t3`, the environmental bridge becomes explicit.

Question: can the system both keep earlier medical credences stable and properly widen to the new bridge without violating locality?

## Internal Leads

- [papers/catch-all-collapse/paper/05-connections.md](/home/xertrov/src/bayesian-inconsistencies/papers/catch-all-collapse/paper/05-connections.md)
- [future-ideas/idea-hypothesis-space-for-what.md](/home/xertrov/src/bayesian-inconsistencies/future-ideas/idea-hypothesis-space-for-what.md)
- [future-ideas/idea-hypothesis-space-winner-reversal.md](/home/xertrov/src/bayesian-inconsistencies/future-ideas/idea-hypothesis-space-winner-reversal.md)

## Literature Leads

- Wenmackers and Romeijn (2016), *New Theory about Old Evidence*
- Williamson (2003), *Bayesianism and Language Change*
- Mahtani (awareness growth)
- open-minded Bayesianism / awareness-revision literature

## Current Judgment

This remains the strongest candidate for a genuinely new result in the project. The branch now has a real toy lemma, and the next pressure point is to show that the surviving ratio-locality escape is too weak to save the ordinary locality intuition.
