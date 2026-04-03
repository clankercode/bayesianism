# Math/Proof Review: "Computational Incoherence"

**Reviewer role:** Math/proof checker  
**Date:** 2026-04-03  
**Sections reviewed:** 02 through 06 (formal argument sections) + all four demo scripts  

---

## Overall Assessment

The paper's formal apparatus is sound in its core claims. The proofs are valid, the complexity-class attributions are accurate, and the reductions are correctly stated. The main results rely on well-established theorems from the literature (Cooper 1990, Roth 1996, Dagum & Luby 1993, Georgakopoulos et al. 1988, Rice 1953) and correctly invoke them. The computational demos illustrate the paper's claims without overclaiming.

There are no CRITICAL issues. I identified several MODERATE concerns (mostly about proof-sketch rigor and a subtle issue with the Tseitin transform in Demo 2) and several MINOR issues (notation, phrasing, edge cases).

---

## Section 2: Logical Omniscience as Constitutive of Bayesian Coherence

### Proposition 2.2 (Tautologies and contradictions)

**Verdict: VALID, with one MINOR note**

The proof argues that since $T$ is a tautology, $T$ is "identical to the top element $\top$." This is correct in a Boolean algebra (every tautology equals $\top$), but the phrasing could mislead a reader unfamiliar with Boolean algebras into thinking this is a semantic claim about propositional logic. In a Boolean algebra of propositions, tautologies *are* identified with $\top$ by the algebraic structure. The proof is correct as stated.

For the contradiction case: the proof uses $\top = C \vee \neg C$ and $C \wedge \neg C = \bot$, applies additivity, and uses the first part to get $P(\neg C) = 1$. This is correct. The claim that $\neg C$ is a tautology when $C$ is a contradiction is immediate in a Boolean algebra.

- **MINOR-1:** The proof says "Since $T$ is a tautology, it is identical to the top element $\top$ of the Boolean algebra." A slightly more careful statement would be: "Since $T$ is a tautology, $T = \top$ in the Boolean algebra." The word "identical" is fine but could be replaced with "equals" to avoid any philosophical confusion about identity vs. equivalence. *Low priority.*

### Proposition 2.3 (Entailment monotonicity)

**Verdict: VALID**

The proof proceeds: if $A \models B$, then $A \wedge \neg B = \bot$. Then $B = (A \wedge B) \vee (\neg A \wedge B)$. Given $A \models B$, we have $A \wedge B = A$, so $B = A \vee (\neg A \wedge B)$. The two disjuncts are claimed incompatible. Check: $A \wedge (\neg A \wedge B) = (A \wedge \neg A) \wedge B = \bot \wedge B = \bot$. Correct. Finite additivity gives $P(B) = P(A) + P(\neg A \wedge B)$. Non-negativity of $P(\neg A \wedge B)$ gives $P(B) \ge P(A)$. All steps are correct.

No issues.

### Definition 2.3 (Logical omniscience, probabilistic form)

**Verdict: VALID**

This is a stipulative definition linking Propositions 2.2 and 2.3 to the standard epistemic-logic notion. The claim that every coherent Bayesian credence function on a Boolean algebra is logically omniscient in this sense follows immediately from the two propositions. No issues.

---

## Section 3: The Intractability of Bayesian Inference

### Complexity class claims

**Verdict: ACCURATE**

The section makes the following claims about complexity classes:

1. Exact probabilistic inference in Bayesian networks is NP-hard (Cooper 1990). **Correct.** Cooper reduces 3SAT to a restricted form of probabilistic inference.

2. Exact computation of node probabilities is #P-complete (Roth 1993/1996). **Correct.** Roth shows that computing the probability of a node being true is #P-complete. The paper correctly distinguishes NP-hardness (decision) from #P-completeness (counting).

3. Approximating posterior probabilities within absolute error $\varepsilon$ is NP-hard for unrestricted networks (Dagum & Luby 1993). **Correct.** Dagum and Luby prove that approximating $P(X \mid E)$ is NP-hard for general Bayesian networks.

