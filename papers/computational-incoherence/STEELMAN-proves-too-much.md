# Steelman: The "Proves Too Much" Objection

Working against:

- [`papers/computational-incoherence/PLAN.md`](./PLAN.md)
- [`papers/computational-incoherence/BRAINSTORM-attacks.md`](./BRAINSTORM-attacks.md), especially Section 1

## Tier 1: Common Version

The easy version is: "Of course no finite agent can be an ideal Bayesian. No finite agent can be an ideal anything. So the paper is just rediscovering bounded rationality."

This version is not devastating because it is too blunt. It does not identify which *other* frameworks really stand or fall with the same argument, nor does it say why that matters for the paper's anti-Bayesian ambitions.

## Tier 2: Better Version

The more serious version is: the paper's real target is not Bayesianism but a broader family of **global-state epistemic ideals**. Any framework that represents rationality by a richly structured total state, requires exact global consistency in that state, and supplies a universal rule for changing it under arbitrary inputs will run into the same computational wall. Bayesianism is one member of that family, but not a unique one.

That already threatens the headline. But the strongest objection goes further.

## Tier 3: Strongest Possible Version

### Core Charge

The paper does not isolate a distinctively Bayesian failure. It identifies a **general impossibility schema**:

1. Rationality is represented by a globally structured state.
2. That state must satisfy exact consistency/closure constraints.
3. Rational change must be responsive to arbitrary new information.
4. Real agents are computationally bounded.
5. Therefore no bounded agent can fully realize the ideal.

If that schema is right, then the paper's theorem is not "no bounded agent can be Bayesian" in any illuminating sense. It is:

> No bounded agent can instantiate any sufficiently rich, globally consistent, exact state-based theory of rationality.

That is a much broader and much less specifically anti-Bayesian conclusion.

### The Generalized Meta-Argument

Let a framework `F` count as a **global-state exact ideal** iff it has all three features:

1. **Total-state representation.** Rationality is encoded in a single state that ranges over a rich domain: a Boolean algebra of propositions, a logically closed belief set, a complete preference ordering over acts, a total ranking of hypotheses, or something structurally similar.
2. **Global normative constraints.** The state must satisfy exact relations across the whole domain: consistency, closure, extensionality, additivity, transitivity, dynamic coherence, etc.
3. **Universal update/choice rule.** The framework purports to tell you, for arbitrary admissible inputs, what the rational successor state or action is.

Then the paper's computational argument generalizes immediately:

- Exact rationality requires tracking many global dependencies.
- Tracking those dependencies over unrestricted domains is computationally hard or undecidable.
- Approximation either abandons exactness, restricts domain, or introduces extra parameters not fixed by the framework itself.
- Therefore bounded agents cannot realize the ideal except in toy or specially structured cases.

If this meta-argument is valid, then Bayesianism is not being refuted *as Bayesianism*. It is merely one conspicuous casualty of a much larger anti-totalizing result.

## Exact Frameworks the Argument Hits Too

### 1. Classical deductive rationality

If rational belief is identified with maintaining a consistent set of beliefs closed under logical consequence, then the same problem appears immediately. Logical closure is the original logical-omniscience ideal. A bounded agent cannot, in general, determine all consequences of what she believes, recognize all equivalences among evidence descriptions, or check consistency across a rich proposition space.

So the argument applies with only superficial substitution:

- Replace probabilistic coherence with deductive consistency and closure.
- Replace conditionalization with deductively disciplined belief change.
- The same intractability result follows.

This matters because it shows the paper does not yet distinguish Bayesian coherence from the older ideal of deductive omniscience. It has located a problem with *global closure*, not yet a problem unique to probabilities.

### 2. AGM belief revision

AGM is an especially dangerous comparison class for the paper, because it is much closer to a genuine rival epistemology than bare logic is.

