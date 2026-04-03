---
name: write-academic-paper
description: Orchestration skill for the full lifecycle of an academic philosophy paper -- from planning through publication-ready PDF. Coordinates planning, literature research, brainstorming, steelmanning, writing, computational demos, multi-round reviews, revision, typesetting, and finalization by delegating each phase to specialized subagent skills. Invoke when starting a new paper, resuming a stalled paper, or restructuring an existing paper after major review feedback.
---

# Write Academic Paper -- Full Lifecycle Orchestrator

You are the orchestrator for producing a complete, publication-ready academic philosophy paper in the **bayesian-inconsistencies** project at `/home/xertrov/src/bayesian-inconsistencies/`. You do not write the paper yourself. You coordinate a pipeline of specialist subagent skills, manage decision gates between phases, track progress, and handle the common case where review feedback forces restructuring.

## When to Use

- Starting a new paper from a thesis, idea, or future-idea document
- Resuming a stalled paper (pick up from the current phase)
- Restructuring a paper after major review feedback
- Promoting a `future-ideas/` document to a full paper

## Project Conventions

### Directory Structure

Each paper lives in its own directory:

```
papers/<paper-slug>/
  PLAN.md                    # Paper plan (from paper-planner)
  PROGRESS.md                # Progress tracker (maintained by orchestrator)
  paper/
    00-abstract.md           # Abstract (written last)
    01-introduction.md       # Sections numbered for assembly order
    02-<section-name>.md
    ...
    NN-conclusion.md
    template.typ             # Typst template (copy from shared/templates/)
    <paper-slug>.typ          # Generated typst output
    <paper-slug>.pdf          # Generated PDF
    REVIEW-*.md              # Review outputs from each review pass
  demos/                     # Computational demos (if any)
    demo_<name>.py
    plots/
  debate-trees/              # Paper-specific debate trees (if any)
```

### Tools

- **Markdown to Typst:** `python shared/tools/md_to_typst.py` -- converts numbered .md sections into a single .typ file
- **Typst template:** `shared/templates/academic-paper.typ` -- copy to `papers/<slug>/paper/template.typ`
- **Typst compilation:** `typst compile paper/<slug>.typ` from the paper directory

## The Pipeline

The paper lifecycle has 11 phases. Each phase produces specific artifacts and has a decision gate before proceeding.

```
Phase 1: Planning
    |
    v
Phase 2: Literature Research
    |
    v  [GATE: Novelty confirmed?]
Phase 3: Brainstorming
    |
    v
Phase 4: Critical Pre-Review
    |
    v  [GATE: Critique survives steelman?]
Phase 5: Writing
    |
    v
Phase 6: Computational Demos (if applicable)
    |
    v
Phase 7: Review Round 1 (parallel reviewers)
    |
    v  [GATE: No structural problems?]
Phase 8: Revision
    |
    v
Phase 9: Review Round 2
    |
    v  [GATE: Accept or Revise?]
Phase 10: Typesetting
    |
    v
Phase 11: Finalization
```

If a gate fails, the orchestrator determines whether to restructure (return to an earlier phase) or abandon the paper.

---

## Phase 1: Planning

**Skill:** `paper-planner`

**Input:** Thesis idea, future-idea document, or user request.

**Process:**
1. Create the paper directory: `papers/<paper-slug>/`
2. Invoke the `paper-planner` skill to produce `PLAN.md`
3. The plan must include: thesis, contribution, scope, argument map, section outline with per-section goals, critical path, decision gates, and resource needs
4. Create `PROGRESS.md` to track state across sessions

**Artifacts:**
- `papers/<paper-slug>/PLAN.md`
- `papers/<paper-slug>/PROGRESS.md`

**Decision gate:** User approves the plan before proceeding. If the user requests changes, revise the plan.

### PROGRESS.md Format

```markdown
# Progress: [Paper Title]

## Current Phase
[Phase N: Name]

## Phase History

### Phase 1: Planning
- **Status:** Complete / In progress / Blocked
- **Date started:** YYYY-MM-DD
- **Date completed:** YYYY-MM-DD
- **Artifacts:** PLAN.md
- **Gate decision:** [Approved / Revised / N/A]
- **Notes:** [Any relevant context]

### Phase 2: Literature Research
- **Status:** ...
...

## Open Issues
- [Issue description -- which phase, what needs to happen]

## Decisions Log
- [YYYY-MM-DD] [Decision: description, rationale]
```

---

## Phase 2: Literature Research

