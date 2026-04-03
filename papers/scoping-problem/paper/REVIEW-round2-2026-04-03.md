## Paper Review: Hypothesis Space for What? Bayesianism and the Scoping Problem

### Summary

The paper argues that Bayesian updating is not self-applying in open-world inquiry because the framework does not itself determine what evidence is evidence for, when neighboring domains become live, or when modular local models must be coupled. It develops that claim in three layers: a philosophical scoping diagnosis (`C`), a locality-failure payoff under honest expansion (`B`), and a modular/global underdetermination payoff (`D`), then pressure-tests Bayesian repairs through the openness/principled-scoping/tractability lens (`A`). The current draft is much stronger than the earlier exploratory version: the target is cleaner, the tone is more sympathetic, and the formal sections are better integrated with the philosophical conclusion. It now reads like a real draft rather than a note stack, but it is still one revision away from being source-complete and submission-ready.

### Major Issues

#### 1. Citation Precision Is Improved But Not Yet Publication-Grade
- **Phase:** Quote and citation accuracy
- **Location:** [09-full-draft.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/09-full-draft.md), especially Sections 1, 2, 3, 6, and References
- **Problem:** The draft now has a real references section and several key claims are sourced, but citation precision is still uneven. Some core framing claims use strong sources well (`Strevens`, `Greaves and Wallace`, `Hartmann and Sprenger`), but other inherited claims remain citation-light or rely on broad source attribution rather than exact passage-level support. The `House` examples are now responsibly web-sourced as heuristic illustrations, but they remain weaker than peer-reviewed or primary non-fiction cases for a final paper.
- **Impact:** This is the main blocker to calling the paper complete in an external-circulation sense. The argument is now draft-complete, but not yet citation-complete.
- **Suggestion:** Run one dedicated source-verification pass next. Prioritize: exact passage support for the Section 2 scoping/evidence-individuation bridge, one or two exact awareness-growth/open-minded Bayesian sources in Section 6, and a decision on whether to keep the `House` cases or replace them with a verified non-fiction analogue.

#### 2. The `D` Branch Is Useful But Still Literature-Insecure
- **Phase:** Bayesian steelmanning / scope calibration
- **Location:** [05-modularity-and-global-embedding.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/05-modularity-and-global-embedding.md), [07-discussion.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/07-discussion.md)
- **Problem:** The paper now handles `D` more cautiously, which is good, but the review-state remains the same: `D` is not yet securely positioned against nearby local/global or obstruction-style literature. The draft no longer overclaims novelty, but it still lacks a clean “this is new / this is a reformulation / this is a pedagogical toy” determination.
- **Impact:** This does not sink the paper, because the manuscript no longer depends on `D` being a headline-novel theorem. But it does mean `D` remains the weakest literature-facing branch.
- **Suggestion:** Treat `D` as a supporting payoff until the literature relation is verified. If the next source pass finds close antecedents, keep `D` but recast it as a clarifying toy presentation inside the larger scoping argument.

### Minor Issues

#### 1. Section 2 Still Carries More Architectural Weight Than Its Citations Fully Show
- **Phase:** Argument structure
- **Location:** [02-the-scoping-problem.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/02-the-scoping-problem.md)
- **Problem:** The section now distinguishes scoping from evidence individuation more clearly, but the bridge still does a lot of argumentative work quickly.
- **Impact:** A skeptical Bayesian reader could still say the paper is renaming a cluster of already-known pressures rather than isolating a new one.
- **Suggestion:** Add one compact sentence making the exact novelty profile explicit: scoping is a level-outward problem, not a replacement label for evidence individuation.

#### 2. The Formal Sections Would Benefit From Explicit Mention Of The Computational Checks
- **Phase:** Computational-formal alignment
- **Location:** [04-locality-failure-under-expansion.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/04-locality-failure-under-expansion.md), [05-modularity-and-global-embedding.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/05-modularity-and-global-embedding.md)
- **Problem:** The scripts exist, but the paper does not signal that the toy claims were numerically checked.
- **Impact:** Not a logical defect, but a missed credibility gain for the target audience.
- **Suggestion:** Add a brief note in a preface, appendix, or README pointing to the check scripts.

#### 3. The References Section Is Serviceable But Mixed In Genre
- **Phase:** Prose and presentation
- **Location:** [08-conclusion.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/08-conclusion.md)
- **Problem:** The references mix encyclopedia chapters, journal articles, unpublished manuscripts, and fandom pages in one flat list.
- **Impact:** Acceptable for a draft, but slightly rough for a paper aiming at professional presentation.
- **Suggestion:** In a later pass, split “Academic References” from “Illustrative Web Sources” if the `House` examples remain.

### Strengths

- The target is now substantially cleaner. The draft no longer sounds like it is attacking “Bayesianism” indiscriminately; it explicitly targets the thin inquiry-guiding update core.
- The paper is proportioned well. It no longer tries to prove that Bayesian reasoning is useless or globally incoherent.
- The `B` section is the strongest part of the manuscript. The ratio-locality objection is now surfaced and answered explicitly rather than left implicit.
- The `D` section is much better behaved than before. It now presents modular/global non-uniqueness as a conditional payoff rather than a grand theorem about everything updating everything else.
- The tone is appropriately sympathetic. Bayesian repairs are taken seriously before being limited.
- The manuscript now compiles cleanly to Typst/PDF, which matters for actual paper workflow.

### Specialist Checks Recommended

- `bayesian-reviewer` on [01-introduction.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/01-introduction.md), [02-the-scoping-problem.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/02-the-scoping-problem.md), and [06-pressure-test-on-repairs.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/06-pressure-test-on-repairs.md)
- `argument-reasoning-checker` on the paper-level chain from `C` to `B`/`D` to `A`
- `math-proof-checker` on [04-locality-failure-under-expansion.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/04-locality-failure-under-expansion.md) and [05-modularity-and-global-embedding.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/05-modularity-and-global-embedding.md)
- `quote-checker` on [01-introduction.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/01-introduction.md) and [03-motivating-cases.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/03-motivating-cases.md)

### Recommendation

**Revise**

The core paper is now in good enough shape that the next work should be source verification and literature-positioning, not conceptual reinvention. The argument is structurally sound, the formal payoffs are integrated, and the draft is readable end-to-end. But the manuscript is not yet citation-tight enough to count as finished in a submission-facing sense, and `D` still needs one more literature pass before it can be presented with full confidence.
