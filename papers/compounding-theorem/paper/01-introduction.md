## 1. Introduction and Motivation

Bayesian epistemology has three structural gaps. The catch-all likelihood $P(E \mid H_c)$ --- the probability of the evidence given that every named theory is wrong --- is unassignable in open-world reasoning (Kaye 2026a). Evidence individuation --- how raw observations are carved into discrete evidence items with determinate dependency structures --- is underdetermined by the framework's normative core (Kaye 2026b). Prior redistribution --- how probability mass is reallocated when new hypotheses enter the space --- is unconstrained, to the point where expanding the hypothesis space can reverse which named hypothesis wins (Kaye 2026c). Each of these gaps has been identified and quantified in isolation. This paper asks what happens when all three are present simultaneously, as they are in every open-world scientific inference.

The natural Bayesian response is that each gap, taken alone, is manageable. This paper argues that the response fails: the gaps compound multiplicatively, not additively, so even individually small gaps produce collectively large indeterminacy. The "each problem is small in practice" defense implicitly assumes that the problems are independent and that their effects add up linearly. Both assumptions are false.

### 1.1 Three Gaps, Individually Quantified

The three companion papers establish the following results.

**Catch-all indeterminacy.** In a representative scenario with three competing theories and a 25% catch-all prior, the posterior of the leading hypothesis ranges from 22% to 59% --- a 37-percentage-point spread --- as the catch-all likelihood $\lambda = P(E \mid H_c)$ varies over $[0, 1]$ (Kaye 2026a, Section 3.3). Under sequential updating, two agents who agree on everything except $\lambda$ diverge to a 75-percentage-point gap after eight evidence items (Kaye 2026a, Section 3.8). The catch-all likelihood sits in the denominator of every posterior calculation, on equal footing with the named hypotheses' evidence contributions, and unlike a prior, it enters every update rather than washing out.

**Evidence individuation uncertainty.** An agent who treats correlated observations as independent --- double-counting evidence driven by a common cause --- computes posteriors that can diverge from the correct values by more than 95 percentage points in low-base-rate scenarios, and by 33 to 45 percentage points in moderate cases (Kaye 2026b, Sections 1.2 and 3.2). The error passes every standard Bayesian self-consistency check: the posteriors sum to one, obey conditionalization, respect the probability axioms, and are immune to Dutch books. No internal diagnostic reveals the problem (Kaye 2026b, Section 3.4).

**Prior-redistribution freedom.** When a hypothesis space is expanded by adding or subdividing hypotheses, the posterior ranking among the original hypotheses is preserved if and only if their prior ratio is preserved (Kaye 2026c, Theorem 1). But any asymmetric redistribution can reverse the winner (Kaye 2026c, Theorem 2), and Bayesian epistemology provides no principled rule for how to redistribute. The identity of the winning hypothesis depends on a non-evidential modelling choice.

Each result is troubling on its own. But each has also been received, by sympathetic Bayesian readers, with a natural and not unreasonable response: "Yes, but how big is this problem *in practice*?"

### 1.2 The "Each Problem Is Small" Defense

The strongest version of this defense runs as follows. A sophisticated Bayesian --- one who has read and understood the three gap results --- might say:

> "I grant that the catch-all likelihood is arbitrary, but in practice the effect is bounded. In most scientific contexts, the catch-all prior $p_c$ is modest, and the indeterminacy $W(H_i) = p_i l_i \, p_c / [S(S + p_c)]$ is small when $p_c \ll S$. I grant that evidence individuation matters, but in practice, domain experts handle it: physicists know which measurements are independent, epidemiologists understand common-cause structures, and the moderate-case divergence is 15 to 45 percentage points only under conditions of genuine causal ignorance. I grant that redistribution is unconstrained *in general*, but in practice, proportional redistribution --- taking the same fraction from each prior to fund the new hypothesis --- is the obvious default, and Theorem 1 shows it cannot cause winner reversal. Each problem creates some indeterminacy, but the amounts are manageable. None of them individually renders Bayesian reasoning useless."

This defense is not a strawman. It reflects the considered positions of several important Bayesian thinkers, though they arrive at it from different directions. Earman (1992, Ch. 8, pp. 195--198) acknowledges the catch-all as a genuine problem but treats it as one of several difficulties that are part of the broader challenge of theory change --- his stance is that Bayesianism is the best available framework despite these acknowledged limitations. Jaynes (2003, p. xii) takes a different line: he treats apparent difficulties as arising from incomplete specification of the problem rather than from deficiencies in the formalism --- his "exploratory phase" concession is narrower, applying only to problems that have not yet been properly formalised. Howson and Urbach (2006, p. 91) maintain that Bayesian principles provide "a unified scientific method" while openly embracing the subjectivity of prior specification as a feature rather than a bug. These three positions differ in important ways --- Earman concedes more than Jaynes, and Howson and Urbach reframe what Jaynes would treat as a problem. But they converge on the claim that each identified gap, while real, is manageable in practice. It is this shared conclusion, not the divergent reasoning behind it, that the compounding result refutes.

The defense has genuine force. If each gap produces only modest indeterminacy --- say, 15% each --- and if the gaps are independent, then the total indeterminacy should be roughly 45%. That is not negligible, but a Bayesian might live with it: a posterior that could be anywhere in a 45-percentage-point band is imprecise but not vacuous. The defense concedes the existence of each gap while arguing that, in the aggregate, the gaps leave Bayesian reasoning functional.

### 1.3 Why the Defense Fails

The defense's plausibility rests on two implicit assumptions. First, that the three gaps are *independent* --- that the indeterminacy from one does not interact with the indeterminacy from another. Second, that the total indeterminacy is *additive* --- that if each gap contributes roughly $\Delta$ to the posterior indeterminacy, the total is approximately $3\Delta$.

