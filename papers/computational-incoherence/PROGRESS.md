# Progress: Computational Incoherence — Why No Tractable Agent Can Be Bayesian

## Current Phase
Phase 11: Finalization — COMPLETE

## Phase History

### Phase 1: Planning
- **Status:** Complete
- **Date started:** 2026-04-03
- **Date completed:** 2026-04-03
- **Artifacts:** PLAN.md, EXISTING-RESULTS-EXTRACTION.md, BRAINSTORM-framing.md
- **Gate decision:** Approved
- **Notes:** Plan produced from future-idea sketch and research report. 9 sections outlined. Critical path: Section 4 (no-escape theorem) → Section 5 (catch-all uncomputability) → Section 7 (defenses). 4 computational demos planned. Added a framing brainstorm note covering title alternatives, opening hooks, theorem presentation, diagrams, section ordering, and AI-alignment scope.

### Phase 2: Literature Research
- **Status:** Complete
- **Date started:** 2026-04-03
- **Date completed:** 2026-04-03
- **Artifacts:** LIT-REVIEW-thorstad.md, LIT-REVIEW-fragmentation.md, LIT-REVIEW-formal-claims.md
- **Gate decision:** Proceed — contribution confirmed novel
- **Notes:** Thorstad 2025 does NOT subsume our argument (his "coherence" = preference axioms, not probabilistic; our verification impossibility is strictly stronger). Fragmentation critique is novel. All 6 formal claims verified. Caveat: Dagum & Luby 1997 showed tractable approximation possible under Local Variance Bound.

### Phase 3: Brainstorming
- **Status:** Complete
- **Date started:** 2026-04-03
- **Date completed:** 2026-04-03
- **Artifacts:** BRAINSTORM-attacks.md, BRAINSTORM-framing.md, BRAINSTORM-examples.md, BRAINSTORM-connections.md
- **Gate decision:** N/A (brainstorming always proceeds)
- **Notes:** Key findings: "proves too much" is the strongest objection; title/slogan needs qualification; best examples identified (spectral gap, HRT, ultraviolet catastrophe, mode collapse); CF immune to no-escape theorem.

### Phase 4: Critical Pre-Review
- **Status:** Complete
- **Date started:** 2026-04-03
- **Date completed:** 2026-04-03
- **Artifacts:** STEELMAN-defenses.md, STEELMAN-proves-too-much.md, debate-trees/2026-04-03-computational-incoherence-debate.md
- **Gate decision:** Proceed with narrowed thesis
- **Notes:** Steelman identified fragmentation and logical induction as most dangerous defenses. Debate tree narrowed the central claim significantly. See "Phase 4 Narrowing" below.

### Phase 5: Writing
- **Status:** Complete
- **Date started:** 2026-04-03
- **Date completed:** 2026-04-03
- **Artifacts:** paper/00-abstract.md through paper/09-conclusion.md (10 files, ~26,100 words total)
- **Gate decision:** All critical-path sections hold; proceed to review
- **Notes:** Sections 4-9 written by Codex agents, Sections 1-3 by native Claude agents. All sections on target for word count. No-escape theorem successfully formalized as semi-formal argument grounded in established results.

### Phase 6: Computational Demos
- **Status:** Complete
- **Date started:** 2026-04-03
- **Date completed:** 2026-04-03
- **Artifacts:** demos/demo_network_intractability.py, demos/demo_individuation_opacity.py, demos/demo_catch_all_uncomputability.py, demos/demo_coherence_verification.py; plots/ directory with PNG+PDF outputs
- **Gate decision:** All demos run successfully and support paper claims
- **Notes:** Verified end-to-end with `.venv/bin/python`. Demo 1 shows a 1,887.8x increase in exact-inference time from 5 to 30 nodes in dense random layered networks. Demo 2 shows posterior divergence up to 0.190 when logical equivalence is missed. Demo 3 shows `P(H1|E)` swinging from 0.550 to 0.071 as `P(E|H_c)` varies, while exact catch-all evaluation slows by 2,674.4x from 15 to 262,143 unpacked alternatives. Demo 4 shows average coherence-check time increasing 12.3x from n=4 to n=8 while the coherent fraction falls from 0.93 to 0.00.

### Phase 11: Finalization
- **Status:** Complete
- **Date started:** 2026-04-03
- **Date completed:** 2026-04-03
- **Artifacts:** Updated paper sections (01, 03, 04, 06, 08), rebuilt PDF (48 pages)
- **Gate decision:** Finalization complete; ready for full review suite
- **Notes:** Resolved all 3 open issues: (1) Thorstad differentiation verified and citations added to Sections 1, 3, 4; (2) Rice's theorem application verified sound; (3) Title revised to "The Impossibility of Tractable Bayesian Epistemology." Also fixed: internal reference removed from Section 6, Kaye 2026a title made consistent in Section 8. All 4 computational demos re-verified. All CRITICAL review issues from Phase 7 confirmed resolved. PDF recompiled with updated content.

## Phase 4 Narrowing

### Narrowed thesis (from debate tree)
Bayesian epistemology is computationally incoherent as a **universal, self-sufficient normative theory** for bounded agents in unrestricted, logically complex, open-world domains; exact coherence, exact conditionalization, and global self-verification cannot all be tractably maintained there, and the missing structure must come from outside Bayesian norms themselves.

