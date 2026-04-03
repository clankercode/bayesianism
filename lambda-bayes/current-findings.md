# Current Findings

This note records the present state of the `lambda-bayes` research line.

It is intentionally temporary and revision-prone. The point is to capture the current best reading without forcing readers to reconstruct it from multiple dossiers and check scripts.

## Main Project Direction

Current best direction:

- use `lambda-Bayesianism` as computational scaffolding
- do not lead with it as the main contribution
- focus on quantitative robustness of confirmation under unconceived alternatives

## Best Current Cross-Case Result

The project no longer points toward a uniform verdict about Bayesian confirmation.

Current cross-case reading:

- Mercury currently leans robust
- Eddington currently leans fragile
- Galaxy rotation currently looks dynamically tractable under a disciplined Bayesian trace

That is not a defect. It is the strongest current result.

Why:

- it shows variation across cases
- it blocks the lazy claim that every Bayesian confirmation episode either always survives or always collapses
- it supports a more believable mixed thesis

## Mercury

Current best reading:

- the old `u = 0.4` fragility story is not the best baseline
- the best present baseline is Mercury Envelope B
- Mercury fragility remains live mainly if the history lands near Envelope A
- the tightened Envelope B representative point is stronger than before:
  GR now sits at `(0.6111, 0.7226)` with `u` threshold `0.2440`
- the tightened Envelope A representative point is now a cleaner stress case:
  GR sits at `(0.4836, 0.5984)` with `u` threshold `0.0912`
- the full tightened `B` box still reaches near-boundary subregions,
  so Mercury is robust-leaning rather than an unqualified clean win

Current practical implication:

- domain-constrained catch-all work matters mainly if Envelope A turns out to be the better historical reconstruction

## Eddington

Current best reading:

- the main rival is not the Newtonian prediction
- the main rival is explicit `H_SYS` systematics
- even the current source-constrained representative scenarios remain non-robust above `0.5`

Current practical implication:

- Eddington is the project's best current fragile case
- it shows how explicit systematics can matter as much as, or more than, a broad catch-all
- the tightened representative points are still non-robust:
  Envelope A gives GR `(0.3720, 0.8088)` with `u` threshold `0.0631`
  and Envelope B gives GR `(0.4672, 0.9196)` with `u` threshold `0.0953`
- the full narrowed boxes remain fragile too:
  Envelope A still allows GR as low as `0.2260`, and Envelope B as low as `0.2931`
- the final presentation should now be sequential rather than bundled,
  because `E_P`, `E_S4`, and `E_S16` make the role of `H_SYS` much clearer while preserving the same posterior under the current factorization assumptions
- the project now also has a clean structural reason to separate the main November slice from the later credibility dispute:
  the December `1919` to January `1920` correspondence is best treated as a follow-on `H_SYS`-updating slice rather than as more of the raw eclipse package

## Comparative Thesis

The best current mixed thesis is:

> Bayesian confirmation under open-world science is not uniformly fragile. Robustness depends on case structure. Cleaner cases with manageable explicit rivals can remain robust, while noisy, systematics-heavy cases can remain fragile even when the headline theory is better supported than its classical rival.

## Retrospective Failure Scaffold

The project now also has a first retrospective-failure dossier:

- phlogiston vs oxygen in the early `1770s`

Current status:

- it is still not a final archival case
- but it is no longer just a toy scaffold
- the current best strict default is `1773`, with a broader `1772` to early `1774` steelman window
- the current best repair bucket is now concrete rather than generic:
  phlogiston-family pneumatic-air and air-saturation variants
- the first constrained-envelope pass already shows the kind of result the project needs:
  the stricter `1773` envelope remains materially fragile,
  while the broader framework-confident window remains robust
- the case now also has a first three-part factorization of the evidence package,
  so it no longer depends entirely on one opaque omnibus likelihood

## Longitudinal Extension

The project now also has a dynamic extension path:

- static dossiers answer whether confirmation was robust at a chosen time slice
- longitudinal traces answer how Bayesian belief should evolve as evidence accumulates and hypotheses become explicit

The first planned longitudinal target is:

- galaxy rotation evidence

Current dynamic lesson from the sourced longitudinal dossier:

- early anomaly pressure can increase the catch-all before any successor family is explicit
- later explicit hypotheses should then be modeled as splitting mass out of that historically elevated catch-all

That gives the project a concrete answer to the consistency problem about priors and hypothesis growth across time.

Current checked end-to-end result:

- one initial prior state plus a catch-all is enough to run a full galaxy-rotation trace from pre-anomaly background to later dark-matter versus modified-gravity competition
- the first sweep finds `138 / 144` qualitatively stable combinations
- the unstable corner appears only when the initial catch-all is small, the initial systematics bucket is already high, and the later dark-matter split is weak
- the stronger steelmanned split model also passes:
  evidence-derived `dm_split` and `mg_split` ranges remain batch-invariant and still overlap the acceptable final-state ranges
- under the narrower sourced box:
  - `final_H_DM in [0.3328, 0.6562]`
  - `final_H_MG in [0.0067, 0.1133]`
  - sourced steelman `dm_split in [0.2770, 0.6293]`
  - sourced acceptable `dm_split in [0.3333, 0.6961]`
  - so the source-tightened steelman still survives with non-empty overlap
- under the best-current tighter sourced box:
  - `final_H_DM in [0.3725, 0.5920]`
  - `final_H_MG in [0.0079, 0.0635]`
  - acceptable `dm_split in [0.3333, 0.7304]`
  - the historically tightened steelman still overlaps this region
- the current split-discipline standard is now explicit in [split-discipline.md](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/split-discipline.md)
- its clearest current lower-bound failures are now numerical:
  delaying a distinct-likelihood split past the event threshold changes the representative galaxy state by about `0.3272` in max norm in the `10 + 10` comparison,
  and the broader sweep reaches about `0.9426` in the worst `20`-at-once mis-timed case
- the broader sweep also shows the exact safe region:
  once descendants have distinct likelihoods, loop-based splitting is harmless only when the real split event already lies on the batch boundary

## What Is Most Important Now

1. turn the current notes into a real paper draft rather than leaving them as research fragments
2. decide whether Eddington should stay a single static case or become a two-slice November-plus-credibility trace
3. decide whether the current source-constrained phlogiston case stays appendix-level or moves into the main comparative text
4. keep turning "discipline" into explicit case-independent rules and failure boundaries
5. keep the paper-level claim disciplined: mixed result, not universal collapse

## Current Warning

The project should resist two temptations:

1. going back to a blanket anti-Bayesian slogan
2. drifting back into framework-building for its own sake

The current material is strongest when it stays concrete, comparative, and historically disciplined.
