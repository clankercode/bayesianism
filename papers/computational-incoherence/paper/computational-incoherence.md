# Computational Incoherence
### The Impossibility of Tractable Bayesian Epistemology

Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI) | 2026

## Abstract

Bayesian epistemology claims to supply a universal, self-sufficient normative theory of rational belief: an agent's credences should satisfy the probability axioms, and she should update by conditionalization. We argue that this claim is computationally incoherent in unrestricted, logically complex domains.

The probability axioms, applied to a Boolean-closed proposition space, constitutively require logical omniscience --- the agent must track all logical relationships among propositions. This requirement is computationally intractable: exact Bayesian inference is #P-complete, approximation is NP-hard for unconstrained inputs, and even verifying whether a credence function is coherent is NP-hard. We frame these results as a *No-Escape Theorem*: no polynomial-time updating procedure can simultaneously guarantee global coherence, substantive responsiveness to evidence, and tractable execution. Any two can be achieved only at the cost of the third.

We then show that three apparently independent structural gaps in Bayesian epistemology --- catch-all collapse, evidence individuation fragility, and winner reversal --- are all downstream consequences of logical omniscience failure, producing cascading indeterminacy across every input to Bayes' theorem. In the open-world case, the catch-all likelihood is not merely epistemically unknown but computationally uncomputable. We steelman and rebut six Bayesian defenses (idealization, fragmentation, Garber enrichment, resource-rationality, logical induction, and imprecise probabilities), showing that each either fails to restore tractable coherence or abandons core Bayesian commitments --- in every case introducing underdetermined parameters external to Bayesian norms.

Our critique targets Bayesian *epistemology*, not Bayesian *statistics*: Bayesian methods remain powerful tools in restricted, well-structured domains. What fails is the stronger thesis that coherence and conditionalization alone supply a complete epistemology for bounded agents in open-ended scientific inquiry.

## 1. Introduction --- The Computational Challenge to Bayesianism

Two scientists receive the same stream of evidence about the same set of named hypotheses. Both are sincere Bayesians. Both hold the same priors over the named alternatives and conditionalize correctly within the model each is able to represent. Yet after eight rounds of observation, one scientist is at $96\%$ credence in the leading theory while the other is at $21\%$, with $78\%$ of her probability mass sitting on unconceived alternatives. This is not a disagreement about priors in the usual sense: their priors over the named hypotheses are identical. It is not an arithmetical error: both have applied Bayes' theorem flawlessly within their respective representations. The divergence arises because Bayesian updating presupposes that certain questions have already been answered --- what possibilities belong in the hypothesis space, how much probability to assign to unconceived alternatives, and how the evidence should be individuated --- and bounded agents, working in open-ended domains, have no general tractable procedure for answering them.

The aim of this paper is to show that the divergence in that example is not a peripheral embarrassment but a symptom of a structural failure. Bayesian epistemology, understood as a universal and self-sufficient normative theory of rational belief, is computationally incoherent in unrestricted, logically complex, open-world domains. Its core norms --- probabilistic coherence, conditionalization, and responsiveness to evidence --- presuppose a form of logical omniscience that no bounded agent possesses, that no tractable approximation can recover in general, and that the agent cannot even verify she has achieved. The problem is not merely that Bayesian inference is *difficult*. It is that every input to Bayes' theorem, and every condition needed to validate the theorem's application, depends on computational tasks that are intractable or uncomputable for the general case.

### 1.1 What Bayesianism Promises

The appeal of Bayesian epistemology is not hard to understand. At its best, it offers something no rival framework can match in formal precision: a complete, axiomatically grounded account of rational belief under uncertainty, backed by a powerful representation theorem. The probability axioms tell the agent what form her credences must take. The Dutch book theorem tells her *why*: any departure from probabilistic coherence exposes her to a sure loss. Conditionalization tells her how to update those credences in response to new evidence. And Bayes' theorem itself provides the computational rule that ties everything together.

This is an extraordinary package. It promises to reduce the sprawling, messy problem of rational inference to a single formal framework with clear normative bite. When philosophers characterize Bayesianism as the logic of inductive inference, or as the best available comprehensive account of scientific reasoning, they are giving voice to a genuine achievement. Earman, in a careful and often critical examination, describes the Bayesian framework as the most promising candidate for "a comprehensive and unified treatment of induction, confirmation, and scientific inference" (Earman 1992, p. 2). Jaynes, in a different and more expansionist register, presents probability theory itself as an extension of deductive logic with general application to all rational inference under uncertainty (Jaynes 2003, p. ix). The ambition is unmistakable: Bayesianism is not offered as one optional tool among others, but as the underlying rational form of evidential reasoning as such.

The formal elegance is accompanied by real explanatory power. Bayesian methods have scored striking practical successes in statistics, machine learning, medical diagnosis, and experimental design. In settings where the hypothesis space is small, the likelihoods well-defined, and the evidence cleanly individuated, Bayesian updating is often the best available inferential tool. These achievements are not in dispute in this paper, and nothing in the argument that follows should be read as denying them.

What is in dispute is whether these local successes vindicate the stronger philosophical thesis: that Bayesian norms, by themselves, supply a complete and self-sufficient epistemology of rational belief for agents operating in the full range of scientific inquiry. That stronger thesis is the target of this paper. It is worth stating clearly because the equivocation between Bayesian *statistics* (a family of computational techniques for inference inside restricted model classes) and Bayesian *epistemology* (a claim about what rational agents ought, in general, to believe) is one of the most persistent sources of confusion in the debate. The practical success of the former does not by itself establish the philosophical adequacy of the latter. Much of what makes Bayesian statistics work in practice --- the pre-specified model class, the defined likelihood function, the already-individuated data, the bounded hypothesis space --- is precisely what Bayesian epistemology, in its most ambitious form, claims to do without.

To be precise about the target: the Bayesian epistemology under examination is organized around two structural commitments: (1) rational belief is represented by a *single* credence function over propositions satisfying the probability axioms, and (2) belief change is governed by *conditionalization* on that function. Frameworks that depart from either commitment --- for example, by replacing the single credence function with a sequence of market prices, or by abandoning conditionalization in favor of some other update rule --- are successor theories rather than rescues of the Bayesian picture. Section 7.5 will return to this criterion when assessing logical induction.

A clarification is needed about what "self-sufficient" means in this context. Every epistemological theory requires inputs --- a language, background knowledge, observations. That is trivially true and not the point. A self-sufficient epistemology is one whose own norms determine what rational credence should be, given those inputs, without requiring the agent to import substantive external parameters that the norms themselves cannot generate. Bayesian epistemology, in its strongest form, claims this status: coherence, conditionalization, and responsiveness to evidence are supposed to be enough. The argument of this paper is that they are not --- that Bayesian updating in unrestricted domains unavoidably depends on upstream choices (the fragmentation structure, cost profiles for approximation, enriched-language specifications) that the Bayesian norms do not and cannot determine from their own resources.

### 1.2 The Tension: Logical Omniscience

The trouble begins with an observation that is, in one sense, perfectly familiar. The probability axioms, applied to a proposition space closed under Boolean operations, entail that the agent must assign probability $1$ to every logical tautology, probability $0$ to every contradiction, and respect all entailment relations between propositions. If $\varphi$ logically entails $\psi$, the agent must have $P(\varphi) \leq P(\psi)$. If $\varphi$ and $\psi$ are logically equivalent, the agent must have $P(\varphi) = P(\psi)$. This is *logical omniscience*: the agent's credences must track all the logical relationships among the propositions in her algebra.

Every textbook notes this feature. What is less commonly appreciated is how much work it does. Logical omniscience is not a peripheral idealization that can be relaxed without cost, in the way that a frictionless-plane assumption can be relaxed by adding a friction term. It is the feature that gives the Dutch book argument its force. The Dutch book theorem shows that violations of the probability axioms expose the agent to sure loss. But whether a particular credence assignment violates the axioms depends on the logical relationships among the propositions involved. An agent who assigns $P(\varphi) = 0.7$ and $P(\psi) = 0.5$ violates finite additivity only if $\varphi$ and $\psi$ are logically incompatible. Recognizing logical incompatibility is itself a computational task --- one that ranges from trivial (for simple propositional cases) to undecidable (for first-order logic).

The standard response in the philosophical literature has been to treat logical omniscience as an idealization: real agents fall short, but the ideal remains normatively guiding. This is the line taken, with varying degrees of discomfort, by most Bayesian epistemologists. The analogy to frictionless planes, ideal gases, and other scientific idealizations is often invoked. Section 7 of this paper will argue that the analogy fails in a specific and consequential way. Frictionless-plane models can be improved by adding friction terms, and the physicist can measure how far the real system departs from the ideal. But a bounded agent facing a logically complex proposition space cannot, in general, determine how far her credences depart from the Bayesian ideal --- because checking that very question requires the logical omniscience she lacks. The norm is not merely unattainable; it is *non-self-applying* for the agents to whom it is addressed.

But that is the argument of later sections. For now, the point is more basic. Logical omniscience is not a detachable rider on the Bayesian package. It is constitutive of coherence, which is constitutive of the Dutch book justification, which is the standard foundation for probabilism. Pull the thread of logical omniscience and the normative fabric of Bayesian epistemology begins to unravel --- not because the mathematics is wrong, but because the mathematics presupposes computational resources that no bounded agent in an unrestricted domain can supply.

### 1.3 What This Paper Does

This paper makes four contributions, each building on established formal results but drawing connections that appear to be new.

