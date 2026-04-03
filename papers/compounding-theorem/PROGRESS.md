# Progress: The Compounding Problem

## Phase Status

| Phase | Status | Date | Notes |
|-------|--------|------|-------|
| 1. Planning | Complete | 2026-04-03 | PLAN.md (374 lines), BRAINSTORM.md, STEELMAN.md |
| 2. Literature Research | Complete | 2026-04-03 | Novelty confirmed — no existing work on compounding of these specific gaps |
| 3. Brainstorming | Complete | 2026-04-03 | Key insights in BRAINSTORM.md |
| 4. Steelmanning | Complete | 2026-04-03 | 8 defenses steelmanned in STEELMAN.md |
| 5-6. Writing | Complete | 2026-04-03 | All 7 sections (00-abstract through 06-discussion), ~18K words |
| 7. Computational Demos | Complete | 2026-04-03 | demo_compounding.py + 4 verification scripts (70KB), all pass |
| 8. Review Round 1 | Complete | 2026-04-03 | 5 parallel reviews (argument, math, quotes, citations, Bayesian) |
| 9. Revision | Complete | 2026-04-03 | All critical + most moderate issues addressed |
| 10. Typesetting | Complete | 2026-04-03 | `paper/compounding-theorem.typ` generated and `paper/compounding-theorem.pdf` compiled; only non-blocking Typst math warnings remain |
| 11. Review Round 2 Fixes | Complete | 2026-04-04 | Bib errors, demo model bridge, correlation rebuttal, verification script |
| 12. Finalization | Not started | | |

## Key Files

- `PLAN.md` — Paper plan (374 lines)
- `BRAINSTORM.md` — Phase 3 output (136 lines)
- `STEELMAN.md` — Phase 4 output (131 lines)
- `paper/00-abstract.md` through `paper/06-discussion.md` — 7 sections, ~18K words
- `paper/REVIEW-argument.md` — Argument structure review (306 lines)
- `paper/REVIEW-math.md` — Math proof review (408 lines)
- `paper/REVIEW-quotes.md` — Quote verification review (330 lines)
- `paper/REVIEW-citations.md` — Citation completeness review (363 lines)
- `paper/REVIEW-bayesian.md` — Bayesian steelmanning review (354 lines)
- `paper/compounding-theorem.typ` — Generated Typst source
- `paper/compounding-theorem.pdf` — Compiled paper PDF
- `demos/demo_compounding.py` — Main computational demo (17KB)
- `demos/compounding_demonstration.png` + `.svg` — Publication-quality plots
- `checks/section3_verification.py` — Core formula tests (8 tests, all pass)
- `checks/section3_theorem_check.py` — Ratio decomposition verification
- `checks/section3_theorem_exact.py` — Exact factored form analysis
- `checks/section3_superadditivity.py` — 256-scenario super-additivity scan (0 violations)
- `checks/section3_thirdorder.py` — Third-order derivative verification
- `checks/section5_correlation.py` — Section 5.1 correlation numbers verification (6.2pp, 40.5pp, 21.4pp)

## Review Findings and Resolution

### CRITICAL — All Resolved
- **Inequality direction** (Section 1.3): Was backwards (claimed multiplicative is lower bound; actually tight upper bound). FIXED — now correctly states additive < compound ≲ multiplicative.
- **Earman chapter** (Section 1.2): Was Ch. 7, should be Ch. 8, pp. 195-198. FIXED.
- **Jaynes page** (Section 5.2): Was p. 373, should be Ch. 15 pp. 451-488. FIXED.
- **Super-additivity proof gap** (Section 3.4 Part ii): Analytical proof incomplete; step from step-ratios to reference-ratios verified computationally (256 scenarios, min ratio 1.13, 0 violations). Decision: honestly labelled as computationally verified. The philosophical argument doesn't depend on a fully analytical proof.
- **Missing Defense D7** (Hierarchical Bayesian Modelling): ADDED to Section 5.7. Steelman: hyperpriors over gap parameters + marginalization. Rebuttal: hyper-catch-all, joint distribution reintroduces compounding at meta-level, Bayesian regress.
- **Missing Defense D8** (Solomonoff Induction): ADDED to Section 5.8. Steelman: universal prior resolves all gaps. Rebuttal: uncomputability, UTM dependence, individuation reappears as encoding indeterminacy.
- **Composite steelman**: Section 1.2 now differentiates Earman, Jaynes, and Howson/Urbach positions while noting they converge on the "manageable" conclusion.

