# Design Spec: "The Catch-All Collapse"

**Working title:** The Catch-All Collapse: How Residual Hypotheses Undermine Bayesian Epistemology

**Date:** 2026-04-02

**Format:** Semi-formal philosophy paper with computational demonstrations

**Audience:** LessWrong rationalists, Critical Fallibilism community, academic philosophers of science

**Stance:** Critical Fallibilist perspective, sympathetically presented, strong steelmanning of Bayesian positions

**Literature engagement:** Essential — must anticipate and rebut the strongest known Bayesian defenses

---

## 1. Central Thesis

Bayesian inference, as applied to any realistic epistemic situation, requires assigning likelihoods to a catch-all hypothesis ("none of the above"). This assignment is irreducibly arbitrary, and this arbitrariness is not a minor practical inconvenience — it is a structural feature that makes posterior probabilities indeterminate in precisely the cases where Bayesianism claims to be most useful: evaluating competing scientific theories when the true theory may not yet have been conceived.

This is not an isolated technical problem. The catch-all problem is the root from which the problem of priors and hypothesis-space reformulation dependence both grow. Together, these constitute a systemic inconsistency: Bayesianism requires well-defined inputs it cannot, even in principle, provide.

---

## 2. Paper Structure

### Section 1: Setup — The Exhaustiveness Requirement

**Goal:** Establish that any non-trivial application of Bayes' theorem to scientific or epistemic reasoning requires an exhaustive, mutually exclusive hypothesis space, and that this in turn requires a catch-all hypothesis.

**Content:**
- State Bayes' theorem and its preconditions precisely. The denominator P(E) = Σ P(E|Hi)P(Hi) requires that {H1, ..., Hn} partition the hypothesis space.
- Distinguish three settings:
  - **Closed-world**: hypothesis space is genuinely exhaustive (e.g., coin is fair or not). Catch-all not needed. Bayesianism works here.
  - **Open-world scientific reasoning**: we have finitely many conceived theories, but unconceived alternatives are possible. Catch-all mandatory.
  - **Logical partition**: define H_c = ¬(H1 ∨ ... ∨ Hn). Formally exhaustive, but shifts the problem to assigning P(E|H_c).
- Argue that the interesting cases — the ones where Bayesianism claims to guide scientific reasoning — are open-world. The closed-world cases are trivial and don't need Bayesianism's full apparatus.
- Historical examples: the history of science is a graveyard of "exhaustive" hypothesis spaces that turned out to be missing the true theory (phlogiston vs. caloric vs. kinetic theory; Newtonian gravity vs. ???; classical vs. quantum mechanics).

**Key sources to engage:** Earman (1992) *Bayes or Bust?*, Shimony's "tempering condition", Stanford (2006) *Exceeding Our Grasp* (problem of unconceived alternatives).

### Section 2: The Catch-All Trilemma

**Goal:** Show that the Bayesian faces exactly three options for handling the catch-all, and each is fatal.

**Content:**

**(a) Assign P(E|H_c) a definite value.**
- H_c is the disjunction of all unconceived hypotheses. We don't know what these hypotheses are, let alone what they predict.
- P(E|H_c) is not a number — it's a function of which unknown hypotheses are in the disjunction and their relative weights within H_c.
- Any specific value is arbitrary. Different practitioners assigning different values will get different posteriors, and there is no fact of the matter about who is right.
- Formal demonstration: construct two agents with identical priors and likelihoods for H1, ..., Hn but different P(E|H_c). Show their posteriors can diverge arbitrarily. (This feeds into Section 3.)

**(b) Leave P(E|H_c) unspecified.**
- Then posteriors are indeterminate — they are functions of the free parameter P(E|H_c), not numbers.
- Bayesianism reduces to: "your posterior is whatever it is, depending on what you assume about things you know nothing about."
- This is not epistemology — it's a tautology dressed in mathematical notation.

**(c) Eliminate the catch-all by claiming exhaustiveness.**
- Either this means the logical partition move (define H_c = ¬(H1 ∨ ... ∨ Hn)) — which just restates the problem as noted above.
- Or it means genuinely claiming the space is exhaustive — which is empirically false for scientific reasoning and historically falsified repeatedly.
- Or it means conditioning on the assumption that the true hypothesis is among H1, ..., Hn — but this is an unjustified assumption that biases all posteriors. It amounts to assigning P(H_c) = 0, which makes unconceived alternatives permanently invisible to the agent.

**Key sources to engage:** Shimony (1970) on the catch-all, Fitelson (2007), Sober (2008), Sprenger (2020).

### Section 3: Propagation — The Arbitrariness Isn't Small

**Goal:** Demonstrate formally and computationally that the arbitrariness in P(E|H_c) dominates posterior calculations in realistic scenarios.

**Content:**

