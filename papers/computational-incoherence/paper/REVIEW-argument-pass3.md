# Argument/Reasoning Review (Pass 3): "Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology"

**Reviewer role:** Argument structure and reasoning checker (Round 3)
**Date:** 2026-04-03
**Scope:** Sections that changed since Pass 2 (01, 03, 04, 05, 06, 07, 09), with cross-reference to unchanged sections (02, 08) where relevant
**Purpose:** Verify that the fixes for Pass 2 MODERATE issues #5, #11, and #7 are adequate; check whether new text introduces any new structural concerns; report any remaining or new MODERATE+ issues.

---

## 0. Status of Pass 2 Issues After Revisions

### Issue #5 (self-application premise): RESOLVED

**Pass 2 status:** LOW-MODERATE. The paper motivated the self-application demand at three points (Sections 1.4, 3.6, 4.6) but never explicitly defended it. The missing link was: "A norm whose compliance cannot be assessed by the agent to whom it is addressed lacks action-guiding force, *specifically because* the Dutch book justification for that norm is pragmatic."

**What changed (Section 7.1):** The paper now contains the explicit defense. The key passage reads:

> "This matters specifically because of the character of the justification for coherence. The Dutch book argument is a pragmatic argument: an agent whose credences violate the probability axioms is vulnerable to a sure loss. But a pragmatic argument has action-guiding force only if the agent can identify the states she should avoid. If the agent cannot determine, even in principle by tractable means, whether her current credence state is coherent or Dutch-bookable, then the pragmatic justification loses its grip."

This is precisely the argument Pass 2 identified as missing. The passage goes further and draws the distinction from moral norms:

> "This distinguishes the self-application demand from a generic complaint about unattainable ideals. Moral norms may be hard to fully comply with, but their justification does not typically rest on the agent's ability to verify her own compliance in real time. The Dutch book justification does."

**Assessment:** The explicit connection between self-application and the pragmatic (Dutch-book) justification is now stated. The distinction from moral norms preempts the most obvious counterexample ("virtue ethics is not self-applying either"). The argument is now complete at the point where it does its heaviest philosophical work (Section 7.1, the idealization defense).

Additionally, Section 7.1 now includes a holistic-vs-local disanalogy paragraph distinguishing Bayesian coherence from other constitutive ideals:

> "Logical validity can be locally applied: one can check individual inference steps without surveying every consequence of every premise. Mathematical proof is similarly modular. Bayesian coherence is holistic: the entire credence function must be jointly consistent across all logically related propositions, and local correctness on individual queries does not guarantee global coherence."

This strengthens the case by showing that the self-application problem is structurally worse for Bayesian coherence than for norms that admit stepwise verification.

**Verdict: RESOLVED.** The premise is now explicitly stated and defended with the right argument. No further work needed.

---

### Issue #11 (fragmentation local-tractability objection): RESOLVED

**Pass 2 status:** MODERATE. The paper had the right answer (the meta-problem of assessing fragmentation adequacy) but did not deploy it as a direct response to the most natural fragmentarian objection (each fragment is small enough that local coherence is computationally trivial).

**What changed (Section 7.2):** Two additions address this directly.

First, the paper now explicitly states and engages the local-tractability response:

> "A fragmentarian may respond that each active fragment is deliberately restricted to a small, tractable subclass of propositions, so that local coherence within a fragment is computationally easy even if global coherence is not. That is true as far as it goes: local coherence over a handful of salient propositions may well be polynomial."

This concedes the valid part of the objection rather than ignoring it.

Second, the paper directly connects the meta-problem as the answer to this objection:

> "But the No-Escape Theorem targets the unrestricted class precisely because a universal epistemology must handle the cases where fragments grow, interconnect, or encounter novel propositions that do not fit neatly into the existing structure. If the fragment remains permanently small and isolated, tractability is preserved at the cost of an agent who can never integrate information across contexts -- which is not a vindication of Bayesian universality but an explicit restriction of scope."

Third, the paper adds an explicit paragraph on the meta-problem:

> "Even if each fragment is locally trivial, the question of whether the *collection* of fragments constitutes an adequate epistemic state is not trivially decidable -- and this is the level at which the computational challenge reappears."

