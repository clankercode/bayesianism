# Citation Audit Pass 2: "Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology"

**Reviewer:** Claude (automated citation checker, Phase 9 Round 2)
**Date:** 2026-04-03
**Scope:** All sections 00-abstract.md through 09-conclusion.md

---

## Summary

Round 1 identified 3 CRITICAL and 7 MODERATE issues. All 3 CRITICAL issues have been resolved. Most MODERATE issues have been resolved. Several new MINOR issues were identified in this pass. The manuscript is in good citation health overall.

### Round 1 CRITICAL Issues -- Status

| ID | Issue | Status |
|----|-------|--------|
| CN-7 | Temple / Critical Fallibilism -- no citation | **RESOLVED.** Temple (2024) now cited in Section 7, line 113, with full reference entry including criticalfallibilism.com URL (line 127). |
| CN-1 / INC-8 | Hintikka 1962 cited in text but missing from references | **RESOLVED.** Full reference entry now in Section 1 references (line 82): Hintikka, Jaakko (1962). *Knowledge and Belief*. Cornell UP. |
| INC-3 | Kaye 2026a title inconsistency across sections | **RESOLVED.** All sections now consistently use "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology." |

### Round 1 MODERATE Issues -- Status

| ID | Issue | Status |
|----|-------|--------|
| CN-2 / INC-1 | Elga & Rayo page range 716-731 (wrong) in Section 1 | **RESOLVED.** Section 1 now shows 716--741. |
| CN-4 | Fitelson 2001 page numbers for specific claim | **RESOLVED.** In-text citation (Section 6, line 43) now reads "Fitelson 2001, pp. S125, S130." |
| CN-5 | Bjerring & Tang 2023 pages for LoOm result | **RESOLVED.** In-text citation (Section 7, line 31) now reads "pp. 2136-2138; applied to Elga and Rayo on pp. 2143-2148." |
| INC-4 / INC-5 | Kaye author name "Xertrov" and label mismatch in Section 6 | **PARTIALLY RESOLVED.** Author name is now "Kaye, Max" and reference is labeled 2026b. However, the in-text citations in the body of Section 6 still say "Kaye 2026a" (see NEW-1 below). |

### Round 1 MINOR Issues -- Status

| ID | Issue | Status |
|----|-------|--------|
| CN-3 | Kwisthout et al. 2011 verification marker | **RESOLVED.** Marker removed; details confirmed correct. |
| CN-6 | Garber 1983 page verification | **RESOLVED.** Marker removed; in-text now cites "pp. 100-101" and "pp. 109-115." |
| INC-2 | Elga & Rayo accent inconsistency | **RESOLVED.** Both Section 1 and Section 7 now use "Agustin" with accent. |
| INC-9 | Shimony 1970 orphaned reference | **RESOLVED.** Removed from Section 5 references. |
| INC-11 | MIRI 2016 cite key style | **RESOLVED.** Consistent use of "MIRI 2016" in text with "Machine Intelligence Research Institute (2016)" in references -- acceptable convention. |
| AC-2 | "formal-claims review" internal reference in Section 6 | **RESOLVED.** No longer present in text. |
| BP-2 | Jaynes 2003 lacking page number in Section 9 | **RESOLVED.** Section 9, line 37 now reads "Jaynes 2003, p. ix." |

---

## 1. CITATION_NEEDED Markers

**Grep result:** Zero `CITATION_NEEDED` or `UNVERIFIABLE` markers remain in any paper section (00-09). All seven original markers have been removed.

**Verdict: PASS**

---

## 2. New or Remaining Issues

### NEW-1. Section 6 in-text citations say "Kaye 2026a" but should say "Kaye 2026b"

- **File:** `06-evidence-individuation.md`, lines 5 and 39
- **Issue:** The body text cites the evidence individuation paper as "Kaye 2026a" in two places, but the reference list in Section 6 (line 82) correctly labels it as "Kaye 2026b." All other sections consistently use 2026a = catch-all, 2026b = evidence individuation, 2026c = winner reversal.
  - Line 5: "(Kaye 2026a, Sections 1 and 3)" -- should be "(Kaye 2026b, Sections 1 and 3)"
  - Line 39: "(Kaye 2026a, Section 3.2)" -- should be "(Kaye 2026b, Section 3.2)"
- **Severity:** **MODERATE** -- These citations point the reader to the wrong companion paper.

### NEW-2. Popper 1963 author name inconsistency

- **Section 7 references (line 126):** "Popper, Karl (1963)"
- **Section 9 references (line 65):** "Popper, Karl R. (1963)"
- **Issue:** The middle initial "R." appears in Section 9 but not Section 7. Both entries also differ on publisher location: Section 7 has no city, Section 9 has "London."
- **Severity:** **MINOR** -- Cosmetic inconsistency. The standard convention is "Karl R. Popper" or "Karl Popper" consistently.

### NEW-3. Elga & Rayo 2022 -- Section 7 reference lacks DOI