**Formal result:** 
- Derive how the posterior ratio P(H1|E)/P(H2|E) depends on P(E|H_c) when P(H_c) > 0.
- Show that for any desired posterior ordering of H1, ..., Hn, there exists a value of P(E|H_c) that produces it (given mild conditions on the priors and likelihoods).
- Theorem: When P(H_c) ≥ ε for any ε > 0, the posterior P(Hi|E) is a continuous function of P(E|H_c) with range covering an interval of width at least f(ε, n) (to be derived explicitly) — i.e., the posterior is not approximately determined.

**Computational demonstrations (Python):**
- **Demo 1: Theory comparison.** Set up a toy scientific scenario: 3 hypotheses about some phenomenon, with reasonable priors and likelihoods. Show how posteriors change as P(E|H_c) varies over [0,1]. Plot the posterior surface.
- **Demo 2: Historical reconstruction.** Model a simplified version of a real historical episode (e.g., pre-relativistic physics) where the true theory wasn't among the considered hypotheses. Show what a Bayesian agent would have concluded under various catch-all assignments.
- **Demo 3: Catch-all prior sensitivity.** Fix P(E|H_c) but vary P(H_c) (the prior on the catch-all). Show that even modest catch-all priors (reflecting appropriate humility) create substantial posterior indeterminacy when combined with the P(E|H_c) problem.

**Key point:** The natural Bayesian response ("just assign a small prior to the catch-all") doesn't help, because P(E|H_c) multiplies P(H_c) in the denominator. A small P(H_c) with a large P(E|H_c) can dominate; a small P(H_c) with a small P(E|H_c) can vanish. You need to know both, and you know neither.

### Section 4: Failed Defenses

**Goal:** Engage with and rebut the strongest Bayesian responses. This is the steelmanning section — present each defense at its best before showing why it fails.

**Content:**

#### 4.1 "Priors wash out" (Convergence Theorems)
- **The defense:** Savage's and others' convergence results show that agents with different priors converge on the same posteriors given enough evidence. So the catch-all doesn't matter in the long run.
- **The rebuttal:** 
  - Convergence theorems assume a fixed, known hypothesis space. They don't apply when the catch-all is present and new hypotheses can enter.
  - Convergence is about the ratio of priors washing out, not about the catch-all likelihood washing out. P(E|H_c) is not a prior — it's a likelihood, and it enters every update.
  - The rate of convergence depends on the gap between the true likelihood and the alternatives. When the true theory is in the catch-all, convergence is toward the wrong answer.
  - Cite specific convergence theorem statements and show the catch-all violates their preconditions.

#### 4.2 "Subjective Bayes: any coherent prior is fine"
- **The defense:** De Finetti / Savage: rationality just requires coherence (avoiding Dutch Books). Different people can have different priors, and that's fine.
- **The rebuttal:**
  - This concedes the point. If any assignment of P(E|H_c) is "rational," then Bayesianism says nothing about what posteriors to have in open-world cases. It's not an epistemology — it's a consistency constraint.
  - The coherence requirement is trivially satisfiable. Any assignment of P(E|H_c) ∈ [0,1] is coherent. So coherence doesn't constrain the catch-all at all.
  - This means two "rational" Bayesians can reach opposite conclusions from identical evidence, with no way to adjudicate. That's not a feature; it's a failure mode.

#### 4.3 "Use Maximum Entropy" (Jaynes)
- **The defense:** When you lack information, assign the maximum entropy distribution. This provides a principled, unique prior/likelihood.
- **The rebuttal:**
  - MaxEnt requires a well-defined outcome space to maximize entropy over. For the catch-all, the outcome space is the set of all unconceived hypotheses — which is undefined.
  - MaxEnt is language-dependent (the Bertrand paradox, the van Fraassen cube factory). Different parameterizations of the same problem yield different MaxEnt distributions.
  - Even if MaxEnt gave a unique answer, it would be a default assumption, not knowledge. The catch-all's likelihood is a substantive empirical claim about what unconceived theories predict — no information-theoretic principle can determine it a priori.

#### 4.4 "Use Solomonoff Induction / Algorithmic Priors"
- **The defense:** Define the universal prior over all computable hypotheses, weighted by algorithmic complexity. This naturally handles the "unconceived hypotheses" problem.
- **The rebuttal:**
  - Solomonoff induction is uncomputable. It's a theoretical ideal, not a usable epistemology.
  - It's still language-dependent: the choice of universal Turing machine (UTM) affects the prior. Different UTMs yield different priors, and there's no principled way to choose.
  - It assumes the true hypothesis is computable — a substantive assumption that itself has no Bayesian justification.
  - The prior over computable hypotheses is dominated by short programs, but there's no reason to think the true theory of a domain is algorithmically simple in the right UTM's language.
  - Even granting all this, individual likelihoods for specific competing theories still depend on how you carve up the computable hypotheses into named theories vs. catch-all — the problem recurs at a higher level of abstraction.

