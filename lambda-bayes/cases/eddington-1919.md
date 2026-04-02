# Eddington / 1919 Eclipse Case Study Scaffold

## Status

Historical scaffold `v0.1`.

This is the second contrast case for the `lambda-bayes` project.

Its role is not to replace the Mercury dossier. Its role is to test a different confirmation structure:

- novel evidence instead of old evidence
- much noisier observational conditions
- stronger immediate public impact

## Time Slice

Working default: `early November 1919`, around the London announcement of the eclipse results.

Reason:

- the measurement campaign happened on `29 May 1919`
- the favorable results were announced publicly in London in early November 1919
- this gives a clean first-pass confirmation slice after the observational and reduction work, but before later retrospective mythologizing

## Root Question

How robust was the 1919 eclipse evidence as confirmation for General Relativity once unconceived alternatives and measurement-systematic possibilities are represented explicitly?

## Why This Case Matters

This is a useful contrast with Mercury because:

- it is not primarily an old-evidence case
- the evidence quality is visibly worse
- contemporaries openly discussed possible systematic error
- the case became historically famous very quickly, creating a risk of retrospective overconfidence

If Mercury turns out fairly robust but Eddington turns out fragile, that is informative. If both are robust, that matters too.

## Historical Baseline

Current source-backed claims:

- Dyson treated the 1919 eclipse as a much better opportunity than earlier eclipse attempts because the Sun would be in front of the richer Hyades star field
- only a small number of stars were usable on the plates
- the measurement was close to the limit of the available technique
- contemporaries immediately discussed possible atmospheric/systematic-error explanations
- the announcement of favorable results in November 1919 was treated as a major confirmation event
- the accepted result combined:
  a sparse Principe result (`1.61 +/- 0.31 arcsec`),
  a stronger Sobral 4-inch result (`1.98 +/- 0.12 arcsec`),
  and an unreliable Sobral 16-inch result with controversial reductions (`0.93` or `1.52 arcsec`)

## Provisional Hypothesis Roster

This roster is intentionally preliminary.

### `H_GR`: Einsteinian deflection

The GR-style prediction of roughly the full relativistic light deflection near the Sun.

### `H_N`: Newtonian or half-deflection style alternative

This is a deliberately coarse bucket for:

- Newtonian-style expectations
- classical alternatives predicting materially smaller displacement than GR

### `H_SYS`: systematic-error / no-real-deflection family

This bucket includes:

- atmospheric refraction explanations
- plate distortion or reduction artifacts
- other observational-systematic explanations that could mimic apparent displacement

This bucket matters much more here than in the Mercury case.

### `H_c`: unconceived alternatives

Unconceived theories or explanations outside the live explicit space.

In this case, `H_c` may include both:

- unconceived gravitational theories
- unconceived measurement/systematic structures

That makes the catch-all interpretation more heterogeneous than in Mercury and may itself become a methodological issue.

## Evidence

First-pass evidence target:

- `E = the observed eclipse-plate shifts favor the Einsteinian deflection over classical alternatives`

Later refinements should distinguish:

- the Principe plates
- the Sobral plates
- which plate sets were treated as trustworthy
- the significance of immediate systematic-error objections

## Mixed-Evidence Structure

The first serious lesson from the source base is that this case is not one clean datum.

A better first-pass decomposition is:

- `E_P`: sparse but supportive Principe result
- `E_S4`: stronger Sobral 4-inch supportive result
- `E_S16`: unreliable Sobral 16-inch result with controversial reductions

That decomposition matters because:

- `H_GR` fits the accepted `E_P + E_S4` story well
- `H_N` is pressured because the accepted central values are closer to the Einstein prediction than the Newtonian one
- `H_SYS` remains live because the whole episode involved few stars, difficult observing conditions, and an explicit argument over whether one instrument's scale had changed

## First Modeling Consequence

Unlike Mercury, this case probably should not begin with a single catch-all-sensitive posterior formula over one lumped `E`.

The better first target is:

- a coarse multi-component likelihood structure over `E_P`, `E_S4`, and `E_S16`
- with `H_SYS` explicit from the start

That will let us ask a sharper question:

> how much of the pro-GR force in 1919 comes from the accepted signal itself, and how much is offset by the fact that the data were visibly vulnerable to systematics?

## First Qualitative Likelihood Order

Without assigning numerical values yet, the current source base already suggests a first ordering.

### On the accepted 1919 evidence package

Most plausible present ordering:

- `P(E | H_GR)` is high
- `P(E | H_SYS)` is non-negligible
- `P(E | H_N)` is lower than `P(E | H_GR)` and may be lower than `P(E | H_SYS)`

Reason:

- the accepted Principe and Sobral 4-inch results lie much closer to the Einstein prediction than to the Newtonian one
- but the whole exercise was at the edge of observational reliability, and the Sobral 16-inch controversy shows that systematic-error explanations were live immediately

### Modeling implication

The first serious quantitative comparison in this case may not be:

- `GR` versus `Newtonian`

but rather:

- `GR` versus `systematics`

That is a substantive difference from Mercury, where the main issue was open-world theory space rather than visible observational unreliability.

## Exploratory Quantitative Scaffold

This case now has a deliberately exploratory check script:

- `lambda-bayes/checks/eddington_case_checks.py`

It does **not** claim sourced numerical likelihoods yet.

Instead, it encodes two explicit exploratory scenarios built around the mixed-evidence structure:

- `Scenario A`: systematics-heavy but still pro-GR
- `Scenario B`: stronger trust in the accepted reduction

The reason to do this before final sourcing is simple:

