# Quote Review: "The Smuggling Theorem"

**Reviewer role:** `quote-checker`  
**Date:** 2026-04-03  
**Scope reviewed:** `00-abstract.md` through `07-conclusion.md`

## Summary

- All eight section files were read.
- Block quotes: **none**.
- One unresolved `CITATION_NEEDED` marker remains.
- The Henderson material is generally in good shape: the key Henderson quotations checked against `shared/resources/Henderson2014_BayesianismIBE.pdf` match and are being used fairly.
- The main problems are three quotation-marked phrases that do not survive page-level checking, plus a few items that are plausible but were not independently verified from the primary source in this pass.

## CRITICAL

### C1. `01-introduction.md:37` misquotes Carnap

- **Text in paper:** `"condition on everything"` / `"everything"`
- **Attribution:** Carnap (1950, p. 211)
- **Problem:** I could not find this wording in `shared/resources/Carnap1950_LogicalFoundationsProbability.pdf`, including targeted checks around the likely page range and keyword searches through extracted text.
- **Assessment:** This looks like a modern gloss on the total-evidence idea, not a verified exact quote from Carnap. As written, it is a quotation-marked paraphrase.
- **Fix:** Remove quotation marks and rewrite as paraphrase, or replace with an exact verified Carnap wording from the cited page.

### C2. `04-transparency.md:11` Popper quote not verified at cited location

- **Text in paper:** `"formulated clearly enough for [them] to be discussed critically."`
- **Attribution:** Popper (1963, p. 36)
- **Problem:** I checked `shared/resources/Popper1963_ConjecturesRefutations.pdf`. The cited page in the local PDF contains Popper's numbered theses on sources and criticism, but I could not locate this exact wording there or elsewhere in the extracted text.
- **Assessment:** Potentially inaccurate as an exact quote. It may be a paraphrase of Popper's general view, but it should not remain in quotation marks unless verified.
- **Fix:** Either replace with a verified exact Popper passage and page, or recast as paraphrase without quotation marks.

### C3. `01-introduction.md:29` van Fraassen wording not verified as quoted

- **Text in paper:** `"a series of aces."`
- **Attribution:** van Fraassen (1989, pp. 160--70)
- **Problem:** I checked `shared/resources/VanFraassen1989_LawsAndSymmetry.pdf`. The relevant Peter/Preacher discussion is present, and the example is indeed about repeated aces, but I did not find the exact phrase `"a series of aces."` The nearby wording is closer to "nothing but aces."
- **Assessment:** The underlying characterization is fair, but the quoted wording appears unverified.
- **Fix:** Either dequote it or replace it with exact wording from the source.

## MODERATE

### M1. `04-transparency.md:51` unresolved `CITATION_NEEDED`

- **Marker:** `<!-- CITATION_NEEDED: O'Hagan et al. (2006) or similar prior elicitation reference — verify exact title and publication details -->`
- **Problem:** The paper explicitly acknowledges that the citation is unresolved.
- **Likely source:** *Uncertain Judgements: Eliciting Experts' Probabilities* (O'Hagan et al., 2006), but this was not verified from a primary source in this pass.
- **Fix:** Resolve the citation before publication.

### M2. `06-connections.md:47` Jaynes allusion is uncited

- **Text in paper:** `"the logic of science," in Jaynes's phrase`
- **Problem:** This alludes to Jaynes's book title but gives no explicit citation in the body or reference list of this section.
- **Assessment:** The phrase is plausible, but for a quotation-marked allusion to a book title, it should be cited explicitly.
- **Fix:** Add `Jaynes 2003` with a full reference; if you want to keep quotation marks, make clear that this is the book title.

### M3. Lipton direct quotes were not independently checked against the primary text

- **Locations:** `01-introduction.md:11,29`; `02-henderson-lipton.md:9`; `04-transparency.md:23`; `05-defense-inverted.md:9`
- **Quoted strings include:** `"recipe we can readily follow"`, `"we are not very good at"`, `"one way we judge how likely D is on H is by considering how well H would explain D"`
- **Problem:** No local copy of Lipton (2004) was available in `shared/resources/`, so I could not verify these against the primary text in this pass.
- **Assessment:** These quotations look plausible, and some are corroborated by secondary discussion, but they remain **UNVERIFIED** until checked against Lipton directly.
- **Fix:** Recheck the cited pages in Lipton (2004) before finalizing.

### M4. `01-introduction.md:11` Okasha quote not primary-verified in this pass

- **Text in paper:** `"idiosyncratic"`
- **Attribution:** Okasha (2000, p. 703)
- **Problem:** No local PDF of Okasha (2000) was available, so I did not independently verify the exact wording from the primary source.
- **Assessment:** Plausible but still **UNVERIFIED**.
- **Fix:** Verify against the article itself before publication.

### M5. `03-smuggling-theorem.md:157` broad foundational attribution is under-pinned

