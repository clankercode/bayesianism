# Quote and Citation Review: The Evidence Individuation Problem

**Reviewer:** Quote-checker specialist (automated)
**Date:** 2026-04-03
**Scope:** All paper sections (00-abstract.md through 08-conclusion.md)

---

## Summary

The paper contains **18 CITATION_NEEDED markers** across 4 files. Beyond those flagged items, this review identified **3 CRITICAL issues**, **6 MODERATE issues**, and **5 MINOR issues** requiring attention.

The most serious problems are: (1) the Moretti & Akiba citation has wrong year, wrong volume, wrong page range, and a fabricated page reference for a direct quote; (2) the Pearl quote in Section 5.5 is presented in quotation marks but is not an exact quote from the source; and (3) the Hurlbert (1984) citation misattributes a specific statistical finding to Hurlbert that actually comes from Scariano & Davenport (1987).

---

## CRITICAL Issues

### C1. Moretti & Akiba citation: Wrong year, volume, pages, and fabricated quote page reference

**Location:** Sections 1 (01-setup.md), 2 (02-the-gap.md), 4 (04-examples.md), and literature review

**Problem:** The paper consistently cites:
> Moretti, Luca, and Ken Akiba (2005). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." *Synthese* 145: 247--271.

The **correct citation** is:
> Moretti, Luca, and Ken Akiba (2007). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." *Synthese* 154(1): 73--95. DOI: 10.1007/s11229-005-0193-0.

Every element is wrong except the authors, title, and journal name:
- **Year:** 2005 is wrong; publication year is **2007** (the DOI contains "2005" because of online-first dating, which may be the source of confusion)
- **Volume:** 145 is wrong; correct volume is **154**
- **Pages:** 247--271 is wrong; correct pages are **73--95**

Additionally, in Section 2.5 (02-the-gap.md line 133), the paper quotes:
> Moretti and Akiba conclude that "any measure of coherence sensitive to the number of beliefs in the set is sensitive to belief individuation" (2005, p. 260)

This has two problems:
1. **The page reference "p. 260" is impossible.** The paper runs from pages 73 to 95. Page 260 does not exist in this paper.
2. **The quote does not appear in the paper.** After extracting the full text of the Moretti & Akiba paper from PhilSci-Archive, this exact phrase was not found. The paper's conclusion states the argument in different words (e.g., "the same information set can be represented by different sets of beliefs" and "probabilistic correlations that determine the degree of coherence vary depending on how the beliefs are individuated"). The quoted text appears to be a paraphrase, not a direct quote.

**Recommendation:** Correct the citation to (2007), *Synthese* 154(1): 73--95. Remove quotation marks from the paraphrase in Section 2.5 and rephrase as indirect speech. Remove the impossible page reference.

---

### C2. Pearl quote in Section 5.5 is not an exact quote

**Location:** Section 5 (05-rebuttals.md, lines 77-78)

**The paper presents:**
> "ALL causal conclusions in nonexperimental settings must be based on untested, judgmental assumptions that are not testable in observational studies."

**What Pearl actually wrote (p. 40 of the 2nd edition, in the "Two Mental Barriers to Causal Analysis" subsection of Section 1.5):**

The closest passages are:
1. "behind every causal claim there must lie some causal assumption that is not discernable from the joint distribution and, hence, not testable in observational studies"
2. "The preceding two requirements: (1) to commence causal analysis with untested, judgmental assumptions, and (2) to extend the syntax of probability calculus, constitute the two main obstacles..."
3. "behind any causal conclusion there must be some causal assumption, untested in observational studies" (from a later chapter)

The paper's "quote" combines elements from multiple passages and adds "ALL" (capitalized) and "nonexperimental settings," which do not appear together in any single passage. This is a composite paraphrase presented in quotation marks as a direct quote.

**Also note:** The existing CITATION_NEEDED marker asks for the exact page number. The relevant passage is on **page 40** of the 2009 2nd edition (in the "Two Mental Barriers to Causal Analysis" subsection at the end of Section 1.5), not page 23 as cited in Section 1.3.

**Recommendation:** Either locate a single passage that matches exactly, or remove quotation marks and present as a paraphrase. Fix the page number from 23 to 40.

---

### C3. Hurlbert (1984) misattribution: Type I error inflation claim

**Location:** Section 3.6 (03-the-fragility.md, lines 203)

