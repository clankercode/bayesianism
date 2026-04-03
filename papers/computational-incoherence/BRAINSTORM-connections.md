# Brainstorm: Unexpected Connections to Other Fields

**Paper:** Computational Incoherence: Why No Tractable Agent Can Be Bayesian  
**Date:** 2026-04-03  
**Purpose:** Identify cross-disciplinary connections that strengthen the paper and broaden its audience.

---

## 1. Arrow's Impossibility Theorem

### The Structural Parallel

Our no-escape theorem says: **Coherence + Responsiveness + Computability** cannot be jointly satisfied. Arrow's impossibility theorem (1951) says: **Unanimity + Non-dictatorship + Independence of Irrelevant Alternatives** cannot be jointly satisfied for social welfare functions over three or more alternatives. Both are "pick at most two" impossibility results where individually reasonable desiderata are jointly unsatisfiable.

The structural parallel runs deeper than surface analogy:

| Feature | Arrow's theorem | Our no-escape theorem |
|---------|----------------|----------------------|
| Domain | Social choice (aggregating preferences) | Epistemology (updating beliefs) |
| Desiderata | Unanimity, Non-dictatorship, IIA | Coherence, Responsiveness, Computability |
| "Degenerate" escape | Dictatorship (one person decides) | Degenerate agent (never updates) |
| "Incoherent" escape | Intransitive social preferences | Dutch-bookable credences |
| "Unbounded" escape | N/A (Arrow assumes finite agents) | Ideal Bayesian (unbounded computation) |
| Proved by | Reduction to structural impossibility | Reduction from known intractability results |

### How Deep Does It Go?

**Livson and Prokopenko (2025)** have recently published "Comparing and Contrasting Arrow's Impossibility Theorem and Godel's Incompleteness Theorem" (arXiv:2504.06589), which introduces a general mathematical object called a *Self-Reference System* and shows that impossibility in Arrow's sense and incompleteness in Godel's sense can be expressed in the same terms in a "general theory of incomputability." However, they note that the *mechanisms* generating Arrovian impossibility and Godelian incompleteness have subtle differences. This paper is directly relevant to ours: if Arrow and Godel can be unified under a common framework, our result -- which has Godelian overtones (Section 3 below) and Arrovian structure -- may fit into the same framework.

**Mihara (1997)** proved that adding a *computability* constraint to Arrow's setup makes things worse, not better: the only *computable* social welfare functions satisfying Unanimity and Independence are dictatorships. This is strikingly parallel to our result that adding computability to the Bayesian setup forces degeneracy. In both cases, computability acts as a constraint that collapses the space of acceptable procedures to trivial ones.

**Judgment aggregation (List and Pettit 2002)** extends Arrow's framework to the aggregation of logical judgments (propositions, not preferences). The *discursive dilemma* shows that aggregating individually consistent sets of judgments by majority vote can produce an inconsistent collective judgment -- if and only if the propositions are logically interconnected. This is directly relevant: our paper argues that logical interconnection (Boolean closure) is what makes Bayesian coherence intractable. The discursive dilemma shows that logical interconnection also makes *aggregation* of consistent judgments impossible. The common villain is the same: logical structure creates impossibilities that don't arise in logically simple domains.

### Assessment: Genuine Parallel, Not Just Branding

The Arrow analogy is **genuine and deep**, not just a rhetorical flourish. Key reasons:

1. Both results show that individually reasonable normative desiderata are jointly unsatisfiable.
2. Both admit the same escape structure: you can satisfy any two at the cost of the third, and each escape is "degenerate" in a recognizable sense.
3. The Mihara result shows that computability plays the same role in social choice that it plays in our epistemological setting -- as a constraint that forces triviality.
4. The Livson-Prokopenko framework suggests a formal unification may be possible.

**Recommendation:** Cite Arrow, Mihara, and List-Pettit in Section 4.7 (comparison with other impossibility results). Frame the parallel carefully: we are not claiming a formal equivalence, but rather that our result belongs to a *family* of impossibility theorems where normative desiderata conflict with structural or computational constraints. This family includes Arrow (social choice), CAP (distributed systems), Sen's liberal paradox, and the Mundell-Fleming trilemma (international economics). The recurrence of "pick two of three" results across domains suggests a deep structural pattern.

