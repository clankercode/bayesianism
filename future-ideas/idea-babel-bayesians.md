# Future Idea: Babel Bayesians — Why Heterogeneous Hypothesis Spaces Make Bayesian Agreement Impossible

## Status

- State: future idea only
- Paper: none yet

## Summary

When Bayesian agents have *different* hypothesis spaces --- the realistic case in science, where researchers work within distinct theoretical frameworks --- the single-agent failures documented in our existing papers (catch-all collapse, evidence individuation, winner reversal) are amplified into social-epistemic impossibilities. Agents with different catch-alls cannot meaningfully share posteriors. Agents who individuate evidence differently cannot agree on what they have observed. Agents with different hypothesis spaces see winner reversals relative to each other. These are not mere disagreements amenable to compromise; they are *structural incommensurabilities* that no aggregation rule can resolve. The paper formalises this claim with three amplification theorems, connects them to the existing impossibility literature (Russell et al. 2015; Dietrich 2019; Nielsen and Stewart 2021), and argues that heterogeneous hypothesis spaces constitute a Bayesian analogue of Kuhnian incommensurability --- except that incommensurability here is not a vague sociological observation but a precise mathematical impossibility.

---

## Detailed Description

### Motivation

Bayesian epistemology is often presented as the uniquely rational framework for scientific reasoning. But science is social: conclusions emerge not from isolated agents but from communities of researchers who must share evidence, compare conclusions, and aggregate beliefs. Aumann's (1976) agreement theorem is often taken to guarantee that rational Bayesians will converge --- but it requires common priors *and* a common probability space (i.e., a shared hypothesis space). The latter assumption is almost never satisfied in realistic scientific contexts. Particle physicists and string theorists, immunologists and evolutionary biologists studying the same disease, Bayesian and frequentist statisticians analysing the same data --- all operate with overlapping but non-identical hypothesis spaces.

Our existing papers have established three structural problems for individual Bayesian agents:

1. **Catch-All Collapse** (Paper 1): The catch-all hypothesis $H_c$ ("none of the above") has no principled likelihood $P(E \mid H_c)$, rendering posteriors indeterminate over a 37-percentage-point range.
2. **Evidence Individuation** (Paper 2): Bayes' theorem takes evidence $E$ as input but provides no procedure for determining how to individuate observations into evidence items; misindividuation produces arbitrarily distorted posteriors undetectable by self-consistency checks.
3. **Winner Reversal** (Paper 3): Adding hypotheses to the space can reverse which hypothesis wins, depending on an unconstrained prior-redistribution choice.

This paper shows that each of these problems is *amplified* when we move from a single agent to multiple agents with heterogeneous hypothesis spaces --- and that the amplification is not merely additive but creates *new* impossibilities that do not arise in the single-agent case.

### The Formal Setup

Consider two Bayesian agents, Alice ($A$) and Bob ($B$), with:

- **Alice's hypothesis space**: $\mathcal{H}_A = \{H_1, H_2, \ldots, H_m, H_c^A\}$
- **Bob's hypothesis space**: $\mathcal{H}_B = \{H_1, H_2, \ldots, H_n, H_c^B\}$

where $\{H_1, \ldots, H_k\}$ (with $k \leq \min(m, n)$) are *shared* hypotheses that both agents entertain, while each agent has *private* hypotheses the other does not consider. Crucially, $H_c^A \neq H_c^B$: each agent's catch-all covers different unconceived territory, because Alice's catch-all implicitly includes Bob's private hypotheses and vice versa.

Both agents observe the same physical phenomenon and update via Bayes' theorem --- but potentially on differently individuated evidence.

### Theorem 1: Catch-All Amplification

**Claim.** If agents $A$ and $B$ have different hypothesis spaces (and therefore different catch-all hypotheses), their posteriors for shared hypotheses can diverge *arbitrarily* even with identical priors over the shared sub-space and identical evidence.

**Sketch.** Alice's posterior for $H_1$ is:

$$P_A(H_1 \mid E) = \frac{P(E \mid H_1) \cdot P_A(H_1)}{P_A(E)}$$

where $P_A(E) = \sum_{i=1}^{m} P(E \mid H_i) \cdot P_A(H_i) + P(E \mid H_c^A) \cdot P_A(H_c^A)$.

