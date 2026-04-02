# The Bayesian Incompatibility Web

## Six commitments that cannot all be true

### What this document proves

Bayesian epistemology rests on a small number of foundational commitments. Individually, each commitment is well-motivated. But they cannot all hold simultaneously. This document identifies six core commitments, proves twelve pairwise and higher-order conflicts among them, and shows that attempted repairs for any one conflict create or worsen others.

The result is not that Bayesianism has *a* problem. It is that Bayesianism faces a web of interconnected impossibilities: a **hexalemma** in which satisfying any five of the six commitments forces violation of the sixth — and in which the most natural repairs to each conflict generate cascading failures elsewhere.

The catch-all hypothesis problem, often treated as one issue among many, functions as the **linchpin**: it is the point where the web is tightest and where the cascading failures originate.

---

## 1. The six commitments

Every major Bayesian epistemologist endorses something close to each of these. They are not strawmen — they are what Bayesians actually claim, stated precisely enough to be tested for consistency.

### (P) Probabilism

Rational credences are represented by a probability function P over a σ-algebra of propositions, satisfying the Kolmogorov axioms: P(Ω) = 1, P(∅) = 0, P(A) ≥ 0, and countable additivity (P(∪Aᵢ) = ΣP(Aᵢ) for disjoint {Aᵢ}).

*Justification claimed by Bayesians:* Dutch book arguments (de Finetti 1937), representation theorems (Savage 1954), accuracy dominance (Joyce 1998).

### (C) Conditionalization

Upon learning evidence E (with P(E) > 0), the rational agent updates to P_new(·) = P(·|E) = P(·∧E)/P(E). This is Bayes' rule applied as a diachronic norm.

*Justification:* Diachronic Dutch book (Lewis 1999), minimizing expected inaccuracy under partitional evidence (Graves 1989).

### (R) Regularity

For any contingent proposition A (neither logically necessary nor logically impossible), 0 < P(A) < 1. No possible proposition receives extreme credence.

*Justification:* Prevents "dogmatism" — the unrevisability of extreme credences under conditionalization. If P(A) = 0, then P(A|E) = 0 for all E. Regularity ensures every possible proposition remains revisable.

### (G) Convergence to truth

With sufficient evidence, rational agents converge to the truth. Formally: if the true state generates evidence according to some distribution P*, then the agent's posteriors converge (P*-almost surely) to concentrating on the truth. Key results: Doob's consistency theorem, Blackwell-Dubins merging of opinions.

*Justification:* This is Bayesianism's primary claim to being a reliable epistemic method. Without convergence, Bayesian updating is just coherent bookkeeping with no truth-tracking guarantee.

### (S) Space completeness

The hypothesis space {H₁, ..., Hₙ} over which Bayesian inference is conducted is exhaustive: one of the Hᵢ is true. This is required for Bayes' theorem to be valid — the denominator P(E) = Σᵢ P(E|Hᵢ)P(Hᵢ) must sum over all possibilities.

*Justification:* Mathematical necessity. Bayes' theorem is derived from the axioms of conditional probability, which presuppose a fixed, complete probability space.

### (D) Prior determinacy

There exist determinate prior probabilities P(Hᵢ) for each hypothesis in the space, and determinate likelihoods P(E|Hᵢ) for each hypothesis-evidence pair. Without these, Bayes' theorem cannot produce a numerical output.

*Justification:* Some Bayesians claim priors can be objective (Jaynes, Williamson). Others accept subjective priors but argue they "wash out" with enough evidence (de Finetti, Howson & Urbach). Both camps require that priors *exist* as determinate numbers.

---

## 2. The twelve conflicts

We now prove that these six commitments conflict, in pairs and in triples. Each conflict is either a formal impossibility result or a demonstrated failure established in the literature. We state each precisely.

### Conflict 1: P + R (Probabilism vs. Regularity)

**The Hájek-Williamson impossibility.**

*Theorem.* Let Ω be an uncountable sample space with a σ-algebra containing all singletons. If P is a countably additive probability measure on Ω, then at most countably many singletons can have P({ω}) > 0. Therefore uncountably many possible outcomes receive probability 0, violating regularity.

*Proof.* For each n ∈ ℕ, let Sₙ = {ω : P({ω}) > 1/n}. Since P(Ω) = 1, each Sₙ has at most n elements (otherwise the probabilities of elements in Sₙ would sum to more than 1). So the set {ω : P({ω}) > 0} = ∪ₙSₙ is a countable union of finite sets, hence countable. Since Ω is uncountable, uncountably many singletons get P = 0. ∎

