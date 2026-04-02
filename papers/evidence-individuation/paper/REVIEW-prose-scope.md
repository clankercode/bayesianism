# Prose Quality and Scope Calibration Review

**Paper:** The Evidence Individuation Problem: A Foundational Gap in Bayesian Epistemology
**Reviewer role:** Prose quality and scope calibration
**Date:** 2026-04-03
**Scope:** All sections (00-abstract through 08-conclusion)

---

## CRITICAL Issues

### C1. Demo 1 output quoted in the paper does not match actual code output (cross-section numerical inconsistency)

**Location:** Section 7.1 (07-computational-demos.md, lines 16--20)

The paper presents Demo 1 results as:

```
  n= 1:  Alice = 0.7000 (70.0%)    Bob = 0.7000 (70.00%)    Gap = 0.0000
  n= 5:  Alice = 0.7000 (70.0%)    Bob = 0.9910 (99.10%)    Gap = 0.2910
  n=10:  Alice = 0.7000 (70.0%)    Bob = 0.9999 (99.99%)    Gap = 0.2999
  n=50:  Alice = 0.7000 (70.0%)    Bob = 1.0000 (100.00%)   Gap = 0.3000
```

Running the actual demo (`python demos/demo1_divergence_growth.py`) produces:

```
  n= 1:  Alice = 0.6800 (68.0%)    Bob = 0.680000 (68.00%)    Gap = 0.0000
  n= 5:  Alice = 0.7000 (70.0%)    Bob = 0.977442 (97.74%)    Gap = 0.2774
  n=10:  Alice = 0.7000 (70.0%)    Bob = 0.999468 (99.95%)    Gap = 0.2995
  n=50:  Alice = 0.7000 (70.0%)    Bob = 1.000000 (100.00%)   Gap = 0.3000
```

Three discrepancies:
1. **n=1:** Alice and Bob are both **68.0%**, not 70.0%. The paper claims Alice is at 70% for *all* n including n=1, but at n=1 she is at 68%. The 70% is the asymptotic value (pi*p / (pi*p + (1-pi)*q) = 0.5*0.7 / (0.5*0.7 + 0.5*0.3) = 0.70), but convergence requires n >= ~3.
2. **n=5:** Bob is actually 97.74%, not 99.10%. The gap is 27.7pp, not 29.1pp.
3. **n=10:** Bob is 99.95%, not 99.99%. Minor but inconsistent with code output.

The paper text then says "Alice stabilises at 70.0%. Her posterior converges quickly..." This is correct asymptotically but the claimed output block overstates the speed of convergence at n=1.

**Impact:** The n=1 discrepancy is the most concerning because the paper also says "Alice's posterior is exactly 70% and doesn't change with n" in effect, but this is false at n=1. A reader who hand-checks the math will notice this immediately. The mismatch between quoted output and actual code output undermines confidence in the paper's numerical verification story.

**Fix:** Re-run the demo and paste the actual output. Adjust the prose to say "Alice converges rapidly to 70% (reaching 70.0% by n=3--5)" rather than implying she is at 70% for all n.

---

### C2. "Proves too much" risk: the historical science examples (Sections 4.6--4.8) prove that scientific discovery is hard, not that Bayesianism is specifically deficient

**Location:** Sections 4.4 (gravitational lensing), 4.6 (electromagnetism), 4.7 (dark matter), 4.8 (wave-particle duality)

These sections argue that correct evidence individuation requires theoretical knowledge the agent does not yet possess. Pre-Maxwell, no one could correctly individuate electrical and magnetic evidence. Pre-quantum-mechanics, no one could correctly individuate wave and particle observations.

The problem: **no epistemological framework could have produced the correct individuation before the theoretical advance**. A critical rationalist in 1850 also could not have correctly identified the dependency between electrical and magnetic phenomena. A likelihoodist could not have computed the correct likelihood ratio. The individuation failure is not specific to Bayesianism; it is a feature of the human epistemic situation whenever a unifying theory has not yet been conceived.