4. Tractable approximation exists under the Local Variance Bound condition (Dagum & Luby 1997). **Correct.** The paper honestly cites this positive result.

- **MINOR-2:** The paper says "probabilistic inference in general Bayesian networks is NP-hard" (Section 3.1), attributing this to Cooper. Cooper's result is specifically about multiply connected networks (singly connected networks admit efficient exact inference via belief propagation). The paper does clarify this later ("multiply connected networks") but the initial statement could be more precise. *Low priority.*

### Bayes' theorem formula (Section 3.2)

$$P(H \mid E) = \frac{P(H \wedge E)}{P(E)}$$

**Verdict: CORRECT**

This is a standard statement of conditional probability. Note the paper uses $P(H \wedge E)$ in the numerator rather than $P(E \mid H) P(H)$, which is equally valid and in some ways more fundamental (it is the definition of conditional probability, from which the "likelihood times prior" form is derived).

---

## Section 4: The No-Escape Theorem

### Definition 4.1 (Global coherence)

**Verdict: WELL-FORMED**

The definition requires $U(D,E,\cdot)$ to extend to a probability measure over the Boolean algebra generated by the queried formulas. The axiom list ($\top \mapsto 1$, $\bot \mapsto 0$, complement rule, finite additivity for incompatible disjuncts) is the standard finite probability axiom set. No issues.

### Definition 4.2 (Responsiveness)

**Verdict: WELL-FORMED, with one MODERATE note**

The definition uses an inverse-polynomial gap function $\gamma(n) > 0$. The formulation requires that when $P_D(\varphi \mid E) \ge t + \gamma$ the updater returns $U > t$, and symmetrically below. This is a reasonable formalization of "can distinguish clear evidential differences."

- **MODERATE-1:** The definition quantifies over instances $(D, E, \varphi, t) \in \mathcal{C}$ where $t$ is a "rational threshold encoded in the input." But Definition 4.2 introduces $t$ for the first time -- it appears neither in the updating procedure's signature $U(D,E,\varphi)$ nor in the formal setup of Section 4.1. The threshold $t$ is an additional parameter used only in the responsiveness definition. This is coherent but the reader must understand that responsiveness is tested against *every* rational threshold, not a fixed one. The text below ("Taking $t = P_D(\varphi)$ recovers the intuitive case...") helps, but a parenthetical clarifying that $t$ ranges over all rationals in $[0,1]$ would improve readability. *This does not affect validity.*

### Proposition 4.4 (Degenerate coherent-computable updater)

**Verdict: VALID**

The proof constructs a point-mass measure at a fixed valuation $w$. Checking $w \models \varphi$ is indeed polynomial in $|\varphi|$ for propositional formulas (evaluate the formula under the fixed truth assignment). The resulting map is a $\{0,1\}$-valued probability measure (a Dirac delta), which is trivially coherent. It ignores $D$ and $E$ entirely, so it is unresponsive. All claims check out.

### Theorem 4.5 (No-Escape Theorem)

**Verdict: VALID AS A PROOF SKETCH, with one MODERATE note**

The argument structure is:

1. The unrestricted input class contains all Bayesian-network instances as a special case.
2. Global coherence forces the updater's answers on different queries to be marginals of a single posterior measure.
3. The cited results (Cooper, Roth, Dagum & Luby) establish that posterior threshold discrimination is NP-hard for unrestricted networks.
4. Therefore a globally coherent, responsive, polynomial-time updater would yield a polynomial-time algorithm for an NP-hard problem, contradicting standard complexity assumptions (P != NP).

This is a valid proof sketch. The key inference (step 4) is sound: if the updater is globally coherent, its answers for different $\varphi$ on a fixed $(D,E)$ must be jointly consistent with some probability measure $\mu$. If it is also responsive, it correctly places posteriors above/below thresholds. If it is also polynomial-time, then querying it on appropriate formulas yields a polytime procedure for threshold-version inference, contradicting NP-hardness.