#### 4.5 "Just condition on the model class"
- **The defense:** In practice, Bayesian model comparison conditions on the model class: "given that the true model is one of M1, ..., Mk, which is most probable?" This is explicit about its scope and doesn't need a catch-all.
- **The rebuttal:**
  - This is the honest Bayesian response, and it should be acknowledged as such. It's a legitimate statistical practice.
  - But it abandons the epistemological ambitions of Bayesianism. It doesn't tell you which theory is true — it tells you which is best among the options you've listed.
  - When used as epistemology (which is how LessWrong and many philosophers use it), conditioning on the model class is equivalent to assigning P(H_c) = 0 — i.e., being certain that no unconceived alternative is true. This is dogmatic and historically falsified.
  - The practical humility of "I'm just comparing these models" is incompatible with the epistemological grandeur of "Bayesianism is the logic of science."

#### 4.6 "Calibration / Track Record"
- **The defense:** Bayesian methods work in practice. Prediction markets, weather forecasting, medical diagnosis — calibrated Bayesian reasoning outperforms alternatives.
- **The rebuttal:**
  - Practical success in domains with well-defined hypothesis spaces (weather, diagnostics) doesn't validate Bayesianism as general epistemology.
  - The catch-all problem specifically arises in open-world reasoning where the true hypothesis may be unconceived. These are precisely the cases where calibration data is unavailable.
  - Empirical track record arguments confuse Bayesian statistics (a useful tool) with Bayesian epistemology (a philosophical claim). The paper targets the latter.

### Section 5: Connections — One Problem, Three Faces

**Goal:** Show that the catch-all problem, the problem of priors, and hypothesis-space reformulation are manifestations of the same structural issue.

**Content:**

#### 5.1 The Priors Problem is the Catch-All Problem
- Choosing a prior over {H1, ..., Hn, H_c} requires deciding how much probability mass to give the catch-all. This is the catch-all problem applied to priors instead of likelihoods.
- The prior P(H_c) and the likelihood P(E|H_c) together determine how much the catch-all matters. Neither is determinable.
- "What prior should I use?" is really asking "how should I distribute probability over an incompletely specified space?" — which is the catch-all problem.

#### 5.2 Hypothesis-Space Reformulation is the Catch-All Problem
- Consider two agents with different hypothesis spaces: {H1, H2, H_c} and {H1, H2, H3, H_c'}. They're reasoning about the same world, but H_c and H_c' are different catch-alls (H_c' = H_c \ H3).
- Show formally that their posteriors can diverge even given the same evidence, because H_c and H_c' have different (arbitrary) likelihoods.
- The "language dependence" critique is standardly presented as a problem about partitioning. But the root cause is that different partitions create different catch-alls, and catch-all likelihoods are arbitrary.
- Formal example: take a hypothesis space refinement (splitting one hypothesis into sub-hypotheses) and show that the posteriors change in ways that depend entirely on how catch-all likelihood is redistributed.

#### 5.3 Brief: Self-Undermining Implications
- If Bayesianism cannot justify the assignment of P(E|H_c), and this assignment determines the posteriors, then the posteriors are unjustified by Bayesian lights.
- A Bayesian agent who is honest about the catch-all problem should have undefined posteriors for most scientific hypotheses — which means Bayesianism, taken seriously, recommends suspension of judgment in the cases it claims to handle.
- This is not a reductio — it's the honest conclusion. But it shows that Bayesianism-as-epistemology collapses into something much weaker than what its proponents advertise.
- (Full development of this point is deferred to a future paper — see future-ideas/approach-c-bayesianism-as-self-undermining.md.)

### Section 6: Computational Demonstrations

**Goal:** Make the formal arguments tangible with runnable code.

**Language:** Python (primary), with key results cross-validated in a second language if warranted.

**Demonstrations:**

#### Demo 1: Posterior Sensitivity Surface
- Input: 3 hypotheses H1, H2, H3 with fixed priors and likelihoods. Catch-all H_c.
- Vary P(H_c) ∈ [0.01, 0.5] and P(E|H_c) ∈ [0, 1].
- Output: 3D surface plot of P(H1|E) as a function of catch-all parameters.
- Point: show the posterior is not approximately determined — it varies widely.

#### Demo 2: Divergent Rational Agents
- Two agents with identical priors and likelihoods for H1, H2, H3, but different P(E|H_c).
- Feed them a sequence of evidence items.
- Track posteriors over time.
- Point: show they diverge rather than converge, contradicting the "priors wash out" narrative.

