# Galaxy Rotation End-to-End Dossier

## Status

Historical longitudinal dossier `v0.1`.

This file is no longer just a scaffold. It now contains:

- source-backed stage boundaries
- a full explicit-hypothesis ledger from pre-anomaly background to post-Milgrom competition
- a representative end-to-end trace using one initial prior state plus a catch-all
- a first stability sweep showing where the qualitative result is and is not robust
- a narrower source-constrained parameter box
- a historically tightened split-steelman check

What remains unfinished:

- narrower likelihood bands tied to specific sub-episodes and data sets
- deeper source work on how aggressively the dark-halo family should dominate by the late 1970s
- deeper source work on how much prior mass the first explicit modified-gravity family deserves in `1983`
- a deeper archival pass before the best-current tighter sourced box can be narrowed further without overclaiming

## Root Question

Can we start before the galaxy-rotation anomaly is stabilized, use one initial prior state plus a catch-all, and trace Bayesian updating all the way to the later dark-matter versus modified-gravity competition without silently resetting the state?

## Why This Case Matters

This is the project's first real end-to-end test.

Mercury and Eddington are static time-slice dossiers. They ask whether confirmation is robust at a chosen moment.

Galaxy rotation asks a harder question:

- what should happen when evidence accumulates gradually
- when successor families are not explicit from the beginning
- and when parts of the explanatory space move from the catch-all into named hypothesis buckets over time

If that cannot be modeled coherently, the project's critique of Bayesian epistemology is incomplete.

## Source-Backed Stage Boundaries

The stage structure in this dossier is anchored in [galaxy-rotation-sources.md](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/cases/galaxy-rotation-sources.md).

Main sources:

- Sofue and Rubin, "Rotation Curves of Spiral Galaxies" (2001):
  https://ned.ipac.caltech.edu/level5/Sept05/Sofue/Sofue_contents.html
- Milgrom, "Modification of the Newtonian dynamics as a possible alternative to the hidden mass hypothesis" (1983):
  https://www.osti.gov/biblio/5668018

### Stage 0: early rotation work without a stabilized anomaly

Approximate period:

- `1914` to the late `1950s`

Source-backed features:

- Slipher and Wolf detect galaxy rotation in `1914`
- Pease (`1918`) finds a steep nuclear rise in M31
- Babcock (`1939`) and Mayall (`1951`) extend M31 rotation outward
- Oort (`1940`) notes a striking mass-light mismatch in NGC 3115

Interpretation:

- rotation and some mass-light tension are visible
- but there is no stabilized explicit dark-halo family yet

### Stage 1: anomalous outer-rotation indications with live measurement worries

Approximate period:

- late `1950s` to early `1970s`

Source-backed features:

- early HI work yields slowly falling or flat outer curves for M31 and M33
- beam and instrumental worries remain salient
- by the early `1970s`, anomalous-looking outer rotation is much harder to dismiss, but not yet fully consolidated

Interpretation:

- this is the key intermediate stage
- anomaly pressure rises
- systematics remain live
- a dark-halo family may still be partly implicit rather than fully explicit

### Stage 2: dark-halo family becomes explicit

Approximate period:

- roughly `1973-1974` onward

Source-backed features:

- Roberts and Rots (`1973`) emphasize flat HI curves
- observers and theorists in the `1973-1974` period explicitly assert extended dark halos
- Rubin and Ford and later Rubin et al. strengthen the flat-curve picture

Interpretation:

- an unseen-mass / dark-halo family should now be explicit
- it should no longer remain buried in the catch-all

### Stage 3: later explicit competition between dark matter and modified gravity

Approximate period:

- from `1983` onward

Source-backed features:

- Milgrom (`1983`) explicitly presents modified dynamics as an alternative to the hidden-mass hypothesis
- later work leaves both unseen mass and modified gravity as live explicit families

Interpretation:

- `H_MG` now deserves its own bucket
- `H_c` still remains as residual uncertainty

## Explicit Hypothesis Ledger

The disciplined longitudinal state space is:

### Stage 0 explicit hypotheses

- `H_STD`: standard luminous-matter gravitation expectations
- `H_SYS`: ordinary observational or modeling-systematic family
- `H_c`: unconceived residual

Not yet explicit:

- `H_DM`
- `H_MG`

### Stage 1 explicit hypotheses

- `H_STD`
- `H_SYS`
- `H_c`

Current modeling choice:

- keep unseen mass inside `H_c` at this stage rather than pretending a mature `H_DM` family already exists

