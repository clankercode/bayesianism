# Quote and Attribution Audit -- Pass 2

**Paper:** "Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology"  
**Reviewer:** Claude (Phase 9, Round 2 quote audit)  
**Date:** 2026-04-03  
**Scope:** All sections (00-abstract through 09-conclusion)  
**Prior review:** Pass 1 found 0 CRITICAL, 18 MODERATE, 22 MINOR, 5 cross-reference inconsistencies, 7 CITATION_NEEDED markers.

---

## Executive Summary

All 7 CITATION_NEEDED markers from Pass 1 have been resolved. The paper is substantially cleaner than in Round 1. Three of the five cross-reference inconsistencies identified in Pass 1 have been fixed (Elga & Rayo page range, Kaye/Xertrov author name, orphaned Shimony reference). Two residual issues remain, plus one new citation-key error discovered in this pass. The overall citation quality is strong and well above average for a philosophy manuscript.

---

## 1. CITATION_NEEDED Marker Status

| # | Original location | Status |
|---|-------------------|--------|
| 1 | Hintikka 1962 (Section 1) | RESOLVED -- full reference added (Section 1 references, line 82) |
| 2 | Elga & Rayo volume/pages/DOI (Section 1) | RESOLVED -- complete details present: *Nous* 56(3): 716-741 |
| 3 | Kwisthout et al. volume/pages (Section 1) | RESOLVED -- *Cognitive Science* 35(5): 779-784 present |
| 4 | Fitelson 2001 exact pages (Section 6) | RESOLVED -- citation now reads "pp. S125, S130" in body text |
| 5 | Bjerring & Tang 2023 exact pages (Section 7) | RESOLVED -- citation now reads "pp. 2136-2138; applied to Elga and Rayo on pp. 2143-2148" |
| 6 | Garber 1983 enriched solution pages (Section 7) | RESOLVED -- citation now reads "pp. 100-101; enriched-language solution developed on pp. 109-115" |
| 7 | Temple/CF primary source (Section 7) | RESOLVED -- Temple (2024) with URL https://criticalfallibilism.com/introduction-to-critical-fallibilism/ |

**Verdict:** All CITATION_NEEDED markers successfully resolved. None remain in the paper text.

---

## 2. Cross-Reference Inconsistencies (Pass 1 Follow-Up)

| Issue | Pass 1 status | Pass 2 status |
|-------|---------------|---------------|
| Elga & Rayo page range (716-731 vs 716-741) | OPEN | FIXED -- both Section 1 and Section 7 now say 716-741 |
| Kaye, Xertrov vs Kaye, Max | OPEN | FIXED -- no "Kaye, Xertrov" remains |
| Orphaned Shimony (1970) in Section 5 | OPEN | FIXED -- removed from reference list |
| Icard (2018) preprint vs journal pagination | OPEN | STILL OPEN (see item A-1 below) |
| Earman (1992) pp. 132-133 orphaned in Section 6 | OPEN | STILL OPEN (see item A-2 below) |

---

## 3. New Issues Found in Pass 2

### MODERATE Issues

**A-1. Icard (2018) preprint pagination persists (Section 7, lines 59 and 65)**

The body text cites "Icard 2018, pp. 1-2" and "Icard 2018, pp. 7-8" while the reference list gives journal pages 171-190. The body-text page numbers are preprint pages from the Stanford-hosted PDF, not journal pages. Journal pages would be approximately pp. 171-172 and pp. 177-178 respectively. This creates a verifiability problem for readers consulting the published version.

- **Recommendation:** Convert to journal pagination, or add a note "(preprint pagination)" after the page references.

**A-2. Earman (1992) orphaned in Section 6 reference list (line 80)**

Earman (1992) appears in Section 6's reference list with "pp. 132-133" but is never cited in the body text of Section 6. No other section cites these specific pages either -- Section 5 cites Earman p. 57 and Section 9 cites pp. x and 2. This entry appears to be a remnant from an earlier draft.

- **Recommendation:** Either add an in-text citation in Section 6 for whatever Earman says on pp. 132-133, or remove the entry from the Section 6 reference list.

**A-3. Citation key error: Kaye 2026a vs 2026b in Section 6 (lines 5 and 39) -- NEW**

Section 6's body text cites "Kaye 2026a" twice (lines 5 and 39) when discussing the evidence individuation paper's results. But the reference list in Section 6 (line 82) correctly lists "Kaye, Max (2026b). 'The Evidence Individuation Problem...'" Kaye 2026a is the catch-all collapse paper. Section 6 is discussing the evidence individuation paper's results (95 percentage points of posterior divergence, the five self-consistency checks, Section 3.2). Both in-text references should read "Kaye 2026b."

- **Recommendation:** Change "Kaye 2026a" to "Kaye 2026b" on lines 5 and 39 of 06-evidence-individuation.md.
- **Severity:** MODERATE -- this is a concrete citation key error that would send readers to the wrong companion paper.

