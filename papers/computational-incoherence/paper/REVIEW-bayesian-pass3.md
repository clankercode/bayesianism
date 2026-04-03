# Bayesian Reviewer Report (Pass 3): "Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology"

**Reviewer perspective:** Sophisticated Bayesian defender (in the tradition of Jaynes, Howson, Earman, Yudkowsky)
**Date:** 2026-04-03
**Purpose:** Third-pass verification of fixes for 8 MODERATE issues from Pass 2, check for new vulnerabilities in revised text
**Focus sections:** 01 (Introduction), 03 (Intractability), 04 (No-Escape Theorem), 05 (Catch-All), 06 (Evidence Individuation), 07 (Bayesian Defenses), 09 (Conclusion)

---

## Executive Summary

All 8 MODERATE issues from Pass 2 have been addressed with specific text changes. The fixes are generally well-executed. The paper is materially stronger than at Pass 2: the adversarial proof paragraph is now tight, the fragmentation rebuttal has real teeth, the Thorstad engagement is fair, and the average-case objection is met head-on with a well-constructed analogy. Two of the fixes introduce minor new tensions that a careful reader could probe, but neither rises to MODERATE. No new CRITICAL or MODERATE issues are found. The paper is ready for external review.

---

## Verification of Pass 2 MODERATE Fixes

### N1 (Section 4.3): Adversary does not need true posterior; polynomial query count noted --- WELL RESOLVED

**Pass 2 concern:** The adversarial paragraph could be read as requiring the adversary to know the true posterior.

**What was added:** Two clarifying sentences now appear in the adversarial paragraph: "The adversary need not know the true posterior to enforce this. It suffices that the coherence constraint forces the updater to commit to a specific value for $P(X \mid E)$, and responsiveness then requires that value to be on the correct side of the threshold whenever the true posterior is sufficiently far from $t$." A parenthetical also notes that the adversary's checking sequence is polynomial in size.

**Assessment:** Both additions are precisely targeted. The first sentence directly closes the Pass 2 concern about question-begging. The second sentence explains the mechanism: coherence forces commitment, responsiveness forces correctness. The polynomial-size note addresses the pedantic concern flagged in Pass 1. The overall adversarial argument now reads as a clean reduction: (1) adversary picks a Dagum-Luby hard instance and target node; (2) single query plus responsiveness forces the updater to solve the decision problem; (3) coherence prevents evasion via inconsistent answers; (4) checking is polynomial. This is exactly the right level of detail for a philosophy paper.

**One very minor observation:** The phrase "consistent with the unique posterior measure $P_D(\cdot \mid E)$" could be read as assuming there is a unique posterior that the updater is trying to approximate. The intended reading is that global coherence forces the updater's answers to be marginals of *some* probability measure, and responsiveness then forces that measure to agree with the true posterior on well-separated threshold queries. The current text supports this reading in context (the prior sentence says "the answer on $X$ must be consistent with the unique posterior measure... that also governs answers on $\neg X$"), but the word "unique" is doing double duty: it means both "the one true posterior" and "the single measure the updater is committed to." This is not confusing in practice; just noting it.

**Verdict: CLOSED.**

---

### N3 (Section 3.6, 4.6): Thorstad characterization now acknowledges his normative conclusions --- WELL RESOLVED

**Pass 2 concern:** The paper positioned Thorstad as documenting trade-offs without acknowledging that he also draws normative conclusions.

**What was added (Section 3.6):** "he also draws normative conclusions from his trade-off results, but his approach treats the trade-off as a tension to be managed rather than an impossibility to be confronted."

**What was added (Section 4.6):** "Thorstad shows that bounded agents face trade-offs between cognitive complexity and coherence, and draws normative conclusions about how those trade-offs should be managed."

**Assessment:** Both additions are accurate and fair. The qualifier "tension to be managed rather than an impossibility to be confronted" correctly identifies the key difference between the two papers' conclusions while giving Thorstad credit for making normative claims, not merely descriptive ones. The Section 4.6 addition is briefer but parallel. A reader familiar with Thorstad (2025) should find this characterization defensible.

**Verdict: CLOSED.**

---

### M9 (Section 7.1): Holistic-vs-local disanalogy between Bayesian coherence and logical validity --- WELL RESOLVED

**Pass 2 concern:** The paper's rebuttal of the constitutive-ideal defense did not develop the disanalogy between Bayesian coherence (holistic) and other constitutive ideals like logical validity (locally checkable).

