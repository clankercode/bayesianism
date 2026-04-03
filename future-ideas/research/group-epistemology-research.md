# Group Epistemology and Social Bayesian Inconsistencies: Research Report

**Date**: 2026-04-03  
**Status**: Exploratory research  
**Related papers**: Catch-All Collapse, Evidence Individuation, Winner Reversal

---

## 1. Overview

This report surveys structural problems that arise when Bayesianism is extended from a single agent to groups of agents. The central finding is that multiple impossibility results, aggregation paradoxes, and fragility phenomena afflict social Bayesian epistemology in ways that complement and amplify the single-agent failures documented in our existing papers. Several of these problems interact with our existing results in ways that suggest a strong, novel paper.

---

## 2. Belief Aggregation Impossibilities

### 2.1 The Russell-Hawthorne-Buchak "Groupthink" Result (2015)

The most directly relevant impossibility result comes from Russell, Hawthorne, and Buchak (2015), who proved that no aggregation rule can simultaneously satisfy:

1. **Conditionalization**: Group credences undergo Bayesian updating when new evidence arrives.
2. **Anonymity**: The rule treats all agents symmetrically.
3. **Neutrality**: The rule treats all propositions symmetrically.
4. **Unanimity**: If all agents agree on a credence, so does the group.

This is a probabilistic analogue of Arrow's impossibility theorem: individually coherent Bayesian agents cannot form a coherent group using any rule satisfying these four natural desiderata. The proof turns on a symmetry argument. Relaxing Conditionalization gives linear pooling (simple averaging); relaxing Anonymity or Neutrality gives geometric pooling with fixed weights. But no rule gets everything.

