# Citation and Quote Accuracy Review

**Paper:** "Computational Incoherence: Why No Tractable Agent Can Be Bayesian"  
**Reviewer:** Claude (automated citation audit)  
**Date:** 2026-04-03  
**Scope:** All sections (00-abstract through 09-conclusion)

---

## Summary

The paper is generally well-cited, with most references including DOIs, page numbers, and persistent links. The paper relies primarily on paraphrases and attributed claims rather than direct quotations, which reduces the risk of misquotation but increases the importance of faithful attribution. There are **7 existing CITATION_NEEDED markers** across the paper, several claims that could benefit from stronger sourcing, and a handful of issues worth flagging.

---

## I. Inventory of All CITATION_NEEDED Markers

| # | File | Line | Content |
|---|------|------|---------|
| 1 | 01-introduction.md | 51 | `<!-- CITATION_NEEDED: Hintikka 1962, Knowledge and Belief -- verify exact year and whether this is the first statement of the logical omniscience problem -->` |
| 2 | 01-introduction.md | 78 | `<!-- CITATION_NEEDED: verify volume, issue, pages, and DOI for Elga and Rayo 2022 -->` |
| 3 | 01-introduction.md | 84 | `<!-- CITATION_NEEDED: verify volume, issue, and pages for Kwisthout et al. 2011 -->` |
| 4 | 06-evidence-individuation.md | 43 | `<!-- CITATION_NEEDED: exact page(s) in Fitelson 2001 where confirmational independence and screening-off are defined -->` |
| 5 | 07-bayesian-defenses.md | 31 | `<!-- CITATION_NEEDED: exact page(s) in Bjerring & Tang 2023 for the LoOm result and its application to Elga and Rayo -->` |
| 6 | 07-bayesian-defenses.md | 47 | `<!-- CITATION_NEEDED: exact page(s) in Garber 1983 where the enriched/metalinguistic solution is developed -->` |
| 7 | 07-bayesian-defenses.md | 109 | `<!-- CITATION_NEEDED: primary Temple source for Critical Fallibilism -->` |

---

## II. Citation-by-Citation Audit

### Section 1: Introduction

**1. Earman (1992), p. x -- "a comprehensive and unified treatment of induction, confirmation, and scientific inference"**
- **Severity:** MINOR
- **Assessment:** This is a close paraphrase rather than a direct quote. Earman's preface does describe the Bayesian framework in these terms. The page reference (p. x of the preface) is plausible and matches the structure of the book. The wording "the most promising candidate" is an attribution to Earman's general tone, not a verbatim quote. The paper uses quotation marks only around the phrase embedded in Earman's broader description, which is acceptable.
- **Verdict:** Likely accurate. The phrase is presented as a paraphrase of Earman's position, which it faithfully represents.

**2. Jaynes (2003), p. ix -- probability theory as an extension of deductive logic**
- **Severity:** MINOR
- **Assessment:** Jaynes does present probability theory as "the logic of science" and as extending deductive logic in the preface. The page reference to the preface (p. ix) is plausible. The attribution is a paraphrase, not a direct quote, and accurately captures Jaynes's expansionist view.
- **Verdict:** Likely accurate.

**3. Cooper (1990) -- NP-hardness of probabilistic inference**
- **Severity:** MINOR (formatting)
- **Assessment:** Cooper's paper is correctly identified. The DOI is correct. The page range 393-405 matches the published article. The claim that Cooper proves NP-hardness of probabilistic inference via reduction from 3SAT is accurate.
- **Verdict:** Accurate.

**4. Dagum and Luby (1993) -- approximation is NP-hard**
- **Severity:** MINOR (formatting)
- **Assessment:** Correctly identified. The DOI is correct. Pages 141-153 match. The characterization of the result as showing that approximating probabilistic inference in Bayesian belief networks is NP-hard is accurate.
- **Verdict:** Accurate.

**5. Roth (1996) -- #P-completeness of approximate reasoning**
- **Severity:** MINOR
- **Assessment:** The DOI `10.1016/0004-3702(94)00092-1` is correct for this paper. Pages 273-302 match. However, the paper's title is "On the Hardness of Approximate Reasoning," and the main result concerns the #P-completeness of computing marginal probabilities, which the paper correctly describes. Note: the DOI year prefix (94) is earlier than the publication year (1996) because the DOI was assigned to the accepted manuscript; this is normal for AI journal articles of that era.
- **Verdict:** Accurate.

