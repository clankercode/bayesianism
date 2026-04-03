# Argument/Reasoning Review: Computational Incoherence Paper

**Reviewer role:** Argument structure and reasoning checker
**Date:** 2026-04-03
**Scope:** All sections (00-abstract through 09-conclusion) checked against the P1-C4 argument map in PLAN.md

---

## 1. Logical Structure: Paper vs. Planned P1-C4 Argument

### 1.1 Mapping

| Plan element | Paper location | Status |
|---|---|---|
| **P1** (Bayesian coherence requires probability axioms over Boolean-closed space) | Section 2, Def. 2.1, Prop. 2.1 | Fully defended |
| **P2** (Boolean closure entails logical omniscience) | Section 2, Props. 2.2, 2.3, Def. 2.3 | Fully defended |
| **P3** (Logical omniscience is computationally intractable) | Section 3, citing Cooper 1990, Roth 1996 | Fully defended |
| **C1** (Bayesian coherence is intractable in logically complex spaces) | Implicit at transition from Sec. 3 to Sec. 4 | Present but not explicitly flagged as C1 |
| **P4** (Approximate inference also NP-hard) | Section 3.3, citing Dagum and Luby 1993 | Fully defended |
| **P5** (Three standard escape routes fail) | Section 3.4, citing Kwisthout et al. 2011 | Fully defended |
| **C2** (No-Escape Theorem) | Section 4, Theorem 4.5 + Corollaries 4.6, 4.8 | Fully defended; central formal result |
| **P6** (Catch-all likelihood is uncomputable in open-world case) | Section 5 | Fully defended |
| **P7** (Evidence individuation requires logical omniscience) | Section 6 | Fully defended |
| **P8** (Bounded agents cannot verify coherence) | Section 4.6, Theorem 4.10 | Fully defended |
| **C3** (Every input to Bayes' theorem is infected) | Section 8 | Fully defended via synthesis |
| **P9** (Five Bayesian defenses fail) | Section 7, subsections 7.1-7.6 | Fully defended |
| **C4** (Bayesian epistemology is computationally incoherent in unrestricted domains) | Section 9 + Abstract | Fully defended |

**Assessment:** The paper faithfully implements the planned P1-C4 structure. Every planned premise appears in the paper and receives substantive defense. Every planned conclusion is drawn. The one minor structural difference is that C1 is not explicitly labeled as a lemma in the text; the argument flows directly from Section 3's intractability results into Section 4's formal theorem. This is a presentational choice, not a logical gap.

**Rating:** No issue -- structure is sound.

### 1.2 Deductive Validity of the Four Inferences

**C1 from P1, P2, P3:** Valid. If coherence requires logical omniscience (P1+P2) and logical omniscience is intractable (P3), then coherence is intractable. This is straightforward modus ponens on the transitivity of "requires."

**C2 from C1, P4, P5:** Valid. If coherence is intractable (C1), approximation does not help (P4), and the three standard escape routes fail (P5), then no polynomial-time updater can have coherence + responsiveness. The paper's Theorem 4.5 makes this precise.

**C3 from C2, P6, P7, P8:** Valid with a caveat. C2 establishes the global impossibility. P6, P7, and P8 show that specific inputs (catch-all, evidence, verification) are individually infected. The inference to "every input is infected" is therefore an induction over the components of Bayes' theorem, not a strict deduction. See issue #3 below.

**C4 from C3, P9:** Valid. If every input is infected (C3) and no defense restores the package (P9), then the universal epistemological claim fails.

**Rating:** MINOR -- C3 involves a slight inferential gap (see issue #3).

---

## 2. Fallacies and Invalid Inferences

### Issue #1: The No-Escape Theorem's proof sketch relies on an informal step [MODERATE]

**Location:** Section 4.3, proof of Theorem 4.5

**Problem:** The critical inferential step is: "once the answers are required to arise from a single coherent posterior state, that discrimination task inherits the hard instances rather than bypassing them by local inconsistency." This is stated as though it is obvious, but it actually requires a non-trivial argument. The existing hardness results (Cooper, Dagum-Luby, Roth) concern computing or approximating $P(X \mid E)$ for specific queries. The paper's theorem needs to establish that global coherence prevents a procedure from being responsive on the easy instances while degenerating only on the hard ones. The sketch gestures at this ("the hard instances rather than bypassing them") but does not formally exclude the possibility of a procedure that is coherent everywhere, responsive on easy instances, and degenerate only on the hard subfamily.

**Why it matters:** A sophisticated reader might object that a procedure could maintain global coherence by assigning, say, the correct coherent prior as its output on all inputs, while being responsive on the subset where updating is tractable. Such a procedure would be globally coherent (it outputs a probability measure), would be responsive on the easy instances (where it can tractably update), and would fail responsiveness only on the hard instances. The theorem claims this is impossible, but the proof sketch does not clearly exclude this strategy.

**Possible defense:** The paper's Definition 4.2 (responsiveness) quantifies over an input class. If the class is "all unrestricted inputs," then the procedure must be responsive on all of them, including the hard ones. This is indeed what the definition says. But then the theorem reduces to: "no polynomial-time procedure can approximate Bayesian posteriors well enough to be responsive on all unrestricted inputs while maintaining global coherence." The coherence constraint may actually be doing less work than the paper claims -- the result might follow from P4 alone (approximation is NP-hard) without needing the coherence condition. If so, the trilemma is less a genuine three-way impossibility and more a two-way impossibility (responsiveness + tractability) with coherence added as a corollary.

**Recommendation:** The proof sketch should either (a) be tightened to show precisely where coherence does independent work beyond what the approximation-hardness results already give, or (b) acknowledge that the trilemma's primary force comes from the responsiveness-tractability pair, with coherence adding a secondary constraint. As stated, the informal step leaves a gap that a skilled Bayesian could exploit.

### Issue #2: The Rice's theorem application in Section 5.3 [MODERATE]

**Location:** Section 5.3

**Problem:** The paper argues that whether an arbitrary program $p$ predicts evidence $E$ (i.e., $P_p(E) > 0$) is undecidable by Rice's theorem. This is correct as stated. However, the transition from "the component-level membership predicate is undecidable" to "the aggregate catch-all is uncomputable" (Section 5.4) involves an additional step. The fact that individual membership is undecidable does not, by itself, entail that the infinite sum $\Lambda(E; \mathcal{N})$ is uncomputable. It could, in principle, be the case that the sum converges to a computable value even though individual terms cannot be individually decided. The paper acknowledges this implicitly by pivoting to Solomonoff's universal prior and citing Hutter (2003) for the uncomputability of $M$.

**Why it matters:** The argumentative weight does not actually rest on the Rice's theorem construction. It rests on the Solomonoff/Hutter result that the universal mixture is not finitely computable. The Rice's theorem argument is motivational rather than load-bearing. This is not a problem per se, but the paper presents it as though Section 5.3 establishes uncomputability and Section 5.4 merely reinforces it. The logical relationship is actually the reverse: Section 5.4 (Solomonoff) does the real work, and Section 5.3 (Rice) provides intuition.

**Recommendation:** Restructure the rhetoric slightly. Present the Rice's theorem argument as motivating the expectation of uncomputability, then present the Solomonoff/Hutter result as the actual proof. Currently the section reads as though Rice's theorem alone establishes the conclusion.

### Issue #3: The "every input is infected" claim in C3 [MINOR]

**Location:** Section 8

**Problem:** C3 says "every input to Bayes' theorem -- the hypothesis space, the catch-all likelihood, the evidence, and the agent's own coherence -- is infected by computational intractability." The paper establishes this for three specific inputs (catch-all, evidence, hypothesis space) plus verification. But Bayes' theorem also requires the prior $P(H_i)$ and the likelihoods $P(E \mid H_i)$ for the named hypotheses. The paper does not specifically argue that computing named-hypothesis likelihoods is intractable (this would follow from the general intractability results in Section 3, but is not separately discussed in the cascading-indeterminacy framework). The claim "every input" is therefore slightly broader than what is separately demonstrated in the unification argument. The general intractability results from Section 3 cover it, but Section 8's specific enumeration does not.

**Recommendation:** Either acknowledge that the named-hypothesis likelihoods are covered by the general Section 3 results rather than by a separate structural argument, or add a brief note in Section 8 about why this component is also vulnerable. This is minor because the general results do cover it.

---

## 3. Proportionality of Conclusions to Premises

### Issue #4: The conclusion is well-calibrated throughout -- with one exception [MINOR]

The paper is unusually careful about proportionality. The abstract, introduction (Section 1.4), and conclusion (Section 9) all state explicit scope limitations: Bayesian statistics survives, tractable restricted domains are conceded, no replacement epistemology is proposed. The narrowed thesis ("Bayesian epistemology as a universal, self-sufficient normative theory fails in unrestricted domains") is consistently maintained.

**The exception** is in Section 8's compounding language. The paper says "the three failures do not merely coexist; they compound" and describes the posterior as "triply underdetermined." But the paper has not shown that the three indeterminacies are probabilistically or logically independent in a way that would justify multiplicative compounding. It is possible that in many realistic cases, resolving one indeterminacy (e.g., fixing the hypothesis space) substantially constrains the others (e.g., the catch-all becomes better defined). The "cascading" framing is evocative but slightly stronger than what the formal results establish. The individual results are proved; their synergistic amplification is asserted rather than demonstrated.

**Rating:** MINOR. The individual results are each independently strong enough to support the conclusion. The compounding claim adds rhetorical force but is not load-bearing.

---

## 4. Implicit Premises

### Issue #5: The implicit premise that normative theories must be self-applying [MODERATE]

**Location:** Throughout, but especially Section 4.6 and Section 7.1

**Problem:** A key implicit premise, used repeatedly but never explicitly argued for, is that a normative theory of rational belief must be *self-applying*: the agent to whom the norm is addressed must be able to determine, at least in principle, whether she is complying with it. This premise does substantial work:

- It converts the verification corollary (Theorem 4.10, PSAT is NP-complete) from a technical result into a philosophical objection.
- It grounds the critique of the idealization defense (Section 7.1): the claim that a "frictionless plane" ideal fails because the agent cannot measure her distance from it.
- It distinguishes the paper's contribution from Thorstad's complexity-coherence trade-off: the paper claims to show not just that coherence is expensive but that compliance is uncheckable.

The premise is plausible and perhaps even widely accepted. But it is not trivially true. Many normative theories in ethics and epistemology are not self-applying in this sense. Consequentialism, for example, tells agents to maximize good outcomes, but agents cannot always determine whether they have done so. Deontological ethics prescribes rules whose application to specific cases can be deeply unclear. If non-self-applicability were always fatal to a normative theory, few theories would survive. The paper owes at least a brief argument for why this particular demand is appropriate *here* -- specifically, why the Bayesian case is worse than ordinary normative opacity.

**The paper does gesture at this:** the frictionless-plane analogy is discussed, and the paper argues that physics can characterize deviations from ideals while Bayesian agents cannot. But this is a disanalogy with physics, not a general argument that normative theories must be self-applying.

**Recommendation:** Add a brief explicit defense of the self-application requirement, acknowledging that many norms are not self-applying but arguing that the Bayesian case is special because (a) the Dutch book argument is the primary justification for the norms, and (b) Dutch book reasoning requires that the agent be able to assess her own coherence to be action-guiding. This would close the gap.

### Issue #6: The implicit premise that "universality" is essential to Bayesian epistemology [MINOR]

**Location:** Throughout

**Problem:** The paper repeatedly targets "Bayesian epistemology as a universal, self-sufficient normative theory." But many contemporary Bayesian epistemologists do not hold this strong universality thesis. Moderate Bayesians might say: "Bayesian norms are the right norms in principle, but their application requires judgment about model specification, and the norms work better in some domains than others." If this moderate position is the live Bayesian view, then the paper may be attacking a position that few sophisticated defenders actually hold.

**The paper partially addresses this:** Section 1.1 quotes Earman and Jaynes as representatives of the ambitious universalist position, and Section 1.4 is explicit about scope. Section 7 engages with moderate positions (fragmentation, resource-rationality). But the paper could do more to establish that the universality thesis is actually held by identifiable defenders, rather than being a constructed target.

**Rating:** MINOR. The universality thesis is well-evidenced by the Earman and Jaynes quotes, and the LessWrong rationalist audience (stated in PLAN.md as the primary audience) does often hold something close to this view. But academic philosophers may find the target slightly straw-flavored.

---

## 5. "Proves Too Much" Objection

### Issue #7: Adequacy of the "proves too much" response [MODERATE]

**Location:** Sections 1.4, 7.6, 9.4

**Problem:** The paper addresses the "proves too much" worry (that the argument defeats all epistemologies, not just Bayesianism) in three places:

1. Section 1.4: "Frameworks that do not require global probabilistic coherence over Boolean-closed proposition spaces -- for instance, those that evaluate theories by their performance under criticism and severe testing rather than by their position in a globally coherent probability distribution -- are not subject to the same impossibility result."
2. Section 7.6: "Popperian critical rationalism... and Critical Fallibilism... are largely immune to the no-escape theorem because they do not require a globally coherent system of probabilistic credences."
3. Section 9.4: "Because this framework does not require degrees of belief over Boolean-closed proposition spaces, it avoids the no-escape theorem developed here."

**The response is structurally correct** but insufficiently developed. The paper identifies the right criterion (the argument targets theories that require global probabilistic coherence over Boolean-closed spaces), and it correctly notes that Popperian approaches do not have this requirement. However, the response has two weaknesses:

**First weakness:** The paper does not address whether non-Bayesian epistemologies face *analogous* impossibility results of their own. A critic could say: "Fine, Popperians don't need coherence. But do they need something else that is equally intractable? For instance, does 'severe testing' require determining all the ways a theory could fail, which might face its own intractability?" The paper simply asserts that the specific trilemma does not apply to non-Bayesian frameworks without checking whether a structurally similar trilemma does.

**Second weakness:** The paper does not address intermediate positions. What about an epistemology that uses probabilistic reasoning locally but does not require global coherence? The no-escape theorem would not apply (no global coherence demand), but such a view might still be called "Bayesian" in a loose sense. The paper's response works against strong universalist Bayesianism but may not clearly demarcate the boundary cases.

**Recommendation:** Add a paragraph acknowledging that non-Bayesian epistemologies may face their own computational challenges, while maintaining that the *specific* trilemma is tied to the coherence + Boolean closure package. Also briefly address the intermediate case of local-but-not-global Bayesianism (this connects to the fragmentation discussion in Section 7.2 but is not explicitly revisited in the "proves too much" context).

---

## 6. Narrowed Thesis Consistency

### Issue #8: Thesis maintenance across sections [MINOR]

The narrowed thesis ("Bayesian epistemology, as a universal, self-sufficient normative theory, is computationally incoherent in unrestricted, logically complex, open-world domains") is stated consistently in:

- Abstract (line 3)
- Section 1, paragraph 2
- Section 1.3, final paragraph
- Section 1.4 (explicit scope limitations)
- Section 3.1 ("claim is narrower and philosophically more important")
- Section 4 opening paragraph
- Section 4.7 (scope clarification)
- Section 7 opening paragraph
- Section 8 penultimate paragraph
- Section 9 opening paragraph

I found no section where the paper clearly overclaims beyond this thesis. The paper is disciplined about maintaining qualifiers like "in unrestricted domains," "for bounded agents," "as a universal theory," etc.

**One borderline case:** Section 5's title "The Uncomputable Catch-All" is slightly sensational relative to the section's actual conclusion, which is the careful disjunctive claim that the catch-all is "either not internally determined or not computable." The title suggests uncomputability is the headline result; the text is more nuanced. This is a minor titling issue, not a substantive overclaim.

**Rating:** MINOR.

---

## 7. Concession Consistency

### Issue #9: Concessions are maintained throughout [No issue]

The paper makes two primary concessions:

1. **Tractable restricted domains:** Conceded in Section 1.4, Section 3.5, Section 3.7 (objection/response), Section 4.5 (Dagum and Luby 1997 positive result), Section 4.7 (objection/response), Section 5.2 (finite residuals), Section 6.4 (objection/response), Section 7 opening, Section 8 penultimate paragraph, Section 9.2.

2. **Bayesian statistics survives:** Conceded in Section 1.1, Section 1.4, Section 3.6 final paragraph, Section 4 opening and closing, Section 5.4 ("does not target all probabilistic reasoning"), Section 7 opening, Section 9.1-9.2.

Both concessions are maintained consistently. I found no section where the paper claims that Bayesian statistics is threatened or that all restricted-domain Bayesian reasoning is impossible.

**Rating:** No issue.

---

## Summary of Issues

| # | Issue | Section(s) | Rating |
|---|---|---|---|
| 1 | No-Escape Theorem proof sketch has an informal gap; the role of the coherence constraint in the trilemma needs tightening | 4.3 | MODERATE |
| 2 | Rice's theorem does not by itself establish aggregate uncomputability; the argumentative weight is carried by the Solomonoff/Hutter result, but the rhetoric suggests otherwise | 5.3-5.4 | MODERATE |
| 3 | "Every input is infected" claim slightly broader than the enumeration in Section 8 (named-hypothesis likelihoods not separately discussed) | 8 | MINOR |
| 4 | "Cascading/compounding" language in Section 8 is slightly stronger than what is formally established | 8 | MINOR |
| 5 | The self-application requirement for normative theories is an implicit premise that does substantial work but is never explicitly defended | 4.6, 7.1 | MODERATE |
| 6 | The "universality" target may be stronger than what most sophisticated Bayesians actually hold | Throughout | MINOR |
| 7 | The "proves too much" response is structurally correct but does not address whether rival epistemologies face analogous impossibility results | 1.4, 7.6, 9.4 | MODERATE |
| 8 | Section 5 title ("The Uncomputable Catch-All") is slightly sensational relative to the section's careful disjunctive conclusion | 5 | MINOR |
| 9 | Concessions consistently maintained | Throughout | No issue |

**CRITICAL issues:** 0
**MODERATE issues:** 4 (Issues #1, #2, #5, #7)
**MINOR issues:** 5 (Issues #3, #4, #6, #8, #9 is no issue)

---

## Overall Assessment

The paper's argument structure is sound at the macro level. The P1-C4 chain is faithfully implemented, each premise is defended, and each conclusion follows from its premises. The narrowed thesis is maintained with unusual discipline throughout all nine sections, and the two key concessions (tractable restricted domains, Bayesian statistics survives) are never contradicted.

The four moderate issues are worth addressing before submission:

- **Issue #1** (No-Escape Theorem proof gap) is the most important. The theorem is the paper's centerpiece, and a skilled Bayesian reviewer will probe whether the coherence constraint does genuinely independent work in the trilemma or whether the impossibility reduces to the known approximation-hardness results with coherence as a corollary. Tightening this step would substantially strengthen the paper.

- **Issue #5** (implicit self-application premise) matters because it underlies the paper's claimed advance over Thorstad's complexity-coherence trade-off. If the self-application requirement is not explicitly defended, the differentiation from Thorstad becomes less sharp.

- **Issue #7** (proves too much) is the standard worry for any critique paper. The response is structurally sound but needs one more paragraph to be fully convincing.

- **Issue #2** (Rice's theorem rhetoric) is the easiest to fix: a small restructuring of the presentation order in Section 5 would resolve it.

The paper does not contain any fallacies, equivocations, or invalid inferences. Its reasoning is careful and its scope limitations are honestly maintained. The argument is one of the more disciplined philosophical critiques I have reviewed in this project.