- it tests whether the structure of the case really makes `H_SYS` the key rival
- it shows what sort of robustness questions will matter once we narrow the numbers

### Current exploratory result

On the first exploratory scenarios, the main rival to `GR` is indeed `H_SYS`, not `H_N`.

That is the core structural claim this case was supposed to test.

The numerical details are provisional, but the qualitative lesson already looks stable:

- Eddington is not mainly a `GR` vs `Newtonian` case
- it is mainly a `GR` vs `systematics` case, with the catch-all as a further layer on top
- in both first exploratory scenarios, `GR` is not robust above `0.5` once the explicit `H_SYS` bucket and the catch-all are included

Checked exploratory intervals:

- Scenario A:
  posterior interval for `GR = (0.3781, 0.7586)`,
  `u` threshold `0.0668`,
  `q` threshold `0.5140`
- Scenario B:
  posterior interval for `GR = (0.4748, 0.8842)`,
  `u` threshold `0.1069`,
  `q` threshold `0.8911`

So the first exploratory lesson is stronger than expected:

- the main rival is `H_SYS`
- and the case may be more fragile than Mercury even under a fairly pro-GR exploratory setup

## First Prior Envelopes

These are the first disciplined prior envelopes for the early-November-1919 slice.

They are still provisional, but they are better than using one-off toy priors.

All envelope constraints are understood subject to normalization:

`p_GR + p_N + p_SYS + u = 1`.

### Envelope A: systematics-heavy acceptance

Interpretation:

- the announcement is pro-GR
- Newtonian deflection is weakened
- but explicit concern about systematics remains substantial
- the catch-all remains nontrivial

Constraints:

- `u in [0.10, 0.17]`
- `p_GR in [0.45, 0.55]`
- `p_N in [0.08, 0.16]`
- `p_SYS in [0.20, 0.30]`

Representative point:

- `p_GR = 0.50`
- `p_N = 0.12`
- `p_SYS = 0.25`
- `u = 0.13`

### Envelope B: trust-accepted reduction

Interpretation:

- the announced result gives GR a clear lead
- Newtonian deflection is a weaker rival than systematics
- systematics remain important but no longer dominate the scene

Constraints:

- `u in [0.08, 0.14]`
- `p_GR in [0.55, 0.65]`
- `p_N in [0.05, 0.12]`
- `p_SYS in [0.15, 0.25]`

Representative point:

- `p_GR = 0.58`
- `p_N = 0.10`
- `p_SYS = 0.20`
- `u = 0.12`

## First Likelihood Bands

These bands are structured from the current source base and the mixed-evidence decomposition.

They remain provisional and should not be read as final historical estimates.

### `H_GR`

Use per-component bands:

- `P(E_P | H_GR) in [0.65, 0.85]`
- `P(E_S4 | H_GR) in [0.75, 0.90]`
- `P(E_S16 | H_GR) in [0.20, 0.45]`

Reason:

- Principe and Sobral 4-inch are supportive but not pristine
- the Sobral 16-inch result is too unstable to count as strongly pro-GR

### `H_N`

Use per-component bands:

- `P(E_P | H_N) in [0.15, 0.35]`
- `P(E_S4 | H_N) in [0.05, 0.20]`
- `P(E_S16 | H_N) in [0.40, 0.65]`

Reason:

- the accepted Principe and Sobral 4-inch results are not a good fit for the Newtonian prediction
- the controversial Sobral 16-inch reductions are more hospitable to `H_N`

### `H_SYS`

Use per-component bands:

- `P(E_P | H_SYS) in [0.30, 0.55]`
- `P(E_S4 | H_SYS) in [0.20, 0.45]`
- `P(E_S16 | H_SYS) in [0.65, 0.85]`

Reason:

- systematics are a plausible explanation of the difficult observing conditions
- the troublesome Sobral 16-inch result especially supports keeping `H_SYS` strong

## Threshold Bands

Using the representative points above and these first likelihood bands:

- Envelope A:
  `u-threshold in [-0.0093, 0.1620]`,
  `q-threshold in [-0.0716, 1.2463]`
- Envelope B:
  `u-threshold in [0.0099, 0.1916]`,
  `q-threshold in [0.0827, 1.5964]`

Interpretation:

- Envelope A remains fragile under pessimistic readings and only becomes robust under the more favorable side of the current bands
- Envelope B is still not overwhelmingly secure, but it is materially less fragile than A
- in both envelopes, `H_SYS` remains the key pressure point

This is a useful contrast with Mercury:

- Mercury's current live issue is mostly whether the prior state lands near A or B
- Eddington's current live issue is both prior state and the continuing weight of explicit systematics

## Current Research Expectations

Provisional expectation:

- this case will likely be more fragile than Mercury
- the main reason will be evidence quality, not necessarily larger prior catch-all mass
- the role of `H_SYS` may be as important as the role of `H_c`
- the accepted result may still be strong enough that `H_N` is not the main surviving rival; `H_SYS` may be the real competitor
- the first exploratory script already points in that direction
- the first envelope-and-band pass confirms that `H_SYS` is the main pressure point

That makes this case important even if Mercury ultimately leans robust.

## Open Tasks

1. Tighten the exact early-November-1919 announcement context.
2. Decide how to model `H_SYS` without double-counting it inside `H_c`.
3. Narrow the current likelihood bands with better historical justification.
4. Decide whether the final Eddington presentation should keep one bundled update or show the multi-stage `E_P` / `E_S4` / `E_S16` structure explicitly.
5. Compare the resulting Eddington thresholds directly with the current Mercury baseline.