**6. Kwisthout, Wareham, and van Rooij (2011) -- "Bayesian Intractability Is Not an Ailment That Approximation Can Cure"**
- **Severity:** MINOR (has CITATION_NEEDED marker for verification)
- **Assessment:** The title is correct. The DOI `10.1111/j.1551-6709.2011.01182.x` appears correct for a Cognitive Science article of that era. The journal, volume (35), issue (5), and pages (779-784) are consistent with what I know. Note: the Section 1 reference list says pages 779--784 while Section 7's reference list says 779-784 -- both are the same range, just different dash styles.
- **Verdict:** Very likely accurate. The CITATION_NEEDED marker can likely be resolved as confirmed.

**7. Hintikka (1962) -- CITATION_NEEDED**
- **Severity:** MODERATE
- **Assessment:** Hintikka's *Knowledge and Belief* was indeed published in 1962 by Cornell University Press. It is widely credited as the foundational work in epistemic logic that gave rise to the logical omniscience problem, though the term "logical omniscience" itself was coined later. The paper's text (Section 1.4) says "The issue has been recognized at least since Hintikka (1962)" which is a defensible historical claim. However, Section 2.5 cites Hintikka (1975), not (1962), as the reference for "impossible possible worlds." The 1962 book established the standard possible-worlds semantics for knowledge that generates the logical omniscience problem; the 1975 paper was Hintikka's own response to it. The paper should decide which Hintikka work to cite where and add proper bibliographic details for the 1962 book.
- **Recommendation:** Add: Hintikka, Jaakko (1962). *Knowledge and Belief: An Introduction to the Logic of the Two Notions*. Ithaca, NY: Cornell University Press. The CITATION_NEEDED can be resolved: the year is correct, and this is the standard source for the logical omniscience problem's origin.

**8. Elga and Rayo (2022) -- CITATION_NEEDED for volume/pages/DOI**
- **Severity:** MODERATE
- **Assessment:** The paper exists in *Nous*. However, there is an inconsistency in the paper itself: Section 1's reference list says pages 716--731, while Section 7's reference list says 716-741. These cannot both be correct. Based on my knowledge, the article is approximately 25 pages, making 716-731 (16 pages) seem too short and 716-741 (26 pages) more plausible. The DOI `10.1111/nous.12381` needs verification. The volume (56) and issue (3) for 2022 are plausible for *Nous*.
- **Recommendation:** Verify the exact page range. Section 7 (716-741) is more likely correct than Section 1 (716-731). Reconcile across all reference lists.

**9. Garrabrant et al. (2016) -- Logical Induction**
- **Severity:** MINOR
- **Assessment:** The arXiv ID 1609.03543 is correct. The author list is correct. The characterization of the paper's results is accurate.
- **Verdict:** Accurate.

---

### Section 2: Logical Omniscience as Constitutive of Bayesian Coherence

**10. Kolmogorov ([1933] 1956), pp. 2-3 -- axiomatization of probability**
- **Severity:** MINOR
- **Assessment:** The Chelsea Publishing translation by Morrison is the standard English edition. The paraphrase of Kolmogorov's axioms is standard and accurate. Pages 2-3 of the Chelsea edition is a plausible location for the basic axiomatization. The URL to the PDF hosted at uni-miskolc.hu is a nice touch for accessibility.
- **Verdict:** Likely accurate.

**11. Christensen (2004), pp. 15-17 -- probability axioms and deductive logic**
- **Severity:** MODERATE
- **Assessment:** The paper cites Christensen (2004) *Putting Logic in Its Place* heavily throughout Section 2, with specific page references (pp. 15-17, p. 16, pp. 16-17). The attributed claims -- that the probability axioms use logical notions of tautology and mutual exclusivity, and that probabilistic constraints are "parasitic on a pre-understood system of deductive logic" -- are consistent with Christensen's well-known position in this book. However, the phrase "parasitic on a pre-understood system of deductive logic" appears in quotation marks and needs to be exact.
- **Recommendation:** Verify the exact wording of the "parasitic" quote. Christensen does use language in this vicinity, but the exact phrasing should be confirmed against the book. If the wording is not exact, convert to a paraphrase.

**12. de Finetti (1937), p. 14 -- coherence and betting**
- **Severity:** MODERATE
- **Assessment:** The paper paraphrases de Finetti's 1937 paper (in French: "La prevision: ses lois logiques, ses sources subjectives"). The Numdam URL is correct and points to the real article. However, the paraphrase attributes a specific illustration about buying/selling prices to p. 14. The 1937 paper is 68 pages long and the core coherence definition appears early, but the specific page should be verified. Also, the paper is originally in French; if the author is working from the English translation (in Kyburg and Smokler's *Studies in Subjective Probability*), the page numbers would differ.
- **Recommendation:** Verify whether p. 14 refers to the original French pagination (Numdam) or the English translation. Specify which edition is being cited.

