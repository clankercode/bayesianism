# Math/Proof Review (Pass 2): "Computational Incoherence"

**Reviewer role:** Math/proof checker (Round 2)  
**Date:** 2026-04-03  
**Sections reviewed:** 02 through 06 (formal argument sections) + all four demo scripts  
**Prior review:** REVIEW-math.md (Round 1, same date)  

---

## Summary

Round 1 found 0 CRITICAL, 5 MODERATE, and 9 MINOR issues. This pass re-examines all formal content, checks whether the Round 1 MODERATE issues have been addressed, and looks for anything new.

**Result:** 0 CRITICAL, 1 MODERATE (new), 2 MINOR (new). All five Round 1 MODERATE issues are resolved. The paper's formal apparatus is sound.

---

## Round 1 MODERATE Issues: Status

### M1 (Def 4.2 -- threshold parameter $t$ not introduced)
**STATUS: RESOLVED.**  
Definition 4.2 now reads: "for every instance $(D,E,\varphi,t) \in \mathcal{C}$ --- where $t$ ranges over all rationals in $[0,1]$ and is given as part of the input." The parenthetical dash-clause makes the universal quantification over $t$ explicit. No further action needed.

### M2 (Thm 4.5 -- proof sketch tightness)
**STATUS: RESOLVED.**  
This was the most substantive concern in Round 1. The new adversarial reduction paragraph (Section 4.3, beginning "One might object that a clever updater could maintain coherence on a polynomially-sized set of answered queries while dodging the hard instances...") directly addresses the gap. The new paragraph:

1. Selects an instance $(D,E)$ encoding a Bayesian network from the Dagum-Luby NP-hardness proof, with target node $X$ whose posterior is hard to approximate.
2. Shows that a *single* responsive query on $\varphi = X$ with threshold $t$ solves the decision version of Dagum-Luby's approximation problem (decide whether $P_D(X \mid E) \ge t + \gamma$ or $\le t - \gamma$).
3. Explains why global coherence prevents the updater from giving an arbitrary answer and "patching up coherence elsewhere": the adversary can query $\neg X$ and check whether the pair sums to $1$, or query $X \wedge Y$ and $X \wedge \neg Y$ for an auxiliary $Y$ and check additivity.
4. Concludes that coherence forces the answer to track the genuine posterior, so the responsiveness condition kicks in, and with it the Dagum-Luby hardness.

**Assessment of the adversarial reduction:** The logic is sound. The adversarial construction is essentially an oracle-based reduction. Key verification points:

- *Step 2 is correct:* Responsiveness with gap $\gamma$ means that whenever $|P_D(X \mid E) - t| \ge \gamma$, the updater's output is on the correct side of $t$. This is exactly the promise-gap decision version of posterior approximation. The Dagum-Luby result shows this is NP-hard even in the promise-gap form (their hardness holds for any constant absolute error $\varepsilon > 0$, and an inverse-polynomial $\gamma$ is at least as hard).

- *Step 3 is correct:* Global coherence (Definition 4.1) requires that the map $\varphi \mapsto U(D,E,\varphi)$ extends to a probability measure. This means $U(D,E,X) + U(D,E,\neg X) = 1$ must hold. If the updater returned a value for $X$ that was inconsistent with the true posterior, the adversary can verify this via the complementation check. More generally, finite additivity for $X \wedge Y$ and $X \wedge \neg Y$ (when these are contradictory) forces $U(D,E,X) = U(D,E,X \wedge Y) + U(D,E,X \wedge \neg Y)$, so the updater cannot hide an inconsistency behind a single answer -- the adversary has polynomial-length audit trails available.

- *The argument could be slightly tighter in one respect:* The adversary's audit of coherence (querying $\neg X$, then $X \wedge Y$, etc.) works because those formulas are in the Boolean algebra and the updater must answer them consistently. But the argument as stated does not explicitly say that the adversary's total number of audit queries is polynomial. In practice, a constant number of queries suffices to pin down $U(D,E,X)$ to within the gap $\gamma$ (the complementation check alone requires one additional query). This is clearly polynomial, so the gap is cosmetic rather than substantive. See NEW MODERATE M6 below for the note.

