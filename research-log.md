# Research Log

## 2026-04-02: The Catch-All Collapse — Paper v1

### What we did
Built the first paper in the bayesian-inconsistencies project: "The Catch-All Collapse: How Residual Hypotheses Undermine Bayesian Epistemology."

**Approach B** from our initial brainstorm — deep focus on the catch-all hypothesis problem as the central structural flaw, with elements from Approaches A (survey) and C (self-undermining).

### Key findings

1. **Posterior Indeterminacy Theorem**: P(Hi|E) = pi*li / (S + pc*λ). The catch-all likelihood λ is a free parameter that creates substantial indeterminacy — up to 37 percentage points in realistic scenarios.

2. **Corollary 4 (Ratio Invariance)**: The catch-all CANNOT reverse the relative ordering of named hypotheses. P(Hi|E)/P(Hj|E) = pi*li/(pj*lj) is independent of λ. This was an unexpected finding that forced intellectual honesty — the catch-all controls absolute confidence, not relative ranking. Still epistemically devastating (90% vs 30% confidence is huge) but must be stated precisely.

3. **Divergent Agents**: Two agents with identical priors and named likelihoods, differing only in P(E|Hc), diverge to a 75pp gap after 8 evidence items. Divergence INCREASES over time, directly challenging convergence theorems.

4. **Three Problems Are One**: Catch-all problem, priors problem, and hypothesis-space reformulation share a common structural root — the impossibility of well-defined catch-all parameters.

5. **Eight defenses rebutted**: Convergence, subjective coherence, MaxEnt, Solomonoff, model conditioning, calibration, imprecise probabilities, hierarchical Bayes.

### What worked
- **Verify-as-you-go methodology**: Writing numerical verification scripts before formal proofs caught the ratio invariance finding (Corollary 4) early, preventing us from overclaiming.
- **Parallel agent dispatch**: 5 demos + verification scripts built simultaneously; 4 paper sections written in parallel. Massive time savings.
- **Specialist review skills**: Bayesian reviewer caught the imprecise probabilities gap; quote checker caught the phlogiston error and misattributed sources.

### What didn't work
- Background agents couldn't use AskUserQuestion (the future-idea-expander agent)
- Some agents hit file permission issues on first attempt
- Sprenger (2020) and Fitelson (2007) citations turned out to be wrong papers for the claims we were making

### Open issues
- ~30 CITATION_NEEDED markers still need source verification
- Defense audit in progress — may need additional defenses
- Lean 4 proofs have one `sorry` (algebraic identity needs careful mathlib work)

### Artifacts
- Paper: `paper/00-abstract.md` through `paper/07-conclusion.md` (~21k words)
- Demos: `demos/demo1-4_*.py` (4 computational demonstrations)
- Proofs: `proofs/lean/CatchAllCollapse/` (Lean 4 formalization)
- Verification: `verification/check_*.py` (5 numerical verification scripts)
- Website: `site/` (interactive presentation with live demos)
- Reviews: `paper/REVIEW*.md` (5 specialist reviews)
- Spec: `docs/superpowers/specs/2026-04-02-catch-all-collapse-design.md`
- Plan: `docs/superpowers/plans/2026-04-02-catch-all-collapse.md`

### Next steps
- Address defense audit findings
- Resolve CITATION_NEEDED markers (requires actual source checking)
- Future papers: Approach A (survey), Approach C (self-undermining), single-hypothesis agent model

## 2026-04-02: The Catch-All Collapse — Continued (Review Loop & Refinements)

### What we did
Executed a comprehensive 3-pass review loop with 4 specialist reviewers, expanded defense arsenal, built production infrastructure (Typst PDF, interactive website), and began citation verification.

### Review Loop Results
Ran full passes of bayesian, math, argument, and quotes reviewers:

**Pass 1** — Critical findings discovered:
- Imprecise probabilities gap (CRITICAL): We were dismissing imprecise probs too quickly without proper technical rebuttal
- Hierarchical Bayes not adequately addressed
- Citation errors identified (Sprenger 2020, Fitelson 2007 were wrong papers)
- Notation inconsistencies
- Phlogiston/caloric confusion in historical example

**Pass 2** — Partial fixes applied:
- Addressed most critical issues from Pass 1
- Minor issues remained in certain sections

**Pass 3** — Convergence achieved:
- All 4 reviewers returned clean reports
- Loop has converged; paper ready for next phase

### Defense Expansion
Grew from 8 to 14 steelmanned defenses, now organized into 5 groups:
1. **Framework-internal repairs** (imprecise probabilities, hierarchical Bayes, Bayesian nonparametrics)
2. **Scope restrictions** (iterative model expansion, Bayesian brain)
3. **Generalized frameworks** (PAC-Bayes)
4. **Dynamic approaches** (none yet, reserved for future)
5. **External defenses** (pragmatic/decision-theoretic, falsificationist Bayesianism)

Key structural fix: "proves too much" response consolidated into thorough treatment in Section 4.15.

### Production Infrastructure
**Typst PDF Pipeline**: Built reusable md-to-typst converter (`tools/md_to_typst.py`) with modular rule registry. Created A4 template (`paper/template.typ`) with academic styling. Fixed table conversion bug (pipe characters inside math expressions). PDF compiles cleanly at ~880KB.

**Interactive Website**: Built Distill.pub-style site with 4 interactive demos. JavaScript Bayesian engine cross-validated against Python reference implementation. Being updated to reflect 14 defenses.

### Citation Verification
67 CITATION_NEEDED markers identified and being resolved by citation-checker agent. All claims now require explicit source verification.

### Artifact Updates
- Paper: ~28k words, 14 steelmanned defenses, 3-pass reviewed
- Skills: 11 total (added citation-checker)
- Review files: 12 review documents (3 passes × 4 reviewers)
- Typst: Fully functional PDF production pipeline
- Website: Interactive demos with validated JS/Python equivalence

### Still In Progress
- Citation verification (67 CITATION_NEEDED markers)
- Lean 4 sorry being attempted
- Website being updated to reflect 14 defenses

### Key Insights from Loop
The 3-pass review loop proved essential — no single pass caught all issues. Critical gap (imprecise probabilities) only surfaced in structured Bayesian review. Historical accuracy (phlogiston/caloric) required domain expert reading. Citation errors would have persisted without quote checker.
- Typst template for final formatted version