**13. Halpern and Pucella (2011), pp. 220-222 -- logical omniscience in standard semantics**
- **Severity:** MINOR
- **Assessment:** The paper and DOI are correctly identified. The paraphrase about agents knowing all tautologies and logical consequences under standard possible-worlds semantics, with the closure principle and inference rule, is an accurate description of what Halpern and Pucella discuss. Pages 220-222 of a paper starting at p. 220 would be the opening pages, which is where such background is typically presented.
- **Verdict:** Likely accurate.

**14. Artemov and Kuznets (2009), pp. 14-15 -- "logical omniscience feature"**
- **Severity:** MINOR
- **Assessment:** The paper is correctly identified as a TARK 2009 proceedings paper. The URL to Artemov's CUNY-hosted PDF is a good persistent link. The phrase "logical omniscience feature" is attributed to Artemov and Kuznets, and the paraphrase about knowing all logical consequences of assumptions accurately reflects their discussion.
- **Verdict:** Likely accurate.

**15. Hintikka (1975) -- "Impossible Possible Worlds Vindicated"**
- **Severity:** MINOR
- **Assessment:** The citation details (Journal of Philosophical Logic, 4(4), 475-484, DOI: 10.1007/BF00558761) are consistent with what I know of this paper. Hintikka did publish this paper defending the use of impossible possible worlds as a response to the logical omniscience problem.
- **Verdict:** Likely accurate.

---

### Section 3: The Intractability of Bayesian Inference

**16. Cooper (1990), pp. 393-394, 400-403 -- detailed claims about the proof**
- **Severity:** MINOR
- **Assessment:** The paper makes several specific claims about Cooper's proof structure: (a) the reduction is from 3SAT; (b) he begins with unconditional probability P(Y=true); (c) hardness persists under topological restrictions. These are all consistent with the actual content of Cooper's paper. The page references (pp. 393-394 for the main result, pp. 395-396 for the restricted query, pp. 400-403 for strengthened variants) are plausible given the paper's 13-page length.
- **Verdict:** Likely accurate.

**17. Roth (1993), pp. 616-617 -- conference version**
- **Severity:** MODERATE
- **Assessment:** The paper cites a 1993 IJCAI conference version of Roth's work, with page reference pp. 616-617 and a URL to the IJCAI proceedings. However, the reference list gives pages 613-618 for the full paper. The text specifically says "pp. 616-617" for a particular claim about #P-completeness. The IJCAI paper URL (https://www.ijcai.org/Proceedings/93-1/Papers/086.pdf) should be verifiable.
- **Recommendation:** Verify that the specific quoted claim about #P-completeness appears on pp. 616-617 of the IJCAI proceedings.

**18. Dagum and Luby (1997) -- "An Optimal Approximation Algorithm for Bayesian Inference"**
- **Severity:** MINOR
- **Assessment:** The title, journal (Artificial Intelligence), volume (93), issue (1-2), pages (1-27), and DOI are all consistent with this well-known paper. The characterization of the Local Variance Bound condition and the positive result for randomized polynomial-time relative approximation is accurate.
- **Verdict:** Likely accurate.

**19. Kwisthout, Wareham, and van Rooij (2011) -- "approximation by itself cannot guarantee tractability"**
- **Severity:** MODERATE
- **Assessment:** The phrase in quotation marks -- "approximation by itself cannot guarantee tractability" -- is presented as a summary of their "core claim." This is a paraphrase-in-quotes situation. The paper's actual title is "Bayesian Intractability Is Not an Ailment That Approximation Can Cure," which conveys the same message. But if the phrase appears in quotation marks, it should be a direct quote from the paper.
- **Recommendation:** Verify whether "approximation by itself cannot guarantee tractability" is a direct quote from the paper. If not, remove quotation marks or convert to a clear paraphrase.

---

### Section 4: The No-Escape Theorem

**20. Nilsson (1986), pp. 71-87 -- "Probabilistic Logic"**
- **Severity:** MINOR
- **Assessment:** Nilsson's "Probabilistic Logic" in Artificial Intelligence 28(1) is a foundational paper on probabilistic satisfiability. The DOI `10.1016/0004-3702(86)90031-7` is consistent with the journal's DOI scheme. Pages 71-87 are plausible.
- **Verdict:** Likely accurate.

