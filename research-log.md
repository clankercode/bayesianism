# Research Log

## 2026-04-03: Iterated Bayes Limit on Fixed Evidence

### What we did
Investigated the idea of repeatedly updating on the same full body of evidence to see whether a meaningful Bayesian limit exists and whether it could connect to CF-style binary evaluation. Derived the closed form analytically, then built a runnable demo to check the trajectories numerically.

### Key findings
- Repeating the same Bayes update is exactly a **power-posterior** dynamic: `p_i^(t) ∝ p_i^(0) L_i^t`.
- In the binary case, repeated updating gives `O_t = O_0 BF^t`, so any `BF > 1` drives the posterior to `1`, any `BF < 1` drives it to `0`, and `BF = 1` leaves it unchanged.
- In the multi-hypothesis case, the limit selects the **maximum-likelihood hypothesis** (or tie set). Priors wash out only when there is a unique likelihood winner; ties preserve prior ratios inside the tie set.
- This gives a binary-ish verdict structure, but it is not CF-style refutation. It is a hard **likelihood winner / loser** rule produced by reusing the same evidence.
- The limit does **not** solve existing project problems. Mis-individuated evidence gets exponentially over-amplified, and the catch-all still controls the outcome whenever its likelihood is competitive.
- Best use of the idea so far: as a **diagnostic/reductio** or a “Bayes collapses to likelihood maximization in the infinite-power limit” result, not as a constructive repair of Bayesianism.

### Artifacts
- Note: `future-ideas/research/iterated-bayes-limit-note-2026-04-03.md`
- Demo: `demos/iterated-bayes/demo_iterated_bayes_limit.py`

---

## 2026-04-03: Creative Variants on Iterated Bayes

### What we did
Pushed the initial infinite-update idea in more interesting directions rather than stopping at the literal "reuse the same evidence forever" model. Developed three variants: a zero-temperature/live-set reading of the power-posterior limit, a carving-robust survivor rule that respects evidence-individuation ambiguity, and an open-world hypothesis-birth instability test.

### Key findings
- The mathematically clean object is not repeated updating per se, but the **power posterior** family `p_i^(tau) ∝ p_i^(0) L_i^tau`, interpreted as a selector rather than a belief-strength.
- This yields a natural **live-set semantics**: hypotheses with maximal likelihood survive; everything else is eliminated in the limit.
- A more CF-adjacent move is to define **uniform domination across admissible evidence carvings** and eliminate only hypotheses that lose under every carving. This gives a binary live/eliminated partition without multiplying across incompatible individuations.
- Open-world hypothesis birth immediately breaks any strong finality claim: a later-conceived hypothesis with even slightly better likelihood will eventually overturn the current survivor, no matter how tiny its initial weight.
- Best current direction: treat these constructions as a way to expose the limits of Bayesian binaryization, not as a straightforward rescue of Bayesian epistemology.

### Artifacts
- Note: `future-ideas/research/iterated-bayes-creative-variants-2026-04-03.md`
- Demo updates: `demos/iterated-bayes/demo_iterated_bayes_limit.py`

---

## 2026-04-03: Computational Incoherence — "Proves Too Much" Steelman

### What we did
Read the computational-incoherence plan and the attacks brainstorm, then wrote a dedicated steelman memo on the "proves too much" objection. Pulled comparison sources on AGM belief revision, expected utility maximization, Critical Fallibilism, and Mayo's error statistics.

### Key findings
- The strongest objection is not "all ideals are hard" but "your theorem generalizes to all **exact global-state epistemologies**."
- The closest non-Bayesian casualty is **AGM belief revision**, because it also uses logically closed belief sets and idealized global revision operators.
- **Expected utility maximization** is also hit in rich decision problems, but the dialectical damage is smaller because it is primarily a theory of action given beliefs/utilities, not a complete epistemology.
- The best disanalogy is **global vs. local**: Bayesianism requires a globally coherent credence state, whereas **Critical Fallibilism** and **error statistics** work via local criticism or local severity assessments.
- The response is strong enough only if the paper explicitly targets **Bayesianism as a universal, exact, self-contained epistemology**, not Bayesianism simpliciter.
- Weakest point in the defense: local procedural rivals partly escape by promising less. The paper should own that broader anti-completist moral rather than pretending to have a Bayes-only impossibility theorem.

