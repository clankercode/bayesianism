# Trilemma A: Openness vs Principled Scoping vs Tractability

## Clean Statement

An open-world Bayesian system seems to want all three of the following:

- `Openness`: room for unconceived alternatives and newly discovered
  explanatory bridges.
- `Principled scoping`: a non-arbitrary account of which domains and
  hypotheses are live for a given observation.
- `Tractability`: a procedure usable by finite agents without global search
  across every remotely possible bridge.

The working suspicion is that, in open-ended inquiry, at most two are
available at once.

## Why The Tension Arises

If the system remains genuinely open, the number of candidate bridges from an
ordinary observation grows rapidly. A persistent cough may be relevant to
medicine, housing, pharmacology, occupational exposure, public-health clusters,
and more remote possibilities. A fully principled rule would need to tell the
agent where to stop without merely saying "use common sense." But a rule rich
enough to do that threatens to become either computationally intractable or
dependent on preloaded salience judgments.

## Strongest Bayesian Reply

The strongest reply is not bare conditionalization. It is some extended package:

- causal modeling / Bayesian networks,
- feature selection or model-selection machinery,
- open-minded Bayesianism with catch-all handling,
- or priors over model classes and relevance structures.

This reply is serious. It says the Bayesian need not search everything; she
searches within a structured model space. The concern is that the structure
itself may be doing the substantive scoping work.

## Preliminary Assessment

This looks more like a `trilemma-friendly` target than an immediate theorem.
The likely shape is:

- if you preserve openness and principled scoping, you lose tractability;
- if you preserve openness and tractability, you rely on heuristic salience or
  domain filtering;
- if you preserve principled scoping and tractability, you sharply bound the
  space and lose meaningful openness.

A theorem might be available only after strong idealizations.

## Toy Example

Persistent cough:

- Narrow live space: infection, asthma, reflux, lung cancer.
- Wider live space: mold, medication side effect, workplace irritants,
  wildfire smoke, poor ventilation.
- Very wide space: remote conspiratorial or cross-domain explanations.

To stay open, the system must not exclude the wider possibilities too quickly.
To stay tractable, it must exclude most of them quickly. To stay principled,
that exclusion must be more than an ad hoc practical shortcut.

## Prior-Art Leads

- Williamson on language change / changing hypothesis spaces.
- Wenmackers and Romeijn on open-minded Bayesianism.
- Stanford on unconceived alternatives.
- Objective Bayes and model-selection literature on structured search spaces.

## Next Questions

- Can "principled scoping" be made precise enough to avoid trivialization?
- Is there a defensible complexity-theoretic formulation of this trilemma?
- Does the best Bayesian reply inevitably collapse into "Bayesian back end,
  non-Bayesian front end"?
