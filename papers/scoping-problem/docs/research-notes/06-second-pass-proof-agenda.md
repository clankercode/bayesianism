# Second-Pass Proof Agenda

This note records the current second-pass research agenda after the first A-D exploration and joint-satisfiability matrix.

## Current Ranking

- `B` is the strongest candidate for a small formal result.
- `C` is the safest criticism-resistant backbone.
- `A` is the cleanest organizing trilemma and a useful pressure-test for any repair.
- `D` is promising if formulated cautiously as a modularity/global-coherence problem rather than with an overstrong universal nonlocality slogan.

## New Subagent Pass

Three proof-facing subagents were launched to push `A`, `B`, and `D` beyond first-pass pressure points:

- `A`: try to formalize openness vs principled scoping vs tractability in theorem-friendly terms
- `B`: try to extract a toy impossibility or trilemma from locality vs expandability vs prior stability
- `D`: try to formulate an embedding or non-unique-global-model result for modular local models with overlapping residual mass

`C` and theorem-adjacent prior art are already comparatively well covered by the first wave and existing notes, so they function as constraints on how aggressive the proof-facing branches are allowed to become.

## Branch-Specific Targets

## A: Openness vs Principled Scoping vs Tractability

### Best-case result

A trilemma or complexity-shaped impossibility:

> any sufficiently open and principled scoping procedure for finite agents is intractable; any tractable approximation must rely on extra-formal salience filters or sharply bounded spaces.

### Minimal useful deliverable

- a crisp trilemma statement
- a toy cough-space explosion example
- a demonstration that "reasonable pruning" is not delivered by bare conditionalization

### Risk

The branch can drift into generic bounded-rationality complaints unless kept tightly tied to evidential scoping and open-world Bayesian ambition.

## B: Locality vs Expandability vs Prior Stability

### Best-case result

A small toy theorem or impossibility result:

> under open-world expansion with nontrivial catch-all decomposition, no update rule can jointly preserve locality, expandability, and strong prior stability.

### Minimal useful deliverable

- a two-stage cough model:
  - stage 1: local medical hypothesis space with residual catch-all
  - stage 2: environmental/pharmacological causes become explicit
- comparison of at least three update rules:
  - strict locality
  - aggressive expansion
  - ratio-preserving catch-all decomposition
- a table showing which desideratum each rule sacrifices

### Why this branch matters

This is the cleanest bridge between the new scoping project and:

- catch-all collapse
- winner reversal / reformulation instability
- awareness growth
- the ordinary `persistent cough` example

## C: Non-Circularity vs Accurate Scoping

### Best-case result

A sharpened, criticism-resistant dilemma:

> either the Bayesian system uses rich background structural knowledge to scope accurately, in which case the distinctively Bayesian core no longer deserves explanatory primacy, or it withholds that knowledge and predictably mis-scopes.

### Minimal useful deliverable

- a modesty/incompleteness argument that survives Bayesian retreat
- explicit tie to evidence individuation:
  - what counts as evidence
  - what the evidence is evidence for

### Why this branch matters

Even if the more ambitious trilemmas fail, `C` likely remains as a durable result.

## D: Modular Bayesian Practice vs Global Coherence

### Best-case result

A toy embedding or non-uniqueness result:

> local posteriors from overlapping scoped models need not determine a unique coherent global posterior once their catch-alls overlap or later decompose.

### Minimal useful deliverable

- a three-module cough example:
  - medicine
  - home environment
  - workplace exposure
- explicit overlap in residual mass
- demonstration that combining local posteriors requires extra assumptions not fixed by the local models themselves

### Risk

This branch is easiest to overstate. The target should be cautious:

- not "everything updates everything"
- but rather "global coherence is harder than modular practice makes it appear, especially under shared residual uncertainty"

## Cross-Branch Strategy

The most likely paper architecture at the moment is:

1. `C` as the conceptual backbone
2. `B` as the main structural amplification and toy-formal center
3. `A` as the pressure-test for repair strategies
4. `D` as the cautious payoff branch linking scoping to catch-all interaction and modular/global coherence

## Immediate Next Local Tasks

- Build the toy model for `B`.
- Draft a stronger `C` note that explicitly targets Bayesian retreat-to-modesty.
- Use the matrix in `05-joint-satisfiability-matrix.md` to evaluate any proposed proof or repair.
