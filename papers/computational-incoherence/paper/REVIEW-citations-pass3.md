# Citation Audit Pass 3: "Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology"

**Reviewer:** Claude (automated citation checker, Phase 9 Round 3)
**Date:** 2026-04-03
**Scope:** Changed sections (01, 03, 04, 05, 06, 07, 09) with cross-section consistency check of all sections (00--09)

---

## Summary

Pass 2 identified 0 CRITICAL, 2 MODERATE, and 6 MINOR issues. All 8 have been addressed. This pass verifies each fix, checks the new Spielman & Teng 2004 reference for completeness, and audits cross-section consistency. The manuscript is now in strong citation health with only cosmetic residual issues.

---

## 1. Verification of Pass 2 Fixes

### NEW-1 (MODERATE): Section 6 in-text "Kaye 2026a" changed to "Kaye 2026b"

- **Section 6, line 5:** Now reads "(Kaye 2026b, Sections 1 and 3)" -- **VERIFIED CORRECT.**
- **Section 6, line 39:** Now reads "(Kaye 2026b, Section 3.2)" -- **VERIFIED CORRECT.**
- **Section 6 reference list, line 83:** Lists "Kaye, Max (2026b)" for the evidence individuation paper -- consistent.
- **Status: RESOLVED.**

### NEW-5 (MODERATE): Icard 2018 page numbers updated to journal pagination

- **Section 7, line 63:** Now reads "Icard 2018, pp. 171-172" -- **VERIFIED CORRECT.** (Was "pp. 1-2")
- **Section 7, line 69:** Now reads "Icard 2018, pp. 177-178" -- **VERIFIED CORRECT.** (Was "pp. 7-8")
- **Reference entry, line 129:** Shows *Philosophy of Science* 85(2): 171-190 with DOI. Page numbers in text now fall within the journal range.
- **Status: RESOLVED.**

### NEW-2 (MINOR): Popper author name standardized

- **Section 7 reference, line 132:** "Popper, Karl R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul." -- includes "Karl R." and "London."
- **Section 9 reference, line 65:** "Popper, Karl R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul." -- identical.
- **Status: RESOLVED.** Both entries now match exactly.

### NEW-3 (MINOR): Elga & Rayo DOI added in Section 7

- **Section 7 reference, line 126:** Now reads "DOI: [10.1111/nous.12381](https://doi.org/10.1111/nous.12381)" -- **VERIFIED CORRECT.**
- **Section 1 reference, line 82:** Also has DOI `10.1111/nous.12381`.
- **Status: RESOLVED.** Both sections now include the same DOI.

### NEW-4 (MINOR): Garrabrant DOI added in Section 1

- **Section 1 reference, line 83:** Now reads "DOI: [10.48550/arXiv.1609.03543](https://doi.org/10.48550/arXiv.1609.03543)" -- **VERIFIED CORRECT.**
- **Section 7 reference, line 128:** Also has DOI `10.48550/arXiv.1609.03543`.
- **Status: RESOLVED.** Both sections now include the DOI.

### NEW-6 (MINOR): Orphaned Earman 1992 removed from Section 6

- **Section 6 references (lines 79--87):** No Earman entry present. -- **VERIFIED CORRECT.** (Was present at former line 80.)
- **Section 6 body text:** No in-text citation of Earman in this section, so removal was correct.
- **Status: RESOLVED.**

### NEW-7 (MINOR): Explicit Kaye 2026a/b/c citations added in Section 9 body

- **Section 9, line 13:** Now contains "(Kaye 2026a)" after the catch-all discussion, "(Kaye 2026b)" after the evidence individuation discussion, and "(Kaye 2026c)" after the winner reversal discussion -- all in the same paragraph.
- **Status: RESOLVED.** All three companion papers are now explicitly cited in the body text, matching their reference list entries on lines 62--64.

### NEW-8 (MINOR): Thorstad 2025 formatting standardized

