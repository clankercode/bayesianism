# Argument & Reasoning Review: The Compounding Problem

**Reviewer:** Argument-Reasoning-Checker (specialist subagent)
**Date:** 2026-04-03
**Scope:** Full paper (Sections 00-abstract through 06-discussion)
**PLAN.md argument map:** P1--P5 -> C1--C2

---

## 1. Argument Map (As Written)

The paper's actual inferential structure, extracted from the text:

```
P1: Catch-all indeterminacy produces posterior indeterminacy Delta_c
    (cited from Paper 1; 37-pp spread, up to 75 pp sequential)
    [Section 2.1; inference type: citation/empirical]

P2: Evidence individuation uncertainty produces posterior indeterminacy Delta_e
    (cited from Paper 2; 30-45 pp moderate, >95 pp extreme)
    [Section 2.2; inference type: citation/empirical]

P3: Prior-redistribution freedom produces posterior indeterminacy Delta_r
    (cited from Paper 3; can reverse winner entirely)
    [Section 2.3; inference type: citation/empirical]

P4: The three gaps are not independent --- they share structural inputs
    to Bayes' theorem and interact through cross-terms:
    (a) Catch-all sensitivity depends on individuation through S(E_j)
        [Proposition 1, Section 3.2.1]
    (b) Redistribution changes p_c, scaling lambda's impact
        [Proposition 2, Section 3.2.2]
    (c) Individuation affects what "reasonable" redistribution means
        [Section 3.2.3; qualitative argument]
    (d) Three-way interaction: non-zero third-order mixed partial
        [Section 3.3; formal + numerical]
    [Section 3; inference type: deductive (formal derivation)]

---

C1: The compound posterior indeterminacy Delta_total is strictly
    super-additive: Delta_total > Delta_c + Delta_e + Delta_r,
    and approximately multiplicative:
    Delta_total ~ (1+Delta_c)(1+Delta_e)(1+Delta_r) - 1
    [Compounding Theorem, Section 3.4; from P1-P4 by formal proof]

P5: Even under charitable "small in practice" assumptions for each
    individual gap (~15% each), the compound indeterminacy exceeds
    decision-relevant thresholds (48 pp in the drug trial scenario)
    [Section 4; inference type: computational demonstration]

P6 (implicit): The "each problem is small in practice" defense
    assumes independence and additivity of the gaps.
    [Section 1.2-1.3; inference type: interpretive/reconstructive]

---

C2: The "each problem is small in practice" defense of Bayesian
    epistemology fails on its own terms, because it implicitly
    assumes the problems are independent and additive.
    [Section 6; from C1, P5, P6 by modus ponens]

C3 (stronger, stated in Discussion): Bayesian epistemology in
    open-world settings produces a function of three unknowable
    parameters rather than determinate degrees of belief; it is
    not a self-sufficient epistemology of science.
    [Section 6.3; from C2 + auxiliary premises about what
    "self-sufficient epistemology" requires]
```

### Comparison with PLAN.md Argument Map

The PLAN.md specifies P1-P5 -> C1-C2. What was actually written:

| PLAN.md | As Written | Match? |
|---------|-----------|--------|
| P1 (catch-all) | Faithfully executed in Section 2.1 | Yes |
| P2 (individuation) | Faithfully executed in Section 2.2 | Yes |
| P3 (redistribution) | Faithfully executed in Section 2.3 | Yes |
| P4 (non-independence) | Faithfully executed in Section 3, with formal propositions | Yes |
| P5 (15% each -> >60% compound) | **Partially modified.** The demo uses 14-25 pp individual gaps and gets 48 pp compound, not >60%. The paper honestly reports this. The "60%" figure from the plan was aspirational; the actual result is 48 pp. | Modified |
| C1 (super-additive bound) | Faithfully executed (Compounding Theorem, Section 3.4) | Yes |
| C2 ("small in practice" defense fails) | Faithfully executed, though the argument relies on an implicit P6 (the defense assumes additivity) that the PLAN.md buries inside C2's statement | Yes, with P6 implicit |