- **Text in paper:** `This follows from the coherence of Bayesian updating (de Finetti 1937; Ramsey 1926).`
- **Problem:** This is an attributed claim without page-level or theorem-level pinpointing.
- **Assessment:** The attribution is broadly plausible, but if you want this review standard to be strict about attributed claims, this is a **VAGUE_CITATION** item.
- **Fix:** Add more specific location information if you want the support to be fully traceable.

## MINOR

### N1. No block quotes

- I found no Markdown block quotes (`> ...`) and no indented block quotations in the paper sections.

### N2. Reference-link completeness is uneven

- Several journal references include DOIs (good), but some section reference lists still omit persistent links where they likely exist.
- This is not a quote-accuracy problem, but it is worth standardising.

### N3. Many quotation marks are rhetorical, not source quotes

- This occurs especially in `00-abstract.md:11`, `03-smuggling-theorem.md:110,167`, `04-transparency.md:17-25,31,39,43,59`, and `05-defense-inverted.md:86-94`.
- These do **not** require external citations, but some readers may initially read them as quoted source language. If that becomes a style concern, some could be converted to italics or paraphrase.

## Inventory

### A. Direct Quotes and Quote-like Material

#### A1. Source-attributed direct quotes checked against local PDFs

| Location | Text | Source | Status | Notes |
|---|---|---|---|---|
| `01-introduction.md:9` | `"boosting"` | Henderson 2014, p. 692 | VERIFIED | Present in local PDF; fair use. |
| `01-introduction.md:13` | `"The basic idea is that explanatory considerations constrain how Bayesian probabilities are assigned."` | Henderson 2014, p. 693 | VERIFIED | Exact wording found. |
| `01-introduction.md:15` | `"without the Bayesian doing anything differently from what she would anyway"` | Henderson 2014, p. 699 | VERIFIED | Exact wording found. |
| `01-introduction.md:17` | `"loveliness"` | Henderson 2014 | VERIFIED | Term appears in local PDF and is used fairly. |
| `01-introduction.md:21` | `"natural"` | Henderson 2014 | VERIFIED | Henderson uses the language of "natural" priors/assumptions. |
| `01-introduction.md:23` | `"the methods would be compatible, not because they can be amalgamated, but rather because they capture substantially similar epistemic considerations"` | Henderson 2014, p. 712 | VERIFIED | Exact wording found. |
| `02-henderson-lipton.md:17` | `"in the Copernican theory, the prior probability for specific models is only distributed over cases in which Equation 3 holds, whereas the Ptolemaic prior is spread out over a larger parameter space that includes many possibilities that do not fit the relation."` | Henderson 2014, p. 710 | VERIFIED | Exact wording found. |
| `06-connections.md:35` | `"capture substantially similar epistemic considerations"` | Henderson 2014, p. 712 | VERIFIED | Exact wording found. |
| `01-introduction.md:9` | `"Peter"` | van Fraassen 1989 | VERIFIED | Present in local PDF. |
| `01-introduction.md:11` | `"powerful and well-studied formal framework"` | Weisberg 2009, p. 136 | VERIFIED | Verified from author-hosted PDF. |
| `01-introduction.md:11` | `"normative primacy"` | Weisberg 2009, p. 139 | VERIFIED | Verified from author-hosted PDF snippet/search. |

#### A2. Source-attributed direct quotes with problems or incomplete verification

| Location | Text | Source | Status | Notes |
|---|---|---|---|---|
| `01-introduction.md:29` | `"a series of aces."` | van Fraassen 1989, pp. 160--70 | LIKELY_INACCURATE | Example is right; exact quoted wording not found. |
| `01-introduction.md:37` | `"condition on everything"` / `"everything"` | Carnap 1950, p. 211 | LIKELY_INACCURATE | Looks like paraphrase in quotation marks. |
| `04-transparency.md:11` | `"formulated clearly enough for [them] to be discussed critically."` | Popper 1963, p. 36 | LIKELY_INACCURATE | Not found at cited page in local PDF. |
| `01-introduction.md:11` | `"idiosyncratic"` | Okasha 2000, p. 703 | UNVERIFIED | Primary source not checked in this pass. |
| `01-introduction.md:11`; `02-henderson-lipton.md:9`; `05-defense-inverted.md:9` | `"recipe we can readily follow"` | Lipton 2004, p. 113 | UNVERIFIED | Primary source not checked. |
| `01-introduction.md:11` | `"we are not very good at"` | Lipton 2004, p. 120 | UNVERIFIED | Primary source not checked. |
| `01-introduction.md:29`; `02-henderson-lipton.md:9` | `"one way we judge how likely D is on H is by considering how well H would explain D"` | Lipton 2004, p. 114 | UNVERIFIED | Primary source not checked. |
| `06-connections.md:47` | `"the logic of science"` | Jaynes 2003 | VAGUE_CITATION | Likely a title allusion; add explicit citation. |

#### A3. Internal / hypothetical direct quotes

