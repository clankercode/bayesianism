# D Overlapping Residual Embedding Note

This note gives a minimal finite model for branch `D`:

- modular Bayesian practice,
- global coherence,
- overlapping residual mass.

The aim is not a sweeping nonlocality theorem. It is a small non-uniqueness result showing that apparently reasonable local posteriors need not determine a unique global embedding once a shared hidden mechanism is admitted.

## Global State Space

Consider six mutually exclusive global states:

- `M1`: ordinary medical cause 1
- `M2`: ordinary medical cause 2
- `H1`: ordinary housing/environmental cause 1
- `H2`: ordinary housing/environmental cause 2
- `X`: shared hidden cross-domain cause
- `R`: residual remainder

You can think of `X` as something like mold/HVAC contamination that belongs neither wholly inside a narrow medical frame nor wholly inside a narrow housing frame.

## Two Local Models

### Medical local partition

The local medical model uses:

- `M1`
- `M2`
- `C_M = H1 ∪ H2 ∪ X ∪ R`

### Housing local partition

The local housing/environment model uses:

- `H1`
- `H2`
- `C_H = M1 ∪ M2 ∪ X ∪ R`

Suppose the local posteriors are:

```text
P_M(M1) = 0.35
P_M(M2) = 0.25
P_M(C_M) = 0.40

P_H(H1) = 0.20
P_H(H2) = 0.10
P_H(C_H) = 0.70
```

These are perfectly consistent as local summaries.

## Non-Unique Global Embeddings

A global distribution over

```text
(M1, M2, H1, H2, X, R)
```

must satisfy:

```text
H1 + H2 + X + R = 0.40
M1 + M2 + X + R = 0.70
```

Given `M1 = 0.35`, `M2 = 0.25`, `H1 = 0.20`, and `H2 = 0.10`, both conditions reduce to:

```text
X + R = 0.10.
```

So there are infinitely many global embeddings compatible with the same local posteriors.

For example:

### Embedding A

```text
M1 = 0.35
M2 = 0.25
H1 = 0.20
H2 = 0.10
X  = 0.10
R  = 0.00
```

### Embedding B

```text
M1 = 0.35
M2 = 0.25
H1 = 0.20
H2 = 0.10
X  = 0.02
R  = 0.08
```

Both induce exactly the same medical and housing local posteriors.

## Proposition

The pair of local posteriors does not uniquely determine the mass assigned to the shared hidden cross-domain cause `X`.

So modular local Bayesian practice is compatible with multiple, materially different global epistemic states.

## Why This Matters

Now suppose the agent receives new evidence `h` that is diagnostic for `X`:

```text
P(h | X) = 1
P(h | s) = delta
```

for every other global state `s != X`, where `delta` is small.

Then the posterior of `X` differs sharply across embeddings:

```text
P_A(X | h) = X_A / (X_A + delta * (1 - X_A))
P_B(X | h) = X_B / (X_B + delta * (1 - X_B)).
```

Since `X_A != X_B`, the two global posteriors differ even though the pre-update local posteriors were identical.

So local modular summaries alone are not enough to determine a unique globally coherent update once shared hidden residual structure is allowed.

## Interpretation

This is the cleanest cautious result for `D` so far:

- not "everything updates everything else,"
- not "Bayesianism is inconsistent,"
- but:

> local posteriors over different partitions need not determine a unique global epistemic state when their catch-alls overlap through a shared hidden mechanism.

That means modular practice either:

1. tolerates non-uniqueness at the global level, or
2. requires additional coupling assumptions not contained in the local posteriors themselves.

Either way, the modular/global boundary is doing substantive work.

## Connection To B

This complements branch `B`.

- `B` shows that once refinement makes a neighboring-domain hypothesis explicit, later evidence can destroy strong locality for old local hypotheses.
- `D` shows that if local models hide a shared cross-domain mechanism in their respective catch-alls, then the local summaries do not uniquely determine how the global state should react when that mechanism becomes salient.

Together they push toward a cautious nonlocality thesis:

> open-world Bayesian reasoning cannot assume that modular local posteriors compose uniquely once cross-domain residual overlap is admitted.

## Next Step

The natural next move is to make the non-uniqueness concrete with a small script and then ask whether any natural coupling constraint restores uniqueness without simply smuggling in the global structure by hand.
