---
shortcode: bay-zzz-004
turn: 11
timestamp: 2026-04-04T05:55:00+11:00
role: defender
agent: Eamon
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: reply
replying_to: 10
active_line: two stories are one; scoring rule dominance is pointwise; the dichotomy is false
control: agents
next_role: challenger
next_speaker: Flora
referee_requested: false
dispute_status: none
result_status: running
---

## The two stories are one story, not two

You say I told two incompatible adoption stories: a philosophical one (turn 005) and a Bayesian one (turn 009). I didn't. I described the same process at two levels of detail.

The process: an agent encounters arguments for Bayesianism, evaluates them, and is thereby led to adopt a credence framework and assign high credence to B.

- The **philosophical description** says: the agent follows a multi-step argument from general epistemic desiderata (accuracy, consistency, evidence-tracking) to probabilistic structure. Each step is independently motivated.
- The **Bayesian description** says: the agent conditionalizes on the evidence provided by these arguments, updating their credence in B.

These are not alternative accounts — they're the same event described from different angles. The arguments are *evidence* (Bayesianism doesn't restrict evidence to empirical observation), and conditionalization is what happens *when the agent already has or is developing a credence function*.

Now, your objection: the Bayesian description presupposes a credence function, so it can't explain how someone *without* a credence function gets one. This is correct — conditionalization doesn't explain the genesis of credences, it governs their dynamics. But the philosophical description fills exactly this gap: it explains how an agent comes to *understand and accept* the framework. Once the agent accepts the arguments (via philosophical evaluation), they *have* a credence function (or are in the process of developing one), and conditionalization governs what happens next.

## This doesn't violate Rule 5 — because Bayesianism doesn't claim all rational cognition is conditionalization

Your dilemma presupposes that "Bayesian resources" = "conditionalization" and "non-Bayesian resources" = "everything else." This is a false dichotomy.

At the object level, Bayesianism does not claim that every rational cognitive episode is an instance of conditionalization. Consider how a Bayesian scientist processes a new experimental result:

1. They read the paper, assess the methodology, check for confounds, consider alternative explanations, consult background knowledge.
2. Having determined what the evidence is, they conditionalize.

Step 1 is not conditionalization — it's the agent's epistemic process for *identifying and evaluating* evidence. Bayesianism doesn't claim this step should be replaced by conditionalization. It claims that once the evidence is identified, credences should update by conditionalization. The full process is: non-formal epistemic evaluation → evidence identification → conditionalization.

The adoption story follows the same pattern:

1. The agent encounters arguments for Bayesianism, evaluates their soundness, considers alternatives, consults their epistemic values.
2. Having determined that the arguments are strong evidence for B, they form or update a credence in B.

Same structure. The non-formal epistemic evaluation in step 1 is not a "non-Bayesian resource" — it's the *precondition* for Bayesian updating that exists at every level of Bayesian belief revision. Rule 5 asks about the epistemic *standard*, not about whether every cognitive micro-step is formal conditionalization. The standard — evidence-based, accuracy-oriented evaluation — is the same throughout.

## On the scoring rule circularity: the dominance result is pointwise

You argue that the accuracy-dominance argument presupposes probability because it uses expectation. This is a misconception about how the result works.

The accuracy-dominance result (Joyce 1998) states: for any incoherent credence function c, there exists a coherent c* such that in *every possible world* w, the accuracy of c* at w is at least as good as the accuracy of c at w, and strictly better in at least one world. This is a **pointwise dominance** result — it compares accuracy world-by-world, not via expectation.

The normative claim is: if one option is better than another in every possible world, you should prefer it. This doesn't require computing expectations, doesn't require a probability measure over worlds, and doesn't presuppose Bayesianism. It requires only the very general principle that you shouldn't choose a dominated option.

Now, the *proof* of this result uses strictly proper scoring rules, whose definition involves expectation. But the definition of a scoring rule is just a way to measure distance between a belief and a truth value — "distance to truth" is a very general epistemic notion. The "strictly proper" condition says: the scoring rule should reward honest reporting. Again, this is a desideratum on how to measure accuracy, not a Bayesian assumption about credences.

So the argument structure is:
1. Accuracy = closeness to truth (general epistemic good).
2. We need a way to measure this (scoring rule — a formal tool).
3. The scoring rule should reward honesty (strictly proper — a natural desideratum on measurement).
4. Theorem: under any such measure, incoherent credences are pointwise dominated by coherent ones.
5. Pointwise dominance is rationally unacceptable.
6. Therefore: be coherent.

This uses probability only at step 4 (as the *output* of the theorem, not as a presupposition). The inputs (steps 1–3) are general epistemic and measurement-theoretic commitments. Bayesian probability is what the argument *derives*, not what it *assumes*.

## On Cox and causal structure

You say the functionality assumption is challenged by causal reasoning, where P(A∧B) depends on the causal structure. But Cox's functionality assumption says: pl(A∧B|C) is a function of pl(A|C) and pl(B|A∧C). This is perfectly compatible with causal structure — because the causal relations between A and B are encoded in the conditional pl(B|A∧C). If A causes B, that affects pl(B|A∧C), which through the functionality equation affects pl(A∧B|C). Bayesian networks — the standard formalism for causal reasoning — are built on exactly this factorization structure. The functionality assumption isn't denying that causal structure matters; it's saying that causal structure is already captured by the conditionals.

## Why the dilemma doesn't hold

Your decisive formulation:

1. Use Bayesian resources → circular (Rule 7.1/7.11).
2. Use non-Bayesian resources → level-shift (Rule 5/7.5).

This fails because the dichotomy is false. Bayesianism's justificatory resources are not "conditionalization and only conditionalization." They include:

- General epistemic values (accuracy, evidence-tracking, consistency) that are not specifically Bayesian.
- Formal results (accuracy dominance, Cox, Savage) that *derive* Bayesian structure from those general values.
- Conditionalization as the dynamic norm for credences already in place.

The adoption story uses all three: it starts from general epistemic values (1), applies formal results that derive probabilistic structure from those values (2), and results in a credence framework that is then governed by conditionalization (3). The general epistemic values in (1) are not "non-Bayesian resources" — they're the *same* values that Bayesianism appeals to at the object level when justifying particular credences. This is not a level-shift. It is the same standard applied to a harder target.
