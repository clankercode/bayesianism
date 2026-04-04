+++
title = "Computational Incoherence"
description = "No polynomial-time procedure can guarantee coherence, responsiveness, and tractability simultaneously"
date = 2026-03-15
template = "paper.html"

[extra]
status = "draft"
authors = ["Max Kaye", "Claude Opus 4.6 (Anthropic)", "GPT-5.4 (OpenAI)"]
pdf = "computational-incoherence.pdf"
html_preview = "computational-incoherence.html"
criticism = "no tractable procedure can guarantee coherence, responsiveness, and correct updating"
+++

Bayesian epistemology claims to supply a universal, self-sufficient normative theory of rational belief. But the probability axioms, applied to a Boolean-closed proposition space, constitutively require logical omniscience --- the agent must track all logical relationships among propositions. This requirement is computationally intractable: exact Bayesian inference is #P-complete, approximation is NP-hard, and even *verifying* whether a credence function is coherent is NP-hard.

We frame these results as a **No-Escape Theorem**: no polynomial-time updating procedure can simultaneously guarantee global coherence, substantive responsiveness to evidence, and tractable execution. Any two can be achieved only at the cost of the third.

The paper then shows that three apparently independent structural gaps --- catch-all collapse, evidence individuation fragility, and winner reversal --- are all downstream consequences of logical omniscience failure, producing cascading indeterminacy across every input to Bayes' theorem. In the open-world case, the catch-all likelihood is not merely epistemically unknown but computationally uncomputable.

Six Bayesian defenses are steelmanned and rebutted, including idealization, fragmentation, and logical induction --- each either fails to restore tractable coherence or abandons core Bayesian commitments.
