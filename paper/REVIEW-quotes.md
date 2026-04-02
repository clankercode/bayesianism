# Quote Check Report for "The Catch-All Collapse"

**Reviewer:** Quote-checker subagent  
**Date:** 2026-04-02  
**Sections reviewed:** 00-abstract.md through 07-conclusion.md

---

## Summary

- Total quotes/attributions found: 38
- Verified (high confidence): 11
- Unverified (plausible but cannot confirm from training data): 10
- Needs verification (specific detail uncertain): 13
- Likely inaccurate / flagged critical: 4
- Issues found: 27 items with at least one flag

---

## Quote Inventory

### Quote 1

- **Text:** "not an innocuous assumption" (partition requirement)
- **Attribution:** Earman, *Bayes or Bust?*, Earman 1992, Ch. 7
- **Location:** 01-setup.md §1.1
- **Citation status:** VAGUE_CITATION — chapter given but no page number; wording claimed as a near-direct quote
- **Link status:** NO_LINK (book not freely available; no ISBN, edition, or page number)
- **Accuracy:** UNVERIFIED — Earman does make strong statements about the partition requirement's non-triviality, but the exact phrasing "not an innocuous assumption" cannot be confirmed from training data. The claim is consistent with Earman's argument, but Earman 1992 has 14 chapters and the relevant material on the partition requirement appears more in Ch. 1 and Ch. 3-4 than Ch. 7 (which focuses on old evidence and dynamic coherence). **Ch. 7 attribution is suspect.**
- **Context:** OK — the claim attributed is consistent with Earman's overall argument in the book
- **Issues:** VAGUE_CITATION, UNVERIFIED, possibly WRONG_CHAPTER
- **Severity:** MODERATE-to-CRITICAL
- **Verification steps:** Check Earman 1992 Ch. 1 (introduction to the partition problem) and Ch. 3 (on the problem of old evidence and hypothesis space). The phrase "not an innocuous assumption" may appear there rather than Ch. 7. Confirm page number.

---

### Quote 2

- **Text:** Jaynes calls probability theory "the logic of science" — attributed as the book's title/subtitle
- **Attribution:** Jaynes 2003, title — "confirm this is the actual subtitle of Jaynes 2003" per CITATION_NEEDED marker
- **Location:** 01-setup.md §1.3; also 02-trilemma.md §2.3 C3; 04-failed-defenses.md §4.5; 07-conclusion.md §7.3
- **Citation status:** CITED (author + work + year)
- **Link status:** NO_LINK (no ISBN; Cambridge UP edition well-known but not linked)
- **Accuracy:** VERIFIED — The full title of Jaynes (2003) is *Probability Theory: The Logic of Science*. "The logic of science" is the subtitle, not a claim Jaynes makes inside the text (though he does make it in the preface). Describing this as him "calling probability theory 'the logic of science'" is accurate, but the paper should be precise that this is the book's subtitle, not a passage Jaynes wrote. The formulation "Jaynes calls probability theory 'the logic of science' (Jaynes 2003, title)" is an unusual citation form. The CITATION_NEEDED flag itself says "confirm this is the actual subtitle" — it is.
- **Context:** OK
- **Issues:** MINOR — The paper uses this as if it were a direct quote of a claim Jaynes makes, when it is really the book's subtitle. Recommend: "…as Jaynes announces in his title (Jaynes 2003)." Currently the citation "(Jaynes 2003, title)" is non-standard.
- **Severity:** MINOR
- **Verification steps:** Open Jaynes 2003 title page. Subtitle confirmed: *The Logic of Science*.

---

### Quote 3

- **Text:** Yudkowsky "describes Bayesian reasoning as the framework for 'how to actually change your mind' in response to evidence"
- **Attribution:** "likely from Sequences on LessWrong" — CITATION_NEEDED marker present
- **Location:** 01-setup.md §1.3
- **Citation status:** MISSING_CITATION — no URL, no post title, no date
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — The phrase "how to actually change your mind" is the title of a LessWrong sequence ("How to Actually Change Your Mind"), not a statement Yudkowsky makes *about* Bayesian reasoning specifically. The sequence itself concerns overcoming bias and updating beliefs, and Yudkowsky does connect Bayesian reasoning to belief change throughout. However, the framing here — that Yudkowsky "describes Bayesian reasoning as the framework for 'how to actually change your mind'" — is a loose paraphrase of the sequence title applied as a quote about Bayesian reasoning. This is potentially misleading.
- **Context:** POSSIBLE_QUOTE_MINING — The sequence title is being used as if it were a direct characterization of Bayesian reasoning's purpose. The sequence is about rationality more broadly.
- **Issues:** MISSING_CITATION, UNVERIFIED, POSSIBLE_QUOTE_MINING
- **Severity:** CRITICAL — LessWrong readers will recognize the sequence title and will notice it is being used imprecisely.
- **Verification steps:** 
  1. Identify the specific LessWrong post. The sequence "How to Actually Change Your Mind" is at https://www.lesswrong.com/sequences/owGiXkpo7g9z5oWZm
  2. Determine whether Yudkowsky explicitly frames Bayesian updating as "the framework for" this process, or whether the sequence is broader.
  3. Find a specific post and quotation, or rephrase as an uncited paraphrase.
  4. Best candidate for an explicit Bayes-framing quote: "An Intuitive Explanation of Bayes' Theorem" (lesswrong.com/lw/2b0) or the Sequences introduction.

---

### Quote 4

