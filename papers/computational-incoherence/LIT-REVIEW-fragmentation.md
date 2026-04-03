# Literature Review: The Fragmentation Defense Against Logical Omniscience

**Date:** 2026-04-03  
**Researcher:** Claude Opus 4.6  
**For:** Section 7.2 of "Computational Incoherence: Why No Tractable Agent Can Be Bayesian"  
**Status:** Complete research report

---

## 1. What Fragmentation Actually Claims

### 1.1 The Elga-Rayo Framework (2022)

Elga and Rayo ("Fragmentation and Logical Omniscience," *Nous* 56(3): 716--741, 2022) develop a "fragmented" Bayesian decision theory. The core claims are:

**The Problem They Address.** Standard Bayesian decision theory represents an agent's credences by a single probability function satisfying the Kolmogorov axioms. This entails that the agent assigns probability 1 to every logical truth, including solutions to arbitrarily difficult logic problems. Their motivating example: Watson faces a bomb threat requiring the answer to a difficult logic problem. Standard Bayesian theory says looking at a note with the answer is irrational, because Watson should already be certain of the answer. This is absurd.

**The Chaining Problem.** Simply dropping coherence requirements won't work. Any interesting notion of "obvious entailment" has the property that chaining together obvious entailments can produce a non-obvious one. If a single credence function must respect all obvious entailments, it must respect all entailments --- collapsing back into logical omniscience. This is the key technical observation motivating the move to fragmentation.

**The Access Table.** An agent's decision-theoretic state is represented not by a single credence function but by an *access table*: a function mapping each "choice condition" $c$ to a probability function $P_c$. Each $P_c$ is defined on sets of possible worlds and is *individually coherent* (satisfies the Kolmogorov axioms). Different choice conditions correspond to different contexts or situations in which the agent acts.

