# Citation Audit: "Computational Incoherence: Why No Tractable Agent Can Be Bayesian"

**Reviewer:** Claude (automated citation checker)
**Date:** 2026-04-03
**Scope:** All sections 00-abstract.md through 09-conclusion.md

---

## 1. Explicit CITATION_NEEDED Markers

Seven `<!-- CITATION_NEEDED -->` markers remain in the manuscript. Each is listed below with its location and severity.

### CN-1. Hintikka 1962 — first statement of the logical omniscience problem
- **File:** `01-introduction.md`, line 51 (Section 1.4)
- **Marker text:** `<!-- CITATION_NEEDED: Hintikka 1962, Knowledge and Belief — verify exact year and whether this is the first statement of the logical omniscience problem -->`
- **Issue:** The in-text reference says "at least since Hintikka (1962)." The book is *Knowledge and Belief: An Introduction to the Logic of the Two Notions* (Cornell University Press, 1962). The year and title are correct. The logical omniscience problem is an acknowledged consequence of the possible-worlds semantics Hintikka introduced there, though the label "logical omniscience" came later. This citation is plausible and the year is right; it just needs to be confirmed and the marker removed. Hintikka 1962 does not appear in the Section 1 references list.
- **Severity:** **MODERATE** — The claim is historically standard, but the citation is missing from the references, and the marker remains.

### CN-2. Elga and Rayo 2022 — verify volume, issue, pages, and DOI
- **File:** `01-introduction.md`, line 78 (References)
- **Marker text:** `<!-- CITATION_NEEDED: verify volume, issue, pages, and DOI for Elga and Rayo 2022 -->`
- **Issue:** Section 1 lists pages 716--731. Section 7 lists pages 716-741. The actual *Nous* publication is Vol. 56, No. 3, pp. 716-741. So Section 1's page range (716--731) is **wrong**; Section 7's (716-741) is correct. The DOI `10.1111/nous.12381` appears plausible for this article. Also: Section 1 spells the name "Agustin" while Section 7 uses "Agustin" with an accent. The published version uses the accent (Agust&iacute;n).
- **Severity:** **MODERATE** — Incorrect page range in Section 1. Inconsistent author name spelling across sections.

### CN-3. Kwisthout et al. 2011 — verify volume, issue, and pages
- **File:** `01-introduction.md`, line 84 (References)
- **Marker text:** `<!-- CITATION_NEEDED: verify volume, issue, and pages for Kwisthout et al. 2011 -->`
- **Issue:** Listed as *Cognitive Science* 35(5): 779--784. This matches the details given in Sections 3 and 4, and is consistent with the DOI `10.1111/j.1551-6709.2011.01182.x`. These details appear correct; the marker can likely be removed after confirmation.
- **Severity:** **MINOR** — Details appear correct; just needs final verification and marker removal.

### CN-4. Fitelson 2001 — exact pages for confirmational independence / screening-off
- **File:** `06-evidence-individuation.md`, line 43 (Section 6.2)
- **Marker text:** `<!-- CITATION_NEEDED: exact page(s) in Fitelson 2001 where confirmational independence and screening-off are defined -->`
- **Issue:** The in-text citation is "Fitelson's formal treatment of independent evidence makes this explicit." The reference in Section 6's references gives Fitelson (2001), *Philosophy of Science* 68 (Proceedings): S123-S140, which is correct. But no specific page is cited in the text for the claim about confirmational independence and screening-off. The marker asks for exact pages.
- **Severity:** **MODERATE** — The bibliographic entry is complete, but the in-text citation lacks page specificity for the attributed claim.

### CN-5. Bjerring and Tang 2023 — exact pages for the LoOm result
- **File:** `07-bayesian-defenses.md`, line 31 (Section 7.2)
- **Marker text:** `<!-- CITATION_NEEDED: exact page(s) in Bjerring & Tang 2023 for the LoOm result and its application to Elga and Rayo -->`
- **Issue:** The bibliographic entry in Section 7's references is complete (*Philosophical Studies* 180(7): 2129-2151, DOI provided). But the in-text discussion does not cite specific pages for the "LoOm" (Logical Omniscience) result within that article.
- **Severity:** **MODERATE** — Full bibliographic entry exists; specific pages for the key claim are missing.

