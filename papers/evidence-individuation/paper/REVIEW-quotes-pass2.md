# Quote and Citation Review: Pass 2

**Reviewer:** Quote-checker specialist (automated, second pass)
**Date:** 2026-04-03
**Scope:** All paper sections (00-abstract.md through 08-conclusion.md)
**Context:** Critical issues from pass 1 (wrong Moretti & Akiba citation, composite Pearl quote, Hurlbert misattribution) have been fixed. This pass focuses on verifying the fixes and finding remaining issues.

---

## Summary

- Total quotes/attributions checked: 32
- Verified correct: 20
- Issues found: 9 (2 CRITICAL, 4 MODERATE, 3 MINOR)
- Pass 1 fixes verified: 3 of 3 fixes confirmed applied

---

## Status of Pass 1 Fixes

### Fix 1: Moretti & Akiba citation corrected to (2007), Synthese 154(1): 73--95
**Status: FIXED.** The citation now reads correctly in all locations (Sections 1, 2, and 4). The DOI is included and correct.

However, a residual problem from pass 1 remains UNFIXED -- see C1 below.

### Fix 2: Pearl quote in Section 5.5 converted to paraphrase
**Status: FIXED.** The composite "ALL causal conclusions..." quote has been removed. The passage now reads as a paraphrase without quotation marks. However, a minor inaccuracy remains -- see M1 below.

### Fix 3: Hurlbert misattribution corrected with Scariano & Davenport (1987)
**Status: FIXED.** Section 3.6 now correctly attributes the Type I error inflation result to Scariano and Davenport (1987) with the phrase "as reported in Lazic (2010)." The full citation is present in the Section 3 references with correct journal, volume, pages, and DOI. The numbers (rho=0.30, 5% to 37%) match what Lazic (2010) reports.

---

## CRITICAL Issues (Still Present)

### C1. Moretti & Akiba die roll example is NOT from their paper

**Location:** Section 2.5 (02-the-gap.md, lines 126-132)

**The paper states:**
> Their key example is simple and devastating. Consider two ways of representing the same information about a die roll:
> *Set A*: {the die will land 1--3, the die will land 2--4}
> *Set B*: {the die will land 1, the die will land 2, the die will land 3, the die will land 2, the die will land 3, the die will land 4}

