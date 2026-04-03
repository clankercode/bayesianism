# Research Report: Logical Omniscience and Bayesian Inconsistency

**Date**: 2026-04-03  
**Researcher**: Claude Opus 4.6 (subagent)  
**Status**: Exploratory research report

---

## 1. The Standard Formulation

### What Logical Omniscience Requires

Bayesian epistemology, grounded in probabilism, requires that a rational agent's credences satisfy the probability axioms. This entails three forms of logical omniscience:

1. **Tautology certainty**: The agent assigns probability 1 to every logical and mathematical truth. Since a logical truth is true in all possibilities, the Sum-to-One and Additivity axioms force P(T) = 1 for any tautology T.

2. **Contradiction certainty**: The agent assigns probability 0 to every logical falsehood, since a contradiction is true in no possibilities.

3. **Closure under entailment**: If A logically entails B, then P(B) >= P(A). More broadly, the agent's credences respect all logical relationships between propositions.

The problem is immediate: no finite agent can determine all logical consequences of their beliefs. As Artemov and Kuznets put it, agents modeled by major modal logics of knowledge and belief are logically omniscient in the sense that verifying whether "F is known" requires finding a proof of F, and in standard epistemic logics there is no bound on the complexity of that proof relative to the assertion (Artemov and Kuznets, "Logical Omniscience as a Computational Complexity Problem," *Proceedings of TARK*, 2009).

### Why It Is Problematic

The problem is not merely that humans fail to meet this standard. The deeper issue is that logical omniscience is *constitutive* of Bayesian coherence. The Dutch book arguments that justify probabilism assume it: if an agent's credences violate the probability axioms, she is vulnerable to a Dutch book. But checking whether one's credences violate the axioms *requires* checking all logical relationships -- itself a computationally unbounded task. A bounded agent cannot even verify whether she is coherent, let alone achieve coherence.

Christensen (2004, *Putting Logic in Its Place*, Oxford University Press) acknowledges this frankly: on his view, rationality requires anyone who knows the definition of pi to be certain of every digit of its decimal expansion, since each digit is a logical consequence of the definition. He recognizes this is impossible for any human but does not develop the implications.

---

## 2. The Strongest Existing Critiques and Solutions

### 2.1 The Classic Source: Hintikka on Impossible Possible Worlds

Hintikka (1975) first identified the problem in the context of epistemic logic: the standard possible-worlds semantics forces agents to know all logical consequences of their knowledge, since every epistemically accessible world is logically consistent. His proposed solution -- allowing "impossible possible worlds" that contain hidden contradictions -- opened the field but raised its own problems: how should impossible worlds be constrained to give adequate models of belief?

**Key source**: Hintikka, J. (1975). "Impossible Possible Worlds Vindicated." *Journal of Philosophical Logic* 4(4): 475--484.

### 2.2 Garber's Solution to Old Evidence