- **Section 1 reference (line 80):** Includes DOI: `10.1111/nous.12381`
- **Section 7 reference (line 120):** Uses Princeton preprint URL instead of DOI
- **Issue:** Inconsistent linking across sections. The published DOI should be included in Section 7 as well.
- **Severity:** **MINOR** -- The preprint URL is functional but DOIs are preferred per project guidelines.

### NEW-4. Garrabrant et al. 2016 -- Section 1 reference lacks DOI

- **Section 1 reference (line 81):** "arXiv preprint arXiv:1609.03543" -- no DOI
- **Section 7 reference (line 122):** "arXiv:1609.03543. DOI: https://doi.org/10.48550/arXiv.1609.03543" -- DOI present
- **Issue:** Inconsistent across sections. DOI should be present in both.
- **Severity:** **MINOR**

### NEW-5. Icard 2018 in-text page numbers appear to be preprint pages

- **File:** `07-bayesian-defenses.md`, lines 59 and 65
- **Issue:** In-text citations give "Icard 2018, pp. 1-2" and "Icard 2018, pp. 7-8." The reference entry lists the published article as *Philosophy of Science* 85(2): 171-190. The in-text page numbers (1-2 and 7-8) appear to be from the Stanford preprint PDF rather than the published journal pagination.
- **Severity:** **MODERATE** -- Page numbers should correspond to the published version, not a preprint. Published pages would be approximately pp. 171-172 and pp. 177-178 respectively.

### NEW-6. Section 6 -- Earman 1992 orphaned reference

- **File:** `06-evidence-individuation.md`, line 80
- **Issue:** "Earman, John (1992). *Bayes or Bust?*... pp. 132-133" appears in the Section 6 references but is never cited in the body text of Section 6.
- **Severity:** **MINOR** -- Either cite it in the text or remove the entry.

### NEW-7. Section 9 -- Kaye 2026a/b/c in references but not explicitly cited in body text

- **File:** `09-conclusion.md`, lines 62-64
- **Issue:** The three Kaye companion papers appear in the Section 9 references but are discussed only by topic name (catch-all collapse, evidence individuation, winner reversal) without parenthetical citations in the body text.
- **Severity:** **MINOR** -- The conclusion summarizes the paper's own arguments, so it is reasonable that these are listed as background references. However, at least one explicit citation in the concluding summary would strengthen the connection.

### NEW-8. Thorstad 2025 formatting inconsistency across sections

- **Section 1 (line 89):** `*Mind* 134(534): 422--457. DOI: [10.1093/mind/fzae012](https://doi.org/10.1093/mind/fzae012)` -- markdown link format with em-dashes
- **Section 3 (line 100):** `*Mind*, 134(534): 422-457. DOI: https://doi.org/10.1093/mind/fzae012` -- bare URL with hyphens
- **Section 4 (line 228):** `*Mind*, 134(534): 422-457. https://doi.org/10.1093/mind/fzae012` -- bare URL, no "DOI:" prefix
- **Issue:** Three different formatting styles for the same reference across sections. All contain the correct information, but the presentation varies.
- **Severity:** **MINOR** -- Cosmetic only. The converter should handle all three, but consistency is preferred.

---

## 3. Thorstad (2025) Consistency Check

Thorstad (2025) is cited in Sections 1, 3, and 4. Checking completeness and consistency:

| Field | Section 1 | Section 3 | Section 4 |
|-------|-----------|-----------|-----------|
| Author | David | D. | D. |
| Year | 2025 | 2025 | 2025 |
| Title | "The Complexity-Coherence Trade-Off in Cognition" | Same | Same |
| Journal | *Mind* | *Mind* | *Mind* |
| Volume/Issue | 134(534) | 134(534) | 134(534) |
| Pages | 422--457 | 422-457 | 422-457 |
| DOI | 10.1093/mind/fzae012 | 10.1093/mind/fzae012 | 10.1093/mind/fzae012 |

**In-text citations:**
- Section 1, line 53: "Thorstad (2025) has recently documented..." -- no specific pages (article-level cite). Acceptable.
- Section 3, line 83: "Thorstad 2025, pp. 422-457" -- full page range. Acceptable.
- Section 4, line 189: "Thorstad (2025)" -- no specific pages. Acceptable for the comparative claim being made.

**Verdict:** Content is correct and consistent. Minor formatting differences (em-dashes vs hyphens, bare URL vs linked, first name style) across sections. No substantive errors.

---

## 4. Kaye 2026a/b/c Consistency Check

| Label | Title (Sections 1, 8, 9) | Title (Section 6) |
|-------|---------------------------|-------------------|
| 2026a | "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology" | N/A (not in Sec 6 refs) |
| 2026b | "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology" | Same |
| 2026c | "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions" | N/A (not in Sec 6 refs) |

- Author name: "Kaye, Max" in all entries. Consistent.
- Titles: Consistent across all sections that include them.
- **Problem:** Section 6 body text cites "Kaye 2026a" when referring to the evidence individuation paper (see NEW-1).

**Verdict:** Titles and author names consistent. Label error in Section 6 body text.

---

## 5. Cross-Reference Completeness Summary

For each section, every in-text citation was checked against its section's reference list.