- **MODERATE-2:** The proof sketch could be tighter about *exactly* how the three properties together yield a polytime algorithm for an NP-hard problem. The current argument says global coherence prevents the updater from "evading hard cases by answering different queries in mutually incompatible ways" but does not make the mechanism fully explicit. Specifically: the reduction from NP-hard posterior inference to the updater works because a responsive updater must place the posterior on the correct side of a threshold $t$ (with gap $\gamma$), and global coherence ensures this is a genuine posterior query (not a heuristic that could give inconsistent answers on related queries). A short formalization showing that one could use such a $U$ to solve the decision version of Cooper's inference problem in polytime would strengthen the argument. However, the informal argument is convincing as stated, and the paper explicitly labels this as a "proof sketch." *This is a completeness concern, not a correctness concern.*

- **MODERATE-3:** The proof relies on the assumption that responsiveness with gap $\gamma(n)$ is sufficient to solve the NP-hard threshold problem. This is the right intuition but one should verify: the NP-hard problems from Cooper and Dagum-Luby are about computing/approximating $P(X = \text{true})$ or $P(X \mid E)$. The responsiveness condition (Definition 4.2) says the updater must land on the correct side of threshold $t$ when the true posterior is $\gamma$ away from $t$. This is indeed sufficient to solve the relevant decision problems: set $t$ to the threshold of interest and the updater gives the correct answer whenever the gap is at least $\gamma$. Since the Dagum-Luby NP-hardness result concerns approximation within absolute error $\varepsilon$, and responsiveness with gap $\gamma = \varepsilon$ implies absolute-error approximation, the connection holds. **Valid on inspection.**

### Corollary 4.6

**Verdict: VALID**

Immediate from Theorem 4.5 by contraposition.

### Theorem 4.10 (PSAT is NP-complete)

**Verdict: VALID**

The reduction from SAT to PSAT is correct and clean:

- Given CNF $F = C_1 \wedge \cdots \wedge C_m$, construct PSAT instance $\mu(C_i) = 1$ for each $i$.
- Forward: if $F$ is satisfiable, point mass on a satisfying assignment gives $\mu(C_i) = 1$ for all $i$.
- Backward: if PSAT is satisfiable, every world in the support of $\mu$ satisfies all clauses (since each clause has probability 1), so $F$ is satisfiable.

Both directions are correct. The paper correctly attributes NP-membership to Georgakopoulos, Kavvadias, and Papadimitriou (1988). The NP-membership direction is nontrivial (it requires a linear-programming characterization) and the paper is right to note that and defer to the literature.

- **MINOR-3:** The proof sketch says "For NP-hardness, a simple reduction from SAT suffices." It would be slightly cleaner to say "from SAT to PSAT" to make the direction explicit, since the other direction (PSAT to SAT, i.e., NP membership) is the harder half and is proved by the cited authors. *Cosmetic.*

### Corollary 4.8

**Verdict: VALID**

This is a straightforward restatement: the only way to get both coherence and responsiveness is to accept intractability (the ideal Bayesian updater). Follows directly from the trilemma.

---

## Section 5: The Uncomputable Catch-All

### Rice's Theorem Application (Section 5.3)

**Verdict: VALID**

The argument:

1. Define $\text{Pred}_E(p) := [P_p(E) > 0]$ -- the property that program $p$ predicts evidence $E$ with positive probability.
2. This is a non-trivial extensional (semantic) property of the function computed by $p$.
3. By Rice's theorem, every non-trivial extensional property of partial computable functions is undecidable.
4. Therefore, no general procedure can decide whether an arbitrary candidate program contributes to the catch-all.

This is a correct application of Rice's theorem. The "non-trivial" condition is met because some programs predict $E$ and some do not. The "extensional" condition is met because the property depends on the function computed, not on syntax.

The halting-problem construction is also correct: given $M$, construct $q_M$ that outputs $e$ iff $M$ halts. Then $P_{q_M}(e) > 0$ iff $M$ halts. This provides an alternative, more concrete undecidability argument.

