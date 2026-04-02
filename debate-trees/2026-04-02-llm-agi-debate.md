---
title: "Debate Tree: LLMs Will Not Lead to AGI"
slug: llm-agi-debate
created: 2026-04-02
mode: research
tree_type: debate
status: resolved-partial
scope: "Whether current LLM architectures can reach AGI, what knowledge gaps exist, and whether AGI will resemble human cognition"
root: "LLMs will not lead to AGI; fundamentally new knowledge is required; AGIs will instead resemble human minds"
---

# Debate Tree: LLMs Will Not Lead to AGI

## Goal

Resolve the compound claim: (1) LLMs will not lead to AGI, (2) fundamentally new knowledge is required, (3) AGIs will resemble human minds.

## Scope

- In scope: LLM architectures, scaling laws, RLHF/RLAIF, CoT, tool use, agents, AGI definitions, LLM limitations, theories of general intelligence, Pearl's causal hierarchy, open-ended evolution criteria, CR/CF epistemology
- Out of scope: timelines, specific company capabilities, safety/alignment, economic impacts, consciousness/sentience

## Legend

- `topic` / `D` / `R` / `S` / `Q` / `Alt`: node tags (see README.md)
- `open` / `resolved-correct` / `resolved-incorrect` / `parked`: statuses
- `src` / `inferred` / `todo`: provenance

## Tree