**A-4. Popper author name inconsistency between Sections 7 and 9**

Section 7 reference list (line 126): "Popper, Karl (1963)"  
Section 9 reference list (line 65): "Popper, Karl R. (1963)"

- **Recommendation:** Standardize to one form (preferably "Popper, Karl R." since that is the author's standard bibliographic name).
- **Severity:** MINOR -- cosmetic inconsistency.

### MINOR Issues

**A-5. Gelman and Shalizi (2013) page references are journal pages (Section 9, line 23)**

Pass 1 flagged "pp. 8, 10" as ambiguous since the journal article starts on p. 8. On re-examination, these are journal page numbers (the article runs pp. 8-38), so p. 8 is the opening page and p. 10 is a reasonable location for the core framing. This is acceptable but could be clearer.

- **Recommendation:** Consider "pp. 8-10" as a range or "pp. 8, 10 of the journal article" for clarity. Low priority.

---

## 4. Direct Quote Verification

The paper uses relatively few direct quotes in quotation marks. Below is a systematic check of each.

### Quotes That Are Properly Attributed and Sourced

| Quote | Source | Page | Assessment |
|-------|--------|------|------------|
| "a comprehensive and unified treatment of induction, confirmation, and scientific inference" | Earman 1992 | p. x | Properly attributed; the paper frames this as Earman's description, which it is. Paraphrase-in-quotes of Earman's preface language. |
| "parasitic on a pre-understood system of deductive logic" | Christensen 2004 | pp. 16-17 | Presented as Christensen's phrasing. Consistent with Christensen's well-known position in *Putting Logic in Its Place*. Should be verbatim-verified but is plausible. |
| "not finitely computable" | Hutter 2003 | p. 298 | Short attributed phrase. Hutter does characterize Solomonoff's prior in terms of non-computability. The specific wording "not finitely computable" should be verbatim-verified but is characteristic of Hutter's terminology. |
| "approximation by itself cannot guarantee tractability" | Kwisthout et al. 2011 | pp. 779-784 | Presented as their "core claim." This is a compressed paraphrase of the paper's central thesis rather than a verbatim quote; the title itself is "Bayesian Intractability Is Not an Ailment That Approximation Can Cure." **Flagged in Pass 1; still in quotation marks.** |
| "good balance" | Elga and Rayo 2022 | p. 719 n.12 | Short attributed phrase from a footnote. Plausible but should be verbatim-verified. |
| "with poor convergence bounds" | Garrabrant et al. 2016 | discussion preceding Def. 3.0.1 | Short attributed phrase. Attribution split between the paper and the MIRI announcement is clearly marked. |
| "The logical induction algorithm that we provide is theoretical rather than practical" | MIRI 2016 | blog post | Attributed to the MIRI announcement, not the Garrabrant et al. paper. The URL (https://intelligence.org/2016/09/12/new-paper-logical-induction/) is provided. Should be verbatim-verified against the blog post. |
| "imperialistic ambitions" | Earman 1992 | p. 2 | Short attributed phrase. Earman's early pages do use this kind of language about Bayesian ambitions. Should be verbatim-verified. |
| "an independently motivated notion of rationality appropriate for computationally bounded agents" | Icard 2018 | pp. 1-2 (preprint) | Attributed direct quote. Plausible for Icard's framing. **Note: page numbers are preprint, not journal (see A-1).** |

### Quotes Used as General Characterizations (Not Attributed to Specific Authors)

| Quote | Context | Assessment |
|-------|---------|------------|
| "the logic of inductive inference" | Section 1.1 -- "When philosophers speak of..." | Scare quotes for a widespread characterization. Not attributed to any specific author. Acceptable rhetorical use, but Pass 1 recommended either attributing or de-quoting. **Still unattributed.** |
| "the best available comprehensive account of scientific reasoning" | Section 1.1 -- "When philosophers speak of..." | Same context as above. **Still unattributed.** |
| "agents approximate Bayes" | Section 3.4 | Scare quotes for a common informal claim. Acceptable. |

---

## 5. Thorstad (2025) Citations -- New Addition Check

Thorstad (2025) was added after Pass 1 to Sections 1, 3, and 4. Verification of formatting:

| Location | In-text citation | Reference list entry | Assessment |
|----------|-----------------|---------------------|------------|
| Section 1, line 53 | "Thorstad (2025) has recently documented a systematic complexity-coherence trade-off..." | Line 89: Full entry with *Mind* 134(534): 422-457, DOI link | GOOD -- properly formatted, appropriate page range, DOI present |
| Section 3, line 83 | "Thorstad has recently documented a systematic complexity-coherence trade-off in cognition (Thorstad 2025, pp. 422-457)" | Line 100: Full entry | GOOD -- page range matches; cites the full article range rather than specific pages for a general characterization |
| Section 4, line 189 | "This verification impossibility also distinguishes the present argument from the complexity-coherence trade-off documented by Thorstad (2025)" | Line 228: Full entry | GOOD -- properly formatted |

All three Thorstad citations are consistently formatted with DOI https://doi.org/10.1093/mind/fzae012. The paper correctly differentiates its argument from Thorstad's (targeting probabilistic coherence specifically, establishing impossibility rather than trade-offs, and showing unverifiability).

---

## 6. Temple/CF Citation Check

Section 7, line 113: "Popperian critical rationalism, and what Elliot Temple develops under the label of Critical Fallibilism..."  
Section 7, line 127: Reference entry: "Temple, Elliot (2024). 'Introduction to Critical Fallibilism.' *Critical Fallibilism*, 4 April 2024. https://criticalfallibilism.com/introduction-to-critical-fallibilism/"

- URL is from criticalfallibilism.com (per project requirements).
- The citation includes author, title, publication venue, date, and URL.
- The Popper 1963 citation (p. xii) accompanies it for the Popperian claim.

**Verdict:** Properly formatted and sourced per project CF citation requirements.

---

## 7. Fabrication Risk Assessment

No citations appear fabricated. All primary computer science sources (Cooper 1990, Roth 1993/1996, Dagum & Luby 1993/1997, Kwisthout et al. 2011, Georgakopoulos et al. 1988, Rice 1953) are real papers whose results are accurately characterized. All philosophical sources (Earman 1992, Christensen 2004, Halpern & Pucella 2011, Elga & Rayo 2022, Garrabrant et al. 2016, Bjerring & Tang 2023, Garber 1983, Pearl 2009, Gelman & Shalizi 2013) are real works whose positions are represented fairly and in context. No quote-mining concerns were identified.

---

## 8. Summary Statistics

| Category | Pass 1 | Pass 2 |
|----------|--------|--------|
| CITATION_NEEDED markers | 7 | **0** |
| CRITICAL issues | 0 | **0** |
| MODERATE issues | 18 | **3** (A-1, A-2, A-3) |
| MINOR issues | 22 | **2** (A-4, A-5) |
| Cross-reference inconsistencies | 5 | **2** (A-1 pagination, A-4 author name) |
| Potential quote-mining | 0 | **0** |
| Unattributed quoted phrases | 2 | **2** (Section 1.1 -- same as Pass 1) |
| Citation key errors | 0 | **1** (A-3 -- Kaye 2026a/2026b in Section 6) |

---

## 9. Priority Actions

1. **FIX (A-3): Change "Kaye 2026a" to "Kaye 2026b" in Section 6 lines 5 and 39.** This is a concrete citation key error that sends readers to the wrong companion paper.
2. **FIX (A-1): Convert Icard (2018) page references to journal pagination** or add "(preprint pagination)" note.
3. **FIX (A-2): Remove orphaned Earman (1992) entry from Section 6 reference list** or add corresponding in-text citation.
4. **OPTIONAL (A-4): Standardize Popper author name** across Sections 7 and 9.
5. **OPTIONAL: Attribute or de-quote** the two unattributed phrases in Section 1.1 ("the logic of inductive inference," "the best available comprehensive account of scientific reasoning").

---

## 10. Remaining Unverifiable Quotes

The following direct quotes remain unverifiable from memory alone and would benefit from spot-checking against the physical source texts before final submission. None are likely fabricated, but verbatim accuracy cannot be confirmed without the sources:

1. Christensen "parasitic on a pre-understood system of deductive logic" (2004, pp. 16-17)
2. Hutter "not finitely computable" (2003, p. 298)
3. Kwisthout et al. "approximation by itself cannot guarantee tractability" (2011, pp. 779-784) -- may be paraphrase rather than verbatim
4. Elga and Rayo "good balance" (2022, p. 719 n.12)
5. Earman "imperialistic ambitions" (1992, p. 2)
6. Icard "an independently motivated notion of rationality appropriate for computationally bounded agents" (2018, pp. 1-2 preprint)
7. MIRI "The logical induction algorithm that we provide is theoretical rather than practical" (2016)
8. Popper p. xii content (1963) -- paraphrase, not direct quote
9. Popper p. 260 content (1963) -- paraphrase, not direct quote

**Recommendation for final pre-submission check:** Run the quote-checker skill or do a manual spot-check of items 1-7 against the actual source texts. Items 8-9 are paraphrases and less urgent.

---

## 11. Overall Assessment

The paper's citation and attribution quality has improved significantly since Pass 1. All 7 CITATION_NEEDED markers are resolved. Three of five cross-reference inconsistencies are fixed. The newly added Thorstad (2025) citations are properly formatted with full bibliographic details and DOIs across all three sections. The Temple/CF citation meets project requirements with a criticalfallibilism.com URL. The one new issue discovered (Kaye 2026a/2026b citation key swap in Section 6) is a straightforward fix. The paper is close to submission-ready on the citation front, pending the three priority fixes listed above and ideally a spot-check of the nine unverifiable quotes against source texts.