Both assumptions are false.

**The gaps are not independent.** They share common structural inputs to Bayes' theorem and interact through those shared inputs. When the evidence is re-individuated (gap 2), the effective likelihoods change, which changes $S = \sum_j p_j l_j$, which changes the sensitivity of the posterior to the catch-all likelihood (gap 1). When the hypothesis space is expanded and priors redistributed (gap 3), the catch-all prior $p_c$ changes, which scales the impact of $\lambda$ through the term $p_c \lambda$ in the denominator. When redistribution changes the named priors, it changes the weights in $S$, which changes how evidence individuation errors propagate. The three gaps feed into each other because they all operate on the same posterior formula:

$$P(H_i \mid E_j; \lambda, \rho) = \frac{P(E_j \mid H_i) \, P_\rho(H_i)}{\sum_k P(E_j \mid H_k) P_\rho(H_k) + P(E_j \mid H_c) \, P_\rho(H_c)}$$

where $E_j$ is the evidence under individuation $j$, $\lambda$ parameterises the catch-all likelihood $P(E_j \mid H_c)$, and $\rho$ parameterises the redistribution rule that determines the prior vector $P_\rho$. The posterior is a function of three free parameters, and these parameters enter the formula in ways that create cross-terms.

**The total indeterminacy exceeds the additive prediction.** When each gap produces a range of possible posteriors, the compound range is wider than the sum of the individual ranges because the gaps interact through shared inputs. If the catch-all indeterminacy produces a posterior range of width $\Delta_c$, evidence individuation a range of width $\Delta_e$, and redistribution a range of width $\Delta_r$, the compound width satisfies:

$$\Delta_c + \Delta_e + \Delta_r < \Delta_{\text{total}} \leq (1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$$

The compound indeterminacy is strictly super-additive (exceeding the sum of individual gaps) and is well-approximated by the multiplicative expansion $(1 + \Delta_c)(1 + \Delta_e)(1 + \Delta_r) - 1$, which serves as a tight upper bound (the ratio of actual to multiplicative falls in $[0.93, 1.00]$ across all tested parameter configurations). The cross-terms $\Delta_c \Delta_e$, $\Delta_c \Delta_r$, $\Delta_e \Delta_r$, and $\Delta_c \Delta_e \Delta_r$ are all non-negative and contribute meaningfully to the total.

At 15% individual indeterminacy per gap --- the generous-to-the-Bayesian assumption --- the additive prediction is $3 \times 15\% = 45\%$. The multiplicative reality is $(1.15)^3 - 1 \approx 52\%$. The gap between additive and multiplicative predictions widens as individual indeterminacies increase: at 25% each, additive predicts 75% while multiplicative gives 95%. The cross-terms are not negligible; they are the difference between "imprecise but functional" and "so indeterminate as to be uninformative."

Moreover, the cross-terms arising from the actual interaction structure (catch-all sensitivity depending on individuation; redistribution modulating catch-all impact) can make the compounding strictly *worse* than what independent combination predicts. Sections 3 and 4 establish this formally and demonstrate it computationally.

### 1.4 The Structure of This Paper

The argument proceeds as follows. Section 2 reviews the three gap results with enough formal detail to set up the compounding analysis, without re-deriving them. Section 3 --- the core contribution --- analyses the interaction structure: the three pairwise interactions (catch-all $\times$ individuation, catch-all $\times$ redistribution, individuation $\times$ redistribution), the three-way cross-term, and the Compounding Theorem that gives tight bounds on total indeterminacy. Section 4 presents a computational demonstration in which each gap alone produces roughly 15% indeterminacy but the compound gap exceeds 60%, including sensitivity analysis across parameter ranges. Section 5 steelmans and rebuts the strongest Bayesian defenses against the compounding result. Section 6 discusses the implications.

The paper's conclusion is diagnostic, not constructive. We do not propose an alternative to Bayesian epistemology. We show that the standard defense of the framework --- "each structural problem is small enough to tolerate" --- fails on its own terms once the interaction between the problems is taken into account. The indeterminacy is worse than the sum of its parts.

#### Objection: The Paper Double-Counts --- the Three Gaps Are Really One Gap

A Bayesian might object that catch-all indeterminacy, evidence individuation, and redistribution freedom are not three independent problems but different manifestations of a single underlying problem: the incompleteness of model specification. If they are really one problem viewed from three angles, then "compounding" them is double- or triple-counting.

#### Response

The objection correctly identifies a common structural root: all three gaps arise because Bayesian conditionalization presupposes inputs that the framework cannot determine. But the gaps operate on different inputs to Bayes' theorem. The catch-all likelihood $\lambda$ is a parameter of the likelihood function. Evidence individuation determines the identity of $E$ --- the conditioned-on event. Redistribution determines the prior vector $P(H_i)$. These correspond to different terms in the posterior formula, and each can be varied while the other two are held fixed.

The Compounding Theorem's proof (Section 3.4) treats them as separate dimensions of a parameter space precisely because they are separately variable. The compound indeterminacy is not a result of counting the same source of error three times; it is a result of three distinct sources of error each contributing to the posterior and interacting through the shared formula. A Bayesian who resolves the catch-all problem (by somehow determining $\lambda$) still faces individuation uncertainty and redistribution freedom. A Bayesian who resolves the individuation problem (by somehow determining the correct dependency structure) still faces catch-all indeterminacy and redistribution freedom. The three problems are independently necessary inputs that the framework cannot supply, and their effects compound because they enter the same equation.

### References

- Earman, John (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. Cambridge, MA: MIT Press.
- Howson, Colin, and Peter Urbach (2006). *Scientific Reasoning: The Bayesian Approach* (3rd ed.). Chicago: Open Court.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