The paper does include one sentence in Section 4 that anticipates this: "The point is not that Bayesianism fails where other frameworks succeed --- no framework could have predicted these unifications in advance. The point is that Bayesianism, unlike some alternatives, claims to provide a complete account of rational belief revision through conditionalization alone." This sentence is important but insufficient. It appears once (in the transition paragraph between Sections 4.3 and 4.4) and is not repeated or reinforced in the individual examples. By the time the reader reaches the wave-particle duality discussion in Section 4.8, the framing has drifted to "the pre-QM Bayesian was making three simultaneous errors" without the caveat that *every* epistemologist was making analogous errors.

The scope problem: if the critique applies to all epistemologies equally, then the examples demonstrate the difficulty of science, not a deficiency of Bayesianism. The paper's argument depends on the claim that Bayesianism is *uniquely* vulnerable because it demands a definite posterior requiring definite individuation. But this claim needs to be present and explicit at each example, not just in one transition paragraph.

**Fix:** Add a consistent framing sentence to each of the historical examples (4.4--4.8) that distinguishes what is universal (no framework could have predicted the unification) from what is specific to Bayesianism (the framework demands a definite posterior, which requires resolving the individuation question, whereas frameworks with weaker commitments can proceed tentatively). Section 2.3's asymmetry argument should be back-referenced from within these examples.

---

### C3. Demo 4's max error is only 4.7pp while other demos show 30--45pp: the discrepancy is insufficiently explained and risks undermining the paper's rhetorical force

**Location:** Section 7.4 (07-computational-demos.md, lines 88--104)

Demo 4's maximum posterior error is 4.7 percentage points (confirmed by running the code). The paper acknowledges this: "The error magnitudes in this demonstration are modest compared to Demos 1--3 because the signal-to-noise ratio is moderate and n is only 10."

But this undersells the problem. Demo 1 uses the *same* signal parameters (p=0.7, q=0.3) and n=10 gives a gap of ~30pp between Alice (correctly individuating) and Bob (fully naive). Demo 4 uses n=10 with the same signal parameters and the maximum error between any two points on its correlation-sensitivity surface is only 4.7pp. The reason is that Demo 4 compares two *joint* models with different noise parameters (both marginalising over Z but with different assumed noise levels), whereas Demos 1--3 compare a joint model against a fully independent model. These are different comparisons, and the paper does not make this distinction clear.

A reader encountering Demo 4 after Demos 1--3 will expect similarly dramatic numbers and instead find a maximum error of 4.7pp. The natural inference is "so misestimating correlation is actually not that bad," which contradicts the paper's thesis. The paper's explanation ("the 30-percentage-point gap in Demo 1 at n=50 is exactly a point on this surface at extreme assumed-vs-true noise mismatch") is incorrect: the Demo 4 surface compares different *noise parameters* within the correlated model, not a correlated model against an independent model. The 30pp gap from Demo 1 does not appear on Demo 4's surface because Demo 4's x-axis maxes out at noise=0.45 (near-independent) rather than reaching the fully independent model that Bob uses.

**Fix:** Either (a) extend Demo 4 to include the fully independent model as a limiting case (noise=0.50 or a separate "Bob's model" marker), so the 30pp gap from Demo 1 appears on the surface and the demos are visually connected, or (b) explicitly state that Demo 4 measures *partial* misestimation within the correlated model family, which is a different (and less severe) failure mode than the total naive/informed mismatch in Demos 1--3, and explain why both failure modes matter. The current text implies they are the same comparison at different scales, which is misleading.

---

## MODERATE Issues

### M1. Section 4.9 summary table uses inconsistent gap metrics

**Location:** Section 4.9 (04-examples.md, lines 84--93)

The summary table reports gaps as follows:

| Domain | Gap |
|:---|:---|
| Medical diagnosis | 45pp |
| Medical (high base rate) | 33pp |
| News cascade | 19pp |
| Meta-analysis | 1.84x width |
| Gravitational lensing | 4x count |
| LIGO detectors | --- |
| Electromagnetism | --- |
| Dark matter | --- |
| Wave-particle duality | --- |

Five of the eight rows use "---" instead of a quantitative gap. For the historical/theoretical examples (LIGO, electromagnetism, dark matter, wave-particle duality), no quantitative model was presented, so "---" is honest but unsatisfying. The meta-analysis row switches from percentage points to a width ratio ("1.84x width"), and the gravitational lensing row uses "4x count."

The inconsistency makes the table harder to scan. More importantly, the rows with "---" weaken the paper's claim that individuation produces "large" divergences: for five of eight examples, the paper offers no quantitative measure of the divergence.

