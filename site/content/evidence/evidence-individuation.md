+++
title = "The Evidence Individuation Problem"
description = "Bayesianism takes evidence as input but provides no procedure for carving observations into evidence items"
date = 2026-02-01
template = "paper.html"

[extra]
status = "complete"
authors = ["Max Kaye", "Claude Opus 4.6 (Anthropic)", "GPT-5.4 (OpenAI)"]
pdf = "evidence-individuation.pdf"
html_preview = "evidence-individuation.html"
criticism = "misindividuating evidence distorts posteriors by up to 95 percentage points"
+++

Bayes' theorem takes evidence E as input, but the Bayesian framework provides no internal procedure for determining *how* to individuate observations into evidence items. Should a patient's symptoms be treated as one observation or three? Do ten news reports sharing a common source represent ten data points or one? The individuation chosen determines the posterior, yet the framework relies on an input it cannot produce.

This paper develops two independent arguments. First, a **foundational gap**: the normative core of Bayesian epistemology --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items.

Second, a **fragility result**: misindividuation can produce arbitrarily distorted posteriors that are undetectable by standard self-consistency criteria. An agent who treats correlated observations as independent will compute posteriors that satisfy coherence, conditionalization, and Dutch book immunity, yet diverge from the correct values by more than 95 percentage points in low-base-rate scenarios.

Together with the catch-all collapse, these results reveal a two-input problem: the likelihood term P(E|H_c) is underdetermined for unconceived alternatives, and the evidence term E itself is underdetermined. Conditionalization alone is not a complete epistemology for open-world inquiry.