**Assessment:** The rebuttal now has the correct three-step structure:
1. Concede that individual fragments can be locally trivial.
2. Argue that permanently small, isolated fragments sacrifice universality (the agent can never integrate cross-context information).
3. Argue that assessing the adequacy of the fragmentation architecture is itself computationally nontrivial -- the meta-problem.

The local-tractability objection is now directly addressed. The connection between the meta-problem and the original computational critique is made explicit. The convergent concern from both the argument review and the Bayesian review (Pass 2) has been resolved.

**Verdict: RESOLVED.** The fragmentation rebuttal is now complete.

---

### Issue #7 (proves-too-much response): RESOLVED

**Pass 2 status:** LOW-MODERATE. The paper correctly identified the structural criterion (global probabilistic coherence over Boolean-closed spaces) that makes Bayesianism uniquely vulnerable, but did not address whether rival epistemologies face structurally analogous trilemmas.

**What changed (Section 7.6):** The paper now contains an expanded response that does three things:

First, it acknowledges that non-Bayesian epistemologies may face their own computational challenges:

> "Non-Bayesian epistemologies may well face their own computational challenges -- generating severe tests, recognizing when a theory has been genuinely refuted, or determining which criticisms are decisive are not trivially easy tasks."

Second, it explicitly argues that the specific trilemma is tied to the coherence + Boolean closure package:

> "Whether rival frameworks face structurally analogous impossibility results is a question this paper does not answer and cannot answer, because the specific trilemma developed here is tied to the coherence-plus-Boolean-closure package."

Third, it explains why the argument has targeted rather than universal force:

> "The argument's force is targeted: it shows that the *specific* combination of global probabilistic coherence, responsiveness, and tractability is jointly unsatisfiable over unrestricted inputs. Epistemologies that do not require global coherence over a Boolean-closed proposition space -- because they operate through local criticism, qualitative assessment, or procedures that do not demand a single probabilistic credence function -- are not subject to *this* trilemma, whatever other computational difficulties they may face."

**Assessment:** This is now a complete response. The paper (a) concedes that rivals may face computational difficulties, (b) explicitly declines to claim that rivals are immune to all impossibility results, and (c) explains why the *specific* trilemma is structurally tied to coherence + Boolean closure. The response avoids both overclaiming ("Popper has no computational problems") and underclaiming ("we don't know whether the argument proves too much"). It carves out the precise escape clause: the trilemma requires global probabilistic coherence, and epistemologies that do not require this are not subject to it.

**Verdict: RESOLVED.** The proves-too-much response is now adequate for both the primary audience and academic philosophy reviewers.

---

## 1. New Text Analysis: Section 01 (Introduction)

### 1.1 Bayesian Target Criterion (Section 1.1, new)

The paper adds an explicit criterion for identifying the Bayesian epistemology under examination:

> "the Bayesian epistemology under examination is organized around two structural commitments: (1) rational belief is represented by a *single* credence function over propositions satisfying the probability axioms, and (2) belief change is governed by *conditionalization* on that function."

**Assessment:** This is a valuable addition. It gives the paper a precise target criterion that can be applied to each defense in Section 7 (e.g., logical induction fails criterion (2), fragmentation modifies criterion (1)). It also preempts the objection that the paper attacks a straw man by defining precisely what it attacks.

One potential concern: the criterion is stated as a conjunction of two commitments, but the paper does not explicitly argue that both commitments are necessary for the full Bayesian epistemological ambition. The reader might ask whether a framework satisfying (1) but not (2) (e.g., Jeffrey conditionalization or probability kinematics) would escape the critique. The paper does not address this variant. However, this is a MINOR scope issue rather than a structural problem -- the paper's complexity results target coherence (commitment (1)), and commitment (2) is not the load-bearing premise in the No-Escape Theorem. The theorem would apply to any updating rule that preserves global coherence, not only to strict conditionalization.

**Verdict: No issue.** The target criterion is a net improvement.

---

## 2. New Text Analysis: Section 03 (Intractability)

### 3.6 Average-Case Complexity Engagement (new)

The paper adds a paragraph in Section 3.6 addressing the average-case objection:

