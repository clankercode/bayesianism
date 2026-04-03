# Paper Plan: Computational Incoherence — The Impossibility of Tractable Bayesian Epistemology

## Metadata
- **Working title:** Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology
- **Target length:** 18,000--24,000 words (~40--55 pages typeset)
- **Primary audience:** LessWrong rationalists (who take Bayesian epistemology seriously and will engage with computational arguments); secondary: academic philosophers of science
- **Paper type:** New argument with formal results (impossibility theorem + novel connections between existing results)
- **Status:** Draft plan
- **Created:** 2026-04-03
- **Last updated:** 2026-04-03

## Thesis

Bayesian epistemology, understood as a *universal, self-sufficient normative theory* of rational belief, is computationally incoherent in unrestricted, logically complex domains: its core norms — coherence, responsiveness to evidence, and conditionalization — presuppose logical omniscience, which is computationally intractable; no bounded agent can satisfy, tractably approximate, or even verify compliance with these norms in general; and every defense strategy either sacrifices a core Bayesian commitment or introduces underdetermined parameters that reproduce the structural gaps identified in our earlier papers. (This critique targets Bayesianism-as-epistemology, not Bayesian statistics as a computational tool, and concedes that tractable Bayesian reasoning is possible in restricted domains.)

## Contribution

This paper makes four novel contributions:

1. **The No-Escape Theorem:** A formal impossibility result showing that coherence (Dutch-book immunity), responsiveness (non-trivial updating), and computability (polynomial-time execution) are jointly unsatisfiable. Any two can be achieved at the expense of the third. This is grounded in established complexity results (Cooper 1990, Dagum & Luby 1993, Roth 1996, Kwisthout et al. 2011) but the three-way framing as an impossibility theorem is new.

2. **Catch-all uncomputability:** The catch-all likelihood P(E|Hc) is not merely epistemically unknown (our catch-all collapse result) but *computationally uncomputable* for bounded agents, since evaluating it requires determining logical consequences of unconceived alternatives. This connection between the catch-all literature and computability theory appears unstated.

3. **Evidence individuation as logical omniscience failure:** The evidence individuation problem (our second paper) is *downstream* of logical omniscience failure — recognizing that two evidence descriptions are equivalent or that observations share a common cause requires exactly the logical reasoning bounded agents lack. This unifies two apparently separate critiques.

4. **Verification impossibility:** A bounded agent cannot even *check* whether her credences are coherent, since verification requires checking all logical relationships — itself a super-polynomial task. This goes beyond Thorstad's (2025) complexity-coherence *trade-off*: the agent cannot even measure her distance from the ideal.

Together, these show that the three structural gaps identified in our earlier papers (catch-all collapse, evidence individuation, winner reversal) are all consequences of a single root cause: the failure of logical omniscience under computational constraints.

## Scope

### In scope
- Bayesian epistemology as a *normative* theory of rational belief (not Bayesian statistics as a computational tool)
- The constitutive role of logical omniscience in probabilism and Dutch book arguments
- Formal intractability results for exact and approximate Bayesian inference
- The no-escape theorem (coherence + responsiveness + computability)
- Connections to catch-all collapse, evidence individuation, and winner reversal
- Steelmanning and rebutting five Bayesian defenses (idealization, fragmentation, Garber enrichment, resource-rationality, logical induction)
- The distinction between Bayesianism-as-epistemology and Bayesianism-as-statistics
- Computational demonstrations of intractability and approximation failure

### Out of scope
- Proposing a replacement epistemology (the paper is a critique, not a constructive proposal)
- Detailed engagement with frequentist/error-statistical alternatives (mention only in passing)
- The social/group epistemology angle (reserved for "Babel Bayesians" paper)
- Decision-theoretic consequences (reserved for "Indeterminate Decisions" paper)
- Measure-theoretic/continuous-space issues (reserved for "Parameterization Trap" paper)
- Full formalization in a proof assistant (desirable but not required for the argument)
- Solomonoff induction as a special case (addressed briefly; deep treatment is in catch-all paper)

