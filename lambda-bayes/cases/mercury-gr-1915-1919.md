# Mercury / GR Late-1915 Dossier

## Status

Historical dossier `v0.1`.

This note is no longer just a blank scaffold. It now fixes a provisional historical slice and records a small source-backed hypothesis roster.

What is checked already:

- the threshold algebra
- the sample interval arithmetic carried over from prior work
- the late-1915 time-slice choice against source material
- the distinction between sourced historical claims and current modeling inferences

What is not yet checked:

- sourced numerical priors
- the domain-constrained catch-all band for gravity theories
- whether the first-pass relativistic competitor bucket should be only `Nordstrom` or a broader family

## Time Slice

Working default: `late November 1915`.

More precisely:

- after Einstein's Mercury paper had been submitted and published
- before the 1919 eclipse results transformed the public and scientific standing of GR

Why this is the best first slice:

- it isolates the old-evidence structure cleanly
- it avoids contaminating Mercury with later GR prestige
- it still allows nonzero weight on live relativistic competitors

Source-backed reason:

- the Einstein Papers Project notes that Einstein's Mercury paper was published on `25 November 1915`, after being submitted a week earlier, and before the final field equations paper of the same date
- this makes late November 1915 the cleanest first update point for a historically informed agent who has just learned that Einstein's theory explains the already-known anomaly

Expected later refinement:

- split the broader Mercury story into:
  - `late-1915 Mercury as old evidence`
  - `post-1919 Mercury in the shadow of eclipse confirmation`

## Root Question

How robust was Mercury's anomalous perihelion precession as confirmation for General Relativity once unconceived alternatives are represented explicitly?

## Formal Setup

Let:

- `H_GR`: General Relativity
- `H_NM`: Newtonian astronomical-repair family
- `H_IL`: inverse-law modification family
- `H_NR`: Nordstrom-style relativistic competitor
- `H_c`: unconceived gravity theories outside the live conceived space

Let:

- `p_i = P(H_i)`
- `u = P(H_c)`
- `ell_i = P(E | H_i)`
- `q = P(E | H_c)`
- `D = sum_i ell_i p_i`

Then:

`P(H_i | E) = ell_i p_i / (D + u q)`

and robust confirmation of `H_GR` above threshold `t` requires:

`ell_GR p_GR / (D + u q) > t` for all admissible `q`.

For unconstrained `q in [0, 1]`, this becomes:

`ell_GR p_GR / (D + u) > t`

and for `t = 0.5`:

`u < 2 ell_GR p_GR - D`

## Why This Case Is High Yield

- canonical confirmation episode
- directly tied to old evidence
- historically rich enough to reconstruct prior constraints
- simple enough to compute transparently
- the strongest objection is already clear:
  unconceived gravity theories are not arbitrary, so the catch-all should be constrained

## Historical Baseline

Source-backed historical claims used in this note:

- by the mid-1890s, the unexplained Mercury discrepancy was already being discussed in terms of at least two broad explanation families:
  unknown intra-Mercurial matter and deviations from the inverse-square law
- the modern canonical residual is about `43 arcseconds per century`
- in late 1915, Einstein had produced a successful Mercury calculation but had not yet received the later empirical boost from the eclipse result
- relativistic competitors had not vanished: Nordstrom's theory had been treated by Einstein as the main competitor to his own theory in 1913, and Norton reports evidence that it still had sympathizers in 1915

This is enough to justify a first-pass historical roster without pretending we already have exact community credences.

## Provisional Historical Hypothesis Roster

This roster is specific to the late-1915 slice and is intentionally coarse-grained.

### `H_GR`: Einstein's General Relativity

Reason to include:

- by late November 1915 it had a concrete Mercury success and must be an explicit live option

### `H_NM`: Newtonian astronomical-repair family

This bucket includes:

- Vulcan-style explanations
- rings of planetoids or intra-Mercurial matter
- nearby matter-based astronomical repairs

Reason to include:

- these are explicitly part of the historical problem background and should not be hidden in the catch-all

### `H_IL`: inverse-law modification family

This bucket includes:

- Hall/Newcomb-style departures from the inverse-square law
- other nearby modified-force-law repairs that were conceived well before Einstein's final theory

Reason to include:

- source material shows that modified-law proposals were treated as a distinct explanatory family, not merely as "unknown matter"

### `H_NR`: Nordstrom-style relativistic competitor

Reason to include:

- Einstein treated Nordstrom's theory as the main competitor to his own in 1913
- Norton reports that the theory still had sympathizers through 1915 and beyond
- it should therefore receive explicit prior mass in a late-1915 reconstruction instead of being buried in `H_c`

### Catch-all

`H_c` should be read narrowly, not as "all logically possible theories," but as:

> unconceived gravity theories outside the live late-1915 space, subject at least to weak background physical constraints.

That narrower reading is important because the strongest adversarial objection is exactly that an unconstrained catch-all overstates the problem.

## Evidence

First-pass evidence target:

- `E = Mercury's anomalous perihelion precession is approximately 43 arcseconds per century`

Later refinements should distinguish:

- anomaly existence
- anomaly magnitude
- exact-fit quality relative to rival explanations
- the meta-evidence that Einstein's theory yields the result non-ad hoc

## Historical Prior Constraints

These are not yet numerical priors. They are source-informed constraints on any later numerical reconstruction.

### Sourced constraints

- `p_GR` must be nonzero and significant in late 1915 because GR had just scored the relevant explanatory success
- `p_NM` must be nonzero because matter-based Newtonian repairs were part of the long-standing live landscape
- `p_IL` must be nonzero because modified-force-law options were explicitly discussed as explanations of the discrepancy
- `p_NR` must be nonzero because Nordstrom remained a recognized relativistic alternative rather than a purely retrospective curiosity

### Current inferences from those constraints

These are inferences from the sources, not direct quotations from them:

- `p_GR` should not be modeled as near-certainty in late 1915
- `p_NR` should not be collapsed to zero
- a very large catch-all prior such as `u = 0.4` should be treated as a stress test, not as a baseline historical prior, unless stronger historical evidence for it is found
- some prior mass that older sketches buried in `H_c` should instead be reassigned to explicit conceived buckets such as `H_NM`, `H_IL`, and `H_NR`

## Numerical Scenarios

These are still modeling scenarios, not yet historically sourced priors.

They remain useful because they already show what kind of historical work matters.

They do **not** yet implement the full late-1915 bucket scheme above. They are inherited toy calculations used to verify the arithmetic and to show why the historical reconstruction matters.

### Scenario A: stress test from prior work

- `p_GR = 0.2`
- `p_N = 0.3`
- `p_V = 0.1`
- `u = 0.4`
- `ell_GR = 0.99`
- `ell_N = 0.01`
- `ell_V = 0.5`

Checked quantities:

- `ell_GR p_GR = 0.198`
- `D = 0.198 + 0.003 + 0.05 = 0.251`
- robust-0.5 threshold on `u` is `u < 0.145`

So with `u = 0.4`, robust confirmation above `0.5` fails.

Posterior interval for unconstrained `q in [0, 1]`:

- best case for `GR`: `0.198 / 0.251 = 0.7888446`
- worst case for `GR`: `0.198 / (0.251 + 0.4) = 0.3041475`

This reproduces the prior-work claim that the interval spans `0.5`.

Interpretation:

- this should now be read as a `stress test`, not as a historical baseline

### Scenario B: illustrative lower-catch-all scenario

- `p_GR = 0.2`
- `p_N = 0.65`
- `p_V = 0.05`
- `u = 0.1`
- `ell_GR = 0.99`
- `ell_N = 0.01`
- `ell_V = 0.5`

Checked quantities:

- `ell_GR p_GR = 0.198`
- `D = 0.198 + 0.0065 + 0.025 = 0.2295`
- robust-0.5 threshold on `u` is `u < 0.1665`

