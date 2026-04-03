# Formal Claims Verification Report

**Paper:** Computational Incoherence: Why No Tractable Agent Can Be Bayesian  
**Date:** 2026-04-03  
**Purpose:** Verify six formal claims planned for the paper, with exact results, caveats, and citations.

---

## Claim 1: Boolean Equivalence Is co-NP-Complete

**Planned use:** Section 6 argues that evidence individuation requires recognizing when two evidence descriptions are logically equivalent, which is co-NP-complete for propositional logic.

**Verdict: VERIFIED**

### Details

Determining whether two propositional formulas are logically equivalent reduces to the TAUTOLOGY problem: two formulas $\varphi$ and $\psi$ are equivalent if and only if $\varphi \leftrightarrow \psi$ is a tautology. TAUTOLOGY (deciding whether a given propositional formula is true under all assignments) is the canonical co-NP-complete problem. Since the reduction from equivalence to tautology is polynomial (construct $\varphi \leftrightarrow \psi$), and the reverse reduction is trivial (a formula $\alpha$ is a tautology iff $\alpha \equiv \top$), **propositional equivalence checking is co-NP-complete**.

This is a standard textbook result. The completeness of TAUTOLOGY for co-NP follows directly from the NP-completeness of SAT (Cook 1971; Levin 1973): a formula $\alpha$ is a tautology iff $\neg \alpha$ is unsatisfiable, so TAUTOLOGY is the complement of SAT.

### Caveats

1. **co-NP-complete, not NP-complete.** Be precise about which class. NP-hard would also be correct (co-NP-complete problems are co-NP-hard, and assuming $NP \neq co\text{-}NP$, they are not in NP). But the precise statement is co-NP-complete.
2. **Applies to propositional logic specifically.** For first-order logic, equivalence is undecidable (not merely intractable). For restricted fragments (e.g., Horn clauses, 2-CNF), equivalence can be checked in polynomial time. Our claim should specify "propositional logic in general" or "unrestricted propositional formulas."
3. **Worst-case complexity.** An objector could note that particular equivalence-checking instances arising in scientific practice might be easy. The claim is about worst-case complexity over all propositional formulas. This is sufficient for our argument (we need to show that the *general* task Bayesian coherence requires is intractable, not that every instance is hard).

### Citation

The co-NP-completeness of TAUTOLOGY is a standard result. Standard references:

- Cook, S. A. (1971). "The Complexity of Theorem-Proving Procedures." *Proceedings of the Third Annual ACM Symposium on Theory of Computing*, 151--158. DOI: [10.1145/800157.805047](https://doi.org/10.1145/800157.805047)
- Papadimitriou, C. H. (1994). *Computational Complexity*. Addison-Wesley. (Chapter 9, Theorem 9.3 and surrounding discussion on co-NP.)
- Sipser, M. (2013). *Introduction to the Theory of Computation*, 3rd ed. Cengage. (Chapter 7.)

The reduction from equivalence to tautology is elementary and appears in any complexity textbook. For a direct reference to circuit equivalence being in co-NP, see:

- Papadimitriou, C. H. (1994). *Computational Complexity*. Addison-Wesley. (Discusses circuit equivalence as a co-NP problem.)

---

## Claim 2: Rice's Theorem Applies to the Catch-All

**Planned use:** Section 5 argues that $P(E \mid H^c)$ is uncomputable because evaluating it requires determining a non-trivial property of computable functions (their predictions on evidence $E$), and Rice's theorem says any non-trivial semantic property of the language recognized by a Turing machine is undecidable.

**Verdict: PARTIALLY VERIFIED -- the connection is real but requires careful framing**

### Details

**Rice's theorem (formal statement):** Let $P$ be a set of partial computable functions such that $P \neq \emptyset$ and $P$ is not the set of all partial computable functions (i.e., $P$ is non-trivial). Then the index set $A = \{n : \varphi_n \in P\}$ is undecidable. Equivalently: any non-trivial extensional property of partial computable functions is undecidable. (Here "extensional" means the property depends only on the function computed, not on the program computing it.)

**Application to the catch-all:** The argument would run as follows:

1. The catch-all $H^c$ encompasses all hypotheses not explicitly considered. If hypotheses are modeled as computable functions (or programs/Turing machines), $H^c$ includes all computable functions not in the explicitly enumerated set $\{H_1, \ldots, H_n\}$.
2. Computing $P(E \mid H^c)$ requires, at minimum, determining something about the behavior of these functions on the evidence $E$ -- e.g., "does this program predict $E$?" or "what probability does this program assign to $E$?"
3. By Rice's theorem, any non-trivial question about the function computed by a program is undecidable.

Therefore, $P(E \mid H^c)$ cannot be computed in general when the hypothesis space includes all computable hypotheses.

### Caveats

1. **The application is not direct.** Rice's theorem applies to *deciding membership in an index set* -- i.e., "given a program index $n$, does $\varphi_n$ have property $P$?" The catch-all problem is not exactly this: it requires *aggregating* over all programs not in the explicit set, not just classifying a single program. The connection is real (the aggregation requires evaluating a non-trivial property of each alternative), but the paper should frame this as "Rice's theorem implies that even the *components* of the catch-all computation are undecidable" rather than "Rice's theorem directly proves $P(E \mid H^c)$ is uncomputable."

2. **The stronger result is Solomonoff-style uncomputability.** The most direct argument for the uncomputability of catch-all-style quantities comes from the theory of algorithmic probability: the Solomonoff prior $M(x) = \sum_p 2^{-|p|} \cdot [\text{program } p \text{ outputs } x]$ is well-defined but uncomputable (it requires summing over all programs, and determining whether a given program outputs $x$ is undecidable by the halting problem). This is a stronger and more direct argument than the Rice's theorem route.

3. **Finite vs. infinite hypothesis spaces.** If the hypothesis space is *finite* and all hypotheses are explicitly specified, the catch-all problem is merely the problem of enumerating omitted hypotheses (epistemically hard but not computably impossible). Rice's theorem applies when the space of alternatives is the set of all computable functions (or an effectively generated subset). The paper should be clear about which case is being discussed.

4. **Rice's theorem concerns semantic properties.** It does not apply to syntactic properties of programs. The property "program $p$ halts on input $E$" is a semantic property (it depends on the function computed, not the code), so Rice's theorem applies. But properties like "program $p$ has fewer than 100 lines" are syntactic and decidable.

5. **Partial vs. total functions.** Rice's theorem applies to partial computable functions (which is the standard setting). This is fine for our purposes since hypotheses-as-programs may not halt on all inputs.

### Recommended framing

Rather than saying "by Rice's theorem, $P(E \mid H^c)$ is uncomputable," say:

> Computing $P(E \mid H^c)$ when the hypothesis space includes all computable hypotheses requires evaluating, for each alternative program $p \notin \{H_1, \ldots, H_n\}$, whether $p$ predicts $E$ and with what probability. By Rice's theorem, even determining whether a single program predicts $E$ is undecidable (since "predicts $E$" is a non-trivial semantic property of the function computed). The aggregate $P(E \mid H^c)$ inherits this uncomputability. More directly, $P(E \mid H^c)$ in the limit of all computable hypotheses converges to a Solomonoff-style universal mixture, which is itself uncomputable.

### Citation

- Rice, H. G. (1953). "Classes of Recursively Enumerable Sets and Their Decision Problems." *Transactions of the American Mathematical Society*, 74(2), 358--366. DOI: [10.2307/1990888](https://doi.org/10.2307/1990888)
- Rogers, H. (1967). *Theory of Recursive Functions and Effective Computability*. McGraw-Hill. (Chapter 14, Rice's theorem and its extensions.)
- Sipser, M. (2013). *Introduction to the Theory of Computation*, 3rd ed. Cengage. (Theorem 5.22.)
- Solomonoff, R. J. (1964). "A Formal Theory of Inductive Inference." *Information and Control*, 7(1), 1--22. DOI: [10.1016/S0019-9958(64)90223-2](https://doi.org/10.1016/S0019-9958(64)90223-2)
- Li, M. & Vitanyi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications*, 3rd ed. Springer. (Chapter 4, uncomputability of the universal prior.)

For the catch-all hypothesis in Bayesian epistemology:

- Shimony, A. (1970). "Scientific Inference." In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories*, Pittsburgh: University of Pittsburgh Press, 79--172. Reprinted in Shimony (1993), *Search for a Naturalistic World View*, Vol. 1.
- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. Cambridge, MA: MIT Press. (Discusses the catch-all as a "well for initial probabilities" for unconceived theories; see Chapter 7.)

---

## Claim 3: Coherence Checking Is NP-Hard

**Planned use:** Section 4 argues that checking whether a set of credences over a propositional language satisfies the probability axioms is NP-hard, via reduction from SAT.

**Verdict: VERIFIED -- but the precise result is NP-completeness (not just NP-hardness), and the standard formulation is "probabilistic satisfiability" (PSAT)**

### Details

The problem of checking whether a set of probability assignments to propositional formulas is *coherent* (i.e., whether there exists a probability distribution over truth assignments consistent with the given probability values) is equivalent to the **probabilistic satisfiability (PSAT)** problem.

**PSAT:** Given propositional clauses $C_1, \ldots, C_m$ and probability values $p_1, \ldots, p_m$, does there exist a probability distribution over truth assignments such that $\Pr[C_i] = p_i$ for all $i$?

This is a generalization of classical SAT (take $p_i = 1$ for all clauses). Therefore PSAT is immediately NP-hard (by restriction). Georgakopoulos, Kavvadias, and Papadimitriou (1988) proved that PSAT is **NP-complete**. Remarkably, PSAT remains NP-complete even when restricted to clauses with at most 2 literals per clause -- despite the fact that classical 2-SAT is in P.

The related problem CPA (Coherence of Probability Assessment) -- checking whether a partial assignment of probabilities to events is coherent -- is a special case of PSAT. For the general case it inherits NP-completeness from PSAT, though some restricted cases are solvable in linear time.

### Caveats

1. **NP-complete, not just NP-hard.** The problem is in NP (a witness is the probability distribution itself, which can be verified in polynomial time). So the precise claim is NP-completeness. Saying "NP-hard" is not wrong (NP-complete implies NP-hard) but less precise.

2. **The reduction from SAT is the trivial direction.** SAT reduces to PSAT by setting all probabilities to 1. The non-trivial direction is showing PSAT is in NP, which uses the fact that the linear programming formulation of PSAT has a polynomial-size witness (vertex of the constraint polytope).

3. **Relationship to Dutch book immunity.** The coherence checked by PSAT is de Finetti coherence: the existence of a probability measure consistent with the agent's credences. This is exactly what's needed for Dutch book immunity. So the claim "checking Dutch book immunity is NP-hard" is correct.

4. **What about checking the probability *axioms* directly?** If an agent specifies credences for all $2^n$ truth assignments directly, checking that they sum to 1 and are non-negative is trivial (linear time). The NP-hardness arises when the agent specifies credences for *propositions* (Boolean formulas), and we must check whether there exists a consistent underlying distribution. This is the realistic case (no agent specifies exponentially many truth-assignment probabilities).

5. **The paper's PLAN says "via reduction from SAT."** This is correct for establishing NP-hardness (the easy direction). For the full NP-completeness result, credit Georgakopoulos et al. (1988).

### Citation

- Georgakopoulos, G., Kavvadias, D., & Papadimitriou, C. H. (1988). "Probabilistic Satisfiability." *Journal of Complexity*, 4(1), 1--11. DOI: [10.1016/0885-064X(88)90006-4](https://doi.org/10.1016/0885-064X(88)90006-4)
- Nilsson, N. J. (1986). "Probabilistic Logic." *Artificial Intelligence*, 28(1), 71--87. DOI: [10.1016/0004-3702(86)90031-7](https://doi.org/10.1016/0004-3702(86)90031-7) (Introduced the PSAT problem to the AI community.)
- Hansen, P. & Jaumard, B. (2000). "Probabilistic Satisfiability." In *Handbook of Defeasible Reasoning and Uncertainty Management Systems*, Vol. 5, Springer, 321--367. (Survey of PSAT complexity and algorithms.)
- Finger, M. & De Bona, G. (2011). "Probabilistic Satisfiability: Logic-Based Algorithms and Phase Transition." *Proceedings of the 22nd International Joint Conference on Artificial Intelligence (IJCAI)*, 528--533. <!-- Additional reference for algorithmic treatment -->

For the specific connection to de Finetti coherence:

- Coletti, G. & Scozzafava, R. (2002). *Probabilistic Logic in a Coherent Setting*. Springer. (Discusses CPA complexity.)
- Gilio, A. & Sanfilippo, G. (2013). "Probabilistic Logic under Coherence: Complexity and Algorithms." *Annals of Mathematics and Artificial Intelligence*, 71, 1--46. DOI: [10.1007/s10472-005-9005-y](https://doi.org/10.1007/s10472-005-9005-y) <!-- UNVERIFIABLE: exact DOI may differ; verify against publisher page -->

---

## Claim 4: Cooper (1990) -- Exact Bayesian Inference in Bayesian Networks Is NP-Hard

**Planned use:** Section 3 cites Cooper (1990) for the foundational result that exact Bayesian inference is NP-hard.

**Verdict: VERIFIED**

### Details

Cooper (1990) proved that probabilistic inference in Bayesian belief networks is NP-hard. The formal problem definitions are:

- **PIBNETD (decision version):** Given a Bayesian belief network $B$ and a variable $Y$ in $B$, is $P(Y = \text{true}) > 0$?
- **PIBNET (computation version):** Given a Bayesian belief network $B$ and a variable $Y$ in $B$, compute $P(Y = \text{true})$.

Cooper showed that PIBNETD is NP-hard by reduction from 3SAT. The reduction constructs a Bayesian network encoding a 3SAT instance such that $P(Y = \text{true}) > 0$ iff the 3SAT instance is satisfiable.

**Key features of the proof:**
- The reduction uses a relatively restricted network topology (not arbitrary DAGs), showing that the hardness is not an artifact of exotic network structures.
- The NP-hardness holds even for computing the *unconditional* probability $P(Y = \text{true})$, not just conditional probabilities $P(Y \mid E = e)$.
- The result was later strengthened by Roth (1996), who showed the problem is actually **#P-complete** (computing the exact probability is as hard as counting satisfying assignments, which is believed to be much harder than NP).

### Caveats

1. **NP-hard vs. #P-complete.** Cooper's original result establishes NP-hardness. Roth's 1996 result strengthens this to #P-completeness for the exact computation version. For the paper, we should cite both: Cooper for the original NP-hardness, Roth for the stronger result. The #P-completeness means exact Bayesian inference is at least as hard as *counting* solutions, not just *finding* one.

2. **The problem is computing P(Y = true), not P(Y = true | E = e).** Cooper's formal problem is about unconditional probabilities in a network. However, since conditional probability is at least as hard as unconditional (conditioning can only make the problem harder or the same), the result extends to the conditional case. Dagum & Luby (1993) explicitly address the conditional case.

3. **Restricted topologies can be tractable.** For tree-structured networks, exact inference is polynomial (via message passing / belief propagation). The NP-hardness applies to general network topologies. Networks with bounded treewidth admit polynomial-time exact inference. This is an important caveat: the intractability is for *general* networks, not all networks.

4. **The problem is about Bayesian networks (graphical models), not Bayesian epistemology directly.** The philosophical leap from "inference in Bayesian networks is hard" to "Bayesian epistemological reasoning is hard" requires an argument that epistemological reasoning involves structures at least as complex as general Bayesian networks. This argument is plausible for complex scientific hypothesis spaces but should be made explicit.

### Citation

- Cooper, G. F. (1990). "The Computational Complexity of Probabilistic Inference Using Bayesian Belief Networks." *Artificial Intelligence*, 42(2--3), 393--405. DOI: [10.1016/0004-3702(90)90060-D](https://doi.org/10.1016/0004-3702(90)90060-D)
- Roth, D. (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence*, 82(1--2), 273--302. DOI: [10.1016/0004-3702(94)00092-1](https://doi.org/10.1016/0004-3702(94)00092-1)

---

## Claim 5: Kwisthout et al. (2011) -- Approximation Doesn't Help

**Planned use:** Section 3 (and Section 4) cites Kwisthout et al. (2011) for the claim that approximation strategies do not rescue Bayesian inference from intractability.

**Verdict: VERIFIED -- but the 2011 paper is a short commentary; the detailed technical results are spread across multiple papers**

### Details

There are two related bodies of work to distinguish:

### (A) Kwisthout, Wareham & van Rooij (2011) -- the commentary

This is a short paper (6 pages, 779--784) in *Cognitive Science* responding to the claim that approximation algorithms can rescue Bayesian cognitive models from intractability charges. The key argument:

> Most -- if not all -- forms of approximating Bayesian inference are, for unconstrained input domains, as computationally intractable as computing Bayesian inference exactly.

The paper does not prove new results itself but *cites* existing results from the computational complexity literature (primarily Dagum & Luby 1993, Abdelbar & Hedetniemi 1998, Park 2002, Roth 1996) to support the claim. It serves as a philosophical bridge, arguing that cognitive scientists cannot simply invoke "approximation" to avoid intractability.

### (B) Dagum & Luby (1993) -- the foundational approximation hardness result

This is the primary technical source. Dagum & Luby proved:

- **Absolute approximation** of $P(X = x \mid E = e)$ to within $\pm \epsilon$ is NP-hard for general Bayesian networks.
- **Relative approximation** of $P(X = x \mid E = e)$ is NP-hard for general Bayesian networks.
- Unless NP $\subseteq$ RP, no randomized polynomial-time algorithm can approximate inference.

The hardness relies on the network containing extreme conditional probabilities (values close to 0 or 1), which are used to encode SAT instances. Under the **local variance bound (LVB)** condition (which bounds the ratio of max to min conditional probabilities), Dagum & Luby (1997) later showed that a randomized polynomial-time relative approximation *is* possible.

### (C) Kwisthout (2011) -- the technical paper on MAP approximation

Separately, Kwisthout published a more technical paper in the *International Journal of Approximate Reasoning* (vol. 52, no. 9, pp. 1452--1469):

"Most Probable Explanations in Bayesian Networks: Complexity and Tractability"

This paper defines **four types of MAP approximation**:

| Type | Definition | Intractable? |
|------|-----------|-------------|
| **Value-approximation** | Find an explanation whose probability is within a factor of the optimal | Yes (under ETH) |
| **Structure-approximation** | Find an explanation that agrees with the optimal on most variables | Yes (under ETH) |
| **Rank-approximation** | Find an explanation that is among the top-$k$ most probable | Yes (under ETH) |
| **Expectation-approximation** | Approximately compute the probability of the most probable explanation | Conditionally tractable (if the MAP probability is high) |

Results: Efficient value-, structure-, and rank-approximations of MAP instances with high treewidth violate the **Exponential Time Hypothesis (ETH)**. However, expectation-approximation can sometimes be efficient even on high-treewidth networks, provided the most probable explanation has sufficiently high probability.

### Caveats

1. **The 2011 Cognitive Science paper is a commentary, not a proof.** For technical rigor, cite the underlying results (Dagum & Luby 1993, Roth 1996) alongside Kwisthout et al. (2011). The commentary is valuable for the philosophical framing.

2. **The approximation hardness depends on the network having extreme conditional probabilities.** Dagum & Luby's NP-hardness result requires probabilities close to 0 or 1. Under the LVB condition (bounded probability ratios), polynomial-time approximation *is* possible. An objector could argue that real scientific hypotheses don't produce such extreme probabilities. We should acknowledge this caveat and argue that scientific hypothesis spaces routinely involve near-deterministic logical relationships.

3. **MAP vs. marginal inference.** Kwisthout's (2011) four-type taxonomy applies specifically to the MAP (Maximum A Posteriori) problem, not marginal inference. For marginal inference, Dagum & Luby (1993) is the relevant result. The paper should keep these distinct.

4. **The results assume unconstrained input domains (worst case).** For structured inputs (bounded treewidth, etc.), tractable algorithms exist. This is a standard caveat for all complexity-theoretic arguments.

5. **Roth (1996) strengthened the result further.** Relative approximation of marginal inference is **#P-complete** -- harder than NP-hard. This is worth citing alongside Dagum & Luby.

### Citation

- Kwisthout, J., Wareham, T., & van Rooij, I. (2011). "Bayesian Intractability Is Not an Ailment That Approximation Can Cure." *Cognitive Science*, 35(5), 779--784. DOI: [10.1111/j.1551-6709.2011.01182.x](https://doi.org/10.1111/j.1551-6709.2011.01182.x)
- Dagum, P. & Luby, M. (1993). "Approximating Probabilistic Inference in Bayesian Belief Networks Is NP-Hard." *Artificial Intelligence*, 60(1), 141--153. DOI: [10.1016/0004-3702(93)90036-B](https://doi.org/10.1016/0004-3702(93)90036-B)
- Dagum, P. & Luby, M. (1997). "An Optimal Approximation Algorithm for Bayesian Inference." *Artificial Intelligence*, 93(1--2), 1--27. DOI: [10.1016/S0004-3702(97)00013-1](https://doi.org/10.1016/S0004-3702(97)00013-1) (Positive result under LVB condition.)
- Roth, D. (1996). "On the Hardness of Approximate Reasoning." *Artificial Intelligence*, 82(1--2), 273--302. DOI: [10.1016/0004-3702(94)00092-1](https://doi.org/10.1016/0004-3702(94)00092-1)
- Kwisthout, J. (2011). "Most Probable Explanations in Bayesian Networks: Complexity and Tractability." *International Journal of Approximate Reasoning*, 52(9), 1452--1469. DOI: [10.1016/j.ijar.2011.08.003](https://doi.org/10.1016/j.ijar.2011.08.003) (Four types of MAP approximation.)
- Kwisthout, J. (2015). "Treewidth and the Computational Complexity of MAP Approximations in Bayesian Networks." *Journal of Artificial Intelligence Research*, 53, 699--720. (Extension with treewidth analysis.)

---

## Claim 6: Garrabrant et al. (2016) -- Logical Induction Is Computable but Not Efficient

**Planned use:** Section 7.5 evaluates logical induction as a Bayesian defense, arguing it is computable but not efficient -- the convergence rate is too slow for practical use.

**Verdict: VERIFIED -- computable but impractical; convergence bounds are poor or absent; authors acknowledge this explicitly**

### Details

Garrabrant et al. (2016) present a computable algorithm (a "logical inductor") that assigns probabilities to every sentence of a formal language (e.g., Peano arithmetic) and refines those probabilities over time. The key results:

**Main theorem (Theorem 5.4.1 in the full paper):** For any deductive process $D$, there exists a computable belief sequence satisfying the logical induction criterion relative to $D$.

**The logical induction criterion:** A belief sequence is a logical inductor if no polynomial-time computable trading strategy with finite risk tolerance earns unbounded profits against it. This is a weakened Dutch book criterion: instead of requiring immunity against *all* betting strategies, it requires immunity only against *efficiently computable* strategies.

**Properties of logical inductors:**
1. Convergence: Beliefs converge to limit values ($P_\infty(\varphi)$ exists for all $\varphi$)
2. Limit coherence: The limit beliefs satisfy the probability axioms
3. Provability induction: Assigns probability converging to 1 for provable sentences, 0 for refutable ones
4. Calibration: Beliefs are well-calibrated in the limit
5. Non-dogmatism: Assigns non-zero probability to consistent but unprovable sentences
6. Self-trust: Learns to trust its future beliefs more than its current beliefs

**Efficiency and convergence:**

The authors are explicit about the algorithm's impracticality:

> "The logical induction algorithm that we provide is theoretical rather than practical."
> -- Garrabrant et al. (2016), MIRI announcement

> "The algorithm does not use its resources efficiently; it is not a decision-making algorithm (i.e., it does not 'think about what to think about'); and the properties above hold either asymptotically (with poor convergence bounds) or in the limit."
> -- From the paper's discussion of limitations

The algorithm's time complexity is at minimum super-polynomial -- described in the literature as "at least thrice-exponential in the number of sentences." The construction involves enumerating all polynomial-time trading strategies (up to some bound) at each step and adjusting prices to ensure no strategy profits unboundedly. This enumeration is itself exponential.

**On convergence rates:** The paper provides no explicit convergence rate bounds. When the paper says beliefs converge "in a timely manner" (Definition 3.2.1), this means: for any $\epsilon > 0$, there exists $N$ such that for all $n > N$, $|P_n(\varphi) - P_\infty(\varphi)| < \epsilon$. But there is no requirement on how large $N$ must be as a function of $\epsilon$. The convergence is purely asymptotic with no constructive rate.

### Caveats

1. **The efficiency is in the *criterion*, not the *algorithm*.** The logical induction criterion requires immunity against polynomial-time traders. The logical inductor *itself* is not polynomial-time. This is a crucial distinction. The criterion is a rationality standard; the algorithm that achieves it is much more expensive than the traders it defeats.

2. **Solomonoff induction analogy.** The paper explicitly draws the analogy to Solomonoff induction: both are computable-in-principle but wildly impractical, and both serve as theoretical ideals rather than implementable algorithms. Just as Solomonoff induction inspired practical compression-based methods, logical induction might inspire practical heuristics. But as a *defense of Bayesianism's normative adequacy*, it inherits the same problem: the norm is unimplementable.

3. **The convergence properties hold "in the limit."** Many of the nice properties (coherence, calibration, self-trust) are limit properties. At any finite time, the logical inductor may be arbitrarily far from these ideals. This is important for our argument: an agent who is incoherent at every finite time, no matter how long it runs, does not satisfy Bayesian norms in any practical sense.

4. **Logical induction weakens the Dutch book criterion.** By restricting to polynomial-time traders, logical induction abandons the standard Dutch book argument (which considers *all* possible betting strategies). This means logical induction provides immunity only against *efficiently exploitable* incoherence, not incoherence per se. For our paper, this is a feature not a bug: it's evidence that achieving full Bayesian coherence requires abandoning either tractability or the standard normative framework.

5. **No explicit convergence rate in the paper.** The paper does not prove any convergence rate theorem. It is an open question whether tighter convergence bounds can be established for logical inductors.

### Citation

- Garrabrant, S., Benson-Tilsen, T., Critch, A., Soares, N., & Taylor, J. (2016). "Logical Induction." arXiv:1609.03543. URL: [https://arxiv.org/abs/1609.03543](https://arxiv.org/abs/1609.03543). Also published as ECCC TR16-154. (Full paper, 109 pages.)
- Garrabrant, S. et al. (2016). "Logical Induction (Abridged)." Machine Intelligence Research Institute. URL: [https://intelligence.org/files/LogicalInductionAbridged.pdf](https://intelligence.org/files/LogicalInductionAbridged.pdf) (Shorter version.)
- Machine Intelligence Research Institute (2016). "New Paper: Logical Induction." Blog post. URL: [https://intelligence.org/2016/09/12/new-paper-logical-induction/](https://intelligence.org/2016/09/12/new-paper-logical-induction/) (Contains the "theoretical rather than practical" quote.)

---

## Summary Table

| # | Claim | Verdict | Precise result | Key caveat |
|---|-------|---------|---------------|-----------|
| 1 | Boolean equivalence is co-NP-complete | **Verified** | co-NP-complete (via reduction to TAUTOLOGY) | Restricted fragments may be polynomial; worst-case result |
| 2 | Rice's theorem applies to catch-all | **Partially verified** | The connection is real but indirect; Solomonoff uncomputability is the more direct route | Rice's theorem proves undecidability of *components*; the catch-all aggregation requires a separate argument |
| 3 | Coherence checking is NP-hard | **Verified** | NP-complete (PSAT, Georgakopoulos et al. 1988); NP-hard is correct but less precise | NP-complete when credences assigned to propositions, not raw truth assignments |
| 4 | Cooper (1990): exact inference NP-hard | **Verified** | NP-hard (Cooper 1990); strengthened to #P-complete (Roth 1996). Problem: compute $P(Y = \text{true})$ in a Bayesian network | Tractable for bounded-treewidth networks; the reduction uses restricted topology |
| 5 | Kwisthout et al. (2011): approximation doesn't help | **Verified** | Technically a commentary citing Dagum & Luby 1993 and others; four MAP approximation types all intractable (under ETH) | The 2011 *Cognitive Science* paper is a commentary, not a proof; cite underlying results for rigor. LVB condition allows tractable approximation. |
| 6 | Garrabrant et al. (2016): computable but not efficient | **Verified** | Authors state "theoretical rather than practical"; super-polynomial runtime; convergence is asymptotic with no rate bounds | The paper weakens the Dutch book criterion to polynomial-time traders; this is a concession that full coherence is intractable |

---

## Recommendations for the Paper

1. **For Claim 1 (Boolean equivalence):** Use co-NP-complete precisely. Cite Cook (1971) for SAT being NP-complete and note the complementarity argument. Acknowledge worst-case nature.

2. **For Claim 2 (Rice's theorem + catch-all):** Frame as a two-step argument: (a) Rice's theorem shows individual components are undecidable, (b) the Solomonoff prior argument shows the aggregate is uncomputable. Do not claim Rice's theorem alone proves $P(E \mid H^c)$ is uncomputable; it's one piece of the puzzle. Consider whether citing the halting problem directly would be cleaner.

3. **For Claim 3 (coherence checking):** Say "NP-complete (Georgakopoulos, Kavvadias, and Papadimitriou 1988)" rather than just "NP-hard via reduction from SAT." The reduction from SAT is the easy direction; the NP-completeness is the precise result. Explain clearly that this applies when credences are assigned to propositions (formulas), not when the agent specifies a full distribution over truth assignments.

4. **For Claim 4 (Cooper 1990):** Cite both Cooper (1990) for NP-hardness and Roth (1996) for #P-completeness. Note that Cooper's formal problem is computing $P(Y = \text{true})$, not $P(Y = \text{true} \mid E = e)$, but that the conditional case is at least as hard. Acknowledge the bounded-treewidth escape route.

5. **For Claim 5 (Kwisthout et al. 2011):** Distinguish the 2011 *Cognitive Science* commentary from the technical results it cites. Cite Dagum & Luby (1993) for the foundational approximation hardness and Kwisthout (2011 IJAR) for the four-type MAP taxonomy. Acknowledge the LVB escape route (Dagum & Luby 1997).

6. **For Claim 6 (Garrabrant et al. 2016):** Use the authors' own words about the algorithm being "theoretical rather than practical." Emphasize: (a) super-polynomial runtime, (b) no convergence rate bounds, (c) properties hold only in the limit, (d) the criterion itself weakens Dutch book immunity to polynomial-time traders. Frame this not as a failure of logical induction but as evidence that Bayesian coherence cannot be tractably achieved even by the most sophisticated proposals.
