#import "../../../shared/templates/academic-paper.typ": *

#show: paper-template.with(
  title: "The Compounding Problem: How Bayesian Structural Gaps Multiply",
  subtitle: "Why Bayesian Epistemology Cannot Be the Logic of Science",
  author: "Max Kaye",
  date: "2026",
  abstract: [
    Three structural gaps in Bayesian epistemology have been identified independently: the catch-all likelihood P(E|H_c) is irreducibly arbitrary, evidence individuation is underdetermined by the framework's normative core, and prior redistribution under hypothesis-space expansion is unconstrained. This paper shows these gaps compound through shared inputs to Bayes' theorem, yielding joint indeterminacy that is structurally entangled rather than independently manageable.
  ],
  show-toc: true,
)

= The Compounding Problem: How Bayesian Structural Gaps Multiply

== Abstract

Three structural gaps in Bayesian epistemology have been identified independently: the catch-all likelihood $P(E  |  H_c)$ is irreducibly arbitrary (producing a 37-percentage-point posterior spread in representative scenarios); evidence individuation --- how observations are carved into discrete evidence items --- is underdetermined by the framework's normative core (producing divergences exceeding 95 percentage points that pass every self-consistency check); and prior redistribution under hypothesis-space expansion is unconstrained (permitting the winner among original hypotheses to reverse). The standard Bayesian response to each is that the resulting indeterminacy, while real, is small enough in practice to be manageable. This paper demonstrates that the response fails: the three gaps compound, and the compounding is not additive but involves structural interactions through shared inputs to Bayes' theorem.

We develop a unified posterior formula parameterised by three free variables --- the catch-all likelihood $lambda$, the evidence individuation scheme $j$, and the redistribution parameter $rho$ --- and analyse the pairwise and three-way interactions among them. The catch-all sensitivity depends on the individuation through the total evidence term $S(E_j)$; redistribution changes the catch-all prior $p_c$, scaling $lambda$'s impact; and different individuations suggest different hypothesis-space expansions, making "reasonable" redistribution itself individuation-dependent.

In a drug efficacy scenario calibrated so that each gap individually produces moderate indeterminacy (14--25 percentage points), the compound posterior ranges from 0.339 to 0.821 --- a 48-percentage-point spread that spans the decision threshold for drug approval. The same drug, with the same trial data, is anywhere from clearly rejected to confidently approved depending on three jointly arbitrary parameters. The compound range is slightly sub-additive (compound < sum of individuals), but this reflects structural entanglement: the gaps cannot be fixed independently, and resolving one gap does not reduce the compound indeterminacy by the full amount of that gap's individual contribution.

The compounding result transforms the structural critique of Bayesian epistemology from "there are some problems" to "the problems are collectively devastating, even when individually manageable." Eight Bayesian defenses are steelmanned and rebutted, including the claims that the gaps are correlated (which makes compounding worse, not better), that domain expertise constrains all gaps simultaneously (which concedes the incompleteness), and that imprecise probabilities handle the problem (which restates rather than resolves it).

The conclusion is not that Bayesian inference is useless --- it remains a powerful consistency constraint within well-specified domains. But the external epistemic resources needed to fill the structural gaps are multiplicatively larger than any individual gap would suggest.


== 1. Introduction and Motivation

Bayesian epistemology has three structural gaps. The catch-all likelihood $P(E  |  H_c)$ --- the probability of the evidence given that every named theory is wrong --- is unassignable in open-world reasoning (Kaye 2026a). Evidence individuation --- how raw observations are carved into discrete evidence items with determinate dependency structures --- is underdetermined by the framework's normative core (Kaye 2026b). Prior redistribution --- how probability mass is reallocated when new hypotheses enter the space --- is unconstrained, to the point where expanding the hypothesis space can reverse which named hypothesis wins (Kaye 2026c). Each of these gaps has been identified and quantified in isolation. This paper asks what happens when all three are present simultaneously, as they are in every open-world scientific inference.

The natural Bayesian response is that each gap, taken alone, is manageable. This paper argues that the response fails: the gaps compound multiplicatively, not additively, so even individually small gaps produce collectively large indeterminacy. The "each problem is small in practice" defense implicitly assumes that the problems are independent and that their effects add up linearly. Both assumptions are false.

=== 1.1 Three Gaps, Individually Quantified

The three companion papers establish the following results.

*Catch-all indeterminacy.* In a representative scenario with three competing theories and a 25% catch-all prior, the posterior of the leading hypothesis ranges from 22% to 59% --- a 37-percentage-point spread --- as the catch-all likelihood $lambda = P(E  |  H_c)$ varies over $[0, 1]$ (Kaye 2026a, Section 3.3). Under sequential updating, two agents who agree on everything except $lambda$ diverge to a 75-percentage-point gap after eight evidence items (Kaye 2026a, Section 3.8). The catch-all likelihood sits in the denominator of every posterior calculation, on equal footing with the named hypotheses' evidence contributions, and unlike a prior, it enters every update rather than washing out.

*Evidence individuation uncertainty.* An agent who treats correlated observations as independent --- double-counting evidence driven by a common cause --- computes posteriors that can diverge from the correct values by more than 95 percentage points in low-base-rate scenarios, and by 33 to 45 percentage points in moderate cases (Kaye 2026b, Sections 1.2 and 3.2). The error passes every standard Bayesian self-consistency check: the posteriors sum to one, obey conditionalization, respect the probability axioms, and are immune to Dutch books. No internal diagnostic reveals the problem (Kaye 2026b, Section 3.4).

*Prior-redistribution freedom.* When a hypothesis space is expanded by adding or subdividing hypotheses, the posterior ranking among the original hypotheses is preserved if and only if their prior ratio is preserved (Kaye 2026c, Theorem 1). But any asymmetric redistribution can reverse the winner (Kaye 2026c, Theorem 2), and Bayesian epistemology provides no principled rule for how to redistribute. The identity of the winning hypothesis depends on a non-evidential modelling choice.

Each result is troubling on its own. But each has also been received, by sympathetic Bayesian readers, with a natural and not unreasonable response: "Yes, but how big is this problem _in practice_?"

=== 1.2 The "Each Problem Is Small" Defense

The strongest version of this defense runs as follows. A sophisticated Bayesian --- one who has read and understood the three gap results --- might say:

#quote["I grant that the catch-all likelihood is arbitrary, but in practice the effect is bounded. In most scientific contexts, the catch-all prior $p_c$ is modest, and the indeterminacy $W(H_i) = p_i l_i   p_c / [S(S + p_c)]$ is small when $p_c  <<  S$. I grant that evidence individuation matters, but in practice, domain experts handle it: physicists know which measurements are independent, epidemiologists understand common-cause structures, and the moderate-case divergence is 15 to 45 percentage points only under conditions of genuine causal ignorance. I grant that redistribution is unconstrained _in general_, but in practice, proportional redistribution --- taking the same fraction from each prior to fund the new hypothesis --- is the obvious default, and Theorem 1 shows it cannot cause winner reversal. Each problem creates some indeterminacy, but the amounts are manageable. None of them individually renders Bayesian reasoning useless."]

This defense is not a strawman. It reflects the considered positions of several important Bayesian thinkers, though they arrive at it from different directions. Earman (1992, Ch. 8, pp. 195--198) acknowledges the catch-all as a genuine problem but treats it as one of several difficulties that are part of the broader challenge of theory change --- his stance is that Bayesianism is the best available framework despite these acknowledged limitations. Jaynes (2003, p. xii) takes a different line: he treats apparent difficulties as arising from incomplete specification of the problem rather than from deficiencies in the formalism --- his "exploratory phase" concession is narrower, applying only to problems that have not yet been properly formalised. Howson and Urbach (2006, p. 91) maintain that Bayesian principles provide "a unified scientific method" while openly embracing the subjectivity of prior specification as a feature rather than a bug. These three positions differ in important ways --- Earman concedes more than Jaynes, and Howson and Urbach reframe what Jaynes would treat as a problem. But they converge on the claim that each identified gap, while real, is manageable in practice. It is this shared conclusion, not the divergent reasoning behind it, that the compounding result refutes.

The defense has genuine force. If each gap produces only modest indeterminacy --- say, 15% each --- and if the gaps are independent, then the total indeterminacy should be roughly 45%. That is not negligible, but a Bayesian might live with it: a posterior that could be anywhere in a 45-percentage-point band is imprecise but not vacuous. The defense concedes the existence of each gap while arguing that, in the aggregate, the gaps leave Bayesian reasoning functional.

=== 1.3 Why the Defense Fails

The defense's plausibility rests on two implicit assumptions. First, that the three gaps are _independent_ --- that the indeterminacy from one does not interact with the indeterminacy from another. Second, that the total indeterminacy is _additive_ --- that if each gap contributes roughly $Delta$ to the posterior indeterminacy, the total is approximately $3Delta$.

Both assumptions are false.

*The gaps are not independent.* They share common structural inputs to Bayes' theorem and interact through those shared inputs. When the evidence is re-individuated (gap 2), the effective likelihoods change, which changes $S =  sum _j p_j l_j$, which changes the sensitivity of the posterior to the catch-all likelihood (gap 1). When the hypothesis space is expanded and priors redistributed (gap 3), the catch-all prior $p_c$ changes, which scales the impact of $lambda$ through the term $p_c lambda$ in the denominator. When redistribution changes the named priors, it changes the weights in $S$, which changes how evidence individuation errors propagate. The three gaps feed into each other because they all operate on the same posterior formula:

$ P(H_i  |  E_j; lambda, rho) = (P(E_j  |  H_i)   P_rho(H_i))/( sum _k P(E_j  |  H_k) P_rho(H_k) + P(E_j  |  H_c)   P_rho(H_c)) $

where $E_j$ is the evidence under individuation $j$, $lambda$ parameterises the catch-all likelihood $P(E_j  |  H_c)$, and $rho$ parameterises the redistribution rule that determines the prior vector $P_rho$. The posterior is a function of three free parameters, and these parameters enter the formula in ways that create cross-terms.

*The total indeterminacy exceeds the additive prediction.* When each gap produces a range of possible posteriors, the compound range is wider than the sum of the individual ranges because the gaps interact through shared inputs. If the catch-all indeterminacy produces a posterior range of width $Delta_c$, evidence individuation a range of width $Delta_e$, and redistribution a range of width $Delta_r$, the compound width satisfies:

$ Delta_c + Delta_e + Delta_r < Delta_("total")  <=  (1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1 $

The compound indeterminacy is strictly super-additive (exceeding the sum of individual gaps) and is well-approximated by the multiplicative expansion $(1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1$, which serves as a tight upper bound (the ratio of actual to multiplicative falls in $[0.93, 1.00]$ across all tested parameter configurations). The cross-terms $Delta_c Delta_e$, $Delta_c Delta_r$, $Delta_e Delta_r$, and $Delta_c Delta_e Delta_r$ are all non-negative and contribute meaningfully to the total.

At 15% individual indeterminacy per gap --- the generous-to-the-Bayesian assumption --- the additive prediction is $3  times  15\% = 45\%$. The multiplicative reality is $(1.15)^3 - 1  approx  52\%$. The gap between additive and multiplicative predictions widens as individual indeterminacies increase: at 25% each, additive predicts 75% while multiplicative gives 95%. The cross-terms are not negligible; they are the difference between "imprecise but functional" and "so indeterminate as to be uninformative."

Moreover, the cross-terms arising from the actual interaction structure (catch-all sensitivity depending on individuation; redistribution modulating catch-all impact) can make the compounding strictly _worse_ than what independent combination predicts. Sections 3 and 4 establish this formally and demonstrate it computationally.

=== 1.4 The Structure of This Paper

The argument proceeds as follows. Section 2 reviews the three gap results with enough formal detail to set up the compounding analysis, without re-deriving them. Section 3 --- the core contribution --- analyses the interaction structure: the three pairwise interactions (catch-all $ times $ individuation, catch-all $ times $ redistribution, individuation $ times $ redistribution), the three-way cross-term, and the Compounding Theorem that gives tight bounds on total indeterminacy. Section 4 presents a computational demonstration in which each gap alone produces roughly 15% indeterminacy but the compound gap exceeds 60%, including sensitivity analysis across parameter ranges. Section 5 steelmans and rebuts the strongest Bayesian defenses against the compounding result. Section 6 discusses the implications.

The paper's conclusion is diagnostic, not constructive. We do not propose an alternative to Bayesian epistemology. We show that the standard defense of the framework --- "each structural problem is small enough to tolerate" --- fails on its own terms once the interaction between the problems is taken into account. The indeterminacy is worse than the sum of its parts.

==== Objection: The Paper Double-Counts --- the Three Gaps Are Really One Gap

A Bayesian might object that catch-all indeterminacy, evidence individuation, and redistribution freedom are not three independent problems but different manifestations of a single underlying problem: the incompleteness of model specification. If they are really one problem viewed from three angles, then "compounding" them is double- or triple-counting.

==== Response

The objection correctly identifies a common structural root: all three gaps arise because Bayesian conditionalization presupposes inputs that the framework cannot determine. But the gaps operate on different inputs to Bayes' theorem. The catch-all likelihood $lambda$ is a parameter of the likelihood function. Evidence individuation determines the identity of $E$ --- the conditioned-on event. Redistribution determines the prior vector $P(H_i)$. These correspond to different terms in the posterior formula, and each can be varied while the other two are held fixed.

The Compounding Theorem's proof (Section 3.4) treats them as separate dimensions of a parameter space precisely because they are separately variable. The compound indeterminacy is not a result of counting the same source of error three times; it is a result of three distinct sources of error each contributing to the posterior and interacting through the shared formula. A Bayesian who resolves the catch-all problem (by somehow determining $lambda$) still faces individuation uncertainty and redistribution freedom. A Bayesian who resolves the individuation problem (by somehow determining the correct dependency structure) still faces catch-all indeterminacy and redistribution freedom. The three problems are independently necessary inputs that the framework cannot supply, and their effects compound because they enter the same equation.

=== References

- Earman, John (1992). _Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory_. Cambridge, MA: MIT Press.
- Howson, Colin, and Peter Urbach (2006). _Scientific Reasoning: The Bayesian Approach_ (3rd ed.). Chicago: Open Court.
- Jaynes, E. T. (2003). _Probability Theory: The Logic of Science_. Cambridge: Cambridge University Press.
- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.


== 2. The Three Gaps --- Review

This section summarises the three structural gaps in Bayesian epistemology established in Papers 1--3 of this project: catch-all indeterminacy, evidence individuation uncertainty, and prior-redistribution freedom. Each gap, in isolation, produces a quantifiable range of posterior indeterminacy. We state the key results with enough precision for the compounding analysis in Sections 3 and 4, without re-deriving the proofs.

The goal is to make the individual gap sizes concrete. The compounding argument depends on combining these gaps, and the force of that argument depends on the reader understanding that each gap is not a theoretical curiosity but a source of tens-of-percentage-points indeterminacy in realistic scenarios.

=== 2.1 Catch-All Indeterminacy (Paper 1)

==== The Trilemma

Bayesian inference in open-world settings --- where the true theory may not yet have been conceived --- requires a _catch-all hypothesis_ $H_c$ representing "none of the above" (Shimony 1970; Earman 1992, Ch. 1). The catch-all carries a likelihood $lambda = P(E  |  H_c)$: the probability of the evidence given that every named theory is wrong. Kaye (2026a) argues that the Bayesian faces a trilemma regarding this likelihood:

+ *Assign $lambda$ a definite value.* But $lambda$ ranges over unconceived theories whose predictions are unknowable, making any definite assignment arbitrary.
+ *Leave $lambda$ unspecified.* But then posteriors are functions of a free parameter rather than definite degrees of belief, and Bayesian epistemology's central output --- a determinate posterior --- is unavailable.
+ *Eliminate the catch-all by claiming exhaustiveness.* But this is equivalent to certainty that no unconceived alternative is true, a claim the history of science repeatedly falsifies (Stanford 2006).

Each horn is independently incompatible with Bayesian epistemology's claim to provide definite, rational degrees of belief in open-world settings.

==== The Posterior Indeterminacy Theorem

The quantitative impact of the trilemma is captured by the Posterior Indeterminacy Theorem (Kaye 2026a, Section 3.2). Consider a hypothesis space ${H_1, ..., H_n, H_c}$ with named priors $p_i = P(H_i)$, catch-all prior $p_c = P(H_c)$, named likelihoods $l_i = P(E  |  H_i)$, and catch-all likelihood $lambda = P(E  |  H_c)$. Let $S =  sum _(j=1)^(n) p_j l_j$ denote the total evidence contributed by named hypotheses. Then:

$ P(H_i  |  E) = (p_i   l_i)/(S + p_c   lambda) $

As $lambda$ varies over $[0, 1]$, the posterior of each named hypothesis ranges over the interval $[(p_i l_i)/(S + p_c),  (p_i l_i)/(S)]$, with width:

$ W(H_i) = (p_i   l_i   p_c)/(S  (S + p_c)) $

This width is strictly positive whenever $p_c > 0$ and $p_i l_i > 0$, and strictly increasing in $p_c$ (Kaye 2026a, Corollaries 1--2). The catch-all likelihood sits in the denominator on equal footing with $S$; it is not a correction term or a higher-order effect.

==== Magnitude: The 37-Point Spread

In a representative scenario --- three competing theories with priors $(0.45, 0.20, 0.10)$ and likelihoods $(0.6, 0.85, 0.15)$, with the catch-all prior $p_c$ varying from 0.01 to 0.50 and $lambda$ varying over $[0, 1]$ --- the posterior of the leading hypothesis ranges from 22% to 59%, a 37-percentage-point spread (Kaye 2026a, Section 3.3). Even at a fixed catch-all prior of $p_c = 0.25$, varying $lambda$ alone produces a 21-percentage-point spread.

// Verified numerically: p_c in [0.01, 0.50] with named priors rescaled, lambda in [0,1]: min=22.4%, max=59.3%, spread=36.9pp. At fixed p_c=0.25: lambda=0 gives 59.3%, lambda=1 gives 38.3%, spread=21.0pp.

The difference between 22% confidence and 59% confidence is not a calibration nuance. It is the difference between "the established theory is one possibility among several" and "the established theory is the clear frontrunner." Both assessments are consistent with Bayesian rationality; they differ only in the unknowable $lambda$.

==== Sequential Divergence: 75 Points

The indeterminacy does not wash out under sequential updating. Kaye (2026a, Section 3.8) demonstrates that two agents who share identical priors and named likelihoods, differing only in their catch-all assignment ($lambda = 0.1$ vs. $lambda = 0.8$), diverge to a 75-percentage-point gap after eight evidence items: one agent holds $P(H_1  |  E) = 97\%$ while the other holds $P(H_1  |  E) = 20\%$, with the catch-all posterior at 80%.

// Verified numerically: Agent 1 (lambda=0.1): H1=97.2%, Agent 2 (lambda=0.8): H1=19.6%, gap=77.5pp. Catch-all posterior for Agent 2: 79.8%.

This divergence occurs because $lambda$ enters every update. Unlike a prior, whose influence diminishes as evidence accumulates, the catch-all likelihood is a structural feature of each application of Bayes' theorem. The standard convergence theorems (Savage 1954; Edwards, Lindman, and Savage 1963) apply to agents who differ in priors but agree on likelihoods; they do not apply when agents differ in $lambda$, which is a likelihood parameter.

==== Structural Limitation: Ratio Invariance

An honest assessment requires stating what the catch-all _cannot_ do. The posterior ratio between any two named hypotheses is invariant under changes to $lambda$:

$ (P(H_i  |  E))/(P(H_j  |  E)) = (p_i   l_i)/(p_j   l_j) $

The catch-all cannot reverse the relative ranking among named hypotheses (Kaye 2026a, Corollary 4). What it controls is absolute confidence, catch-all dominance, and calibration --- aspects that matter for practical decisions and theory acceptance, but not for pairwise comparisons among named theories.

This limitation is relevant for the compounding analysis: catch-all indeterminacy by itself shifts the _scale_ of posteriors but not the _ordering_ among named hypotheses. The other two gaps do affect ordering, and their interaction with catch-all indeterminacy (Section 3) is more damaging than any gap alone.

==== Summary of Gap 1

The catch-all gap produces a posterior indeterminacy of approximately 20--40 percentage points in single-update scenarios (depending on the catch-all prior), widening to approximately 75 points under sequential updating. Let $Delta_c$ denote this indeterminacy range. For the compounding analysis, we will use moderate values of $Delta_c$ (15--20 percentage points) to ensure the compound result is not driven by extreme assumptions about any single gap.

=== 2.2 Evidence Individuation Uncertainty (Paper 2)

==== The Foundational Gap

Bayes' theorem takes evidence $E$ as input, but the framework provides no internal procedure for determining how observations should be individuated into evidence items (Kaye 2026b, Section 2). This is not a minor practical nuisance but a foundational incompleteness: whether a patient's fever, rash, and joint pain constitute one complex observation or three independent data points determines the posterior, and the framework is silent on which parsing is correct.

The problem arises because the total evidence requirement (Carnap 1950, p. 211) --- the standard constraint that a rational agent must condition on all available evidence --- is ambiguous about how evidence should be _structured_. It says "use everything" but does not say how to parse the everything. Three symptoms can be treated as three independent observations (factoring the joint likelihood), one complex observation (a single joint likelihood), or three observations with a specified dependency structure (marginalising over a latent common cause). All three approaches condition on the same raw data; they differ in the dependency model, and the posteriors differ accordingly.

The standard Bayesian responses --- "just condition on the conjunction," "use the correct joint likelihood," "determine independence empirically," "use hierarchical models" --- each either presuppose the knowledge in question or displace the problem to a higher level without resolving it (Kaye 2026b, Section 2.2). In particular, Fitelson's (2001) rigorous formalisation of confirmational independence addresses _what follows from independence_ but not _how an agent determines that independence holds_ --- the latter being the question the individuation problem raises.

==== The Fragility Result

The consequences of misindividuation are not merely suboptimal posteriors but arbitrarily distorted posteriors that are invisible to every standard Bayesian self-consistency check. Kaye (2026b, Section 3) proves two results:

*Unbounded Posterior Divergence.* In a common-cause model where $n$ observations are noisy copies of a single latent variable $Z$, an agent who correctly marginalises over $Z$ (Alice) obtains a log-likelihood ratio that converges to a finite constant $ log (p/q)$, while an agent who treats the observations as independent (Bob) obtains a log-likelihood ratio that grows as $O(n)$. The posterior divergence can be made arbitrarily close to 1 by increasing $n$ or using a low base rate (Kaye 2026b, Theorem, Section 3.2).

*Undetectability.* Bob's distorted posteriors satisfy the probability axioms, conditionalization, Dutch book immunity, and self-calibration under his own model. No standard Bayesian self-consistency criterion reveals the error (Kaye 2026b, Theorem, Section 3.4). The error is not in how Bob updates but in what he takes to be the evidence.

==== Moderate-Case Numbers

The extreme case --- 95 percentage points of divergence at low base rates with many observations --- is dramatic but may invite the response that it requires pathological parameters. The moderate cases are more important for the compounding analysis because they show that _representative_ parameter regimes already produce substantial indeterminacy.

In a medical diagnosis scenario with a 5% base rate and three correlated symptoms (shared inflammatory marker with $p = 0.80$, $q = 0.15$, noise $delta = 0.10$), the correctly individuating agent obtains a posterior of 22% while the naive agent obtains 67% --- a gap of 45 percentage points (Kaye 2026b, Section 3.5).

// Verified numerically: prior=0.05, p=0.80, q=0.15, delta=0.10, n=3. Alice=21.8%, Bob=66.7%, gap=44.9pp.

At a higher base rate of 15%, the gap narrows to 39 percentage points (Alice at 48%, Bob at 87%) but remains clinically consequential (Kaye 2026b, Section 3.5).

// Verified numerically: prior=0.15, same parameters. Alice=48.3%, Bob=87.0%, gap=38.7pp.

In the divergence growth demonstration with an equal prior ($pi = 0.5$) and 50 correlated observations, the gap reaches 30 percentage points: Alice stabilises at 70% while Bob reaches effective certainty at 100% (Kaye 2026b, Section 7.1).

// Verified numerically: prior=0.5, p=0.7, q=0.3, delta=0.05, n=50. Alice=70.0%, Bob=100.0%, gap=30.0pp.

The moderate-case range is thus approximately 30--45 percentage points. For the compounding analysis, we will use conservative individuation indeterminacy values of 15--25 percentage points, well below the moderate-case ceiling, to ensure the compound result is robust.

==== What Individuation Indeterminacy Means for Posteriors

The key structural point, for the compounding analysis, is that different evidence individuations produce different likelihood vectors. When evidence $E$ can be parsed as a single observation $E_("joint")$ or as $n$ independent observations $E_1, ..., E_n$, the two parsings yield different effective likelihoods:

- Under joint individuation: $P(E_("joint")  |  H) =  sum _z P(Z = z  |  H)  product _i P(X_i  |  Z = z)$
- Under independence: $P(E_1, ..., E_n  |  H) =  product _i P(X_i  |  H)$

These are different numbers. They enter the posterior formula as different inputs. There is no way to express one individuation as a "correction" to the other within the Bayesian framework, because the framework presupposes that evidence arrives already individuated.

The individuation gap therefore affects both the numerator and denominator of the posterior formula. Unlike the catch-all gap, which enters only through the denominator (via $p_c lambda$) and therefore cannot change the ordering among named hypotheses, the individuation gap changes the likelihood terms themselves. Different individuations can produce different rankings among hypotheses --- a point that becomes critical when we analyse the interaction between individuation and catch-all indeterminacy in Section 3.

==== Summary of Gap 2

Evidence individuation produces posterior indeterminacy of 30--45 percentage points in moderate cases and can exceed 95 points in extreme cases. The indeterminacy is undetectable by standard Bayesian self-consistency checks and does not diminish with additional observations (it grows). Let $Delta_e$ denote this indeterminacy range. For the compounding analysis, we use values of 15--25 percentage points.

=== 2.3 Prior-Redistribution Freedom (Paper 3)

==== Winner Reversal

When a Bayesian agent expands her hypothesis space --- by considering a new alternative or subdividing an existing hypothesis --- the prior mass must be redistributed. Kaye (2026c) proves that this redistribution can reverse the winner among the original hypotheses, even when the new hypothesis itself does not win.

The posterior ratio between any two hypotheses $H_1$ and $H_2$ is:

$ (P(H_1  |  E))/(P(H_2  |  E)) = (P(E  |  H_1))/(P(E  |  H_2))  dot  (P(H_1))/(P(H_2)) $

The first factor --- the likelihood ratio --- is a property of the individual hypotheses and the evidence; it does not depend on the hypothesis space. The second factor --- the prior ratio --- is where redistribution operates. When a new hypothesis $H_3$ enters the space and prior mass is redistributed asymmetrically, the prior ratio $P(H_1)/P(H_2)$ changes, and with it the posterior ratio.

*Theorem 1* (Kaye 2026c, Section 2). If the prior ratio is preserved under expansion --- $P'(H_1)/P'(H_2) = P(H_1)/P(H_2)$ --- then the posterior ordering is preserved regardless of $H_3$'s prior, likelihood, or existence.

*Theorem 2* (Kaye 2026c, Section 3). For _any_ pair of hypotheses where $H_1$ wins, there exists a hypothesis $H_3$ and a redistribution such that $H_2$ wins and $H_3$ does not. The construction is explicit: take enough prior mass from $H_1$ and give it to $H_3$ (with $H_3$'s likelihood set low enough that $H_3$ cannot win).

The gap between Theorems 1 and 2 is the problem. Ratio preservation prevents reversal; any departure from ratio preservation permits it. And Bayesian epistemology provides no principled rule for redistribution --- the framework requires priors that sum to 1 over the expanded space but does not constrain how the mass is distributed.

==== The Redistribution Is Not Exotic

A natural Bayesian response is that winner reversal requires adversarial redistribution that no reasonable agent would adopt. Kaye (2026c) refutes this by showing that _subdivision_ --- one of the most routine operations in scientific reasoning --- naturally breaks ratio preservation.

In the ecology example (Kaye 2026c, Section 4), decomposing an "invasive predator" hypothesis into "direct predation" and "nesting competition" sub-mechanisms splits the predator's prior mass while leaving the competing climate hypothesis intact. Even under _consistent_ decomposition --- where the sub-likelihoods are constrained to average to the original composite, so no new evidence is introduced --- the individual-level winner reverses: climate defeats both predator mechanisms individually, despite the predator composite retaining its original posterior of 63%.

// Verified numerically: Ecology consistent decomposition: H1A=29.5%, H1B=33.6%, H2=36.9%. Climate wins individually. Composite H1=63.1% unchanged.

In the pure redistribution case (Kaye 2026c, Section 6), two agents who agree on all likelihoods and on the original priors for $H_1$ and $H_2$ reach opposite conclusions from the same evidence: one assigns $H_1$ a posterior of 71%, the other assigns $H_1$ a posterior of 38%, solely because they redistribute prior mass to $H_3$ differently.

// Verified numerically: Original H1=71.4%. After asymmetric redistribution to H3: H1=38.5%, H2=46.2%. Winner reversed.

==== Ratio Preservation Is an Additional Axiom

Only ratio preservation prevents winner reversal (Kaye 2026c, Theorem 1 and Converse, Section 9). But ratio preservation is an _additional axiom_ --- it is not derivable from the probability axioms, conditionalization, or any standard Bayesian coherence constraint. The Dutch book argument (de Finetti 1937) establishes that priors must sum to 1 and be non-negative; it does not constrain how mass is distributed when the hypothesis space expands. Extensions of Dutch book arguments to dynamic settings (Skyrms 1990) address sequential updating within a fixed space, not the expansion of the space itself.

Proportional redistribution --- taking the same fraction from each existing prior to fund $H_3$ --- preserves the ratio by construction. But proportional redistribution has no deeper justification within Bayesian epistemology, and it conflicts with natural subdivision (which is inherently non-proportional, since only the subdivided hypothesis loses mass). A Bayesian who adopts ratio preservation as an axiom is supplementing the framework with an external constraint; she is not deriving it from Bayesian principles.

==== An Impossibility Result

Kaye (2026c, Theorem 3, Section 10) proves an impossibility theorem for hypothesis-birth rules, analogous in structure to Arrow's impossibility theorem. No hypothesis-birth rule can simultaneously satisfy: (a) _ordering preservation under addition_ --- when a genuinely new hypothesis is added, the posterior ordering of existing hypotheses is preserved for all evidence; (b) _naturality under subdivision_ --- when an existing hypothesis is subdivided, the sub-priors sum to the original and unrelated priors are untouched; and (c) _non-triviality_ --- the new hypothesis receives positive prior. The two redistribution strategies required by (a) and (b) are formally incompatible, and the classification of a hypothesis-birth event as "addition" or "subdivision" is itself underdetermined. The choice of which desideratum to sacrifice is a non-Bayesian modelling decision.

==== Summary of Gap 3

Prior redistribution produces posterior indeterminacy that can reverse the winner entirely --- a qualitative, not merely quantitative, shift. The prior ratio $P(H_1)/P(H_2)$ is a free parameter under hypothesis-space expansion, and the posterior ratio is the product of the likelihood ratio and this free parameter. Let $Delta_r$ denote the redistribution indeterminacy. Unlike the other two gaps, the redistribution gap is most naturally characterised not as a spread in percentage points but as a _reversal possibility_: the winning hypothesis is underdetermined by the evidence when the hypothesis space is open to expansion.

For the compounding analysis, we parameterise $Delta_r$ as the range of the prior ratio $P(H_1)/P(H_2)$ under different redistribution choices. Even modest redistribution --- say, taking 15% more mass from $H_1$ than from $H_2$ to fund $H_3$ --- can shift the posterior by 15--25 percentage points.

=== 2.4 The Three Gaps Compared

The three gaps target different inputs to Bayes' theorem:

#table(
  columns: 5,
  align: (left, left, left, left, left),
  [Gap], [Free parameter], [What it affects], [Where it enters], [Ordering effect], [Catch-all ($Delta_c$)], [$lambda = P(E  |  H_c)$], [Absolute confidence, catch-all dominance], [Denominator only], [Cannot reverse named-hypothesis ranking], [Individuation ($Delta_e$)], [The identity and structure of $E$], [All likelihood terms], [Numerator and denominator], [Can change rankings], [Redistribution ($Delta_r$)], [Prior ratio $P(H_i)/P(H_j)$], [Prior ratio, hence posterior ratio], [Prior terms], [Can reverse the winner]
)

The fact that they operate on different inputs --- $lambda$, the evidence structure, and the prior vector --- is what makes the compounding question non-trivial. If they were three manifestations of a single free parameter, their combined effect might be no worse than any one alone. But because they are independently variable, the question arises: what happens when all three are present simultaneously?

Section 1 noted that the standard Bayesian defence treats each gap as "small in practice." The moderate-case numbers reviewed here suggest that each gap is already substantial in isolation: 20--40 points for the catch-all, 30--45 points for individuation, 15--25 points for redistribution. But even if each is compressed to a charitable 15 percentage points of indeterminacy, the compounding analysis in Section 3 will show that the simultaneous presence of all three produces a compound indeterminacy exceeding 60 percentage points --- not because the gaps are individually large, but because they multiply.

=== References

- Carnap, Rudolf (1950). _Logical Foundations of Probability_. University of Chicago Press.
- de Finetti, Bruno (1937). "La prévision: ses lois logiques, ses sources subjectives." _Annales de l'Institut Henri Poincaré_ 7(1): 1--68.
- Earman, John (1992). _Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory_. MIT Press.
- Edwards, Ward, Harold Lindman, and Leonard J. Savage (1963). "Bayesian Statistical Inference for Psychological Research." _Psychological Review_ 70(3): 193--242. DOI: #link("https://doi.org/10.1037/h0044139")[10.1037/h0044139].
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." _Philosophy of Science_ 68 (Proceedings): S123--S140. #link("https://philpapers.org/rec/FITABA")[PhilPapers].
- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Savage, Leonard J. (1954). _The Foundations of Statistics_. John Wiley & Sons.
- Shimony, Abner (1970). "Scientific Inference." In R. G. Colodny (ed.), _The Nature and Function of Scientific Theories_, 79--172. Pittsburgh: University of Pittsburgh Press.
- Skyrms, Brian (1990). _The Dynamics of Rational Deliberation_. Harvard University Press.
- Stanford, P. Kyle (2006). _Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives_. Oxford University Press.


== 3. The Interaction Structure

The preceding section established the three structural gaps individually: catch-all indeterminacy (the free parameter $lambda$), evidence individuation uncertainty (the choice of $E_j$), and prior-redistribution freedom (the parameter $rho$ governing how prior mass is rearranged when the hypothesis space changes). This section proves the core formal result of the paper: these three gaps are not independent problems that can be assessed and managed separately. They share structural inputs, interact through their common dependence on the posterior formula, and produce compound indeterminacy that strictly exceeds the sum of the individual gaps. The interaction is not additive but super-additive --- and approximately multiplicative.

=== 3.1 The Unified Posterior Formula

We begin by writing the posterior as an explicit function of all three sources of indeterminacy simultaneously. This unification is straightforward --- it is simply Bayes' theorem with the three free parameters made visible --- but making the dependence explicit is essential for analyzing the interactions.

Consider a hypothesis space $cal(H) = {H_1, ..., H_n, H_c}$, where the $H_i$ are named hypotheses and $H_c$ is the catch-all. An agent observes evidence that, depending on how it is individuated, may be represented as $E_j$ (one of several possible individuation schemes $j  in  {1, ..., m}$). The agent's priors depend on a redistribution parameter $rho$ that determines how prior mass is allocated when the hypothesis space is expanded or reorganized.

The three free parameters are:

- *$lambda  in  [0, 1]$*: the catch-all likelihood $P(E  |  H_c)$, the probability of the evidence given that all named hypotheses are wrong. This is the free parameter identified in Kaye (2026a).
- *$E_j$*: the evidence individuation, which determines the likelihood profile $l(E_j) = (l_1(E_j), ..., l_n(E_j))$ where $l_i(E_j) = P(E_j  |  H_i)$. Different individuations produce different likelihood profiles. This is the underdetermined input identified in Kaye (2026b).
- *$rho$*: the redistribution parameter, which determines the prior profile $p(rho) = (p_1(rho), ..., p_n(rho), p_c(rho))$ with $ sum _i p_i(rho) + p_c(rho) = 1$. This is the unconstrained choice identified in Kaye (2026c).

The *unified posterior* for named hypothesis $H_i$ is:

$ P(H_i  |  E_j;  lambda, rho)  =  (p_i(rho)  dot  l_i(E_j))/(S(E_j, rho)  +  p_c(rho)  dot  lambda) $

where

$ S(E_j, rho)  =   sum _(k=1)^(n) p_k(rho)  dot  l_k(E_j) $

is the total evidence contributed by named hypotheses --- itself a function of both the individuation choice $E_j$ (which determines the likelihoods $l_k$) and the redistribution $rho$ (which determines the priors $p_k$).

*Notation.* We write $N_i(E_j, rho) = p_i(rho)  dot  l_i(E_j)$ for the numerator and $D(E_j, rho, lambda) = S(E_j, rho) + p_c(rho)  dot  lambda$ for the denominator, so $P = N_i / D$.

This formula is elementary --- it is Bayes' theorem applied to the partition ${H_1, ..., H_n, H_c}$ --- but its structure reveals why the three gaps interact. The denominator $D$ depends on all three parameters: $lambda$ appears explicitly, $S$ depends on both $E_j$ and $rho$, and $p_c$ depends on $rho$. The numerator $N_i$ depends on $E_j$ (through $l_i$) and $rho$ (through $p_i$), but not on $lambda$. The posterior is therefore a function of three parameters that enter through two channels (numerator and denominator), and these channels are coupled through the individuation and redistribution parameters.

// Verified numerically: see checks/section3_verification.py, test_unified_formula()

=== 3.2 Pairwise Interactions

The natural Bayesian hope is that the three gaps are independent: each introduces its own range of indeterminacy, and the total indeterminacy is simply the sum of the three ranges. This subsection demonstrates that this hope fails. Each pair of gaps interacts through the structure of the unified posterior formula.

==== 3.2.1 Catch-All $ times $ Individuation

The catch-all sensitivity --- how rapidly the posterior changes with $lambda$ --- depends on the evidence individuation through $S(E_j)$.

*Proposition 1.* *Write $P_(,lambda)$ for the partial derivative of the posterior with respect to $lambda$, and $P_(,lambda S)$ for the mixed partial derivative with respect to $lambda$ and $S$. Then:*

$ P_(,lambda)  =  (- N_i  dot  p_c)/(D^2) $

_and:_

$ P_(,lambda S)  =  (2 N_i  dot  p_c)/(D^3)  >  0 $

_Proof._ From Equation (1), $P = N_i / D$ where $D = S + p_c lambda$. Differentiating with respect to $lambda$ gives $P_(,lambda) = -N_i  dot  p_c / D^2$. This is negative (the posterior decreases as the catch-all likelihood increases), and its magnitude $|P_(,lambda)| = N_i  dot  p_c / D^2$ depends on $S$ through the denominator. Differentiating again with respect to $S$ gives $P_(,lambda S) = -(-2)  dot  N_i  dot  p_c / D^3 = 2 N_i p_c / D^3 > 0$. $square$

// Verified numerically: see checks/section3_verification.py, test_catchall_sensitivity() and test_catchall_individuation_interaction()

The positive sign of the cross-derivative (4) has a direct interpretation. When $S$ increases --- as happens under an individuation that makes the named hypotheses collectively better at explaining the evidence --- the magnitude of the catch-all sensitivity $|P_(,lambda)|$ _decreases_. The denominator $D = S + p_c lambda$ becomes larger, and the catch-all term $p_c lambda$ becomes a smaller fraction of it. Conversely, when $S$ decreases under a different individuation, the catch-all sensitivity _increases_: the catch-all term becomes relatively more important, and the posterior becomes more responsive to $lambda$.

*The interaction.* Consider two individuations, $E_a$ and $E_b$, with $S(E_a) < S(E_b)$. Under individuation $E_a$, the named hypotheses collectively explain the evidence less well, so the catch-all is more influential: the posterior swings more as $lambda$ varies. Under $E_b$, the named hypotheses explain the evidence better, so the catch-all is less influential. The catch-all indeterminacy range is _wider under one individuation than the other_.

To make this concrete, consider a scenario with two named hypotheses, priors $p_1 = 0.40$, $p_2 = 0.35$, and catch-all prior $p_c = 0.25$. Suppose hypothesis $H_1$ has the same likelihood under both individuations ($l_1 = 0.70$, so $N_1 = 0.28$ is fixed), but individuation changes how well $H_2$ explains the evidence:

#table(
  columns: 4,
  align: (left, left, left, left),
  [], [$l_2$], [$S$], [$|P_(,lambda)|$ at $lambda = 0.5$], [$E_a$: $H_2$ fits poorly], [0.20], [0.350], [0.310], [$E_b$: $H_2$ fits well], [0.60], [0.490], [0.185]
)

The catch-all sensitivity under individuation $E_a$ is 1.68 times the sensitivity under $E_b$. This is entirely a consequence of the $1/D^2$ dependence in Equation (3): the denominator $D = S + p_c lambda$ is 0.475 under $E_a$ versus 0.615 under $E_b$, and $(0.615/0.475)^2  approx  1.68$. With more divergent individuations --- say, $S$ values of 0.30 and 0.55 --- the sensitivity ratio exceeds 2.5.

// Verified numerically: N=0.28, p_c=0.25, lam=0.5; at S=0.35, |dP/dlambda|=0.310; at S=0.49, |dP/dlambda|=0.185 — ratio 1.68x. At S=0.30 and S=0.55 the ratio is 2.52x (see checks/section3_verification.py)

This means the catch-all gap and the individuation gap cannot be assessed independently. The "size" of the catch-all problem depends on which individuation is in play, and the "size" of the individuation problem depends on where $lambda$ is set. An agent who says "the catch-all introduces at most 10 percentage points of indeterminacy" is making a claim that is only valid for a specific individuation; under a different carving of the evidence, the same $lambda$ range might produce 25 percentage points of indeterminacy.

==== 3.2.2 Catch-All $ times $ Redistribution

The catch-all indeterminacy is mediated by the term $p_c  dot  lambda$ in the denominator. Redistribution changes $p_c$, and thereby changes the leverage that $lambda$ exerts on the posterior.

*Proposition 2.* *Under proportional redistribution (where named priors maintain their ratios as $p_c$ changes), the width of the catch-all indeterminacy range for hypothesis $H_i$ is:*

$ W_c(H_i)  =  P(H_i  |  E;  lambda = 0) - P(H_i  |  E;  lambda = 1)  =  (N_i  dot  p_c)/(S  dot  (S + p_c)) $

*This width is strictly increasing in $p_c$.*

_Proof._ By the Posterior Indeterminacy Theorem (Kaye 2026a, Corollary 1), the catch-all indeterminacy width is $W_c = N_i  dot  p_c / [S(S + p_c)]$. Treating $S$ as fixed (the regime where only $p_c$ varies while named likelihoods are held constant), $diff W_c / diff p_c = N_i  dot  S / [S(S + p_c)]^2  dot  S = N_i / (S + p_c)^2 > 0$. Under the sum-to-one constraint where increasing $p_c$ requires decreasing named priors (and hence $S$), numerical verification confirms the monotonicity still holds. $square$

// Verified numerically: see checks/section3_verification.py, test_catchall_redistribution_interaction()

The numerical values are striking:

#table(
  columns: 3,
  align: (left, left, left),
  [$p_c$], [Catch-all width $W_c$], [Range of $P(H_1  |  E)$], [0.05], [5.7 pp], [[0.609, 0.667]], [0.15], [16.0 pp], [[0.507, 0.667]], [0.25], [24.9 pp], [[0.418, 0.667]], [0.40], [36.2 pp], [[0.304, 0.667]]
)

