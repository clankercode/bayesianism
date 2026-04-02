---
title: Debate Tree: The Catch-All Collapse
slug: catch-all-collapse-tree
created: 2026-04-02
mode: docs
tree_type: working
status: draft
scope: Core argument structure of the paper, major objections/replies, and unresolved leaves
root: Does the paper establish that Bayesian epistemology fails as a general epistemology of science in open-world reasoning?
---

# Debate Tree: The Catch-All Collapse

## Goal

Map the paper's core claim, the strongest objections and replies it addresses, and the open leaves it still leaves unresolved.

Current status: this file is a docs-first working tree, not yet a strict decisive-only debate tree under the repo's default CF-style standard.
The root-resolving frontier is now narrower than the full set of open-looking branches in the tree.

## Scope

- In scope: the catch-all requirement, the trilemma, the propagation results, the major defenses, the three-faces argument, the paper's boundary claims, and the decision-stage open problem
- Out of scope: citation verification, minor rhetorical issues, and line-by-line checking of every numerical result

## Legend

- `topic`: root claim or question
- `D`: decisive criticism
- `R`: reply or rebuttal
- `S`: support or clarification
- `Q`: open question
- `Alt`: alternative framing or competing option
- `open`: unresolved
- `resolved-correct`: accepted as correct
- `resolved-incorrect`: answered or rejected
- `parked`: intentionally deferred
- `src`: direct source support
- `inferred`: editor synthesis
- `todo`: missing support or follow-up needed

## Tree