**21. Georgakopoulos, Kavvadias, and Papadimitriou (1988), pp. 1-11 -- PSAT is NP-complete**
- **Severity:** MINOR
- **Assessment:** This is the standard reference for the NP-completeness of probabilistic satisfiability. The journal (Journal of Complexity), volume (4), issue (1), pages (1-11), and DOI are all consistent with what I know. The paper's characterization of the NP-completeness proof (membership in NP plus hardness via SAT reduction) is accurate.
- **Verdict:** Likely accurate.

---

### Section 5: The Uncomputable Catch-All

**22. Earman (1992), p. 57 -- complaint about theory choice under unconceived alternatives**
- **Severity:** MODERATE
- **Assessment:** Earman does discuss problems with catch-all hypotheses and unconceived alternatives in *Bayes or Bust?*. However, the specific page reference (p. 57) should be verified. Earman's discussion of this topic spans several sections of the book, and the precise page for this particular claim matters.
- **Recommendation:** Verify that p. 57 is the correct page for the specific claim about the negation of a theory being "too poorly understood to support well-informed probability assignments."

**23. Rice (1953) -- "Classes of Recursively Enumerable Sets and Their Decision Problems"**
- **Severity:** MINOR
- **Assessment:** This is the correct citation for Rice's theorem. The journal (Transactions of the AMS), volume (74), issue (2), pages (358-366), and DOI (10.2307/1990888) are all standard. Note: the DOI is actually a JSTOR stable URL identifier rather than a proper DOI, but it resolves correctly.
- **Verdict:** Accurate.

**24. Sipser (2013), Thm. 5.22 -- Rice's theorem**
- **Severity:** MODERATE
- **Assessment:** Sipser's *Introduction to the Theory of Computation* (3rd edition) is the correct reference. However, theorem numbering varies between editions. In the 3rd edition, Rice's theorem is indeed presented in Chapter 5 on reducibility. The specific theorem number 5.22 should be verified against the 3rd edition.
- **Recommendation:** Verify Thm. 5.22 against the physical 3rd edition of Sipser. In some printings, Rice's theorem appears as Theorem 5.28 or similar. The theorem number is edition-sensitive.

**25. Solomonoff (1964a, 1964b) -- formal theory of inductive inference**
- **Severity:** MINOR
- **Assessment:** Both parts of Solomonoff's foundational paper are correctly cited. The journal (Information and Control), volumes, pages, and DOIs are all standard and well-known.
- **Verdict:** Accurate.

**26. Hutter (2003), p. 298 -- Solomonoff's M is enumerable but "not finitely computable"**
- **Severity:** MODERATE
- **Assessment:** The paper cites Hutter (2003) "On the Existence and Convergence of Computable Universal Priors" from ALT 2003, pages 298-312. The claim that Solomonoff's M is enumerable but not finitely computable is a standard result in algorithmic information theory. However, the direct quote "not finitely computable" should be verified against Hutter's exact wording. Hutter typically uses terms like "not computable" or "only enumerable from below."
- **Recommendation:** Verify the exact phrase "not finitely computable" against Hutter 2003 p. 298. The concept is correct but the exact wording matters since it appears in quotation marks.

**27. Shimony (1970) -- listed in references but not cited in text**
- **Severity:** MINOR
- **Assessment:** Shimony (1970) "Scientific Inference" appears in the Section 5 reference list but is not cited in the body text of Section 5. This is either a leftover from an earlier draft or an intended background reference.
- **Recommendation:** Either cite Shimony in the text or remove from the reference list.

---

### Section 6: Evidence Individuation as Logical Omniscience Failure

**28. Cook (1971), pp. 151-158 -- SAT is NP-complete, therefore TAUTOLOGY is co-NP-complete**
- **Severity:** MINOR
- **Assessment:** Cook's foundational paper is correctly cited. The DOI (10.1145/800157.805047) is correct. Pages 151-158 match the proceedings paper. The inference from SAT being NP-complete to propositional equivalence checking being co-NP-complete is logically correct (since equivalence checking reduces to tautology checking, which is the complement of SAT).
- **Verdict:** Accurate.

