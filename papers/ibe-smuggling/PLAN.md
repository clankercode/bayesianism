# Paper Plan: The Smuggling Theorem

## Metadata
- **Working title:** "The Smuggling Theorem: How Bayesian Encoding of IBE Conceals Explanatory Commitments"
- **Target length:** 8,000--12,000 words (journal article length, comparable to Henderson 2014 at ~10,000 words)
- **Primary audience:** Academic philosophers of science; secondary: LessWrong rationalists, CF readers
- **Paper type:** New argument combining formal construction with philosophical analysis
- **Status:** Draft plan
- **Created:** 2026-04-03
- **Last updated:** 2026-04-03
- **Paper number in series:** Paper 4 (after Catch-All Collapse, Evidence Individuation, Winner Reversal)

## Thesis

When evidence individuation is hypothesis-dependent, the Bayesian strategy of encoding IBE preferences in the prior creates a double circularity --- priors determine individuation, individuation determines likelihoods, likelihoods determine posteriors --- that makes Bayes' theorem a pass-through for the explanatory judgment rather than an independent engine of inference, a circularity that explicit IBE avoids by making explanatory commitments transparent and criticizable.

## Contribution

The Henderson/Lipton debate about whether Bayesianism subsumes IBE assumed pre-individuated evidence. Our Paper 2 (Evidence Individuation) removed that assumption by showing that evidence individuation is hypothesis-dependent. This paper identifies a previously unrecognized consequence: when a Bayesian encodes explanatory preferences in the prior (the standard compatibilist move), those preferences implicitly determine how evidence is individuated, which in turn determines the likelihoods. The entire posterior is therefore "smuggled" from the explanatory judgment --- the formal machinery of Bayes' theorem adds nothing that the explanatory judgment did not already contain. This cannot happen with explicit IBE, where explanatory commitments are transparent. The paper thus reframes the Bayesianism-IBE compatibility debate by showing that compatibility comes at the cost of making Bayes' theorem explanatorily vacuous.

### Novelty assessment

**What exists in the literature:**
- Henderson (2014) distinguishes "constraint-based compatibilism" (Lipton 2004, Weisberg 2009, Okasha 2000) from her own "emergent compatibilism." Both sides assume evidence D is pre-individuated.
- Lipton (2004) argued IBE is a distinct mode of inference that provides "essential assistance" to Bayesianism.
- van Fraassen (1989) argued IBE and Bayesianism are incompatible (the "boosting" interpretation).
- Weisberg (2009) argued explanatory considerations should constrain priors and likelihoods.
- Our Paper 2 showed evidence individuation is hypothesis-dependent but did not connect this to the IBE debate.

**What is new here:**
1. The observation that the Henderson/Lipton debate's shared assumption (pre-individuated evidence) is false, and that removing it transforms the debate.
2. The "smuggling theorem" --- a formal construction showing that IBE-inspired priors induce evidence individuations that predetermine the posterior.
3. The "double circularity" argument: priors -> individuation -> likelihoods -> posterior, making the entire inference a function of the prior explanatory judgment.
4. The asymmetry claim: explicit IBE avoids this circularity because explanatory commitments are transparent, not hidden in the formalism.
5. The "prior encodes everything" defense reframed as a weakness: when the prior does so much work, the formal machinery becomes vacuous.

**Novelty verdict: CONFIRMED.** No one in the Henderson/Lipton/van Fraassen/Weisberg/Okasha literature has considered what happens to the IBE-Bayesianism debate when evidence individuation is hypothesis-dependent. This is a genuine gap.

## Scope

### In scope
- The Henderson/Lipton debate about Bayesianism and IBE (constraint-based and emergent compatibilism)
- How evidence individuation (Paper 2) interacts with the prior-encoding strategy
- Formal construction: two IBE-inspired Bayesian agents with different priors reaching opposite conclusions via different induced individuations
- The transparency asymmetry between Bayesian encoding and explicit IBE
- The "prior encodes everything" defense and why it fails in this context
- Connection to the catch-all collapse (Paper 1) as a compounding problem
- Computational demonstration of the smuggling effect

### Out of scope
- Whether IBE is a correct mode of inference (we are agnostic; the point is about what happens when Bayesians try to capture it)
- A full defense of critical rationalism as alternative (save for Paper 5, the CR paper)
- The general evidence individuation problem in full (already covered in Paper 2; we assume those results here)
- The winner-reversal problem (Paper 3) except as brief connection
- Machine learning approaches to evidence individuation (save for Idea 7)
- The Bayesian regress (Idea 1) except as brief mention
- van Fraassen's incompatibilism in detail (Henderson 2014 already covers this adequately; we accept Henderson's critique of the boosting interpretation)

