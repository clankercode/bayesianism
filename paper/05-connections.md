## 5. Connections: One Problem, Three Faces

The catch-all problem, the problem of the priors, and the language-dependence of hypothesis-space reformulation are standardly treated as three separate difficulties for Bayesian epistemology. This section argues that they are structurally entangled --- not identical in a strict mathematical sense, but sharing a common structural root: Bayesian inference requires quantitative assignments over an incompletely specified hypothesis space, and there is no principled way to make them. Recognizing this entanglement clarifies the depth of the difficulty -- it is not three problems that might admit three independent solutions, but one underlying impossibility that recurs wherever the Bayesian formalism meets the open world.

### 5.1 The Priors Problem Is the Catch-All Problem

The "problem of the priors" is among the oldest objections to Bayesianism: how should an agent choose their initial probability distribution? Subjectivists answer that any coherent prior is permissible; objectivists seek constraints from symmetry, entropy, or other formal principles. The debate has generated an enormous literature and remains unresolved. <!-- CITATION_NEEDED: general reference for the problem of the priors debate, e.g., Howson and Urbach 2006, Ch. 12 --> We argue that, in open-world settings, this debate reduces to the catch-all problem.

Consider an agent choosing a prior over the extended hypothesis space $\{H_1, \ldots, H_n, H_c\}$, where $H_c$ is the catch-all. She must distribute unit probability mass across these hypotheses. Whatever she assigns to the named hypotheses, the remainder goes to $H_c$: $P(H_c) = 1 - \sum_{i=1}^n P(H_i)$. The question "what prior should I assign to $H_1$?" is therefore inseparable from "how much prior mass should $H_c$ get?" -- and the latter is the catch-all problem applied to priors rather than likelihoods.

This is already well understood, if not always framed this way. But the deeper point is that the prior problem and the likelihood problem interact multiplicatively. Recall from Section 1 that the posterior for any named hypothesis $H_i$ is:

$$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$

where $p_i = P(H_i)$, $l_i = P(E \mid H_i)$, $S = \sum_j p_j l_j$ is the evidence from named hypotheses, $p_c = P(H_c)$, and $\lambda = P(E \mid H_c)$. The catch-all enters the denominator as the product $p_c \cdot \lambda$. Neither factor is determinable: $p_c$ reflects how much probability the agent thinks should go to theories she has not conceived, and $\lambda$ reflects what those unconceived theories predict about the evidence. Both are free parameters in any open-world application.

The arbitrariness in the prior ($p_c$) and the arbitrariness in the likelihood ($\lambda$) are not independent problems that merely compound -- they are the *same* structural indeterminacy, split across two parameters. Consider three factorizations of the same product:

<!-- Verified numerically: see verification/check_equivalences.py, verify_priors_equivalence() -->

**Note on the table below.** The three rows share the same product $p_c \cdot \lambda = 0.150$, yet they yield different posteriors. The reason is that the named priors must sum to $1 - p_c$: when $p_c$ changes, the named priors $P(H_1), P(H_2), \ldots$ are rescaled to preserve their relative proportions while summing to the new value of $1 - p_c$. Thus, holding the product $p_c \cdot \lambda$ constant while changing $p_c$ forces a redistribution of prior mass among the named hypotheses, which is why the posteriors differ across rows.

| $p_c$ | $\lambda$ | Product | $P(H_1 \mid E)$ | $P(H_c \mid E)$ |
|:---:|:---:|:---:|:---:|:---:|
| 0.15 | 1.00 | 0.150 | 0.596 | 0.244 |
| 0.30 | 0.50 | 0.150 | 0.566 | 0.282 |
| 0.50 | 0.30 | 0.150 | 0.509 | 0.355 |

The product is identical in all three cases, but the posteriors differ because changing $p_c$ also changes the named priors (they must sum to $1 - p_c$, so they are rescaled). The structural observation is that **both unknowns enter the same calculation**: you cannot resolve the prior problem without resolving the catch-all problem. Choosing a "reasonable" prior over the named hypotheses forces a commitment about $p_c$, which leaves $\lambda$ as the residual free parameter -- and vice versa.