### Solomonoff's Universal Prior (Section 5.4)

**Verdict: VALID**

The paper correctly states that Solomonoff's universal semimeasure $M$ is:
- Well-defined (it is a valid semimeasure)
- Enumerable (can be approximated from below)
- Not computable (no algorithm returns its exact value on all inputs)

This is standard and correctly cited to Hutter (2003). The paper correctly draws the disjunction: either the catch-all is underdetermined (no completion rule specified) or uncomputable (universal completion rule specified).

- **MINOR-4:** The paper says "$M(x)$ that is, in effect, the ideal open-world Bayesian completion: every computable alternative is already in the prior, weighted by description length." Strictly speaking, $M$ is a *semi*measure (it does not sum to 1) and is not itself a probability measure. The paper's phrasing ("in effect") provides enough hedging, but a footnote acknowledging the semimeasure vs. measure distinction would be more precise. *Low priority.*

### Finite Residual Case (Section 5.2)

**Verdict: VALID**

The formula $P(E \mid H_c) = \sum_{j=1}^m P(E \mid R_j) P(R_j \mid H_c)$ is correct by the law of total probability applied within the residual class. The paper correctly notes this is trivial as algebra but inherits the intractability of exact inference when the component likelihoods involve expressive Bayesian networks.

---

## Section 6: Evidence Individuation as Logical Omniscience Failure

### Equivalence checking is co-NP-complete (Section 6.1)

**Verdict: CORRECT**

The argument: $\varphi \equiv \psi$ iff $\varphi \leftrightarrow \psi$ is a tautology. TAUTOLOGY is co-NP-complete (the complement of SAT). Therefore propositional equivalence is co-NP-complete.

More precisely: checking whether $\varphi \leftrightarrow \psi$ is a tautology is equivalent to checking whether $\neg(\varphi \leftrightarrow \psi)$ is unsatisfiable. Since SAT is NP-complete, unsatisfiability (UNSAT) is co-NP-complete, and TAUTOLOGY reduces to UNSAT (a formula is a tautology iff its negation is unsatisfiable). So equivalence-checking is co-NP-complete. The paper's reasoning is correct.

- **MINOR-5:** The paper says "TAUTOLOGY is the complement of SAT." More precisely, TAUTOLOGY is the complement of UNSAT... actually, let me re-examine. SAT asks "is there a satisfying assignment?" TAUTOLOGY asks "do all assignments satisfy the formula?" These are complements in the sense that $\varphi$ is a tautology iff $\neg \varphi$ is unsatisfiable, so TAUTOLOGY $\le_m$ co-SAT via the map $\varphi \mapsto \neg\varphi$, and similarly co-SAT $\le_m$ TAUTOLOGY. Since co-SAT = co-NP-complete, TAUTOLOGY is co-NP-complete. The paper's shorthand "TAUTOLOGY is the complement of SAT" is slightly imprecise -- it should say "TAUTOLOGY is co-NP-complete (the complement problem of SAT)" -- but the conclusion is correct. *Minor phrasing issue.*

### Bayesian network structure learning is NP-complete/NP-hard (Section 6.2)

**Verdict: CORRECT attribution**

The paper cites Chickering (1996) for NP-completeness of learning Bayesian-network structure and Chickering, Heckerman, and Meek (2004) for NP-hardness in large-sample settings. These are standard results in the structure-learning literature.

### Common-cause example (Section 6.2)

**Verdict: CORRECT**

Alice's likelihood: $P(\mathbf{X} \mid H) = \sum_z P(z \mid H) \prod_i P(X_i \mid z, H)$ -- this is correct marginalization over the latent common cause.

Bob's likelihood: $P(\mathbf{X} \mid H) = \prod_i P(X_i \mid H)$ -- this is the conditional independence assumption (no latent variable).

