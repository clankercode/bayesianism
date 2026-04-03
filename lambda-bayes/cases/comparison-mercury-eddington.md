# Mercury, Eddington, Galaxy Rotation, and Phlogiston

## Purpose

This note compares the current state of the two leading static cases in `lambda-bayes`, the first longitudinal case, and the first retrospective-failure case.

The point is not to collapse them into one average result. The point is to make the current contrast explicit.

## Current Best Reading

Mercury, Eddington, and galaxy rotation are not pushing in the same direction.

Current best reading:

- Mercury is a case where Bayesian confirmation may survive reasonably well once the explicit hypothesis space is reconstructed more carefully.
- Eddington is a case where confirmation pressure is much more vulnerable because visible observational-systematic explanations remain live.
- Galaxy rotation is a case where the main issue is not one static posterior but whether a Bayesian agent can carry one state forward through anomaly growth and later explicit hypothesis splitting.
- Phlogiston is the first compact case where the later winning theory plausibly sits inside the earlier catch-all.

That is already a substantive project result.

## Structural Difference

### Mercury

Main live pressure:

- unconceived alternatives and the size/behavior of the catch-all

Secondary issues:

- which conceived rivals should be explicit
- how much prior mass late-1915 agents should still assign to those explicit rivals

### Eddington

Main live pressure:

- explicit `H_SYS` systematic-error explanations

Secondary issues:

- the residual catch-all
- the exact weight assigned to Newtonian-style deflection once the accepted reductions are known

So Mercury is mainly a:

- `open-theory-space` problem

while Eddington is mainly a:

- `fragile-data-plus-systematics` problem

### Galaxy Rotation

Main live pressure:

- end-to-end consistency under hypothesis growth

Secondary issues:

- how much of the evolving catch-all should become explicit `H_DM`
- how much later residual uncertainty should become explicit `H_MG`
- whether those split ranges stay compatible with a Bayesian trace once the history is tightened

So galaxy rotation is mainly a:

- `dynamic hypothesis-growth` problem

### Phlogiston

Main live pressure:

- whether the method can recognize a case where the later truth is not yet a live explicit option

Secondary issues:

- how much framework confidence pre-Lavoisier chemists should receive
- how much explicit repair pressure should remain inside phlogiston chemistry

So phlogiston is mainly a:

- `truth-in-the-catch-all` diagnostic problem

## Representative-Point Comparison

These are not the whole cases. They are the current representative points used in the check scripts.

### Mercury: Envelope B representative point

- status: current baseline favorite
- posterior interval for GR: `(0.6111, 0.7226)`
- `u` threshold: `0.2440`
- `q` threshold: `2.4400`
- result: robust above `0.5`

Interpretation:

- Mercury does not currently look fragile by default
- domain-constrained catch-all work matters mainly if the history lands nearer Mercury Envelope A than B

### Mercury: full tightened-envelope scan

- Envelope A full box:
  - `u in [0.08, 0.15]`
  - `u-threshold in [-0.1740, 0.2260]`
  - posterior interval for `GR in [0.2849, 0.8046]`
- Envelope B full box:
  - `u in [0.05, 0.10]`
  - `u-threshold in [-0.0005, 0.3927]`
  - posterior interval for `GR in [0.4482, 0.8906]`

Interpretation:

- Mercury still leans robust under the tightened working baseline
- but the full `B` box is not a trivial clean win; it still contains near-boundary subregions
- that keeps the case robust-leaning rather than overclaimed

### Eddington: source-constrained Envelope A

- posterior interval for GR: `(0.3720, 0.8088)`
- `u` threshold: `0.0631`
- `q` threshold: `0.5259`
- result: not robust above `0.5`

Interpretation:

- a systematics-heavy reading keeps the 1919 confirmation fragile

### Eddington: source-constrained Envelope B

- posterior interval for GR: `(0.4672, 0.9196)`
- `u` threshold: `0.0953`
- `q` threshold: `0.8666`
- result: still not robust above `0.5`

Interpretation:

- even a more trustful reading of the accepted reduction remains more fragile than Mercury

### Eddington: full narrowed boxes

- Envelope A full box:
  - `u in [0.10, 0.14]`
  - `u-threshold in [0.0126, 0.1557]`
  - posterior interval band for `GR in [0.2260, 0.9697]`
- Envelope B full box:
  - `u in [0.09, 0.12]`
  - `u-threshold in [0.0329, 0.1860]`
  - posterior interval band for `GR in [0.2931, 0.9820]`

Interpretation:

