# Progress: The Smuggling Theorem

## Phase Status

| Phase | Status | Date | Notes |
|-------|--------|------|-------|
| 1. Planning | Complete | 2026-04-03 | PLAN.md created (41KB) |
| 2. Literature Research | Complete | 2026-04-03 | Novelty confirmed — no one connected Paper 2 to IBE debate |
| 3. Brainstorming | Complete | 2026-04-03 | Via plan brainstorming notes |
| 4. Steelmanning | Complete | 2026-04-03 | Henderson's vulnerability identified |
| 5. Writing | Complete | 2026-04-03 | All 8 sections written (00-abstract through 07-conclusion) |
| 6. Computational Demos | Complete | 2026-04-03 | 3 demo scripts verified |
| 7. Review Round 1 | Complete | 2026-04-03 | 6 review memos on disk: comprehensive, Bayesian, argument, math, citations, quotes |
| 8. Revision | Complete | 2026-04-03 | Core theorem/rhetoric/quote fixes applied against the review set |
| 9. Review Round 2 | Complete | 2026-04-03 | First round: 5 major, 7 minor. All fixed. |
| 10. Review Round 3 | Complete | 2026-04-04 | 4 major, 7 minor (4 specialist agents). All fixed. |
| 11. Typesetting | Complete | 2026-04-03 | `paper/ibe-smuggling.typ` generated and `paper/ibe-smuggling.pdf` compiled (needs rebuild) |
| 12. Finalization | Not started | | |

## Key Files

- `PLAN.md` — Paper plan (41KB)
- `paper/00-abstract.md` through `paper/07-conclusion.md` — 8 sections, ~17,000 words after revisions
- `paper/REVIEW-comprehensive.md` — Comprehensive review (338 lines, verdict: Revise minor)
- `paper/REVIEW-bayesian.md` — Bayesian steelmanning review (2 critical, 5 moderate)
- `paper/REVIEW-argument.md` — Argument review
- `paper/REVIEW-math.md` — Math review (verdict before revision: INVALID — FIXABLE)
- `paper/REVIEW-citations.md` — Citation review
- `paper/REVIEW-quotes.md` — Quote review
- `paper/ibe-smuggling.typ` — Generated Typst source
- `paper/ibe-smuggling.pdf` — Compiled paper PDF
- `demos/smuggling_construction.py`, `smuggling_construction_v2.py`, `smuggling_paper_numbers.py` — Verified demos

## Review Findings and Resolution

### CRITICAL — Resolved
- **B1 (Causal Bayesian defense)**: Added Section 4.5 engaging Pearl/DAGs. Concedes DAGs improve transparency, argues DAG selection IS explanatory judgment. Added bootstrapping argument: agent without explanatory knowledge to select DAGs can't use Bayesian updating to learn them (model determines likelihood needed for updating). Abstract updated with causal Bayesian caveat + bootstrapping.
- **Math review Part (iii) gap / "free parameter" overclaim**: Reframed Section 3 to keep only the claims actually established by the proof: asymptotic divergence and opposite-conclusion intervals. The broad prior-sweep range is now presented as a comparative observation, not a smuggling-specific theorem.
- **Quote-review misquotes**: Removed quotation marks from unverified Carnap and Popper wording and rewrote them as paraphrases faithful to the cited point.
- **Part (i) quantifier issue**: The theorem now states the asymptotic dominance claim with the correct "for each prior, there exists N(pi)" structure.

### MODERATE — Resolved
- **A1 (Abstract scope)**: Abstract now scopes final claim; causal Bayesian sentence added with bootstrapping.
- **B2 (Bayesian model comparison)**: Section 3.6 objection rewritten to explicitly name BMA, Bayes factors, marginal likelihoods. Response: prior over models is itself explanatory; data for discrimination is the data whose individuation is at issue; concedes non-Bayesian reasoning needed first.
- **B3 (Sprenger/Schupbach)**: Footnote added to Section 4.7 acknowledging probabilistic explanatory power measures; argues they operate on pre-individuated evidence.
- **Transparency asymmetry overstatement**: New Section 4.6 concedes IBE has hidden commitments (virtue-weighting, comparison class). Narrows asymmetry to the specific individuation dimension.
- **"Vacuous/pass-through" rhetoric**: Toned down in abstract + Section 5.5. Now "diminished contribution" / "less than it appears" / "computing specific consequences rather than combining independent sources."

### MODERATE — Not Yet Addressed
- **Henderson emergent compatibilism**: Section 5.4 now addresses the response, but it could still be sharpened with a concrete example of two "natural" parameterisations yielding different individuations. Low priority.
- **Round-2 confirmation**: The revised draft has not yet been re-reviewed after the theorem/rhetoric fixes. The right next step is a fresh review pass, not more speculative theorem expansion.

### MINOR — Not Yet Addressed
- M3: Table 1 Bob posterior at n=8 rounding (99.6% vs 99.55%). Negligible.
- M5: Could note saturation is well-known in latent variable models (effective sample size). Nice-to-have.
- B4: No Howson/Urbach or Earman citations. Could add passing references.