> "A natural response is that these are worst-case results, and that on natural instances Bayesian inference may be typically easy. The average-case objection has genuine force in restricted domains -- and smoothed analysis has shown that some NP-hard problems become tractable under mild perturbation of the input (Spielman and Teng 2004). But the relevant question for a universal epistemology is not whether most instances that happen to arise in current practice are easy."

The argument continues by distinguishing a universal epistemology from a theory of motion: a theory of motion that works everywhere except in chaotic regimes is still universal if it characterizes those regimes and says what it predicts there. A Bayesian epistemology that works everywhere except on hard instances provides no characterization of which instances are hard, no principled prescription for intractable cases, and no guarantee that scientifically important questions will not fall in the hard class.

**Assessment:** This is a strong engagement with the average-case objection. The physics analogy is apt: the disanalogy is that Bayesian epistemology provides no characterization of which instances are hard. The Spielman and Teng citation is appropriate and gives the objection its strongest form before rebutting it.

One subtlety worth noting: the claim "no guarantee that scientifically important questions will not fall into the hard class" is correct but could be strengthened by observing that many scientifically important problems *do* involve multiply-connected networks (e.g., gene regulatory networks, climate models, epidemiological models with latent variables). This would convert the "no guarantee" into a positive claim. However, the paper's current formulation is more cautious and proportional, which is appropriate.

**Verdict: No issue.** The average-case engagement is well-handled.

---

## 3. New Text Analysis: Section 07 (Bayesian Defenses)

### 7.1 Dutch Book Pragmatic Justification (new)

Analyzed above under Issue #5. The new text is well-structured and addresses the right concern.

### 7.1 Holistic-vs-Local Disanalogy (new)

The paper adds:

> "Logical validity can be locally applied: one can check individual inference steps without surveying every consequence of every premise. Mathematical proof is similarly modular. Bayesian coherence is holistic..."

**Assessment:** This is a useful structural observation. It strengthens the self-application argument by showing that Bayesian coherence is structurally harder to approximate than stepwise-verifiable norms. No issues.

### 7.2 Local-Tractability Response (new)

Analyzed above under Issue #11. The new text is well-structured and addresses the right concern.

### 7.6 Expanded Proves-Too-Much Response (new)

Analyzed above under Issue #7. The new text is well-structured and addresses the right concern.

---

## 4. Check for New Structural Concerns in Changed Sections

### Concern A: Potential tension between Section 1.1 target criterion and Section 7.5 verdict

Section 1.1 defines the Bayesian target as requiring (1) a single credence function and (2) conditionalization. Section 7.5 (logical induction) argues that logical induction fails this criterion and is "best treated as a successor theory." But Section 7.5 already existed and was not flagged in Pass 2. The new target criterion in 1.1 *strengthens* the logical induction argument by giving it a precise benchmark. The forward reference ("Section 7.5 will return to this criterion") connects the two passages.

**Verdict: No issue.** The new criterion strengthens rather than undermines the logical induction assessment.

### Concern B: Self-application argument in 7.1 -- does it overreach?

The new passage in Section 7.1 argues that the Dutch book justification "loses its grip" when the agent cannot verify coherence. A Bayesian might respond: "The Dutch book argument establishes that coherence is the *correct* norm, even if verifying compliance is hard. Verification difficulty does not make the norm incorrect; it makes compliance harder." The paper's response is that this retreats to the weaker position already analyzed in the same subsection (Bayesianism as "an abstract correctness schema whose application depends on non-Bayesian auxiliary choices").

**Assessment:** The dialectical structure is sound. The paper distinguishes between (a) the Dutch book argument as a justification for *why* one should be coherent and (b) coherence as a norm one should try to satisfy. The self-application point targets (a): if the reason for being coherent is avoidance of sure loss, and the agent cannot assess whether she is avoiding sure loss, then the *reason* has lost its action-guiding force. The norm may still be "correct" in some abstract sense, but the justification no longer motivates the agent. This is a defensible philosophical position.

There is a possible gap: one could argue that Dutch book arguments are not the *only* justification for coherence. Representation theorems (de Finetti, Savage) provide a different justification that does not depend on the agent's ability to verify compliance -- they show that coherence is constitutive of having preferences that satisfy certain axioms. The paper does not explicitly address representation-theorem justifications as distinct from Dutch book justifications.