- the full source-constrained boxes still contain clearly fragile subregions
- the representative-point verdict was not an artifact of one cherry-picked setup
- and a sequential `E_P / E_S4 / E_S16` presentation is now preferred because it makes the role of `H_SYS` transparent while remaining mathematically equivalent to the bundled update under the current factorization assumptions

### Galaxy rotation: sourced longitudinal box

- source-backed stage boundaries from `1914` through `1983+`
- one initial prior state plus `H_c`
- representative final state:
  `H_DM = 0.4629`, `H_MG = 0.0800`, `H_SYS = 0.2194`, `H_c = 0.1188`
- sourced-box final ranges:
  - `final_H_DM in [0.3328, 0.6562]`
  - `final_H_MG in [0.0067, 0.1133]`
  - `final_H_SYS in [0.1326, 0.3256]`
  - `final_H_c in [0.0590, 0.2365]`
- sourced steelman derived split ranges:
  - `dm_split in [0.2770, 0.6293]`
  - `mg_split in [0.0072, 0.1541]`
- sourced acceptable split ranges:
  - `dm_split in [0.3333, 0.6961]`
  - `mg_split in [0.0000, 1.0000]`
- result:
  the steelmanned Bayesian version still has non-empty overlap

Interpretation:

- the galaxy case is not currently a decisive anti-Bayesian case
- but it does show that a serious Bayesian treatment needs persistent catch-all bookkeeping and event-based hypothesis splitting
- that requirement is now numerically bounded too:
  once descendants have distinct likelihoods, delaying the split until the end of a coarse batch can change the result by anything from about `0.0043` to about `0.9426` in the current representative sweep, depending on where the real split event lies

### Phlogiston: first source-constrained retrospective-failure pass

- Representative Scenario A:
  - posterior interval for phlogiston `(0.4741, 0.6683)`
  - `u` threshold `0.1644`
  - result: not robust above `0.5`
- Representative Scenario B:
  - posterior interval for phlogiston `(0.6055, 0.7821)`
  - `u` threshold `0.3096`
  - result: robust above `0.5`
- Envelope A full box:
  - `u in [0.18, 0.24]`
  - `u-threshold in [0.0592, 0.2268]`
  - posterior interval band for phlogiston in `[0.3864, 0.7396]`
- Envelope B full box:
  - `u in [0.12, 0.18]`
  - `u-threshold in [0.2004, 0.3792]`
  - posterior interval band for phlogiston in `[0.5245, 0.8366]`

Interpretation:

- this is still not a final archival verdict
- but it is no longer only a toy scaffold
- the stricter `1773` envelope remains materially fragile
- the broader `1772` to early `1774` framework-confident envelope remains robust
- and a first three-part factorization now reproduces the bundled results, so the case no longer depends entirely on one omnibus likelihood

## Current Comparative Verdict

If forced to summarize the four current cases now:

> Mercury currently leans robust, Eddington currently leans fragile, galaxy rotation currently looks dynamically tractable under a disciplined Bayesian trace, and phlogiston currently functions as a source-constrained truth-in-the-catch-all diagnostic rather than a settled verdict.

That is not because one case supports GR and the other does not.

It is because:

- Mercury's evidence is cleaner but open-world-theory-sensitive
- Eddington's evidence is noisier and explicitly systematics-sensitive
- phlogiston directly tests whether the method can diagnose a case where the later winning theory was not yet explicit
- galaxy rotation is an anomaly-growth case where the main challenge is carrying priors and explicitness forward coherently

This makes the project stronger, not weaker.

Why:

- it avoids the impression that every famous confirmation story must come out the same way
- it supports a more credible mixed thesis
- it gives a principled explanation of variation across episodes

## Present Mixed Thesis

The current cross-case picture supports a thesis like this:

> Bayesian confirmation under open-world science is not uniformly fragile. Robustness varies with the structure of the case. Cleaner cases with manageable explicit rivals can remain robust, high-systematics cases may remain fragile, and dynamic anomaly-driven cases can be handled only if the agent keeps a persistent catch-all and splits new hypotheses out of it in a historically disciplined way.

That is a better project thesis than a blanket "Bayesian confirmation always collapses."

## What Still Needs Tightening

### Mercury

- narrow the prior dispute between Envelopes A and B
- narrow the current likelihood bands
- decide how aggressively domain-constrained `q` work should be pushed

### Eddington

- keep tightening the exact post-`6 November 1919` source slice
- decide whether the final writeup should foreground representative points or the full envelope scan
- keep `H_SYS` explicit and avoid double counting it inside `H_c`

## Reproducible Summary

The current representative comparison is reproduced by:

- `lambda-bayes/checks/compare_cases.py`