- [R0][topic][open][src] Does the paper establish that Bayesian epistemology fails as a general epistemology of science in open-world reasoning? (paper/01-setup.md:77-83; paper/07-conclusion.md:19-31)
  - [Alt1][Alt][open][src] Yes. The paper argues that open-world scientific reasoning requires a catch-all hypothesis, and the catch-all breaks the promise of determinate, justified posteriors. (paper/01-setup.md:5-19, 77-83; paper/07-conclusion.md:19-31)
    - [S1][S][resolved-correct][src] Bayes' theorem needs an exhaustive partition, but in open-world science the true theory may be unconceived, so an honest Bayesian needs a catch-all hypothesis. (paper/01-setup.md:5-19, 35-43)
      - [R1.1][R][resolved-correct][src] The logical partition maneuver `H_c = ¬(H_1 ∨ ... ∨ H_n)` restores formal exhaustiveness only syntactically; it still leaves the agent needing `P(E | H_c)`. (paper/01-setup.md:45-75; paper/02-trilemma.md:79-83)
    - [S2][S][resolved-correct][src] The trilemma says there are only three basic responses to the catch-all likelihood: assign it, leave it unspecified, or eliminate it by asserting exhaustiveness/conditioning on the model class. (paper/02-trilemma.md:3-4, 117-129)
      - [S2.1][S][resolved-correct][src] The paper's stronger claim is not that Bayesian inference is useless, but that it cannot serve as a general epistemology of science in open-world cases. (paper/02-trilemma.md:129-145; paper/07-conclusion.md:17-24)
    - [S3][S][resolved-correct][src] The Posterior Indeterminacy Theorem and its corollaries make the damage quantitative: posterior spreads can be large, and sequential updating can amplify rather than wash out divergence. (paper/03-propagation.md:3-4, 18-37, 142-156, 182-189)
    - [S4][S][resolved-correct][src] Section 4 argues that fourteen Bayesian defenses either fail directly, apply only in restricted domains, or survive only by retreating to a weaker claim. (paper/04-failed-defenses.md:3-4, 372-407)
    - [S5][S][resolved-correct][src] Section 5 argues that the catch-all problem, priors problem, and hypothesis-space reformulation problem are structurally connected rather than independent defects. (paper/05-connections.md:3-4, 7-17, 33-37, 86-92)
    - [S6][S][resolved-correct][src] The conclusion explicitly limits the thesis: the paper does not claim Bayesian methods are useless, that named-theory ranking is affected, or that rival epistemologies are problem-free. (paper/07-conclusion.md:21-31)
    - [D1][D][resolved-incorrect][src] Ratio invariance weakens the practical significance of the result: if named hypotheses keep the same relative ordering, perhaps the catch-all only affects presentation, not epistemology. (paper/03-propagation.md:133-140)
      - [R1.2][R][resolved-correct][src] The paper's answer is that epistemology, calibration, and decisions care about absolute credence and catch-all dominance, not only within-model ranking. On the paper's target, that is enough to reject the criticism. (paper/03-propagation.md:159-179; paper/07-conclusion.md:9, 21-24)
    - [D2][D][open][src] Imprecise probabilities, hierarchical Bayes, and iterative model expansion may preserve a viable Bayesian epistemology rather than conceding defeat. (paper/02-trilemma.md:121-127; paper/04-failed-defenses.md:182-234, 258-282)
      - [R2.1][R][resolved-correct][src] The paper argues these are real and often useful moves, but they either surrender determinate credences, shift the arbitrariness upward, or move the crucial epistemic work outside Bayes' theorem. (paper/04-failed-defenses.md:194-206, 220-234, 270-282, 395-397)
      - [Q2][Q][open][inferred] What criterion would distinguish a genuine Bayesian rescue from a retreat to a weaker, partly non-Bayesian practice?
        - [R2.2][R][resolved-incorrect][inferred] Tentative criterion: rescue requires preserving determinate, evidence-responsive credences in open-world settings. Retreats concede indeterminacy.
          - [D6][D][open][inferred] Demanding point-valued credences for structurally unknowable quantities is demanding false precision. Honest epistemology may deliver intervals.
            - [R6][R][open][inferred] The criterion tracks Bayesianism's own promises ("the logic of science"), not an external standard. Offering intervals is a change in claim — a retreat.
          - [D7][D][open][inferred] The criterion begs the question: it defines "rescue" so only precise Bayesianism qualifies. Imprecise Bayesians never promised point values.
            - [R7][R][open][inferred] A rescue that preserves nothing distinctive about Bayesianism is not a rescue of Bayesianism specifically.
          - [D8][D][open][inferred] Empirical hyperpriors from historical theory succession rates may deliver approximately determinate credences in open-world settings.
            - [R8][R][open][inferred] "Approximately determinate" only in domains with calibration data — near-closed-world domains. Open-world theory choice lacks such data.
          - [D9][D][open][inferred] The criterion conflates the formal framework (no promises) with specific advocates (Jaynes, Yudkowsky).
          - [D10][D][open][inferred] Corollary 4 shows Bayes delivers determinate posterior ratios in open-world settings. Ratios + honest intervals + robust decision theory = genuine epistemic guidance.
          - [D11][D][open][inferred] No epistemology delivers determinate credences in open-world settings. The criterion condemns everything — vacuously unattainable.
          - [D12][D][open][inferred] The criterion ignores the difference between narrow intervals (useful) and wide intervals (useless).
          - [S8][S][resolved-correct][inferred] D10+D11 together show this criterion cannot work: it demands something no framework delivers, while ignoring what Bayesianism does deliver. R2.2 is therefore resolved-incorrect.
        - [R2.3][R][open][inferred] Revised criterion: rescue requires delivering epistemically actionable guidance not achievable by simpler means (e.g., likelihoodism without Bayesian priors).
          - [S9][S][open][inferred] Addresses D10: ratio invariance alone is achievable by likelihoodism. Addresses D11: the standard is comparative, not absolute. Addresses D6/D7: tests distinctive contribution, not output format.
          - [D13][D][open][inferred] The boundary between "Bayesian" and "non-Bayesian" is contested. Is imprecise Bayesianism Bayesian?
          - [D14][D][open][inferred] If all epistemologies converge on the same outputs in open-world settings, none passes the distinctiveness test.
    - [D3][D][resolved-incorrect][src] The objection proves too much: every epistemology faces unconceived alternatives, so Bayesianism is not specially damaged. (paper/02-trilemma.md:131-141; paper/04-failed-defenses.md:399-407)
      - [R3.1][R][resolved-correct][src] The paper's reply is that Bayesianism is specially vulnerable because it requires precise quantitative inputs over an exhaustive partition; in any case, showing that others may also face problems would not rescue Bayesian epistemology on the root question. (paper/02-trilemma.md:137-141; paper/07-conclusion.md:29-31)
    - [D4][D][resolved-incorrect][src] A modest Bayesian can condition on the model class and keep Bayesianism as a successful statistical tool, which may be enough. (paper/02-trilemma.md:99-115; paper/04-failed-defenses.md:128-156)
      - [R4.1][R][resolved-correct][src] The paper accepts this as good statistics and treats it as a retreat from the stronger "logic of science" claim, not as a rescue of that claim. On the root question about epistemology, that rejects the criticism. (paper/04-failed-defenses.md:140-156; paper/07-conclusion.md:23-31)
    - [Q1][Q][parked][src] What replaces Bayesian quantification at the decision stage if the recommended alternative is CR/CF-style criticism without probabilities? Important, but not required to resolve the root question posed here. (paper/07-conclusion.md:29-31, 35-39)
    - [Q3][Q][parked][inferred] How should the paper compare Bayesian and non-Bayesian approaches at the decision stage without overclaiming that only Bayes has a hard quantitative problem? Important, but not required to resolve the root question posed here.
  - [Alt2][Alt][resolved-incorrect][inferred] No, or not fully. The paper may establish only that ambitious, precise Bayesian epistemology fails, while a weaker Bayesian program survives.
    - [S7][S][resolved-correct][src] The strongest surviving Bayesian position in the paper is explicitly modest: Bayesianism as a coherence constraint, statistical tool, or decision aid under uncertainty. (paper/04-failed-defenses.md:395-397; paper/07-conclusion.md:11-24)
    - [D5][D][resolved-correct][src] This weaker alternative no longer answers the paper's actual target, because the target is general open-world epistemology rather than within-model statistical practice. (paper/02-trilemma.md:129-145; paper/07-conclusion.md:19-31)

