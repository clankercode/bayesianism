# Future Idea: Computational Incoherence — Why No Tractable Agent Can Be Bayesian

## Status

- State: linked to active paper
- Paper: papers/computational-incoherence/paper

## Summary

Bayesian coherence requires logical omniscience: assigning probability 1 to every tautology, 0 to every contradiction, and respecting all logical entailments among propositions. No computationally bounded agent can be logically omniscient. Therefore, no bounded agent can be Bayesian. This paper argues that this is not merely a practical limitation but a structural impossibility — and that *any* polynomial-time approximation to Bayesian updating must sacrifice at least one core coherence property. We aim for a formal "no-escape theorem" showing that coherence, responsiveness to evidence, and computability are jointly unsatisfiable, and use this result to unify our three existing papers (catch-all collapse, evidence individuation, winner reversal) under a single computational umbrella. The catch-all likelihood is not merely unknown but *uncomputable* for bounded agents; evidence individuation is not merely underdetermined but requires *exactly the logical reasoning* bounded agents lack; and the verification of one's own coherence is itself intractable.

## Detailed Description

### The Core Argument

The argument proceeds in four stages, each building on established complexity results and connecting them to epistemological consequences that (to our knowledge) have not been drawn in the literature:

**Stage 1: Logical omniscience is constitutive, not aspirational.** The Dutch book arguments that justify probabilism assume the agent's credences satisfy the probability axioms over a space of propositions closed under Boolean operations. This closure condition *is* logical omniscience: respecting all logical relationships between propositions requires determining all logical consequences. As Christensen (2004, *Putting Logic in Its Place*, Oxford UP) acknowledges, probabilism requires anyone who knows the definition of pi to be certain of every digit of its decimal expansion. We make explicit what is usually left implicit: the axioms of probability, combined with the closure assumption, entail an agent whose belief state encodes the solution to arbitrarily hard logical problems.

**Stage 2: Tractable Bayesian inference is impossible in the general case.** Cooper (1990) proved that exact probabilistic inference in Bayesian networks is NP-hard. Dagum and Luby (1993) proved that *approximating* probabilistic inference is also NP-hard. Roth (1996) strengthened this to show that exact inference is #P-complete — as hard as counting satisfying assignments of Boolean formulae, which is believed to be far harder than NP. Kwisthout, Wareham, and van Rooij (2011) closed the last escape hatch by proving that the standard approximation strategies (bounded approximation, Monte Carlo estimation, structure restriction) do not restore tractability for unconstrained input domains. The headline result: you cannot save Bayesian norms by saying "agents approximately follow Bayes," because approximation is itself intractable.

**Stage 3: The no-escape theorem.** We aim to prove that no polynomial-time updating procedure can simultaneously satisfy three properties:
1. **Coherence**: Dutch-book immunity (credences satisfy the probability axioms)
2. **Responsiveness**: confirmation — the procedure can distinguish hypotheses that predict the evidence from those that do not (i.e., it is not trivially constant)
3. **Computability**: the procedure runs in polynomial time in the size of the evidence and hypothesis descriptions

The intuition: coherence requires tracking all logical relationships (super-polynomial in general), responsiveness requires actually computing likelihoods (at minimum NP-hard for Bayesian networks), and computability bounds the resources available. Any two can be satisfied at the expense of the third. Specifically:
- Coherence + computability → a degenerate "agent" that never updates (e.g., uniform distribution, ignoring evidence)
- Responsiveness + computability → an agent that updates but whose credences violate the probability axioms (susceptible to Dutch books)
- Coherence + responsiveness → the ideal Bayesian agent, which requires unbounded computation