### Output
- Memo: [`papers/computational-incoherence/STEELMAN-proves-too-much.md`](papers/computational-incoherence/STEELMAN-proves-too-much.md)

---

## 2026-04-03: Bayesian Sufficiency Claims — Quote Research

### What we did
Systematic web search for explicit quotes from philosophers, rationalists, statisticians, and AI researchers who claim Bayesian epistemology is sufficient/complete for rational belief revision.

### Key findings
- **Yudkowsky**: "Probability theory is the set of laws underlying rational belief" (strongest explicit identification). Also: "When you *can* use the exact Bayesian calculation... you are done. You will never find a statistical method that yields a *better* answer."
- **Jaynes**: "The unique consistent rules for conducting inference (i.e. plausible reasoning) of any kind" (strongest academic claim).
- **Lindley**: "Statistical inference is firmly based on probability alone."
- **Bernardo & Smith**: "Complete paradigm for both statistical inference and decision-making."
- **LessWrong wiki**: "Bayesian probability theory IS the math of epistemic rationality."
- **Pearl** (counterpoint): "The grammar of probability calculus is insufficient" for causal reasoning.
- **Nobody** explicitly claims model specification is internal to Bayesianism.

### Output
- Full report: [`future-ideas/research/bayesian-sufficiency-claims.md`](future-ideas/research/bayesian-sufficiency-claims.md)

---

## 2026-04-03: Novel Research Directions — 5 New Paper Ideas

### What we did
Dispatched 10 parallel research subagents (5 researchers + 5 sketch writers) to explore novel angles for Bayesian inconsistencies beyond our existing three papers and three future ideas.

### Research phase
5 parallel literature-research agents explored:
1. Logical omniscience and bounded rationality
2. Measure-theoretic paradoxes and parameterization dependence
3. Group/social Bayesian epistemology
4. Bayesianism vs. actual scientific practice
5. Decision-theoretic paradoxes and dynamic inconsistency

Reports saved to `future-ideas/research/`.

### Sketch phase
5 parallel agents turned research reports into detailed future-idea documents:

1. **"The Parameterization Trap"** (`idea-parameterization-trap.md`) — Parameterization choice as a 4th underdetermined input to Bayes' theorem. Scientific examples: wildlife conservation (Lele 2020), physics velocity/slowness (Mosegaard & Curtis 2024). 15 references, 5 demo ideas.

2. **"Computational Incoherence"** (`idea-computational-incoherence.md`) — No tractable agent can maintain Bayesian coherence. Unifies all 3 existing papers under a computational impossibility umbrella. No-escape theorem: coherence + responsiveness + computability are jointly unsatisfiable. 22 references, 4 demo ideas.

3. **"Babel Bayesians"** (`idea-babel-bayesians.md`) — Our single-agent problems amplify in multi-agent settings. Agents with different hypothesis spaces can't meaningfully share posteriors. 3 amplification theorems sketched. 18 references, 4 demo ideas.

4. **"From Indeterminate Beliefs to Paradoxical Decisions"** (`idea-indeterminate-decisions.md`) — Structural problems propagate from epistemology to decision theory. Catch-all → decision reversal, information aversion (via Neth 2023). Dutch Book arguments fail precisely where our critiques apply (Gallow 2019). 17 references, 4 demo ideas.

5. **"The Self-Repair Problem"** (`idea-self-repair-problem.md`) — Bayesian conditionalization can't perform operations on its own structure (model criticism, evidence re-individuation, hypothesis space revision). Formalizes Gelman & Shalizi (2013). 12+ references, 4 demo ideas.