Bob's posterior for $H_1$ is the analogous expression with his hypothesis space. Even if they assign the same priors to shared hypotheses and the same likelihoods for those hypotheses, $P_A(E) \neq P_B(E)$ whenever their catch-alls differ in prior probability or likelihood --- which they must, since the catch-alls range over different unconceived alternatives. By our Paper 1 result, the catch-all likelihoods are individually arbitrary; in the multi-agent case, they are *independently* arbitrary across agents, so the gap between $P_A(H_1 \mid E)$ and $P_B(H_1 \mid E)$ can be made as large as desired.

**Consequence for aggregation.** Any pooling rule (linear, geometric, or otherwise) must take $P_A(H_1 \mid E)$ and $P_B(H_1 \mid E)$ as inputs. But these quantities are each functions of an arbitrary parameter (the respective catch-all likelihood). The pooled posterior therefore inherits *two* degrees of arbitrary freedom rather than one. Geometric pooling --- the only pooling method compatible with Bayesian revision (Dietrich 2019) --- requires the agents' probability spaces to be defined over the same algebra of events. When hypothesis spaces differ, the algebra differs, and geometric pooling is literally undefined without an embedding into a common space. But the embedding is not unique, and different embeddings yield different aggregated beliefs.

### Theorem 2: Individuation Conflict (Evidence Sharing Backfire)

**Claim.** If agents individuate evidence differently, sharing evidence can make their posteriors *less* aligned than before.

**Sketch.** Alice individuates the evidence as $\{E_1, E_2\}$ (two independent pieces); Bob individuates the same phenomenon as $\{E^*\}$ (one composite piece). Alice updates sequentially: $P_A(\cdot) \to P_A(\cdot \mid E_1) \to P_A(\cdot \mid E_1, E_2)$. Bob updates in one step: $P_B(\cdot) \to P_B(\cdot \mid E^*)$. By our Paper 2 result, these can yield different posteriors even with identical priors and the same physical observation, because the factorisation $P(E_1, E_2 \mid H) = P(E_1 \mid H) \cdot P(E_2 \mid H)$ (independence conditional on $H$) may not equal $P(E^* \mid H)$.

Now suppose Alice and Bob share their posteriors (as in Aumann-style communication). Alice reports $P_A(H_1 \mid E_1, E_2)$; Bob reports $P_B(H_1 \mid E^*)$. Each tries to update on the other's report. But they cannot reconstruct the other's reasoning without knowing the other's individuation scheme. If Alice naively treats Bob's report as evidence, she may double-count (since she has already updated on the same physical observation, just individuated differently). If Bob tries to incorporate Alice's two-step update, he faces the same problem.

**Formal result.** We can construct cases where, before evidence sharing, Alice and Bob's posteriors are within $\epsilon$ of each other, but after a round of Aumann-style communication (each updating on the other's posterior), they are more than $\delta > \epsilon$ apart. The divergence arises because each agent interprets the other's posterior through the lens of their own individuation scheme, introducing systematic distortion.

### Theorem 3: Cross-Agent Winner Reversal

**Claim.** Agent $A$'s winning hypothesis can be Agent $B$'s loser, purely due to hypothesis-space differences, even when both agents have the same priors over shared hypotheses, the same evidence, and the same likelihoods for shared hypotheses.

**Sketch.** This follows almost directly from our Paper 3 result. Suppose both agents share hypotheses $\{H_1, H_2\}$ and agree on priors and likelihoods such that $H_1$ wins. Now Bob also entertains $H_3$, which Alice does not. Bob must redistribute some prior mass to $H_3$, and by Theorem 2 of Paper 3, if the redistribution is asymmetric (taking more from $H_1$ than from $H_2$), the winner reverses for Bob: $H_2$ wins. Since Bayesian epistemology provides no constraint on how Bob should redistribute his priors when adding $H_3$, the winner in Bob's space is underdetermined.

**Social amplification.** In the single-agent case (Paper 3), winner reversal is a problem about the agent's own modelling choices. In the multi-agent case, it becomes a *structural disagreement between agents*: Alice says $H_1$ wins, Bob says $H_2$ wins, and neither is making an error by Bayesian standards. No aggregation rule can resolve this because the disagreement is not about evidence or priors over a common space --- it is about which space to reason in.

### Connection to Aumann's Agreement Theorem

Aumann (1976) proved that Bayesian agents with common priors and common knowledge of each other's posteriors must agree. Geanakoplos and Polemarchakis (1982) showed that finite communication suffices to reach agreement. But both results assume a *common probability space* --- the same $\Omega$, the same $\sigma$-algebra, the same prior measure.

