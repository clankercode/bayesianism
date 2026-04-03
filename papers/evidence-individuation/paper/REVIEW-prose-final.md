# Prose Quality Review (Final Pass)

Reviewer: copy-edit pass focusing on repetition, clarity, references, jargon, transitions, flow, and formatting consistency.

---

## 1. Repetition

### Medical diagnosis example restated nearly verbatim in four places

The lupus/fever-rash-joint-pain example appears in Section 1.2, Section 2.1, Section 3.5, Section 4.1, and Demo 2 (Section 7.2). Sections 1.2 and 4.1 are particularly close -- both set up identical parameters, walk through Alice vs Bob, and quote the same posterior values. Section 3.5 repeats it again with slightly different parameters (p=0.80 vs 0.90). The reader encounters what feels like the same example five times.

**Suggestion:** Section 4.1 should open with a brief "Returning to the medical scenario from Section 1.2, we now vary the parameters..." rather than re-stating the full setup from scratch. Alternatively, drop the full worked example from Section 1.2 and keep only a brief sketch there, reserving the full treatment for Section 4.1.

### News cascade example restated nearly verbatim in four places

Same pattern: Sections 1.2, 3.5, 4.2, and Demo 3 (Section 7.3) each set up the AP wire scenario from scratch. Sections 1.2 and 4.2 are nearly identical.

**Suggestion:** Same fix. The Section 4 versions should reference the Section 1 introduction rather than rebuilding the scenario.

### Meta-analysis example restated in three places

Sections 1.2, 3.5, and 4.3 each present the overlapping-cohorts scenario with the same numbers.

### "Both inputs are underdetermined" thesis restated many times

The abstract, Section 1.5, Section 6.3, Section 8.1, and Section 8.4 each independently state that both sides of Bayes' theorem are underdetermined. This is forgivable as a through-line, but the near-identical phrasing across these sections ("the hypothesis space and the evidence space are underdetermined") could be varied more.

### The "self-reinforcing" / "undetectable" point

The claim that misindividuation satisfies all self-consistency criteria appears in the abstract, Section 1.5, Section 3.4, Section 4.9, Section 5.2, Section 6.2, Section 7.5, and Section 8.1. Each time it lists the same five criteria. Consider a short label (e.g., "the five-check battery") introduced once and referenced by name thereafter.

---

## 2. Unclear Sentences

> "The evidence from each domain was treated as independent because the agent had no theoretical reason to connect them." (Section 4.6, para 2)

Ambiguous antecedent for "them" -- could refer to "the two domains" or "the evidence from each domain." Suggest: "...no theoretical reason to connect the two domains."

> "Below $p + q = 1$, violations can occur for sufficiently large $\delta$: when $q$ is small relative to $1 - p$, Alice's marginalisation over $Z$ extracts more discriminative information from the rare-$Z$ branch than Bob's product formula does." (Section 3.3)

This sentence is dense even for the target audience. The phrase "rare-$Z$ branch" is opaque without working through the math. Consider adding a parenthetical: "...from the rare-$Z$ branch (the $Z=0$ term, which is more probable under $\neg H$ when $q$ is small)..."

> "Carnap's total evidence requirement demands that the agent condition on all available evidence, but 'all available evidence' is ambiguous when observations have hidden common causes." (Section 1.5)

This is clear, but the Carnap requirement hasn't been introduced yet at this point -- it appears formally in Section 2.1. The forward reference is fine but slightly disorienting on first read.

> "The agent's information scales as $O(n)$ in the number of observations, while the true information content is $O(1)$." (Abstract)

A reader unfamiliar with big-O notation in an epistemology context may stumble. The phrase is used repeatedly and is well-explained in Section 3.6, but its first appearance in the abstract is unexplained. Consider adding "grows linearly" and "remains bounded" in parentheses on first use.

---

## 3. Orphaned Forward/Back References

> "as we showed in Section 1" (Section 2.1, line about approach (a) double-counting)

Section 1.2 shows the medical example but uses different parameters (p=0.90, q=0.10, prior=0.15) than Section 2.1's discussion. The back-reference is technically correct but the reader expecting to find the same numbers will be confused.

> "See Section 5.4, where we argue that false precision can lead to worse decisions than honest uncertainty." (Section 2.3)

Section 5.4 is titled "The Problem Is Merely Practical." It does contain the relevant argument (the "perfectly knowledgeable agent" discussion), but the specific claim about false precision leading to worse decisions is not developed there -- it is more asserted than argued. The forward reference slightly overpromises.

> "the triple failure identified in Section 6.4" (Section 4.9)

This is a forward reference from Section 4 to Section 6. It works, but the triple failure is actually first introduced *in* Section 4.6 (electromagnetism), not Section 6.4. Section 6.4 reprises it. Consider referencing "the triple failure first identified in Section 4.6 and developed further in Section 6.4."

---

## 4. Jargon Without Definition