**What was added:** A new paragraph in Section 7.1 reads: "There is also a disanalogy between Bayesian coherence and other constitutive ideals that limits the force of this comparison. Logical validity can be locally applied: one can check individual inference steps without surveying every consequence of every premise. Mathematical proof is similarly modular. Bayesian coherence is holistic: the entire credence function must be jointly consistent across all logically related propositions, and local correctness on individual queries does not guarantee global coherence. This makes the Bayesian ideal structurally harder to approximate than norms that admit stepwise verification."

**Assessment:** This is exactly the argument Pass 2 asked for, stated crisply. The distinction between local (step-by-step) and holistic (global joint consistency) is the right one. The claim that "local correctness on individual queries does not guarantee global coherence" is directly supported by the PSAT result in Section 4.6. A sophisticated Bayesian might respond that some norms of logical validity are also globally hard to check (e.g., consistency of a large axiomatic system), but the paper's point is about the *typical* case: most logical reasoning proceeds step-by-step, whereas Bayesian coherence is inherently a joint condition. This is a defensible distinction.

**Verdict: CLOSED.**

---

### M10 (Section 7.2): Local-tractability response + meta-problem as direct answer --- WELL RESOLVED

**Pass 2 concern:** The fragmentation rebuttal did not address whether local coherence within small fragments is computationally tractable, which is the fragmentarian's strongest response.

**What was added:** Two substantial additions to the second rebuttal paragraph:

1. A direct engagement with the local-tractability claim: "A fragmentarian may respond that each active fragment is deliberately restricted to a small, tractable subclass of propositions, so that local coherence within a fragment is computationally easy even if global coherence is not. That is true as far as it goes: local coherence over a handful of salient propositions may well be polynomial."

2. A two-pronged response: (a) the No-Escape Theorem targets the unrestricted class because a universal epistemology must handle cases where fragments grow, interconnect, or encounter novel propositions; (b) if fragments remain permanently small and isolated, tractability is preserved at the cost of an agent who can never integrate information across contexts, which is "not a vindication of Bayesian universality but an explicit restriction of scope."

A third paragraph then directly connects the meta-problem to the local-tractability response: even if each fragment is locally trivial, the question of whether the *collection* of fragments constitutes an adequate epistemic state is "not trivially decidable -- and this is the level at which the computational challenge reappears."

**Assessment:** This is the strongest improvement in the paper since Pass 2. The three-step structure -- concede local tractability, show that growth/interconnection reintroduces hardness, identify the meta-problem as the locus of computational difficulty -- is exactly right. The meta-problem argument is particularly effective: the questions it lists (are the right sentences salient? are the right fragments linked? could two fragments be unified by a missed logical relation?) are concrete and clearly computational. The conclusion that "fragmentation moves the difficulty one level up" is a precise and defensible characterization.

**One observation:** The argument that fragments which "remain permanently small and isolated" sacrifice cross-context integration is dialectically effective but could face a response: "Fragments need not be permanently isolated; the agent can occasionally merge and re-fragment." The paper does not address this iterated-fragmentation response. However, this would only reinforce the paper's point that the meta-problem (when to merge, when to re-fragment) is itself computationally nontrivial. So the omission is not a vulnerability.

**Verdict: CLOSED.** This was the most significant remaining weakness at Pass 2; it is now adequately addressed.

---

### M4 (Section 3.6): Average-case / smoothed complexity engagement --- WELL RESOLVED

**Pass 2 concern:** The paper did not engage with average-case or smoothed complexity arguments. A Bayesian familiar with Spielman and Teng (2004) could press: "NP-hardness is worst-case; natural instances may be typically easy."

**What was added:** A full paragraph in Section 3.6: "A natural response is that these are worst-case results, and that on natural instances Bayesian inference may be typically easy. The average-case objection has genuine force in restricted domains -- and smoothed analysis has shown that some NP-hard problems become tractable under mild perturbation of the input (Spielman and Teng 2004). But the relevant question for a universal epistemology is not whether most instances that happen to arise in current practice are easy. It is whether the theory provides a tractable procedure across the unrestricted class of inputs that the epistemology is advertised to cover."

This is followed by a well-constructed disanalogy: "A theory of motion that works everywhere except in chaotic regimes is still a universal theory if it characterizes those regimes and says what it predicts there. A universal Bayesian epistemology that works everywhere except on the hard instances is not analogous: it provides no characterization of which instances are hard, no principled story about what the norm prescribes when inference is intractable, and no guarantee that scientifically important questions will not fall into the hard class."