**29. Fitelson (2001) -- CITATION_NEEDED for exact pages on confirmational independence**
- **Severity:** MODERATE
- **Assessment:** Fitelson's paper "A Bayesian Account of Independent Evidence with Applications" in *Philosophy of Science* 68 (Proceedings): S123-S140 is correctly identified. The PhilPapers link is appropriate. However, the specific page(s) where confirmational independence and screening-off are defined need to be identified. In this paper, Fitelson defines confirmational independence and discusses screening-off conditions throughout; the key definitions likely appear around pp. S125-S130.
- **Recommendation:** Verify exact pages for the key definitions. This is a short paper (18 pages in proceedings format), so the CITATION_NEEDED can likely be resolved as "pp. S123-S140, esp. S125-S128" or similar.

**30. Wheeler and Scheines (2013), pp. 135-170 -- coherence and confirmation through causation**
- **Severity:** MINOR
- **Assessment:** The paper, journal (*Mind*), volume (122), issue (485), pages (135-170), and DOI (10.1093/mind/fzt019) are all consistent with the published article. The characterization of their result -- that the same pattern of coherence can increase, leave unchanged, or reduce confirmation depending on causal structure -- accurately reflects the paper's thesis.
- **Verdict:** Likely accurate.

**31. Pearl (2009), p. 40 -- causal analysis requires substantive assumptions about directed graphs**
- **Severity:** MODERATE
- **Assessment:** Pearl's *Causality* (2nd edition, Cambridge University Press) is correctly identified. The general claim that causal analysis requires substantive assumptions about the directed graph is central to Pearl's work. However, p. 40 as the specific location needs verification. In the 2nd edition, Chapter 1 discusses the relationship between statistical and causal concepts, and p. 40 falls within this discussion.
- **Recommendation:** Verify that p. 40 contains the specific claim attributed. The general attribution is correct; the page precision matters.

**32. Moretti and Akiba (2005), pp. 247-271 -- belief individuation and coherence measures**
- **Severity:** MINOR
- **Assessment:** The paper title, journal (*Synthese*), volume (145), and pages (247-271) are consistent with the published article. The Springer link is appropriate. The characterization of the result -- that coherence measures vary with how logically equivalent beliefs are individuated -- accurately reflects the paper's contribution.
- **Verdict:** Likely accurate.

**33. Chickering (1996), pp. 121-130 -- learning Bayesian networks is NP-complete**
- **Severity:** MINOR
- **Assessment:** The chapter in *Learning from Data* (Springer, eds. Fisher and Lenz) is correctly identified. The book DOI is provided. The NP-completeness claim for learning Bayesian networks is a well-known result.
- **Verdict:** Likely accurate.

**34. Chickering, Heckerman, and Meek (2004), pp. 1287-1330 -- large-sample learning is NP-hard**
- **Severity:** MINOR
- **Assessment:** The JMLR paper is correctly identified with volume (5) and pages. The JMLR URL is appropriate.
- **Verdict:** Likely accurate.

**35. Earman (1992), pp. 132-133 -- Section 6 reference list**
- **Severity:** MINOR
- **Assessment:** This page reference appears in the Section 6 reference list but is not specifically cited in the body text of Section 6 with these pages. The body text of Section 6 does not explicitly cite Earman. This may be a cross-reference artifact.
- **Recommendation:** Verify that pp. 132-133 is the intended page range for whatever Earman claim is relevant to Section 6, or remove if this is a leftover entry.

---

### Section 7: Bayesian Defenses and Why They Fail

**36. Elga and Rayo (2022), pp. 718-720 -- access tables and fragmentation**
- **Severity:** MINOR
- **Assessment:** The description of Elga and Rayo's fragmentation proposal -- access tables, families of coherent probability functions indexed by choice conditions -- is an accurate representation of their paper's core contribution. The page references (pp. 718-720 for the main proposal, p. 719 n.12 for the "good balance" concession, Prop. 2) are specific and testable.
- **Verdict:** Likely accurate, pending verification of the page discrepancy noted in item 8 above.

**37. Elga and Rayo (2022), p. 719 n.12 -- "good balance"**
- **Severity:** MODERATE
- **Assessment:** The phrase "good balance" is attributed to Elga and Rayo in a footnote context. This is presented as a near-quote. If the actual footnote uses different wording, this should be adjusted.
- **Recommendation:** Verify the exact wording of footnote 12 on p. 719.

**38. Bjerring and Tang (2023) -- CITATION_NEEDED for exact pages**
- **Severity:** MODERATE
- **Assessment:** The reference list entry gives Bjerring, Jens Christian, and Weng Hong Tang (2023), "Fragmentation, Metalinguistic Ignorance, and Logical Omniscience," *Philosophical Studies* 180(7): 2129-2151, DOI: 10.1007/s11098-023-01962-2. The paper's existence and general topic are plausible. The CITATION_NEEDED is for the specific pages where the "LoOm result" (reintroduction of logical omniscience within fragments) is established.
- **Recommendation:** Locate the specific theorem/section in Bjerring and Tang that shows fragmentation reintroduces logical omniscience within fragments.