## Argument Structure

```
P1: Bayesian coherence (probabilism) requires that an agent's credences satisfy the
    probability axioms over a proposition space closed under Boolean operations.
    [Established: standard formulation, Kolmogorov axioms + Dutch book justification]

P2: Closure under Boolean operations entails logical omniscience: the agent must
    track all logical relationships between propositions.
    [Defended in Section 2; draws on Christensen 2004, Artemov & Kuznets 2009]

P3: Logical omniscience is computationally intractable: determining all logical
    consequences of a set of propositions is at least NP-hard, and in general
    undecidable.
    [Established: standard complexity theory results]
---
C1: Bayesian coherence is computationally intractable for any agent operating in
    a logically complex proposition space.
    (from P1, P2, P3 by deduction)

P4: Approximating Bayesian inference does not restore tractability: approximate
    probabilistic inference is also NP-hard for unconstrained inputs.
    [Established: Dagum & Luby 1993, Kwisthout et al. 2011]

P5: The three standard escape routes — bounded approximation, Monte Carlo
    estimation, and structure restriction — fail for the general case.
    [Established: Kwisthout et al. 2011]
---
C2: No polynomial-time updating procedure can simultaneously maintain coherence
    and responsiveness. (The No-Escape Theorem.)
    (from C1, P4, P5 by deduction)

P6: The catch-all likelihood P(E|Hc) requires computing logical consequences of
    unconceived alternatives — a task that is not merely hard but uncomputable.
    [Defended in Section 5; connects catch-all paper to Rice's theorem]

P7: Evidence individuation requires recognizing logical equivalences and causal
    structure — tasks that require the logical omniscience bounded agents lack.
    [Defended in Section 6; connects evidence individuation paper to P2]

P8: A bounded agent cannot verify whether her own credences are coherent, since
    verification requires checking all logical relationships.
    [Defended in Section 4; reduction from SAT]
---
C3: Every input to Bayes' theorem — the hypothesis space, the catch-all likelihood,
    the evidence, and the agent's own coherence — is infected by computational
    intractability. The three structural gaps in our earlier papers are all
    consequences of logical omniscience failure.
    (from C2, P6, P7, P8 by deduction)

P9: The five strongest Bayesian defenses (idealization, fragmentation, Garber
    enrichment, resource-rationality, logical induction) each either fail to
    restore tractable coherence or abandon core Bayesian commitments.
    [Defended in Section 7; steelmans each defense]
---
C4: Bayesian epistemology, as a normative theory of rational belief in logically
    complex domains, is computationally incoherent: it prescribes norms that no
    bounded agent can satisfy, approximate, or even verify.
    (from C3, P9 by deduction)
```

### Premises to defend

| Premise | Defense strategy | Strongest objection |
|---------|-----------------|---------------------|
| P1 | Standard formulation; brief exposition of Dutch book argument | "Probabilism doesn't require full Boolean closure — weaker logics suffice" |
| P2 | Formal argument from axioms to closure; Christensen's pi-digits example | "Fragmentation avoids full closure while preserving probabilism" (Elga & Rayo 2022) |
| P3 | Cite established complexity results; explain reductions clearly for philosophy audience | "These results apply to worst-case inputs, not typical scientific reasoning" |
| P4-P5 | Kwisthout et al. 2011 — their proof covers all standard approximation strategies | "Tractable subclasses exist (e.g., tree-structured networks)" — we concede this and restrict our claim to general epistemology |
| P6 | Novel argument connecting catch-all to Rice's theorem and halting problem | "The catch-all is a philosophical problem, not a computational one" — we argue both, and the computational angle closes an escape route |
| P7 | Novel argument connecting individuation to logical equivalence checking (co-NP-complete) | "Individuation is a pragmatic choice, not a logical task" — our paper 2 shows the choice matters enormously |
| P8 | Reduction from SAT to coherence-checking; formal construction | "Agents can use heuristic coherence checks" — heuristics have false negatives, so the threat of Dutch books has no force |
| P9 | Steelman each defense, then show the specific failure mode | "Resource-rationality saves the spirit of Bayesianism" — we argue it abandons universality, the key claim |