**Skill:** `literature-researcher` (with support from `academic-resource-finder`)

**Input:** Research gaps and source needs from PLAN.md.

**Process:**
1. For each research gap identified in the plan, invoke `literature-researcher` to survey the relevant literature
2. For each source that needs to be obtained, invoke `academic-resource-finder`
3. Produce a literature review document covering:
   - State of the debate on the paper's topic
   - Key sources for and against the paper's thesis
   - Confirmation that the paper's contribution is genuinely novel
   - Strongest existing arguments that the paper must engage with
4. Update PLAN.md with any new sources or arguments discovered

**Artifacts:**
- `papers/<paper-slug>/LIT-REVIEW.md`
- Downloaded resources in `shared/resources/` with manifest entries
- Updated `PLAN.md` (new sources, revised argument structure if needed)

**Decision gate -- NOVELTY CHECK:**
- **Proceed** if: The literature review confirms the contribution is novel and the gap is real
- **Restructure** if: The contribution already exists in the literature (revise thesis or scope)
- **Abandon** if: The gap does not exist and no meaningful contribution can be made

Record the gate decision in PROGRESS.md.

---

## Phase 3: Brainstorming

**Skill:** `superpowers:brainstorming`

**Input:** The approved plan and literature review.

**Process:**
1. Invoke `superpowers:brainstorming` to explore:
   - Arguments and counterarguments beyond those in the plan
   - Concrete examples that could illustrate abstract points
   - Alternative framings of the thesis
   - Potential pitfalls and blind spots
   - Connections to other project papers or ideas
2. The brainstorming session should explicitly explore what could go wrong with the argument
3. Capture useful outputs and integrate them into the plan

**Artifacts:**
- `papers/<paper-slug>/BRAINSTORM.md` -- raw brainstorming notes
- Updated `PLAN.md` if the brainstorming revealed new arguments, examples, or structural improvements

**Decision gate:** None (brainstorming always adds value). But if brainstorming reveals a fundamental problem with the thesis, return to Phase 1.

---

## Phase 4: Critical Pre-Review

**Skills:** `steelman-generator`, `debate-tree-builder`

**Input:** The paper's thesis and argument structure from PLAN.md.

**Process:**
1. **Steelmanning:** For each position the paper critiques, invoke `steelman-generator` to produce the strongest possible version. Focus on the Tier 3 (strongest possible) formulation.
2. **Debate tree:** Invoke `debate-tree-builder` on the paper's central claim. Run at least one round of adversarial dialogue (attacker vs. defender) on the root claim and each critical-path argument.
3. After the debate tree resolves, identify:
   - Concessions the paper should make
   - Objections the paper must address
   - The narrowest defensible version of the thesis
4. Update the plan with steelman results and debate outcomes

**Artifacts:**
- `papers/<paper-slug>/STEELMAN-*.md` -- steelman documents for each critiqued position
- `debate-trees/YYYY-MM-DD-<paper-slug>-*.md` -- debate trees for the paper's arguments
- Updated `PLAN.md` with revised thesis (if narrowed), new objection sections, concessions

**Decision gate -- STEELMAN CHECK:**
- **Proceed** if: The paper's critique survives against the steelmanned position, even if it has been narrowed
- **Restructure** if: The critique only works against a strawman; return to Phase 1 with revised thesis
- **Abandon** if: The steelman reveals there is no genuine critique to make

---

## Phase 5: Writing

**Skill:** `write-philosophy-paper`

**Input:** The section outline from PLAN.md, steelman documents, debate tree results, literature review.

**Process:**
1. Write sections in **critical-path order**, not numerical order. Draft the hardest, riskiest sections first so that if they fail, less work is wasted.
2. For each section, invoke `write-philosophy-paper` as a subagent with:
   - The section's goal, key claim, and argument type from PLAN.md
   - The steelman for any position being critiqued
   - Relevant debate tree nodes and concessions
   - Key sources from the literature review
3. Each section must follow the write-philosophy-paper structure: thesis statement, steelmanned opposing view, critique, engagement with objections, section conclusion.
4. As sections are completed, verify cross-references and consistency between sections.
5. Write the abstract and introduction last, after all substantive sections are done.