## Argument Structure

```
P1: The standard Bayesian strategy for accommodating IBE is to encode 
    explanatory preferences in the prior and/or likelihood assignments.
    [Established in the literature: Lipton 2004, Weisberg 2009, Okasha 2000; 
    Henderson 2014 calls this "constraint-based compatibilism"]

P2: Evidence individuation is hypothesis-dependent: the correct way to 
    parse observations into evidence items depends on which hypothesis 
    is true (or at least on substantive theoretical commitments).
    [Established in Paper 2; taken as given here, with brief recap]

P3: When a Bayesian agent's prior encodes explanatory preferences, those 
    preferences implicitly determine how the agent individuates evidence 
    --- because the explanatory framework that generates the prior also 
    determines what counts as one observation vs. multiple observations.
    [NEW: defended in this paper via formal construction and examples]

---
C1: The Bayesian posterior is doubly determined by the explanatory judgment: 
    once through the prior (directly) and once through the induced 
    individuation's effect on the likelihoods (indirectly). 
    [From P1, P2, P3 by deductive argument]

P4: Two Bayesian agents with different IBE-inspired priors can reach 
    opposite conclusions from the same raw data, not merely because their 
    priors differ, but because their priors induce different evidence 
    individuations that produce different likelihoods.
    [NEW: formal construction in this paper]

P5: Both agents satisfy all standard Bayesian self-consistency criteria. 
    Neither can be identified as "incorrect" by Bayesian standards.
    [From Paper 2's Undetectability Theorem, applied to this context]

---
C2: When the prior encodes IBE preferences, the formal machinery of Bayes' 
    theorem adds nothing that the explanatory judgment did not already 
    determine: the prior sets the individuation, the individuation sets the 
    likelihoods, and the likelihoods set the posterior. Bayes' theorem is 
    a pass-through, not an independent engine of inference. 
    [From C1, P4, P5 by deductive argument --- the "Smuggling Theorem"]

P6: In explicit IBE, explanatory commitments are transparent: the agent 
    openly states which theory provides the best explanation and why, 
    making these commitments available for criticism and revision.
    [Descriptive claim about IBE, defended by reference to Lipton 2004]

P7: In Bayesian encoding of IBE, the same explanatory commitments are 
    hidden in the prior and the induced individuation, making them 
    invisible to standard Bayesian diagnostics and resistant to criticism.
    [From C2 and the Undetectability Theorem]

---
C3: The Bayesian encoding of IBE is strictly worse than explicit IBE in 
    one crucial respect: it conceals explanatory commitments that explicit 
    IBE makes transparent, while adding no independent epistemic value 
    (since the formal machinery is a pass-through). The "prior encodes 
    everything" defense is revealed as a weakness, not a strength.
    [From C2, P6, P7 by comparative argument]
```

### Premises to defend

| Premise | Defense strategy | Strongest objection |
|---------|-----------------|---------------------|
| P1 | Literature review of Henderson, Lipton, Weisberg, Okasha | "Emergent compatibilism (Henderson) is not the same as constraint-based; IBE preferences need not be explicitly encoded" |
| P2 | Brief recap from Paper 2 + reference | "Evidence individuation is only hypothesis-dependent in exotic cases" |
| P3 | Formal construction: show mechanism by which prior -> individuation | "The prior and the individuation are set independently by the same background knowledge, not causally by the prior" |
| P4 | Formal construction with worked numerical example | "The divergence is due to different priors, not different individuations" |
| P5 | Direct application of Paper 2's Undetectability Theorem | "Other Bayesian criteria (predictive checks) could detect the error" |
| P6 | Descriptive analysis of IBE from Lipton 2004 | "IBE commitments are not really transparent; they are just as implicit" |
| P7 | Argument from structure of Bayesian formalism | "A careful Bayesian separates model specification from prior assignment" |

### Key steelmanning targets

1. **Henderson's emergent compatibilism:** Henderson argues that IBE "emerges" from Bayesian updating with natural priors, rather than being explicitly encoded. This is the strongest position because it claims the Bayesian need not deliberately encode IBE --- the explanatory structure emerges from the formalism itself. We must show that even emergent compatibilism requires prior choices that implicitly determine individuation.

2. **The "background knowledge" defense:** A Bayesian might argue that the prior and the individuation are both determined by the same background knowledge, and that the connection between them is not problematic --- it is just background knowledge being applied consistently. We must show that this "consistent application" is precisely what makes Bayes' theorem a pass-through: the background knowledge does all the work.

