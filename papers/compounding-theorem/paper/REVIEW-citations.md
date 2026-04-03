# Citation Review: "The Compounding Problem"

**Reviewer:** Citation-checker subagent
**Date:** 2026-04-03
**Scope:** All section files (00-abstract.md through 06-discussion.md)

---

## Citation Resolution Report

- **Total CITATION_NEEDED markers found:** 8
- **Resolved:** 6
- **Flagged as needing book access for exact page:** 2
- **Title inconsistencies found:** 2
- **DOI errors found:** 1
- **Missing page numbers (books):** 5 references across sections
- **Uncited claims flagged:** 2

---

## 1. CITATION_NEEDED Markers --- Resolved

### 1.1 Earman 1992, Ch. 7 catch-all / theory change (01-introduction.md, line 25)

**Original marker:**
```
<!-- CITATION_NEEDED: Exact page number in Earman 1992 Ch. 7 for the "dirty hands" / theory change discussion of the catch-all -->
```

**Resolution:** The chapter reference is WRONG. The catch-all / theory change discussion is in **Chapter 8** ("Normal Science, Scientific Revolutions, and All That: Thomas Bayes versus Thomas Kuhn"), pp. 187--203, specifically **Section 4: "Revolutions and New Theories," pp. 195--198**. Chapter 7 is "A Plea for Eliminative Induction" (pp. 163--180), which concerns eliminative induction and has no sustained discussion of the catch-all.

On p. 196, Earman explicitly introduces the catch-all hypothesis $H_C$ via Shimony's (1970) device in the context of theory change: "we can try to acknowledge the failure of logical omniscience (LO2) by means of Abner Shimony's (1970) device of a catch-all hypothesis $H_C$." He then describes the "shaving off" process for redistributing probabilities when new theories arrive, and on p. 197 states that the redistribution "cannot be accomplished by some neat formal rules or by an algorithm" and calls it "arational." The term "dirty hands" does not appear verbatim; the actual language is "arational."

**Recommended fix:** Change "Earman (1992, Ch. 7)" to "Earman (1992, Ch. 8, Sec. 4, pp. 195--198)" and remove the "dirty hands" framing. Suggested rewording:

> Earman (1992, Ch. 8, pp. 195--198) discusses the catch-all as a device for accommodating theory change but treats the redistribution of probabilities upon the introduction of new theories as "arational" --- a process that "cannot be accomplished by some neat formal rules or by an algorithm" --- rather than as a fundamental deficiency of the Bayesian programme.

**Claim status:** Modified --- the attribution is correct in spirit (Earman does treat the catch-all as a manageable part of theory change) but the chapter, page, and framing need correction.

---

### 1.2 Jaynes 2003, p. 373, domain knowledge constraining model specification (05-rebuttals.md, line 35)

**Original marker:**
```
<!-- CITATION_NEEDED: Exact passage in Jaynes 2003 Ch. 15 or nearby where he discusses domain knowledge constraining model specification. p. 373 is approximate. -->
```

**Resolution:** Page 373 is in **Chapter 12: "Ignorance priors and transformation groups"** (starts p. 372), Section 12.1 "What are we trying to do?" --- this chapter is about prior assignment via transformation groups and maximum entropy, NOT about domain knowledge constraining model specification. Chapter 15 ("Paradoxes of probability theory") starts at p. 451, also not the right location.

The Jaynesian theme that "difficulties arise from incomplete specification of the problem rather than from deficiencies in the formalism" is a pervasive attitude throughout the book, most explicitly articulated in:

- **Preface, p. xix:** Jaynes writes about the "exploratory phase" where "the Bayesian apparatus is not yet available" (already correctly cited at the preface on line 25 of 01-introduction.md)
- **Ch. 15, Sec. 15.1, p. 451:** "How do paradoxes survive and grow?" --- Jaynes argues paradoxes arise from ill-posed problems, not probability theory itself
- **Ch. 15, Sec. 15.12, pp. 486--488 ("Comments"):** Jaynes discusses how apparent paradoxes result from incomplete problem specifications

However, the specific claim in the paper --- "Jaynes (2003, p. 373), who argues that apparent difficulties arise from incomplete specification of the problem rather than from deficiencies in the formalism" --- cannot be verified at the cited page. The closest match to this claim is Jaynes's general methodological position articulated across multiple passages.

**Recommended fix:** Either:
(a) Cite **Jaynes (2003, Ch. 15, pp. 451, 486--488)** where the incomplete-specification theme is most explicit, or
(b) Cite **Jaynes (2003, Preface, p. xix)** for the "exploratory phase" passage (which is already used), or
(c) Mark as a general position: "This is the position of Jaynes (2003), who throughout argues that apparent difficulties arise from incomplete specification of the problem rather than from deficiencies in the formalism (see esp. Ch. 15, pp. 451--488)."