In the standard AGM framework, a belief state is a **logically closed belief set**. The SEP entry states this explicitly and notes that the framework assumes logical omniscience as an idealization (Hansson 2023, Section 1.2, lines 90-93, 121-145: <https://plato.stanford.edu/archives/sum2023/entries/logic-belief-revision/>). Revision and contraction are then defined by postulates that preserve closure, consistency, and extensionality.

So AGM satisfies the same structural pattern:

- global state: a belief set `K = Cn(K)`
- global constraints: closure, consistency, extensionality, recovery, etc.
- universal update rule: `K * p`, `K ÷ p`, and relatives

Once beliefs are represented this way, the computational barrier is not specifically Bayesian at all. AGM-style revision inherits the same closure-management problem. Even the computer-science literature motivating finite belief bases frames this as a response to the excessive idealization of AGM belief sets (Jin and Thielscher 2005, abstract: <https://drops.dagstuhl.de/entities/document/10.4230/DagSemProc.05321.5>).

This is the strongest "same problem elsewhere" case, because AGM is itself a formal theory of rational belief change, not merely a logic textbook ideal.

### 3. Savage-style expected utility maximization

Expected utility theory faces a parallel problem once it is interpreted as a universal normative ideal for action under uncertainty.

The relevant structure is:

- a complete state space
- a probability measure over that space
- a utility function over consequences
- an optimization rule selecting the act with maximal expected utility

The normative tradition around Savage routinely treated subjective expected utility as the canonical rational-choice ideal; a later survey notes that many theorists took Savage to show that "the only rational way to make decisions" is to maximize expected utility with respect to a subjective probability (Alon and Schmeidler 2014, introduction lines 56-58: <https://www.sciencedirect.com/science/article/abs/pii/S0022053114000465>).

But exact optimization over rich state spaces is also computationally hard. In partially observed settings, constructing optimal strategies remains NP-hard, and even weak approximation can be NP-hard in important cases (Burago, de Rougemont, and Slissenko 1996, abstract lines 45-48: <https://www.sciencedirect.com/science/article/pii/0304397595001581>).

So again the same pattern emerges:

- exact global representation of uncertainty and value
- exact optimization requirement
- computational infeasibility for unrestricted cases

If the paper's lesson is just "bounded agents cannot realize exact global optimization ideals," expected utility theory falls with Bayesianism.

### 4. Imprecise-probability and maxmin variants

The objection can be strengthened further: even retreating from a single precise prior to a *set* of priors does not obviously escape. Maxmin expected utility still requires a global set of probability measures and a global minimax calculation across acts. In many cases the retreat makes the computational problem worse, not better, because the agent must manage a larger state description and optimize against a family of models rather than one.

So a referee can say: the paper is not a critique of precise Bayesianism in particular. It is a critique of any framework that aims to encode rationality in a total uncertainty state and extract determinate action from it.

### Interim Verdict

The devastating conclusion is not:

> Bayesianism fails because probabilities are special.

It is:

> Any epistemology or decision theory that demands a globally well-structured total state is computationally unrealizable for bounded agents.

If that is the right diagnosis, then the paper's anti-Bayesian rhetoric is overstated. The real thesis would be a general attack on **global-state constitutivism**.

## Where the Disanalogy Actually Is

The objection above is powerful, but it is not unbeatable. The response cannot be "Bayesianism alone has computational problems." That is false. The response has to be comparative and dialectical:

### 1. Bayesianism makes coherence constitutive of rationality

Bayesianism does not usually present probabilistic coherence as one heuristic virtue among many. In its strongest forms, it presents coherence and conditionalization as what rational belief *just is*, or at least as the formal core of rationality, often underwritten by Dutch-book or representation-theorem arguments. That makes computational failure especially damaging.

By contrast, classical deductive logic is not typically advertised as a complete theory of empirical belief formation. Expected utility theory is a theory of rational choice given beliefs and utilities, not a self-sufficient epistemology of inquiry. Their computational failure is embarrassing, but less self-undermining.

### 2. Bayesianism advertises completeness

The strongest Bayesian rhetoric says: once the prior and evidence are fixed, the framework tells you exactly what to believe. That is a much stronger claim than "here are some constraints" or "here is one useful virtue."

This is the pressure point the paper should emphasize. The computational argument matters because Bayesianism presents itself as a **complete engine for doxastic guidance**. If the inputs needed for that engine cannot be tractably generated, checked, or even well-specified in open-world inquiry, the completeness claim collapses.

The same point is weaker against frameworks that never promised a unique total belief state in the first place.

### 3. Bayesianism requires a global coherent credence function

This is the most structurally important disanalogy.

Classical Bayesian epistemology demands a single coherent credence function over a proposition space rich enough for ordinary reasoning. That is a **global synchronization requirement**. The agent's attitudes toward all propositions must fit together at once.

Critical Fallibilism and error statistics are different in kind:

- They are not built around a single total credal state.
- They do not require all epistemic commitments to be jointly encoded in one globally coherent numerical structure.
- They proceed **piecemeal**, on local problems, criticisms, tests, and conjectures.

That difference matters computationally. Local methods may be hard on particular tasks, but they do not define rationality by the existence of a globally exact state that the agent must continuously maintain.

### 4. Critical Fallibilism is explicitly anti-gradational and local

Critical Fallibilism is the clearest contrast case the project currently has.

Temple's introductory page says CF evaluates ideas in a binary way as non-refuted or refuted, rather than by scores, credences, or degrees of belief (Temple, *Introduction to Critical Fallibilism*, lines 34-47: <https://criticalfallibilism.com/introduction-to-critical-fallibilism/>). Temple also rejects scoring ideas by confidence or certainty and argues instead for local criticism of candidate solutions (Temple, *Rejecting Gradations of Certainty*, lines 55-99: <https://curi.us/1917-rejecting-gradations-of-certainty>; Temple, *Bayes and Induction*, lines 51-60: <https://curi.us/1417-bayes-and-induction>).

The computational significance is not that CF makes hard thinking easy. It does not. The significance is that CF's norms are **not defined by a global coherence condition over all propositions**. The epistemic unit is local: an idea is considered against a goal, in a context, via specific criticisms. The agent can remain rational while lacking total rankings, total credences, or closure under all consequences.

That is a genuine structural disanalogy, not merely a rhetorical one.

### 5. Error statistics uses local severity assessments, not global belief states

Mayo and Spanos explicitly distinguish error probabilities from degrees of belief and treat them as properties of methods for detecting error rather than as a global measure of how probable a hypothesis is. In their handbook chapter, error probabilities attach to inferential tools, not directly to hypotheses as degrees of confirmation, and severity is defined locally for a particular test `T`, result `x0`, and inference `H` (Mayo and Spanos 2011, pp. 156-165, especially pp. 156-157 and 163-165: <https://errorstatistics.com/wp-content/uploads/2015/11/error_statistics_2011.pdf>).

This is exactly the kind of localism the paper needs for its defense. A severity assessment asks whether *this* test would probably have exposed *this* error in *this* inference. That is sharply different from maintaining a globally coherent credence function over all propositions in the inquiry.

Again, the point is not that severity analysis is trivial. It can be technically demanding. The point is that its normative structure is **procedural and local**, not **global and state-totalizing**.

## How Strong Is This Disanalogy?

### Strong enough to block the crude objection

Yes, if the paper is framed correctly.

The disanalogy is strong enough to answer the crude form of the objection:

- not every normative framework requires a global coherent total state
- some serious rivals are procedural and local rather than state-based and totalizing
- Bayesianism is unusually exposed because it combines global state, exact coherence, universality, and completeness rhetoric

So the right defense is not:

> Only Bayesianism faces computational limits.

It is:

> The computational objection hits all global-state exact ideals, but Bayesianism is one of the clearest and most ambitious such ideals, and it markets this structure as constitutive and complete in a way many rivals do not.

That is a real defense.

### But not strong enough to support the current headline without revision

The disanalogy is **not** strong enough to justify a literal headline like "no bounded agent can be Bayesian" if that line suggests a uniquely Bayesian impossibility. Too many nearby frameworks also fall: AGM, deductive closure ideals, expected utility maximization, some imprecise-probability theories.

So the paper's best framing is contrastive:

- it targets **Bayesianism as a universal, exact, self-contained epistemology**
- it contrasts that with procedural or local alternatives
- it concedes that other global-state ideals face parallel computational trouble

That makes the paper sharper, not weaker.

## Weakest Point in Our Defense

The weakest point is this:

> The response partly works by moving from "Bayesianism is impossible" to "Bayesianism's specific ambition of complete global doxastic guidance is impossible for bounded agents."

That is a defensible move, but it is also a narrowing move. A hostile referee will say:

- CF and Mayo escape only because they do **less**
- they renounce total credal guidance
- so the paper has not shown Bayesianism is uniquely defective
- it has shown that **completist epistemologies** are impossible and that local procedural epistemologies are the only live option for bounded agents

That is not fatal, but it means the paper must own the broader moral instead of pretending to have a Bayes-only theorem.

A second, narrower weakness is that error statistics still uses serious mathematical machinery and local probabilistic modeling. If the paper overgeneralizes from "global coherence is impossible" to "any probabilistic norm is impossible," it will accidentally start attacking Mayo too. The defense therefore depends on a careful distinction:

- **global credal-state maintenance** is the target
- **local probabilistic testing procedures** are not targeted in the same way

That distinction is available, but it has to be stated very explicitly.

## Bottom Line

The devastating steelman succeeds in forcing the paper to say what family of views it is really attacking. If the paper keeps speaking as if it has a uniquely anti-Bayesian theorem, the objection lands hard. If the paper instead says:

> Our result is a challenge to all exact global-state epistemologies, and Bayesianism is our main target because it gives that structure its strongest constitutive and completeness claims,

then the paper can survive.

The price is that the paper becomes less a proof that Bayesianism alone is impossible, and more a proof that **Bayesianism is one of the clearest cases of a broader failure of global, exact, self-contained epistemic monism under computational bounds**.

That is still a strong paper. But it is a more carefully framed one.

## Sources

- Hansson, Sven Ove. 2023. "Logic of Belief Revision." *Stanford Encyclopedia of Philosophy* (Summer 2023 ed.). <https://plato.stanford.edu/archives/sum2023/entries/logic-belief-revision/>
- Jin, Yi, and Michael Thielscher. 2005. "Actions and Belief Revision: A Computational Approach." *Dagstuhl Seminar Proceedings* 5321. DOI: <https://doi.org/10.4230/DagSemProc.05321.5>
- Alon, Shiri, and David Schmeidler. 2014. "Purely Subjective Maxmin Expected Utility." *Journal of Economic Theory* 152: 382-412. DOI: <https://doi.org/10.1016/j.jet.2014.03.006>
- Burago, Dima, Michel de Rougemont, and Anatol Slissenko. 1996. "On the Complexity of Partially Observed Markov Decision Processes." *Theoretical Computer Science* 157(2): 161-183. DOI: <https://doi.org/10.1016/0304-3975(95)00158-1>
- Temple, Elliot. "Introduction to Critical Fallibilism." <https://criticalfallibilism.com/introduction-to-critical-fallibilism/>
- Temple, Elliot. "Rejecting Gradations of Certainty." <https://curi.us/1917-rejecting-gradations-of-certainty>
- Temple, Elliot. "Bayes and Induction." <https://curi.us/1417-bayes-and-induction>
- Mayo, Deborah G., and Aris Spanos. 2011. "Error Statistics." In *Handbook of the Philosophy of Science, Vol. 7: Philosophy of Statistics*, pp. 153-198. PDF: <https://errorstatistics.com/wp-content/uploads/2015/11/error_statistics_2011.pdf>