### CN-6. Garber 1983 — exact pages for the enriched/metalinguistic solution
- **File:** `07-bayesian-defenses.md`, line 47 (Section 7.3)
- **Marker text:** `<!-- CITATION_NEEDED: exact page(s) in Garber 1983 where the enriched/metalinguistic solution is developed -->`
- **Issue:** The in-text citation gives "Garber 1983, pp. 100-101" for the general approach, but the marker asks for more precise pages for the specific metalinguistic enrichment proposal. The full reference in Section 7's references gives pp. 99-132 for the chapter. The in-text citation of pp. 100-101 is actually already fairly specific; the marker may just need to be resolved by confirming those are the right pages.
- **Severity:** **MINOR** — Pages 100-101 are already cited; marker may reflect earlier uncertainty that has since been partially resolved.

### CN-7. Temple / Critical Fallibilism — primary source needed
- **File:** `07-bayesian-defenses.md`, line 109 (Section 7.6)
- **Marker text:** `<!-- CITATION_NEEDED: primary Temple source for Critical Fallibilism -->`
- **Issue:** The text says "what Elliot Temple develops under the label of Critical Fallibilism" but provides no citation to any specific Temple work. Per project instructions, CF sources should come from criticalfallibilism.com or curi.us. A specific URL or publication must be provided.
- **Severity:** **CRITICAL** — An attributed intellectual position with no citation at all. This must be resolved before publication.

---

## 2. Incomplete or Inconsistent Bibliographic Details

### INC-1. Elga and Rayo 2022 — page range inconsistency across sections
- **Section 1 references:** 716--731
- **Section 7 references:** 716-741
- **Correct:** 716-741 (the full article)
- **Severity:** **MODERATE** — The Section 1 entry is incorrect.

### INC-2. Elga and Rayo — author name spelling inconsistency
- **Section 1:** "Agustin Rayo" (no accent)
- **Section 7:** "Agust&iacute;n Rayo" (with accent)
- **Correct:** Agust&iacute;n (with accent)
- **Severity:** **MINOR** — Cosmetic inconsistency.

### INC-3. Kaye 2026a — title inconsistency across sections
- **Section 1 references:** "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology"
- **Section 8 references:** "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science"
- **Section 9 references:** matches Section 1
- **Severity:** **MODERATE** — The companion paper's title must be consistent. One of these is wrong.

### INC-4. Kaye 2026a — author name inconsistency
- **Section 6 references:** "Kaye, Xertrov (2026a)"
- **All other sections:** "Kaye, Max (2026a)" or "Kaye, Max. (2026a)"
- **Severity:** **MODERATE** — Author name should be consistent across the paper.

### INC-5. Kaye 2026a in Section 6 — label mismatch
- **Section 6, line 82:** Labels the evidence individuation paper as "Kaye, Xertrov (2026a)" but in all other sections the evidence individuation paper is labeled 2026b. Section 6 also uses an unusual format (includes local file path).
- **Severity:** **MODERATE** — The label "a" vs "b" assignment is inconsistent with the rest of the paper.

### INC-6. Earman 1992 — missing page numbers for some in-text citations
- **Section 1:** "Earman 1992, p. x" — fine.
- **Section 5:** "Earman 1992, p. 57" — fine.
- **Section 6 references:** "Earman 1992, pp. 132-133" — fine.
- **Section 9:** "Earman 1992, p. x; p. 2" — fine.
- **Section 5 references and Section 9 references:** No page numbers in the reference list entry itself (appropriate for a book entry).
- **Severity:** No issue; all in-text uses have page numbers.

### INC-7. Popper 1963 — page number needed for Section 7.6 citation
- **Section 7, line 109:** "Popper 1963, p. xii" — this cites the preface page.
- **Section 9, line 47:** "Popper 1963, p. 260" — fine.
- These are adequate for a book.
- **Severity:** No issue.

### INC-8. Hintikka 1962 — referenced in text but not in any References section
- **File:** `01-introduction.md`, line 51
- **Issue:** "Hintikka (1962)" is cited in the text of Section 1.4 but does not appear in the Section 1 references list. The Section 2 references include Hintikka 1975 (a different work). The 1962 book (*Knowledge and Belief*) needs its own reference entry.
- **Severity:** **CRITICAL** — Citation appears in text with no corresponding reference entry anywhere in the paper.