These are not external-source quotation problems, but they are part of the paper's quote inventory:

- `00-abstract.md:11`: `"these symptoms share a common cause, therefore I treat them as one datum,"`; `"just a prior."`
- `03-smuggling-theorem.md:110`: `"The divergence is just the usual Bayesian disagreement from different priors, dressed up in new language."`
- `03-smuggling-theorem.md:167`: `"correct"` / `"wrong"`
- `04-transparency.md:17-25`: `"These are the facts that need explaining"`; `"You have misdescribed the phenomena..."`; `"best"`; `"Your notion of simplicity..."`; `"You have not considered theory T'..."`; `"$H$ is the best explanation"`; `*why*`
- `04-transparency.md:31-43`: `"Copernicus provides a more unified explanation than Ptolemy"`; `"independent motivation"`; `"letting the data speak"`; `"model specification"`
- `04-transparency.md:59`: `"my posterior is 0.8 under my preferred prior and 0.6 under a sceptical prior"`
- `05-defense-inverted.md:40,48,60`: `"discipline"`; `"pushback"`; `"the data"`
- `05-defense-inverted.md:86-94`: the hypothetical Bayesian dialogue beginning `"Of course the prior does a lot of work..."` and ending `"The explanatory judgment has already determined the result."`
- `07-conclusion.md:9,23`: `"prior encodes everything"`; `"natural"`

No citation action is needed for these unless you want to reduce rhetorical quote clutter.

### B. Attributed Claim Inventory

| Source / Claim Cluster | Locations | Citation specificity | Fairness / Verification |
|---|---|---|---|
| van Fraassen: incompatibility of IBE and conditionalization; Peter/Preacher dialogue; dynamic Dutch-book concern | `01-introduction.md:9,29` | SPECIFIC (`pp. 160--70`, `pp. 166--9`) | Fair overall; one exact-wording quote issue noted above. |
| Okasha: van Fraassen's interpretation is "idiosyncratic" | `01-introduction.md:11` | SPECIFIC (`p. 703`) | Plausible, but primary text not checked in this pass. |
| Lipton: IBE constrains priors/likelihoods; Bayesianism lacks an easy recipe; heuristics matter; generation/selection | `01-introduction.md:11,29`; `02-henderson-lipton.md:9`; `04-transparency.md:23`; `05-defense-inverted.md:9` | SPECIFIC (`pp. 56, 113--115, 120`) | Plausible and used fairly; direct quotations remain unverified against the primary source here. |
| Weisberg: IBE within Bayesian framework; normative primacy; systematising theories; priors constrained by explanatory considerations | `01-introduction.md:11,29`; `02-henderson-lipton.md:11`; `06-connections.md:35` | SPECIFIC (`pp. 136, 138--9, 139`) | Looks fair; major quoted phrase verified from author PDF. |
| Henderson: boosting interpretation; constraint-based compatibilism; emergent compatibilism; loveliness; marginal likelihood; Copernicus/Ptolemy; "natural" priors | `01-introduction.md:9,13,15,17,21,23,29`; `02-henderson-lipton.md:13,17,46,54`; `04-transparency.md:33`; `05-defense-inverted.md:13,66,76,80`; `06-connections.md:35`; `07-conclusion.md:23` | SPECIFIC throughout | Strongest citation performance in the paper; key quotations verified locally and no quote-mining concerns found. |
| Carnap: requirement of total evidence / evidence structuring | `01-introduction.md:37` | SPECIFIC (`p. 211`) | Underlying claim is plausible; exact quote as written is not verified. |
| Popper: criticizability as epistemic virtue | `04-transparency.md:11` | SPECIFIC (`p. 36`) | Underlying attribution is plausible; exact quote is not verified. |
| O'Hagan et al.: prior elicitation protocols make priors more transparent | `04-transparency.md:49-51` | MISSING | Explicit unresolved citation marker remains. |
| de Finetti / Ramsey: Dutch-book immunity and coherence background | `03-smuggling-theorem.md:157` | VAGUE | Broadly plausible but not page-pinned. |
| Kaye 2026a/b/c companion-paper claims | `01-introduction.md:35-41`; `03-smuggling-theorem.md:5,167,175,179`; `06-connections.md:13-27`; `07-conclusion.md:29` | Mostly SPECIFIC (`Section` references given) | No quote problem found; I did not independently audit companion manuscripts here. |
| Jaynes: Bayesianism as "the logic of science" | `06-connections.md:47` | MISSING in body | Add explicit citation. |

## Overall Verdict

The paper's **Henderson material is solid** and the broader paraphrase handling is mostly fair. The quote-review bottlenecks are narrower:

1. Fix or dequote the Carnap, Popper, and van Fraassen exact-wording problems.
2. Resolve the `CITATION_NEEDED` for O'Hagan.
3. Add an explicit Jaynes citation.
4. Recheck the Lipton and Okasha direct quotes against the primary texts before any publication-facing draft.