### Stage 2 explicit hypotheses

- `H_STD`
- `H_SYS`
- `H_DM`: unseen-mass / dark-halo family
- `H_c`

Transition rule:

- `H_DM` must be split from the then-current `H_c`

### Stage 3 explicit hypotheses

- `H_STD`
- `H_SYS`
- `H_DM`
- `H_MG`: modified-gravity family
- `H_c`

Transition rule:

- `H_MG` must be split from the then-current residual `H_c`

## Evidence Packages And Qualitative Likelihood Order

This dossier is already source-backed on stage boundaries, but its numbers are still representative rather than final historical fits.

The evidence packages are:

### `E0`: early rotation plus local mass-light tension

Effect:

- does not overthrow `H_STD`
- keeps `H_SYS` and `H_c` nontrivial

### `E1`: repeated anomalous outer-rotation indications before dark halos are consolidated

Effect:

- lowers `H_STD`
- raises pressure on both `H_SYS` and `H_c`
- does not yet require explicit `H_DM`

### `E2`: explicit dark-halo era evidence

Effect:

- strongly favors `H_DM`
- further weakens `H_STD`
- leaves `H_SYS` and `H_c` nonzero

### `E3`: later explicit competition after Milgrom

Effect:

- keeps `H_DM` and `H_MG` both live
- allows `H_DM` to dominate without forcing `H_MG` to zero
- preserves residual `H_c`

## Representative End-To-End Trace

The repo now contains a representative trace in [galaxy_rotation_trace_demo.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/galaxy_rotation_trace_demo.py).

This is not yet a final historical fit. It is a representative trace constrained by the sourced stage structure.

It begins with one initial prior state:

- `H_STD = 0.6500`
- `H_SYS = 0.2000`
- `H_c = 0.1500`

Then it performs two evidence updates and two explicit splits:

1. Stage 1 update on anomalous outer-rotation indications
2. split `H_DM` out of the current catch-all
3. Stage 2 update on the dark-halo era
4. split `H_MG` out of the current residual catch-all
5. Stage 3 update on the later explicit competition

### Checked representative output

From the script:

- Stage 0 priors:
  `H_STD = 0.6500`, `H_SYS = 0.2000`, `H_c = 0.1500`
- Stage 1 posteriors:
  `H_STD = 0.5385`, `H_SYS = 0.2840`, `H_c = 0.1775`
- Stage 2 priors after splitting `H_DM` from `H_c`:
  `H_STD = 0.5385`, `H_SYS = 0.2840`, `H_DM = 0.0799`, `H_c = 0.0976`
- Stage 2 posteriors:
  `H_STD = 0.3463`, `H_SYS = 0.3197`, `H_DM = 0.1927`, `H_c = 0.1413`
- Stage 3 priors after splitting `H_MG` from `H_c`:
  `H_STD = 0.3463`, `H_SYS = 0.3197`, `H_DM = 0.1927`, `H_MG = 0.0424`, `H_c = 0.0989`
- Stage 3 posteriors:
  `H_STD = 0.1189`, `H_SYS = 0.2194`, `H_DM = 0.4629`, `H_MG = 0.0800`, `H_c = 0.1188`

## What This Trace Shows

Three things matter.

### 1. One initial prior state is enough

The case does not require resetting priors halfway through.

The same state is carried forward from Stage 0 to Stage 3.

### 2. Early anomaly pressure first raises the catch-all

Between Stage 0 and Stage 1:

- `H_STD` falls from `0.6500` to `0.5385`
- `H_SYS` rises from `0.2000` to `0.2840`
- `H_c` rises from `0.1500` to `0.1775`

This is the key intermediate behavior the project wanted to preserve.

### 3. Later explicit families inherit mass from the catch-all

The later dark-matter and modified-gravity families do not appear from nowhere.

They are split out of the historically evolved catch-all:

- `H_DM` is split from Stage-1 `H_c`
- `H_MG` is split from Stage-2 residual `H_c`

That is the right consistency discipline for anomaly-driven science.

## Stability Sweep

The repo now also contains a sweep in [galaxy_rotation_sweep.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/galaxy_rotation_sweep.py).

For exact thresholds and output ranges, it now also contains [galaxy_rotation_boundaries.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/galaxy_rotation_boundaries.py).

It varies:

- initial `H_c` in `{0.10, 0.15, 0.20, 0.25}`
- initial `H_SYS` in `{0.10, 0.15, 0.20, 0.25}`
- `H_DM` split fraction in `{0.30, 0.45, 0.60}`
- `H_MG` split fraction in `{0.20, 0.30, 0.40}`