**The paper states:**
> Hurlbert (1984) identified the statistical version of this problem under the name *pseudoreplication*... He found that 27% of experimental studies in ecology committed this error, and that even modest correlations ($\rho = 0.30$) among nominally independent observations inflated Type I error rates from 5% to 37%.

**Problem:** The 27% finding is confirmed as Hurlbert's. However, the specific claim about $\rho = 0.30$ inflating Type I error from 5% to 37% is **not from Hurlbert (1984)**. According to Lazic (2010, "The problem of pseudoreplication in neuroscientific studies," *BMC Neuroscience* 11:5), this result comes from:

> Scariano, S.M. and Davenport, J.M. (1987). "The effects of violations of independence assumptions in the one-way ANOVA." *American Statistician* 41(2): 123--129.

The paper currently attributes both findings to Hurlbert in a single sentence, which misattributes the Scariano & Davenport result.

**Recommendation:** Split the sentence. Attribute the 27% finding to Hurlbert (1984). Attribute the Type I error inflation result to Scariano & Davenport (1987), or cite Lazic (2010) as a secondary source that reports it.

---

## MODERATE Issues

### M1. Pearl (2009, p. 23) page number is wrong

**Location:** Section 1.3 (01-setup.md, line 80)

**The paper states:**
> Pearl (2009, p. 23) is explicit about this in the context of causal Bayesian networks: causal conclusions in nonexperimental settings "must be based on untested, judgmental assumptions" about the directed acyclic graph (DAG) encoding the causal structure.

**Problem:** The passage about "untested, judgmental assumptions" appears on **page 40** of the 2nd edition (2009), not page 23. Page 23 is in the middle of Section 1.1 on probability theory basics. Additionally, the partial quote "must be based on untested, judgmental assumptions" is not quite what Pearl wrote; Pearl's text says "to commence causal analysis with untested, judgmental assumptions." The paraphrased framing about DAGs is reasonable but the specific wording in quotes should be verified against the actual text.

**Recommendation:** Change page reference from p. 23 to p. 40. Verify the partial quote against the actual passage.

---

### M2. Pearl (2009, pp. 50--51) page reference for Causal Markov and Faithfulness

**Location:** Section 2.2 (02-the-gap.md, line 63)

**The paper states:**
> Pearl (2009, pp. 50--51) describes the Causal Markov Condition and the Faithfulness Condition as the foundational assumptions of causal Bayesian networks.

**Problem:** In the 2009 2nd edition, the Causal Markov Condition is discussed on **pages 44-45** (Section 1.4.5 area) and the Faithfulness (Stability) Condition is introduced on **pages 48-49** (Section 2.4). Page 50 mentions Markov networks only in passing. The cited pages 50-51 are not the primary location for these concepts.

**Recommendation:** Change to "Pearl (2009, pp. 29--30, 48--49)" or similar, referencing the actual definition locations. Or use a broader reference like "Pearl (2009, Ch. 1-2)."

---

### M3. Moretti & Akiba die roll example may not be from their paper

**Location:** Section 2.5 (02-the-gap.md, lines 127-131)

**The paper presents** a die roll example as Moretti & Akiba's "key example":
> *Set A*: {the die will land 1--3, the die will land 2--4}
> *Set B*: {the die will land 1, the die will land 2, the die will land 3, the die will land 2, the die will land 3, the die will land 4}

**Problem:** After reviewing the full text of Moretti & Akiba, their examples involve Tweety the bird/penguin (with probability assignments), fossil dating, and a bachelor culprit case. A die roll example was not found. This example may be the paper's own illustration inspired by Moretti & Akiba's argument, or it may come from a different source. If so, it should not be presented as "Their key example."

**Recommendation:** Verify whether this example appears in the published version. If not, reframe as "To illustrate their point, consider..." or find and use one of their actual examples.

---

### M4. Carnap (1950, p. 211) needs verification

**Location:** Section 2.1 (02-the-gap.md, line 7)

**CITATION_NEEDED marker already present.** The Stanford Encyclopedia of Philosophy confirms that the requirement of total evidence appears in *Logical Foundations of Probability* at pages 211 and 214. This appears correct. The marker can likely be resolved.

**Recommendation:** The page reference appears to be correct per the SEP entry on Carnap's inductive logic, which cites "1950b: 211 and 214." Remove the CITATION_NEEDED marker and optionally add "see also p. 214."

---

### M5. Diaconis and Freedman (1980) reference is incomplete

**Location:** Section 5.6 (05-rebuttals.md, line 100)