However, this is not a new concern introduced by the revisions. The paper has always targeted the Dutch book justification as "the standard foundation for probabilism" (Section 1.2). And representation-theorem justifications face their own version of the self-application problem: an agent whose preferences are revealed to violate the axioms cannot, under computational constraints, determine which preferences to revise. The gap is real but MINOR rather than MODERATE.

**Verdict: MINOR.** The paper could note that representation-theorem justifications face a parallel self-application problem, but this is not required for the argument to succeed.

### Concern C: Section 7.6 -- does the expanded proves-too-much passage create an undefended claim about CF?

The paper says:

> "Popperian critical rationalism, and what Elliot Temple develops under the label of Critical Fallibilism, are largely immune to the no-escape theorem because they do not require a globally coherent system of probabilistic credences in the first place."

This is a claim about CF that the paper does not develop in detail. A critic could ask: "How do you know CF does not require anything functionally equivalent to global coherence? What if CF's requirement that ideas be assessed 'by criticism' generates its own intractability?"

**Assessment:** The paper immediately hedges:

> "That does not show that critical rationalism is correct, nor that it is free of all computational difficulty. Non-Bayesian epistemologies may well face their own computational challenges..."

The hedge is adequate. The claim is narrow: CF does not require *global probabilistic coherence over Boolean-closed proposition spaces*, which is the specific structural feature targeted by the No-Escape Theorem. This is a straightforward observation about the structural commitments of the two frameworks, not a claim about CF's overall computational tractability.

**Verdict: No issue.** The claim is narrow and appropriately hedged.

### Concern D: Section 3.6 -- does the average-case paragraph create a tension with Section 3.5?

Section 3.5 concedes that tractable cases exist. Section 3.6 addresses the average-case objection. These two sections could potentially create a tension: 3.5 concedes tractability in restricted cases, while 3.6 addresses the claim that *most* cases might be tractable. But the paper handles the distinction cleanly: 3.5 is about *identified* tractable subclasses (bounded treewidth, local variance bound), while 3.6 is about the *statistical distribution* of hard vs. easy instances. The physics analogy in 3.6 (characterizing which instances are hard) connects the two: even if most instances are easy, Bayesian epistemology provides no principled way to identify which ones are hard.

**Verdict: No issue.** The two subsections address different objections and are consistent.

---

## 5. Remaining Issues from Pass 2

### Issue #3 (MINOR, Pass 1): "Every input is infected" slightly broader than enumeration

**Status:** Unchanged. Section 8 discusses catch-all, evidence, hypothesis space, and verification, but the named-hypothesis likelihoods $P(E \mid H_i)$ are covered only by the general Section 3 intractability results, not by a separate structural argument. This remains a minor gap in the synthesis but does not affect the argument's soundness -- the general intractability of $P(E \mid H_i)$ follows from the Section 3 results.

**Verdict: Remains MINOR.**

### Issue #4 (MINOR, Pass 1): "Cascading/compounding" language

**Status:** Unchanged. Section 8 still says "the three failures do not merely coexist; they compound," but the surrounding text provides a concrete narrative. Not load-bearing.

**Verdict: Remains MINOR.**

### Issue #6 (MINOR, Pass 1): Universality target may be stronger than some sophisticated Bayesians hold

**Status:** Partially addressed. The new target criterion in Section 1.1 sharpens the target. The Earman and Jaynes citations provide evidence that the universality thesis has been seriously held. A Bayesian who has already abandoned universality will agree with the paper's conclusion. The paper could note this explicitly ("If you have already abandoned the universality claim, our argument confirms rather than contests your position"), but this is not structurally necessary.

**Verdict: Remains MINOR.**

### Issue #10 (MINOR, Pass 2): Unrestricted-class quantifier does philosophical work

**Status:** Unchanged. The theorem's force depends on the universality of the quantifier, which depends on the universality claim. This is a feature of the argument's conditional structure, not a flaw.

**Verdict: Remains MINOR.**

### Issue #12 (MINOR, Pass 2): Winner reversal connection thinner than catch-all and evidence connections