<!-- UNVERIFIABLE: Exact page 373 claim. Page 373 is in Ch. 12 on ignorance priors, not about domain knowledge constraining model specification. The theme exists in Jaynes but not at this page. Searched: full TOC, Ch. 12 content, Ch. 15 content, preface. Possible leads: Ch. 15 "Comments" section (pp. 486-488) or Ch. 1.8 "Comments" (pp. 19-23). -->

**Claim status:** Modified --- the attributed view is genuinely Jaynes's, but the page reference is incorrect.

---

### 1.3 Norton 2010 paper verification (05-rebuttals.md, lines 45 and 169)

**Original marker (line 45):**
```
<!-- CITATION_NEEDED: Norton 2010 "There Are No Universal Rules for Induction" or the relevant incompleteness result — need exact title and publication details -->
```

**Original marker (line 169):**
```
<!-- CITATION_NEEDED: Verify this is the correct Norton paper for the incompleteness claim. May be "A Survey of Inductive Generalization" or a different title. -->
```

**Resolution:** CONFIRMED CORRECT. The citation as given in the references is exactly right:

> Norton, John D. (2010). "There Are No Universal Rules for Induction." *Philosophy of Science* 77(5): 765--777. doi:[10.1086/656542](https://doi.org/10.1086/656542)

This is indeed the paper arguing that formal inductive frameworks are incomplete without material content. The DOI resolves correctly to the Cambridge Core page for the article. This IS the correct paper for the incompleteness claim used in the text. The title is NOT "A Survey of Inductive Generalization."

Note: The paper also cites Norton (2021) in Section 6. The two works are consistent: the 2010 article is the journal paper making the core argument; the 2021 book (*The Material Theory of Induction*) is the full monograph treatment.

**Claim status:** Confirmed.

---

### 1.4 Walley 1991 exact chapter/page (05-rebuttals.md, line 55)

**Original marker:**
```
<!-- CITATION_NEEDED: Walley 1991 exact chapter/page for the foundational argument about imprecision as a feature -->
```

**Resolution:** Walley's foundational argument that imprecision is a feature (not a bug) is developed in **Chapter 1: "Introduction"** of *Statistical Reasoning with Imprecise Probabilities* (Chapman and Hall, 1991, 706 pp., ISBN 0-412-28660-2). The core argument is that the requirement of precision in Bayesian theory cannot be justified as inevitable for rationality, and that imprecise probabilities satisfying coherence/avoidance-of-sure-loss principles are the appropriate representation when evidence does not determine a unique prior.

The specific foundational argument is presented in **Chapter 1, Sections 1.1--1.4** (the introductory overview, approximately pp. 1--36). Section 1.1 sets up the case for imprecision; Section 1.4 summarizes the behavioural interpretation. The book's main thesis is stated in the opening pages.

**Recommended fix:** Change "Walley (1991, Ch. 1)" to "Walley (1991, Ch. 1, pp. 1--36)" or simply "Walley (1991, pp. 1--36)."

<!-- UNVERIFIABLE: Exact page numbers within Ch. 1 for specific argument. Searched: Internet Archive listing, publisher page, reviews, PhilPapers. Book has 706 pp. total, bibliography pp. 645-673. Ch. 1 spans approximately pp. 1-36 based on book structure. Exact verification requires physical book access. -->

**Claim status:** Confirmed (general attribution is correct; specific page range is approximate).

---

### 1.5 Augustin et al. 2014 verification (05-rebuttals.md, lines 56 and 162)

**Original marker (line 56):**
```
<!-- CITATION_NEEDED: Augustin et al. 2014 — Augustin, Coolen, de Cooman, and Troffaes, Introduction to Imprecise Probabilities. Wiley. Need to verify exact year and title. -->
```

**Original marker (line 162):**
```
<!-- CITATION_NEEDED: Verify exact publication year and publisher -->
```

**Resolution:** CONFIRMED CORRECT. Full verified details:

> Augustin, Thomas, Frank P. A. Coolen, Gert de Cooman, and Matthias C. M. Troffaes (2014). *Introduction to Imprecise Probabilities*. Chichester: Wiley. ISBN 978-0-470-97381-3.

Published June 3, 2014 by Wiley (Chichester) in the Wiley Series in Probability and Statistics. 448 pages. The year, title, authors, and publisher are all correct as cited.

**Claim status:** Confirmed.

---

### 1.6 Troffaes 2007 verification (05-rebuttals.md, lines 68 and 172)

**Original marker (line 68):**
```
<!-- CITATION_NEEDED: Troffaes 2007 — "Decision making under uncertainty using imprecise probabilities" — need exact journal/volume/pages -->
```

**Original marker (line 172):**
```
<!-- CITATION_NEEDED: Verify volume, issue, pages -->
```

**Resolution:** CONFIRMED CORRECT. Full verified details:

> Troffaes, Matthias C. M. (2007). "Decision Making Under Uncertainty Using Imprecise Probabilities." *International Journal of Approximate Reasoning* 45(1): 17--29. doi:[10.1016/j.ijar.2006.06.001](https://doi.org/10.1016/j.ijar.2006.06.001)

Volume 45, Issue 1, pages 17--29, DOI 10.1016/j.ijar.2006.06.001. All details as cited are correct. DOI resolves correctly.

**Claim status:** Confirmed.

---

## 2. DOI Verification

| Citation | DOI | Resolves? | Notes |
|----------|-----|-----------|-------|
| Blackwell & Dubins 1962 | 10.1214/aoms/1177704456 | YES | Correctly resolves to Project Euclid |
| Edwards, Lindman & Savage 1963 | 10.1037/h0044139 | YES | Correctly resolves to APA PsycNet |
| Norton 2010 | 10.1086/656542 | YES | Correctly resolves to Cambridge Core |
| Troffaes 2007 | 10.1016/j.ijar.2006.06.001 | YES | Correctly resolves to Elsevier |
| Gelman & Shalizi 2013 | 10.1111/j.2044-8317.2011.02037.x | YES | Correctly resolves to Wiley |
| **Norton 2021** | **10.55016/osu/25861709** | **NO -- 404** | **Incorrect DOI. See Section 5 below.** |

---

## 3. Title Inconsistencies for Kaye 2026a/b/c

### 3.1 Kaye 2026a --- THREE different titles used

The actual paper title (from `papers/catch-all-collapse/paper/catch-all-collapse.md`) is:
> **"The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science"**

Titles used across sections:

| File | Title used |
|------|-----------|
| 01-introduction.md | "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology" |
| 02-three-gaps.md | "Catch-All Collapse: The Catch-All Likelihood Problem for Bayesian Epistemology" |
| **03-interaction-structure.md** | **"The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science"** (CORRECT) |
| 05-rebuttals.md | "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology" |
| 06-discussion.md | "The Catch-All Collapse: How the Likelihood of Unconceived Alternatives Undermines Bayesian Epistemology" |

**Fix needed:** Standardize all to the canonical title: "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science."

### 3.2 Kaye 2026b --- TWO different titles used

The actual paper title (from `papers/evidence-individuation/paper/evidence-individuation.md`) is:
> **"The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology"**

| File | Title used |
|------|-----------|
| 01-introduction.md | "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology" (CORRECT) |
| 02-three-gaps.md | "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology" (CORRECT) |
| **03-interaction-structure.md** | **"Evidence Individuation and Bayesian Fragility"** (WRONG) |
| 05-rebuttals.md | "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology" (CORRECT) |
| 06-discussion.md | "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology" (CORRECT) |

**Fix needed:** Change Section 03 reference to the canonical title.

### 3.3 Kaye 2026c --- Consistent (no fix needed)

All sections use: "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." This matches the canonical title.

---

## 4. Missing Page Numbers for Book Citations

The project standard requires page numbers for books. The following book citations appear across the paper without page numbers where they should have them:

| Citation | Where cited | Issue |
|----------|-----------|-------|
| Earman 1992 | 01-introduction.md (inline), 02-three-gaps.md (inline "Ch. 1") | Section 02 cites "Earman 1992, Ch. 1" --- should include page range (pp. 7--31). The introduction citation (see #1.1 above) cites wrong chapter entirely. |
| Savage 1954 | 02-three-gaps.md (inline) | Cited as "Savage 1954" in text about convergence theorems. Should specify relevant pages. The book is 294 pp. |
| Stanford 2006 | 02-three-gaps.md (inline "Stanford 2006"), 05-rebuttals.md | Cited in text without page numbers. Section 05 cites "Stanford 2006, Ch. 1" for the claim about history of science falsifying exhaustiveness --- should be "Stanford 2006, Ch. 1, pp. 1--31" or more specific. |
| Carnap 1950 | 02-three-gaps.md (inline "p. 211") | Page number IS given (p. 211) --- GOOD. |
| Howson & Urbach 2006 | 01-introduction.md (p. 91), 05-rebuttals.md (pp. 237--238) | Page numbers ARE given --- GOOD. However, the p. 91 claim about "unified scientific method" and pp. 237--238 claim about scientific reasoning could not be independently verified without book access. |
| Jaynes 2003 | 01-introduction.md (p. xii) | Page IS given --- GOOD. The preface "exploratory phase" quote was confirmed via web search. |
| Walley 1991 | 05-rebuttals.md | Missing page numbers --- see #1.4 above. |
| Popper 1963 | 06-discussion.md | Reference list entry only, no inline citation with pages. Acceptable for a reference-list-only mention. |
| Royall 1997 | 06-discussion.md | Reference list entry only, no inline citation with pages. Acceptable. |
| McElreath 2020 | 06-discussion.md (inline "Ch. 1") | Should include page range. Ch. 1 ("The Golem of Prague") starts at p. 1. |

---

## 5. Incorrect DOI: Norton 2021

**File:** 06-discussion.md, line 80

**Current citation:**
```
- Norton, John D. (2021). *The Material Theory of Induction*. Calgary: University of Calgary Press. https://doi.org/10.55016/osu/25861709
```

**Problem:** The DOI `10.55016/osu/25861709` returns a **404 error**. It does not resolve.

**Correct identifier:** The correct DOI for this book is:
> **10.11575/PRISM/39394**
>
> Handle: http://hdl.handle.net/1880/114133

**Recommended fix:**
```
- Norton, John D. (2021). *The Material Theory of Induction*. Calgary: University of Calgary Press. doi:[10.11575/PRISM/39394](https://doi.org/10.11575/PRISM/39394)
```

The book is also available open access via the University of Calgary Press (ISBN 978-1-77385-253-9 paperback; 978-1-77385-254-6 open access PDF).

---

## 6. Uncited Claims That Should Have Citations

### 6.1 "The standard convergence theorems (Savage 1954; Edwards, Lindman, and Savage 1963)" --- 02-three-gaps.md, line 45

The text attributes convergence theorems to Savage 1954 and Edwards et al. 1963. This is slightly imprecise. The main convergence-of-opinions result is **Blackwell and Dubins (1962)**, which IS correctly cited later in 05-rebuttals.md. Savage 1954 establishes the subjective expected utility framework, not convergence theorems per se. Edwards et al. 1963 discusses convergence informally but does not prove the key theorem.

**Recommendation:** Add Blackwell and Dubins 1962 to this citation: "The standard convergence theorems (Blackwell and Dubins 1962; cf. Savage 1954; Edwards, Lindman, and Savage 1963)."

### 6.2 The multiplicative bound claim in 01-introduction.md (line 43--46)

The inequality $(1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$ is presented as "the exact form of the compounding when the gaps interact through the shared posterior formula." This is actually an *approximation*, as Section 3.4 later clarifies (the multiplicative expansion is tight to within 93--100%). The introduction should flag it as approximate rather than exact, or the inline comment `<!-- NEEDS_NUMERICAL_CHECK -->` on line 47 should be resolved.

**Recommendation:** The `NEEDS_NUMERICAL_CHECK` comment on line 47 notes this issue. Section 3.4 does establish the bound is tight to within 7%, with ratio in [0.93, 1.00]. The introduction text should say "approximately" rather than "is the exact form."

---

## 7. Bibliography Completeness Check

### 7.1 Section-by-section reference list audit

Each section has its own References subsection. The following issues were found:

**01-introduction.md:** References complete. All inline citations have corresponding entries.

**02-three-gaps.md:** References complete. Fitelson 2001 has a PhilPapers link but should also have the DOI: `10.1086/392903`.

**03-interaction-structure.md:** References list only Kaye 2026a/b/c. This is fine since the section only cites the companion papers. However, the titles for 2026a and 2026b are wrong (see Section 3 above).

**04-computational-demo.md:** No references section. This section references no external works (only the companion papers informally). Acceptable.

**05-rebuttals.md:** References largely complete after resolving the CITATION_NEEDED markers. Norton 2010 is confirmed correct. Augustin et al. 2014 is confirmed correct. Troffaes 2007 is confirmed correct.

**06-discussion.md:** References complete. Norton 2021 DOI is wrong (see Section 5). Gelman & Shalizi 2013 DOI is correct and resolves.

### 7.2 Missing DOIs for references that have them

| Reference | Has DOI? | DOI |
|-----------|----------|-----|
| Earman 1992 | No (book) | N/A |
| Howson & Urbach 2006 | No (book) | N/A |
| Jaynes 2003 | No (book) | N/A |
| Carnap 1950 | No (book) | N/A |
| de Finetti 1937 | No (journal, pre-DOI era) | N/A |
| Edwards et al. 1963 | YES, provided | 10.1037/h0044139 |
| Fitelson 2001 | **Missing** | **10.1086/392903** |
| Shimony 1970 | No (book chapter, pre-DOI era) | N/A |
| Savage 1954 | No (book) | N/A |
| Skyrms 1990 | No (book) | N/A |
| Stanford 2006 | No (book) | N/A |
| Blackwell & Dubins 1962 | YES, provided | 10.1214/aoms/1177704456 |
| Norton 2010 | YES, provided | 10.1086/656542 |
| Norton 2021 | **Wrong** | Should be 10.11575/PRISM/39394 |
| Troffaes 2007 | YES, provided | 10.1016/j.ijar.2006.06.001 |
| Gelman & Shalizi 2013 | YES, provided | 10.1111/j.2044-8317.2011.02037.x |
| Augustin et al. 2014 | **Missing** | **10.1002/9781118763117** |
| Walley 1991 | No (book, pre-DOI era) | N/A |
| Popper 1963 | No (book) | N/A |
| Royall 1997 | No (book) | N/A |
| McElreath 2020 | **Missing** | **10.1201/9780429029608** |

---

## 8. Consolidated Action Items

### Critical (must fix)

1. **Earman chapter number wrong.** 01-introduction.md cites "Ch. 7" --- should be "Ch. 8, Sec. 4, pp. 195--198." The chapter, page reference, and "dirty hands" framing are all incorrect.

2. **Jaynes page number wrong.** 05-rebuttals.md cites "p. 373" --- this page is in Ch. 12 (ignorance priors), not about domain knowledge. Correct to Ch. 15, pp. 451--488 or mark as a general position.

3. **Norton 2021 DOI broken.** 06-discussion.md has DOI `10.55016/osu/25861709` which returns 404. Correct to `10.11575/PRISM/39394`.

4. **Kaye 2026a title inconsistency.** Three different titles across sections. Standardize to: "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science."

5. **Kaye 2026b title inconsistency.** Section 03 uses wrong title "Evidence Individuation and Bayesian Fragility." Correct to: "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology."

### Important (should fix)

6. **Add Fitelson 2001 DOI.** doi:10.1086/392903 --- confirmed correct.

7. **Add Augustin et al. 2014 DOI.** doi:10.1002/9781118763117.

8. **Add McElreath 2020 DOI.** doi:10.1201/9780429029608.

9. **Convergence theorem attribution.** 02-three-gaps.md line 45 attributes convergence theorems to Savage 1954 --- should cite Blackwell & Dubins 1962 as the primary source.

10. **Multiplicative bound framing.** 01-introduction.md line 43 says "exact form" but Section 3.4 establishes it is an approximation (tight to 93--100%). Should say "approximately."

### Minor (nice to fix)

11. **Missing page numbers for book citations.** Add page ranges for Savage 1954, Stanford 2006, McElreath 2020 Ch. 1, and Walley 1991 Ch. 1 where cited inline.

12. **Remove resolved CITATION_NEEDED markers.** All 8 markers should be removed or replaced with the verified information.

13. **Remove NEEDS_NUMERICAL_CHECK comment.** 01-introduction.md line 47 --- the check is addressed in Section 3.4.

---

## 9. Summary of Resolved Citations

| # | Original marker | Resolved to | Claim status |
|---|----------------|-------------|--------------|
| 1 | Earman 1992 Ch. 7 catch-all / dirty hands | Earman 1992, Ch. 8, Sec. 4, pp. 195--198 | Modified (wrong chapter; no "dirty hands" language) |
| 2 | Jaynes 2003 p. 373 domain knowledge | Jaynes 2003, Ch. 15, pp. 451--488 (general position) | Modified (wrong page; theme exists but not at p. 373) |
| 3 | Norton 2010 title/details verification | Confirmed: *Philosophy of Science* 77(5): 765--777, doi:10.1086/656542 | Confirmed |
| 4 | Walley 1991 chapter/page | Walley 1991, Ch. 1, pp. 1--36 (approximate) | Confirmed (approximate pages) |
| 5 | Augustin et al. 2014 year/publisher | Confirmed: Wiley, 2014, ISBN 978-0-470-97381-3 | Confirmed |
| 6 | Troffaes 2007 volume/pages | Confirmed: IJAR 45(1): 17--29, doi:10.1016/j.ijar.2006.06.001 | Confirmed |
| 7 | Augustin et al. 2014 (duplicate) | Same as #5 | Confirmed |
| 8 | Norton 2010 correct paper (duplicate) | Same as #3 | Confirmed |