There is also a mismatch between Section 3.5's summary table and Section 4.9's summary table. Section 3.5 lists four rows (medical low base rate, medical high base rate, news cascade, meta-analysis). Section 4.9 lists eight rows. The medical "high base rate" row (prior=0.15) from Section 3.5 is absent from Section 4.9.

**Fix:** (a) Unify the metric where possible --- for meta-analysis, report the precision-inflation factor alongside the width ratio; for gravitational lensing, note the factor explicitly. (b) For the "---" entries, add a qualitative descriptor (e.g., "qualitative: 1 vs. 2 theories" or "structural: evidence fragmented across hypothesis spaces") rather than leaving them blank. (c) Reconcile the two summary tables --- either include the high-base-rate medical row in Section 4.9 or note that it appears only in Section 3.5.

---

### M2. The lupus base rate of 5% needs clearer contextualisation

**Location:** Sections 3.5 and 4.1

The paper states "The base rate of lupus among rheumatology referrals is pi = 0.05." This is plausible for a specialty clinic but should be distinguished from the general population prevalence, which is approximately 0.02--0.07% (roughly 20--70 per 100,000). Some readers will have the general population figure in mind and find 5% implausibly high.

Section 1.2 uses pi = 0.15 "reflecting a more specialised setting." This framing is good: it identifies the setting.

Section 3.5 and 4.1 say "among rheumatology referrals" but do not cite a source. The 5% figure is plausible (rheumatology clinics see a concentrated population of patients with autoimmune suspicion), but without a citation it may appear chosen for dramatic effect.

**Fix:** Add a brief parenthetical citation or note, e.g., "(rheumatology referral prevalence varies by setting; we use 5% as representative of a general rheumatology clinic --- see [Rees et al. 2017, *Arthritis & Rheumatology* 69(9)] for prevalence estimates)." Alternatively, state explicitly that the base rate is illustrative rather than empirical: "We adopt pi = 0.05 as a representative base rate for lupus in a rheumatology referral setting; the qualitative conclusions hold across a wide range of base rates." Either approach would prevent a reader from confusing the clinic-specific figure with the general population prevalence (~0.04%).

<!-- UNVERIFIABLE: The exact 5% figure for rheumatology referral prevalence. Lupus prevalence in general population is well-established at ~20-70 per 100,000. Rheumatology referral prevalence of 5% is plausible but I cannot verify it without a specific source. -->

---

### M3. Tone drift: Section 8.5 shifts from measured critique to advocacy for critical rationalism

**Location:** Section 8.5 (08-conclusion.md, lines 39--46)

The paper maintains a carefully measured, sympathetic-to-Bayesianism tone through Sections 1--8.4. Section 8.2 ("What Bayesianism Gets Right") is a model of intellectual honesty. But Section 8.5 ("Toward Alternatives") shifts tone, particularly in the final paragraph:

> "But the inability to assign numbers should not be counted as a disadvantage relative to a framework whose numbers are shown to be functions of underdetermined inputs. Every epistemology must face the fact that the world's causal structure is not given in advance. The question is whether a framework can proceed honestly in the face of that ignorance, or whether it must paper over the ignorance with numbers that carry an appearance of precision they do not possess."

The phrase "paper over the ignorance with numbers that carry an appearance of precision they do not possess" is dismissive rather than analytical. It characterises Bayesian reasoning as dishonest ("paper over") rather than structurally limited, which is what the paper's actual arguments establish. The rest of the paper carefully avoids this kind of characterisation.

**Fix:** Soften the final paragraph. Replace "paper over the ignorance" with a more neutral formulation, e.g., "whether it must resolve the ignorance by choosing inputs whose values the framework cannot determine." This preserves the intellectual content while maintaining the measured tone of the preceding 30+ pages.

---

### M4. Hedging calibration: the paper under-hedges on the "specific to Bayesianism" claim

**Location:** Section 2.3, passim

The paper claims the individuation problem is "specifically acute" for Bayesianism because it demands precise posteriors. This is a defensible claim, but the paper does not adequately hedge against the obvious objection that every quantitative framework faces the same demand. Likelihoodism also requires definite likelihoods. Frequentist hypothesis testing also requires a specific test statistic computed from specific data. The individuation problem affects any framework that transforms data into a numerical output.