### MODERATE — Resolved
- **Absolute vs relative indeterminacy**: Section 4.4 now has explicit "A note on metrics" paragraph distinguishing absolute spread (sub-additive, ceiling artefact) from relative indeterminacy (super-additive, structural result).
- **Norton DOI** (Section 6): Was broken (10.55016/osu/25861709). FIXED to 10.11575/PRISM/39394.
- **Earman first name** (Section 2): Was "James". FIXED to "John".
- **CITATION_NEEDED markers**: All 8 resolved via citation review (Norton 2010 confirmed, Augustin et al. 2014 confirmed, Walley Ch. 1 confirmed, Troffaes 2007 confirmed).

### MODERATE — Resolved (Round 2)
- **Bib errors**: Solomonoff DOI was malformed (parentheses in DOI broke the parser), Gelman & Shalizi volume was 38 (should be 66), all author fields used double-brace format preventing proper BibLaTeX name parsing. FIXED — all 22 entries corrected manually post-conversion. Added header note warning against regeneration without re-applying corrections.
- **Demo individuation model mismatch**: The demo uses lik^k (power-law) while Section 3 uses discrete likelihood profiles. FIXED — added bridging paragraph in Section 4.2 explaining the connection (lik^k is a specific natural parameterisation of Section 3's general framework, corresponding to Kaye 2026b's double-counting scenario).
- **Section 5.1 correlation rebuttal vulnerability**: Under favorable correlation, compound (21.4pp) is smaller than worst individual gap (24.7pp). FIXED — Section 5.1 rebuttal now explicitly acknowledges this, then explains why it doesn't save the defense (still spans threshold, correlation structure undetermined, unfavorable correlation gives 40.5pp).
- **Section 5.1 correlation numbers lacked verification**: Numbers 6.2pp, 40.5pp, 21.4pp were inline-verified but had no standalone script. FIXED — created `checks/section5_correlation.py` which verifies all three figures.
- **Sensitivity table saturation**: At s=1.50, Red spread matches s=1.25 (both 17.3pp) with no explanation. FIXED — added note in Section 4.5 explaining the redistribution range cap at 0.95.
- **Kaye 2026a/b/c title inconsistencies**: Checked all sections — titles are already consistent. Issue was resolved in a prior pass.

## What a Handover Agent Needs to Know

### To complete this paper:
1. **Optional cleanup pass**: Replace converter-awkward calculus notation (`diff`) with cleaner Typst-friendly notation if you want warning-free builds. The PDF already compiles successfully.
2. **Optional Review Round 2**: Run `review-philosophy-paper` skill on the typeset-ready draft. Likely verdict: Accept or Revise (minor).
3. **Optional: Standardize Kaye titles**: Grep for "Kaye 2026" across all sections and ensure consistent titles.
4. **Commit**: Stage all paper files and commit.

### Key results:
- **Compounding Theorem** (Section 3.4): Three parts — (i) monotonicity (extremes at corners), (ii) super-additivity (compound > sum, verified 256/256 scenarios, min ratio 1.13x), (iii) multiplicative approximation (compound ≈ multiplicative expansion, ratio in [0.93, 1.00]).
- **Drug trial demo** (Section 4): Individual gaps 14-25 pp each → compound 48 pp spanning the decision threshold [0.339, 0.821].
- **8 defenses steelmanned** including hierarchical Bayes and Solomonoff.

### Architectural decisions:
- Paper is "purely diagnostic" — no constructive alternative proposed.
- Proportional claims: "Bayesian reasoning requires external epistemic resources" not "Bayesianism is useless."
- Absolute spread is sub-additive (ceiling artefact); relative indeterminacy is super-additive (structural result). Both are reported honestly.

## Session Log

### 2026-04-03
- Full pipeline: plan → lit review → brainstorm → steelman → write all sections → computational demos → 5 parallel reviews → revisions
- All critical issues fixed. D7 (hierarchical Bayes) and D8 (Solomonoff) added. Absolute/relative clarification added. Composite steelman differentiated.
- Typesetting completed: generated `paper/compounding-theorem.typ` and compiled `paper/compounding-theorem.pdf`
- Remaining work is optional second review, title consistency cleanup, and non-blocking Typst warning cleanup

### 2026-04-04
- Review Round 2 fixes: 3 major + 5 minor issues from comprehensive 7-phase review
- Fixed bib: Solomonoff DOI, Gelman & Shalizi volume (38→66), all author fields (double-brace → proper BibLaTeX)
- Added individuation model bridge paragraph to Section 4.2 (lik^k ↔ discrete profiles connection)
- Strengthened Section 5.1 correlation rebuttal: honestly acknowledges compound < worst individual gap under favorable correlation, explains why this doesn't save the defense
- Created `checks/section5_correlation.py` verifying all Section 5.1 numbers
- Added sensitivity saturation note in Section 4.5 (redistribution cap explains plateau)
- Kaye titles verified consistent — no action needed
- Recompiled Typst + PDF