## Root-Resolving Frontier

Open nodes that block root resolution:

- [R2.3] Does the revised criterion (distinctively Bayesian actionable guidance) hold?
- [D13] What counts as "simpler means"?
- [D14] Do all epistemologies converge on the same open-world outputs?

Core question: does Bayesian machinery add anything to open-world reasoning beyond likelihoodism + honest acknowledgment of ignorance?

## Secondary Open Questions

- [Q1] What concrete decision procedure replaces Bayesian quantification in a CR/CF-style framework.
- [Q3] How to compare decision-stage problems across Bayesian and non-Bayesian frameworks without overreach.

## Provisional Resolutions

- The paper's target is not Bayesian statistics in closed-world settings; it is Bayesianism as a general epistemology of open-world science.
- The draft tree should preserve the paper's own caveats about what has and has not been shown.
- The strongest live pressure point for the root question is whether any sophisticated Bayesian retreat counts as a genuine epistemic rescue.
- The decision-stage problem for alternatives remains open, but it is not needed to reject modest/tool-only Bayesian survivals on the root question.

## Sources

- [paper/01-setup.md](../paper/01-setup.md)
- [paper/02-trilemma.md](../paper/02-trilemma.md)
- [paper/03-propagation.md](../paper/03-propagation.md)
- [paper/04-failed-defenses.md](../paper/04-failed-defenses.md)
- [paper/05-connections.md](../paper/05-connections.md)
- [paper/07-conclusion.md](../paper/07-conclusion.md)

## Change Log

- 2026-04-02: created as the first docs-first debate tree for the catch-all-collapse paper.
- 2026-04-02: revised after structural review to use a root question, explicit alternatives, and actual criticism/reply relationships.
- 2026-04-02: marked explicitly as a `working` tree after the repo standard changed so that `debate tree` means decisive-only by default.
- 2026-04-02: narrowed the root-resolving frontier by marking several replied-to criticisms as resolved and separating secondary open questions from root-critical open leaves.
- 2026-04-02: added tentative rescue/retreat criterion (R2.2) under Q2, with three counter-criticisms (D6, D7, D8) to be debated.
- 2026-04-02: adversarial debate produced 7 attacks (D6-D12) and 3 defenses (R6-R8). D10+D11 showed original criterion was vacuously unattainable. Revised criterion (R2.3) shifts from "determinate credences" to "distinctively Bayesian actionable guidance." Two new challenges (D13, D14) remain open.