So with `u = 0.1`, robust confirmation above `0.5` survives even under unconstrained `q`.

Posterior interval:

- best case for `GR`: `0.198 / 0.2295 = 0.8627451`
- worst case for `GR`: `0.198 / (0.2295 + 0.1) = 0.6009105`

This supports the adversarial-review complaint that the original example may have used a loaded catch-all prior.

Interpretation:

- this is still illustrative, but it is closer to the kind of lower-`u` scenario the historical reconstruction may eventually support

## Immediate Modeling Lessons

Already checked:

- the result is highly sensitive to `u`
- this sensitivity is not a mathematical error; it is the point of the case
- a single stylized example is not enough because bucket choice and prior selection can dominate the conclusion
- late-1915 modeling should not collapse all non-GR alternatives into one Newtonian bucket or into `H_c`

Expected but not yet established:

- a constrained catch-all band `q in [q-, q+]` should narrow the interval materially
- Mercury may still remain fragile or robust depending on how tight those constraints really are

## Domain-Constrained Catch-All Sketch

The next version should replace unconstrained `q in [0, 1]` with a constrained band.

Candidate sources of constraint:

- weak-field recovery near Newtonian predictions
- compatibility with already established celestial mechanics
- rough physical admissibility of a gravity theory in the early 20th century
- any historical reason to think unconceived alternatives should cluster near, or far from, the observed anomaly

Important caution:

We should not smuggle in GR by making the constraint class so narrow that only GR-like theories survive.

## Source Memo

A structured source memo for this note lives in:

- `lambda-bayes/cases/mercury-gr-sources.md`

That file distinguishes:

- what the sources actually say
- what this note infers from them
- what still needs verification

## Open Historical Tasks

- Verify whether `H_NM` should remain one family or be split into `Vulcan` and `ring/intra-Mercurial matter`
- Verify whether the late-1915 relativistic competitor bucket should include only `Nordstrom` or also `Mie` / related theories
- Reconstruct what prior support GR had independently of Mercury by late November 1915
- Find stronger historical evidence bearing on whether `u` should be closer to `0.05`, `0.1`, or something materially larger
- Decide whether the final paper should keep the late-1915 slice or move to an even tighter pre-publication/post-calculation slice

## Numerical Checks

Reproducible arithmetic for the scenarios in this note lives in:

- `lambda-bayes/checks/mercury_case_checks.py`

The note should not carry unchecked numerical claims.

## Validation Gates

Before this case is treated as draft-quality rather than scaffold-quality, it should pass these checks:

1. historical scope check
   The exact time slice is fixed and the live hypothesis roster is defended from sources.

2. prior check
   Every prior scenario is labeled `historical`, `illustrative`, or `stress test`.

3. arithmetic check
   Every numerical claim in the note is reproduced by the companion check script.

4. constrained-catch-all check
   Any nontrivial `q` band is backed by explicit scientific or historical reasoning rather than intuition alone.

5. expectation check
   The note states in advance what result would count as:
   - Bayesian robustness
   - Bayesian fragility
   - inconclusive mixed evidence

## Working Expectations

Current expectation, to be tested rather than assumed:

- unconstrained analysis will make Mercury look more fragile than it should
- moving conceived alternatives out of `H_c` and into explicit buckets may already reduce apparent fragility
- historically defensible lower `u` values may further restore robust confirmation
- the most important remaining question will then be whether realistic domain constraints strengthen that robustness further or still leave meaningful fragility

## Next Steps

1. Turn the sourced qualitative constraints into one or two historically argued prior envelopes.
2. Decide whether `H_NM` and `H_IL` stay as coarse families or need finer splitting.
3. Add a first constrained-catch-all band with explicit scientific justification.
4. Extend the checker script once any sourced numerical scenario is added.
5. Expand to a second case only after the Mercury dossier is no longer carrying obviously placeholder priors.