3. **The separation defense:** A careful Bayesian might argue that model specification (including individuation) and prior assignment are separate steps, and that IBE preferences enter only the latter. We must show that in practice, the explanatory framework that generates the prior also constrains the individuation, making the separation impossible.

## Section Outline

### Section 0: Abstract
**Goal:** State the thesis, contribution, and main result in under 250 words.
**Argument type:** Summary
**Key claim:** The IBE-Bayesianism compatibility debate assumed pre-individuated evidence; removing that assumption reveals that Bayesian encoding of IBE creates a double circularity.
**Depends on:** All sections
**Feeds into:** Reader's decision to continue
**Estimated length:** Short (< 1 page)
**Difficulty:** Easy (written last)
**Steelman required:** No
**Computational demo:** No
**Key sources:** None (self-contained)

### Section 1: Introduction --- The Assumed Boundary
**Goal:** Establish that the Henderson/Lipton debate assumed pre-individuated evidence, and that removing this assumption transforms the debate.
**Argument type:** Literature review + framing
**Key claim:** All participants in the IBE-Bayesianism debate --- van Fraassen, Lipton, Henderson, Weisberg, Okasha --- assume that evidence D arrives pre-parsed. Our Paper 2 removes this assumption.
**Depends on:** None
**Feeds into:** All subsequent sections
**Estimated length:** Medium (3--4 pages)
**Difficulty:** Medium (requires careful engagement with Henderson 2014)
**Steelman required:** No (this section describes positions, not critiques them)
**Computational demo:** No
**Key sources:** Henderson (2014), Lipton (2004), van Fraassen (1989), Weisberg (2009), Okasha (2000), our Paper 2

**Subsections:**
- 1.1 The debate landscape: incompatibilism (van Fraassen), constraint-based compatibilism (Lipton, Weisberg, Okasha), emergent compatibilism (Henderson)
- 1.2 The shared assumption: all positions presuppose that the evidence space is fixed before the debate begins
- 1.3 What our Paper 2 showed: evidence individuation is hypothesis-dependent
- 1.4 Preview: what happens when we remove the shared assumption

### Section 2: The Prior-Individuation Link
**Goal:** Establish that when a Bayesian agent's prior encodes explanatory preferences (either through constraint-based or emergent compatibilism), those preferences implicitly determine how the agent individuates evidence.
**Argument type:** Philosophical argument with formal illustration
**Key claim:** The explanatory framework that generates the prior also determines what counts as one observation vs. multiple observations. The prior and the individuation are not independent inputs.
**Depends on:** Section 1
**Feeds into:** Sections 3, 4, 5
**Estimated length:** Medium (3--5 pages)
**Difficulty:** Hard (this is the core novel argument; must be airtight)
**Steelman required:** Yes --- must steelman the "independent inputs" defense
**Computational demo:** No (conceptual argument, not numerical)
**Key sources:** Henderson (2014) Section 7, Lipton (2004) Ch. 7, our Paper 2