## What a Handover Agent Needs to Know

### To complete this paper:
1. **Review Round 2**: Run `review-philosophy-paper` on the revised draft now that the theorem wording, quotes, and rhetoric have been tightened. This is the main remaining substantive step.
2. **Optional minor fixes**: The remaining items above are low-priority and mostly illustrative rather than structural.
3. **Commit**: Stage all paper files and commit.

### Key architectural decisions already made:
- **Scope**: The paper targets the compatibilist thesis specifically, not all Bayesian epistemology.
- **Concessions made**: IBE has hidden commitments (virtue-weighting, comparison class). Causal Bayesians genuinely improve transparency. Bayes' theorem still computes something non-trivial.
- **Core claim that survived revision**: The prior-individuation link (Section 2) + the Smuggling Theorem's fixed-data divergence result (Section 3, 51.7pp gap from same prior + same data) are the center of the paper. The individuation effect dominates prior effects by ≥3.4x in the worked case.
- **Bootstrapping argument** (added post-review): Agent without explanatory knowledge to judge DAGs cannot update its way to the right model — the model determines the likelihood needed for updating. Either no progress or errors accumulate.

## Session Log

### 2026-04-03
- Created plan, wrote all 8 sections, ran demos, and accumulated the Round-1 review set (comprehensive, Bayesian, argument, math, citations, quotes)
- Addressed: causal Bayesian defense (Section 4.5 + abstract), BMA (Section 3.6), Sprenger footnote, transparency concession (Section 4.6), rhetoric toning (Section 5.5 + abstract), bootstrapping argument
- Added further revision pass against argument/math/quote concerns: removed unverified quote wording, fixed the Part (i) quantifier, and reframed the former Part (iii) overclaim as a comparative range observation rather than a theorem.
- Typesetting completed: generated `paper/ibe-smuggling.typ` and compiled `paper/ibe-smuggling.pdf`
- Remaining work is a genuine second review round plus optional low-priority polish

### 2026-04-03 (continued) — Review Round 2

Ran `review-philosophy-paper` with 4 specialist subagents (math-checker, quote-checker, bayesian-reviewer, argument-checker). One agent (paper-formatting-checker) hit a rate limit and was not used.

**Review Round 2 findings (5 major, 7 minor):**

Major:
1. Add "proves too much?" subsection — critique-specificity to Bayesian subsumption
2. Strengthen model-comparison response (Section 3.6) — avoid begging the question
3. Address objective Bayesianism / Jaynes / max-entropy
4. Clarify "strong subsumption thesis" target — may be bolder than any single interlocutor
5. Signal causal Bayesian narrowing earlier in abstract/introduction

Minor:
6. Sharpen bridge premise "absent a separate reason" qualifier (Section 2.2)
7. Tighten "overdetermination" language (Section 2.4, 5.2)
8. Address pragmatic defense briefly (Section 6 area)
9. Remove/cite orphaned bibliography entries
10. Fix malformed Okasha DOI in bib
11. Trim Section 6.2 winner reversal
12. Qualify calculator analogy (Section 5.3)

**All 12 fixed.** Key additions:
- New Section 5.5: Objective Bayesianism and Maximum Entropy
- New Section 5.7: Does This Critique Prove Too Much?
- Pragmatic defense paragraph in Section 6.4
- Subsumption thesis clarification in Sections 1.4 and 6.3
- Causal DAG narrowing signaled in Section 1.4 scope note
- Bridge premise sharpened (Section 2.2)
- "Overdetermination" → "jointly shaped through both channels"
- Calculator analogy qualified with caveat
- Winner reversal trimmed to one paragraph
- Orphaned bib entries (de Finetti, Ramsey) removed; Pearl, Spirtes, O'Hagan, Jaynes now cited
- Okasha DOI fixed; O'Hagan citation added to Section 4.4

### 2026-04-04 — Review Round 3

