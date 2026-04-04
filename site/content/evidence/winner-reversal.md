+++
title = "Winner Reversal"
description = "Expanding the hypothesis space can reverse which hypothesis wins, with no principled redistribution rule"
date = 2026-02-15
template = "paper.html"

[extra]
status = "complete"
authors = ["Max Kaye", "Claude Opus 4.6 (Anthropic)", "GPT-5.4 (OpenAI)"]
pdf = "winner-reversal.pdf"
html_preview = "winner-reversal.html"
criticism = "expanding the hypothesis space can reverse which hypothesis wins"
+++

When a Bayesian agent expands their hypothesis space --- by considering a new alternative or subdividing an existing hypothesis --- the winner among the original hypotheses can reverse, even when the new hypothesis itself does not win.

We prove this reversal is impossible if the prior ratio between existing hypotheses is preserved (Theorem 1), but trivially achievable under any asymmetric redistribution (Theorem 2). Since Bayesian epistemology provides no principled rule for redistributing priors when new hypotheses enter the space, the identity of the winning hypothesis depends on a non-evidential modelling choice that the framework cannot constrain.

Three worked examples demonstrate the phenomenon: ecological mechanism decomposition, medical subdivision, and abstract hypothesis addition --- including cases where the reversal persists even under consistent likelihood decomposition.

Notably, this incompleteness is specifically Bayesian: in a likelihoodist framework, pairwise evidence assessments are invariant under hypothesis-space expansion.
