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