*Example.* Fair coin tossed infinitely many times. The outcome space {H,T}^ℕ is uncountable. Any specific sequence (e.g., all heads) is possible but must receive P = 0 under the standard product measure. Regularity fails for every specific possible outcome.

*Scope.* This applies whenever the hypothesis space or evidence space is uncountable — which includes virtually all scientific applications (continuous parameters, infinite data streams, etc.).

*Attempted repairs and their costs:*

| Repair | What it sacrifices |
|---|---|
| Drop countable additivity (de Finetti) | Lose convergence theorems, conglomerability, law of large numbers — i.e., G is undermined |
| Use infinitesimal probabilities (Lewis 1980) | Only finitely additive; face "arms race" — larger domains defeat richer ranges (Hájek 2012). Loses standard mathematical infrastructure |
| Accept P = 0 for some possibles, use Popper functions | The ratio definition P(A\|B) = P(A∧B)/P(B) breaks down. Must adopt primitive conditional probability, abandoning the standard formulation of C |

### Conflict 2: C + known evidence (Conditionalization vs. Old Evidence)

**Glymour's problem.**

*Theorem.* If evidence E is already known (P(E) = 1), then for any hypothesis H: P(H|E) = P(H∧E)/P(E) = P(H∧E). Since P(H) = P(H∧E) + P(H∧¬E) and P(¬E) = 0 implies P(H∧¬E) = 0, we get P(H|E) = P(H). Known evidence provides zero confirmation.

*The problem in practice.* Mercury's perihelion precession was known for decades before Einstein's general relativity. Under strict conditionalization, it provides zero confirmation of GR. Yet it is universally regarded as strong evidence. The Bayesian framework cannot account for this without abandoning either C or the assumption that the agent has already conditionalized on E.

*Attempted repairs and their costs:*

| Repair | What it sacrifices |
|---|---|
| Garber (1983): conditionalize on "H entails E" instead | Requires logical non-omniscience — agents uncertain about logic. But Bayesian derivations (Dutch books, accuracy theorems) generally require logical omniscience. Creates tension with justifications for P |
| Counterfactual priors (Howson 1991): use the prior you "would have had" before learning E | Underdetermined — no fact of the matter about counterfactual priors, especially across long cognitive histories. Violates the spirit of D |
| Expansion + replay (λ-Bayesianism v2): expand hypothesis space and reprocess | Requires the free parameter μ; subject to overfitting (Sterkenburg & de Heide 2022). Requires leaving standard Bayesian framework |

### Conflict 3: S + the historical record (Space Completeness vs. Unconceived Alternatives)

**Stanford's empirical argument.**

*Observation (not a theorem — an empirical regularity).* Throughout the history of science, the theories that replaced accepted theories were generally not conceived by the scientists who held the earlier theories. Caloric theory was replaced by kinetic theory; classical mechanics by relativistic and quantum mechanics; phlogiston by oxygen theory; etc. In each case, the successor theory was not in the hypothesis space of the scientists doing inference.

*Formal consequence.* If the true theory is routinely outside the hypothesis space, then S fails as a description of actual epistemic situations. The hypothesis space must include a catch-all Hc = ¬(H₁ ∨ ... ∨ Hₙ) to be exhaustive, but this catch-all is not a hypothesis in any useful sense — it makes no predictions.

*Why this is not just an empirical objection.* Even if you think S might hold in some idealized sense (maybe the agent can conceive of all possibilities in principle), the catch-all is still needed as a formal device to ensure exhaustiveness. And once it's there, it triggers Conflict 5.

### Conflict 4: D + language (Prior Determinacy vs. Language Dependence)

**Bertrand-Goodman-Norton.**

This conflict has three escalating demonstrations showing that determinate priors cannot be assigned without privileging a language or parameterization.

**Stage 1: Bertrand's paradox (1889).** "What is the probability that a random chord of a circle exceeds the side of an inscribed equilateral triangle?" Three natural interpretations of "random chord" yield probabilities 1/2, 1/3, and 1/4. "Equal prior over chords" has no unique meaning.

**Stage 2: Grue (Goodman 1955).** Evidence E (all observed emeralds are green) entails both ALLGREEN and ALLGRUE (where grue = observed before T and green, or not observed before T and blue). Since P(E|ALLGREEN) = P(E|ALLGRUE) = 1, confirmation reduces entirely to P(ALLGREEN) vs. P(ALLGRUE). Any assignment requires privileging one predicate system.

