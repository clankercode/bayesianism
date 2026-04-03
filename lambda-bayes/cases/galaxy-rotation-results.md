# Galaxy Rotation Results

## Purpose

This note compresses the current state of the galaxy-rotation case into one place.

It is the project's first sourced end-to-end longitudinal result.

## Historical Boundaries Now In Use

The current stage structure is anchored in [galaxy-rotation-sources.md](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/cases/galaxy-rotation-sources.md).

- Stage 0: `1914` to late `1950s`
  rotation work exists, but there is no dark-halo consensus or crisis
- Stage 1: late `1950s` to early `1970s`
  anomalous outer-rotation indications accumulate while systematics remain live
- Stage 2: `1973-1974` onward
  dark halos are explicit enough to justify an `H_DM` split from `H_c`
- Stage 3: `1983` onward
  modified gravity is explicit enough to justify an `H_MG` split from residual `H_c`

## Representative End-To-End Trace

The checked representative trace still begins with one prior state:

- `H_STD = 0.6500`
- `H_SYS = 0.2000`
- `H_c = 0.1500`

It ends at:

- `H_DM = 0.4629`
- `H_MG = 0.0800`
- `H_SYS = 0.2194`
- `H_c = 0.1188`
- `H_STD = 0.1189`

So the method does work end to end:

- early anomaly pressure first raises `H_c`
- later explicit families inherit mass from that evolved `H_c`
- the state is carried forward rather than reset

## Broad Versus Sourced Boxes

The work now distinguishes two parameter boxes.

### Broad exploratory box

- `H_c0 in [0.10, 0.25]`
- `H_SYS0 in [0.10, 0.25]`
- `dm_split in [0.30, 0.60]`
- `mg_split in [0.20, 0.40]`

Main result:

- `138 / 144` coarse combinations are stable

### Narrower sourced box

- `H_c0 in [0.12, 0.18]`
- `H_SYS0 in [0.15, 0.25]`
- `dm_split in [0.35, 0.65]`
- `mg_split in [0.05, 0.30]`

This box is meant to reflect the source-backed story:

- there was no late-1950s crisis, so `H_c0` should be positive but not dominant
- systematics remained serious, so `H_SYS0` must stay nontrivial
- by the mid-1970s dark halos should be strong enough to deserve a substantial split
- by 1983 modified gravity should be explicit, but still modest relative to the already-established hidden-mass family

### Best-current tighter sourced box

- `H_c0 in [0.12, 0.16]`
- `H_SYS0 in [0.18, 0.25]`
- `dm_split in [0.40, 0.60]`
- `mg_split in [0.05, 0.20]`

This is the current best no-overclaiming tightening.

It reflects:

- no late-1950s crisis
- persistently nontrivial systematics
- substantial but not near-exhaustive dark-halo explicitness by the mid-1970s
- a later modified-gravity split that stays clearly smaller than the hidden-mass family

## Sourced-Box Numerical Ranges

From [galaxy_rotation_boundaries.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/galaxy_rotation_boundaries.py):

- `final_H_DM in [0.3328, 0.6562]`
- `final_H_MG in [0.0067, 0.1133]`
- `final_H_SYS in [0.1326, 0.3256]`
- `final_H_c in [0.0590, 0.2365]`
- Stage-1 catch-all growth margin in `[0.0194, 0.0371]`

Thresholds in the sourced box:

- minimum `dm_split` needed for `final_H_DM > final_H_SYS`:
  `[0.1333, 0.3333]`
- maximum `dm_split` compatible with `final_H_c > 0.05`:
  `[0.6961, 0.8071]`
- maximum `mg_split` compatible with `final_H_DM > final_H_MG`:
  `[1.0000, 1.0000]`

So the sourced box still has a large acceptable interval for `dm_split`, and `mg_split` is not the binding constraint.

## Best-Current Tighter-Box Numerical Ranges

From the same boundary script:

- `final_H_DM in [0.3725, 0.5920]`
- `final_H_MG in [0.0079, 0.0635]`
- `final_H_SYS in [0.1758, 0.3149]`
- `final_H_c in [0.0795, 0.1954]`
- Stage-1 catch-all growth margin in `[0.0194, 0.0309]`

Thresholds in the best-current tighter box:

- minimum `dm_split` needed for `final_H_DM > final_H_SYS`:
  `[0.1800, 0.3333]`
- maximum `dm_split` compatible with `final_H_c > 0.05`:
  `[0.7304, 0.7982]`
- maximum `mg_split` compatible with `final_H_DM > final_H_MG`:
  `[1.0000, 1.0000]`

So the tighter box still leaves a broad acceptable region.

## Steelmanned Split Result

From [galaxy_rotation_steelmanned_splits.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/galaxy_rotation_steelmanned_splits.py):

- sourced steelman derived `dm_split in [0.2770, 0.6293]`
- sourced steelman derived `mg_split in [0.0072, 0.1541]`

Against the sourced explicit-trace acceptable region:

- acceptable `dm_split in [0.3333, 0.6961]`
- acceptable `mg_split in [0.0000, 1.0000]`

So the overlap is:

- `dm_split overlap = [0.3333, 0.6293]`
- `mg_split overlap = [0.0072, 0.1541]`

That means the historically tightened steelman still survives the current consistency check.

Against the best-current tighter explicit-trace region:

- acceptable `dm_split in [0.3333, 0.7304]`
- acceptable `mg_split in [0.0000, 1.0000]`

So the overlap there is:

- `dm_split overlap = [0.3333, 0.6293]`
- `mg_split overlap = [0.0072, 0.1541]`

The tighter box still does not produce a non-overlap failure.

## Verdict

Current best verdict:

> The galaxy case does not currently deliver a decisive anti-Bayesian result. What it does show is that a serious Bayesian reconstruction of anomaly-driven science needs persistent catch-all bookkeeping and principled hypothesis-splitting, but once that is allowed, the sourced galaxy case remains internally stable over a substantial region.

That is still important.

It undercuts easy Bayesian reassurance that hypothesis growth is no special problem, but it does not yet show a non-overlap failure where the historically derived split ranges cannot fit inside the acceptable Bayesian region at all.
