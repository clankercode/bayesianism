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
- Typst template for final formatted version