- *Step 4 follows:* If a polytime procedure could solve the promise-gap decision version of posterior inference for Dagum-Luby hard instances, P = NP. Contradiction under standard assumptions.

**Verdict:** The adversarial reduction paragraph successfully closes the gap identified in M2. The proof sketch is now tight enough for a philosophy paper and would satisfy a computer-science reviewer up to the level of detail appropriate for a proof sketch (as opposed to a fully formalized proof).

### M3 (Thm 4.5 -- responsiveness-gap to Dagum-Luby connection)
**STATUS: RESOLVED.**  
The adversarial reduction paragraph now explicitly spells this out: "That single query already solves the decision version of Dagum and Luby's approximation problem (given $t$, decide whether $P_D(X \mid E) \ge t + \gamma$ or $\le t - \gamma$)." The connection between the gap $\gamma$ in Definition 4.2 and the absolute-error parameter in Dagum-Luby is made explicit. No further action needed.

### M4 (Demo 2 -- Tseitin equisatisfiability vs. strict equivalence)
**STATUS: RESOLVED.**  
Demo 2 has been completely rewritten. The current script uses identity-preserving logical rewrites (double negation, De Morgan's laws, distribution against tautologies/contradictions) via the `inflate_equivalent` function. These transformations preserve strict logical equivalence, not merely equisatisfiability. The script:

- Generates a base formula $\varphi$.
- Applies a sequence of equivalence-preserving rewrites to produce $\psi$.
- Cross-checks equivalence both via randomized evaluation (`random_assignment_crosscheck`) and via a self-contained SAT solver (checking both $\varphi \models \psi$ and $\psi \models \varphi$ by testing unsatisfiability of $\varphi \wedge \neg \psi$ and $\psi \wedge \neg \varphi$).
- The formulas $\varphi$ and $\psi$ are over the same variable set.

This now correctly demonstrates strict logical equivalence, aligning with Section 6.1's discussion.

### M5 (Demo 4 -- necessary-condition checks only, not full PSAT)
**STATUS: RESOLVED.**  
Demo 4 has been completely rewritten. The current script formulates coherence verification as a linear feasibility problem: given a truth matrix (propositions by worlds) and credence values, it asks `scipy.optimize.linprog` whether there exists a nonneg distribution over worlds (summing to 1) whose marginals reproduce the given credences. This is exactly the finite analogue of PSAT. The check is now sufficient (not merely necessary) for coherence. The documentation correctly describes this as "the finite analogue of PSAT."

---

## Re-verification of All Formal Content

### Section 2

**Definitions 2.1, 2.2, 2.3; Propositions 2.1, 2.2, 2.3: All remain VALID.** No changes since Round 1. The Round 1 assessment stands.

### Section 3

**Complexity class claims: All remain ACCURATE.**

- Cooper NP-hard: Correct (reduction from 3SAT, Cooper 1990, pp. 393-394, 400-403).
- Roth #P-complete: Correct (Roth 1993, pp. 616-617; Roth 1996, pp. 273-302).
- Dagum-Luby approximate NP-hard: Correct (Dagum & Luby 1993, pp. 141-153).
- Dagum-Luby positive result under Local Variance Bound: Correctly cited (Dagum & Luby 1997, pp. 1-27).

### Section 4

**Definition 4.1 (Global coherence): WELL-FORMED.** Standard finite probability axiom set.

**Definition 4.2 (Responsiveness): WELL-FORMED.** M1 resolved as noted above.

**Definition 4.3 (Polynomial-time computability): WELL-FORMED.** Standard.

**Proposition 4.4 (Degenerate coherent-computable updater): VALID.**  
The point-mass construction is correct. Evaluating a fixed truth assignment against a propositional formula is polynomial in $|\varphi|$. The resulting map is a Dirac measure, trivially coherent. It ignores $D$ and $E$.

**Theorem 4.5 (No-Escape Theorem): VALID.**  
The proof sketch is now complete with the adversarial reduction paragraph. As assessed in the M2 discussion above, the logic is sound. The argument correctly:
- Embeds Dagum-Luby hard instances into the input class.
- Shows that responsiveness forces correct threshold discrimination.
- Shows that global coherence prevents the updater from giving locally inconsistent answers to dodge the hard query.
- Derives a contradiction with NP-hardness under standard complexity assumptions.

**Corollary 4.6: VALID.** Immediate contraposition of Theorem 4.5.

**Definition 4.7 (Ideal Bayesian updater): WELL-FORMED.**

**Corollary 4.8: VALID.** Follows from the trilemma.

**Theorem 4.10 (PSAT is NP-complete): VALID.**  
The reduction from SAT to PSAT is correct: mapping CNF $F = C_1 \wedge \cdots \wedge C_m$ to the PSAT instance $\mu(C_i) = 1$ for each $i$. Forward direction: satisfying assignment gives a point mass. Backward direction: probability-1 clauses force every world in the support to satisfy all clauses. NP-membership correctly attributed to Georgakopoulos, Kavvadias, and Papadimitriou (1988).

### Section 5

**Rice's theorem application (Section 5.3): VALID.**  
$\text{Pred}_E(p) := [P_p(E) > 0]$ is non-trivial (some programs predict $E$, some do not) and extensional (depends on the function computed, not syntax). Rice's theorem applies. The halting-problem construction provides a concrete alternative argument: $P_{q_M}(e) > 0$ iff $M$ halts.

**Solomonoff's universal prior (Section 5.4): VALID.**  
Correctly stated as enumerable but not computable. The disjunctive conclusion (underdetermined or uncomputable) is correctly argued.

**Finite residual case (Section 5.2): VALID.**  
The total-probability decomposition is standard. The conditional intractability claim (inherits NP-hardness when component likelihoods require expressive network inference) is correct.

### Section 6

**Equivalence checking is co-NP-complete (Section 6.1): CORRECT.**  
$\varphi \equiv \psi$ iff $\varphi \leftrightarrow \psi$ is a tautology. TAUTOLOGY is co-NP-complete (complement of SAT). The chain of reasoning is sound.

**Structure learning NP-completeness (Section 6.2): CORRECT attribution.**  
Chickering (1996) and Chickering, Heckerman, and Meek (2004) correctly cited.

**Common-cause divergence example (Section 6.2): CORRECT.**  
Alice's marginalization and Bob's conditional-independence assumption are standard. The claimed 95.5-percentage-point gap with the stated parameters is attributed to the companion paper and stated to have been re-verified.

---

## Demo Scripts Re-verification

All four demos were executed successfully. Results below.

### Demo 1: demo_network_intractability.py (Section 3)

**STATUS: CORRECT.** Runs cleanly. Shows exponential scaling from 410 us at 5 nodes to 700 ms at 30 nodes (1,706x increase). The brute-force enumeration over $2^k$ latent states correctly illustrates the exponential cost of exact inference. Implementation uses log-space arithmetic (logsumexp) to avoid underflow. The posterior values are plausible (all in [0, 1], vary across seeds).

No issues.

### Demo 2: demo_individuation_opacity.py (Section 6)

**STATUS: CORRECT.** Runs cleanly. The rewritten script now uses equivalence-preserving rewrites and a self-contained DPLL SAT solver for verification. Key observations:

- Equivalence is verified both by randomized cross-check (512 random assignments) and by SAT-based entailment checking (both directions).
- The naive agent squares the likelihood (treating two syntactically different but logically equivalent formulas as independent evidence), producing inflated posteriors.
- The largest posterior gap reached 0.190 at 25 variables (ideal 0.595 vs. naive 0.784).
- Verification times remain small at these sizes (up to 0.0032s at 25 variables) but demonstrate the principle that equivalence checking grows with formula complexity.

One observation: the demo's formula sizes are moderate (up to 25 variables, formulas of ~500 AST nodes). At these sizes, the SAT-based checks are fast. The demo correctly demonstrates the *principle* that equivalence checking is co-NP-complete but does not push into the regime where SAT solving itself becomes expensive (which would require hundreds of variables in structured instances, or ~50+ variables with random 3-SAT near the phase transition). This is a reasonable design choice for a demonstration -- the demo shows the *posterior divergence* consequence, not the raw difficulty of SAT solving.

No issues with correctness.

### Demo 3: demo_catch_all_uncomputability.py (Section 5)

**STATUS: CORRECT.** Runs cleanly. Two-part demonstration:

1. Posterior sensitivity: $P(H_1 \mid E)$ swings from 0.550 to 0.071 as $P(E \mid H_c)$ ranges from 0 to 1 (0.479 swing). Priors: $[0.06, 0.10, 0.08, 0.06]$ for explicit hypotheses + 0.70 for catch-all. Verified: $0.06 + 0.10 + 0.08 + 0.06 + 0.70 = 1.00$. Correct.

2. Combinatorial evaluation: Enumerating $2^m - 1$ nonempty subsets of latent mechanisms. Growth from 15 alternatives (m=4) to 262,143 alternatives (m=18), with evaluation time increasing by 1,049x. The exponential scaling is correctly demonstrated.

The bit_count function uses `np.unpackbits` on uint32 arrays viewed as uint8. This is correct for counting set bits.

No issues.

### Demo 4: demo_coherence_verification.py (Section 4)

**STATUS: CORRECT.** Runs cleanly. Key observations:

- The linear-programming formulation is correct: the equality constraint matrix stacks [1,...,1] (normalization) on top of the truth matrix, the equality vector is [1, credences...], and bounds enforce nonnegativity. This is the standard LP formulation of PSAT.
- Coherent fraction drops from 0.93 at n=3 to 0.00 at n=6+. This is expected: random perturbations of coherent credences rapidly leave the coherent polytope as dimensionality grows.
- Verification time grows from 0.0012s to 0.0214s (17.9x increase, n=3 to n=8). The growth is driven by the number of worlds ($2^n$) and propositions ($2^n$), which makes the LP constraint matrix size $2^n \times 2^n$. This is consistent with the PSAT NP-completeness claim.

The sampling strategy (start from a known-coherent distribution, then add small perturbations) is well-designed to produce a mix of coherent and incoherent instances at small $n$, with nearly all incoherent at large $n$.

No issues.

---

## Notation Consistency (Re-check)

All notation remains consistent across sections:

| Symbol | Meaning | Sections |
|--------|---------|----------|
| $\mathcal{F}$ | Boolean algebra of propositions | 2, 4 |
| $P$ | Probability/credence function | 2, 3, 5, 6 |
| $\top, \bot$ | Top and bottom elements | 2, 4 |
| $\varphi, \psi$ | Arbitrary formulas | 2, 4, 6 |
| $D$ | Epistemic description | 4, 5 |
| $U$ | Updating procedure | 4 |
| $E$ | Evidence | 3, 4, 5, 6 |
| $\gamma$ | Gap function (inverse polynomial) | 4 |
| $H_c$ | Catch-all hypothesis | 5 |
| $\Lambda$ | Open-world catch-all function | 5 |

The range switch from $[0,1]$ (reals, Section 2) to $\mathbb{Q} \cap [0,1]$ (rationals, Section 4) is intentional and appropriate (Section 2 defines the ideal; Section 4 defines a computational object). Round 1 noted this as MINOR-8; it remains a minor expositional point.

---

## New Issues Found in Round 2

### MODERATE (1 new issue)

| ID | Section | Issue |
|----|---------|-------|
| M6 | 4.3 (Thm 4.5 adversarial paragraph) | The adversarial construction implicitly assumes the adversary's audit queries (checking $\neg X$, checking $X \wedge Y$ and $X \wedge \neg Y$, etc.) are polynomial in number. This is clearly true (a constant number of queries suffices to verify coherence locally), but the text does not state it. Adding a parenthetical like "a constant number of additional queries suffices to verify local coherence" would make the polytime character of the reduction fully explicit. This is a precision issue, not a correctness issue -- the argument is valid as stated. |

### MINOR (2 new issues)

| ID | Section | Issue |
|----|---------|-------|
| m10 | 4.3 (Thm 4.5 adversarial paragraph) | The paragraph says "the adversary could expose the inconsistency by querying $\neg X$ and checking whether the two values sum to $1$." Strictly, the adversary does not "check" -- the adversary *poses* the query and the coherence requirement is definitional (Definition 4.1 requires $U(D,E,X) + U(D,E,\neg X) = 1$). If the updater is globally coherent by assumption, the check is automatically passed. The argument's real force is that the updater *cannot lie about $X$* precisely because coherence already constrains the answer. The phrasing could be slightly tightened to say "global coherence already forces $U(D,E,X) + U(D,E,\neg X) = 1$, so the answer on $X$ must be the genuine marginal of the posterior." Minor expositional point. |
| m11 | Demo 2 | The `AssertionError` string on line 345 has a typo: "AssertionError" should be "AssertionError" (this is the standard Python class name, so it is correct as an exception class, but the message string "Equivalent-formula construction failed randomized cross-check" is fine). Actually on closer inspection this is `raise AssertionError(...)` which is calling the built-in -- this is a non-standard but valid Python idiom (more commonly `raise AssertionError(...)` or `assert ..., msg`). No functional issue. |

---

## Round 1 MINOR Issues: Status

For completeness, the status of all nine Round 1 MINOR issues:

| ID | Status | Notes |
|----|--------|-------|
| m1 (Prop 2.2 "identical") | OPEN | Low priority, cosmetic. |
| m2 (Section 3.1 "general" networks) | OPEN | Low priority; the text clarifies later. |
| m3 (Thm 4.10 reduction direction) | OPEN | Cosmetic. |
| m4 (Solomonoff semimeasure) | OPEN | The "in effect" hedge is adequate. |
| m5 (TAUTOLOGY complement phrasing) | OPEN | Cosmetic. |
| m6 (Demo 1 docs) | N/A | No issue was identified. |
| m7 (Demo 1 docstring overclaim) | OPEN | Low priority. |
| m8 (Range switch notation) | OPEN | Intentional; cosmetic. |
| m9 (Lambda vs P(E|Hc) relationship) | OPEN | Could be more explicit; cosmetic. |

None of these MINOR issues affect correctness. They are all low-priority expositional suggestions.

---

## Verification of Specific Claims (Re-confirmed)

| Claim | Status |
|-------|--------|
| Cooper NP-hard | CONFIRMED |
| Roth #P-complete | CONFIRMED |
| Dagum-Luby approx NP-hard | CONFIRMED |
| PSAT NP-complete | CONFIRMED |
| Equivalence co-NP-complete | CONFIRMED |
| Rice's theorem application sound | CONFIRMED |
| Solomonoff prior enumerable not computable | CONFIRMED |
| Bayesian network structure learning NP-complete | CONFIRMED |
| Adversarial reduction closes M2 gap | CONFIRMED |

---

## Bottom Line

The paper's formal apparatus is sound. All proofs are valid. All complexity-class claims are accurate. All reductions are correctly stated. The new adversarial reduction paragraph in Section 4.3 successfully closes the gap identified in Round 1 (M2) by providing an explicit mechanism showing how global coherence forces a responsive polytime updater to solve an NP-hard problem. The four demo scripts all run correctly and faithfully illustrate the paper's claims. Both Demo 2 and Demo 4 have been rewritten to address Round 1 concerns (M4 and M5), and now correctly implement strict logical equivalence and full PSAT checking respectively.

The one new MODERATE issue (M6) is a precision point about explicitly noting the polynomial query count in the adversarial construction. It does not affect the validity of the argument. The paper is ready for final formatting with no mathematical corrections required.
