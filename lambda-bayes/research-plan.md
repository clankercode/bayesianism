# lambda-bayes Research Plan

## Main Recommendation

The highest-yield original contribution is:

> the first serious quantitative study of how much catch-all mass and catch-all likelihood flexibility are needed to overturn canonical Bayesian confirmation episodes.

`lambda-Bayesianism` should be used as scaffolding, not as the headline claim. The paper should lead with a concrete question about scientific confirmation under unconceived alternatives, not with a new formalism.

## Why This Direction Wins

This direction has the best mix of:

- originality: the Stanford-vs-Bayesian debate is mostly qualitative
- tractability: the threshold calculations are simple once the case study is well specified
- defensibility: the contribution is empirical-formal rather than rhetoric about a new framework
- philosophical payoff: it bears directly on whether Bayesian epistemology is robust in real science

By contrast:

- a general `lambda-Bayesianism` paper is too close to existing imprecise-probability work
- a pure domain-constraint theory paper is promising but technically riskier and easier to stall

## Proposed Thesis

Best current thesis:

> Bayesian confirmation in open-world science is neither automatically destroyed nor automatically safe. Its robustness depends on quantitative features of the case: prior catch-all mass, evidence strength, and the extent to which domain knowledge constrains unconceived alternatives.

That thesis allows strong results in either direction.

## Current Snapshot

Current state of the active cases:

- Mercury presently leans robust under the best current baseline reconstruction.
- Eddington presently leans fragile, mainly because explicit systematics remain a serious rival.
- The project therefore currently supports a mixed comparative thesis rather than a uniform anti-Bayesian verdict.
- The longitudinal track now has a sourced galaxy-rotation dossier with a checked end-to-end trace, a first stability sweep, a narrower sourced box, and a historically tightened split-steelman check that still leaves non-empty overlap.
- The longitudinal side now also has an explicit minimum-discipline rule for event-based hypothesis splitting and a checked failure boundary for less disciplined batching policies.

That is a good place to be. It is historically and philosophically stronger than forcing every case to come out the same way.

## Best Paper Shape

The main paper should have one flagship claim and one support claim.

Flagship claim:

- for historically important confirmation episodes, we can compute the maximum catch-all pressure compatible with robust confirmation

Support claim:

- domain constraints often narrow the admissible catch-all range, so the right question is not unconstrained `[0,1]` sensitivity but constrained robustness under scientifically relevant bounds

## Minimal Original Core

The smallest publishable version is:

1. formalize a clear robustness metric for confirmation under a catch-all
2. apply it carefully to one flagship case with historically defensible priors
3. show how the answer changes under unconstrained vs domain-constrained catch-all bounds
4. explain what that does and does not show about Bayesian epistemology

If only one case study is fully mature, that can still work if the methodology is clean and the case is canonical.

## First Three Case Studies

### Tier 1: Mercury / General Relativity

Use this as the flagship case.

Why it is best:

- canonical confirmation episode
- strong philosophy-of-science relevance
- old-evidence angle is built in
- alternative conceived hypotheses are historically identifiable
- physical constraints are comparatively clear

Key live hypotheses to reconstruct:

- General Relativity
- Newtonian gravity plus perturbation-style explanations
- Vulcan-style explanation
- Nordstrom or nearby relativistic competitors, if historically appropriate for the time slice
- catch-all: further unconceived gravity theories

Primary outputs:

- robustness threshold for `u = P(H_c)`
- posterior interval for GR under different admissible catch-all likelihood bands
- sensitivity table over plausible prior reconstructions

### Tier 2: Eddington 1919

Use this to test a noisier and more contested confirmation episode.

Why it matters:

- novel evidence rather than mostly old evidence
- weaker data quality
- lets you show how evidence quality affects catch-all fragility

Primary output:

- comparison with Mercury showing whether stronger/noisier evidence changes robustness more than prior allocation does

### Tier 3: A retrospective failure case

Best candidates:

- phlogiston vs oxygen
- caloric vs kinetic theory

Why this case matters:

- here the truth really was in the catch-all at the time
- if the framework says these confirmations were fragile, that is a strong diagnostic success
- if it says they were robust, that exposes a limitation honestly

Current best first candidate:

- phlogiston vs oxygen

Why it currently beats caloric as the first dossier:

- the unconceived-alternative structure is cleaner
- it is already central to the repo's broader Stanford-style framing
- it is easier to compress into a first compact retrospective-failure note

## Minimal Theorem Set Needed

Theoretical work should stay minimal and targeted.

Needed results:

1. conceived-order invariance
   This justifies focusing on absolute confirmation against the catch-all rather than reshuffling conceived rivals.

2. robustness-threshold proposition
   Derive the maximum `u` compatible with robust confirmation above a chosen threshold.

3. constrained-catch-all interval proposition
   Show how replacing unconstrained `q in [0,1]` with `q in [q-, q+]` changes the robustness result.