This structure is analogous to impossibility results in distributed computing (e.g., the CAP theorem) and social choice (Arrow's theorem): a set of individually reasonable desiderata that are jointly unsatisfiable.

**Stage 4: Cascading indeterminacy.** We show that the computational impossibility infects every input to Bayes' theorem:
- **The hypothesis space** is open to expansion, and prior redistribution under expansion is unconstrained (our winner-reversal result), compounded by the inability to recognize logical relationships between new and old hypotheses
- **The catch-all likelihood** P(E|Hc) requires evaluating predictions of unconceived alternatives — not merely unknown but uncomputable, since determining logical consequences of arbitrary theories is undecidable in general
- **The evidence** E arrives un-individuated, and recognizing evidential equivalence or common-cause structure is itself a logical inference problem that bounded agents cannot always solve (our evidence individuation result)
- **The verification** of whether one's credences are coherent is itself intractable — a bounded agent cannot even *check* that she satisfies the norms she is supposed to follow

### Novel Contributions

The paper's novelty lies in several specific connections that appear unstated in the existing literature:

1. **Catch-all uncomputability.** The catch-all literature (Earman 1992, Shimony 1970, Fitelson 2001) focuses on the *content* problem — what does Hc predict? We add the *computational* problem: even if you had a finite list of all unconceived alternatives, computing P(E|Hc) would require determining the logical consequences of each — an unbounded computation. The catch-all likelihood is strictly harder to compute than standard likelihoods because it ranges over theories whose computational properties are unknown.

2. **Evidence individuation as logical omniscience failure.** No one (to our knowledge) has connected the evidence individuation problem specifically to logical omniscience. But the connection is direct: recognizing that "the patient has a fever of 102F" and "the patient's body temperature exceeds the 99th percentile" are the same evidence requires logical/mathematical reasoning. A logically omniscient agent would never double-count; the individuation problem *is* what logical omniscience failure looks like in the evidence space.

3. **Coherence verification impossibility.** This goes beyond Thorstad's (2025) complexity-coherence *trade-off*: it is not that coherence and complexity are in tension, but that a bounded agent cannot even *verify* whether her credences are coherent. Checking coherence requires checking all logical relationships in the proposition space — itself a super-polynomial task for expressive languages. This means the Dutch book argument loses its normative force: if you cannot check whether you are vulnerable to a Dutch book, the threat of a Dutch book cannot guide your reasoning.

4. **Unification of three papers.** Our catch-all collapse, evidence individuation, and winner reversal papers identify three apparently distinct failures of Bayesian epistemology. This paper shows they are all consequences of a single root cause: the failure of logical omniscience under computational constraints. The catch-all is uncomputable because logical consequences of unconceived theories are undecidable. Evidence is mis-individuated because equivalence-checking is a logical task. Winner reversal is unconstrained because recognizing relationships between new and old hypotheses requires logical inference the agent cannot perform.

### Engagement with Existing Defenses

We steelman and rebut the five strongest Bayesian responses to logical omniscience:

1. **Idealization defense** ("logical omniscience is like frictionless planes — a useful idealization"). Response: unlike frictionless planes, the distance from ideal is *unverifiable*. A physicist can measure friction; a bounded agent cannot measure her distance from coherence. And van Rooij et al. (2011) show the approximation route is blocked.

2. **Fragmentation (Elga and Rayo 2022)**. A single agent's state is represented by a family of credence functions, each associated with a "choice condition." Rationality requires logical *competence* but not logical omniscience. Response: this introduces new underdetermined parameters — the fragmentation structure, the "obvious inference" threshold — that play the same structural role as the catch-all likelihood. The framework cannot generate them internally. Moreover, the question of whether a given fragmentation is *adequate* (captures enough logical relationships) is itself a computational problem with no tractable solution.

3. **Garber-style enrichment (Garber 1983)**. Add metalinguistic propositions ("H entails E") and allow the agent to learn logical relations by conditionalization. Response: this enriches the language but relocates the problem. Which logical discoveries might the agent make? The space of potential logical discoveries is itself unbounded. And Garber-style solutions make the catch-all *worse*: the agent now needs P(E|Hc) but also needs to account for the possibility of discovering logical connections between evidence and unconceived theories — a second-order catch-all problem.

4. **Resource-rational analysis (Icard 2018; Lieder and Griffiths 2020)**. Bayesian norms are appropriate *given* resource constraints; rationality is the optimal use of limited cognitive resources. Response: this is a retreat from Bayesianism as *the* epistemology of science. If norms must be relativized to computational resources, they are no longer universal — they become engineering recommendations for agents with specific capabilities. Different agents with different resource profiles will have different "rational" credences for the same evidence, and there is no resource-independent fact about what the evidence supports.

5. **Logical induction (Garrabrant et al. 2016)**. A computable algorithm that assigns probabilities to logical sentences and is immune to exploitation by efficiently computable traders. Response: important theoretical contribution, but (a) the algorithm is computable but wildly inefficient — convergence has no polynomial bound, (b) it only delivers good credences in the limit, not at any finite time, and (c) it is not Bayesian: it replaces conditionalization with a market-based criterion. If the best computationally grounded alternative to Bayesianism is not Bayesian, that supports rather than undermines our thesis.

### Computational Demonstrations

We envision several concrete demonstrations:

1. **Bayesian network intractability.** Construct a family of Bayesian networks indexed by size parameter n where: (a) the "true" posterior can be computed (with exponential effort) for small n, (b) the posterior is provably #P-hard to compute for general n, and (c) standard approximation algorithms (MCMC, variational inference, belief propagation) produce demonstrably incoherent credences — e.g., P(A) + P(not-A) != 1, or P(A and B) > P(A). Show that the approximation error is not small or well-behaved but can be arbitrarily large depending on network structure.

2. **Evidence individuation under logical opacity.** Construct a scenario where two evidence descriptions are logically equivalent but recognizing the equivalence requires solving an NP-hard problem (e.g., determining whether two Boolean formulae are logically equivalent — a co-NP-complete problem). Show that an agent who treats them as distinct evidence double-counts and gets arbitrarily distorted posteriors, while an agent who correctly identifies them produces the right answer — but only by solving a hard problem.

3. **Catch-all uncomputability.** Construct a family of "theories" (computable functions) and show that computing P(E|Hc) — the probability of the evidence given "none of the named theories" — requires evaluating all unnamed computable functions on the evidence, which is an uncomputable task. Even restricting to polynomial-time theories, the task requires enumeration over an exponentially growing space.

4. **Coherence verification.** Construct a set of credences over a propositional language and show that checking whether they satisfy the probability axioms (i.e., whether they are coherent) is NP-hard in the number of propositions, using a reduction from SAT. The agent cannot even confirm her own rationality in polynomial time.

## Methodology

### Formal Analysis
- Define a computational model of "Bayesian updating" as a function from (prior, evidence, hypothesis space) to posterior, with explicit complexity parameters (number of hypotheses, evidence description length, logical depth of the hypothesis language)
- Prove the no-escape theorem by reduction from known intractability results (Cooper 1990, Dagum and Luby 1993, Roth 1996, Kwisthout et al. 2011)
- Formalize the verification impossibility as a reduction from SAT or #SAT to coherence-checking
- Formalize the catch-all uncomputability using results from computability theory (halting problem, Rice's theorem) applied to the space of computable theories

### Philosophical Argument
- Develop the cascading indeterminacy thesis: logical omniscience failure propagates through every input to Bayes' theorem
- Steelman and rebut the five defenses (fragmentation, Garber, resource-rationality, logical induction, idealization)
- Distinguish carefully between Bayesianism as *statistics* (a useful computational tool, not threatened by our argument) and Bayesianism as *epistemology* (a claim about rational belief, which is threatened)
- Engage with Aaronson (2011, "Why Philosophers Should Care About Computational Complexity") on the general relevance of complexity theory to philosophy

### Computational Demonstrations
- Python implementations of the four demos described above
- Publication-quality figures showing: intractability scaling, approximation error growth, double-counting divergence, coherence-violation rates
- All code and data in the repository for reproducibility

### Languages
- Typst for the paper (using the shared template)
- Python for computational demonstrations
- Possibly Lean 4 for any formally verified proofs if the no-escape theorem is clean enough

## Success Criteria

1. **A clear no-escape theorem** (or impossibility result) showing that coherence, responsiveness, and computability cannot be jointly satisfied — ideally a formal proof, but at minimum a rigorous argument grounded in established complexity results
2. **Novel connections** between logical omniscience and our three existing papers that are demonstrably absent from the existing literature: catch-all uncomputability, evidence individuation as logical failure, winner reversal under logical opacity
3. **Compelling computational demonstrations** that make the impossibility tangible and concrete rather than merely abstract
4. **Fair engagement with defenses**: the five Bayesian responses are steelmanned before being rebutted; the paper should be publishable in a philosophy of science journal and survive review by a sympathetic Bayesian
5. **Unification**: the paper should make clear how all three existing papers are special cases of a single computational failure, elevating the project from "three interesting critiques" to "a systematic demonstration that Bayesianism is computationally incoherent"

## Key Challenges / Open Questions

1. **The no-escape theorem formalization.** The three-way impossibility (coherence + responsiveness + computability) is the paper's centerpiece but also its hardest part. The existing intractability results (Cooper, Dagum-Luby, Roth, Kwisthout et al.) show that specific computational problems are hard; we need to show that the *combination of desiderata* is unsatisfiable. This requires careful formalization — the definitions of "coherence" and "responsiveness" in computational terms must be precise enough to support a proof but general enough to cover the Bayesian framework as actually used. Risk: we may end up with a result that is formally correct but whose connection to philosophical Bayesianism is contestable.

2. **The "so what?" objection.** A sophisticated Bayesian may respond: "We already knew this. Bayesian epistemology is a normative ideal, not a description of actual cognition. Your paper shows the ideal is computationally unreachable — but so is the moral ideal of perfect justice, and no one thinks that undermines moral philosophy." We need a sharp response: the disanalogy is that Bayesian epistemology claims to be *action-guiding* (it tells you what to believe), while moral ideals are typically understood as *aspirational*. An unreachable action-guiding norm is not a norm at all — it is a vacuous standard that every agent violates and no agent can improve toward (because she cannot even verify her distance from it).

3. **Scope limitation.** Our argument applies to Bayesianism over *logically complex* proposition spaces. For simple cases (coin flips, clinical trials with discrete outcomes), Bayesian inference is tractable and our objections do not apply. We must be honest about this: the critique targets Bayesianism *as a general epistemology of science* (where hypotheses are theories with complex logical structure), not Bayesianism *as a statistical method* (where the hypothesis space is simple and well-defined). The challenge is making this distinction clearly without appearing to concede too much.

4. **Relationship to Thorstad (2025).** Thorstad's complexity-coherence trade-off is the closest existing work to our thesis. We need to clearly differentiate: Thorstad frames the problem as a *trade-off* (you can have some coherence or some complexity, but not both); we frame it as an *impossibility* (you cannot even verify coherence, and the Dutch book argument therefore loses its normative force). If Thorstad's result already subsumes ours, the paper's contribution is diminished. Careful reading of Thorstad is essential.

5. **Garrabrant escape route.** Logical induction is the most technically sophisticated response to the logical omniscience problem. A referee might argue: "Garrabrant shows that a computable agent can be asymptotically coherent about logical facts — your impossibility is too strong." We must engage with the details: Garrabrant's agent (a) is not efficient, (b) is not Bayesian, and (c) achieves good credences only in the limit. If "being Bayesian" requires only limit coherence via a non-Bayesian mechanism, the label has lost its content.

6. **Formalization of "catch-all uncomputability."** The claim that P(E|Hc) is *uncomputable* (not merely unknown) needs careful statement. Technically, uncomputability applies to functions, not to single probability values. We need to show that no computable function can take an evidence description and a specification of the "named" hypotheses and output a value for P(E|Hc) that is guaranteed to be correct. This is plausible (it relates to Rice's theorem and the unsolvability of the halting problem for the space of all computable theories) but needs precise formulation.

7. **Is this one paper or two?** The formal no-escape theorem and the philosophical unification argument are somewhat independent. The formal result could be published in a computational complexity or AI venue; the philosophical argument in a philosophy of science journal. Combining them is more impactful but also riskier (formal audiences may not care about the philosophy; philosophical audiences may not follow the complexity theory). We should consider the target venue carefully.

## Connections to Existing Work

### Our Papers
- **Catch-All Collapse (Approach B):** The catch-all likelihood P(E|Hc) is shown to be arbitrary in the static case. This paper strengthens the result: P(E|Hc) is not merely arbitrary but *uncomputable*, because computing it requires determining logical consequences of unconceived alternatives. The computational angle closes the "if we knew what was in Hc, we could compute it" escape.
- **Evidence Individuation:** Evidence mis-individuation is shown to produce arbitrarily distorted posteriors. This paper identifies the *root cause*: individuation requires logical inference (recognizing equivalences, detecting common causes) that bounded agents cannot always perform. The individuation problem is *downstream* of logical omniscience failure.
- **Winner Reversal:** Prior redistribution under hypothesis-space expansion is unconstrained. This paper adds that a bounded agent may not even recognize when a new hypothesis is logically equivalent to, subsumed by, or inconsistent with existing hypotheses — creating additional pathways for incoherent reversal.

### External Literature
- **Cooper (1990), "The Computational Complexity of Probabilistic Inference Using Bayesian Belief Networks," *Artificial Intelligence* 42: 393--405.** Proved exact Bayesian inference is NP-hard. [ScienceDirect](https://www.sciencedirect.com/science/article/pii/000437029090060D)
- **Dagum and Luby (1993), "Approximating Probabilistic Inference in Bayesian Belief Networks Is NP-Hard," *Artificial Intelligence* 60: 141--153.** Proved approximate Bayesian inference is also NP-hard. [ScienceDirect](https://www.sciencedirect.com/science/article/pii/000437029390036B)
- **Roth (1996), "On the Hardness of Approximate Reasoning," *Artificial Intelligence* 82: 273--302.** Strengthened to #P-completeness.
- **Kwisthout, Wareham, and van Rooij (2011), "Bayesian Intractability Is Not an Ailment That Approximation Can Cure," *Cognitive Science* 35(5): 779--784.** Closed the approximation escape hatch. [PhilPapers](https://philpapers.org/rec/KWIBII)
- **van Rooij (2008), "The Tractable Cognition Thesis," *Cognitive Science* 32: 939--984.** Argues cognitive capacities are constrained by tractability; proposes the FPT-Cognition thesis. [Wiley](https://onlinelibrary.wiley.com/doi/full/10.1080/03640210801897856)
- **Artemov and Kuznets (2009), "Logical Omniscience as a Computational Complexity Problem," *Proceedings of TARK*.** Formalized the Logical Omniscience Test (LOT). [PDF](http://www.tark.org/proceedings/tark_jul6_09/p14-artemov.pdf)
- **Garrabrant et al. (2016), "Logical Induction," MIRI Technical Report.** Computable (but inefficient) algorithm for logical uncertainty via market-based criterion. [arXiv:1609.03543](https://arxiv.org/abs/1609.03543)
- **Elga and Rayo (2022), "Fragmentation and Logical Omniscience," *Nous* 56(3): 716--741.** Fragmented Bayesian decision theory; the strongest extant Bayesian defense. [PDF](https://www.princeton.edu/~adame/papers/flo/2021-05-23-fragmentation-and-logical-omniscience.pdf)
- **Thorstad (2025), "The Complexity--Coherence Trade-Off in Cognition," *Mind* 134(534): 422ff.** Formal trade-off between cognitive complexity and coherence. [Oxford Academic](https://academic.oup.com/mind/article/134/534/422/8115800)
- **Thorstad (2024), "Why Bounded Rationality (in Epistemology)?," *Philosophy and Phenomenological Research*.** Vindicatory epistemology for bounded agents. [Wiley](https://onlinelibrary.wiley.com/doi/full/10.1111/phpr.12978)
- **Icard (2018), "Bayes, Bounds, and Rational Analysis," *Philosophy of Science* 85(2): 171--190.** Resource-rational reframing of Bayesian norms. [PDF](https://web.stanford.edu/~icard/BBRA.pdf)
- **Lieder and Griffiths (2020), "Resource-Rational Analysis," *Behavioral and Brain Sciences* 43: e1.** Major framework for rationality under cognitive constraints. [Cambridge Core](https://www.cambridge.org/core/journals/behavioral-and-brain-sciences/article/resourcerational-analysis-understanding-human-cognition-as-the-optimal-use-of-limited-computational-resources/586866D9AD1D1EA7A1EECE217D392F4A)
- **Garber (1983), "Old Evidence and Logical Omniscience in Bayesian Confirmation Theory," in Earman (ed.), *Testing Scientific Theories*, U. Minnesota Press, pp. 99--131.** Classic Bayesian response via metalinguistic enrichment. [PDF](http://fitelson.org/probability/garber.pdf)
- **Hintikka (1975), "Impossible Possible Worlds Vindicated," *Journal of Philosophical Logic* 4(4): 475--484.** Origin of the logical omniscience problem.
- **Christensen (2004), *Putting Logic in Its Place*, Oxford UP.** Acknowledges that probabilism entails logical omniscience; does not resolve it.
- **Halpern and Pucella (2011), "Dealing with Logical Omniscience," *Artificial Intelligence* 175(1): 220--235.** Taxonomy of four approaches. [arXiv:cs/0702011](https://arxiv.org/abs/cs/0702011)
- **Bjerring and Skipper (2019), "A Dynamic Solution to the Problem of Logical Omniscience," *Journal of Philosophical Logic* 48(3): 501--521.** Dynamic impossible-worlds model for logically non-omniscient but competent agents. [Springer](https://link.springer.com/article/10.1007/s10992-018-9473-2)
- **Cherniak (1986), *Minimal Rationality*, MIT Press.** Foundational work on computational bounds and epistemic rationality.
- **Aaronson (2011), "Why Philosophers Should Care About Computational Complexity," *Computability: Turing, Goedel, Church, and Beyond*, MIT Press.** General argument for philosophical relevance of complexity theory. [arXiv:1108.1791](https://arxiv.org/abs/1108.1791)
- **Earman (1992), *Bayes or Bust?*, MIT Press.** Foundational Bayesian critique including catch-all discussion.
- **Titelbaum (2022), *Fundamentals of Bayesian Epistemology*, Vol. 2, Ch. 12, Oxford UP.** Textbook treatment of old evidence and logical omniscience.
- **Hawke, Ozgun, and Berto (2020), "The Fundamental Problem of Logical Omniscience," *Journal of Philosophical Logic*.** "Thick content" solution to logical omniscience.
- **Carnielli and Bueno-Soler (2025), "Where the Truth Lies: A Paraconsistent Approach to Bayesian Epistemology," *Studia Logica*.** Paraconsistent alternative to classical Bayesian framework.

## Estimated Complexity

**High.** This is the most ambitious of our future ideas.

- **Formal work (Sections 1--5):** 3--5 focused sessions. The no-escape theorem is the hardest part; if it resists clean formalization, we can fall back to a rigorous informal argument grounded in the established intractability results. Sections 1--4 (verification impossibility, catch-all uncomputability, individuation as logical failure) are high-feasibility — they connect existing results in novel ways without requiring new formal proofs.
- **Philosophical argument (Section 6--7):** 2--3 sessions. Steelmanning defenses and developing the Bayesianism-as-statistics vs. Bayesianism-as-epistemology distinction.
- **Computational demonstrations:** 2--3 sessions. Python implementations, figures, and verification.
- **Integration and polishing:** 1--2 sessions.

**Total estimate:** 8--13 focused sessions. The paper should be the capstone of the project, unifying the three existing papers into a single computational critique. It depends on having the catch-all, individuation, and winner-reversal papers completed or near-complete, as it references their results throughout.

**Priority:** Highest among future ideas. This paper (a) connects all three existing papers into a unified critique, (b) engages with a deep and active literature, (c) has genuine formal content (not just philosophical argument), and (d) the novel connections (catch-all + uncomputability, individuation + logical failure, verification impossibility) appear unstated in the literature.