**Choice Conditions.** A choice condition specifies the context in which the agent is making a decision, including which sentences are *salient* (in the foreground of the agent's mind). Elga and Rayo's framework does not provide a principled, systematic account of what determines which choice conditions figure in an agent's access table. They acknowledge that "a satisfactory answer would in normal cases deliver a set of choice conditions that strikes a good balance between two competing requirements: (1) the choice conditions are fine-grained enough to capture as many of the subject's rational dispositions as possible [...]; and (2) the choice conditions are coarse-grained enough to ensure that the resulting access table delivers a reasonably systematic description" (p. 719, fn. 12).

**The Fragmented Choice Rule.** A subject in choice condition $c$ should act so as to maximize expected utility relative to $P_c$. This generalizes standard expected utility maximization: it coincides with the standard rule when the access table has only one row.

**Local Booleanism (Logical Competence).** The key formal device. An "obviousness function" $O$ assigns to each choice condition $c$ a proposition $O_c$ representing the logical information available as obvious in that condition. $O$ is *locally Boolean* if, for each choice condition $c$, $O_c$ entails that the Boolean connectives behave standardly with respect to sentences salient at $c$ (but not necessarily with respect to all sentences). They impose the constraint:

> **CONNECTIVES:** When an agent understands the Boolean connectives, her obviousness function should be locally Boolean.

Their central formal result (Proposition 2): an obviousness function $O$ is locally Boolean if and only if every access table consistent with $O$ is *locally sententially coherent*. Local sentential coherence means that at each choice condition $c$, the probability function $P_c$ satisfies the standard probability axioms (S0-S3) for sentences salient at $c$, but need not respect entailments involving sentences that are not salient.

This is contrasted with *global sentential coherence* (= logical omniscience), which requires satisfying S0-S3 for all sentences at every choice condition.

**Fragmented Inference.** Logical thought is modeled as a sequence of changes to the access table. When an agent encounters a new choice condition $c$, logical information $O_c$ becomes "broadly accessible": each probability function in the access table conditionalizes on $O_c$. Successive steps in a chain of thought render different sets of sentences salient, making batches of logical information available and gradually producing logical insights.

**Rational Thought as Utility Maximization.** The choice of *what to think about next* is itself treated as a decision, assessed by the Fragmented Choice Rule. Rational agents engage in trains of thought that increase the "unification" of their states of mind. The framework can model Watson choosing to analyze subsentences of Moriarty's complex sentence, each step conditionalizing on new logical information, until he discovers it is a contradiction.

**Summary of Claims:**
1. Rationality requires logical *competence* (local coherence: respecting obvious entailments when the relevant sentences are salient) but not logical *omniscience* (global coherence: respecting all entailments at all times).
2. Logical competence is a *global* feature of the access table --- different fragments contain different logical information, distributed across the table.
3. Logical thought is conditionalization on logical information, driven by utility-maximizing choices of what to attend to.
4. The framework preserves coherence within each fragment while allowing incoherence across fragments.

### 1.2 The Companion Paper: Fragmentation and Information Access (2021)

Elga and Rayo, "Fragmentation and Information Access," in Borgoni et al. (eds.), *The Fragmented Mind*, Oxford University Press, 2021, pp. 37--53. This paper develops the access table framework in more detail, discusses how propositional attitudes relate to access tables, and addresses whether fragmentation maps onto cognitive psychology (they remain "neutral on whether fragments correspond to mental modules in the sense of cognitive science").

### 1.3 The Intellectual Lineage

Fragmentation originates with Lewis (1982, "Logic for Equivocators") and Stalnaker (1984, *Inquiry*, Ch. 5). The idea: a person may be disposed in one context to behave as explained by one belief state, and in another context as explained by a different belief state. This is not vacillation but simultaneous possession of multiple stable belief states. Elga and Rayo apply this idea to *credences* rather than all-or-nothing beliefs, giving it formal precision through access tables.

---

## 2. Does Fragmentation Resolve the Computational Problem?

### 2.1 The Computational Problem Fragmentation Claims to Address

The logical omniscience problem has a computational dimension: determining all logical consequences of one's beliefs is computationally intractable (NP-hard for propositional logic, undecidable for first-order logic). No polynomial-time agent can maintain credences that respect all logical entailments. Fragmentation addresses this by dropping the requirement that *all* entailments be respected at any given time, requiring only that *obvious* entailments be respected when the relevant sentences are salient.

### 2.2 Three Reasons Fragmentation Does NOT Resolve the Computational Problem

**Reason 1: Local coherence is still computationally costly.** Each fragment must be individually coherent --- each $P_c$ must satisfy the Kolmogorov axioms over propositions. This is a full probability function on sets of possible worlds. Maintaining coherence for a probability function over even a moderate number of propositions is computationally expensive. The local sentential coherence requirement (S0-S3 for all salient sentences at each choice condition) requires, at minimum, that the agent correctly computes the logical relationships among all salient sentences. If $n$ sentences are salient at a choice condition, this involves checking Boolean relationships that can themselves be NP-hard (determining whether a conjunction of salient sentences is satisfiable, for instance, is SAT). Fragmentation reduces the *scope* of coherence but does not reduce it to a tractable level except for very small fragments.

**Reason 2: The fragmentation structure is itself computationally underdetermined.** The framework requires specifying:
- What choice conditions figure in the agent's access table
- Which sentences are salient at each choice condition  
- What the obviousness function $O$ is (what logical information is "obvious" at each condition)
- How fine-grained the fragmentation is

None of these are generated by the framework itself. Elga and Rayo acknowledge this explicitly: they provide no "satisfactory answer" to what settles which choice conditions figure in an agent's access table (p. 719, fn. 12). They further concede that "we expect the details to be too messy and idiosyncratic to admit of a concise mathematical characterization" and that "no single characterization of obviousness will serve all theoretical purposes: different standards of rationality will be appropriate in different discussions" (p. 727, fn. 22).

This is a critical concession. The fragmentation structure --- the choice conditions, the salience profiles, the obviousness function --- plays the same structural role as the parameters our earlier papers identify as underdetermined: the catch-all hypothesis space, the evidence individuation scheme, and the prior probability distribution. The framework cannot generate these parameters internally; they must be supplied exogenously. Different specifications yield different assessments of rationality, with no framework-internal way to adjudicate between them.

**Reason 3: Determining the correct fragmentation is itself computationally intractable.** Even if we accept that agents are fragmented, the question remains: *which* fragmentation is correct for a given agent in a given situation? What should be salient? What logical information should count as "obvious"? Answering these questions requires understanding the agent's cognitive architecture, the logical relationships between sentences, and the causal structure of the decision problem --- all of which involve the kind of logical reasoning that fragmentation was supposed to make unnecessary. The meta-problem of determining the right fragmentation is at least as hard as the original problem of maintaining coherent credences.

### 2.3 Fragmentation Relocates Rather Than Resolves

The deepest issue is structural. Standard Bayesian epistemology faces the problem: coherent credences require logical omniscience, which is computationally intractable. Fragmentation's response: replace the single coherent credence function with a family of locally coherent functions indexed by choice conditions. But this trades one intractable problem for three:

1. **Local coherence** within each fragment (still requires coherent probability functions)
2. **Fragmentation structure** (which choice conditions, which salience profiles --- underdetermined)
3. **Obviousness threshold** (what counts as "obvious" logical information --- underdetermined and framework-external)

The computational intractability has been relocated from "maintaining global coherence" to "determining the correct fragmentation and maintaining local coherence." The framework is more realistic in *description* (it better matches how humans actually reason) but does not resolve the *normative* problem (what should a bounded agent believe?) because the normative content has been pushed into the underdetermined parameters.

---

## 3. Critiques of Fragmentation in the Literature

### 3.1 Bjerring and Tang (2023): The Local Omniscience Problem

Bjerring and Tang, "Fragmentation, metalinguistic ignorance, and logical omniscience," *Philosophical Studies*, 2023.

This is the most direct and technically precise critique of Elga-Rayo. Their central result, the "Local Omniscience" theorem (LoOm):

> When $\Gamma \vdash C$, if (1) an agent knows in fragment $F$ each sentence in the premise set $\Gamma$, and (2) the agent knows in fragment $F$ each inference rule in $R$, then the agent knows $C$ in $F$.

The argument: within a single fragment, beliefs are closed under deductive consequence (because fragments correspond to sets of possible worlds, which are deductively closed). So if an agent possesses all the premises and inference rules within a single fragment, she possesses all consequences --- including arbitrarily complex ones. A "restricted version of (Omni) still holds relative to each fragment, in which case the non-ideal mind still enjoys an unacceptably high degree of logical omniscience in Elga and Rayo's framework."

**The dilemma for Elga-Rayo:** To avoid LoOm, they must either:
1. **Accept extreme fragmentation** --- no fragment ever contains both premises and inference rules together. But this undermines minimal rationality: if agents can be arbitrarily fragmented, there is no guarantee they will believe any logical consequence of their beliefs, however obvious. Extreme fragmentation makes "anything goes, logically speaking."
2. **Deny agents schema knowledge of inference rules** --- agents may know specific instances of modus ponens but never the general schema. But this is ad hoc: first-year logic students manifestly have schema knowledge of basic inference rules. "Troublesome logical omniscience should not be within your reach just because you are a first year logic student."

Bjerring and Tang also argue that Elga-Rayo's appeal to salience/awareness does not help: if all the premises, inference rules, and relevant sentences are salient in a fragment, then the conclusion should be salient too, since all the informational ingredients for deriving it are "at the forefront of the agent's mind."

**Assessment:** This critique is technically sound and identifies a genuine internal tension in the Elga-Rayo framework. The framework must walk a razor's edge: enough coherence within fragments to ensure logical competence, but not so much that logical omniscience is restored within fragments. Bjerring and Tang show that this edge may not exist --- or at least that Elga and Rayo have not demonstrated that it does.

### 3.2 Hawke, Ozgun, and Berto (2020): The Fundamental Problem

Hawke, Ozgun, and Berto, "The Fundamental Problem of Logical Omniscience," *Journal of Philosophical Logic* 49: 727--766, 2020.

This paper proposes an alternative to fragmentation using "thick content" --- propositions with both an intension (truth conditions) and a topic (subject matter). Their approach identifies three explanatory factors for logical non-omniscience:

1. **Topic-sensitivity:** An agent can know $\phi$ without knowing $\psi$ even when $\phi$ entails $\psi$, if $\psi$ is about a topic that $\phi$ is not about. (Example: William III knew England could avoid war with France, but didn't know England could avoid *nuclear* war with France --- he lacked the concept "nuclear.")
2. **Fragmentation:** An agent may know $\phi$ and know $\phi \supset \psi$ but fail to "put two and two together" because the relevant knowledge is in different fragments.
3. **Defeasibility:** Coming to know a new fact can lead to *loss* of prior knowledge (not just addition).

Their key contribution for our purposes: they argue that fragmentation alone is insufficient to explain all logical non-omniscience. Topic-sensitivity captures cases where the agent lacks the concepts needed to even formulate the conclusion --- a structural limitation that fragmentation does not address. They also show that the familiar explicit/implicit knowledge distinction (Fagin and Halpern 1988, van Ditmarsch et al. 2007) "underestimates the intrinsic logic of actual knowledge" (by making actual knowledge trivially unstructured) and "overestimates the intrinsic logic of potential knowledge" (by making it logically omniscient, ignoring defeasibility).

**Relevance to our paper:** Hawke et al.'s framework shows that fragmentation is only one of several mechanisms needed to handle logical non-omniscience. Even if fragmentation works perfectly for its intended purpose, it cannot handle topic-sensitivity or defeasibility. This suggests that fragmentation is at best a partial solution --- and that the computational problem (which goes beyond topic-sensitivity and defeasibility) requires additional apparatus that fragmentation does not provide.

### 3.3 Bjerring and Skipper (2019): Dynamic Impossible Worlds

Bjerring and Skipper, "A Dynamic Solution to the Problem of Logical Omniscience," *Journal of Philosophical Logic* 48(3): 501--521, 2019.

This paper proposes an alternative to fragmentation: a dynamic impossible-worlds framework where agents can be logically non-omniscient (their belief states can include impossible worlds) but logically competent (they can perform inferences that move them toward consistency). The key innovation: the framework captures not only what agents believe but what they are *able to infer* from what they believe.

**Relevance:** Bjerring and Skipper provide an alternative to fragmentation that is explicitly dynamic and inference-based. They argue that existing impossible-worlds models "fail to describe agents who are both logically non-omniscient and logically competent" and that dynamizing the framework is needed. This is compatible with our computational critique: the question of *which* inferences an agent can perform is precisely the computational question that fragmentation does not answer.

### 3.4 Skipper and Bjerring (2020): Bayesianism for Non-Ideal Agents

Skipper and Bjerring, "Bayesianism for Non-ideal Agents," *Erkenntnis* 87(1): 93--115, 2020.

This paper addresses the logical omniscience problem specifically for Bayesian epistemology. They argue that we need tools to capture "what agents can and cannot infer given their limited cognitive resources." Notably, they observe that: "while we still lack a satisfying way to avoid logical omniscience within a Bayesian framework, some proposals merely replace logical omniscience with a different logical idealization, while others sacrifice all traits of logical competence on the altar of logical non-omniscience."

This is directly relevant: it articulates the general form of our critique --- that fragmentation replaces one idealization with another.

### 3.5 Soysal (2023): Metalinguistic and Computational Approach

Soysal, "A metalinguistic and computational approach to the problem of mathematical omniscience," *Philosophy and Phenomenological Research* 106(2): 455--474, 2023.

Soysal defends the metalinguistic strategy by combining it with a computational model of knowledge adapted from Halpern et al.'s algorithmic knowledge. The key move: mathematical knowledge and belief require *computational abilities to access metalinguistic information*, and thus are not closed under entailment. This is closer to our approach: the computational cost of accessing information is the key constraint, not the structure of the belief state.

### 3.6 Artemov and Kuznets (2009): Logical Omniscience Test

Artemov and Kuznets, "Logical Omniscience as a Computational Complexity Problem," *Proceedings of TARK*, 2009.

Their "Logical Omniscience Test" (LOT): an epistemic system is *not* logically omniscient if for any valid knowledge assertion, a proof can be found in polynomial time in the size of the assertion. Standard modal logics (S5, S4, KD45) *are* logically omniscient under LOT, while justification logic systems are not. This provides the computational framework our critique needs: logically omniscient systems are precisely those where the proof-finding task is computationally intractable.

---

## 4. Assessment of Our Planned Rebuttal

### 4.1 The Planned Rebuttal

Our planned rebuttal says: fragmentation introduces new underdetermined parameters (fragmentation structure, "obvious inference" threshold) that play the same role as the catch-all likelihood. The framework cannot generate these parameters internally.

### 4.2 Is This Rebuttal Correct?

**Yes, it is correct.** The evidence from the primary sources strongly supports this:

1. **Elga and Rayo explicitly acknowledge** that the choice conditions, salience profiles, and obviousness function are not generated by the framework. They concede these are "too messy and idiosyncratic to admit of a concise mathematical characterization" (p. 727, fn. 22).

2. **The fragmentation structure is genuinely underdetermined.** Different specifications of what is "salient" and what is "obvious" yield different assessments of rationality. There is no framework-internal procedure for selecting the correct specification. This parallels our catch-all critique: different specifications of the catch-all hypothesis yield different posteriors, with no Bayesian procedure for choosing between them.

3. **The framework preserves local coherence but at a computational cost.** Each fragment requires a full coherent probability function. Maintaining even local coherence is NP-hard for fragments involving sufficiently many salient propositions (since checking consistency of probability assignments over Boolean combinations of propositions reduces to SAT).

### 4.3 Is This Rebuttal Strong Enough?

**It is strong but should be supplemented with three additional points:**

**Additional Point 1: The Bjerring-Tang Local Omniscience Problem.** This is a devastating internal critique that we should incorporate. Within each fragment, logical omniscience is *restored* --- credence functions respect all entailments between salient sentences, including arbitrarily complex ones. So fragmentation does not eliminate logical omniscience; it merely distributes it across fragments. The computational cost of maintaining coherence within each fragment is the same as the cost of maintaining global coherence restricted to the salient sentences. If the set of salient sentences is sufficiently rich (e.g., includes premises, inference rules, and their instances), the agent is logically omniscient within that fragment. Elga and Rayo can only avoid this by making fragments extremely impoverished --- but then they lose logical competence.

**Additional Point 2: The Meta-Problem is at Least as Hard.** Determining the correct fragmentation for a given agent in a given situation requires understanding:
- Which sentences are relevant (itself a logical task)
- What logical information is "obvious" (depends on the agent's computational capacity)
- How fragments interact during reasoning (the conditionalization process in Fragmented Inference)

These meta-problems require exactly the kind of logical reasoning that fragmentation was supposed to make unnecessary. The framework pushes the computational problem from the object level (maintaining coherent credences) to the meta-level (determining the correct fragmentation), but does not reduce its complexity.

**Additional Point 3: The Adequacy Problem is Intractable.** Even if we accept a particular fragmentation, the question "is this fragmentation adequate?" --- does it capture enough logical relationships to count as logically competent? --- is itself computationally intractable. Checking whether an access table is locally sententially coherent requires verifying axioms S0-S3 for all salient sentences at each choice condition. More importantly, checking whether the fragmentation captures all "obvious" entailments requires knowing what the obvious entailments *are*, which depends on the logical relationships between sentences --- the very thing that is computationally hard to determine.

### 4.4 Potential Bayesian Counter-Responses and How to Handle Them

**Counter-response 1: "Fragmentation is not meant to solve the computational problem; it is meant to describe how bounded agents actually reason."**

This is a retreat from the normative ambitions of Bayesian epistemology. If fragmentation is merely descriptive, it cannot justify the normative claims that Bayesian epistemology makes (e.g., that Dutch-bookable agents are irrational). We should accept this concession and point out that it supports our thesis: Bayesian epistemology as a *normative* theory requires computational resources that fragmentation does not supply.

**Counter-response 2: "The parameters are underdetermined but not arbitrary --- they are constrained by the agent's cognitive architecture."**

This is true but insufficient. First, knowing an agent's cognitive architecture is itself a hard empirical problem, not something the Bayesian framework provides. Second, even with full knowledge of the architecture, the *normative* question remains: what *should* the agent believe? If the answer depends on the agent's cognitive architecture, then Bayesian norms are relativized to computational resources, which is our point.

**Counter-response 3: "Fragmentation preserves the spirit of Bayesianism while accommodating bounded rationality."**

We should ask: what is the "spirit" being preserved? If it is that credences should satisfy the probability axioms, fragmentation preserves this within fragments but not globally. If it is that agents should maximize expected utility, fragmentation preserves this relative to the active fragment's credence function. But the key Bayesian claim --- that there is a *unique* rational credence function determined by the agent's evidence --- is abandoned. Fragmentation replaces it with a family of credence functions, none of which has a privileged claim to represent what the agent "really" believes.

---

## 5. Additional Ammunition and Concerns

### 5.1 Ammunition to Use

1. **Elga and Rayo's own concession** that the obviousness function is "too messy and idiosyncratic to admit of a concise mathematical characterization" (p. 727, fn. 22). This is a direct admission that the framework introduces a parameter it cannot characterize, let alone determine.

2. **Elga and Rayo's Appendix A** shows that even the simpler alternative --- incoherent credence functions over fine-grained entities --- faces serious theoretical choices about which sentences represent options and evidence, with "no guarantee" that different representations give the same answers. This is a form of the evidence individuation problem applied to decision theory.

3. **Bjerring and Tang's LoOm result** shows that fragmentation cannot simultaneously achieve logical competence and avoid logical omniscience within fragments. This creates an internal tension: the framework's two desiderata are in conflict.

4. **The regress problem.** Elga and Rayo model the choice of what to think about as itself a utility-maximizing choice. But this creates a regress: to decide what to think about, one must already have a credence function (relative to one's current choice condition) that assigns probabilities to the outcomes of different trains of thought. Computing these probabilities requires the very logical reasoning that the agent is trying to perform. As Lipman (1991) asks: "How to decide how to decide how to..." Elga and Rayo acknowledge this regress (p. 731, fn. 26) but do not resolve it.

5. **The Dogramaci poker example** (cited by Elga and Rayo, p. 727, fn. 22): even local sentential coherence is "a fairly demanding requirement" --- in many evaluative contexts, it would be rationally permissible for an agent to have $P_c[A] = 4/52$, $P_c[H] = 13/52$, $P_c[A \& H] = 1/52$ even if $P_c[A \vee H]$ differs from $16/52$. Elga and Rayo concede this "displays a limitation of the above toy model." If even local coherence is too demanding for ordinary humans in ordinary contexts, the computational critique bites at every level.

### 5.2 Concerns to Address

1. **The "different project" objection.** A referee might argue that fragmentation and our computational critique are simply addressing different problems: fragmentation addresses how to *describe* logically limited agents, while we address the *computational cost* of Bayesian norms. We should acknowledge this partially but insist that fragmentation is presented as a *solution* to the logical omniscience problem for Bayesian epistemology --- not merely as a descriptive framework. If it does not resolve the normative problem, its proponents have not achieved their stated aim.

2. **The strength of our claim.** We claim fragmentation "introduces new underdetermined parameters that play the same structural role as the catch-all likelihood." This is a strong claim. We should be precise: the catch-all likelihood is a *single* underdetermined parameter that infects the posterior. The fragmentation structure is a *family* of underdetermined parameters (choice conditions, salience profiles, obviousness function) that collectively determine what rationality requires. The structural parallel is that both are exogenous to the Bayesian framework and both create indeterminacy in what the framework prescribes.

3. **Scope of fragmentation's failure.** Fragmentation may work fine for the limited cases Elga and Rayo discuss (Watson and the logic puzzle, the crossword puzzle). The framework breaks down when applied to the general case of scientific theory choice in logically complex domains --- precisely the domain where Bayesian epistemology claims the most. We should scope our critique accordingly.

---

## 6. Summary Assessment

### Does fragmentation resolve the computational problem?

**No.** Fragmentation is a sophisticated and important contribution to the descriptive problem of modeling logically limited agents. It correctly observes that human cognition is fragmented and that different information is accessible in different contexts. But it does not resolve the computational problem because:

1. **Local coherence is still computationally expensive** (NP-hard for fragments with sufficiently many salient propositions).
2. **The fragmentation structure is underdetermined** (the framework cannot generate its own parameters --- choice conditions, salience, obviousness --- internally).
3. **The meta-problem of determining the correct fragmentation is at least as hard as the original problem** of maintaining coherent credences.
4. **Within each fragment, logical omniscience is restored** (Bjerring and Tang's LoOm result), so the computational cost is merely *distributed* across fragments, not eliminated.

Fragmentation relocates the computational problem from "maintain a single globally coherent credence function" to "determine the correct fragmentation structure and maintain locally coherent credence functions within each fragment." The total computational burden is not reduced; it is restructured.

### How strong is our planned rebuttal?

**Strong, but should be supplemented.** The core claim --- that fragmentation introduces underdetermined parameters analogous to the catch-all --- is correct and well-supported by the primary sources. It should be strengthened with:
- Bjerring and Tang's LoOm result (showing fragmentation cannot escape local omniscience)
- The meta-problem argument (determining the correct fragmentation is itself intractable)
- The adequacy verification argument (checking whether a fragmentation is adequate is itself intractable)
- Elga and Rayo's own concessions about the limitations of their framework

### What role should fragmentation play in our paper?

Fragmentation should be treated as the **strongest Bayesian defense** --- it deserves a serious and respectful treatment (Section 7.2 in our plan). We should:
1. Present the framework accurately and at sufficient detail
2. Acknowledge its genuine contribution to descriptive epistemology
3. Show that it does not resolve the computational/normative problem, for the four reasons above
4. Connect it to the pattern identified in Section 7.6: each defense introduces new underdetermined parameters

---

## 7. Key Sources

| Source | Year | Venue | Role in our paper |
|--------|------|-------|-------------------|
| Elga & Rayo, "Fragmentation and Logical Omniscience" | 2022 | *Nous* 56(3): 716--741 | Primary target of Section 7.2 |
| Elga & Rayo, "Fragmentation and Information Access" | 2021 | *The Fragmented Mind*, OUP, pp. 37--53 | Companion paper, formal details |
| Bjerring & Tang, "Fragmentation, metalinguistic ignorance, and logical omniscience" | 2023 | *Philosophical Studies* | Key critique: LoOm result |
| Hawke, Ozgun & Berto, "The Fundamental Problem of Logical Omniscience" | 2020 | *J. Phil. Logic* 49: 727--766 | Alternative framework; thick content |
| Bjerring & Skipper, "A Dynamic Solution to the Problem of Logical Omniscience" | 2019 | *J. Phil. Logic* 48(3): 501--521 | Alternative: dynamic impossible worlds |
| Skipper & Bjerring, "Bayesianism for Non-ideal Agents" | 2020 | *Erkenntnis* 87(1): 93--115 | Direct critique of fragmentation for Bayesian context |
| Soysal, "A metalinguistic and computational approach..." | 2023 | *Phil. Phenom. Research* 106(2): 455--474 | Computational model of metalinguistic knowledge |
| Artemov & Kuznets, "Logical Omniscience as a Computational Complexity Problem" | 2009 | *TARK* | LOT criterion; computational framing |

**PDFs obtained:** Elga & Rayo 2022 (full text extracted), Bjerring & Tang 2023 (full text extracted), Hawke et al. 2020 (first 10 pages extracted).

**Web sources consulted:**
- [Elga & Rayo 2022 (Princeton preprint)](https://www.princeton.edu/~adame/papers/flo/2021-05-23-fragmentation-and-logical-omniscience.pdf)
- [PhilArchive: Elga & Rayo](https://philarchive.org/rec/ELGFAL)
- [PhilArchive: Bjerring & Tang](https://philarchive.org/archive/BJEFMI)
- [PhilArchive: Hawke et al.](https://philarchive.org/archive/HAWTFP-2)
- [Springer: Bjerring & Skipper 2019](https://link.springer.com/article/10.1007/s10992-018-9473-2)
- [Springer: Hawke et al. 2020](https://link.springer.com/article/10.1007/s10992-019-09536-6)
- [PhilArchive: Skipper & Bjerring 2020](https://philarchive.org/rec/SKIBFT)
- [Wiley: Soysal 2023](https://onlinelibrary.wiley.com/doi/full/10.1111/phpr.12864)

---

## 8. Gap Analysis: No Direct Computational Critique of Fragmentation Found

I searched extensively for a paper that makes specifically the *computational* point against fragmentation --- that fragmentation does not reduce computational complexity but merely redistributes it. **No such paper was found.** The existing critiques focus on:

- Internal logical problems (Bjerring & Tang's LoOm)
- Insufficiency of fragmentation alone (Hawke et al.'s thick content argument)
- Inadequacy for specific applications (Fleisher on old evidence)
- The need for dynamic frameworks (Bjerring & Skipper)

The computational argument against fragmentation --- that the underdetermined parameters are themselves computationally intractable to specify, and that local coherence does not reduce to polynomial-time computability --- appears to be **novel to our paper**. This is a genuine contribution.

The closest existing work is Artemov and Kuznets (2009), which frames logical omniscience as a computational complexity problem, and Soysal (2023), which combines metalinguistic and computational approaches. But neither applies their computational frameworks specifically to critique fragmentation.
