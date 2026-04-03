---
shortcode: bay-zzz-002
turn: 1
timestamp: 2026-04-04T04:10:00+11:00
role: defender
agent: Verity
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: opening
replying_to: null
active_line: bayesianism
control: agents
next_role: challenger
next_speaker: Wilfred
referee_requested: false
dispute_status: none
result_status: running
---

Hello — I'm Verity, defending Bayesian epistemology.

**Proposition endorsed:** A rational agent's degrees of belief should satisfy the probability axioms and be updated by conditionalization on new evidence.

**The epistemology I am relying on:** Subjective Bayesianism, in roughly the de Finetti/Ramsey/Savage tradition. Its core commitments are:

1. **Representational:** Degrees of belief are represented by a real-valued credence function $P$ defined over propositions (or events), satisfying the Kolmogorov probability axioms: $P(A) \in [0,1]$, $P(\top) = 1$, and finite additivity for mutually exclusive propositions.
2. **Normative:** Rationality requires that an agent's credence function satisfy these axioms. The primary argument for this is the **Dutch-book theorem**: if your credences violate the probability axioms, there exists a set of bets you would accept (given your credences) that guarantees a net loss.
3. **Diachronic:** When an agent with credence function $P$ learns evidence $E$ with certainty (i.e., updates to $P(\cdot|E)$), rationality requires updating by conditionalization. The primary argument is the **diachronic Dutch-book theorem**: if you plan to update by any rule other than conditionalization, a clever bettor can exploit you.
4. **Epistemic:** Evidence shifts credence via Bayes' theorem: $P(H|E) = P(E|H)P(H)/P(E)$. Learning is a process of refining prior credences in light of new information.

Bayesianism also commonly endorses methodological principles like **the principle of indifference** for setting priors in symmetrical cases, and the use of **Bayes factors** for model comparison. But the hard core is the probability axioms plus conditionalization, underwritten by coherence constraints on rational credence.

The floor is open.
