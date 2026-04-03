# Dilemma D

## Statement

The candidate dilemma is:

- either we permit modular local Bayesian practice, where separate domains are modeled semi-independently,
- or we insist on stronger global coherence across domains and their residual uncertainties.

The suspicion is that both options are costly. Modular practice hides cross-domain dependence and catch-all interaction; full coherence threatens combinatorial blow-up and unstable global revision.

## Why It Looks Promising

This is where the scoping problem connects most directly to the catch-all program and to heterogeneous hypothesis spaces. Scientists and ordinary agents routinely reason in modules: medicine, housing, pharmacology, weather, and so on. But if each module carries its own residual "something else is going on" term, then those residuals cannot always be treated as independent. The more seriously that interaction is taken, the harder it becomes to preserve neat local Bayesianism.

This is also the most natural place to connect with multi-agent and social versions of the problem. Different investigators may not only have different priors; they may be operating with different domain partitions and different catch-alls. Comparison across them then becomes structurally nontrivial.

## Strongest Bayesian Reply

The strongest reply is to say:

- modularization is just good modeling practice,
- only genuinely coupled domains need to be joined,
- global coherence is an ideal that can be approximated hierarchically,
- and the burden of identifying couplings belongs to scientific model building rather than to conditionalization itself.

Again, this is a serious reply. The line of attack is that it concedes the main point unless a Bayesian can show how the coupling rule is fixed in a principled internal way.

## Theorem-Friendly or Dilemma-Friendly?

This looks more **dilemma-friendly** than theorem-friendly at first pass, though it may borrow formal leverage from other projects:

- heterogeneous hypothesis spaces,
- catch-all interaction,
- regrouping / embedding problems,
- winner reversal under space changes.

It may be possible to prove a limited result about the impossibility of preserving both modular independence and globally coherent residual treatment under certain embedding assumptions.

## Useful Toy Example

Run separate cough updates in three modules:

- medical,
- environmental,
- pharmacological.

Each module contains a local catch-all. Later, a house-toxicity bridge is introduced that couples the first two. Question: is there a principled way to reconstruct a single coherent posterior history from the previously modular updates, or must one accept either hidden inconsistency or large retrospective revision?

## Internal Leads

- [future-ideas/idea-babel-bayesians.md](/home/xertrov/src/bayesian-inconsistencies/future-ideas/idea-babel-bayesians.md)
- [papers/catch-all-collapse/paper/05-connections.md](/home/xertrov/src/bayesian-inconsistencies/papers/catch-all-collapse/paper/05-connections.md)
- [future-ideas/idea-hypothesis-space-winner-reversal.md](/home/xertrov/src/bayesian-inconsistencies/future-ideas/idea-hypothesis-space-winner-reversal.md)

## Literature Leads

- open-minded Bayesianism
- awareness-growth / belief-extension work
- model-selection and embedding problems
- social Bayesianism where common spaces are not shared

## Current Judgment

This is probably not the cleanest starting theorem, but it may become the paper's most distinctive connection point. It links the local scoping problem to catch-all collapse, heterogeneous spaces, and social epistemology in one move.
