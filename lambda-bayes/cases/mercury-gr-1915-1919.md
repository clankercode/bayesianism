# Mercury / GR Case Study Scaffold

## Status

Scaffold only. This note is meant to structure the first flagship case and to make the key assumptions auditable.

What is checked already:

- the threshold algebra
- the sample interval arithmetic carried over from prior work

What is not yet checked:

- the historical priors
- the exact hypothesis roster for each time slice
- the domain-constrained catch-all band for gravity theories

## Time Slice

Working default: `1915-1919`.

Reason:

- `1915` matters because Einstein's perihelion result appears against already-known evidence
- `1919` matters because GR had additional public confirmation pressure by then
- this range is broad enough for a first dossier, but it is probably too broad for the final paper

Expected refinement:

- split into at least two subcases later:
  - `Mercury as old evidence around 1915`
  - `Mercury plus broader GR uptake by 1919`

## Root Question

How robust was Mercury's anomalous perihelion precession as confirmation for General Relativity once unconceived alternatives are represented explicitly?

## Formal Setup

Let:

- `H_GR`: General Relativity
- `H_N`: Newtonian gravity plus no successful anomaly-specific repair
- `H_V`: Vulcan / perturbation-style repair
- `H_R`: other conceived relativistic competitors, if historically warranted for the chosen time slice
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
- historically rich enough to reconstruct prior scenarios
- simple enough to compute transparently
- the strongest objection is already clear:
  unconceived gravity theories are not arbitrary, so the catch-all should be constrained

## Working Hypothesis Roster

This is provisional and should be tightened by time slice.

### Core conceived options

- `H_GR`: Einstein's General Relativity
- `H_N`: orthodox Newtonian gravity without a successful anomaly-resolving add-on
- `H_V`: Vulcan-style explanation or related perturbative repair

### Possible additional conceived options

- Nordstrom-style scalar theory
- other relativistic or semi-relativistic competitors discussed in the period

### Catch-all

`H_c` should be read narrowly, not as "all logically possible theories," but as:

> unconceived gravity theories that were not live candidates in the relevant scientific community, but that satisfy at least weak background physical constraints.

That narrower reading is important because the strongest adversarial objection is exactly that an unconstrained catch-all overstates the problem.

## Evidence

Initial evidence target:

- `E = Mercury's anomalous perihelion precession is approximately 43 arcseconds per century`

Later refinements may need to distinguish:

- anomaly existence
- anomaly magnitude
- fit quality relative to rival explanations

## Prior Scenarios

These are modeling scenarios, not yet historically endorsed priors.

They are included now so the arithmetic can be checked before the historical work is complete.

### Scenario A: prior-work example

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

### Scenario B: adversarial-review lower catch-all mass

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

## Immediate Modeling Lessons

Already checked:

- the result is highly sensitive to `u`
- this sensitivity is not a mathematical error; it is the point of the case
- a single stylized example is not enough because prior selection can dominate the conclusion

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

## Open Historical Questions

- Was `Nordstrom` genuinely live enough to deserve its own slot in the initial time slice?
- Should `Vulcan` and generic perturbation repairs be modeled separately?
- What prior evidence existed for GR independently of Mercury before the target update?
- Was the relevant community prior on an unconceived gravity theory closer to `0.05`, `0.1`, or something larger?
- What is the cleanest exact time slice for a publishable analysis?

## Numerical Checks

Reproducible arithmetic for the scenarios in this note lives in:

- `lambda-bayes/checks/mercury_case_checks.py`

The note should not carry unchecked numerical claims.

## Validation Gates

Before this case is treated as draft-quality rather than scaffold-quality, it should pass these checks:

1. historical scope check
   The exact time slice is fixed and the live hypothesis roster is defended from sources.

2. prior check
   Every prior scenario is labeled either `historical`, `illustrative`, or `stress test`.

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
- historically defensible lower `u` values may already restore robust confirmation
- the most important remaining question will then be whether realistic domain constraints strengthen that robustness further or still leave meaningful fragility

## Next Steps

1. Fix the exact historical time slice.
2. Replace the placeholder prior scenarios with historically sourced scenarios.
3. Decide whether `Nordstrom` enters the first-pass hypothesis roster.
4. Write a first constrained-catch-all band with explicit justification.
5. Expand to a second case only after the Mercury dossier is no longer carrying obvious placeholder assumptions.
