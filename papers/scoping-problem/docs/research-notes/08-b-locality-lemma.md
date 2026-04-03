# B Locality Lemma

This note upgrades the toy model from [07-b-toy-model-locality-expansion.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/docs/research-notes/07-b-toy-model-locality-expansion.md) into a cleaner lemma with an explicit locality axiom.

## Setup

Use the same refined-space model:

- old local hypotheses: `M1`, `M2`
- old local catch-all: `C`
- refinement of `C` into `E + R`

After cough evidence `c`:

```text
P(M1 | c) = p1
P(M2 | c) = p2
P(C  | c) = pc
```

with `p1, p2, pc > 0` and `p1 + p2 + pc = 1`.

After refinement:

```text
P(E | c) = alpha * pc
P(R | c) = (1 - alpha) * pc
```

for some `alpha` in `(0, 1]`.

Then the agent receives new-domain evidence `h` with likelihoods:

```text
P(h | E)  = 1
P(h | M1) = delta
P(h | M2) = delta
P(h | R)  = delta
```

where `delta` is in `(0, 1)`.

## Strong Locality Axiom

Call the update rule **epsilon-local** for old hypotheses if there exists an `epsilon > 0` such that, for every later piece of evidence `h` that is primarily about the newly explicit neighboring domain,

```text
|P(Mi | c, h) - P(Mi | c)| <= epsilon
```

for each old local hypothesis `Mi`.

This is deliberately strong. It captures the natural thought:

> if later evidence is really about the newly introduced neighboring domain, then previously local hypotheses should remain approximately stable.

The question is whether any nontrivial such locality can survive refinement plus standard Bayesian updating.

## Lemma

Fix any `alpha > 0` and any old local hypothesis `Mi` with `pi > 0`.

For every `epsilon < pi`, there exists a `delta > 0` such that after refining the catch-all and updating on `h`,

```text
|P(Mi | c, h) - P(Mi | c)| > epsilon.
```

Equivalently: no nontrivial epsilon-locality principle can hold uniformly for the old local hypotheses once the refinement gives positive mass to a newly explicit neighboring-domain hypothesis and the agent later receives sufficiently diagnostic evidence for it.

## Proof

From the toy model:

```text
P(Mi | c, h) = (pi * delta) / (alpha * pc + delta * (1 - alpha * pc)).
```

As `delta -> 0`,

```text
P(Mi | c, h) -> 0.
```

Therefore,

```text
|P(Mi | c, h) - P(Mi | c)| -> pi.
```

So for any `epsilon < pi`, choose `delta` small enough that

```text
P(Mi | c, h) < pi - epsilon.
```

Then:

```text
|P(Mi | c, h) - pi| = pi - P(Mi | c, h) > epsilon.
```

QED.

## Interpretation

This is not yet the full `B` trilemma. It is a one-direction impossibility:

- **stability under pure refinement** is preserved,
- **expandability** is preserved,
- **standard Bayesian updating** is preserved,
- but any nontrivial strong locality bound fails.

So the branching structure now looks like this:

1. If you want strong locality, you must weaken expansion, or damp cross-domain updating after expansion, or deny positive mass to the newly explicit hypothesis.
2. If you want honest expansion plus ordinary Bayesian updating, then locality must be weakened.

That is already a meaningful result.

## Which Locality Notions Survive?

The current lemma destroys several natural strong locality principles:

- **absolute epsilon-locality** for each old hypothesis,
- **bounded relative movement** for each old hypothesis,
- **positive lower-bound locality** for the total old local block.

All of these fail because the old local probabilities can be driven arbitrarily close to zero once the newly explicit neighboring-domain hypothesis receives sufficiently diagnostic support.

But one important weaker notion survives:

- **ratio-locality among old hypotheses**.

In the toy model, if

```text
P(h | M1) = P(h | M2) = delta,
```

then

```text
P(M1 | c, h) / P(M2 | c, h) = p1 / p2.
```

So although the absolute mass on the old local hypotheses collapses, their internal ratio is preserved.

This is the cleanest sophisticated Bayesian retreat:

> what should remain stable is not absolute local confidence, but only the comparative structure among the old hypotheses.

That retreat is real. The question is whether it is enough to save the intuitive locality picture that motivated branch `B`.

## Why Ratio-Locality Is Too Weak To Save Ordinary Locality

Ratio-locality preserves only the internal ordering or relative proportions among the old local hypotheses. It does **not** preserve what ordinary local reasoning seems to want:

- that the old local block retain substantial posterior mass,
- that neighboring-domain evidence leave previously local hypotheses approximately stable in absolute terms,
- or that the earlier local posterior remain a robust summary of the local situation.

If `P(M1 | c, h)` and `P(M2 | c, h)` both collapse toward zero while preserving their ratio, the agent can still say the local comparative structure survived. But this is a very weak sense of locality. It concedes that the old local model was only provisional and that later neighboring-domain evidence can effectively empty it out.

So the sharpened moral is:

- **strong locality is impossible** in the toy setting,
- **only comparative locality survives**,
- and comparative locality is too weak to vindicate the intuitive localist picture that ordinary Bayesian practice often suggests.

## Relation To B

The lemma does not prove that `locality`, `expandability`, and `prior stability` are jointly impossible under every formulation. But it does show that a natural and fairly strong locality principle cannot coexist with:

- positive-mass refinement,
- later strongly diagnostic neighboring-domain evidence,
- ordinary Bayesian updating.

This makes `B` much less slogan-like. We now have a concrete mechanism and a clean impossibility statement for one strong version of locality.

## Next Step

The next move is now more precise:

1. isolate ratio-locality as the strongest clean Bayesian escape,
2. show that bounded-relative and old-block locality fail along with absolute locality,
3. ask whether expectation-locality or threshold-locality can be defended without importing extra non-Bayesian structure.

That is exactly where `A` and `C` should pressure-test the repair.
