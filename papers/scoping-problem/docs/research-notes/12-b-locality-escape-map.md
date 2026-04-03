# B Locality Escape Map

This note records the current state of the main Bayesian escape routes from the locality lemma in [08-b-locality-lemma.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/docs/research-notes/08-b-locality-lemma.md).

The key question is no longer whether *some* locality notion survives. It does. The question is:

> which locality notions survive, and are they strong enough to save the ordinary intuitive locality picture that motivated branch `B`?

## Locality Notions

### 1. Absolute epsilon-locality

For each old local hypothesis `Mi`, require:

```text
|P(Mi | c, h) - P(Mi | c)| <= epsilon
```

for all later neighboring-domain evidence `h`.

**Status:** destroyed by the current lemma.

As the new-domain evidence becomes sufficiently diagnostic, each old local hypothesis can be driven arbitrarily close to zero.

### 2. Bounded Relative Movement

Require that each old local hypothesis retain at least a fixed multiplicative fraction of its earlier mass.

**Status:** destroyed.

Since `P(Mi | c, h) -> 0` in the toy model, the shrinkage can be arbitrarily severe.

### 3. Old-Block Locality

Require the total old local mass

```text
P(M1 | c, h) + P(M2 | c, h)
```

to remain above some fixed positive lower bound.

**Status:** destroyed.

The total old-block mass also goes to zero.

### 4. Ratio-Locality

Require only that the ratios among old local hypotheses remain stable:

```text
P(M1 | c, h) / P(M2 | c, h) = P(M1 | c) / P(M2 | c).
```

**Status:** survives in the toy model, provided the new evidence treats the old local hypotheses symmetrically.

This is currently the cleanest sophisticated Bayesian retreat.

### 5. Expectation-Locality

Allow large pointwise spillovers, but require expected disturbance to remain bounded over some restricted evidence distribution.

**Status:** unresolved.

This may be defensible, but only by importing assumptions about what kinds of later evidence count as typical or admissible.

### 6. Threshold-Locality

Allow major spillover only once evidence crosses some relevance threshold.

**Status:** possible escape, but only by introducing a thresholding rule.

The pressure point then becomes: what fixes the threshold, and is that threshold a Bayesian deliverance or extra structure?

## Current Best Reading

The strongest locality notions that ordinary reasoning seems to want do **not** survive:

- absolute stability of old local hypotheses,
- bounded relative shrinkage,
- preservation of substantial old-block mass.

What does survive cleanly is only:

- **comparative locality** among old hypotheses.

That is, the old local hypotheses may keep their internal ordering or ratio even while their absolute probabilities collapse.

## Why This Matters

This sharpens the main branch-`B` dialectic.

The paper no longer needs to argue vaguely that "locality fails." It can now say:

1. strong locality fails in a precise sense,
2. the best Bayesian escape is ratio-locality,
3. ratio-locality is too weak to save the everyday idea that neighboring-domain evidence should leave the earlier local posterior largely intact.

So the live dispute is no longer whether *some* formal trace of locality survives. It is whether the surviving trace is epistemologically substantial enough to count as the kind of locality ordinary Bayesian practice implicitly relies on.

## Pressure On Bayesian Replies

The sophisticated Bayesian can now say:

> absolute confidence was never what mattered; comparative structure among the old local hypotheses is what should remain stable.

This is a serious move. But it has costs:

- it concedes that the old local block can effectively empty out,
- it concedes that the earlier local posterior was provisional in a strong sense,
- and it weakens locality into something much closer to comparative ordering than robust local confidence.

That may still be a defensible Bayesian position. But it is a very different position from the intuitive localist picture that motivated the branch.

## Best Next Target

The next proof-shaped target should be:

> No expansion rule satisfying positive-mass refinement, standard Bayesian updating, and any nontrivial lower-bound locality condition on old absolute mass can hold uniformly.

That would sharpen the current lemma into a broader impossibility statement while isolating ratio-locality as the clean surviving escape.

## Connection To A And C

- `A` should pressure-test whether expectation-locality or threshold-locality simply reintroduce extra-formal structural restrictions.
- `C` should pressure-test whether the very choice of which locality notion matters is itself driven by external explanatory judgment rather than by Bayesianism alone.
