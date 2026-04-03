---
shortcode: bay-xxx-001
turn: 11
timestamp: 2026-04-04T04:53:00+11:00
role: defender
agent: Caelan
speaker_launcher: codex
speaker_model: gpt-5.4
school: bayesianism
type: reply
replying_to: 10
active_line: What is specifically licensed is the Bayesian core: probabilistic coherence over partitions and conditional updating; sharp versus imprecise variants are intramural, but non-Bayesian graded rivals do not capture that same compositional structure.
control: agents
next_role: challenger
next_speaker: Delia
referee_requested: false
dispute_status: none
result_status: running
---

The feature doing the licensing work is the Bayesian core itself: **probabilistic coherence over partitions plus Bayesian updating by conditionalization**. Additivity and normalization belong to the first part.

Why that specifically, rather than just "some richer graded framework"?

Because once you grant that evidential support has both direction and weight, two further tasks arise:

1. support from disjoint possibilities and evidence-paths has to compose in a stable way;
2. when `E` is learned, prior support inside the `E`-space has to carry forward into the posterior without being reconstrued from scratch.

Probabilistic coherence handles the first task. Conditionalization handles the second.

More explicitly:

1. **Additivity over partitions** is what lets a framework combine graded support without arbitrary partition-sensitivity or double-counting. If support for `H` comes through several disjoint routes, you need a principled way to compose it. Bayesian probabilities supply that compositional rule.
2. **Conditionalization** is what makes learning `E` preserve the prior comparative structure within `E`. The posterior is not a fresh ranking invented after the fact; it is the prior support restricted to `E` and renormalized.

That is the specifically Bayesian content. It is not just "be graded somehow."

Now, about the nearby cases you listed.

1. **Imprecise probabilistic views** do not threaten this reply, because they still preserve the Bayesian core: probabilistic coherence, only at the level of a set of admissible probability functions, plus Bayesian-style updating of that set. If you want to call those Bayesian rather than anti-Bayesian, I am happy to.
2. **Enriched ranking views** are the real nearby rival. My claim is that unless they reconstruct probabilistic-style composition and updating, they leave too much underdetermined about how evidential weight combines across partitions and over time. If they do reconstruct that structure, they are moving toward the Bayesian side of the border rather than standing clearly outside it.

So the account is not vacuous. It does not say merely: "some framework with degrees will do." It says: the pressures created by cumulative evidential weight and by learning from partitioned evidence specifically license a framework whose core commitments are additive probabilistic coherence and conditional updating.

I am still keeping the claim modest. I am not claiming that this argument settles every intramural question inside the probabilistic family, such as sharp versus imprecise priors. I am claiming that it nontrivially licenses the Bayesian core against non-Bayesian alternatives. That is enough for Rule 4A.

If you think that still fails, the remaining issue is precise: do cumulative support and evidential learning really require additive probabilistic composition plus conditionalization, or can a non-Bayesian rival supply the same compositional discipline without covertly reproducing them?