Our three theorems show what happens when this assumption is relaxed:

- **Theorem 1** shows that even "common priors" on the shared sub-space are insufficient, because different catch-alls make the effective priors different.
- **Theorem 2** shows that evidence sharing --- the mechanism by which Geanakoplos-Polemarchakis communication works --- is ill-defined when agents individuate evidence differently.
- **Theorem 3** shows that even full transparency about posteriors cannot resolve disagreement that arises from different hypothesis spaces, because the ranking itself is space-dependent.

Together, these results establish that Aumann-style agreement requires not just common priors but a common hypothesis space --- and that in the absence of the latter, the former is insufficient.

### Connection to Existing Impossibility Results

**Russell, Hawthorne, and Buchak (2015).** Their "Groupthink" result shows that no aggregation rule simultaneously satisfies Conditionalization, Anonymity, Neutrality, and Unanimity. Our results are complementary: even if one relaxes some of Russell et al.'s desiderata, the heterogeneous-hypothesis-space problem persists. Their result concerns aggregation within a common space; ours concerns the prior question of whether aggregation is even well-defined across different spaces.

**Dietrich (2019).** Dietrich's taxonomy of six types of "group Bayesianism" establishes that geometric averaging is required for Bayesian group revision. But geometric averaging requires a common algebra of events. When agents have different hypothesis spaces, the algebra differs, and Dietrich's framework breaks down. Our paper identifies the exact point of failure: the catch-all hypothesis, which differs across agents and has no principled likelihood for either.

**Nielsen and Stewart (2021).** Their Bayesian Consensus-or-Polarization Law shows that agents with different priors may persistently polarise even with shared evidence. Our results show a *stronger* form of polarisation: agents with different hypothesis spaces may diverge not because they weight the same evidence differently (the Nielsen-Stewart mechanism) but because they literally cannot agree on what they have observed or which hypotheses are in play.

**Dekel, Lipman, and Rustichini (1998).** Their impossibility result shows that standard state-space models cannot represent unawareness. Our results can be seen as a social consequence of this impossibility: if unawareness cannot be represented within the standard framework, then agents with *different levels of awareness* (different hypothesis spaces) cannot be combined within a single standard framework.

### Real-World Examples

1. **Particle physics vs. string theory.** Particle physicists and string theorists evaluating the same collider data work with fundamentally different hypothesis spaces. The particle physicist's catch-all ("some other quantum field theory we haven't thought of") is different from the string theorist's catch-all ("some other string vacuum we haven't explored"). When they try to compare posteriors for shared predictions, the comparison is contaminated by their different catch-alls.

2. **Competing medical frameworks.** An immunologist and an evolutionary biologist investigating the same autoimmune disease may individuate the evidence differently (the immunologist sees cellular-level observations; the evolutionary biologist sees population-level patterns) and entertain different hypothesis spaces (the immunologist considers molecular mechanisms; the biologist considers fitness landscapes). Evidence-sharing between them is complicated by the individuation mismatch.

3. **Historical scientific revolutions.** The transition from phlogiston theory to oxygen theory is a classic case where practitioners operated with different hypothesis spaces. A Bayesian reconstruction of this transition requires addressing what happened to the phlogiston theorist's catch-all when "dephlogisticated air" was reinterpreted as oxygen --- a hypothesis not in the phlogiston theorist's space.

4. **Climate science and policy.** Climate scientists working with different models (different hypothesis spaces about feedback mechanisms) produce different posteriors for climate sensitivity. Policy aggregation across these different posteriors is contaminated by the heterogeneous-hypothesis-space problem: each model's "everything else" covers different territory, and no pooling rule can paper over this structural difference.

---

## Methodology

### Formal Framework

1. **Define the multi-agent heterogeneous-hypothesis-space framework.** This requires specifying: (a) each agent's hypothesis space, (b) the shared sub-space, (c) each agent's catch-all, (d) each agent's evidence individuation scheme, (e) each agent's prior distribution. The key innovation is making the *differences* between agents' frameworks explicit rather than assuming a common space.

2. **Prove the three amplification theorems.** Each theorem extends one of our single-agent results to the multi-agent case. The proofs should be constructive where possible (exhibiting concrete cases of divergence/reversal) and should establish bounds on the magnitude of the effects (e.g., the divergence in Theorem 1 can be made arbitrarily large).