**Assessment:** This is exactly the engagement Pass 2 called for. The Spielman and Teng citation is correctly used. The physics disanalogy is effective: the three missing elements (no characterization of hard instances, no prescription for those cases, no guarantee that science avoids them) are precisely the gaps that distinguish a universal theory from one that merely works on typical cases. The worst-case benchmark is defended not as the only possible standard but as "the right one for a theory claiming universal scope."

The phrase "even if practitioners may reasonably focus on tractable subclasses" is a generous concession that prevents the argument from overreaching.

**Verdict: CLOSED.**

---

### M8 (Section 6.4): Bayesianism uniquely sensitive to individuation errors --- WELL RESOLVED

**Pass 2 concern:** The paper's response to the pragmatic objection ("every epistemology needs extra-structural inputs") did not explicitly state that Bayesianism is *uniquely* sensitive to individuation errors due to its quantitative requirements.

**What was added:** A new paragraph in Section 6.4: "Moreover, Bayesianism is uniquely sensitive to individuation errors in a way that not every epistemology is. Because Bayesian updating requires precise quantitative likelihoods, even small individuation mistakes -- treating two correlated observations as independent, or failing to recognize a redescription -- propagate into large posterior divergences. The companion paper demonstrated divergences exceeding 95 percentage points from exactly this kind of error. By contrast, an epistemology organized around qualitative hypothesis testing or refutation does not require precise likelihoods and so is not hostage to the same quantitative sensitivity. The demand for correct individuation is therefore not a generic feature of all epistemologies but a specific vulnerability of frameworks that make quantitative probability assignments constitutive of rational belief."

**Assessment:** This is the strongest available response to the "proves too much" objection at this location. The argument is clear: Bayesianism is uniquely vulnerable because it requires *quantitative* likelihoods, not merely qualitative judgments about whether evidence supports or undermines a theory. The 95-percentage-point figure gives the claim empirical bite. The comparison with qualitative epistemologies is appropriately cautious -- it does not claim that other frameworks face *no* individuation difficulties, only that they are not "hostage to the same quantitative sensitivity."

**One concern (MINOR):** The phrase "an epistemology organized around qualitative hypothesis testing or refutation" is clearly a reference to Popperian/CF approaches, but it is not explicitly named here. This is actually fine -- the paper makes the connection explicit in Section 7.6 and does not need to repeat it. Naming it here would risk making the rebuttal sound like an advertisement for a specific alternative rather than a structural observation about Bayesianism.

**Verdict: CLOSED.**

---

### N2 (Section 7.4): Specific-loss applies to universal case, not within-model statistics --- WELL RESOLVED

**Pass 2 concern:** The "specific loss" paragraph in 7.4 created a tension with the paper's concession that Bayesian statistics works inside restricted model classes. If Bayesian statistics produces agent-independent conclusions within those classes, the "loss" applies only to the universal-epistemology case.

**What was added:** A clarifying paragraph: "An important clarification: this specific loss applies to the universal-epistemology case, where the framework must cover model-class selection and not just inference within a fixed model. Within a given model class, two statisticians with the same model, data, and prior will arrive at the same posterior -- evidential support is agent-independent there. The architecture-dependence arises when the framework must also determine which model class to use, which approximations to deploy, and which features of the evidence to attend to. Those are precisely the choices that a universal epistemology cannot offload to external engineering judgment without surrendering its claim to self-sufficiency."

**Assessment:** This directly addresses the tension. The paragraph concedes agent-independence within fixed model classes (as it should) and precisely locates where architecture-dependence enters: at the level of model-class selection, approximation choice, and attention allocation. The final sentence ties this back to the self-sufficiency claim. The argument is now internally consistent: Bayesian statistics is agent-independent within its domain; Bayesian epistemology, which must also handle the *choice* of domain, is not.

**Verdict: CLOSED.**

---

### M7 (Section 5.4): Softened "ideal" to "canonical" for Solomonoff framing --- WELL RESOLVED

**Pass 2 concern:** The word "ideal" in "ideal open-world Bayesian completion" could be read as endorsing Solomonoff as the uniquely correct completion.

**What changed:** The text now reads "a canonical open-world Bayesian completion" rather than "the ideal open-world Bayesian completion." (The passage at line 79 reads: "a universal semimeasure $M(x)$ that serves as a canonical open-world Bayesian completion.")