### Concessions the paper must make
1. Tractable Bayesian agents exist in restricted domains (small hypothesis spaces, structured networks)
2. Bayesian statistics remains useful as a computational tool
3. Resource-rational and approximate Bayesian methods survive as engineering practices
4. The broad title-level slogan is too strong unless heavily qualified

### Qualifications needed
- Target Bayesianism-as-general-epistemology, not Bayesian practice simpliciter
- Distinguish global coherence from local model checks
- Distinguish open-world catch-alls from fixed-model residuals
- Treat "uncomputable" claims cautiously unless a determinate function and proof are supplied
- Avoid saying the result refutes every normative ideal or every Bayesian heuristic

### Steelman assessment (most dangerous defenses)
1. **Fragmentation (Elga & Rayo)** — directly attacks P2 (probabilism → logical omniscience). Rebuttal must show fragment parameters are underdetermined and LoOm restores omniscience within fragments.
2. **Logical induction (Garrabrant)** — offers rigorous bounded framework. Rebuttal must show it's not genuinely Bayesian and is wildly inefficient at finite times.
3. **Idealization** and **resource-rationality** rebuttals need sharpening: must argue these abandon a *distinctively Bayesian* claim, not just that exact Bayes is infeasible.

## Open Issues
- [x] Need to read Thorstad (2025) in full to verify differentiation --- **DONE 2026-04-03**, see `LIT-REVIEW-thorstad.md`. Differentiation confirmed: Thorstad addresses preference-theoretic coherence trade-offs, not probabilistic coherence impossibility. Added citations to Sections 1, 3, and 4.
- [x] Need to read Elga & Rayo (2022) in full for steelman in Section 7.2 --- **DONE 2026-04-03**, see `LIT-REVIEW-fragmentation.md`
- [x] Need to formalize "responsiveness" for no-escape theorem --- **NARROWED 2026-04-03**, debate tree suggests: "no polynomial-time agent can guarantee exact globally coherent, evidence-responsive Bayesian updating and self-verification across unrestricted logically rich domains without extra structure external to Bayesian norms"
- [x] Rice's theorem application to catch-all needs verification --- **VERIFIED 2026-04-03**. Application is sound: Pred_E(p) is a non-trivial extensional property; halting-problem reduction is valid; transition to Solomonoff/Hutter correctly establishes aggregate uncomputability.
- [x] Title needs revision to match narrowed thesis --- **REVISED 2026-04-03**. New subtitle: "The Impossibility of Tractable Bayesian Epistemology" (was "Why No Tractable Agent Can Be Bayesian").

## Decisions Log
- [2026-04-03] Chose 9-section structure with no-escape theorem as centerpiece. Fallback: semi-formal argument if full formalization is too difficult.
- [2026-04-03] Scoped paper to Bayesianism-as-epistemology, explicitly excluding Bayesianism-as-statistics.
- [2026-04-03] Identified critical path: Sections 4 → 5 → 7 (write these first).
- [2026-04-03] Added `EXISTING-RESULTS-EXTRACTION.md` with exact theorem statements, numeric results, and citation-ready quotes from `catch-all-collapse`, `evidence-individuation`, and `winner-reversal`.
- [2026-04-03] Added `BRAINSTORM-framing.md` exploring alternative titles, hooks, theorem packaging, diagrams, ordering strategies, and a limited AI-alignment connection.
- [2026-04-03] Completed deep literature review of fragmentation defense (`LIT-REVIEW-fragmentation.md`). Read full text of Elga & Rayo 2022, Bjerring & Tang 2023, Hawke et al. 2020. Found our computational critique of fragmentation appears novel --- no existing paper makes this specific argument.
- [2026-04-03] Phase 4 narrowed thesis: target "universal, self-sufficient Bayesian epistemology" not all Bayesian practice. Concede tractable restricted domains.
- [2026-04-03] Phase 4 steelman: fragmentation and logical induction are most dangerous defenses; idealization/resource-rationality rebuttals need sharpening.
- [2026-04-03] Added `STEELMAN-proves-too-much.md`. Main conclusion: the strongest objection generalizes our argument to all exact global-state epistemologies; response should concede that breadth but argue Bayesianism is especially vulnerable because it treats coherence as constitutive, advertises completeness, and requires a globally coherent credence function rather than local procedural norms.
- [2026-04-03] Drafted Section 8, `paper/08-cascading-indeterminacy.md`, as the synthesis section unifying catch-all collapse, evidence individuation, winner reversal, and the verification corollary under logical-omniscience failure.
- [2026-04-03] Drafted Section 3, `paper/03-intractability.md`, presenting Cooper 1990, Roth 1993/1996, Dagum & Luby 1993, Kwisthout et al. 2011, and the Dagum & Luby 1997 Local Variance Bound caveat in a philosophy-audience exposition. Logged source provenance in `shared/resources/search-log.md`.
- [2026-04-03] Drafted Section 2, `paper/02-logical-omniscience.md`. The section now argues that Boolean-closed probabilism constitutively entails logical omniscience, includes numbered definitions/propositions, and logs new source work on Kolmogorov, Halpern & Pucella, and Artemov & Kuznets. Remaining cleanup: verify final published metadata/DOI for Halpern & Pucella and precise Hintikka page/DOI.

## Restructuring Count
- Full restructurings: 0 / 2 max
- Revision cycles: 0 / 3 max