The qualitative stability criterion is:

1. Stage-1 anomaly pressure raises `H_c`
2. final `H_DM > H_MG`
3. final `H_DM > H_SYS`
4. residual final `H_c > 0.05`

### Checked sweep result

The current sweep gives:

- `138 / 144` stable combinations

The unstable region is narrow.

Every unstable case occurs when:

- initial `H_c = 0.10`
- `H_DM` split fraction is only `0.30`
- initial `H_SYS` is already relatively high at `0.20` or `0.25`

So the end-to-end trace fails only when:

- the initial catch-all reservoir is small
- systematics are already fairly strong
- and too little of the catch-all is later allowed to become explicit dark matter

That is a substantive result, not just a technical one.

It means the qualitative trace is stable over a broad region and breaks only in a specific corner of parameter space.

## Precise Boundary Results

The boundary script gives a more exact picture than the coarse sweep.

### Global output ranges over the current parameter box

Over:

- `H_c0 in [0.10, 0.25]`
- `H_SYS0 in [0.10, 0.25]`
- `dm_split in [0.30, 0.60]`
- `mg_split in [0.20, 0.40]`

the resulting final ranges are:

- `final_H_DM in [0.2652, 0.6920]`
- `final_H_MG in [0.0289, 0.1909]`
- `final_H_SYS in [0.0727, 0.3612]`
- `final_H_c in [0.0545, 0.2517]`

### Stage-1 catch-all growth is analytically robust in this box

The exact condition for Stage-1 anomaly pressure to raise the catch-all is:

- `3 * H_c0 + 5 * H_SYS0 < 3`

Across the current parameter box, that condition is always satisfied.

The actual growth margin ranges over:

- `stage1_H_c - H_c0 in [0.0170, 0.0530]`

So the first dynamic effect is not fragile under the current assumptions.

### The real boundary is the later dark-matter split

Across the current parameter box:

- the minimum `dm_split` needed to keep `final_H_DM > final_H_SYS` ranges over `[0.0640, 0.4000]`
- the maximum `dm_split` compatible with `final_H_c > 0.05` ranges over `[0.6282, 0.7926]`
- the maximum `mg_split` compatible with `final_H_DM > final_H_MG` ranges over `[0.9091, 1.0000]`

This means:

- `mg_split` is not the binding constraint in the current range
- the hard question is whether enough of the evolved catch-all is later made explicit as `H_DM`

### Worst-case corner thresholds

In the weak-split corner:

- with `H_c0 = 0.10`, `H_SYS0 = 0.20`, and `mg_split = 0.40`, stability needs `dm_split > 0.3200`
- with `H_c0 = 0.10`, `H_SYS0 = 0.25`, and `mg_split = 0.40`, stability needs `dm_split > 0.4000`

Equivalently, if the later dark-matter split remains weak at `dm_split = 0.30` and `mg_split = 0.40`, then stability needs:

- `H_c0 > 0.1067` when `H_SYS0 = 0.20`
- `H_c0 > 0.1333` when `H_SYS0 = 0.25`

That is the first concrete uncertainty range the longitudinal case can now report.

## Narrower Source-Constrained Box

The dossier now also distinguishes a narrower sourced box from the original broad exploratory box.

The source rationale comes from [galaxy-rotation-sources.md](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/cases/galaxy-rotation-sources.md):

- no late-`1950s` crisis over missing mass
- persistent systematics worries through the early `1970s`
- explicit dark-halo commitment by the `1973-1974` period
- later explicit modified-gravity competition from `1983` onward

Current source-constrained box:

- `H_c0 in [0.12, 0.18]`
- `H_SYS0 in [0.15, 0.25]`
- `dm_split in [0.35, 0.65]`
- `mg_split in [0.05, 0.30]`

This excludes the least historical corners of the earlier scan without pretending the history is numerically exact.

### Checked sourced-box output ranges

From [galaxy_rotation_boundaries.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/galaxy_rotation_boundaries.py):

- `final_H_DM in [0.3328, 0.6562]`
- `final_H_MG in [0.0067, 0.1133]`
- `final_H_SYS in [0.1326, 0.3256]`
- `final_H_c in [0.0590, 0.2365]`
- Stage-1 catch-all growth margin in `[0.0194, 0.0371]`

Thresholds over the sourced box:

- minimum `dm_split` needed for `final_H_DM > final_H_SYS`:
  `[0.1333, 0.3333]`
- maximum `dm_split` compatible with `final_H_c > 0.05`:
  `[0.6961, 0.8071]`
- maximum `mg_split` compatible with `final_H_DM > final_H_MG`:
  `[1.0000, 1.0000]`

So even the sourced box still leaves a broad acceptable interval for `dm_split`, and `mg_split` is not the active bottleneck.

## Steelmanned Split Model

The earlier versions of this dossier treated `dm_split` and `mg_split` as free stage-transition parameters.

That was useful for mapping the geometry, but it was not the best Bayesian version of the problem.

The stronger version is now implemented in [galaxy_rotation_steelmanned_splits.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/galaxy_rotation_steelmanned_splits.py).

### Core idea

Instead of choosing `dm_split` and `mg_split` directly, assume a structured latent mixture inside `H_c`.

Then:

- `dm_split` is the posterior share of latent dark-matter-like possibilities inside `H_c` when the dark-halo family becomes explicit
- `mg_split` is the posterior share of latent modified-gravity-like possibilities inside the residual `H_c` when modified gravity becomes explicit

That is more favorable to Bayesianism because:

- the split fractions are evidence-sensitive
- they are not arbitrary loop knobs
- and they can be updated associatively like ordinary Bayesian quantities

### Batch invariance result

Using stage totals of `20` observations for the latent Stage-1 and Stage-2 evidence, the derived ranges are identical for batch sizes:

- `1`
- `2`
- `4`
- `5`
- `10`
- `20`

Numerically, the largest batching discrepancy is only at floating-point noise level:

- `max |dm_split diff| <= 4.44e-16`
- `max |mg_split diff| <= 3.89e-16`

So the steelmanned split model is robust to whether the same evidence arrives one datum at a time or in blocks of twenty.

### Derived split ranges under the tightened steelman envelope

The historically tightened latent-mixture envelope now yields:

- `dm_split in [0.2770, 0.6293]`
- `mg_split in [0.0072, 0.1541]`

### Comparison with acceptable ranges

From the narrower sourced explicit-trace box, the current acceptable ranges are:

- `dm_split in [0.3333, 0.6961]`
- `mg_split in [0.0000, 1.0000]`

So the sourced overlaps are:

- `dm_split overlap = [0.3333, 0.6293]`
- `mg_split overlap = [0.0072, 0.1541]`

This matters because it addresses the strongest version of the worry:

- if the evidence-derived split ranges had no overlap with the acceptable ranges, that would be a substantive problem for the Bayesian reconstruction
- in the current historically tightened steelman, the overlap is still non-empty for both `dm_split` and `mg_split`

So the present result is:

> the steelmanned Bayesian version survives this consistency check, but only because the evidence-derived split ranges still overlap the final-state acceptable region.

## Current End-To-End Result

The current sourced longitudinal result is:

> Yes. A single initial prior state plus a catch-all can be carried from pre-anomaly galaxy rotation work to the later dark-matter versus modified-gravity era, provided newly explicit families are split out of the currently evolved catch-all rather than silently inserted from nowhere.

More specifically:

- the sourced stage boundaries support a four-stage trace
- the representative trace shows the required update discipline works
- the broad sweep shows that the qualitative result is stable across most tested parameter settings
- the narrower sourced box still leaves a wide acceptable interval for `dm_split`
- and the historically tightened steelman still has non-empty overlap with that interval

## Interpretation In Light Of The Project

This matters for the broader `lambda-bayes` project because it answers a real methodological challenge.

The project can now say all of the following at once:

- some static confirmation episodes look robust, such as Mercury under the current best baseline
- some static episodes look fragile, such as Eddington under explicit systematics
- longitudinal anomaly-driven science can still be traced coherently with one evolving prior state plus a catch-all

So the current lesson is not that Bayesian reasoning is impossible.

It is that a serious Bayesian reconstruction must:

- keep a catch-all from the start
- allow anomaly pressure to increase it before successor families are explicit
- and then split later explicit hypotheses out of that historically evolved catch-all

That weakens easy Bayesian reassurance, but it does not yet force a decisive anti-Bayesian conclusion from this case.

## Current Limits

This dossier is still not a final historical fit.

What remains to do:

- narrow the stage likelihoods using more detailed sub-case evidence
- tighten the source basis for the dark-halo and modified-gravity split envelopes
- compare the resulting end-to-end galaxy trace directly with the Mercury and Eddington static results
