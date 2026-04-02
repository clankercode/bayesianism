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

## Current Research Expectations

Provisional expectation:

- this case will likely be more fragile than Mercury
- the main reason will be evidence quality, not necessarily larger prior catch-all mass
- the role of `H_SYS` may be as important as the role of `H_c`
- the accepted result may still be strong enough that `H_N` is not the main surviving rival; `H_SYS` may be the real competitor

That makes this case important even if Mercury ultimately leans robust.

## Open Tasks

1. Build a source memo like the Mercury case has.
2. Fix the exact November 1919 time slice and announcement context.
3. Decide how to model `H_SYS` without double-counting it inside `H_c`.
4. Build a first-pass likelihood structure over `E_P`, `E_S4`, and `E_S16`.
5. Only after that, introduce numerical scenarios and checks.
