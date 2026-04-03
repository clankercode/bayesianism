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
| 9. Review Round 2 | Not started | | |
| 10. Typesetting | Complete | 2026-04-03 | `paper/ibe-smuggling.typ` generated and `paper/ibe-smuggling.pdf` compiled |
| 11. Finalization | Not started | | |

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