Ran `review-philosophy-paper` again with 4 specialist subagents:
- **math-proof-checker**: All formulas correct, theorem proof valid. Two Table 1 rounding errors (n=2 Bob: 57.7→57.6%, n=8 Bob: 99.6→99.5%). One ratio (15.2 vs 15.1) from rounded intermediates.
- **quote-checker**: All quotes have specific page numbers. No fabrication detected. 5 attributed claims lack page numbers (Pearl, Spirtes, O'Hagan general citations — acceptable; Kaye 2026a/c should get section refs). BibTeX multi-author formatting incorrect. Sprenger & Hartmann missing DOI.
- **bayesian-reviewer**: (1) Convergence theorems not addressed — most serious omission; (2) model-comparison regress asserted not demonstrated; (3) Jaynes characterization too weak — doesn't engage full-joint-distribution version; (4) Solomonoff deserves footnote; (5) "Proves too much" adequate but could sharpen; (6) Dutch Books handled adequately; (7) Scope distinction maintained but medical example could confuse.
- **argument-reasoning-checker**: (1) Bridge premise gap: Section 2 establishes "rational pressure" but Section 3 assumes "determination"; (2) "Double circularity" is misnomer — structure is common-source dependency; (3) Inversion equivocation — "largely computes consequences" oscillates; (4) Likelihoodism not addressed in "proves too much"; (5) Section 6 redundancy.

**Review Round 3 verdict: Revise** (all fixable in one pass).

**All 11 issues fixed:**

Major (4):
1. **Convergence-theorem response** — new Section 3.7 "Convergence Does Not Close the Gap." Alice's evidence saturates; Bob's diverges. Standard convergence theorems require shared likelihood models; the smuggling construction shows agents use different models, so divergence is permanent.
2. **Bridge premise gap** — new paragraph in Section 3.8 distinguishing three grades: consistency (too weak), rational pressure (the philosophical claim), determination (what formal construction assumes). Argues rational pressure suffices.
3. **"Double circularity" renamed** — all instances replaced with "common-source dependency" (13 occurrences). Section 2.4 retitled. Added note that structure is not logically circular.
4. **Jaynes/max-entropy strengthened** — Section 5.5 now engages with full-joint-distribution version. Response: deriving likelihood from max-entropy over joint still requires specifying correlation constraints, which in open-world cases depends on the theoretical framework at issue.

Minor (7):
5. **Solomonoff footnote** — paragraph after Section 5.5 noting universal prior faces same regress + uncomputability.
6. **"Largely computes consequences" sharpened** — replaced with "constrains the range of reachable posteriors and predetermines the direction of the update."
7. **Likelihoodism addressed** — new paragraph in Section 5.7 acknowledging individuation affects likelihoodism but anti-subsumption conclusion unaffected.
8. **Model-comparison regress tightened** — now explicitly acknowledges meta-level may not have same structure; claims weakened appropriately.
9. **Section 6.1 trimmed** — compressed from 4 paragraphs (with displayed equation) to 2 concise paragraphs.
10. **Citation/bib fixes** — Kaye 2026a Section 3 ref added; Kaye 2026c Section 3 ref added; BibTeX multi-author entries fixed to `and`-separated format (O'Hagan, Schupbach, Spirtes, Sprenger); Sprenger & Hartmann DOI added; Table 1 rounding errors corrected.
11. **Medical example clarified** — new paragraph at start of Section 3.1 noting it's pedagogical, not a critique of Bayesian diagnostic practice.

### Current state

The assembled paper (`paper/ibe-smuggling.md`) has been through 3 review rounds with all identified issues resolved. The `.typ` and `.pdf` need rebuilding. Key structural decisions:

- **Terminology**: "common-source dependency" (not "double circularity") throughout
- **Section 5 expanded**: now 5.1–5.8 (added Objective Bayesianism 5.5, Proves Too Much 5.7)
- **Section 3 expanded**: now 3.1–3.8 (added Convergence 3.7, bridge-premise note in 3.8)
- **All citations clean**: no orphaned bib entries, proper BibTeX formatting, DOIs where available

### Ready for adversarial challenging

The paper's known remaining vulnerabilities (for adversarial iteration):

1. **Bridge premise strength**: The philosophical argument (Section 2) establishes rational pressure; the formal construction (Section 3) assumes determination. The new paragraph in 3.8 explicitly bridges this, but a determined Bayesian could press on agents who maintain full structural uncertainty via model averaging.

2. **Convergence under model comparison**: Section 3.7 argues convergence requires shared models. A Bayesian could respond: "With model comparison, the agents *will* converge on the true model — so the smuggling problem is resolved empirically in the long run." The paper addresses this by noting model comparison returns us to Section 3.6, but this chain could be pressed further.

3. **Jaynes full-joint**: The response argues constraint-set choice is theory-dependent in open-world cases. A Jaynesian could press: "Correlation structure is empirically testable; we can *measure* it independently." The paper's response is that in the cases of interest, the measurement requires the theoretical framework — but this is a substantive empirical claim that could be challenged with counterexamples.

4. **Causal Bayesianism scope narrowing**: Section 4.5 concedes that when agents share a causal model, the smuggling problem does not arise. This is a significant narrowing. The paper's residual claim is about open-world cases where the causal model is itself contested — but a critic could argue these cases are rare in mature science.

5. **Likelihoodism vulnerability**: The new paragraph in 5.7 acknowledges individuation affects likelihoodism too. A critic could press: "If the problem affects all formal frameworks that take evidence as input, it IS a proves-too-much problem — you've just redescribed theory-ladenness." The paper's response is that the anti-subsumption conclusion is specific to Bayesianism's claim to subsume IBE, which likelihoodism doesn't make.

6. **Henderson's emergent compatibilism**: Section 5.4 could be strengthened with a concrete example of two "natural" parameterisations yielding different individuations (flagged since Round 1, still not addressed in full).

7. **Nonparametric Bayesian methods**: Not addressed. Dirichlet process mixtures and Bayesian nonparametrics can make the candidate model set arbitrarily rich, reducing dependence on prior structural commitments. The paper should at least mention this.