## Section Outline

### Section 0: Abstract
**Goal:** Summarize the paper's thesis, method, and key results in ~300 words.
**Argument type:** Summary
**Key claim:** Bayesian coherence requires logical omniscience; logical omniscience is intractable; no approximation escapes; our three earlier structural gaps are consequences of this root cause.
**Depends on:** All other sections (written last)
**Feeds into:** Reader's decision to continue
**Estimated length:** Short (300 words)
**Difficulty:** Easy (after all sections are written)
**Steelman required:** No
**Computational demo:** No
**Key sources:** N/A

### Section 1: Introduction — The Computational Challenge to Bayesianism
**Goal:** Motivate the paper by stating the central tension: Bayesianism claims to be the logic of rational belief, but its core norms require computational resources no real agent possesses.
**Argument type:** Philosophical argument + motivation
**Key claim:** The logical omniscience problem is not a peripheral idealization but a load-bearing assumption whose failure infects every component of Bayesian inference.
**Depends on:** Nothing
**Feeds into:** All subsequent sections
**Estimated length:** Medium (2,000--2,500 words)
**Difficulty:** Medium (must be engaging without oversimplifying)
**Steelman required:** No
**Computational demo:** No
**Key sources:** Christensen 2004, Aaronson 2011, Earman 1992, Hintikka 1975

### Section 2: Logical Omniscience as Constitutive of Bayesian Coherence
**Goal:** Establish that probabilism (the probability axioms + Dutch book justification) *requires* logical omniscience — not as a convenient idealization but as a constitutive feature.
**Argument type:** Formal argument from axioms
**Key claim:** The probability axioms, applied to a proposition space closed under Boolean operations, entail that the agent assigns probability 1 to all tautologies, 0 to all contradictions, and respects all entailment relations — i.e., is logically omniscient.
**Depends on:** Section 1 (motivation)
**Feeds into:** Sections 3, 4, 5, 6, 7 (everything builds on this)
**Estimated length:** Medium (2,500--3,000 words)
**Difficulty:** Medium (the formal content is standard but must be presented clearly for a mixed audience)
**Steelman required:** No (this section establishes a premise, not a critique)
**Computational demo:** No
**Key sources:** Kolmogorov 1933 (axioms), de Finetti 1937 (Dutch book), Christensen 2004, Artemov & Kuznets 2009, Hintikka 1975, Halpern & Pucella 2011

### Section 3: The Intractability of Bayesian Inference
**Goal:** Present the established computational complexity results showing that exact and approximate Bayesian inference are intractable.
**Argument type:** Literature review + formal exposition of existing results
**Key claim:** Exact Bayesian inference is #P-complete (Roth 1996); approximate inference is NP-hard (Dagum & Luby 1993); all standard approximation strategies fail for unconstrained inputs (Kwisthout et al. 2011).
**Depends on:** Section 2 (logical omniscience established as prerequisite)
**Feeds into:** Section 4 (no-escape theorem), Section 7 (defense rebuttal)
**Estimated length:** Medium (2,500--3,000 words)
**Difficulty:** Hard (must translate complexity theory results for a philosophy audience without losing rigor)
**Steelman required:** No
**Computational demo:** Yes — Demo 1: Bayesian network intractability scaling
**Key sources:** Cooper 1990, Dagum & Luby 1993, Roth 1996, Kwisthout et al. 2011, van Rooij 2008