The paper's response is that Bayesianism claims *completeness* --- it purports to be the general epistemological framework. This is the right response, but it is not stated sharply enough in Section 2.3. The section spends more space on the critical rationalism comparison (which is the weakest part of the asymmetry argument) than on the core point: the specificity to Bayesianism arises from its completeness claim, not from the fact that it uses numbers.

**Fix:** Restructure Section 2.3 to lead with the completeness claim ("The problem is specifically Bayesian because Bayesianism claims to be a *complete* epistemology of belief revision, and completeness requires that all inputs be determinable from within the framework") and then briefly note the comparative points about critical rationalism and likelihoodism. The current structure buries the strongest version of the argument behind the weakest.

---

### M5. Forward reference in Section 1.4 does not match actual section numbering

**Location:** Section 1.4 (01-setup.md, line 114)

The roadmap states: "Section 5 discusses connections to the existing literature and alternative epistemological frameworks. Section 6 considers objections and responses."

The actual structure is:
- Section 5: "Bayesian Defenses and Why They Fail" (rebuttals/objections)
- Section 6: "Both Inputs Are Underdetermined" (connections)

The roadmap has Sections 5 and 6 swapped relative to the actual paper. This was also flagged in the Bayesian review (REVIEW-bayesian.md).

**Fix:** Update the roadmap to match the actual numbering.

---

### M6. Transition between Section 3 and Section 4 is weak

**Location:** End of Section 3, beginning of Section 4

Section 3 ends with the information-theoretic interpretation (Section 3.6) and a references list. Section 4 opens with "The formal model of Section 3 establishes that misindividuation can produce arbitrarily large, undetectable posterior distortions. This section shows that the problem is not confined to an abstract parameter regime."

This transition is functional but does not give the reader a clear sense of *why* the examples matter beyond the formal model. The formal model already used quantitative examples (Section 3.5). The reader may wonder: what do the Section 4 examples add that Section 3.5 did not cover?

The answer is clear from reading Section 4 (the later examples involve theoretical circularity where the correct individuation requires the theory, not just unknown parameters), but this distinction is not signposted at the transition.

**Fix:** Add a sentence to the Section 4 opening: "The quantitative examples in Section 3.5 involved dependency structures that are, in principle, knowable from background information. The examples below escalate to cases where the correct individuation depends on theoretical knowledge that the observations were supposed to help establish --- creating the chicken-and-egg circularity identified in Section 1.3."

---

## MINOR Issues

### m1. "Individuation" is not explicitly defined on first use

**Location:** Abstract, Section 1

