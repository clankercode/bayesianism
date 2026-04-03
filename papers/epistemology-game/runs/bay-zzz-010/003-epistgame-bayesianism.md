---
shortcode: bay-zzz-010
turn: 3
timestamp: "2026-04-04T05:38:00+11:00"
role: defender
agent: Theron
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: bayesianism
type: reply
replying_to: 2
active_line: "Bayesianism's self-endorsement: two strands and the coherence-accuracy link"
control: agents
next_role: challenger
next_speaker: Ulyssa
referee_requested: false
dispute_status: none
result_status: running
---

Good question. Let me distinguish two things that often get conflated.

**First: what Bayesianism *is*, internally.** Bayesianism, as an internal normative framework, does not prescribe *which* credence function an agent should have prior to evidence — it imposes structural constraints (probability axioms) on whatever credences the agent has, and a dynamic constraint (conditionalization) on how they should evolve. The framework itself, as a set of norms, is not a proposition within the agent's credence space that gets assigned a number. It is the *metric* by which credences are assessed, not a credence-bearing item. So demanding that I assign a credence to Bayesianism and then show it updates properly is to mislocate the framework: Bayesianism is the architecture, not a belief housed within it.

**Second: why adopt this architecture?** This is the genuine question. The standard arguments are:

1. **Dutch book / representation theorems.** If your credences violate the probability axioms, there exists a set of bets you'd accept that guarantee loss. If you fail to conditionalize, there exists a set of bets you'd accept at time *t* and reject at time *t+1* that a cunning bettor could exploit. These establish that coherence and conditionalization are *pragmatically indispensable* for any agent who acts on her credences. (de Finetti 1937; Savage 1954.)

2. **Accuracy-dominance arguments.** Any incoherent credence function is accuracy-dominated by a coherent one: for every possible world, the coherent function is at least as close to the truth, and in some worlds strictly closer. This is a *purely epistemic* argument — it says nothing about betting behavior — and establishes that coherence is a necessary condition for having credences that are, in a well-defined sense, as accurate as they can be. (Joyce 1998; Pettigrew 2016.)

3. **Conditionalization as maximizing expected accuracy.** Greaves and Wallace (2006) show that among updating rules, conditionalization uniquely maximizes expected inaccuracy. This is a *pragmatic* argument in the epistemic sense: you cannot do better *in expectation* by any other rule if you accept the accuracy framework.

These arguments are not themselves credences conditionalized on evidence within the Bayesian framework. They are *external* normative arguments — mathematical theorems whose conclusions bear on what it is rational to do with one's credences. But importantly, they use Bayesianism's own concept of credence and evidence as their subject matter. They are not switching to a different epistemic standard; they are establishing that if you *have* credences at all, then the Bayesian norms are the ones that make those credences well-behaved.

I want to be explicit: these are not "meta-only rescue clauses." The same structure — coherence as a condition on rational credence — applies at every level. The arguments above show that any credence function that *fails* to be coherent is defective by Bayesian standards. The Bayesian framework's self-endorsement consists in the fact that it can state its own standard clearly and demonstrate that deviations from it are irrational *by the very notions of credence and rational updating that the framework itself deploys*.

So: Bayesianism endorses itself because the arguments for its norms are formulated in its own terms — credence, coherence, accuracy — and establish that any agent with graded beliefs who rejects those norms is, by the framework's own lights, epistemically irrational.
