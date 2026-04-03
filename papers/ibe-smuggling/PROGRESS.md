# Progress: The Smuggling Theorem

## Status: Planning Complete

## Phase Tracker

| Phase | Description | Status | Date | Notes |
|-------|-------------|--------|------|-------|
| Planning | Create PLAN.md with thesis, outline, argument structure | DONE | 2026-04-03 | Novelty confirmed; plan created |
| Literature search | Check post-Henderson (2014) work on IBE-Bayesianism | NOT STARTED | | Need to search for: Douven recent work, Schupbach, responses to Henderson |
| Obtain sources | Get Lipton 2004, Weisberg 2009, Okasha 2000, van Fraassen 1989 | NOT STARTED | | Check shared/resources/ and academic-resource-finder |
| Debate trees | Build debate trees for key steelmanning targets | NOT STARTED | | Three trees needed: emergent-compatibilism, independent-inputs, transparency-asymmetry |
| Critical path: Section 3 | Formal construction of the Smuggling Theorem | NOT STARTED | | Write first; if this fails, paper needs restructuring |
| Demo 1 | Smuggling construction numerical demo | NOT STARTED | | Script: demos/smuggling_construction.py |
| Demo 2 | Copernicus/Ptolemy revisited demo | NOT STARTED | | Script: demos/copernicus_ptolemy_revisited.py |
| Critical path: Section 2 | Prior-individuation link (core philosophical argument) | NOT STARTED | | Write second; depends on Section 3 |
| Section 4 | Transparency asymmetry | NOT STARTED | | Can parallel with Section 5 |
| Section 5 | "Prior encodes everything" defense inverted | NOT STARTED | | Depends on Sections 2-4 |
| Section 1 | Introduction | NOT STARTED | | Write after critical path |
| Section 6 | Connections and implications | NOT STARTED | | Write after critical path |
| Section 0 | Abstract | NOT STARTED | | Write last |
| Section 7 | Conclusion | NOT STARTED | | Write last |
| Review round 1 | Bayesian steelman, argument check, quote check | NOT STARTED | | After complete draft |
| Revision | Address review issues | NOT STARTED | | After review round 1 |
| Review round 2 | Final review | NOT STARTED | | After revision |
| Typst conversion | Convert to typst for final PDF | NOT STARTED | | After all reviews pass |

## Decision Gate Log

| Gate | Date | Decision | Rationale |
|------|------|----------|-----------|
| Post-planning novelty check | 2026-04-03 | PROCEED | Henderson (2014), Lipton (2004), Weisberg (2009), Okasha (2000), and van Fraassen (1989) all assume pre-individuated evidence. Our Paper 2 is the first to formalise hypothesis-dependent individuation. No one has connected this to the IBE-Bayesianism debate. Contribution is novel. |

## Key Findings

### From Henderson (2014) analysis
- Henderson distinguishes **constraint-based compatibilism** (Lipton, Weisberg, Okasha) from **emergent compatibilism** (her own view).
- Constraint-based: explanatory considerations constrain prior/likelihood assignment. Henderson argues this lacks independent motivation (Section 6.1).
- Emergent: IBE considerations "emerge" from Bayesian updating with "natural" priors. Henderson's Section 7.2 shows that spreading priors uniformly over parameter spaces can naturally reward simpler/more unified theories.
- **Critical vulnerability:** Henderson uses D throughout without questioning its constitution. Her likelihood formula $Pr(D|T) = \int Pr(D|\theta, T) Pr(\theta|T) d\theta$ assumes a fixed data model. The "natural" prior $Pr(\theta|T)$ that rewards explanatory virtues also implicitly determines what D is.
- Henderson's Copernicus/Ptolemy case study (Section 7.1.3) is our best entry point: a Bayesian who favours Copernicus for explanatory reasons implicitly commits to a different individuation of planetary observations.

### From Paper 2 review
- The Alice/Bob framework (Section 3.1) provides the formal machinery we need for Section 3.
- The Undetectability Theorem (Section 3.4) applies directly: agents who individuate differently both satisfy all Bayesian norms.
- The electromagnetism example (Section 4.5) is directly relevant: it shows how explanatory commitments (unification vs. separation) determine evidence individuation.
- Paper 2's Section 6 (Both Inputs Are Underdetermined) provides the foundation for Section 6 of this paper.

### From brainstorm (Idea 2)
- Idea 2 scored 17/20 (Novelty 4, Impact 4, Feasibility 4, Interest 5).
- Key formal result to construct: two Bayesian agents with different IBE-inspired priors reach opposite conclusions from same data, not because priors differ per se, but because priors induce different evidence individuations.
- Assessed as needing "careful engagement with Henderson/Lipton" --- this is reflected in the plan's emphasis on steelmanning Henderson's emergent compatibilism.

## Open Questions

1. **Does emergent compatibilism escape the smuggling problem?** Henderson argues IBE "emerges" without being encoded. Need to determine whether "natural" priors that reward simplicity/unification can avoid entangling with individuation. Preliminary assessment: no, because the same structural features that make a prior "natural" (spreading probability uniformly over parameter space) also determine the correlation structure of the evidence. But this needs careful analysis.

2. **How strong is the prior-individuation link?** Is it a *necessary* connection (prior always determines individuation) or a *tendency* (prior often determines individuation)? The formal construction in Section 3 needs to show at least one clean case; the philosophical argument in Section 2 should aim for the stronger claim.

3. **What parameter regime makes the individuation-induced component dominate?** For the smuggling theorem to be impressive, we need scenarios where the individuation difference drives most of the posterior gap, not the prior difference. Need to explore the parameter space during demo construction.

4. **Has anyone else connected individuation to the IBE debate?** Literature search needed. If someone has, we need to position our contribution relative to theirs.

## Files

- Plan: `papers/ibe-smuggling/PLAN.md`
- Progress: `papers/ibe-smuggling/PROGRESS.md` (this file)
- Paper sections: `papers/ibe-smuggling/paper/` (empty, awaiting writing)
- Demos: `papers/ibe-smuggling/demos/` (empty, awaiting construction)
- Debate trees: `papers/ibe-smuggling/debate-trees/` (empty, awaiting construction)
- Source idea: `future-ideas/brainstorm-novel-ideas-2026-04-03.md` (Idea 2)
- Key source: `shared/resources/Henderson2014_BayesianismIBE.pdf`
