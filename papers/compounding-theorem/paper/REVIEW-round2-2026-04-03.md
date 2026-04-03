# Paper Review: The Compounding Problem

### Summary
This review was conducted on the revised, typeset-ready draft after the first review round and compilation pass. The paper's core result remains strong: the unified posterior formula is clear, the super-additivity claim is carefully bounded, and the computational demo still gives the paper a concrete decision-theoretic payoff. The remaining issues are not theorem-breaking, but they do affect how robust the paper looks under adversarial reading. In particular, the reference apparatus is still inconsistent across sections, the drug-trial demo needs a more explicit explanation of why a near-threshold baseline is the right test case, and one of the three advertised pairwise interactions is still qualitative rather than formally parallel to the other two.

### Major Issues

#### 1. Companion-paper titles are still inconsistent across section reference lists
- **Phase:** Quote and Citation Accuracy
- **Location:** Section reference blocks, especially `01-introduction.md`, `02-three-gaps.md`, `03-interaction-structure.md`, `05-rebuttals.md`, `06-discussion.md`
- **Problem:** `Kaye 2026a` and `Kaye 2026b` are cited under different titles in different sections.
- **Impact:** This looks sloppy in a paper that depends heavily on an integrated research programme. A careful reader may wonder whether the cross-paper references are stable.
- **Suggestion:** Standardize all sections to one canonical title for each companion paper.

#### 2. The drug-trial demo still invites the “knife-edge baseline” objection unless the calibration choice is made explicit
- **Phase:** Scope Calibration / Computational-Formal Alignment
- **Location:** `04-computational-demo.md`
- **Problem:** The baseline posterior is 0.544, just above the 0.50 approval threshold. The text says the scenario is “designed to be generous to the Bayesian,” but it does not yet say clearly enough that the point of the demo is to test decision relevance precisely in the regime where posterior guidance matters most: cases near action thresholds.
- **Impact:** A Bayesian critic can dismiss the example as contrived rather than engaging the real claim that compounding is decision-relevant in non-overwhelming-evidence cases.
- **Suggestion:** State plainly that the baseline is intentionally near the threshold because the practical test is whether individually moderate gaps become action-reversing when evidence is not decisive.

#### 3. The individuation × redistribution interaction is still weaker than the other two and should be labeled that way
- **Phase:** Argument Structure
- **Location:** `03-interaction-structure.md`, Section 3.2.3 and the section summary
- **Problem:** Sections 3.2.1 and 3.2.2 are formalized with propositions, but 3.2.3 remains qualitative. The text currently presents all three pairwise interactions on near-symmetric footing.
- **Impact:** This gives an attentive reader a legitimate asymmetry objection: the formal compounding theorem is doing most of its work through two formal interactions plus computational verification, not through three equally established pairwise proofs.
- **Suggestion:** Explicitly describe 3.2.3 as a qualitative coupling about what counts as reasonable redistribution under different individuations, and state in the summary that the formal result rests primarily on the first two interactions plus the full-system scan.

### Minor Issues

#### 4. The final Typst build still emits derivative-notation warnings
- **Phase:** Prose and Presentation
- **Location:** `compounding-theorem.typ`
- **Problem:** The generated Typst still uses deprecated `diff` notation in several derivative displays.
- **Impact:** This does not block the PDF, but it makes the build look unfinished.
- **Suggestion:** Replace the deprecated derivative notation with warning-free notation in the final source or artifact.

### Strengths
- The paper is much more honest than the typical anti-Bayesian critique about the distinction between absolute and relative indeterminacy.
- The computational demo gives the formal result a concrete practical interpretation instead of leaving it as an abstract theorem.
- The steelmanning is serious enough that the paper reads as a structural critique rather than a caricature attack.
- The paper's target is now well-scoped: it is attacking the “individually manageable, collectively manageable” defense, not Bayesian practice in general.

### Specialist Checks Recommended
- `bayesian-reviewer` on Section 4 if a third-pass review wants to stress-test the decision-threshold framing.
- `argument-reasoning-checker` on Section 3.2.3 if a future pass tries to strengthen that qualitative interaction into a proposition.

### Recommendation
**Revise.**

The paper is close. The remaining issues are localized and mostly about presentation honesty, consistency, and symmetry of exposition rather than theorem validity.
