# B Toy Model: Locality Failure Under Expansion

This note develops a small finite model for branch `B`:

- locality,
- expandability,
- prior stability.

The result is not yet a full theorem for the whole paper, but it is the first clean proof-shaped object in the workspace.

## Setup

At time `t1`, the agent reasons in a local medical space:

- `M1`: infection
- `M2`: asthma / allergy
- `C`: local catch-all ("some other medically framed cause")

After observing a persistent cough `c`, the agent has posterior:

- `P(M1 | c) = p1`
- `P(M2 | c) = p2`
- `P(C | c) = pc`

with `p1, p2, pc > 0` and `p1 + p2 + pc = 1`.

At time `t2`, the agent expands the space by refining part of the catch-all into an explicit environmental hypothesis:

- `E`: environmental cause (e.g. mold / shared toxin / HVAC contamination)
- `R`: residual remainder of the old catch-all

with

- `P(E | c) = alpha * pc`
- `P(R | c) = (1 - alpha) * pc`

for some `alpha` in `(0, 1]`.

This captures **expandability** while preserving **stability under pure refinement**:

- `P(M1 | c)` and `P(M2 | c)` are unchanged merely because the space was refined.

At time `t3`, the agent receives a new piece of environmental evidence `h`, such as:

- symptoms worsen only at home,
- multiple residents are affected,
- mold is discovered in the walls.

Assume `h` is strongly diagnostic for `E`, but not for the already-modeled medical hypotheses:

- `P(h | E) = 1`
- `P(h | M1) = delta`
- `P(h | M2) = delta`
- `P(h | R) = delta`

where `delta` is small and positive.

This is the simplest version of "the new evidence is about the newly explicit domain."

## Proposition

Under the setup above, after updating on `h` in the refined space:

```text
P(M1 | c, h) = (p1 * delta) / (alpha * pc + delta * (1 - alpha * pc))
P(M2 | c, h) = (p2 * delta) / (alpha * pc + delta * (1 - alpha * pc))
P(E  | c, h) = (alpha * pc) / (alpha * pc + delta * (1 - alpha * pc))
```

Therefore, for any `alpha > 0` and any `p1, p2 > 0`,

```text
lim_(delta -> 0) P(M1 | c, h) = 0
lim_(delta -> 0) P(M2 | c, h) = 0
lim_(delta -> 0) P(E  | c, h) = 1
```

So once the expansion gives positive explicit mass to `E`, sufficiently diagnostic new-domain evidence can drive the old local medical hypotheses arbitrarily close to zero.

## Proof Sketch

The denominator is:

```text
Z = p1 * delta + p2 * delta + (alpha * pc) * 1 + ((1 - alpha) * pc) * delta
  = alpha * pc + delta * (1 - alpha * pc)
```

Divide each numerator by `Z`. Since `alpha * pc > 0`, we have:

```text
P(Mi | c, h) = (pi * delta) / Z -> 0
P(E  | c, h) = (alpha * pc) / Z -> 1
```

as `delta -> 0`.

No sophisticated machinery is required. The result is just Bayes on a refined space.

## What It Shows

This does **not** prove that Bayesianism is incoherent. It shows something narrower and more useful:

If we require all three of the following,

1. **Stability under pure refinement**:
   refining the catch-all into `E + R` should not itself disturb already-formed posteriors,
2. **Genuine expandability**:
   the new explicit hypothesis `E` gets positive mass,
3. **Standard updating in the refined space**:
   later evidence about `E` is allowed to update normally,

then there is no strong locality guarantee for old local hypotheses. New-domain evidence can force arbitrarily large absolute changes in the old local posterior masses.

So any strong principle like

> "Evidence primarily about a newly introduced neighboring domain should leave previously local hypotheses nearly unchanged"

is incompatible with full-strength expandability plus stability-under-refinement.

## Why This Matters For B

This gives a concrete version of the `B` pressure:

- If you want **locality**, you need to stop or damp these large spillovers.
- If you want **expandability**, you must allow `E` to take real posterior mass once the bridge is discovered.
- If you want **prior stability**, you naturally want refinement alone to leave earlier local posteriors untouched.

The toy model shows that after refinement, later evidence can still destroy locality. That does not yet yield the whole trilemma, but it gives the core mechanism.

## Best Current Interpretation

The honest conclusion is not:

> locality, expandability, and prior stability are logically impossible in every sense.

The honest conclusion is:

> any sufficiently strong locality principle fails once refinement assigns positive mass to a newly explicit cross-domain hypothesis and the agent later receives strongly diagnostic evidence for it.

That is already enough to pressure sophisticated Bayesian repairs.

## Pressure On Bayesian Replies

The strongest reply is to weaken locality:

- only relative ratios among old hypotheses should remain stable,
- absolute probabilities are allowed to fall when a newly explicit hypothesis is confirmed.

That reply is serious. But it concedes an important point:

- the old local posterior was not stable in the intuitive everyday sense,
- and "local reasoning" was only provisional because the neighboring domain had been hidden inside the catch-all.

This is exactly the sort of pressure the larger paper wants.

## Next Step

Two immediate directions:

1. Strengthen the note into a formal lemma with explicit locality axioms.
2. Build a variant with two neighboring local models and overlapping residual mass, which would connect this result to branch `D`.
