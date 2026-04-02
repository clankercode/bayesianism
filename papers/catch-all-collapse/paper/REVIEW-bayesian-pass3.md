# Third-Pass Bayesian Adversarial Review

**Reviewer stance:** Steelmanning the Bayesian position. Final check before the paper goes out for philosophical review.

**Scope:** Verify pass-2 items are resolved; identify any remaining dismissal vectors for a sophisticated Bayesian.

---

## 1. Status of Pass-2 Flagged Items

### Item 1: "Proves too much" / CR decision gap --- FIXED

Section 4.15 now contains a thorough, four-part treatment under the heading "The Decision-Making Gap: A Thorough Treatment." The four arguments are:

1. Acknowledged inability to quantify is preferable to false precision from indeterminate posteriors.
2. Decision-making under genuine uncertainty is hard for *all* frameworks, not just CR.
3. The catch-all problem is specific to Bayesianism; the decision problem is general. A CR practitioner can use Bayesian *tools* without endorsing Bayesian *epistemology*.
4. CR-adjacent frameworks handle decisions through conjecture, criticism, and error correction.

The key sentence --- "We emphasize: the claim is not that CR has solved the decision problem. The claim is that Bayesianism has not solved it either, despite appearances" --- is exactly the right move. Section 7.4 echoes this with: "Critical Rationalism does not directly deliver quantitative decision guidance under uncertainty, and developing such guidance remains an open problem for the CR program."

**Verdict:** Clean. A LessWrong reader may still prefer having numbers, but cannot accuse the paper of dodging the objection.

### Item 2: Self-undermining still a promissory note --- ACCEPTABLE

Section 5.3 retains the promissory note and Section 7.5 explicitly lists it as future work. The language is properly scoped: "we will state here and defer for full development to future work." The self-undermining sketch is presented as a "gesture toward a deeper conclusion," not as a completed argument. The paper does not claim more than it delivers.

**Verdict:** Contained. No reviewer should dismiss the paper over a clearly-flagged direction for future work. The core argument (Sections 2--4) stands independently of whether the self-undermining argument is developed.

### Item 3: Section 4 length / grouping --- FIXED

Section 4 now has explicit group headers:

- **4.1--4.4:** "Framework-internal repairs" (convergence, coherence, MaxEnt, Solomonoff)
- **4.5--4.6:** "Scope restrictions" (model conditioning, calibration)
- **4.7--4.8:** "Generalized frameworks" (imprecise probabilities, hierarchical Bayes)
- **4.9--4.10:** "Dynamic approaches" (nonparametrics, iterative expansion)
- **4.11--4.14:** "External defenses" (Bayesian brain, PAC-Bayes, pragmatic, falsificationist)

The summary table at 4.15 provides an at-a-glance overview. The grouping mitigates reader fatigue and makes the repetitive-but-necessary structure navigable.

**Verdict:** Fixed. The section is still long, but the structural scaffolding makes it manageable.

### Item 4: Reference priors --- FIXED

Section 4.3 (MaxEnt defense, Partial Validity paragraph) now explicitly mentions reference priors: "A related objective Bayesian approach --- reference priors, including Jeffreys priors (Jeffreys 1961) and Bernardo's reference priors (Bernardo 1979) --- faces the same difficulty: these priors are defined for parametric models with a well-defined Fisher information matrix, and the catch-all over unconceived hypotheses is not a parametric model."

This is exactly the sentence pass 2 called for.

**Verdict:** Fixed.

### Item 5: Imprecise probabilities straw-man hedge --- FIXED

Section 4.7 opens with a genuine steelman that cites Walley, Levi, and Joyce, and the Partial Validity subsection explicitly states: "We recognize that imprecise Bayesianism represents the most sophisticated and honest response to the catch-all problem. Our claim is not that it fails, but that it succeeds by conceding the indeterminacy thesis rather than resolving it." Section 2.4 classifies it as "a sophisticated version of Horn B" with a forward reference.

**Verdict:** Fixed. An imprecise-probability specialist may dispute the "concession, not solution" framing, but the paper has engaged the strongest version of the defense and acknowledged its merits.

