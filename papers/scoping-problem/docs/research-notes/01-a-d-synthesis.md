# A-D Synthesis

This note summarizes the current status of the four candidate tensions after the
first exploratory pass and the first local proof-shaped results.

## Snapshot

- `A` looks strongest as a **complexity-backed trilemma** about open-world
  scoping rather than as a clean standalone theorem.
- `B` now has the strongest proof-shaped result in the workspace: a **locality
  failure lemma** for expansion with positive-mass refinement.
- `C` remains the **safest criticism-resistant structural backbone** and still
  looks like the branch most likely to survive if the stronger trilemmas are
  weakened.
- `D` now has a concrete **non-unique global embedding** result under
  overlapping residual mass. Its correct form remains cautious rather than
  grandiose.

## Branch-by-Branch Assessment

## A: Openness vs Principled Scoping vs Tractability

### Current promise

High. This is a clean shape and naturally connects the new scoping project to:

- unconceived alternatives,
- open-minded Bayesianism,
- computational burden,
- hierarchical and model-selection replies.

### Best use

Likely a **supporting trilemma with a complexity-theoretic backbone**. It is
useful as a repair-pressure branch: whenever a Bayesian response to `B` or `C`
says "just widen the space" or "just consider richer relevance structures,"
`A` asks whether the widened procedure remains open, principled, and tractable.

### Current risk

The argument can drift into general bounded-rationality territory unless kept
tightly tied to the question of what the Bayesian framework itself supplies.

### Current upgrade

The strongest current formulation is conditional rather than absolute:

> for sufficiently expressive bridge spaces, any tractable scoping rule must be
> incomplete or bias-loaded.

That is weaker than a universal impossibility theorem, but stronger than a
mere slogan.

## B: Locality vs Expandability vs Prior Stability

### Current promise

Very high. This branch appears to connect most directly with:

- catch-all decomposition,
- awareness growth,
- hypothesis-space refinement,
- winner-reversal style instability,
- the ordinary/scientific examples the paper wants to use.

### Best use

Strong candidate for the **central trilemma** of the project. It is concrete,
example-friendly, and structurally close to existing repo work.

The local proof-shaped work has now improved its status further:

- [07-b-toy-model-locality-expansion.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/docs/research-notes/07-b-toy-model-locality-expansion.md)
- [08-b-locality-lemma.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/docs/research-notes/08-b-locality-lemma.md)

The key result is not the whole trilemma yet, but a real impossibility for one
strong locality principle.

### Current risk

The strongest Bayesian reply is fairly sophisticated here. Open-minded
Bayesianism and ratio-preserving refinement may soften the blow in simple toy
cases. The branch will need careful handling of what "stability" really means.

### Current upgrade

We now have a clean mechanism:

- refinement can preserve old posteriors at `t2`,
- but later evidence targeted at the newly explicit neighboring-domain
  hypothesis can drive the old local hypotheses arbitrarily close to zero,
- so strong locality fails under positive-mass refinement plus ordinary
  updating.

This is the first branch that has moved from "promising" to "locally
demonstrated."

## C: Non-Circularity vs Accurate Scoping

### Current promise

Very high. This is the cleanest conceptual line and the one least dependent on
controversial nonlocality claims.

### Best use

Strong candidate for the **core criticism-resistant dilemma**. Even if the more
ambitious trilemmas fail, this branch likely survives as an important result.

### Current risk

A Bayesian can retreat to modesty: Bayes was never meant to discover relevance
from scratch. That reply does not dissolve the pressure, but it may change the
paper from a failure claim into an incompleteness claim.

### Current role after B

The new `B` result actually increases the importance of `C`. The obvious
Bayesian response to `B` is:

> just widen the model when the bridge becomes visible.

`C` is the branch that asks what makes the bridge "visible" in the first place,
and whether the system already needs the explanatory structure it was supposed
to be learning. So `C` remains the best backbone even though `B` is currently
the best theorem candidate.

## D: Modular Bayesian Practice vs Global Coherence

### Current promise

Moderate-to-high, with the important caveat that the strong slogan must remain
qualified.

### Best use

Best framed as a **nonlocality-under-shared-residual-mass** thesis:

> In open-world Bayesian reasoning, evidence can produce nonlocal confidence
> shifts across apparently separate domains when those domains share residual
> uncertainty, catch-all mass, or awareness-growth dynamics; Bayesianism does
> not by itself determine when such coupling is warranted.

### Current risk

This branch is easiest to overstate. If phrased too globally, a Bayesian can
answer by insisting on sparse coupling and carefully structured global models.

### Current upgrade

We now have a concrete finite model:

- [09-d-overlapping-residual-embedding.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/docs/research-notes/09-d-overlapping-residual-embedding.md)

The result is cautious but real: the same local modular posteriors can be
compatible with multiple global embeddings once overlapping residual mass is
allowed. That is enough to support a serious modularity/global-coherence
pressure point without overclaiming universal nonlocality.

## Current Ranking

If the paper had to prioritize today:

1. `B` as the strongest theorem candidate
2. `C` as the safest backbone
3. `A` as the best repair-pressure trilemma
4. `D` as the cautious catch-all payoff branch

## Suggested Next Steps

1. Use `08-b-locality-lemma.md` as the first formal anchor.
2. Sharpen `C` so it explicitly explains why the `B` widening move is not
   dialectically free.
3. Use `A` to pressure-test any Bayesian repair proposed for `B` or `C`.
4. Extend `D` from non-unique embedding toward a coupling-condition question:
   what extra assumptions would make the global embedding unique, and are those
   assumptions Bayesian or extra-formal?
