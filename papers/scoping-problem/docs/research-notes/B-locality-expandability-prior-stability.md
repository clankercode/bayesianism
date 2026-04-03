# B: Locality vs Expandability vs Prior Stability

## Tension

Ordinary reasoning seems to need three things:

- **Locality:** evidence usually updates nearby claims rather than everything at once
- **Expandability:** new explanatory bridges must be incorporable when discovered
- **Prior stability:** earlier credences should not be wildly destabilized simply because the space has been widened

The worry is that these pull against one another once catch-all residues and cross-domain interactions are made explicit.

## Why This Matters

If updates stay strictly local, the framework may be unable to absorb newly discovered links between domains. If the system is highly expandable, then new bridges can trigger reallocation of residual mass and previously local posteriors may no longer remain stable. If we insist on stability, expansion may become too conservative to track real discovery.

## Persistent-Cough / House Sketch

Start with a local medical frame for a cough:

- infection
- asthma
- allergy
- cancer

Later, new evidence or a new hypothesis introduces a bridge to:

- mold in the building
- workplace irritants
- medication side effects

Now the system must widen. But what happens to the earlier medical credences? If some of the medical catch-all mass was really a placeholder for environmental causes, then making those causes explicit should move probability. That threatens prior stability. If we suppress the shift to preserve stability, the expansion was not fully honest.

This is why `House` examples are useful: the practical diagnostic drama often consists precisely in discovering that an apparently local medical problem was never purely local.

## Strongest Bayesian Reply

The strongest reply is:

- use dynamic model expansion rules
- preserve ratios among old hypotheses where possible
- route new probability mass through catch-all decomposition or open-minded Bayesian update rules

This is stronger than a naive fixed-space Bayesianism. It says space change is manageable and need not destroy rational continuity.

The pressure point is whether these ratio-preserving or decomposition rules are uniquely justified rather than merely convenient conventions.

## Theorem-Friendly?

This branch looks the most promising for a **toy-formal result**.

Possible shape:

- show that under reasonable open-world assumptions, any nontrivial expansion rule must violate at least one of locality, expandability, or prior stability
- or show that keeping local posteriors invariant under expansion blocks certain genuine cross-domain learning

This may connect to winner-reversal and catch-all-collapse material already in the repo.

## Best Near-Term Deliverable

- a small toy model of cough + medical space + environmental catch-all
- compare three update rules:
  - strict locality
  - aggressive expansion
  - ratio-preserving catch-all decomposition
- track which desiderata each rule violates

## Key Questions

- Can a good stability notion be defined that is strong enough to matter but weak enough to survive expansion?
- Is "locality" really a normative requirement or only a pragmatic expectation?
- Does open-minded Bayesianism already answer this branch, or only postpone the harder version?