The claim that Bob's log-likelihood ratio grows as $O(n)$ while Alice's converges to a constant is qualitatively correct: under conditional independence, each observation contributes additively to the log-likelihood ratio, giving linear growth; under the correct model with a common cause, the observations are correlated and the marginal information saturates.

The specific numbers ($\pi = 0.02$, $p = 0.7$, $q = 0.3$, $\delta = 0.05$, posterior gap approaching 0.9545) are attributed to the companion paper (Kaye 2026a) and the paper states these were re-verified.

---

## Demo Scripts Review

### Demo 1: demo_network_intractability.py (Section 3)

**Verdict: CORRECT implementation, with one MINOR caveat**

The script creates random Bayesian networks and performs exact inference by brute-force enumeration of all $2^{n-1}$ joint assignments (one variable is fixed as evidence). The implementation is correct:

- Joint probability is computed as the product of conditional probabilities along the network.
- Numerator sums joint probabilities where the query node = 1; denominator sums all.
- Log-space computation avoids underflow.

The timing shows exponential growth, which is the intended demonstration.

- **MINOR-6:** The script fixes exactly one variable as evidence (the last node), so the enumeration is over $2^{n-1}$ assignments. The script correctly computes `n_free = n - len(evidence)` and `n_assign = 2 ** n_free`. The summary line "Each additional node roughly doubles the computation time" is correct since $2^{n-1}$ doubles when $n$ increases by 1. No issues.

- **MINOR-7:** The docstring says the demo "illustrates why exact Bayesian inference is #P-complete." More precisely, the demo illustrates exponential scaling of brute-force enumeration, which is consistent with #P-completeness but does not itself *prove* or *illustrate the proof of* #P-completeness (that requires a formal reduction). The demo shows intractability empirically. *Minor overclaim in the docstring.*

### Demo 2: demo_individuation_opacity.py (Section 6)

**Verdict: CORRECT with one MODERATE caveat about equisatisfiability vs. equivalence**

The script generates random 3-CNF formulas, applies a Tseitin-like transformation, then shows that a naive surface-feature-based likelihood function yields different posteriors for the two syntactically different but logically equivalent formulas.

- **MODERATE-4:** The Tseitin transformation produces an *equisatisfiable* formula over the original variables, not a *logically equivalent* formula in the standard sense. The transformed formula has additional auxiliary variables. The script's `check_equivalence_sat` function correctly checks equisatisfiability over the original variables (it enumerates models of one formula, projects to original variables, and checks that the other formula is also satisfiable under that projection). This is the right notion for the paper's argument: the two formulas encode the same evidence about the original variables but look syntactically different.

  However, the paper's Section 6.1 discusses logical *equivalence* ($\varphi \equiv \psi$), not equisatisfiability. The Tseitin transform introduces new variables, so the formulas are not equivalent in the standard propositional-logic sense (they are defined over different variable sets). The demo should either: (a) use transformations that preserve strict equivalence over the same variable set (e.g., resolution plus simplification, distribution of disjunctions, etc.), or (b) clearly note in its documentation that it demonstrates equisatisfiability over original variables rather than strict logical equivalence.

  For the paper's philosophical argument, equisatisfiability over original variables is sufficient -- the two formulas describe the same evidence about the original propositions. But the terminology should be consistent.

- The naive-likelihood function is deliberately designed to be sensitive to surface features (clause density, negation fraction, clause length, variable coverage). This is a reasonable model of a bounded agent that uses syntactic heuristics.

- The Bayesian update formula `P(H|E) = P(E|H)*P(H) / P(E)` is correctly implemented.

### Demo 3: demo_catch_all_uncomputability.py (Section 5)

**Verdict: CORRECT**

The script sweeps $P(E \mid H_c)$ over $[0, 1]$ and computes posteriors for named hypotheses. The computation is:

$$P(H_i \mid E) = \frac{P(E \mid H_i) P(H_i)}{P(E)}$$

where $P(E) = \sum_i P(E \mid H_i) P(H_i) + P(E \mid H_c) P(H_c)$.