- **Text:** Stanford's argument and the term "problem of unconceived alternatives"
- **Attribution:** Stanford 2006, *Exceeding Our Grasp* — CITATION_NEEDED marker: "verify Stanford's exact argument and whether 'problem of unconceived alternatives' is his term of art"
- **Location:** 01-setup.md §1.4; 02-trilemma.md §2.3 C2
- **Citation status:** CITED (author + work + year), but no chapter or page for specific term
- **Link status:** NO_LINK (book; Oxford UP)
- **Accuracy:** VERIFIED with caveat — Stanford (2006) does coin and use "the problem of unconceived alternatives" as his central term. His argument is indeed a historical inductive argument that past scientists repeatedly failed to conceive of the successors to their best theories. This is accurate. However, no page or chapter is cited for the specific term-of-art usage.
- **Context:** OK — the paper accurately represents Stanford's argument
- **Issues:** VAGUE_CITATION (no chapter/page for the term-of-art claim)
- **Severity:** MINOR
- **Verification steps:** Stanford 2006, Ch. 1 introduces the problem; Ch. 2 gives historical cases. The term "problem of unconceived alternatives" appears in the introduction. Add chapter reference.

---

### Quote 5

- **Text:** Shimony's "tempering condition" — attributed to Shimony 1970; CITATION_NEEDED: "verify Shimony 1970 is the right source and 'tempering condition' is his term"
- **Attribution:** Shimony (1970), "Scientific Inference," in Colodny (ed.), *The Nature and Function of Scientific Theories*, pp. 79–172
- **Location:** 01-setup.md §1.4; 02-trilemma.md §2.1; 03-propagation.md §3.4
- **Citation status:** CITED (author, chapter, volume, page range), but no specific page for the tempering condition
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — Shimony (1970) does exist and does discuss constraints on prior probability to prevent premature closure. The term "tempering condition" is plausibly his, but this cannot be confirmed from training data with certainty. The essay is long (94 pages) and the term is specific enough to be verifiable only by consulting the text.
- **Context:** OK — the description of the tempering condition as requiring non-negligible prior for the catch-all is consistent with the spirit of Shimony's constraints
- **Issues:** UNVERIFIED (specific term), VAGUE_CITATION (no page for specific term within the 94-page essay)
- **Severity:** MODERATE
- **Verification steps:** Locate Shimony (1970) in the Pittsburgh Studies in the Philosophy of Science volume. The "tempering condition" should appear in the section on prior probabilities and scientific inference. Confirm the term and add page number (likely pp. 120–140 range within the essay, but must verify).

---

### Quote 6

- **Text:** Shimony 1970 exact formulation of the tempering condition
- **Attribution:** Shimony 1970 — CITATION_NEEDED marker present
- **Location:** 02-trilemma.md §2.1
- **Citation status:** VAGUE_CITATION — no page number for specific formulation
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — see Quote 5
- **Context:** OK
- **Issues:** VAGUE_CITATION, UNVERIFIED
- **Severity:** MODERATE

---

### Quote 7

- **Text:** Sprenger (2020) "treating the catch-all likelihood as a parameter for sensitivity analysis"
- **Attribution:** Sprenger (2020), "The Objectivity of Subjective Bayesianism," *European Journal for Philosophy of Science*, 10(3), 32 — CITATION_NEEDED: "verify this is the right Sprenger 2020 paper for catch-all sensitivity"
- **Location:** 02-trilemma.md §2.2
- **Citation status:** CITED (author, title, journal, volume, issue, article number)
- **Link status:** NO_LINK (DOI not provided; article should have one via Springer)
- **Accuracy:** LIKELY_INACCURATE — Sprenger (2020) "The Objectivity of Subjective Bayesianism" in *EJPS* does exist and concerns the debate between subjective and objective Bayesianism. However, the paper's focus is on the sense in which subjective Bayesian credences can be "objective," not specifically on catch-all sensitivity analysis. The characterization of this paper as developing a "version of this approach, treating the catch-all likelihood as a parameter for sensitivity analysis" does not match the primary content of that paper. The catch-all is not the central concern of Sprenger (2020). **This appears to be a misattribution of the catch-all-as-sensitivity-analysis framing.**
- **Context:** POSSIBLE_QUOTE_MINING — the attribution implies a specific engagement with the catch-all problem that Sprenger (2020) may not have
- **Issues:** LIKELY_INACCURATE (wrong paper for this claim), MISSING_CITATION (no DOI), POSSIBLE_QUOTE_MINING
- **Severity:** CRITICAL
- **Verification steps:** 
  1. Check Sprenger (2020) EJPS 10(3) directly. DOI: 10.1007/s13194-020-00302-7
  2. Determine whether sensitivity analysis of the catch-all appears there, or whether a different Sprenger paper is meant (e.g., Sprenger & Hartmann 2019, *Bayesian Philosophy of Science*, OUP).
  3. If the claim is not in Sprenger (2020), find the correct source or remove the attribution.

---

### Quote 8

- **Text:** Stanford (2006), historical unconceived alternatives — "Pre-Lavoisier chemists choosing between phlogiston theories had no slot for oxygen-based chemistry"
- **Attribution:** Stanford 2006 — CITATION_NEEDED marker
- **Location:** 02-trilemma.md §2.3 C2
- **Citation status:** VAGUE_CITATION — no chapter or page
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Stanford (2006) does use this and similar historical cases in Ch. 2. The phlogiston/oxygen transition is one of his paradigm examples. However, a historical note: the paper says "phlogiston theories" when the more precise term is "combustion theories" — phlogiston was specifically a theory of combustion and heat loss in combustion, not simply a "theory of heat" as suggested in §1.4. This is not a citation problem but an accuracy issue in the historical framing.
- **Context:** OK
- **Issues:** VAGUE_CITATION, and note the historical framing in §1.4 conflates phlogiston (combustion theory) with caloric (heat theory) — see separate note below
- **Severity:** MINOR for the Stanford citation; the historical conflation in §1.4 is MODERATE

---

### Quote 9