**Key discrepancy:** The PLAN.md promises a compound gap ">60%" from ~15% individual gaps, using the multiplicative formula (1.15)^3 - 1 = 52%. The actual computational demo (Section 4) produces a 48-pp *absolute* spread from individual gaps of 14-25 pp. The paper switches between two indeterminacy metrics --- *relative* indeterminacy (Delta = (P_max - P_min)/P_min, used in the theorem) and *absolute* spread (P_max - P_min, used in the demo) --- and the ">60%" claim from the PLAN is about relative indeterminacy while the "48 pp" result in the demo is absolute spread. This is not a contradiction, but it is a potential source of confusion. See the equivocation finding below.

---

## 2. Implicit Premises

The argument relies on several premises that are not explicitly stated but must be accepted for the argument to go through:

### IP1: The three gaps are genuinely present in open-world scientific inference
The paper asserts this in passing ("as they are in every open-world scientific inference," Section 1) but does not argue for it independently. It relies on the reader accepting the companion papers' conclusions. This is legitimate for a synthesis paper but means the argument inherits any weaknesses in Papers 1-3.

### IP2: The "each problem is small in practice" defense is the strongest available Bayesian response
The paper explicitly states this is "not a strawman" (Section 1.2) and attributes it to Earman, Jaynes, and Howson & Urbach. This is a reasonable claim, but there is a stronger Bayesian response not fully addressed: **the Bayesian who denies that these are structural problems at all** (e.g., a strict subjectivist who says the catch-all, individuation, and redistribution are all just parts of the prior, and priors are by definition subjective). The paper targets the "concessive Bayesian" who acknowledges the gaps but denies their severity --- a reasonable target, but it should be clear that a non-concessive Bayesian is not refuted by this paper.