This is correctly implemented. The priors sum to 1 ($0.40 + 0.15 + 0.10 + 0.35 = 1.00$). The catch-all posterior is computed as the complement. The multi-scenario analysis correctly rescales explicit priors to fill remaining mass when the catch-all prior changes.

- The demonstration effectively shows posterior indeterminacy: the "winning" hypothesis changes depending on $P(E \mid H_c)$. This supports Section 5's argument.

No issues with the probability calculations.

### Demo 4: demo_coherence_verification.py (Section 4)

**Verdict: MOSTLY CORRECT, with one MODERATE note**

The script generates a propositional language (atoms, negations, pairwise conjunctions/disjunctions, tautology, contradiction), generates random credence functions, and checks coherence by verifying axioms.

- **MODERATE-5:** The coherence checks performed are:
  1. $P(\top) = 1$
  2. $P(\bot) = 0$
  3. $P(\varphi) \ge 0$ for all $\varphi$
  4. $P(A \vee B) = P(A) + P(B) - P(A \wedge B)$ (inclusion-exclusion, checked for pairs where both the disjunction and conjunction exist in the enumeration)
  5. $P(\neg A) = 1 - P(A)$ (complementation)

  These are *necessary* conditions for coherence but not the full PSAT check that Theorem 4.10 concerns. PSAT asks: does there exist a probability distribution over models such that each formula receives its assigned probability? The demo's pairwise checks can miss violations detectable only by the full PSAT check (e.g., a credence assignment might pass all pairwise inclusion-exclusion tests but still be globally incoherent because no single probability measure generates those values simultaneously).

  This is actually a *feature* for the paper's argument -- it shows that even incomplete coherence checks grow exponentially. But the demo documentation should note that the checks performed are necessary conditions only, and that the full PSAT check (which is what Theorem 4.10 concerns) is even harder.

- The exponential growth in the demo comes from model enumeration ($2^n$ models to construct the proposition sets), which is the right source of exponential behavior. The number of axiom checks grows polynomially in the number of propositions (which itself grows polynomially in $n$), but constructing the proposition representations requires $2^n$ work.

- For $n > 20$, the script estimates timing by scaling, which is a reasonable practical choice for demonstration purposes.

---

## Notation Consistency Across Sections

**Verdict: GOOD, with MINOR notes**

- $\mathcal{F}$: used consistently for the Boolean algebra of propositions (Sections 2, 4).
- $P$: used for probability/credence function throughout.
- $\top, \bot$: used consistently for top and bottom elements.
- $\varphi, \psi$: used consistently for arbitrary formulas.
- $D$: epistemic description (Section 4 onward).
- $U$: updating procedure (Section 4).
- $E$: evidence (Sections 4, 5, 6).

- **MINOR-8:** Section 2 uses $P : \mathcal{F} \to [0,1]$ and Section 4 uses $U(D,E,\varphi) \in \mathbb{Q} \cap [0,1]$. The range switches from $[0,1]$ (reals) to $\mathbb{Q} \cap [0,1]$ (rationals). This is actually correct -- the updating procedure is a computational object and should return rationals -- but the switch is not explicitly flagged. *Very minor.*