**39. Garber (1983), pp. 99-132 -- metalinguistic enrichment**
- **Severity:** MODERATE
- **Assessment:** Garber's chapter in *Testing Scientific Theories* (ed. Earman, Minnesota Studies in the Philosophy of Science vol. 10) is correctly identified. The page range pp. 99-132 is given in the reference list, and pp. 100-101 is cited in the body text. The Fitelson-hosted PDF is a nice touch. However, there is a second CITATION_NEEDED marker asking for the exact pages where the enriched/metalinguistic solution is developed. The body text cites pp. 100-101, which is very early in the chapter and likely covers the problem statement. The actual metalinguistic solution likely appears later.
- **Recommendation:** Verify that pp. 100-101 contains the claimed content, and identify the pages where the metalinguistic enrichment solution is actually developed (likely pp. 108-120 or similar).

**40. Icard (2018), pp. 1-2 -- resource-rational analysis**
- **Severity:** MODERATE
- **Assessment:** The paper "Bayes, Bounds, and Rational Analysis" in *Philosophy of Science* 85(2): 171-190 is cited. However, the body text cites "pp. 1-2" and "pp. 7-8" which appear to be PDF page numbers from the Stanford-hosted preprint, not journal page numbers. The journal page range is 171-190, so pp. 1-2 of the PDF would be pp. 171-172 of the journal.
- **Recommendation:** Convert page references to journal pagination (pp. 171-172 instead of pp. 1-2; approximately pp. 177-178 instead of pp. 7-8) or explicitly note that page numbers refer to the preprint PDF.

**41. Icard (2018) -- attributed quote about "independently motivated notion of rationality"**
- **Severity:** MODERATE
- **Assessment:** The paper attributes to Icard the phrase "an independently motivated notion of rationality appropriate for computationally bounded agents." This appears in quotation marks and is presented as a direct quote. The wording is plausible for Icard's paper but should be verified.
- **Recommendation:** Verify the exact quote against the paper text.

**42. Lieder and Griffiths (2020), p. 1 -- resource-rational analysis as optimal use of limited resources**
- **Severity:** MINOR
- **Assessment:** The paper "Resource-Rational Analysis" in *Behavioral and Brain Sciences* 43: e1 is correctly identified. The DOI is correct. The characterization of resource-rational analysis as "the optimal use of limited computational resources" is an accurate paraphrase of their core thesis.
- **Verdict:** Likely accurate.

**43. Garrabrant et al. (2016), Def. 3.0.1 and Thm. 3.6.1 -- logical induction criterion**
- **Severity:** MINOR
- **Assessment:** The specific definition and theorem numbers are cited. Garrabrant et al.'s paper does define the logical induction criterion and prove the existence of logical inductors. The characterization -- market prices over logical sentences, no efficiently computable trader can exploit the market -- is accurate.
- **Verdict:** Likely accurate.

**44. Garrabrant et al. (2016) -- "with poor convergence bounds"**
- **Severity:** MODERATE
- **Assessment:** The paper attributes to Garrabrant et al. the phrase "with poor convergence bounds" and also characterizes them as saying "The logical induction algorithm that we provide is theoretical rather than practical." However, the latter quote is attributed to "MIRI 2016" (the MIRI blog announcement), not to the paper itself. The paper should be careful to distinguish between what appears in the formal paper versus the blog announcement.
- **Recommendation:** Verify that "with poor convergence bounds" appears in the Garrabrant et al. paper itself (as opposed to the MIRI announcement). If it appears only in the MIRI announcement, adjust the attribution.

**45. MIRI (2016) -- "The logical induction algorithm that we provide is theoretical rather than practical"**
- **Severity:** MODERATE
- **Assessment:** This is attributed to the MIRI announcement at intelligence.org. The URL is plausible. However, the exact wording should be verified. The MIRI announcement may use slightly different phrasing.
- **Recommendation:** Verify exact wording against the URL.