- **Section 1 reference, line 91:** `*Mind* 134(534): 422--457. DOI: [10.1093/mind/fzae012](https://doi.org/10.1093/mind/fzae012)` -- em-dashes, linked DOI, full first name "David."
- **Section 3 reference, line 102:** `*Mind* 134(534): 422--457. DOI: [10.1093/mind/fzae012](https://doi.org/10.1093/mind/fzae012)` -- **NOW MATCHES Section 1 exactly.**
- **Section 4 reference, line 228:** `*Mind* 134(534): 422--457. DOI: [10.1093/mind/fzae012](https://doi.org/10.1093/mind/fzae012)` -- **NOW MATCHES Section 1 exactly.**
- **Status: RESOLVED.** All three entries are now formatted identically: em-dashes, linked DOI, full first name.

---

## 2. New Reference: Spielman & Teng 2004

**Location:** Section 3 (`03-intractability.md`), in-text on line 87, reference entry on line 104.

**In-text citation:** "smoothed analysis has shown that some NP-hard problems become tractable under mild perturbation of the input (Spielman and Teng 2004)" -- appropriate article-level citation; no specific pages needed for the general claim about smoothed analysis.

**Reference entry:**
```
Spielman, D. A., & Teng, S.-H. (2004). "Smoothed Analysis of Algorithms: Why the Simplex
Algorithm Usually Takes Polynomial Time." *Journal of the ACM*, 51(3), 385-463.
https://doi.org/10.1145/990308.990310
```

**Completeness check:**

| Field | Value | Correct? |
|-------|-------|----------|
| Authors | D. A. Spielman, S.-H. Teng | Yes -- Daniel A. Spielman and Shang-Hua Teng |
| Year | 2004 | Yes |
| Title | "Smoothed Analysis of Algorithms: Why the Simplex Algorithm Usually Takes Polynomial Time" | Yes -- exact title |
| Journal | *Journal of the ACM* | Yes |
| Volume/Issue | 51(3) | Yes |
| Pages | 385-463 | Yes |
| DOI/URL | https://doi.org/10.1145/990308.990310 | Yes -- this is the correct DOI for the JACM article |

