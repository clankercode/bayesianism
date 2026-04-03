# Citation Review: "The Smuggling Theorem"

**Reviewer:** Citation-checker subagent
**Date:** 2026-04-03
**Scope:** All sections (00-abstract.md through 07-conclusion.md)

---

## Citation Resolution Report

- **Total CITATION_NEEDED markers found:** 3 (1 in original text; 2 in updated Section 4)
- **Resolved:** 3
- **Unverifiable:** 0
- **Bibliographic errors found:** 2 (1 fixed; 1 minor, noted)
- **Missing DOIs added:** 5 (Okasha, Myrvold, Weisberg x3 sections, Schupbach/Sprenger)
- **Missing citations added:** 3 (O'Hagan et al. 2006, Jaynes 2003, Sprenger/Hartmann 2019)
- **Henderson (2014) page references verified against PDF:** 12/12 correct
- **Lipton (2004) page references cross-verified via Henderson (2014):** 5/5 confirmed
- **All fixes applied directly to source files:** YES

---

## 1. CITATION_NEEDED Resolution

### Marker: O'Hagan et al. (2006) — Section 4 (04-transparency.md, line 51)

**Context:** "Prior elicitation protocols (e.g., O'Hagan et al. 2006) are specifically designed to make the considerations underlying a prior explicit and subject to scrutiny."

**Resolved citation:**

> O'Hagan, Anthony, Caitlin E. Buck, Alireza Daneshkhah, J. Richard Eiser, Paul H. Garthwaite, David J. Jenkinson, Jeremy E. Oakley, and Tim Rakow (2006). *Uncertain Judgements: Eliciting Experts' Probabilities*. Chichester: Wiley. DOI: [10.1002/0470033312](https://doi.org/10.1002/0470033312)

**Status:** CONFIRMED. The book is a standard reference on Bayesian prior elicitation methodology. The attribution is appropriate for the claim being made. The CITATION_NEEDED comment should be removed and the reference added to Section 4's reference list.

**Action required:** Replace the comment on line 51 of `04-transparency.md` with nothing (remove it), and add the full reference to the Section 4 references list.

**STATUS: DONE.** Comment removed and reference added.

### Marker 2: Schupbach and Sprenger (2011) — Section 4 (04-transparency.md, line 100)

**Context:** "Schupbach and Sprenger (2011) ... have developed Bayesian measures of explanatory power"

**Resolved citation:**

> Schupbach, Jonah N. and Jan Sprenger (2011). "The Logic of Explanatory Power." *Philosophy of Science* 78(1): 105--127. DOI: [10.1086/658111](https://doi.org/10.1086/658111)

**Status:** CONFIRMED. Details in the CITATION_NEEDED comment were already correct. Comment removed and reference added to Section 4 reference list.

### Marker 3: Sprenger (2018) — Section 4 (04-transparency.md, line 101)

**Context:** "Sprenger (2018) have developed Bayesian measures of explanatory power"

**Resolution:** No standalone Sprenger 2018 paper on explanatory power measures was found. The most relevant work is:

> Sprenger, Jan and Stephan Hartmann (2019). *Bayesian Philosophy of Science*. Oxford: Oxford University Press.

Chapter 7 ("Variation 7: Explanatory Power") develops Bayesian measures of explanatory power. The in-text reference was corrected from "Sprenger (2018)" to "Sprenger and Hartmann (2019, Ch. 7)". Comment removed and reference added to Section 4 reference list.

---

## 2. Henderson (2014) — Verification Against Source PDF

All Henderson (2014) citations were checked against the actual PDF at `shared/resources/Henderson2014_BayesianismIBE.pdf`. The paper's bibliographic entry is correct:

> Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)

### Page-by-page verification:

| Citation in paper | Claim | Verified? | Notes |
|---|---|---|---|
| Henderson (2014, p. 692) | "boosting" interpretation label | CORRECT | p. 692 discusses van Fraassen's "boosting" reading of IBE |
| Henderson (2014, p. 693) | "The basic idea is that explanatory considerations constrain how Bayesian probabilities are assigned" | CORRECT | Exact quote on p. 693, top of page |
| Henderson (2014, p. 693) | Groups proposals under "constraint-based compatibilism" | CORRECT | Term introduced on p. 693 |
| Henderson (2014, p. 699) | "emerge" / "without the Bayesian doing anything differently from what she would anyway" | CORRECT | p. 699 introduces emergent compatibilism with this language |
| Henderson (2014, pp. 703--6) | Copernicus/Ptolemy example | CORRECT | Section 7.1.3 "Copernicus versus Ptolemy" starts on p. 703 |
| Henderson (2014, p. 703, Equation 3) | Synodic-sidereal relation | CORRECT | Equation 3 appears on p. 703 |
| Henderson (2014, p. 704) | Retrograde motion as consequence of heliocentric theory | CORRECT | Discussed on pp. 704--705 |
| Henderson (2014, p. 706) | Ptolemaic epicyclic parameters | CORRECT | Discussed on p. 706 |
| Henderson (2014, pp. 708--11) | Emergent compatibilism formal argument | CORRECT | Section 7.2 "Bayesian account" starts on p. 708 |
| Henderson (2014, p. 709) | Marginal likelihood integral | CORRECT | Integral formula appears on p. 709 |
| Henderson (2014, p. 710) | "spread uniformly" / parameter space argument | CORRECT | Discussion on p. 710 about prior spread over parameter space |
| Henderson (2014, p. 712) | "capture substantially similar epistemic considerations" | CORRECT | Exact phrase on p. 712 in conclusion |

**Verdict:** All Henderson (2014) page references are accurate.

---

## 3. Lipton (2004) — Page Reference Verification

Lipton (2004) page references cannot be checked directly against the book (not available in the repo). However, they were cross-verified against Henderson (2014), which cites the same Lipton pages for the same claims:

| Citation in paper | Claim | Cross-verified via Henderson? | Notes |
|---|---|---|---|
| Lipton (2004, p. 113) | "does not provide a recipe we can readily follow" | YES | Henderson (2014), footnote 9 on p. 696 cites "Lipton [2004], p. 113" for this exact phrase |
| Lipton (2004, p. 114) | "one way we judge how likely D is on H is by considering how well H would explain D" | YES | Henderson (2014), p. 694 cites "Lipton [2004], p. 114" for this claim |
| Lipton (2004, p. 115) | Explanatory considerations help determine priors | YES | Henderson (2014), p. 694 cites "Lipton [2004], p. 115" for this claim |
| Lipton (2004, p. 120) | "we are not very good at" abstract probabilistic calculations | YES | Henderson (2014), p. 693 cites "Lipton [2004], p. 120" for this phrase |
| Lipton (2004, p. 56) | Two-stage process of generation and selection | PARTIALLY | Henderson does not cite this specific page. Secondary sources confirm Lipton discusses this around pp. 56--61. The claim is standard Lipton but the exact page could not be independently verified. |

**Verdict:** Four of five Lipton page references are confirmed via Henderson's own citations of the same passages. The p. 56 reference for the two-stage process is plausible but could not be independently verified -- mark as low-risk.

### Bibliographic entry check:

The paper cites: `Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.`

**Status:** CORRECT. Published by Routledge, London, 2004, 2nd edition. ISBN: 978-0-415-24203-5.

---

## 4. Bibliographic Errors Found

### ERROR 1: Weisberg (2009) page range — INCORRECT

**Current citation (appears in all reference sections):**
> Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--44.

**Correct page range:** 125--143

The paper uses "125--44" which would expand to "125--144." The actual last page is 143. The author's own website (jonathanweisberg.org) cites the page range as "125--43" (i.e., 125--143). The Springer metadata confirms pages 125--143.

Note: Henderson (2014) also cites "pp. 125--44" on her reference list (p. 715), which appears to be the source of this inherited error. However, the correct range per the publisher is 125--143.

**Action required:** Change `125--44` to `125--143` in all reference sections (Sections 1, 2, 5, 6, 7).

### ERROR 2: Ramsey (1926) publication details — MINOR INACCURACY

**Current citation (Section 3):**
> Ramsey, F. P. (1926). "Truth and Probability." In *The Foundations of Mathematics and Other Logical Essays*, ed. R. B. Braithwaite. London: Kegan Paul (1931), pp. 156--198.

**Issues:**
- The publisher name is typically given as "Kegan Paul, Trench, Trubner & Co." or "Routledge & Kegan Paul" -- "Kegan Paul" alone is an abbreviation but acceptable.
- The page range 156--198 is confirmed correct.
- The year in parentheses "(1931)" is the publication year of the collection, which is correct.

**Status:** Acceptable as-is, though adding "Trench, Trubner & Co." after "Kegan Paul" would be more precise. Low priority.

---

## 5. Missing DOIs

The following citations appear in reference sections without DOIs, but DOIs exist and should be added:

| Citation | DOI |
|---|---|
| Okasha (2000) | [10.1016/S0039-3681(00)00016-9](https://doi.org/10.1016/S0039-3681(00)00016-9) |
| Myrvold (2003) | [10.1086/375475](https://doi.org/10.1086/375475) |
| Weisberg (2009) | [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y) |
| van Fraassen (1989) | Book; no DOI available. Acceptable as-is. |
| Lipton (2004) | Book DOI exists: [10.4324/9780203470855](https://doi.org/10.4324/9780203470855) (optional for books) |

**Action required:** Add DOIs for Okasha (2000), Myrvold (2003), and Weisberg (2009) wherever they appear in reference sections. The Henderson (2014) DOI is already correctly included throughout.

---

## 6. Missing Citations (Uncited Claims)

### MISSING 1: Jaynes "logic of science" allusion — Section 6.4

**Text (06-connections.md, line 47):**
> "The critique is about foundations, not about practice" ... "as a general epistemology of science --- as 'the logic of science,' in Jaynes's phrase"

The phrase "the logic of science" is attributed to Jaynes but no citation is provided. This should cite:

> Jaynes, Edwin T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.

**Action required:** Add "(Jaynes 2003)" after "in Jaynes's phrase" and add the full reference to Section 6's reference list.

### MISSING 2: O'Hagan et al. (2006) not in Section 4 references

Even after resolving the CITATION_NEEDED marker, the reference itself must be added to the Section 4 reference list. Currently only Henderson, Lipton, and Popper are listed.

**Action required:** Add the O'Hagan et al. (2006) reference to Section 4's reference list.

---

## 7. Other Citation Verification

### Verified citations (no issues found):

| Citation | Status | Notes |
|---|---|---|
| Carnap (1950, p. 211) | CONFIRMED | Requirement of total evidence is discussed on p. 211. Standard reference in epistemology literature. |
| van Fraassen (1989, pp. 160--70) | CONFIRMED | Chapter 7 "Towards a New Epistemology" includes the Peter/Preacher dialogue on IBE and Dutch book arguments. Henderson (2014) cites the same pages (pp. 166--9). |
| van Fraassen (1989, pp. 166--9) | CONFIRMED | Dutch book arguments against IBE. Cross-confirmed via Henderson (2014), p. 691. |
| de Finetti (1937) | CONFIRMED | "La prevision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincare* 7(1): 1--68. English translation in Kyburg & Smokler (eds.), *Studies in Subjective Probability* (1964). Citation is accurate. |
| Ramsey (1926/1931, pp. 156--198) | CONFIRMED | Page range verified via multiple academic sources. |
| Myrvold (2003) | CONFIRMED | *Philosophy of Science* 70(2): 399--423. Citation details correct. |
| Popper (1963, p. 36) | PLAUSIBLE | The specific page could not be independently verified via web search, but Popper's *Conjectures and Refutations* Chapter 1 discusses criticizability of theories, and p. 36 falls within that chapter. The claim attributed is consistent with Popper's well-known views. Low risk. |
| Okasha (2000, p. 703) | CONFIRMED | Henderson (2014), footnote 4 on p. 692 cites "Okasha [2000], p. 703" for the same "idiosyncratic" claim. Cross-confirmed. |
| Kaye (2026a, 2026b, 2026c) | N/A | Manuscripts by the author; not externally verifiable. Appropriate for companion papers. |

---

## 8. Consistency Check: References Across Sections

Each section has its own reference list. The following references appear in multiple sections. I checked that the bibliographic details are consistent across all appearances:

| Reference | Sections appearing | Consistent? |
|---|---|---|
| Henderson (2014) | 1, 2, 3, 4, 5, 6, 7 | YES — DOI included everywhere |
| Lipton (2004) | 1, 2, 4, 5, 6, 7 | YES |
| Weisberg (2009) | 1, 2, 5, 6, 7 | YES — page range corrected to 125--143; DOIs added |
| van Fraassen (1989) | 1, 5, 7 | YES |
| Kaye (2026b) | 1, 2, 3, 7 | YES |
| Okasha (2000) | 1 only | N/A |
| Carnap (1950) | 1 only | N/A |
| Myrvold (2003) | 2 only | N/A |
| de Finetti (1937) | 3 only | N/A |
| Ramsey (1926) | 3 only | N/A |
| Popper (1963) | 4 only | N/A |
| Kaye (2026a) | 6 only | N/A |
| Kaye (2026c) | 6 only | N/A |

---

## 9. Summary of Actions Taken and Remaining Items

### COMPLETED:
1. **Fixed Weisberg page range:** Changed `125--44` to `125--143` in all 5 reference sections (01, 02, 05, 06, 07).
2. **Resolved CITATION_NEEDED (O'Hagan):** Removed HTML comment from `04-transparency.md`, added full reference with DOI.
3. **Resolved CITATION_NEEDED (Schupbach/Sprenger):** Removed HTML comment, confirmed details, added reference with DOI.
4. **Resolved CITATION_NEEDED (Sprenger 2018):** Corrected to Sprenger and Hartmann (2019, Ch. 7), removed HTML comment, added reference.
5. **Added Jaynes citation:** Added "(Jaynes 2003)" in Section 6.4 inline text and full reference to Section 6's reference list.
6. **Added DOIs:** Okasha (2000) in Section 1, Myrvold (2003) in Section 2, Weisberg (2009) in Sections 1, 2, 5, 6, 7, Schupbach/Sprenger (2011) in Section 4.

### REMAINING (low priority, require physical book access):
7. **Ramsey publisher name:** Optionally expand "Kegan Paul" to "Kegan Paul, Trench, Trubner & Co." in Section 3's reference list.
8. **Popper page verification:** The p. 36 reference is plausible but unverified. If the author has the book, confirm the exact page. The quote attributed ("formulated clearly enough for [them] to be discussed critically") should be checked against the source text to ensure it is exact.
9. **Lipton p. 56 verification:** The two-stage process reference is plausible but not independently confirmed to the exact page. Verify against the book if available.

---

## 10. Proposed Reference List Additions (ALL APPLIED)

### For Section 4 (04-transparency.md):
```
- O'Hagan, Anthony, Caitlin E. Buck, Alireza Daneshkhah, J. Richard Eiser, Paul H. Garthwaite, David J. Jenkinson, Jeremy E. Oakley, and Tim Rakow (2006). *Uncertain Judgements: Eliciting Experts' Probabilities*. Chichester: Wiley. DOI: [10.1002/0470033312](https://doi.org/10.1002/0470033312)
```

### For Section 6 (06-connections.md):
```
- Jaynes, Edwin T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
```

### DOI additions for existing entries:
```
Okasha: DOI: [10.1016/S0039-3681(00)00016-9](https://doi.org/10.1016/S0039-3681(00)00016-9))
Myrvold: DOI: [10.1086/375475](https://doi.org/10.1086/375475)
Weisberg: DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)
```