4. optional sequential accumulation proposition
   For multi-step evidence, use the history-likelihood collapse result so the case studies stay one-dimensional computationally.

Only item 3 is plausibly part of the novel theoretical framing. Items 1, 2, and 4 are methodological scaffolding.

## Strong Result vs Null Result

### Strong anti-Bayesian result

This would look like:

- canonical confirmations are fragile under modest catch-all mass
- fragility persists even when the catch-all range is domain-constrained
- historically plausible priors are enough to generate instability

That would materially strengthen the critique of Bayesian epistemology.

### Strong pro-Bayesian result

This would look like:

- canonical confirmations remain robust unless catch-all mass is implausibly large
- domain constraints sharply narrow admissible catch-all likelihoods
- fragility appears only in weak or historically pathological cases

That would still be a good original contribution because it quantitatively limits the Stanford-style challenge.

### Mixed result

This is probably the most likely outcome:

- some episodes are catch-all-fragile
- some are robust
- the difference is explained by evidence structure and domain constraints

That is still publishable, and may be the most believable result.

## Main Risks

### Risk 1: Prior reconstruction dominates everything

Mitigation:

- use ranges and scenarios rather than one privileged prior
- tie priors to explicit historical evidence
- report threshold conditions instead of overstated verdicts

### Risk 2: The catch-all bound is too unconstrained

Mitigation:

- make domain-constrained bounds part of the core method, not an afterthought
- explicitly compare unconstrained and constrained analyses

### Risk 3: The result is "interesting but obvious"

Mitigation:

- emphasize the absence of quantitative work in the literature
- show case-to-case variation, not just one toy computation
- connect results to the live Stanford/Bayesian dispute

### Risk 4: The project drifts back into framework-building

Mitigation:

- keep `lambda-Bayesianism` in the appendix or methods section
- do not sell the paper as a new uncertainty formalism

## Recommended Writeup Sequence

### Paper 1: Quantifying Catch-All Robustness

This should be the first serious target.

Suggested structure:

1. literature dispute: Stanford vs Bayesian reassurance
2. formal robustness metric
3. Mercury case
4. Eddington or one second case
5. constrained-catch-all refinement
6. implications for Bayesian epistemology

### Paper 2: Domain-Constrained Catch-All Theory

Only do this after Paper 1 has traction.

This second paper would ask:

- how domain constraints bound admissible catch-all predictions in general
- which constraint types matter most
- whether there are general upper bounds on interval width

### Paper 3: Repaired process lambda-Bayes

This is optional and lowest priority.

It only becomes attractive if a sharp theorem emerges that is clearly publishable on its own.

### Dynamic Extension: Longitudinal Trace Paper or Appendix

After the static case section is stable, add a dynamic extension that traces Bayesian reasoning across hypothesis growth and repeated evidence.

Best first candidate:

- galaxy rotation evidence from pre-anomaly background through explicit unseen-mass / modified-law hypotheses

The purpose is not to replace the static cases. It is to show that the same project can also track:

- prior transport across time
- hypothesis splitting from the catch-all
- residual uncertainty that remains in `H_c` even after new hypotheses become explicit

That extension is now partially realized in the galaxy dossier:

- one initial prior state plus a catch-all can be carried from pre-anomaly background to later dark-matter versus modified-gravity competition
- the current sweep finds a broad stability region rather than a knife-edge path

## Concrete 4-Stage Work Plan

### Stage 1: Build the Mercury dossier

Deliverables:

- historical note on the live hypothesis space
- prior scenarios with citations or documentary support
- likelihood table for the main evidence episode
- unconstrained robustness calculation
- first-pass constrained catch-all analysis

### Stage 2: Add a contrast case

Deliverables:

- second case dossier
- same quantitative outputs
- cross-case comparison table

### Stage 3: Tighten the constrained method

Deliverables:

- explicit template for turning domain knowledge into `q` bounds
- discussion of what counts as a legitimate scientific constraint
- sensitivity analysis showing how much the bound matters

### Stage 4: Draft the paper

Deliverables:

- main text centered on the case-study result
- appendix with `lambda-Bayes` computational machinery
- transparent discussion of what has and has not been shown

## Immediate Next Steps

1. Create a Mercury case-study note inside `lambda-bayes/`.
2. Fix the exact time slice for the first analysis: pre-1915, 1915, or 1919.
3. List the historically live conceived alternatives for that slice.
4. Gather candidate prior evidence from primary and secondary historical sources.
5. Write the first computation note using both unconstrained and constrained catch-all bands.

## Bottom Line

The best original contribution is:

> not "here is a new Bayesian framework," but "here is the first careful quantitative map of when Bayesian confirmation is robust or fragile under unconceived alternatives."

That uses the existing `lambda-bayes` work well, answers the strongest objections more directly, and gives the project a cleaner publication path.