3. **Prove a meta-theorem (optional but desirable).** Something like: "No aggregation rule satisfying [minimal desiderata] can produce determinate group posteriors when agents have heterogeneous hypothesis spaces with different catch-alls." This would be the paper's headline result, analogous to Arrow's theorem.

### Computational Demonstrations

- **Demonstration 1 (Catch-All Amplification).** Two agents with overlapping hypothesis spaces and independently varied catch-all likelihoods. Heat map showing the divergence in their posteriors for shared hypotheses as a function of the two catch-all likelihoods. Show that the divergence region is large and includes realistic parameter values.

- **Demonstration 2 (Individuation Backfire).** Simulate Aumann-style communication between two agents who individuate evidence differently. Show that communication rounds can *increase* posterior divergence. Plot divergence as a function of communication rounds.

- **Demonstration 3 (Cross-Agent Winner Reversal).** Two agents with shared hypotheses $\{H_1, H_2\}$; one agent adds $H_3$. Ternary plot showing which regions of prior-redistribution space produce winner reversal. Quantify the fraction of "reasonable" redistributions that reverse the winner.

- **Demonstration 4 (Combined Effects).** A realistic scientific scenario (e.g., the ecology example from Paper 3) where all three effects operate simultaneously. Show that the combined indeterminacy is worse than any individual effect.

### Languages and Tools

- Python for computational demonstrations (matplotlib/seaborn for plots)
- Typst for the final paper
- Possibly Lean 4 for machine-checked versions of the core proofs, if the formalisation is tractable

---

## Success Criteria

1. **Three clean amplification theorems** with rigorous proofs, each showing how a single-agent problem becomes worse in the multi-agent case.
2. **At least one headline impossibility result** --- ideally a meta-theorem showing that no aggregation rule satisfying minimal desiderata can handle heterogeneous hypothesis spaces.
3. **Computational demonstrations** that make the impossibility tangible and provide publication-quality figures.
4. **Engagement with the best Bayesian responses.** The paper should anticipate and address at least the following defences:
   - "Just embed both spaces in a common superspace" (response: the embedding is not unique; different embeddings give different results)
   - "Use imprecise probabilities" (response: imprecise probabilities over different spaces compound rather than resolve the indeterminacy)
   - "Rational agents should converge on a common hypothesis space over time" (response: this is an empirical claim, not a consequence of Bayesian epistemology; and our Theorem 2 shows that the communication mechanism for convergence is itself broken)
   - "Aumann's theorem still applies within the shared sub-space" (response: Theorem 1 shows it does not, because different catch-alls contaminate posteriors even for shared hypotheses)
   - "Geometric pooling can handle heterogeneous spaces" (response: geometric pooling requires a common algebra; the catch-all problem makes this undefined)
5. **A compelling narrative** connecting to Kuhnian incommensurability: the paper should argue that what Kuhn observed sociologically, we can now prove formally --- scientists in different paradigms (= with different hypothesis spaces) face structural barriers to rational agreement that go beyond mere stubbornness or irrationality.

---

## Key Challenges / Open Questions

1. **Formalising "heterogeneous hypothesis spaces" rigorously.** The biggest technical challenge. We need a framework that is general enough to capture realistic cases but specific enough to yield clean theorems. One approach: treat each agent's hypothesis space as a partition of a common outcome space $\Omega$, with different agents using different partitions. Another: use category-theoretic machinery to formalise the relationships between different probability spaces. The right level of abstraction is not yet clear.

2. **The "common superspace" objection.** The most natural Bayesian response is: "Just take the union of both agents' hypothesis spaces, plus a common catch-all." We need to show convincingly that this move does not solve the problem --- either because (a) the common superspace still has a catch-all with the same indeterminacy, (b) the embedding of each agent's space into the superspace is not unique, or (c) the agents don't know each other's private hypotheses and therefore can't construct the superspace. All three responses seem viable; need to develop the strongest version.

3. **Relationship to type-space models in game theory.** Harsanyi's type spaces and the subsequent literature (Mertens-Zamir, Brandenburger-Dekel) formalise agents with different beliefs and different information. Our framework is similar but distinct: the issue is not different *information* but different *hypothesis spaces*. Need to position carefully relative to this literature and explain why existing type-space tools don't resolve our problem. Dekel, Lipman, and Rustichini (1998) showed that standard state-space models preclude unawareness; our problem is closely related.

4. **Strength of the impossibility.** Is the impossibility absolute (no aggregation rule works, period) or conditional (no rule satisfying certain natural desiderata works)? The latter is more defensible but less dramatic. Aiming for conditional impossibility with minimally controversial desiderata, analogous to Arrow's theorem.

