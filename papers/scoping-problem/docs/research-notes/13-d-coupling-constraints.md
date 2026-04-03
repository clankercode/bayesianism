# D Coupling Constraints

This note examines the obvious response to [09-d-overlapping-residual-embedding.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/docs/research-notes/09-d-overlapping-residual-embedding.md):

> perhaps the global embedding becomes unique once we impose a natural coupling constraint.

The question is not whether uniqueness can ever be restored. Of course it can. The question is:

> what must be added to restore it, and is that addition an innocent consequence of Bayesianism, or exactly the sort of extra structure this project says is doing the real work?

## Reminder of the Non-Uniqueness

In the toy model, the local posteriors determine:

```text
X + R = 0.10
```

but do not determine `X` and `R` separately.

So there are infinitely many global embeddings compatible with the same local summaries.

## Candidate Uniqueness-Restoring Constraints

### 1. Disjointness by Fiat

Impose:

```text
X = 0.
```

Equivalently: deny that the medical and housing catch-alls overlap through a shared hidden mechanism.

### Effect

This restores uniqueness immediately.

### Cost

It simply rules out the very kind of cross-domain mechanism the branch is meant to study. So it is not a neutral repair. It restores uniqueness by stipulation rather than by learning.

## 2. Full Global Ontology + Direct Prior on X

Build the fully explicit global state space from the outset and assign a prior directly to `X`.

### Effect

Uniqueness is restored, because `X` is no longer underdetermined by the local summaries.

### Cost

This is the strongest honest Bayesian reply, but it concedes the main point:

- the global structure had to be specified in advance,
- the local posteriors were never sufficient on their own,
- modular reasoning was only an approximation to a richer model that had to be supplied externally.

This is less a rescue of modular practice than a retreat to a globally specified model.

## 3. Symmetry / Equal-Split Rule

Impose a convention such as:

```text
X = R = 0.05.
```

or more generally: split the underdetermined residual mass evenly across the admissible hidden states.

### Effect

This produces a unique embedding.

### Cost

The rule is arbitrary unless independently justified. Why equal split rather than 90/10, 10/90, or entropy-based weighting over a richer space? The Bayesian machinery does not by itself privilege this decomposition.

## 4. Maximum-Entropy Allocation

Treat `X` and `R` as an explicit two-cell partition subject only to:

```text
X + R = 0.10,
```

then choose the maximum-entropy allocation:

```text
X = R = 0.05.
```

### Effect

This restores uniqueness.

### Cost

This is more principled than equal split by fiat, but it still requires:

- a prior decision that `X` and `R` are the relevant cells,
- a parameterization in which entropy maximization is applied,
- and acceptance that the missing global structure should be completed by an objective-Bayesian default rather than by evidence.

So the uniqueness comes from an added completion principle, not from the local posteriors themselves.

## 5. Coupling Parameter / Hierarchical Constraint

Introduce a coupling parameter `lambda` governing how much of the shared residual should be assigned to `X` rather than `R`.

### Effect

If `lambda` is fixed, uniqueness is restored. If `lambda` has a hyperprior, the underdetermination is relocated upward rather than eliminated.

### Cost

This is exactly the kind of "go up a level" repair the project already treats with suspicion. It may be useful in practice, but it does not show that the original local summaries were sufficient.

## 6. Empirical Coupling Constraint

Use extra evidence specifically about cross-domain coupling to estimate `X`.

### Effect

This is the most compelling empirical repair. With enough coupling evidence, the embedding can become better constrained.

### Cost

This does not undercut the original point. It confirms it:

- the local summaries alone were not enough,
- additional cross-domain evidence and modeling were needed,
- the uniqueness came from expanding the epistemic system, not from the original modular local posteriors.

## Current Judgment

So far, every uniqueness-restoring move falls into one of three types:

1. **forbid overlap by fiat,**
2. **supply richer global structure in advance,**
3. **add a completion principle or higher-level parameter that relocates the underdetermination.**

None of these is a cheap rescue of modular local Bayesian practice.

## Best Current Moral For D

The right conclusion is not:

> uniqueness can never be restored.

The right conclusion is:

> uniqueness is not determined by the modular local posteriors themselves. It must be restored, if at all, by additional structure: ontological, empirical, or completion-theoretic.

That is exactly the kind of pressure branch `D` was meant to identify.

## Connection To C

This strengthens the role of `C`.

If uniqueness requires richer cross-domain structure, then the central question becomes:

- when should the reasoner posit that richer structure,
- when should the local models be treated as overlapping,
- and on what basis should that coupling be introduced?

Those are scoping questions. So `D` feeds directly back into `C`.

## Next Step

The next good move would be to add one short appendix-style note comparing:

- disjointness by fiat,
- max-entropy completion,
- hierarchical coupling,
- and empirical coupling,

then mark which ones preserve modularity, which ones merely simulate it, and which ones simply abandon it.