**Verdict: COMPLETE AND CORRECT.** The reference is well-formed and the DOI is the right one for this article. The only cosmetic note is that author first names are abbreviated (consistent with Section 3's other entries which also use abbreviated names).

---

## 3. Cross-Section Consistency Audit

### 3.1 Kaye 2026a/b/c

| Field | Sec 01 | Sec 06 | Sec 08 | Sec 09 |
|-------|--------|--------|--------|--------|
| 2026a title | "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology" | N/A | Same | Same |
| 2026b title | "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology" | Same | Same | Same |
| 2026c title | "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions" | N/A | Same | Same |
| Author | Kaye, Max | Kaye, Max | Kaye, Max | Kaye, Max |
| In-text labels | correct (a=catch-all, b=evidence, c=winner) | correct (b=evidence) | correct (a,b,c) | correct (a,b,c) |

**Verdict: FULLY CONSISTENT.** No label mismatches remain.

### 3.2 Elga & Rayo 2022

| Field | Section 1 | Section 7 |
|-------|-----------|-----------|
| Author name | Agustin (with accent) | Agustin (with accent) |
| Pages | 716--741 | 716-741 |
| DOI | 10.1111/nous.12381 | 10.1111/nous.12381 |

**Verdict: CONSISTENT.** Minor dash style difference (em-dash in Sec 1 vs hyphen in Sec 7) is cosmetic and will be normalized by the typst converter.

### 3.3 Garrabrant et al. 2016

| Field | Section 1 | Section 7 |
|-------|-----------|-----------|
| DOI | 10.48550/arXiv.1609.03543 | 10.48550/arXiv.1609.03543 |
| DOI format | Linked `[10.48550/...]` | Bare `https://doi.org/...` |

**Verdict: CONSISTENT.** Content identical; formatting difference (linked vs bare URL) is cosmetic.

### 3.4 Thorstad 2025

| Field | Section 1 | Section 3 | Section 4 |
|-------|-----------|-----------|-----------|
| Author | David | David | David |
| Pages | 422--457 | 422--457 | 422--457 |
| DOI | Linked | Linked | Linked |

**Verdict: FULLY CONSISTENT.** All three entries now match exactly.

### 3.5 Popper 1963

| Field | Section 7 | Section 9 |
|-------|-----------|-----------|
| Author | Karl R. | Karl R. |
| City | London | London |
| Publisher | Routledge and Kegan Paul | Routledge and Kegan Paul |

**Verdict: FULLY CONSISTENT.** Both entries are now identical.

### 3.6 Earman 1992

| Field | Section 1 | Section 5 | Section 9 |
|-------|-----------|-----------|-----------|
| Author | Earman, John | Earman, J. | Earman, John |
| City | Cambridge, MA | (none) | Cambridge, MA |
| Publisher | MIT Press | MIT Press | MIT Press |

**Residual note:** Section 5 uses abbreviated first name "J." and omits city, while Sections 1 and 9 use "John" and include "Cambridge, MA." This is a minor formatting inconsistency (see P3-1 below).

### 3.7 Cooper 1990

| Field | Section 1 | Section 3 | Section 4 | Section 5 |
|-------|-----------|-----------|-----------|-----------|
| Author | Gregory F. | G. F. | G. F. | G. F. |
| Pages | 393--405 | 393-405 | 393-405 | 393-405 |
| DOI | Linked | Bare URL | Bare URL | Bare URL with "DOI:" prefix |

All entries are substantively correct. The variation in first-name style and DOI formatting reflects the existing pattern where Section 1 uses full names and linked DOIs, while Sections 3--5 use abbreviated names and bare URLs.

### 3.8 Roth 1996

Appears in Sections 1, 3, 4, 5. All entries contain the same substantive information (title, journal, volume, pages, DOI). Formatting varies consistently with the section-level style pattern noted above.

### 3.9 Section 3 Reference List Ordering

- **Line 101:** Roth, D. (1993)
- **Line 102:** Thorstad, David (2025)
- **Line 103:** Roth, D. (1996)
- **Line 104:** Spielman, D. A., & Teng, S.-H. (2004)

The two Roth entries are not adjacent; they are separated by Thorstad. This is mildly unusual but not incorrect -- it appears the new references (Spielman & Teng and the Roth 1993 conference paper) were appended at the end. This will be automatically sorted by the typst converter's bibliography system. See P3-2 below.

---

## 4. CITATION_NEEDED and UNVERIFIABLE Markers

**Grep result:** Zero `CITATION_NEEDED` or `UNVERIFIABLE` markers remain in any section (00--09).

**Verdict: PASS.**

---

## 5. DOI/URL Coverage Update

| Section | Entries with DOI/URL | Entries without | Notes |
|---------|---------------------|-----------------|-------|
| 00 | 0 of 0 | 0 | Abstract, no references |
| 01 | 9 of 13 | 4 (Earman, Hintikka, Jaynes, Kaye x3) | Books and manuscripts -- acceptable |
| 02 | 6 of 6 | 0 | Full coverage |
| 03 | 8 of 8 | 0 | Full coverage (includes new Spielman & Teng) |
| 04 | 8 of 8 | 0 | Full coverage |
| 05 | 7 of 8 | 1 (Sipser -- textbook) | Acceptable for textbook |
| 06 | 7 of 8 | 1 (Kaye manuscript) | Acceptable |
| 07 | 9 of 10 | 1 (Temple has URL) | Full coverage -- Popper 1963 is classic book |
| 08 | 0 of 3 | 3 (all Kaye manuscripts) | Acceptable |
| 09 | 3 of 7 | 4 (Earman, Jaynes, Kaye x3, Popper) | Books and manuscripts -- acceptable |

**Verdict:** DOI/URL coverage is strong. All journal articles have DOIs. Books, textbooks, and manuscripts without DOIs is standard practice.

---

## 6. New Issues Found in Pass 3

### P3-1. Earman 1992 formatting inconsistency: Section 5 vs Sections 1 and 9

- **Section 1, line 81:** "Earman, John (1992). *Bayes or Bust?...*. Cambridge, MA: MIT Press."
- **Section 5, line 113:** "Earman, J. (1992). *Bayes or Bust?...*. MIT Press."
- **Section 9, line 59:** "Earman, John (1992). *Bayes or Bust?...*. Cambridge, MA: MIT Press."
- **Issue:** Section 5 uses abbreviated first name and omits publisher location. Sections 1 and 9 use full name with location.
- **Severity:** COSMETIC. This is a pre-existing inconsistency not introduced by the Pass 2 fixes. It does not affect verifiability or correctness. The typst converter bibliography system will normalize this.

### P3-2. Section 3 reference list is not alphabetically sorted

- **Line 101:** Roth (1993), **line 102:** Thorstad (2025), **line 103:** Roth (1996), **line 104:** Spielman & Teng (2004)
- **Issue:** The Roth entries are not adjacent, and the new Spielman & Teng entry was appended at the end rather than inserted alphabetically.
- **Severity:** COSMETIC. The typst converter will sort references. No reader-facing impact in the final PDF.

### P3-3. Minor dash/formatting inconsistencies in page ranges across sections

Several references use em-dashes (`--`) in Section 1 but hyphens (`-`) in later sections for page ranges. Examples:
- Elga & Rayo: "716--741" (Sec 1) vs "716-741" (Sec 7)
- Cooper: "393--405" (Sec 1) vs "393-405" (Sec 3)

**Severity:** COSMETIC. The typst converter handles both. No substantive difference.

---

## 7. Orphaned and Missing Reference Check

For each changed section, every in-text citation was checked against that section's reference list.

| Section | In-text cites | Reference entries | Missing refs | Orphaned refs |
|---------|---------------|-------------------|--------------|---------------|
| 01 | ~12 distinct | 13 entries | None | None |
| 03 | 8 distinct (includes Spielman & Teng, Roth 1993) | 8 entries | None | None |
| 04 | ~8 distinct | 8 entries | None | None |
| 05 | 7 distinct | 8 entries | None | None |
| 06 | 7 distinct | 8 entries | None | None |
| 07 | ~10 distinct | 10 entries | None | None |
| 09 | 7 distinct (Earman, Gelman & Shalizi, Jaynes, Kaye x3, Popper) | 7 entries | None | None |

**Verdict: PASS.** No orphaned or missing references in any changed section.

---

## 8. Final Issue Summary

| ID | Section | Issue | Severity |
|----|---------|-------|----------|
| P3-1 | 05 vs 01, 09 | Earman 1992 abbreviated first name and missing city in Section 5 | COSMETIC |
| P3-2 | 03 | Reference list not alphabetically sorted (Roth entries separated) | COSMETIC |
| P3-3 | Multiple | Em-dash vs hyphen in page ranges across sections | COSMETIC |

**No CRITICAL issues. No MODERATE issues. No MINOR issues. Three COSMETIC issues only.**

---

## 9. Overall Verdict

**The manuscript's citation quality is now excellent.** All 8 issues from Pass 2 have been correctly resolved. The new Spielman & Teng 2004 reference is complete with correct title, journal, volume, pages, and DOI. Cross-section consistency is strong: Kaye 2026a/b/c labels are correct everywhere, Thorstad 2025 entries are now identical across all three sections, Popper 1963 entries match between Sections 7 and 9, Elga & Rayo 2022 has DOIs in both sections, and Garrabrant 2016 has DOIs in both sections.

The three remaining issues are purely cosmetic (first-name abbreviation style, reference ordering, dash style) and will be normalized by the typst converter and bibliography system. None affect verifiability, correctness, or reader experience in the final PDF.

**Recommendation:** No further citation fixes needed before submission. The three COSMETIC items can be addressed during final typst build if desired, but they do not require manual intervention.

**Pass 3 status: CLEAN.**