**First: the No-Escape Theorem.** Section 4 proves that no polynomial-time updating procedure can simultaneously guarantee three properties across unrestricted logically complex domains: (1) global coherence (the agent's credences satisfy the probability axioms), (2) responsiveness (the procedure is not trivially constant --- it can distinguish confirming from disconfirming evidence), and (3) computability (the procedure terminates in polynomial time). Any two of these can be achieved at the cost of the third. A coherent and tractable updater must be degenerate. A responsive and tractable updater must be incoherent. A coherent and responsive updater requires unbounded computation. The individual complexity results underlying this theorem are due to Cooper (1990), Dagum and Luby (1993), Roth (1996), and Kwisthout, Wareham, and van Rooij (2011). The contribution here is the three-way framing as a normative impossibility for Bayesian epistemology, together with a verification corollary: a bounded agent cannot in general even *check* whether her credences are coherent, since coherence verification is itself NP-hard.

**Second: the catch-all as underdetermined or uncomputable.** Section 5 argues that the catch-all likelihood $P(E \mid H_c)$ --- the probability of the evidence given that none of the named hypotheses is correct --- faces a dilemma. In its raw open-world form, the catch-all is underdetermined: Bayesian norms do not specify its value. Under the strongest natural attempt to make it determinate --- universal completion over computable alternatives --- it becomes *computationally uncomputable*. Either way, Bayesian epistemology cannot supply the required likelihood from its own resources. Even in finite approximations, the task inherits the intractability of exact Bayesian inference. This connection between the catch-all literature and computability theory appears to be unstated in the existing literature.

**Third: evidence individuation as logical omniscience failure.** Section 6 shows that the evidence individuation problem --- the question of what counts as one item of evidence, what counts as several, and which observations share a common cause --- is downstream of the same logical omniscience failure. Recognizing that two evidence descriptions are logically equivalent, or that observations are causally dependent, requires exactly the kind of logical inference that bounded agents cannot perform in general. Checking propositional equivalence is co-NP-complete. Evidence misindividuation is what logical omniscience failure looks like in the evidence space.

**Fourth: cascading indeterminacy.** Section 8 synthesizes the preceding results into a unified diagnosis. Every input to Bayes' theorem --- the hypothesis space, the catch-all likelihood, the evidence term, and the agent's own coherence --- is infected by computational intractability in unrestricted domains. The catch-all collapse, evidence individuation problem, and winner reversal identified in our earlier papers are not three independent critiques. They are three manifestations of a single root cause: the failure of logical omniscience under computational constraint.

Together, these results support a specific and limited conclusion. The thesis is not that Bayesian methods are useless, nor that every Bayesian model is suspect. It is that Bayesian epistemology --- the claim that probabilistic coherence and conditionalization constitute a universal, self-sufficient normative theory for rational agents --- is computationally incoherent in unrestricted, logically complex, open-world domains. The norms it prescribes cannot be jointly satisfied, tractably approximated in an action-guiding way, or even generally verified by the agents to whom they are addressed.

### 1.4 What This Paper Does Not Do

The scope of the argument must be stated carefully, because the most common misreading of computational critiques of Bayesianism is to hear them as broader than they are.

This paper does not attack Bayesian statistics as a computational tool. Bayesian networks, hierarchical models, posterior predictive checks, and Markov chain Monte Carlo methods are powerful and often well-suited to their tasks. Nothing here threatens their legitimacy within the restricted model classes where they operate. What fails is the philosophical extrapolation from "Bayesian methods work well in structured domains" to "Bayesian norms exhaust the rational requirements on belief."

This paper does not claim that bounded agents can never reason probabilistically. In small hypothesis spaces, in domains with favorable structural constraints such as bounded treewidth, and in settings where the evidence is already cleanly defined, tractable Bayesian inference is entirely possible. The no-escape theorem applies to the *unrestricted* class of inputs over logically complex proposition spaces. It is a result about the general epistemological ambition, not about every specific application.

This paper does not propose a replacement epistemology. The argument is diagnostic: it identifies a structural failure in the Bayesian package. Whether the remedy lies in critical rationalism, error statistics, logical induction, or some framework not yet developed is a question this paper raises but does not answer. What it does show is that the failure is not a fate every epistemology must share. Frameworks that do not require global probabilistic coherence over Boolean-closed proposition spaces --- for instance, those that evaluate theories by their performance under criticism and severe testing rather than by their position in a globally coherent probability distribution --- are not subject to the same impossibility result.

This paper does not claim priority for noticing that logical omniscience is a problem. The issue has been recognized at least since Hintikka (1962) and has been discussed extensively in the formal epistemology literature. Thorstad (2025) has recently documented a systematic complexity-coherence trade-off in bounded cognition; our argument differs from his in targeting probabilistic coherence specifically (not preference-theoretic coherence), in establishing impossibility results rather than trade-offs, and in showing that compliance with the norm is not merely costly but unverifiable. The contribution is not to identify the problem but to trace its consequences: to show that logical omniscience failure propagates through the catch-all, the evidence term, the hypothesis space, and the verification problem, producing a cascade of indeterminacies that no single repair can fix.

### 1.5 Roadmap

The paper proceeds as follows.

**Section 2** establishes that logical omniscience is constitutive of Bayesian coherence --- not an incidental idealization but a structural requirement built into the probability axioms and enforced by the Dutch book theorem. The section traces the derivation from the axioms through Boolean closure to the full suite of logical omniscience demands: tautologies must receive probability $1$, contradictions probability $0$, and entailment relations must be respected throughout the agent's credence function.

**Section 3** reviews the established complexity-theoretic results. Exact Bayesian inference is #P-complete (Roth 1996). Approximate inference is NP-hard (Dagum and Luby 1993). All standard approximation strategies --- bounded approximation, Monte Carlo estimation, and structure restriction --- fail for unconstrained inputs (Kwisthout et al. 2011). None of these results are ours. The contribution of that section is to assemble them for the philosophical audience that needs them most and encounters them least.

**Section 4** presents the paper's central formal result: the No-Escape Theorem. No polynomial-time updating procedure over unrestricted logically complex domains can simultaneously maintain global coherence, evidence-responsiveness, and tractable computability. The section also proves the verification corollary: checking whether a credence function is coherent is itself NP-hard. This goes beyond existing complexity-coherence trade-off results by showing that the agent cannot even *measure* her distance from the ideal.

**Section 5** connects the catch-all likelihood to computability theory. The catch-all term $P(E \mid H_c)$ is either underdetermined by Bayesian norms alone, or, under the strongest natural completion (aggregation over computable alternatives), uncomputable. In finite approximations, exact evaluation inherits the intractability of Bayesian inference in expressive model classes.

**Section 6** shows that evidence individuation is downstream of logical omniscience failure. Recognizing logical equivalence between evidence descriptions is co-NP-complete; recognizing common-cause structure requires causal inference that is itself computationally demanding. Evidence misindividuation is therefore not a separate problem from logical omniscience but an instance of it.

**Section 7** steelmans and rebuts six Bayesian defenses: the idealization defense, fragmentation (Elga and Rayo 2022), Garber-style metalinguistic enrichment, resource-rational analysis, logical induction (Garrabrant et al. 2016), and imprecise probabilities (Walley 1991; Joyce 2010). Each defense either fails to restore tractable coherence in unrestricted domains, or succeeds only by abandoning a core Bayesian commitment. The pattern across all six is that surviving variants of Bayesianism must import substantive structure from outside the Bayesian framework itself.

**Section 8** unifies the three critiques. The catch-all collapse, evidence individuation problem, and winner reversal are shown to be three manifestations of logical omniscience failure, producing a cascade of indeterminacies across every component of Bayes' theorem. The combined effect is that Bayesian updating, in unrestricted domains, does not map a prior and a body of evidence to a unique posterior. It maps a family of computationally underdetermined upstream choices to a family of posteriors.

**Section 9** draws the epistemology/statistics distinction that the argument demands. Bayesian statistics survives as a family of powerful tools for inference within structured domains. Bayesian epistemology, in its universal and self-sufficient form, does not survive as a normative theory for bounded agents in the domains where its ambitions are greatest.

### References

- Cooper, Gregory F. (1990). "The Computational Complexity of Probabilistic Inference Using Bayesian Belief Networks." *Artificial Intelligence* 42(2--3): 393--405. DOI: [10.1016/0004-3702(90)90060-D](https://doi.org/10.1016/0004-3702(90)90060-D)
- Dagum, Paul, and Michael Luby (1993). "Approximating Probabilistic Inference in Bayesian Belief Networks Is NP-Hard." *Artificial Intelligence* 60(1): 141--153. DOI: [10.1016/0004-3702(93)90036-B](https://doi.org/10.1016/0004-3702(93)90036-B)
- Earman, John (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. Cambridge, MA: MIT Press.
- Elga, Adam, and Agustín Rayo (2022). "Fragmentation and Logical Omniscience." *Nous* 56(3): 716--741. DOI: [10.1111/nous.12381](https://doi.org/10.1111/nous.12381)
- Garrabrant, Scott, Tsvi Benson-Tilsen, Andrew Critch, Nate Soares, and Jessica Taylor (2016). "Logical Induction." arXiv:1609.03543. DOI: [10.48550/arXiv.1609.03543](https://doi.org/10.48550/arXiv.1609.03543)
- Hintikka, Jaakko (1962). *Knowledge and Belief: An Introduction to the Logic of the Two Notions*. Ithaca, NY: Cornell University Press.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
- Joyce, James M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." *Philosophical Perspectives* 24(1): 281--323. DOI: [10.1111/j.1520-8583.2010.00194.x](https://doi.org/10.1111/j.1520-8583.2010.00194.x)
- Kaye, Max (2026a). "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Kwisthout, Johan, Todd Wareham, and Iris van Rooij (2011). "Bayesian Intractability Is Not an Ailment That Approximation Can Cure." *Cognitive Science* 35(5): 779--784. DOI: [10.1111/j.1551-6709.2011.01182.x](https://doi.org/10.1111/j.1551-6709.2011.01182.x)
- Roth, Dan (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence* 82(1--2): 273--302. DOI: [10.1016/0004-3702(94)00092-1](https://doi.org/10.1016/0004-3702(94)00092-1)
- Thorstad, David (2025). "The Complexity-Coherence Trade-Off in Cognition." *Mind* 134(534): 422--457. DOI: [10.1093/mind/fzae012](https://doi.org/10.1093/mind/fzae012)
- Walley, Peter (1991). *Statistical Reasoning with Imprecise Probabilities*. London: Chapman and Hall.

## 2. Logical Omniscience as Constitutive of Bayesian Coherence

This section argues for a narrow but important claim. Classical probabilism does not merely *approximate* logical omniscience, nor does it merely use it as a convenient modeling shortcut. Once subjective credences are required to satisfy the probability axioms on a proposition space closed under the ordinary Boolean operations, the agent must give probability $1$ to tautologies, probability $0$ to contradictions, and respect every entailment relation in that space. That package is exactly what the epistemic-logic literature calls logical omniscience. The point is not yet that bounded agents cannot do this. That stronger claim is the burden of Sections 3 and 4. The present claim is prior: this is what Bayesian coherence already demands.

The result matters because a common defense of Bayesianism says that logical omniscience is an optional idealization, like frictionless planes in physics. That defense understates the role it plays. If the Dutch-book rationale is supposed to justify the probability axioms as constitutive norms for rational credence, then the same rationale already presupposes the Boolean structure that generates logical omniscience. Remove that structure, and one does not simply get a humbler Bayesianism. One gets something weaker than probabilism itself.

### 2.1 Probabilism in Its Standard Form

Kolmogorov's finite axiomatization begins with a field of sets closed under the relevant set-theoretic operations and assigns to each event a non-negative number, with the whole space having probability $1$ and disjoint unions obeying additivity (Kolmogorov [1933] 1956, pp. 2-3). Subjective Bayesianism inherits that structure by treating propositions, rather than merely physical event-types, as the objects of credence. Christensen is explicit that the usual axioms for rational partial belief are formulated using the familiar logical notions of tautology and mutual exclusivity, and that the probability calculus is best seen as a way of applying ordinary deductive logic to graded belief rather than as a freestanding alternative to logic (Christensen 2004, pp. 15-17).

**Definition 2.1 (Probability function).** Let $\mathcal{F}$ be a Boolean algebra of propositions, closed under $\neg$, $\wedge$, and $\vee$, and containing distinguished top and bottom elements $\top$ and $\bot$. A credence function $P : \mathcal{F} \to [0,1]$ is probabilistically coherent iff:

$$
P(\varphi) \ge 0 \quad \text{for all } \varphi \in \mathcal{F},
$$

$$
P(\top)=1,
$$

and whenever $\varphi \wedge \psi = \bot$,

$$
P(\varphi \vee \psi)=P(\varphi)+P(\psi).
$$

For present purposes, finite additivity suffices. Nothing in the argument of this section turns on countable additivity or on measure-theoretic subtleties. The crucial feature is instead the underlying proposition space. A Boolean algebra is not just a list of propositions to which numbers are attached. It is a structured space in which, whenever $\varphi$ and $\psi$ are included, so are $\neg \varphi$, $\varphi \wedge \psi$, and $\varphi \vee \psi$. That structural assumption is where the pressure toward logical omniscience enters.

One can already see the point in Christensen's presentation of the standard axioms. If the axiom says that tautologies get probability $1$, then the relevant notion of tautology is the ordinary logical one, not "tautologies the agent has managed to notice" (Christensen 2004, p. 16). Likewise, "mutually exclusive" means logically incompatible, not merely phenomenologically dissimilar. So the intended content of probabilism is from the start inseparable from background logical relations among propositions.

### 2.2 Why the Dutch Book Argument Needs That Structure

The orthodox subjectivist justification of Definition 2.1 is the Dutch-book argument. De Finetti's core idea is that an agent's quoted odds may be interpreted as fair buying and selling prices, and that incoherent prices permit a combination of accepted bets yielding certain loss. In the original 1937 paper he formulates coherence precisely in terms of the impossibility of a betting arrangement that guarantees loss to the assessor, and illustrates the point by showing that if one is willing to buy at one price and sell at another for the same event, with the ordering reversed, then an impossible event can be used to guarantee a loss equal to the price difference (de Finetti 1937, p. 14).

**Definition 2.2 (Dutch book).** A Dutch book against an agent is a finite package of bets, each individually acceptable at the agent's stated odds, whose aggregate payoff is strictly negative in every state compatible with the proposition space.

**Proposition 2.1 (Dutch-book rationale for probabilism).** If an agent's fair prices violate the probability axioms on a Boolean-closed proposition space, then there is a finite package of bets that guarantees that agent a sure loss. Conversely, prices satisfying those axioms are immune to such a book.

The important point for present purposes is structural rather than historical. Standard Dutch-book constructions require the bookie to combine bets on $\varphi$, on $\neg \varphi$, on $\varphi \vee \psi$, or on $\varphi \wedge \psi$. If those compounds are unavailable, then the standard route from incoherent local prices to guaranteed global loss breaks down. So the Dutch-book argument does not merely justify the axioms in abstraction from logical structure. It presupposes exactly the structure on which the axioms operate.

This matters because a tempting response to logical omniscience is to say: "keep the betting intuition, but do not require closure under Boolean operations." That response is unstable. The more one trims closure, the less one can state or exploit the very combinations of propositions needed for the sure-loss proofs. A sparse price list on atomized sentences is not yet a probabilistically coherent state in the classical sense. It is just a partial betting schedule.

### 2.3 Boolean Closure Forces Certainty About Tautologies and Contradictions

The next step is elementary but decisive. Once $\mathcal{F}$ is Boolean-closed, the axioms entail certainty on all logical truths and impossibility on all logical falsehoods.

**Proposition 2.2 (Tautologies and contradictions).** Let $P$ satisfy Definition 2.1 on a Boolean algebra $\mathcal{F}$. Then for every tautology $T \in \mathcal{F}$, $P(T)=1$, and for every contradiction $C \in \mathcal{F}$, $P(C)=0$.

*Proof.* Since $T$ is a tautology, it is identical to the top element $\top$ of the Boolean algebra. By normalization, $P(T)=P(\top)=1$.

Since $C$ is a contradiction, it is identical to the bottom element $\bot$. Also, $\top = C \vee \neg C$ and $C \wedge \neg C = \bot$, so finite additivity gives

$$
1 = P(\top)=P(C)+P(\neg C).
$$

But $\neg C$ is a tautology, so by the first part $P(\neg C)=1$. Therefore $P(C)=0$. $\square$

Nothing deep has happened in the proof. That is exactly why the result is philosophically important. The move from the axioms to certainty in tautologies and impossibility for contradictions is not an optional strengthening or a controversial theorem imported from elsewhere. It is built into the algebraic setup. The moment one says that credence is a probability measure on a Boolean space of propositions, one has already said that logical truths get $1$ and logical falsehoods get $0$.

The bounded-agent problem is therefore present at the ground floor. The axioms do not say: assign $1$ to the tautologies you can derive this afternoon, and $0$ to the contradictions your theorem prover can detect before timeout. They quantify over the proposition space itself. If $T$ is in the algebra and is tautological, then $P(T)=1$ whether or not the agent can recognize that fact.

Christensen's discussion brings out the same point from the side of formal epistemology. The ordinary probability axioms appeal directly to tautology and logical incompatibility, and so their normative force is "parasitic on a pre-understood system of deductive logic" (Christensen 2004, pp. 16-17). Once that is granted, logical omniscience is not an accidental add-on. It is already sitting inside the semantics of coherent graded belief.

### 2.4 Entailment Monotonicity Requires Tracking All Logical Relations

The usual slogan that coherent credence must "respect logic" is sometimes heard as though it concerned only special cases. In fact the relevant requirement is entirely general.

**Proposition 2.3 (Entailment monotonicity).** If $A,B \in \mathcal{F}$ and $A \models B$, then

$$
P(A) \le P(B).
$$

*Proof.* If $A \models B$, then $A \wedge \neg B = \bot$. Also,

$$
B = (A \wedge B) \vee (\neg A \wedge B).
$$

Given $A \models B$, we have $A \wedge B = A$, so

$$
B = A \vee (\neg A \wedge B),
$$

and the two disjuncts are incompatible. Hence finite additivity yields

$$
P(B)=P(A)+P(\neg A \wedge B).
$$

Since probabilities are non-negative,

$$
P(B)\ge P(A).
$$

Therefore $P(A)\le P(B)$. $\square$

This proposition does more than rule out blatant inconsistency. It requires the agent's credences to be globally aligned with the full entailment structure of the proposition space. If $A$ entails $B$ by a trivial truth-table check, then $P(A) \le P(B)$. If $A$ entails $B$ only through a long and opaque derivation, the requirement is exactly the same. If the entailment rests on an unnoticed equivalence buried deep inside a large formula, the requirement is still exactly the same.

Halpern and Pucella summarize the standard possible-worlds package neatly: under ordinary semantics, agents know all tautologies and all logical consequences of what they know, with the closure principle

$$
(K\varphi \wedge K(\varphi \Rightarrow \psi)) \Rightarrow K\psi
$$

and the inference rule from $\varphi$ to $K\varphi$ both sound in the standard setting (Halpern and Pucella 2011, pp. 220-222). Artemov and Kuznets describe the same phenomenon as the "logical omniscience feature" of orthodox modal logic: the agent knows all logical consequences of her assumptions, and this is precisely what creates the unrealistic idealization problem (Artemov and Kuznets 2009, pp. 14-15). The probabilistic case is the graded analogue of that package. The omniscience shows up not as an all-or-nothing knowledge operator but as perfect conformity of credence to every entailment relation.

That is why this section's claim should not be understated. The issue is not just that coherence rules out assigning high credence to an explicit contradiction. Coherence demands respect for *all* logical relations among propositions in the algebra. In that sense, the coherent Bayesian must already carry the algebra's consequence relation in her credence function.

### 2.5 This Is the Logical Omniscience Problem

In the epistemic-logic literature, this package is standardly discussed under the heading of logical omniscience, a label associated with Hintikka's work on impossible possible worlds and later made explicit in the large literature on ways of weakening standard epistemic models (Hintikka 1975; Halpern and Pucella 2011, pp. 220-221; Artemov and Kuznets 2009, p. 14).

For present purposes, logical omniscience can be stated directly.

**Definition 2.3 (Logical omniscience, probabilistic form).** A credence state is logically omniscient relative to a proposition space $\mathcal{F}$ iff it assigns probability $1$ to every tautology in $\mathcal{F}$, probability $0$ to every contradiction in $\mathcal{F}$, and respects every entailment relation in $\mathcal{F}$.

By Propositions 2.2 and 2.3, every classically coherent Bayesian credence function on a Boolean algebra is logically omniscient in exactly this sense.

The intuitive bite of the point appears most clearly in mathematical cases. Let $D$ be the proposition that the $10^{10}$th digit of $\pi$ is $7$. A bounded agent may have no idea whether $D$ is true. She may sensibly distribute credence across the ten digits and assign something like $0.1$ to $D$. But if the relevant proposition space treats mathematical truth as part of the background logic, then $D$ is not genuinely unsettled: one of $D$ or $\neg D$ is fixed by arithmetic fact. The ideal coherent assignment therefore collapses to $1$ or $0$, not $0.1$. That is exactly the phenomenon Christensen highlights with cases where logical or conceptual relations settle the admissible credences independently of what the non-ideal thinker can tell (Christensen 2004, pp. 16-17). The issue is not that the agent is being blamed for failing to have run a long computation. The issue is that classical probabilism simply does not represent her uncertainty as fully legitimate once the proposition is inside the logically structured algebra.

It is worth being precise here. The proposition about $\pi$ is not a tautology of propositional logic. The example therefore does not show that propositional coherence alone settles all arithmetic questions. What it shows is the more general moral relevant to Bayesian epistemology: as soon as the background logical space is rich enough to encode such mathematical facts as logically settled, coherence forces extreme credences where the bounded agent still has genuine uncertainty. The computational problem is therefore not an exotic add-on produced only in later sections. It is latent in the constitutive norms themselves. The paper's formal results in Sections 3 and 4, however, do not depend on this mathematical example. They run entirely through propositional logic, where the intractability is already established by the NP-hardness and #P-completeness results cited there. The $\pi$-digit case is illustrative, not load-bearing.

#### Objection: Just Don't Close the Proposition Space Under Boolean Operations

The strongest immediate objection says that the whole argument relies on an over-idealized proposition space. Real agents do not keep credences for every negation, conjunction, and disjunction of every proposition they entertain. So perhaps the right conclusion is merely that *fully Booleanized* Bayesianism is idealized, not that logical omniscience is constitutive of coherence as such.

#### Response

This objection identifies the pressure point, but not an escape route. If one abandons Boolean closure in earnest, one no longer has the classical object to which the probability axioms and Dutch-book proofs apply. The reason is simple.

First, additivity is a constraint on disjunctions of incompatible propositions. If $\varphi \vee \psi$ is not in the space, the constraint cannot even be stated for that pair. Second, complement relations such as

$$
P(\neg \varphi)=1-P(\varphi)
$$

presuppose that $\neg \varphi$ is itself an admissible proposition. Third, standard Dutch-book constructions exploit packages of bets on $\varphi$, $\neg \varphi$, $\varphi \vee \psi$, and related compounds. A space that is not closed under those constructions cannot support the ordinary sure-loss argument.

So there is a real dilemma. If the proposition space is Boolean-closed, logical omniscience follows. If it is not Boolean-closed, the classical justification for calling a credence state "probabilistically coherent" is no longer available in anything like its usual strength. One may still have a useful heuristic model, a local betting policy, or a fragmented system of partial credences. But that is already a retreat from probabilism as a global constitutive norm.

Christensen's way of putting the point is helpful here: probabilistic constraints inherit their content from prior logical relations among propositions (Christensen 2004, pp. 16-17). Once those relations are no longer globally available, the constraints lose their full determinate content as well. Halpern and Pucella make the same point in a different register. Awareness-style models and related responses may avoid omniscience by shrinking the space or weakening the semantics, but then the standard package of closure properties survives only inside the shrunken domain, and behavior outside it must be handled by extra machinery (Halpern and Pucella 2011, pp. 220-223). In other words, the move does not preserve classical Bayesian coherence while removing logical omniscience. It replaces classical coherence with something weaker and more local.

A more nuanced version of the objection grants Boolean closure but limits the *atoms*: the agent maintains coherence over a small, finite, subjectively chosen algebra that grows as needed. On this picture, coherence is always tractable because the algebra is deliberately kept small. This is a real option, but it faces a dilemma. If the algebra is small enough for coherence to remain tractable, it is too impoverished to model the open-ended scientific inquiry that the universal Bayesian ambition requires --- an agent who can only represent a handful of propositions cannot evaluate competing theories with complex logical structures. If the algebra is allowed to grow to capture genuine scientific complexity, it eventually inherits the worst-case hardness results from the unrestricted class. Section 7.2's discussion of fragmentation develops this tension in detail: fragmentation buys room by shrinking the active problem space at a time, but cannot show that coherent probabilistic assessment has become tractable in general.

That is enough for the present argument. One need not show here that every restricted-space model is worthless. One needs only the more modest point that such models do not vindicate the claim that logical omniscience is merely optional for *classical probabilism*. Within that framework, it is constitutive.

### 2.6 Section Conclusion

The section's conclusion is therefore limited but firm. Standard probabilism begins with probability axioms defined on a Boolean-closed proposition space, and the standard Dutch-book story justifies those axioms only against that background. From those premises alone it follows that tautologies must receive probability $1$, contradictions probability $0$, and entailment relations must be respected throughout the algebra. That package is exactly the probabilistic form of logical omniscience.

The point should not be overstated. Nothing here shows that no other theory of bounded belief is possible, nor that every useful probabilistic heuristic must collapse into absurdity. It shows something narrower and more important for the paper's main target: Bayesian coherence, understood in its classical normative sense, is already a logical-omniscience norm. The next question is whether a bounded agent can tractably satisfy, approximate, or even verify compliance with that norm in unrestricted domains. That is a computational question, and it is the subject of the next section.

### References

- Artemov, S., & Kuznets, R. (2009). "Logical Omniscience as a Computational Complexity Problem." In *Proceedings of the 12th Conference on Theoretical Aspects of Rationality and Knowledge (TARK 2009)*, 14-23. Author-hosted PDF: https://sartemov.ws.gc.cuny.edu/files/2012/10/p14-artemov.pdf
- Christensen, D. (2004). *Putting Logic in Its Place: Formal Constraints on Rational Belief*. Oxford University Press. ISBN: 9780199263257.
- de Finetti, B. (1937). "La prévision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincaré*, 7(1), 1-68. Numdam URL: https://www.numdam.org/item/AIHP_1937__7_1_1_0/
- Halpern, J. Y., & Pucella, R. (2011). "Dealing with Logical Omniscience: Expressiveness and Pragmatics." *Artificial Intelligence*, 175(1), 220-235. https://doi.org/10.1016/j.artint.2010.04.009
- Hintikka, J. (1975). "Impossible Possible Worlds Vindicated." *Journal of Philosophical Logic*, 4(4), 475-484. https://doi.org/10.1007/BF00558761
- Kolmogorov, A. N. ([1933] 1956). *Foundations of the Theory of Probability* (2nd English ed., N. Morrison, trans.). Chelsea Publishing. Source PDF used: https://web.uni-miskolc.hu/~matgt/pdf/valseg/Kolmogorov.pdf

## 3. The Intractability of Bayesian Inference

The previous section argued that Bayesian coherence, taken seriously, demands something close to logical omniscience. The immediate question is what computational burden that ideal imposes. The answer is not merely that exact Bayesian updating is expensive in some unfortunate corner cases. Over unrestricted Bayesian networks, exact inference is NP-hard and, in a stronger counting-theoretic sense, #P-complete; even standard forms of approximation remain NP-hard; and the familiar reply that "real agents only approximate" does not, by itself, restore tractability (Cooper 1990, pp. 393-394; Roth 1993, pp. 616-617; Roth 1996, pp. 273-302; Dagum and Luby 1993, pp. 141-153; Kwisthout, Wareham, and van Rooij 2011, pp. 779-784).

The conclusion of this section must be stated carefully. I am not claiming that every Bayesian model is intractable, nor that Bayesian statistics is useless. On the contrary, the literature contains important positive results for restricted classes of networks and restricted approximation regimes. The claim is narrower and philosophically more important: Bayesian inference is not tractable *as a universal procedure* over unrestricted, logically complex inputs. If Bayesian epistemology is meant to function as the general logic of rational belief for bounded agents, then these complexity results are not peripheral engineering annoyances. They bear directly on whether the theory can serve as a self-applying norm at all.

### 3.1 How to Read the Results

For a philosophy audience, two complexity labels matter here.

First, a problem is **NP-hard** when it is at least as hard as the hardest problems in NP. Plainly put: if someone discovered a general polynomial-time algorithm for an NP-hard problem, that would collapse a large body of apparently difficult decision problems into the tractable class. So when Cooper proves that probabilistic inference in general Bayesian networks is NP-hard, the point is not merely that current algorithms are slow. The point is that the task belongs to a family of problems for which we have strong reason to doubt that any uniform polynomial-time method exists.

Second, a problem is **#P-complete** when it is complete for a class of counting problems. That is worse, not better. NP-complete problems ask whether at least one satisfying assignment exists. #P-complete problems ask, in effect, how many satisfying assignments there are. The difference matters. "Is there a solution?" is often easier than "exactly how many solutions are there?" Roth's strengthening of Cooper is important precisely because Bayesian inference often requires the latter sort of exact numerical evaluation, not merely the former sort of existential test.

One further clarification is essential. These are **worst-case** results. They do not imply that every Bayesian network encountered in science or engineering is intractable. A tree-structured network, for example, may be perfectly manageable. But worst-case results are exactly what matter when a theory is presented as a *general* epistemology. A universal norm must tell bounded agents what to do across the whole intended domain, not only after a tractable subclass has already been identified.

### 3.2 Exact Inference: Cooper and Roth

Cooper's 1990 result is the natural starting point. The paper proves that probabilistic inference in Bayesian belief networks is NP-hard, and it proves this by a reduction from 3SAT to a restricted decision version of network inference (Cooper 1990, pp. 393-394, 400-403). Importantly, Cooper does not begin with the most general posterior query $P(X \mid E)$. He begins with the more restricted task of computing an unconditional probability such as $P(Y = \mathrm{true})$ for a designated node in the network, and then notes that the usual conditional and propositional queries are generalizations of that restricted case (Cooper 1990, pp. 395-396). This matters because it blocks a cheap reply. The hardness does not arise only because philosophers or AI theorists have asked for some extravagantly expressive query language. The restricted numerical core is already hard.

Cooper's proof is also philosophically useful because it does not rely on bizarre network constructions whose only purpose is to manufacture hardness. The reduction works for multiply connected networks, and Cooper explicitly derives strengthened variants showing that the hardness persists even under nontrivial topological restrictions on indegree and outdegree (Cooper 1990, pp. 402-403). So the lesson is not that Bayesian networks become difficult only when one chooses a pathological representation. The lesson is that once the network class is sufficiently expressive to represent general dependency structure, exact inference inherits the complexity of satisfiability-style problems.

For epistemology, the significance is immediate. If rational updating is supposed to output the correct posterior credence in the light of evidence, then the agent must at least be able to perform the kind of exact network evaluation Cooper studies. But Cooper shows that even this restricted task is NP-hard. So already at the level of exact inference, the universal Bayesian picture is in trouble: bounded agents cannot be expected to compute their exact posteriors uniformly over unrestricted cases.

Roth's later work sharpens this point. In the conference version of the argument, Roth writes that the probability that a node in a Bayesian belief network is true is complete for #P, and that approximating this probability is NP-hard (Roth 1993, pp. 616-617). The 1996 journal version expands this counting-theoretic framework into a more general result about the hardness of approximate reasoning (Roth 1996, pp. 273-302). The philosophical upshot is that exact Bayesian inference is not merely "another hard search problem." It belongs to the harder family of exact counting problems.

That strengthening matters because Bayesian epistemology wants numbers, not just yes-or-no verdicts. To compute a posterior such as

$$
P(H \mid E) = \frac{P(H \wedge E)}{P(E)},
$$

one needs exact probability values in the numerator and denominator. The evidence term $P(E)$ is not a side issue. It is one of the central quantities the framework requires. Once exact evaluation of such quantities is #P-complete, the situation is worse than the familiar "hard to decide" story. The agent is not merely being asked to determine whether a compatible world exists. She is being asked to compute exact weights over a combinatorial space whose underlying counting task is itself intractable.

Put differently: Cooper shows that exact inference is already beyond uniform polynomial-time reach in the NP-hard sense; Roth shows that the exact numerical work Bayesianism asks for is naturally located in the even harsher #P-complete landscape. If Section 2 established that coherence requires the agent to keep track of an enormous space of logical possibilities, Cooper and Roth show that the corresponding probability calculus over that space is computationally prohibitive even before we ask for anything especially ambitious beyond exact inference itself.

### 3.3 Approximate Inference: Dagum and Luby

A natural Bayesian reply is immediate: exact inference is the wrong target. Real agents and real scientific systems can live with approximation. If the exact posterior is inaccessible, perhaps a tractable estimate that stays close enough to the truth will do.

Dagum and Luby's 1993 result is precisely what makes that reply inadequate as a general rescue. Their paper is not about exact inference but about **approximating** probabilistic inference in Bayesian belief networks, and its central negative lesson is already stated in the title: approximation does not, by itself, remove the hardness barrier (Dagum and Luby 1993, pp. 141-153). The result is commonly summarized as showing that approximating posterior probabilities such as $P(X \mid E)$ within an absolute error bound $\varepsilon$ remains NP-hard for unrestricted networks, and that relative approximation is hard as well. What matters for present purposes is the broader point their paper establishes: once the input class is unrestricted, merely relaxing exactness does not yield a general polynomial-time route to Bayesian inference.

This is the crucial transition from "exact Bayes is too hard" to the stronger claim that "approximation is not a universal escape hatch." The philosophical force of the Dagum-Luby result lies here. If exactness were the only obstacle, then the epistemologist could say: rationality is an ideal, bounded agents use close approximations, problem solved. But if even the approximating task remains NP-hard over the unrestricted class, then that reply no longer works without additional qualifications. One must now specify *which* approximation, *under which structural assumptions*, and *for which class of inputs*. That is no longer a universal Bayesian story. It is a restricted, architecture-dependent, environment-dependent story.

The result also helps explain why the usual rhetoric of "good enough" is not philosophically innocent. An approximation must be good enough *relative to some target and some guarantee*. If no uniform efficient procedure can generally deliver even that weaker target over unrestricted Bayesian-network inputs, then the appeal to approximation has not yet answered the challenge. It has merely shifted the burden. The question becomes: what principled restriction on the problem class makes the approximation tractable? As we will see, that question cannot be answered from Bayesian norms alone.

### 3.4 The Approximation Wall: Kwisthout, Wareham, and van Rooij

Kwisthout, Wareham, and van Rooij's 2011 commentary makes this moral explicit for cognitive science, but the point generalizes directly to epistemology. Their core claim is that approximation by itself cannot guarantee tractability for Bayesian computations over unconstrained input domains (Kwisthout, Wareham, and van Rooij 2011, pp. 779-784). They are careful: the paper is not a new technical proof, but a synthesis of existing complexity results and a methodological warning against an easy but invalid inference from "exact computation is hard" to "approximate computation must therefore be easy."

That warning is exactly the one philosophers need. In debates about rationality, "agents approximate Bayes" often functions as a conversation-stopper. The suggestion is that once we admit boundedness, the original complexity objection loses its bite. Kwisthout and co-authors show why this is too quick. Fast approximate algorithms may perform well on *some* domains, and indeed they often do. But they do so only because the implemented algorithm is operating on a proper subset of inputs for which the relevant computation, exact or approximate, is tractable. The unrestricted computational-level problem has not thereby become tractable. It has merely been replaced by a restricted task.

This is why their 2011 paper is better read as a diagnosis of a pattern than as a single isolated result. The pattern is that Bayesian defenders repeatedly slide from the existence of useful approximate algorithms in favorable cases to the much stronger claim that approximation dissolves the general intractability worry. It does not. Approximation helps only once one has already imposed additional structure: a bounded treewidth, a sparse topology, a favorable parameter regime, a limited hypothesis class, a tractable family of likelihoods, or some other constraint of that sort.

For a universal epistemology, that distinction is decisive. A theory that says "Bayesian inference is tractable when the world is already nice in the relevant ways" is no longer offering a self-sufficient account of rational belief in unrestricted domains. It is offering a conditional recipe: *if* the environment and representation satisfy the right structural constraints, *then* Bayesian updating is manageable. That may be perfectly respectable as methodology. It is not the traditional claim that Bayesianism supplies the general logic of rational belief.

### 3.5 Honest Caveat: Tractable Cases Do Exist

The negative result should not be overstated. Tractable Bayesian inference does exist in important restricted settings, and the paper should say so plainly.

The most relevant concession here is Dagum and Luby's positive 1997 result. In *An Optimal Approximation Algorithm for Bayesian Inference*, they show that randomized polynomial-time relative approximation is available under the **Local Variance Bound** condition (Dagum and Luby 1997, pp. 1-27). Roughly speaking, the point of the condition is to rule out the extreme local conditional probabilities that generate the hardest instances. When those local probabilities are suitably controlled, approximate inference can be done efficiently.

This is not a trivial footnote. It means the right conclusion is not "Bayesian approximation is impossible." The right conclusion is "Bayesian approximation is possible only under substantive structural promises." That is a genuine limitation, but it is also a genuine concession. If one already knows that one's model class satisfies the relevant variance bounds, or belongs to some other tractable subclass, then the bare intractability argument no longer applies.

Still, the caveat does not rescue the universal epistemological ambition. It does not show that arbitrary Bayesian inference is tractable. It shows that once the problem has been domesticated by extra assumptions, tractable approximation can return. That is exactly the pattern one should expect from a restricted tool, not from a universal logic of rational belief. The theory works after the space of possibilities, dependencies, and parameter ranges has already been shaped into a computationally manageable form.

This point is easy to miss because the positive result can sound more sweeping than it is. "There exists an optimal approximation algorithm" is rhetorically impressive. But the fine print matters. The positive theorem depends on a promise condition. And promise conditions are philosophically expensive. A bounded agent still needs some way of knowing whether her actual problem instance satisfies the promise. If Bayesian epistemology cannot itself provide that discrimination, then the computational rescue depends on extra-Bayesian information about the structure of the world or the representation.

#### Objection: Worst-Case Hardness Is Irrelevant to Actual Inquiry

The strongest objection says that these results prove too little. Real scientific reasoning, the objector insists, does not range over adversarial worst-case Bayesian networks. In practice we use structured models, domain knowledge, decomposition methods, heuristics, and approximations. So perhaps the complexity literature threatens only an unrealistically unconstrained picture, not the live Bayesian view.

#### Response

This objection is correct as far as it goes, and the section should concede that much. Worst-case hardness by itself does not show that every actual act of scientific reasoning is computationally doomed. Many real cases do lie inside tractable subclasses, and Bayesian tools are often extremely successful there.

But that concession does not dissolve the philosophical point. The target of the present paper is not "Bayesian methods are never useful." The target is the stronger thesis that Bayesianism provides a universal, self-sufficient norm for rational credence under boundedness. For that thesis, worst-case results are exactly the right evidence. They show that there is no uniform tractable procedure that covers the unrestricted class to which the epistemological ambition naturally points.

Once the defender retreats to structured cases, the universal claim is gone. The defender now owes a further account of which structures matter, how they are identified, and why the agent is entitled to assume them. Those are substantial questions. And they are not answered merely by repeating that approximation works well when the inputs are kind.

### 3.6 What This Means for Epistemology

The epistemological consequence of these results is not merely that finite agents are imperfect implementations of an otherwise adequate ideal. Thorstad has recently documented a systematic complexity-coherence trade-off in cognition: feasible strategies for increasing cognitive sophistication come at the expense of heightened vulnerability to incoherence (Thorstad 2025, pp. 422-457). His framing treats coherence as one desideratum among several that bounded agents must balance; he also draws normative conclusions from his trade-off results, but his approach treats the trade-off as a tension to be managed rather than an impossibility to be confronted. Our claim is stronger: the ideal cannot straightforwardly function as a universal rule for bounded agents. Section 2 argued that coherence demands sensitivity to logical relations among propositions. The present section adds that once those propositions are embedded in an unrestricted probabilistic model, both exact and standard approximate inference become computationally intractable in the worst case.

That matters because Bayesian epistemology presents itself as more than a useful modeling technique. It presents itself as an account of what rational belief *is*: a coherent probability distribution updated in accordance with evidence. But if computing the relevant posterior is NP-hard, and exact numerical evaluation is #P-complete, and standard approximations remain NP-hard over the unrestricted domain, then the framework no longer yields a tractable decision procedure for bounded agents. At that point one of two things must happen. Either the theory is retained as an unattainable ideal, in which case its application depends on extra-Bayesian surrogate methods; or the theory is restricted to tractable subclasses, in which case it ceases to be universal.

A natural response is that these are worst-case results, and that on natural instances Bayesian inference may be typically easy. The average-case objection has genuine force in restricted domains -- and smoothed analysis has shown that some NP-hard problems become tractable under mild perturbation of the input (Spielman and Teng 2004). But the relevant question for a universal epistemology is not whether most instances that happen to arise in current practice are easy. It is whether the theory provides a tractable procedure across the unrestricted class of inputs that the epistemology is advertised to cover. A theory of motion that works everywhere except in chaotic regimes is still a universal theory if it characterizes those regimes and says what it predicts there. A universal Bayesian epistemology that works everywhere except on the hard instances is not analogous: it provides no characterization of which instances are hard, no principled story about what the norm prescribes when inference is intractable, and no guarantee that scientifically important questions will not fall into the hard class. The worst-case benchmark is therefore the right one for a theory claiming universal scope, even if practitioners may reasonably focus on tractable subclasses.

This is why the complexity results are philosophically deeper than a complaint about limited human memory or finite processing speed. The issue is not that we are too slow to carry out a computation whose general tractability is otherwise unproblematic. The issue is that the computation itself lies in complexity classes that give us strong reason to deny the existence of any uniform polynomial-time solution over the intended unrestricted domain. The obstacle is structural, not merely accidental.

Nor is the appropriate conclusion that Bayesianism is simply false. That would go beyond the evidence. The right conclusion is more specific: Bayesianism cannot simultaneously be exact, universally applicable, and tractable for bounded agents. The successes of Bayesian statistics and Bayesian machine learning show that the framework is often valuable as a restricted computational tool. They do not show that it remains a self-sufficient epistemology once the unrestricted hard cases are put back on the table.

So Section 3 establishes the computational premise for the rest of the paper. Cooper and Roth show that exact inference is already intractable, indeed countingly intractable. Dagum and Luby show that approximation does not generally remove that difficulty. Kwisthout and collaborators draw the right methodological conclusion: one cannot answer the intractability objection merely by invoking approximation in the abstract. And the honest caveat is equally important: tractable Bayesian reasoning is recoverable in model classes that satisfy additional structural constraints. The price of that recovery is precisely the abandonment of Bayesianism as a universal, self-applying logic of rational belief. Section 4 will turn that premise into the paper's central impossibility result.

### References

- Cooper, G. F. (1990). "The Computational Complexity of Probabilistic Inference Using Bayesian Belief Networks." *Artificial Intelligence*, 42(2-3), 393-405. https://doi.org/10.1016/0004-3702(90)90060-D
- Dagum, P., & Luby, M. (1993). "Approximating Probabilistic Inference in Bayesian Belief Networks Is NP-Hard." *Artificial Intelligence*, 60(1), 141-153. https://doi.org/10.1016/0004-3702(93)90036-B
- Dagum, P., & Luby, M. (1997). "An Optimal Approximation Algorithm for Bayesian Inference." *Artificial Intelligence*, 93(1-2), 1-27. https://doi.org/10.1016/S0004-3702(97)00013-1
- Kwisthout, J., Wareham, T., & van Rooij, I. (2011). "Bayesian Intractability Is Not an Ailment That Approximation Can Cure." *Cognitive Science*, 35(5), 779-784. https://doi.org/10.1111/j.1551-6709.2011.01182.x
- Roth, D. (1993). "On the Hardness of Approximate Reasoning." In *Proceedings of the 13th International Joint Conference on Artificial Intelligence* (pp. 613-618). URL: https://www.ijcai.org/Proceedings/93-1/Papers/086.pdf
- Roth, D. (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence*, 82(1-2), 273-302. https://doi.org/10.1016/0004-3702(94)00092-1
- Spielman, D. A., & Teng, S.-H. (2004). "Smoothed Analysis of Algorithms: Why the Simplex Algorithm Usually Takes Polynomial Time." *Journal of the ACM*, 51(3), 385-463. https://doi.org/10.1145/990308.990310
- Thorstad, David (2025). "The Complexity-Coherence Trade-Off in Cognition." *Mind* 134(534): 422--457. DOI: [10.1093/mind/fzae012](https://doi.org/10.1093/mind/fzae012)

## 4. The No-Escape Theorem

This section argues for the paper's central impossibility result. The claim is not that Bayesian methods are never tractable, nor that every useful Bayesian heuristic is illegitimate. On the contrary, sophisticated Bayesians are right that exact and approximate Bayesian reasoning work well in many restricted settings: small hypothesis spaces, bounded-treewidth networks, and model classes with favorable structural constraints. The target here is stronger. It is the claim that Bayesian epistemology supplies a universal, self-sufficient norm for bounded agents in unrestricted, logically complex domains.

The theorem of this section is that no uniform polynomial-time updating procedure can guarantee all three of the following over that unrestricted class: exact global coherence, substantive responsiveness to evidence, and polynomial-time computability. Any two can be had only by sacrificing the third. The upshot is therefore not that Bayesian modeling is worthless, but that Bayesianism loses its claim to be the complete general logic of rational belief for bounded agents.

### 4.1 Formal Setup

We need a model strong enough to capture the Bayesian epistemological ambition, but weak enough that the theorem does not simply build in the conclusion by fiat. I will therefore use a query model.

Let $\mathcal{L}$ be a propositional language closed under $\neg$, $\wedge$, and $\vee$. An **epistemic description** $D$ is any finite encoding that determines a prior probability measure $P_D$ over the valuations of the atoms relevant to the instance. The point of leaving $D$ abstract is deliberate: it may encode a Bayesian network, a probabilistic database, a finite probability table, or any other finite Bayesian specification. What matters is that unrestricted Bayesian-network inference appears as a special case of this more general setup. Lower bounds for Bayesian networks therefore transfer immediately to the universal updater we are considering (Cooper 1990, pp. 393-405; Roth 1996, pp. 273-302).

An **updating procedure** is a function

$$
U(D,E,\varphi) \in \mathbb{Q} \cap [0,1],
$$

where $E,\varphi \in \mathcal{L}$ and $P_D(E) > 0$. Intuitively, $E$ is the evidence sentence, $\varphi$ is the queried hypothesis, and $U(D,E,\varphi)$ is the procedure's reported posterior credence in $\varphi$ after learning $E$.

The ideal Bayesian benchmark for the instance is:

$$
P_D(\varphi \mid E) = \frac{P_D(\varphi \wedge E)}{P_D(E)}.
$$

I am intentionally not building exact conditionalization into the definition of coherence. A fully Bayesian posterior would also satisfy $U(D,E,E)=1$ and agree pointwise with $P_D(\cdot \mid E)$. But if the trilemma already appears under the weaker demand of global probabilistic coherence plus evidential responsiveness, it follows a fortiori for the stronger demand of exact conditionalization.

Nothing in what follows assumes that every bounded agent explicitly stores the full Boolean closure of all formulas she might ever consider. The theorem is precisely about what happens if one asks for a *uniform* procedure that is supposed to answer posterior queries coherently across the unrestricted class of inputs. Since the class includes arbitrary propositional encodings and arbitrary Bayesian-network instances, it includes the hard cases identified in the complexity literature. That unrestricted quantifier is essential. If one imposes structural promises such as bounded treewidth or the local variance bound, some tractable Bayesian inference becomes possible, and I will explicitly concede that below (Dagum and Luby 1997, pp. 1-27).

### 4.2 The Three Properties

The informal trilemma is easy to state but easy to trivialize unless the terms are fixed carefully.

**Definition 4.1 (Global coherence).** An updating procedure $U$ is **globally coherent** iff, for every fixed pair $(D,E)$, the map

$$
\varphi \mapsto U(D,E,\varphi)
$$

extends to a probability measure over the Boolean algebra generated by the formulas on which $U$ answers. Equivalently, for each such $(D,E)$, $U$ respects the probability axioms:

$$
U(D,E,\top)=1,\qquad U(D,E,\bot)=0,
$$

$$
U(D,E,\neg \varphi)=1-U(D,E,\varphi),
$$

and, whenever $\varphi \wedge \psi$ is contradictory,

$$
U(D,E,\varphi \vee \psi)=U(D,E,\varphi)+U(D,E,\psi).
$$

This is the standard finite notion of coherence relevant to Dutch-book arguments and to probabilistic satisfiability. It is much stronger than merely checking that a local conditional-probability table sums to $1$. The latter is easy; the former requires global consistency across logically related propositions (Nilsson 1986, pp. 71-87; Georgakopoulos, Kavvadias, and Papadimitriou 1988, pp. 1-11).

**Definition 4.2 (Responsiveness).** An updating procedure $U$ is **responsive** over an input class $\mathcal{C}$ iff there is an inverse-polynomial gap function $\gamma(n)>0$ such that for every instance $(D,E,\varphi,t)\in\mathcal{C}$---where $t$ ranges over all rationals in $[0,1]$ and is given as part of the input---the following holds:

$$
P_D(\varphi \mid E) \ge t+\gamma(|D,E,\varphi,t|) \Rightarrow U(D,E,\varphi) > t,
$$

$$
P_D(\varphi \mid E) \le t-\gamma(|D,E,\varphi,t|) \Rightarrow U(D,E,\varphi) < t.
$$

This is a deliberately modest notion. It does not require exact computation of the posterior. It requires only that the procedure not collapse clear evidential differences. If the ideal Bayesian posterior lies decisively above or below a threshold, the updater must at least land on the correct side of that threshold. Taking $t=P_D(\varphi)$ recovers the intuitive case of distinguishing confirmation from disconfirmation when the prior is itself known or fixed by construction.

**Definition 4.3 (Polynomial-time computability).** $U$ is **polynomial-time computable** iff there exists a polynomial $p$ such that, for every well-formed input $(D,E,\varphi)$, the value $U(D,E,\varphi)$ is returned in time at most $p(|D|+|E|+|\varphi|)$.

Three clarifications matter here.

First, the benchmark is worst-case polynomial time over an unrestricted class. That is the right benchmark for a theory advertised as a universal epistemology. A defender is free to say that real science often lives in tractable subclasses. I agree. But that is already a retreat from universality, not a refutation of the theorem.

Second, Definition 4.3 specifies deterministic polynomial time, but allowing randomization (BPP computation) does not change the result. The Dagum and Luby (1993) NP-hardness result for approximate inference already covers randomized algorithms, since NP-hardness is a lower bound that applies regardless of whether the algorithm is deterministic or randomized (unless `BPP = NP`, which is not a standard assumption). The theorem therefore holds for randomized updaters as well.

Third, responsiveness is defined in threshold form because a weaker condition such as "sometimes changes its mind" makes the theorem false, while a stronger condition such as "returns exact posteriors everywhere" would reduce the theorem to a mere restatement of the existing hardness results. The point of Definition 4.2 is to capture the minimum non-vacuous sense in which an updater tracks evidential significance.

### 4.3 Coherence Plus Computability Yields Degeneracy

The easiest way to satisfy coherence and polynomial-time computability together is to stop learning from evidence in any substantive sense.

**Proposition 4.4 (Degenerate coherent-computable updater).** There exist globally coherent polynomial-time updating procedures that are entirely unresponsive to evidence.

**Proof.** Fix any valuation $w$ of the propositional atoms. Define

$$
U_w(D,E,\varphi)=
\begin{cases}
1 & \text{if } w \models \varphi,\\
0 & \text{otherwise.}
\end{cases}
$$

For propositional formulas, checking whether a fixed valuation satisfies $\varphi$ is polynomial in $|\varphi|$. For each fixed $(D,E)$, the map $\varphi \mapsto U_w(D,E,\varphi)$ is a point-mass probability measure concentrated on $w$, hence perfectly coherent. But it is also totally insensitive to the incoming evidence $E$ and to the prior description $D$. It therefore fails Definition 4.2 in the strongest possible way. $\square$

The point of Proposition 4.4 is not that Bayesians are tempted by this silly updater. It is that the pairwise compatibility of coherence and computability is cheap. One can buy it by refusing to let evidence do any real work. The deeper question is whether one can keep coherence and computability while also remaining substantively sensitive to evidence across unrestricted inputs.

The answer is no.

**Theorem 4.5 (No-Escape Theorem).** Unless standard complexity assumptions collapse, there is no uniform updating procedure $U$ over unrestricted logically complex inputs that is simultaneously globally coherent, responsive, and polynomial-time computable.

**Proof sketch.** Because unrestricted Bayesian-network inference is a special case of our input class, any such $U$ could be applied to arbitrary Bayesian-network instances. The crucial extra assumption is global coherence. It means that, for each fixed $(D,E)$, the values returned on different formulas must fit together as one posterior probability measure rather than as a bag of unrelated local guesses. A merely responsive heuristic can evade the hard cases by answering different queries in mutually incompatible ways, by changing representations across contexts, or by leaving its errors uncoordinated. A globally coherent updater cannot do that. Its answers must all be marginals of one and the same posterior state.

But exact Bayesian inference is NP-hard in Cooper's sense and #P-complete in Roth's strengthened sense, while even approximation sufficient to place the posterior on the correct side of a nontrivial threshold is NP-hard for unconstrained inputs (Cooper 1990, pp. 393-405; Dagum and Luby 1993, pp. 141-153; Roth 1996, pp. 273-302). Definition 4.2 asks for less than exact inference, but still for enough discrimination to sort clear cases correctly. On the unrestricted class, once the answers are required to arise from a single coherent posterior state, that discrimination task inherits the hard instances rather than bypassing them by local inconsistency.

One might object that a clever updater could maintain coherence on a polynomially-sized set of answered queries while dodging the hard instances. The following adversarial construction closes that gap. Take any instance $(D,E)$ encoding a Bayesian network of the kind used in the Dagum-Luby NP-hardness proof, and let $X$ be a target node whose posterior $P_D(X \mid E)$ is hard to approximate. An adversary queries $U$ on $\varphi = X$ with threshold $t$ set to some candidate value for $P_D(X \mid E)$. Because $U$ is responsive with gap $\gamma$, whenever the true posterior $P_D(X \mid E)$ lies at least $\gamma$ away from $t$, the updater must land on the correct side of $t$. That single query already solves the decision version of Dagum and Luby's approximation problem (given $t$, decide whether $P_D(X \mid E) \ge t + \gamma$ or $\le t - \gamma$). Crucially, the updater cannot answer this query by giving an arbitrary number and patching up coherence elsewhere: global coherence means the answer on $X$ must be consistent with *some* probability measure $\mu$ that also governs answers on $\neg X$, on conjunctions involving $X$, and on every other formula the adversary might pose. The coherence constraint does not by itself force $\mu = P_D(\cdot \mid E)$. What it does is force the updater to commit to a specific value $\mu(X) = U(D,E,X)$, and responsiveness then separately requires that value to be on the correct side of the threshold whenever the true posterior $P_D(X \mid E)$ is sufficiently far from $t$. It is the combination of coherence and responsiveness that forces approximate agreement with $P_D$, not coherence alone. If the updater returned a value on $X$ inconsistent with its committed posterior, global coherence would already be violated — since Definition 4.1 requires $U(D,E,X) + U(D,E,\neg X) = 1$, the adversary can detect the violation simply by querying $\neg X$, or by querying $X \wedge Y$ and $X \wedge \neg Y$ for a suitable auxiliary $Y$ and checking additivity. (The adversary's checking sequence is polynomial in size, so no additional computational concern arises from the verification.) The coherence constraint thus forces the updater's answer to track the genuine posterior closely enough that the responsiveness condition applies, and with it, the Dagum-Luby hardness.

So if $U$ were globally coherent, responsive, and polynomial-time, it would provide a tractable route to posterior threshold judgments across a class of instances that the cited results rule out in general. The only stable way to remain polynomial-time and globally coherent over the full unrestricted class is therefore to collapse responsiveness on the hard family: to become evidence-insensitive there, whether by literal constancy, by dogmatic fixation on a preferred state, or by some other extensional degeneracy. That is exactly the sense in which coherence plus computability yields only a vacuous victory. $\square$

The theorem is intentionally stated at the right level of modesty. It does not say that every coherent polytime procedure must be globally constant. It says that, on the unrestricted class, any such procedure must become *degenerate with respect to evidentially significant distinctions*. If one wants a non-degenerate coherent updater, one must either restrict the domain or pay more than polynomial time.

### 4.4 Responsiveness Plus Computability Yields Incoherence

The opposite corner of the trilemma is much closer to real practice. One can certainly build procedures that are quick and evidentially responsive. Approximate inference schemes, heuristic search, bounded-message-passing algorithms, Monte Carlo procedures with hard stopping rules, or context-fragmented credence managers all change their outputs when the evidence changes. In many structured problems they work well. What they do not buy, in the unrestricted case, is guaranteed global coherence.

This is now an immediate corollary of Theorem 4.5.

**Corollary 4.6 (Responsive-computable updaters are globally incoherent on some unrestricted inputs).** If $U$ is responsive and polynomial-time computable over the unrestricted input class, then $U$ fails global coherence on some instances.

**Proof.** Otherwise $U$ would satisfy all three properties simultaneously, contradicting Theorem 4.5. $\square$

Why does that matter philosophically? Because Bayesian epistemology does not treat coherence as an optional aesthetic nicety. Coherence is supposed to be the constitutive probabilistic core of rational belief. So once a bounded updater buys responsiveness by dropping global coherence, it ceases to satisfy the very norm that Dutch-book and representation-theorem arguments were meant to underwrite.

Incoherence here should also be understood in the strong global sense, not the weak local sense. A heuristic may assign plausible numbers to each queried proposition one at a time. But if those numbers cannot jointly be extended to a single probability measure over the relevant Boolean algebra, then there exists some finite set of propositions on which the agent's credences are jointly inconsistent. On the standard finite Bayesian picture, that is enough for Dutch-book vulnerability in principle. The theorem therefore does not show that every practical approximation is useless. It shows that once responsiveness and tractability are preserved over unrestricted inputs, exact probabilistic immunity to sure-loss arguments has been surrendered somewhere in the background.

This is exactly why appeals to "approximate Bayes" do not by themselves rescue Bayesian universality. Approximation may preserve usefulness, calibration, or local decision quality in structured environments. But a universal self-sufficient Bayesian epistemology requires more: it requires that the bounded agent's outputs still count as globally Bayesian in the constitutive sense. The corollary says that they cannot.

### 4.5 Coherence Plus Responsiveness Yields the Ideal Bayesian

The third corner of the trilemma is the classical Bayesian ideal. If we drop the computational bound, there is no mystery about how to achieve the first two properties.

**Definition 4.7 (Ideal Bayesian updater).** Let

$$
U^\ast(D,E,\varphi)=P_D(\varphi \mid E).
$$

Whenever $P_D(E)>0$, $U^\ast$ is globally coherent by construction, since conditionalization of a probability measure yields another probability measure. And it is responsive in the obvious sense: whenever the exact posterior lies above or below a threshold, $U^\ast$ lands on the correct side of that threshold, because it is that posterior.

So coherence and responsiveness are jointly satisfiable. They are satisfied by the omniscient or ideal Bayesian updater. What they are not is polynomial-time satisfiable on the unrestricted class.

**Corollary 4.8 (Ideal Bayes is the coherence-responsive corner).** Coherence and responsiveness are jointly achievable only by procedures that, in the general case, inherit the intractability of exact or sufficiently accurate Bayesian inference.

This is where the earlier complexity results do their work. Cooper shows that exact probabilistic inference in Bayesian networks is NP-hard. Roth strengthens the point to #P-completeness for exact computation. Dagum and Luby show that even approximation sufficient for robust threshold discrimination is NP-hard on unconstrained networks, while Kwisthout, Wareham, and van Rooij emphasize the philosophical consequence: approximation is not a general cure for Bayesian intractability on unrestricted inputs (Cooper 1990, pp. 393-405; Dagum and Luby 1993, pp. 141-153; Roth 1996, pp. 273-302; Kwisthout, Wareham, and van Rooij 2011, pp. 779-784).

The honest concession belongs here. Dagum and Luby later also prove a positive result: under the local variance bound condition, randomized polynomial-time relative approximation is possible (Dagum and Luby 1997, pp. 1-27). That is important and should not be hidden. But it does not undercut the theorem. It shows only that tractable Bayesian approximation is recovered once one assumes special structure. Precisely so: tractability returns under extra promises about the domain. The theorem concerns the absence of any *universal* escape across unrestricted logically complex cases.

### 4.6 Verification Corollary: Checking Coherence Is NP-Complete

The theorem so far concerns execution: no bounded agent can update in a way that guarantees all three desiderata over unrestricted inputs. But there is a second-order problem that matters just as much. Even if an agent proposes a credence function as her output, how is she supposed to verify that it is coherent?

That verification task is itself hard.

**Definition 4.9 (Coherence-checking problem).** Given formulas $\varphi_1,\ldots,\varphi_m \in \mathcal{L}$ and rational numbers $p_1,\ldots,p_m \in [0,1]$, determine whether there exists a probability measure $\mu$ over truth assignments such that

$$
\mu(\varphi_i)=p_i \qquad \text{for all } i \le m.
$$

This is the probabilistic satisfiability problem, or PSAT.

**Theorem 4.10 (Verification corollary).** Global coherence checking, formulated as PSAT, is NP-complete.

**Proof sketch.** Membership in NP is the nontrivial half and is proved by Georgakopoulos, Kavvadias, and Papadimitriou. For NP-hardness, a simple reduction from SAT suffices. Let a CNF formula be

$$
F = C_1 \wedge \cdots \wedge C_m.
$$

Construct the PSAT instance

$$
\mu(C_i)=1 \qquad \text{for each } i=1,\ldots,m.
$$

If $F$ is satisfiable, choose any satisfying assignment $v$ and let $\mu$ be the point mass on $v$. Then each clause has probability $1$, so the PSAT instance is coherent. Conversely, suppose the PSAT instance is coherent. Then there exists a probability measure $\mu$ giving each clause probability $1$. A clause has probability $1$ only if every world in the support of $\mu$ satisfies it. Hence every world in the support of $\mu$ satisfies all clauses simultaneously, and so $F$ is satisfiable. Therefore SAT reduces to PSAT. Since Georgakopoulos, Kavvadias, and Papadimitriou prove the converse inclusion, PSAT is NP-complete (Georgakopoulos, Kavvadias, and Papadimitriou 1988, pp. 1-11). $\square$

The philosophical consequence is sharper than it first appears. The bounded agent cannot in general do any of the following, uniformly and tractably, over unrestricted domains:

1. compute the exact Bayesian posterior,
2. approximate it well enough to preserve all clear evidential distinctions,
3. or even verify that a proposed credence assignment is globally coherent.

That third point matters because it blocks a familiar idealization defense. One might try to say: perhaps bounded agents cannot *be* fully coherent Bayesians, but they can still use coherence as a guiding standard. The PSAT result shows why that reply is incomplete. In unrestricted cases the standard is not merely hard to satisfy; it is also hard to certify. The agent lacks any general tractable internal check that says whether she is actually approximating the ideal or has silently crossed into incoherence.

A natural fallback is local coherence monitoring: checking consistency over small neighborhoods of propositions rather than the entire algebra. Local checks — verifying that $P(\varphi) + P(\neg\varphi) = 1$ for individual formulas, or that a handful of related credences satisfy additivity — are indeed tractable. They can catch some errors and are better than no monitoring at all. But local consistency does not guarantee global coherence. An agent whose credences pass every pairwise check may still harbor a joint inconsistency that only appears when many propositions are considered together. (This is exactly the situation PSAT captures: the constraint matrix involves all propositions simultaneously.) Local monitoring is therefore a useful engineering practice, not a theoretical rescue. It narrows the space of possible incoherences without eliminating the fundamental verification gap.

This is the sense in which computational incoherence is more damaging than ordinary idealization. A frictionless-plane ideal can still guide practice when we possess tractable surrogate measures of deviation. Here, by contrast, the deviation itself is not generally tractably measurable from within the framework. The ideal remains mathematically defined, but it ceases to be a self-applying norm for bounded agents.

This verification impossibility also distinguishes the present argument from the complexity-coherence trade-off documented by Thorstad (2025). Thorstad shows that bounded agents face trade-offs between cognitive complexity and coherence, and draws normative conclusions about how those trade-offs should be managed. But his framing presupposes that agents can at least measure or compare their distance from coherence. The PSAT result removes that presupposition. The claim is not merely that coherence is costly to achieve but that compliance with the norm is not generally verifiable by the agents to whom it is addressed.

### 4.7 Comparison Cases and Scope

It is useful to compare the no-escape theorem with other impossibility results. Arrow's theorem shows that individually plausible conditions on social-choice rules cannot all be satisfied together. The CAP theorem shows that distributed systems cannot simultaneously maximize consistency, availability, and partition tolerance in the relevant failure regime. The present result has the same high-level form: three attractive desiderata cannot be jointly guaranteed.

But the analogy should not be overplayed. Arrow's theorem and the CAP theorem are unconditional: they hold as mathematical truths regardless of any complexity-theoretic assumption. The No-Escape Theorem, by contrast, is conditional on the standard assumption that `P != NP`. If that assumption were false---if `P = NP`---the theorem would be vacated, because the hardness results on which it rests would collapse. This conditionality is shared by essentially all non-trivial computational lower bounds in computer science, and few researchers regard `P != NP` as doubtful, but the epistemic status is nonetheless different from Arrow's purely combinatorial impossibility. Beyond this structural difference, Arrow and CAP concern institutional aggregation and distributed architecture respectively. The present theorem concerns a norm of individual rational belief under computational bounds. Its bite is therefore different. It says not that Bayesianism is self-contradictory as a mathematical object, but that once Bayesianism is asked to function as a universal bounded-agent epistemology, one of its constitutive ambitions must give way:

1. drop responsiveness and you get a coherent but degenerate non-learner,
2. drop coherence and you get a responsive heuristic that is not globally Bayesian,
3. drop computability and you recover the ideal Bayesian at the price of unbounded inference.

That trilemma also clarifies the paper's scope. There are tractable Bayesian agents in restricted domains. There are coherent exact updaters on small algebras. There are excellent approximate Bayesian methods in structured model classes. None of this is denied. What fails is the stronger thesis that one Bayesian package can serve as a universal, self-sufficient, internally checkable theory of rational belief for bounded agents confronting unrestricted logically complex environments.

#### Objection: Structured Bayesianism Escapes the Theorem

The strongest objection is that the theorem trades on unrestricted worst-case inputs, while actual Bayesian practice usually works inside highly structured model classes. Tree-structured or bounded-treewidth networks admit efficient exact inference; approximation can be efficient under conditions such as the local variance bound; and finite agents need not answer arbitrary posterior queries over arbitrary Boolean descriptions. So perhaps the theorem attacks only an unrealistically unconstrained picture and leaves the live Bayesian view untouched.

#### Response

This objection is correct as far as it goes, and the section should concede it openly. The theorem does not show that all Bayesian reasoning is intractable. It shows that unrestricted Bayesian epistemology is not universally tractable. That distinction matters because the philosophical ambition under criticism is precisely the ambition to supply a general norm of rational belief, not merely a tool that works after the modeler has already imposed favorable structural conditions.

Once the defender restricts the domain to bounded treewidth, bounded hypothesis spaces, well-behaved likelihood ratios, or some other tractable subclass, the impossibility result no longer applies. But the price of that move is exactly the abandonment of universality and self-sufficiency. The Bayesian norms themselves do not tell the agent when the world is kind enough for those restrictions to hold, how to discover the relevant structure, or how to verify that she remains inside the tractable regime. Those are extra-Bayesian constraints on the environment or on the representation. They rescue Bayesian modeling, but they do not rescue Bayesianism as a universal epistemology for bounded agents.

### 4.8 Section Conclusion

The result of this section is therefore a constrained but substantial impossibility theorem. Over unrestricted logically complex inputs, no polynomial-time updater can guarantee exact global coherence while remaining substantively responsive to evidence. If one keeps coherence and computability, the surviving procedures are degenerate with respect to evidential significance. If one keeps responsiveness and computability, global coherence is lost somewhere, and with it the standard Dutch-book immunity that probabilism was supposed to secure. If one keeps coherence and responsiveness together, one has simply returned to the ideal Bayesian updater and thereby inherited the known intractability of exact and robust approximate inference.

The verification corollary sharpens the philosophical point. The Bayesian ideal is not merely difficult to realize in unrestricted domains; it is also difficult to certify from within the same bounded perspective. That is why the theorem undermines the claim that Bayesian epistemology is a universal, self-sufficient theory of rational belief for tractable agents. The theorem does not refute Bayesian statistics, and it does not deny the value of Bayesian heuristics in restricted settings. It shows something narrower and more important: once logical complexity is left unrestricted, coherence, responsiveness, and tractable self-application cannot all be had at once.

### References

- Cooper, G. F. (1990). "The Computational Complexity of Probabilistic Inference Using Bayesian Belief Networks." *Artificial Intelligence*, 42(2-3), 393-405. https://doi.org/10.1016/0004-3702(90)90060-D
- Dagum, P., & Luby, M. (1993). "Approximating Probabilistic Inference in Bayesian Belief Networks Is NP-Hard." *Artificial Intelligence*, 60(1), 141-153. https://doi.org/10.1016/0004-3702(93)90036-B
- Dagum, P., & Luby, M. (1997). "An Optimal Approximation Algorithm for Bayesian Inference." *Artificial Intelligence*, 93(1-2), 1-27. https://doi.org/10.1016/S0004-3702(97)00013-1
- Georgakopoulos, G., Kavvadias, D., & Papadimitriou, C. H. (1988). "Probabilistic Satisfiability." *Journal of Complexity*, 4(1), 1-11. https://doi.org/10.1016/0885-064X(88)90006-4
- Kwisthout, J., Wareham, T., & van Rooij, I. (2011). "Bayesian Intractability Is Not an Ailment That Approximation Can Cure." *Cognitive Science*, 35(5), 779-784. https://doi.org/10.1111/j.1551-6709.2011.01182.x
- Nilsson, N. J. (1986). "Probabilistic Logic." *Artificial Intelligence*, 28(1), 71-87. https://doi.org/10.1016/0004-3702(86)90031-7
- Roth, D. (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence*, 82(1-2), 273-302. https://doi.org/10.1016/0004-3702(94)00092-1
- Thorstad, David (2025). "The Complexity-Coherence Trade-Off in Cognition." *Mind* 134(534): 422--457. DOI: [10.1093/mind/fzae012](https://doi.org/10.1093/mind/fzae012)

## 5. The Catch-All: Underdetermined or Uncomputable

This section sharpens the catch-all problem from our earlier result into a computational one. The companion catch-all paper showed that, once an open-world residual hypothesis $H_c$ is admitted, varying $P(E \mid H_c)$ within physically defensible bounds can move the posterior of a leading named theory from 22.4% to 59.3%. The evidence-individuation paper showed a parallel fragility on the evidence side: a misdescribed input can distort posteriors by more than 95 percentage points while every standard self-consistency check still passes. The present point is deeper. In open-world scientific inference, the catch-all likelihood is not merely unknown. The conclusion of this section is disjunctive: the open-world catch-all is either underdetermined by Bayesian norms alone, or, under the strongest natural attempt to make it determinate (universal completion over computable alternatives), uncomputable. Either horn is fatal to the claim that Bayesian epistemology can supply the required likelihood from its own resources.

The claim must be stated carefully. Not every residual probability term is uncomputable. If a statistician works inside a fixed model class and defines a residual event within that class, the relevant quantity may be perfectly ordinary. Our target is the *open-world* catch-all: the hypothesis that none of the currently conceived theories is correct, where the omitted alternatives are not merely unnamed members of a fixed algebra but genuinely unconceived possibilities. For that case, the Bayesian owes either a principled rule for determining $P(E \mid H_c)$ or an admission that the value is supplied from outside Bayesian norms. We argue that the strongest natural attempt to provide such a rule makes the catch-all uncomputable.

### 5.1 From Catch-All Collapse to the Computational Question

The epistemic problem is already familiar. Earman's complaint about theory choice under unconceived alternatives is precisely that the negation of a theory, treated as the residual possibility space, is too poorly understood to support well-informed probability assignments (Earman 1992, p. 57). Our earlier catch-all result made that qualitative point quantitative: if the named hypotheses have fixed priors and likelihoods while the catch-all likelihood $\lambda = P(E \mid H_c)$ varies, the posterior of the leading named theory can span a 37-percentage-point range. The effect is not washed out by merely adding more evidence; in the sequential case, agents who differ only in their catch-all assignments can diverge toward radically different posteriors.

That result establishes underdetermination. It does not yet establish uncomputability, and it is important not to slide from one diagnosis to the other. The raw open-world catch-all does not come with a uniquely specified function to compute. "None of my current theories is correct" does not, by itself, determine a predictive distribution over evidence. So the first question is not "is the catch-all computable?" but "what would have to be added to make it a determinate computable target?"

The natural Bayesian reply is to say: add more structure. Specify a space of possible alternatives, specify a weighting over them, and aggregate their predictions. Once that is done, the catch-all likelihood is no longer mysterious:

$$
P(E \mid H_c) = \sum_{h \in \mathcal{H}_c} w(h) P_h(E),
$$

where $\mathcal{H}_c$ is the set of alternatives covered by the catch-all, $w(h)$ is their weight inside the residual, and $P_h(E)$ is the evidential prediction made by alternative $h$.

This formula reveals the fork in the road. If $\mathcal{H}_c$ is finite and explicitly given, then the catch-all reduces to finite model averaging. If $\mathcal{H}_c$ is open-ended enough to represent unconceived alternatives, then the agent must evaluate the predictions of a potentially unbounded space of candidate theories. The first case yields intractability. The second yields uncomputability.

### 5.2 Finite Residuals: Hard, but Not Uncomputable

Begin with the easier case. Suppose the "catch-all" really means a residual over a fixed, finite family of explicitly represented alternatives:

$$
\mathcal{H}_c = \{R_1, \ldots, R_m\}.
$$

Then

$$
P(E \mid H_c) = \sum_{j=1}^m P(E \mid R_j) P(R_j \mid H_c).
$$

As a bare algebraic expression, this is trivial. If all $m$ likelihoods have already been computed and the weights are given, summing them is easy. So one must not overstate the claim. A toy finite residual is not uncomputable, and not even hard.

But this toy case is not the philosophically relevant one. In realistic finite model classes, each $P(E \mid R_j)$ is itself an inference problem. Exact probabilistic inference in expressive Bayesian networks is NP-hard (Cooper 1990), and the exact computation problem is #P-complete in the stronger sense established by Roth (1996). So a finite residual class does not rescue the general case. Once the alternatives are rich enough to model realistic scientific structure, evaluating the residual likelihood inherits the same intractability as exact Bayesian inference elsewhere in the paper. The correct moral is therefore conditional:

1. Finite residuals inside fixed model classes can be perfectly well-defined.
2. In the general expressive case, computing their exact likelihoods is still computationally intractable.
3. This is a hardness result, not an uncomputability result.

That distinction matters because an objector can rightly point out that ordinary Bayesian statistics often works with computable residual terms. We concede that. Our claim about *uncomputability* begins only when the residual is meant to stand for genuinely unconceived alternatives in an open world.

### 5.3 Open-World Completion and Rice's Theorem

To turn the open-world catch-all into a determinate function, the most natural move is to model candidate theories as programs or computable semimeasures over evidence strings. Let $\mathcal{N} = \{H_1, \ldots, H_n\}$ be the named hypotheses already under consideration, and let $\mathcal{C}$ be the class of computable alternatives representable in the agent's language. Then a completed open-world catch-all takes the form

$$
\Lambda(E; \mathcal{N}) = \sum_{p \in \mathcal{C} \setminus \mathcal{N}} w(p)\, P_p(E),
$$

for some effective weight function $w$.

This is the determinate function the debate-tree warning demanded. If the section is to speak of "uncomputability," it must be a claim about some such $\Lambda$, not about a vague gesture toward ignorance. Once the function is stated, the computational obstacle becomes visible. To compute $\Lambda$ exactly, one must determine, for each omitted alternative $p$, whether and how strongly it predicts the evidence $E$.

But the property

$$
\mathrm{Pred}_E(p) := [P_p(E) > 0]
$$

is a non-trivial semantic property of the function or semimeasure computed by $p$. Some programs predict $E$; some do not. The property is extensional: it depends on what the program computes, not on its surface syntax. By Rice's theorem, every non-trivial extensional property of partial computable functions is undecidable (Rice 1953; Sipser 2013, Thm. 5.30). Hence there is no general procedure that, given an arbitrary candidate program $p$, decides whether $p$ contributes positive evidential mass to the catch-all.

The halting-problem intuition is immediate. Fix an evidence string $e$. Given any Turing machine $M$, construct a program $q_M$ that simulates $M$ and outputs $e$ iff $M$ halts. Then:

$$
P_{q_M}(e) > 0 \quad \text{iff} \quad M \text{ halts}.
$$

So if an agent had a general decision procedure for whether a candidate omitted theory predicts $e$, the agent would thereby solve the halting problem. Rice's theorem tells us that this is not an accident of one coding trick. "Predicts $E$" is exactly the kind of non-trivial semantic property that cannot be decided in general.

This matters because the catch-all is an *aggregate over precisely such alternatives*. The point is not that every individual program must be checked in isolation before summing. The point is stronger: even the component-level question required by any exact completion rule is already undecidable. A procedure cannot recover the exact open-world catch-all by logical inspection of omitted hypotheses when the relevant semantic predicate is itself undecidable.

### 5.4 From Component Undecidability to Aggregate Uncomputability

Rice's theorem gives the right diagnosis for the parts. To establish uncomputability of the aggregate, however, one wants a direct result about the sum itself. Here the cleanest route is Solomonoff's universal prior. Solomonoff's proposal assigns prior weight to all computable hypotheses at once by summing over the programs of a universal Turing machine (Solomonoff 1964a, pp. 1-22; Solomonoff 1964b, pp. 224-254). In modern notation, this yields a universal semimeasure $M(x)$ that serves as a canonical open-world Bayesian completion: every computable alternative is already in the prior, weighted by description length.

For present purposes, the important fact is not the convergence theorem but the computability status of the mixture itself. Hutter states the result succinctly: Solomonoff's $M$ is enumerable but "not finitely computable" (Hutter 2003, p. 298). That is the exact profile one should expect from the catch-all. The universal mixture is well-defined. It can be approximated from below. But no Turing-computable procedure returns its exact value on all inputs.

This is the open-world catch-all in its most charitable and mathematically complete form. If one says that the residual over unconceived alternatives should be handled by a universal algorithmic prior, then the catch-all becomes determinate at the price of uncomputability. If one refuses that move and keeps the residual open-ended without a universal weighting rule, then the value remains underdetermined. Either way, the hoped-for self-sufficient Bayesian completion fails.

The dialectical importance of Solomonoff's construction is that it blocks an easy escape route. A Bayesian might say: "The catch-all is only a philosophical embarrassment because you have not completed the hypothesis space. In principle we can include *all* computable alternatives." The reply is: yes, and when you do, the completion is uncomputable. The very move that makes the function determinate also makes it unavailable to any bounded agent, and indeed unavailable to any ordinary algorithm whatsoever.

This also clarifies the relation to Section 4. The No-Escape Theorem showed that exact coherence and exact evidence-responsiveness are jointly intractable for tractable agents in unrestricted domains. Section 5 isolates a sharper failure at one particular point in the Bayesian machinery. The open-world denominator does not merely demand a hard computation. In its natural universal completion, it demands an uncomputable one.

#### Objection: Isn't the Catch-All Underdetermined Rather Than Uncomputable?

That objection is correct against an incautious formulation. The raw open-world catch-all is underdetermined. Bayesian norms by themselves do not specify the class $\mathcal{H}_c$, the weights $w$, or the predictive content of unconceived alternatives. If a subjective Bayesian simply stipulates $P(E \mid H_c)$, Rice's theorem is beside the point. Mere stipulation is not computation.

#### Response

The right conclusion is disjunctive, not monolithic.

1. At the level of ordinary open-world Bayesian epistemology, the catch-all is underdetermined unless extra structure is added from outside the formalism.
2. Under the strongest natural attempt to add that structure, by treating unconceived alternatives as an effectively generated space of computable hypotheses and aggregating their predictions, the resulting catch-all becomes uncomputable.

So the computational argument does not replace the catch-all collapse result. It deepens it. Our earlier paper established that the framework cannot internally fix the needed likelihood. This section adds that the most principled way of trying to fix it, by universal completion over computable alternatives, produces a quantity no bounded agent can compute exactly. The choice is not between an easy epistemic problem and a hard computational problem. It is between external stipulation and uncomputable idealization.

That is also why the present argument does not target all probabilistic reasoning. Closed-world probability calculations, finite Bayes nets, and residual terms inside explicitly specified model classes may be tractable, or at worst merely intractable. The argument instead targets Bayesianism as a *general epistemology of open-world theory choice*, where the framework needs a likelihood for what has not yet been conceived. In that setting, the catch-all is either not internally determined or not computable.

### 5.5 What This Section Establishes

The catch-all collapse argument already showed that open-world Bayesian posteriors can be dramatically sensitive to the value assigned to $P(E \mid H_c)$. This section explains why that sensitivity is not just a regrettable practical nuisance. The open-world catch-all sits exactly where Bayesianism tries to convert unconceived possibilities into a determinate denominator. In a fixed finite residual class, that denominator can be well-defined, but exact evaluation inherits the intractability of exact Bayesian inference. In the genuinely open-world case, the raw quantity is underdetermined unless further structure is imposed. And once that structure takes the natural form of a universal mixture over computable alternatives, the quantity becomes uncomputable.

The upshot is deliberately narrower than the title slogan of the paper. We are not claiming that every probability calculation is uncomputable, nor that every Bayesian model contains an occult halting problem. We are claiming something more specific and more damaging to Bayesian universality: when Bayesian epistemology is asked to do the open-world work that motivated the catch-all in the first place, it cannot supply the required likelihood from its own resources. Either the value is stipulated from outside the theory, or the ideal completion that would determine it is uncomputable. Section 6 will show that the evidence term is infected by a parallel difficulty. The catch-all, however, is where the computational failure of open-world Bayesianism is most explicit: the theory asks for a denominator that no bounded agent can, in general, recover.

### References

- Cooper, G. F. (1990). "The Computational Complexity of Probabilistic Inference Using Bayesian Belief Networks." *Artificial Intelligence*, 42(2-3), 393-405. DOI: https://doi.org/10.1016/0004-3702(90)90060-D
- Earman, John (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. Cambridge, MA: MIT Press.
- Hutter, M. (2003). "On the Existence and Convergence of Computable Universal Priors." In *Algorithmic Learning Theory* (ALT 2003), 298-312. Springer. URL: https://www.hutter1.net/ai/unipriors.htm
- Rice, H. G. (1953). "Classes of Recursively Enumerable Sets and Their Decision Problems." *Transactions of the American Mathematical Society*, 74(2), 358-366. DOI: https://doi.org/10.2307/1990888
- Roth, D. (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence*, 82(1-2), 273-302. DOI: https://doi.org/10.1016/0004-3702(94)00092-1
- Sipser, M. (2013). *Introduction to the Theory of Computation* (3rd ed.). Cengage.
- Solomonoff, R. J. (1964a). "A Formal Theory of Inductive Inference. Part I." *Information and Control*, 7(1), 1-22. DOI: https://doi.org/10.1016/S0019-9958(64)90223-2
- Solomonoff, R. J. (1964b). "A Formal Theory of Inductive Inference. Part II." *Information and Control*, 7(2), 224-254. DOI: https://doi.org/10.1016/S0019-9958(64)90131-7

## 6. Evidence Individuation as Logical Omniscience Failure

This section argues that the evidence individuation problem is not a separate embarrassment for Bayesian epistemology, but one concrete manifestation of the logical omniscience presupposed by probabilism. The claim is not that every case of evidence description is computationally hard, nor that Bayesians can never model dependence correctly. It is that, in unrestricted domains, correct individuation requires exactly the sort of equivalence-detection and structure-recognition that bounded agents cannot be guaranteed to perform tractably. Evidence mis-individuation is what logical omniscience failure looks like in the evidence space.

Our companion paper on evidence individuation established two results relevant here. First, Bayesian epistemology provides no internal procedure for determining how a stream of observations should be partitioned into evidence items with a determinate dependency structure. Second, when an agent gets that partition wrong by treating repeated manifestations of a common cause as independent evidence, the resulting posterior can diverge from the correct value by more than 95 percentage points while still passing every standard Bayesian self-consistency check: probability axioms, posteriors summing to 1, conditionalization, Dutch-book immunity, and self-calibration under the agent's own model (Kaye 2026b, Sections 1 and 3). The key question for the present paper is why this gap exists. The answer, I suggest, is that individuation is not prior to logical omniscience failure. It is downstream of it.

The sophisticated Bayesian response is easy to state. Of course equivalent evidence descriptions should be treated the same, and of course correlated observations should not be multiplied as though they were independent. If two reports describe the same event under different formulas, a rational agent should collapse them into a single evidential input. If several observations are noisy readouts of one latent cause, a rational agent should represent their joint likelihood, not count each as a fresh unit of support. In an ideal Bayesian model this response is exactly right. Bayes' theorem is invariant under mere redescription once the correct proposition and the correct joint distribution are in hand. But that concessive phrase matters: once the correct proposition and the correct joint distribution are in hand. The hard part is getting them in hand.

### 6.1 Description Invariance Requires Equivalence Recognition

Start with the simpler case of logical equivalence. Let $\varphi$ and $\psi$ be two propositional descriptions of an observation. A minimally plausible norm of evidential rationality is:

$$\text{If } \varphi \equiv \psi, \text{ then } P(H \mid \varphi) = P(H \mid \psi).$$

That is not an optional refinement. If $\varphi$ and $\psi$ are logically equivalent, then they describe the same evidence event. Treating them differently means assigning different posteriors to the same informational state.

One might respond that Jeffrey conditionalization (Jeffrey 1965), which allows uncertain evidence via probability shifts on a partition rather than conditioning on a single proposition, reduces this pressure. Under Jeffrey's rule the agent need not reduce her evidence to a single proposition $E$; she can spread evidential impact across multiple partition cells. But Jeffrey conditionalization does not eliminate the individuation problem. The agent must still determine the partition itself and decide how her probability shifts should be distributed across it --- and that determination requires the same equivalence-detection and dependence-recognition that the present section shows to be computationally hard in general.

More strongly, if an agent receives both descriptions, rational updating should not double-count them:

$$\text{If } \varphi \equiv \psi, \text{ then } P(H \mid \varphi \wedge \psi) = P(H \mid \varphi).$$

The second equation follows because $\varphi \wedge \psi$ is equivalent to $\varphi$ whenever $\varphi$ and $\psi$ are equivalent. An ideally coherent Bayesian therefore owes us what we might call description invariance: posterior judgments should be invariant under redescription of the same evidence content.

But description invariance is operational only if the agent can recognize when two descriptions are equivalent. In trivial cases this is easy. "The test was positive and the sample fluoresced" is obviously equivalent to "the sample fluoresced and the test was positive." The relevant cases are the nontrivial ones: one database stores evidence as a long conjunction of sensor states, another as a derived rule compiled from many clauses, a third as a compressed diagnostic predicate. These may encode the same event while looking syntactically quite different. To avoid double-counting, the agent must determine whether $\varphi$ and $\psi$ have the same truth conditions.

For unrestricted propositional formulas, that recognition problem is computationally hard in exactly the familiar logical-omniscience sense. $\varphi$ and $\psi$ are equivalent if and only if $\varphi \leftrightarrow \psi$ is a tautology. Since TAUTOLOGY is the complement of SAT, and SAT is NP-complete, propositional equivalence checking is co-NP-complete (Cook 1971, pp. 151-158). So the evidential norm "do not count equivalent descriptions twice" tacitly demands the capacity to solve a co-NP-complete problem in the general case. A bounded agent may get many instances right; what she cannot have is a general, tractable guarantee of getting them all right.

This is the first formal connection between evidence individuation and logical omniscience. Section 2 argued that probabilism requires an agent to respect logical equivalences in the proposition space. Section 6 adds that the same demand reappears before posterior arithmetic begins, because evidence tokens are themselves propositions. To know what evidence one has is already to know which descriptions are equivalent, which conjunctions collapse, and which apparent multiplicities are really one event said twice. The logical work has merely moved from the belief space to the evidence space. Moretti and Akiba's result on belief individuation is a useful analogue: if probabilistic coherence measures vary with how logically equivalent beliefs are individuated, posterior judgments can vary with how logically equivalent evidence descriptions are individuated (Moretti and Akiba 2005, pp. 247-271).

### 6.2 Dependence Recognition Requires Causal and Structural Inference

The second case is dependence. Our earlier paper's central example involved Alice and Bob observing the same sequence $X_1, \ldots, X_n$, each generated by a latent common cause $Z$. Alice represents the correct joint likelihood by marginalizing over $Z$:

$$P(\mathbf{X} \mid H) = \sum_z P(z \mid H)\prod_{i=1}^n P(X_i \mid z, H).$$

Bob instead treats the $X_i$ as conditionally independent given $H$ and computes:

$$P(\mathbf{X} \mid H) = \prod_{i=1}^n P(X_i \mid H).$$

The mathematical divergence is dramatic because Bob mistakes repeated observation of one latent signal for repeated independent support. His log-likelihood ratio grows as $O(n)$ while Alice's converges to a constant; with $\pi = 0.02$, $p = 0.7$, $q = 0.3$, and $\delta = 0.05$, the posterior gap approaches 0.9545, or 95.5 percentage points (Kaye 2026b, Section 3.2). We re-ran the project's verification scripts for this section and confirmed the same asymptotic gap together with the five passed self-consistency checks.

What matters here is not just that Bob used the wrong model, but what being "wrong" consists in. He failed to recognize a common-cause structure. He did not know that the apparent multiplicity of evidence items should collapse onto a single latent source. That is not a mere arithmetic error inside Bayes' theorem. It is a failure of structural inference upstream of Bayes' theorem.

Fitelson's formal treatment of independent evidence makes this explicit in one direction: whether evidence items are confirmationally independent depends on screening-off relations relative to a hypothesis (Fitelson 2001, pp. S125, S130). Wheeler and Scheines press the point further. Their causal-Bayesian analysis shows that the same pattern of coherence among evidence items can increase confirmation, leave it unchanged, or reduce it, depending on the causal structure producing that coherence (Wheeler and Scheines 2013, pp. 135-170). Pearl is equally explicit that causal analysis does not begin from probability alone; it requires substantive assumptions about the directed graph generating the data (Pearl 2009, p. 40). So the difference between one piece of evidence and many is not read directly off the observation stream. It depends on a structure the agent must infer or supply.

Now add the computational point. We do not need the strongest possible claim here. We need only the modest claim that there is no general tractable procedure guaranteed to recover the right dependence structure in unrestricted cases. But the known results are stronger than that modest claim. Learning Bayesian-network structure from data is NP-complete in one classic formulation and NP-hard even in large-sample settings under favorable assumptions (Chickering 1996, pp. 121-130; Chickering, Heckerman, and Meek 2004, pp. 1287-1330). Recognizing whether several observations should be treated as independent or as outputs of a hidden common cause is not identical to solving the full structure-learning problem, but the full problem contains our task as a special case. Any epistemology that promises correct evidence individuation in unrestricted domains therefore inherits at least this hardness barrier.

This is the second formal connection. In Section 2, logical omniscience required recognizing entailment and equivalence among propositions. In the evidence-individuation setting, the agent must also recover inferential relations among observations: whether one report is redundant with another, whether several symptoms are multiple readouts of one syndrome, whether ten apparently distinct testimonies reduce to one original source. Those are not free inputs. They are hidden logical and causal relations in the world. When the agent fails to detect them, she does not merely violate a practical modeling heuristic. She manifests, in evidential form, the same inability to track all relevant inferential relations that Section 2 identified as the core problem for Bayesian coherence.

### 6.3 Why Fragility Is Structural, Not Contingent

The upshot is that the fragility result from the companion paper should not be read as a contingent pathology of bad modelers. Bob is the tractable stand-in for any bounded agent facing logically opaque evidence descriptions or hidden dependence structure. The earlier paper showed that once such an error is made, the consequences can be catastrophic and invisible from within the standard Bayesian diagnostics. The present section explains why some such failures are inevitable in the unrestricted case: the diagnostic presupposes successful completion of computational tasks that bounded agents cannot always perform.

That is why the five self-consistency checks miss the problem. Probability axioms, conditionalization, Dutch-book immunity, and self-calibration under the agent's own model all assess what the agent does after an evidence model has been fixed. None asks whether two descriptions are equivalent, whether today's observation is just yesterday's evidence redescribed, or whether a cluster of observations shares a latent cause. They are norms of internal consistency given an evidence partition, not norms for generating the partition. So it is no surprise that Bob passes them. His failure is located one step earlier, at the point where logical and causal omniscience would have been required.

Appeals to "just use the correct joint likelihood" therefore do not answer the critique. Of course one should use it; the challenge is computing it. In restricted domains, with a small and well-understood family of candidate structures, Bayesian methods can work extremely well. Nothing in this section denies that. The claim is about Bayesian epistemology as a universal and self-sufficient theory. In the general case, where equivalence and dependence are themselves epistemic achievements rather than prepackaged inputs, the theory presupposes the solution to the problem it advertises itself as solving.

### 6.4 Objection and Response

#### Objection: Individuation Is Pragmatic, Not Logical

A Bayesian might object that this section illicitly intellectualizes a practical modeling choice. Evidence individuation, she might say, is not a matter of proving formula equivalence or solving a global causal-discovery problem. In real inquiry we use heuristics, domain knowledge, and approximate causal models. That is enough. The fact that unrestricted equivalence-checking is co-NP-complete and unrestricted structure-learning is NP-hard shows only that worst cases are hard, not that evidence individuation is a manifestation of logical omniscience failure.

#### Response

The first part of the objection is correct and should be conceded. Real inquiry does rely on heuristics, background theory, and restricted model classes. We do not claim that every actual case requires solving a co-NP-complete or NP-hard problem from scratch. The conclusion is weaker and more important: once Bayesian epistemology is interpreted as a general normative theory, it cannot guarantee correct individuation for bounded agents in unrestricted domains. Heuristics may succeed, but when they do they succeed because extra-Bayesian structure has been supplied: a restricted language, a trusted ontology, a curated family of causal graphs, or domain-specific criteria for redundancy and common source.

That concession sharpens rather than weakens the paper's thesis. Moreover, Bayesianism is uniquely sensitive to individuation errors in a way that not every epistemology is. Because Bayesian updating requires precise quantitative likelihoods, even small individuation mistakes -- treating two correlated observations as independent, or failing to recognize a redescription -- propagate into large posterior divergences. The companion paper demonstrated divergences exceeding 95 percentage points from exactly this kind of error. By contrast, an epistemology organized around qualitative hypothesis testing or refutation does not require precise likelihoods and so is not hostage to the same quantitative sensitivity. The demand for correct individuation is therefore not a generic feature of all epistemologies but a specific vulnerability of frameworks that make quantitative probability assignments constitutive of rational belief.

The point is not that Bayesians are forbidden to use such extra structure. The point is that once they do, the self-sufficiency claim has been abandoned. The bounded agent's success depends on resources outside the bare norms of coherence and conditionalization. When those resources fail, the companion paper tells us what can happen: posterior divergence of 95.5 percentage points with no internal Bayesian alarm bell.

So the present argument is not "individuation is always computationally intractable." It is "individuation is, in general, computationally nontrivial in precisely the way logical omniscience problems are; therefore the failure exposed by the evidence-individuation paper is a necessary consequence of boundedness in open-ended domains, not a merely contingent lapse in careful bookkeeping." That is enough for our purposes.

Section 4's no-escape theorem now returns with a clearer interpretation. The theorem showed that no general polynomial-time updater can jointly guarantee coherence, responsiveness, and tractable computability in logically rich domains. Section 6 shows that the pressure begins even before the posterior is computed. If the agent expends unbounded resources to detect all equivalences and recover all relevant dependence relations, tractability is lost. If she uses tractable heuristics, exact evidential coherence is lost. If she freezes her evidence representation to preserve tractability, she becomes unresponsive to redescriptions and latent common causes. The no-escape result is therefore not confined to posterior calculation. It reaches back into the constitution of the evidence itself.

What our earlier paper called the evidence individuation problem is, from the perspective of this paper, the evidential face of logical omniscience failure. The same root cause explains why a bounded agent cannot always know which propositions are equivalent, which observations are independent, which testimonies are genuinely separate, or which symptoms reduce to one syndrome. Once that root cause is visible, the fragility result is no longer surprising. It is what one should expect when a theory of rational belief requires evidence to arrive already organized by computations the agent cannot, in general, perform.

### References

- Chickering, David Maxwell (1996). "Learning Bayesian Networks is NP-Complete." In Doug Fisher and Hans-J. Lenz (eds.), *Learning from Data: Artificial Intelligence and Statistics V*. New York: Springer, pp. 121-130. Book DOI: [10.1007/978-1-4612-2404-4](https://doi.org/10.1007/978-1-4612-2404-4)
- Chickering, David Maxwell, David Heckerman, and Christopher Meek (2004). "Large-Sample Learning of Bayesian Networks is NP-Hard." *Journal of Machine Learning Research* 5: 1287-1330. [JMLR](https://www.jmlr.org/papers/v5/chickering04a.html)
- Cook, Stephen A. (1971). "The Complexity of Theorem-Proving Procedures." *Proceedings of the Third Annual ACM Symposium on Theory of Computing*, pp. 151-158. DOI: [10.1145/800157.805047](https://doi.org/10.1145/800157.805047)
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." *Philosophy of Science* 68 (Proceedings): S123-S140. [PhilPapers](https://philpapers.org/rec/FITABA)
- Jeffrey, Richard C. (1965). *The Logic of Decision*. New York: McGraw-Hill.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Moretti, Luca, and Ken Akiba (2005). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." *Synthese* 145: 247-271. [Springer](https://link.springer.com/article/10.1007/s11229-005-0193-0)
- Pearl, Judea (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge: Cambridge University Press, p. 40.
- Wheeler, Gregory, and Richard Scheines (2013). "Coherence and Confirmation through Causation." *Mind* 122(485): 135-170. DOI: [10.1093/mind/fzt019](https://doi.org/10.1093/mind/fzt019)

## 7. Bayesian Defenses and Why They Fail

This section argues that the strongest Bayesian replies to the computational critique do not restore a universal, self-sufficient Bayesian epistemology for bounded agents. Some of them identify something important about bounded cognition. But each reply ultimately does one of three things: it leaves tractable coherence unrecovered, it adds framework-external parameters that Bayesian norms do not themselves determine, or it gives up core Bayesian commitments about what rational credence is and how it should change.

The target here is therefore narrow but important. We are not denying that Bayesian methods can remain useful in restricted domains, nor that some of the proposals below improve substantially on naive omniscient Bayes. The claim is rather that once the computational critique is taken seriously, Bayesianism loses its claim to provide a uniquely mandatory, universal, and internally complete theory of rational belief for bounded agents in logically complex domains.

### 7.1 The Idealization Defense

The first and most familiar reply says that the objection mistakes a constitutive ideal for an implementation procedure. Bayesian epistemology, on this view, is not a psychological theory of what humans can literally compute in real time. It is a theory of correctness conditions on graded belief. Just as mechanics may begin with frictionless planes and logic with complete consequence relations, Bayesianism begins with coherence and conditionalization because these fix the standard by which actual reasoning is to be assessed. Computational infeasibility therefore shows only that bounded agents need heuristics, decomposition, external aids, and approximate methods. It does not show that the ideal itself is defective.

Stated at its strongest, this defense is not trivial. Bayesianism has often been defended less as a model of online cognition than as an account of evidential fit: what it is for credence to answer to evidence, and what it is for belief change to be rational. If that is the theory's real role, then the fact that no finite agent can fully execute it does not immediately dislodge it. Many norms outrun our capacity to decide in each case whether we comply with them. What matters is whether the norm still supplies a determinate target toward which bounded improvements can intelligibly aim.

That reply has force, but it concedes more than Bayesians often acknowledge. The problem is not merely that exact compliance is difficult. The deeper problem is that, in unrestricted logically complex domains, the bounded agent lacks any general Bayesian procedure for determining how far she is from the ideal, whether an apparent approximation tracks the ideal at all, or which of several incompatible approximations is the better approximation in the relevant respect. A frictionless-plane model remains useful because one can usually characterize the deviations from the ideal, estimate their magnitude, and explain when the idealization is harmless. By contrast, when coherence itself depends on logical relations that the agent cannot tractably survey, the distance from the Bayesian ideal is not merely nonzero; it is often not internally assessable by the very norms supposed to guide the agent.

This matters specifically because of the character of the justification for coherence. The Dutch book argument is a pragmatic argument: an agent whose credences violate the probability axioms is vulnerable to a sure loss. But a pragmatic argument has action-guiding force only if the agent can identify the states she should avoid. If the agent cannot determine, even in principle by tractable means, whether her current credence state is coherent or Dutch-bookable, then the pragmatic justification loses its grip. It is not that the agent merely fails to comply perfectly; it is that the very reason for complying -- avoidance of exploitability -- cannot be operationalized by the agent the norm addresses. This distinguishes the self-application demand from a generic complaint about unattainable ideals. Moral norms may be hard to fully comply with, but their justification does not typically rest on the agent's ability to verify her own compliance in real time. The Dutch book justification does.

A Bayesian may respond that Dutch book arguments are not the only route to coherence. Representation theorems (de Finetti 1937; Savage 1954) provide a different justification: coherence is constitutive of having preferences that satisfy certain rationality axioms. A third route, the accuracy-first or epistemic utility program, argues that coherent credences minimize expected inaccuracy under proper scoring rules, providing a non-pragmatic vindication of probabilism that does not depend on betting scenarios at all (Joyce 1998; Pettigrew 2016). Neither justification obviously requires the agent to verify compliance in real time. This is a fair point, and the self-application argument does not apply to representation-theorem or accuracy-dominance justifications in exactly the same way. But both face a parallel difficulty under computational constraint. If the agent's preferences violate the axioms due to unrecognized logical relations — as they must whenever coherence-checking is intractable — then the theorem tells her that her preferences are irrational without giving her a tractable way to identify *which* preferences to revise. The norm remains correct in the abstract but non-self-applying in the same operational sense: the agent cannot tractably determine what the norm requires of her in the specific case. Whether one finds this decisive depends on whether one thinks a norm must be operationally accessible to count as action-guiding. We think it must, for the reasons given above, but we acknowledge that this is a substantive philosophical position rather than a settled fact.

There is also a disanalogy between Bayesian coherence and other constitutive ideals that limits the force of this comparison. Logical validity can be locally applied: one can check individual inference steps without surveying every consequence of every premise. Mathematical proof is similarly modular. Bayesian coherence is holistic: the entire credence function must be jointly consistent across all logically related propositions, and local correctness on individual queries does not guarantee global coherence. This makes the Bayesian ideal structurally harder to approximate than norms that admit stepwise verification.

More importantly, once the idealization defense is pushed this far, it stops defending a distinctly Bayesian epistemology. The distinctive Bayesian ambition is not merely to postulate an elegant unreachable endpoint. It is to say that rational belief is, in principle, a matter of having a single probability function over an appropriately structured proposition space and updating it by probabilistically disciplined rules. If bounded agents can only be assessed by external surrogates, local certificates, domain restrictions, or theorist-selected proxies, then the theory no longer yields a framework-internal answer to the question that made Bayesianism attractive in the first place: what, given this evidence, is the rational credence state? At that point Bayesianism survives only as an abstract correctness schema whose application depends on non-Bayesian auxiliary choices.

The idealization defense therefore softens the blow, but only by narrowing the theory's ambition. It shows that infeasibility alone does not refute every ideal norm. It does not show that Bayesianism remains a universal and self-applying epistemology for bounded agents. On the contrary, the defense implicitly retreats to the weaker claim that Bayes is an aspirational representation of evidential fit whose practical use depends on external approximation machinery.

### 7.2 Fragmentation

Fragmentation is the most sophisticated and, in my view, the most dangerous Bayesian response. Elga and Rayo argue that the computational critique attacks the wrong representational unit. The rational state of a bounded agent need not be a single globally coherent credence function over every sentence she could in principle entertain. It can instead be an access table: a family of coherent probability functions indexed by choice conditions, where different information is accessible in different conditions and different sentences are salient in different contexts (Elga and Rayo 2022, pp. 718-720). Logical competence is then modeled not as global omniscience but as a structured distribution of locally available logical information across the table.

This proposal is motivated by a real difficulty for more naive non-omniscient Bayesianism. If one merely says that agents need only respect the entailments that are "obvious," then a chaining problem arises: a sequence of individually obvious inferences can reconstruct a non-obvious consequence, threatening collapse back into omniscience. Elga and Rayo's solution is to spread logical information across fragments rather than force one credence function to respect every obvious entailment at once. Their formal machinery is accordingly designed to require only local sentential coherence relative to what is salient and obvious in a given choice condition. Their Proposition 2 states that an obviousness function is locally Boolean iff every access table consistent with it is locally sententially coherent (Elga and Rayo 2022, Prop. 2). The result is elegant because it preserves a recognizably Bayesian structure within fragments while allowing the agent to rationally learn logical facts by moving between conditions and conditionalizing on newly accessible information.

This is a genuine advance. It captures something true about bounded reasoners: what one can rationally bring to bear often depends on context, salience, and which inferential avenues are currently open. It also avoids a crude psychologizing of Bayesianism. The framework is not best read as a description of literal mental modules; it is a normative representation of how rational dispositions may be distributed across a non-omniscient agent's state.

For precisely that reason, fragmentation deserves a careful rebuttal rather than a quick dismissal. I think it is the best Bayesian response available. Even so, it fails as a rescue of universal Bayesian epistemology for three reasons.

First, the framework does not determine its own fragmentation structure. Elga and Rayo are explicit that what counts as the relevant set of choice conditions must strike a "good balance" between being fine-grained enough to capture rational dispositions and coarse-grained enough to yield a systematic theory (Elga and Rayo 2022, p. 719 n.12). That is an honest concession, but it is also decisive. Choice conditions, salience profiles, and the obviousness function are not outputs of Bayesian norms themselves. They are theorist-supplied parameters. Different fragmentations can yield different verdicts about what the agent rationally ought to do or believe, and the Bayesian machinery does not by itself choose among them. The underdetermination is therefore not incidental. It is built into the rescue strategy.

Second, fragmentation redistributes logical omniscience rather than eliminating its pressure. Each row of the access table contains a fully coherent probability function; the computational burden is merely localized. Bjerring and Tang's critique is important here. Their central complaint is that fragmentation, together with the metalinguistic strategy designed to explain logical ignorance, reintroduces a form of logical omniscience within fragments rather than dissolving it altogether (Bjerring and Tang 2023, pp. 2136-2138; applied to Elga and Rayo on pp. 2143-2148). Even if one brackets the details of their argument, the general point stands: once a fragment is specified, coherence within it is still a demanding condition, and sufficiently rich fragments will inherit the same local complexity pressures as the original global model. A fragmentarian may respond that each active fragment is deliberately restricted to a small, tractable subclass of propositions, so that local coherence within a fragment is computationally easy even if global coherence is not. That is true as far as it goes: local coherence over a handful of salient propositions may well be polynomial. But the No-Escape Theorem targets the unrestricted class precisely because a universal epistemology must handle the cases where fragments grow, interconnect, or encounter novel propositions that do not fit neatly into the existing structure. If the fragment remains permanently small and isolated, tractability is preserved at the cost of an agent who can never integrate information across contexts -- which is not a vindication of Bayesian universality but an explicit restriction of scope. Fragmentation buys room by shrinking the active problem space at a time, not by showing that coherent probabilistic assessment has become tractable in general.

Third, and this is the point that directly answers the local-tractability response, the meta-problem remains computationally severe. Even if each fragment is locally trivial, the question of whether the *collection* of fragments constitutes an adequate epistemic state is not trivially decidable -- and this is the level at which the computational challenge reappears. Suppose we grant that a bounded agent may permissibly reason via a family of local credence functions. We still need to know whether a proposed fragmentation is adequate. Are the right sentences salient? Are the right fragments linked? Is the right information treated as obvious in the right contexts? Could two fragments that appear distinct really be unified by a logical relation the agent is failing to notice? These are not bookkeeping questions external to the theory. They determine what the theory prescribes. Yet answering them requires exactly the kind of logical and representational work that the original critique identified as intractable. Fragmentation therefore moves the difficulty one level up. Instead of computing one globally coherent credence state, the theorist or agent must specify, maintain, and assess a whole architecture of partially accessible states whose adequacy is itself not tractably certified by Bayesian norms.

This is why fragmentation should be treated as a partial success but not a solution. It succeeds descriptively and representationally: it models bounded reasoners better than the single-credence-function picture does. It may also be the best available Bayesian response to logical omniscience. But it fails as a vindication of Bayesianism's universality. The price of the success is a set of exogenous structural parameters that Bayesian epistemology does not internally fix. Once those parameters do the real work, the theory no longer supplies a complete answer to what rational credence should be. It supplies, at best, a family of conditional answers: given this fragmentation, these salience conditions, and this obviousness profile, here is the locally coherent thing to do.

#### Objection: Fragmentation Was Never Meant To Be Self-Generating

A defender may object that this criticism asks fragmentation to do more than it was meant to do. The point of the framework is to model non-ideal Bayesian agents, not to produce from first principles a unique algorithm for constructing their access tables. Many successful theories require interpretation-sensitive application. Why treat that as a special defect here?

#### Response

That objection would be decisive only if the paper's target were descriptive adequacy. It is not. The present issue is whether fragmentation rescues Bayesian epistemology as a universal normative theory of rational belief. For that task, the missing generative story is not optional. If the access-table structure must be supplied from outside the Bayesian norms, then those norms no longer determine what rationality requires in the cases that matter. Fragmentation remains valuable as a model of bounded agents. It does not re-establish Bayesian self-sufficiency.

### 7.3 Garber-Style Metalinguistic Enrichment

Garber's classic response to the problem of old evidence begins from the thought that logical discovery can itself be informative. If a scientist already knows $E$, then ordinary conditionalization on $E$ cannot raise the probability of $H$, since $P(E)=1$. But learning that $H$ entails $E$, or learning a new logical relationship among propositions, is not the same epistemic event as merely re-learning $E$. The Bayesian can therefore enrich the language so that discoveries about derivability, fit, or evidential relevance become contingent propositions in their own right, and then conditionalize on those (Garber 1983, pp. 100-101; enriched-language solution developed on pp. 109-115).

This reply is more subtle than it first appears. It rightly insists that epistemic life contains second-order discoveries: we do not merely learn world-level facts, but also relations among hypotheses, models, and evidence. A bounded Bayesian need not already have every such relation explicitly encoded. Once the language is enriched to contain claims about entailment, explanation, or evidential bearing, logical discovery can be modeled as ordinary probabilistic learning within the expanded space.

The difficulty is that this is not a solution to logical opacity so much as a relocation of it. The enriched language must now contain propositions about which entailments obtain, which evidential descriptions are equivalent, which derivations matter, which explanatory relations are epistemically live, and which metalinguistic hypotheses deserve prior mass. That second-order space is itself unbounded. The original problem reappears one level up as uncertainty about the logical and semantic architecture within which first-order updating takes place.

Nor is the regress merely verbal. To say that the agent should assign priors over enriched metalinguistic hypotheses is to require a tractable procedure for selecting the relevant enrichment. But the space of possible logical discoveries is open-ended, and the catch-all over as-yet-unrepresented metalinguistic relations is no more internally determined than the original catch-all over empirical hypotheses. A defender may answer that only a tractable subset of metalinguistic hypotheses need be represented. That is true, but then the rescue depends on a prior restriction of the hypothesis space whose rationale is supplied independently of Bayesian norms. The theory again becomes conditional on an externally chosen representational architecture.

Garber's maneuver is therefore best understood as illuminating one real phenomenon while failing as a general rescue. It illuminates how some logical discoveries can be treated as ordinary evidence once they are explicitly represented. It does not show that Bayesianism has escaped the computational critique. It has merely changed the location of the missing structure: from first-order logical omniscience to second-order enrichment choices that Bayesianism does not itself settle.

### 7.4 Resource-Rational Analysis

Resource-rational approaches begin from a correct complaint: the computational critique is too weak if it attacks only a cartoon Bayesianism that ignores the costs of thought. Rationality for bounded agents is not a matter of computing the exact omniscient posterior regardless of time, memory, or opportunity cost. It is a matter of using limited resources well. Icard accordingly argues that we should rethink the role of Bayesian methods in rational analysis by adopting "an independently motivated notion of rationality appropriate for computationally bounded agents" and then asking when approximately Bayesian agents are rational under that broader notion (Icard 2018, pp. 171-172). Lieder and Griffiths extend this theme by presenting resource-rational analysis as the optimal use of limited computational resources, integrating rational principles with realistic cognitive constraints (Lieder and Griffiths 2020, p. 1).

This is a powerful steelman because it absorbs the computational critique rather than denying it. Hardness results no longer embarrass Bayesianism; they become inputs to a richer optimization problem. Approximate inference, heuristic search, stopping rules, and attention policies can all be rational if they optimally trade off accuracy against time, memory, and other cognitive costs. On this picture the universal claim of Bayesianism survives, but at the policy level rather than the credence-state level: for any agent with a given architecture in a given environment, there is a fact of the matter about which inference policy best uses its resources.

There is real insight here. Bounded cognition obviously is sensitive to costs, and any adequate non-ideal theory must say something about them. The problem is not that resource-rationality is false. The problem is that, once this move is made, one is no longer defending Bayesian epistemology in the relevant sense.

The reason is simple. Classical Bayesian epistemology purports to say what evidence supports: how a rational agent's credences should be structured and how they should change in light of evidence. Resource-rational analysis instead asks which policy is best for an agent with this architecture, these costs, this time budget, and this environment. That is a valuable question, but it is not fixed by evidence alone. It is an externally parameterized design problem. Its solution depends on a cost function, an abstract computational architecture, a decision horizon, and assumptions about adaptation and task structure (Icard 2018, pp. 177-178; Lieder and Griffiths 2020, pp. 5, 15). Those ingredients are not delivered by Bayesian norms themselves.

The distinctively Bayesian claim therefore drops out at precisely the point where boundedness becomes serious. Suppose two agents see the same evidence about the same hypothesis but have different architectures or opportunity costs. Resource-rational theory may quite reasonably recommend different stopping rules, different sampling schemes, even different levels of approximation. But then the theory is no longer telling us what that evidence itself supports. It is telling us what procedure is instrumentally best for this type of machine. That is closer to engineering guidance than to a universal epistemology.

The specific loss deserves emphasis. Classical Bayesian epistemology promises an account of what a given body of evidence *supports* -- a relation between evidence and hypothesis that holds independently of who is evaluating it. That is what distinguishes Bayesian epistemology from Bayesian decision theory. Decision theory is frankly agent-relative: the right action depends on the agent's utilities, capacities, and situation. Epistemology, by contrast, aspires to say something about evidential bearing that is not indexed to the inquirer's hardware. Resource-rational Bayesianism surrenders exactly this. If two agents with different architectures see the same evidence and the framework recommends different posteriors for each, then there is no fact of the matter, within resource-rational Bayesianism, about what the evidence *itself* supports. What remains is an account of what each agent should do given its resource profile. That is a perfectly respectable theory of bounded decision-making. But it is no longer an epistemology in the sense that made Bayesianism's claim to universality distinctive.

A defender may respond with a policy-level universality move: the *principles* are still universal even if their outputs are architecture-dependent. The analogy to physics is tempting. General relativity is a universal theory of gravitation even though the predicted trajectory depends on the mass of the object. Similarly, one might say, "maximize expected evidential accuracy subject to resource constraints" is a universal principle even though the recommended inference policy depends on the agent's architecture. But this analogy is importantly disanalogous. In general relativity the mass of the object is a *physical fact* about the system being modeled, not about the theorist or observer. Two physicists with different computational budgets still agree on what general relativity predicts for a given mass in a given spacetime. Resource-rational Bayesianism is not like that. The architecture and cost profile belong to the *epistemic agent*, not to the evidence or the hypothesis. The "universal principle" therefore yields different epistemic verdicts about the same evidence-hypothesis pair depending on who is asking. What has become universal is only the thin meta-norm that agents should use their resources well. That is not the strong Bayesian thesis that rational belief is constituted by a determinate probabilistic relation to evidence; it is a platitude that any theory of bounded rationality would endorse.

An important clarification: this specific loss applies to the universal-epistemology case, where the framework must cover model-class selection and not just inference within a fixed model. Within a given model class, two statisticians with the same model, data, and prior will arrive at the same posterior -- evidential support is agent-independent there. The architecture-dependence arises when the framework must also determine which model class to use, which approximations to deploy, and which features of the evidence to attend to. Those are precisely the choices that a universal epistemology cannot offload to external engineering judgment without surrendering its claim to self-sufficiency.

A further move is to insist that the optimization is carried out over probabilistic models and expected utility, and that this suffices for the Bayesian label. But expected-cost optimization under uncertainty is not uniquely Bayesian; it is a very general decision-theoretic template. Once the norm is "choose the policy that performs best under these resource assumptions," many non-Bayesian procedures can qualify if they do well by the chosen standard. If a heuristic that ignores priors entirely happens to outperform approximate Bayesian updating for a given architecture and cost profile, resource-rationality must recommend the heuristic. Bayesian structure has become optional rather than constitutive.

Resource-rationality thus captures something real about bounded cognition while conceding the central point of the present paper. It shows that one can build useful normative or semi-normative frameworks for limited agents. It does not show that Bayesian epistemology remains a universal and self-sufficient account of rational credence. It shows, rather, that once boundedness matters, the live normative question is no longer "What posterior does Bayes require?" but "Which inference policy best serves this architecture under these costs?" That is a different project.

### 7.5 Logical Induction

Logical induction is the most impressive formal attempt to reason probabilistically under deductive limitation. Garrabrant, Benson-Tilsen, Critch, Soares, and Taylor define a sequence of market prices over logical sentences such that no efficiently computable trader can exploit the market, and prove that for any deductive process there exists a computable belief sequence satisfying this logical induction criterion (Garrabrant et al. 2016, Def. 3.0.1; Thm. 3.6.1). Logical inductors learn many efficiently recognizable logical patterns in a timely manner, assign useful probabilities before proof, and become coherent in the limit. This is a genuine intellectual achievement. Any serious discussion of bounded Bayesianism has to treat it with respect.

The steelman built on logical induction is therefore formidable. It says that the computationally serious core of Bayesian rationality was never finite-time omniscience. The real core is probabilistic belief management disciplined by anti-exploitability, non-dogmatism, responsiveness to patterns, and self-correction over time. Logical induction supplies exactly that. Its criterion is explicitly presented as a bounded analogue of no-Dutch-book reasoning; its beliefs learn theorem patterns without waiting for full proof; and its limit behavior recovers coherence-like structure. If ordinary Bayesianism looked computationally unrealistic, logical induction looks like its mature successor under logical uncertainty.

Even so, logical induction does not rescue Bayesian epistemology as this paper targets it.

First, it does not restore tractability in the relevant sense. The existence theorem is only a computability result. The authors are explicit that their algorithm does not use resources efficiently, is not a decision-making algorithm, and enjoys its attractive properties only asymptotically, "with poor convergence bounds" or in the limit (Garrabrant et al. 2016, discussion preceding Def. 3.0.1; MIRI 2016). The MIRI announcement is even blunter: "The logical induction algorithm that we provide is theoretical rather than practical" (MIRI 2016). That matters because the present paper is not asking whether some computable process exists in principle. It is asking whether bounded agents can tractably maintain, update, and assess a coherent Bayesian epistemology in logically rich domains. Logical induction does not show that they can.

Second, the attractive guarantees are not finite-time guarantees. A logical inductor is coherent in the limit, not at ordinary finite stages. It learns many patterns in a timely manner, but "timely" here is a technical asymptotic notion, not a general rate guarantee adequate for action-guidance in open-ended scientific inference. An agent whose probabilities may remain substantially off target for every finite practical horizon has not thereby recovered the normative role traditionally assigned to Bayesian credence.

Third, logical induction weakens the underlying normative criterion. The logical induction criterion forbids exploitation only by efficiently computable traders, not by all possible betting systems. That weakening is principled and arguably necessary. But it is still a weakening. Standard Bayesian coherence is defended by full Dutch-book or representation-theorem considerations tied to a single coherent probability function. Logical induction replaces that with bounded inexploitability in a market setting. Again, that may be the right thing to do. But it is not preservation of the original norm; it is revision of it.

Fourth, and most importantly for the present dialectic, logical induction is not Bayesian in the sense at issue here. The relevant sense is not "shares a family resemblance to probabilistic rationality." It is: represents rational belief by a single credence function over propositions and governs belief change by conditionalization or close probabilistic analogues grounded in coherence. Logical induction instead gives an evolving market process whose prices need not be the result of conditionalizing a prior, whose normative basis is a trader-based criterion, and whose best properties arise in the limit rather than at each stage. If that still counts as Bayesian simply because it is probabilistic and anti-exploitative, then the category "Bayesian" has become too broad to do any dialectical work. Almost any disciplined probabilistic successor theory could then be redescribed as mature Bayesianism.

The correct verdict is therefore mixed. Logical induction is the strongest existing formal response to logical uncertainty, and its existence significantly strengthens the case for probabilistic reasoning under boundedness. But it strengthens that case by changing the representational object, the update dynamics, and the norm of rational acceptability. It is best treated as a successor theory or adjacent research program, not as a vindication of classical Bayesian epistemology.

#### Objection: Why Not Count Logical Induction As The Mature Form Of Bayesianism?

A defender may say that this boundary-policing is artificial. Bayesianism has always evolved. If logical induction preserves probabilistic belief, anti-exploitation, learning, and convergence toward coherence, why not simply say that Bayesianism has matured beyond exact conditionalization?

#### Response

Some continuity of spirit is undeniable. But the present paper needs a principled target, and the target cannot be "any probabilistic theory inspired by Dutch-book reasoning." The relevant Bayesian commitment is stronger: rational belief is represented by a credence function, and rational change is governed by a coherence-centered probabilistic update discipline. Logical induction does not preserve those features. If it counts as a rescue, then the rescue works only by conceding that the original Bayesian framework had to be replaced.

### 7.6 Imprecise Probabilities

A natural Bayesian response to the underdetermination arguments in this paper is to replace the single credence function with a *set* of probability functions --- a credal set. On this view, the agent need not commit to a unique catch-all likelihood $P(E \mid H_c)$ or a unique prior redistribution when the hypothesis space expands. She can instead maintain the full range of values compatible with her evidence and structural knowledge. Imprecise probability, developed by Levi (1980), Walley (1991), and defended as a response to evidential symmetry failures by Joyce (2010), is the most natural framework for this move. It directly addresses the "indeterminacy" charge: if Bayesian norms do not determine a unique catch-all likelihood, then rational credence should be represented by the set of all probability functions consistent with what is determined.

This response deserves serious engagement because it absorbs the underdetermination critique rather than resisting it. The question is whether it rescues Bayesian epistemology or replaces it with something importantly different.

A defender of imprecise Bayesianism --- especially one following Joyce (2010) --- would resist the framing that the move to credal sets is a retreat. Joyce's argument is that requiring a *unique* credence function is itself epistemically irrational when the evidence does not determine one: precision is a vice, not just an inconvenience. On this view, the single-function commitment was never well-motivated, and imprecise Bayesianism is a *correction* of classical Bayesianism rather than a concession forced by computational difficulty. If so, the first structural commitment from Section 1.1 was a mistake that classical Bayesianism made and imprecise Bayesianism fixes.

We are happy to grant this reframing for the sake of argument. Even if imprecise Bayesianism is the correct version of probabilistic epistemology rather than a reluctant successor, the computational critique applies with full force. Every probability function in the credal set must individually satisfy the probability axioms on whatever proposition space it is defined over. If that space is Boolean-closed, each member inherits the logical omniscience demands established in Section 2. The No-Escape Theorem applies to each element of the credal set: no polynomial-time procedure can guarantee that even one member of the set is simultaneously coherent, responsive, and tractable over unrestricted inputs. Verifying that a proposed credal set consists entirely of coherent probability measures is at least as hard as the single-function PSAT problem --- indeed harder, since the agent must now certify coherence for a family of measures rather than one. The computational obstacle is not dissolved by moving from points to sets; it is multiplied.

Imprecise probability may nonetheless be a valuable framework for bounded agents, and the credal-set representation of genuine uncertainty about upstream parameters may be more honest than the pretense of point-valued precision. But that concession is already a concession of the paper's thesis: what survives is no longer the classical Bayesian epistemology that promised determinate rational credence from coherence and conditionalization alone.

### 7.7 The Pattern: New Parameters, Same Structural Problem

The six defenses differ in sophistication, but they converge on a common pattern. Each response that tries to accommodate computational limits does so by introducing new parameters that Bayesian norms do not themselves determine.

The idealization defense introduces a gap between the norm and its bounded surrogates, but it offers no general Bayesian metric for selecting the right surrogate or assessing approximation quality in unrestricted domains. Fragmentation introduces access tables, salience conditions, and obviousness profiles. Garber-style enrichment introduces choices about which metalinguistic propositions to represent and how to distribute prior mass across them. Resource-rational analysis introduces cost functions, architectures, and environment-relative optimization criteria. Logical induction introduces a trader class, market-based update discipline, and an asymptotic horizon over which the theory's best properties are realized. Imprecise probability replaces the single credence function with a set of functions, absorbing underdetermination at the cost of abandoning the classical determinacy that made Bayesian epistemology distinctive.

These additions are not minor implementation details. They are the places where the real normative work gets done once logical omniscience is abandoned. And because they are not fixed by Bayesian norms alone, they reproduce at the level of defenses the very structural problem diagnosed elsewhere in this project: Bayesian epistemology repeatedly requires framework-external inputs in order to yield determinate advice. The pattern is the same as in the catch-all problem, the evidence-individuation problem, and winner-reversal phenomena. The formal apparatus looks complete only so long as one abstracts away from the representational and computational choices that make it operational.

That is the deeper significance of the defense landscape. The issue is not that every Bayesian reply simply fails on its own terms. Several do something important. Fragmentation models bounded reasoning far better than classical probabilism does. Resource-rationality correctly centers costs. Logical induction is a serious theorem package, not a slogan. The issue is that each success is purchased by abandoning the claim that Bayesian norms, by themselves, determine a universally applicable theory of rational credence for bounded agents. What survives is a patchwork of local Bayesian-style tools, theoretical ideals, and successor frameworks. What does not survive is Bayesianism's traditional ambition to be the self-sufficient logic of rational belief.

A brief comparison helps locate what is special about the present critique. Popperian critical rationalism, and what Elliot Temple develops under the label of Critical Fallibilism, are largely immune to the no-escape theorem because they do not require a globally coherent system of probabilistic credences in the first place. On that approach, ideas are assessed as refuted or not yet refuted through criticism rather than ranked by a universal credence function (Popper 1963, pp. vii-viii; Temple 2024). That does not show that critical rationalism is correct, nor that it is free of all computational difficulty. Non-Bayesian epistemologies may well face their own computational challenges -- generating severe tests, recognizing when a theory has been genuinely refuted, or determining which criticisms are decisive are not trivially easy tasks. Whether rival frameworks face structurally analogous impossibility results is a question this paper does not answer and cannot answer, because the specific trilemma developed here is tied to the coherence-plus-Boolean-closure package. The argument's force is targeted: it shows that the *specific* combination of global probabilistic coherence, responsiveness, and tractability is jointly unsatisfiable over unrestricted inputs. Epistemologies that do not require global coherence over a Boolean-closed proposition space -- because they operate through local criticism, qualitative assessment, or procedures that do not demand a single probabilistic credence function -- are not subject to *this* trilemma, whatever other computational difficulties they may face. Bayesianism does require that package. Critical Fallibilism does not.

The conclusion of this section is therefore limited but firm. The best Bayesian defenses do not restore a tractable, universal, internally complete Bayesian epistemology for bounded agents. They either preserve Bayes only by treating it as an external ideal, or they rescue bounded reasoning by adding exogenous structure, or they move to successor theories that are no longer straightforwardly Bayesian. That is enough for the larger argument of this paper. Bayesianism need not be useless to lose its special claim. It need only cease to be the unique, framework-internal answer to what rationally ought to be believed.

### References

- Bjerring, Jens Christian, and Weng Hong Tang (2023). "Fragmentation, Metalinguistic Ignorance, and Logical Omniscience." *Philosophical Studies* 180(7): 2129-2151. DOI: https://doi.org/10.1007/s11098-023-01962-2
- Elga, Adam, and Agustín Rayo (2022). "Fragmentation and Logical Omniscience." *Nous* 56(3): 716-741. DOI: [10.1111/nous.12381](https://doi.org/10.1111/nous.12381)
- Garber, Daniel (1983). "Old Evidence and Logical Omniscience in Bayesian Confirmation Theory." In James Earman (ed.), *Testing Scientific Theories*. Minnesota Studies in the Philosophy of Science, vol. 10, pp. 99-132. University of Minnesota Press. PDF: http://fitelson.org/probability/garber.pdf
- de Finetti, Bruno (1937). "La Prévision: Ses Lois Logiques, Ses Sources Subjectives." *Annales de l'Institut Henri Poincaré* 7(1): 1--68. English translation in Henry E. Kyburg Jr. and Howard E. Smokler (eds.), *Studies in Subjective Probability*, 2nd ed., pp. 53--118. Huntington, NY: Robert E. Krieger, 1980.
- Garrabrant, Scott, Tsvi Benson-Tilsen, Andrew Critch, Nate Soares, and Jessica Taylor (2016). "Logical Induction." arXiv:1609.03543. DOI: https://doi.org/10.48550/arXiv.1609.03543
- Icard, Thomas F. (2018). "Bayes, Bounds, and Rational Analysis." *Philosophy of Science* 85(2): 171-190. DOI: [10.1086/699346](https://doi.org/10.1086/699346)
- Lieder, Falk, and Thomas L. Griffiths (2020). "Resource-Rational Analysis: Understanding Human Cognition as the Optimal Use of Limited Computational Resources." *Behavioral and Brain Sciences* 43: e1, 1-60. DOI: https://doi.org/10.1017/S0140525X1900061X
- Machine Intelligence Research Institute (2016). "New Paper: Logical Induction." https://intelligence.org/2016/09/12/new-paper-logical-induction/
- Popper, Karl R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul.
- Pettigrew, Richard (2016). *Accuracy and the Laws of Credence*. Oxford: Oxford University Press. DOI: [10.1093/acprof:oso/9780198732716.001.0001](https://doi.org/10.1093/acprof:oso/9780198732716.001.0001)
- Savage, Leonard J. (1954). *The Foundations of Statistics*. New York: John Wiley & Sons.
- Joyce, James M. (1998). "A Nonpragmatic Vindication of Probabilism." *Philosophy of Science* 65(4): 575-603. DOI: [10.1086/392661](https://doi.org/10.1086/392661)
- Joyce, James M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." *Philosophical Perspectives* 24(1): 281-323. DOI: [10.1111/j.1520-8583.2010.00194.x](https://doi.org/10.1111/j.1520-8583.2010.00194.x)
- Levi, Isaac (1980). *The Enterprise of Knowledge: An Essay on Knowledge, Credal Probability, and Chance*. Cambridge, MA: MIT Press.
- Temple, Elliot (2024). "Introduction to Critical Fallibilism." *Critical Fallibilism*, 4 April 2024. https://criticalfallibilism.com/introduction-to-critical-fallibilism/
- Walley, Peter (1991). *Statistical Reasoning with Imprecise Probabilities*. London: Chapman and Hall.

## 8. Cascading Indeterminacy --- Unifying Three Critiques

This section argues that catch-all collapse, evidence individuation, and winner reversal are not three unrelated embarrassments for Bayesian epistemology, but three manifestations of one structural failure. The common source is the failure of logical omniscience under computational constraint. In unrestricted, logically complex, open-world domains, Bayes' theorem does not merely require data and arithmetic. It also requires a tractable way of fixing the hypothesis space, assigning a likelihood to unconceived alternatives, individuating evidence correctly, and verifying that the resulting update is globally coherent. No bounded agent has such a general procedure. The conclusion is therefore limited but consequential: Bayesian reasoning can still be useful inside restricted, well-structured model classes, but it cannot function as a self-sufficient epistemology in the domains where its ambitions are largest.

One component of Bayes' theorem — the named-hypothesis likelihoods $P(E \mid H_i)$ — is not given a dedicated structural argument in this paper, because their intractability is already established by the general results of Section 3: computing these likelihoods is #P-complete in the general case (Roth 1996). The three earlier papers isolate different stages of the remaining failures. The catch-all paper showed that once open-world inquiry is taken seriously, Bayesian updating requires a catch-all hypothesis $H_c$ standing for "none of the above," and with it a likelihood term $P(E \mid H_c)$ that the framework cannot internally determine. In the representative case analyzed there, varying only the catch-all likelihood moves the posterior of the leading named hypothesis from $22.4\%$ to $59.3\%$, a $37$-percentage-point spread; under sequential updating, agents differing only in their catch-all treatment diverge to a gap of roughly $75$ percentage points (Kaye 2026a). The important limitation was stated explicitly: the catch-all does not reverse the ranking among already named hypotheses. Its effect is instead to make absolute confidence indeterminate.

The evidence individuation paper identified an apparently different problem. Bayes' theorem takes evidence $E$ as input, but the theorem itself does not tell the agent how to decide what counts as one item of evidence, what counts as several, or which observations share a common cause. That gap is not benign. When correlated observations are misindividuated as independent, the resulting posterior can diverge from the correct value by more than $95$ percentage points while still passing the standard Bayesian self-consistency checks: the posteriors sum to one, obey the probability axioms, result from textbook conditionalization, and remain Dutch-book immune under the agent's own model (Kaye 2026b). The pathology here is not an arbitrary catch-all likelihood but an ambiguous evidence term.

The winner-reversal paper then shifted attention to the hypothesis space itself. Bayesians often speak as if, once priors and likelihoods are fixed, the evidence uniquely determines which hypothesis should win. But that uniqueness disappears when the space is expanded or refined. If the prior ratio between two existing hypotheses is preserved, the winner cannot reverse; if prior mass is redistributed asymmetrically when a new hypothesis is added or an old one is subdivided, reversal is possible, and the new hypothesis need not win at all (Kaye 2026c). In the simple abstract example, Theory A initially beats Theory B by $71.4\%$ to $28.6\%$; after a new theory is introduced and prior mass is reallocated, Theory B wins by $46.2\%$ to $38.5\%$, even though the evidence and the original pairwise likelihoods are unchanged. This is a different kind of incompleteness: not ambiguity in the evidence term, and not arbitrariness in the catch-all likelihood, but underdetermination in how the hypothesis space itself is represented.

The unifying diagnosis becomes visible once we write the update in the form relevant to open-world inquiry:

$$
P(H_i \mid E) = \frac{P(E \mid H_i)P(H_i)}{\sum_{j \in \mathcal{H}_{\text{named}}} P(E \mid H_j)P(H_j) + P(E \mid H_c)P(H_c)}.
$$

This formula looks determinate only after several prior questions have already been answered. Which hypotheses belong in $\mathcal{H}_{\text{named}}$? Which alternatives remain buried in $H_c$? Which observations have been bundled together as $E$, and which have been separated? If the hypothesis space is revised, how should prior mass be redistributed while preserving whatever coherence constraints are supposed to hold? And after all that, how does the agent check that the entire credence state really respects the logical relations required by probabilism? The three papers show that these are not peripheral bookkeeping questions. They are the very inputs on which the posterior depends.

| Site of failure | What Bayes needs fixed in advance | Hidden computational task | Earlier result | Consequence for the posterior |
| --- | --- | --- | --- | --- |
| Catch-all collapse | $P(E \mid H_c)$ for unconceived alternatives | Compute or constrain the consequences of possibilities not explicitly represented | Leading posterior ranges from $22.4\%$ to $59.3\%$; sequential divergence reaches about $75$ percentage points | Absolute confidence is underdetermined |
| Evidence individuation | A correct evidence term $E$ and dependency structure | Recognize equivalence, overlap, and common-cause structure among evidence descriptions | Misindividuation can generate more than $95$ percentage points of divergence while all standard checks pass | Evidential force is underdetermined |
| Winner reversal | A coherent hypothesis space and redistribution rule | Determine how new or refined hypotheses relate logically to old ones, then reassign priors coherently | The winner among original hypotheses can reverse without any change in the evidence | Comparative ranking is underdetermined |
| Self-verification | Assurance that the whole update is coherent | Check global logical relations across the represented space | Section 4's verification corollary: bounded agents cannot generally verify exact coherence tractably | Even apparent determinacy lacks an internal guarantee |

What unifies these cases is not merely that all three involve "modeling choices." The stronger point is that each choice depends on logical relations that the Bayesian framework presupposes but bounded agents cannot in general tractably recover. In the catch-all case, the agent would need to know what follows from unconceived alternatives well enough to assign $P(E \mid H_c)$ non-arbitrarily. That is precisely the kind of logical access Section 5 argued bounded agents lack. The problem is not only ignorance of a numerical parameter; it is ignorance of the structure that would make the parameter principled.

In the evidence case, the missing task is easier to describe but not easier to solve. To know whether ten reports are ten confirmations or one echoed confirmation, the agent must identify shared sources, causal dependencies, or logical equivalences between descriptions. To know whether a fever and a rash are two evidence items or one syndrome, she needs the very explanatory structure inquiry is supposed to uncover. Section 6's central point was that evidence misindividuation is what logical opacity looks like on the evidence side of Bayes' theorem. The agent lacks not the theorem, but the tractable access to the relations that determine which theorem-input she should use.

Winner reversal is the same failure on the hypothesis side. A new hypothesis is not just an extra label to which a number must be attached. It must be placed within a logical space: is it disjoint from the old hypotheses, a refinement of one of them, partially overlapping with several, or equivalent to a conjunction already implicit in the space? Those are logical questions. If they were tractably answerable in general, prior redistribution might be constrained by a principled account of how the new description relates to the old partition. But in the unrestricted settings relevant to scientific theory change, they are not tractably answerable in general. Section 4's verification corollary matters here: even after a redistribution is chosen, the agent cannot in general verify that her revised credence function remains exactly coherent across the enlarged space. Winner reversal is therefore not an isolated quirk about priors. It is what logical omniscience failure looks like when the hypothesis space itself changes. (The connection between winner reversal and logical omniscience is stated more briefly here than the corresponding connections for the catch-all and evidence individuation, which received dedicated treatment in Sections 5 and 6. A full development of the winner-reversal case — showing in detail how the redistribution problem inherits intractability from the logical relations among old and new hypotheses — would require engaging with the redistribution problem at a comparable level of formal detail. That is a task for future work.)

The result is a cascade. The three failures do not merely coexist; they interact in ways that plausibly compound, though we do not here provide a formal measure of the interaction effect. In realistic open-world inquiry, a new theory is often extracted from what had previously been treated as catch-all space. But that same extraction changes the residual catch-all, so the agent must now decide both how much prior mass to transfer and what remains in $H_c$. At the same time, the new theory may reveal that old observations were misdescribed: what had looked like several independent confirmations may turn out to be one effect of a shared mechanism, or what had looked like one phenomenon may split into several theoretically distinct data points. Once this happens, the evidence term and the hypothesis space shift together. Bayes' theorem then no longer maps a fixed prior and a fixed body of evidence to a unique posterior. It maps a family of upstream representational choices to a family of posteriors.

That is the sense in which the posterior becomes triply underdetermined. First, the residual likelihood of the catch-all is not internally fixed. Second, the evidence to be conditioned on is not internally fixed. Third, the redistribution of prior mass across a refined or expanded space is not internally fixed. And there is a fourth, meta-level failure on top of these three: the agent cannot generally verify that the resulting global credence state is coherent. The earlier papers can therefore be re-read as revealing three first-order indeterminacies plus one second-order inability to certify that the indeterminacies have been handled correctly.

This synthesis also clarifies why the problem is not simply "lack of data." More data do not by themselves resolve an ambiguity in how the data should be partitioned, nor do they determine how to reallocate prior mass when a new hypothesis enters, nor do they supply a principled likelihood for unconceived alternatives. In one of the evidence-individuation cases, more observations make the error worse: the agent who double-counts dependent evidence becomes more and more confident, with her information measure scaling as $O(n)$ while the true information remains $O(1)$ (Kaye 2026b). In the catch-all paper, repeated updating increased rather than reduced the divergence between agents using different catch-all assumptions (Kaye 2026a). In winner reversal, the evidence can remain literally unchanged while the winner flips solely because the space has been redrawn (Kaye 2026c). These are all upstream failures in the processing and representation of evidence. Additional data are passed through the same distorted pipeline.

It is important not to overstate the conclusion. The claim is not that Bayesian calculations are always wrong, nor that every application of Bayesian statistics is infected by catastrophic ambiguity. In small, closed, or heavily structured domains, the relevant logical relations can be explicitly represented, the evidence can be cleanly defined, and approximation methods can perform well enough for practical purposes. The claim is instead about Bayesian epistemology as a general and self-sufficient theory of rational belief. In the unrestricted domains where that stronger philosophical ambition matters, the framework cannot internally determine the very inputs its update rule requires. What it offers there is not a complete epistemology, but a conditional procedure: if a bounded agent is somehow given the right space, the right catch-all treatment, the right evidence individuation, and the right coherence checks, then Bayes can be applied. The three critiques show that the "if" does the real work.

#### Objection: The three problems are merely external modeling judgments, not a single failure of Bayesian epistemology

A Bayesian may concede that catch-all assignment, evidence individuation, and hypothesis-space refinement require judgment, while insisting that this is no objection to Bayesianism. Every formal method needs setup. Once the model is specified, Bayes' theorem still gives the uniquely correct posterior inside that model. On this view, the three papers establish only that Bayesianism needs auxiliary modeling practices, not that the three gaps share a common root in logical omniscience failure.

#### Response

That reply is partly correct, and the concession matters. If the claim were only that Bayes needs auxiliary judgment, little of philosophical significance would follow. The stronger point established here is that the needed auxiliary judgments are not optional conveniences but load-bearing preconditions, and that in logically complex open-world domains they concern exactly those logical and representational relations that bounded agents cannot generally settle tractably. Once this is admitted, Bayesianism ceases to be a self-sufficient epistemology. The update rule remains valid as a rule for transforming already-prepared inputs, but the theory no longer internally supplies or certifies the preparation of those inputs. That is why the three gaps belong together. They are not random places where scientists happen to exercise discretion. They are the places where the Bayesian formalism relies on a tractable surrogate for logical omniscience and fails to provide one.

The payoff of the unification is therefore philosophical as well as formal. The earlier papers might have looked like separate objections aimed at separate targets: one at the catch-all likelihood, one at evidential bookkeeping, one at prior redistribution. Their deeper lesson is that Bayesian epistemology depends on a background ideal of logical mastery over possibility, evidence, and coherence that bounded reasoners do not possess. Section 4 showed this abstractly through the impossibility of jointly maintaining exact coherence, responsiveness, and tractability. Sections 5 and 6 showed how that impossibility appears in the likelihood and evidence terms. The winner-reversal result shows the same failure at the level of hypothesis-space construction. Put together, they reveal a single pattern: every input to Bayes' theorem is vulnerable to computationally induced indeterminacy, and the framework offers no internal route to removing that vulnerability in the general case.

The right conclusion is therefore narrower than "Bayesian reasoning is impossible" but stronger than "modeling is hard." Bayesian epistemology survives as a useful toolkit inside domains where the logical and representational work has already been done by extra-Bayesian means. What fails is the larger aspiration to be the universal logic of rational belief. In open-world, logically rich inquiry, bounded agents do not merely face noisy data. They face cascading indeterminacy in the very terms through which Bayes' theorem is supposed to convert data into rational belief. That is why the three critiques belong in one argument rather than three.

### References

- Kaye, Max (2026a). "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Roth, Dan (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence* 82(1--2): 273--302. DOI: [10.1016/0004-3702(94)00092-1](https://doi.org/10.1016/0004-3702(94)00092-1)

## 9. Conclusion --- Bayesianism as Epistemology vs. Bayesianism as Statistics

This paper has argued for a restricted but consequential conclusion. It has not shown that every use of Bayes' theorem is misguided or that no tractable Bayesian procedure exists. It has argued, rather, that Bayesianism fails as a **universal, self-sufficient epistemology** for bounded agents in unrestricted, logically complex, open-world domains. Where Bayesian epistemology presents coherence, conditionalization, and evidential responsiveness as constitutive norms of rational belief, the paper has argued that these norms cannot be jointly satisfied, tractably approximated in an action-guiding way, or even generally verified by the agents to whom they are addressed.

The distinction matters because a familiar dialectical move has been to answer foundational criticism by pointing to the undeniable successes of Bayesian methods in statistics, machine learning, and scientific practice. Those successes are real. But they do not by themselves vindicate the stronger thesis this paper has targeted. Bayesian statistics and Bayesian epistemology are not the same project. The former is a family of computational techniques for inference inside restricted model classes. The latter is a claim about what rational agents *ought*, in general, to believe. Conflating the two obscures both what Bayesian methods genuinely achieve and where Bayesianism as a general epistemology breaks down.

### 9.1 What This Paper Has Established

The paper's first conclusion was that logical omniscience is not an optional embellishment to classical Bayesian coherence but a constitutive feature of it. If an agent's credences are to satisfy the probability axioms over a proposition space closed under Boolean operations, then the agent must respect tautologies, contradictions, entailments, and equivalences across that space. In easy domains this requirement can be hidden. In open-ended scientific reasoning it cannot.

The paper's second conclusion was that this is not merely a psychological inconvenience but a computational barrier. Exact Bayesian inference is intractable in general; approximate inference does not restore a universal escape; and the verification problem is itself hard. The no-escape theorem framed the point in normative terms: no polynomial-time procedure can in general secure exact global coherence, non-trivial responsiveness to evidence, and tractable execution across unrestricted logically rich inputs. Any apparent resolution comes by relaxing one of these demands: by allowing degeneracy, by accepting incoherence, or by moving back to idealized unbounded reasoners.

The third conclusion was synthetic. The catch-all collapse, the evidence individuation problem, and winner reversal are not three isolated pathologies. They are three ways in which logical omniscience failure propagates into the inputs and outputs of Bayesian updating. The catch-all likelihood becomes non-recoverable because open-world hypothesis spaces outrun bounded computation (Kaye 2026a). Evidence individuation becomes unstable because recognizing equivalence, dependence, or common-cause structure requires the very inferential resources the framework presupposes (Kaye 2026b). Winner reversal becomes possible because expanding the hypothesis space introduces redistributive choices that Bayesian norms alone do not determine (Kaye 2026c). The unification claim of the paper is that these are not separate gaps requiring separate ad hoc fixes; they are consequences of one root structural failure.

That diagnosis also clarifies the significance of the Bayesian defenses examined in Section 7. The strongest responses do not straightforwardly restore the original ambition. Idealization preserves the ideal only by making it non-self-applying to bounded agents. Fragmentation preserves tractability by sacrificing global closure. Garber-style enrichment preserves local maneuverability by adding metalinguistic resources not contained in the original formalism. Resource-rational Bayesianism preserves usefulness by indexing rationality to architecture, environment, and cost structure. Logical induction preserves a dynamic relation to logical uncertainty only by abandoning exact Bayesian coherence and conditionalization as the governing norms. Imprecise probabilities absorb the underdetermination charge by replacing the single credence function with a set, but this abandons the classical determinacy that made Bayesian epistemology distinctive while leaving the computational burden intact for each member of the set. The pattern is consistent across cases: what survives is never the original claim that Bayesian norms alone provide a complete logic of rational belief.

### 9.2 Bayesianism as Statistics

Once that pattern is clear, the epistemology/statistics distinction becomes unavoidable. Bayesian statistics works, when it works, because it operates inside domains that are already heavily structured. The model family is specified in advance, the hypothesis space is restricted, the likelihood function is defined, the evidence has already been individuated by an experimental or observational protocol, and the computational method is chosen to exploit tractable structure. In those settings, Bayesian methods are often excellent tools.

But their success there does not show that Bayesian epistemology succeeds as a universal theory of belief. On the contrary, it shows how much must be supplied *before* Bayesian machinery becomes well behaved. The restricted domains in which Bayesian statistics flourishes are precisely those in which the hard work of delimiting the model has already been done externally: choosing what possibilities count, what data count, what dependencies can be ignored, and what approximations are acceptable.

Gelman and Shalizi make this point from within Bayesian statistical practice itself. They argue that the most successful forms of Bayesian statistics fit better with a hypothetico-deductive picture than with Bayesian confirmation theory, and that model checking and model revision are crucial parts of the workflow even though they fall outside Bayesian confirmation theory proper (Gelman and Shalizi 2013, pp. 8, 10). This is exactly the distinction needed here. Bayesian statistics is powerful because it is embedded in a broader methodology of model construction, criticism, revision, and external validation. Its practical success therefore does not show that posterior updating, by itself, constitutes a complete epistemology. It shows that posterior updating can be one useful component inside a richer inferential practice.

This is why appeals to successful Bayesian applications do not answer the present critique. A Bayesian network for diagnosis, a hierarchical model for polling data, or a posterior predictive workflow for model comparison may be scientifically valuable. Nothing in this paper denies that. The point is that these successes occur under restrictions that are either stipulated by the problem or imported from outside Bayesian norms. They establish the usefulness of Bayesian methods *as statistics*. They do not establish that rational belief in general is exhausted by probabilistic coherence and conditionalization over an unrestricted proposition space.

#### Objection: If Bayesian methods work in practice, why is that not enough?

A natural objection is that this conclusion grants too much to the critics and too little to practitioners. If Bayesian methods are among the most successful inferential tools in contemporary science, perhaps practical success in structured applications is all the vindication we should reasonably demand.

#### Response

Practical success is strong evidence for practical usefulness, but it is not the same thing as vindication of a universal epistemology. The stronger Bayesian thesis was that Bayesian norms provide a general account of what rational agents should believe across the full range of theory choice and evidential complexity. That is the claim targeted here. Once successful Bayesian practice is understood to depend on externally fixed model classes, evidence schemas, and approximation standards, the universal thesis has already been given up. What remains may still be an important methodology, but it is no longer a self-sufficient logic of rational belief.

### 9.3 Bayesianism as Epistemology

The failure is therefore not that Bayesian reasoning is useless. It is that Bayesianism cannot do the epistemological job often assigned to it. John Earman described Bayesianism as the best available hope for a "comprehensive and unified treatment of induction, confirmation, and scientific inference," even while worrying about its "imperialistic ambitions" (Earman 1992, pp. 2, x). Jaynes, in a different register, presented probability theory as an extension of logic with general application to rational inference (Jaynes 2003, p. ix). These are ambitious claims. They treat Bayesianism not as one optional toolkit among others, but as the underlying rational form of scientific reasoning as such.

This paper's argument is that Bayesian epistemology cannot sustain that role as advertised. In the unrestricted domains where the ambition is most philosophically significant, the norms are too demanding for bounded agents. They require closure conditions agents cannot generally manage, inference procedures agents cannot generally execute, and verification standards agents cannot generally apply to themselves. Nor can the problem be dissolved by saying that bounded agents merely approximate the ideal, because the relevant approximation standards are themselves hostage to the same structural indeterminacies.

That point matters for the shape of the debate. The issue is whether coherence and conditionalization, on their own, can bear the philosophical weight placed on them by the "Bayesianism as logic of science" program. The argument of this paper is that they cannot. The norms do not determine their own hypothesis spaces, catch-all terms, evidence individuation rules, redistribution principles under space expansion, or tractable standards of self-monitoring. Every serious repair imports further structure. That imported structure may be legitimate, but once it does the real work, Bayesianism is no longer the complete epistemology it claimed to be.

This conclusion should be stated carefully. It does not show that Bayesian reasoning should never be used in science. It does not show that all probabilistic judgment is irrational. It does not show that every non-Bayesian epistemology automatically succeeds. It shows something more specific and, for that very reason, more defensible: Bayesianism loses its claim to universality, self-sufficiency, and completeness as a normative theory for bounded agents confronting open-ended scientific problems.

### 9.4 A Brief Forward Look

This also helps explain why non-Bayesian alternatives are not automatically touched by the same impossibility result. Popper's critical rationalism, for example, evaluates theories by how they fare under criticism and severe testing rather than by their place in a globally coherent probability distribution. Popper explicitly characterizes empirical testing as an attempt at refutation and rejects the project of assigning high probabilities to scientific theories as a substitute for truth (Popper 1963, p. 192). Because this framework does not require degrees of belief over Boolean-closed proposition spaces, it avoids the no-escape theorem developed here. That does not establish critical rationalism as the correct replacement epistemology. It shows only that the computational incoherence diagnosed in this paper is not a fate that every epistemology must share.

### 9.5 Closing

The contribution of this paper is therefore not merely another objection to Bayesian epistemology. It is to show that three apparently separate structural gaps are connected by a single underlying problem. The catch-all collapse, the evidence individuation problem, and winner reversal all arise because Bayesian epistemology presupposes a kind of logical control over hypothesis spaces, evidential structure, and credal relations that bounded agents do not possess. Once that root cause is visible, the pattern in the literature becomes easier to understand. The defenses do not converge on a restoration of the original theory. They converge on a family of retreats: to idealization, to restriction, to supplementation, or to engineering practice.

That is why the epistemology/statistics distinction is not a rhetorical afterthought but the paper's final philosophical upshot. Bayesian methods remain among the most powerful tools available for solving well-defined inferential problems inside structured domains. Bayesianism as a universal epistemology of science does not. Where the world is already packaged into a tractable model, Bayesian updating can be an excellent instrument. Where science confronts open-ended theory choice, unconceived alternatives, logically opaque evidence relations, and dynamically changing hypothesis spaces, the norms of Bayesian epistemology no longer determine a coherent path for bounded agents. No available defense restores what is lost without importing substantive resources from outside the theory itself.

The result is significant precisely because it is limited. Bayesian statistics survives. Bayesian epistemology, in its universal and self-sufficient form, does not.

### References

- Earman, John (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. Cambridge, MA: MIT Press.
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the practice of Bayesian statistics." *British Journal of Mathematical and Statistical Psychology* 66(1): 8--38. DOI: [10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x)
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
- Kaye, Max (2026a). "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Popper, Karl R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul.