### INC-9. Shimony 1970 — in references but not cited in text
- **File:** `05-uncomputable-catch-all.md`, line 117
- **Issue:** Shimony (1970), "Scientific Inference," appears in the Section 5 references but is never cited in the Section 5 text (or anywhere else in the paper).
- **Severity:** **MINOR** — Orphaned reference. Either cite it or remove it.

### INC-10. Roth 1993 — cited in Section 3 text but not in Section 1 references (where it's also cited)
- **Section 3 text (line 3):** cites "Roth 1993, pp. 616-617"
- **Section 3 references:** includes full Roth 1993 entry — good.
- **Section 1 text (line 59):** refers to "Roth (1996)" — no issue.
- **Section 4 text:** cites Roth 1996 only — no issue.
- **Severity:** No issue; Roth 1993 is only cited in Section 3 and is in Section 3's references.

### INC-11. MIRI 2016 — cited in text but not in main references with standard key
- **File:** `07-bayesian-defenses.md`, line 81
- **Issue:** The text cites "MIRI 2016" in line 81, and the reference at line 121 is listed under "Machine Intelligence Research Institute (2016)." This is fine but the cite key in text ("MIRI 2016") does not exactly match the reference list key format. Ensure consistent formatting.
- **Severity:** **MINOR** — Style inconsistency in cite key.

### INC-12. Gelman and Shalizi 2013 — page range check
- **Section 9 references:** pages 8--38. The text cites "pp. 8, 10."
- The actual published article is pp. 8-38 in *British Journal of Mathematical and Statistical Psychology* 66(1). This appears correct.
- **Severity:** No issue.

### INC-13. Sipser 2013 — no page number, only theorem number
- **Section 5, line 65:** "Sipser 2013, Thm. 5.22"
- For a textbook, theorem numbers are an acceptable locator, though a page would be better.
- **Severity:** **MINOR** — A page number would strengthen the citation but is not strictly required.

---

## 3. Attributed Claims Without Specific Source Information

### AC-1. "Bayesianism as 'the logic of inductive inference' or 'the best available comprehensive account of scientific reasoning'"
- **File:** `01-introduction.md`, line 11
- **Issue:** These quoted phrases are presented as what "philosophers speak of" but are not attributed to any specific source. They appear to be paraphrases of a widespread characterization rather than direct quotes. If they are direct quotes, a source is needed.
- **Severity:** **MINOR** — The phrases are immediately followed by specific Earman and Jaynes citations that support the general claim. The unattributed quotes function as characterizations of a common view rather than as specific attributions.

### AC-2. "the formal-claims review for this paper"
- **File:** `06-evidence-individuation.md`, line 25
- **Issue:** The text says "Cook 1971, pp. 151-158; see also the formal-claims review for this paper" — this references an internal review document rather than a published source. It should either be removed or replaced with a standard citation for the co-NP-completeness of tautology checking.
- **Severity:** **MINOR** — Internal process reference that should not appear in a published paper.

### AC-3. de Finetti 1937, p. 14 — paraphrased claim
- **File:** `02-logical-omniscience.md`, line 33
- **Issue:** "In the original 1937 paper he formulates coherence precisely in terms of the impossibility of a betting arrangement that guarantees loss to the assessor, and illustrates the point by showing that if one is willing to buy at one price and sell at another..." This is a paraphrase attributed to p. 14 of the original French paper. The page number is specific, which is good. However, the original is in French; the paraphrase should be verified against the source or a standard English translation.
- **Severity:** **MINOR** — Page 14 is specific but the paraphrase of a French-language source should be verified.

### AC-4. Hutter 2003, p. 298 — "not finitely computable"
- **File:** `05-uncomputable-catch-all.md`, line 81
- **Issue:** "Hutter states the result succinctly: Solomonoff's M is enumerable but 'not finitely computable' (Hutter 2003, p. 298)." This is presented as a direct quote. Page 298 is specific. The reference entry gives pp. 298-312 for the chapter. This should be verified as an exact quote.
- **Severity:** **MINOR** — Appears plausible but the exact wording should be verified.

---

## 4. Books Missing Page Numbers