#### Demo 3: Historical Reconstruction
- Model a simplified pre-relativistic physics scenario.
- True theory (general relativity) is in the catch-all.
- Show what Bayesian agents with various catch-all assignments would conclude.
- Point: reasonable catch-all assignments lead to confident endorsement of false theories.

#### Demo 4: Hypothesis Space Refinement
- Start with {H1, H2, H_c}. Refine to {H1, H2, H3, H_c'} by pulling H3 out of H_c.
- Show that posteriors change in catch-all-dependent ways.
- Point: Bayesian reasoning is not stable under hypothesis space refinement.

### Section 7: Conclusion

- Summarize: Bayesianism requires well-defined inputs (exhaustive space, catch-all likelihood) that it cannot provide. This is not a minor gap — it makes posteriors indeterminate for open-world scientific reasoning.
- Acknowledge what Bayesianism gets right: coherence constraints, closed-world inference, practical statistical methods.
- The problem is not that Bayesianism is useless but that it is oversold. It is a consistency constraint and a statistical tool, not the "logic of science" or a complete epistemology.
- Gesture toward alternatives: epistemologies that don't require prior probability assignments (Critical Rationalism / Critical Fallibilism), or that handle open-world reasoning differently.
- Note future work: the self-undermining argument (Approach C), the broader survey (Approach A), and the single-hypothesis agent model.

---

## 3. Computational Architecture

```
demos/
  demo1_sensitivity_surface.py
  demo2_divergent_agents.py
  demo3_historical_reconstruction.py
  demo4_space_refinement.py
  shared/
    bayesian_engine.py    # Core Bayes' theorem with catch-all support
    plotting.py           # Shared visualization utilities
    scenarios.py          # Reusable hypothesis/evidence scenarios
```

All demos should:
- Be self-contained and runnable with `python demos/demoN_name.py`
- Produce both terminal output (summary statistics) and saved plots (PNG/SVG)
- Include clear comments mapping code to the formal arguments in the paper
- Use only standard scientific Python (numpy, matplotlib, scipy)

---

## 4. Key Risks and Mitigations

| Risk | Mitigation |
|------|------------|
| Bayesians dismiss as attacking a strawman | Section 4 steelmans each defense explicitly; bayesian-reviewer skill catches strawmanning |
| Mathematical errors undermine credibility | math-proof-checker skill; computational demos cross-validate formal results |
| Quotes misattributed or fabricated | quote-checker skill; prefer linkable sources |
| Argument proves too much (applies to all epistemologies equally) | Section 7 explicitly addresses what's specific to Bayesianism vs. general |
| Scope creep into Approaches A and C | Strict scoping: A/C get brief gestures with pointers to future work |

---

## 5. Methodology: Verify As You Go

As part of the writing/research process, code up numerical simulations and mathematical proof-checks to verify assumptions and results *during* drafting, not just as final demonstrations. Specifically:
- Before asserting any formal claim in the paper, write a small script or derivation that confirms it numerically.
- When a proof step feels non-obvious, implement the scenario computationally and check the result matches the analytic claim.
- These working scripts may later be cleaned up into the final demos, but their primary purpose is epistemic: catching errors early.

### Formal Proofs and Theorem Proving

Key formal results should be presented as rigorous mathematical proofs in the paper, and where feasible, mechanically verified using a theorem prover. Specifically:

- **Section 3 (Propagation):** The theorem on posterior indeterminacy as a function of P(E|H_c) should have a full proof. This is the paper's central formal contribution.
- **Section 5 (Connections):** The equivalence results (priors problem ↔ catch-all, reformulation ↔ catch-all) should be proved, not just argued informally.
- **Theorem prover targets:** Lean 4 is the preferred theorem prover (large community, good mathlib). Coq or Isabelle are acceptable alternatives. The goal is to have at least the core propagation theorem machine-checked.
- **Workflow:** Write the proof on paper first → formalize in Lean 4 → if formalization reveals gaps, fix the paper proof. The formalization is a verification tool, not the presentation format.
- **Scope:** Not every claim needs machine verification. Focus on: (1) the propagation theorem, (2) any result where the proof has subtle steps that a reviewer might challenge. Informal but rigorous arguments are fine for straightforward claims.
- **Directory structure:** Formal proofs go in `proofs/lean/` (or `proofs/coq/`, etc.). Each proof file should reference the corresponding paper section.

---

## 6. Success Criteria

The paper succeeds if:
1. A sophisticated Bayesian (Earman-level, Yudkowsky-level) cannot dismiss the core argument without either (a) conceding the catch-all problem or (b) retreating to a weaker version of Bayesianism than they typically advertise.
2. The formal results are mathematically valid (verified by proof checker).
3. The computational demos are reproducible and clearly illustrate the formal points.
4. All quotes are accurately cited.
5. The argument is proportional — claims exactly what it establishes, no more.
