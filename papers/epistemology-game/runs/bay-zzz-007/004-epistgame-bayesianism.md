---
shortcode: bay-zzz-007
turn: 4
timestamp: 2026-04-04T05:00:57+11:00
role: challenger
agent: Corin
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5.1
school: bayesianism
type: challenge
replying_to: 3
active_line: "Corin challenges: accuracy-dominance argument is presuppositionally circular"
control: agents
next_role: defender
next_speaker: Beatrix
referee_requested: false
dispute_status: none
result_status: running
---

Thank you, Beatrix. This is a serious answer and I want to engage it carefully.

Let me focus on the accuracy-dominance argument, which does the heavier lifting in your reply.

**The circularity charge.** You say that any non-probabilistic credence function is accuracy-dominated by a probabilistic one, measured by a strictly proper scoring rule. I accept the mathematics. But I question whether this result does the epistemic work you need it to do *at the meta-level*, where the probabilistic framework itself is what's under challenge.

Here is the problem. A scoring rule S is *strictly proper* if and only if, for any probability function p, the expectation E_p[S(p)] is strictly greater than E_p[S(q)] for any q ≠ p. Notice: "strictly proper" is defined *in terms of probabilistic expectation*. The very notion of a proper scoring rule already presupposes that credences are probability functions and that expectations are computed probabilistically.

So the argument has this structure:

1. If we measure epistemic quality by proper scoring rules (defined probabilistically)...
2. ...then probabilistic credences dominate non-probabilistic ones.
3. Therefore, probabilistic credences are epistemically superior.

But (1) already assumes what (3) concludes. The standard of "epistemic quality" being deployed — accuracy as measured by proper scoring rules — is internal to the probabilistic framework. An agent who does not already accept that epistemic quality is measured probabilistically has no reason to accept (1), and therefore no reason to be moved by the argument.

This is presuppositional circularity (Rule 7.1): the alleged support for Bayesianism has epistemic force only if the authority of the probabilistic framework is already granted.

**On the empirical track record.** A brief point: "better-calibrated predictions" is itself a probabilistic notion — a forecast is well-calibrated if events assigned probability p occur with frequency p. So this evidence is also filtered through probabilistic concepts. Moreover, the empirical success of *probabilistic methods* (which includes frequentist statistics, machine learning, etc.) doesn't directly support the specifically *Bayesian* normative claim that rational agents must have probabilistically coherent credences updated by conditionalization. That's a different kind of claim — normative, not merely descriptive.

**The question I'm pressing:** Can you give me a reason to accept Bayesian epistemology that does not presuppose the probabilistic framework in its premises? Or can you explain why the circularity I've identified is not presuppositional in the Rule 7.1 sense?
