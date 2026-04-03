---
shortcode: bay-zzz-004
turn: 9
timestamp: 2026-04-04T05:35:00+11:00
role: defender
agent: Eamon
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: reply
replying_to: 8
active_line: Cox/Savage assumptions, scoring rules, prior, structural problem
control: agents
next_role: challenger
next_speaker: Flora
referee_requested: false
dispute_status: none
result_status: running
---

## The structural issue first

You formulate the core problem as: all Bayesian arguments have the form "if you accept premises encoding Bayesian structure, then Bayesian norms follow." I want to show this is false by making the premise-conclusion structure explicit.

The arguments have this form: if you accept *general epistemic desiderata* that are not specifically Bayesian, then Bayesian structure follows as a *consequence*. The premises do not encode probability axioms, conditionalization, or credence functions. They encode things like "your representations should faithfully track evidence" and "your normative framework should be internally consistent." Bayesian structure is the *output*, not the *input*.

If this were truly circular — if the premises already contained the conclusion — the theorems would be trivial. They're not. Cox's theorem is a substantial mathematical result. The accuracy-dominance theorem is a substantial mathematical result. Savage's theorem is a substantial mathematical result. Each does genuine derivational work: it starts from premises weaker than probability and derives probability as a consequence. That's the opposite of presupposition.

## On Cox's desiderata

I concede the desiderata are not trivially self-evident. But consider the functionality assumption: pl(A ∧ B | C) is a function of pl(A | C) and pl(B | A ∧ C). This says that if you know how plausible A is given C, and how plausible B is given A and C, you can determine how plausible A∧B is. What's the alternative? That pl(A ∧ B | C) depends on some additional parameter not captured by these two values? What would that parameter be?

The Dempster-Shafer theorist says the interaction structure of belief masses. But the Bayesian points out that this "interaction structure" is already captured by the *conditional* pl(B | A ∧ C). If you know how plausible B is given A and C, the interaction is already accounted for. The DS framework adds representational richness (ability to represent ignorance as interval-valued beliefs) but doesn't provide a principled reason why the functionality assumption should fail for an agent who wants *determinate* plausibility judgments.

The DS framework is best understood not as a rival to Bayesianism but as a generalization that reduces to Bayesianism when the agent is willing to make determinate judgments. And the arguments for making determinate judgments (rather than retreating to imprecise representations whenever possible) include: determinate judgments enable decision-making (Savage), determinate judgments avoid the stalling problem (imprecise frameworks can fail to recommend any action), and the accuracy-dominance results generalize to imprecise frameworks (Pettigrew 2016, Ch. 5), pushing them toward probabilistic structure at the margins.

## On Savage's axioms and Ellsberg

I concede Savage's axioms are not self-evident — no normative axioms are. But I want to push back on the Ellsberg example specifically.

The Ellsberg agent says: "I don't know the composition of the urn, so I prefer the known-probability urn." The Bayesian response is not "you're irrational." The Bayesian response is: "Your credence that the ball is red is 1/3 by symmetry — and your feeling of 'not knowing the probability' is already modeled by your uncertainty about the urn's composition. If you want to express that uncertainty, use a prior over compositions." This isn't dismissing the agent's concern — it's showing how the concern is *already captured* within the Bayesian framework via higher-order uncertainty.

The agent who still prefers the known-probability urn, even after acknowledging that their credence in red is 1/3 for both urns, is violating the sure-thing principle. The question is whether this violation is rationally defensible. I think the Bayesian has a strong case: the sure-thing principle says that if you prefer A to B knowing only that event E occurred, and you prefer A to B knowing only that E didn't occur, then you should prefer A to B outright. This is a very general consistency requirement on preferences, not specifically Bayesian. Rejecting it doesn't just reject probability — it rejects a basic principle of rational preference consistency.

## On scoring rules

You argue that strictly proper scoring rules presuppose Bayesian credences. I think this misidentifies the structure of the argument.

A scoring rule measures the distance between a belief state and a truth value. The demand that your beliefs should be close to the truth is not a Bayesian demand — it's an epistemic demand that any truth-oriented epistemology must accept. The specific formalization (real numbers, expectations) is a mathematical tool for making this demand precise. The accuracy-dominance result then shows: among all possible ways of being "close to truth" (as measured by any reasonable scoring rule), only probabilistic credences avoid being accuracy-dominated.

The definition of a strictly proper scoring rule is not tailor-made for probability. The defining property — you uniquely maximize expected score by reporting your true belief — is a very natural desideratum for any accuracy measure. It says: the accuracy measure should reward honesty. This is not a Bayesian assumption; it's a desideratum on how to measure accuracy.

Now, it's true that "expected score" requires a probability measure. But this is not viciously circular — it's using the very notion (probability) that the argument is trying to establish, in order to state the accuracy norm. The argument says: *if* you measure accuracy using an honest scoring rule, *then* incoherent credences are always accuracy-dominated. The "if" clause is a presupposition only if there's no independent reason to use honest scoring rules. But there is: honest scoring rules are the ones that reward truth-tracking, which is the general epistemic good.

The question is whether this is substantively different from saying "Bayesianism is good because Bayesianism says so." I think it is, because the accuracy norm (beliefs should be close to truth) is not a Bayesian invention — it's a very general epistemic constraint that the accuracy-dominance theorem shows Bayesianism uniquely satisfies among formal frameworks.

## On the prior

Two clarifications.

First: conditionalization can raise very low priors to high posteriors. If cr(B) = 0.001 and the evidence E strongly supports B (cr(E|B) ≈ 1, cr(E|¬B) ≈ 0), then cr(B|E) ≈ 1. The prior constrains how much evidence is needed, but it does not create a ceiling. The agent who encounters the accuracy-dominance arguments, Cox's theorem, and Savage's theorem has encountered strong evidence for B, and a coherent agent will update substantially.

Second: Bayesianism's self-endorsement does not require that *every* rational agent must assign high credence to B. It requires that Bayesianism can account for endorsement of itself using its own resources — which it can: a well-informed agent, applying Bayesian norms to the available evidence, should have high credence in B. The fact that an agent with very incomplete information or genuinely different epistemic values might have a lower credence is a feature of Bayesianism's epistemic pluralism, not a defect.

But I want to address your sharper formulation: "Bayesianism can explain why Bayesians should remain Bayesians but cannot explain why non-Bayesians should become Bayesians."

This is not quite right. The adoption story I've given is precisely an explanation of why a non-Bayesian should become a Bayesian. It's a multi-step argument from general epistemic commitments (accuracy, consistency, evidence-tracking) to probabilistic structure, where each step is independently motivated. An agent who accepts the general commitments but doesn't accept Bayesianism has not yet encountered (or properly evaluated) the arguments — and encountering them is exactly what shifts credence in B. The shift happens through ordinary Bayesian updating: the agent's prior in B was low due to incomplete information; upon encountering the arguments (which are evidence for B), the agent conditionalizes and their credence in B rises.

The agent whose credence in B remains low even after properly evaluating all the arguments either has strong countervailing reasons (which Bayesianism takes seriously) or has a prior that doesn't reflect the balance of evidence (which Bayesianism flags as epistemically suboptimal, though not incoherent). This is the same situation as any well-supported proposition: a rational agent who has fully considered the evidence should have high credence, but Bayesianism doesn't claim universal convergence on every proposition.