**Stage 3: Norton's incompleteness (2019).** All calculi of inductive inference meeting minimal adequacy conditions fail to determine the inductive import of evidence without externally supplied content. For Bayesianism, this external content is the priors. The theorem establishes that no purely formal principle can generate determinate priors — the problem is not just unsolved but provably unsolvable within the framework.

*Attempted repairs:*

| Repair | What it sacrifices |
|---|---|
| Subjective priors (de Finetti) | Abandons D. Two agents with different priors reach different conclusions from the same evidence. Depends on G to eventually rescue objectivity, but G has its own problems (Conflicts 7, 8) |
| Maximum entropy (Jaynes) | Contradicts C (Seidenfeld 1979 — see Conflict 6). Also depends on parameterization |
| Complexity priors (Solomonoff) | Language-dependent: relative to a "gruesome" UTM, grue is simpler than green (Neth). The problem is displaced, not solved |
| Regularity + indifference | Conflicts with P in uncountable spaces (Conflict 1) |

### Conflict 5: S + D (Space Completeness + Prior Determinacy → Catch-All Indeterminacy)

**The catch-all likelihood problem.**

This is the linchpin conflict. We prove it as a formal impossibility.

*Theorem (Catch-All Indeterminacy).* Let {H₁, ..., Hₙ, Hc} be an exhaustive hypothesis space where Hc = ¬(H₁ ∨ ... ∨ Hₙ) is the catch-all. Let E be any evidence. Then the quantity P(E|Hc) required by Bayes' theorem is not determined by:

(a) the probability axioms,
(b) the agent's knowledge of H₁, ..., Hₙ and their likelihoods, or
(c) any finite body of background knowledge.

*Proof.*

P(E|Hc) is formally defined as:

$$P(E|H_c) = \frac{P(E \wedge H_c)}{P(H_c)} = \frac{\sum_{H \in \mathcal{H}_c} P(E|H) P(H|H_c)}{1}$$

where 𝓗c is the set of all theories consistent with ¬(H₁ ∨ ... ∨ Hₙ).

(a) The probability axioms require P(E|Hc) ∈ [0,1] but impose no further constraint. Any value in [0,1] is consistent with the axioms.

(b) Knowledge of H₁, ..., Hₙ provides no information about the contents of Hc, which by definition consists of theories outside the agent's conception. The likelihoods P(E|Hᵢ) for conceived hypotheses constrain nothing about P(E|Hc).

(c) Background knowledge constrains P(E|Hc) only insofar as it provides information about the theories inside Hc. But by hypothesis, the agent has not conceived of these theories. Knowledge about conceived theories does not determine what unconceived theories predict, since unconceived theories can have arbitrary relationships to conceived ones.

Therefore P(E|Hc) is formally unconstrained within [0,1]. ∎

*Consequence.* Since P(E|Hc) enters the denominator of Bayes' theorem for every conceived hypothesis:

$$P(H_i|E) = \frac{P(E|H_i) P(H_i)}{\sum_j P(E|H_j) P(H_j) + P(E|H_c) P(H_c)}$$

the indeterminacy of P(E|Hc) propagates to every posterior. The Bayesian machinery produces no determinate output when the hypothesis space is open.

*Formal measure of the damage.* Using the λ-Bayesianism framework (where λ = P(E|Hc) ∈ (0,1)), the posterior for any conceived hypothesis Hᵢ ranges over:

$$P(H_i|E) \in \left(\frac{\ell_i p_i}{D + u}, \; \frac{\ell_i p_i}{D}\right)$$

The width of this interval is:

$$\Delta_i = \ell_i p_i \cdot \frac{u}{D(D+u)}$$

