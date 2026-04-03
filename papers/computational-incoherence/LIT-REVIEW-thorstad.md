# Literature Review: Thorstad's Work and Differentiation of Our Argument

**Paper:** Computational Incoherence: Why No Tractable Agent Can Be Bayesian  
**Date:** 2026-04-03  
**Reviewer:** Claude Opus 4.6 (research agent)  
**Status:** Complete research report  

---

## Executive Summary

**Thorstad (2025) does not subsume our argument.** Thorstad's work and ours operate at different levels: he identifies empirical *trade-offs* between cognitive complexity and coherence in bounded agents; we argue for *impossibility results* showing that coherence, responsiveness, and computability are jointly unsatisfiable, and that a bounded agent cannot even *verify* whether her credences are coherent. Our two novel connections -- catch-all uncomputability and evidence individuation as logical omniscience failure -- appear unstated in the literature. The contribution is genuinely novel, though we must cite Thorstad carefully as the closest predecessor on the trade-off side.

---

## 1. What Thorstad Argues

### 1.1 "The Complexity-Coherence Trade-Off in Cognition" (Mind, 2025, 134(534):422-457)

**Full paper read.** This is the most relevant Thorstad paper for our purposes.

**Central claim:** There exists a systematic complexity-coherence trade-off in cognition: feasible strategies for increasing cognitive complexity along three dimensions come at the expense of a heightened vulnerability to incoherence.

**Scope and method:** Thorstad's paper is about *cognitive processes*, not about Bayesian epistemology as a normative theory. He studies how actual cognitive strategies (tallying, satisficing, valence-sensitive inference) trade off between complexity and coherence. His "coherence" means standard rational requirements like transitivity of preference, Independence of Irrelevant Alternatives, and asymmetry of strict preference -- not Bayesian probabilistic coherence specifically.

**Three drivers of the trade-off:**
1. **Procedural complexity (Section 3):** Near-tallying adds processing steps to improve decisions but can violate transitivity. The example: a vacationer choosing between options by examining features. Tallying always satisfies transitivity; near-tallying (a feasible improvement) introduces intransitive cycles.
2. **Aspiration adaptation / state complexity (Section 4):** K-phase satisficing uses finite automata with increasing state complexity. Simple satisficing (1 state) maintains coherence but lacks learning; K-phase satisficing maximizes expected utility but violates IIA for 1 < K < |D|-1.
3. **Informational complexity (Section 5):** Using semantic valence (positive/negative framing of descriptions) improves decision quality but introduces framing effects -- a paradigmatic coherence violation.

**Normative implications (Section 6):**
- Section 6.1: Agents may rationally choose complexity over coherence.
- Section 6.2: Challenges approximate coherentism -- if coherence trades off with complexity and accuracy, it cannot be a fundamental normative requirement that bounded agents should approximate.
- Section 6.3: Opens new avenues for vindicatory epistemology (rationalizing seeming irrationalities like framing effects).
- Section 6.4: Challenges dual process theory (if complexity trades off with coherence, then Type 2 processes -- complex, deliberative -- should be *less* coherent than Type 1 processes, reversing the standard dual process claim).

**What Thorstad does NOT discuss:**
- Logical omniscience (not mentioned)
- Dutch book arguments or probabilistic coherence (not discussed; his "coherence" is about preference axioms)
- The catch-all problem (not mentioned)
- Evidence individuation (not mentioned)
- Verification impossibility (not discussed -- he does not ask whether agents can *check* their coherence)
- Computational intractability of Bayesian inference (not discussed -- his complexity is automaton state complexity and procedural step counts, not Turing machine / NP-hardness)
- Bayes' theorem or conditionalization (not mentioned)

### 1.2 "The Accuracy-Coherence Trade-Off in Cognition" (BJPS, 2024, 75(3))

**Companion paper.** Argues that bounded agents face a systematic accuracy-coherence trade-off: the most coherent feasible cognitive strategies are not always the most accurate. Two component trade-offs: coherence-complexity and coherence-variety. Normative upshot: coherence-based theories of bounded rationality face pressure because coherence must be balanced against accuracy.