- [R0][topic][open][inferred] LLMs will not lead to AGI; fundamentally new knowledge is required; AGIs will instead resemble human minds. [note 1]
  - [Q3][Q][resolved-correct][inferred] Verdict depends on AGI definition. Under AGI-capability, attacker leads. Under AGI-creative, defender leads. Root evaluated under AGI-creative. [note 2]
  - [S1][S][open][inferred] Sub-claim 1: LLMs will not achieve AGI regardless of further scaling. [note 3]
    - [S-RC][S][open][src] SUPPORT: Rung collapse — NTP = Rung 1 (association); knowledge creation needs Rung 2-3 (intervention/counterfactual). CausalT5K confirms all frontier LLMs show rung collapse. Attacker did not respond. [note 19]
      - [D-RC.1][D][open][inferred] Causal Hierarchy Theorem applies to passive observation; LLM agents may implement genuine Rung 2 interventions. ERM fix proposed within LLM paradigm. [note 20]
    - [S-AE][S][open][src] SUPPORT: Aleatoric Entrenchment — outcome-based learning reinforces correct answers from incorrect causal models. Attacker did not respond. [note 21]
      - [D-AE.1][D][open][inferred] ERM fix addresses this within LLM paradigm; if it works at scale, the gap is engineering. [note 22]
    - [S-PL][S][open][inferred] SUPPORT: Program-level argument — CoT doesn't change the TYPE of program. Still NTP at each step. Gradient descent on NTP hasn't produced knowledge creation. Attacker did not respond. [note 23]
    - [D1][D][open][inferred] Scaling shows no ceiling; new capabilities emerge at each scale. [note 4]
      - [R1.1][R][open][inferred] Some emergent abilities are measurement artifacts (Schaeffer et al. 2023). [note 5]
        - [D1.1.1][D][open][src] Schaeffer only showed SOME abilities are artifacts; in-context learning is a real qualitative capability.
        - [D1.1.2][D][open][inferred] Smooth capability accumulation can still yield qualitative transitions.
      - [R1.2][R][open][inferred] Rung collapse: NTP provides no gradient signal for Rung 2-3 reasoning, regardless of scale. [note 6]
      - [D1.2][D][parked][inferred] Inference-time scaling is a new paradigm; IMO 2025 gold via extended reasoning. [note 7]
    - [D2][D][open][inferred] The gap may be quantitative, not qualitative. THE CRUX. [note 8]
      - [R2.1][R][open][inferred] LLMs fail systematically on genuinely novel OOD tasks (ARC-AGI-3: <1%, humans 100%).
        - [D2.1.1][D][open][src] OOD failure claim outdated: o3 88% ARC-AGI-1, AIME 86.7%, Claude 37.6% ARC-AGI-2.
        - [D2.1.2][D][open][inferred] Humans also fail on novel OOD tasks; rate of generalization improves with scale.
        - [D2.1.3][D][open][src] CWMI framework shows LLMs build internal causal world models (FSPA=0.08). [note 9]
      - [R2.2][R][open][inferred] Gap is architectural: optimization (fixed target) vs error correction (open-ended). Fast horse ≠ slow car. [note 10]
      - [S-ARC3][S][open][src] SUPPORT: ARC-AGI-3 — frontier LLMs <1%, humans 100%, CNN+graph 12.58%. [note 13]
        - [D-ARC3.1][D][open][inferred] ARC-AGI-1 fell from 0% to 88% in ~2 years; trajectory may repeat. But argument from pattern, not mechanism.
      - [D2.2][D][open][src] IMO 2025: gold-medal natural-language reasoning from near-stock LLMs. [note 11]
        - [R2.2a][R][open][inferred] IMO = well-defined puzzles with given verification criteria; not open-ended knowledge creation. [note 12]
    - [D3][D][open][inferred] "AGI" is underspecified; definition determines verdict. [note 14]
      - [R3.1][R][open][inferred] AGI should include autonomous novel knowledge creation (AGI-creative).
        - [D3.1.1][D][open][inferred] Deutschian definition is non-standard; loads conclusion into premise.
          - [R3.1.1][R][open][inferred] Definition was agreed by both sides. "Non-standard" ≠ wrong; appeal to popularity is not decisive.
        - [D3.1.2][D][open][inferred] Novel knowledge creation is continuous, not binary; LLMs already produce novel outputs.
    - [D4][D][open][inferred] Scaffolded systems blur the LLM boundary. Reading (b) accepted: LLM as core component. [note 15]
      - [R4.1][R][open][inferred] If scaffolding is where intelligence lives, LLM alone is insufficient.
        - [D4.1.1][D][open][inferred] Brain also has scaffolded subsystems; no intelligence meets "sufficient in isolation."
        - [D4.1.2][D][open][inferred] If LLM+scaffolding=AGI, then LLMs LED TO AGI. Distinction without practical difference.
        - [D4.1.3][D][open][src] STOP framework: LLM recursively designs its own scaffolding (17%→53% SWE-Bench). [note 16]
          - [R4.1.3][R][open][inferred] STOP optimizes within a fixed objective (SWE-Bench score). This is optimization toward a given target, not open-ended knowledge creation.
      - [R4.2][R][open][inferred] Scaffolding necessity SUPPORTS S2: the scaffolding design IS new knowledge. [note 17]
    - [D11][D][open][src] IMO 2025 gold from near-stock LLMs demonstrates capabilities beyond "interpolation." [note 18]
      - [R11.1][R][open][inferred] IMO = well-defined problems. Test for AGI: can system identify new questions, conjecture theorems, explain why?
    - [D-Scale][D][open][inferred] Scaling is wrong metric: unlimited scaling within NTP can't change computation type. [note 24]
      - [R-Scale.1][R][open][inferred] Defender concedes analogy overstates; LLMs DO generalize. Honest version is a conjecture.
    - [D13][D][open][src] STOP + AlphaEvolve: self-improving LLM agents. [note 25]
      - [R13.1][R][open][inferred] STOP optimizes within fixed objective (SWE-Bench score). AlphaEvolve operates within human-defined problem spaces. Both are optimization, not open-ended knowledge creation.
  - [S1'][S][open][inferred] REFINED Sub-claim 1: LLMs as currently trained (NTP+RLHF) are insufficient for AGI. Modifications needed may build on LLMs but constitute new knowledge. [note 26]
  - [S2][S][open][inferred] Sub-claim 2: Fundamentally new knowledge is required for AGI. [note 27]
    - [S-OPT][S][open][inferred] SUPPORT: Optimization (fixed target) ≠ CR/CF error correction (open-ended, no fixed endpoint). LLMs are products of optimization. Attacker did not respond. [note 34]
      - [D-OPT.1][D][open][inferred] Boundary may be blurry; RL with self-play generates new problems. Rich reward may approximate open-ended error correction.
    - [S-OE][S][open][inferred] SUPPORT: Open-ended evolution conditions (Soros & Stanley 2014) — LLMs fail (2) co-evolving environment and (3) agency. MODES test proposed. [note 35]
      - [D-OE.1][D][open][inferred] Conditions are for evolutionary systems, not cognitive; "agency" begs the question. Hughes et al. 2024 see LLMs as components of path to ASI.
      - [D-OE.2][D][open][src] Agentic LLMs satisfy (2) via multi-agent co-evolution, self-play; satisfy (3) via AgentEvolver self-questioning, AI Scientist, Deep Research. [note 36]
    - [D5][D][open][inferred] "Fundamentally new knowledge" is vague/unfalsifiable. [note 28]
      - [R5.1][R][open][inferred] Gap is specific: theory of open-ended knowledge creation. Partially formalized via Pearl, Chollet AIT, Soros & Stanley. Falsification criteria stated. [note 29]
        - [D5.1.1][D][open][inferred] Evolution produced knowledge creators without theory. Engineering may precede theory.
          - [R5.1.1][R][open][inferred] Evolution IS a conjecture-criticism process (mutation=conjecture, selection=criticism). LLM training is NOT — NTP optimizes a fixed objective. The theory was implemented by evolution even without articulation.
        - [D5.1.2][D][open][inferred] Deutsch's account is philosophical, not computational.
        - [D5.1.3][D][open][src] Constructor theory: 12+ years, zero implementations. Popperian AGI: 60 years, zero implementations. [note 30]
          - [R5.1.3][R][open][inferred] Principle-to-implementation gap is normal (Turing 1936 → practical computers took decades). ERM is a partial implementation being developed now.
    - [D6][D][open][inferred] AI advances combine known elements; new knowledge may exist in scattered form. [note 31]
      - [R6.1][R][open][inferred] Recombination is engineering; each advance involved new EXPLANATORY insight.
        - [D6.1.1][D][open][inferred] Engineering/theory boundary is porous and post-hoc.
          - [R6.1.1][R][open][inferred] Operationalized: "new knowledge" = new explanation of WHY (e.g., self-attention eliminates sequential bottleneck), not new combination of WHAT.
        - [D6.1.2][D][open][inferred] Computational cognitive science didn't produce AGI either; no existence proof that theory is sufficient.
          - [R6.1.2][R][open][inferred] S2 claims theory is NECESSARY, not SUFFICIENT. CogSci provided important insights but not a complete theory of open-ended knowledge creation.
    - [D7][D][open][inferred] "New knowledge needed" was said before every breakthrough; track record is poor. [note 32]
      - [R7.1][R][open][inferred] Past claims were about narrow capabilities; AGI is about universal capability.
        - [D7.1.1][D][open][inferred] Same claim was made about every prior "impossible" capability.
        - [D7.1.2][D][open][inferred] If every advance is reclassified as "narrow" post-hoc, claim is unfalsifiable.
          - [R7.1.2][R][open][inferred] Level 3 falsification criteria were pre-committed (autonomous scientific discovery, >85% ARC-AGI-3), not post-hoc.
      - [R7.2][R][open][inferred] Historical pattern CONFIRMS S2: every advance DID require new ideas.
      - [R7.3][R][open][inferred] No universal capability has ever been achieved by scaling a non-universal system. Calculator→computer is discontinuous. Attacker did not respond. [note 33]
    - [D15][D][open][inferred] Engineering preceded theory historically: steam engines before thermodynamics, vaccines before germ theory. [note 37]
      - [R15.2][R][open][inferred] All historical examples (steam engines, vaccines, flight) were NARROW capabilities. No universal capability has been engineered without theory. R7.3 is the direct answer.
    - [D16][D][open][inferred] Dilemma: if "new knowledge" = any insight, trivially true. If specific kind, must show it can't emerge from LLM paradigm.
      - [R16.2][R][open][inferred] Takes second horn: specific kind = theory of open-ended knowledge creation. Rung collapse shows NTP systematically fails to produce Rung 2-3 competence — the specific gap can't emerge from the NTP training objective.
    - [D17][D][open][src] Synthetic data bypasses data wall; scaling laws hold for synthetic data (SynthLLM 2025).
      - [R17.1][R][open][inferred] Synthetic data doesn't address rung collapse. More Rung 1 training data (even synthetic) still produces Rung 1 programs. The bottleneck is the training objective, not the data.
    - [D12-sci][D][open][src] AI Scientist v2 (Sakana 2025) achieved autonomous workshop-level publication. [note 38]
      - [R12-sci.1][R][open][inferred] Workshop-level, ML-about-ML domain, known hallucination issues. "Why LLMs Aren't Scientists Yet" (2026) documents 3/4 autonomous research attempts failing at evaluation, coherence, OOD reasoning.
  - [S3][S][open][inferred] Sub-claim 3: AGIs will resemble human minds. Defender abandoned original formulation. [note 39]
    - [D8][D][open][inferred] Flight/planes analogy: different architectures solve the same problems.
      - [R8.1][R][open][inferred] Resemblance is at epistemic architecture level, not substrate.
        - [D8.1.1][D][open][inferred] LLMs with CoT already do conjecture (generation) and criticism (self-correction).
        - [D8.1.2][D][open][inferred] "Error correction" is so abstract it's compatible with current LLM architectures.
          - [R8.1.2][R][open][inferred] Distinguish metric-optimization (Level 1), pattern-matched critique (Level 2), and explanatory criticism (Level 3). Only Level 3 is genuine conjecture-criticism. Current LLMs do Level 1-2.
      - [R8.2][R][open][inferred] Flight is narrow (diverse solutions). Universal capabilities are more constrained — all universal computers share Turing completeness regardless of substrate. [note 40]
    - [D9][D][open][inferred] Human minds have severe limitations; AGI should diverge.
      - [R9.1][R][open][inferred] Claim is about general epistemic architecture, not biological limitations.
        - [D9.1.1][D][open][inferred] "Conjecture + criticism" trivially satisfied by evolutionary algorithms, MCTS, LLM+verifier.
          - [R9.1.1][R][open][inferred] Distinguish metric-optimization loops from explanatory-criticism loops. Generate-and-filter ≠ explanatory conjecture-criticism. The latter requires understanding WHY something fails, not just THAT it scores low.
    - [D10][D][parked][inferred] We don't understand minds well enough for blueprint. Circular with S2. [note 41]
      - [R10.1][R][open][inferred] Only key computational principles needed (Popperian epistemology), not full brain model.
        - [D10.1.1][D][open][inferred] No algorithm implements "open-ended conjecture generation."
        - [D10.1.2][D][open][src] Zero Popperian AGI implementations in 60 years. LLMs: rapid progress.
        - [D10.1.3][D][open][inferred] If purely philosophical, can't rule out LLMs instantiating the relevant process.
    - [D18][D][resolved-incorrect][inferred] Chinese Room: "understanding vs pattern matching." Defender escapes via functional framing.
      - [R18.1][R][resolved-correct][inferred] All claims are functional (can system do X?), not phenomenological.
    - [D20][D][open][inferred] S3 is unfalsifiable: any AGI would be retroactively classified as "resembling human minds." [note 42]
      - [R20.1][R][open][inferred] Falsification criterion: system achieving Level 3 knowledge creation through a mechanism not recognizable as conjecture-criticism-error-correction.
    - [D18-MR][D][open][src] Multiple realizability (Putnam 1967): same function realized by radically different substrates. [note 49]
  - [Q1][Q][parked][todo] What cognitive science findings constrain AGI architecture?
  - [Q2][Q][parked][todo] How to operationalize "novel knowledge creation"? (Partially: Level 1/2/3 + MODES + CausalT5K)
  - [Q-hybrid][Q][parked][inferred] Would Chollet-style hybrid systems count as "LLMs leading to AGI"?
  - [Q-ERM][Q][open][todo] Does ERM successfully address rung collapse at scale?
  - [S3''][S][open][inferred] REFINED Sub-claim 3: AGIs must be universal explainers — sharp threshold analogous to Turing completeness. Formally ungrounded but philosophically supported. [note 43]
    - [S-JU][S][open][inferred] SUPPORT: Jump-to-universality pattern — discrete thresholds exist in computation, writing, numerals. May exist for explanation. [note 44]
      - [D-JU.1][D][open][inferred] Analogy is suggestive but ungrounded. Turing completeness has a formal definition; "universal explainer" does not.
    - [S-SUB][S][open][inferred] SUPPORT: Computational universality ≠ explanatory universality. Both sides agreed. Laptop is Turing-complete but doesn't create knowledge. [note 46]
      - [D-SUB.1][D][open][inferred] If explanation is computable, any Turing-complete substrate can in principle implement it.
        - [R-SUB.1][R][open][inferred] Capacity ≠ having the right program. Gradient descent on NTP converges to Rung 1 programs. [note 47]
    - [D16-form][D][open][inferred] "Universal explainer" has no formal definition comparable to "universal Turing machine." Central open problem. [note 45]
      - [R16-form.1][R][open][inferred] Like "effective procedure" pre-Turing: meaningful without formalization. Partial formalizations: Pearl's causal hierarchy, Chollet's AIT, constructor theory, open-ended evolution.
    - [D-TC0][D][resolved-incorrect][inferred] TC0 limitation applies only to single-pass transformers. CoT: P-equivalent. Sufficient context: Turing-complete (Li & Wang 2025). Defender retracted.
    - [D17-crs][D][open][inferred] "Creativity beyond search space" is unfalsifiable without knowing manifold boundaries.
    - [S-AP][S][open][inferred] SUPPORT: AlphaProof conjecture-verify architecture — success from adding exactly the structure S3'' describes. [note 48]
      - [D-AP.1][D][open][inferred] IMO 2025 achieved same results WITHOUT formal verification. Specific architecture not necessary.
      - [R-AP.1][R][open][inferred] Extended reasoning IMPLICITLY implements conjecture-criticism. This supports S3'': effective reasoning converges toward that structure even without explicit design.
    - [D18-MR2][D][open][src] Multiple realizability (Putnam 1967) against S3''. [note 49]

## Root-Resolving Frontier

R0 conjunction is effectively **refuted** (S3 original abandoned, S1 original too strong) but marked `open` because sub-attacks on refined versions remain.

**Surviving refined claim** (S1' + S2 + S3''):
- **S1'** unrefuted. Support nodes S-RC, S-AE, S-PL stand unanswered by attacker.
- **S2** unrefuted by decisive criticism. D15, D16, D17, D12-sci now have reply nodes (R15.2, R16.2, R17.1, R12-sci.1).
- **S3''** open. Support S-JU unrefuted but formalization demand D16-form also unresolved.

**Central crux:** [D2] — is the Level 2→3 gap quantitative or qualitative?

**Blocking open nodes:**
- [D2] quantitative vs qualitative gap
- [D16-form] can "universal explainer" be formally defined?
- [D-SUB.1] / [R-SUB.1] can the right program be found within the LLM paradigm?

**All open leaf nodes:**

- [D-RC.1] ERM fix for rung collapse within LLM paradigm
- [D-AE.1] ERM fix suggests gap is engineering
- [S-PL] Program-level: CoT doesn't change program type
- [D1.1.1] Schaeffer scope narrower than claimed
- [D1.1.2] Smooth accumulation can yield qualitative transitions
- [R1.2] Rung collapse as structural ceiling on NTP
- [D2.1.1] OOD failure claim outdated
- [D2.1.2] Rate of generalization improves with scale
- [D2.1.3] CWMI: LLMs build causal world models
- [R2.2] Gap is architectural (optimization vs error correction)
- [D-ARC3.1] ARC-AGI-1 trajectory may repeat
- [R2.2a] IMO = well-defined puzzles
- [R3.1.1] Definition was agreed by both sides
- [D3.1.2] Novel knowledge creation is continuous
- [D4.1.1] Brain also has scaffolded subsystems
- [D4.1.2] LLM+scaffolding=AGI means LLMs led to AGI
- [R4.1.3] STOP optimizes within fixed objective
- [R4.2] Scaffolding necessity supports S2
- [R11.1] IMO = well-defined problems
- [R-Scale.1] Defender concedes analogy overstates
- [R13.1] STOP/AlphaEvolve are optimization, not open-ended
- [S1'] Refined S1
- [D-OPT.1] Optimization/error-correction boundary may be blurry
- [D-OE.1] Soros & Stanley conditions for evolutionary systems
- [D-OE.2] Agentic LLMs satisfy conditions (2) and (3)
- [R5.1.1] Evolution IS conjecture-criticism; LLM training is NOT
- [D5.1.2] Deutsch is philosophical, not computational
- [R5.1.3] Principle-to-implementation gap is normal
- [R6.1.1] New knowledge = new explanation of WHY
- [R6.1.2] S2 claims necessity, not sufficiency
- [D7.1.1] Same claim made about every prior capability
- [R7.1.2] Level 3 criteria pre-committed, not post-hoc
- [R7.2] Every advance DID require new ideas
- [R7.3] No universal capability from scaling non-universal system
- [R15.2] Historical examples were all narrow capabilities
- [R16.2] Rung collapse shows gap can't emerge from NTP
- [R17.1] Synthetic data doesn't address rung collapse
- [R12-sci.1] AI Scientist v2: workshop-level, ML-about-ML, 3/4 failures
- [D8.1.1] LLMs with CoT already do conjecture-criticism
- [R8.1.2] Distinguish Level 1/2/3 error correction
- [R8.2] Universal capabilities more constrained than narrow
- [R9.1.1] Distinguish metric-optimization from explanatory-criticism
- [D10.1.1] No algorithm for open-ended conjecture
- [D10.1.2] Zero Popperian implementations in 60 years
- [D10.1.3] Can't rule out LLMs instantiating the process
- [R20.1] Falsification: Level 3 via non-conjecture-criticism mechanism
- [D18-MR] Multiple realizability (Putnam 1967)
- [D-JU.1] Universality analogy ungrounded without formal definition
- [R16-form.1] Like "effective procedure" pre-Turing
- [R-SUB.1] Gradient descent on NTP converges to Rung 1 programs
- [D17-crs] "Creativity beyond search space" unfalsifiable
- [D-AP.1] IMO 2025 achieved results without formal verification
- [R-AP.1] Extended reasoning implicitly implements conjecture-criticism
- [D18-MR2] Multiple realizability against S3''
- [Q-ERM] Does ERM address rung collapse at scale?

## Secondary Open Questions

- [Q1][Q][parked] What cognitive science findings constrain AGI architecture?
- [Q2][Q][parked] How to operationalize "novel knowledge creation"? (Partially: Level 1/2/3 + MODES + CausalT5K)
- [Q-hybrid][Q][parked] Would Chollet-style hybrid systems count as "LLMs leading to AGI"?
- [Q-ERM][Q][open] Does ERM successfully address rung collapse at scale?

## Provisional Resolutions

- **R0 as stated:** effectively refuted (conjunction fails) but `open` due to live sub-nodes
- **S1 original:** effectively refuted ("won't lead to" too strong)
- **S1' (refined):** unrefuted
- **S2:** unrefuted
- **S3 original:** effectively refuted (abandoned)
- **S3'' (refined):** open (philosophical support but formalization gap)

## Notes

**[note 1]** R0 is a conjunction of S1, S2, S3. Conjunction fails because S3 original was abandoned and S1 original was conceded as too strong. The refined version (S1' + S2 + S3'') survives with S1' and S2 unrefuted and S3'' open.

**[note 2]** AGI-capability = human-level task performance across domains. AGI-creative = autonomous generation of novel explanatory knowledge. Both sides committed to definitions. Under AGI-capability, S1 likely falls. Under AGI-creative, S1' stands. Debate conducted under AGI-creative.

**[note 3]** Both sides agreed S1 as originally stated is too strong. Refined to S1'. Attacker's D4, D4.1.2, D11 provide unrefuted criticisms of S1's original framing.

**[note 4]** Pre-training scaling plateaus documented (Sutskever NeurIPS 2024; arXiv:2412.16443). Attacker conceded. Inference-time scaling remains open (D1.2).

**[note 5]** Schaeffer et al. 2023 (NeurIPS): some emergent abilities disappear under continuous metrics. Scope narrower than blanket "emergence is fake."

**[note 6]** arXiv 2602.11675 (Feb 2026): autoregressive training provides no gradient signal to distinguish P(Y|X) from P(Y|do(X)). CausalT5K confirms across 6 frontier LLMs. GPT-5.2 shows 3.7% rung collapse persistence.

**[note 7]** Parked: empirical question. IMO 2025 gold via extended reasoning is evidence. Monitor ARC-AGI scores and autonomous discovery attempts.

**[note 8]** THE CRUX. IMO 2025 gold (attacker) vs ARC-AGI-3 <1% (defender). Defender frames gap as architectural (optimization vs error correction); attacker frames as quantitative.

**[note 9]** arXiv 2507.19855: CWMI demonstrates LLMs learning internal causal models (FSPA=0.08). Challenges rung collapse argument. Defender has not responded.

**[note 10]** Optimization converges to fixed point. CR/CF error correction is open-ended. Attacker conceded the distinction has merit but argues boundary is blurry.

**[note 11]** Gemini Deep Think and OpenAI reasoning model: gold-medal IMO 2025, natural-language reasoning, no formal verification. "Very close to main Gemini model."

**[note 12]** Defender: (1) problem selection external, (2) verification criterion given, (3) domain closed. Narrows D11 but doesn't fully refute it. Reduces to D2.

**[note 13]** ARC-AGI-3 (March 2026): interactive open-ended reasoning. Best AI: 12.58% (CNN + graph search). Best LLM: 0.37%. Humans: 100%.

**[note 14]** Both sides committed to definitions: attacker to AGI-capability, defender to AGI-creative. Definition determines verdict.

**[note 15]** Reading (b) = LLM as core component, not bare model. Both sides accepted.

**[note 16]** STOP (NeurIPS 2025, arXiv 2504.15228): LLM recursively improves own code, discovering beam search and genetic algorithms.

**[note 17]** If scaffolding necessary, its design IS the "new knowledge" S2 claims.

**[note 18]** Refutes "mere interpolation" framing. Does NOT refute S1' because IMO is Level 2 (given problem), not Level 3 (autonomous problem identification).

**[note 19]** Pearl's Ladder: Rung 1=association, Rung 2=intervention, Rung 3=counterfactual. Causal Hierarchy Theorem proves higher rungs irreducible to lower. NTP is Rung 1. Strongest formalization of prediction/explanation gap.

**[note 20]** Physical Grounding Theorem: actions satisfying actuator independence implement valid do-operations. ERM proposed as fix within LLM paradigm — proves asymptotic recovery of interventional distributions. Key tension: defender's own evidence contains a proposed fix.

**[note 21]** arXiv 2602.11675: "outcome-based learning reinforces correct answers from incorrect causal models." Testable via CausalT5K detection-correction tier.

**[note 22]** ERM is an add-on to LLM architectures. If it works, defender's own evidence shows LLMs + engineering can address the gap.

**[note 23]** Turing completeness is about substrate capacity; the question is what PROGRAM the system runs. Gradient descent on NTP produces Rung 1 programs.

**[note 24]** Calculator analogy: scaling can't change computation type. Defender concedes analogy overstates — LLMs DO generalize.

**[note 25]** STOP + AlphaEvolve: existence proofs of self-improving LLM-based systems.

**[note 26]** S1' is the agreed surviving version. Both sides effectively accept it.

**[note 27]** S2 has no unrefuted decisive criticism. D15, D16, D17, D12-sci now have reply nodes.

**[note 28]** Partially answered by falsification criteria. Sub-attacks (D5.1.1-D5.1.3) challenge necessity.

**[note 29]** Partial formalizations: Pearl's causal hierarchy, Chollet's AIT, Soros & Stanley 2014, constructor theory.

**[note 30]** Track record: Popperian/CR approach has zero implementations. LLMs have rapid measurable progress.

**[note 31]** Each historical "recombination" involved a new explanatory insight (WHY, not just WHAT).

**[note 32]** D7 is the "boy who cried wolf" objection. R7.3 (universality disanalogy) is the strongest reply, unanswered by attacker.

**[note 33]** Jump from non-universal to universal is always discontinuous. Depends on S3'' (that explanation has a universality threshold).

**[note 34]** Optimization has fixed target; CR/CF error correction has no fixed target. Attacker did not respond. Skeptic noted boundary may be blurry.

**[note 35]** Four conditions (Soros & Stanley 2014). Attacker responded that agentic LLMs satisfy (2) and (3). MODES test accepted by both; park pending results.

**[note 36]** Multi-Agent Evolve, AgentEvolver, AI Scientist v2, Deep Research cited as evidence agentic LLMs satisfy conditions.

**[note 37]** Historical pattern: engineering before theory. R15.2 answers: all examples were NARROW capabilities; R7.3 addresses universality.

**[note 38]** AI Scientist v2: workshop-level, ML-about-ML, known hallucination issues. "Why LLMs Aren't Scientists Yet" (2026): 3/4 attempts failed.

**[note 39]** Defender abandoned original. Unrefuted decisive criticisms: D8, D18-MR, D20.

**[note 40]** Strongest defense of architectural convergence: universal capabilities are more constrained. Depends on unformalized "universal explainer."

**[note 41]** Circular with S2. Resolves when S2 resolves.

**[note 42]** Falsification criterion stated: Level 3 via non-conjecture-criticism mechanism.

**[note 43]** Jump-to-universality gives philosophical force. Partial formalizations exist. Central open problem: formalization.

**[note 44]** Deutsch's examples: writing, numerals, computation, biology. Pattern: incremental improvements cross discrete threshold into universality.

**[note 45]** Most important open theoretical question. If formalized, debate becomes empirical. If not, defender's position reduces to philosophical intuition.

**[note 46]** Both sides agreed. Attacker's "LLMs are Turing-complete therefore they explain" was refuted. Substrate is sufficient; question is about the program.

**[note 47]** Gradient descent on NTP converges to Rung 1 programs exploiting associational shortcuts, because those achieve lower NTP loss.

**[note 48]** IMO 2025 extended reasoning = implicit conjecture-criticism. Supports S3'': effective reasoning converges toward that structure.

**[note 49]** Putnam 1967, Fodor 1974: same mental function realized by different substrates. Mainstream philosophy of mind.

## Sources

- Deutsch, D. (2011). *The Beginning of Infinity*. Allen Lane. Ch. 6-7.
- Popper, K. (1963). *Conjectures and Refutations*. Routledge.
- Pearl, J. (2009). *Causality*. 2nd ed. Cambridge UP.
- Chollet, F. (2019). "On the Measure of Intelligence." arXiv:1911.01547.
- Schaeffer, R. et al. (2023). "Are Emergent Abilities a Mirage?" NeurIPS.
- Feng, G. et al. (2024). "Chain of Thought Empowers Transformers." ICLR.
- Merrill, W. & Sabharwal, A. (2024). "Expressive Power of Transformers with CoT." ICLR.
- Li, J. & Wang, Y. (2025). "Constant Bit-size Transformers Are Turing Complete." NeurIPS.
- arXiv:2602.11675 (2026). "Right for the Wrong Reasons: ERM for Causal Rung Collapse."
- arXiv:2602.08939 (2026). "CausalT5K."
- Romera-Paredes, B. et al. (2023). "FunSearch." Nature.
- Si, C. et al. (2024). "Can LLMs Generate Novel Research Ideas?" ICLR 2025.
- Berglund, L. et al. (2024). "The Reversal Curse." ICLR.
- Trehan, A. & Chopra, R. (2026). "Why LLMs Aren't Scientists Yet." arXiv.
- Soros, L. & Stanley, K. (2014). "Identifying Necessary Conditions for Open-Ended Evolution."
- Hughes, E. et al. (2024). "Open-Endedness is Essential for ASI." ICML.
- Robeyns (2025). "STOP: Self-Taught Optimizer." NeurIPS. arXiv:2504.15228.
- Putnam, H. (1967). "Psychological Predicates."
- arXiv:2507.19855 (2025). "CWMI: Causal World Model Intelligence."
- arXiv:2509.09677 (2025). "The Illusion of Diminishing Returns."
- arXiv:2510.15128 (2025). "Error Centric Intelligence."
- Temple, E. Critical Fallibilism. https://criticalfallibilism.com/

## Change Log

- 2026-04-02: Created initial tree with 3 sub-claims, 10 decisive criticisms.
- 2026-04-02: 7+ round adversarial dialogue (3 agents). ~65 nodes. R0 effectively refuted. All sub-claims refined.
- 2026-04-02: Major restructure — fixed D/S/R tag errors (support nodes incorrectly tagged as criticisms), added ~15 missing reply nodes for "unanswered" items, restructured S3'' support nodes. See debate-llm-agi-dialogue.md for full transcript.