**Assessment:** "Canonical" is the right word. It conveys that Solomonoff's prior is natural and well-motivated without implying it is the uniquely correct choice. A Jaynesian who prefers maximum entropy or an objectivist who prefers a different reference prior will not feel strawmanned.

**Verdict: CLOSED.**

---

### M11 (Section 1.1): Explicit "single credence function + conditionalization" criterion early --- WELL RESOLVED

**Pass 2 concern:** The specific criterion for what counts as Bayesian ("represents rational belief by a single credence function over propositions and governs belief change by conditionalization") was introduced only in Section 7.5. Section 1.1 should state it earlier so the criterion does not appear retroactive.

**What was added:** A paragraph in Section 1.1: "To be precise about the target: the Bayesian epistemology under examination is organized around two structural commitments: (1) rational belief is represented by a *single* credence function over propositions satisfying the probability axioms, and (2) belief change is governed by *conditionalization* on that function. Frameworks that depart from either commitment --- for example, by replacing the single credence function with a sequence of market prices, or by abandoning conditionalization in favor of some other update rule --- are successor theories rather than rescues of the Bayesian picture. Section 7.5 will return to this criterion when assessing logical induction."

**Assessment:** This is precisely the upfront statement Pass 2 recommended. The two structural commitments are stated clearly, the examples of departure (market prices, non-conditionalization) are well-chosen, and the forward reference to Section 7.5 signals that the criterion will be applied later. A reader now encounters the criterion in the introduction and is not surprised when it reappears in Section 7.5.

**Verdict: CLOSED.**

---

### Issue #5 (Section 7.1): Self-application connected to Dutch-book pragmatic justification --- WELL RESOLVED

**Pass 2 context:** The self-application argument against the idealization defense needed to connect explicitly to the Dutch-book argument's pragmatic character.

**What was added:** A paragraph in Section 7.1: "This matters specifically because of the character of the justification for coherence. The Dutch book argument is a pragmatic argument: an agent whose credences violate the probability axioms is vulnerable to a sure loss. But a pragmatic argument has action-guiding force only if the agent can identify the states she should avoid. If the agent cannot determine, even in principle by tractable means, whether her current credence state is coherent or Dutch-bookable, then the pragmatic justification loses its grip."

The paragraph then draws the explicit contrast: "Moral norms may be hard to fully comply with, but their justification does not typically rest on the agent's ability to verify her own compliance in real time. The Dutch book justification does."

**Assessment:** This is a tight and effective argument. The distinction between pragmatic justifications (which require identifiability of the states to avoid) and other kinds of justification (which may not) is philosophically well-grounded. The moral-norm comparison is well-chosen. A sophisticated Bayesian might respond that Dutch-book vulnerability is a theoretical property, not a practical detection task -- but the paper's point is that *if* the justification for coherence is pragmatic, then the agent must at minimum be able to identify coherence-violating states for the pragmatic argument to have normative grip. This is defensible.

**Verdict: CLOSED.**

---

### Issue #7 (Section 7.6): Expanded "proves too much" response --- WELL RESOLVED

**Pass 2 context:** The comparison with non-Bayesian epistemologies needed to address the objection that the computational critique proves too much (applies to all epistemologies).

**What was added:** An expanded paragraph in Section 7.6: "Non-Bayesian epistemologies may well face their own computational challenges -- generating severe tests, recognizing when a theory has been genuinely refuted, or determining which criticisms are decisive are not trivially easy tasks. Whether rival frameworks face structurally analogous impossibility results is a question this paper does not answer and cannot answer, because the specific trilemma developed here is tied to the coherence-plus-Boolean-closure package. The argument's force is targeted: it shows that the *specific* combination of global probabilistic coherence, responsiveness, and tractability is jointly unsatisfiable over unrestricted inputs. Epistemologies that do not require global coherence over a Boolean-closed proposition space -- because they operate through local criticism, qualitative assessment, or procedures that do not demand a single probabilistic credence function -- are not subject to *this* trilemma, whatever other computational difficulties they may face."

**Assessment:** This is a well-calibrated response. It concedes that non-Bayesian epistemologies face computational difficulties, names specific examples (generating severe tests, recognizing refutation, identifying decisive criticisms), and honestly states that the paper cannot determine whether those difficulties produce structurally analogous impossibilities. The key phrase "tied to the coherence-plus-Boolean-closure package" correctly identifies why the trilemma is Bayesian-specific. The final sentence is appropriately modest: "not subject to *this* trilemma, whatever other computational difficulties they may face."