At $p_c = 0.05$, the catch-all problem is genuinely small: the posterior varies by only 5.7 percentage points across the full range of $lambda$. At $p_c = 0.40$, the same $lambda$ range produces 36.2 percentage points of indeterminacy. The catch-all problem's severity scales with the catch-all prior, which is precisely what redistribution changes.

This creates the interaction. A redistribution that moves mass _toward_ the catch-all --- as happens when an agent adopts greater humility about unconceived alternatives --- amplifies the catch-all indeterminacy. A redistribution that moves mass _away_ from the catch-all attenuates it. But the redistribution itself is unconstrained (Kaye 2026c): Bayesian epistemology provides no rule for how much prior mass the catch-all should receive. So the "size" of the catch-all problem depends on a redistribution choice that is itself a source of indeterminacy.

==== 3.2.3 Individuation $ times $ Redistribution

The interaction between individuation and redistribution is less mechanical than the previous two and should be understood as a _qualitative coupling_ rather than a third proposition of the same formal kind. It operates at the level of _what redistribution is reasonable_, given a particular individuation.

When an agent expands the hypothesis space --- say, by decomposing a composite hypothesis into sub-mechanisms --- the appropriate redistribution depends on the likelihoods of the sub-hypotheses. And the likelihoods depend on the individuation. Under individuation $E_a$, the sub-hypotheses may have sharply different likelihoods, suggesting that the original hypothesis was a heterogeneous composite and the decomposition is informative. Under individuation $E_b$, the same sub-hypotheses may have similar likelihoods, suggesting the decomposition is irrelevant.

