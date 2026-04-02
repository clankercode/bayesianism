# Quote Check Report — Second Pass

**Reviewer:** Quote-checker subagent (second pass)
**Date:** 2026-04-02
**Basis:** REVIEW-quotes.md (first-pass findings) + full re-read of 00-abstract.md through 07-conclusion.md

---

## Checklist: First-Pass Critical Issues

### 1. Sprenger (2020) misattribution — FIXED

The body of §2.2 (Horn B) no longer attributes any specific claim to Sprenger (2020). The text
was reworked to read:

> "Recent work in Bayesian philosophy of science has explored sensitivity analysis approaches to
> nuisance parameters, including catch-all likelihoods, treating them as parameter ranges rather
> than quantities that must be fixed."

No author is named. The reference block at the end of 02-trilemma.md includes an explicit comment:
`<!-- Sprenger (2020) reference removed: the body no longer attributes a specific claim to this
paper. If a correct source for sensitivity analysis applied to catch-all likelihoods is found,
add it here. -->`

**Status: FIXED.** The misattribution is gone. The anonymous CITATION_NEEDED for a correct
sensitivity-analysis source remains as a placeholder — this is acceptable.

---

### 2. Fitelson (2007) misattribution — FIXED

The body of §2.3 C3 no longer says "Fitelson (2007) observes that the catch-all creates
fundamental difficulties." The text was reworked to an anonymous formulation:

> "Other work at the boundary of Bayesian and likelihoodist approaches to confirmation has noted
> fundamental difficulties that arise when the hypothesis space is treated as closed, difficulties
> closely related to the catch-all problem"

A CITATION_NEEDED comment asks for the correct source. Fitelson (2007) does not appear in the
references of 02-trilemma.md.

**Status: FIXED.** The specific misattribution is removed. The unfilled citation slot is an
open item but is no longer a false attribution.

---

### 3. Yudkowsky "last invention" quote — FIXED

The phrase "the last invention that needs to be made" and the accompanying hedge "or words to
that effect" do not appear anywhere in 04-failed-defenses.md or any other section. In §4.4,
the treatment of LessWrong/Solomonoff was rewritten to:

> "In the LessWrong rationalist community, Solomonoff induction is often treated as the
> *theoretical ideal* of inductive reasoning — the gold standard against which practical methods
> are measured — because it is theoretically complete in the sense of converging on any
> computable regularity in the data."

No Yudkowsky quote or attribution. This is a general claim about the LessWrong community, not
a quoted individual, and carries a CITATION_NEEDED for Hutter (2005).

**Status: FIXED.** The bogus quote is gone and no new attributed quote replaces it.

---

### 4. Gelman quotation marks — FIXED

In §4.5, the Gelman et al. (2013) passage is now explicitly flagged as a reconstruction, not a
direct quotation:

> "This is a reconstruction of their position rather than a direct quotation: the spirit of
> Gelman et al.'s approach is that all models are approximations and the goal is to find the
> most useful one."

No misleading quotation marks remain on a claimed Gelman direct quote. Box's aphorism ("all
models are wrong, but some are useful") is still correctly attributed to Box (1976) with its own
citation.

**Status: FIXED.** The false-quote presentation is corrected; the text is now clearly marked as
a reconstruction.

---

### 5. Phlogiston error — FIXED

Section 1.4 was substantially corrected. The **Heat** subsection now reads:

> "In the eighteenth century, the dominant theory of heat was the *caloric theory*, which treated
> heat as a subtle material fluid. The kinetic theory of heat — which treats heat as molecular
> motion, something categorically different from a substance — was not among the seriously
> conceived alternatives."

A parenthetical note is appended: "(Note: phlogiston was a distinct theory of *combustion*, not
of heat per se; the caloric vs. kinetic contrast is the correct example for heat as a substance
vs. process.)"

The "leading theories of heat were phlogiston theory and caloric theory" construction no longer
appears in §1.4.

In §2.3 C2, the bullet still reads "Pre-Lavoisier chemists choosing between phlogiston theories
had no slot for oxygen-based chemistry" — this use is about combustion/Lavoisier, which is
historically accurate (Lavoisier did overthrow phlogiston by identifying oxygen's role in
combustion). That usage is fine; it does not conflate phlogiston with heat.

**Status: FIXED.** The main §1.4 conflation is corrected. The §2.3 C2 phlogiston reference
is accurate in context.