A sophisticated Bayesian could still press: "Show me that critical rationalism doesn't face an analogous impossibility." But the paper's response is correct: that is a different paper's burden. The present paper's obligation is to show that its specific critique is not trivially generalizable, and it does.

**Verdict: CLOSED.**

---

## New Issues Check

Having verified all fixes, I now examine whether any of the new text introduces fresh vulnerabilities.

### Check 1: Section 3.6 -- Physics analogy for worst-case benchmark

The new text introduces a disanalogy: "A theory of motion that works everywhere except in chaotic regimes is still a universal theory if it characterizes those regimes and says what it predicts there."

**Potential vulnerability:** A Bayesian could respond: "Bayesianism *does* characterize its hard cases -- they are the ones where the network has high treewidth, unconstrained parameters, etc. And it does say what the norm prescribes there: the same thing as everywhere else, namely coherence and conditionalization. The problem is execution, not specification." This would amount to saying that Bayesianism, like GR, specifies its predictions everywhere even if computing them is hard.

**Assessment:** The paper's response is already implicit: the key difference is that GR provides a *computable* prediction for chaotic regimes (just an expensive one), whereas Bayesian epistemology provides no tractable or even verifiable prediction for its hard cases. The analogy holds because the paper's target is not mere computational expense but the combination of intractability and unverifiability. This is a potential line of Bayesian pushback but not one that undermines the paper -- the three missing elements (no characterization *internal to the norms* of which instances are hard, no prescription for what to do in those cases, no guarantee of avoidance) remain valid. **No action needed.**

### Check 2: Section 7.1 -- Dutch book pragmatic justification

The new text claims: "a pragmatic argument has action-guiding force only if the agent can identify the states she should avoid."

**Potential vulnerability:** A Bayesian could distinguish between the *justification* for a norm and the *application* of a norm. The Dutch book argument justifies the norm of coherence. The agent need not verify her own coherence in real time for the justification to go through -- the justification establishes that coherence is a desirable property, regardless of whether the agent can always check it. Analogy: the justification for truthfulness does not require a lie-detector.

**Assessment:** This is the strongest remaining line of Bayesian response to the idealization-defense rebuttal. The paper partially anticipates it by drawing the distinction between moral norms (whose justification does not rest on real-time verification) and pragmatic norms (whose justification is specifically about avoidance of exploitability). But the Bayesian could insist that the Dutch book argument is a *theoretical* justification, not a *practical* recommendation, and that theoretical justifications do not require operational verification.

This is a real philosophical disagreement, but it is not a gap in the paper's argument -- it is a substantive disagreement about the nature of pragmatic justifications that the paper has identified and taken a clear position on. The paper's position (pragmatic justifications require operational accessibility) is defensible even if not universally accepted. **Rating: MINOR.** Not a new vulnerability introduced by the fix; rather, the fix makes explicit a pre-existing philosophical choice.

### Check 3: Section 7.2 -- Fragmentation meta-problem

The new text argues that even if each fragment is locally trivial, assessing whether the *collection* of fragments is adequate reintroduces computational difficulty.

**Potential vulnerability:** A fragmentarian could respond: "We never claimed that the meta-problem must be solved by Bayesian norms. The meta-problem is a modeling choice, just like choosing a model class in statistics. This is not a distinctive failure of fragmented Bayesianism."

**Assessment:** The paper anticipates this in the "Objection: Fragmentation Was Never Meant To Be Self-Generating" subsection, where it responds that the criticism applies because the target is *universal normative theory*, not descriptive adequacy. The meta-problem response is therefore well-defended in context. **No action needed.**

### Check 4: Section 6.4 -- "Uniquely sensitive"

The new text claims Bayesianism is "uniquely sensitive to individuation errors."

**Potential vulnerability:** A Bayesian could respond: "Bayesian sensitivity to individuation errors is a feature, not a bug. It means Bayesian updating is *honest* about what your evidence supports -- it surfaces errors that other frameworks sweep under the rug. A qualitative epistemology that is 'insensitive' to individuation errors is insensitive because it is imprecise, not because it is robust."

**Assessment:** This is a real response but it actually strengthens the paper's point rather than undermining it. If Bayesianism surfaces individuation errors that other frameworks ignore, that confirms the paper's claim that Bayesianism is uniquely dependent on correct individuation. The "feature not bug" framing does not help the Bayesian universality claim -- it just redescribes the same dependency as virtuous rather than problematic. The paper's argument is about what the framework *requires*, not whether the requirement is desirable in the abstract. **No action needed.**