**Status:** Unchanged. Sections 5 and 6 each devote full sections to their connections; winner reversal gets a compressed treatment in Section 8. Defensible on scope grounds.

**Verdict: Remains MINOR.**

---

## 6. Summary of All Issues (Pass 3)

### CRITICAL: 0

No critical issues identified.

### MODERATE: 0

All three MODERATE/LOW-MODERATE issues from Pass 2 have been resolved:

| # | Issue | Resolution |
|---|---|---|
| 5 | Self-application premise implicit | RESOLVED -- Section 7.1 now explicitly connects self-application to the pragmatic (Dutch-book) justification, distinguishes from moral norms, and adds holistic-vs-local disanalogy |
| 11 | Fragmentation rebuttal gap | RESOLVED -- Section 7.2 now directly addresses local-tractability objection, concedes local trivality, argues permanently small fragments sacrifice universality, and connects meta-problem as the answer |
| 7 | Proves-too-much incomplete | RESOLVED -- Section 7.6 now acknowledges rivals' computational challenges, explicitly ties the trilemma to coherence + Boolean closure, and explains why the argument is targeted rather than universal |

### MINOR: 6

| # | Issue | Section(s) | Status |
|---|---|---|---|
| 3 | "Every input is infected" slightly broader than Section 8 enumeration | 8 | Unchanged from Pass 1 |
| 4 | "Cascading/compounding" language slightly stronger than formally established | 8 | Unchanged from Pass 1 |
| 6 | Universality target may be stronger than what some sophisticated Bayesians hold | Throughout | Unchanged; partially mitigated by new Section 1.1 target criterion |
| 10 | Theorem's force depends on unrestricted-class quantifier inheriting weight from universality claim | 4.1-4.2 | Unchanged from Pass 2 |
| 12 | Winner reversal connection to logical omniscience thinner than catch-all and evidence connections | 8 | Unchanged from Pass 2 |
| 13 (new) | Representation-theorem justifications for coherence not addressed alongside Dutch book justification | 7.1 | New -- MINOR; the paper targets the Dutch book justification as the "standard foundation" and could briefly note that representation-theorem justifications face a parallel self-application problem |

---

## 7. Overall Assessment (Pass 3)

The paper has resolved all MODERATE and LOW-MODERATE issues identified in Pass 2. The three targeted revisions are each well-executed:

1. **Self-application (Issue #5):** The explicit defense connecting self-application to the Dutch book justification's pragmatic character is exactly what was needed. The distinction from moral norms and the holistic-vs-local disanalogy provide additional structural support. This was the paper's most philosophically exposed point; it is now adequately defended.

2. **Fragmentation (Issue #11):** The local-tractability response is now directly engaged. The concession-then-rebuttal structure (concede local trivality, argue it sacrifices universality, then redirect to the meta-problem) is dialectically clean. This was the point most likely to attract informed Bayesian criticism; it is now substantially strengthened.

3. **Proves-too-much (Issue #7):** The expanded response in Section 7.6 is honest about rivals' potential computational challenges while precisely identifying why the *specific* trilemma targets coherence + Boolean closure. The passage is well-calibrated: it avoids both overclaiming (CF is free of all computational difficulty) and underclaiming (we cannot say whether our argument proves too much).

No new MODERATE or CRITICAL issues were introduced by the revisions. The new text in Sections 1.1 (target criterion), 3.6 (average-case engagement), 7.1 (pragmatic justification, holistic-vs-local disanalogy), 7.2 (local-tractability response), and 7.6 (expanded proves-too-much) are all consistent with the paper's existing argument structure and do not create tensions or gaps.

The six remaining MINOR issues are genuine observations but none affects the argument's soundness. They represent points where the paper could be marginally strengthened but does not need to be for the argument to succeed.

**Bottom line:** The argument structure is sound. No MODERATE or CRITICAL issues remain. The paper is ready for external review from an argument-structure perspective. The P1-C4 chain is faithfully implemented, all inferences are valid, the narrowed thesis is consistently maintained, concessions are never contradicted, and the strongest Bayesian counterarguments are now directly engaged at every point where they are raised.