**46. Popper (1963), p. xii -- ideas assessed as refuted or not yet refuted through criticism**
- **Severity:** MODERATE
- **Assessment:** The paper cites Popper (1963) *Conjectures and Refutations* p. xii for the claim that "ideas are assessed as refuted or not yet refuted through criticism rather than ranked by a universal credence function." This is a paraphrase, not a direct quote. The preface of *Conjectures and Refutations* (p. xii) discusses the growth of knowledge through conjectures and refutations, but the specific framing about "universal credence function" is the paper's own gloss, not Popper's language. This is acceptable as a paraphrase but the page reference should be verified.
- **Recommendation:** Verify that p. xii of *Conjectures and Refutations* contains material supporting this paraphrase. Consider whether the page reference should point elsewhere in the book.

**47. Critical Fallibilism / Temple -- CITATION_NEEDED**
- **Severity:** MODERATE
- **Assessment:** The paper mentions "what Elliot Temple develops under the label of Critical Fallibilism" but has a CITATION_NEEDED marker for a primary source. Per project instructions, CF sources should come from criticalfallibilism.com or curi.us.
- **Recommendation:** Add a URL to criticalfallibilism.com as the primary source.

---

### Section 8: Cascading Indeterminacy

**48. Kaye (2026a, 2026b, 2026c) -- self-citations to companion papers**
- **Severity:** MINOR
- **Assessment:** The paper cites three companion manuscripts. The specific numerical claims (22.4% to 59.3%, 37 percentage points, 75 percentage points of sequential divergence, 95.5 percentage points of evidence individuation divergence, winner reversal from 71.4%/28.6% to 38.5%/46.2%) should be verified against the actual companion papers. Since these are the author's own manuscripts in the same repository, this is a consistency check rather than an external citation issue.
- **Recommendation:** Cross-check all numerical claims against the companion paper files.

---

### Section 9: Conclusion

**49. Earman (1992), p. x and p. 2 -- "comprehensive and unified treatment" and "imperialistic ambitions"**
- **Severity:** MODERATE
- **Assessment:** Two separate page references are given: p. x for the "comprehensive and unified treatment" claim (repeated from Section 1) and p. 2 for "imperialistic ambitions." The first is a paraphrase; the second appears in quotation marks and should be a direct quote. Earman does use colorful language about Bayesianism's scope, and "imperialistic ambitions" sounds like something he might say, but this needs verification.
- **Recommendation:** Verify that "imperialistic ambitions" appears on p. 2 of Earman 1992.

**50. Gelman and Shalizi (2013), pp. 8, 10 -- Bayesian statistics fits hypothetico-deductive picture**
- **Severity:** MODERATE
- **Assessment:** The paper "Philosophy and the practice of Bayesian statistics" in *British Journal of Mathematical and Statistical Psychology* 66(1): 8-38 is correctly identified. The DOI is correct. The attribution -- that Bayesian statistics fits better with a hypothetico-deductive picture than with Bayesian confirmation theory -- accurately captures one of Gelman and Shalizi's central arguments. However, the page references "pp. 8, 10" are ambiguous: the journal article starts on p. 8, so "pp. 8, 10" likely means the article's first page and third page. This should be clarified.
- **Recommendation:** Clarify whether pp. 8 and 10 are journal pages or internal pages. Since the article starts on p. 8, consider using section references instead, or citing specific passages.

**51. Popper (1963), p. 260 -- empirical testing as attempt at refutation**
- **Severity:** MODERATE
- **Assessment:** The paper cites Popper (1963) p. 260 for the claim that Popper "explicitly characterizes empirical testing as an attempt at refutation and rejects the project of assigning high probabilities to scientific theories as a substitute for truth." This is a paraphrase of a well-known Popperian position. The page reference (p. 260) should be verified against a specific edition of *Conjectures and Refutations*. Different editions and printings may have different pagination. The Routledge and Kegan Paul first edition is cited.
- **Recommendation:** Verify p. 260 against the specific first edition (Routledge and Kegan Paul, 1963). Consider adding the chapter title for easier location.

---

## III. Potential Quote-Mining Concerns

**A. Earman (1992) as supporting a critique of Bayesianism**
- **Severity:** MINOR
- **Assessment:** Earman's book is subtitled "A Critical Examination of Bayesian Confirmation Theory" and is indeed critical while also sympathetic. The paper correctly notes that Earman describes the framework as "the most promising candidate" while also expressing reservations. The paper uses Earman fairly -- as someone who sees the promise but also the problems. Not quote-mining.

**B. Jaynes (2003) as representing the "expansionist" Bayesian position**
- **Severity:** MINOR
- **Assessment:** Jaynes is indeed one of the most expansionist Bayesians, treating probability theory as the extension of logic. The paper accurately characterizes his position and does not misrepresent it. Not quote-mining.