**The paper states:**
> Diaconis and Freedman (1980) showed that exchangeability judgments can be highly sensitive to background assumptions, and that the de Finetti representation is not robust to violations.

**Problem:** The CITATION_NEEDED marker requests an exact reference. The paper is: Diaconis, P. and Freedman, D. (1980). "Finite Exchangeable Sequences." *Annals of Probability* 8(4): 745--764.

However, the claim that "exchangeability judgments can be highly sensitive to background assumptions" may be a loose characterization. The Diaconis & Freedman (1980) paper primarily proves bounds on the variation distance between finite exchangeable sequences and i.i.d. mixtures. The "sensitivity to background assumptions" framing may be more of a philosophical interpretation than what the paper explicitly argues. This is a borderline case.

**Recommendation:** Add the full citation. Consider whether the characterization accurately reflects the paper's content, or whether it would be more accurate to say the paper shows that de Finetti's representation theorem has limitations for finite sequences.

---

### M6. Becker (2000) relevance to overlapping cohorts unclear

**Location:** Section 8 (08-conclusion.md, lines 19 and 50)

**The paper states:**
> pseudoreplication in ecology and overlapping cohorts in meta-analysis suggest they sometimes do --- see Hurlbert 1984 and Becker 2000

**Problem:** The CITATION_NEEDED marker asks to verify Becker 2000's discussion of overlapping cohorts. The reference is confirmed as: Becker, B.J. (2000). "Multivariate Meta-analysis." In H.E.A. Tinsley and S.D. Brown (Eds.), *Handbook of Applied Multivariate Statistics and Mathematical Modeling*, pp. 499--525. Academic Press.

However, this chapter is about multivariate meta-analysis methods generally. Whether it specifically discusses "overlapping cohorts" as a problem is not confirmed. Senn (2009) would be a stronger and more directly relevant reference for double-counting in meta-analysis.

**Recommendation:** Either verify that Becker 2000 specifically discusses overlapping cohorts, or replace with Senn (2009), which is already cited elsewhere in the paper and explicitly discusses double-counting.

---

## MINOR Issues

### m1. Dawid (1982) page range

**Location:** Section 3 references (03-the-fragility.md, line 209)

The paper cites pages 605--610. The actual page range is **605--613** per JASA Vol. 77, No. 379.

**Recommendation:** Change to 605--613.

---

### m2. Garber (1983) page range appears correct

**Location:** Section 2 references (02-the-gap.md, line 167)

The paper cites pp. 99--131 with a CITATION_NEEDED marker. This page range is **confirmed** by the University of Minnesota Digital Conservancy record and multiple secondary sources.

**Recommendation:** Remove the CITATION_NEEDED marker. The citation is correct.

---

### m3. GW150914 time delay: "6.9 milliseconds" vs "6.9 ms"

**Location:** Section 4.5 (04-examples.md, line 51)

The 6.9-millisecond time delay for GW150914 is **confirmed** by LIGO publications. The CITATION_NEEDED marker asks to verify the DOI. The DOI 10.1103/PhysRevLett.116.061102 is the correct one for Abbott et al. (2016).

**Recommendation:** Remove the CITATION_NEEDED marker. The citation and DOI are correct.

---

### m4. GW170817 glitch timing confirmed

**Location:** Section 4.5 (04-examples.md, line 53)

The "1.1 seconds before the merger signal" for the Livingston glitch is **confirmed** by multiple sources including the LIGO data release page and Wikipedia. The DOI 10.1103/PhysRevLett.119.161101 is correct for Abbott et al. (2017).

**Recommendation:** Remove the CITATION_NEEDED marker. The citation and claim are correct.

---

### m5. Milgrom (1983) citation confirmed

**Location:** Section 4.7 (04-examples.md, line 71 and line 103)

The citation is confirmed: Milgrom, M. (1983). "A Modification of the Newtonian Dynamics as a Possible Alternative to the Hidden Mass Hypothesis." *The Astrophysical Journal* 270: 365--370. DOI: 10.1086/161130. All details are correct.

**Recommendation:** Remove the CITATION_NEEDED marker. The citation is correct.

---

## CITATION_NEEDED Markers: Status Summary