### Check 5: Section 7.4 -- Within-model agent-independence clarification

The new clarification notes that within a fixed model class, evidential support is agent-independent, and the architecture-dependence arises only at the level of model-class selection.

**Potential vulnerability:** A Bayesian could seize on this: "If evidential support is agent-independent within every model class, and model-class selection is just an input choice (like choosing a coordinate system in physics), then the agent-independence of evidential support is preserved at every level that matters. The 'architecture-dependence' is just a modeling decision, not an epistemological failure."

**Assessment:** The paper's final sentence of that paragraph directly addresses this: "Those are precisely the choices that a universal epistemology cannot offload to external engineering judgment without surrendering its claim to self-sufficiency." The response is that a universal epistemology must cover model-class selection, not just inference within a given class. This is a legitimate philosophical position. The Bayesian who insists that model-class selection is "just an input choice" is already conceding that Bayesian norms do not determine the choice, which is the paper's point. **No action needed.**

---

## Remaining Issues Summary (Post-Pass 3)

### CRITICAL: None

### MODERATE: None

All 8 MODERATE issues from Pass 2 are resolved. No new MODERATE issues are introduced by the revisions.

### MINOR (4 remaining from Pass 2 + 1 observation from Pass 3)

| # | Location | Issue | Status |
|---|----------|-------|--------|
| M1 | Abstract | Target characterization ("universal, self-sufficient") remains strong for sophisticated Bayesians who have already retreated from this form | Carried from Pass 1 (downgraded in Pass 2) |
| M3 | Section 2 | Pi-digit example is pedagogical but could distract pedantic readers | Carried from Pass 1 (downgraded in Pass 2) |
| M5 | Section 4.6 | Local coherence monitoring not addressed as a fallback | Carried from Pass 1 (downgraded in Pass 2) |
| M12 | Section 8 | "Compounding" claim remains informal; no formal demonstration of interaction effects | Carried from Pass 1 (downgraded in Pass 2) |
| New | Section 7.1 | Whether pragmatic justifications require operational accessibility is a philosophical choice, not a settled fact; a Bayesian could distinguish theoretical from practical justifications | New observation; not a vulnerability introduced by the fix |

---

## Overall Assessment (Pass 3)

The paper has reached a high level of argumentative rigor. All 8 MODERATE issues identified in Pass 2 have been addressed with well-targeted, well-executed text changes:

1. **Adversarial proof (N1):** The clarification that the adversary need not know the true posterior and that the checking sequence is polynomial closes the proof to the right level of rigor.

2. **Thorstad characterization (N3):** Fair and accurate. Thorstad is credited with normative conclusions, and the differentiation (tension-to-be-managed vs. impossibility-to-be-confronted) is substantive.

3. **Constitutive-ideal disanalogy (M9):** The holistic-vs-local distinction is the right argument, stated crisply and in the right place.

4. **Fragmentation rebuttal (M10):** This was the paper's weakest point at Pass 2. The three-step response -- concede local tractability, show growth reintroduces hardness, identify the meta-problem -- is the strongest available move. The fragmentation section is now the paper's best-defended rebuttal rather than its softest.

5. **Average-case complexity (M4):** The physics disanalogy (a universal theory must characterize its hard cases) is well-constructed and the Spielman & Teng citation is properly used.

6. **Evidence individuation uniqueness (M8):** The quantitative-sensitivity argument is now explicitly deployed where it is needed, with the 95-percentage-point figure providing empirical weight.

7. **Specific-loss scope (N2):** The within-model vs. universal-epistemology distinction is cleanly drawn.

8. **Solomonoff framing (M7), early criterion (M11), Dutch-book connection (#5), proves-too-much (#7):** All competently handled.

**No new MODERATE or CRITICAL issues.** The remaining MINOR issues are the kind that sharpening would improve but that no competent reviewer would identify as flaws requiring revision before publication. The paper's argument -- that logical omniscience is constitutive of coherence, that coherence is computationally intractable in unrestricted domains, and that this intractability cascades through every input to Bayes' theorem -- is now tightly argued and well-defended against the strongest available Bayesian responses.

**Bottom line:** The paper is ready for external review. The fragmentation section, which was the most likely target of serious Bayesian pushback at Pass 2, is now adequately defended. The remaining minor issues are within normal range for a philosophy paper at this stage.
