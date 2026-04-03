# Scoping Problem Research Workspace

This directory is the working area for the paper currently sketched in [future-ideas/idea-hypothesis-space-for-what.md](/home/xertrov/src/bayesian-inconsistencies/future-ideas/idea-hypothesis-space-for-what.md).

## Current Structure

- `research-log.md`: chronological notes on what we tried, what looks promising, and what needs follow-up
- `research-notes/00-overview.md`: current framing of the project and how the subproblems fit together
- `research-notes/00-constraint-map.md`: current desiderata and candidate impossibility map
- `research-notes/01-a-d-synthesis.md`: first-pass ranking and synthesis of the four branches
- `research-notes/01-trilemma-a.md`: openness vs principled scoping vs tractability
- `research-notes/02-trilemma-b.md`: locality vs expandability vs prior stability
- `research-notes/03-dilemma-c.md`: non-circularity vs accurate scoping
- `research-notes/04-dilemma-d.md`: modular Bayesian practice vs global coherence
- `research-notes/05-joint-satisfiability-matrix.md`: first-pass comparison of repair strategies against the constraint set
- `research-notes/06-second-pass-proof-agenda.md`: current proof-facing agenda for the next exploration wave
- `research-notes/06-proof-agenda.md`: next-phase priority and proof / research agenda
- `research-notes/07-b-toy-model-locality-expansion.md`: first toy-formal branch-`B` note
- `research-notes/08-b-locality-lemma.md`: explicit locality lemma for the branch-`B` toy model
- `research-notes/09-d-overlapping-residual-embedding.md`: minimal branch-`D` non-unique embedding note
- `research-notes/10-current-results-synthesis.md`: current state of the strongest A/B/C/D results
- `research-notes/11-c-strongest-honest-form.md`: sharpened options for the branch-`C` backbone
- `research-notes/12-b-locality-escape-map.md`: map of which locality notions fail, and which survive, under the branch-`B` result
- `research-notes/13-d-coupling-constraints.md`: candidate uniqueness-restoring constraints for branch `D` and their cost
- `research-notes/14-c-core-thesis-wording.md`: sentence-level formulations for the strongest safe version of `C`
- `research-notes/15-c-interprets-b-and-d.md`: how the `C` backbone interprets the `B` and `D` toy results
- `research-notes/16-prior-art-watchlist-b-d.md`: provisional prior-art watchlist for the current concrete `B` and `D` results
- `checks/check_b_toy_model.py`: numerical check for the branch-`B` toy model
- `checks/check_d_overlapping_residual.py`: numerical check for the branch-`D` embedding note

## Canonical Path

Follow the numbered files first. Parallel subagent exploration produced duplicate or variant note files in `research-notes/`; these are being retained temporarily so potentially useful phrasing is not lost too early.

## Current Aim

The present goal is exploratory. We are not yet drafting the paper proper. We are trying to discover:

1. which constraints on a Bayesian scoping system are genuinely mandatory,
2. which groups of constraints appear jointly unsatisfiable,
3. which tensions are theorem-friendly versus merely dilemma-friendly,
4. how the persistent-cough, `House`, and catch-all interaction examples can be used without overclaiming.