| # | Location | Status | Resolution |
|---|----------|--------|------------|
| 1 | 02-the-gap.md L7: Carnap 1950, p. 211 | **Likely correct** | Page confirmed via SEP. Remove marker. |
| 2 | 02-the-gap.md L59: Spirtes et al. 2000 | **Confirmed** | 2nd ed., MIT Press is correct. Remove marker. |
| 3 | 02-the-gap.md L95: Royall 1997 | **Confirmed** | Chapman & Hall/CRC, 1997. Remove marker. |
| 4 | 02-the-gap.md L107: Walley 1991 | **Confirmed** | Chapman & Hall, 1991. Remove marker. |
| 5 | 02-the-gap.md L117: Garber 1983, pp. 99-131 | **Confirmed** | Page range correct per Minnesota Digital Conservancy. Remove marker. |
| 6 | 02-the-gap.md L167: Garber 1983 page range | **Confirmed** | Duplicate of #5. Remove marker. |
| 7 | 04-examples.md L43: Walsh et al. 1979 | **Confirmed** | Nature 279: 381-384. DOI: 10.1038/279381a0. Remove marker. |
| 8 | 04-examples.md L51: Abbott et al. 2016 DOI | **Confirmed** | DOI is correct. Remove marker. |
| 9 | 04-examples.md L53: Abbott et al. 2017 DOI | **Confirmed** | DOI is correct. Remove marker. |
| 10 | 04-examples.md L71: Milgrom 1983 | **Confirmed** | ApJ 270: 365-370. DOI correct. Remove marker. |
| 11 | 04-examples.md L100: Abbott 2016 DOI | **Confirmed** | Duplicate of #8. Remove marker. |
| 12 | 04-examples.md L101: Abbott 2017 DOI | **Confirmed** | Duplicate of #9. Remove marker. |
| 13 | 04-examples.md L103: Milgrom 1983 DOI | **Confirmed** | Duplicate of #10. Remove marker. |
| 14 | 04-examples.md L106: Walsh 1979 DOI | **Confirmed** | Duplicate of #7. Remove marker. |
| 15 | 05-rebuttals.md L78: Pearl 2009 page number | **WRONG** | Quote is on p. 40, not p. 23. See C2. |
| 16 | 05-rebuttals.md L100: Diaconis & Freedman 1980 | **Needs full citation** | See M5. |
| 17 | 08-conclusion.md L19: Becker 2000 | **Unverified** | See M6. Relevance to overlapping cohorts unclear. |
| 18 | 08-conclusion.md L50: Becker 2000 chapter details | **Confirmed bibliographically** | But relevance unverified. See M6. |

---

## Citations Not Flagged But Verified

The following citations were checked and found to be correct:

- **Fitelson (2001):** "A Bayesian Account of Independent Evidence with Applications." *Philosophy of Science* 68 (Proceedings): S123-S140. **Confirmed** via PhilPapers. The characterization of his work (defining confirmational independence, screening-off conditions) is accurate and fair.
- **Bovens & Hartmann (2003):** *Bayesian Epistemology*. Oxford University Press. **Confirmed.**
- **Titelbaum (2022):** *Fundamentals of Bayesian Epistemology*, Vols. 1-2. Oxford University Press. **Confirmed.**
- **Earman (1992):** *Bayes or Bust?* MIT Press. **Confirmed.**
- **Glymour (1980):** *Theory and Evidence*. University of Chicago Press. **Confirmed.**
- **Senn (2009):** "Overstating the Evidence." *BMC Medical Research Methodology* 9:10. **Confirmed** with correct DOI.
- **de Finetti (1937):** "La prevision..." *Annales de l'Institut Henri Poincare* 7(1): 1-68. **Confirmed.**
- **Ramsey (1926):** "Truth and Probability." In *Foundations of Mathematics*, ed. Braithwaite, pp. 156-198. **Confirmed.** Note: written 1926, published posthumously 1931.
- **Howson & Urbach (2006):** Confirmed as 3rd edition, Open Court. Not cited with full details in paper but mentioned in passing (05-rebuttals.md).
- **Jaynes (2003):** Confirmed as Cambridge University Press. Mentioned in passing (05-rebuttals.md).
- **Wheeler & Scheines (2013):** *Mind* 122(485): 135-170. **Confirmed.** Characterization is accurate.
- **Hurlbert (1984):** *Ecological Monographs* 54(2): 187-211. **Confirmed.** The 27% finding is correct (27% of 176 studies; 48% of those using inferential statistics). But see C3 for misattribution of the Type I error result.
- **Walsh, Carswell, & Weymann (1979):** *Nature* 279: 381-384. **Confirmed.** Historical description accurate.
- **Milgrom (1983):** *Astrophysical Journal* 270: 365-370. **Confirmed.**
- **Popper (1963):** *Conjectures and Refutations*. Routledge. **Confirmed.**
- **Deutsch (2011):** *The Beginning of Infinity*. Viking/Penguin. **Confirmed.**
- **Stegenga & Menon (2017):** Not cited in the paper itself (only in literature review). Confirmed as *Philosophy of Science* 84(3): 414-435.

