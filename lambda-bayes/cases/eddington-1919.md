# Eddington / 1919 Eclipse Case Study

## Status

Historical dossier `v0.2`.

This is the second contrast case for the `lambda-bayes` project.

Its role is not to replace the Mercury dossier. Its role is to test a different confirmation structure:

- novel evidence instead of old evidence
- much noisier observational conditions
- stronger immediate public impact

## Time Slice

Working default: `6-13 November 1919`, centered on the London announcement and its first official public framing.

Reason:

- the measurement campaign happened on `29 May 1919`
- the combined results were announced at the joint Royal Society / Royal Astronomical Society meeting on `6 November 1919`
- the first official public framing followed immediately after, including the `13 November 1919` Nature summary
- this gives a cleaner confirmation slice after the observational and reduction work, but before later retrospective mythologizing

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
  and an unreliable Sobral astrographic / 16-inch result with controversial reductions (`0.93` or `1.52 arcsec`)
- the best current coarse post-announcement ordering is:
  `p_GR > p_SYS > p_N`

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
- unconceived measurement/systematic structures not already represented in `H_SYS`

That makes the catch-all interpretation more heterogeneous than in Mercury and may itself become a methodological issue.

Current modeling rule:

- `H_SYS` contains the live articulated measurement-error family
- `H_c` contains unconceived alternatives beyond that articulated family

That is the current best way to avoid double counting.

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

This case now has a source-constrained check script:

- `lambda-bayes/checks/eddington_case_checks.py`
- `lambda-bayes/checks/eddington_sequential_checks.py`

It does **not** claim exact historical numerical likelihoods.

Instead, it encodes two explicit source-constrained scenarios built around the mixed-evidence structure:

- `Scenario A`: cautious acceptance with explicit systematics still heavy
- `Scenario B`: accepted reduction trusted, but not treated as overwhelming

The reason to do this before final sourcing is simple:

- it tests whether the structure of the case really makes `H_SYS` the key rival
- it shows what sort of robustness questions will matter once we narrow the numbers
- it also checks whether the final presentation should be bundled or multi-stage

### Current source-constrained result

On the current source-constrained scenarios, the main rival to `GR` is indeed `H_SYS`, not `H_N`.

That is the core structural claim this case was supposed to test.

The numerical details remain provisional, but the qualitative lesson now looks fairly stable:

- Eddington is not mainly a `GR` vs `Newtonian` case
- it is mainly a `GR` vs `systematics` case, with the catch-all as a further layer on top
- the immediate source record supports `H_SYS` as substantial but not dominant
- in both source-constrained representative scenarios, `GR` is not robust above `0.5` once the explicit `H_SYS` bucket and the catch-all are included

Checked source-constrained representative intervals:

- Scenario A:
  posterior interval for `GR = (0.3720, 0.8088)`,
  `u` threshold `0.0631`,
  `q` threshold `0.5259`
- Scenario B:
  posterior interval for `GR = (0.4672, 0.9196)`,
  `u` threshold `0.0953`,
  `q` threshold `0.8666`

So the current lesson is stronger than expected:

- the main rival is `H_SYS`
- and the case may be more fragile than Mercury even under a fairly trustful but source-constrained setup

## Bundled Versus Sequential Presentation

The repo now contains a direct check in [eddington_sequential_checks.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/eddington_sequential_checks.py).

Current result:

- if the hypothesis set stays fixed
- and the likelihood structure is factorized over `E_P`, `E_S4`, and `E_S16`

then:

- a bundled update
- and a sequential update through the three components

agree up to numerical precision.

That means the final choice is interpretive, not mathematical.

Current recommendation:

- present Eddington sequentially in the main text because it makes the role of `H_SYS` visible
- keep the bundled form as a compressed summary or appendix calculation
- treat the later December `1919` to January `1920` correspondence as a follow-on credibility slice rather than as part of the raw eclipse package itself; see [eddington-1919-follow-on.md](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/cases/eddington-1919-follow-on.md)

## Narrowed Prior Envelopes

These are the current source-constrained prior envelopes for the early-November-1919 slice.

All envelope constraints are understood subject to normalization:

`p_GR + p_N + p_SYS + u = 1`.

### Envelope A: cautious acceptance with heavy explicit systematics

Interpretation:

- the announcement is pro-GR
- Newtonian deflection is weakened
- but explicit concern about systematics remains substantial
- the catch-all remains nontrivial

Constraints:

- `u in [0.10, 0.14]`
- `p_GR in [0.48, 0.56]`
- `p_N in [0.07, 0.12]`
- `p_SYS in [0.22, 0.30]`

Representative point:

- `p_GR = 0.52`
- `p_N = 0.10`
- `p_SYS = 0.26`
- `u = 0.12`