**Source**: Russell, J. S., Hawthorne, J., & Buchak, L. (2015). "Groupthink." *Philosophical Studies*, 172(5), 1287--1309. [PhilPapers](https://philpapers.org/rec/RUSG)

### 2.2 Dietrich's Theory of Bayesian Groups

Dietrich (2010, 2017) extended this analysis by proposing a taxonomy of six types of "group Bayesianism" differing in what information triggers group updating (public representable, private representable, public non-representable, etc.). His theorems establish that:

- Standard (arithmetic) averaging is **never** permitted if the group is to undergo Bayesian revision.
- Different forms of **geometric averaging** are required for different types of group Bayesianism.
- When agents have **different domains of awareness** (different hypothesis spaces), group beliefs must take a multiplicative form under independence assumptions.

This last point connects directly to our Catch-All Collapse paper: if agents have different hypothesis spaces, the "catch-all" remainder differs for each agent, making multiplicative combination ill-defined.

**Source**: Dietrich, F. (2010). "Bayesian Group Belief." *Social Choice and Welfare*, 35(4), 595--626. [Springer](https://link.springer.com/article/10.1007/s00355-010-0453-x)  
**Source**: Dietrich, F. (2017). "A Theory of Bayesian Groups." [PhilArchive](https://philarchive.org/rec/DIEATO-4)

### 2.3 Linear vs. Geometric Pooling: The Incoherence Dilemma

The two most natural aggregation methods each fail in different ways:

- **Linear pooling** (weighted arithmetic average) satisfies unanimity and is intuitive, but is **not externally Bayesian**: the order of pooling vs. updating matters. A group that pools first and then updates reaches a different conclusion than one that updates first and then pools. This means linear pooling is incompatible with Bayesian conditionalization.
- **Geometric pooling** (weighted geometric average, equivalent to logarithmic pooling) is externally Bayesian and coherent, but violates **independence**: the group's credence in a proposition depends not just on individual credences for that proposition, but also on credences for other propositions.

Neither method satisfies all natural desiderata. This is not a mere technical nuisance---it means there is no principled way for Bayesian agents to combine their opinions.

**Source**: Genest, C., & Zidek, J. V. (1986). "Combining Probability Distributions: A Critique and Annotated Bibliography." *Statistical Science*, 1(1), 114--135.  
**Source**: Dietrich, F. & List, C. (2017). "Probabilistic Opinion Pooling Generalized." Parts 1 and 2. *Social Choice and Welfare*, 48(4). [Part 1](https://link.springer.com/article/10.1007/s00355-017-1034-z), [Part 2](https://link.springer.com/article/10.1007/s00355-017-1035-y)  
**Source**: Pettigrew, R. "Geometric Pooling: A User's Guide." [PhilArchive](https://philarchive.org/archive/PETGPA-2)

### 2.4 Arrow-Style Results in Judgment Aggregation

Dietrich and List proved Arrow-style impossibility theorems in the more general framework of judgment aggregation: any aggregation rule satisfying independence (event-wise aggregation) and unanimity preservation over a sufficiently rich agenda is dictatorial. This extends to probabilistic settings: the only pooling functions satisfying independence and unanimity on a sigma-algebra with more than four events are linear pools (Aczél and Wagner 1980; McConway 1981)---but linear pools are not externally Bayesian. So the "nice" characterization result doubles as an impossibility: the unique well-behaved rule under one set of axioms is incoherent under another.

**Source**: Dietrich, F. & List, C. (2007). "Arrow's Theorem in Judgment Aggregation." *Social Choice and Welfare*, 29(1), 19--33. [Springer](https://link.springer.com/article/10.1007/s00355-006-0196-x)

---

## 3. Peer Disagreement and the Failure of Convergence

### 3.1 Aumann's Agreement Theorem and Its Fragility

Aumann (1976) proved that if two agents share common priors and their posteriors are common knowledge, they must agree. This is often cited as showing that "rational Bayesians cannot agree to disagree." But the result depends critically on:

1. **Common priors**: If agents start with different priors (as is typical in practice), the theorem does not apply. But Bayesianism has no principled way to choose priors (cf. our Catch-All Collapse paper).
2. **Common knowledge**: Agents must have common knowledge of each other's posteriors, rationality, and the communication protocol. This is extremely demanding.
3. **Same hypothesis space**: Both agents must be reasoning over the same probability space.

When any of these assumptions fails, the agreement theorem collapses.

**Source**: Aumann, R. J. (1976). "Agreeing to Disagree." *The Annals of Statistics*, 4(6), 1236--1239. [Project Euclid](https://projecteuclid.org/journals/annals-of-statistics/volume-4/issue-6/Agreeing-to-Disagree/10.1214/aos/1176343654.full)

### 3.2 Persistent Disagreement and Bayesian Polarization

Nielsen and Stewart (2021) proved the **Bayesian Consensus-or-Polarization Law**: when two Bayesian agents observe the same infinite stream of evidence but have different priors (specifically, when the absolute continuity assumption of Blackwell-Dubins is relaxed), they may not only fail to converge but can **persistently polarize**---their beliefs move apart and stay apart, forever.

This generalizes Jern, Chang, and Kemp's (2014) result that Bayesian belief polarization from the same evidence is consistent with perfect Bayesian rationality, as long as agents have different background beliefs encoded in a Bayesian network. The key insight: two agents can see the same data and rationally update in opposite directions because they have different causal models of how the evidence was generated.

**Source**: Nielsen, M. & Stewart, R. T. (2021). "Persistent Disagreement and Polarization in a Bayesian Setting." *The British Journal for the Philosophy of Science*, 72(1), 51--78. [BJPS](https://www.journals.uchicago.edu/doi/10.1093/bjps/axy056)  
**Source**: Jern, A., Chang, K.-M. K., & Kemp, C. (2014). "Belief Polarization Is Not Always Irrational." *Psychological Review*, 121(2), 206--224. [CMU](https://www.cs.cmu.edu/~kkchang/paper/JernChangKemp.2014.PsychReview.Polarization.pdf)

### 3.3 The Conciliationism/Steadfastness Dilemma

Elga (2007) argued for the "equal weight view": when you learn a peer disagrees, you should give their opinion equal weight to your own. But this generates problems:

- **Order-dependence**: Conciliationism (split the difference) is incompatible with Bayesian conditionalization, because the order of evidence acquisition matters for the former but not the latter. Standard Bayesian updating is commutative; conciliatory updating is not.
- **Bootstrapping paradox**: If you can weight your own views more than a peer's, you can "bootstrap" yourself into believing you are epistemically superior merely by noting disagreements and assuming you were right each time. But the alternative---always deferring equally---is also problematic.
- **Regress**: Updating on disagreement generates new posteriors, which the other agent must then update on, generating new posteriors, ad infinitum.

Bayesianism has no internal mechanism to resolve this: the peer disagreement problem is genuinely **ill-defined** within the Bayesian framework.

**Source**: Elga, A. (2007). "Reflection and Disagreement." *Nous*, 41(3), 478--502. [Princeton](https://www.princeton.edu/~adame/papers/refdis.pdf)  
**Source**: Christensen, D. (2007). "Disagreement as Evidence: The Epistemology of Controversy." [MIT](http://wmit-pages-prod.s3.amazonaws.com/wp-content/uploads/sites/283/2022/06/16132916/christensen.pdf) <!-- UNVERIFIABLE: exact publication venue uncertain; widely cited preprint -->

---

## 4. The Fragility of Common Knowledge

### 4.1 Rubinstein's Electronic Mail Game

Rubinstein (1989) showed that "almost common knowledge" can behave nothing like common knowledge. In the electronic mail game, even after arbitrarily many rounds of confirmed message exchange, agents cannot coordinate in the way they could with true common knowledge. The unique equilibrium with almost-common-knowledge is the same as with **no communication at all**.

This matters for Bayesian social epistemology because Aumann-style results assume common knowledge of rationality, priors, and the protocol. Rubinstein shows these assumptions have **no graceful degradation**: removing the top level of the infinite hierarchy of mutual knowledge changes the equilibrium completely.

**Source**: Rubinstein, A. (1989). "The Electronic Mail Game: Strategic Behavior Under 'Almost Common Knowledge.'" *American Economic Review*, 79(3), 385--391. [Semantic Scholar](https://www.semanticscholar.org/paper/The-Electronic-Mail-Game:-Strategic-Behavior-Under-Rubinstein/59e2338ac61ce90fa6acae14390243a4edd1ec95)

### 4.2 The Double Fragility

Common knowledge displays a "double fragility": it can disappear both as group size increases and as the epistemic context changes. Since Bayesian multi-agent results (Aumann's theorem, merging of opinions, etc.) rely on common knowledge assumptions, this fragility infects all of social Bayesian epistemology.

**Source**: "The Fragility of Common Knowledge." *Erkenntnis*, 2017. [Springer](https://link.springer.com/article/10.1007/s10670-016-9828-4)

---

## 5. Awareness Growth and Expanding Hypothesis Spaces

### 5.1 The Problem of New Hypotheses in Social Settings

Karni and Viero (2013) and Roussos (2021) developed formal models of "awareness growth"---what happens when an agent encounters a hypothesis they previously could not even formulate. The key problem for social settings: when Alice's awareness grows (she considers a new hypothesis H*), she moves from one probability space to another. But Bob, who was already aware of H*, has been reasoning in a different space all along.

Bayesianism provides no canonical way to:
1. Map Alice's old credences into the new, expanded space.
2. Combine Alice's newly expanded credences with Bob's, since their histories of awareness growth differ.
3. Handle the catch-all: Alice's "everything else" before awareness growth included H* implicitly; after growth it does not. But what probability was she implicitly assigning to H*?

This connects directly to our **Catch-All Collapse** result: the catch-all's implicit content changes when the hypothesis space changes, and the likelihood assigned to the catch-all is indeterminate. In a multi-agent setting, different agents have different catch-alls (because they have different hypothesis spaces), making aggregation not merely difficult but **ill-defined**.

**Source**: Karni, E. & Viero, M.-L. (2013). "'Reverse Bayesianism': A Choice-Based Theory of Growing Awareness." *American Economic Review*, 103(7), 2790--2810. [AEA](https://www.aeaweb.org/articles?id=10.1257%2Faer.103.7.2790)  
**Source**: Roussos, J. (2021). "Awareness Growth and Belief Revision." [Preprint](https://joeroussos.org/wp-content/uploads/2021/04/Roussos-Mar-21-AGaBR.pdf)

---

## 6. Connections to Our Existing Results

### 6.1 Catch-All Collapse + Different Hypothesis Spaces

Our catch-all collapse result shows that even a single agent faces posterior indeterminacy because the catch-all hypothesis has no principled likelihood. In a multi-agent setting, different agents with different hypothesis spaces have **different catch-alls**. When they try to aggregate their beliefs:

- Their probability spaces are literally different mathematical objects.
- The geometric pooling required by Dietrich's results cannot be applied without first embedding both spaces into a common space---but the embedding is not unique, and different embeddings yield different aggregated beliefs.
- The catch-all problem is **compounded**: even if each agent could somehow resolve their own catch-all indeterminacy, the resolutions would be incompatible across agents.

### 6.2 Evidence Individuation + Social Evidence Sharing

Our evidence individuation paper shows that Bayesianism cannot internally determine what counts as "one piece of evidence." In a social setting, this problem amplifies:

- Alice individuates evidence as {E1, E2}; Bob individuates the same phenomenon as {E*}. When they share evidence, they cannot even agree on what was shared.
- If Alice updates on E1 then E2, and Bob updates on E*, they reach different posteriors even with the same priors---and neither can reconstruct the other's reasoning.
- The order-dependence of conciliatory peer disagreement resolution (Section 3.3) interacts with evidence individuation: the "same evidence, different order" problem becomes "different evidence, different order" with no principled way to adjudicate.

### 6.3 Winner Reversal + Belief Aggregation

Our winner reversal result shows that adding hypotheses to one agent's space can reverse which hypothesis wins. When two agents have different hypothesis spaces and try to aggregate:

- Agent A's winner (H1 over H2) may be Agent B's loser (H2 over H1) purely because B considers additional hypotheses that A does not.
- No aggregation rule can paper over this: the disagreement is structural, arising from different hypothesis spaces, not different evidence or different priors.
- This is a social amplification of the winner-reversal problem: it occurs not just when one agent adds hypotheses, but when different agents bring different hypothesis spaces to the table.

---

## 7. Assessment of Novelty

The individual results surveyed here (Russell et al. 2015, Dietrich 2017, Nielsen & Stewart 2021, etc.) are well-known in formal epistemology. What is **not** in the literature, as far as I can determine, is:

1. **A systematic connection between single-agent Bayesian failures and multi-agent impossibilities.** No one has shown how catch-all collapse, evidence individuation, and winner reversal are amplified and compounded in social settings.

2. **The heterogeneous-hypothesis-space aggregation problem.** Dietrich (2017) notes that agents may have "different domains of awareness" but does not develop the connection to the catch-all problem or to evidence individuation. The specific argument that different catch-alls make geometric pooling ill-defined appears to be novel.

3. **The interaction between evidence individuation and social evidence sharing.** The literature on testimony and social evidence (Bovens and Hartmann 2003, Goldman) assumes agents can identify what evidence was shared. Our evidence individuation result shows this assumption is unwarranted.

4. **The social amplification of winner reversal.** The observation that different hypothesis spaces across agents creates structural disagreement that no aggregation rule can resolve appears new.

---

## 8. Proposal: "Babel Bayesians" Paper

### Title (working): "Babel Bayesians: The Impossibility of Coherent Group Belief Under Hypothesis-Space Heterogeneity"

### Core Argument

When Bayesian agents have heterogeneous hypothesis spaces---as they inevitably do in realistic scientific contexts---they cannot form coherent group beliefs by any aggregation rule. This is not because they have different priors (the usual diagnosis) but because they literally work in different probability spaces, making aggregation structurally impossible.

### Structure

1. **Setup**: Formal framework with two agents having overlapping but non-identical hypothesis spaces.
2. **Theorem 1 (Catch-All Amplification)**: When agents have different hypothesis spaces, the catch-all indeterminacy from our Paper 1 makes any pooling rule indeterminate---the aggregated belief depends on how each agent resolves their catch-all, which is arbitrary.
3. **Theorem 2 (Evidence Individuation Amplification)**: When agents individuate evidence differently, social evidence sharing is ill-defined. Formally: there exist cases where agents with the same priors, observing the same physical phenomenon but individuating evidence differently, reach posteriors that cannot be aggregated without first resolving the individuation disagreement---but the individuation disagreement is itself not resolvable within the Bayesian framework.
4. **Theorem 3 (Winner Reversal Amplification)**: When agents have different hypothesis spaces, aggregation can reverse the winner even when all agents agree on the ranking within their shared sub-space.
5. **Discussion**: Connects to Russell et al. impossibility, Dietrich's taxonomy, and the peer disagreement literature. Argues that the social setting does not merely inherit single-agent Bayesian problems but **amplifies** them, because the social setting requires coordination across different probability spaces.

### Why This Is Strong

- It unifies three existing papers into a single social-epistemological argument.
- The impossibility is structural, not merely about computational difficulty or practical limitations.
- It targets the strongest version of Bayesianism (subjective, with rational agents) and shows social failure even there.
- The paper would contain formal results (theorems with proofs), not just philosophical arguments.
- It engages with a well-developed literature (Russell et al., Dietrich, opinion pooling) while making a genuinely novel contribution.

### Estimated Difficulty

Medium-high. The formal framework needs careful construction to handle heterogeneous probability spaces. The proofs should be straightforward once the framework is right, since they extend our existing single-agent results. The main challenge is ensuring the framework is general enough to be convincing and specific enough to yield clean theorems.

---

## 9. Key Sources (Complete Bibliography)

- Aumann, R. J. (1976). "Agreeing to Disagree." *The Annals of Statistics*, 4(6), 1236--1239. [Project Euclid](https://projecteuclid.org/journals/annals-of-statistics/volume-4/issue-6/Agreeing-to-Disagree/10.1214/aos/1176343654.full)
- Christensen, D. (2007). "Disagreement as Evidence: The Epistemology of Controversy." [MIT preprint](http://wmit-pages-prod.s3.amazonaws.com/wp-content/uploads/sites/283/2022/06/16132916/christensen.pdf)
- Dietrich, F. (2010). "Bayesian Group Belief." *Social Choice and Welfare*, 35(4), 595--626. [Springer](https://link.springer.com/article/10.1007/s00355-010-0453-x)
- Dietrich, F. (2017). "A Theory of Bayesian Groups." [PhilArchive](https://philarchive.org/rec/DIEATO-4)
- Dietrich, F. & List, C. (2007). "Arrow's Theorem in Judgment Aggregation." *Social Choice and Welfare*, 29(1), 19--33. [Springer](https://link.springer.com/article/10.1007/s00355-006-0196-x)
- Dietrich, F. & List, C. (2017). "Probabilistic Opinion Pooling Generalized." Parts 1 and 2. *Social Choice and Welfare*, 48(4). [Part 1](https://link.springer.com/article/10.1007/s00355-017-1034-z), [Part 2](https://link.springer.com/article/10.1007/s00355-017-1035-y)
- Elga, A. (2007). "Reflection and Disagreement." *Nous*, 41(3), 478--502. [Princeton](https://www.princeton.edu/~adame/papers/refdis.pdf)
- Genest, C. & Zidek, J. V. (1986). "Combining Probability Distributions: A Critique and Annotated Bibliography." *Statistical Science*, 1(1), 114--135.
- Genest, C., Weerahandi, S., & Zidek, J. V. (1984). "Aggregating Opinions Through Logarithmic Pooling." *Theory and Decision*, 17(1), 61--70. [Springer](https://link.springer.com/article/10.1007/BF00140056)
- Jern, A., Chang, K.-M. K., & Kemp, C. (2014). "Belief Polarization Is Not Always Irrational." *Psychological Review*, 121(2), 206--224. [CMU](https://www.cs.cmu.edu/~kkchang/paper/JernChangKemp.2014.PsychReview.Polarization.pdf)
- Karni, E. & Viero, M.-L. (2013). "'Reverse Bayesianism': A Choice-Based Theory of Growing Awareness." *American Economic Review*, 103(7), 2790--2810. [AEA](https://www.aeaweb.org/articles?id=10.1257%2Faer.103.7.2790)
- Mata Diaz, A. & Pino Perez, R. (2016). "Impossibility in Belief Merging." [arXiv:1606.04589](https://arxiv.org/abs/1606.04589)
- Nielsen, M. & Stewart, R. T. (2021). "Persistent Disagreement and Polarization in a Bayesian Setting." *The British Journal for the Philosophy of Science*, 72(1), 51--78. [BJPS](https://www.journals.uchicago.edu/doi/10.1093/bjps/axy056)
- Pettigrew, R. "Geometric Pooling: A User's Guide." [PhilArchive](https://philarchive.org/archive/PETGPA-2)
- Roussos, J. (2021). "Awareness Growth and Belief Revision." [Preprint](https://joeroussos.org/wp-content/uploads/2021/04/Roussos-Mar-21-AGaBR.pdf)
- Rubinstein, A. (1989). "The Electronic Mail Game: Strategic Behavior Under 'Almost Common Knowledge.'" *American Economic Review*, 79(3), 385--391. [Semantic Scholar](https://www.semanticscholar.org/paper/The-Electronic-Mail-Game:-Strategic-Behavior-Under-Rubinstein/59e2338ac61ce90fa6acae14390243a4edd1ec95)
- Russell, J. S., Hawthorne, J., & Buchak, L. (2015). "Groupthink." *Philosophical Studies*, 172(5), 1287--1309. [PhilPapers](https://philpapers.org/rec/RUSG)
- "The Fragility of Common Knowledge." (2017). *Erkenntnis*. [Springer](https://link.springer.com/article/10.1007/s10670-016-9828-4)