### BP-1. Earman 1992 in Section 9 references
- **File:** `09-conclusion.md`, line 59
- **Issue:** The reference list entry for Earman 1992 has no page numbers, which is standard for a reference list entry. In-text citations in Section 9 do include page numbers (p. x, p. 2). No issue.

### BP-2. Jaynes 2003 — page number in text
- **Section 1:** "Jaynes 2003, p. ix" — adequate (preface page).
- **Section 9:** no explicit page citation in the text body, but the claim echoes the Section 1 citation.
- **Severity:** **MINOR** — The Section 9 in-text reference to Jaynes lacks a page number. It should include "p. ix" or the relevant page.

### BP-3. Sipser 2013 — see INC-13 above
- Theorem number given but no page number.
- **Severity:** **MINOR**

### BP-4. Christensen 2004 — page numbers
- All in-text citations include page numbers (pp. 15-17, p. 16, pp. 16-17). Good.
- **Severity:** No issue.

### BP-5. Popper 1963 — page numbers
- Section 7: p. xii. Section 9: p. 260. Both adequate.
- **Severity:** No issue.

### BP-6. Pearl 2009 — page number
- Section 6: p. 40. Adequate.
- **Severity:** No issue.

---

## 5. Potentially Fabricated or Implausible Citations

### FAB-1. All major complexity-theory citations (Cooper 1990, Roth 1996, Dagum & Luby 1993, Kwisthout et al. 2011)
- **Verdict:** These are well-known, heavily cited papers in computational complexity and AI. The journal names, years, and DOIs are consistent with the actual publications. **Not fabricated.**

### FAB-2. Georgakopoulos, Kavvadias, and Papadimitriou 1988
- **Verdict:** This is a real paper in *Journal of Complexity*. The PSAT NP-completeness result is correctly attributed. **Not fabricated.**

### FAB-3. Solomonoff 1964a, 1964b
- **Verdict:** These are the foundational papers on algorithmic probability in *Information and Control*. The DOIs and page ranges are plausible and consistent with the actual publications. **Not fabricated.**

### FAB-4. Rice 1953
- **Verdict:** H. G. Rice, *Transactions of the American Mathematical Society*, 74(2), 358-366. This is the correct source for Rice's theorem. **Not fabricated.**

### FAB-5. Hutter 2003
- **Verdict:** The reference to an ALT 2003 paper by Marcus Hutter on universal priors is plausible. The URL points to Hutter's personal site. **Plausible; should be verified.**

### FAB-6. Moretti and Akiba 2005
- **Verdict:** *Synthese* 145: 247-271 on probabilistic coherence and belief individuation. This appears to be a real publication. **Plausible; should be verified.**

### FAB-7. Wheeler and Scheines 2013
- **Verdict:** *Mind* 122(485): 135-170 on coherence and confirmation through causation. DOI is provided and plausible for *Mind*. **Plausible; should be verified.**

### FAB-8. Chickering 1996 and Chickering, Heckerman, and Meek 2004
- **Verdict:** Both are well-known results in Bayesian network structure learning. The JMLR paper is easily verifiable. **Not fabricated.**

### FAB-9. Icard 2018
- **Verdict:** *Philosophy of Science* 85(2): 171-190. The Stanford PDF link is consistent with Icard's known publications. **Plausible; should be verified.**

### FAB-10. Bjerring and Tang 2023
- **Verdict:** *Philosophical Studies* 180(7): 2129-2151. DOI provided. This is a recent paper that directly responds to Elga and Rayo. **Plausible; should be verified.**

### FAB-11. Elga and Rayo 2022
- **Verdict:** Published in *Nous*. The Princeton preprint link is consistent. Page range needs correction in Section 1 (see INC-1). **Not fabricated** but has a bibliographic error.

**No citations appear to be fabricated.** Several recent or less-canonical references (Hutter 2003, Moretti & Akiba 2005, Wheeler & Scheines 2013, Icard 2018, Bjerring & Tang 2023) should be verified against actual publications but all have plausible details.

---

## 6. Summary Table