**Relevance to us:** Reinforces the trade-off framing. Thorstad sees coherence as one desideratum among several (accuracy, complexity, utility). We see coherence as *constitutively required* by Bayesian epistemology but *computationally impossible* -- a harder claim.

### 1.3 "Why Bounded Rationality (in Epistemology)?" (Phil & Phenom Research, 2024, 108(2):396-413)

**Three aims:** (1) Set out an approach to bounded rationality in epistemology inspired by cognitive science; (2) Answer challenges (context-sensitivity, conventionalism); (3) Clarify the role of rational ideals. Thorstad proposes a "traditional Bayesian understanding" where bounds are determined by the agent's fixed cognitive architecture.

**Key for us:** Thorstad explicitly proposes that bounded rationality is a *welcome addition* to existing Bayesian epistemology, not a challenge to it. He views bounds as determining which cognitive strategies are feasible, not as threatening the normative framework. This is the direct opposite of our thesis.

### 1.4 "Two Paradoxes of Bounded Rationality" (Philosophers' Imprint, 2022, 22)

Two paradoxes: (1) the regress problem (incorporating bounds generates higher-order decision problems); (2) rational irrationality (bounded deliberation can rationally lead to irrational action). Thorstad's solution: "the way of level separation" -- separating the level at which norms apply from the level at which they are implemented.

### 1.5 Inquiry Under Bounds (Oxford UP, 2024)

Book-length treatment of rational inquiry for bounded agents. Develops a "reason-responsiveness consequentialist view." Available open access. Focuses on the epistemology of inquiry (how to decide what to investigate), not on the foundations of Bayesian coherence.

---

## 2. How Our Argument Differs from Thorstad

### 2.1 Trade-Off vs. Impossibility

