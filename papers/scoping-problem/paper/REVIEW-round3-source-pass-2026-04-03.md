## Paper Review: Hypothesis Space for What? Bayesianism and the Scoping Problem

### Focus

This was a targeted post-revision review of the source-verification pass, not a ground-up reconsideration of the whole argument. The goal was to check whether the revisions actually cleared the main Round 2 bottleneck and to identify the next real blocker.

### Summary

The source pass substantially improved the paper. The introduction now uses correct locators for the Strevens and Hartmann/Sprenger passages, Section 2 no longer relies on loose source clustering for the evidence-individuation bridge, Section 6 now has exact support for the open-minded Bayesian repair discussion, the Wenmackers and Romeijn metadata bug has been fixed, and the paper still rebuilds cleanly to Typst/PDF. This means the old headline review judgment needs updating: citation precision is no longer the dominant flaw in the draft.

The remaining weaknesses are now narrower and clearer. The `D` branch is still the least literature-secure part of the paper, and the `House` examples are still defensible only as explicitly illustrative web cases rather than as strong motivating evidence for a final external version.

### Major Issues

#### 1. `D` Remains The Main Literature-Risk Branch
- **Location:** [05-modularity-and-global-embedding.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/05-modularity-and-global-embedding.md), [07-discussion.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/07-discussion.md)
- **Problem:** The paper is now careful about `D`, but it still has not fully positioned that branch against the most relevant local/global obstruction literature.
- **Impact:** This does not threaten the paper's overall argument, because `D` is no longer carrying the paper's novelty claim. But it does remain the main reason not to overstate the paper's contribution externally.
- **Suggestion:** Keep `D` secondary unless and until that literature relation is checked directly.

### Minor Issues

#### 1. The `House` Cases Are Still Illustrative Rather Than Archival
- **Location:** [03-motivating-cases.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/03-motivating-cases.md)
- **Problem:** The cases are now responsibly framed and cited, but they still depend on fandom pages.
- **Impact:** Fine for an internal or exploratory draft; slightly weak for a submission-facing paper.
- **Suggestion:** Either keep them explicitly as diagnostic theatre, as the draft now does, or swap them for a non-fiction analogue later.

#### 2. The New Workflow Files Should Become The Canonical Status Source
- **Location:** [PLAN.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/PLAN.md), [PROGRESS.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/PROGRESS.md), [paper/README.md](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/paper/README.md)
- **Problem:** These now exist and are good, but future passes need to treat them as canonical rather than letting status live only in chat and scattered notes.
- **Impact:** Process, not argument.
- **Suggestion:** Update them as the paper moves into any further review/revision cycle.

### Strengths

- The paper is now much more citation-disciplined at exactly the places where it was weakest.
- The evidential-scoping vs. evidence-individuation distinction is clearer and better supported.
- The open-minded Bayesian repair discussion now engages the right sources rather than gesturing vaguely at a literature.
- The references section is cleaner and more honest after splitting academic references from illustrative web sources.
- The explicit mentions of the numerical check scripts help the formal sections read as verified rather than merely hand-waved.

### Recommendation

**Revise (minor)**

The paper is in a better state than it was after Round 2. The main citation bottleneck has largely been addressed. The next meaningful work is not broad architectural change, but either:

1. a focused literature-positioning pass on `D`, or
2. a submission-facing polish pass that keeps `D` secondary and accepts the `House` cases as illustrative only.