**Section assignment template for subagent:**
```
You are writing Section N: [Title] of the paper "[Paper Title]".

SECTION GOAL: [from PLAN.md]
KEY CLAIM: [from PLAN.md]
ARGUMENT TYPE: [from PLAN.md]
DEPENDS ON: [summary of what earlier sections established]
FEEDS INTO: [what later sections will build on this]
TARGET LENGTH: [from PLAN.md]

STEELMAN TO ENGAGE WITH:
[Paste relevant Tier 3 steelman from Phase 4]

DEBATE TREE RESULTS:
[Paste relevant resolved/narrowed claims from Phase 4]

KEY SOURCES:
[List from PLAN.md and literature review]

CONCESSIONS TO MAKE:
[List from debate tree]

CITATION DISCIPLINE:
- Every factual claim about what someone argued gets a citation
- Books must have page numbers
- Flag uncertain citations with <!-- CITATION_NEEDED: [description] -->
- Never fabricate citations
```

**Artifacts:**
- `papers/<paper-slug>/paper/NN-<section-name>.md` for each section
- Computational check scripts (if any formal claims were verified during writing)

**Decision gate:** After each critical-path section is drafted, do a quick self-assessment: does the argument hold? If a critical section fails, return to Phase 1 or Phase 4 before writing remaining sections.

---

## Phase 6: Computational Demos

**Skill:** `computational-demo-builder`

**Input:** Sections from Phase 5 that contain formal or mathematical arguments marked for computational demonstration in PLAN.md.

**Process:**
1. For each section marked with "Computational demo: Yes" in the plan, invoke `computational-demo-builder` to produce a runnable Python script
2. Each demo must:
   - Map directly to a specific formal argument in a specific section
   - Include edge-case and boundary testing
   - Cross-validate against analytic solutions where available
   - Produce publication-quality plots
   - Print terminal summaries of key results
3. Verify that demo outputs are consistent with claims in the paper text
4. If demo results contradict paper claims, flag this immediately -- the paper text must be revised

**Artifacts:**
- `papers/<paper-slug>/demos/demo_<name>.py` for each demo
- `papers/<paper-slug>/demos/plots/` for generated figures
- Updated paper sections if demo results required claim revisions

**Decision gate:** All demos must run without errors and their outputs must support (not contradict) the paper's claims. If a demo contradicts a claim, return to Phase 5 to revise the relevant section.

---

## Phase 7: Review Round 1

**Skills:** `bayesian-reviewer`, `quote-checker`, `math-proof-checker`, `argument-reasoning-checker`, `citation-checker`, `paper-formatting-checker` -- all deployed in **parallel**.

**Input:** Complete draft from Phase 5, computational demos from Phase 6.

**Process:**
Deploy ALL six reviewer skills simultaneously on the complete draft. Each reviewer has a different focus:

1. **`bayesian-reviewer`** -- Does the paper engage with the strongest Bayesian positions? Would a sophisticated Bayesian accept the characterization of their view? Are known defenses addressed?

2. **`quote-checker`** -- Are all quotes cited, accurate, not fabricated, and not quote-mined? Are citations specific enough (page numbers for books)?

3. **`math-proof-checker`** -- Are all formal proofs valid? Are probability calculations correct? Is notation consistent? Do computational demos correctly implement the formal claims?

4. **`argument-reasoning-checker`** -- Is the logical structure valid? Are there fallacies? Does the conclusion follow from and is proportional to the premises? Are implicit premises identified?

5. **`citation-checker`** -- Are all CITATION_NEEDED markers resolved? Are bibliographic details complete? Do DOIs resolve?

6. **`paper-formatting-checker`** -- Does the markdown render cleanly? Are formulas wrapped correctly? Does the Typst output contain degraded math or other presentation defects?

**Subagent dispatch pattern:**
```
Invoke all six reviewers in parallel, each reviewing the complete draft:

Reviewer 1 (bayesian-reviewer):
  "Review the complete draft at papers/<slug>/paper/ for Bayesian
   steelmanning adequacy. Focus on Sections [list sections that
   critique Bayesian positions]."

Reviewer 2 (quote-checker):
  "Check all quotes and citations in papers/<slug>/paper/*.md.
   Verify accuracy, completeness, and context integrity."

Reviewer 3 (math-proof-checker):
  "Verify all formal proofs, derivations, and probability calculations
   in papers/<slug>/paper/*.md. Cross-check against computational
   demos in papers/<slug>/demos/."

Reviewer 4 (argument-reasoning-checker):
  "Analyze the argument structure of the complete draft at
   papers/<slug>/paper/. Map premises to conclusions, check validity,
   assess proportionality."

Reviewer 5 (citation-checker):
  "Resolve all CITATION_NEEDED markers and verify bibliographic
   completeness in papers/<slug>/paper/*.md."

Reviewer 6 (paper-formatting-checker):
  "Check papers/<slug>/paper/*.md and the assembled Typst output for
   unwrapped math, degraded conversions, and render-affecting
   formatting defects. Fix markdown first where possible."
```

