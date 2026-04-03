# Paper Review: The Compounding Problem

### Summary
This review was conducted after the second fix pass on the revised draft. The earlier round-2 issues are now closed: companion-paper titles are standardized, the near-threshold rationale is explicit, the individuation × redistribution interaction is honestly labeled as qualitative, the demo and sensitivity table are aligned, and the Typst build is warning-free. The remaining issues found in this pass were consistency errors rather than theorem or citation problems, and they have been fixed in the draft.

### Issues Identified In This Pass

#### 1. Sensitivity analysis was not anchored to the main worked case
- **Phase:** Computational-Formal Alignment
- **Location:** `demos/demo_compounding.py`, Section 4.5
- **Problem:** The sensitivity scan's `s = 1.00` row did not reproduce the paper's own Section 4 base case, because the catch-all range was being rescaled asymmetrically around the baseline.
- **Impact:** This made the table look like a contradiction: the main demo reported 14.3 / 24.7 / 14.2 / 48.2, while the sensitivity row at `s = 1.00` reported different catch-all, additive, and compound values.
- **Resolution:** Fixed the scaling rule so that `s = 1.00` reproduces the main interval `[0.15, 0.65]`, updated the table values in Section 4.5, and reran the demo.

#### 2. Section 4 verification language overstated the computation method
- **Phase:** Presentation Honesty
- **Location:** `04-computational-demo.md`
- **Problem:** The text said the script used "exact arithmetic," but the implementation is a deterministic grid evaluation with direct computation, not symbolic or exact arithmetic.
- **Impact:** This invited an avoidable methodological objection.
- **Resolution:** Reworded the section to describe the method accurately as deterministic grid evaluation rather than Monte Carlo sampling.

#### 3. Introduction still promised a stronger Section 4 result than the paper now reports
- **Phase:** Argument Structure / Internal Consistency
- **Location:** `01-introduction.md`, Section 1.4
- **Problem:** The roadmap still said Section 4 shows the compound gap "exceeds 60%," which no longer matches the current worked example.
- **Impact:** A careful reader would infer that the paper's own exposition is out of sync with its actual demo.
- **Resolution:** Updated the roadmap to describe the current worked case accurately: individual gaps of roughly 14--25 percentage points and a 48.2-percentage-point compound spread.

#### 4. One sensitivity-analysis sentence retained an obsolete number after the table fix
- **Phase:** Presentation Consistency
- **Location:** `04-computational-demo.md`
- **Problem:** The text still said the half-scale compound was 24.5 pp after the corrected table showed 25.7 pp.
- **Impact:** Small, but exactly the kind of drift that undermines confidence in a numerically driven paper.
- **Resolution:** Updated the prose to 25.7 pp and rebuilt the paper.

#### 5. The abstract still said "Six Bayesian defenses" after Section 5 grew to eight
- **Phase:** Internal Consistency
- **Location:** `00-abstract.md`
- **Problem:** Section 5 now contains eight defenses, but the abstract still said six.
- **Impact:** Minor, but obvious.
- **Resolution:** Updated the abstract to "Eight Bayesian defenses."

### Current Status
- The demo output now matches the reported Section 4 values.
- The sensitivity table is internally consistent and anchored to the base case.
- The generated Typst file rebuilds cleanly, and `typst compile` now completes without warnings.
- No new theorem-level or rhetoric-level blockers were found in this pass.

### Recommendation
**Proceed.**

The paper is now in a clean state for the next external review pass. Any further work should focus on new adversarial review rather than local consistency repair.
