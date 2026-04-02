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

Resolve the compound claim: (1) LLMs will not lead to AGI, (2) fundamentally new knowledge is required, (3) AGIs will resemble human minds. Find the precise version of each sub-claim that survives decisive criticism.

## Scope

- In scope: LLM architectures, scaling laws, RLHF/RLAIF, CoT, tool use, agents, AGI definitions, LLM limitations, theories of general intelligence, Pearl's causal hierarchy, open-ended evolution criteria, CR/CF epistemology
- Out of scope: timelines, specific company capabilities, safety/alignment, economic impacts, consciousness/sentience

## Legend

- `topic` / `D` / `R` / `S` / `Q` / `Alt`: node tags (see README.md)
- `open` / `resolved-correct` / `resolved-incorrect` / `parked`: statuses
- `src` / `inferred` / `todo`: provenance

## Tree

- [R0][topic][open][inferred] LLMs will not lead to AGI; fundamentally new knowledge is required; AGIs will instead resemble human minds. [note 1]
  - [Q3][Q][resolved-correct][inferred] Verdict on S1 depends on AGI definition. Under AGI-capability, attacker leads. Under AGI-creative, defender leads. Root evaluated under AGI-creative. [note 2]
  - [S1][S][open][inferred] LLMs will not achieve AGI regardless of further scaling. [note 3]
    - [D1][D][open][inferred] Scaling shows no ceiling; each order of magnitude yields new capabilities. Pre-training scaling conceded as plateauing; inference-time scaling still open. [note 4]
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
      - [D2.2][D][open][src] IMO 2025: gold-medal natural-language reasoning from near-stock LLMs. [note 11]
        - [R2.2a][R][open][inferred] IMO = well-defined puzzles with given verification criteria; not open-ended knowledge creation. [note 12]
      - [D-ARC3][D][parked][src] ARC-AGI-3: frontier LLMs <1%, humans 100%, simple CNN+graph 12.58%. [note 13]
        - [R-ARC3.1][R][open][inferred] ARC-AGI-1 fell from 0% to 88% in ~2 years; trajectory may repeat. Argument from pattern, not mechanism.
    - [D3][D][open][inferred] "AGI" is underspecified; definition determines verdict. Both sides committed to definitions but sub-attacks challenge the agreed definition. [note 14]
      - [R3.1][R][open][inferred] AGI should include autonomous novel knowledge creation (AGI-creative).
        - [D3.1.1][D][open][inferred] Deutschian definition is non-standard; loads conclusion into premise.
        - [D3.1.2][D][open][inferred] Novel knowledge creation is continuous, not binary; LLMs already produce novel outputs.
    - [D4][D][open][inferred] Scaffolded systems blur the LLM boundary. Reading (b) accepted: LLM as core component. [note 15]
      - [R4.1][R][open][inferred] If scaffolding is where intelligence lives, LLM alone is insufficient.
        - [D4.1.1][D][open][inferred] Brain also has scaffolded subsystems; no intelligence meets "sufficient in isolation."
        - [D4.1.2][D][open][inferred] If LLM+scaffolding=AGI, then LLMs LED TO AGI. Distinction without practical difference.
        - [D4.1.3][D][open][src] STOP framework: LLM recursively designs its own scaffolding (17%→53% SWE-Bench). [note 16]
      - [R4.2][R][open][inferred] Scaffolding necessity SUPPORTS S2: the scaffolding design IS new knowledge. [note 17]
    - [D11][D][open][src] IMO 2025 gold from near-stock LLMs demonstrates capabilities beyond "interpolation." [note 18]
      - [R11.1][R][open][inferred] IMO = well-defined problems. Test for AGI: can system identify new questions, conjecture theorems, explain why?
    - [D-RC][D][open][src] Rung Collapse: NTP = Rung 1 (association); knowledge creation needs Rung 2-3 (intervention/counterfactual). CausalT5K confirms. Attacker did not respond. [note 19]
      - [R-RC.1][R][open][inferred] Causal Hierarchy Theorem applies to passive observation; LLM agents may implement genuine interventions. ERM fix proposed within LLM paradigm. [note 20]
    - [D-AE][D][open][src] Aleatoric Entrenchment: outcome-based learning reinforces correct answers from incorrect causal models. Attacker did not respond. [note 21]
      - [R-AE.1][R][open][inferred] ERM fix addresses this within LLM paradigm; existence of fix suggests gap is engineering. [note 22]
    - [D-PL][D][open][inferred] Program-level argument: CoT doesn't change the TYPE of program. Still NTP at each step. Evidence says NTP hasn't produced knowledge creation. Attacker did not respond. [note 23]
    - [D-Scale][D][open][inferred] Scaling is wrong metric: unlimited scaling within NTP can't change computation type. [note 24]
      - [R-Scale.1][R][open][inferred] Defender concedes analogy overstates; LLMs DO generalize. Honest version is a conjecture.
    - [D13][D][open][src] STOP framework + AlphaEvolve: self-improving LLM agents. Defender did not respond. [note 25]
  - [S1'][S][open][inferred] REFINED: LLMs as currently trained (NTP+RLHF) are insufficient for AGI. Modifications may build on LLMs but constitute new knowledge. [note 26]
  - [S2][S][open][inferred] Fundamentally new knowledge is required for AGI. [note 27]
    - [D5][D][open][inferred] "Fundamentally new knowledge" is vague/unfalsifiable. Partially answered by falsification criteria; D5.1.1-D5.1.3 challenge necessity. [note 28]
      - [R5.1][R][open][inferred] Gap is specific: theory of open-ended knowledge creation. Partially formalized via Pearl, Chollet AIT, Soros & Stanley. Falsification criteria stated. [note 29]
        - [D5.1.1][D][open][inferred] Evolution produced knowledge creators without theory. Engineering may precede theory.
        - [D5.1.2][D][open][inferred] Deutsch's account is philosophical, not computational.
        - [D5.1.3][D][open][src] Constructor theory: 12+ years, zero implementations. Popperian AGI: 60 years, zero implementations. LLMs: rapid measurable progress. [note 30]
    - [D6][D][open][inferred] AI advances combine known elements; new knowledge may exist in scattered form. [note 31]
      - [R6.1][R][open][inferred] Recombination is engineering; each advance involved new EXPLANATORY insight.
        - [D6.1.1][D][open][inferred] Engineering/theory boundary is porous and post-hoc. Was the transformer "engineering" or "new knowledge"?
        - [D6.1.2][D][open][inferred] Computational cognitive science didn't produce AGI either; no existence proof that theory is sufficient.
    - [D7][D][open][inferred] "New knowledge needed" was said before every breakthrough; track record is poor. [note 32]
      - [R7.1][R][open][inferred] Past claims were about narrow capabilities; AGI is about universal capability.
        - [D7.1.1][D][open][inferred] Same claim was made about every prior "impossible" capability.
        - [D7.1.2][D][open][inferred] If every advance is reclassified as "narrow" post-hoc, claim is unfalsifiable.
      - [R7.2][R][open][inferred] Historical pattern CONFIRMS S2: every advance DID require new ideas.
      - [R7.3][R][open][inferred] No universal capability has ever been achieved by scaling a non-universal system. Calculator→computer is discontinuous. Attacker did not respond. [note 33]
    - [D-OPT][D][open][inferred] Optimization (fixed target) ≠ CR/CF error correction (open-ended, no fixed endpoint). LLMs are products of optimization. Attacker did not respond. [note 34]
      - [R-OPT.1][R][open][inferred] Boundary may be blurry; RL with self-play generates new problems. Rich reward may approximate open-ended error correction.
    - [D-OE][D][open][inferred] Open-ended evolution conditions (Soros & Stanley 2014): LLMs fail (2) co-evolving environment and (3) agency. MODES test proposed. [note 35]
      - [R-OE.1][R][open][inferred] Soros & Stanley conditions are for evolutionary systems; "agency" begs the question. Hughes et al. 2024 see LLMs as components of path to ASI.
      - [R-OE.2][R][open][src] Attacker: agentic LLMs satisfy (2) via multi-agent co-evolution, self-play, open-world; satisfy (3) via AgentEvolver self-questioning, AI Scientist, Deep Research. [note 36]
    - [D15][D][open][inferred] Engineering preceded theory historically: steam engines before thermodynamics, vaccines before germ theory, flight before aerodynamics. Defender did not respond. [note 37]
    - [D16][D][open][inferred] Dilemma: if "new knowledge" = any insight, trivially true and irrelevant to LLM path. If specific kind, must show it can't emerge from within LLM paradigm. Defender did not respond.
    - [D17][D][open][src] Synthetic data bypasses data wall; scaling laws hold for synthetic data (SynthLLM 2025). Defender did not respond.
    - [D12-sci][D][open][src] AI Scientist v2 (Sakana 2025) achieved autonomous workshop-level publication, passing peer review. Defender did not respond. [note 38]
  - [S3][S][open][inferred] AGIs will resemble human minds. Defender abandoned original; sub-attacks on retreated replies still open. [note 39]
    - [D8][D][open][inferred] Flight/planes analogy: different architectures solve the same problems.
      - [R8.1][R][open][inferred] Resemblance is at epistemic architecture level, not substrate.
        - [D8.1.1][D][open][inferred] LLMs with CoT already do conjecture (generation) and criticism (self-correction). Architecture need not resemble human version.
        - [D8.1.2][D][open][inferred] "Error correction" is so abstract it's compatible with current LLM architectures.
      - [R8.2][R][open][inferred] Flight is narrow capability (diverse solutions). Universal capabilities are more constrained — all universal computers share Turing completeness regardless of substrate. [note 40]
    - [D9][D][open][inferred] Human minds have severe limitations; AGI should diverge.
      - [R9.1][R][open][inferred] Claim is about general epistemic architecture, not biological limitations.
        - [D9.1.1][D][open][inferred] "Conjecture + criticism" is trivially satisfied by evolutionary algorithms, MCTS, LLM+verifier. Definition is vacuous.
    - [D10][D][parked][inferred] We don't understand minds well enough for a blueprint. Circular with S2. [note 41]
      - [R10.1][R][open][inferred] Only key computational principles needed (Popperian epistemology), not full brain model.
        - [D10.1.1][D][open][inferred] No algorithm implements "open-ended conjecture generation" from Popper's description.
        - [D10.1.2][D][open][src] Zero Popperian AGI implementations in 60 years. LLMs: rapid progress (AI Scientist, STOP, IMO gold).
        - [D10.1.3][D][open][inferred] If purely philosophical, can't rule out LLMs instantiating the relevant process without Popperian design.
    - [D18][D][resolved-incorrect][inferred] "Understanding vs pattern matching" is the Chinese Room. Defender escapes via functional framing.
      - [R18.1][R][resolved-correct][inferred] All defender claims are functional (can system do X?), not phenomenological.
    - [D20][D][open][inferred] S3 is unfalsifiable: any AGI would be retroactively classified as "resembling human minds." [note 42]
  - [Q1][Q][parked][todo] What cognitive science findings constrain AGI architecture?
  - [Q2][Q][parked][todo] How to operationalize "novel knowledge creation"? (Partially: Level 1/2/3 + MODES + CausalT5K)
  - [Q-hybrid][Q][parked][inferred] Would Chollet-style hybrid systems count as "LLMs leading to AGI"?
  - [Q-ERM][Q][open][todo] Does ERM successfully address rung collapse at scale?
  - [S3''][S][open][inferred] REFINED: AGIs must be universal explainers — sharp threshold analogous to Turing completeness. Formally ungrounded but philosophically supported. [note 43]
    - [D-JU][D][open][inferred] Jump-to-universality pattern: discrete thresholds exist in computation, writing, numerals. May exist for explanation. Attacker acknowledged genuine force. [note 44]
      - [R-JU.1][R][open][inferred] Analogy is suggestive but ungrounded. Turing completeness has a formal definition; "universal explainer" does not.
    - [D16-form][D][open][inferred] "Universal explainer" has no formal definition comparable to "universal Turing machine." Central theoretical open problem. [note 45]
      - [R16.1][R][open][inferred] Like "effective procedure" pre-Turing: meaningful and testable without formalization. Partial formalizations: Pearl's causal hierarchy, Chollet's AIT, constructor theory, open-ended evolution.
    - [D-SUB][D][open][inferred] Computational universality ≠ explanatory universality. Both sides agreed. A laptop is Turing-complete but doesn't create knowledge. [note 46]
      - [D15-prog][D][open][inferred] If explanation is computable, any Turing-complete substrate can in principle implement it. Substrate is not the bottleneck.
        - [R15.1][R][open][inferred] Capacity ≠ having the right program. Gradient descent on NTP converges to Rung 1 programs that exploit associational shortcuts. [note 47]
    - [D-TC0][D][resolved-incorrect][inferred] TC0 limitation applies only to single-pass transformers. With CoT: P-equivalent. With sufficient context: Turing-complete (Li & Wang 2025, finite precision). Defender retracted.
    - [D17-crs][D][open][inferred] "Creativity beyond search space" is unfalsifiable without knowing manifold boundaries.
    - [D19][D][open][inferred] AlphaProof conjecture-verify architecture supports S3.
      - [R19.1][R][open][inferred] IMO 2025 achieved same results WITHOUT formal verification. Specific architecture not necessary. Extended reasoning IMPLICITLY implements conjecture-criticism. [note 48]
    - [D18-MR][D][open][src] Multiple realizability (Putnam 1967): same mental function can be realized by radically different substrates. Mainstream philosophy of mind. [note 49]

## Root-Resolving Frontier

R0 as conjunction is **resolved-incorrect** (S3 original abandoned, S1 original too strong).

**Surviving refined claim** (S1' + S2 + S3''):
- **S1'** unrefuted. Rung Collapse [D-RC], Aleatoric Entrenchment [D-AE], program-level argument [D-PL], optimization vs error correction [D-OPT] all stand unanswered by attacker.
- **S2** unrefuted by decisive criticism, but attacker's D15, D16, D17, D12-sci are unanswered by defender.
- **S3''** open. Jump-to-universality [D-JU] unrefuted but formalization demand [D16-form] also unresolved.

**Central crux:** [D2] — is the Level 2→3 gap quantitative or qualitative?

**Blocking open nodes** (decisive nodes that, if resolved, would resolve the root):
- [D2] quantitative vs qualitative gap (parked: ARC-AGI-3 trajectory over 2 years)
- [D16-form] can "universal explainer" be formally defined?
- [D15-prog] / [R15.1] can the right program be found within the LLM paradigm?

**All open leaf nodes** (open nodes with no open descendants, listed for completeness):

Under S1:
- [D1.1.1] Schaeffer scope narrower than claimed
- [D1.1.2] Smooth accumulation can yield qualitative transitions
- [R1.2] Rung collapse as structural ceiling on NTP
- [D2.1.1] OOD failure claim outdated
- [D2.1.2] Humans also fail on novel OOD; rate improves with scale
- [D2.1.3] CWMI framework: LLMs build causal world models
- [R2.2] Gap is architectural (optimization vs error correction)
- [R2.2a] IMO = well-defined puzzles, not open-ended
- [R-ARC3.1] ARC-AGI-1 trajectory may repeat
- [D3.1.1] Deutschian definition is non-standard
- [D3.1.2] Novel knowledge creation is continuous
- [D4.1.1] Brain also has scaffolded subsystems
- [D4.1.2] LLM+scaffolding=AGI means LLMs led to AGI
- [D4.1.3] STOP: LLM designs own scaffolding
- [R4.2] Scaffolding necessity supports S2
- [R11.1] IMO = well-defined problems
- [R-RC.1] ERM fix proposed within LLM paradigm
- [R-AE.1] ERM fix suggests gap is engineering
- [D-PL] CoT doesn't change program type
- [R-Scale.1] Defender concedes analogy overstates
- [D13] STOP + AlphaEvolve self-improving agents
- [S1'] Refined S1 (no unrefuted decisive criticism)

Under S2:
- [D5.1.1] Evolution produced knowledge creators without theory
- [D5.1.2] Deutsch is philosophical, not computational
- [D5.1.3] Constructor theory: 12+ years, zero implementations
- [D6.1.1] Engineering/theory boundary is porous
- [D6.1.2] Computational cognitive science didn't produce AGI either
- [D7.1.1] Same claim made about every prior capability
- [D7.1.2] Reclassifying as "narrow" post-hoc is unfalsifiable
- [R7.2] Historical pattern confirms new ideas were needed
- [R7.3] No universal capability achieved by scaling non-universal system
- [R-OPT.1] Boundary between optimization and error correction may be blurry
- [R-OE.1] Soros & Stanley conditions are for evolutionary systems
- [R-OE.2] Agentic LLMs satisfy conditions (2) and (3)
- [D15] Engineering preceded theory historically
- [D16] Dilemma for "fundamentally new knowledge"
- [D17] Synthetic data bypasses data wall
- [D12-sci] AI Scientist v2 achieved autonomous workshop publication

Under S3/S3'':
- [D8.1.1] LLMs with CoT already do conjecture-criticism
- [D8.1.2] "Error correction" too abstract; compatible with current LLMs
- [R8.2] Universal capabilities are more constrained than narrow ones
- [D9.1.1] "Conjecture + criticism" trivially satisfied by many systems
- [D10.1.1] No algorithm for open-ended conjecture from Popper
- [D10.1.2] Zero Popperian AGI implementations in 60 years
- [D10.1.3] If philosophical, can't rule out LLMs instantiating it
- [D20] S3 is unfalsifiable
- [R-JU.1] Universality analogy is suggestive but ungrounded
- [R16.1] Like "effective procedure" pre-Turing; partial formalizations exist
- [R15.1] Gradient descent on NTP converges to Rung 1 programs
- [D17-crs] "Creativity beyond search space" is unfalsifiable
- [R19.1] IMO 2025 achieved results without formal verification
- [D18-MR] Multiple realizability (Putnam 1967)

## Secondary Open Questions

- [Q1][Q][parked] What cognitive science findings constrain AGI architecture?
- [Q2][Q][parked] How to operationalize "novel knowledge creation"? (Partially answered: Level 1/2/3 framework + MODES + CausalT5K)
- [Q-hybrid][Q][parked] Would Chollet-style hybrid systems count as "LLMs leading to AGI"?
- [Q-ERM][Q][open] Does ERM successfully address rung collapse at scale?

## Provisional Resolutions

- **R0 as stated:** resolved-incorrect (conjunction fails)
- **S1 original:** resolved-incorrect ("won't lead to" is too strong; both sides agree scaffolded LLM systems could plausibly reach AGI)
- **S1' (refined):** unrefuted (LLMs as currently trained are insufficient)
- **S2:** unrefuted (new knowledge required; partially formalized via rung collapse)
- **S3 original:** resolved-incorrect (abandoned by defender)
- **S3'' (refined):** open (strong philosophical support but formalization gap unresolved)

## Notes

**[note 1]** R0 is a conjunction of S1, S2, S3. Conjunction fails because S3 original was abandoned and S1 original was conceded as too strong by the defender. The refined version (S1' + S2 + S3'') survives with S1' and S2 unrefuted and S3'' open.

**[note 2]** AGI-capability = human-level task performance across domains. AGI-creative = autonomous generation of novel explanatory knowledge. Both sides committed: attacker to AGI-capability, defender to AGI-creative. Under AGI-capability, S1 likely falls (LLMs approaching human-level on many tasks). Under AGI-creative, S1' stands (no LLM has demonstrated autonomous knowledge creation). The debate was conducted primarily under AGI-creative.

**[note 3]** Both sides agreed S1 as originally stated is too strong. The defender refined to S1'. The attacker's D4, D4.1.2, and D11 provide unrefuted decisive criticisms of S1's original framing.

**[note 4]** Refuted: pre-training scaling plateaus documented (Sutskever NeurIPS 2024: "pre-training as we know it will end"; arXiv:2412.16443: exponential cost for logarithmic gain). Attacker conceded.

**[note 5]** Schaeffer et al. 2023 (NeurIPS) showed some emergent abilities disappear under continuous metrics. Methodologically sound but scope is narrower than blanket "emergence is fake." D1.1.1 correctly notes in-context learning is not a metric artifact.

**[note 6]** arXiv 2602.11675 (Feb 2026): autoregressive training provides no gradient signal to distinguish association P(Y|X) from intervention P(Y|do(X)). CausalT5K benchmark confirms across 6 frontier LLMs. GPT-5.2 shows 3.7% rung collapse persistence even with reasoning enhancements. This is the defender's strongest formalization of the prediction/explanation gap.

**[note 7]** Parked: empirical question about a young paradigm. IMO 2025 gold (35/42) via extended reasoning is evidence of the paradigm's power. Monitor ARC-AGI scores and autonomous discovery attempts. Resolution: if inference-time scaling produces autonomous scientific discovery or >85% ARC-AGI-3, attacker wins; if it plateaus on open-ended tasks, defender wins.

**[note 8]** D2 is the central crux of the entire debate. Everything else resolves, reduces to D2, or is parked. The evidence pulls both ways: IMO 2025 gold (attacker) vs ARC-AGI-3 <1% (defender). The defender frames the gap as architectural (optimization vs error correction); the attacker frames it as quantitative (engineering progress closing it). Park with: "Resolvable when LLMs achieve >50% ARC-AGI-3 without task-specific training (attacker wins) or remain <5% after 10x compute (defender wins)."

**[note 9]** arXiv 2507.19855: CWMI (Causal World Model Intelligence) framework demonstrates LLMs learning internal causal models with low future-state prediction error (FSPA=0.08). This challenges the rung collapse argument — if LLMs CAN build causal models, the limitation may not be fundamental. Defender has not responded to this specific evidence.

**[note 10]** The defender's strongest structural argument: optimization converges to a fixed point defined by a known objective. CR/CF error correction is open-ended with no fixed target — the system discovers what "better" means through the process itself. The attacker conceded the distinction has merit but argues the boundary is blurry (RL with self-play generates new problems).

**[note 11]** Two systems achieved gold: Google's Gemini Deep Think and OpenAI's experimental reasoning model. Both used natural-language reasoning — no formal verification, no Lean, no symbolic components. Gemini Deep Think described as "very close to the main Gemini model." Proofs verified by official IMO coordinators.

**[note 12]** The defender's reply to IMO 2025: (1) problem selection is external, (2) verification criterion is given, (3) domain is closed (formal mathematics). These distinguish problem-solving from knowledge creation. The reply narrows D11's force but does not fully refute it — IMO proofs involve genuine creativity. Reduces to D2.

**[note 13]** ARC-AGI-3 (March 2026): first major format change since 2019. Tests interactive, open-ended reasoning: exploration, modeling, goal-setting, planning with execution. Best AI: 12.58% (CNN + graph search, not LLM). Best frontier LLM: 0.37%. Humans: 100%. ARC Prize team: "current AI reasoning performance is tied to model knowledge." Park with: "Monitor scores over 2 years."

**[note 14]** Both sides agreed this was the right challenge. Attacker committed to AGI-capability; defender to AGI-creative. The definition determines the verdict on S1. The tree evaluates under AGI-creative (the agreed-upon shared definition for the debate).

**[note 15]** Reading (b) = LLM as core component of an AGI system, not bare model. Both sides accepted. The question becomes: does the non-LLM scaffolding constitute "fundamentally new knowledge" (supporting S2) or "standard engineering" (undermining S2)?

**[note 16]** STOP (Self-Taught Optimizer, NeurIPS 2025, arXiv 2504.15228): LLM-powered code improver applies itself to its own source code, independently discovering beam search and genetic algorithms. This challenges R4.1 — the LLM IS the intelligence designing the scaffolding. Defender did not respond.

**[note 17]** If scaffolding is necessary, the scaffolding design IS the "fundamentally new knowledge" S2 claims. "LLMs led to AGI" becomes misleading like "vacuum tubes led to the internet" — true but uninformative.

**[note 18]** See note 11. Refutes the "mere interpolation" framing. Does NOT refute S1' (currently trained LLMs are insufficient for AGI) because IMO solving is Level 2 (novel result + explanation within a given problem), not Level 3 (autonomous problem identification + full epistemic loop).

**[note 19]** Pearl's Ladder of Causation: Rung 1 = association P(Y|X), Rung 2 = intervention P(Y|do(X)), Rung 3 = counterfactual. The Causal Hierarchy Theorem proves higher rungs cannot be reduced to lower ones. NTP is a Rung 1 objective. This is the strongest formalization of the prediction/explanation gap — backed by peer-reviewed 2026 benchmarks, not just philosophy. Attacker did not respond; stands unrefuted.

**[note 20]** The Physical Grounding Theorem (same paper) shows that actions satisfying actuator independence implement valid do-operations. LLM agents that run code or conduct experiments may implement genuine Rung 2 interventions. Also: ERM (Epistemic Regret Minimization) is proposed as a fix for rung collapse within the LLM paradigm — proving asymptotic recovery of true interventional distributions. If ERM works at scale, the gap is engineering, not fundamental. This is the key tension: the defender's own cited evidence contains a proposed fix that undermines the "fundamentally new knowledge" framing.

**[note 21]** arXiv 2602.11675: "When outcome-based learning reinforces correct answers obtained through incorrect causal models, the agent becomes entrenched in flawed reasoning." Testable via CausalT5K detection-correction tier. LLMs systematically fail to distinguish correct predictions from correct vs spurious causal models.

**[note 22]** The ERM fix is an add-on to existing LLM architectures, not a fundamentally new approach. If ERM works, the defender's own evidence shows LLMs + engineering can address the gap — exactly the attacker's position. The defender would need to show ERM doesn't solve the full problem.

**[note 23]** The defender's strongest program-level argument: Turing completeness is about what the substrate CAN run; the question is what program it IS running. Gradient descent on NTP produces Rung 1 programs that exploit associational shortcuts. CoT extends computation but doesn't change the program type at each step.

**[note 24]** The calculator analogy: scaling a calculator to arbitrary precision doesn't produce algebra capability. However, the defender conceded this overstates the case — LLMs DO generalize. The honest version is a conjecture, not a demonstrated fact.

**[note 25]** STOP (NeurIPS 2025): LLM recursively improves its own code, discovering algorithms without guidance. AlphaEvolve (DeepMind 2025): LLMs in evolutionary loops discover novel algorithms. These are existence proofs of self-improving LLM-based systems. Defender did not respond.

**[note 26]** S1' is the surviving version of S1. Both sides effectively agree on it: the attacker conceded pre-training scaling alone won't reach AGI; the defender conceded "LLMs won't lead to AGI" is too strong. S1' says the LLM architecture + training as currently constituted is insufficient; modifications are needed; whether those modifications count as "fundamentally new knowledge" is S2's question.

**[note 27]** S2 has no unrefuted decisive criticism from within the debate. D5 (vagueness) was resolved-incorrect after the defender provided falsification criteria. D6 (recombination) was resolved-incorrect via R6.1. D7 (proves too much) has R7.2 and R7.3 as unanswered replies. However, D15 (engineering before theory), D16 (dilemma), and D17 (synthetic data) from the attacker were not responded to by the defender — these are open and potentially decisive.

**[note 28]** Resolved after the defender committed to three concrete falsification criteria: (1) autonomous novel scientific discovery outside training domain, (2) autonomous hypothesis testing in novel environments, (3) >85% on ARC-AGI-3. These make S2 testable.

**[note 29]** Partial formalizations: Pearl's causal hierarchy (Rung 1/2/3 distinction), Chollet's AIT (skill-acquisition efficiency on novel tasks), Soros & Stanley 2014 (four conditions for open-ended novelty), constructor theory (knowledge as information with self-preserving properties under criticism).

**[note 30]** Track record argument: the Popperian/CR approach has produced zero implementations in 60 years. Constructor theory (Deutsch & Marletto 2012-present) has no computational prototype. Meanwhile, LLM-based systems achieved: AI Scientist v2 (workshop publication), STOP (self-improving code), IMO gold, FunSearch (novel mathematical discoveries in Nature). This is the attacker's strongest empirical counter to the Popperian framework.

**[note 31]** Resolved per R6.1: each historical "recombination" (backprop+GPUs, attention+scale, RL+LLMs) involved a new explanatory insight about WHY the combination works. The tools were recombined; the theory was new. D6.1.1 (boundary is porous) has some force but the defender operationalized it: "new knowledge" = new explanation of WHY, not just new combination of WHAT.

**[note 32]** D7 is the "boy who cried wolf" objection. R7.1 (narrow vs general) and R7.2 (every advance DID need new ideas) partially answer it. R7.3 (universality disanalogy — no universal capability achieved by scaling a non-universal system) is the strongest reply and was not answered by the attacker. However, D7.1.2 (post-hoc reclassification is unfalsifiable) retains some force — the defender must maintain pre-committed falsification criteria (which they did).

**[note 33]** R7.3 is one of the debate's most important nodes. The claim: the jump from non-universal to universal is always discontinuous (calculators→computers, phrase-books→alphabets, tallying→positional numerals). No amount of scaling the non-universal system crosses the threshold. If explanation has a similar universality threshold, LLMs cannot reach it by scaling. The attacker did not respond. This stands unrefuted but depends on the assumption (S3'') that explanation has such a threshold — which is unformalized.

**[note 34]** The defender's CR/CF structural argument: optimization has a fixed target (minimize loss); error correction has no fixed target (conjecture, criticism, revision — the process discovers what "better" means). RLHF is still optimization (toward fixed reward signal). The attacker did not respond. The skeptic noted the boundary may be blurry (RL with self-play generates new problems).

**[note 35]** Four conditions for open-ended novelty (Soros & Stanley 2014): (1) selection pressure, (2) co-evolving environment, (3) agency, (4) open-ended expressiveness. Defender claims LLMs fail (2) and (3). The attacker responded that agentic LLM systems satisfy both via multi-agent co-evolution, self-play, self-questioning. The defender proposed MODES metrics as empirical test. MODES test accepted by both sides but not yet run — park pending results.

**[note 36]** Attacker cited: Multi-Agent Evolve (arXiv 2510.23595) for co-evolving environments; AgentEvolver (arXiv 2511.10395) for curiosity-driven self-questioning; AI Scientist v2 for autonomous hypothesis generation; Deep Research agents for autonomous investigation. These demonstrate that agentic LLM systems satisfy conditions (2) and (3) at least partially.

**[note 37]** D15 is a historical pattern argument against S2: steam engines preceded thermodynamics, vaccines preceded germ theory, flight preceded aerodynamics. AGI might follow the same pattern — engineering success before theoretical understanding. The defender did not respond. This is open and potentially decisive against S2 if the analogy holds.

**[note 38]** Sakana AI's AI Scientist v2 (2025) generated a paper scoring above 55% of human-authored papers at an ICLR workshop, passing standard peer review. Limited: workshop-level, ML-about-ML domain, known hallucination issues. But the existence of ANY autonomous scientific output from an LLM-based system challenges the claim that LLMs can't do science. Defender did not respond.

**[note 39]** The defender abandoned S3 original as "too vague" and retreated to S3'' (universal explainers with sharp threshold). The original "resemble human minds" formulation has unrefuted decisive criticisms: D8 (convergent evolution allows diverse solutions), D18-MR (multiple realizability), D20 (unfalsifiable).

**[note 40]** R8.2 is the strongest defense of architectural convergence: for universal capabilities, the design space is more constrained than for narrow capabilities. All universal computers share Turing completeness regardless of substrate; all universal explainers may share a common epistemic architecture. The analogy is compelling but depends on the unformalized concept of "universal explainer."

**[note 41]** Parked because circular with S2: the formalization of "universal explainer" IS the new knowledge S2 claims is needed. Resolves when S2 resolves.

**[note 42]** D20 argues S3 (and S3'') lack a falsification criterion: what would a non-human-mind-like AGI look like? If any AGI is retroactively classified as "resembling human minds" because it does some form of error correction, S3 predicts nothing. The defender's falsification criterion: a system achieving Level 3 knowledge creation through a mechanism not recognizable as conjecture-criticism-error-correction.

**[note 43]** S3'' is the strongest surviving version of S3. The jump-to-universality argument (Deutsch, BoI Ch. 6-7) gives it philosophical force. But "universal explainer" has no formal definition. The partial formalizations (Pearl's Rung 1/2/3, Chollet's AIT, open-ended evolution metrics, constructor theory) each capture aspects but no unified account exists. The debate identified this as the central theoretical open problem.

**[note 44]** Deutsch's examples: writing (pictograms→alphabets), numerals (Roman→positional), computation (Babbage Difference Engine→Analytical Engine), biology (DNA achieving universality in specifying organisms). The pattern is: incremental improvements sometimes cross a discrete threshold into universality. The question is whether explanation has such a threshold.

**[note 45]** The single most important open theoretical question from the debate. If "universal explainer" can be formalized, the debate becomes empirical (test whether LLMs satisfy it). If it cannot, the defender's position reduces to a philosophical intuition. The "Error Centric Intelligence" framework (arXiv 2510.15128) and Chollet's ARC-AGI program are steps toward formalization.

**[note 46]** Both sides agreed on this distinction. The attacker's original "LLMs are Turing-complete therefore they can explain" was refuted. The corrected argument: the substrate is sufficient; the question is whether the specific PROGRAM (trained NTP weights + inference procedure) implements knowledge creation. This is empirical, not a complexity-class question.

**[note 47]** R15.1 connects the program-level argument to the rung collapse formalization: gradient descent on NTP systematically converges to Rung 1 programs that exploit associational shortcuts, because those achieve lower NTP loss. The training objective selects against causal reasoning even if the substrate can support it. A Turing-complete substrate trained to minimize the wrong loss function converges to the wrong program.

**[note 48]** IMO 2025 systems used extended reasoning with backtracking — exploring approaches, evaluating them, abandoning failed ones, refining promising ones. This is IMPLICIT conjecture-criticism. The defender argues this supports S3'': even without explicit conjecture-verify architecture, effective reasoning converges toward that structure. The question is whether implicit conjecture-criticism is robust enough for open-ended domains.

**[note 49]** Multiple realizability (Putnam 1967, Fodor 1974): the same mental function can be realized by radically different physical/computational substrates. This is the mainstream position in philosophy of mind and provides a principled reason to expect AGI may not resemble human cognition at any informative level of description.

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
- Cemri, M. et al. (2025). "Why Do Multi-Agent LLM Systems Fail?" ICLR.
- arXiv:2509.09677 (2025). "The Illusion of Diminishing Returns."
- arXiv:2510.15128 (2025). "Error Centric Intelligence."
- arXiv:2507.19855 (2025). "CWMI: Causal World Model Intelligence."
- Robeyns (2025). "STOP: Self-Taught Optimizer." NeurIPS. arXiv:2504.15228.
- Putnam, H. (1967). "Psychological Predicates."
- Temple, E. Critical Fallibilism. https://criticalfallibilism.com/
- Kaplan, J. et al. (2020). "Scaling Laws for Neural Language Models." arXiv:2001.08361.

## Change Log

- 2026-04-02: Created initial tree with 3 sub-claims, 10 decisive criticisms.
- 2026-04-02: 7+ round adversarial dialogue (3 agents: attacker, defender, skeptic). ~65 nodes total. R0 resolved-incorrect (conjunction fails). Refined all sub-claims. Key findings: rung collapse formalization, jump-to-universality argument, distribution-bounded vs open-ended framing, Level 1/2/3 framework, optimization vs error correction distinction. Central crux: D2 (Level 2→3 gap: quantitative or qualitative?). See debate-llm-agi-dialogue.md for full transcript.