### Key References
- Arrow, K. (1951). *Social Choice and Individual Values*. Wiley.
- [Arrow's Impossibility Theorem -- Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/arrows-theorem/)
- Livson, O. and Prokopenko, M. (2025). "Comparing and Contrasting Arrow's Impossibility Theorem and Godel's Incompleteness Theorem." [arXiv:2504.06589](https://arxiv.org/abs/2504.06589)
- Mihara, H.R. (1997). "Arrow's Theorem and Turing Computability." *Economic Theory* 10(2): 257--276.
- List, C. and Pettit, P. (2002). "Aggregating Sets of Judgments: An Impossibility Result." *Synthese* 140: 207--235.
- [Belief Merging and Judgment Aggregation -- Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/belief-merging/)

---

## 2. CAP Theorem

### The Structural Parallel

The CAP theorem (Brewer 2000, Gilbert and Lynch 2002) states that in a distributed data store, you can achieve at most two of three guarantees: **Consistency** (all nodes see the same data), **Availability** (every request gets a response), **Partition tolerance** (the system operates despite network failures).

Our no-escape theorem: you can achieve at most two of three: **Coherence** (Dutch-book immunity), **Responsiveness** (non-trivial updating), **Computability** (polynomial-time execution).

The mapping is suggestive:

| CAP | Our theorem | Analogy |
|-----|-------------|---------|
| Consistency | Coherence | Both require global agreement (across nodes / across propositions) |
| Availability | Responsiveness | Both require the system to *do something useful* (respond to queries / respond to evidence) |
| Partition tolerance | Computability | Both constrain the *mechanism* (network failures force local computation / bounded resources force polynomial time) |

### How Deep Does It Go?

The analogy is **structural but not formal**. The CAP theorem is proved under specific assumptions about asynchronous networks and message-passing; our result is about computational complexity of logical inference. The *mechanism* of impossibility differs:

- CAP: impossibility arises from *communication delays* between distributed nodes.
- Ours: impossibility arises from *computational intractability* of logical inference.

However, there is a deeper connection worth noting: both results are about **local-global consistency failures**. In CAP, local nodes can be individually consistent but globally inconsistent under partition. In our setting, an agent can maintain local coherence (over a small set of propositions) but not global coherence (over the Boolean closure of all propositions). This local-global tension is the same structural phenomenon that Abramsky and Brandenburger (2011) formalize in their sheaf-theoretic treatment of quantum contextuality (see Section 7 below).

The CAP theorem has also been extended to a "blockchain trilemma" (Buterin: decentralization + security + scalability -- pick two) and the Mundell-Fleming "impossible trinity" in international economics (fixed exchange rate + free capital flow + independent monetary policy -- pick two). The recurrence of this pattern across domains strengthens the rhetorical force of our result, even if the formal connections are loose.

### Assessment: Useful Analogy, Not a Formal Connection

The CAP analogy is **rhetorically powerful** but **formally superficial**. It works well for a LessWrong audience (many of whom know distributed systems) and provides a memorable framing. But we should not claim a deep formal connection, because the impossibility mechanisms differ. Use it in Section 4.7 as a *structural analogy*, alongside Arrow and the Mundell-Fleming trilemma, to show that "pick two of three" impossibilities recur across domains.

**A deeper version of the analogy** may be available through the sheaf-theoretic lens (see Section 7): if Bayesian coherence can be cast as a *global section* requirement over a presheaf of local credence assignments, then the impossibility of extending local consistency to global consistency would be a genuine formal parallel to both CAP and quantum contextuality.

### Key References
- Brewer, E. (2000). "Towards Robust Distributed Systems." *PODC Keynote*.
- Gilbert, S. and Lynch, N. (2002). "Brewer's Conjecture and the Feasibility of Consistent, Available, Partition-Tolerant Web Services." *ACM SIGACT News* 33(2): 51--59.
- [CAP Theorem -- Wikipedia](https://en.wikipedia.org/wiki/CAP_theorem)
- [Impossible Trinity -- Wikipedia](https://en.wikipedia.org/wiki/Impossible_trinity) (Mundell-Fleming trilemma)

---

## 3. Godel's Incompleteness Theorems

### The Parallel

Our verification impossibility corollary says: a bounded agent cannot verify whether her own credences are coherent, because checking coherence requires checking all logical relationships in the proposition space -- a super-polynomial task. Godel's second incompleteness theorem says: a sufficiently powerful consistent formal system cannot prove its own consistency.

Both results concern **self-verification failures**: a system that cannot confirm its own correctness. The parallel:

| Feature | Godel's second theorem | Our verification impossibility |
|---------|----------------------|-------------------------------|
| System | Formal axiomatic system (e.g., PA) | Bayesian agent's credence function |
| Property | Consistency | Coherence (probabilistic consistency) |
| Self-verification | System cannot prove its own consistency | Agent cannot verify her own coherence |
| Mechanism | Self-referential Godel sentence | Reduction from SAT to coherence-checking |
| Escape | Use a stronger system (but that system can't verify itself) | Use more computation (but that's what we lack) |

### How Deep Does It Go?

The analogy is **suggestive but not exact**, and we must be careful not to overplay it. Key differences:

1. **Mechanism differs.** Godel's result uses self-reference and diagonalization. Ours uses computational complexity reductions. The impossibilities arise from fundamentally different sources (logical self-reference vs. computational intractability).

2. **Scope differs.** Godel's result is *absolute*: no consistent sufficiently powerful system can prove its own consistency, regardless of computational resources. Ours is *resource-relative*: an agent with unbounded computation *could* verify coherence; the impossibility is for polynomial-time agents. This makes our result weaker in one sense (it's about bounded agents, not all agents) but arguably more practically relevant (since all real agents are bounded).

3. **The "stronger system" escape.** For Godel, you can prove the consistency of PA in a stronger system (e.g., ZFC), but ZFC can't prove its own consistency. For us, you could verify coherence with more computation, but that computation is itself super-polynomial. The regress is analogous but not identical.

However, the **Livson-Prokopenko (2025)** paper mentioned in Section 1 introduces a "Self-Reference System" framework that unifies Arrow and Godel. If our result also fits this framework (which seems plausible, given the self-verification structure), there may be a genuine formal connection to Godel after all -- mediated not by direct self-reference but by the abstract structure of impossibility.

### The Epistemological Consequences Paper

Notably, there is a paper on "Epistemological Consequences of the Incompleteness Theorems" (arXiv:1602.03390) that explores what Godel's theorems imply for epistemology more broadly. This is worth reading for our purposes, as it may have already drawn some of the connections we want to make.

### The Lucas-Penrose Angle (and Why to Avoid It)

Penrose (1994, *Shadows of the Mind*) argued that Godel's theorems show human mathematical insight is non-computable, implying that minds transcend Turing machines. This argument is widely rejected by experts in mathematics, computer science, and philosophy. We should **explicitly distance ourselves from the Lucas-Penrose argument**. Our claim is not that minds are non-computable; it is that Bayesian coherence requires computational resources that bounded agents lack. This is a claim about the norms (they're too demanding), not about the agents (they're secretly super-Turing).

### Assessment: Genuine Resonance, Handle With Care

The Godel parallel is **genuine but requires careful handling**. The self-verification failure is a real structural similarity. But:
- Do not claim our result is "a Godel theorem for epistemology" -- it isn't, because the mechanisms differ.
- Do not invoke the Lucas-Penrose argument -- it's both wrong and irrelevant.
- Do cite the Livson-Prokopenko framework as evidence that impossibility results across domains may share abstract structure.
- Frame the parallel as: "Just as Godel showed that sufficiently powerful formal systems cannot verify their own consistency, we show that bounded agents cannot verify their own coherence. The analogy is structural, not formal, but it highlights a recurring theme: self-verification is harder than it looks."

### Key References
- Godel, K. (1931). "Uber formal unentscheidbare Satze der *Principia Mathematica* und verwandter Systeme I." *Monatshefte fur Mathematik und Physik* 38: 173--198.
- [Godel's Incompleteness Theorems -- Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/entries/goedel-incompleteness/)
- Livson, O. and Prokopenko, M. (2025). [arXiv:2504.06589](https://arxiv.org/abs/2504.06589)
- [Epistemological Consequences of the Incompleteness Theorems](https://arxiv.org/pdf/1602.03390)
- Penrose, R. (1994). *Shadows of the Mind*. Oxford UP. (Cite to distance ourselves.)
- [Lucas-Penrose Argument -- Internet Encyclopedia of Philosophy](https://iep.utm.edu/lp-argue/)

---

## 4. Computational Learning Theory (PAC Learning and No-Free-Lunch)

### The Parallel

Computational learning theory has its own impossibility results that resonate with ours:

**No-Free-Lunch (NFL) Theorem** (Wolpert and Macready 1997; Shalev-Shwartz and Ben-David 2014): No learning algorithm performs better than random guessing when averaged over *all* possible target functions. Any learner that excels on one class of problems must fail on another. Learning is impossible without restricting the hypothesis class -- i.e., without an *inductive bias*.

**PAC Learnability** (Valiant 1984): A concept class is PAC-learnable iff it has finite VC dimension. Without this structural restriction, no polynomial-time learner can succeed.

The parallel to our paper is striking:

| Learning theory | Our result |
|----------------|-----------|
| Learning requires restricting the hypothesis class (inductive bias) | Bayesian inference requires restricting the proposition space (tractable structure) |
| No algorithm learns all concept classes (NFL) | No algorithm maintains coherence over all proposition spaces |
| PAC learning requires finite VC dimension | Tractable Bayesian inference requires restricted network structure (e.g., tree-width) |
| The bias must come from outside the data | The restriction must come from outside the Bayesian framework |

### The Deeper Connection: Priors as Inductive Biases

The NFL theorem has been interpreted as a formalization of Hume's problem of induction: no purely data-driven procedure can succeed without assumptions that go beyond the data. This is precisely what Bayesian epistemology tries to handle with *priors*. But the NFL result shows that the choice of prior (= inductive bias) is not itself justifiable by Bayesian means -- it must be imported from outside. This connects to our catch-all collapse result: the prior over unconceived alternatives is not determinable within the Bayesian framework.

More specifically, as noted in the philosophical literature on NFL theorems (Sterkenburg 2021, "The No-Free-Lunch Theorems of Supervised Learning," *Synthese*), the NFL results "can be seen as versions of the first, deductive, horn of the fork that constitutes Hume's original argument against a justification for induction." The connection to our paper: we show that even *with* a prior, the updating procedure is intractable. NFL shows that *without* the right prior, no learning is possible. Together, these results pinch Bayesianism from both sides.

### PAC-Bayes Bounds

PAC-Bayes bounds (McAllester 1999; Catoni 2007) provide generalization guarantees for Bayesian-style learners. They express a tradeoff between empirical accuracy and the divergence of the posterior from the prior. This is relevant because PAC-Bayes shows what *can* be proved about Bayesian-like procedures under computational constraints -- but the bounds themselves require structural assumptions (i.i.d. data, bounded loss) that epistemological Bayesianism does not guarantee.

Icard (2018, "Bayes, Bounds, and Rational Analysis") explicitly connects PAC-style bounds to epistemological questions, proposing that we "rethink the role of Bayesian methods in rational analysis" and "adopt an independently motivated notion of rationality appropriate for computationally bounded agents." Our paper can cite Icard as an ally who recognizes the problem but whose solution (resource-rationality) we argue is a retreat from Bayesianism's universality claim.

### Assessment: Strong Connection, Underexploited in Philosophy

The connection between our results and computational learning theory is **strong and genuine**. The NFL theorem and our result are both about the limits of what computable procedures can achieve without external assumptions. The connection through Hume's problem of induction provides philosophical depth.

**Recommendation:** Add a paragraph or subsection connecting our result to NFL theorems in Section 3 or Section 8. Frame it as: "Computational learning theory has independently discovered that learning -- like Bayesian updating -- requires structural restrictions that cannot be justified within the framework itself. Our no-escape theorem is the epistemological analogue of the no-free-lunch theorem: both show that normatively desirable properties require external assumptions that the framework cannot generate."

### Key References
- Wolpert, D.H. and Macready, W.G. (1997). "No Free Lunch Theorems for Optimization." *IEEE Trans. Evolutionary Computation* 1(1): 67--82.
- Shalev-Shwartz, S. and Ben-David, S. (2014). *Understanding Machine Learning*. Cambridge UP.
- Valiant, L. (1984). "A Theory of the Learnable." *Communications of the ACM* 27(11): 1134--1142.
- Sterkenburg, T.F. (2021). ["The No-Free-Lunch Theorems of Supervised Learning."](https://link.springer.com/article/10.1007/s11229-021-03233-1) *Synthese* 199: 9979--10015.
- Icard, T.F. (2018). ["Bayes, Bounds, and Rational Analysis."](https://web.stanford.edu/~icard/BBRA.pdf) *Philosophy of Science* 85(2): 171--190.
- [The No Free Lunch Theorem, Kolmogorov Complexity, and Inductive Biases](https://arxiv.org/abs/2304.05366) (Goldblum et al. 2024)

---

## 5. Critical Rationalism, Critical Fallibilism, and Popper/Deutsch

### The Popperian Critique of Bayesian Epistemology

Karl Popper and David Miller (1983) published "A Proof of the Impossibility of Inductive Probability" in *Nature*, arguing that the "inductive component" of probabilistic support is always counter-supported by the evidence. While this specific argument has been contested (Eells 1988, Jeffrey 1984), the broader Popperian position remains influential: science proceeds by *conjecture and refutation*, not by probabilistic updating. Theories are not "probable" -- they are either refuted or not-yet-refuted.

David Deutsch, in *The Beginning of Infinity* (2011) and his podcast appearance "Against Bayesianism" (Walker 2022), extends this critique. Key Deutsch arguments:

1. **Bayesianism is crypto-inductivism.** Assigning probabilities to theories and updating on evidence is just induction in formal dress. But induction is false (Hume), and we don't actually use it (Popper).

2. **The credit assignment problem.** "In Bayesianism you never know whether your credence for the integrity of the experiment should be reduced or your credence for the theory should be reduced. Bayesian epistemology doesn't give a criterion for which of those to choose." This is strikingly close to our evidence individuation problem.

3. **Explanation over probability.** Science proceeds by seeking good *explanations*, not by updating credences. When a rival theory is refuted, it becomes a *bad explanation* -- not a low-probability hypothesis.

4. **Universality of computation.** Deutsch emphasizes that brains are universal computers, and what matters is the *software* (ideas, explanations) not the *hardware* (computational speed). This aligns with our argument that computational constraints are not mere implementation details but structural features of any bounded reasoner.

### Critical Fallibilism (CF)

Critical Fallibilism, developed by Elliot Temple, builds on Popper's critical rationalism and Deutsch's work. Key CF claims relevant to our paper:

1. **Binary epistemology.** Ideas are evaluated as refuted or non-refuted -- not on a spectrum of probability. There are no "degrees of belief." Act when you have exactly one non-refuted option and no criticism of proceeding. This directly contradicts Bayesian epistemology's core commitment to credences.

2. **Knowledge grows by conjecture and criticism.** Not by probabilistic updating. You propose ideas, subject them to criticism, and reject ideas with decisive refutations. The process is *qualitative* (is there a refutation or not?) rather than *quantitative* (what is the posterior probability?).

3. **Bayesianism is justificationism.** CF argues that Bayesianism is a form of justificationism -- the view that beliefs must be justified (here, by having high probability). CF, following Popper, rejects justificationism entirely: no belief is ever justified; what matters is whether it has survived criticism.

4. **Priors are arbitrary.** CF argues that Bayesian priors are "arbitrary assumptions made up in advance before any intelligent thinking happens." This connects to our catch-all collapse result: the prior over unconceived alternatives is not determinable within the Bayesian framework.

### Does Our Result Provide Formal Backing for CF/Popperian Epistemology?

This is the central question, and the answer is nuanced:

**Yes, in the following sense:**

1. **CF says you can't justify beliefs with probabilities -- we show you can't even compute the probabilities coherently.** Our result provides a *new, independent* argument against Bayesian epistemology from a completely different angle. CF argues on philosophical grounds that probabilistic justification is misguided; we show on computational grounds that it is intractable. The convergence of two independent critiques (philosophical and computational) strengthens both. If Bayesianism fails both as a philosophy of knowledge (CF's argument) *and* as a computational procedure (our argument), the case against it becomes much harder to dismiss.

2. **CF says science proceeds by conjecture and criticism, not updating -- our result shows updating is intractable.** This is convergent evidence from orthogonal directions. CF's argument is about what scientists *actually do* and what epistemic progress *actually requires* (good explanations). Our argument is about what a computational procedure *can* do. The fact that the procedure Bayesianism prescribes is computationally unrealizable strengthens the CF claim that it's also epistemologically wrong.

3. **CF's binary epistemology is computationally tractable in a way Bayesian epistemology is not.** Evaluating whether an idea has a decisive refutation is (in many cases) a simpler computational task than maintaining a coherent probability distribution over all propositions. This is not a proof that CF is computationally adequate -- CF could have its own computational problems -- but it does mean CF is not *automatically* subject to our no-escape theorem, because it doesn't require coherent credences.

**No, in the following sense:**

1. **Our result does not prove CF is correct.** Showing that Bayesianism fails computationally does not establish that conjecture-and-criticism is the right alternative. There could be other alternatives (error statistics, inference to the best explanation, etc.). Our paper is a critique of Bayesianism, not a vindication of any particular replacement.

2. **The "proves too much" risk.** If our computational impossibility result defeats *all* epistemologies that require maintaining belief states over complex proposition spaces, then it defeats CF too (insofar as CF requires tracking which ideas have been refuted). We must be careful to show that our result targets Bayesianism's *specific* commitment to probabilistic coherence, not the general activity of rational belief revision.

3. **CF's claim that ideas have zero or nonzero refutations is itself a simplification.** In practice, the question of whether a criticism is "decisive" may be just as hard as assigning probabilities. Temple acknowledges this is resolved by philosophical discussion, but this may face its own tractability concerns.

### What Would CF Say About Our Three Structural Gaps?

1. **Catch-all collapse.** CF would say: of course P(E|Hc) is indeterminate -- the catch-all is a relic of the justificationist framework. A critical rationalist doesn't need P(E|Hc) because she doesn't assign probabilities to theories at all. She asks: "Does the evidence refute the theory?" not "How probable is the theory given the evidence?" Our result (that the catch-all is not just indeterminate but *uncomputable*) strengthens this: even in principle, the Bayesian framework cannot fill this gap.

2. **Evidence individuation.** CF/Deutsch's "credit assignment problem" is essentially the same issue: Bayesianism provides no principled way to decide how evidence bears on theories. CF's alternative is that evidence is interpreted through *explanations*, and the quality of an explanation determines how evidence is individuated. This is not a formal solution, but it avoids the specific problem we identify (that individuation requires logical omniscience) because CF doesn't require maintaining a coherent probability distribution.

3. **Winner reversal.** CF would say: winner reversal shows that Bayesian rankings are fragile -- adding hypotheses can reverse which theory "wins." But on the CF view, theories don't "win" by having the highest probability; they are retained because they have no known refutations. Adding a new hypothesis doesn't reverse the refutation status of existing hypotheses (unless it provides a new criticism of them). The winner-reversal problem is an artifact of the probabilistic framework, not of science.

### The Popper-Miller Theorem as a Precedent

Popper and Miller (1983) attempted a formal proof that probabilistic support cannot be inductive. While their specific argument has been contested, it established a precedent for using formal/mathematical results to critique Bayesian epistemology. Our paper continues this tradition with stronger tools (computational complexity theory rather than probability calculus). We should cite Popper-Miller as a precedent and note that our argument is more robust: it does not depend on a specific decomposition of probabilistic support (the point on which Popper-Miller was contested) but on well-established computational complexity results.

### Assessment: Strong Alignment, but Maintain Independence

Our result *is* convergent evidence for the CF/Popperian position, coming from a completely different direction (computational complexity rather than philosophy of science). This is valuable precisely because it's independent: a critic cannot dismiss both the philosophical argument and the computational argument with the same objection.

**Recommendation:** 
- In Section 9 (Conclusion), note that our result is *consistent with* Popperian and CF epistemology -- science proceeds by conjecture and criticism, and this is not subject to our impossibility result because it doesn't require probabilistic coherence.
- Cite Deutsch's "Against Bayesianism" podcast and *Beginning of Infinity* as complementary philosophical critiques.
- Cite the Popper-Miller theorem as a precedent for formal anti-Bayesian arguments.
- Do NOT make the paper dependent on CF or Popper -- the computational argument should stand on its own. The connection to CF is a *bonus*, not the core contribution.
- Frame it as: "Our computational result is independent of, but convergent with, the longstanding Popperian critique of Bayesian epistemology. Where Popper argued philosophically that science does not proceed by probabilistic updating, we show computationally that it *cannot* -- at least not in the way Bayesian epistemology prescribes."

### Key References
- Popper, K. and Miller, D. (1983). ["A Proof of the Impossibility of Inductive Probability."](https://www.nature.com/articles/302687a0) *Nature* 302: 687--688.
- Eells, E. (1988). "On the Alleged Impossibility of Inductive Probability." In Fetzer, J.H. (ed.), *Probability and Causality*.
- Deutsch, D. (2011). *The Beginning of Infinity*. Allen Lane / Viking.
- Deutsch, D. (2022). ["Against Bayesianism."](https://josephnoelwalker.com/139-david-deutsch/) The Joe Walker Podcast, Episode 139.
- Temple, E. ["Uncertainty and Binary Epistemology."](https://criticalfallibilism.com/uncertainty-and-binary-epistemology/) Critical Fallibilism.
- Temple, E. ["Critical Fallibilism."](https://criticalfallibilism.com/) (main site)
- Warny, C. (2023). ["Taking Bayesianism Seriously."](https://cwarny.medium.com/taking-bayesianism-seriously-8440a2a16a9b) Medium.
- Ngo, R. (2024). ["Why I'm Not a Bayesian."](https://www.mindthefuture.info/p/why-im-not-a-bayesian) Mind the Future.
- [Bayesian Epistemology vs Popper](https://www.lesswrong.com/posts/YewDsZEMryWTv5Fxf/bayesian-epistemology-vs-popper) -- LessWrong discussion.

---

## 6. Philosophy of Mathematics and Objections to Computational Arguments

### The Church-Turing Thesis Question

Our argument relies on computational complexity theory, which presupposes that the relevant model of computation is the Turing machine (or equivalent). The Church-Turing thesis states that every *effective* computation can be carried out by a Turing machine. If this thesis is wrong -- if minds are *hypercomputational* -- then our argument would not apply to human reasoners.

**The objection:** "Your impossibility result assumes agents are Turing-computable. But perhaps human cognition involves non-computable processes (Penrose 1994). If so, the intractability results don't apply."

**Our response (multi-layered):**

1. **The Church-Turing thesis is overwhelmingly supported.** No known physical process computes a non-Turing-computable function. The Penrose-Lucas argument (that Godel's theorem shows minds are non-computable) is rejected by the overwhelming majority of experts in mathematics, computer science, and philosophy. As Russell and Norvig note, the argument "rests on an appeal to intuition that humans can somehow perform superhuman feats of mathematical insight."

2. **Even hypercomputation doesn't help with NP-hardness.** The intractability results we cite (Cooper 1990, Dagum & Luby 1993, etc.) show that Bayesian inference is NP-hard. Even a hypercomputer that could solve the halting problem would still face NP-hard problems (unless the hypercomputation gives access to an NP oracle, which no proposed physical hypercomputer does). Complexity hardness is a *relative* notion: even powerful machines face hard problems relative to their capabilities.

3. **The argument applies to any finite agent.** Our result does not require the Church-Turing thesis in its full generality. It requires only that the agent has *finite* computational resources -- any finite bound will do. Even if the agent has access to exotic computational resources (quantum computers, etc.), polynomial-time quantum computing (BQP) is believed not to contain NP, so the intractability results still apply.

4. **The Bayesian framework itself assumes computability.** The standard formulation of Bayesian epistemology assumes the agent can perform the computations required by Bayes' theorem. If the agent is a hypercomputer, we'd need a hypercomputational version of Bayesian epistemology -- which doesn't exist and would face its own foundational problems.

### The "Wrong Level" Objection

**The objection:** "Epistemological norms operate at the level of reasons and rationality, not at the level of computation. Computational complexity is an *implementation* detail. You can't refute a normative theory with an empirical/computational observation."

**Our response:**

1. **Aaronson (2011) directly addresses this.** In "Why Philosophers Should Care About Computational Complexity," he argues that the distinction between computability and efficiency is philosophically significant, not merely practical. "One would be wrong" to assume that "once we know something is computable, how efficiently it can be computed is a practical question with little further philosophical importance."

2. **Norms must be followable.** A normative theory that prescribes actions no agent can perform is not merely aspirational -- it is vacuous. This is the difference between "Be perfectly just" (aspirational: you can approximate and measure your distance) and "Be Bayesian coherent" (vacuous: you cannot approximate, measure distance, or even verify compliance). The computational critique is not about implementation -- it's about the *logical structure* of the norm.

3. **The Duhem-Quine parallel.** The Duhem-Quine thesis says that scientific hypotheses cannot be tested in isolation because they confront evidence only as part of a network of auxiliary assumptions. Bayesians claim they can handle this: prior probabilities across the network absorb the Duhem-Quine problem. But our result shows that *maintaining* those prior probabilities coherently across a complex network of propositions is itself intractable. The Bayesian "solution" to Duhem-Quine assumes the very logical omniscience that Duhem-Quine is supposed to challenge. This is a philosophical objection, not merely a computational one.

### The "Special Cases" Objection

**The objection:** "Your result applies to worst-case inputs. Real scientific reasoning involves structured hypothesis spaces where Bayesian inference is tractable (e.g., Bayesian networks with bounded treewidth)."

**Our response:** 
- We concede this explicitly (see PLAN.md). For simple cases (coin flips, clinical trials), Bayesian inference is tractable.
- But Bayesian *epistemology* claims generality -- it claims to be *the* logic of rational belief for all domains, including theory choice in physics, biology, and other domains with logically complex hypothesis spaces.
- Our critique targets this universality claim. If Bayesianism only works for tractable special cases, it is a useful *statistical tool*, not a *general epistemology*.

### Assessment: These Objections Are Answerable

The philosophical objections to using computational complexity arguments in epistemology are serious but answerable. The key move is distinguishing between:
- Bayesian *statistics* (a computational tool for well-defined problems -- not threatened by our argument)
- Bayesian *epistemology* (a normative theory of rational belief in general -- threatened by our argument)

**Recommendation:** Address the Church-Turing objection briefly in Section 3 (intractability results) and the "wrong level" objection in Section 1 (introduction), citing Aaronson. Address the "special cases" objection in Section 7 (defenses) or Section 9 (conclusion).

### Key References
- Aaronson, S. (2011). ["Why Philosophers Should Care About Computational Complexity."](https://arxiv.org/abs/1108.1791) In *Computability: Turing, Godel, Church, and Beyond*, MIT Press.
- Piccinini, G. (2007). ["Computationalism, the Church-Turing Thesis, and the Church-Turing Fallacy."](https://link.springer.com/article/10.1007/s11229-005-0194-z) *Synthese* 154(1): 97--120.
- Copeland, B.J. ["The Church-Turing Thesis."](https://plato.stanford.edu/entries/church-turing/) Stanford Encyclopedia of Philosophy.
- Penrose, R. (1994). *Shadows of the Mind*. Oxford UP. (Cite to rebut.)
- [Lucas-Penrose Argument -- Internet Encyclopedia of Philosophy](https://iep.utm.edu/lp-argue/) (Cite to rebut.)

---

## 7. Bonus: Sheaf-Theoretic Contextuality (Abramsky-Brandenburger)

### An Unexpected Connection

This is perhaps the most unexpected and potentially deepest connection. Abramsky and Brandenburger (2011) developed a sheaf-theoretic framework for quantum contextuality and non-locality. Their key insight: contextuality -- the impossibility of assigning consistent values across all measurement contexts simultaneously -- corresponds exactly to the *obstruction to the existence of global sections* in a presheaf of local probability distributions.

In plain terms: you can have *locally* consistent probability assignments (over small sets of propositions/measurements) that cannot be extended to a *globally* consistent assignment (over all propositions/measurements). Contextuality is precisely this local-global failure.

### The Parallel to Bayesian Coherence

Our paper argues that a bounded agent can maintain *local* coherence (over a small set of propositions) but cannot guarantee *global* coherence (over the Boolean closure of all propositions). This is exactly a local-global consistency failure -- the same structure that Abramsky-Brandenburger identify in quantum contextuality.

The parallel:

| Feature | Quantum contextuality | Bayesian coherence failure |
|---------|----------------------|---------------------------|
| Local consistency | Joint distribution exists for each measurement context | Credences are coherent over each small set of propositions |
| Global consistency | Joint distribution exists for all measurements simultaneously | Credences are coherent over all propositions simultaneously |
| Obstruction | Quantum mechanics forbids global consistency (contextuality) | Computational intractability forbids global consistency (our result) |
| Formal tool | Obstructions to global sections of a presheaf | Reductions from NP-hard problems |
| The "villain" | Incompatible measurement bases | Logical interconnections between propositions |

### Why This Matters

If this parallel can be made formal, it would:

1. **Provide a unified mathematical framework** for our impossibility result, connecting it to a well-developed and prestigious branch of mathematical physics.
2. **Explain why the CAP analogy works**: CAP, quantum contextuality, and our result are all instances of the same abstract phenomenon (local consistency doesn't imply global consistency).
3. **Open connections to topological and categorical methods** in logic and computer science, potentially enabling new formal results.
4. **Surprise and delight readers** who would not expect a connection between quantum foundations and Bayesian epistemology.

Interestingly, there is a blog post by Levin Hornischer titled "The No-Free-Lunch Theorem and Sheaf-Contextuality" that explores connections between NFL theorems and Abramsky-Brandenburger contextuality, suggesting that the links between learning theory, contextuality, and our epistemological results may be even deeper than initially apparent.

### Feasibility

Making this connection formal would require:
- Defining a presheaf of local credence assignments (over subsets of the proposition space)
- Showing that global coherence = existence of a global section
- Showing that the intractability of extending local coherence to global coherence corresponds to a specific type of obstruction

This is a research project in itself and may be too ambitious for this paper. But even noting the structural parallel (without formal proof) would be novel and attention-grabbing.

### Assessment: High Risk, High Reward

This connection is **speculative but potentially transformative**. If it works, it provides a deep mathematical framework that unifies our result with quantum contextuality, the CAP theorem, and NFL theorems. If it doesn't work (the formal details don't go through), it's still a suggestive analogy worth noting.

**Recommendation:** Mention this briefly in Section 4.7 (comparison with other impossibility results) as a "direction for future work." Do not attempt to prove the formal connection in this paper -- it's too ambitious and could delay publication. But flag it as a tantalizing possibility.

### Key References
- Abramsky, S. and Brandenburger, A. (2011). ["The Sheaf-Theoretic Structure of Non-Locality and Contextuality."](https://arxiv.org/abs/1102.0264) *New Journal of Physics* 13: 113036.
- Abramsky, S. and Hardy, L. (2012). "Logical Bell Inequalities." *Physical Review A* 85(6): 062114.
- [Hornischer, L. (2024). "The No-Free-Lunch Theorem and Sheaf-Contextuality."](https://levinhornischer.github.io/blog/2024/no_free_lunch/) Blog post.

---

## 8. Synthesis: A Family of Impossibility Results

### The Recurring Pattern

Across domains, we find impossibility theorems with the structure "three desirable properties, any two achievable, all three impossible":

| Domain | Property A | Property B | Property C | Source |
|--------|-----------|-----------|-----------|--------|
| Social choice | Unanimity | Non-dictatorship | IIA | Arrow (1951) |
| Distributed systems | Consistency | Availability | Partition tolerance | Brewer (2000) |
| International economics | Fixed exchange rate | Free capital flow | Independent monetary policy | Mundell-Fleming (1960s) |
| Social choice + logic | Individual consistency | Collective consistency | Independence | List-Pettit (2002) |
| Bayesian epistemology | Coherence | Responsiveness | Computability | **Our result** |
| Social choice + computability | Unanimity | Non-dictatorship | Computability | Mihara (1997) |
| Blockchain | Decentralization | Security | Scalability | Buterin (~2017) |
| Quantum mechanics | Local consistency | Global consistency | Non-contextuality | Bell/Kochen-Specker |

### What Unifies Them?

At the most abstract level, these results share a common structure: **individually reasonable local properties cannot be maintained globally under structural constraints.** The "constraint" varies (IIA, partition tolerance, computability, non-contextuality), but the pattern is the same.

The Livson-Prokopenko "Self-Reference System" framework, Abramsky-Brandenburger's sheaf-theoretic approach, and the general theory of obstructions to global sections may provide formal tools for unifying these results. This is a research program, not a single paper's contribution, but our paper can *position itself* within this family.

### Rhetorical Value

For a LessWrong audience, the pattern is rhetorically powerful: "Just as you can't have consistency + availability + partition tolerance in a distributed system, you can't have coherence + responsiveness + computability in an epistemic agent." For a philosophy audience, the Arrow and List-Pettit parallels are more natural. For a CS audience, the NFL and PAC connections resonate. Having *all* of these in the paper's orbit makes it appeal to multiple audiences.

### Recommendation for the Paper

In Section 4.7 (comparison with other impossibility results), present a table like the one above and briefly discuss:
1. Arrow's theorem (the closest structural parallel, with Mihara's computability extension)
2. CAP theorem (familiar to technical audiences, structural analogy)
3. Quantum contextuality (local-global failure, deepest formal parallel)
4. NFL theorems (computational learning theory, convergent impossibility)

Note that these are structural analogies with varying degrees of formal depth, and flag the sheaf-theoretic framework as a possible formal unification. Cite Livson-Prokopenko for the Arrow-Godel connection.

---

## 9. Summary of Recommendations

| Connection | Depth | Use in paper | Risk |
|-----------|-------|-------------|------|
| Arrow's theorem | Deep (formal parallel + Mihara extension) | Section 4.7, primary comparison | Low -- well-grounded |
| CAP theorem | Structural (analogy only) | Section 4.7, secondary comparison | Low -- clearly flagged as analogy |
| Godel's theorems | Genuine (self-verification) but mechanism differs | Section 4.6 or 4.7, careful framing | Medium -- easy to overstate |
| NFL / PAC learning | Strong (convergent impossibility) | Section 3 or 8, paragraph | Low -- well-grounded |
| Critical rationalism / CF | Convergent evidence from independent angle | Section 9, conclusion | Medium -- don't make paper dependent on it |
| Church-Turing objection | Answerable objection, not connection | Section 3 or 7, brief discussion | Low -- standard response available |
| Sheaf-theoretic contextuality | Speculative but potentially transformative | Section 4.7, future work | High -- don't overcommit |

### Priority Ordering for Inclusion

1. **Arrow + Mihara** -- most natural and deepest; include as primary comparison
2. **NFL / Learning theory** -- strong convergent result; include substantively
3. **Critical rationalism / CF** -- independence makes it rhetorically powerful; include in conclusion
4. **CAP theorem** -- familiar to target audience; include as secondary analogy
5. **Godel** -- resonant but easy to overstate; include with explicit caveats
6. **Sheaf-theoretic contextuality** -- future work only; mention briefly
7. **Church-Turing objection** -- preempt the objection briefly

---

## 10. Critical Fallibilism: Detailed Analysis

### CF's Core Epistemological Claims

Critical Fallibilism (Temple) makes the following claims that intersect with our paper:

1. **Ideas are evaluated by decisive criticism, not by probability.** An idea either has a known, unresolved refutation or it doesn't. There are no degrees of goodness, strength, or probability. This is a *binary* epistemology: refuted or non-refuted.

2. **Knowledge grows by conjecture and criticism.** This is Popper's core insight, extended by Deutsch and refined by Temple. You propose a conjecture, subject it to criticism, and discard it if a decisive refutation is found. The process is evolutionary (variation + selection) not Bayesian (prior + evidence = posterior).

3. **Bayesianism is justificationism.** CF argues that Bayesian epistemology tries to *justify* beliefs by showing they have high probability. But justificationism fails: you cannot justify the prior, you cannot justify the choice of evidence space, and (our contribution) you cannot even *compute* the posterior coherently. The search for justified belief is a dead end.

4. **The prior is unjustifiable.** CF specifically targets the Bayesian prior as an arbitrary, unjustified starting point. Our catch-all collapse result formalizes this: the prior over unconceived alternatives is not determinable within the framework. CF would say this is not surprising -- the prior was always a fig leaf for the absence of genuine epistemological content.

5. **Uncertainty is not quantifiable in general.** CF acknowledges uncertainty but denies it can be represented as a number (probability) except in special cases (dice, sampling). This aligns with our result: the probabilities that Bayesianism requires are not just uncertain but *uncomputable* in general.

### How Our Three Structural Gaps Map to CF

| Our structural gap | CF diagnosis | Our computational result | Combined force |
|-------------------|-------------|------------------------|----------------|
| **Catch-all collapse** | The catch-all is an artifact of the justificationist attempt to assign probabilities to all theories, including unconceived ones. CF doesn't need it. | P(E\|Hc) is uncomputable. | Even if you accepted the Bayesian framework, you couldn't fill this gap computationally. |
| **Evidence individuation** | Evidence is interpreted through explanations, not probability distributions. The "same evidence" question is resolved by the explanatory context. | Individuation requires logical omniscience. | The Bayesian framework cannot individuate evidence without the logical omniscience it presupposes. |
| **Winner reversal** | Theories don't "win" by having highest probability. A theory is retained because it has no refutation, and this status doesn't change when new theories are added (unless they provide new criticisms). | Prior redistribution is unconstrained. | The Bayesian framework produces different "winners" depending on arbitrary choices about prior redistribution. |

### Does Our Result Formally Back CF?

**Three levels of backing:**

**Level 1: Negative backing (strongest).** Our result shows that the Bayesian alternative to CF *fails*. If Bayesian epistemology is computationally incoherent, then the main rival to CF/Popperian epistemology is eliminated -- or at least significantly weakened. This is not a proof that CF is correct, but it removes the primary competitor. (Analogous to how disproving geocentrism doesn't prove heliocentrism, but it narrows the field.)

**Level 2: Convergent evidence (moderate).** CF and our paper arrive at the same conclusion (Bayesian epistemology is inadequate) from completely independent premises. CF argues philosophically that science doesn't work by probabilistic updating. We show computationally that it *can't* work that way. When two independent lines of argument converge on the same conclusion, both are strengthened. This is especially powerful because a Bayesian defender would need to rebut *both* the philosophical argument (Popper/Deutsch/Temple) and the computational argument (our paper) -- and the rebuttals would have to be different, since the arguments are independent.

**Level 3: Explanatory fit (suggestive).** CF's account of knowledge growth (conjecture + criticism) is *not subject to* our impossibility result, because it doesn't require probabilistic coherence, doesn't need catch-all likelihoods, and doesn't depend on evidence individuation in the Bayesian sense. This means CF is not merely *consistent with* our result -- it is *immune to it* in a way that Bayesian epistemology is not. This provides a reason to prefer CF-style epistemology: it avoids the computational pitfalls we identify.

**But note the caveat:** CF could have its own computational problems that we haven't identified. For instance, determining whether a criticism is "decisive" may be computationally hard in complex domains. The question of whether an idea has "zero refutations" depends on whether you've found all relevant criticisms -- itself a search problem with no guaranteed termination. We should be honest about this.

### Deutsch's "Against Bayesianism" and Our Paper

Deutsch's specific objections align with our results in striking ways:

1. **Credit assignment.** Deutsch says Bayesianism can't tell you whether to reduce credence in the experiment or the theory. Our evidence individuation paper shows this formally: how you individuate the evidence determines the posterior, and the framework provides no principled way to make this choice.

2. **Fixed hypothesis space.** Deutsch argues Bayesianism treats the hypothesis space as given. Our winner-reversal paper shows that expanding the hypothesis space can reverse which theory "wins," and no Bayesian principle constrains the expansion.

3. **Lack of creativity.** Deutsch argues Bayesianism is a mechanical process that can't generate new explanations. Our catch-all collapse result shows that the space of "unconceived alternatives" (precisely the space where creative conjecture operates) is computationally inaccessible to Bayesian reasoning.

4. **Universality.** Deutsch emphasizes the universality of computation and the importance of explanations. Our result shows that Bayesianism's *claim* to universality (the logic of all rational belief) is computationally self-undermining: the very universality of the proposition space makes coherence intractable.

### Recommendation for the Paper

Include a subsection in the conclusion (Section 9) titled something like "Convergence with Non-Bayesian Epistemologies." Argue:

1. Our computational result is independent of the Popperian/CF critique but convergent with it.
2. CF-style epistemology is not subject to our no-escape theorem because it doesn't require probabilistic coherence.
3. The catch-all, individuation, and winner-reversal gaps correspond to features that CF-style epistemology handles differently (through conjecture and criticism rather than probability assignment).
4. We are not endorsing CF or Popperian epistemology as a package -- the paper is a critique of Bayesianism, not a defense of alternatives. But the existence of a viable alternative that sidesteps our impossibility result makes the critique more pointed.

Do NOT make CF/Popper the paper's thesis or primary audience. The paper should stand as a self-contained critique of Bayesian epistemology. The CF connection is a *bonus* that strengthens the paper for readers sympathetic to Popper/Deutsch/Temple and provides a natural "so what?" answer: if not Bayesianism, then what? CF-style epistemology is at least *not computationally incoherent in the way Bayesianism is.*

### Key References (CF-specific)
- Temple, E. ["Critical Fallibilism."](https://criticalfallibilism.com/)
- Temple, E. ["Uncertainty and Binary Epistemology."](https://criticalfallibilism.com/uncertainty-and-binary-epistemology/)
- Temple, E. ["Academic Literature for Multi-Factor Decision Making."](https://criticalfallibilism.com/academic-literature-for-multi-factor-decision-making/)
- Popper, K. (1963). *Conjectures and Refutations*. Routledge.
- Popper, K. and Miller, D. (1983). "A Proof of the Impossibility of Inductive Probability." *Nature* 302: 687--688.
- Deutsch, D. (2011). *The Beginning of Infinity*. Allen Lane.
- Deutsch, D. (2022). ["Against Bayesianism."](https://josephnoelwalker.com/139-david-deutsch/) Podcast episode.
- Stanford, P.K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford UP.
