# Paper Review: The Smuggling Theorem

### Summary
This review was conducted on the revised post-typesetting draft after the theorem, quote, and rhetoric fixes. The paper's core argument remains strong: the prior-individuation link is clearly stated, the same-prior worked example is numerically solid, and the scope restrictions are much better than in the first review round. The remaining problems are not structural failures of the thesis, but they do matter for publication readiness because they create avoidable openings for a hostile reader. In particular, a few stale sentences still advertise claims the theorem no longer proves, one quantitative sentence in the abstract overstates the comparison with prior variation, and one legacy demo script no longer aligns with the paper's final framing.

### Major Issues

#### 1. Stale theorem rhetoric still overclaims what Section 3 proves
- **Phase:** Mathematical Validity / Scope Calibration
- **Location:** `03-smuggling-theorem.md`, theorem introduction and gloss
- **Problem:** The section introduction still says the theorem shows that "the posterior can be driven to any target value," even though the revised theorem now proves only asymptotic divergence and opposite-conclusion intervals. The sentence immediately after part (i) also says the factored model produces a "more extreme posterior," which is imprecise; what is shown is a higher posterior for `D` on the all-positive profile once `n` is large enough.
- **Impact:** This reintroduces exactly the theorem-overreach the previous revision was meant to remove, and it gives a mathematically attentive reader an easy criticism.
- **Suggestion:** Rewrite the setup sentence and the gloss so they match the current theorem statement exactly.

#### 2. The abstract overstates the prior-gap comparison
- **Phase:** Scope Calibration / Computational-Formal Alignment
- **Location:** `00-abstract.md`
- **Problem:** The abstract says the individuation-driven gap "exceeds the maximum achievable prior-driven gap by a factor of 3.4." That is not true as stated. The 3.4x figure comes from the paper's matched moderate-prior comparison (`0.15` vs `0.25`) under Alice's individuation, not from the global maximum prior-driven gap over all possible priors.
- **Impact:** This is a precise quantitative overclaim in the paper's most visible paragraph. A careful reader can falsify it immediately from the demo outputs.
- **Suggestion:** Replace "maximum achievable" with wording that explicitly ties the comparison to the matched moderate-prior decomposition in Section 3.4.

#### 3. A legacy demo script is out of sync with the final paper
- **Phase:** Computational-Formal Alignment
- **Location:** `demos/smuggling_construction.py`
- **Problem:** The script is written as if it directly supports the final paper's Section 3 claim, but it uses a different framing (`H_unify` vs `H_separate`), very different priors, and an exploratory parameter regime in which prior effects often dominate individuation effects. That is not the paper's final construction.
- **Impact:** Anyone checking the demos may conclude that the computational appendix undercuts the paper's own decomposition claim.
- **Suggestion:** Mark the script explicitly as an exploratory development artifact and point readers to the paper-aligned demos (`smuggling_paper_numbers.py`, `smuggling_construction_v2.py`) for the final construction.

### Minor Issues

#### 4. Same-prior versus different-prior framing drifts across sections
- **Phase:** Argument Structure / Prose and Presentation
- **Location:** `02-henderson-lipton.md`, `05-defense-inverted.md`, `07-conclusion.md`
- **Problem:** A few transitions still describe Section 3 as a case where agents have "different IBE-inspired priors," even though the core construction deliberately fixes the same prior and introduces different priors only later as a decomposition.
- **Impact:** This creates avoidable internal inconsistency in the paper's own summary of its formal result.
- **Suggestion:** Standardise the wording: same prior in the core construction, moderate prior differences only in the decomposition extension.

### Strengths
- The same-prior worked example is clear, memorable, and numerically well-supported.
- The current scope restrictions are much more defensible than the earlier "free parameter" framing.
- The causal-Bayesian concession improves the paper rather than weakening it; it shows the argument is engaging the strongest available response.
- The distinction between within-framework computation and cross-framework constraint is now philosophically sharp.

### Specialist Checks Recommended
- `math-proof-checker` on the final theorem wording if a third-pass publication gate is wanted.
- `bayesian-reviewer` on Sections 3.6 and 5.4 if the next round is focused on the strongest model-comparison response.

### Recommendation
**Revise.**

The paper's core argument is sound enough to keep moving, but the remaining issues should be fixed before treating this draft as review-clean. They are concrete and localized rather than structural, so one focused revision pass should be enough.
