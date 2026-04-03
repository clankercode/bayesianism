# Trilemma A

## Statement

The candidate trilemma is:

- **Openness:** remain genuinely open to unconceived alternatives and newly discovered explanatory bridges,
- **Principled scoping:** determine non-arbitrarily which hypothesis families are live and which observations are relevant,
- **Tractability:** keep the epistemic procedure usable by finite agents.

The strongest current formulation is conditional:

> No open-world Bayesian scoping procedure can jointly satisfy strong openness, non-arbitrary scoping, and tractable finite inference unless the admissible bridge/model class is restricted by extra-formal structure.

Equivalent trilemma form:

- open + principled -> intractable
- open + tractable -> heuristic or bias-loaded pruning
- principled + tractable -> bounded openness

## Why It Looks Promising

The core pressure is straightforward. If the system is truly open, then the space of possible domain links cannot be sharply bounded in advance. If it also scopes in a principled way, it must have a real rule that tells it which links are live. But a sufficiently rich rule seems either computationally explosive or dependent on heuristic salience filters that are not themselves delivered by Bayes' theorem.

The persistent-cough example makes the problem intuitive. The agent can update over a narrow medical space, a wider medical-plus-environmental space, or an even wider space including public-health and exotic-conspiracy possibilities. A principled answer to which space is live appears to require a relevance filter. If the relevance filter is weak, the system explodes; if it is strong, the question shifts to how the filter is justified.

## Search-Space Formulation

One promising formalization is:

- let an observation `E` induce a set `B(E)` of candidate explanatory bridges from the current domain `D0` to neighboring or expanded domains `D1 ... Dn`,
- let a scoping rule choose a live subset `L(E) ⊆ B(E)` before Bayesian updating.

Then the constraints become:

- **Openness:** `L(E)` must remain sensitive to newly available or previously unconceived bridges,
- **Principled scoping:** membership in `L(E)` must be rule-governed rather than ad hoc,
- **Tractability:** computing `L(E)` must be bounded for finite agents.

If `B(E)` is allowed to range over sufficiently compositional causal chains, relevance closures, or domain-crossing explanations, then a complete search becomes combinatorial at best and plausibly unbounded. A tractability-preserving restriction therefore seems forced to hard-code a bias toward certain bridge-types, domain descriptions, or model vocabularies.

## Strongest Bayesian Reply

The best reply is likely a layered one:

- use a catch-all or open-minded Bayesian structure to preserve openness,
- use causal/model-selection structure to make scoping principled,
- accept only bounded rationality or practical tractability rather than full ideal tractability.

This reply is not trivial. It may show that the trilemma only bites if the three constraints are stated too strongly. The challenge for the paper is to distinguish "tractable for real finite inquirers" from "merely outsourced to modeling judgment".

The strongest current version of the reply is **structured search**:

- Bayesian networks / causal graphs,
- priors over model classes,
- complexity-sensitive penalties,
- open-minded Bayesianism with catch-all handling.

This is serious. But it also sharpens the pressure point: once the admissible model class, bridge schema, or relevance vocabulary is fixed in advance, the distinctively Bayesian part may be functioning mainly as a back end inside a pre-structured non-Bayesian search front end.

## Theorem-Friendly or Dilemma-Friendly?

At present this looks more **trilemma-friendly with a complexity-theoretic backbone** than like a clean unconditional impossibility theorem.

A theorem may become possible only in a restricted form. For example:

- define a finite but expanding set of domain families,
- define a cost for considering cross-domain bridges,
- define openness as keeping nonzero mass on bridge families not yet explicitly represented.

Then one might prove a conditional result of the form:

> For sufficiently expressive bridge spaces, any tractable scoping rule must be incomplete or bias-loaded.

That is weaker than a universal impossibility theorem, but still strong enough to matter.

## Useful Toy Example

`E`: persistent cough.

Potential domain families:

- medicine,
- environment,
- pharmacology,
- public health,
- outlandish agency/conspiracy hypotheses.

If the agent gives every family live consideration, reasoning becomes unwieldy. If she prunes, she needs a non-arbitrary pruning rule. If she says "just use the best current model", the problem has been pushed up to how the current model is selected.

## Internal Leads

- [future-ideas/idea-bayesian-regress.md](/home/xertrov/src/bayesian-inconsistencies/future-ideas/idea-bayesian-regress.md)
- [future-ideas/idea-computational-incoherence.md](/home/xertrov/src/bayesian-inconsistencies/future-ideas/idea-computational-incoherence.md)
- [papers/catch-all-collapse/paper/04-failed-defenses.md](/home/xertrov/src/bayesian-inconsistencies/papers/catch-all-collapse/paper/04-failed-defenses.md)

## Literature Leads

- Williamson (2003), *Bayesianism and Language Change*
- Wenmackers and Romeijn (2016), *New Theory about Old Evidence*
- Stanford (2006), *Exceeding Our Grasp*
- Steele and Stefánsson (awareness-growth / belief revision work)

## Current Judgment

This remains a strong organizing trilemma even if it never becomes a standalone theorem. Its main role is to pressure-test any repair proposed for `B` or `C`. If the repair says "just widen the model" or "just consider richer relevance structures," `A` asks whether the widening remains open, principled, and tractable without relying on extra-formal structural restrictions.