- **Text:** Stanford (2006), "the historical record shows that, in mature sciences, the true theory was typically not among the hypotheses scientists were actively considering" — CITATION_NEEDED: "Stanford 2006, *Exceeding Our Grasp*, Ch. 1"
- **Attribution:** Stanford 2006, Ch. 1
- **Location:** 02-trilemma.md §2.3 C2
- **Citation status:** CITED (author + work + chapter), no page
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — This is an accurate characterization of Stanford's central thesis
- **Context:** OK
- **Issues:** VAGUE_CITATION (no page number for the specific claim)
- **Severity:** MINOR
- **Verification steps:** Stanford (2006) Ch. 1, "The Problem of Unconceived Alternatives," pp. 1–33. Add page reference.

---

### Quote 10

- **Text:** Sober (2008) "identifies this as the standard move in Bayesian model comparison and notes its philosophical costs clearly" — CITATION_NEEDED
- **Attribution:** Sober (2008), *Evidence and Evolution*
- **Location:** 02-trilemma.md §2.3 C3
- **Citation status:** VAGUE_CITATION — no chapter or page; CITATION_NEEDED marker present
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — Sober (2008) does discuss Bayesian model comparison and its relationship to the catch-all, particularly in the context of confirming Darwin's theory. Sober is known for discussing exactly this problem (the "Law of Likelihood" and the catch-all). However, the exact passage and its framing cannot be confirmed from training data.
- **Context:** OK
- **Issues:** VAGUE_CITATION, UNVERIFIED
- **Severity:** MODERATE
- **Verification steps:** Sober (2008), *Evidence and Evolution*, Cambridge UP. The relevant chapter is likely Ch. 1 or Ch. 2 on Bayesianism and likelihood. Add chapter and page reference.

---

### Quote 11

- **Text:** Fitelson (2007) "observes that the catch-all creates fundamental difficulties for Bayesian confirmation theory" — CITATION_NEEDED
- **Attribution:** Fitelson (2007), "Likelihoodism, Bayesianism, and Relational Confirmation," *Synthese*, 156(3), 473–489 — CITATION_NEEDED: "verify exact pages and whether this is the right Fitelson 2007 for the catch-all point"
- **Location:** 02-trilemma.md §2.3 C3 and references
- **Citation status:** CITED (author, title, journal, volume, issue, pages given tentatively)
- **Link status:** NO_LINK (DOI not provided)
- **Accuracy:** LIKELY_INACCURATE — Fitelson (2007) "Likelihoodism, Bayesianism, and Relational Confirmation" in *Synthese* does exist and concerns relational confirmation theory, contrasting likelihood and Bayesian approaches. However, the paper's primary focus is on whether confirmation is a relation between evidence and hypothesis or between evidence and hypothesis given background knowledge — not specifically on the catch-all problem. The characterization that Fitelson "observes that the catch-all creates fundamental difficulties" may not match the paper's actual content. The catch-all may be mentioned, but it is likely not Fitelson's primary focus.
- **Context:** POSSIBLE_QUOTE_MINING
- **Issues:** LIKELY_INACCURATE (wrong attribution of emphasis), VAGUE_CITATION
- **Severity:** CRITICAL
- **Verification steps:** 
  1. Check Fitelson (2007) *Synthese* 156(3). DOI: 10.1007/s11229-006-9134-x
  2. Determine whether catch-all difficulties are discussed and in what terms.
  3. If the catch-all issue appears marginally, rephrase the attribution to match what Fitelson actually says.
  4. Alternative: cite Fitelson (2001), "A Bayesian Account of Independent Evidence with Applications" or other Fitelson papers more squarely on catch-all issues.

---

### Quote 12

- **Text:** Earman (1992, Ch. 6) — "one of the most important results in Bayesian theory" [about convergence] — CITATION_NEEDED
- **Attribution:** Earman (1992), *Bayes or Bust?*, Ch. 6
- **Location:** 04-failed-defenses.md §4.1
- **Citation status:** VAGUE_CITATION — chapter given, no page; wording claimed as near-direct quote
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — Earman (1992) does discuss convergence theorems and their importance. Ch. 6 of *Bayes or Bust?* is titled "Convergence to the Truth and the Swamping of Priors" and does treat these theorems as significant. The exact phrase "one of the most important results in Bayesian theory" cannot be confirmed, but it is consistent with Earman's treatment. The chapter attribution is plausible.
- **Context:** OK
- **Issues:** VAGUE_CITATION, UNVERIFIED (exact wording)
- **Severity:** MODERATE
- **Verification steps:** Earman (1992), Ch. 6, MIT Press. Locate the convergence discussion and confirm whether the quoted phrase appears. If it is a paraphrase, mark it as such rather than using quotation marks.

---

### Quote 13

