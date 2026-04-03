# Joint-Satisfiability Matrix

This note gives a first-pass comparison between candidate Bayesian repair strategies and the current scoping constraints.

## Legend

- `P` = plausibly preserved
- `S` = plausibly sacrificed or weakened
- `R` = plausibly relocated into extra structure rather than solved internally
- `?` = unclear / depends on formulation

## Constraints

- `Open` = openness to unconceived alternatives
- `Scope` = principled scoping
- `Local` = locality of ordinary updates
- `Nonlocal` = nonlocal sensitivity when genuinely warranted
- `Expand` = expandability under theory / awareness growth
- `Stable` = prior stability / diachronic coherence
- `Noncirc` = non-circularity
- `Tractable` = tractability
- `Internal` = bare-Bayesian internality

## Matrix

| Repair strategy | Open | Scope | Local | Nonlocal | Expand | Stable | Noncirc | Tractable | Internal |
|---|---|---|---|---|---|---|---|---|---|
| Fixed-space Bayesianism | S | S | P | S | S | P | ? | P | P |
| Open-minded Bayesianism / catch-all refinement | P | R | ? | ? | P | ? | ? | ? | S |
| Objective Bayes / causal graph package | ? | R | P | P | ? | ? | S | ? | S |
| Hierarchical Bayes over model / relevance spaces | P | R | ? | P | P | ? | S | S | S |
| Fully global integrated model | P | ? | S | P | P | ? | S | S | S |
| Practical modular local models | S | ? | P | S | ? | P | ? | P | S |

## Reading the Matrix

### Fixed-space Bayesianism

This is strongest on locality, tractability, and formal neatness, but only by sharply limiting openness and expandability. It looks least able to handle the motivating scoping problem.

### Open-minded Bayesianism

This is the most natural reply to the hypothesis-space problem. It preserves some openness and some expandability, but the main question is whether it genuinely *solves* scoping or merely manages refinement after the relevant new hypotheses are already on the table.

### Objective Bayes / causal graphs

This is probably the strongest reply on principled relevance, because it routes evidential impact through explicit structure. But that structure seems to carry a large amount of preloaded causal knowledge, which is why `Scope` is currently marked `R` rather than `P`.

### Hierarchical Bayes over model or relevance spaces

This is the natural "go up a level" move. It helps with openness and expansion in principle, but it appears to relocate the problem into hyperpriors over spaces, graphs, or relevance mappings, while also threatening tractability.

### Fully global integrated model

This is the cleanest answer to the modularity worry: deny that there are really separate local models at the fundamental level. The cost is tractability, and possibly locality as an everyday normative ideal.

### Practical modular local models

This best captures real scientific and diagnostic practice, and it does well on locality and usability. But it appears weakest on openness and nonlocal sensitivity, and it may inherit hidden coherence problems once overlapping catch-alls or awareness growth are admitted.

## Current Pressure Points

The matrix suggests four especially strong live questions:

1. Can any repair get `Scope` to `P` without also pushing `Noncirc` to `S`?
2. Can any repair get both `Open` and `Tractable` to `P` without relocating scoping into external model design?
3. Can any repair get both `Local` and `Nonlocal` to `P` while also keeping `Stable` above `?`?
4. Does every serious repair drive `Internal` from `P` to `S`, turning Bayesianism into a coherence-preserving back end inside a larger epistemic package?

## Immediate Use

This matrix should guide the next stage of work:

- `B` tests the `Local` / `Expand` / `Stable` cluster.
- `C` tests the `Scope` / `Noncirc` / `Internal` cluster.
- `A` pressure-tests `Open` / `Scope` / `Tractable`.
- `D` tests whether `Local` and `Global coherence` can coexist without a large integrated model.