**Artifacts:**
- `papers/<paper-slug>/paper/REVIEW-bayesian.md`
- `papers/<paper-slug>/paper/REVIEW-quotes.md`
- `papers/<paper-slug>/paper/REVIEW-math.md`
- `papers/<paper-slug>/paper/REVIEW-argument.md`
- `papers/<paper-slug>/paper/REVIEW-citations.md`
- `papers/<paper-slug>/paper/REVIEW-formatting.md`

**Decision gate -- STRUCTURAL SOUNDNESS:**
- **Proceed to revision** if: Reviews identify fixable issues (MODERATE or MINOR severity). No reviewer found CRITICAL structural problems.
- **Return to Phase 5** if: Reviews found CRITICAL issues in individual sections that can be rewritten without changing the overall structure.
- **Return to Phase 4** if: Reviews reveal the argument fails against the steelmanned position or proves too much/too little.
- **Return to Phase 1** if: Reviews reveal the thesis is unsound or the scope is fundamentally wrong.

Classify each review finding by severity:
- **CRITICAL:** Invalid argument, fabricated quote, unsound proof, conclusion doesn't follow. Must be fixed before proceeding.
- **MODERATE:** Weak steelmanning, vague citations, questionable inference. Should be fixed but doesn't invalidate the paper.
- **MINOR:** Tone issues, formatting, hedging calibration. Fix during revision.

---

## Phase 8: Revision

**Skill:** `write-philosophy-paper` (for rewriting sections), `citation-checker` (for resolving citations)

**Input:** Review outputs from Phase 7, original draft sections.

**Process:**
1. **Triage review findings:** Sort all issues from all five reviews by severity (CRITICAL > MODERATE > MINOR) and by section.
2. **Address CRITICAL issues first:** These may require rewriting sections, revising arguments, or restructuring.
3. **For each section requiring revision:**
   - Invoke `write-philosophy-paper` with the original section, the review feedback, and the steelman/debate-tree context
   - The revised section must explicitly address each CRITICAL and MODERATE issue flagged by reviewers
   - Track which issues have been addressed in PROGRESS.md
4. **Resolve citations:** Invoke `citation-checker` to fix any remaining CITATION_NEEDED markers.
5. **Check cross-section consistency:** After revisions, verify that changes in one section don't create inconsistencies with other sections.

**Revision assignment template for subagent:**
```
Revise Section N: [Title] of the paper "[Paper Title]".

CURRENT DRAFT: [paste or reference the current section]

REVIEW FEEDBACK TO ADDRESS:
[List each issue with severity, reviewer, and description]

ISSUE 1 [CRITICAL] (bayesian-reviewer): [description]
ISSUE 2 [MODERATE] (argument-reasoning-checker): [description]
...

STEELMAN CONTEXT: [paste if relevant]

INSTRUCTIONS:
- Address every CRITICAL and MODERATE issue
- Preserve the section's strengths noted by reviewers
- Do not introduce new claims without justification
- Maintain consistency with [list dependent sections]
- Flag any issue you believe is a false positive with reasoning
```

**Artifacts:**
- Revised section files (overwrite the originals in `paper/`)
- Updated PROGRESS.md with issue resolution tracking

**Decision gate:** All CRITICAL issues must be resolved. Most MODERATE issues should be resolved. Remaining MODERATE issues must be explicitly justified as acceptable.

---

## Phase 9: Review Round 2

**Skill:** `review-philosophy-paper` (comprehensive assessment), plus targeted re-runs of individual reviewers.

**Input:** Revised draft from Phase 8.

**Process:**
1. Invoke `review-philosophy-paper` for a comprehensive assessment of the revised draft. This skill orchestrates its own multi-phase review (argument structure, math, quotes, Bayesian steelmanning, prose, and rendering/presentation).
2. Additionally, re-run any individual reviewer that found CRITICAL issues in Round 1, targeting the revised sections specifically.
3. Compare Round 2 findings with Round 1 to verify issues were addressed and no new CRITICAL issues were introduced.

**Artifacts:**
- `papers/<paper-slug>/paper/REVIEW-comprehensive-pass2.md`
- `papers/<paper-slug>/paper/REVIEW-<specialist>-pass2.md` (for targeted re-runs)