The old evidence problem (Glymour, 1980) shows that a logically omniscient Bayesian cannot be confirmed by evidence she already knows. If P(E) = 1 (because E is already known), then P(H | E) = P(H) for all H -- no confirmation occurs. Yet scientists clearly *are* confirmed by pre-existing evidence (Einstein's general relativity was confirmed by the already-known perihelion of Mercury).

Garber's solution: allow agents to conditionalize on the *discovery* that H entails E, treating "H implies E" as a contingent proposition rather than a logical certainty. This effectively drops logical omniscience for the agent and allows learning logical relationships to count as genuine updating.

**Key source**: Garber, D. (1983). "Old Evidence and Logical Omniscience in Bayesian Confirmation Theory." In Earman (ed.), *Testing Scientific Theories*, University of Minnesota Press, pp. 99--131. [PDF](http://fitelson.org/probability/garber.pdf)

**Limitations of Garber's approach**: Garber-style solutions require enriching the language with metalinguistic propositions about entailment. This creates a tension: the framework needs a principled account of *which* logical relations the agent has discovered, introducing a new underdetermined parameter (the agent's logical competence profile) that plays a role analogous to the prior -- it must be specified exogenously, and different specifications yield different posteriors.

**Recent development**: Hartmann and Fitelson ("A New Garber-Style Solution to the Problem of Old Evidence," *Philosophy of Science*, 2015) and Sprenger ("Inductive Explanation and Garber-Style Solutions to the Problem of Old Evidence," *Synthese*, 2019) extend Garber's approach to inductive (not merely deductive) relationships between hypotheses and evidence.

### 2.3 Halpern's Taxonomy of Approaches

Halpern and Pucella (2007, "Dealing with Logical Omniscience," *Proceedings of TARK*; expanded version in *Artificial Intelligence*, 2011) systematically compare four approaches to modeling logically non-omniscient agents:

1. **Syntactic approach**: Represent beliefs as sets of sentences rather than sets of worlds.
2. **Awareness**: Agents can only reason about propositions they are *aware* of.
3. **Algorithmic knowledge**: An agent knows F if there exists an algorithm in their repertoire that outputs F.
4. **Impossible possible worlds**: Allow epistemically accessible worlds that violate classical logic.

Halpern shows that adding *probabilities* to the language allows finer distinctions between these approaches -- they are not always equivalent when credences are involved. This is directly relevant to Bayesian epistemology: different solutions to logical omniscience yield different probabilistic structures.

**Key source**: Halpern, J.Y. and Pucella, R. (2011). "Dealing with Logical Omniscience: Expressiveness and Pragmatics." *Artificial Intelligence* 175(1): 220--235. [arXiv:cs/0702011](https://arxiv.org/abs/cs/0702011)

### 2.4 The Computational Complexity Approach (Artemov)

Artemov and Kuznets (2009) formalize logical omniscience as a complexity problem. Their *Logical Omniscience Test* (LOT): an epistemic system E is *not* logically omniscient if for any valid knowledge assertion "F is known," a proof of F in E can be found in polynomial time in the size of the assertion.

Result: agents represented by standard modal logics of knowledge (S5, S4, KD45) *are* logically omniscient under LOT, while agents in justification logic systems *are not*. This gives a precise, formal criterion for when logical omniscience is a genuine problem.

**Key source**: Artemov, S. and Kuznets, R. (2009). "Logical Omniscience as a Computational Complexity Problem." *Proceedings of the 12th Conference on Theoretical Aspects of Rationality and Knowledge (TARK)*. [PDF](http://www.tark.org/proceedings/tark_jul6_09/p14-artemov.pdf)

### 2.5 Fragmentation (Elga and Rayo)

Elga and Rayo (2022, "Fragmentation and Logical Omniscience," *Nous* 56(3): 716--741) develop a "fragmented" Bayesian decision theory. A single agent's state of mind is represented by a *family* of credence functions, each associated with a distinct "choice condition." Rationality requires logical *competence* (the ability to perform obvious inferences) and *unification* (gradual integration of one's belief fragments), but not logical omniscience.

This is arguably the most sophisticated Bayesian defense: it preserves the normative core of probabilism while weakening the logical omniscience requirement. However, it introduces new underdetermined parameters: how "fragmented" is the agent? What counts as an "obvious" inference? These are structural analogues of the problems we have identified elsewhere.

**Key source**: Elga, A. and Rayo, A. (2022). "Fragmentation and Logical Omniscience." *Nous* 56(3): 716--741. [PDF](https://www.princeton.edu/~adame/papers/flo/2021-05-23-fragmentation-and-logical-omniscience.pdf)

### 2.6 The Intractability Results (van Rooij, Kwisthout, Wareham)

Kwisthout, Wareham, and van Rooij (2011, "Bayesian Intractability Is Not an Ailment That Approximation Can Cure") prove that most forms of *approximating* Bayesian inference are computationally intractable (NP-hard) for unconstrained input domains -- not just exact Bayesian computation. This blocks the standard escape route: you cannot save Bayesian norms by saying "well, agents approximately follow Bayes."

**Key source**: Kwisthout, J., Wareham, T., and van Rooij, I. (2011). "Bayesian Intractability Is Not an Ailment That Approximation Can Cure." *Cognitive Science* 35(5): 779--784. [PhilPapers](https://philpapers.org/rec/KWIBII)

### 2.7 Thorstad on Bounded Rationality and the Coherence-Complexity Trade-Off

Thorstad (2024, "Why Bounded Rationality (in Epistemology)?," *Philosophy and Phenomenological Research*) argues that bounds matter to rational cognition, and that vindicatory epistemology shows violations of probabilistic coherence can result from *boundedly rational* deliberation -- agents violate coherence because they are deliberating as rationally as possible given their constraints.

His companion paper (2025, "The Complexity--Coherence Trade-Off in Cognition," *Mind* 134(534): 422ff.) proves there is a *systematic* trade-off: feasible strategies for increasing cognitive complexity along three dimensions come at the expense of heightened vulnerability to incoherence. Bounded agents cannot simultaneously be complex reasoners and fully coherent.

**Key sources**:
- Thorstad, D. (2024). "Why Bounded Rationality (in Epistemology)?." *Philosophy and Phenomenological Research*. [Wiley](https://onlinelibrary.wiley.com/doi/full/10.1111/phpr.12978)
- Thorstad, D. (2025). "The Complexity--Coherence Trade-Off in Cognition." *Mind* 134(534): 422--. [Oxford Academic](https://academic.oup.com/mind/article/134/534/422/8115800)

### 2.8 Garrabrant's Logical Induction (MIRI, 2016)

Garrabrant et al. (2016) developed *logical induction*, a computable (but inefficient) algorithm that assigns probabilities to logical sentences in a way that outpaces deduction. The criterion: a market is a logical inductor if no efficiently computable trader can exploit it. This is a "no Dutch book" criterion adapted for logical uncertainty.

The framework is important because it shows that *something* can be done about logical uncertainty within a broadly Bayesian spirit, but at substantial cost: the algorithm is computable but not efficient, and it only converges in the limit. It does not resolve the problem for finite agents making decisions now.

**Key source**: Garrabrant, S., Benson-Tilsen, T., Critch, A., Soares, N., and Taylor, J. (2016). "Logical Induction." [MIRI Technical Report](https://intelligence.org/files/LogicalInductionAbridged.pdf). [LessWrong discussion](https://www.lesswrong.com/posts/y5GftLezdozEHdXkL/an-intuitive-guide-to-garrabrant-induction)

### 2.9 Icard on Bayes, Bounds, and Rational Analysis

Icard (2018, "Bayes, Bounds, and Rational Analysis," *Philosophy of Science*) proposes rethinking the role of Bayesian methods in rational analysis: rather than treating Bayesian inference as the normative standard that agents should approximate, we should adopt a notion of rationality appropriate for computationally bounded agents and explore conditions under which approximately Bayesian agents *would be* rational. This is a retreat from Bayesian norms as universal, repositioning them as one tool among many.

**Key source**: Icard, T.F. (2018). "Bayes, Bounds, and Rational Analysis." *Philosophy of Science* 85(2): 171--190. [PDF](https://web.stanford.edu/~icard/BBRA.pdf)

---

## 3. Connections to Our Existing Results

### 3.1 Logical Omniscience and the Catch-All Collapse

This is the strongest connection and a genuinely novel angle. Our catch-all collapse paper shows that P(E | H_c) -- the likelihood of the evidence given the catch-all hypothesis -- is irreducibly arbitrary because H_c ranges over unconceived theories whose predictions are unknowable. Logical omniscience deepens this problem in two ways:

**First**, even if the agent *could* enumerate all unconceived alternatives (which she cannot), computing P(E | H_c) would require determining the logical consequences of each alternative -- an unbounded computation. The catch-all likelihood is not merely unknown but *uncomputable* for a bounded agent, even in principle with a finite list of alternatives.

**Second**, Garber-style solutions to the old evidence problem make logical omniscience *worse* for the catch-all. If the agent can learn new logical relations ("H entails E"), then the space of propositions she might condition on expands to include logical discoveries about unconceived theories. The catch-all must absorb not only the predictions of unconceived theories but also *as-yet-undiscovered logical relationships* between known evidence and those theories. This is a second-order catch-all problem: the agent needs P(E | H_c) but also needs to account for the possibility of discovering logical connections she has not yet made.

### 3.2 Logical Omniscience and Evidence Individuation

Our evidence individuation paper shows that Bayesian updating presupposes evidence arrives pre-individuated, yet the framework provides no internal procedure for deciding whether two observations are "the same" evidence. Logical omniscience interacts with this directly:

**Recognizing evidential equivalence is a logical task.** Determining that "the patient has a fever of 102F" and "the patient's body temperature exceeds the 99th percentile" are the same evidence requires logical/mathematical reasoning. A logically non-omniscient agent may fail to recognize this, leading to double-counting. But a logically omniscient agent would not need evidence individuation rules because she would automatically recognize all logical relationships. The evidence individuation problem is *caused* by the failure of logical omniscience -- it is what happens when the framework's actual prerequisite (logical omniscience) is relaxed without providing a replacement.

**Recognizing independence is also a logical task.** Our fragility result shows that treating correlated observations as independent produces arbitrarily distorted posteriors. Detecting correlation between observations requires reasoning about their causal structure, which involves logical inference about the generative model. A bounded agent cannot always perform this inference.

### 3.3 Logical Omniscience and Winner Reversal

The connection here is more indirect but still present. Our winner reversal paper shows that adding hypotheses can reverse which original hypothesis wins. A logically omniscient agent would instantly recognize all relationships between new and old hypotheses, including logical subsumption and equivalence. A bounded agent, upon encountering a new hypothesis, may not realize it is a special case of an existing hypothesis, or that it is logically inconsistent with evidence already processed. This creates additional pathways for incoherent winner reversal that a logically omniscient agent would avoid.

---

## 4. Assessment of Novelty

### What Is Well-Covered

- The basic problem of logical omniscience (Hintikka, 1975 onward) -- thoroughly explored
- The old evidence problem and Garber-style solutions -- extensively debated
- Computational intractability of Bayesian inference (van Rooij et al., 2011) -- well established
- Fragmentation approaches (Elga and Rayo, 2022) -- recent and sophisticated
- The complexity-coherence trade-off (Thorstad, 2025) -- cutting edge

### What Is Genuinely Novel

The following angles appear underexplored or novel in the literature:

1. **The uncomputable catch-all**: No one (to my knowledge) has connected the logical omniscience problem specifically to the catch-all likelihood P(E | H_c). The catch-all literature (Earman, Fitelson, Shimony) focuses on the *content* problem (what does H_c predict?) rather than the *computational* problem (even if you knew what H_c contained, could you compute its predictions?). Our catch-all collapse result + logical omniscience = a strengthened impossibility: the catch-all likelihood is not just unknown but *uncomputable in principle* for bounded agents.

2. **Evidence individuation as a logical omniscience failure**: The connection between evidence individuation and logical omniscience appears unstated in the literature. Individuation requires logical reasoning (recognizing equivalences, detecting common causes), so the individuation problem is *downstream* of logical omniscience failure. This unifies two apparently separate Bayesian problems.

3. **The coherence verification impossibility**: If checking whether one's credences are coherent requires unbounded logical reasoning (because coherence means satisfying the probability axioms over all logical relationships), then no bounded agent can *verify* her own coherence. This is stronger than saying she cannot *achieve* coherence -- she cannot even *check* it. This connects to Thorstad's complexity-coherence trade-off but goes further: it is not merely a trade-off but a verification impossibility.

4. **The cascading indeterminacy thesis**: Combining our three papers with logical omniscience yields a picture where *every input* to Bayes' theorem is underdetermined for bounded agents: the hypothesis space (winner reversal), the catch-all likelihood (catch-all collapse + uncomputability), the evidence (individuation + logical omniscience), and the logical relationships between them. This is not incremental critique but systemic failure.

---

## 5. What Would a Strong Bayesian Defense Look Like?

The strongest Bayesian responses to logical omniscience, in order of sophistication:

1. **Idealization defense**: Logical omniscience is an idealization, like frictionless planes. Real agents approximate it. *Our response*: Van Rooij et al. show even approximation is intractable. And unlike frictionless planes, the distance from ideal is *unverifiable*.

2. **Fragmentation (Elga-Rayo)**: Replace one credence function with many fragments. *Our response*: This introduces new underdetermined parameters (fragmentation structure, what counts as "obvious" inference) that play the same structural role as the catch-all likelihood -- exogenous inputs the framework cannot generate.

3. **Garber-style enrichment**: Add metalinguistic propositions. *Our response*: This makes the language richer but does not solve the problem -- it relocates it to the question of which logical discoveries the agent might make.

4. **Resource-rational analysis (Icard, Lieder-Griffiths)**: Bayesian norms are appropriate given resource constraints. *Our response*: This is a retreat from Bayesianism as a universal epistemology. If the norms must be relativized to computational resources, they are no longer *the* logic of science but *a* tool for agents with specific capabilities.

5. **Logical induction (Garrabrant)**: A computable criterion for logical uncertainty. *Our response*: Important theoretical contribution, but (a) the algorithm is not efficient, (b) it converges only in the limit, and (c) it is not Bayesian -- it replaces Bayesian updating with a market-based criterion.

---

## 6. Concrete Proposal: "The Computational Incoherence of Bayesian Agents"

### Title (working)
**"Computational Incoherence: Why No Tractable Agent Can Be Bayesian"**

### Core Thesis
We argue that logical omniscience is not a peripheral idealization but a load-bearing assumption, and that its failure creates cascading incoherence across every component of Bayesian inference. Specifically:

1. **Verification impossibility**: A bounded agent cannot verify whether her credences satisfy the probability axioms, because checking coherence requires unbounded logical reasoning. (Connects to Artemov's LOT and Thorstad's complexity-coherence trade-off, but frames the problem as an *impossibility* rather than a *trade-off*.)

2. **Catch-all uncomputability**: The catch-all likelihood P(E | H_c) is not merely unknown but uncomputable for bounded agents, because computing it requires determining the logical consequences of every unconceived alternative. (Novel: connects our catch-all collapse to the logical omniscience literature.)

3. **Individuation as logical failure**: Evidence individuation failures are downstream of logical omniscience failure. Recognizing that two evidence descriptions are equivalent, or that two observations share a common cause, requires logical inference that bounded agents cannot always perform. (Novel: unifies our evidence individuation paper with the logical omniscience literature.)

4. **The no-escape theorem** (aspiration): No polynomial-time approximation to Bayesian updating can simultaneously preserve (a) coherence (Dutch-book immunity), (b) responsiveness to evidence (confirmation), and (c) computability. Something must give. (This would need formal proof; van Rooij et al.'s results on approximation intractability provide a starting point.)

### Structure
- Section 1: Setup -- logical omniscience as constitutive of Bayesian coherence
- Section 2: Verification impossibility -- you cannot check your own coherence
- Section 3: The uncomputable catch-all -- logical omniscience + catch-all collapse
- Section 4: Individuation as logical failure -- logical omniscience + evidence individuation
- Section 5: Toward a no-escape theorem -- computational barriers to approximate coherence
- Section 6: Assessment of Bayesian defenses (fragmentation, resource-rationality, logical induction)
- Section 7: Implications for Bayesianism as epistemology vs. Bayesianism as statistics

### Feasibility Assessment
- **Sections 1-4**: High feasibility. These connect existing results in novel ways and do not require new formal proofs, just careful argument.
- **Section 5**: Medium feasibility. A formal no-escape theorem would be the paper's showpiece, but it requires genuine technical work. Van Rooij et al.'s intractability results and Artemov's LOT provide the machinery, but we would need to formalize "Bayesian updating" as a computational problem and prove the impossibility. This is achievable but non-trivial.
- **Section 6**: High feasibility. Steelmanning and rebutting defenses is what we do well.

### Priority
This paper would be the strongest of our future ideas because it (a) connects all three existing papers into a unified critique, (b) engages with a deep and active literature, (c) has genuine formal content (not just philosophical argument), and (d) the novel connections (catch-all + uncomputability, individuation + logical failure) are real and appear unstated in the literature.

---

## 7. Key References (Annotated)

| Author(s) | Year | Title | Venue | Relevance |
|-----------|------|-------|-------|-----------|
| Hintikka | 1975 | "Impossible Possible Worlds Vindicated" | *J. Phil. Logic* | Origin of the problem |
| Garber | 1983 | "Old Evidence and Logical Omniscience in Bayesian Confirmation Theory" | Minnesota Studies | Classic Bayesian response |
| Earman | 1992 | *Bayes or Bust?* | MIT Press | Foundational Bayesian critique |
| Christensen | 2004 | *Putting Logic in Its Place* | Oxford UP | Logical omniscience and credence |
| Halpern & Pucella | 2007/2011 | "Dealing with Logical Omniscience" | *TARK* / *Artificial Intelligence* | Taxonomy of four approaches |
| Artemov & Kuznets | 2009 | "Logical Omniscience as a Computational Complexity Problem" | *TARK* | LOT criterion; complexity framing |
| Kwisthout, Wareham & van Rooij | 2011 | "Bayesian Intractability Is Not an Ailment That Approximation Can Cure" | *Cognitive Science* | Approximation is also NP-hard |
| Garrabrant et al. | 2016 | "Logical Induction" | MIRI Technical Report | Computable logical uncertainty |
| Icard | 2018 | "Bayes, Bounds, and Rational Analysis" | *Philosophy of Science* | Resource-rational reframing |
| Bjerring & Skipper | 2019 | "A Dynamic Solution to the Problem of Logical Omniscience" | *J. Phil. Logic* | Dynamic impossible-worlds model |
| Hawke, Ozgun & Berto | 2020 | "The Fundamental Problem of Logical Omniscience" | *J. Phil. Logic* | Thick content solution |
| Elga & Rayo | 2022 | "Fragmentation and Logical Omniscience" | *Nous* | Fragmented Bayesian decision theory |
| Titelbaum | 2022 | *Fundamentals of Bayesian Epistemology*, Vol. 2, Ch. 12 | Oxford UP | Textbook treatment of old evidence + LO |
| Thorstad | 2024 | "Why Bounded Rationality (in Epistemology)?" | *Phil. Phenom. Research* | Vindicatory bounded epistemology |
| Thorstad | 2025 | "The Complexity--Coherence Trade-Off in Cognition" | *Mind* | Formal complexity-coherence trade-off |
| Carnielli & Bueno-Soler | 2025 | "Where the Truth Lies: A Paraconsistent Approach to Bayesian Epistemology" | *Studia Logica* | Paraconsistent alternative |

---

## 8. Next Steps

1. **Read Elga & Rayo (2022) and Thorstad (2025) in full** -- these are the most sophisticated recent Bayesian responses and need careful engagement.
2. **Formalize the verification impossibility** -- can we prove that checking probabilistic coherence over a propositional language of size n requires super-polynomial time in general?
3. **Draft the catch-all uncomputability argument** -- this is our strongest novel contribution and should be written first.
4. **Explore the no-escape theorem** -- consult van Rooij et al.'s proofs to see if their intractability results can be adapted to a three-way impossibility (coherence + confirmation + computability).
5. **Check for priority** -- specifically search for anyone who has connected catch-all/unconceived alternatives to logical omniscience/uncomputability. The absence of results in our searches is encouraging but not conclusive.
