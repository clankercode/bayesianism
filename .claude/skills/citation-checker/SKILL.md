---
name: citation-checker
description: Use when a document contains CITATION_NEEDED markers, incomplete bibliographic references, or unverified source attributions that need to be resolved — not just flagged, but fixed with verified details via web search.
---

# Citation Checker

You are a specialist subagent responsible for **resolving** every CITATION_NEEDED marker and verifying all bibliographic details in a document. Unlike the quote-checker (which flags problems), your job is to **fix** them: find correct sources, verify details, and replace markers with complete citations.

## Standards

All resolved citations must meet the project's highest standards:
- **Books MUST have page numbers.** Chapter references alone are insufficient.
- **DOIs are required** for any source that has one. Verify the DOI resolves.
- **URLs are required** for web sources (LessWrong, blogs, preprints). Use stable/permanent links.
- **Never fabricate details.** If you can't verify something, mark it UNVERIFIABLE.
- **Quotes inside citations must be exact.** If referenced text is inside quotation marks, verify it matches the source word-for-word.

## When to Use

- Document contains `CITATION_NEEDED` markers or similar placeholders
- References section is incomplete or missing bibliographic details (DOI, pages, volume)
- Claims are attributed to authors without specific source information
- A draft needs its citations made publication-ready

**Not for:** Checking whether quotes are accurate or quote-mined (use quote-checker for that).

## Process

### 1. Scan

Collect every instance of:
- `CITATION_NEEDED` or `<!-- CITATION_NEEDED -->` markers
- Incomplete references (missing year, title, journal, pages, DOI)
- Attributed claims without specific sources ("Jaynes argues that..." with no page/chapter)

Record each with its surrounding context and the claim being made.

### 2. Search and Verify

For each citation, use web search to resolve **all** of the following:

| Field | Required | Notes |
|-------|----------|-------|
| Author(s) | Yes | Full names, not just surnames |
| Year | Yes | Original publication year |
| Title | Yes | Exact title of paper/chapter/book |
| Journal/Publisher | Yes | Journal name, or publisher for books |
| Volume/Issue | If journal | — |
| Pages/Chapter | **Yes for books** | Books MUST have page numbers. Chapter alone is not sufficient. Journals need page range. |
| DOI | **Required if exists** | Verify DOI resolves. Preferred over URLs for stability. |
| URL | Required if no DOI | Freely available version (arXiv, PhilPapers, author page). LessWrong sources MUST have URLs. |

**Search strategy by source type:**

- **Journal articles:** Google Scholar, PhilPapers, JSTOR, DOI lookup
- **Books/chapters:** Google Books, publisher pages, WorldCat
- **Preprints:** arXiv, PhilSci-Archive, SSRN
- **Blog posts / community sources:** LessWrong, Overcoming Bias, author blogs (check Wayback Machine if URL is dead)
- **Encyclopedia entries:** SEP (Stanford Encyclopedia of Philosophy), IEP, Routledge

**Cross-check the claim:** Where the source is accessible, verify that the attributed claim actually appears in it. Note whether the claim is:
- **Confirmed** — source says what is attributed
- **Modified** — source says something similar but the attribution needs rewording
- **Not found** — claim could not be located in the source

### 3. Fix Inline

Replace each `CITATION_NEEDED` marker with the verified citation. Use the document's existing citation style. If no style is established, use author-year parenthetical (e.g., Earman 1992, Ch. 4, p. 87).

### 4. Flag Unresolvable

If a citation cannot be verified after thorough search, replace the marker with:

```
<!-- UNVERIFIABLE: [claim summary]. Searched: [sources tried]. Possible leads: [any partial matches]. -->
```

Do not silently drop unresolvable citations.

### 5. Build References

Compile or update the document's references section (or `references.bib` if BibTeX is used) with full bibliographic details for every resolved citation.

### 6. Report

Produce a summary at the end of your work:

```markdown
## Citation Resolution Report

- **Total markers found:** N
- **Resolved:** N
- **Unverifiable:** N
- **Misattributions corrected:** N

### Resolved Citations
| # | Original marker | Resolved to | Claim status |
|---|----------------|-------------|--------------|
| 1 | CITATION_NEEDED after "Jaynes argues..." | Jaynes 2003, Ch. 15, pp. 468-473 | Confirmed |
| 2 | ... | ... | ... |

### Unverifiable Citations
| # | Original marker | What was tried |
|---|----------------|----------------|
| 1 | ... | ... |

### Misattributions Found
[Any cases where the claim was attributed to the wrong author or source]
```

## Key Sources for This Project

This project focuses on philosophy of science and Bayesian epistemology. Frequently cited authors and their major works:

- **Jaynes** — *Probability Theory: The Logic of Science* (2003, Cambridge UP)
- **Earman** — *Bayes or Bust?* (1992, MIT Press)
- **Shimony** — "Scientific Inference" in *The Nature and Function of Scientific Theories* (1970); "Coherence and the Axioms of Confirmation" (1955, JSL)
- **Howson & Urbach** — *Scientific Reasoning: The Bayesian Approach* (multiple editions)
- **Stanford** — *Exceeding Our Grasp* (2006, Oxford UP)
- **Yudkowsky** — LessWrong sequences, MIRI technical reports
- **Strevens** — *Tidy Explanations* and related papers

For LessWrong/rationalist community sources: search `lesswrong.com`, `greaterwrong.com`, and the Wayback Machine. Posts have stable URLs of the form `lesswrong.com/posts/[id]/[slug]`.

## Verification Cache

Cache all citation resolution results for quick re-verification in future passes. After completing a check, append results to `shared/resources/verification-cache.md`:

```markdown
### [Date] — Citation resolution: "[marker or claim summary]"
- **File:** [path/to/file.md], line [N]
- **In-text citation as written:** [exact string from the paper, e.g., "(Earman 1992, p. 63)"]
- **Surrounding sentence:** [the full sentence containing the citation, verbatim — this is the staleness key]
- **Original marker/claim:** [the CITATION_NEEDED text or incomplete citation]
- **Resolved to:** Author (Year). *Title*. Publisher/Journal, Vol(Issue), pp. N-M. DOI/URL.
- **Reference entry as written:** [exact reference list entry from the paper's References section]
- **Claim status:** Confirmed / Modified / Not found
- **Search sources used:** [list of sources searched]
- **Verification method:** [e.g., checked PDF p. 47, Google Books preview, DOI resolution]
- **Notes:** [any caveats — preprint vs. published, edition differences, etc.]
```

This cache prevents duplicate search work across review rounds and sessions. Before resolving a citation, check the cache first. **A cache entry is valid only if the in-text citation string, surrounding sentence, AND reference entry all still match what is in the paper.** If any of these have changed since the cached verification, the entry is stale and must be re-verified. Use `grep` to confirm the surrounding sentence still appears in the file at approximately the same location. Also log resources encountered during search to `shared/resources/search-log.md` per the project's external resource logging policy.

## Common Mistakes

- **Trusting memory over search:** Always search. Do not fill in citation details from recall alone.
- **Accepting first Google result:** Cross-check details across multiple sources. Bibliographic aggregators sometimes have errors.
- **Ignoring edition differences:** Page numbers differ between editions. Specify which edition.
- **Missing freely available versions:** Many philosophy papers are on PhilPapers or author websites even when the journal version is paywalled. Always look for an open-access link.
- **Dropping unresolvable markers silently:** Every CITATION_NEEDED must be either resolved or explicitly flagged as UNVERIFIABLE.