This is proportional to u, the catch-all mass. When u is substantial (as Stanford's argument suggests it should be), the intervals are wide — potentially wide enough to make the posterior of a "well-confirmed" hypothesis compatible with values below 0.5.

*Key structural property.* By the Conceived-Order Invariance theorem, this indeterminacy does NOT affect the relative ordering of conceived hypotheses — the ratio P(Hᵢ|E)/P(Hⱼ|E) = ℓᵢpᵢ/ℓⱼpⱼ is independent of P(E|Hc). But it DOES affect:

- Whether any conceived hypothesis is more probable than the catch-all
- The absolute posterior of every conceived hypothesis
- All decision-theoretic consequences (expected utility depends on absolute posteriors)

### Conflict 6: C + D via MaxEnt (Conditionalization vs. Maximum Entropy)

**Seidenfeld's inconsistency (1979).**

Maximum entropy is the most prominent attempt to provide objective priors (satisfying D). Seidenfeld proved it contradicts C.

*Theorem (Seidenfeld 1979).* Let Ω = {1,2,3,4,5,6} with the constraint E[X] = 3.5. The MaxEnt distribution is uniform: P(i) = 1/6 for all i. Now suppose the agent learns E = {2,4,6} (the outcome is even). Two procedures:

- **Conditionalize:** P(i|E) = 1/3 for i ∈ {2,4,6}. Note E[X|E] = (2+4+6)/3 = 4 ≠ 3.5. The constraint is not preserved.
- **Re-apply MaxEnt:** Maximize entropy on {2,4,6} with the original constraint E[X] = 3.5. This yields a *different* distribution (non-uniform on {2,4,6}).

The two procedures give different answers. C and MaxEnt are inconsistent. ∎

*Why this matters.* MaxEnt is not a fringe proposal — it is the most mathematically developed approach to objective priors. If D is to be satisfied via MaxEnt, C must be abandoned. If C is retained, MaxEnt cannot serve as the foundation for D.

### Conflict 7: G + open S (Convergence vs. Open Hypothesis Space)

**Sterkenburg and de Heide (2022).**

*Theorem.* Consider "open-minded Bayesianism" where new hypotheses can be added to the space over time (addressing Conflict 3). Sterkenburg and de Heide prove that all three proposed variants — silent, vocal, and humble open-minded Bayesianism — fail to guarantee truth-convergence. Their "forward-looking" repair achieves strong merger but requires constraints so restrictive that they may not describe actual scientific practice.

*Why this is devastating.* G is Bayesianism's primary selling point — the claim that Bayesian updating is *reliable*, not just coherent. If opening the hypothesis space (which S requires, given Conflict 3) destroys convergence guarantees, then Bayesianism cannot simultaneously be complete (S) and reliable (G).

### Conflict 8: G + subjective D (Convergence vs. Subjective Priors)

**Limitations of washing-out.**

The subjective Bayesian response to Conflict 4 (language dependence of priors) is to accept subjective priors and rely on G: with enough evidence, priors wash out. But the washing-out theorems have three well-known limitations that substantially weaken this defense.

*Limitation 1: Shared support.* The Blackwell-Dubins merging theorem requires absolute continuity: P(E) = 0 ⟹ Q(E) = 0 for any two agents P, Q. If agents disagree about what's *possible* — which happens routinely in scientific disputes — the theorem doesn't apply.

*Limitation 2: Asymptotic only.* No finite-time rate bounds exist. For any evidence history of length k, two agents with different priors can maintain arbitrarily different posteriors while both being perfectly coherent. "Eventually" provides no guidance for actual epistemic decisions.

*Limitation 3: Self-assessed convergence (Belot 2013).* Doob's theorem says P(H|e₁,...,eₖ) → 1_H with **P-probability 1** — that is, the agent is certain by their own lights that they'll converge. Each of two disagreeing agents is self-certain of convergence, yet they disagree about which sequences constitute failure. Belot proved that the failure set (where convergence doesn't occur) is **comeager** — topologically large in the Baire category sense — even though it has measure zero under each agent's own prior. "Probability 1 convergence" is less reassuring than it sounds.

### Conflict 9: D + R + P (Prior Determinacy + Regularity + Probabilism)

**The infinite lottery.**

Consider a fair lottery over ℕ (a countably infinite set). Fairness requires P({n}) = c for all n, for some constant c. If c > 0, then ΣP({n}) = ∞ ≠ 1, violating P (specifically, countable additivity). If c = 0, then ΣP({n}) = 0 ≠ 1, also violating P. And any assignment with P({n}) = 0 violates R.

There is no probability function that is regular, countably additive, and uniform over a countably infinite set.

### Conflict 10: P + C + certainty (Probabilism + Conditionalization → Irreversible Certainty)

**The ratchet effect.**

Under C, learning E sets P_new(E) = 1. By the proof in Conflict 2, P(E|F) = 1 for all subsequent evidence F. Therefore:

- Learned evidence can never be retracted.
- If you ever become certain of H (P(H) = 1), no evidence can reduce your credence.

This interacts with R: regularity forbids P = 0 or 1 for contingent propositions, but C *requires* setting P(E) = 1 for learned evidence. So C and R directly conflict for any contingent evidence. Strict adherence to both is impossible.

*Jeffrey conditionalization* was designed to fix this (allowing uncertain evidence), but introduces its own pathologies — including convergence to false certainty under repeated uncertain updating (Trpin 2020) and non-commutativity (Domotor 1980).

### Conflict 11: G + D + Conflict 5 (Convergence + Determinacy + Catch-All)

**Convergence requires what the catch-all denies.**

The convergence theorems (G) require the true hypothesis to have positive prior probability: P(H_true) > 0. When the true theory is inside the catch-all (unconceived), it does not have its own probability assignment. The catch-all has positive mass u > 0, but this provides no guarantee that P(H_true) > 0 in any decomposition of the catch-all — because there is no decomposition (the theories are unconceived).

Formally: G requires the hypothesis space to include the truth (this is a consequence of S). Conflict 3 shows S routinely fails. The catch-all is an attempt to restore S, but the convergence theorems require more than collective positive mass on the catch-all — they require positive mass on the specific true theory. The catch-all cannot provide this because its internal structure is unknown.

### Conflict 12: Multiple-commitment impossibilities

**The Seidenfeld-Kadane-Schervish aggregation impossibility (1989).**

Even granting P, C, and D for individual agents, there is generally no aggregate Bayesian expected utility maximizer representing the Pareto preferences of two or more Bayesian agents. Bayesian rationality is not closed under aggregation. This means G (in its social form — communities converging to shared truth) faces an additional obstacle beyond Conflict 8.

**Brössel's confirmation measure impossibility (2013).**

There exist multiple non-equivalent confirmation measures (difference, ratio, likelihood ratio, etc.). No single measure renders all standard Bayesian confirmation arguments valid. The plurality is not mere convenience — it is a formal impossibility.

---

## 3. The cascade structure

The twelve conflicts are not independent. They form a directed graph where attempting to resolve one conflict forces violations of others. Here is the cascade, starting from the most empirically secure premise.

### Starting point: S fails (Conflict 3)

Stanford's argument, backed by extensive historical evidence, establishes that the hypothesis space in real science is routinely incomplete. This is not a theoretical possibility — it is the observed pattern. The true theory is usually not among the options scientists are considering.

### Step 1: Repairing S requires a catch-all → triggers Conflict 5

To maintain S formally, we add a catch-all Hc = ¬(H₁ ∨ ... ∨ Hₙ). Now S is satisfied (the space is exhaustive by construction). But the catch-all's likelihood P(E|Hc) is indeterminate (Conflict 5), violating D.

### Step 2: Repairing D for the catch-all → three options, all costly

**Option 2a: Assign a specific P(E|Hc).** This restores D but introduces systematic error. Any fixed value will differ from the true catch-all likelihood (which depends on unconceived theories), causing convergence to false conclusions. G is undermined.

**Option 2b: Use imprecise probabilities (interval-valued P(E|Hc)).** This is the λ-Bayesianism move. It abandons D (credences are no longer point-valued) but preserves honesty. However, it loses the Dutch book justification for P (Dutch books require precise credences), weakening the foundation for P.

**Option 2c: Accept subjective P(E|Hc) and appeal to convergence.** This requires G, but G fails for open hypothesis spaces (Conflict 7).

### Step 3: Each option generates further cascades

**From 2a (fixed catch-all likelihood):**
- Fixed P(E|Hc) → catch-all systematically over/underweighted → false certainty in conceived hypothesis → violates G
- To restore G, need to open the space to new hypotheses → back to open S → Conflict 7 (open-minded convergence fails)

**From 2b (imprecise probabilities):**
- Imprecise credences → interval posteriors → some decisions underdetermined
- Dutch book arguments require precise credences → P's justification weakened
- Must move to alternative justification (accuracy dominance) → but Norton (2024) argues scoring rule vindication is circular
- Sequential imprecise updating requires rectangular process semantics → significant mathematical overhead
- Convergence status unknown (open problem)

**From 2c (subjective catch-all + convergence):**
- Convergence requires shared support (Conflict 8) → agents must agree on what's possible
- In open hypothesis spaces, agents routinely disagree about what's possible (one conceives theories the other doesn't)
- Even with shared support, convergence is asymptotic with no finite bounds and self-assessed (Belot 2013)
- Sterkenburg & de Heide (2022) prove that even the best open-minded Bayesian variants fail convergence

### Step 4: The prior problem creates a parallel cascade

Independent of the catch-all, the prior problem (Conflict 4) undermines D for conceived hypotheses:

- Objective priors via MaxEnt → Conflict 6 (contradicts C)
- Objective priors via indifference → Conflict 1 (fails in uncountable spaces) and Bertrand's paradox
- Subjective priors → requires G to wash out → Conflicts 7, 8
- Complexity priors → language-dependent (Neth)

### The cascade diagram

```
S fails (Stanford, empirical)
  │
  ├─ Add catch-all to restore S
  │    │
  │    └─ P(E|Hc) indeterminate (Conflict 5)
  │         │
  │         ├─ Fix P(E|Hc) ──→ False certainty ──→ G fails
  │         │                                         │
  │         │                     ┌───────────────────┘
  │         │                     │
  │         │              Open space to fix G
  │         │                     │
  │         │              Conflict 7: open-minded G fails anyway
  │         │
  │         ├─ Go imprecise ──→ D abandoned
  │         │                     │
  │         │              P's justification weakened (no Dutch books)
  │         │                     │
  │         │              Accuracy dominance? ──→ Norton: circular
  │         │
  │         └─ Subjective ──→ Needs G to wash out
  │                               │
  │                        Conflicts 7, 8: G fails for open/subjective
  │
  └─ (Parallel) Prior problem (Conflict 4)
       │
       ├─ MaxEnt ──→ Conflict 6: contradicts C
       ├─ Indifference ──→ Conflicts 1, Bertrand
       ├─ Subjective ──→ Needs G ──→ Conflicts 7, 8
       └─ Complexity ──→ Language-dependent (Neth)
```

Every path through the cascade terminates in an unresolved conflict. There is no consistent resolution that preserves all six commitments.

---

## 4. The formal hexalemma

We can now state the main result precisely.

### Theorem (Bayesian Hexalemma)

No epistemological framework can simultaneously satisfy all six of:

**(P)** Probabilism: credences are a countably additive probability measure

**(C)** Conditionalization: updating proceeds by Bayes' rule

**(R)** Regularity: no contingent proposition gets P = 0 or 1

**(G)** Convergence: posteriors converge to the truth with probability 1

**(S)** Space completeness: the hypothesis space contains the true hypothesis

**(D)** Prior determinacy: all priors and likelihoods are determinate real numbers

### Proof (by exhaustive case analysis)

We show that every subset of five commitments is inconsistent with the sixth, meaning that no five can be jointly maintained.

**P,C,R,G,S → ¬D.** Given S, the space includes a catch-all. P(E|Hc) is indeterminate (Conflict 5). Therefore D fails.

**P,C,R,G,D → ¬S.** D requires determinate likelihoods for all hypotheses. If S holds, the catch-all needs a likelihood, but D cannot provide one (Conflict 5). Therefore S must be dropped — but then the space is incomplete and the true hypothesis may be absent, in which case G fails too (the true hypothesis has P = 0 because it's not in the space). Contradiction. Therefore ¬S. But without S, G also fails, so this subset is actually inconsistent with *both* S and G.

**P,C,R,S,D → ¬G.** S + D + the catch-all requires a fixed P(E|Hc). This causes systematic bias, leading to convergence to false certainty when the truth is in the catch-all (demonstrated in the λ-Bayesianism analysis). Therefore G fails.

**P,C,G,S,D → ¬R.** P + countable additivity in uncountable spaces forces P = 0 on uncountably many possible outcomes (Conflict 1). Therefore R fails.

**P,R,G,S,D → ¬C.** C requires setting P(E) = 1 for learned evidence, violating R for contingent E (Conflict 10). Also, if D is achieved via MaxEnt, C directly contradicts it (Conflict 6). Therefore C fails.

**C,R,G,S,D → ¬P.** If R holds in uncountable spaces, P (specifically countable additivity) must be abandoned (Conflict 1). Alternatively: P requires a well-defined probability function, but Conflicts 5 and 4 show that D cannot provide determinate inputs. Therefore P (as a complete, well-defined probability function) fails.

Each five-element subset forces the sixth to fail. ∎

---

## 5. Diagnostic application: how robust are paradigm confirmations?

The catch-all indeterminacy (Conflict 5) has a quantitative bite. We can measure exactly how much the catch-all undermines specific confirmation claims using the λ-Bayesianism framework.

### Method

For a historical confirmation case, we need:
- P(Hᵢ): the prior on the confirmed hypothesis
- P(E|Hᵢ): the likelihood (how well the hypothesis predicts the evidence)
- D = Σⱼ P(E|Hⱼ)P(Hⱼ): the total conceived evidence mass
- u = P(Hc): the catch-all mass

The posterior interval is P(Hᵢ|E) ∈ (ℓᵢpᵢ/(D+u), ℓᵢpᵢ/D).

The key diagnostic question: **for what catch-all mass u does the posterior interval span the decision-relevant threshold (e.g., 0.5)?** If the answer is "u doesn't need to be very large," then the confirmation is fragile — it depends heavily on the assumption that unconceived alternatives aren't serious competitors.

### Case 1: Mercury's perihelion confirming General Relativity

**Setup.** Before Einstein, the anomalous precession of Mercury's perihelion (43 arcseconds/century) was unexplained. Newton's theory (H_N) predicted ~0; GR (H_GR) predicted exactly 43". One conceived rival existed: Vulcan (H_V, a hypothetical planet), which could also explain the precession.

Using rough numbers:
- P(H_GR) = 0.2 (GR was new, partially confirmed by other means)
- P(H_N) = 0.3 (still dominant, but the anomaly was known)
- P(H_V) = 0.1 (Vulcan hypothesis was active)
- u = P(Hc) = 0.4 (other unknown theories)
- P(E|H_GR) = 0.99 (GR predicts 43" almost exactly)
- P(E|H_N) = 0.01 (Newton predicts ~0)
- P(E|H_V) = 0.5 (Vulcan could be tuned to match)

Computed values:
- D = 0.99×0.2 + 0.01×0.3 + 0.5×0.1 = 0.198 + 0.003 + 0.05 = 0.251
- ℓ_GR × p_GR = 0.198

Posterior interval for GR:

$$P(H_{GR}|E) \in \left(\frac{0.198}{0.251 + 0.4},\; \frac{0.198}{0.251}\right) = (0.304,\; 0.789)$$

**This interval spans 0.5.** Whether GR is more likely than not after the Mercury evidence *depends entirely on the catch-all*. If λ (the catch-all's likelihood for the evidence) is high — meaning some unconceived theory also predicts Mercury's precession well — then GR's posterior drops below 0.5.

The confirmation is robust against H_N and H_V (GR beats them regardless of λ, by Theorem 1). But it is NOT robust against the catch-all. The conclusion "GR is probably true" requires assuming u is small — i.e., that there probably isn't an unconceived alternative that also explains the precession.

### Case 2: When is confirmation catch-all-robust?

For P(Hᵢ|E) > 0.5 to be robust (hold for all λ), we need:

$$\frac{\ell_i p_i}{D + u} > 0.5$$

Solving: ℓᵢpᵢ > (D + u)/2 = (D + u)/2.

Since D + u ≤ 1 (and equals 1 - probability of evidence being impossible under all hypotheses), we need ℓᵢpᵢ > 0.5 approximately. Given that pᵢ < 1, this requires both a high likelihood AND a high prior.

**In practice, this means:** robust confirmation (surviving any catch-all scenario) requires the hypothesis to start with a high prior AND predict the evidence with high probability. A novel theory (low prior) can never be robustly confirmed against the catch-all by a single piece of evidence, no matter how well it predicts. This formalizes the intuition that novel theories need extensive, varied evidence to overcome the possibility that some unconceived alternative does equally well.

### What the diagnostic reveals

The diagnostic makes visible something Bayesians usually suppress: **every confirmation claim implicitly assumes a bound on the catch-all mass.** When a Bayesian says "E confirms H," they are implicitly saying "E confirms H, conditional on unconceived alternatives being unlikely." The λ-Bayesianism framework makes this hidden premise explicit and quantifiable.

---

## 6. Philosophical interpretation

### What the hexalemma means

The hexalemma does not show that Bayesian methods are useless. It shows that **Bayesian epistemology cannot be a complete, self-contained account of rational belief revision.** Any implementation must abandon at least one of the six commitments, and every abandonment has substantive consequences.

The most common actual practice among Bayesian scientists is to tacitly abandon S (work with an incomplete hypothesis space and hope the truth is in it) and D (use priors that are "reasonable" without formal justification). This works well when the truth happens to be among the conceived hypotheses. When it isn't — which Stanford argues is the historically typical case — the entire apparatus produces confident answers that are wrong, with no internal diagnostic indicating anything is amiss.

### The catch-all as linchpin

The catch-all problem (Conflict 5) is the linchpin because it sits at the intersection of four other conflicts:

- S requires a catch-all → Conflict 5 makes D fail for the catch-all
- Without D for the catch-all → C produces indeterminate outputs
- Indeterminate outputs → G cannot be established
- Attempting to bypass with subjective/fixed values → false certainty or language dependence

Resolve Conflict 5 and the cascade largely unravels. But Conflict 5 is provably unresolvable within the standard Bayesian framework (the proof in §2 shows P(E|Hc) is formally unconstrained). The only responses involve either accepting imprecision (abandoning D) or supplementing Bayesianism with external content (abandoning self-containment).

### Relation to Popper-Miller (1983)

Popper and Miller proved that the "inductive component" of probabilistic confirmation is always non-positive. The hexalemma provides a different but complementary result: even the *deductive* component of Bayesian confirmation (the part driven by likelihoods and evidence) is undermined by the catch-all's indeterminacy. Together, these results suggest that probability theory, while mathematically coherent, cannot serve as a complete foundation for inductive inference.

---

## 7. Summary of formal results

| # | Result | Status | Source |
|---|---|---|---|
| 1 | P + R impossible in uncountable spaces | Proved | Hájek 2003, Williamson 2007 |
| 2 | C + known evidence → zero confirmation | Proved | Glymour 1980 |
| 3 | S fails empirically | Established | Stanford 2006 |
| 4 | D is language-dependent | Proved | Bertrand 1889, Goodman 1955, Norton 2019 |
| 5 | S + D → catch-all indeterminacy | Proved (this document) | Shimony 1970, Earman 1992, formalized here |
| 6 | MaxEnt contradicts C | Proved | Seidenfeld 1979 |
| 7 | Open-minded G fails | Proved | Sterkenburg & de Heide 2022 |
| 8 | Subjective G requires untenable assumptions | Established | Belot 2013, Diaconis & Freedman 1986 |
| 9 | D + R + P impossible in infinite spaces | Proved | Standard (infinite lottery) |
| 10 | P + C → irreversible certainty, violating R | Proved | Jeffrey 1965, Earman 1992 |
| 11 | G requires truth in space, catch-all can't guarantee this | Proved (this document) | Connected from Conflicts 3, 5 |
| 12a | Bayesian aggregation impossible | Proved | Seidenfeld, Kadane, Schervish 1989 |
| 12b | No unified confirmation measure | Proved | Brössel 2013 |
| **H** | **Hexalemma: {P,C,R,G,S,D} jointly inconsistent** | **Proved (this document)** | **Synthesis of above** |
| **D1** | Paradigm confirmations are catch-all-fragile | Demonstrated | λ-Bayesianism diagnostic (this document) |

---

## References

- Belot, G. (2013). "Bayesian orgulity." *Philosophy of Science* 80(4): 483–503.
- Bertrand, J. (1889). *Calcul des probabilités.*
- Brössel, P. (2013). "The problem of measure sensitivity redux." *Philosophy of Science* 80(3): 378–397.
- de Finetti, B. (1937). "La prévision: ses lois logiques, ses sources subjectives." *Annales de l'IHP* 7(1): 1–68.
- Diaconis, P. and Freedman, D. (1986). "On the consistency of Bayes estimates." *Annals of Statistics* 14: 1–26.
- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory.* MIT Press.
- Garber, D. (1983). "Old evidence and logical omniscience in Bayesian confirmation theory." In *Testing Scientific Theories*, ed. J. Earman, 99–131.
- Glymour, C. (1980). *Theory and Evidence.* Princeton UP.
- Goodman, N. (1955). *Fact, Fiction, and Forecast.* Harvard UP.
- Hájek, A. (2003). "What conditional probability could not be." *Synthese* 137(3): 273–323.
- Howson, C. (1991). "The 'old evidence' problem." *BJPS* 42(4): 547–555.
- Jeffrey, R. (1965). *The Logic of Decision.* McGraw-Hill.
- Joyce, J. (1998). "A nonpragmatic vindication of probabilism." *Philosophy of Science* 65(4): 575–603.
- Neth, S. "A dilemma for Solomonoff prediction." PhilArchive.
- Norton, J. (2019). "The material theory of induction." *BJPS* 70: 1119–1144.
- Norton, J. (2024). *The Large-Scale Structure of Inductive Inference.*
- Popper, K. and Miller, D. (1983). "A proof of the impossibility of inductive probability." *Nature* 302: 687–688.
- Seidenfeld, T. (1979). "Why I am not an objective Bayesian." *Theory and Decision* 11(4): 413–440.
- Seidenfeld, T., Kadane, J., and Schervish, M. (1989). "On the shared preferences of two Bayesian decision makers." *Journal of Philosophy* 86(5): 225–244.
- Shimony, A. (1970). "Scientific inference." In *The Nature and Function of Scientific Theories*, ed. R. Colodny, 79–172.
- Stanford, P.K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives.* Oxford UP.
- Sterkenburg, T. and de Heide, R. (2022). "On the truth-convergence of open-minded Bayesianism." *Review of Symbolic Logic* 15(1): 64–100.
- Trpin, B. (2020). "Jeffrey conditionalization: proceed with caution." *Philosophical Studies* 177: 3053–3074.
- Williamson, T. (2007). "How probable is an infinite sequence of heads?" *Analysis* 67(3): 173–180.