### Priority ranking (impact × novelty × feasibility)
1. Computational Incoherence — unifies existing work, genuinely novel connections
2. The Parameterization Trap — new front (continuous spaces), strong empirical examples
3. From Indeterminate Beliefs to Paradoxical Decisions — makes abstract critiques concrete
4. Babel Bayesians — natural social extension, strong impossibility results
5. The Self-Repair Problem — philosophically compelling, most overlap with existing literature

### Artifacts
- Research reports: `future-ideas/research/` (5 files, ~2500 words each)
- Future-idea sketches: `future-ideas/idea-*.md` (5 files, ~200 lines each)

---

## 2026-04-03: The Evidence Individuation Problem — Paper v1

### What we did
Built the second paper: "The Evidence Individuation Problem: A Foundational Gap in Bayesian Epistemology." This is a standalone paper (Approach D) arguing that Bayesianism specifies *how* to update on evidence but is silent on *what counts as one piece of evidence*.

### Key findings

1. **Two independent arguments**: (a) The Gap — Bayesianism presupposes evidence arrives pre-individuated but provides no internal procedure for individuation. (b) The Fragility — misindividuation produces arbitrarily wrong posteriors undetectable by standard Bayesian self-consistency criteria.

2. **Divergence Theorem**: Alice (knows dependency) vs Bob (treats as independent) diverge by up to 95.5pp. Alice's information is O(1), Bob's is O(n). Verified numerically across 19,400+ parameter configurations.

3. **Undetectability**: Bob passes all 5 standard Bayesian self-consistency checks (probability axioms, conditionalization, Dutch book immunity, probability axioms, self-calibration). Error is in the model, not the procedure.

4. **Literature gap confirmed**: Fitelson (2001) defines confirmational independence but presupposes individuation. Bovens & Hartmann (2003) model dependency as input. Titelbaum (2022) doesn't address it at all. Moretti & Akiba (2007) showed the same problem for *belief* individuation — our paper is the evidence-side counterpart.

5. **Connection to catch-all collapse**: Both inputs to Bayes' theorem are underdetermined. The electromagnetism case shows they compound (triple failure: catch-all x2 + individuation failure + hypothesis space fragmentation).

6. **Confidence Inflation Lemma**: Initially stated as universal, found FALSE via counterexample (p=0.06, q=0.01). Restricted to r_H > 0.5 > r_{¬H} regime, which covers all main examples. Math review caught this — good catch.

### Artifacts

- **Paper**: `papers/evidence-individuation/paper/` (9 markdown sections, ~23,800 words)
- **PDF**: `papers/evidence-individuation/paper/evidence-individuation.pdf` (44 pages)
- **Demos**: 4 computational demos in `papers/evidence-individuation/demos/`
  - Demo 1: Divergence growth (Alice 70% vs Bob 100%)
  - Demo 2: Medical diagnosis (Alice 22% vs Bob 67%, 45pp gap)
  - Demo 3: News cascade (10 outlets: Alice 82% vs Bob 100%)
  - Demo 4: Correlation sensitivity surface
- **Verification**: 3 scripts, 13 checks, all passing
- **Literature review**: `papers/evidence-individuation/docs/literature-review.md`
- **Reviews**: 4 specialist reviews (bayesian, math, argument, quotes)

### Review findings addressed
- Added Solomonoff induction defense (Section 5.7)
- Fixed Confidence Inflation Lemma (restricted parameter regime)
- Fixed Moretti & Akiba citation (wrong year/volume/pages)
- Fixed Pearl quote (was composite paraphrase, now paraphrased properly)
- Scoped "undetectable" claim to standard self-consistency criteria
- Sharpened chicken-and-egg to distinguish from bootstrapping

### What worked well
- Literature review as decision gate (confirmed genuine gap)
- Parallel agent dispatch for demos, sections, reviews
- 4-reviewer specialist review caught real issues (false lemma, wrong citations)
- Building verification scripts before prose (formalize → verify → write)

### Remaining work
- Resolve ~18 CITATION_NEEDED markers (13 confirmed correct, 5 need fixes)
- Some moderate review issues still open (see REVIEW-*.md files)
- Consider adding convergence theorem discussion to rebuttals

---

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