**Subsections:**
- 2.1 How explanatory preferences enter the prior: the constraint-based mechanism (Lipton's "we are not very good at" abstract probabilities; Weisberg's normative constraints)
- 2.2 How explanatory preferences determine individuation: when a theory explains phenomena by positing a common cause, it simultaneously (a) receives higher prior and (b) implies that the phenomena are correlated observations of a single underlying process
- 2.3 The mechanism illustrated: Copernicus vs. Ptolemy (building on Henderson's Section 7.1.3). A Bayesian who gives Copernicus a higher prior because it provides a better explanation of retrograde motion thereby also commits to an individuation where planetary observations across different planets are more correlated (unified mechanism) rather than less (planet-specific epicycles). This is not a separate judgment --- it is the same judgment.
- 2.4 The double circularity: prior -> individuation -> likelihoods -> posterior. The posterior is a function of the explanatory judgment twice over.
- 2.5 Steelman and response: "The prior and individuation are independently determined by background knowledge." Response: this concedes that background knowledge (= explanatory judgment) does all the work, which is exactly our point.

### Section 3: The Smuggling Theorem (Formal Construction)
**Goal:** Construct a formal scenario where two IBE-inspired Bayesian agents process the same raw data but reach opposite conclusions because their different priors induce different evidence individuations.
**Argument type:** Formal construction with proof
**Key claim:** There exist scenarios where the induced individuation difference, not the prior difference, is the primary driver of posterior divergence.
**Depends on:** Section 2, Paper 2's formal framework
**Feeds into:** Sections 4, 5, 6
**Estimated length:** Medium (4--5 pages)
**Difficulty:** Hard (requires careful formal work and numerical verification)
**Steelman required:** No (this is a constructive result)
**Computational demo:** Yes --- the formal construction needs numerical illustration
**Key sources:** Paper 2 (Alice/Bob framework), Henderson (2014) Section 7

**Subsections:**
- 3.1 Setup: Two hypotheses H_unify and H_separate about a domain (e.g., whether two symptom clusters share a common cause). Agent A has IBE-inspired prior favouring unification (higher P(H_unify)); Agent B has IBE-inspired prior favouring separation (higher P(H_separate)). They observe the same n symptoms.
- 3.2 The induced individuations: Agent A's explanatory framework (unification) implies the symptoms are correlated via a common cause --- she uses a joint likelihood marginalising over the latent variable. Agent B's explanatory framework (separation) implies the symptoms are independent --- he uses a factored likelihood. Both are internally consistent with their respective explanatory commitments.
- 3.3 The divergence: Show that the posterior difference between A and B is driven primarily by the individuation difference (which affects the likelihoods) rather than the prior difference. Quantify: decompose the posterior gap into "prior-only" and "individuation-induced" components.
- 3.4 The smuggling theorem (statement): For any target posterior P*, there exist IBE-consistent prior assignments such that the posterior is within epsilon of P*. The posterior is a free parameter controlled by the explanatory judgment, not constrained by the data.
- 3.5 Neither agent violates any Bayesian norm: both are coherent, both conditionalize, both are Dutch-book immune.

### Section 4: The Transparency Asymmetry
**Goal:** Establish that explicit IBE avoids the double circularity because explanatory commitments are transparent and criticizable, while Bayesian encoding conceals them.
**Argument type:** Philosophical argument (comparative analysis)
**Key claim:** IBE's explanatory commitments are open to criticism; Bayesian encoding hides the same commitments in the prior and induced individuation, making them invisible to Bayesian diagnostics.
**Depends on:** Sections 2, 3
**Feeds into:** Sections 5, 6
**Estimated length:** Medium (3--4 pages)
**Difficulty:** Medium (conceptual argument, needs careful framing to avoid being a mere preference claim)
**Steelman required:** Yes --- must steelman "Bayesian priors are also transparent"
**Computational demo:** No
**Key sources:** Lipton (2004), Henderson (2014) Section 7

**Subsections:**
- 4.1 What transparency means: an inference procedure is transparent to the extent that its substantive commitments are explicitly stated and available for criticism. This is not about introspective access but about the structure of the inference.
- 4.2 IBE's transparency: when an agent infers that H is the best explanation, the explanatory commitments (what counts as "best," what the explanatory virtues are, how the evidence is parsed) are part of the conclusion, not hidden inputs. They can be challenged: "You say simplicity favours H, but your notion of simplicity is wrong because..."
- 4.3 Bayesian encoding's opacity: when the same explanatory commitments are encoded in a prior, they are hidden behind a number. The prior P(H) = 0.7 carries no information about *why* 0.7, what explanatory considerations generated it, or how it interacts with the individuation. A critic cannot engage with the reasoning; she can only offer a different number.
- 4.4 The individuation makes it worse: the prior not only hides the explanatory commitment but also implicitly determines the individuation, which is even less visible than the prior itself. The likelihood function is typically treated as a "given" in Bayesian analysis, but when the individuation is prior-dependent, the likelihood is contaminated by the explanatory judgment.
- 4.5 Steelman and response: "Bayesian priors are transparent --- the agent can report them and explain their reasoning." Response: reporting the prior is not the same as making the explanatory commitment transparent. The prior is a number; the explanatory commitment is a structured judgment about the world. Translating the judgment into a number loses information --- specifically, the information about how the judgment constrains the individuation.

### Section 5: The "Prior Encodes Everything" Defense Inverted
**Goal:** Show that the standard Bayesian defense --- "the prior can encode any relevant information, including explanatory preferences" --- is actually a concession of the smuggling problem.
**Argument type:** Philosophical argument (reductio)
**Key claim:** If the prior really does encode everything (explanatory preferences, individuation commitments, background knowledge), then Bayes' theorem contributes nothing that the prior did not already contain. The theorem is a pass-through for the explanatory judgment.
**Depends on:** Sections 2, 3, 4
**Feeds into:** Section 6
**Estimated length:** Short--Medium (2--3 pages)
**Difficulty:** Medium (the argument is clean but needs to preempt the "that's the point of Bayesianism" response)
**Steelman required:** Yes --- must steelman "Bayesian conditionalization provides discipline even when the prior does all the work"
**Computational demo:** No
**Key sources:** Henderson (2014) Section 7.2, Jaynes (2003)

**Subsections:**
- 5.1 The defense: "The prior can encode explanatory preferences" (Lipton, Weisberg). This is presented as a feature --- the Bayesian framework is flexible enough to accommodate IBE.
- 5.2 The inversion: if the prior encodes the explanatory preference, and the explanatory preference determines the individuation, and the individuation determines the likelihoods, then the prior (plus the explanatory framework it encodes) determines the posterior. Bayes' theorem P(H|E) = P(E|H)P(H)/P(E) reduces to a tautological recombination of inputs that were all set by the same explanatory judgment.
- 5.3 The discipline objection and response: "But conditionalization provides rational discipline --- it forces the agent to update in a specific way given her prior and evidence." Response: the discipline is illusory when the evidence itself is determined by the prior. If I get to choose both the prior AND (implicitly) what counts as evidence, the conditionalization constraint is vacuous. I can reach any posterior I want by choosing the right explanatory framework.
- 5.4 Henderson's emergent compatibilism under scrutiny: Henderson argues that IBE "emerges" from natural priors without being explicitly encoded. But if the "natural" prior is one that spreads probability over a parameter space in a way that rewards explanatory virtues (Section 7.2 of Henderson), then the prior implicitly encodes the explanatory preference. The emergence is from the prior, and the prior encodes the judgment. Emergent compatibilism does not escape the smuggling problem --- it just makes the smuggling harder to see.

### Section 6: Connections and Implications
**Goal:** Connect the smuggling theorem to the broader research programme (catch-all collapse, evidence individuation, winner reversal) and draw implications for the philosophy of science.
**Argument type:** Synthesis and implications
**Key claim:** The smuggling theorem, combined with the catch-all collapse and evidence individuation, shows that all three inputs to Bayesian inference (hypothesis space, evidence, and their connection via priors/likelihoods) are underdetermined by the framework and determined instead by explanatory judgments that the framework cannot produce.
**Depends on:** All preceding sections, Papers 1--3
**Feeds into:** Section 7 (conclusion)
**Estimated length:** Medium (3--4 pages)
**Difficulty:** Medium
**Steelman required:** No (synthesis section)
**Computational demo:** No
**Key sources:** Paper 1 (Catch-All Collapse), Paper 2 (Evidence Individuation), Paper 3 (Winner Reversal)

**Subsections:**
- 6.1 Connection to the catch-all collapse: the smuggling theorem adds a third underdetermined input. The catch-all shows the hypothesis space is underdetermined, evidence individuation shows the evidence space is underdetermined, and now the smuggling theorem shows that the connection between them (via priors that determine individuation) is also underdetermined. All three inputs are functions of explanatory judgments the framework cannot produce.
- 6.2 Connection to winner reversal: the prior-induced individuation can cause the winner-reversal phenomenon (Paper 3), where hypothesis space expansion reverses the ranking. When IBE preferences enter via the prior, they can induce both individuation changes and hypothesis-space changes simultaneously, compounding the reversal effect.
- 6.3 Implications for the philosophy of science: the debate between Bayesianism and IBE is not about which is the "right" mode of inference. It is about whether the explanatory judgments that drive scientific inference should be (a) explicit and criticizable (IBE) or (b) hidden in a formalism that provides the illusion of objectivity (Bayesian encoding). The smuggling theorem shows that option (b) is not actually objective --- it just hides the subjectivity.
- 6.4 What this does NOT show: we are not arguing that IBE is "correct" or that Bayesianism is "useless." We are arguing that the specific claim "Bayesianism subsumes IBE" fails when evidence individuation is hypothesis-dependent. Bayesianism within well-specified models remains valuable. The failure is specifically in the ambition to subsume IBE.

### Section 7: Conclusion
**Goal:** Summarise the argument, state the contribution precisely, and identify open questions.
**Argument type:** Summary
**Key claim:** Restatement of thesis.
**Depends on:** All sections
**Feeds into:** Future work
**Estimated length:** Short (1--2 pages)
**Difficulty:** Easy
**Steelman required:** No
**Computational demo:** No
**Key sources:** None

## Computational Demonstrations

### Demo 1: The Smuggling Construction (Section 3)
**Purpose:** Numerically illustrate the formal construction of Section 3. Show two agents with different IBE-inspired priors processing the same data and reaching opposite conclusions, and decompose the posterior gap into prior-driven and individuation-driven components.

**Setup:**
- Two hypotheses: H_unify (symptoms share common cause) and H_separate (symptoms are independent)
- Agent A: IBE prior favouring unification, P(H_unify) = 0.7. Induced individuation: joint likelihood marginalising over latent variable.
- Agent B: IBE prior favouring separation, P(H_unify) = 0.3. Induced individuation: factored likelihood (independence).
- Same raw observations: n positive symptoms.
- Decomposition: compute (i) posterior gap if both agents use Agent A's individuation but different priors, (ii) posterior gap if both agents use Agent A's prior but different individuations, (iii) actual posterior gap. Show that (iii) >> (i), confirming that individuation drives the divergence.

**Expected output:** Table and figure showing that the individuation-induced component of the posterior gap exceeds the prior-induced component across a range of parameters.

**Script location:** `papers/ibe-smuggling/demos/smuggling_construction.py`

### Demo 2: Henderson's Copernicus/Ptolemy Revisited (Section 2.3)
**Purpose:** Take Henderson's Copernicus/Ptolemy example and show how the prior-individuation link operates. A Bayesian who favours Copernicus (for explanatory reasons) implicitly commits to a different individuation of planetary observations than one who favours Ptolemy.

**Setup:**
- Simplified planetary observation model: retrograde motion observations for multiple planets
- Copernican prior: higher P(H_copernicus), induces correlated planetary observations (shared heliocentric mechanism)
- Ptolemaic prior: higher P(H_ptolemy), induces less correlated observations (planet-specific epicycles)
- Show the induced individuation difference and its effect on the posterior

**Script location:** `papers/ibe-smuggling/demos/copernicus_ptolemy_revisited.py`

## Critical Path

1. **Section 3 (Smuggling Theorem)** --- This is the core formal result. If the formal construction fails (e.g., if the individuation-induced component cannot be shown to dominate), the paper's central claim is weakened. Write first.

2. **Section 2 (Prior-Individuation Link)** --- This is the core philosophical argument. If the link between prior and individuation cannot be established convincingly (i.e., if the "independent inputs" defense survives), the formal construction in Section 3 loses its philosophical significance. Write second.

3. **Section 4 (Transparency Asymmetry)** --- This is the comparative claim. If IBE's transparency advantage cannot be established (i.e., if IBE commitments are equally opaque), the paper's normative conclusion (C3) fails. Write third.

4. **Section 5 (Defense Inverted)** --- This depends on Sections 2--4 being solid. The reductio only works if the prior-individuation link is established. Write fourth.

5. **Section 1 (Introduction)** and **Section 6 (Connections)** --- These can be written in parallel and do not depend on the critical-path sections except for framing.

6. **Section 0 (Abstract)** and **Section 7 (Conclusion)** --- Write last.

## Decision Gates

| Gate | Proceed if | Stop/restructure if |
|------|-----------|---------------------|
| **Post-literature-review** | Literature review confirms that no one has considered evidence individuation in the IBE-Bayesianism debate. Henderson (2014) and subsequent work all assume pre-individuated evidence. | Someone has already made this argument, or the IBE-Bayesianism literature has moved past the Henderson/Lipton framing in ways that preempt our contribution. |
| **Post-steelman** | Henderson's emergent compatibilism, steelmanned, does not survive the prior-individuation link argument. The "independent inputs" defense can be convincingly rebutted. | The steelmanned emergent compatibilism position already handles hypothesis-dependent individuation, or the "independent inputs" defense is stronger than anticipated. |
| **Post-critical-path (Section 3)** | The formal construction works: the individuation-induced component of the posterior gap can be shown to dominate the prior-induced component, and the decomposition is clean. | The formal construction cannot be made to work, or the decomposition is not clean enough to support the "smuggling" claim. |
| **Post-critical-path (Section 2)** | The prior-individuation link argument is convincing: the mechanism by which priors determine individuation is clear, non-trivial, and distinct from the trivial claim that "background knowledge determines both." | The link is weaker than anticipated --- priors and individuation can be genuinely independent even when both are informed by explanatory preferences. |
| **Post-review-round-1** | Bayesian steelman reviewer and argument checker confirm that the core argument survives the strongest objections. | Reviews reveal that the argument only works against a strawman version of Bayesian compatibilism. |

## Resource Needs

### Sources to obtain
- Lipton (2004), *Inference to the Best Explanation*, 2nd ed., Routledge --- needed for Sections 1, 2, 4. Specific pages: Ch. 7 on the relationship to Bayesianism, pp. 103--120.
  <!-- Check if we have this in shared/resources/ -->
- Weisberg (2009), "Locating IBE in the Bayesian Framework", *Synthese* 167, pp. 125--44 --- needed for Section 1 (constraint-based compatibilism), Section 5.
  <!-- Need to obtain -->
- Okasha (2000), "Van Fraassen's Critique of Inference to the Best Explanation", *Studies in History and Philosophy of Science* 31, pp. 691--710 --- needed for Section 1.
  <!-- Need to obtain -->
- van Fraassen (1989), *Laws and Symmetry*, Oxford University Press --- needed for Section 1 (incompatibilism). Specific pages: pp. 160--170 (the Preacher/Peter dialogue).
  <!-- Check if we have this -->
- Douven (2022), *The Art of Abduction*, MIT Press --- recent comprehensive treatment of IBE; should be checked for relevance.
  <!-- May not exist; check -->
- Douven (2017), "Abduction," *Stanford Encyclopedia of Philosophy* --- survey of current IBE landscape.
  <!-- Web resource, verify URL -->
- Schupbach (2017), "Inference to the Best Explanation, Cleaned Up and Made Respectable" --- recent defense of IBE that may be relevant.
  <!-- Need to verify existence and obtain -->
- Climenhaga (2017), "Inference to the Best Explanation Made Incoherent" --- if this exists, it would be a key counterpoint.
  <!-- UNVERIFIABLE: need to check -->
- McCain and Poston (2014), *Best Explanations: New Essays on Inference to the Best Explanation* --- edited volume with relevant chapters.
  <!-- Need to check availability -->

### Sources already available
- Henderson (2014), "Bayesianism and Inference to the Best Explanation", BJPS 65, pp. 687--715 --- `shared/resources/Henderson2014_BayesianismIBE.pdf`
- Our Paper 1: Catch-All Collapse --- `papers/catch-all-collapse/`
- Our Paper 2: Evidence Individuation --- `papers/evidence-individuation/`
- Our Paper 3: Winner Reversal --- `papers/winner-reversal/`
- Brainstorm document with Idea 2 --- `future-ideas/brainstorm-novel-ideas-2026-04-03.md`

### Research gaps
- **Post-Henderson literature:** Has anyone responded to Henderson (2014) in a way that addresses evidence individuation? Need to search for citations of Henderson 2014 in subsequent literature.
- **Douven's recent work:** Igor Douven has been the most active IBE defender in recent years. His work may have already addressed some of our points.
- **Schupbach's probabilistic IBE:** Schupbach has developed a probabilistic account of explanatory power. Does his framework handle the individuation problem?
- **Bayesian responses to Paper 2:** Has anyone already responded to our evidence individuation paper in a way that affects this paper's argument?

### Existing project material to reuse
- `papers/evidence-individuation/paper/02-the-gap.md` --- The foundational gap argument; brief recap in Section 1.3
- `papers/evidence-individuation/paper/03-the-fragility.md` --- The Alice/Bob formal framework; reuse in Section 3
- `papers/evidence-individuation/paper/04-examples.md` --- The electromagnetism example (Section 4.5) is directly relevant to Section 2.3
- `papers/evidence-individuation/paper/06-connections.md` --- The two-input problem; relevant to Section 6.1
- `papers/catch-all-collapse/paper/` --- The catch-all collapse results; relevant to Section 6.1
- `future-ideas/brainstorm-novel-ideas-2026-04-03.md` --- Idea 2 (IBE Smuggling); the seed of this paper

## Risk Assessment

| Risk | Likelihood | Impact | Mitigation |
|------|-----------|--------|------------|
| **The prior-individuation link is weaker than claimed** --- priors and individuation are genuinely independent even when both reflect explanatory preferences | Medium | Paper's central argument collapses | Write Section 2 early; test the argument against the strongest version of the "independent inputs" defense. If the link is weaker than expected, the paper may need to be reframed as showing a *tendency* rather than a *necessity*. |
| **Henderson's emergent compatibilism survives** --- emergent compatibilism genuinely does not encode IBE preferences in the prior, and the "emergence" mechanism does not depend on individuation | Low | Sections 2 and 5 need restructuring; paper may need to target constraint-based compatibilism only | Read Henderson (2014) Section 7.2 carefully; test whether "natural" priors avoid the individuation entanglement. Preliminary assessment: they do not, because "natural" priors that reward simplicity/unification implicitly favour correlated evidence structures. |
| **The formal construction (Section 3) is trivial** --- the decomposition shows that prior differences dominate individuation differences, making the "smuggling" claim overstated | Medium | The quantitative claim is weakened; the paper must rely more on the philosophical argument | Design the formal construction carefully to find parameter regimes where individuation dominates. If no such regime exists, the paper's claim must be qualified: "priors and individuation jointly determine the posterior" rather than "individuation is the primary driver." |
| **Contribution already exists** --- someone has already connected evidence individuation to the IBE-Bayesianism debate | Low | Paper must be substantially restructured to add beyond the existing contribution | Thorough literature search before writing. Preliminary assessment: no one has, because our Paper 2 is the first to formalise hypothesis-dependent individuation, and it was not connected to the IBE debate. |
| **Scope creep into CR advocacy** --- the paper drifts from "Bayesian encoding of IBE has this specific problem" into "therefore critical rationalism is correct" | Medium | Alienates the primary audience (academic philosophers), weakens the focused contribution | Enforce the out-of-scope boundary strictly. The CR comparison is for Paper 5. This paper's conclusion should be about the IBE-Bayesianism relationship specifically, not about which epistemology is "correct." |
| **Paper 2 has been challenged** --- the evidence individuation result (P2) has been objected to in ways that undermine its use as a premise | Low | The paper's foundation is weakened | Check for responses to Paper 2 before proceeding. If P2 has been challenged, address the challenge in Section 1.3 rather than ignoring it. |

## Debate Tree Requirements

The following debate trees should be constructed during the planning/early writing phase:

1. **Henderson's emergent compatibilism vs. the smuggling argument** --- Does emergent compatibilism escape the prior-individuation link?
   Save to: `papers/ibe-smuggling/debate-trees/emergent-compatibilism.md`

2. **The "independent inputs" defense** --- Can a Bayesian genuinely separate prior assignment from individuation choice?
   Save to: `papers/ibe-smuggling/debate-trees/independent-inputs.md`

3. **IBE transparency vs. Bayesian transparency** --- Is IBE really more transparent than Bayesian encoding?
   Save to: `papers/ibe-smuggling/debate-trees/transparency-asymmetry.md`

## Writing Sequence

Based on the critical path and dependency analysis:

| Phase | Sections | Dependencies | Parallelisable |
|-------|----------|-------------|----------------|
| 1 | Literature search for post-Henderson work | None | Yes (can run alongside Phase 2) |
| 2 | Section 3 (Smuggling Theorem) --- formal construction and demo | Paper 2 framework | Yes (with Phase 1) |
| 3 | Section 2 (Prior-Individuation Link) | Phase 2 results inform the philosophical argument | No |
| 4 | Section 4 (Transparency Asymmetry) | Section 2 | Yes (with Phase 5) |
| 5 | Section 5 (Defense Inverted) | Sections 2, 3, 4 | Yes (with Phase 4, partially) |
| 6 | Section 1 (Introduction), Section 6 (Connections) | Sections 2--5 for framing | Yes (parallel with each other) |
| 7 | Section 0 (Abstract), Section 7 (Conclusion) | All preceding sections | Yes (parallel with each other) |
| 8 | Review rounds | Complete draft | Sequential |

## Notes

### Tone and framing
This paper should be framed as *extending* the Henderson/Lipton debate, not as *attacking* Henderson or Lipton. Both made important contributions; we are adding a consideration (hypothesis-dependent evidence individuation) that neither had access to. The tone should be: "When we remove an assumption that both sides shared, here is what happens."

### Relationship to Paper 2
This paper depends on Paper 2's results but should not simply repeat them. The recap in Section 1.3 should be one paragraph + a reference. The formal construction in Section 3 should reuse Paper 2's Alice/Bob framework but apply it to a new scenario (IBE-inspired priors rather than knowledge/ignorance of dependency structure).

### Henderson's vulnerability
Henderson (2014) uses "D" for data throughout without ever questioning its constitution. Her Section 7.2 defines the likelihood of a general theory T as $Pr(D|T) = \int Pr(D|\theta, T) Pr(\theta|T) d\theta$ --- integrating over parameters but not over possible evidence individuations. This is the specific formal location where our argument bites: the integral assumes a fixed data model, but the IBE preferences that determine the "natural" prior $Pr(\theta|T)$ also determine what D is.

### The "emergent" vs. "constraint-based" distinction
Henderson's most important contribution is distinguishing these two forms of compatibilism. Our argument must address both:
- **Constraint-based** (Lipton, Weisberg): IBE preferences explicitly constrain priors/likelihoods. The smuggling is direct and obvious --- the prior *is* the explanatory judgment.
- **Emergent** (Henderson): IBE preferences emerge from "natural" priors without being explicitly encoded. The smuggling is subtler but still present --- the "naturalness" of the prior encodes explanatory preferences implicitly.

The paper should spend more time on emergent compatibilism because it is the stronger position and the more interesting target.