| Dimension | Thorstad | Our paper |
|-----------|----------|-----------|
| **Framing** | Trade-off: complexity and coherence are in tension; agents choose where to sit on the Pareto frontier | Impossibility: coherence + responsiveness + computability are jointly unsatisfiable; there is no Pareto frontier |
| **Type of coherence** | Preference-theoretic (transitivity, IIA, asymmetry) and behavioral (framing effects) | Probabilistic (the probability axioms, Dutch book immunity) |
| **Formal apparatus** | Finite automata, state complexity, decision-theoretic models | Computational complexity theory (NP-hardness, #P-completeness, Rice's theorem) |
| **Scope** | Cognitive science: how actual agents trade off | Normative epistemology: what the norms *require* and whether any agent can satisfy them |
| **Attitude to Bayesianism** | Bayesianism is fine; bounded rationality is a welcome addition | Bayesian epistemology as a universal normative theory fails for bounded agents |
| **Normative conclusion** | Agents may rationally sacrifice coherence for complexity/accuracy | The Bayesian norm of coherence cannot be satisfied, approximated, or even verified by any bounded agent |

### 2.2 Verification Impossibility (Our Novel Claim)

Thorstad does not discuss whether agents can *check* their own coherence. His trade-off assumes agents can at least measure or compare their distance from coherence. Our verification impossibility result (Section 4.6 of our plan: reduction from SAT to coherence-checking) shows that a bounded agent cannot even determine whether her credences are coherent, because this requires checking all logical relationships between propositions -- itself at least NP-hard.

This is a strictly stronger claim than Thorstad's:
- Thorstad: "Coherence is costly to achieve."
- Us: "Coherence is impossible to verify, let alone achieve."

The normative upshot differs dramatically: if you cannot check coherence, the Dutch book argument loses its normative force. You cannot be guided by a norm you cannot assess compliance with.

### 2.3 Bayesian Specificity

Thorstad's examples involve preference axioms (transitivity, IIA) and behavioral patterns (framing effects). He does not engage with:
- The probability axioms and their presupposition of logical omniscience
- Bayes' theorem and conditionalization
- The specific computational problems of Bayesian inference (Cooper 1990, Dagum & Luby 1993, Roth 1996, Kwisthout et al. 2011)
- The Dutch book justification for probabilism

Our paper targets Bayesian epistemology specifically -- the claim that rational credences must satisfy the probability axioms and be updated by conditionalization. This is a narrower but deeper target than Thorstad's broad cognitive complexity framework.

---

## 3. The Catch-All + Uncomputability Connection

### 3.1 What Exists in the Literature

The catch-all problem is well-established:
- **Shimony (1970):** Introduced the catch-all hypothesis H_c as "none of the above" in Bayesian confirmation.
- **Earman (1992, *Bayes or Bust?*):** Extensively discussed the catch-all as a fundamental challenge -- P(E|H_c) requires knowing what unconceived alternatives predict.
- **Stanford (2006, 2009):** Argued that unconceived alternatives are a persistent feature of scientific inquiry, not a peripheral worry.

The computational intractability of Bayesian inference is well-established:
- **Cooper (1990):** Exact Bayesian inference is NP-hard.
- **Dagum & Luby (1993):** Approximate Bayesian inference is NP-hard.
- **Roth (1996):** Computing posterior probabilities is #P-complete.
- **Kwisthout et al. (2011):** Approximation does not cure Bayesian intractability.

### 3.2 The Gap: Nobody Has Connected Them

After extensive searching, I found **no paper that explicitly connects the catch-all problem to computational uncomputability or intractability**. The catch-all literature treats the problem as *epistemic* (what does H_c predict? how should we assign likelihoods to unconceived alternatives?) rather than *computational* (even if we could enumerate alternatives, could we compute their predictions?).

Our argument fills this gap: P(E|H_c) requires computing the logical consequences of each unconceived alternative. Even with a finite list, this is computationally intractable (the individual likelihoods may be #P-hard to compute). Without a finite list, it is uncomputable (by Rice's theorem, determining the behavioral properties of arbitrary computable theories is undecidable).

**Closest related work:**
- Neth (unpublished), "A Dilemma for Solomonoff Prediction" -- connects computability issues to Bayesian prediction but focuses on Solomonoff induction, not the catch-all in ordinary Bayesian confirmation.
- The "Bayesian convergence for computably bounded agents" literature (e.g., recent work at philsci-archive.pitt.edu) addresses computability constraints on convergence but not the catch-all specifically.

### 3.3 Assessment

**The catch-all + uncomputability connection appears genuinely novel.** No published work (that I can find) makes this specific argument. This is our strongest claim to originality.

---

## 4. The Evidence Individuation + Logical Omniscience Connection

### 4.1 What Exists in the Literature

The evidence individuation problem in Bayesian epistemology is acknowledged but relatively underexplored compared to the catch-all:
- **Fitelson (2001):** Discusses confirmational independence and how the individuation of evidence matters for confirmation.
- **Bovens & Hartmann (2003):** Explore how evidence structure affects coherence-based reasoning.
- **Garber (1983):** The old evidence problem implicitly involves evidence individuation -- whether "E" and "the discovery that H entails E" are different evidence items.

Logical omniscience and evidence:
- **Garber (1983):** Connects logical omniscience to evidence (old evidence problem) but does not discuss individuation of evidence descriptions.
- **Elga & Rayo (2022):** Fragmentation allows agents to treat logically equivalent propositions differently across different "fragments" -- but they frame this as a *feature* (modeling bounded agents) rather than a *problem* (evidence individuation failure).

### 4.2 The Gap

**No paper explicitly argues that evidence individuation failures are downstream of logical omniscience failure.** The logic is straightforward:

1. Recognizing that two evidence descriptions are logically equivalent (e.g., "fever > 102F" and "body temperature > 99th percentile") requires logical/mathematical reasoning.
2. Recognizing that two observations share a common cause (correlation detection) requires reasoning about causal structure.
3. Both tasks require the logical inference capabilities that bounded agents lack (by the logical omniscience problem).
4. Therefore, evidence individuation failures are *instances of* logical omniscience failure -- they are what logical omniscience failure looks like in the evidence space.

**Closest related work:**
- The attribute framing discussion in Thorstad (2025, Section 5) is tangentially relevant: agents treat "80% lean" and "20% fat" differently because detecting their equivalence requires reasoning beyond what the heuristic provides. But Thorstad frames this as a complexity-coherence trade-off, not as a logical omniscience failure or an evidence individuation problem.
- Hawke, Ozgun & Berto (2020), "The Fundamental Problem of Logical Omniscience" (*J. Phil. Logic* 49:727-766), introduce a "thick content" theory where content has both intension and topic. This could in principle be applied to evidence individuation (two descriptions with the same intension but different topics), but they do not make this connection.

### 4.3 Assessment

**The individuation + logical omniscience connection appears novel as an explicit argument**, though the ingredients are all in the literature. The argument is conceptually straightforward, which could be read either as "obvious in hindsight" (good) or "too simple to be a contribution" (risk). The strength of our version is that we combine it with quantitative results from our evidence individuation paper showing the *magnitude* of the problem (95pp posterior divergence from mis-individuation).

---

## 5. Other Relevant Literature

### 5.1 Artemov & Kuznets (2009, 2014) -- Logical Omniscience as Computational Complexity

Directly relevant to our Section 2. They formalize logical omniscience as a complexity problem via the Logical Omniscience Test (LOT): a system is not logically omniscient if proofs can be found in polynomial time. Standard modal logics (S5, S4, KD45) fail the test. Justification logic passes. This provides formal grounding for our claim that Bayesian coherence requires logical omniscience that is computationally infeasible.

**Citation:** Artemov, S. and Kuznets, R. (2014). "Logical omniscience as infeasibility." *Annals of Pure and Applied Logic* 165(1):6-25. [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0168007213001024)

### 5.2 D'Agostino & Floridi -- Depth-Bounded Logic

They propose hierarchies of tractable depth-bounded logics that approximate full Boolean logic, where each approximation is solvable in polynomial time. This is a potential Bayesian defense (restrict the agent's logic to a tractable fragment). Our response: this sacrifices coherence over the full proposition space, which is exactly our no-escape theorem's conclusion -- you can have computability + limited coherence, but not computability + full coherence + responsiveness.

**Citation:** D'Agostino, M. (2015). "Depth-Bounded Logic for Realistic Agents." In *Depth-Bounded Logic for Realistic Agents*. [ResearchGate](https://www.researchgate.net/publication/284617490_Depth-Bounded_Logic_for_Realistic_Agents)

### 5.3 Elga & Rayo (2022) -- Fragmentation

The most sophisticated Bayesian defense against logical omniscience. A fragmented agent has a family of credence functions, each coherent within its fragment, but not globally coherent. Rationality requires "logical competence" (obvious inferences within fragments) and "unification" (gradual integration).

**Key tension with our argument:** Fragmentation effectively concedes that full coherence is unachievable, replacing it with local coherence within fragments. But: (a) the fragmentation structure is underdetermined (how many fragments? how are propositions partitioned?), creating the same structural indeterminacy we identify elsewhere; (b) within each fragment, the agent still faces the verification problem at the local level; (c) unification across fragments requires logical inference that may itself be intractable.

**Citation:** Elga, A. and Rayo, A. (2022). "Fragmentation and Logical Omniscience." *Nous* 56(3):716-741. [Princeton PDF](https://www.princeton.edu/~adame/papers/flo/2021-05-23-fragmentation-and-logical-omniscience.pdf)

### 5.4 Halpern & Pucella -- Dealing with Logical Omniscience

They introduce "uniform coherence" for finite approximations to coherent probability distributions. The concept of approximating coherent distributions is relevant to our Section 7 (defense rebuttal): even the best-developed frameworks for probabilistic reasoning under logical ignorance rely on approximations whose quality the agent cannot assess.

**Citation:** Halpern, J.Y. and Pucella, R. (2011). "Dealing with Logical Omniscience: Expressiveness and Pragmatics." *Artificial Intelligence* 175(1):220-235. [arXiv](https://arxiv.org/abs/cs/0702011)

### 5.5 van Rooij (2008) -- Tractable Cognition Thesis

The thesis that human cognitive capacities are constrained by computational tractability. If true, Bayesian epistemology (which requires intractable computations) cannot be a correct account of human cognition. Our argument is normative rather than descriptive, but we can draw on van Rooij's formal results.

**Citation:** van Rooij, I. (2008). "The Tractable Cognition Thesis." *Cognitive Science* 32(6):939-984. [Wiley](https://onlinelibrary.wiley.com/doi/full/10.1080/03640210801897856)

---

## 6. Summary Assessment: Is Our Contribution Genuinely Novel?

### What is NOT novel (must cite carefully):

| Claim | Prior art |
|-------|-----------|
| Logical omniscience is a problem for Bayesian epistemology | Hintikka (1975), Garber (1983), Christensen (2004) |
| Bayesian inference is computationally intractable | Cooper (1990), Dagum & Luby (1993), Roth (1996) |
| Approximation does not cure intractability | Kwisthout et al. (2011) |
| There is a complexity-coherence trade-off | Thorstad (2025) |
| There is an accuracy-coherence trade-off | Thorstad (2024, BJPS) |
| Fragmentation can partially address logical omniscience | Elga & Rayo (2022) |
| Logical omniscience can be characterized as a complexity problem | Artemov & Kuznets (2009, 2014) |

### What IS novel (our contributions):

| Claim | Status | Closest predecessor |
|-------|--------|-------------------|
| **No-Escape Theorem:** Coherence + responsiveness + computability are jointly unsatisfiable | Novel as a three-way impossibility framing; individual results are known | Kwisthout et al. (2011) prove approximation intractability; no one states the three-way impossibility |
| **Catch-all uncomputability:** P(E\|H_c) is not merely epistemically unknown but computationally uncomputable for bounded agents | **Appears genuinely novel** -- no published connection found | Earman (1992) on the catch-all as epistemic problem; no computational framing |
| **Evidence individuation as logical omniscience failure:** Mis-individuation is downstream of logical omniscience failure | **Appears genuinely novel** as an explicit argument | Garber (1983) on old evidence + LO; Thorstad (2025) on framing as complexity cost; neither frames individuation as LO failure |
| **Verification impossibility:** A bounded agent cannot check whether her credences are coherent | Novel as an explicit claim with normative consequences; the observation that coherence-checking is hard is implicit in Artemov | Artemov & Kuznets (2009) LOT; Thorstad (2025) trade-off (assumes agents can measure coherence) |
| **Cascading indeterminacy:** Every input to Bayes' theorem is infected by computational intractability | Novel synthesis of our three earlier papers + the LO argument | No predecessor combines all four infection points |

### Overall novelty assessment: **HIGH**

Our paper occupies a distinct niche: it sits at the intersection of (a) the logical omniscience literature, (b) the computational complexity of Bayesian inference literature, (c) the catch-all / unconceived alternatives literature, and (d) the evidence individuation literature. No existing paper connects all four. Thorstad is the closest predecessor but operates in a fundamentally different register (empirical trade-offs in cognitive science vs. normative impossibility in epistemology).

### Risks to novelty:

1. **"Just restates complexity results":** A reviewer might argue our no-escape theorem merely repackages Cooper/Dagum-Luby/Kwisthout. Mitigation: emphasize the three-way framing and the normative consequences (not just "Bayesian inference is hard" but "the norms are jointly unsatisfiable").
2. **"Too obvious":** The catch-all + uncomputability connection might be seen as trivially obvious once stated. Mitigation: show it has non-trivial consequences (closes the Solomonoff escape route, connects to Rice's theorem).
3. **Thorstad overlap:** A reviewer familiar with Thorstad might see our paper as covering similar ground. Mitigation: the Thorstad differentiation table (Section 2.1 above) must be in the paper, probably in the introduction.

---

## 7. Recommendations for the Paper

1. **Cite Thorstad extensively and differentiate clearly.** The opening sections should acknowledge Thorstad's trade-off results and then explain why our impossibility framing is strictly stronger.

2. **Lead with verification impossibility.** This is the clearest differentiator from Thorstad and from the existing complexity literature. The claim "you cannot even check if you are coherent" is memorable and normatively devastating.

3. **The catch-all uncomputability section is the crown jewel.** It connects our earlier work to this paper and appears genuinely novel. It should be carefully argued with attention to scope (does it apply only to open-ended hypothesis spaces, or also to finite ones?).

4. **Engage with Elga & Rayo seriously.** Fragmentation is the strongest Bayesian defense. Our rebuttal should concede what fragmentation achieves (local coherence) while showing what it costs (new underdetermined parameters, local verification still hard, unification requires the logical reasoning bounded agents lack).

5. **Keep the scope claim precise.** We target Bayesian epistemology as a *universal normative theory*, not Bayesian statistics as a computational tool. Thorstad's work actually helps us here: his trade-off results show that *even within the bounded rationality tradition that tries to save Bayesianism*, coherence cannot be privileged over competing goals.

---

## Sources

### Thorstad's papers (read or reviewed):
- [The Complexity-Coherence Trade-Off in Cognition (Mind 2025)](https://academic.oup.com/mind/article/134/534/422/8115800) -- **full paper read**
- [The Accuracy-Coherence Trade-Off in Cognition (BJPS 2024)](https://www.journals.uchicago.edu/doi/10.1086/716518)
- [Why Bounded Rationality (in Epistemology)? (PPR 2024)](https://onlinelibrary.wiley.com/doi/full/10.1111/phpr.12978)
- [Two Paradoxes of Bounded Rationality (Phil. Imprint 2022)](https://journals.publishing.umich.edu/phimp/article/id/1198/)
- [Inquiry Under Bounds (Oxford UP 2024)](https://global.oup.com/academic/product/inquiry-under-bounds-9780198886143)
- [Thorstad's papers page](https://www.dthorstad.com/papers)
- [Thorstad's PhilPapers profile](https://philpapers.org/s/David%20Thorstad)

### Key related works:
- [Artemov & Kuznets, Logical Omniscience as a Computational Complexity Problem (TARK 2009)](http://www.tark.org/proceedings/tark_jul6_09/p14-artemov.pdf)
- [Artemov & Kuznets, Logical Omniscience as Infeasibility (APAL 2014)](https://www.sciencedirect.com/science/article/pii/S0168007213001024)
- [Elga & Rayo, Fragmentation and Logical Omniscience (Nous 2022)](https://www.princeton.edu/~adame/papers/flo/2021-05-23-fragmentation-and-logical-omniscience.pdf)
- [Hawke, Ozgun & Berto, The Fundamental Problem of Logical Omniscience (JPL 2020)](https://link.springer.com/article/10.1007/s10992-019-09536-6)
- [Kwisthout et al., Bayesian Intractability (Cog Sci 2011)](https://philpapers.org/rec/KWIBII)
- [van Rooij, The Tractable Cognition Thesis (Cog Sci 2008)](https://onlinelibrary.wiley.com/doi/full/10.1080/03640210801897856)
- [Halpern & Pucella, Dealing with Logical Omniscience (AI 2011)](https://arxiv.org/abs/cs/0702011)
- [D'Agostino, Depth-Bounded Logic for Realistic Agents](https://www.researchgate.net/publication/284617490_Depth-Bounded_Logic_for_Realistic_Agents)
- [SEP: Bayesian Epistemology](https://plato.stanford.edu/entries/epistemology-bayesian/)
- [SEP: Dutch Book Arguments](https://plato.stanford.edu/entries/dutch-book/)
- [Garber, Old Evidence and Logical Omniscience (1983)](http://fitelson.org/probability/garber.pdf)