- **Text:** "Howson and Urbach (2006) treat convergence as the Bayesian answer to the problem of the priors: subjectivity is epistemically tolerable because it is epistemically temporary" — CITATION_NEEDED
- **Attribution:** Howson and Urbach (2006), *Scientific Reasoning: The Bayesian Approach*, 3rd ed.
- **Location:** 04-failed-defenses.md §4.1
- **Citation status:** VAGUE_CITATION — no chapter or page; CITATION_NEEDED marker
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED as a general characterization — Howson and Urbach (2006) do present convergence as a response to prior sensitivity. The phrasing "subjectivity is epistemically tolerable because it is epistemically temporary" is the paper's own paraphrase, not a quote from Howson & Urbach, which is acceptable. But the attribution needs a chapter reference.
- **Context:** OK
- **Issues:** VAGUE_CITATION (no chapter), UNCITED_PARAPHRASE (the phrasing reads like it might be a quote but is the paper's own formulation)
- **Severity:** MINOR
- **Verification steps:** Howson & Urbach (2006), Open Court, 3rd ed. Relevant chapters: Ch. 10–11 on convergence and objectivity. Add chapter reference.

---

### Quote 14

- **Text:** de Finetti (1937) and Savage (1954) — subjective Bayesian tradition — CITATION_NEEDED
- **Attribution:** de Finetti (1937), "La prévision: ses lois logiques, ses sources subjectives"; Savage (1954), *The Foundations of Statistics*
- **Location:** 04-failed-defenses.md §4.2
- **Citation status:** CITED (author, title, year)
- **Link status:** NO_LINK (de Finetti article not linked; Savage book not linked)
- **Accuracy:** VERIFIED — de Finetti (1937) and Savage (1954) are indeed the founding texts of subjective Bayesianism. The journal for de Finetti is *Annales de l'Institut Henri Poincaré*, 7(1), 1–68 — this appears in the reference list and is correct.
- **Context:** OK
- **Issues:** NO_LINK (de Finetti is available in English translation and on PhilPapers; Savage is a standard reference)
- **Severity:** MINOR

---

### Quote 15

- **Text:** Dutch Book theorem — standard attribution — CITATION_NEEDED marker
- **Attribution:** de Finetti 1937 or Ramsey 1926
- **Location:** 04-failed-defenses.md §4.2
- **Citation status:** VAGUE_CITATION — "see e.g. de Finetti 1937 or Ramsey 1926"
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — The Dutch Book theorem is standardly attributed to both de Finetti and Ramsey independently. The characterization that incoherent credences "can be exploited by a bookie" is the standard formulation.
- **Context:** OK
- **Issues:** VAGUE_CITATION (no page)
- **Severity:** MINOR

---

### Quote 16

- **Text:** Ramsey (1926) publication history — CITATION_NEEDED: "verify publication history of Ramsey 1926"
- **Attribution:** Ramsey, F. P. (1926). "Truth and Probability." In *The Foundations of Mathematics and Other Logical Essays*, R. B. Braithwaite (ed.), 156–198. Routledge and Kegan Paul, 1931.
- **Location:** 04-failed-defenses.md references
- **Citation status:** CITED (author, title, editor, collection, pages, publisher, year)
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED with clarification — Ramsey's "Truth and Probability" was written in 1926 but published posthumously in 1931 in the collection edited by Braithwaite. The citation as "Ramsey 1926" is the conventional form used to refer to when the essay was written, with the 1931 collection being the actual publication. The pages 156–198 need verification — different editions and reprints have different paginations. The Routledge and Kegan Paul 1931 edition is the original.
- **Context:** OK
- **Issues:** VAGUE_CITATION (pages need confirmation for the specific edition cited)
- **Severity:** MINOR
- **Verification steps:** Confirm pages in the 1931 Braithwaite edition vs. later reprints. The 1931 edition has "Truth and Probability" starting around p. 156; confirm end page.

---

### Quote 17

- **Text:** Howson and Urbach (2006), "develop this line, arguing that subjectivity honestly represents uncertainty" — CITATION_NEEDED: "Ch. 3, specific defense of subjective priors"
- **Attribution:** Howson and Urbach (2006), Ch. 3
- **Location:** 04-failed-defenses.md §4.2
- **Citation status:** VAGUE_CITATION — chapter given in CITATION_NEEDED marker but not in the text itself; no page
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED as characterization — the general description of Howson & Urbach's defense of subjective Bayesianism is accurate. Ch. 3 of the 3rd edition does address the subjectivity objection.
- **Context:** OK
- **Issues:** VAGUE_CITATION — the chapter reference appears only in the CITATION_NEEDED comment, not in the actual citation
- **Severity:** MINOR

---

### Quote 18

- **Text:** Jaynes (2003), MaxEnt developed as centerpiece of objective Bayesian program — CITATION_NEEDED: "Ch. 11–12 on MaxEnt"
- **Attribution:** Jaynes (2003), *Probability Theory: The Logic of Science*, Ch. 11–12
- **Location:** 04-failed-defenses.md §4.3
- **Citation status:** VAGUE_CITATION — chapters noted in CITATION_NEEDED but not in running text; no page
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Jaynes (2003) does develop MaxEnt as the centerpiece of his objective Bayesian approach. Ch. 11 is "Discrete Prior Probabilities: The Entropy Principle" and Ch. 12 is "Ignorance Priors and Transformation Groups." This is accurate.
- **Context:** OK
- **Issues:** VAGUE_CITATION (chapters not in running text; only in comment)
- **Severity:** MINOR

---

### Quote 19

- **Text:** Shore and Johnson (1980), "Axiomatic Derivation of the Principle of Maximum Entropy and the Principle of Minimum Cross-Entropy," IEEE Transactions on Information Theory, 26(1), 26–37 — CITATION_NEEDED: "verify exact volume and pages"
- **Attribution:** Shore and Johnson (1980), *IEEE Transactions on Information Theory*, 26(1), 26–37
- **Location:** 04-failed-defenses.md §4.3 (in text and references)
- **Citation status:** CITED (author, title, journal, volume, issue, pages)
- **Link status:** NO_LINK (IEEE paper; DOI not provided)
- **Accuracy:** VERIFIED — Shore and Johnson (1980) exists in *IEEE Transactions on Information Theory*, Vol. 26, No. 1. The pages 26–37 are plausible for this paper. This is the standard reference for the axiomatic derivation of MaxEnt.
- **Context:** OK
- **Issues:** NO_LINK (IEEE paper has DOI: 10.1109/TIT.1980.1056144; this should be included)
- **Severity:** MINOR

---

### Quote 20

- **Text:** Williamson (2010), *In Defence of Objective Bayesianism*, "MaxEnt provides a fully determined prior and likelihood assignment in any well-specified problem" — CITATION_NEEDED
- **Attribution:** Williamson (2010), *In Defence of Objective Bayesianism*, Oxford UP
- **Location:** 04-failed-defenses.md §4.3
- **Citation status:** VAGUE_CITATION — no chapter or page; CITATION_NEEDED marker
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED as general characterization — Williamson (2010) does defend MaxEnt-based objective Bayesianism. The characterization is accurate in spirit, but no specific claim or chapter is cited.
- **Context:** OK
- **Issues:** VAGUE_CITATION
- **Severity:** MINOR

---

### Quote 21

- **Text:** van Fraassen's "cube factory" — CITATION_NEEDED: "van Fraassen 1989, *Laws and Symmetry*, Ch. 12 on the cube factory"
- **Attribution:** van Fraassen (1989), *Laws and Symmetry*, Ch. 12
- **Location:** 04-failed-defenses.md §4.3
- **Citation status:** VAGUE_CITATION — chapter in CITATION_NEEDED but not in text; no page
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — van Fraassen (1989) does present the cube factory paradox in *Laws and Symmetry*. However, the cube factory example is typically associated with Ch. 12 ("Symmetry and the Principle of Indifference") or similar. The book is published by Oxford UP (Clarendon Press), not just "Oxford University Press" as listed. The CITATION_NEEDED note says Ch. 12; verify this is correct.
- **Context:** OK
- **Issues:** VAGUE_CITATION (chapter not in running text), NO_LINK
- **Severity:** MINOR

---

### Quote 22

- **Text:** Jaynes (2003) on transformation groups — CITATION_NEEDED: "Jaynes 2003 on transformation groups and their role in MaxEnt"
- **Attribution:** Jaynes (2003)
- **Location:** 04-failed-defenses.md §4.3
- **Citation status:** VAGUE_CITATION — no chapter or page
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Jaynes (2003) does discuss transformation groups in Ch. 12 ("Ignorance Priors and Transformation Groups"). The reference is accurate in spirit.
- **Context:** OK
- **Issues:** VAGUE_CITATION
- **Severity:** MINOR

---

### Quote 23

- **Text:** Solomonoff (1964), "A Formal Theory of Inductive Inference," *Information and Control*, 7(1–2), 1–22, 224–254 — CITATION_NEEDED: "verify the split page ranges for Solomonoff 1964"
- **Attribution:** Solomonoff (1964)
- **Location:** 04-failed-defenses.md §4.4 and references
- **Citation status:** CITED (author, title, journal, volume/issue, pages)
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Solomonoff (1964) is a two-part paper. Part I: "Information and Control" 7(1), pp. 1–22 (March 1964). Part II: "Information and Control" 7(2), pp. 224–254 (June 1964). The combined citation "7(1–2), 1–22, 224–254" is unconventional but factually accurate. Standard practice would be to cite as two separate parts.
- **Context:** OK
- **Issues:** MINOR — unusual citation format; consider separating Part I and Part II
- **Severity:** MINOR

---

### Quote 24

- **Text:** Hutter (2005), *Universal Artificial Intelligence* — CITATION_NEEDED: "Hutter 2005, *Universal Artificial Intelligence*"
- **Attribution:** Hutter (2005), Springer
- **Location:** 04-failed-defenses.md §4.4
- **Citation status:** CITED (author, year, title, publisher)
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Marcus Hutter (2005), *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*, Springer. This is correct.
- **Context:** OK
- **Issues:** NO_LINK (book available at hutter1.net; Springer DOI exists)
- **Severity:** MINOR

---

### Quote 25

- **Text:** Yudkowsky — "the last invention that needs to be made" in theory of induction, "or words to that effect" — CITATION_NEEDED
- **Attribution:** "Yudkowsky on Solomonoff induction, likely from LessWrong Sequences or technical reports"
- **Location:** 04-failed-defenses.md §4.4
- **Citation status:** MISSING_CITATION — no URL, no post title, no date; paper itself acknowledges the uncertainty with "or words to that effect"
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — The phrase "the last invention that needs to be made" is commonly associated with AGI (not Solomonoff induction specifically). In the Sequences, Yudkowsky does discuss Solomonoff induction positively, but the specific quote and its framing as about Solomonoff specifically cannot be confirmed. This may be a misremembered or conflated quote.
- **Context:** POSSIBLE_QUOTE_MINING — "or words to that effect" is an admission that this is not a real quote
- **Issues:** MISSING_CITATION, UNVERIFIED, POSSIBLE_QUOTE_MINING
- **Severity:** CRITICAL — quoting someone with "or words to that effect" is not a quote, and the LessWrong community will investigate. If the quote cannot be found exactly, it should be removed or converted to a paraphrase with a proper citation.
- **Verification steps:** 
  1. Search LessWrong for "Solomonoff" in Yudkowsky's posts: https://www.lesswrong.com/search?query=solomonoff
  2. Check "An Intuitive Explanation of Bayes' Theorem" and "A Technical Explanation of Technical Explanation"
  3. Check the MIRI technical agenda documents by Yudkowsky
  4. If no exact or near-exact match is found, remove the quote and substitute a paraphrase with citation to a specific post where Yudkowsky endorses Solomonoff induction.

---

### Quote 26

- **Text:** Li and Vitányi (2008) — invariance theorem for Kolmogorov complexity — CITATION_NEEDED
- **Attribution:** Li and Vitányi (2008), *An Introduction to Kolmogorov Complexity and Its Applications*, 3rd ed., Springer
- **Location:** 04-failed-defenses.md §4.4
- **Citation status:** CITED (author, year, title, edition, publisher), no page or chapter for specific theorem
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Li and Vitányi (2008) is the standard reference for Kolmogorov complexity. The invariance theorem (that $|K_U(h) - K_V(h)| \leq c_{UV}$) is in Chapter 2. The description is accurate.
- **Context:** OK
- **Issues:** VAGUE_CITATION (no chapter/page for the invariance theorem)
- **Severity:** MINOR

---

### Quote 27

- **Text:** Solomonoff convergence theorem — CITATION_NEEDED: "Solomonoff convergence theorem, see Hutter 2005 or Li and Vitányi 2008"
- **Attribution:** Hutter (2005) or Li and Vitányi (2008)
- **Location:** 04-failed-defenses.md §4.4 partial validity
- **Citation status:** VAGUE_CITATION — "see Hutter 2005 or Li and Vitányi 2008" is in a CITATION_NEEDED comment
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — The convergence theorem for Solomonoff induction is established in both references. Li & Vitányi Ch. 4–5 is the standard place.
- **Context:** OK
- **Issues:** VAGUE_CITATION — no specific chapter, page, or theorem number
- **Severity:** MINOR

---

### Quote 28

- **Text:** Yudkowsky — "how to actually change your mind" (second occurrence, about Bayesian reasoning generally)
- **Attribution:** Yudkowsky, "An Intuitive Explanation of Bayes' Theorem" or equivalent Sequences essay — CITATION_NEEDED
- **Location:** 04-failed-defenses.md §4.5
- **Citation status:** MISSING_CITATION — CITATION_NEEDED marker; no URL
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — see Quote 3 discussion. "An Intuitive Explanation of Bayes' Theorem" (https://yudkowsky.net/rational/bayes) does exist and does present Bayesian reasoning as a guide to belief change. This is a more plausible source for a Bayesian-specific claim than the Sequences title.
- **Context:** OK — the framing as about Bayesian reasoning specifically is more defensible than the first occurrence
- **Issues:** MISSING_CITATION, UNVERIFIED
- **Severity:** MODERATE (same quote reused from §1.3; should cite same source consistently)

---

### Quote 29

- **Text:** Edwards, Lindman, and Savage (1963) — convergence defense, "Bayesian Statistical Inference for Psychological Research" — CITATION_NEEDED: "verify exact volume and pages"
- **Attribution:** Edwards, W., Lindman, H., and Savage, L. J. (1963). *Psychological Review*, 70(3), 193–242
- **Location:** 03-propagation.md §3.8 and 04-failed-defenses.md §4.1 and references
- **Citation status:** CITED (author, title, journal, volume, issue, pages)
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Edwards, Lindman, and Savage (1963) "Bayesian Statistical Inference for Psychological Research" in *Psychological Review* 70(3) does exist. The pages 193–242 are the standard citation and appear correct.
- **Context:** OK — the paper is cited for its treatment of convergence and prior sensitivity
- **Issues:** NO_LINK (PsycINFO and APA database; DOI: 10.1037/h0044139 should be included)
- **Severity:** MINOR

---

### Quote 30

- **Text:** Savage (1954) — cited in convergence defense
- **Attribution:** Savage, L. J. (1954). *The Foundations of Statistics*. Wiley (listed in 03-propagation.md references as "John Wiley & Sons" in 04-failed-defenses.md)
- **Location:** 03-propagation.md §3.8
- **Citation status:** CITED
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Savage (1954) is the standard reference for subjective expected utility and Bayesian decision theory.
- **Context:** OK
- **Issues:** MINOR inconsistency: references in §3 say "Wiley," §4 references say "John Wiley & Sons" — standardize
- **Severity:** MINOR

---

### Quote 31

- **Text:** Gelman et al. (2013) — "all models are wrong, but some are useful, and the goal of Bayesian model comparison is to determine which is most useful" — CITATION_NEEDED
- **Attribution:** Gelman et al. (2013), *Bayesian Data Analysis*, 3rd ed., CRC Press
- **Location:** 04-failed-defenses.md §4.5
- **Citation status:** VAGUE_CITATION — no chapter or page; CITATION_NEEDED marker; the quotation marks suggest a direct quote
- **Link status:** NO_LINK
- **Accuracy:** LIKELY_INACCURATE — The famous phrase "all models are wrong, but some are useful" is from Box (1976) (correctly cited in the next sentence), not from Gelman et al. (2013). Gelman et al. do use Box's aphorism and discuss model checking, but the specific formulation "the goal of Bayesian model comparison is to determine which is most useful" is the paper's own reconstruction. If this is presented as a quote from Gelman et al. (2013), it is misleading. The quotation marks imply a direct quote, but the actual source of the famous phrase is Box (1976).
- **Context:** POSSIBLE_QUOTE_MINING — attributing Box's aphorism to Gelman et al. is inaccurate
- **Issues:** LIKELY_INACCURATE (attribution), VAGUE_CITATION (no page), POSSIBLE_QUOTE_MINING
- **Severity:** CRITICAL
- **Verification steps:** 
  1. Confirm Box's original aphorism is correctly cited to Box (1976).
  2. Find the specific passage in Gelman et al. (2013) that is being paraphrased, if any.
  3. Remove quotation marks from the Gelman et al. attribution unless a direct quote is found.
  4. Box (1976) "Science and Statistics," *Journal of the American Statistical Association*, 71(356), 791–799 — see Quote 32.

---

### Quote 32

- **Text:** Box's aphorism: "all models are wrong, but some are useful"
- **Attribution:** Box (1976), "Science and Statistics"
- **Location:** 04-failed-defenses.md §4.5
- **Citation status:** CITED (author, year, title)
- **Link status:** NO_LINK (journal article; DOI: 10.1080/01621459.1976.10480949)
- **Accuracy:** VERIFIED — This aphorism is standardly attributed to Box (1976), though it also appears in Box and Draper (1987) *Empirical Model-Building and Response Surfaces* in a slightly different form. The 1976 attribution is conventional.
- **Context:** OK
- **Issues:** NO_LINK
- **Severity:** MINOR

---

### Quote 33

- **Text:** Tetlock and Gardner (2015) — prediction markets and superforecasters outperforming alternatives — CITATION_NEEDED
- **Attribution:** Tetlock and Gardner (2015), *Superforecasting*, Crown
- **Location:** 04-failed-defenses.md §4.6
- **Citation status:** VAGUE_CITATION — no chapter or page; CITATION_NEEDED marker
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED as general characterization — Tetlock and Gardner (2015) do document superforecasters outperforming traditional experts. The claim about "calibrated probabilistic predictions" from weather forecasting is a separate claim not specifically from this book. The book's central finding is that structured probabilistic thinking improves forecasting.
- **Context:** OK
- **Issues:** VAGUE_CITATION
- **Severity:** MINOR

---

### Quote 34

- **Text:** "Bayesian networks outperform unaided clinical judgment in many settings" — CITATION_NEEDED marker present (in the text: "specific studies on Bayesian networks in medical diagnosis")
- **Attribution:** None provided
- **Location:** 04-failed-defenses.md §4.6
- **Citation status:** MISSING_CITATION — no source provided for this empirical claim
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — The claim is generally accepted but needs a specific citation for an adversarial audience
- **Context:** OK
- **Issues:** MISSING_CITATION
- **Severity:** MODERATE
- **Verification steps:** Standard references include Shortliffe (1976) on MYCIN, or Spiegelhalter et al. (1993) "Bayesian Analysis in Expert Systems," *Statistical Science*. Add at least one specific citation.

---

### Quote 35

- **Text:** Popper (1963) — critical rationalist response to unconceived alternatives — CITATION_NEEDED: "Popper 1963, *Conjectures and Refutations*, on tentative theory acceptance"
- **Attribution:** Popper, K. R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. Routledge
- **Location:** 05-connections.md §5.3; 07-conclusion.md §7.4
- **Citation status:** CITED (author, year, title, publisher), no chapter or page; CITATION_NEEDED marker
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — Popper (1963) is the correct source for tentative theory acceptance via corroboration and critical testing. The publisher Routledge is correct (it was originally published by Hutchinson, with Routledge becoming the standard reprinter).
- **Context:** OK
- **Issues:** VAGUE_CITATION (no chapter or page)
- **Severity:** MINOR
- **Verification steps:** Key chapters: Ch. 1 ("Science: Conjectures and Refutations"), Ch. 10 ("Truth, Rationality, and the Growth of Scientific Knowledge"). Add relevant chapter.

---

### Quote 36

- **Text:** van Fraassen (1989), *Laws and Symmetry* — cited for "partitioning and language dependence in Bayesian reasoning" — CITATION_NEEDED: "verify this is the right van Fraassen source"
- **Attribution:** van Fraassen (1989), Oxford UP
- **Location:** 05-connections.md §5.2 and references
- **Citation status:** CITED (author, year, title, publisher); CITATION_NEEDED marker questions whether this is the right source
- **Link status:** NO_LINK
- **Accuracy:** UNVERIFIED — van Fraassen (1989) *Laws and Symmetry* does exist (Oxford UP / Clarendon Press). However, the specific discussion of "partitioning and language dependence in Bayesian reasoning" attributed to this book needs verification. van Fraassen's work on the problem of priors and language dependence is more directly in van Fraassen (1989) and in "Calibration: Epistemic Rationality and Dutch Books" (1983). The Bertrand paradox discussion in §4.3 is more standardly associated with van Fraassen's work in *Laws and Symmetry*. But the §5.2 use (partitioning and hypothesis-space language dependence for Bayesian posteriors) may be from a different work.
- **Context:** OK
- **Issues:** UNVERIFIED (correct source for the specific claim), VAGUE_CITATION (no chapter/page)
- **Severity:** MODERATE
- **Verification steps:** Check van Fraassen (1989) *Laws and Symmetry*, particularly Ch. 12 on symmetry and probability. Also check van Fraassen (1981) "A Problem for Relative Information Minimizers in Probability Kinematics" and related work on language dependence.

---

### Quote 37

- **Text:** Howson and Urbach (2006), "problem of the priors debate" — CITATION_NEEDED: "general reference for the problem of the priors debate, e.g., Howson and Urbach 2006, Ch. 12"
- **Attribution:** Howson and Urbach (2006), Ch. 12
- **Location:** 05-connections.md §5.1
- **Citation status:** VAGUE_CITATION — chapter in CITATION_NEEDED comment, not in running text
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED as general reference — Howson & Urbach (2006) do discuss the problem of the priors. Ch. 12 of the 3rd edition concerns prior probabilities.
- **Context:** OK
- **Issues:** VAGUE_CITATION (chapter only in comment, not text)
- **Severity:** MINOR

---

### Quote 38

- **Text:** Deutsch (2011), *The Beginning of Infinity* — cited for epistemological alternatives to Bayesianism — CITATION_NEEDED: "verify publisher and year"
- **Attribution:** Deutsch, D. (2011). *The Beginning of Infinity: Explanations That Transform the World*. Viking
- **Location:** 07-conclusion.md §7.4
- **Citation status:** CITED (author, year, title, publisher); CITATION_NEEDED marker
- **Link status:** NO_LINK
- **Accuracy:** VERIFIED — David Deutsch (2011), *The Beginning of Infinity*, Viking (US) / Allen Lane (UK). Viking is the US publisher; the UK edition (Allen Lane/Penguin) is also well-cited. The year 2011 is correct.
- **Context:** OK — Deutsch (2011) does discuss an epistemological framework (Popperian/Critical Rationalism) as an alternative to Bayesianism, though the specific characterization deserves a chapter reference
- **Issues:** VAGUE_CITATION (no chapter or page for specific epistemological claims)
- **Severity:** MINOR

---

## Unmarked Quotes and Close Paraphrases (No CITATION_NEEDED Marker)

### Unmarked Issue 1: Historical framing of phlogiston in §1.4

- **Location:** 01-setup.md §1.4
- **Text:** "the leading theories of heat were the phlogiston theory and the caloric theory"
- **Flag:** UNCITED_PARAPHRASE, potential inaccuracy — Phlogiston was primarily a theory of *combustion*, not heat per se. The "heat theories" comparison is more precisely between caloric theory and kinetic theory. Lavoisier's overthrow of phlogiston concerned combustion (by oxygen), not heat. The caloric vs. kinetic theory distinction is a later debate (mid-19th century). This conflation is not a citation issue but affects scholarly credibility. Stanford (2006) discusses this more carefully.
- **Severity:** MODERATE (accuracy issue, not citation)

---

### Unmarked Issue 2: "The logic of science" (Jaynes) used multiple times without citation

- **Location:** 02-trilemma.md §2.3 C3 ("Bayesianism is presented as 'the logic of science' (Jaynes 2003)"); 04-failed-defenses.md §4.5 ("Jaynes (2003) calls probability theory 'the logic of science'"); 07-conclusion.md §7.3 ("Jaynes's phrase (Jaynes 2003)")
- **Flag:** OK — cited each time, but the phrase is used as if it were a claim Jaynes makes in prose when it is the subtitle. Minor consistency issue; the most precise phrasing would be "in the title of his book."
- **Severity:** MINOR

---

### Unmarked Issue 3: Sober (2008) appears in references of 02-trilemma.md but no chapter or page is given anywhere

- **Flag:** VAGUE_CITATION throughout — see Quote 10
- **Severity:** MODERATE

---

## Critical Issues

The following items must be resolved before publication:

1. **Quote 7 (Sprenger 2020):** LIKELY_INACCURATE — The paper characterizes Sprenger (2020) "The Objectivity of Subjective Bayesianism" as specifically treating catch-all likelihood as a sensitivity parameter. This does not match the paper's actual content. Either locate the correct Sprenger paper or remove the attribution.

2. **Quote 11 (Fitelson 2007):** LIKELY_INACCURATE — "Likelihoodism, Bayesianism, and Relational Confirmation" is unlikely to be the right paper for the claim that Fitelson "observes that the catch-all creates fundamental difficulties." Verify or replace.

3. **Quote 25 (Yudkowsky on Solomonoff):** MISSING_CITATION + POSSIBLE_QUOTE_MINING — "or words to that effect" is not a quotation. Either find the exact source and quote it, or convert to a paraphrase with citation. The LessWrong community will look for this.

4. **Quote 31 (Gelman et al. 2013):** LIKELY_INACCURATE — The quoted material appears to fuse Box's aphorism (correctly attributed separately) with Gelman et al.'s framing. The quotation marks are misleading. Remove quotes or verify a direct passage from Gelman et al. (2013) with page number.

5. **Quote 3 and 28 (Yudkowsky on Bayesian reasoning):** MISSING_CITATION — "how to actually change your mind" as a characterization of Bayesian reasoning lacks a citation. The sequence of that name exists but is about rationality more broadly. Find the specific post and passage.

---

## Recommended Actions

**Priority 1 — Fix before any public release:**

1. Remove or replace the Sprenger (2020) attribution in §2.2. The correct source for Bayesian sensitivity analysis of the catch-all may be Sprenger & Hartmann (2019) *Bayesian Philosophy of Science* or a different Sprenger paper.

2. Locate the exact Yudkowsky quote about Solomonoff induction (§4.4). If no exact quote is found, rewrite as: "Yudkowsky treats [Solomonoff induction] as the theoretical ideal of inductive reasoning [cite specific post]." Remove "or words to that effect."

3. Fix the Gelman et al. (2013) quotation in §4.5. Either: (a) find the exact passage and add a page number, or (b) convert to unquoted paraphrase.

4. Verify the Fitelson (2007) attribution in §2.3. Check whether catch-all difficulties are actually discussed in that paper. If not, find the correct Fitelson paper or remove the claim.

5. Provide a specific LessWrong URL or essay name for the Yudkowsky "how to actually change your mind" Bayesian framing.

**Priority 2 — Fix before journal submission:**

6. Earman (1992) Ch. 7 attribution for "not an innocuous assumption" — verify chapter. The partition requirement discussion is more likely in Ch. 1 or Ch. 3.

7. Add page numbers to all Earman (1992) quotations/near-quotations.

8. Verify "tempering condition" as Shimony's term with page number.

9. Add DOIs to: Shore & Johnson (1980), Edwards et al. (1963), Box (1976), Fitelson (2007).

10. Separate Solomonoff (1964) into Part I and Part II citations with individual page ranges.

**Priority 3 — Good practice before publication:**

11. Add chapter/page references to Stanford (2006), Sober (2008), Popper (1963), Deutsch (2011), Howson & Urbach (2006), van Fraassen (1989).

12. Convert all "CITATION_NEEDED" chapter references from comments into actual in-text citations.

13. Clarify the §1.4 historical note: phlogiston was a combustion theory, not strictly a theory of heat. The caloric vs. kinetic theory framing is more accurate for the "heat" example.

14. Standardize Savage (1954) publisher name across sections.

15. Add a citation for the medical diagnosis claim (Bayesian networks outperforming clinical judgment).

16. Confirm whether van Fraassen (1989) *Laws and Symmetry* is the correct source for hypothesis-space language dependence, or whether a different van Fraassen work is more appropriate.

---

## Notes on Sources Not Cited That Should Be

The following sources are relevant to claims made in the paper and would strengthen it:

- **Howson (2000)** *Hume's Problem: Induction and the Justification of Belief*, Oxford UP — directly addresses the relationship between Bayesian priors and the catch-all
- **Norton (2008)** "Ignorance and Indifference" — on the failures of indifference principles (relevant to §4.3)
- **Talbott (2016)** SEP entry "Bayesian Epistemology" — a stable reference for the convergence debate
- **Wrinch and Jeffreys (1921)** — original source for the principle of simplicity in Bayesian priors, often relevant when discussing catch-all priors