**Problem:** This was flagged as M3 in the first-pass review and has NOT been fixed. The die roll example does not appear in Moretti & Akiba (2007). Their paper was accessed from the PhilSci-Archive preprint (https://philsci-archive.pitt.edu/1966/1/Probabilistic_Measures_&_Belief_Individuation.doc) and confirmed to contain NO die roll/dice examples. Their actual examples include:

1. **Tweety example** (from Bovens & Hartmann): Tweety is a bird (B), Tweety is a ground-dweller (G), Tweety is a penguin (P). Comparing {B, G, P} vs {B & G, P}.
2. **Fossil dating example** (from Shogenji): Comparing belief sets about when a fossil was deposited.
3. **Abstract logical constructions**: {B1, B2, B3} vs {B1 & B2, B3} and sets with tautologies.

Presenting the die roll example as "Their key example" is a misattribution. This is CRITICAL because adversarial readers (the paper's intended audience includes LessWrong and Critical Fallibilism communities) will check the source and find the example does not exist there.

**Severity:** CRITICAL
**Recommendation:** Either (a) replace "Their key example" with "To illustrate their point, consider..." or "The following example captures their argument:", making it clear this is the paper's own illustrative construction, OR (b) find and use one of Moretti & Akiba's actual examples (the Tweety/penguin case would work well and is more philosophically interesting).

---

### C2. Section 5 (Bayesian Defenses) has NO reference list

**Location:** 05-rebuttals.md -- the entire section

**Problem:** Section 5 is the paper's longest argumentative section, spanning seven substantive defenses, and cites at least 13 distinct works:

1. Fitelson (2001)
2. Bovens and Hartmann (2003)
3. Jaynes (2003) -- mentioned in passing, no full citation anywhere in paper
4. Howson and Urbach (2006) -- mentioned in passing, no full citation anywhere in paper
5. Kaye (2026)
6. Pearl (2009)
7. Wheeler and Scheines (2013) -- no full citation anywhere in paper
8. de Finetti (representation theorem, no specific year/work cited)
9. Diaconis and Freedman (1980)
10. Solomonoff (1964) -- no full citation anywhere in paper
11. Hutter (2004) -- WRONG YEAR, should be 2005
12. Walley (1991)
13. Spirtes, Glymour, and Scheines (2000) -- referenced in Section 2 but not here

Yet the section ends with no "### References" block. Every other substantive section (Sections 1-4, 8) includes a reference list. This omission is CRITICAL because:
- Several works cited in Section 5 are NOT cited with full details anywhere else in the paper (Jaynes 2003, Howson & Urbach 2006, Wheeler & Scheines 2013, Solomonoff 1964, Hutter 2004/2005)
- A reader encountering these citations has no way to locate the works
- It creates an asymmetry with the rest of the paper

**Severity:** CRITICAL
**Recommendation:** Add a ### References section at the end of 05-rebuttals.md with full citations for all works mentioned. In particular:
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Howson, Colin, and Peter Urbach (2006). *Scientific Reasoning: The Bayesian Approach* (3rd ed.). Open Court.
- Wheeler, Gregory, and Richard Scheines (2013). "Coherence and Confirmation through Causation." *Mind* 122(485): 135--170. DOI: [10.1093/mind/fzt021](https://doi.org/10.1093/mind/fzt021)
- Solomonoff, R. J. (1964). "A Formal Theory of Inductive Inference." *Information and Control* 7(1): 1--22 and 7(2): 224--254.
- Hutter, Marcus (2005). *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*. Springer. DOI: [10.1007/b138233](https://doi.org/10.1007/b138233)
- Diaconis, Persi, and David Freedman (1980). "Finite Exchangeable Sequences." *Annals of Probability* 8(4): 745--764. DOI: [10.1214/aop/1176994663](https://doi.org/10.1214/aop/1176994663)

---

## MODERATE Issues

### M1. Pearl paraphrase uses "conclusion" where Pearl wrote "claim" (Section 5.5)

**Location:** 05-rebuttals.md, lines 77-78

**The paper states (paraphrase, no quotation marks):**
> Pearl (2009, p. 40) is himself explicit about this: behind every causal conclusion there must lie some causal assumption that is not discernible from the joint distribution and hence not testable in observational studies

**What Pearl actually wrote (p. 40, 2009 2nd edition):**
> "behind every causal claim there must lie some causal assumption that is not discernable from the joint distribution and, hence, not testable in observational studies"

**Problem:** The paper substitutes "conclusion" for Pearl's "claim." While this is a paraphrase (correctly presented without quotation marks), the substitution is close enough to the original that a reader might assume it tracks Pearl's wording. Pearl uses "claim" on p. 40 and "conclusion" in a later chapter (Section 11.3.5, p. 350). Since the citation is to p. 40, the wording should match that passage.

The same substitution appears in Section 1.3 (01-setup.md, line 88):
> behind every causal conclusion there must lie some causal assumption not testable in observational studies

**Severity:** MODERATE
**Recommendation:** Change "conclusion" to "claim" in both locations to match Pearl's p. 40 wording. Alternatively, add a note that the phrasing is from a later passage.

---

### M2. Pearl (2009, pp. 50--51) page reference is still wrong (Section 2.2)

**Location:** 02-the-gap.md, line 62

**The paper states:**
> Pearl (2009, pp. 50--51) describes the Causal Markov Condition and the Faithfulness Condition as the foundational assumptions of causal Bayesian networks.

**Problem:** This was flagged as M2 in the first-pass review and has NOT been fixed. In the 2009 2nd edition:
- The **Causal Markov Condition** is Theorem 1.4.1, appearing on approximately pp. 29-30 (Section 1.4)
- The **Faithfulness (Stability) Condition** is Definition 2.4.1, appearing on approximately pp. 48-49 (Section 2.4)

Pages 50-51 do not contain the primary definitions of either concept. The correct reference would be "Pearl (2009, pp. 29-30, 48-49)" or more broadly "Pearl (2009, Chs. 1-2)."

**Severity:** MODERATE
**Recommendation:** Change to "Pearl (2009, Sections 1.4 and 2.4)" or "Pearl (2009, pp. 29-30, 48-49)."

---

### M3. Hutter (2004) should be Hutter (2005)

**Location:** 05-rebuttals.md, line 119

**The paper states:**
> Practical approximations to Solomonoff induction --- such as AIXI (Hutter 2004) and its computable variants

**Problem:** Marcus Hutter's *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability* was published by Springer in **2005**, not 2004. The book was completed in 2004 (per the preface), but the official publication year is 2005. The Springer page (DOI: 10.1007/b138233), the author's own website, and the BibTeX entry all list 2005. ISBN: 3-540-22139-5.

**Severity:** MODERATE
**Recommendation:** Change "Hutter 2004" to "Hutter 2005" and add the full citation to the (currently missing) Section 5 reference list.

---

### M4. Diaconis & Freedman (1980) characterization is loosely worded

**Location:** 05-rebuttals.md, lines 99-100

**The paper states:**
> Diaconis and Freedman (1980, "Finite Exchangeable Sequences," *Annals of Probability* 8(4): 745--764) showed that exchangeability judgments can be highly sensitive to background assumptions, and that the de Finetti representation is not robust to violations.

**Problem:** The full citation is now inline (good -- this was a pass 1 recommendation). However, the characterization is still loosely worded relative to the paper's actual content. Diaconis and Freedman (1980) primarily proves quantitative bounds on the variation distance between finite exchangeable sequences and mixtures of i.i.d. random variables. The main result is that this distance is at most 2ck/n (where c is the cardinality of the state space, k is the subsequence length, and n is the total sequence length).

The paper's claim that "exchangeability judgments can be highly sensitive to background assumptions" is a philosophical interpretation, not what the Diaconis & Freedman paper explicitly argues. A more accurate characterization would be: "Diaconis and Freedman (1980) showed that de Finetti's representation theorem has quantitative limitations for finite sequences --- the approximation error scales as O(k/n), meaning short sequences from small populations may not be well-approximated by i.i.d. mixtures."

The claim that "the de Finetti representation is not robust to violations" is defensible as a philosophical reading but is an interpretive step beyond the mathematical content.

**Severity:** MODERATE (borderline -- the philosophical interpretation is reasonable but adversarial readers familiar with the paper may object)
**Recommendation:** Consider softening to "showed that de Finetti's representation theorem is an asymptotic result with quantitative limitations for finite sequences" or adding a qualifier like "as has been argued in the philosophical literature building on their results."

---

## MINOR Issues

### m1. Section 6 (Connections) has no reference list

**Location:** 06-connections.md

**Problem:** Section 6 mentions Kaye (2026) multiple times but has no reference list. This is less critical than the Section 5 omission because Kaye (2026) is cited with full details in Sections 4 and 8. But for completeness and consistency, a brief reference block would be appropriate.

**Severity:** MINOR
**Recommendation:** Add a minimal ### References section citing Kaye (2026).

---

### m2. Earman (1992, pp. 132-133) quotes are accurate but have minor OCR-style discrepancies

**Location:** Section 2.4 (02-the-gap.md, lines 118-119)

**The paper quotes:**
> "it would seem to be double counting the evidence to take it to confirm $T$"

**Earman's actual text (verified from PDF, p. 132):**
> "it would Seem to be double counting the evidence to take it to confirm T"

The paper correctly lowercases "seem" (Earman's uppercase "S" in "Seem" appears to be an OCR artifact or typographical quirk in the original). The quote is otherwise exact.

**The paper quotes:**
> "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted"

**Earman's actual text (verified from PDF, p. 133):**
> "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted"

This quote is EXACT.

**Additional context note:** The paper's framing of Earman's argument is accurate. Earman does discuss double-counting in the context of new theories and old evidence. The paper correctly notes that Earman "frames it narrowly" (about new theories and old evidence reassessment). However, note that Earman is actually discussing a DIFFERENT kind of double-counting than the paper's main concern: Earman is concerned with counting already-known evidence as new confirmation of a theory introduced to explain it (the old evidence problem), while the paper is concerned with counting correlated observations as independent. The paper's text does acknowledge this distinction ("Earman frames it narrowly"), but a careful reader might question how close the connection really is. This is a matter of argumentative strategy, not citation accuracy.

**Severity:** MINOR (quotes are accurate; framing is a matter of philosophical judgment)
**Recommendation:** No change needed for the quotes themselves. Consider whether the distinction between Earman's sense of "double counting" (old evidence re-used) and the paper's sense (correlated observations treated as independent) deserves a brief clarifying sentence.

---

### m3. Scariano & Davenport numbers: two-group vs three-group ambiguity

**Location:** Section 3.6 (03-the-fragility.md, line 205)

**The paper states:**
> Scariano and Davenport (1987), as reported in Lazic (2010), showed that even modest correlations ($\rho = 0.30$) among nominally independent observations inflated Type I error rates from 5% to 37%.

**Verification:** Lazic (2010) reports this as a TWO-group comparison with n=10 per group and IC=0.30 giving alpha=0.37. Scariano & Davenport's own paper reports different numbers for a THREE-group comparison (alpha=0.4917 for k=3 groups with n=10 and rho=0.30). The paper correctly attributes the 37% figure to "as reported in Lazic (2010)", which is the secondary source.

The ambiguity is that the paper does not specify the number of groups, leaving the reader to assume the result applies generically. This is a minor issue since the attribution to Lazic is correct and the qualitative point (modest correlations dramatically inflate Type I error) holds regardless.

**Severity:** MINOR
**Recommendation:** Consider adding "in a two-group comparison with n=10 per group" for precision, matching Lazic's description.

---

## Claims That Should Have Citations But Don't

### 1. Critical rationalism's handling of individuation (Section 2.3)
The description of how critical rationalists handle individuation uncertainty is presented as a general characterization of the Popperian tradition but cites no specific work. The text says a critical rationalist "can say: 'I don't know whether these observations are independent...'" This is a reasonable philosophical construction but is the paper's own formulation, not a quote from any Popperian source. Popper (1963) and Deutsch (2011) are cited in Section 8 for critical rationalism generally, but not here.

**Recommendation:** Add "(cf. Popper 1963; Deutsch 2011, Chs. 1-2)" after the critical rationalism discussion to anchor it.

### 2. Quantum mechanics as "single underlying quantum field behaviour" (Section 4.8)
The claim that quantum mechanics revealed the six pre-QM phenomena to be "six manifestations of a single underlying quantum field behaviour" is a substantive physics claim that could benefit from a textbook citation (e.g., Dirac 1930, Feynman 1965, or a modern quantum mechanics textbook).

**Recommendation:** Add a textbook citation or remove the specific "quantum field behaviour" language (which technically invokes QFT rather than non-relativistic QM).

### 3. "Bayesianism claims to be the general-purpose epistemological framework" (Section 5.2)
The paper attributes this claim to "Jaynes (2003), Howson and Urbach (2006), and the broader Bayesian epistemology program" but provides no specific page references, chapter references, or quotes. For Jaynes in particular, the claim is well-known (Ch. 1 of *Probability Theory* makes the case explicitly), so a page reference would strengthen this.

**Recommendation:** Add "Jaynes (2003, Ch. 1)" and "Howson and Urbach (2006, Ch. 1)" or similar specific references.

---

## Quotes Verified as Accurate

The following quoted passages were checked against source texts and confirmed accurate:

| # | Quote | Source | Status |
|---|-------|--------|--------|
| 1 | "it would seem to be double counting the evidence to take it to confirm T" | Earman 1992, p. 132 | VERIFIED (minor "Seem" -> "seem" normalization) |
| 2 | "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted" | Earman 1992, p. 133 | VERIFIED (exact match) |
| 3 | Pearl paraphrase about untested judgmental assumptions | Pearl 2009, p. 40 | VERIFIED as paraphrase (no quotation marks, appropriate) |
| 4 | Moretti & Akiba (2007) citation details | Synthese 154(1): 73-95 | VERIFIED (year, volume, pages, DOI all correct) |
| 5 | Scariano & Davenport (1987) citation | American Statistician 41(2): 123-129 | VERIFIED |
| 6 | Diaconis & Freedman (1980) inline citation | Annals of Probability 8(4): 745-764 | VERIFIED |

---

## DOI/Link Audit

| Citation | Link Status | Notes |
|----------|-------------|-------|
| Moretti & Akiba 2007 | DOI present (10.1007/s11229-005-0193-0) | OK |
| Fitelson 2001 | PhilPapers link present | OK |
| Pearl 2009 | No DOI/link | Book -- ISBN would help: 978-0-521-89560-6 |
| Earman 1992 | No DOI/link | Book -- ISBN: 978-0-262-55036-8 |
| Carnap 1950 | No DOI/link | Classic, acceptable |
| Scariano & Davenport 1987 | DOI present (10.1080/00031305.1987.10475458) | OK |
| Lazic 2010 | DOI present (10.1186/1471-2202-11-5) | OK |
| Hurlbert 1984 | DOI present in Section 8 (10.2307/1942661) but missing in Section 3 | **Inconsistent** -- add DOI to Section 3 reference |
| Dawid 1982 | DOI present (10.1080/01621459.1982.10477856) | OK |
| Senn 2009 | DOI present | OK |
| Abbott et al. 2016 | DOI present | OK |
| Abbott et al. 2017 | DOI present | OK |
| Walsh et al. 1979 | DOI present | OK |
| Milgrom 1983 | DOI present | OK |
| Wheeler & Scheines 2013 | **No DOI/link anywhere** | Should be: 10.1093/mind/fzt021 |
| Solomonoff 1964 | **No citation at all** | Needs full citation |
| Hutter 2004 [sic] | **No citation at all** | Needs full citation (and year fix to 2005) |
| Jaynes 2003 | **No citation at all** | Needs full citation |
| Howson & Urbach 2006 | **No citation at all** | Needs full citation |

---

## Priority Remediation List

1. **[CRITICAL] Fix the Moretti & Akiba die roll misattribution** (C1). Change "Their key example" to make clear this is the paper's own illustrative example, or use one of their actual examples. This was flagged in pass 1 and is still unfixed.

2. **[CRITICAL] Add Section 5 reference list** (C2). This section cites 13+ works with no reference block. Several works (Jaynes, Howson & Urbach, Wheeler & Scheines, Solomonoff, Hutter) have no full citation anywhere in the paper.

3. **[MODERATE] Fix Pearl "conclusion" -> "claim"** (M1). Two locations in Sections 1.3 and 5.5.

4. **[MODERATE] Fix Pearl pp. 50-51 page reference** (M2). Change to Sections 1.4 and 2.4 or pp. 29-30, 48-49.

5. **[MODERATE] Fix Hutter 2004 -> 2005** (M3).

6. **[MODERATE] Tighten Diaconis & Freedman characterization** (M4). The current wording overstates what the paper actually argues.

7. **[MINOR] Add Section 6 reference list** (m1).

8. **[MINOR] Clarify Earman's sense of "double counting" vs the paper's sense** (m2).

9. **[MINOR] Add group-size specification for Scariano & Davenport result** (m3).

---

## Overall Assessment

The pass 1 fixes have been correctly applied: Moretti & Akiba's year/volume/pages are now correct, the Pearl composite quote has been converted to a paraphrase, and the Hurlbert misattribution has been fixed with proper Scariano & Davenport attribution.

Two CRITICAL issues remain. The most serious is the Moretti & Akiba die roll example (C1), which was flagged in pass 1 as M3 but has not been addressed. Presenting a fabricated example as "Their key example" is a credibility risk with the paper's target audience. The second is the missing Section 5 reference list (C2), which leaves five cited works without any full citation in the entire paper.

The Earman (1992, pp. 132-133) quotes added in Section 2.4 have been verified against the actual text and are accurate. The Diaconis & Freedman (1980) reference is now complete with inline citation details. The Scariano & Davenport (1987) attribution is correctly sourced through Lazic (2010).