### Section 4: The No-Escape Theorem
**Goal:** State and defend the central impossibility result: coherence, responsiveness, and computability are jointly unsatisfiable.
**Argument type:** Formal proof (or rigorous semi-formal argument if full formalization proves too difficult)
**Key claim:** No polynomial-time updating procedure can simultaneously satisfy: (1) coherence (credences satisfy probability axioms), (2) responsiveness (the procedure is not trivially constant — it can distinguish confirming from disconfirming evidence), and (3) computability (runs in polynomial time). Any two can be achieved at the cost of the third.
**Depends on:** Sections 2 and 3 (logical omniscience + intractability)
**Feeds into:** Section 5, 6 (applications to catch-all and individuation), Section 7 (defense rebuttal), Section 8 (implications)
**Estimated length:** Long (3,000--4,000 words)
**Difficulty:** Hard — this is the paper's centerpiece and requires genuine formal work
**Steelman required:** No
**Computational demo:** Yes — Demo 4: Coherence verification intractability
**Key sources:** Cooper 1990, Dagum & Luby 1993, Kwisthout et al. 2011, Artemov & Kuznets 2009 (LOT)

**Sub-structure:**
- 4.1 Formal setup: define the computational model (input: prior + evidence + hypothesis descriptions; output: posterior)
- 4.2 Define the three properties precisely in computational terms
- 4.3 Show coherence + computability → degenerate (trivially constant) agent
- 4.4 Show responsiveness + computability → incoherent agent (Dutch-bookable)
- 4.5 Show coherence + responsiveness → ideal Bayesian (requires unbounded computation)
- 4.6 The verification corollary: checking whether a given credence function is coherent is NP-hard (reduction from SAT)
- 4.7 Comparison with other impossibility results (CAP theorem, Arrow's theorem)

### Section 5: The Uncomputable Catch-All
**Goal:** Show that the catch-all likelihood P(E|Hc) is not merely epistemically unknown but computationally uncomputable for bounded agents.
**Argument type:** Novel formal argument connecting catch-all to computability theory
**Key claim:** Computing P(E|Hc) requires evaluating the logical consequences of unconceived alternatives — a task related to the halting problem and Rice's theorem. Even with a finite enumeration of alternatives, the task is intractable; without enumeration, it is uncomputable.
**Depends on:** Section 2 (logical omniscience), Section 4 (no-escape theorem); draws on catch-all collapse paper
**Feeds into:** Section 8 (cascading indeterminacy), Section 7 (defense rebuttal)
**Estimated length:** Medium (2,000--2,500 words)
**Difficulty:** Hard (must carefully formalize the connection between catch-all and uncomputability without overreaching)
**Steelman required:** No (but must address the objection that the catch-all is a content problem, not a computational one)
**Computational demo:** Yes — Demo 3: Catch-all uncomputability illustration
**Key sources:** Earman 1992, Shimony 1970, our catch-all collapse paper, Rice's theorem, Solomonoff 1964

### Section 6: Evidence Individuation as Logical Omniscience Failure
**Goal:** Show that the evidence individuation problem is downstream of logical omniscience failure.
**Argument type:** Novel philosophical argument with formal illustration
**Key claim:** Recognizing that two evidence descriptions are logically equivalent, or that observations share a common cause, requires logical inference that bounded agents cannot always perform. Evidence mis-individuation is what logical omniscience failure looks like in the evidence space.
**Depends on:** Section 2 (logical omniscience), Section 4 (no-escape theorem); draws on evidence individuation paper
**Feeds into:** Section 8 (cascading indeterminacy), Section 7 (defense rebuttal)
**Estimated length:** Medium (2,000--2,500 words)
**Difficulty:** Medium (the connection is conceptually clear; the challenge is making it rigorous)
**Steelman required:** No
**Computational demo:** Yes — Demo 2: Evidence individuation under logical opacity
**Key sources:** Our evidence individuation paper, Fitelson 2001 (confirmational independence), co-NP-completeness of Boolean equivalence

### Section 7: Bayesian Defenses and Why They Fail
**Goal:** Steelman and rebut the five strongest Bayesian responses to the logical omniscience / intractability critique.
**Argument type:** Steelman + rebuttal for each defense
**Key claim:** Each defense either (a) fails to restore tractable coherence, (b) introduces new underdetermined parameters that reproduce the structural gaps from our earlier papers, or (c) abandons core Bayesian commitments.
**Depends on:** Sections 2--6 (the critique these defenses are responding to)
**Feeds into:** Section 8 (final assessment)
**Estimated length:** Long (4,000--5,000 words)
**Difficulty:** Hard (steelmanning requires deep engagement with each defense; this is where reviewers will focus)
**Steelman required:** Yes — all five defenses
**Computational demo:** No
**Key sources:** Elga & Rayo 2022 (fragmentation), Garber 1983 (enrichment), Icard 2018 / Lieder & Griffiths 2020 (resource-rationality), Garrabrant et al. 2016 (logical induction), van Rooij 2008 (tractable cognition thesis)

**Sub-structure:**
- 7.1 The Idealization Defense ("logical omniscience is like frictionless planes")
- 7.2 Fragmentation (Elga & Rayo 2022)
- 7.3 Garber-Style Metalinguistic Enrichment
- 7.4 Resource-Rational Analysis (Icard, Lieder & Griffiths)
- 7.5 Logical Induction (Garrabrant et al. 2016)
- 7.6 The Pattern: Each Defense Introduces New Underdetermined Parameters

### Section 8: Cascading Indeterminacy — Unifying Three Critiques
**Goal:** Show that catch-all collapse, evidence individuation, and winner reversal are all consequences of logical omniscience failure, and that the combined effect is cascading indeterminacy across every input to Bayes' theorem.
**Argument type:** Synthesis / unification argument
**Key claim:** Every input to Bayes' theorem — the hypothesis space, the catch-all, the evidence, and the agent's verification of her own coherence — is infected by computational intractability. The three papers are not independent critiques but manifestations of a single structural failure.
**Depends on:** Sections 4, 5, 6 (the three connections)
**Feeds into:** Section 9 (conclusion)
**Estimated length:** Medium (2,000--2,500 words)
**Difficulty:** Medium (synthesis, not new argument; but must be precise about what is and isn't being claimed)
**Steelman required:** No
**Computational demo:** No (references demos from earlier sections)
**Key sources:** Our three papers (catch-all, individuation, winner reversal)

### Section 9: Conclusion — Bayesianism as Epistemology vs. Bayesianism as Statistics
**Goal:** State the paper's upshot clearly: Bayesian methods remain powerful statistical tools, but Bayesianism as a *general epistemology of science* fails because its norms are computationally incoherent in the domains where it claims the most (theory choice, scientific inference over complex hypothesis spaces).
**Argument type:** Philosophical reflection + scope clarification
**Key claim:** The critique targets Bayesianism *as epistemology* (a claim about what rational agents should believe), not Bayesianism *as statistics* (a computational tool for well-defined inference problems). The distinction matters because defenders often equivocate between the two.
**Depends on:** All previous sections
**Feeds into:** Nothing (final section)
**Estimated length:** Short-Medium (1,500--2,000 words)
**Difficulty:** Medium (must avoid both triumphalism and excessive hedging)
**Steelman required:** No
**Computational demo:** No
**Key sources:** Gelman & Shalizi 2013, Earman 1992

## Critical Path

The sections below are ordered by risk — if any of these fail, the paper's thesis is compromised. They should be drafted first.

1. **Section 4 (No-Escape Theorem)** — The paper's centerpiece. If the three-way impossibility can't be stated rigorously, the paper loses its formal anchor. Fallback: a rigorous semi-formal argument grounded in established results, framed as a conjecture with strong evidence rather than a proof.

2. **Section 5 (Uncomputable Catch-All)** — The strongest novel contribution. If the connection between catch-all and uncomputability doesn't hold up under scrutiny, the unification thesis weakens. Risk: the argument may prove too strong (applying to all probabilistic reasoning, not just Bayesian epistemology).

3. **Section 7 (Defenses)** — If any defense actually succeeds, the paper needs restructuring. The fragmentation defense (Elga & Rayo) and logical induction (Garrabrant) are the most dangerous.

4. **Section 6 (Evidence Individuation Connection)** — Lower risk since the connection is conceptually clear, but it must be made rigorous enough to survive review.

## Parallel Execution Plan

| Phase | Parallel group | Sections |
|-------|---------------|----------|
| **Write first** | Critical path | 4, 5 (sequential — 5 depends on 4) |
| **Write second** | Can be parallel | 6, 7.1--7.5 (each defense is independent) |
| **Write third** | Sequential | 2, 3 (foundational, but lower risk) |
| **Write fourth** | Synthesis | 8, 1, 9 (depend on all above) |
| **Write last** | Summary | 0 (abstract, depends on everything) |

Computational demos can be built in parallel with writing:
- Demo 1 (network intractability): parallel with Section 3
- Demo 2 (individuation under logical opacity): parallel with Section 6
- Demo 3 (catch-all uncomputability): parallel with Section 5
- Demo 4 (coherence verification): parallel with Section 4

## Decision Gates

| Gate | Proceed if | Stop/restructure if |
|------|-----------|---------------------|
| **Post-lit-review** | No existing paper states the no-escape theorem or the catch-all uncomputability connection | Someone has already published this; or the connection is trivially obvious |
| **Post-steelman** | The critique survives against Elga-Rayo fragmentation and Garrabrant logical induction at their strongest | The fragmentation defense actually resolves the problem; or logical induction provides tractable coherence |
| **Post-critical-path** | Section 4 (no-escape theorem) can be stated rigorously (even if as a strong conjecture); Section 5 (catch-all uncomputability) is logically sound | The no-escape theorem is trivially true (just restates known results) or trivially false (has a simple counterexample); the catch-all connection overreaches |
| **Post-review-round-1** | Reviews find fixable issues, not structural flaws | The argument proves too much (defeats all epistemologies) or too little (only defeats a strawman Bayesianism) |
| **Post-revision** | All critical/moderate issues resolved; no new structural problems | Revision reveals the scope needs fundamental rethinking |

## Resource Needs

### Sources to obtain
- Elga & Rayo (2022), "Fragmentation and Logical Omniscience," *Nous* — need full text for Section 7.2
- Thorstad (2025), "The Complexity-Coherence Trade-Off in Cognition," *Mind* — need full text to differentiate our result
- Kwisthout et al. (2011), "Bayesian Intractability..." *Cognitive Science* — need full text for Section 3
- Garrabrant et al. (2016), "Logical Induction," MIRI — need to verify convergence properties for Section 7.5
- Icard (2018), "Bayes, Bounds, and Rational Analysis," *Phil Sci* — need for Section 7.4
- Christensen (2004), *Putting Logic in Its Place*, Oxford UP — need specific pages for Section 2

### Research gaps
- **Thorstad differentiation:** Must read Thorstad (2025) carefully to ensure our "verification impossibility" is genuinely stronger than his "trade-off" — this is the highest-priority research task
- **Formal no-escape theorem:** Need to verify that the three-way impossibility can be stated precisely. The intuition is clear (and grounded in Cooper/Dagum-Luby/Roth/Kwisthout), but the formal statement requires defining "responsiveness" carefully. A too-weak definition makes the theorem trivial; a too-strong definition may not be achievable.
- **Boolean equivalence complexity:** Need to verify co-NP-completeness of propositional equivalence checking for Section 6's argument that evidence individuation is computationally hard.
- **Rice's theorem application:** Need to verify that Rice's theorem applies cleanly to the catch-all case in Section 5 — specifically, that P(E|Hc) can be framed as a non-trivial property of computable functions.

### Existing project material to reuse
- `papers/catch-all-collapse/paper/` — catch-all collapse results, especially the Posterior Indeterminacy Theorem and the 14 defense rebuttals (overlap with our Section 7)
- `papers/evidence-individuation/paper/` — individuation results, especially the fragility result (95pp divergence) and the 5 self-consistency checks
- `papers/winner-reversal/paper/winner-reversal.md` — winner reversal theorem and examples
- `future-ideas/idea-computational-incoherence.md` — detailed sketch with 22 references
- `future-ideas/research/logical-omniscience-research.md` — literature survey with annotated bibliography
- `debate-trees/2026-04-02-catch-all-collapse-tree.md` — may contain relevant resolved debate nodes
- `shared/templates/academic-paper.typ` — Typst template

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| No-escape theorem is trivially true (just restates complexity results) | Medium | High — paper loses novelty | Frame as a *philosophical* impossibility theorem that connects complexity results to epistemological norms; the novelty is the framing + the three-way structure, not the individual complexity results |
| No-escape theorem has a counterexample | Low | Critical — paper's centerpiece fails | Write Section 4 first; if it fails, fall back to "strong conjecture" framing supported by computational evidence |
| Fragmentation defense (Elga-Rayo) actually resolves the problem | Low-Medium | High — weakens the critique significantly | Read Elga-Rayo carefully before writing; our sketch already has a rebuttal (new underdetermined parameters), but verify it holds |
| The "proves too much" objection sticks | Medium | High — if our argument defeats all epistemologies, it's uninteresting | Carefully scope: our argument targets Bayesianism's *specific* claim to universality via the Dutch book argument. Other epistemologies (error statistics, critical rationalism) don't require coherence in the same formal sense |
| Scope too broad | Medium | Medium — paper becomes unfocused | Enforce out-of-scope boundaries rigorously; the unification section (8) should be tight, not expansive |
| Contribution overlaps with Thorstad (2025) | Medium | High — novelty diminished | Read Thorstad first; our verification impossibility is (we believe) genuinely stronger than his trade-off, but must verify |
| Complexity results are too technical for philosophy audience | Low | Medium — paper loses half its readership | Use computational demos to make the formal results tangible; provide intuitive explanations before formal statements |

## Notes

### Tone and framing
The paper should be intellectually honest throughout:
- Concede explicitly that Bayesian *statistics* is not threatened by our argument (scope it to epistemology)
- Concede that for simple hypothesis spaces (coin flips, clinical trials), Bayesian inference is tractable and our critique doesn't apply
- Concede that the no-escape theorem may have tractable special cases — the point is that the *general* epistemological claim fails
- Don't claim to be the first to notice logical omniscience is a problem (Hintikka 1975!) — claim to be the first to draw the *specific* connections (catch-all uncomputability, individuation as logical failure, verification impossibility)

### Relationship to existing papers
This paper is designed as the capstone of a four-paper series:
1. Catch-All Collapse → P(E|Hc) is arbitrary
2. Evidence Individuation → E is ambiguous
3. Winner Reversal → P(Hi) redistribution is unconstrained
4. **Computational Incoherence** → All three are consequences of logical omniscience failure + computational intractability

The paper should reference results from papers 1--3 but be self-contained — a reader should not need to have read the earlier papers to follow the argument.

### Key differentiation from Thorstad (2025)
Thorstad frames the problem as a *trade-off*: you can have coherence or complexity, but increasing one reduces the other. Our framing is stronger in two ways:
1. **Verification impossibility:** It's not that coherence is expensive — it's that you can't even *check* if you have it
2. **Normative force:** If you can't verify coherence, the Dutch book argument loses its normative punch — you can't be guided by a norm you can't assess compliance with

This distinction is the key selling point of our paper vs. existing work and must be crystal clear.

### CAP theorem analogy
The no-escape theorem is structurally analogous to the CAP theorem in distributed systems (you can have at most 2 of: Consistency, Availability, Partition tolerance) and Arrow's impossibility theorem in social choice. This analogy should be noted but not overplayed — the formal structure is the argument, not the analogy.