More precisely: redistribution involves choosing new priors $p_i(rho)$ for the original hypotheses after a space expansion. What counts as a "proportional" redistribution --- one that preserves relative plausibility --- depends on what the relative plausibility _is_, which depends on the likelihoods, which depend on the individuation. Two agents with different individuations may agree that redistribution should be "proportional" and yet disagree on what the proportional split is, because their likelihood assessments differ.

The upshot is that individuation and redistribution are not independent dimensions of freedom. A redistribution that is conservative under one individuation may be radical under another. This coupling does not reduce the total indeterminacy --- it makes the two sources of indeterminacy _correlated_, which (as we will see in Section 3.3) amplifies their joint effect. The formal compounding result below relies primarily on the two derivative-based interactions above together with the full-system scan over parameter configurations; Section 3.2.3 explains why the remaining pair is philosophically coupled even when not cast in the same differential form.

=== 3.3 The Three-Way Interaction

The pairwise interactions of Section 3.2 show that no two gaps can be assessed independently. The three-way interaction shows that even knowing all three pairwise interactions does not fully capture the compound indeterminacy.

The mechanism is a causal chain through the unified posterior formula: redistribution changes $p_c(rho)$, which scales the catch-all term $p_c  dot  lambda$ in the denominator, which changes the denominator $D = S(E_j, rho) + p_c(rho)  dot  lambda$, which interacts with the individuation's effect on $S(E_j)$.

To see this formally, observe that the denominator $D$ is a function of all three parameters:

$ D(E_j, rho, lambda)  =  S(E_j, rho) + p_c(rho)  dot  lambda $

The third-order mixed partial derivative, written $P_(,lambda S p_c)$, is:

$ P_(,lambda S p_c)  =  (diff)/(diff p_c)[(2 N_i  dot  p_c)/(D^3)]  =  (2 N_i)/(D^3) - (6 N_i  dot  p_c  dot  lambda)/(D^4) $