5. **The "Babel" metaphor.** The title suggests that heterogeneous hypothesis spaces create a situation analogous to the Tower of Babel --- agents who cannot communicate meaningfully despite speaking (superficially) the same probabilistic language. Need to develop this metaphor carefully so it illuminates rather than obscures.

6. **Constructive implications.** Impossibility results are more compelling when they point toward what *can* be done. What does the paper recommend? Options: (a) adopt a non-Bayesian framework for inter-theoretic comparison (e.g., likelihoodism, which our Paper 3 already shows is more robust); (b) abandon the aspiration to formal aggregation and accept that scientific consensus is a social-practical achievement rather than a formal-rational one; (c) develop a Bayesian framework that explicitly represents hypothesis-space heterogeneity and its limitations.

7. **How many Bayesian defences to address?** Papers 1 and 2 each address 14 defences. This paper should address fewer (perhaps 5--8) since the focus is on the social amplification, not on rehashing single-agent defences. The defences to prioritise are those specific to the social/aggregation setting.

---

## Connections to Existing Work

### Our Papers
- **Paper 1 (Catch-All Collapse):** Theorem 1 of this paper directly extends Paper 1's indeterminacy result to the multi-agent case. Paper 1 shows one free parameter (the catch-all likelihood); this paper shows $N$ free parameters (one per agent), compounding the indeterminacy.
- **Paper 2 (Evidence Individuation):** Theorem 2 directly extends Paper 2's fragility result. Paper 2 shows that misindividuation produces undetectable errors for a single agent; this paper shows that different individuation schemes across agents make evidence sharing itself ill-defined.
- **Paper 3 (Winner Reversal):** Theorem 3 directly extends Paper 3's reversal result. Paper 3 shows within-agent reversal from adding hypotheses; this paper shows between-agent reversal from different hypothesis spaces.

### External Literature