### Envelope B: accepted reduction trusted, but not heroic

Interpretation:

- the announced result gives GR a clear lead
- Newtonian deflection is a weaker rival than systematics
- systematics remain important but no longer dominate the scene

Constraints:

- `u in [0.09, 0.12]`
- `p_GR in [0.58, 0.66]`
- `p_N in [0.05, 0.10]`
- `p_SYS in [0.15, 0.22]`

Representative point:

- `p_GR = 0.62`
- `p_N = 0.08`
- `p_SYS = 0.19`
- `u = 0.11`

## Narrowed Likelihood Bands

These bands are structured from the current source base and the mixed-evidence decomposition.

They remain provisional and should not be read as final historical estimates.

### `H_GR`

Use per-component bands:

- `P(E_P | H_GR) in [0.60, 0.78]`
- `P(E_S4 | H_GR) in [0.80, 0.92]`
- `P(E_S16 | H_GR) in [0.22, 0.40]`

Reason:

- Principe and Sobral 4-inch are supportive but not pristine
- the Sobral 16-inch result is too unstable to count as strongly pro-GR

### `H_N`

Use per-component bands:

- `P(E_P | H_N) in [0.18, 0.35]`
- `P(E_S4 | H_N) in [0.05, 0.14]`
- `P(E_S16 | H_N) in [0.45, 0.70]`

Reason:

- the accepted Principe and Sobral 4-inch results are not a good fit for the Newtonian prediction
- the controversial Sobral 16-inch reductions are more hospitable to `H_N`

### `H_SYS`

Use per-component bands:

- `P(E_P | H_SYS) in [0.25, 0.45]`
- `P(E_S4 | H_SYS) in [0.12, 0.28]`
- `P(E_S16 | H_SYS) in [0.70, 0.90]`

Reason:

- systematics are a plausible explanation of the difficult observing conditions
- the troublesome Sobral 16-inch result especially supports keeping `H_SYS` strong

## Threshold Bands

Using the representative points above and these first likelihood bands:

- Envelope A:
  `u-threshold in [0.0220, 0.1434]`,
  `q-threshold in [0.1833, 1.1950]`,
  posterior interval band for `GR in [0.2642, 0.9622]`
- Envelope B:
  `u-threshold in [0.0412, 0.1737]`,
  `q-threshold in [0.3744, 1.5786]`,
  posterior interval band for `GR in [0.3278, 0.9763]`

Interpretation:

- both envelopes now have positive `u`-threshold bands, which is better than the first exploratory pass
- but the representative points for both envelopes remain non-robust above `0.5`
- Envelope A remains clearly fragile under pessimistic readings
- Envelope B is materially less fragile than A, but still not overwhelmingly secure
- in both envelopes, `H_SYS` remains the key pressure point
- the source-backed coarse ranking `p_GR > p_SYS > p_N` still fits both envelopes

## Envelope-Level Range Scan

The current narrowed box can also be scanned at the envelope level instead of only at the representative points.

Across the current prior-envelope corners and the current likelihood-band corners:

- Envelope A:
  - `u in [0.10, 0.14]`
  - `u-threshold in [0.0126, 0.1557]`
  - `q-threshold in [0.1103, 1.5564]`
  - posterior interval band for `GR in [0.2260, 0.9697]`
- Envelope B:
  - `u in [0.09, 0.12]`
  - `u-threshold in [0.0329, 0.1860]`
  - `q-threshold in [0.2796, 2.0655]`
  - posterior interval band for `GR in [0.2931, 0.9820]`

So the case remains structurally fragile even after tightening:

- the representative points are non-robust
- and the full source-constrained boxes still include subregions where `GR` falls well below `0.5`
- though they also include more favorable corners than the original exploratory pass suggested

This is a useful contrast with Mercury:

- Mercury's current live issue is mostly whether the prior state lands near A or B
- Eddington's current live issue is both prior state and the continuing weight of explicit systematics

## Current Research Expectations

Provisional expectation:

- this case will likely be more fragile than Mercury
- the main reason will be evidence quality, not necessarily larger prior catch-all mass
- the role of `H_SYS` may be as important as the role of `H_c`
- the accepted result may still be strong enough that `H_N` is not the main surviving rival; `H_SYS` may be the real competitor
- the source-constrained script confirms that `H_SYS` is the main pressure point

That makes this case important even if Mercury ultimately leans robust.

## Open Tasks

1. Decide whether the current narrowed bands should be split further into separate trust regimes for Principe versus Sobral.
2. Decide whether the final presentation should emphasize the representative points or the full envelope-level range scan.
3. Decide whether the December 1919 to January 1920 correspondence should become a separate follow-on slice rather than remaining only background pressure on the `6-13 November 1919` dossier.
