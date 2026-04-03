# Phlogiston / Oxygen Retrospective Failure Dossier

## Status

Retrospective-failure dossier `v0.2`.

This is the project's first compact case where the later winning theory plausibly sits inside the earlier agent's catch-all rather than inside the live explicit space.

It is not yet a full archival reconstruction.

But it is no longer just an ad hoc two-scenario scaffold.

It now has a first source-constrained envelope pass.

It should still be treated as an appendix-level boundary test rather than as a headline case.

## Time Slice

Strict default:

- `1773`

Broader but still defensible steelman window:

- `1772` to early `1774`

Most likely next refinement:

- late `1773` to July `1774`, anchored in first-half `1774`

Why:

- phlogiston chemistry is still the dominant explicit framework
- Priestley's `1 August 1774` dephlogisticated-air discovery has not yet been integrated into an oxygenist rival framework if we keep the strict slice before it
- articulated repair pressure exists inside the phlogiston family
- oxygen chemistry is not yet a standard live option in the explicit hypothesis set

That makes this a better truth-in-the-catch-all case than a later late-`1770s` transition slice.

## Epistemic Audience

The dossier is not trying to model every chemist in the period.

Current best audience profiles:

- `Audience A`: an informed `1773` chemist inside mature phlogiston chemistry, aware of live combustion, calcination, and pneumatic-air work, but before Priestley's `1 August 1774` dephlogisticated-air result
- `Audience B`: a more framework-confident informed chemist in the broader `1772` to early-`1774` window, still treating phlogiston as the live default framework

This is the current answer to the question "outside whose live explicit space?"

## Root Question

Was phlogiston chemistry robustly confirmed in `1773` or the surrounding pre-`August 1774` window, or does a reasonable open-world treatment already make that confirmation look fragile once the later oxygenist chemistry is represented in `H_c`?

## Why This Case Matters

Mercury, Eddington, and galaxy rotation are not enough on their own.

Those cases ask whether Bayesian confirmation survives under pressure.

This case asks something different:

- can the method correctly diagnose a case where the later truth was outside the live explicit space?

If it cannot, that is a serious limitation.

## Provisional Hypothesis Roster

### `H_PHL`: mature phlogiston chemistry

The dominant explicit framework for combustion and calcination.

### `H_MOD`: articulated phlogiston-family pneumatic-air and air-saturation repairs

This bucket is no longer just a generic repair label.

Its best current compact content is:

- Cavendish-style inflammable-air readings inside the phlogiston family
- air-saturation style repairs explaining why combustion and calcination stop in closed vessels
- nearby pneumatic-chemistry adjustments that remain phlogistonist rather than oxygenist

This bucket should remain narrow.

Only repair families that were explicit enough, live enough, and predictively differentiated enough to deserve their own likelihood profile belong here.

The likely next roster refinement is to split this compressed repair bucket into:

- `H_REPAIR_WEIGHT`
- `H_REPAIR_AIRS`

and then decide whether a pre-oxygen air-fixation rival should become explicit rather than remain inside `H_c`.

### `H_SYS`: experimental-artifact and measurement-worry family

This keeps explicit room for worries about weighing, air handling, and related experimental complications.

This bucket should also remain narrow.

It is not meant to absorb every ordinary laboratory imperfection.

### `H_c`: unconceived chemistry

This includes the later oxygenist chemistry and other not-yet-live alternatives outside the explicit early-`1770s` space.

## Evidence Target

First-pass evidence package:

- recurring combustion and calcination regularities treated as supportive by phlogiston chemists
- early pneumatic-chemistry findings involving fixed air and inflammable air

This is still compressed into one evidence package for now.

The point is to keep the first retrospective-failure case compact while making the live repair pressure more concrete.

That compression is also the main current weakness of the case.

The repo now has a first three-part factorization, but the next real step is to make that decomposition historically tighter rather than merely illustrative.

## Current Historical Reading

Best current structural reading:

- `H_PHL` should begin as the dominant explicit framework
- `H_MOD` should be nonzero because articulated pneumatic-air and air-saturation repair pressure exists inside the framework
- `H_SYS` should be nonzero because experimental handling worries are not trivial
- `H_c` must remain positive because the later oxygenist account is not yet a live explicit option

This is enough to make the case philosophically useful before we have archival-quality priors.

The best current reason to keep `H_MOD` separate is fairness.

If the framework only survives by absorbing every internal repair move directly into the dominant theory, the retrospective test becomes too easy and too anti-Bayesian.

## First Source-Constrained Envelope Pass

The repo now contains a first check script:

- [phlogiston_case_checks.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/phlogiston_case_checks.py)

It still includes two representative scenarios, but it now also scans two first-pass constrained envelopes.

The repo also now contains a first factorized-evidence check:

- [phlogiston_sequential_checks.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/phlogiston_sequential_checks.py)

That script splits the current omnibus evidence package into:

- `E_comb`: recurring combustion / calcination support
- `E_closed`: closed-vessel / saturation-style pressure
- `E_pneu`: fixed-air / inflammable-air pneumatic findings

### Representative Scenario A: cautious strict-`1773`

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

### Representative Scenario B: framework-confident `1772` to early `1774`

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

### Envelope A: cautious strict `1773`

Current envelope constraints:

- `p_PHL in [0.42, 0.50]`
- `p_MOD in [0.18, 0.24]`
- `u in [0.18, 0.24]`
- implied `p_SYS in [0.08, 0.16]`
- `ell_PHL in [0.64, 0.70]`
- `ell_MOD in [0.56, 0.62]`
- `ell_SYS in [0.28, 0.38]`

Checked band:

- posterior interval for `H_PHL in (0.3864, 0.7396)`
- `u` threshold band `(0.0592, 0.2268)`
- `q` threshold band `(0.3289, 1.1667)`

Interpretation:

- the stricter `1773` reconstruction remains materially fragile
- non-robust subregions are not an artifact of one hand-picked representative point

### Envelope B: framework-confident `1772` to early `1774`

Current envelope constraints:

- `p_PHL in [0.52, 0.62]`
- `p_MOD in [0.14, 0.20]`
- `u in [0.12, 0.18]`
- implied `p_SYS in [0.08, 0.14]`
- `ell_PHL in [0.70, 0.76]`
- `ell_MOD in [0.52, 0.58]`
- `ell_SYS in [0.24, 0.34]`

Checked band:

- posterior interval for `H_PHL in (0.5245, 0.8366)`
- `u` threshold band `(0.2004, 0.3792)`
- `q` threshold band `(1.1889, 3.0800)`

Interpretation:

- the more charitable framework-confident reconstruction makes phlogiston robust across the current first-pass box
- that means the retrospective-failure diagnosis is not yet decisive

## Current Lesson

The case is still not numerically final.

But it is now more than a toy scaffold:

- this is a genuine truth-in-the-catch-all case
- the stricter `1773` slice can make the dominant framework fragile
- the broader framework-confident pre-`August 1774` window can still make it robust
- a first sequential factorization reproduces the bundled results up to numerical precision, so the case no longer depends on one opaque omnibus likelihood

That is the right current outcome for a first source-constrained pass:

- informative enough to guide the project
- still modest enough not to overclaim historical precision we do not yet have
- explicit enough to show what a fair Bayesian reconstruction would still need before this becomes more than a boundary test

That is exactly the kind of diagnostic test the project needs.

## Next Tightening Steps

1. decide whether the strict default should remain `1773` or shift to a late-`1773` to July-`1774` anchor
2. keep tightening the internal content of `H_MOD` so it stays historically fair without becoming too diffuse
3. tighten the current three-part evidence factorization into a more historically defended decomposition
4. decide whether the paper should present phlogiston as an appendix-level boundary test or promote it into the main comparative discussion