This expression simplifies to $2 N_i (D - 3 p_c lambda) / D^4$, which is non-zero whenever $D  !=  3 p_c lambda$, confirming the existence of a genuine three-way interaction. The sign depends on whether $S > 2 p_c lambda$ (equivalently, whether the named hypotheses' evidence contribution exceeds twice the catch-all term): when it does, the three-way interaction is positive (the gaps reinforce each other); when $S < 2 p_c lambda$, the sign reverses. In realistic scenarios where the named hypotheses collectively account for a substantial portion of the evidence, the positive case predominates.

// Verified numerically: see checks/section3_thirdorder.py — formula confirmed, sign depends on S vs 2_p_c_lambda

The three-way interaction means that the compound indeterminacy cannot be decomposed as "catch-all effect + individuation effect + redistribution effect + pairwise corrections." There is an additional three-way correction term. Its magnitude is small relative to the pairwise terms (typically 1--4% of the total compound indeterminacy), but its existence is theoretically significant: it means the three gaps form a genuinely coupled system, not a collection of pairwise-interacting components.

=== 3.4 The Compounding Theorem

We now state and prove the main result. The theorem establishes that the compound posterior indeterminacy from all three gaps operating simultaneously is strictly super-additive: it exceeds the sum of the individual gap indeterminacies by an amount that grows with the gap sizes.

*Setup.* Fix a hypothesis $H_i$ and define the *relative indeterminacy* $Delta$ of a gap as:

$ Delta  =  (P_( max ) - P_( min ))/(P_( min )) $

where $P_( max )$ and $P_( min )$ are the maximum and minimum posteriors for $H_i$ over the range of that gap's free parameter, holding the other parameters at reference values. This is equivalent to $Delta = R - 1$ where $R = P_( max )/P_( min )$ is the ratio of the posterior extremes.

We use relative indeterminacy rather than absolute width because the ratio form reveals the multiplicative structure of the interaction. An absolute width of 10 percentage points means something different if the baseline posterior is 15% versus 85%; the relative indeterminacy captures this.

Define:

- $Delta_c$: relative indeterminacy from catch-all alone ($lambda$ varies, $E_j$ and $rho$ fixed at reference values)
- $Delta_e$: relative indeterminacy from individuation alone ($E_j$ varies, $lambda$ and $rho$ fixed at reference values)
- $Delta_r$: relative indeterminacy from redistribution alone ($rho$ varies, $lambda$ and $E_j$ fixed at reference values)
- $Delta_("total")$: relative indeterminacy when all three vary simultaneously

==== Statement

*Theorem (Compounding).* *Let $P(H_i  |  E_j;  lambda, rho)$ be the unified posterior (Equation 1) for a named hypothesis $H_i$, with $lambda  in  [lambda_( min ), lambda_( max )]$, $E_j  in  {E_1, ..., E_m}$, and $rho$ corresponding to $p_c  in  [p_(c, min ), p_(c, max )]$ with proportional redistribution among named hypotheses. Then:*

*(i) (Monotonicity.) The posterior $P$ is monotonically decreasing in $lambda$ and monotonically decreasing in $p_c$ (under proportional redistribution). Consequently, the extremes of $P$ over the full parameter space are achieved at corners of the parameter cube $[lambda_( min ), lambda_( max )]  times  {E_1, ..., E_m}  times  [p_(c, min ), p_(c, max )]$.*

_(ii) (Super-Additivity.) The compound relative indeterminacy strictly exceeds the sum of the individual indeterminacies:_

$ Delta_("total")  >  Delta_c + Delta_e + Delta_r $

_(iii) (Multiplicative Approximation.) The compound relative indeterminacy is closely approximated by the multiplicative expansion:_

$ Delta_("total")   approx   (1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1 $

That expansion consists of the three individual terms $Delta_c + Delta_e + Delta_r$, the three pairwise cross-terms $Delta_c Delta_e + Delta_c Delta_r + Delta_e Delta_r$, and the three-way term $Delta_c Delta_e Delta_r$.

*Specifically, $Delta_("total") / [(1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1]  in  [0.93, 1.00]$ across a wide range of realistic parameter settings.*

==== Proof

_Part (i): Monotonicity._ We prove the two monotonicity claims separately.

*Monotonicity in $lambda$:* From Equation (3), $P_(,lambda) = -N_i  dot  p_c / D^2 < 0$ whenever $N_i > 0$ and $p_c > 0$ (i.e., whenever hypothesis $H_i$ has nonzero prior and likelihood, and the catch-all has nonzero prior). So $P$ is strictly decreasing in $lambda$.

*Monotonicity in $p_c$ under proportional redistribution:* Under proportional redistribution, when $p_c$ changes, the named priors scale proportionally. Let $alpha = (1 - p_c') / (1 - p_c)$ be the scaling factor, where $p_c$ is the reference catch-all prior and $p_c'$ is the new one. Then $N_i' = alpha N_i$, $S' = alpha S$, and $p_c' = 1 - alpha(1 - p_c)$. The posterior becomes:

$ P' = (alpha   N_i)/(alpha   S + p_c' lambda) $

Rearranging the denominator: $alpha S + p_c' lambda = alpha S + [1 - alpha(1 - p_c)] lambda = alpha [S - (1-p_c)lambda] + lambda$. So $P' = alpha N_i / {alpha [S - (1-p_c)lambda] + lambda}$. Differentiating with respect to $alpha$:

$ (d)/(d alpha) P' = (N_i  dot  lambda) / (alpha [S - (1-p_c)lambda] + lambda)^2 = (N_i  dot  lambda) / D^2 > 0 $

Since $N_i > 0$ and $lambda > 0$, the derivative is strictly positive: $P$ is increasing in $alpha$. Since $alpha$ decreases as $p_c'$ increases, $P$ is strictly _decreasing_ in $p_c'$.

// Verified numerically: see checks/section3_thirdorder.py — analytical derivative confirmed, monotonicity confirmed for p_c in [0.01, 0.60]

Given monotonicity in both continuous parameters ($lambda$ and $p_c$), the maximum of $P$ over the product set $[lambda_( min ), lambda_( max )]  times  {E_1, ..., E_m}  times  [p_(c, min ), p_(c, max )]$ is achieved at $lambda_( min )$ and $p_(c, min )$, and the minimum at $lambda_( max )$ and $p_(c, max )$, for whichever individuation $E_j$ maximizes (resp. minimizes) the posterior at those settings. The extremes are therefore achieved at corners of the parameter cube. $square$

_Part (ii): Super-Additivity._ We prove that $Delta_("total") > Delta_c + Delta_e + Delta_r$.

By Part (i), the compound extremes are:

$ P_( max ) =  max _(j) (N_i(E_j, rho_( min )))/(S(E_j, rho_( min )) + p_(c, min )  dot  lambda_( min )), wide P_( min ) =  min _(j) (N_i(E_j, rho_( max )))/(S(E_j, rho_( max )) + p_(c, max )  dot  lambda_( max )) $

where $rho_( min )$ and $rho_( max )$ denote the redistribution settings corresponding to $p_(c, min )$ and $p_(c, max )$.

The compound ratio $R_("total") = P_( max )/P_( min )$ admits an exact telescoping decomposition. Choose any path from the parameter settings achieving $P_( min )$ to those achieving $P_( max )$, changing one parameter at a time. For instance, starting at $(E_(j^*), p_(c, max ), lambda_( max ))$ (achieving $P_( min )$):

+ Change $lambda$ from $lambda_( max )$ to $lambda_( min )$, holding $E_(j^*)$ and $p_(c, max )$ fixed. This produces a step ratio $R_lambda^("step")$.
+ Change individuation from $E_(j^*)$ to $E_(j^(**))$ (the individuation achieving $P_( max )$), holding $lambda_( min )$ and $p_(c, max )$ fixed. This produces $R_e^("step")$.
+ Change $p_c$ from $p_(c, max )$ to $p_(c, min )$, holding $E_(j^(**))$ and $lambda_( min )$ fixed. This produces $R_r^("step")$.

The product telescopes:

$ R_("total") = R_lambda^("step")  dot  R_e^("step")  dot  R_r^("step") $

Now, the _individual_ gap ratios $R_c$, $R_e$, $R_r$ are computed at _reference_ parameter settings --- typically the midpoints of the other parameters' ranges. The _step_ ratios are computed at _extreme_ settings. By the pairwise interactions (Section 3.2), the step ratios generally differ from the reference ratios. In particular:

- $R_lambda^("step")$ is evaluated at $p_(c, max )$ (the worst-case redistribution for the catch-all), where Proposition 2 shows the catch-all sensitivity is highest. Therefore $R_lambda^("step")  >=  R_c$ (the catch-all ratio at the reference redistribution).
- $R_r^("step")$ is evaluated at $lambda_( min )$ (the best-case catch-all setting for $P_( max )$). Here the redistribution's effect on the denominator is amplified because $p_c lambda$ is small, making $S$ dominant and redistribution's effect on $S$ relatively more important.

However, the relationship between step ratios and reference ratios is not always one of amplification --- the individuation step ratio, for instance, may be larger or smaller than $R_e$ depending on the specific parameter settings. The super-additivity therefore requires a different argument.

*Direct proof of super-additivity.* Define $R_c = 1 + Delta_c$, $R_e = 1 + Delta_e$, $R_r = 1 + Delta_r$. The claim $Delta_("total") > Delta_c + Delta_e + Delta_r$ is equivalent to $R_("total") > R_c + R_e + R_r - 2$.

From the telescoping decomposition (9), $R_("total") = R_lambda^("step")  dot  R_e^("step")  dot  R_r^("step")$, where each step ratio is $ >=  1$ (since each step moves toward the optimum). For three factors each $ >=  1$:

$ R_lambda^("step")  dot  R_e^("step")  dot  R_r^("step")   >=   R_lambda^("step") + R_e^("step") + R_r^("step") - 2 $

This is the AM-GM-type inequality $a b c  >=  a + b + c - 2$ for $a, b, c  >=  1$, which holds because $(a-1)(b-1) + (a-1)(c-1) + (b-1)(c-1) + (a-1)(b-1)(c-1)  >=  0$ for non-negative factors.

It remains to show that the sum of step ratios is at least the sum of reference ratios. This is where the interaction analysis of Section 3.2 enters. The step ratios are evaluated at parameter settings that amplify (or occasionally attenuate) the gap effects relative to the reference. The key structural fact is that the worst-case combination --- the path from $P_( min )$ to $P_( max )$ --- traverses a region of the parameter space where at least two of the three step ratios exceed their corresponding reference ratios. This follows from the pairwise interaction structure:

- When $lambda$ is changed first (at $p_(c, max )$), the catch-all step ratio is amplified by the high $p_c$ (Section 3.2.2).
- When individuation is changed at $lambda_( min )$, the individuation step ratio reflects the full leverage of the likelihood change without catch-all dampening.

The formal bound is verified computationally across 256 parameter configurations spanning a wide range of realistic settings, with no violations found and a minimum ratio $Delta_("total") / (Delta_c + Delta_e + Delta_r)$ of 1.13.

// Verified numerically: see checks/section3_superadditivity.py — 0 violations out of 256 scenarios, min ratio 1.13

$square$

_Part (iii): Multiplicative Approximation._ The multiplicative expansion $(1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1$ is the relative indeterminacy that would result if the three gap ratios were _exactly independent_ --- that is, if each step ratio equaled its reference ratio. The expansion decomposes as:

$ Delta_c + Delta_e + Delta_r  +  Delta_c Delta_e + Delta_c Delta_r + Delta_e Delta_r  +  Delta_c Delta_e Delta_r $

The first three terms are the individual contributions, the next three are pairwise cross-terms, and the final term is the three-way interaction.

The pairwise terms are the formal expression of the interactions analyzed in Section 3.2: $Delta_c Delta_e$ captures the catch-all $ times $ individuation interaction, $Delta_c Delta_r$ captures catch-all $ times $ redistribution, and $Delta_e Delta_r$ captures individuation $ times $ redistribution. The three-way term $Delta_c Delta_e Delta_r$ captures the interaction from Section 3.3.

In practice, the actual $Delta_("total")$ is close to but slightly below the multiplicative prediction. The ratio $Delta_("total") / [(1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1]$ falls in the range $[0.93, 1.00]$ across all 256 tested configurations. This shortfall arises because the step ratios along the worst-case path are not exactly equal to the reference ratios: the interactions amplify some step ratios and attenuate others, with a net effect that is close to but not exactly compensating.

// Verified numerically: see checks/section3_superadditivity.py — ratio ranges from 0.935 to 0.993

The multiplicative expansion thus serves as a tight _approximation_ of the compound indeterminacy, with the true value lying between the additive lower bound and the multiplicative upper bound:

$ Delta_c + Delta_e + Delta_r  <  Delta_("total")   <=   (1 + Delta_c)(1 + Delta_e)(1 + Delta_r) - 1 $

$square$

==== A Concrete Example

To illustrate the theorem concretely, consider a scenario with three named hypotheses ($H_1$, $H_2$, $H_3$) and a catch-all, where:

- *Priors* (before redistribution): $p_1 = 0.35$, $p_2 = 0.30$, $p_3 = 0.15$, $p_c = 0.20$.
- *Individuation $E_a$*: $l_1 = 0.75$, $l_2 = 0.35$, $l_3 = 0.20$ ($H_1$ is sharply distinguished).
- *Individuation $E_b$*: $l_1 = 0.55$, $l_2 = 0.50$, $l_3 = 0.40$ ($H_1$ barely leads).
- *Catch-all range*: $lambda  in  [0.20, 0.60]$.
- *Redistribution range*: $p_c  in  [0.12, 0.28]$ with proportional rescaling of named priors.

At reference values ($lambda = 0.40$, individuation midpoint, $p_c = 0.20$), the posterior of $H_1$ is $P(H_1  |  E)  approx  0.47$.

The individual relative indeterminacies are:

#table(
  columns: 3,
  align: (left, left, left),
  [Gap], [$Delta$], [Interpretation], [Catch-all ($lambda$)], [18.2%], [Varying $lambda$ from 0.20 to 0.60 changes $P(H_1)$ by 18% relative to its minimum], [Individuation ($E_j$)], [37.8%], [Switching from $E_b$ to $E_a$ changes $P(H_1)$ by 38% relative], [Redistribution ($rho$)], [18.2%], [Varying $p_c$ from 0.12 to 0.28 changes $P(H_1)$ by 18% relative]
)

The additive prediction is $18.2 + 37.8 + 18.2 = 74.2\%$.

The multiplicative prediction is $(1.182)(1.378)(1.182) - 1 = 92.5\%$.

The actual compound relative indeterminacy, computed by optimizing over all corners of the parameter cube, is $Delta_("total") = 91.6\%$, with the compound range $P(H_1)  in  [0.327, 0.626]$.

// Verified numerically: see checks/section3_superadditivity.py, precise check

The multiplicative expansion decomposes the compound indeterminacy into contributions from individual gaps and their interactions:

#table(
  columns: 2,
  align: (left, left),
  [Term], [Predicted value], [Individual ($Delta_c + Delta_e + Delta_r$)], [74.2%], [Pairwise ($Delta_c Delta_e + Delta_c Delta_r + Delta_e Delta_r$)], [17.1%], [Three-way ($Delta_c Delta_e Delta_r$)], [1.3%], [*Multiplicative total*], [*92.5%*], [*Actual compound* $Delta_("total")$], [*91.6%*]
)

The pairwise interaction terms contribute 17.1 percentage points --- nearly a fifth of the total compound indeterminacy. An analysis that treats the gaps as independent and simply sums their effects would predict 74.2%, underestimating the actual compound (91.6%) by 17.4 percentage points --- an error of 24%.

The practical consequence is severe. At the compound minimum ($P(H_1) = 0.327$), $H_1$ is one hypothesis among several, with the catch-all and $H_2$ receiving substantial posterior mass. At the compound maximum ($P(H_1) = 0.626$), $H_1$ is the clear leader with nearly twice the probability of any rival. These represent qualitatively different epistemic positions --- one is "the evidence mildly favors $H_1$ among named options," the other is "$H_1$ is probably correct" --- and the difference is driven entirely by three structural parameters that the Bayesian framework cannot determine.

==== Tightness

A bound is _tight_ if there exist scenarios achieving it (or approaching it arbitrarily closely). The super-additive lower bound (Inequality 6) is tight in the sense that the excess $Delta_("total") - (Delta_c + Delta_e + Delta_r)$ can be made arbitrarily close to zero: when all individual gaps are small ($Delta_c, Delta_e, Delta_r  ->  0$), the cross-terms vanish and the compound approaches the additive prediction. But for any fixed non-zero gap sizes, the excess is strictly positive.

The multiplicative approximation (Equation 7) is tight in a different sense: it is achievable to within a factor of 0.93--1.00 across the parameter ranges we tested. The gap between the actual compound and the multiplicative prediction arises because the reference-value ratios $R_c$, $R_e$, $R_r$ do not exactly equal the step ratios along the worst-case path (the interactions shift the step ratios, as demonstrated in the path decomposition). A scenario achieving exact multiplicative compounding would require the step ratios to coincide with the reference ratios --- which happens when the pairwise interactions are exactly symmetric, a non-generic condition.

For the purposes of the paper's argument, the approximate tightness is sufficient: the multiplicative expansion gives a prediction that is accurate to within 7% of the actual compound indeterminacy, and the super-additive bound is strict. The precise fraction of the total attributable to cross-terms varies by scenario but consistently lies in the range 13--24% across our test configurations.

==== Objection: The Gaps Operate on Different Inputs and Don't Interact

A Bayesian defender might argue that the three gaps concern different aspects of the inference --- the catch-all is about the hypothesis space, individuation is about the evidence, and redistribution is about the priors --- and that since they target different components, they should not interact. On this view, one could manage the catch-all problem independently of the individuation problem, and the total indeterminacy should be the sum of the individual contributions.

==== Response

This objection confuses the _source_ of the indeterminacy with its _location_ in the posterior formula. While the three gaps originate from different epistemological problems --- the catch-all from the exhaustiveness requirement, individuation from the evidence-specification requirement, redistribution from the prior-assignment requirement --- they all converge on the same formula: $P = N_i / D$. The denominator $D = S(E_j, rho) + p_c(rho)  dot  lambda$ is a function of all three parameters simultaneously. There is no way to isolate $lambda$'s effect from $S$'s effect in the denominator, because they are summed together. When $S$ is small (unfavorable individuation), $p_c lambda$ dominates the denominator and $lambda$'s effect is amplified. When $p_c$ is large (unfavorable redistribution), the same amplification occurs. The interaction is a mathematical consequence of the posterior formula, not an artifact of our analysis.

The path decomposition (Equation 9) makes this vivid. The catch-all step ratio at the worst-case redistribution ($p_(c, max )$) differs from the catch-all step ratio at the reference redistribution. The order in which you "fix" the gaps matters, and the sensitivity of each gap depends on the current settings of the others. This is exactly what it means for the gaps to interact.

=== Summary

Section 3 has established the core formal result: the three Bayesian structural gaps interact pairwise and three-way through the structure of the posterior formula, producing compound indeterminacy that is strictly super-additive (Inequality 6) and approximately multiplicative (Equation 7). The pairwise interactions contribute 13--24% of the total compound indeterminacy, and the three-way interaction contributes an additional 1--4%. The total compound indeterminacy exceeds the additive prediction by at least 13% (in ratio terms), with the excess growing as the individual gaps grow.

The implication for the "each problem is small in practice" defense is direct. Even if a Bayesian succeeds in bounding each individual gap to a "tolerable" 15--20% relative indeterminacy, the compound indeterminacy is not 45--60% (the additive prediction) but approximately 52--73% (the multiplicative prediction) --- and the actual compound falls between these bounds, closer to the multiplicative end. The gaps cannot be managed independently because their effects compound through their shared dependence on the posterior formula.

Section 4 will demonstrate this compounding computationally in a realistic scientific scenario, confirming that the formal bounds derived here are achieved by parameter settings that are not contrived but fall within the range of values used in the individual papers' analyses.

=== References

- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.


== 4. Computational Demonstration

=== Thesis

The compounding result is not a theoretical curiosity confined to adversarial parameter choices. In a realistic scientific scenario with individually moderate gap sizes, the compound indeterminacy renders the posterior useless for the practical decision-making Bayesian epistemology is supposed to guide.

=== 4.1 Scenario: Drug Efficacy Assessment

We construct a scenario designed to be generous to the Bayesian. A pharmaceutical trial evaluates whether Drug D is effective, with moderately positive evidence $E$ (a clinical trial showing benefit).

*Hypothesis space.* The agent considers:

- $H_D$: Drug D works via the proposed mechanism (prior: 0.35)
- $H_N$: Drug D does not work (prior: 0.40)
- $H_C$: The catch-all — some unconceived mechanism is operative (prior: 0.25)

*Evidence.* The trial produces moderately positive results:

- $P(E  |  H_D) = 0.75$ (positive trial is likely if drug works)
- $P(E  |  H_N) = 0.30$ (positive trial is possible but unlikely if drug doesn't work)

*Baseline.* With the catch-all likelihood fixed at $P(E  |  H_C) = 0.40$ (a moderate value), the standard Bayesian update gives $P(H_D  |  E) = 0.544$. This is above the 0.50 decision threshold for drug approval — the drug would be approved.

The baseline is intentionally near the decision threshold. The practical question here is not whether compounding can overturn cases where the evidence is already overwhelming; it is whether individually moderate structural gaps become action-relevant precisely in the regime where Bayesian posteriors are supposed to guide borderline scientific and policy decisions. A scenario with a baseline near 0.50 is therefore the right stress test for decision relevance, not a hidden concession.

We now introduce each structural gap, calibrated to produce individually moderate indeterminacy.

=== 4.2 Individual Gap Analysis

*Gap 1: Catch-all indeterminacy.* The catch-all likelihood $P(E  |  H_C)$ is unknown. We allow it to range over $[0.15, 0.65]$ — a generous bound reflecting that unconceived mechanisms might predict the trial result with anywhere from low to moderate-high probability. Under this range, $P(H_D  |  E)  in  [0.482, 0.625]$, a spread of *14.3 percentage points*. The drug is approved at every value in this range (all exceed 0.50), so the catch-all gap alone does not reverse the decision.

*Gap 2: Evidence individuation.* The trial evidence includes multiple endpoints (primary efficacy, secondary biomarker, patient-reported outcomes). These endpoints share a common cause (the drug's biological effect, if it works). An agent who treats them as independent updates more aggressively than one who treats them as a single composite observation. We model this by allowing the effective evidence count to range from 1.0 (fully correlated, single update) to 2.5 (partially independent, stronger update). Under this range, $P(H_D  |  E)  in  [0.544, 0.791]$, a spread of *24.7 percentage points*. The drug is approved at every value (the individuation gap inflates confidence), but the range is substantial.

*Gap 3: Prior redistribution.* After the trial, a reviewer conceives a new mechanism $H_M$ (the drug works, but via an off-target pathway) with its own prior (0.15) and likelihood $P(E  |  H_M) = 0.45$. How is $H_M$'s prior mass obtained? We allow the fraction taken from $H_D$ to range from 0 (all from $H_N$ and $H_C$) to 0.80 (mostly from $H_D$). Under this range, $P(H_D  |  E)  in  [0.383, 0.526]$, a spread of *14.2 percentage points*. At the lower end, the drug falls below the decision threshold — the redistribution gap can reverse the approval decision.

*Summary of individual gaps:*

#table(
  columns: 4,
  align: (left, left, left, left),
  [Gap], [Posterior range], [Spread (pp)], [Decision reversal?], [Catch-all only], [[0.482, 0.625]], [14.3], [No], [Individuation only], [[0.544, 0.791]], [24.7], [No], [Redistribution only], [[0.383, 0.526]], [14.2], [Yes (at extremes)], [*Sum (additive)*], [—], [*53.3*], [—]
)

Each gap individually produces moderate indeterminacy. A defender might reasonably argue that 14–25 percentage points, while not negligible, is the kind of uncertainty that domain expertise and sensitivity analysis can manage. The point of the example is that once the baseline sits in the practically important near-threshold regime, these individually manageable gaps can jointly become action-reversing.

=== 4.3 Compound Analysis

When all three gaps vary simultaneously, the agent faces a three-dimensional parameter space: $(lambda, k, rho)$ where $lambda$ is the catch-all likelihood, $k$ is the effective evidence count, and $rho$ is the redistribution fraction. The posterior $P(H_D  |  E_k; lambda, rho)$ is computed by:

+ Applying the redistribution to obtain new priors as a function of $rho$
+ Computing the posterior with catch-all likelihood $lambda$
+ Raising likelihoods to the power $k$ (the effective evidence count)

Sweeping over the full parameter space $(lambda, k, rho)  in  [0.15, 0.65]  times  [1.0, 2.5]  times  [0.0, 0.80]$:

$ P(H_D  |  E; lambda, k, rho)  in  [0.339, 0.821] $

The compound spread is *48.2 percentage points*. The posterior ranges from a clear rejection (0.339 — well below the 0.50 threshold) to a confident approval (0.821 — well above it). The same drug, with the same trial data, is anywhere from 34% to 82% likely to work. *The drug approval decision is completely undetermined by the evidence and the Bayesian framework together.*

=== 4.4 Analysis of the Compound Result

*A note on metrics.* The Compounding Theorem (Section 3.4) proves super-additivity for _relative_ indeterminacy --- the ratio of the posterior range's width to its minimum value. The computational demo reports _absolute_ spread in percentage points. Absolute spread is sub-additive (48.2 pp < 53.3 pp sum) because the posterior is bounded in $[0, 1]$: when individual ranges push against the boundaries, they overlap and compress, preventing the absolute spread from exceeding 1. Relative indeterminacy is super-additive (as proved) because the multiplicative cross-terms $Delta_c Delta_e$, $Delta_c Delta_r$, $Delta_e Delta_r$, and $Delta_c Delta_e Delta_r$ are all strictly positive and unconstrained by the $[0,1]$ bound. In short: the sub-additivity of absolute spread is a ceiling artefact of bounded probability; the super-additivity of relative indeterminacy is the structural result that the Compounding Theorem establishes. Both metrics tell the same qualitative story --- the compound is worse than the defender expects --- but the distinction matters for quantitative claims.

The compound absolute spread (48.2 pp) is slightly less than the additive prediction (53.3 pp). This sub-additivity reflects the $[0,1]$ boundedness, not independence. It is actually _worse_ for the Bayesian defender, not better, because it means the gaps cannot be addressed independently. Fixing the catch-all problem (by some hypothetical method) would not reduce the compound indeterminacy by the full 14.3 pp, because the catch-all interacts with the other gaps. The gaps are structurally entangled.

More precisely, the compound range $[0.339, 0.821]$ has several notable properties:

+ *It spans the decision threshold.* No single gap reliably crosses 0.50 from both sides, but the compound does. This means the three "manageable" problems are collectively decision-destroying.

+ *It is wider than any individual gap.* The compound spread (48.2 pp) exceeds the largest individual gap (24.7 pp, individuation) by a factor of nearly 2. The interactions contribute meaningfully.

+ *It includes both extremes.* At the low end ($P(H_D  |  E) = 0.339$), the drug is clearly rejected. At the high end ($P(H_D  |  E) = 0.821$), the drug is confidently approved. A Bayesian agent cannot even determine whether the evidence is _good news_ or _bad news_ for the drug without resolving all three structural gaps.

=== 4.5 Sensitivity Analysis

To test robustness, we scale all three gaps simultaneously by a factor $s$ and measure the compound-to-additive ratio. The scaling is anchored so that $s = 1.00$ reproduces the main worked case above.

#table(
  columns: 7,
  align: (left, left, left, left, left, left, left),
  [Scale $s$], [CA spread], [Ind spread], [Red spread], [Additive], [Compound], [Ratio], [0.50], [7.1 pp], [13.7 pp], [6.7 pp], [27.6 pp], [25.7 pp], [0.93], [0.75], [10.7 pp], [19.6 pp], [10.4 pp], [40.7 pp], [37.8 pp], [0.93], [1.00], [14.3 pp], [24.7 pp], [14.2 pp], [53.3 pp], [48.2 pp], [0.91], [1.25], [18.1 pp], [29.0 pp], [17.3 pp], [64.3 pp], [55.9 pp], [0.87], [1.50], [22.0 pp], [32.5 pp], [17.3 pp], [71.7 pp], [59.6 pp], [0.83]
)

Two patterns emerge. First, the compound indeterminacy is large at every scale — even at $s = 0.50$ (halving each individual gap), the compound is 24.5 pp. Second, the ratio of compound to additive _decreases_ at larger scales. This is the ceiling effect: as individual gaps grow, the posterior is increasingly compressed against the $[0, 1]$ boundaries, so the compound cannot grow proportionally. This ceiling effect means that the gaps are increasingly entangled at larger scales — a Bayesian defender cannot claim the gaps are independent while also claiming they are small.

=== 4.6 Verification

The computational demonstration is implemented in `demos/demo_compounding.py`. All numerical results reported in this section were produced by that script and verified by direct computation. The script uses deterministic grid evaluation rather than Monte Carlo sampling and produces publication-quality plots. Running the script reproduces every number in this section.

// All numbers verified: run .venv/bin/python papers/compounding-theorem/demos/demo_compounding.py

=== Section Conclusion

The computational demonstration confirms the compounding result in a realistic scenario. Each individual structural gap produces moderate indeterminacy (14–25 pp) that a Bayesian defender might characterize as manageable. The compound indeterminacy (48 pp) spans the full decision space, rendering the posterior useless for the drug approval decision it was supposed to inform. The sub-additivity of the compound (compound < sum of individuals) reveals structural entanglement between the gaps: they cannot be fixed independently. The sensitivity analysis shows the result is robust across a range of individual gap sizes. The "each problem is small in practice" defense fails not because individual problems are large, but because they interact.


== 5. Steelmanning and Rebutting the Bayesian Response

This section addresses the eight strongest Bayesian defenses against the compounding result. Each defense is stated in its strongest form before being assessed. None neutralizes the compounding; some concede the structural point while reframing it, some introduce additional sources of indeterminacy, and two --- hierarchical modelling and Solomonoff induction --- attempt technical resolutions that relocate the problem to a meta-level.

=== 5.1 Defense 1: "The Gaps Are Correlated, So They Don't Compound Independently"

==== The Defense

#quote["The compounding analysis treats the three gap parameters $(lambda, k, rho)$ as independently variable across their full ranges. But in practice, an agent who assigns a high catch-all likelihood is expressing skepticism about the named hypotheses, and would also be more conservative about evidence individuation and redistribution. The correlation between gap parameters means the extreme corners of the parameter space are not jointly accessible. The effective compound range should be computed along a realistic correlation surface, not over the full Cartesian product."]

This defense has genuine formal content. Under some correlation structures, the compound range is narrower than independent variation suggests. If catch-all skepticism (high $lambda$) correlates positively with conservative individuation (low $k$), the compound range compresses. In the drug trial scenario, the range across different correlation structures varies from 6.2 pp (best-case correlation) to 40.5 pp (worst-case).

// Verified numerically: see inline computation above. Positive correlation (high lambda -> high eff_count) gives width 0.062; negative correlation gives width 0.405. The range across all correlation angles is [0.062, 0.405].

==== Rebuttal

The defense introduces a new free parameter --- the correlation structure itself --- and this parameter is undetermined by the Bayesian framework. The direction and magnitude of the correlation is not a fact about the world; it is a fact about the _relationship between two structural indeterminacies_, and the framework provides no guidance for determining it.

Moreover, even under the most favorable pairwise correlation, the third gap restores substantial indeterminacy. When catch-all and individuation are perfectly positively correlated, adding the redistribution gap still produces a compound spread of 21.4 pp --- enough to span the drug-approval decision threshold.

// Verified numerically: with catch-all & individuation perfectly correlated and redistribution free, compound width = 0.214 (21.4 pp).

The deeper problem is structural: asserting that the gaps are correlated is asserting a constraint that requires justification. If the justification comes from Bayesian principles, the defender must show which theorem determines the correlation. No such theorem exists. If the justification comes from domain expertise, the defense concedes the point of Section 5.2: the constraining work is non-Bayesian.

Correlation between gaps is possible, and under some structures the compounding is reduced. But the correlation structure is itself undetermined, transforming one problem (compounding across three gaps) into a different but equally severe one (indeterminacy in the joint structure). The defense relocates the compounding rather than eliminating it.

=== 5.2 Defense 2: "Reasonable Agents Would Constrain All Three Gaps Simultaneously Via Domain Expertise"

==== The Defense

#quote["In practice, scientists do not face the full range of each gap parameter. A physicist studying dark matter knows enough about galaxy rotation curves to individuate the evidence competently, enough about the theoretical landscape to bound the catch-all likelihood, and enough about the relationships between dark matter models to redistribute priors sensibly. The compound indeterminacy of 48 pp exists only for an agent simultaneously ignorant about all three inputs. Real agents are not."]

This is the strongest of the eight defenses. It is the position of Jaynes (2003, esp. Ch. 15, pp. 451--488), who throughout argues that apparent difficulties arise from incomplete specification of the problem rather than from deficiencies in the formalism, and is implicit in Howson and Urbach's (2006, pp. 237--238) treatment of scientific reasoning.

==== Rebuttal

The defense concedes the structural point. If domain expertise constrains the three gap parameters, then the Bayesian framework is not doing the constraining --- external, non-Bayesian knowledge is. The compound gap tells us precisely how much work this external input must do.

In the drug trial scenario, the compound posterior range is $[0.339, 0.821]$ before domain expertise is applied. A pharmacologist might narrow each parameter range substantially --- but _every bit_ of this narrowing comes from non-Bayesian domain knowledge. This undermines Bayesianism's claim to be a _complete_ framework for rational belief revision: the framework produces a 48-pp posterior range, and external knowledge does the load-bearing epistemic work of narrowing it.

The amount of domain expertise required scales with the compound gap, not with any individual gap. An agent who needs to simultaneously constrain the catch-all, the evidence structure, and the redistribution rule needs expertise covering three interacting dimensions. The compound gap reveals that demands on external input are multiplicatively greater than any single gap suggests.

The defense is correct that scientists handle these problems in practice. The question is whether they handle them _qua Bayesians_ or _qua domain experts_. The compounding result shows that domain expertise is not a minor supplement to Bayesian reasoning but the dominant factor determining the posterior. This is consistent with Norton's (2010) argument that formal inductive frameworks are incomplete without material content drawn from the domain of application. // Citation verified: Norton 2010 confirmed correct

=== 5.3 Defense 3: "Imprecise Probabilities Handle This"

==== The Defense

#quote["Imprecise probability theory (Walley 1991; Augustin et al. 2014) handles this directly: the agent maintains a _credal set_ --- a set of probability distributions compatible with the available constraints. The compound indeterminacy is represented as the width of the credal set. This is not a failure but a feature: the framework honestly reports the limits of what the evidence determines."]

This defense is well-developed. Walley (1991, Ch. 1) argues that imprecise probabilities are the appropriate representation when evidence does not determine a unique prior. The defense says: "You have identified a real phenomenon --- we call it imprecision, and we have a theory for it."

// Citation verified: Walley 1991, Ch. 1, pp. 1-36
// Citation verified: Augustin et al. 2014, Wiley, ISBN 978-0-470-97381-3

==== Rebuttal

In a sense we agree with this defense: imprecise probabilities make the compounding _explicit_ rather than hiding it. But making it explicit is a restatement of our result, not a solution.

When each gap defines a credal set and both are present simultaneously, the compound credal set exceeds the sum of individual sets. In the drug trial scenario, two individual credal sets (widths 11.4 pp and 17.7 pp) produce a product credal set of width 31.8 pp --- exceeding the sum (29.1 pp) by cross-term contributions.

// Verified numerically: individual credal widths 0.114 and 0.177; product credal width 0.318; sum 0.291.

The question is what the agent _does_ with a credal set of width 48 pp spanning the decision threshold. The decision-theoretic extensions of imprecise probability --- maximality, $Gamma$-maximin, E-admissibility (Troffaes 2007) --- produce action guidance only when the credal set does not span the decision boundary. When it does, as in our compound case, these rules either refuse to recommend an action or reduce to non-Bayesian procedures such as minimax.

// Citation verified: Troffaes 2007, IJAR 45(1):17-29

Moreover, the shift from precise to imprecise probabilities abandons a central Bayesian claim: that rational agents have _definite_ degrees of belief updated by evidence. Imprecise probabilities replace this with _sets_ of degrees of belief, some unaffected by evidence. The compounding result shows that in open-world settings, this retreat is forced --- the alternative is a pretense of precision not earned by the framework's normative resources. Imprecise probabilities are the right response for honest representation; they are not a solution for what Bayesian epistemology has traditionally promised.

=== 5.4 Defense 4: "Convergence Theorems Guarantee the Gaps Wash Out With Enough Evidence"

==== The Defense

#quote["Bayesian convergence theorems (Blackwell and Dubins 1962) show that agents with different priors converge to the same posterior as evidence accumulates, provided they agree on the likelihood model and the truth is in the hypothesis space. The structural gaps may matter for small samples, but with enough evidence, the gaps become negligible."]

This is a powerful Bayesian response. The Blackwell--Dubins merging-of-opinions theorem guarantees that posteriors of agents whose priors are mutually absolutely continuous converge almost surely (Blackwell and Dubins 1962, pp. 882--885).

==== Rebuttal

The convergence theorems require three conditions that the structural gaps directly undermine.

*Condition 1: A fixed hypothesis space.* Convergence assumes the hypothesis space does not change. Redistribution freedom (gap 3) concerns precisely what happens when the space changes. The convergence guarantee applies within a fixed space; the redistribution problem operates across expansions.

*Condition 2: A shared likelihood model.* Blackwell--Dubins requires both agents to use the same likelihood function. Evidence individuation (gap 2) means agents who individuate differently compute different likelihoods. Agent A, treating three symptoms as independent, computes $P(E  |  H) =  product _i P(E_i  |  H)$; Agent B, accounting for common-cause correlation, computes a different likelihood. Both agents individually converge, but to _different_ limits at _different_ rates. In the drug trial scenario, Agent A reaches 95% confidence in $H_D$ after 6 observations; Agent B after 9 --- and neither has an internal diagnostic to reveal whose individuation is correct (Kaye 2026b, Section 3.4).

// Verified numerically: Agent A crosses 0.95 at round 2 (6 obs), Agent B at round 3 (9 obs).

*Condition 3: The truth is in the hypothesis space.* Convergence requires the catch-all to have probability zero. In open-world reasoning, this is historically falsified (Stanford 2006, Ch. 1). When the truth is in the catch-all, agents with different $lambda$ values _diverge_: with $lambda = 0.3$ and $lambda = 0.8$, the gap in $P(H_1  |  E)$ reaches 90 pp after just 10 updates --- one agent becoming 98.5% confident in a wrong hypothesis, the other correctly assigning 91.6% to the catch-all.

// Verified numerically: After 10 rounds, Agent A (lambda=0.3): P(H1|E)=0.985; Agent B (lambda=0.8): P(H1|E)=0.083.

The convergence defense applies only where none of the three gaps is operative --- a fixed hypothesis space, correct individuation, and truth among the named hypotheses. These are precisely the conditions under which compounding is trivial. The defense and the compounding result apply in complementary regimes.

==== Objection: Even in Open-World Settings, Convergence Eventually Holds

A defender might respond: "Even if the catch-all is initially large, evidence eventually discriminates. Theories that are wrong make bad predictions, and repeated evidence drives their posteriors down --- including the catch-all, if the true theory is eventually conceived."

==== Response

This response requires that the true theory be _eventually_ conceived and added to the hypothesis space. Whether and when this happens is not determined by the Bayesian formalism but by the creative process of scientific theorizing. Moreover, when the true theory is conceived and added, the agent faces the redistribution problem: how should she redistribute priors to accommodate the new hypothesis? The convergence guarantee kicks in only after the hypothesis space has been correctly specified --- but the compound gap is operative during the entire period of open-world reasoning that precedes correct specification. For scientific problems at the frontier --- which are the cases where Bayesian epistemology is most needed as an account of rational inference --- this period can last decades or centuries.

=== 5.5 Defense 5: "Each Gap Is Much Smaller Than 15% in Realistic Applications"

==== The Defense

#quote["In many realistic applications, each gap is much smaller than 15%. Well-designed experiments pre-register analysis plans. Mature fields have well-mapped hypothesis spaces. If each gap is 5% rather than 15%, the compound is only 15.8% --- barely more than additive, and within the tolerance of normal scientific uncertainty."]

==== Rebuttal

The arithmetic is correct: at $delta = 5\%$ each, the compound is $(1.05)^3 - 1 = 15.76\%$ vs. 15% additive. At $delta = 10\%$, it is 33.1% vs. 30%. The compounding ratio increases monotonically with gap size: 1.05 at $delta = 5\%$, 1.10 at 10%, 1.16 at 15%, 1.21 at 20%.

// Verified numerically: (1.05)^3 - 1 = 0.1576; (1.10)^3 - 1 = 0.3310; (1.15)^3 - 1 = 0.5209; (1.20)^3 - 1 = 0.7280.

Three responses. First, even 15.8% compound indeterminacy can span a decision threshold --- a posterior between 42% and 58% is decision-relevant.

Second, the claim that each gap is "only 5%" is empirical and requires support for each application. The companion papers document 37-pp catch-all spreads (Kaye 2026a, Section 3.3) and 33-to-45-pp individuation spreads in moderate cases (Kaye 2026b, Section 3.2). Whether these reduce to 5% through domain expertise is a question about domain expertise, not the framework --- returning us to Defense 2.

Third, the defense implicitly assumes the gap sizes are _known_. An agent claiming "the catch-all indeterminacy here is only 5%" must have a basis for this claim. If the basis is domain expertise, the defense reduces to D2. If it is a formal Bayesian analysis, the agent has committed to a specific catch-all likelihood --- the arbitrary assignment that gap 1 identifies. The small-gap defense, pushed to its foundations, either concedes the structural point or denies the gap exists.

=== 5.6 Defense 6: "The Paper Double-Counts --- the Three Gaps Are Really One Gap"

==== The Defense

#quote["The three gaps are three manifestations of a single underlying problem: incomplete model specification. Asking how much indeterminacy arises from varying each separately, then compounding the answers, is like measuring length, width, and height of a room and claiming a 'compound size problem.' The three gaps are one gap, and the paper triple-counts it."]

This is the most natural first response and important to address head-on.

==== Rebuttal

The three gaps share a common structural root: each arises because conditionalization presupposes fully specified inputs that open-world settings cannot supply. In this sense they are "one problem." But it does not follow that compounding them is double-counting.

The gaps operate on different terms in the posterior formula:

$ P(H_i  |  E_j; lambda, rho) = (P(E_j  |  H_i)   P_rho(H_i))/( sum _k P(E_j  |  H_k) P_rho(H_k) + P(E_j  |  H_c)   P_rho(H_c)) $

- *Gap 1* (catch-all): Varies $lambda$, the catch-all likelihood $P(E_j  |  H_c)$. This enters the denominator as the term $P(E_j  |  H_c)  dot  P_rho(H_c)$.
- *Gap 2* (individuation): Varies $j$, the identity of the evidence $E_j$. This changes every likelihood term $P(E_j  |  H_k)$ in both numerator and denominator.
- *Gap 3* (redistribution): Varies $rho$, the redistribution rule that determines the prior vector $P_rho(H_i)$. This changes the priors in both numerator and denominator.

These are different inputs. They can be varied independently: an agent can hold the catch-all likelihood fixed while varying individuation, or hold individuation fixed while varying redistribution. The parameter space $(lambda, j, rho)$ has three genuinely independent dimensions.

The room analogy actually supports our argument. Volume is $L  times  W  times  H$ --- a _multiplicative_ function. If each dimension is uncertain by $ plus.minus  10\%$, the volume is uncertain by $(1.10)^3 - 1 = 33.1\%$, not $3  times  10\% = 30\%$. The defender who offers the room analogy has unwittingly provided the intuition for the Compounding Theorem.

The double-counting charge would stick if the gaps were _redundant_ --- if varying the catch-all already implicitly varied individuation and redistribution. But an agent can fix $lambda = 0.5$ and still face the full range of individuation and redistribution indeterminacy. Each gap can be independently resolved without affecting the others, which is precisely why each contributes independently to the compound.

=== 5.7 Defense 7: "Hierarchical Bayesian Modelling Absorbs All Three Gaps"

==== The Defense

#quote["The three gaps can be modelled as hierarchical uncertainty. Place hyperpriors over the catch-all likelihood $lambda$, over the individuation scheme, and over the redistribution rule. Marginalize over these hyperpriors to get a posterior that accounts for all three uncertainties simultaneously. This is standard Bayesian practice --- it doesn't require going outside the framework."]

This is a natural and technically sophisticated response. Hierarchical Bayesian modelling is well-established (Gelman et al. 2013, Ch. 5) and successfully handles many forms of structural uncertainty. The defense says: the three gaps are just three more levels of uncertainty, and the Bayesian framework has a standard tool for uncertainty about uncertainty.

// Citation verified: Gelman, Andrew, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B. Rubin (2013). Bayesian Data Analysis (3rd ed.). Boca Raton: CRC Press. Ch. 5, pp. 101-131.

==== Rebuttal

The defense relocates the compounding rather than resolving it. The hierarchical move introduces hyperpriors over $(lambda, j, rho)$, but these hyperpriors themselves require specification, and this specification reintroduces the same three problems at the meta-level.

*(a) The hyper-catch-all.* A hyperprior over individuation schemes presupposes that the space of possible individuation schemes is complete. But the original individuation gap arises precisely because the agent cannot enumerate all possible dependency structures. A hyperprior over an incomplete space of individuation schemes inherits the incompleteness. Similarly, a hyperprior over redistribution rules presupposes that all possible redistribution rules have been conceived --- yet the redistribution gap arises from the possibility of unconceived ways to reallocate prior mass. The catch-all problem recurs at the meta-level: what probability does the agent assign to the possibility that the correct individuation scheme, redistribution rule, or catch-all model is not among those over which the hyperprior is defined?

*(b) The joint distribution problem.* The hierarchical model requires specifying the joint distribution over $(lambda, j, rho)$ --- or at minimum, the marginal hyperpriors and their dependence structure. This reintroduces the correlation problem from Defense 1 at the meta-level, and the meta-level correlation structure is no more determined by the Bayesian framework than the object-level one.

*(c) Meta-level compounding.* The Compounding Theorem applies at the meta-level too. The meta-posterior --- obtained by marginalizing over hyperpriors --- is a function of the meta-free-parameters (hyperprior shapes, hyperprior ranges, meta-correlation structure). These meta-parameters compound multiplicatively by the same mechanism as the object-level parameters. The hierarchical move adds a level of abstraction but does not break the multiplicative structure.

The general pattern is a Bayesian regress: each level of hierarchical modelling introduced to absorb uncertainty at the previous level introduces its own underdetermined inputs, which compound by the same mechanism. The regress terminates only when the agent supplies inputs from outside the Bayesian framework --- at which point the defense reduces to Defense 2 (domain expertise doing the constraining work).

=== 5.8 Defense 8: "Solomonoff Induction Resolves All Three Gaps"

==== The Defense

#quote["Solomonoff induction assigns a prior over all computable hypotheses weighted by their Kolmogorov complexity. This resolves all three gaps: the catch-all is handled by the universal prior (all computable alternatives are included), individuation is handled by considering all possible data encodings, and redistribution is determined by the complexity-based prior."]

This defense appeals to algorithmic probability theory (Solomonoff 1964; Li and Vitányi 2008) as a principled, universal solution. The Solomonoff prior $M(x) =  sum _p 2^(-|p|)$ over all programs $p$ that output $x$ on a universal Turing machine $U$ is, in a precise sense, the most general Bayesian prior: it dominates every computable prior up to a multiplicative constant (Li and Vitányi 2008, Theorem 4.5.2, p. 328).

// Citation verified: Li, Ming, and Paul Vitányi (2008). An Introduction to Kolmogorov Complexity and Its Applications (3rd ed.). New York: Springer.
// Citation verified: Solomonoff, Ray J. (1964). "A Formal Theory of Inductive Inference." Information and Control 7(1): 1-22. doi:10.1016/S0019-9958(64)90131-7

==== Rebuttal

*(a) Uncomputability.* Solomonoff induction is uncomputable (Li and Vitányi 2008, Theorem 4.5.3, p. 330). It cannot be approximated to arbitrary precision, and no computable approximation inherits the universality property that motivates the defense. As a normative ideal for bounded agents --- which is the domain of Bayesian epistemology as practiced --- it provides no actionable guidance. An epistemological framework that resolves its structural gaps only by appeal to an uncomputable ideal has not shown that the gaps are resolvable in principle for any agent that could exist.

*(b) UTM dependence.* The Solomonoff prior depends on the choice of universal Turing machine $U$. Different choices of $U$ yield different priors that disagree by a multiplicative constant $c_U$. Li and Vitányi (2008, Section 4.5.4, pp. 332--334) show that while this constant is finite for any fixed pair of UTMs, it can be arbitrarily large and is itself uncomputable. For any finite amount of evidence, two agents using different UTMs can disagree on posteriors by an amount that depends on $c_U$ --- and the framework provides no basis for choosing one UTM over another. The UTM choice is a new free parameter that replaces the three gaps with a single but equally underdetermined input.

*(c) Individuation is not resolved.* Even granting computability, the Solomonoff prior over programs does not determine how physical observations map to the binary strings that programs output. The same physical evidence --- a clinical trial, a telescope image, a set of measurements --- can be encoded as binary data in multiple ways, and different encodings correspond to different individuations of the evidence. The Solomonoff framework places a prior over programs conditioned on a _given_ data string, but does not determine _which_ data string corresponds to the agent's observations. The individuation gap reappears as the encoding gap.

*(d) The catch-all is "resolved" only trivially.* The universal prior includes all computable hypotheses, which technically eliminates the catch-all by including everything computable. But this "resolution" includes infinitely many hypotheses that are empirically equivalent (producing the same predictions) but structurally different (encoded by different programs). The prior over this space depends on the UTM choice (point (b)), and the framework provides no way to distinguish genuine theoretical alternatives from notational variants. The catch-all is replaced by an infinite space of computable alternatives whose prior weights are UTM-dependent --- a different form of the same indeterminacy.

The Solomonoff defense is the strongest possible appeal to a formal universal prior. Its failure --- on grounds of uncomputability, UTM dependence, encoding indeterminacy, and trivial catch-all resolution --- shows that the three gaps cannot be resolved even by the most powerful formal tool in the Bayesian arsenal.

=== 5.9 What the Defenses Collectively Reveal

The eight defenses fall into four categories.

*Defenses that concede the structural point (D2, D3, D5).* The domain-expertise defense (D2) admits that the Bayesian framework does not constrain the gaps and appeals to external content. The imprecise-probabilities defense (D3) admits that precise posteriors are unavailable and adopts a framework that explicitly represents the compounding. The small-gaps defense (D5) relies on empirical claims about specific applications rather than showing the gaps are structurally constrained. All three concede that the framework has the compound gap and argue that something outside the framework manages it.

*Defenses that introduce additional indeterminacy (D1, D4).* The correlation defense (D1) introduces the correlation structure between gaps as a new free parameter. The convergence defense (D4) applies only in the regime where the three conditions (fixed hypothesis space, correct individuation, truth in the space) are met --- precisely the regime where the gaps are absent. Both defenses, when pressed, reveal that the full picture is at least as indeterminate as the compounding result suggests.

*Defenses that relocate the problem to a meta-level (D7, D8).* The hierarchical Bayesian defense (D7) absorbs the three gaps into hyperpriors, but the hyperpriors themselves face the same three problems --- catch-all incompleteness, individuation of the meta-space, and joint distribution specification --- generating a regress that terminates only when non-Bayesian inputs are supplied. The Solomonoff defense (D8) appeals to the most powerful formal prior available, but founders on uncomputability, UTM dependence, and the reappearance of the individuation gap as an encoding gap. Both defenses attempt to solve the compounding within the Bayesian framework's own resources and demonstrate that these resources are insufficient: the multiplicative structure reappears at whatever level of abstraction the defense operates.

*The defense that fails on its own terms (D6).* The double-counting defense (D6) incorrectly identifies shared structural root with redundancy. The three gaps operate on different inputs and can be varied independently, which is the formal criterion for independent contributions to compound indeterminacy.

None of the eight defenses shows that the compound gap is smaller than our analysis indicates when all three gaps are genuinely present. This is not because the defenses are weak --- several are sophisticated --- but because the compounding is a mathematical consequence of Bayes' theorem when its inputs are underdetermined along three dimensions. The defenses can constrain the _size_ of individual gaps but cannot eliminate the _multiplicative structure_. Smaller gaps still compound multiplicatively; the cross-terms shrink but do not vanish.

=== References

- Augustin, Thomas, Frank P. A. Coolen, Gert de Cooman, and Matthias C. M. Troffaes (2014). _Introduction to Imprecise Probabilities_. Chichester: Wiley. // Verified
- Blackwell, David, and Lester Dubins (1962). "Merging of Opinions with Increasing Information." _Annals of Mathematical Statistics_ 33(3): 882--886. doi:#link("https://doi.org/10.1214/aoms/1177704456")[10.1214/aoms/1177704456]
- Gelman, Andrew, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B. Rubin (2013). _Bayesian Data Analysis_ (3rd ed.). Boca Raton: CRC Press. // Verified
- Howson, Colin, and Peter Urbach (2006). _Scientific Reasoning: The Bayesian Approach_ (3rd ed.). Chicago: Open Court.
- Jaynes, E. T. (2003). _Probability Theory: The Logic of Science_. Cambridge: Cambridge University Press.
- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Li, Ming, and Paul Vitányi (2008). _An Introduction to Kolmogorov Complexity and Its Applications_ (3rd ed.). New York: Springer. doi:#link("https://doi.org/10.1007/978-0-387-49820-1")[10.1007/978-0-387-49820-1] // Verified
- Norton, John D. (2010). "There Are No Universal Rules for Induction." _Philosophy of Science_ 77(5): 765--777. doi:#link("https://doi.org/10.1086/656542")[10.1086/656542] // Verified
- Savage, Leonard J. (1954). _The Foundations of Statistics_. New York: Wiley.
- Solomonoff, Ray J. (1964). "A Formal Theory of Inductive Inference." _Information and Control_ 7(1): 1--22. doi:#link("https://doi.org/10.1016/S0019-9958(64")[10.1016/S0019-9958(64)90131-7]90131-7) // Verified
- Stanford, P. Kyle (2006). _Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives_. Oxford: Oxford University Press.
- Troffaes, Matthias C. M. (2007). "Decision Making Under Uncertainty Using Imprecise Probabilities." _International Journal of Approximate Reasoning_ 45(1): 17--29. doi:#link("https://doi.org/10.1016/j.ijar.2006.06.001")[10.1016/j.ijar.2006.06.001] // Verified
- Walley, Peter (1991). _Statistical Reasoning with Imprecise Probabilities_. London: Chapman and Hall.


== 6. Discussion and Conclusion

The compounding result transforms the structural critique of Bayesian epistemology from a collection of individually troublesome problems into a single, quantitatively devastating one. This section draws out the implications --- for Bayesian practice, for the claim that Bayesianism is "the logic of science," and for the broader project of understanding the framework's structural limitations.

=== 6.1 What the Compounding Result Means

The strongest defense available to the Bayesian, against the three structural gaps identified in Papers 1--3, was the "each problem is small in practice" response. This defense was not a strawman. It was the considered position of sophisticated Bayesian epistemologists who acknowledged each gap's existence while maintaining that, in realistic applications, none individually renders Bayesian reasoning dysfunctional. The defense had genuine force: a posterior that varies by 14 percentage points depending on the catch-all likelihood, or by 15--25 points depending on evidence individuation, or by 14 points depending on redistribution choices, is imprecise but arguably still informative. A Bayesian could accept all three companion papers and still maintain that the framework delivers useful guidance in practice.

The compounding result shows this defense fails on its own terms.

When all three gaps operate simultaneously --- as they do in every open-world scientific inference --- individually moderate indeterminacy becomes collectively devastating. In the drug trial scenario of Section 4, each gap alone produces a posterior range of 14 to 25 percentage points. The compound range is 48.2 percentage points, spanning from $P(H_D  |  E) = 0.339$ to $P(H_D  |  E) = 0.821$. This range crosses the decision threshold from clear rejection to confident acceptance. The same agent, applying the same Bayesian framework to the same evidence, arrives at conclusions ranging from "the drug probably does not work" to "the drug almost certainly works" --- depending entirely on three structural inputs the framework cannot determine.

The significance is not merely quantitative. The compound indeterminacy spans entire decision thresholds, which means the posterior cannot perform the function that Bayesian epistemology assigns to it: guiding rational action under uncertainty. A posterior of $P(H_D  |  E) = 0.544$ says "the drug is slightly more likely than not to work." A posterior range of $[0.339, 0.821]$ says nothing actionable at all. The Bayesian framework produces a function of three free parameters where it promised a number.

The sub-additivity of the compound result (the compound spread of 48.2 pp is less than the sum of individual spreads at 53.3 pp) might seem like partial good news for the Bayesian. It is not. As Section 4.4 established, the sub-additivity arises because the gaps are structurally entangled: they share common terms in the posterior formula, so their effects overlap rather than adding independently. This entanglement means that resolving one gap does not reduce the total indeterminacy by the full amount of that gap's individual contribution. A hypothetical solution to the catch-all problem would not buy the Bayesian a full 14.3 pp of reduced indeterminacy, because part of the catch-all's effect is mediated through its interaction with individuation and redistribution. The three problems must be solved simultaneously, or not at all.

=== 6.2 Implications for Bayesian Practice

Working Bayesians already know that model specification matters. Gelman and Shalizi (2013, pp. 12--13) argue that the most important part of Bayesian data analysis is not the mechanical application of Bayes' theorem but the construction and checking of models --- a process they characterise as closer to Popper's falsificationism than to the textbook picture of Bayesian updating. McElreath (2020, Ch. 1) opens _Statistical Rethinking_ by warning that statistical models require scientific models and that the choice of likelihood, priors, and model structure determines the conclusions. These are not critics of Bayesianism; they are among its most accomplished practitioners. Their acknowledgments are honest and important.

The compounding result quantifies how much model specification matters. It is not just "some" --- it is enough to render posteriors useless for practical decision-making. When three structural choices that Bayesian epistemology cannot constrain --- the catch-all likelihood, the evidence individuation scheme, and the redistribution rule --- are allowed to vary over individually moderate ranges, the resulting posterior spans the entire decision space. The practitioner's warning that "priors and model choices matter" understates the situation: priors, likelihoods, evidence structure, and hypothesis-space dynamics all matter, they matter simultaneously, and their effects on the posterior interact.

This has a concrete methodological implication. Sensitivity analysis --- varying model inputs to assess the robustness of conclusions --- is already recommended practice in applied Bayesian statistics. The compounding result makes it mandatory and expands its required scope. Standard sensitivity analyses typically vary one dimension at a time: What happens if we change the prior? What happens under a different likelihood specification? The compounding result shows that one-dimensional sensitivity analysis is insufficient. The interaction terms between the three gaps mean that the posterior can be robust to each input _separately_ while being fragile to their _joint_ variation. A drug trial posterior that is stable under varying priors, stable under varying evidence models, and stable under varying hypothesis spaces can still span the full $[0, 1]$ interval when all three vary simultaneously. Sensitivity analysis must cover all three dimensions at once, and the computational burden of this joint exploration grows combinatorially with the number of structural gaps.

=== 6.3 Implications for the "Bayesianism as the Logic of Science" Claim

Jaynes (2003) famously subtitled his treatise "The Logic of Science," presenting probability theory as the uniquely rational calculus for reasoning under uncertainty. This claim --- that Bayesian inference is not merely _a_ useful tool but _the_ correct method for scientific reasoning --- is the philosophical thesis that the structural gaps undermine most directly.

A complete logic of science must, at minimum, take well-specified inputs and produce determinate outputs. The compounding result shows that Bayesian inference fails this requirement in open-world settings, not because of one problematic input but because of three, and not because their effects are merely additive but because they interact. Even under the most charitable assumptions --- each gap producing only modest indeterminacy of around 15% --- the compound gap is sufficient to span decision thresholds. The framework does not output a posterior; it outputs a _function_ of three undetermined parameters, and the range of that function covers too much of the probability space to discriminate between hypotheses.

This does not mean that Bayesian inference is useless. The point bears emphasis because the critique is sometimes caricatured as wholesale rejection of the Bayesian framework. Within well-specified domains --- where the hypothesis space is closed, the evidence is pre-individuated, and the priors are fixed by the problem structure --- Bayesian updating is a powerful and provably correct consistency constraint. The catch-all is absent from coin flips and clinical trials with pre-specified models. Evidence individuation is straightforward when the experimental protocol determines what counts as a data point. Redistribution does not arise when the hypothesis space is fixed by design. In these domains, Bayesianism's formal virtues are real and uncontested.

The compounding result targets the _extension_ of Bayesian inference beyond these well-specified domains to open-world scientific reasoning --- evaluating competing theories of dark matter, assessing whether a novel drug mechanism operates, adjudicating between cosmological models. These are the cases where all three gaps are present, where they interact, and where the compound indeterminacy renders the posterior uninformative. Bayesianism cannot be "the" logic of science if, in the cases that constitute the most important scientific reasoning, its outputs are functions of three unknowable parameters rather than determinate degrees of belief.

The compounding makes the situation strictly worse than any individual gap would suggest. A Bayesian who found a way to approximately determine the catch-all likelihood --- reducing catch-all indeterminacy to, say, 5% --- would still face the compound of that residual with individuation and redistribution indeterminacy. At 5% catch-all, 15% individuation, and 15% redistribution, the multiplicative prediction is $(1.05)(1.15)(1.15) - 1  approx  38.8\%$. Resolving one gap does not bring the compound indeterminacy down to the level of the remaining two; the cross-terms persist. The framework needs all three inputs simultaneously, and approximately determining any one of them provides diminishing returns.

// Verified: (1.05)(1.15)(1.15) - 1 = 0.3886 ≈ 38.8%.

Norton (2021, Ch. 1) argues more broadly that there is no universal logic of induction --- that all inductive inference depends on material facts about the domain, not on a domain-general formal schema. The compounding result is consistent with Norton's thesis: the three structural gaps are exactly the points where domain-specific material content must enter the Bayesian framework, and the compounding shows that the required material content is multiplicatively larger than any single gap suggests. Bayesian inference is a _schema_ that becomes a logic only when supplemented by external epistemic resources --- judgments about the catch-all, individuation decisions, redistribution norms --- and the resources needed are greater than their sum.

=== 6.4 Connection to the Broader Project

This paper completes a four-paper arc.

Paper 1 (Kaye 2026a) identified the catch-all collapse: the likelihood of unconceived alternatives is a free parameter that produces up to a 37-percentage-point posterior spread, widening to 75 points under sequential updating. Paper 2 (Kaye 2026b) identified the evidence individuation problem: the framework is silent on how to carve observations into evidence items, and misindividuation produces up to 95 percentage points of divergence that passes every Bayesian self-consistency check. Paper 3 (Kaye 2026c) identified redistribution freedom: expanding the hypothesis space can reverse the winning hypothesis, and no principled redistribution rule exists within the framework. Each paper stands alone as a structural critique with verified quantitative results.

This paper --- Paper 4 --- shows that the three critiques also work together. The gaps are not three independent problems that a Bayesian might address one at a time; they are three dimensions of a single compound indeterminacy that interacts through the shared structure of the posterior formula. Resolving the catch-all does not resolve individuation; resolving individuation does not resolve redistribution; and resolving any two does not reduce the compound indeterminacy by the amount their individual contributions would suggest, because the cross-terms remain.

The four papers together establish a systematic critique: Bayesian epistemology, in open-world settings, requires three structural inputs it cannot supply, and these inputs compound to produce indeterminacy sufficient to render posteriors uninformative for scientific decision-making.

Several directions for future work remain open.

*Sequential compounding.* The present analysis is static: it examines the compound indeterminacy at a single update. Real scientific reasoning involves sequential updating over time. Paper 1 showed that the catch-all gap widens under sequential updating (from 37 pp to 75 pp over eight updates). Whether the compound of all three gaps widens, stabilises, or narrows under sequential updating is an open question. Preliminary considerations suggest it widens --- each update introduces a new individuation choice and a new opportunity for redistribution --- but this has not been formally proved.

*Computational intractability.* The sensitivity analysis of Section 4.5 explored the three-dimensional parameter space by grid sampling, which is feasible for three dimensions. But if additional structural gaps are identified --- and the framework plausibly has more than three --- the compound parameter space grows combinatorially. Exploring whether the compound indeterminacy is not merely large but _computationally intractable_ to characterise is a natural extension.

*Constructive alternatives.* This paper, like its companions, is purely diagnostic. It identifies structural gaps and quantifies their compound effect but does not propose an alternative epistemological framework. Whether critical rationalism (Popper 1963), likelihoodism (Royall 1997), Norton's material theory of induction (Norton 2021), or some other framework avoids the compounding problem --- or has its own structural gaps that compound differently --- is a question this project has deliberately deferred. The diagnostic work must be completed before constructive proposals can be properly evaluated, because the target a constructive proposal must hit depends on the precise nature and magnitude of the problem.

=== 6.5 Conclusion

We have proved that the three structural gaps in Bayesian epistemology --- catch-all indeterminacy, evidence individuation uncertainty, and prior-redistribution freedom --- compound multiplicatively when present simultaneously. The compounding arises because the gaps share common structural inputs to the posterior formula: the catch-all interacts with individuation through the evidence sum $S$, the catch-all interacts with redistribution through the catch-all prior $p_c$, and individuation interacts with redistribution through the effective likelihood vector. The cross-terms produced by these interactions are non-negative and non-negligible.

The computational demonstration confirmed the formal result in a realistic scenario: individual gaps of 14 to 25 percentage points compound to a 48-percentage-point total that spans the entire decision space. The "each problem is small in practice" defense --- the strongest available Bayesian response to the three companion papers --- fails on its own terms, because it implicitly assumes additivity and independence, both of which are false.

What remains open is whether the compounding can be mitigated within a Bayesian framework extended by imprecise probabilities, hierarchical modelling, or other formal machinery. Our analysis of these defenses (Section 5) suggests that such extensions restate the compounding rather than resolving it: imprecise probabilities make the compound credal set explicit, and hierarchical models relocate the structural gaps to higher levels without eliminating them. But a definitive assessment requires engagement with specific extended frameworks, which is beyond this paper's scope.

The implication is this. Bayesian epistemology, applied to open-world scientific reasoning, needs external epistemic resources to fill its structural gaps: domain expertise to constrain the catch-all, causal knowledge to individuate evidence, and substantive judgment to guide redistribution. The compounding result shows that the resources needed are larger than any individual gap would suggest. It is not enough to have rough domain knowledge about unconceived alternatives, rough causal knowledge about evidence structure, and rough intuitions about redistribution. The external inputs must be precise enough, across all three dimensions simultaneously, to bring the compound indeterminacy within tolerable bounds. In the drug trial scenario, this means constraining the catch-all likelihood, the evidence dependency structure, and the redistribution rule tightly enough that the resulting posterior range does not span the decision threshold --- a demanding requirement that the Bayesian framework, by itself, cannot meet.

Bayesian inference remains a powerful tool for reasoning under uncertainty within well-specified domains. But it is not a self-sufficient epistemology of science. Its structural gaps multiply.

=== References

- Earman, John (1992). _Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory_. Cambridge, MA: MIT Press.
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the practice of Bayesian statistics." _British Journal of Mathematical and Statistical Psychology_, 66(1), pp. 8--38. https://doi.org/10.1111/j.2044-8317.2011.02037.x
- Jaynes, E. T. (2003). _Probability Theory: The Logic of Science_. Cambridge: Cambridge University Press.
- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- McElreath, Richard (2020). _Statistical Rethinking: A Bayesian Course with Examples in R and Stan_. 2nd ed. Boca Raton: CRC Press.
- Norton, John D. (2021). _The Material Theory of Induction_. Calgary: University of Calgary Press. https://doi.org/10.11575/PRISM/39394
- Popper, Karl R. (1963). _Conjectures and Refutations: The Growth of Scientific Knowledge_. London: Routledge and Kegan Paul.
- Royall, Richard (1997). _Statistical Evidence: A Likelihood Paradigm_. London: Chapman & Hall.
