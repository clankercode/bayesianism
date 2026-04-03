# Case Studies

This folder holds concrete confirmation episodes for the `lambda-bayes` research line.

Each case note should separate four things clearly:

1. historical reconstruction
2. formal setup
3. checked numerical outputs
4. unresolved assumptions

The aim is to avoid mixing:

- literature-backed claims
- provisional modeling choices
- hand calculations that have not been verified

## Current convention

Each case note should include:

- `Status`
- `Time slice`
- `Root question`
- `Conceived hypotheses`
- `Catch-all interpretation`
- `Evidence model`
- `Prior scenarios`
- `Numerical checks`
- `Open historical questions`
- `Next steps`

Where possible, pair the note with a small reproducible check script under `lambda-bayes/checks/`.

## Current case map

### Static dossiers

- `mercury-gr-1915-1919.md`
  Current best-developed case. Late-1915 Mercury confirmation with source-backed priors, envelopes, and threshold checks.

- `eddington-1919.md`
  Contrast case. Novel evidence plus explicit systematics pressure.

- `eddington-1919-follow-on.md`
  Follow-on note separating the later credibility dispute over systematics from the initial November observational package.

- `comparison-mercury-eddington.md`
  Cross-case synthesis note for the two static cases plus the current galaxy result.

- `phlogiston-oxygen.md`
  First retrospective-failure scaffold where the later winning theory plausibly sits inside the earlier catch-all.

### Longitudinal dossiers

- `galaxy-rotation-longitudinal.md`
  Source-backed end-to-end case for tracing Bayesian belief across anomaly growth and hypothesis splitting.

- `galaxy-rotation-results.md`
  Compact results note for the longitudinal case, including the narrower sourced box and the steelmanned split verdict.

### Source memos

- `mercury-gr-sources.md`
- `eddington-1919-sources.md`
- `galaxy-rotation-sources.md`
- `phlogiston-oxygen-sources.md`

## Static vs Longitudinal

Use a static dossier when the question is:

- "Was the confirmation robust at time `t`?"

Use a longitudinal case when the question is:

- "How should Bayesian belief evolve across `t0 ... tn` as evidence accumulates and new hypotheses become explicit?"