- **MINOR-9:** Section 5 uses both $\Lambda(E; \mathcal{N})$ for the open-world catch-all and $P(E \mid H_c)$ for the catch-all likelihood. These are different quantities ($\Lambda$ is the aggregate, $P(E \mid H_c)$ is the single catch-all likelihood term in Bayes' theorem). The relationship is clear from context but could be made more explicit: $P(E \mid H_c) = \Lambda(E; \mathcal{N})$ when $\Lambda$ is normalized appropriately.

---

## Summary of Issues

### CRITICAL: None

### MODERATE (5 issues)

| ID | Section | Issue |
|----|---------|-------|
| M1 | 4.2 (Def 4.2) | Threshold parameter $t$ appears without prior introduction in the updater's formal signature; clarify that $t$ ranges over all rationals in $[0,1]$. |
| M2 | 4.3 (Thm 4.5) | Proof sketch could be tighter about the exact mechanism by which all three properties yield a polytime algorithm for an NP-hard problem. The informal argument is convincing but a one-paragraph formalization showing the explicit reduction would strengthen it. |
| M3 | 4.3 (Thm 4.5) | Connection between responsiveness-gap and Dagum-Luby absolute-error hardness should be made explicit (the argument is valid but the link is left implicit). |
| M4 | Demo 2 | Tseitin transformation produces *equisatisfiable* formulas (over original variables), not *logically equivalent* formulas in the standard sense. The demo checks the right property but the terminology should align with Section 6.1's discussion of strict equivalence. |
| M5 | Demo 4 | Coherence checks are necessary-condition checks only, not the full PSAT check referenced in Theorem 4.10. The demo should note this distinction. |

### MINOR (9 issues)

| ID | Section | Issue |
|----|---------|-------|
| m1 | 2.3 (Prop 2.2) | "Identical to" could be "equals" for precision. |
| m2 | 3.1 | "General Bayesian networks" should note that hardness is specifically for multiply connected networks (clarified later but not in initial statement). |
| m3 | 4.6 (Thm 4.10) | "For NP-hardness, a simple reduction from SAT suffices" -- add "from SAT to PSAT" to make the direction explicit. |
| m4 | 5.4 | Solomonoff's $M$ is a *semimeasure*, not a measure. The paper hedges with "in effect" but a footnote would be cleaner. |
| m5 | 6.1 | "TAUTOLOGY is the complement of SAT" is slightly imprecise; TAUTOLOGY is co-NP-complete, the *complement class* of SAT's class. |
| m6 | Demo 1 | No issues with the implementation; documentation is clear. |
| m7 | Demo 1 | Docstring says the demo "illustrates why exact Bayesian inference is #P-complete"; it illustrates exponential scaling, not the formal reduction. |
| m8 | Notation | Range switches from $[0,1]$ to $\mathbb{Q} \cap [0,1]$ between Sections 2 and 4 without flagging. |
| m9 | Notation | Relationship between $\Lambda(E; \mathcal{N})$ and $P(E \mid H_c)$ could be made more explicit in Section 5. |

---

## Verification of Specific Claims

### "Exact Bayesian inference is NP-hard" -- CONFIRMED
Cooper (1990) proves this by reduction from 3SAT. The paper correctly cites pages 393-394 and 400-403.

### "#P-completeness of exact node probability computation" -- CONFIRMED
Roth (1993, 1996) proves this. Correctly cited.

### "Approximate inference is NP-hard for unrestricted networks" -- CONFIRMED
Dagum & Luby (1993) prove this. Correctly cited.

### "PSAT is NP-complete" -- CONFIRMED
Georgakopoulos, Kavvadias, & Papadimitriou (1988) prove NP-membership; NP-hardness via the reduction from SAT given in the paper is correct.

### "Propositional equivalence checking is co-NP-complete" -- CONFIRMED
Standard result; correctly derived from co-NP-completeness of TAUTOLOGY.

### "Rice's theorem applies to the catch-all predicate" -- CONFIRMED
The property $\text{Pred}_E(p) = [P_p(E) > 0]$ is non-trivial and extensional. Rice's theorem applies.

### "Solomonoff's universal prior is enumerable but not computable" -- CONFIRMED
Standard result in algorithmic information theory. Correctly cited to Hutter (2003).

### "Bayesian network structure learning is NP-complete" -- CONFIRMED
Chickering (1996). Correctly cited.

---

## Bottom Line

The paper's formal apparatus is sound. All proofs are valid, all complexity-class claims are accurate, and all reductions are correctly stated. The computational demos correctly implement the formal claims (with the caveats about Tseitin equisatisfiability vs. strict equivalence in Demo 2, and the incomplete coherence check in Demo 4). The five MODERATE issues are about precision and completeness of exposition, not about correctness of results. The nine MINOR issues are cosmetic or low-priority clarifications.