The standard framing of the priors debate obscures this coupling. Discussions of "what prior to use" typically focus on the named hypotheses: should $H_1$ get more prior mass than $H_2$? Is the principle of indifference justified? These are real questions, but in open-world settings they are second-order. The first-order question is: how much mass goes to the catch-all, and what does the catch-all predict? "What prior should I use?" is really asking "How should I distribute probability over an incompletely specified space?" -- which is the catch-all problem, with the additional complication that $\lambda$ introduces a second free parameter that the priors debate does not even address.

### 5.2 Hypothesis-Space Reformulation Is the Catch-All Problem

A second classical difficulty for Bayesianism is language dependence: different ways of carving up the hypothesis space yield different posteriors. If I partition the space into $\{H_1, H_2, H_c\}$ and you partition it into $\{H_1, H_2, H_3, H_c'\}$ -- where $H_3$ is a hypothesis you have extracted from my catch-all, so $H_c' = H_c \setminus H_3$ -- we will generally reach different conclusions from the same evidence, even if we agree on everything else. This is the problem of hypothesis-space reformulation, and it is standardly presented as a problem about *partitioning*: the Bayesian formalism treats partitions as given, but different partitions produce different answers. <!-- CITATION_NEEDED: van Fraassen 1989 on partitioning and language dependence in Bayesian reasoning -->

We argue that the root cause is not partitioning per se but the catch-all. Different partitions create different catch-alls, and catch-all likelihoods are arbitrary. The reformulation problem *reduces to* the catch-all problem.

#### Formal Setup

Take the scenario from our verification computations. Before refinement, an agent has:

- Hypotheses: $\{H_1, H_2, H_c\}$
- Priors: $P(H_1) = 0.40$, $P(H_2) = 0.25$, $P(H_c) = 0.35$
- Likelihoods: $P(E \mid H_1) = 0.7$, $P(E \mid H_2) = 0.3$, $P(E \mid H_c) = \lambda$

She then "discovers" a new hypothesis $H_3$ -- that is, she conceives of a theory that was previously part of the undifferentiated catch-all. She refines her space to $\{H_1, H_2, H_3, H_c'\}$, allocating some of $H_c$'s prior to $H_3$: say $P(H_3) = 0.15$, $P(H_c') = 0.20$ (the remaining catch-all). Everything about $H_1$ and $H_2$ stays the same. The only thing that has changed is that a piece of the catch-all has been given a name, a prior, and -- crucially -- its own likelihood $P(E \mid H_3)$.

The question is: how does this refinement affect the posterior of $H_1$?

The answer depends entirely on the relationship between $P(E \mid H_3)$ and the catch-all likelihood $\lambda$. If $H_3$ has the same likelihood as the catch-all it was extracted from -- if $P(E \mid H_3) = \lambda$ -- then the refinement changes nothing. The posterior of $H_1$ is identical before and after.

<!-- Verified numerically: when P(E|H3) = P(E|Hc), the shift is exactly zero for all tested values of P(E|Hc). See verification/check_equivalences.py. -->

This is the key structural result. The refinement has no independent effect; its entire impact is mediated by the catch-all. When we split $H_c$ into $H_3$ and $H_c'$, we are not adding new information -- we are *redistributing catch-all probability*. The posterior changes only because we have given the extracted piece a likelihood different from what it "had" as an undifferentiated part of $H_c$. But what it "had" was never determined in the first place, because $\lambda$ was arbitrary. The refinement problem is the catch-all problem in a different costume.

#### Quantitative Impact

When $P(E \mid H_3)$ differs from $\lambda$, the posteriors shift -- and the shifts are not small. From our verification computations:

<!-- Verified: see verification/check_equivalences.py, verify_reformulation_equivalence() -->

| $P(E \mid H_3)$ | $\lambda$ | $P(H_1 \mid E)$ before | $P(H_1 \mid E)$ after | Shift |
|:---:|:---:|:---:|:---:|:---:|
| 0.1 | 0.5 | 0.528 | 0.596 | +6.7pp |
| 0.5 | 0.2 | 0.659 | 0.596 | -6.3pp |
| 0.9 | 0.2 | 0.659 | 0.528 | **-13.1pp** |
| 0.1 | 0.8 | 0.441 | 0.528 | +8.7pp |

The largest shift is 13.1 percentage points -- driven solely by extracting a hypothesis from the catch-all and assigning it a different likelihood. The direction and magnitude of the change are determined by $P(E \mid H_3)$, a parameter that was previously buried in the catch-all and had no definite value. Demo 4 (Section 6.4) illustrates this instability across a range of redistribution strategies using a slightly different scenario (varying how much prior mass $H_3$ inherits from the catch-all); there, the one-directional shift reaches up to 10 percentage points and the full swing spans up to 17 percentage points, depending on the redistribution strategy and $H_3$'s likelihood. The precise numbers vary across scenarios, but the qualitative conclusion is robust: hypothesis-space refinement produces substantial, arbitrary posterior shifts.

The implications are significant. "Discovering" a new hypothesis -- conceiving of a theory that was always logically possible -- should not, by itself, change your confidence in existing hypotheses. The new theory was always part of the possibility space, always contributing to $P(E)$. But in the Bayesian framework, extracting $H_3$ from $H_c$ forces you to assign $H_3$ a specific likelihood, and this retroactively changes what you should have believed about $H_1$ and $H_2$. The refinement does not add information; it exposes the indeterminacy that was always present in the catch-all.

#### Language Dependence as Catch-All Dependence

This analysis reframes the standard "language dependence" critique of Bayesianism. The usual presentation says: Bayesian posteriors depend on how you partition the hypothesis space, and there is no uniquely correct partition. This is true but under-diagnosed. The *mechanism* by which different partitions produce different posteriors is the catch-all: each partition creates a different residual hypothesis, each residual hypothesis requires a different (arbitrary) likelihood, and these different likelihoods yield different posteriors. Two agents who partition the same domain differently are not merely making different conventional choices -- they are creating different catch-alls, each of which introduces its own free parameter. Language dependence is catch-all dependence.

This unification has a constructive implication: solving the catch-all problem would *automatically* solve language dependence. If there were a principled way to assign $P(E \mid H_c)$, different partitions would yield the same posteriors. Conversely, the persistence of language dependence is evidence that the catch-all problem is unsolved, because language dependence is just what the catch-all problem looks like when you compare agents with different hypothesis spaces.

### 5.3 Self-Undermining Implications

The unity of these three problems -- catch-all, priors, reformulation -- suggests a deeper conclusion that we will state here and defer for full development to future work.

If $P(E \mid H_c)$ cannot be justified on principled grounds, and this parameter determines the posteriors (as Sections 2 and 3 demonstrated), then the posteriors themselves are unjustified *by Bayesian lights*. This is not an external critique imposed by some rival epistemology. It follows from Bayesianism's own requirement that rational degrees of belief be grounded in priors and likelihoods via conditionalization. The catch-all likelihood is a required input to conditionalization in open-world settings; it has no justified value; therefore the output of conditionalization -- the posterior -- has no justified value.

What should an honest Bayesian agent do? The options -- assigning an arbitrary value (Horn A), leaving posteriors as functions of $\lambda$ (Horn B), or conditioning on the model class (Horn C3) -- are the three horns of the trilemma from Section 2, now understood not as three different problems but as three responses to the *same* problem. None delivers what Bayesian epistemology advertises: definite, justified, evidence-responsive degrees of belief about which scientific theory is true.

A Bayesian agent who is honest about the catch-all problem should have *undefined* posteriors for most scientific hypotheses -- "undefined" not in the sense of psychologically unformed, but in the sense that the formalism itself does not yield a determinate answer. Bayesianism, taken seriously as an epistemology of science, recommends suspension of judgment in precisely the cases where it claims to provide guidance -- not explicitly, but structurally, through the indeterminacy of its outputs.

This is not a reductio of Bayesianism's mathematical machinery -- Bayes' theorem remains valid, and Bayesian statistics remains useful for model comparison within well-defined hypothesis spaces. What collapses is the claim that Bayesian inference constitutes a *general epistemology*: the catch-all problem shows that the critical assumptions are unjustifiable, and the unity of the three faces shows that no amount of work on priors or hypothesis-space selection can circumvent this, because they are the same problem.

Full development of the self-undermining argument -- including the question of whether Bayesianism can coherently assign probabilities to the claim that its own priors are inadequate -- is deferred to future work.

#### Objection: The Argument Proves Too Much

A Bayesian might reply that the catch-all problem afflicts *every* epistemological framework, not just Bayesianism. If unconceived alternatives make Bayesian posteriors indeterminate, don't they also make non-Bayesian theory evaluations indeterminate? Every framework must deal with the fact that the true theory might not be among those considered. If this is a problem for everyone, it is not specifically a problem for Bayesians, and the "three faces" argument is an indictment of epistemology in general, not of Bayesianism in particular.

#### Response

The objection correctly identifies that unconceived alternatives are a universal problem. But the three-faces argument targets something specific to Bayesianism: the formalism *requires* definite quantitative values where none can be supplied.

Consider the contrast. A critical rationalist evaluates theories by asking whether they survive severe tests, not by assigning probabilities. When confronted with unconceived alternatives, she can say: "My current best theory has survived all tests I can devise. It may be wrong, but I have no specific criticism of it, and I will hold it tentatively until I do." <!-- CITATION_NEEDED: Popper 1963, *Conjectures and Refutations*, on tentative theory acceptance --> This response does not require quantifying the probability of unconceived alternatives. Bayesianism, by contrast, cannot remain agnostic: the formalism requires $P(H_c)$ and $P(E \mid H_c)$ as inputs, and without them the posterior is undefined. The catch-all problem is everyone's problem in the loose sense that unconceived alternatives exist. It is specifically Bayesianism's problem in the precise sense that the formalism demands quantitative answers to questions that have no quantitative answers. The three-faces argument sharpens this by showing that priors, language dependence, and catch-all assignment are all manifestations of this same structural mismatch. (For a thorough treatment of the related question --- whether CR's inability to deliver quantitative decision guidance undermines this critique --- see Section 4.15.)

### 5.4 What This Section Establishes

We have argued for three claims and gestured toward a fourth:

1. **The priors problem reduces to the catch-all problem** in open-world settings. Choosing a prior over named hypotheses forces a commitment about $P(H_c)$, which couples with the arbitrary $P(E \mid H_c)$ to create the same indeterminacy. The two problems are not independent -- they share a common structure and interact multiplicatively.

2. **Hypothesis-space reformulation reduces to the catch-all problem.** Different partitions create different catch-alls; the posterior shift under refinement is exactly zero when the extracted hypothesis retains the catch-all's likelihood and nonzero only because that likelihood was never determined. Language dependence is catch-all dependence.

3. **The three problems share a common structural root.** We do not claim these three problems are the same problem in a strict mathematical sense, but rather that they share a common structural root --- the impossibility of well-defined catch-all parameters --- and that resolving the catch-all problem would resolve all three. Their apparent independence in the literature is an artifact of presentation, not of structure. No solution to any one of them can succeed without simultaneously solving the others, because they all reduce to the same underlying indeterminacy: quantitative assignments over an incompletely specified hypothesis space.

4. **This unity has self-undermining implications** for Bayesian epistemology: if the catch-all problem makes posteriors indeterminate, and the priors problem and reformulation problem are the catch-all problem, then the entire Bayesian apparatus for open-world reasoning is indeterminate -- not at the periphery, but at its foundation. Full development of this argument is deferred to future work.

### References

- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Popper, K. R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. Routledge. <!-- CITATION_NEEDED: verify edition and publisher -->
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.
- van Fraassen, B. C. (1989). *Laws and Symmetry*. Oxford University Press. <!-- CITATION_NEEDED: verify this is the right van Fraassen source for partitioning and language dependence -->
