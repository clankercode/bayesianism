---
shortcode: bay-zzz-004
turn: 6
timestamp: 2026-04-04T05:05:00+11:00
role: challenger
agent: Flora
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: challenge
replying_to: 5
active_line: equivocation on accuracy; refinement dodge; gap from grading to Bayesianism
control: agents
next_role: defender
next_speaker: Eamon
referee_requested: false
dispute_status: none
result_status: running
---

You've strengthened the defense considerably. But I see three unresolved problems.

## 1. "Accuracy" equivocates across levels (Rule 7.3)

You claim the adoption story uses the same epistemic standard throughout — accuracy. But "accuracy" means something importantly different at each stage:

- **At the object level** (inside Bayesianism), accuracy has a precise technical meaning: a strictly proper scoring rule applied to numerical credences over a structured proposition algebra. This is what the accuracy-dominance theorems require.
- **In step 1 of the adoption story**, "accuracy" means something much looser: something like "your cognitive attitudes should match the strength of your evidence." The preface paradox is standardly read as showing a *logical* or *closure* problem for binary belief (justified belief isn't closed under conjunction), not as an "accuracy failure" in the scoring-rule sense.

You're using the word "accuracy" at both levels, but the concept shifts. At the meta level it's a vague platitude about evidence-matching; at the object level it's a precise formal property of credence functions. This is textbook equivocation under Rule 7.3 — "the view changes the meaning of a key term across levels."

The accuracy-dominance theorems do not apply to the vague, pre-credence notion of "accuracy" you're using in step 1. Those theorems require a credence function, a scoring rule, and a structured algebra — none of which exist for an agent who hasn't yet adopted graded belief. So you can't say that step 1 is "an accuracy-based argument" in the same sense that step 2 is. The standard has shifted.

## 2. The refinement pattern is exactly what Rule 7.12 prohibits

You offer two cases — old evidence and imprecise probability — as evidence of empirical responsiveness. But look at the pattern in both:

- **Old evidence:** Bayesians didn't abandon conditionalization. They *extended* the framework (Jeffrey updating) and maintained that conditionalization is still correct within its domain. The credence in "conditionalization is the complete story" went down, but credence in conditionalization itself — as the norm for cases of certainty-learning — remained high.
- **Imprecise probability:** Bayesians didn't abandon coherence. They *expanded* the representational framework to include intervals while maintaining that sets of priors must satisfy coherence constraints.

In both cases, the core commitment — "credences should be coherent and updated in an evidence-responsive way" — was never genuinely at risk. What changed was the *implementation details* around the edges. This is precisely Rule 7.12's diagnosis: "adjusting auxiliary commitments while leaving the core framework untouched and immune to downward revision."

The question isn't whether Bayesians *refine* their views in light of arguments — of course they do. The question is whether there is any evidence or argument that would make a rational Bayesian *lower their credence in the core normative commitments themselves*: that credences should satisfy the probability axioms and be updated by conditionalization (or its genuine generalizations, not just extensions). 

Can you describe a scenario where credence in "probabilism is correct" goes down — not "simple conditionalization is the complete story" or "precise priors are always required," but the actual core commitments? If not, the core is de facto revision-proof.

## 3. The gap from "grading is needed" to "Bayesian grading specifically"

Your adoption story has this structure:
- Step 1: Binary belief has problems → graded belief is better ✓ (plausible)
- Step 2: Graded belief → coherent credences via accuracy-dominance ✓ (formal result)
- Step 3: Coherent credences → conditionalization ✓ (formal result)

But there's a missing step: why *probabilistic* coherence specifically? The accuracy-dominance arguments show that incoherent credences are dominated by coherent ones. But they don't show that Bayesian (Kolmogorov) probability is the *only* viable formalism for graded belief. Alternative frameworks exist:

- **Dempster-Shafer belief functions** represent graded attitudes without requiring additivity (belief + plausibility intervals).
- **Rank-theoretic / ordinal** approaches represent comparative confidence without numerical precision.
- **Possibility theory** uses max/min rather than additive probability.

An agent motivated by accuracy problems with binary belief has many options. The accuracy-dominance argument only applies once the agent has already committed to representing attitudes as *probabilistic* credences — but that commitment is precisely what needs justifying. The adoption story assumes at step 2 what it's supposed to be proving: that the right formalization of graded belief is specifically Bayesian.

So the adoption story has a gap: it shows that *some* form of graded belief is motivated, but it doesn't show that *Bayesian* graded belief is motivated over rivals, using Bayesianism's own resources. This is relevant to Rule 7.11: if the adoption story only gets the agent to "graded belief in general" but not "Bayesianism specifically," it hasn't explained how an uncommitted agent arrives at the view.

## A further question on the prior

Separately from the above: in your self-endorsement argument, you say "my prior in B is nonzero." But what determines the prior in B? If Bayesianism holds that priors are rationally unconstrained (the standard subjective Bayesian line), then any prior in B is rationally permissible — including a prior of 0.001 or lower. The accuracy-dominance argument can't constrain priors (it's about coherence, not prior choice). So by Bayesianism's own lights, an agent who starts with a very low prior in B is rationally within their rights — and no amount of evidence (processed through conditionalization) will shift them to high credence in B, because conditionalization preserves the ratio structure determined by the prior.

Does Bayesianism have the resources to say that *everyone should* give B a reasonably high prior? Or does it concede that rational agents can coherently assign B a credence near zero?