| Section | In-text cites | Reference entries | Missing refs | Orphaned refs |
|---------|---------------|-------------------|--------------|---------------|
| 00 (Abstract) | 0 | 0 | None | None |
| 01 (Introduction) | ~12 distinct | 13 entries | None | None |
| 02 (Logical Omniscience) | 5 distinct | 6 entries | None | None |
| 03 (Intractability) | 7 distinct | 7 entries | None | None |
| 04 (No-Escape) | ~8 distinct | 8 entries | None | None |
| 05 (Catch-All) | 6 distinct | 8 entries | None | None |
| 06 (Evidence) | 7 distinct | 9 entries | None | 1 (Earman 1992) |
| 07 (Defenses) | ~9 distinct | 10 entries | None | None |
| 08 (Cascading) | 3 distinct | 3 entries | None | None |
| 09 (Conclusion) | 4 distinct | 6 entries | None | 3 (Kaye 2026a/b/c -- see NEW-7) |

---

## 6. DOI/URL Coverage

| Section | Entries with DOI/URL | Entries without | Notes |
|---------|---------------------|-----------------|-------|
| 01 | 8 of 13 | 5 (Earman, Hintikka, Jaynes, Kaye x3) | Books and manuscripts lack DOIs -- acceptable |
| 02 | 6 of 6 | 0 | Full coverage |
| 03 | 7 of 7 | 0 | Full coverage (includes Roth 1993 IJCAI URL) |
| 04 | 8 of 8 | 0 | Full coverage |
| 05 | 8 of 8 | 0 | Full coverage |
| 06 | 7 of 9 | 2 (Earman, Kaye) | Books and manuscripts -- acceptable |
| 07 | 8 of 10 | 2 (Popper, Temple has URL) | Popper 1963 lacks DOI/URL -- acceptable for classic book |
| 08 | 0 of 3 | 3 (all Kaye manuscripts) | Acceptable |
| 09 | 3 of 6 | 3 (Earman, Jaynes, Kaye x3) | Books and manuscripts -- acceptable |

**Verdict:** DOI/URL coverage is strong. All journal articles have DOIs. Books and manuscripts without DOIs is standard.

---

## 7. Final Issue Summary

| ID | Section | Issue | Severity |
|----|---------|-------|----------|
| NEW-1 | 06, lines 5, 39 | "Kaye 2026a" in body text should be "Kaye 2026b" (evidence individuation, not catch-all) | **MODERATE** |
| NEW-5 | 07, lines 59, 65 | Icard 2018 in-text page numbers appear to be preprint pages, not published pages | **MODERATE** |
| NEW-2 | 07 vs 09 | Popper author name "Karl" vs "Karl R." and publisher city inconsistency | MINOR |
| NEW-3 | 07 | Elga & Rayo reference uses preprint URL instead of DOI (Section 1 has DOI) | MINOR |
| NEW-4 | 01 vs 07 | Garrabrant 2016 DOI present in Section 7 but absent in Section 1 | MINOR |
| NEW-6 | 06 | Earman 1992 orphaned reference | MINOR |
| NEW-7 | 09 | Kaye 2026a/b/c in references but not explicitly cited in body | MINOR |
| NEW-8 | 01/03/04 | Thorstad 2025 reference formatting varies across sections | MINOR |

---

## 8. Recommendations

### Should fix (MODERATE)

1. **NEW-1:** Change "Kaye 2026a" to "Kaye 2026b" on lines 5 and 39 of `06-evidence-individuation.md`.
2. **NEW-5:** Update Icard 2018 in-text page numbers in `07-bayesian-defenses.md` to published pagination (171-190 range) instead of preprint pagination, or note that page numbers refer to the preprint PDF.

### Should fix at polish (MINOR)

3. **NEW-2:** Standardize Popper entry across Sections 7 and 9 (either "Karl" or "Karl R." consistently; include city in both or neither).
4. **NEW-3:** Add DOI to the Elga & Rayo entry in Section 7 (currently only has preprint URL).
5. **NEW-4:** Add DOI to the Garrabrant et al. entry in Section 1 (currently missing).
6. **NEW-6:** Either cite Earman 1992 in Section 6 body text or remove from Section 6 references.
7. **NEW-7:** Consider adding explicit parenthetical citations to Kaye 2026a/b/c in Section 9 body text.
8. **NEW-8:** Standardize Thorstad 2025 reference formatting across Sections 1, 3, and 4.

---

## 9. Overall Verdict

**The manuscript's citation quality is strong.** All 3 CRITICAL issues from Round 1 are fully resolved. All 7 CITATION_NEEDED markers have been removed. The Thorstad (2025) citations in Sections 1, 3, and 4 are complete and substantively consistent. Kaye 2026a/b/c titles and author names are consistent across sections (with one label error in Section 6 body text). No fabricated citations were detected.

Two MODERATE issues remain: the Kaye 2026a/b mislabel in Section 6 body text and the Icard preprint page numbers. Six MINOR formatting inconsistencies should be fixed at final polish. None of these affect the intellectual content or argument of the paper.

**Recommendation:** Fix the two MODERATE issues before submission. The MINOR issues can be addressed in final formatting.