The term "individuation" first appears in the abstract: "the framework provides no internal procedure for determining how to individuate observations into evidence items." The meaning is inferable from context (and from the preceding clause about whether a patient's symptoms constitute one observation or two), but the term is never given a crisp one-sentence definition.

For a philosophy audience, "individuation" has standard usage and this may be acceptable. For the broader interdisciplinary audience the paper seems to target (including statisticians and rationalists), a brief explicit definition would help.

**Fix:** Add a parenthetical or footnote at first use: "...how to *individuate* observations into evidence items --- that is, how to determine which observations count as separate pieces of evidence and what dependency relations hold among them."

---

### m2. The paper does not explain *why* Alice's posterior is exactly 70%

**Location:** Section 7.1 (07-computational-demos.md)

The paper states that Alice stabilises at 70.0% and attributes this to the information content being O(1). But it never gives the formula that produces this specific number. A reader who wants to understand *why* 70% (and not, say, 75% or 65%) has to work it out themselves.

The asymptotic posterior is pi*p / (pi*p + (1-pi)*q) = 0.5*0.7 / (0.5*0.7 + 0.5*0.3) = 0.70. This is stated in the Divergence Theorem proof (Section 3.2) as P_Alice^*, but the connection to the Demo 1 result is never made explicit.

**Fix:** Add a sentence in Section 7.1: "Alice's posterior converges to $P_{\text{Alice}}^* = \frac{\pi p}{\pi p + (1-\pi)q} = \frac{0.5 \times 0.7}{0.5 \times 0.7 + 0.5 \times 0.3} = 0.70$, the value predicted by the Divergence Theorem (Section 3.2)."

---

### m3. Inconsistent use of "percentage points" vs "pp" across sections

**Location:** Throughout

The abstract, Section 1, and formal sections use "percentage points" (spelled out). Section 3.5's summary table uses "pp". Section 4.9's summary table uses "pp". Section 7 alternates. This is a minor formatting inconsistency but is noticeable across a 30+ page paper.

**Fix:** Pick one convention and use it consistently. For tables, "pp" is fine for compactness; in running prose, "percentage points" reads better.

---

### m4. Section 2.4 references Earman (1992, pp. 132--133) but does not give a full direct quote

**Location:** Section 2.4

The passage paraphrases Earman: "it would seem to be double counting the evidence to take it to confirm T" and "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted." These appear to be direct quotes (they are in quotation marks), but the paper cites them as being from pp. 132--133 without specifying which quote is from which page. This is adequate for a philosophy paper but could be sharper given the project's citation standards (CLAUDE.md requires exact formatting and wording for quotes).

**Fix:** Verify these quotes against the source and ensure exact wording. If the wording has been paraphrased, remove quotation marks and cite as paraphrase.

---

### m5. Section 6.2 claims "up to 30 percentage points for n=50 (Demo 1) and 45 percentage points for correlated medical symptoms (Demo 2)"

**Location:** Section 6.2 (06-connections.md, line 17)

This is numerically correct but the phrasing "up to 30 percentage points for n=50" is misleading. The 30pp gap is the *asymptotic maximum* for Demo 1's parameter regime, not a figure that depends on n=50 specifically. The gap is already 29.95pp at n=10 and barely changes after that. Attributing it to n=50 suggests it takes 50 observations to reach this gap, when in fact it is nearly reached by n=10.

**Fix:** "up to 30 percentage points (reached by approximately n=10 in Demo 1)"

---

### m6. Two different parameter sets for the medical example across sections

**Location:** Section 1.2 vs. Sections 3.5 and 4.1

Section 1.2 uses: marker probability 0.90/0.10, symptom probability 0.90/0.10, prior 0.15. Results: Alice 61%, Bob 94%.

Sections 3.5 and 4.1 use: marker probability 0.80/0.15, symptom probability 0.90/0.10, prior 0.05. Results: Alice 22%, Bob 67%.

Both parameter sets are internally consistent (I verified the arithmetic), but the reader encounters the same medical example with different numbers in different sections without a clear explanation of why the parameters changed. Section 3.5 does say "the base rate of lupus among rheumatology referrals is pi = 0.05" while Section 1.2 says "P(lupus) = 0.15," so the base rates differ. But the marker probabilities also differ (0.90/0.10 vs. 0.80/0.15), and this change is not explained.

A reader tracking the lupus example across the paper will find: 61%/94% in Section 1, then 22%/67% in Sections 3 and 4, then 22%/67% again in Section 7. The Section 1 version never reappears and uses different parameters.

**Fix:** Either (a) unify the parameters across all sections (use one parameter set for the lupus example everywhere), or (b) add a note in Section 3.5 explaining the parameter change: "We use a lower base rate (5% vs. the 15% in Section 1) and different marker probabilities to illustrate the example in a screening context rather than a specialist referral context."

---

### m7. Minor ambiguity: "the agent's information scales as O(n)"

**Location:** Abstract, Section 3.6

The phrasing "the agent's information scales as O(n)" could be read as "the agent receives O(n) information" (which is wrong --- the *true* information is O(1)) or as "the agent *believes* she receives O(n) information" (which is the intended meaning). The context disambiguates, but a cleaner phrasing would be "the information the naive agent *attributes* to the evidence scales as O(n)."

---

## Strengths

### S1. Exceptionally clear formal exposition

The formal model (Section 3) is presented with unusual clarity. The setup is minimal, the two agents are well-motivated, and the distinction between Alice and Bob is immediately graspable. The Divergence Theorem, Confidence Inflation Lemma, and Undetectability Theorem are stated precisely and their implications are drawn out clearly.

### S2. Honest intellectual engagement with Bayesian defenses

Section 5 presents seven Bayesian defenses at genuine strength before rebutting them. The steelmanning is credible --- the defenses are stated in forms that a Bayesian would recognise and endorse. This is rare in critiques of Bayesianism, which too often attack straw positions.

### S3. Section 8.2 ("What Bayesianism Gets Right") is exemplary

The paper's willingness to explicitly state what it does *not* claim, and to acknowledge Bayesianism's genuine strengths, gives it credibility that a purely adversarial paper would lack.

### S4. The graduated structure of examples (practical to foundational) is effective

Moving from medical diagnosis (where the dependency is in principle discoverable) to electromagnetism (where the dependency *is* the theoretical advance) creates a natural escalation that makes the foundational argument harder to dismiss.

### S5. Numerical verification through computational demos

Providing runnable code for every quantitative claim is a significant strength. The code is clean, well-commented, and produces the claimed outputs (with the exceptions noted in C1 above).

### S6. Consistent use of Alice and Bob throughout

The convention of using the same two names across all sections and examples aids comprehension and creates a through-line for the entire paper.

### S7. The connection to the catch-all collapse (Section 6) is genuinely novel

The observation that the catch-all collapse and the individuation problem can co-occur and compound each other (the "triple failure" in the electromagnetism case) is a substantive contribution beyond either paper alone.

---

## Term Consistency Check

**"Individuation"** is used consistently throughout to mean "the process of determining what counts as one piece of evidence and what dependency relations hold among evidence items." No meaning drift detected.

**"Double-counting"** is used in two related but distinguishable senses: (a) treating correlated observations as independent (the formal model), and (b) counting the same information twice because it arrives through different channels (the news cascade). These are the same structure, and the paper treats them as such, which is appropriate.

**"Self-consistency"** is used consistently to mean "the five criteria listed in the Undetectability Theorem" (probability axioms, conditionalization, Dutch book immunity, coherence, self-calibration under own model). The paper does not drift to using it in a broader sense.

---

## Cross-Section Numerical Consistency

| Claim | Section 1 | Section 3 | Section 4 | Section 7 | Consistent? |
|:------|:---------:|:---------:|:---------:|:---------:|:-----------:|
| Medical, low base rate (Alice) | -- | 22% | 22% | 21.8% | Yes (rounding) |
| Medical, low base rate (Bob) | -- | 67% | 67% | 66.7% | Yes (rounding) |
| Medical, low base rate gap | -- | 45pp | 45pp | 44.9pp | Yes (rounding) |
| Medical, high base rate (Alice) | 61% | 61% | -- | -- | Yes |
| Medical, high base rate (Bob) | 94% | 94% | -- | -- | Yes |
| Medical, high base rate gap | 33pp | 33pp | -- | -- | Yes |
| News cascade (Alice) | 81% | 81% | 81% | 81.82% | Yes (rounding) |
| News cascade (Bob) | ~100% | ~100% | ~100% | 100% | Yes |
| Meta-analysis precision inflation | 3.4x | 3.4x | 3.4x | -- | Yes |
| Demo 1 n=1 Alice | -- | -- | -- | **70.0% (wrong: actual 68.0%)** | **No** |
| Demo 1 n=5 Bob | -- | -- | -- | **99.10% (wrong: actual 97.74%)** | **No** |
| Max divergence (Divergence Thm) | 95.5pp | 95.5pp | -- | -- | Yes |
| Demo 1 max divergence | -- | -- | -- | 30pp | Yes (correct for these params) |

---

## Recommendation

**Revise.** The paper is well-written, intellectually honest, and makes a genuine contribution. The formal results are strong and the exposition is clear. However, three issues require attention before the paper can be considered ready:

1. **C1 (numerical mismatch):** The Demo 1 output quoted in the paper does not match the actual code output. This must be corrected. It is a straightforward fix (re-paste the actual output), but leaving it uncorrected would damage the paper's credibility on numerical verification.

2. **C2 (proves too much):** The historical science examples risk proving that scientific discovery is hard rather than that Bayesianism is specifically deficient. The paper has the right framing sentence but deploys it only once instead of reinforcing it at each example. This is a framing fix, not an argument restructure.

3. **C3 (Demo 4 disconnect):** The gap between Demo 4's 4.7pp max error and the 30--45pp gaps in Demos 1--3 needs explicit explanation. The current text implies they are the same comparison at different scales, which is incorrect.

None of these issues requires fundamental changes to the paper's argument. They are fixable within the existing structure. The moderate and minor issues (tone drift in Section 8.5, inconsistent summary tables, lupus base rate contextualisation, section numbering mismatch) should also be addressed but are not blocking.