---

## Checklist: New Problems Introduced by the Fixes

### 6. Did the fixes introduce new problematic quotes or attributions?

Checked each location where first-pass critical issues were fixed:

- **§2.2 (Sprenger fix):** Replacement text is anonymous and hedged with CITATION_NEEDED. No new
  attribution introduced. Clean.

- **§2.3 C3 (Fitelson fix):** Replacement text is anonymous with CITATION_NEEDED. No new
  attribution. Clean.

- **§4.4 (Yudkowsky fix):** No new quote or named attribution. The phrase "In the LessWrong
  rationalist community" is a community-level generalization, not a quote. Acceptable.

- **§4.5 (Gelman fix):** "This is a reconstruction of their position rather than a direct
  quotation" is explicitly flagged. No new quotation marks. Clean.

- **§1.4 (phlogiston fix):** The note "(Note: phlogiston was a distinct theory of *combustion*,
  not of heat per se; ...)" is accurate and uncited — it is a well-established historical fact
  that does not require a specific citation. The fix does not introduce a new problematic claim.

**Verdict: No new problematic quotes or attributions were introduced by the fixes.**

---

## CITATION_NEEDED Marker Count

Total CITATION_NEEDED markers remaining across paper sections 00–07:

| File | Count |
|------|-------|
| 01-setup.md | 5 |
| 02-trilemma.md | 11 |
| 03-propagation.md | 2 |
| 04-failed-defenses.md | 39 |
| 05-connections.md | 5 |
| 06-computational-demos.md | 0 |
| 07-conclusion.md | 2 |
| **Total** | **64** |

This count was obtained from `grep -c CITATION_NEEDED` on each file. The high count in
04-failed-defenses.md (39) reflects that most markers are in the reference lists, where journal
volumes, page numbers, and publisher details are flagged for verification rather than in the
running prose. The structural/attribution problems flagged as CRITICAL in the first pass have
all been resolved.

---

## Remaining Issues (Non-Critical, Not Blocking)

The following issues from the first-pass review remain open. None are false attributions; all
are vague or unverified citations that should be addressed before journal submission.

1. **Earman (1992) chapter attribution** (§1.1): "not an innocuous assumption" is cited to
   Earman 1992 without chapter or page. The first-pass review suspected Ch. 7 might be wrong
   (partition discussion is more Ch. 1 or 3). The current text drops the chapter number and just
   says "(Earman 1992)" — still a CITATION_NEEDED, but no longer a potentially wrong chapter.

2. **Shimony (1970) "tempering condition"** (§1.4, §2.1, §3.4): The term and formulation are
   unverified. The citation is present but no page number is given for the specific term within
   a 94-page essay.

3. **Sober (2008) in §2.3 C3**: Cited for "identifies this as the standard move and notes its
   philosophical costs clearly" — no chapter or page. VAGUE_CITATION.

4. **Yudkowsky / LessWrong in §1.3 and §4.5**: The sequence "How to Actually Change Your Mind"
   is cited by URL. This is now presented as the sequence title rather than a quote from
   Yudkowsky about Bayesian reasoning, with an explanatory comment noting it is not a direct
   quote. The fix is adequate for now, though a specific essay URL ("An Intuitive Explanation of
   Bayes' Theorem") would be stronger for §4.5.

5. **Many reference-list CITATION_NEEDEDs** (volume numbers, page ranges, publishers): These are
   clerical verification tasks, not attribution problems. They do not affect the validity of the
   arguments.

---

## Summary Assessment

All five critical issues identified in the first-pass review have been correctly addressed:

| Issue | First-Pass Severity | Second-Pass Status |
|-------|--------------------|--------------------|
| Sprenger (2020) misattribution | CRITICAL | FIXED — attribution removed |
| Fitelson (2007) misattribution | CRITICAL | FIXED — attribution removed |
| Yudkowsky "last invention" quote | CRITICAL | FIXED — quote removed |
| Gelman quotation marks | CRITICAL | FIXED — marked as reconstruction |
| Phlogiston/heat conflation | MODERATE | FIXED — corrected with note |

No new attribution problems were introduced. 64 CITATION_NEEDED markers remain, primarily
clerical (page numbers, publisher verification) rather than substantive. The paper is clear
of false or misleading attributions in its running prose.