| ID | Section | Issue | Severity |
|----|---------|-------|----------|
| CN-1 | 01, line 51 | Hintikka 1962 CITATION_NEEDED marker; also missing from references | CRITICAL |
| CN-2 | 01, line 78 | Elga & Rayo 2022 verification marker; page range wrong (716-731 should be 716-741) | MODERATE |
| CN-3 | 01, line 84 | Kwisthout et al. 2011 verification marker; details appear correct | MINOR |
| CN-4 | 06, line 43 | Fitelson 2001 page numbers needed for specific claim | MODERATE |
| CN-5 | 07, line 31 | Bjerring & Tang 2023 page numbers needed for LoOm result | MODERATE |
| CN-6 | 07, line 47 | Garber 1983 page verification for metalinguistic solution | MINOR |
| CN-7 | 07, line 109 | Temple / Critical Fallibilism — no citation at all | CRITICAL |
| INC-1 | 01 vs 07 | Elga & Rayo page range: 716-731 (wrong) vs 716-741 (correct) | MODERATE |
| INC-2 | 01 vs 07 | Elga & Rayo: "Agustin" vs "Agustin" (accent inconsistency) | MINOR |
| INC-3 | 01 vs 08 | Kaye 2026a title inconsistency across references sections | MODERATE |
| INC-4 | 06 vs rest | Kaye author name: "Xertrov" vs "Max" | MODERATE |
| INC-5 | 06 | Kaye 2026a label used for evidence individuation paper (should be 2026b); includes file path | MODERATE |
| INC-8 | 01 | Hintikka 1962 cited in text but missing from all references sections | CRITICAL |
| INC-9 | 05 | Shimony 1970 in references but never cited in text | MINOR |
| INC-11 | 07 | MIRI 2016 cite key style inconsistency | MINOR |
| INC-13 | 05 | Sipser 2013 — theorem number only, no page | MINOR |
| AC-1 | 01 | Unattributed quotes about Bayesianism as "logic of inductive inference" | MINOR |
| AC-2 | 06 | Internal "formal-claims review" reference in published text | MINOR |
| AC-3 | 02 | de Finetti 1937 paraphrase from French original — verify | MINOR |
| AC-4 | 05 | Hutter 2003 direct quote — verify exact wording | MINOR |
| BP-2 | 09 | Jaynes 2003 reference in Section 9 text lacks page number | MINOR |
| BP-3 | 05 | Sipser 2013 lacks page number | MINOR |

---

## 7. Recommendations by Priority

### CRITICAL (must fix before submission)
1. **CN-7 / Temple + Critical Fallibilism:** Add a primary source citation. Per project guidelines, use criticalfallibilism.com or curi.us with a specific URL.
2. **CN-1 / INC-8 / Hintikka 1962:** Add full reference entry: Hintikka, Jaakko (1962). *Knowledge and Belief: An Introduction to the Logic of the Two Notions*. Ithaca, NY: Cornell University Press. Remove the CITATION_NEEDED marker.

### MODERATE (should fix before submission)
3. **CN-2 / INC-1:** Fix Section 1 Elga & Rayo page range from 716--731 to 716--741. Standardize author name with accent. Remove marker.
4. **CN-4:** Add specific page references for the Fitelson 2001 screening-off / confirmational independence claims. The article is S123-S140; key definitions likely appear around S125-S130.
5. **CN-5:** Add specific page references for the Bjerring & Tang 2023 LoOm result within pp. 2129-2151.
6. **INC-3:** Make Kaye 2026a title consistent across Sections 1, 8, and 9.
7. **INC-4 / INC-5:** Fix Section 6 references to use "Kaye, Max" (not "Xertrov"), label the evidence individuation paper as 2026b (not 2026a), and remove the local file path.

### MINOR (fix at final polish)
8. **CN-3:** Verify and remove the Kwisthout et al. marker (details appear correct).
9. **CN-6:** Verify Garber 1983 pp. 100-101 and remove marker.
10. **INC-2:** Standardize accent on "Agustin" across all sections.
11. **INC-9:** Either cite Shimony 1970 in Section 5 text or remove from references.
12. **INC-11:** Standardize MIRI cite key.
13. **AC-2:** Remove "formal-claims review for this paper" from Section 6 text.
14. **BP-2:** Add page number for Jaynes 2003 in Section 9.
15. **AC-3, AC-4:** Verify paraphrases/quotes from de Finetti and Hutter.
16. **INC-13 / BP-3:** Add page number for Sipser 2013 alongside theorem number.