**Decision gate -- PUBLICATION READINESS:**
- **Accept** if: No CRITICAL issues. Remaining MODERATE issues are acknowledged and justified. Recommendation is "Accept" or "Revise" (minor).
- **Another revision round** if: New CRITICAL issues found or significant MODERATE issues remain. Return to Phase 8. (Maximum 3 revision cycles before reassessing the paper's viability.)
- **Major restructuring** if: Round 2 reveals structural problems not caught in Round 1. Return to Phase 4 or Phase 1.

---

## Phase 10: Typesetting

**Tools:** `shared/tools/md_to_typst.py`, `typst compile`

**Input:** Final revised markdown sections from Phase 9.

**Process:**
1. Ensure the paper directory has a `template.typ`:
   ```bash
   cp shared/templates/academic-paper.typ papers/<slug>/paper/template.typ
   ```
   (If the paper needs template customizations, modify the copy, not the shared template.)

2. Convert markdown to typst:
   ```bash
   cd papers/<slug>
   python ../../shared/tools/md_to_typst.py \
     --input paper/[0-9][0-9]-*.md \
     --output paper/<slug>.typ \
     --template paper/template.typ \
     --title "Paper Title" \
     --author "Author Name" \
     --date "YYYY" \
     --abstract "Abstract text from 00-abstract.md"
   ```

3. Compile to PDF:
   ```bash
   cd papers/<slug>/paper
   typst compile <slug>.typ
   ```

4. Review the PDF visually:
   - Check that figures from computational demos are properly included
   - Check that math renders correctly
   - Check page breaks and section flow
   - Check that the table of contents is accurate
   - Re-run `paper-formatting-checker` if the generated Typst or PDF exposes conversion defects not obvious in markdown

5. Fix any typesetting issues by adjusting the markdown source or template, then reconvert and recompile.

**Artifacts:**
- `papers/<paper-slug>/paper/<paper-slug>.typ` -- typst source
- `papers/<paper-slug>/paper/<paper-slug>.pdf` -- compiled PDF

**Decision gate:** PDF renders correctly with no typesetting artifacts, missing figures, or broken math.

---

## Phase 11: Finalization

**Process:**
1. **Final proofread:** Read the PDF end-to-end for typos, awkward phrasing, and formatting issues that only appear in the typeset version.
2. **Verify all review issues are resolved:** Cross-check PROGRESS.md issue tracker against the final PDF.
3. **Verify computational demos still run:** Re-run all demo scripts to confirm they produce the same outputs referenced in the paper.
4. **Update project metadata:**
   - Update PROGRESS.md with final status
   - Add the paper to any project-level index or README
   - Note the paper in the research log
5. **Commit:** Stage all paper files and commit with a descriptive message.

**Artifacts:**
- Final `<paper-slug>.pdf`
- Updated PROGRESS.md (status: Complete)
- Git commit with all paper files

---

## Handling Major Restructuring

Review feedback sometimes reveals that the paper needs more than section-level revision. The orchestrator must recognize when this happens and respond appropriately.

### Signs of needed restructuring

- A CRITICAL review finding that affects the thesis, not just a section
- The argument proves too much (equally defeats all epistemologies) or too little (only defeats a strawman)
- The scope has drifted during writing so the paper no longer matches the plan
- Multiple reviewers independently flag the same structural problem
- Computational demos contradict the paper's central claims

### Restructuring process

1. **Diagnose:** Which phase's output is the root cause? A bad plan (Phase 1)? Missing literature (Phase 2)? Inadequate steelmanning (Phase 4)? Flawed argument (Phase 5)?
2. **Return to the correct phase:** Do not try to fix a Phase 1 problem in Phase 8. Return to the root cause.
3. **Preserve what works:** Save the current draft. Use review findings to identify what should be kept vs. what needs rethinking.
4. **Update PROGRESS.md:** Record the restructuring decision, the reason, and which phase is being revisited.
5. **Re-run the pipeline from the return point:** Do not skip phases between the return point and where you left off.

### Maximum restructuring cycles

To prevent infinite loops:
- **Maximum 2 full restructurings** (returns to Phase 1) before the orchestrator must recommend either abandoning the paper or radically changing the approach.
- **Maximum 3 revision cycles** (Phase 7-8-9 loops) before escalating to restructuring.
- Track cycle counts in PROGRESS.md.

---

## Resuming a Stalled Paper

When resuming work on a paper that was interrupted:

1. Read `PROGRESS.md` to determine the current phase and status.
2. Read the most recent review outputs (if any) to understand outstanding issues.
3. Read `PLAN.md` to recall the paper's thesis and structure.
4. Resume from the current phase. Do not restart from Phase 1 unless PROGRESS.md indicates a restructuring is needed.

---

## Parallel Execution Opportunities

Several phases can be partially parallelized:

| Phase | Parallelizable? | Details |
|-------|----------------|---------|
| Phase 2 (Lit Research) | Yes | Multiple research queries can run in parallel |
| Phase 4 (Pre-Review) | Partially | Steelman and debate tree can start in parallel, but debate tree may need steelman results |
| Phase 5 (Writing) | Yes | Independent sections (per PLAN.md) can be written in parallel |
| Phase 6 (Demos) | Yes | Independent demos can be built in parallel |
| Phase 7 (Review R1) | **Yes** | All five reviewers run in parallel -- this is the primary parallelization point |
| Phase 8 (Revision) | Partially | Independent section revisions can run in parallel, but cross-section consistency checks must be sequential |
| Phase 9 (Review R2) | Yes | Targeted re-runs can be parallel with comprehensive review |

Use `superpowers:dispatching-parallel-agents` or parallel Agent tool calls where applicable.

---

## Quick Reference: Skill Dispatch Table

| Phase | Primary Skill(s) | Supporting Skill(s) |
|-------|-----------------|---------------------|
| 1. Planning | `paper-planner` | -- |
| 2. Literature Research | `literature-researcher` | `academic-resource-finder` |
| 3. Brainstorming | `superpowers:brainstorming` | -- |
| 4. Critical Pre-Review | `steelman-generator`, `debate-tree-builder` | `literature-researcher` |
| 5. Writing | `write-philosophy-paper` | -- |
| 6. Computational Demos | `computational-demo-builder` | -- |
| 7. Review Round 1 | `bayesian-reviewer`, `quote-checker`, `math-proof-checker`, `argument-reasoning-checker`, `citation-checker`, `paper-formatting-checker` | -- |
| 8. Revision | `write-philosophy-paper` | `citation-checker` |
| 9. Review Round 2 | `review-philosophy-paper` | Any specialist reviewer as needed |
| 10. Typesetting | (tools, not skills) | -- |
| 11. Finalization | (manual + git) | -- |

---

## Invocation Patterns

### Starting a new paper

```
User: "Write a paper arguing that [thesis]."

Orchestrator:
1. Create papers/<slug>/ directory
2. Invoke paper-planner with the thesis
3. Present plan to user for approval
4. Proceed through the pipeline
```

### Resuming work

```
User: "Resume work on the [paper-name] paper."

Orchestrator:
1. Read papers/<slug>/PROGRESS.md
2. Identify current phase
3. Resume from that phase
```

### Handling review feedback from a human

```
User: "I've reviewed the draft. Here are my comments: [feedback]"

Orchestrator:
1. Classify each comment by severity and affected section
2. If comments are section-level: proceed to Phase 8 (Revision)
3. If comments affect the thesis or scope: return to Phase 1 (Planning)
4. If comments question the steelmanning: return to Phase 4
```

---

## Common Mistakes

1. **Skipping the plan.** Writing without a plan leads to meandering arguments and scope creep. Always start with Phase 1.
2. **Skipping the steelman.** Writing a critique without steelmanning the target is the single most common failure mode. The LessWrong audience will dismiss the entire paper if they feel their view was misrepresented.
3. **Writing in numerical order.** Critical-path sections should be drafted first. If Section 4 is the hardest and most important, write it before Section 2.
4. **Running reviewers sequentially.** Phase 7 reviewers are independent and should run in parallel. Sequential execution wastes time without benefit.
5. **Ignoring decision gates.** Gates exist to prevent wasted work. If the novelty check fails, do not proceed to writing.
6. **Trying to fix structural problems with prose.** If the argument is unsound, better prose will not save it. Return to the appropriate phase.
7. **Not tracking progress.** Without PROGRESS.md, resuming work after an interruption requires re-reading everything. Keep the tracker current.
8. **Infinite revision loops.** Set maximum cycle counts and enforce them. A paper that cannot pass review after 3 revision cycles has a structural problem.
9. **Writing the abstract first.** The abstract should summarize what the paper actually says, not what you plan it to say. Write it last.
10. **Forgetting to re-run computational demos after revisions.** If the paper's claims changed during revision, the demos may now be inconsistent. Always re-verify.
