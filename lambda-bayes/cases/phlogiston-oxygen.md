# Phlogiston / Oxygen Retrospective Failure Dossier

## Status

Retrospective-failure dossier `v0.1`.

This is the project's first compact case where the later winning theory plausibly sits inside the earlier agent's catch-all rather than inside the live explicit space.

It is not yet a full historical reconstruction.

It is a first disciplined scaffold.

## Time Slice

Working default:

- early `1770s`, before oxygen chemistry is a live explicit rival

Why:

- phlogiston chemistry is still the dominant explicit framework
- articulated repair pressure exists inside the phlogiston family
- oxygen chemistry is not yet a standard live option in the explicit hypothesis set

That makes this a better truth-in-the-catch-all case than a later late-`1770s` transition slice.

## Root Question

Was phlogiston chemistry robustly confirmed in the early `1770s`, or does a reasonable open-world treatment already make that confirmation look fragile once the later oxygenist chemistry is represented in `H_c`?

## Why This Case Matters

Mercury, Eddington, and galaxy rotation are not enough on their own.

Those cases ask whether Bayesian confirmation survives under pressure.

This case asks something different:

- can the method correctly diagnose a case where the later truth was outside the live explicit space?

If it cannot, that is a serious limitation.

## Provisional Hypothesis Roster

### `H_PHL`: mature phlogiston chemistry

The dominant explicit framework for combustion and calcination.

### `H_MOD`: articulated phlogiston-family repair variants

This bucket is meant to capture repair moves made inside the phlogiston framework rather than by abandoning it entirely.

### `H_SYS`: experimental-artifact and measurement-worry family

This keeps explicit room for worries about weighing, air handling, and related experimental complications.

### `H_c`: unconceived chemistry

This includes the later oxygenist chemistry and other not-yet-live alternatives outside the explicit early-`1770s` space.

## Evidence Target

First-pass evidence package:

- recurring combustion and calcination regularities that a phlogiston chemist would treat as supportive of the phlogiston framework

The first note does not yet split this into sub-experiments.

The point is only to create a minimal retrospective-failure scaffold.

## Current Historical Reading

Best current structural reading:

- `H_PHL` should begin as the dominant explicit framework
- `H_MOD` should be nonzero because repair pressure exists inside the framework
- `H_SYS` should be nonzero because experimental handling worries are not trivial
- `H_c` must remain positive because the later oxygenist account is not yet a live explicit option

This is enough to make the case philosophically useful before we have archival-quality priors.

## Minimal Quantitative Scaffold

The repo now contains a first check script:

- [phlogiston_case_checks.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/phlogiston_case_checks.py)

It uses two representative scenarios rather than pretending we already have sourced numerical envelopes.

### Scenario A: cautious open-world reconstruction

- `p_PHL = 0.48`
- `p_MOD = 0.20`
- `p_SYS = 0.12`
- `u = 0.20`
- `ell_PHL = 0.68`
- `ell_MOD = 0.60`
- `ell_SYS = 0.35`

Checked result:

- posterior interval for `H_PHL = (0.4744, 0.6683)`
- `u` threshold `0.1644`
- `q` threshold `0.8220`

So this representative setup is not robust above `0.5`.

### Scenario B: higher-confidence phlogiston reconstruction

- `p_PHL = 0.58`
- `p_MOD = 0.16`
- `p_SYS = 0.10`
- `u = 0.16`
- `ell_PHL = 0.74`
- `ell_MOD = 0.56`
- `ell_SYS = 0.30`

Checked result:

- posterior interval for `H_PHL = (0.6053, 0.7821)`
- `u` threshold `0.3096`
- `q` threshold `1.9350`

So this representative setup is robust above `0.5`.

## Current Lesson

The case is not numerically settled yet.

But it is already structurally useful:

- this is a genuine truth-in-the-catch-all case
- moderate open-world caution can already make the confirmation look fragile
- but a more framework-confident reconstruction can still make it look robust

That is exactly the kind of diagnostic test the project needs.

## Next Tightening Steps

1. decide whether the earliest clean slice should be pre-`1774` or slightly later in the decade
2. identify the smallest historically defensible articulated repair family inside phlogiston chemistry
3. replace the two representative scenarios with first source-constrained envelopes