| Source | Relationship |
|--------|-------------|
| Aumann (1976), "Agreeing to Disagree," *Annals of Statistics* 4(6), 1236--1239. [Project Euclid](https://projecteuclid.org/journals/annals-of-statistics/volume-4/issue-6/Agreeing-to-Disagree/10.1214/aos/1176343654.full) | Our paper shows his agreement theorem fails when agents have different hypothesis spaces, not just different information. |
| Geanakoplos & Polemarchakis (1982), "We Can't Disagree Forever," *Journal of Economic Theory* 28(1), 192--200. [ScienceDirect](https://www.sciencedirect.com/science/article/abs/pii/0022053182900990) | Their communication-to-agreement result assumes a common space; our Theorem 2 shows the communication mechanism breaks under evidence individuation differences. |
| Russell, Hawthorne, & Buchak (2015), "Groupthink," *Philosophical Studies* 172(5), 1287--1309. DOI: [10.1007/s11098-014-0350-8](https://doi.org/10.1007/s11098-014-0350-8) | Probabilistic Arrow's theorem for aggregation within a common space. Our results show a *prior* impossibility: aggregation is ill-defined across different spaces. |
| Dietrich (2019), "A Theory of Bayesian Groups," *Nous* 53(3), 708--736. [PhilPapers](https://philpapers.org/rec/DIEATO-4) | Establishes geometric pooling as the only Bayesian-compatible aggregation rule. We show geometric pooling requires a common algebra, which heterogeneous hypothesis spaces lack. |
| Dietrich & List (2017), "Probabilistic Opinion Pooling Generalized," *Social Choice and Welfare* 48(4). [Part 1](https://link.springer.com/article/10.1007/s00355-017-1034-z), [Part 2](https://link.springer.com/article/10.1007/s00355-017-1035-y) | General framework for pooling; assumes common space. |
| Nielsen & Stewart (2021), "Persistent Disagreement and Polarization in a Bayesian Setting," *British Journal for the Philosophy of Science* 72(1), 51--78. DOI: [10.1093/bjps/axy056](https://doi.org/10.1093/bjps/axy056) | Shows rational Bayesian polarisation from different priors. Our paper shows a *stronger* form: polarisation from different hypothesis spaces, not just different priors. |
| Jern, Chang, & Kemp (2014), "Belief Polarization Is Not Always Irrational," *Psychological Review* 121(2), 206--224. [CMU](https://www.cs.cmu.edu/~kkchang/paper/JernChangKemp.2014.PsychReview.Polarization.pdf) | Bayesian polarisation from different causal models of evidence generation; related to our individuation conflict. |
| Karni & Viero (2013), "Reverse Bayesianism: A Choice-Based Theory of Growing Awareness," *American Economic Review* 103(7), 2790--2810. [AEA](https://www.aeaweb.org/articles?id=10.1257%2Faer.103.7.2790) | Formalises awareness growth for a single agent; we extend the problem to multiple agents with different awareness histories. |
| Dekel, Lipman, & Rustichini (1998), "Standard State-Space Models Preclude Unawareness," *Econometrica* 66(1), 159--174. [Northwestern](https://faculty.wcas.northwestern.edu/dekel/papers/Standard%20State-Space%20Models%20Preclude%20Unawareness.pdf) | Impossibility of representing unawareness in standard models; our results are a social consequence of this impossibility. |
| Roussos (2021), "Awareness Growth and Belief Revision." [Preprint](https://joeroussos.org/wp-content/uploads/2021/04/Roussos-Mar-21-AGaBR.pdf) | Develops the mapping problem when an agent's awareness grows; relevant to our "common superspace" challenge. |
| Rubinstein (1989), "The Electronic Mail Game," *American Economic Review* 79(3), 385--391. [Semantic Scholar](https://www.semanticscholar.org/paper/The-Electronic-Mail-Game:-Strategic-Behavior-Under-Rubinstein/59e2338ac61ce90fa6acae14390243a4edd1ec95) | "Almost common knowledge" behaves nothing like common knowledge; reinforces the fragility of Aumann-style assumptions. |
| Elga (2007), "Reflection and Disagreement," *Nous* 41(3), 478--502. [Princeton](https://www.princeton.edu/~adame/papers/refdis.pdf) | Peer disagreement is ill-defined within Bayesianism; our paper shows the problem is worse when agents have different hypothesis spaces. |
| Pivato & Tchouante (2024), "Bayesian Social Aggregation with Almost-Objective Uncertainty," *Theoretical Economics*. [Wiley](https://onlinelibrary.wiley.com/doi/full/10.3982/TE5164) | Shows that even weak Pareto axioms impose no constraints on collective beliefs when agents have heterogeneous beliefs; supports our impossibility direction. |
| Genest & Zidek (1986), "Combining Probability Distributions: A Critique and Annotated Bibliography," *Statistical Science* 1(1), 114--135. | Classic survey of pooling methods and their limitations. |
| Kuhn (1962/1970), *The Structure of Scientific Revolutions*, University of Chicago Press. | Our paper provides a formal Bayesian reconstruction of Kuhnian incommensurability: different paradigms = different hypothesis spaces = structural impossibility of agreement. |
| Bradley (2017), *Decision Theory with a Human Face*, Cambridge University Press. | Develops imprecise probabilism for bounded agents; relevant to the "imprecise probabilities" defence we need to address. |

### Our Other Future Ideas
- **"Bayesian Agent from Scratch"** (idea-bayesian-agent-from-scratch.md): That paper asks how a single agent builds a hypothesis space from nothing. This paper asks what happens when two agents have built *different* hypothesis spaces. The two papers are complementary: "Agent from Scratch" shows the construction problem; "Babel Bayesians" shows the coordination problem.

---

## Estimated Complexity

**Medium-High.** 

- **Formal framework (Hard).** Getting the multi-agent heterogeneous-hypothesis-space framework right is the main technical challenge. It must handle different hypothesis spaces, different catch-alls, different evidence individuation schemes, and their interactions. Estimated 2--3 focused sessions.
- **Theorem proofs (Medium).** The individual amplification theorems should follow relatively directly from our existing single-agent results once the framework is in place. The meta-theorem (if we attempt one) is harder. Estimated 2--3 sessions.
- **Computational demos (Medium).** Standard Python/matplotlib work, but need to choose examples that are both mathematically clean and scientifically compelling. Estimated 1--2 sessions.
- **Bayesian defences and literature engagement (Medium).** Fewer defences than Papers 1--2, but need to engage carefully with the aggregation/social epistemology literature. Estimated 1--2 sessions.
- **Writing and polish (Medium).** Estimated 2--3 sessions.

**Total estimate: 8--13 focused sessions.** This is our most ambitious paper to date because it unifies all three prior results into a single social-epistemological argument. The payoff, if successful, is proportional: it positions our project as offering not just scattered technical objections but a unified structural critique of Bayesian epistemology as a framework for scientific communities.