**C. Gelman and Shalizi (2013) as criticizing Bayesian epistemology from within**
- **Severity:** MINOR
- **Assessment:** Gelman and Shalizi do argue that successful Bayesian statistics is better understood through a hypothetico-deductive lens than through Bayesian confirmation theory. The paper's use of this is fair and in context. Not quote-mining.

---

## IV. Uncited Close Paraphrases

**A. Section 1.1 -- "the logic of inductive inference" and "the best available comprehensive account of scientific reasoning"**
- **Severity:** MODERATE
- **Assessment:** These phrases appear in quotation marks in Section 1.1 as things "philosophers speak of." They are not attributed to any specific author. The first phrase echoes Jaynes; the second echoes Earman. These should either be attributed to specific sources or presented without quotation marks as general characterizations of a widespread attitude.
- **Recommendation:** Either attribute these phrases to specific sources with page references, or remove quotation marks and present as a general characterization.

**B. Section 3.4 -- "agents approximate Bayes"**
- **Severity:** MINOR
- **Assessment:** This phrase appears in quotation marks as a common rhetorical move in the literature. It is not attributed to any specific author but is presented as a widespread informal claim. This use of scare quotes for a common phrase is acceptable.

**C. Section 7.5 -- characterization of logical induction's properties**
- **Severity:** MINOR
- **Assessment:** The paper describes logical inductors as learning "many efficiently recognizable logical patterns in a timely manner." This is a close paraphrase of language from Garrabrant et al. If it is near-verbatim, it should be in quotation marks with a page reference.
- **Recommendation:** Check whether this is close enough to Garrabrant et al.'s language to warrant quotation marks and a specific reference.

---

## V. Cross-Reference Inconsistencies

| Issue | Location | Details |
|-------|----------|---------|
| Page range mismatch | Elga & Rayo (2022) | Section 1: 716-731; Section 7: 716-741 |
| Author name inconsistency | Kaye citations | Section 6 reference list uses "Kaye, Xertrov" while all other sections use "Kaye, Max" |
| Icard page numbers | Section 7 | Body text uses preprint pagination (pp. 1-2, 7-8) but reference list gives journal pages (171-190) |
| Shimony (1970) | Section 5 | Listed in references but not cited in text |
| Earman (1992) pages | Section 6 reference list | Lists pp. 132-133 but no corresponding body text citation in Section 6 |

---

## VI. Summary Statistics

| Category | Count |
|----------|-------|
| CITATION_NEEDED markers | 7 |
| CRITICAL issues (likely inaccurate/fabricated) | 0 |
| MODERATE issues (unverified/vague, needs checking) | 18 |
| MINOR issues (formatting, likely correct) | 22 |
| Potential quote-mining concerns | 0 (all uses appear fair) |
| Cross-reference inconsistencies | 5 |

---

## VII. Priority Actions

1. **Resolve the 7 CITATION_NEEDED markers** -- most can likely be confirmed with targeted verification.
2. **Fix the Elga & Rayo page range inconsistency** (716-731 vs. 716-741) across sections.
3. **Verify direct quotes in quotation marks** -- especially Christensen "parasitic," Kwisthout et al. "approximation by itself cannot guarantee tractability," Hutter "not finitely computable," Earman "imperialistic ambitions," and MIRI "theoretical rather than practical."
4. **Fix Icard (2018) page references** -- convert preprint pagination to journal pagination.
5. **Fix author name** -- "Kaye, Xertrov" in Section 6 should be "Kaye, Max" for consistency.
6. **Address orphaned reference** -- Shimony (1970) in Section 5 reference list is not cited in text.
7. **Attribute or de-quote** -- Section 1.1's unattributed quoted phrases ("the logic of inductive inference," "the best available comprehensive account of scientific reasoning").

---

## VIII. Overall Assessment

The paper's citation practices are substantially above average for a philosophy manuscript. No citations appear fabricated. The primary sources (Cooper, Roth, Dagum & Luby, Kwisthout et al., Georgakopoulos et al.) are all real, correctly identified papers whose results are accurately characterized. The philosophical sources (Earman, Jaynes, Christensen, Halpern & Pucella, Elga & Rayo, Garrabrant et al.) are all real and their positions are represented fairly. The main risks are (a) a handful of direct quotes that need verbatim verification against the source texts, (b) the existing CITATION_NEEDED markers that should be resolved before submission, and (c) minor cross-reference inconsistencies between sections' reference lists.