---

## 2. Remaining Dismissal Vectors for a Sophisticated Bayesian

I now ask: could a well-read Bayesian (Earman, Howson, Joyce, Gelman, Yudkowsky) dismiss this paper? I check each plausible avenue.

### 2.1 "You attack a strawman --- no serious Bayesian claims exhaustive hypothesis spaces"

The paper anticipates this at multiple points: Section 1.4 (Objection/Response), Section 2.4 (Objection/Response), Section 4.5 (Model Conditioning), Section 4.14 (Falsificationist Bayesianism), and Section 4.15 (summary). The paper is clear that its target is Bayesian *epistemology* (Jaynes's "logic of science," Yudkowsky's "how to actually change your mind"), not Bayesian statistics. The distinction is drawn explicitly and repeatedly.

**Status:** Closed.

### 2.2 "Ratio invariance means the catch-all does not matter for science"

The paper addresses this head-on in Corollary 4 (Section 3.7) and the Objection/Response in Section 3.9. The three contexts where absolute confidence matters (practical decisions, theory acceptance, calibration) are correctly identified. The honest acknowledgment of Corollary 4 inoculates the paper against the charge of ignoring the strongest counter.

**Status:** Closed.

### 2.3 "Imprecise probabilities handle this"

Section 4.7 engages this at length with four counterpoints. The "intervals grow rather than shrink" argument and the "bounds on lambda still unjustifiable" argument are the strongest responses. The paper credits imprecise Bayesianism as the most sophisticated retreat.

**Status:** Closed.

### 2.4 "The paper conflates epistemic and aleatory uncertainty"

The paper does not make this error. The catch-all likelihood is correctly identified as an epistemic parameter (about what unconceived theories predict), not an aleatory one. Section 3.4 explicitly distinguishes: "the uncertainty being propagated originates from a forced arbitrary choice (the assignment of lambda), not from a genuine reflection of the agent's epistemic state."

**Status:** Not raised, and no vulnerability.

### 2.5 "The argument applies equally to likelihoodism"

The paper notes this briefly in Section 4.15's "proves too much" response: likelihoodism faces the same catch-all problem for likelihood ratios. This is acknowledged but not developed. A likelihoodist Bayesian could press this, but since the paper's target is specifically the posterior-probability program, this is a legitimate scope limitation, not a gap.

**Status:** Minor. Could be sharpened with one sentence noting that likelihood ratios also depend on the catch-all (since the denominator of a likelihood ratio involving H_c is P(E|H_c)), but this does not undermine the paper's argument.

### 2.6 "Citation backlog undermines credibility"

There are approximately 67 CITATION_NEEDED markers in the paper body. This remains the single largest practical vulnerability. The arguments are correct, but a hostile reviewer could use the missing citations to question scholarly rigor. Key gaps: Earman's exact "not an innocuous assumption" wording, Stanford's exact term of art, Shimony 1970 publication details, and several secondary sources.

**Status:** Outstanding. Must be resolved before submission.

---

## 3. Overall Assessment

**The five pass-2 items are all resolved.** Items 1, 3, 4, and 5 are fully fixed. Item 2 (self-undermining) is acceptably scoped as future work.

**No remaining argumentative vulnerability would allow a sophisticated Bayesian to dismiss the paper.** The paper:

- Engages the strongest versions of 14 defenses, including the most technically sophisticated ones (imprecise probabilities, hierarchical Bayes, Solomonoff induction, PAC-Bayes).
- Honestly states the limitation of its own results (Corollary 4 / ratio invariance).
- Draws the Bayesian statistics vs. Bayesian epistemology distinction clearly and repeatedly.
- Addresses the "proves too much" objection with a thorough four-part treatment.
- Credits Bayesian methods where credit is due (Sections 4.x Partial Validity subsections, Section 7.2).

**The paper is airtight on argumentation, modulo citations.** The citation backlog (~67 markers) is the only remaining barrier to submission. No philosophical gap remains that a sophisticated Bayesian could exploit to dismiss the core argument.

**Recommendation:** Resolve CITATION_NEEDED markers. The paper is then ready for external review.