### IP3: The parameter ranges used in the demo are individually "moderate" and "generous to the Bayesian"
The drug trial scenario uses lambda in [0.15, 0.65], effective evidence count in [1.0, 2.5], and redistribution fraction in [0.0, 0.80]. Whether these are "moderate" is debatable. A redistribution fraction of 0.80 (taking 80% of H_D's mass for the new hypothesis) is quite extreme. A defender might argue the realistic range is [0.0, 0.40], which would substantially reduce the compound spread. The paper does not provide empirical justification for these ranges beyond internal consistency with the companion papers.

### IP4: Decision-threshold spanning is the right measure of practical significance
The paper's rhetorical force depends heavily on the drug trial scenario crossing 0.50. But this threshold is scenario-specific. In other applications, the compound range might be large (say, [0.10, 0.40]) without spanning a decision threshold. The paper implicitly assumes that spanning a decision threshold is the right test of whether indeterminacy is "devastating."

### IP5: Relative indeterminacy (P_max/P_min - 1) is the appropriate metric for the formal theorem, and absolute spread (P_max - P_min) is appropriate for the demo
The paper uses both metrics without explicitly justifying why they differ or acknowledging that the formal theorem's "multiplicative compounding" claim is about relative indeterminacy, while the demo's sub-additivity finding is about absolute spread. These are different mathematical quantities that behave differently. See the equivocation finding below.

### IP6: Bayesian epistemology claims to be "self-sufficient" or "complete"
The final conclusion (C3, Section 6.3) requires that Bayesian epistemology makes a completeness claim. The paper attributes this to Jaynes ("the logic of science") and the general Bayesian programme. Many working Bayesians (e.g., Gelman) explicitly deny this claim. The paper acknowledges this (Section 6.2 cites Gelman and Shalizi 2013) but the stronger conclusion (C3) is directed at a position that some Bayesians hold and others do not.

---

## 3. Inference Assessment

### P1 + P2 + P3 -> "Each gap individually produces quantifiable posterior indeterminacy"
- **Type:** Citation of established results
- **Valid/Strong:** Strong, conditional on the companion papers being sound
- **Issues:** None internal to this paper. The numbers are carefully stated with verified computation comments. The paper honestly notes the range of magnitudes (moderate vs. extreme cases) and uses conservative values for the compounding analysis.

### P4 (interaction structure) -> "The gaps share structural inputs and interact"
- **Type:** Deductive (formal derivation from Bayes' theorem)
- **Valid/Strong:** Yes, valid
- **Issues:**
  - Propositions 1 and 2 are cleanly stated and proved. The cross-derivatives are correctly computed.
  - Section 3.2.3 (individuation x redistribution) is substantially weaker than the other two pairwise interactions. The argument is qualitative ("what counts as proportional depends on individuation") rather than formal. The paper acknowledges this implicitly by listing Section 3.2.3 as optional in the PLAN.md.
  - The three-way interaction (Section 3.3) is correctly computed but acknowledged to be small (1-4% of compound). This is honest and appropriate.

### P1-P4 -> C1 (Compounding Theorem)
- **Type:** Deductive (formal proof)
- **Valid/Strong:** The proof has genuine structure but contains a gap. See CRITICAL issue below.
- **Issues:**
  - **Part (i) (Monotonicity):** Valid. The derivatives are correctly computed and the corner-achieving claim follows.
  - **Part (ii) (Super-Additivity):** The proof is partially formal, partially computational. The AM-GM-type inequality (abc >= a+b+c-2 for a,b,c >= 1) is correct. But the proof then needs to show that the sum of *step* ratios exceeds the sum of *reference* ratios --- and this step is handled by computational verification over 256 scenarios rather than formal proof. The paper says "this follows from the pairwise interaction structure" but then retreats to numerical evidence. This is a gap in the formal proof.
  - **Part (iii) (Multiplicative Approximation):** This is explicitly stated as an approximation with a verified range [0.93, 1.00]. This is honest and appropriate. The claim is not that compounding is *exactly* multiplicative but that it is *approximately* multiplicative with the multiplicative formula as an upper bound.
  - The theorem's *tightness* section is honest about the limitations: the bound is approximately tight (within 7%) but not exactly achievable in general.

### C1 + P5 -> C2 ("small in practice" defense fails)
- **Type:** Modus ponens (if gaps compound super-additively, and each gap is moderate, then the compound is large)
- **Valid/Strong:** Valid, given C1 and P5
- **Issues:** The inference is logically clean. The drug trial demo is well-constructed and the numbers are verified. The transition from "compound indeterminacy is 48 pp" to "the defense fails" requires the implicit premise (IP4) that spanning a decision threshold constitutes failure. This is reasonable but should be stated.

### C2 -> C3 (not self-sufficient epistemology)
- **Type:** Inductive/philosophical (from "the defense fails" to "the framework is not self-sufficient")
- **Valid/Strong:** Moderate
- **Issues:** This is the biggest inferential stretch in the paper. The argument is:
  1. The strongest defense of Bayesian epistemology against the structural gaps fails.
  2. Therefore, the gaps are collectively devastating.
  3. Therefore, Bayesian epistemology is not a self-sufficient epistemology of science.

  Step 2 follows from step 1 only if no other defense is available. Section 5 addresses six defenses, but the paper does not establish that these are exhaustive. A Bayesian might have a seventh defense not considered. However, the paper's conclusion is carefully hedged: "Bayesian inference remains a powerful tool" --- the claim is about *self-sufficiency*, not *usefulness*. The hedging is appropriate.

---

## 4. Fallacy Check

### Equivocation: [MODERATE]

The paper uses two different metrics of "indeterminacy" without always being explicit about which is in play:

1. **Relative indeterminacy:** Delta = (P_max - P_min) / P_min. This is the metric used in the Compounding Theorem (Section 3.4). Under this metric, compounding is approximately multiplicative: Delta_total ~ (1+Delta_c)(1+Delta_e)(1+Delta_r) - 1.

2. **Absolute spread:** W = P_max - P_min. This is the metric used in Section 4 (computational demo) and throughout the verbal discussion. Under this metric, the compound is *sub-additive* (48 pp compound < 53 pp sum of individuals).

The PLAN.md promises ">60% compound indeterminacy" from "~15% individual indeterminacy." The Introduction (Section 1.3) presents the multiplicative formula (1.15)^3 - 1 = 52% as if it applies to the absolute spreads of 15% each. But the formula applies to *relative* indeterminacy. When the demo uses absolute spreads, it gets 48 pp (sub-additive), not 52% (super-additive).

The paper is aware of this distinction --- Section 3.4 explicitly defines relative indeterminacy --- but the Introduction's framing conflates the two. The sentence "The multiplicative reality is (1.15)^3 - 1 ~ 52%" (Section 1.3) appears to apply to the same "15%" that was described as a percentage-point spread, when it actually applies to a ratio measure.

**Impact:** This does not undermine the argument's core (the Compounding Theorem is stated and proved using the relative metric, and the demo independently shows large absolute spread). But it creates a rhetorical mismatch: the Introduction promises multiplicative compounding; the demo delivers sub-additive absolute spreads but super-additive relative indeterminacy. A careful reader will notice.

**Recommendation:** Add a brief paragraph in Section 1.3 or Section 3.4 explicitly distinguishing the two metrics and noting that the multiplicative structure applies to the relative measure, while the absolute spread is sub-additive due to the [0,1] ceiling effect.

### Begging the Question: None found

The argument does not assume its conclusion. The structural gaps are established by the companion papers. The compounding is derived formally. The "defense fails" conclusion follows from the demonstrated compound magnitude plus the decision-threshold argument.

### False Dichotomy: [MINOR]

Section 1.3 presents the Bayesian defense as resting on "two implicit assumptions" --- independence and additivity. The paper then refutes both. But these are not the only possible assumptions. A Bayesian might acknowledge dependence and super-additivity but argue that the compound magnitude is still tolerable because the individual gaps are much smaller than 15% in practice (Defense D5). The paper addresses this in Section 5.5, so the false dichotomy in Section 1.3 is not fatal, but the framing overstates the case: the defense does not *rest on* these two assumptions; it *could* rest on them, or it could rest on something else (e.g., that domain expertise handles the compound).

### Straw Man: None found

The paper is careful to state the Bayesian defenses in their strongest forms. Section 1.2's reconstruction of the "sophisticated Bayesian" is fair and well-attributed. Section 5's steelmanning is genuine --- D2 (domain expertise) is acknowledged as "the strongest of the six defenses."

### Scope Creep: [MODERATE]

The paper's formal results establish:
- **What is proved:** When three specific free parameters in the posterior formula vary simultaneously, the posterior range is larger than the sum of individual ranges (strictly super-additive relative indeterminacy) and approximately multiplicative.
- **What is claimed (C2):** The "each problem is small in practice" defense fails.
- **What is claimed (C3, Discussion):** Bayesian epistemology is "not a self-sufficient epistemology of science" (Section 6.5).

C2 is proportional to the premises. C3 is a broader philosophical conclusion that goes beyond what the formal apparatus establishes. The formal result is about three specific parameters; the conclusion is about the *nature* of Bayesian epistemology. The bridge from the formal result to the philosophical conclusion requires the implicit premise that these three gaps are representative or exhaustive of Bayesian structural problems, and that the compound indeterminacy is large enough to constitute a failure of self-sufficiency.

The paper partially addresses this by hedging ("Bayesian inference remains a powerful tool for reasoning under uncertainty within well-specified domains") and by carefully scoping the claim to "open-world scientific reasoning." But the final sentence --- "Its structural gaps multiply" --- gestures at a broader claim than the formal apparatus supports.

### Appeal to Consequences: None found

The argument is not based on the desirability of the conclusion. The paper explicitly notes it is "diagnostic, not constructive" and does not propose an alternative.

---

## 5. Counterargument Engagement

### Strongest counterargument: D2 (Domain Expertise)
- **Addressed:** Yes
- **Quality of rebuttal:** Strong. The paper correctly identifies that D2 concedes the structural point: the framework is not doing the constraining, external knowledge is. The response is that this undermines the *completeness* claim, not that domain expertise doesn't work. This is the right move.

### Second strongest: D6 (Double-Counting)
- **Addressed:** Yes, in both Section 1 (inline objection/response) and Section 5.6
- **Quality of rebuttal:** Strong. The room-volume analogy is effective. The demonstration that the gaps operate on different terms in the formula (lambda, E_j, prior vector) is convincing.

### Third strongest: D1 (Correlation)
- **Addressed:** Yes, with numerical analysis
- **Quality of rebuttal:** Adequate. The paper correctly notes that correlation introduces a new free parameter, but the best-case correlation (6.2 pp compound) is dramatically smaller than the independent-variation compound (48 pp). A Bayesian might argue that the best-case correlation is the realistic one, and the paper does not fully close this door. The response that "even under best-case pairwise correlation, the third gap restores 21.4 pp" is important but could be stronger.

### Missing counterargument: [MODERATE]

**The "wrong level of analysis" objection.** A Bayesian might argue that the compounding paper treats Bayesianism as a *first-order* inference procedure (you plug in priors, likelihoods, and evidence, and get a posterior). But sophisticated Bayesianism operates at the *meta-level*: a Bayesian treats model uncertainty, evidence structure, and hypothesis-space uncertainty as additional parameters to be modelled within the Bayesian framework itself (e.g., Bayesian model averaging, hierarchical models). The compound gap identified in this paper would, on this view, be exactly the kind of uncertainty that a well-specified hierarchical Bayesian model captures and manages.

The paper partially addresses this through D3 (imprecise probabilities) and D4 (convergence), but does not directly engage with the hierarchical-modelling response. Section 6.2 mentions "hierarchical models relocate the structural gaps to higher levels without eliminating them" (Section 6.5) but does not prove this claim. A dedicated rebuttal of the hierarchical-Bayesian response would strengthen the paper.

---

## 6. Proportionality Assessment

- **What the argument establishes:** Three specific free parameters in the Bayesian posterior formula produce strictly super-additive compound indeterminacy when varied simultaneously. In a drug trial scenario with individually moderate parameter ranges, the compound spread is 48 pp, spanning the decision threshold. The compound relative indeterminacy is approximately multiplicative (within 7% of the product formula).

- **What the argument claims:**
  - (C2) The "each problem is small in practice" defense fails on its own terms.
  - (C3) Bayesian epistemology is not a self-sufficient epistemology of science for open-world reasoning.

- **Match:**
  - C2 is **proportional** to the evidence. The formal result + demo jointly establish that individually small gaps produce collectively large compound gaps. The "fails on its own terms" phrasing is appropriate because the paper uses the defense's own generous assumptions (moderate individual gaps) and shows they lead to the defense's failure.
  - C3 **slightly overstates** the evidence. "Not a self-sufficient epistemology of science" is a broad philosophical claim. The paper establishes that Bayesian epistemology needs external inputs to constrain three specific structural parameters, and that the amount of external input needed is larger than individual gaps suggest. Whether this amounts to a failure of "self-sufficiency" depends on what self-sufficiency means --- a question the paper does not fully unpack. The hedging ("Bayesian inference remains a powerful tool...") partially compensates.

---

## 7. Issues Summary

### [CRITICAL] Super-additivity proof has a partially computational step

- **Location:** Section 3.4, Part (ii), the transition from step ratios to reference ratios
- **Problem:** The proof establishes the AM-GM-type inequality for step ratios but then needs to show that the sum of step ratios >= sum of reference ratios. This step is handled by "computational verification across 256 parameter configurations" rather than a formal proof. The paper is honest about this ("The formal bound is verified computationally") but it means the Compounding Theorem is not a pure theorem --- it is a theorem-plus-conjecture, where the conjecture has strong numerical support but no proof.
- **Impact:** The super-additivity claim is very likely true (256 configurations with no violations and a minimum ratio of 1.13 is strong evidence) but is not deductively established. A mathematical Bayesian could challenge this step.
- **Suggestion:** Either find a formal proof of the step-ratio-to-reference-ratio relationship, or explicitly label Part (ii) as a "computationally verified conjecture" rather than a theorem. Alternatively, restate the theorem with a weaker but fully provable bound (e.g., super-additivity under the specific conditions where the pairwise interactions are guaranteed to amplify step ratios, which Propositions 1-2 establish for the catch-all x individuation and catch-all x redistribution pairs).

### [MODERATE] Equivocation between relative and absolute indeterminacy metrics

- **Location:** Section 1.3 (Introduction) vs. Section 3.4 (Theorem) vs. Section 4 (Demo)
- **Problem:** The Introduction frames the compounding as "multiplicative, not additive" and presents the formula (1.15)^3 - 1 = 52% as if it applies to percentage-point spreads. The Theorem uses relative indeterminacy (ratio-based). The Demo reports absolute spreads (sub-additive). The three sections use different metrics without a clear reconciliation.
- **Impact:** A careful reader will notice that the Demo's compound (48 pp) is *less* than the sum of individual spreads (53.3 pp), which appears to contradict the "super-additive" theorem. The contradiction is illusory (the theorem is about relative indeterminacy; the demo is about absolute spread), but the paper does not make this explicit enough.
- **Suggestion:** Add a paragraph in Section 4.4 explicitly computing the relative indeterminacy for the drug trial scenario and showing it is super-additive, alongside the absolute spread. Note that absolute spread is sub-additive due to the [0,1] ceiling effect, while relative indeterminacy is super-additive. This reconciles the Introduction's framing with the Demo's numbers.

### [MODERATE] Section 3.2.3 (Individuation x Redistribution) is qualitative, not formal

- **Location:** Section 3.2.3
- **Problem:** The other two pairwise interactions are established with formal propositions (Propositions 1-2) and verified numerically. The individuation x redistribution interaction is argued qualitatively: "what counts as proportional depends on individuation." This asymmetry weakens the overall argument that all three pairwise interactions contribute to the compound.
- **Impact:** Low to moderate. The super-additivity result does not *depend* on this specific interaction term (the other two pairwise terms are sufficient to produce cross-terms). But the paper's claim that "all three pairwise interactions" contribute is overstated for this pair.
- **Suggestion:** Either formalize Section 3.2.3 with a proposition and numerical verification, or explicitly acknowledge that this interaction is qualitative and that the formal compounding result rests primarily on the other two pairwise interactions.

### [MODERATE] Implicit premise IP3 (parameter ranges are "moderate") is debatable

- **Location:** Section 4.1-4.2
- **Problem:** The redistribution fraction ranges from 0.0 to 0.80, meaning up to 80% of H_D's prior mass is transferred to the new hypothesis. This is a very extreme redistribution. The effective evidence count ranges from 1.0 to 2.5, which corresponds to treating evidence as anywhere from fully correlated to substantially independent --- a wide range. Whether these are "generous to the Bayesian" is a matter of judgment.
- **Impact:** If a Bayesian narrows the redistribution range to [0.0, 0.40] and the evidence count to [1.0, 1.5], the compound spread would shrink substantially --- potentially to 20-25 pp, which is still significant but no longer "devastating."
- **Suggestion:** Include a robustness check with narrower parameter ranges (e.g., redistribution to [0.0, 0.40]) and report the compound spread. If it is still decision-relevant, this strengthens the argument. If not, the paper should be more careful about calling these ranges "generous to the Bayesian."

### [MODERATE] Missing counterargument: hierarchical Bayesian modelling

- **Location:** Section 5 (Steelmanning)
- **Problem:** A sophisticated Bayesian would respond that model uncertainty, evidence structure uncertainty, and hypothesis-space uncertainty are all things a hierarchical Bayesian model can represent. The compound gap is exactly the kind of uncertainty that Bayesian model averaging handles. The paper mentions this possibility in passing (Section 6.5: "hierarchical models relocate the structural gaps to higher levels") but does not provide a detailed rebuttal.
- **Impact:** This is the likely response from the most technically sophisticated Bayesians (e.g., the Gelman school). Without a dedicated rebuttal, the paper is vulnerable to the objection that it attacks a simplistic version of Bayesianism that no one defends.
- **Suggestion:** Add a Defense D7 addressing hierarchical Bayesian models explicitly. The rebuttal would be that hierarchical models still require specification of the higher-level priors, likelihoods, and evidence structure --- the same three gaps reappear at a higher level. This is a regress argument and the paper should make it explicitly.

### [MINOR] The "devastating" framing is stronger than the results warrant

- **Location:** Abstract ("collectively devastating"), Section 6.1 ("collectively devastating")
- **Problem:** A 48-pp compound spread is large and decision-relevant, but "devastating" suggests the framework is fundamentally broken. The paper itself acknowledges that Bayesian inference is a "powerful tool" within well-specified domains. "Devastating" is reserved for the open-world case, but even there, the paper shows that domain expertise can narrow the compound gap.
- **Impact:** Minor --- the word appears only a few times, and the paper's hedging is otherwise appropriate.
- **Suggestion:** Consider "collectively severe" or "collectively disabling for decision-making" as alternatives that are more proportional to what the results establish.

### [MINOR] PLAN.md's ">60%" claim does not match the demo

- **Location:** PLAN.md vs. Section 4
- **Problem:** The PLAN.md promises "Delta_total > 60%" from ~15% individual gaps. The actual demo produces 48 pp absolute spread. If computed as relative indeterminacy: Delta_total = (0.821 - 0.339)/0.339 = 142%, which is >60% but uses a very different baseline than what the PLAN.md seems to intend.
- **Impact:** Minor for the paper itself (the PLAN.md is not published), but indicates that the planning phase and execution phase used different metrics without reconciliation.
- **Suggestion:** Update the PLAN.md to reflect the actual results, or add a note explaining which metric the ">60%" refers to.

---

## 8. Overall Assessment

### Is this argument logically sound?

**Largely yes, with one significant gap.** The argument's core --- that Bayesian structural gaps interact through the shared posterior formula and produce compound indeterminacy exceeding the sum of individual gaps --- is well-established through formal derivation (Propositions 1-2, the monotonicity proof) and computational verification. The Compounding Theorem is approximately correct (within 7%) even though the full super-additivity proof has a computationally-verified step rather than a pure formal proof.

### What is the weakest link?

The weakest link is the **equivocation between relative and absolute indeterminacy metrics**. The formal theorem establishes super-additive *relative* indeterminacy; the demo shows sub-additive *absolute* spread; and the Introduction frames the result as "multiplicative, not additive" without clarifying which metric it means. A hostile reader could construct an objection by noting that the demo's own numbers show the compound is *less* than the sum of individuals (48 < 53.3), which superficially contradicts the "super-additive" theorem. The reconciliation is available (different metrics) but the paper does not make it explicit.

### What is the strongest link?

The strongest link is the **formal interaction analysis** (Section 3.2.1-3.2.2). Propositions 1 and 2 are clean, formally correct results that establish beyond dispute that the catch-all sensitivity depends on individuation and redistribution. The cross-derivatives are non-zero, the numerical examples are well-chosen, and the interpretation is clear. This is the load-bearing formal contribution of the paper.

### Verdict

The argument is **strong but not airtight**. The formal results are sound. The computational demo is well-executed and honestly reported. The rebuttals are genuine steelmannings. The main vulnerabilities are: (1) the metric equivocation, which can be fixed with a paragraph of clarification; (2) the computationally-verified step in the super-additivity proof, which should be explicitly acknowledged as computational rather than purely formal; and (3) the missing hierarchical-Bayesian counterargument, which should be addressed. None of these vulnerabilities is fatal to the paper's core contribution.