- **"screening-off"** -- used in Section 1.4 without definition. Defined properly only in Section 2.2 (Fitelson's screening-off condition). The Section 1.4 usage is in a literature review, so readers may skim it, but consider a brief gloss on first use: "screening-off (where a common cause renders the evidence items independent)."

- **"d-separation"** -- used in Section 5.5 without definition: "the d-separation criterion reads off conditional independencies from the graph structure." This is Pearl-specific jargon. A parenthetical like "(a graphical criterion for determining which variables are conditionally independent)" would help.

- **"exchangeability"** -- used in Section 5.6 and defined there, which is fine. But it appears briefly in the abstract's list of scope without definition. Since the abstract doesn't use it, this is not a problem.

- **"O(n)" and "O(1)"** -- as noted above, used from the abstract onward without explanation. Define on first use.

- **"XOR" ($\oplus$)** -- used in Section 3.1 to define the observation model. Philosophy readers may not know this. A brief gloss: "$\oplus$ denotes XOR (exclusive or: the output is 1 when exactly one input is 1)" would help.

- **"Neurath's boat"** -- used in Section 1.3 without explanation. Most philosophy readers will know this, but a parenthetical "(the metaphor for revising beliefs while relying on them)" would be costless.

---

## 5. Transition Quality

### Section 3 to Section 4 transition

Section 3 ends with references. Section 4 opens with a good transition sentence linking to Section 3. No issue.

### Section 4 mid-section transition

The "Transition: From Practical to Foundational" sub-header between Sections 4.3 and 4.4 is a good idea but is formatted as a heading rather than as a paragraph. This creates a visual break that suggests a new subsection. Consider making it a regular paragraph within Section 4.3 or a brief italicized bridge paragraph.

### Section 6 to Section 7 transition

Section 6 ends abruptly after Section 6.5 with just references. There is no transition sentence preparing the reader for the computational demonstrations. Section 7 opens with a reasonable bridge, but a closing sentence in Section 6 would help: something like "The next section presents computational demonstrations that put concrete numbers to the divergences discussed throughout the paper."

### Section 7 to Section 8 transition

Section 7.5 ends with a reflective paragraph that naturally leads into the conclusion. This works.

---

## 6. Paragraph-Level Flow

### Section 2.3 "Asymmetry with Other Frameworks" feels misplaced

This subsection argues that the individuation problem is specifically acute for Bayesianism by comparing it to critical rationalism and likelihoodism. The argument is important but it interrupts the flow of Section 2, which is about the foundational gap. The comparison to alternative frameworks might sit better as a standalone subsection in Section 5 (Bayesian Defenses) or Section 8 (Conclusion, where Section 8.5 already discusses alternatives). As it stands, the reader goes: total evidence requirement -> standard responses fail -> *sidebar comparing three frameworks* -> old evidence problem -> belief individuation. The framework comparison breaks the otherwise linear development.

### Section 1.4 (Related Work) is long for an introduction

At roughly 70 lines, the literature review is thorough but heavy for a "setup" section. Consider whether some of this material (especially the detailed descriptions of Novack, Stegenga, Jones) could be moved to an appendix or shortened to one-line summaries with citations.

---

## 7. Formatting Consistency

### Theorem/conjecture formatting

- The **Divergence Theorem** (Section 3.2) is formatted as: `**Theorem (Unbounded Posterior Divergence).**` followed by italicized statement and a proof sketch.
- The **Confidence Inflation Conjecture** (Section 3.3) is formatted as: `**Conjecture (Confidence Inflation).**` followed by italicized statement. Consistent with the theorem.
- The **Undetectability Theorem** (Section 3.4) is formatted as: `**Theorem (Undetectability).**` followed by italicized statement. Consistent.

These are consistent with each other. Good.

### Example formatting

The Section 1.2 examples use bold headers ("**Medical diagnosis.**", "**News reports.**", "**Meta-analysis with overlapping cohorts.**"). Section 4 uses numbered subsection headers (4.1, 4.2, etc.). Section 3.5 uses `####` sub-headers. These are different formatting conventions for essentially the same kind of content (worked examples). This is acceptable since they serve different roles (brief illustrations vs. full treatments vs. quantitative exercises), but the Section 3.5 examples could use bold-header formatting to match Section 1.2 since they are similarly brief.

### Reference formatting

Each section has its own `### References` block at the end. This is consistent across sections. However, the same references appear in multiple sections' lists (e.g., Fitelson 2001 appears in Sections 1, 2, 3, and 5). This is expected for per-section reference lists, but when compiled into a single paper, a unified bibliography would be cleaner. (This may be handled by the typst compilation.)

### The Garber reference in Section 2 has a formatting error

Line 162 of `02-the-gap.md`:
```
- Garber, Daniel (1983). "Old Evidence and Logical Omniscience in Bayesian Confirmation Theory." In J. Earman (ed.), *Testing Scientific Theories*. Minnesota Studies in the Philosophy of Science, vol. 10. University of Minnesota Press, pp. 99--131.- Glymour, Clark (1980). *Theory and Evidence*. Princeton University Press.
```
Two references are concatenated on one line with no line break between them.

---

## Summary of Actionable Items (Priority Order)

1. **Fix the Garber/Glymour concatenated reference** in Section 2 references. (Formatting bug.)
2. **Reduce verbatim repetition of the medical, news, and meta-analysis examples** across Sections 1.2, 3.5, 4.1--4.3, and 7.2--7.3. Back-reference earlier presentations rather than rebuilding from scratch.
3. **Add brief glosses for "screening-off," "d-separation," "XOR," and "O(n)/O(1)"** on first use.
4. **Fix the forward reference in Section 4.9** to point to 4.6 as the origin of the triple failure, not only 6.4.
5. **Strengthen the Section 5.4 discussion** to match the forward reference from Section 2.3 about false precision leading to worse decisions, or soften the forward reference.
6. **Add a closing transition sentence to Section 6** leading into Section 7.
7. **Consider moving Section 2.3 (Asymmetry with Other Frameworks)** or shortening it, as it disrupts the flow of the gap argument.