---

## Historical Claims Checked

| Claim | Location | Verdict |
|-------|----------|---------|
| Maxwell's unification "in the 1860s" | 04-examples.md L59 | **Correct.** Maxwell's "A Dynamical Theory" read to Royal Society Dec 1864, published 1865. |
| Oersted's 1820 observation of compass deflection by current | 04-examples.md L61 | **Correct.** April 21, 1820 discovery. |
| Young's 1801 double-slit experiment | 04-examples.md L75 | **Correct.** Paper presented to Royal Society 1801. |
| Einstein's 1905 photoelectric effect | 04-examples.md L75 | **Correct.** |
| Compton scattering "1923" | 04-examples.md L75 | **Correct.** Published 1923 in Physical Review. |
| Twin Quasar discovered 1979 | 04-examples.md L43 | **Correct.** Walsh et al., Nature, 1979. |
| GW150914 as first direct detection, 6.9ms offset | 04-examples.md L51 | **Correct.** September 14, 2015 detection. |
| GW170817 glitch 1.1s before merger | 04-examples.md L53 | **Correct.** Confirmed by LIGO data release. |
| Mercury perihelion as old evidence for GTR | 02-the-gap.md L113 | **Correct.** Standard example in philosophy of science. |

---

## Faithfulness of Citation Characterizations

### Fitelson (2001)
The paper says Fitelson's analysis "is entirely *conditional*: given evidence items E1 and E2 and a probability model, what formal properties should independence satisfy? He never addresses how an agent *determines* that E1 and E2 are the right partition of evidence."

**Verdict: FAIR.** This is an accurate characterization. Fitelson's paper does take the evidence partition as given and works within that. The paper explicitly acknowledges "This is not a criticism of Fitelson's work."

### Moretti & Akiba
The paper presents them as arguing that "all major probabilistic measures of coherence... are sensitive to how beliefs are individuated."

**Verdict: FAIR.** This is an accurate summary of their main thesis, though the specific die-roll example and the direct quote need correction (see C1 and M3).

### Pearl (2009)
The paper characterizes Pearl as holding that causal assumptions must be inputs, not outputs. This is accurate.

**Verdict: FAIR**, but the specific quotes need correction (see C2 and M1).

### Senn (2009)
The paper says Senn "catalogues mechanisms of double-counting in meta-analysis."

**Verdict: FAIR.** Senn's paper does exactly this.

### Hurlbert (1984)
Aside from the misattribution of the Type I error result (C3), the characterization of pseudoreplication is accurate.

---

## Unattributed Claims That May Need Citations

1. **Section 2.3 on Critical Rationalism:** The description of how critical rationalists handle individuation uncertainty is reasonable but unsourced. Consider citing Popper (1963) or a specific passage from Deutsch (2011) for the claim that critical rationalism "can remain agnostic about individuation."

2. **Section 4.8 on wave-particle duality:** The claim that "quantum mechanics revealed that these six phenomena are... six manifestations of a single underlying quantum field behaviour" is a substantive physics claim that could benefit from a textbook citation.

3. **Section 5.2:** "Jaynes (2003), Howson and Urbach (2006), and the broader Bayesian epistemology program" are mentioned but not given full citations in the references for that section.

---

## Overall Assessment

The paper's citation practices are generally good. The majority of references are real, accurately located, and fairly characterized. The three CRITICAL issues are serious but fixable:

1. **Moretti & Akiba (C1):** Wrong year, volume, pages, and a fabricated page number for a "quote" that is actually a paraphrase. This is the most serious issue and could undermine credibility with reviewers.
2. **Pearl composite quote (C2):** A paraphrase from multiple passages presented in quotation marks. Fixable by removing quotes or finding the exact passage.
3. **Hurlbert misattribution (C3):** A statistical result attributed to the wrong paper. Fixable by adding Scariano & Davenport (1987).

All MODERATE and MINOR issues are straightforward corrections. Most CITATION_NEEDED markers can now be resolved with the information in this review.
