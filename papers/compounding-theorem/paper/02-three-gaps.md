## 2. The Three Gaps --- Review

This section summarises the three structural gaps in Bayesian epistemology established in Papers 1--3 of this project: catch-all indeterminacy, evidence individuation uncertainty, and prior-redistribution freedom. Each gap, in isolation, produces a quantifiable range of posterior indeterminacy. We state the key results with enough precision for the compounding analysis in Sections 3 and 4, without re-deriving the proofs.

The goal is to make the individual gap sizes concrete. The compounding argument depends on combining these gaps, and the force of that argument depends on the reader understanding that each gap is not a theoretical curiosity but a source of tens-of-percentage-points indeterminacy in realistic scenarios.

### 2.1 Catch-All Indeterminacy (Paper 1)

#### The Trilemma

Bayesian inference in open-world settings --- where the true theory may not yet have been conceived --- requires a *catch-all hypothesis* $H_c$ representing "none of the above" (Shimony 1970; Earman 1992, Ch. 1). The catch-all carries a likelihood $\lambda = P(E \mid H_c)$: the probability of the evidence given that every named theory is wrong. Kaye (2026a) argues that the Bayesian faces a trilemma regarding this likelihood:

1. **Assign $\lambda$ a definite value.** But $\lambda$ ranges over unconceived theories whose predictions are unknowable, making any definite assignment arbitrary.
2. **Leave $\lambda$ unspecified.** But then posteriors are functions of a free parameter rather than definite degrees of belief, and Bayesian epistemology's central output --- a determinate posterior --- is unavailable.
3. **Eliminate the catch-all by claiming exhaustiveness.** But this is equivalent to certainty that no unconceived alternative is true, a claim the history of science repeatedly falsifies (Stanford 2006).

Each horn is independently incompatible with Bayesian epistemology's claim to provide definite, rational degrees of belief in open-world settings.

#### The Posterior Indeterminacy Theorem

The quantitative impact of the trilemma is captured by the Posterior Indeterminacy Theorem (Kaye 2026a, Section 3.2). Consider a hypothesis space $\{H_1, \ldots, H_n, H_c\}$ with named priors $p_i = P(H_i)$, catch-all prior $p_c = P(H_c)$, named likelihoods $l_i = P(E \mid H_i)$, and catch-all likelihood $\lambda = P(E \mid H_c)$. Let $S = \sum_{j=1}^{n} p_j l_j$ denote the total evidence contributed by named hypotheses. Then:

$$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$

As $\lambda$ varies over $[0, 1]$, the posterior of each named hypothesis ranges over the interval $\bigl[\frac{p_i l_i}{S + p_c},\; \frac{p_i l_i}{S}\bigr]$, with width:

$$W(H_i) = \frac{p_i \, l_i \, p_c}{S \,(S + p_c)}$$

This width is strictly positive whenever $p_c > 0$ and $p_i l_i > 0$, and strictly increasing in $p_c$ (Kaye 2026a, Corollaries 1--2). The catch-all likelihood sits in the denominator on equal footing with $S$; it is not a correction term or a higher-order effect.

#### Magnitude: The 37-Point Spread

In a representative scenario --- three competing theories with priors $(0.45, 0.20, 0.10)$ and likelihoods $(0.6, 0.85, 0.15)$, with the catch-all prior $p_c$ varying from 0.01 to 0.50 and $\lambda$ varying over $[0, 1]$ --- the posterior of the leading hypothesis ranges from 22% to 59%, a 37-percentage-point spread (Kaye 2026a, Section 3.3). Even at a fixed catch-all prior of $p_c = 0.25$, varying $\lambda$ alone produces a 21-percentage-point spread.

<!-- Verified numerically: p_c in [0.01, 0.50] with named priors rescaled, lambda in [0,1]: min=22.4%, max=59.3%, spread=36.9pp. At fixed p_c=0.25: lambda=0 gives 59.3%, lambda=1 gives 38.3%, spread=21.0pp. -->

The difference between 22% confidence and 59% confidence is not a calibration nuance. It is the difference between "the established theory is one possibility among several" and "the established theory is the clear frontrunner." Both assessments are consistent with Bayesian rationality; they differ only in the unknowable $\lambda$.

#### Sequential Divergence: 75 Points

The indeterminacy does not wash out under sequential updating. Kaye (2026a, Section 3.8) demonstrates that two agents who share identical priors and named likelihoods, differing only in their catch-all assignment ($\lambda = 0.1$ vs. $\lambda = 0.8$), diverge to a 75-percentage-point gap after eight evidence items: one agent holds $P(H_1 \mid E) = 97\%$ while the other holds $P(H_1 \mid E) = 20\%$, with the catch-all posterior at 80%.

<!-- Verified numerically: Agent 1 (lambda=0.1): H1=97.2%, Agent 2 (lambda=0.8): H1=19.6%, gap=77.5pp. Catch-all posterior for Agent 2: 79.8%. -->

This divergence occurs because $\lambda$ enters every update. Unlike a prior, whose influence diminishes as evidence accumulates, the catch-all likelihood is a structural feature of each application of Bayes' theorem. The standard convergence theorems (Savage 1954; Edwards, Lindman, and Savage 1963) apply to agents who differ in priors but agree on likelihoods; they do not apply when agents differ in $\lambda$, which is a likelihood parameter.

#### Structural Limitation: Ratio Invariance

An honest assessment requires stating what the catch-all *cannot* do. The posterior ratio between any two named hypotheses is invariant under changes to $\lambda$:

$$\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i \, l_i}{p_j \, l_j}$$

The catch-all cannot reverse the relative ranking among named hypotheses (Kaye 2026a, Corollary 4). What it controls is absolute confidence, catch-all dominance, and calibration --- aspects that matter for practical decisions and theory acceptance, but not for pairwise comparisons among named theories.

This limitation is relevant for the compounding analysis: catch-all indeterminacy by itself shifts the *scale* of posteriors but not the *ordering* among named hypotheses. The other two gaps do affect ordering, and their interaction with catch-all indeterminacy (Section 3) is more damaging than any gap alone.

#### Summary of Gap 1

The catch-all gap produces a posterior indeterminacy of approximately 20--40 percentage points in single-update scenarios (depending on the catch-all prior), widening to approximately 75 points under sequential updating. Let $\Delta_c$ denote this indeterminacy range. For the compounding analysis, we will use moderate values of $\Delta_c$ (15--20 percentage points) to ensure the compound result is not driven by extreme assumptions about any single gap.

### 2.2 Evidence Individuation Uncertainty (Paper 2)

#### The Foundational Gap

Bayes' theorem takes evidence $E$ as input, but the framework provides no internal procedure for determining how observations should be individuated into evidence items (Kaye 2026b, Section 2). This is not a minor practical nuisance but a foundational incompleteness: whether a patient's fever, rash, and joint pain constitute one complex observation or three independent data points determines the posterior, and the framework is silent on which parsing is correct.

The problem arises because the total evidence requirement (Carnap 1950, p. 211) --- the standard constraint that a rational agent must condition on all available evidence --- is ambiguous about how evidence should be *structured*. It says "use everything" but does not say how to parse the everything. Three symptoms can be treated as three independent observations (factoring the joint likelihood), one complex observation (a single joint likelihood), or three observations with a specified dependency structure (marginalising over a latent common cause). All three approaches condition on the same raw data; they differ in the dependency model, and the posteriors differ accordingly.

The standard Bayesian responses --- "just condition on the conjunction," "use the correct joint likelihood," "determine independence empirically," "use hierarchical models" --- each either presuppose the knowledge in question or displace the problem to a higher level without resolving it (Kaye 2026b, Section 2.2). In particular, Fitelson's (2001) rigorous formalisation of confirmational independence addresses *what follows from independence* but not *how an agent determines that independence holds* --- the latter being the question the individuation problem raises.

#### The Fragility Result

The consequences of misindividuation are not merely suboptimal posteriors but arbitrarily distorted posteriors that are invisible to every standard Bayesian self-consistency check. Kaye (2026b, Section 3) proves two results:

**Unbounded Posterior Divergence.** In a common-cause model where $n$ observations are noisy copies of a single latent variable $Z$, an agent who correctly marginalises over $Z$ (Alice) obtains a log-likelihood ratio that converges to a finite constant $\log(p/q)$, while an agent who treats the observations as independent (Bob) obtains a log-likelihood ratio that grows as $O(n)$. The posterior divergence can be made arbitrarily close to 1 by increasing $n$ or using a low base rate (Kaye 2026b, Theorem, Section 3.2).

**Undetectability.** Bob's distorted posteriors satisfy the probability axioms, conditionalization, Dutch book immunity, and self-calibration under his own model. No standard Bayesian self-consistency criterion reveals the error (Kaye 2026b, Theorem, Section 3.4). The error is not in how Bob updates but in what he takes to be the evidence.

#### Moderate-Case Numbers

The extreme case --- 95 percentage points of divergence at low base rates with many observations --- is dramatic but may invite the response that it requires pathological parameters. The moderate cases are more important for the compounding analysis because they show that *representative* parameter regimes already produce substantial indeterminacy.

In a medical diagnosis scenario with a 5% base rate and three correlated symptoms (shared inflammatory marker with $p = 0.80$, $q = 0.15$, noise $\delta = 0.10$), the correctly individuating agent obtains a posterior of 22% while the naive agent obtains 67% --- a gap of 45 percentage points (Kaye 2026b, Section 3.5).

<!-- Verified numerically: prior=0.05, p=0.80, q=0.15, delta=0.10, n=3. Alice=21.8%, Bob=66.7%, gap=44.9pp. -->

At a higher base rate of 15%, the gap narrows to 39 percentage points (Alice at 48%, Bob at 87%) but remains clinically consequential (Kaye 2026b, Section 3.5).

<!-- Verified numerically: prior=0.15, same parameters. Alice=48.3%, Bob=87.0%, gap=38.7pp. -->

In the divergence growth demonstration with an equal prior ($\pi = 0.5$) and 50 correlated observations, the gap reaches 30 percentage points: Alice stabilises at 70% while Bob reaches effective certainty at 100% (Kaye 2026b, Section 7.1).

<!-- Verified numerically: prior=0.5, p=0.7, q=0.3, delta=0.05, n=50. Alice=70.0%, Bob=100.0%, gap=30.0pp. -->

The moderate-case range is thus approximately 30--45 percentage points. For the compounding analysis, we will use conservative individuation indeterminacy values of 15--25 percentage points, well below the moderate-case ceiling, to ensure the compound result is robust.

#### What Individuation Indeterminacy Means for Posteriors

The key structural point, for the compounding analysis, is that different evidence individuations produce different likelihood vectors. When evidence $E$ can be parsed as a single observation $E_{\text{joint}}$ or as $n$ independent observations $E_1, \ldots, E_n$, the two parsings yield different effective likelihoods:

- Under joint individuation: $P(E_{\text{joint}} \mid H) = \sum_z P(Z = z \mid H) \prod_i P(X_i \mid Z = z)$
- Under independence: $P(E_1, \ldots, E_n \mid H) = \prod_i P(X_i \mid H)$

These are different numbers. They enter the posterior formula as different inputs. There is no way to express one individuation as a "correction" to the other within the Bayesian framework, because the framework presupposes that evidence arrives already individuated.

The individuation gap therefore affects both the numerator and denominator of the posterior formula. Unlike the catch-all gap, which enters only through the denominator (via $p_c \lambda$) and therefore cannot change the ordering among named hypotheses, the individuation gap changes the likelihood terms themselves. Different individuations can produce different rankings among hypotheses --- a point that becomes critical when we analyse the interaction between individuation and catch-all indeterminacy in Section 3.

#### Summary of Gap 2

Evidence individuation produces posterior indeterminacy of 30--45 percentage points in moderate cases and can exceed 95 points in extreme cases. The indeterminacy is undetectable by standard Bayesian self-consistency checks and does not diminish with additional observations (it grows). Let $\Delta_e$ denote this indeterminacy range. For the compounding analysis, we use values of 15--25 percentage points.

### 2.3 Prior-Redistribution Freedom (Paper 3)

#### Winner Reversal

When a Bayesian agent expands her hypothesis space --- by considering a new alternative or subdividing an existing hypothesis --- the prior mass must be redistributed. Kaye (2026c) proves that this redistribution can reverse the winner among the original hypotheses, even when the new hypothesis itself does not win.

The posterior ratio between any two hypotheses $H_1$ and $H_2$ is:

$$\frac{P(H_1 \mid E)}{P(H_2 \mid E)} = \frac{P(E \mid H_1)}{P(E \mid H_2)} \cdot \frac{P(H_1)}{P(H_2)}$$

The first factor --- the likelihood ratio --- is a property of the individual hypotheses and the evidence; it does not depend on the hypothesis space. The second factor --- the prior ratio --- is where redistribution operates. When a new hypothesis $H_3$ enters the space and prior mass is redistributed asymmetrically, the prior ratio $P(H_1)/P(H_2)$ changes, and with it the posterior ratio.

**Theorem 1** (Kaye 2026c, Section 2). If the prior ratio is preserved under expansion --- $P'(H_1)/P'(H_2) = P(H_1)/P(H_2)$ --- then the posterior ordering is preserved regardless of $H_3$'s prior, likelihood, or existence.

**Theorem 2** (Kaye 2026c, Section 3). For *any* pair of hypotheses where $H_1$ wins, there exists a hypothesis $H_3$ and a redistribution such that $H_2$ wins and $H_3$ does not. The construction is explicit: take enough prior mass from $H_1$ and give it to $H_3$ (with $H_3$'s likelihood set low enough that $H_3$ cannot win).

The gap between Theorems 1 and 2 is the problem. Ratio preservation prevents reversal; any departure from ratio preservation permits it. And Bayesian epistemology provides no principled rule for redistribution --- the framework requires priors that sum to 1 over the expanded space but does not constrain how the mass is distributed.

#### The Redistribution Is Not Exotic

A natural Bayesian response is that winner reversal requires adversarial redistribution that no reasonable agent would adopt. Kaye (2026c) refutes this by showing that *subdivision* --- one of the most routine operations in scientific reasoning --- naturally breaks ratio preservation.

In the ecology example (Kaye 2026c, Section 4), decomposing an "invasive predator" hypothesis into "direct predation" and "nesting competition" sub-mechanisms splits the predator's prior mass while leaving the competing climate hypothesis intact. Even under *consistent* decomposition --- where the sub-likelihoods are constrained to average to the original composite, so no new evidence is introduced --- the individual-level winner reverses: climate defeats both predator mechanisms individually, despite the predator composite retaining its original posterior of 63%.

<!-- Verified numerically: Ecology consistent decomposition: H1A=29.5%, H1B=33.6%, H2=36.9%. Climate wins individually. Composite H1=63.1% unchanged. -->

In the pure redistribution case (Kaye 2026c, Section 6), two agents who agree on all likelihoods and on the original priors for $H_1$ and $H_2$ reach opposite conclusions from the same evidence: one assigns $H_1$ a posterior of 71%, the other assigns $H_1$ a posterior of 38%, solely because they redistribute prior mass to $H_3$ differently.

<!-- Verified numerically: Original H1=71.4%. After asymmetric redistribution to H3: H1=38.5%, H2=46.2%. Winner reversed. -->

#### Ratio Preservation Is an Additional Axiom

Only ratio preservation prevents winner reversal (Kaye 2026c, Theorem 1 and Converse, Section 9). But ratio preservation is an *additional axiom* --- it is not derivable from the probability axioms, conditionalization, or any standard Bayesian coherence constraint. The Dutch book argument (de Finetti 1937) establishes that priors must sum to 1 and be non-negative; it does not constrain how mass is distributed when the hypothesis space expands. Extensions of Dutch book arguments to dynamic settings (Skyrms 1990) address sequential updating within a fixed space, not the expansion of the space itself.

Proportional redistribution --- taking the same fraction from each existing prior to fund $H_3$ --- preserves the ratio by construction. But proportional redistribution has no deeper justification within Bayesian epistemology, and it conflicts with natural subdivision (which is inherently non-proportional, since only the subdivided hypothesis loses mass). A Bayesian who adopts ratio preservation as an axiom is supplementing the framework with an external constraint; she is not deriving it from Bayesian principles.

#### An Impossibility Result

Kaye (2026c, Theorem 3, Section 10) proves an impossibility theorem for hypothesis-birth rules, analogous in structure to Arrow's impossibility theorem. No hypothesis-birth rule can simultaneously satisfy: (a) *ordering preservation under addition* --- when a genuinely new hypothesis is added, the posterior ordering of existing hypotheses is preserved for all evidence; (b) *naturality under subdivision* --- when an existing hypothesis is subdivided, the sub-priors sum to the original and unrelated priors are untouched; and (c) *non-triviality* --- the new hypothesis receives positive prior. The two redistribution strategies required by (a) and (b) are formally incompatible, and the classification of a hypothesis-birth event as "addition" or "subdivision" is itself underdetermined. The choice of which desideratum to sacrifice is a non-Bayesian modelling decision.

#### Summary of Gap 3

Prior redistribution produces posterior indeterminacy that can reverse the winner entirely --- a qualitative, not merely quantitative, shift. The prior ratio $P(H_1)/P(H_2)$ is a free parameter under hypothesis-space expansion, and the posterior ratio is the product of the likelihood ratio and this free parameter. Let $\Delta_r$ denote the redistribution indeterminacy. Unlike the other two gaps, the redistribution gap is most naturally characterised not as a spread in percentage points but as a *reversal possibility*: the winning hypothesis is underdetermined by the evidence when the hypothesis space is open to expansion.

For the compounding analysis, we parameterise $\Delta_r$ as the range of the prior ratio $P(H_1)/P(H_2)$ under different redistribution choices. Even modest redistribution --- say, taking 15% more mass from $H_1$ than from $H_2$ to fund $H_3$ --- can shift the posterior by 15--25 percentage points.

### 2.4 The Three Gaps Compared

The three gaps target different inputs to Bayes' theorem:

| Gap | Free parameter | What it affects | Where it enters | Ordering effect |
|:----|:--------------|:----------------|:----------------|:---------------|
| Catch-all ($\Delta_c$) | $\lambda = P(E \mid H_c)$ | Absolute confidence, catch-all dominance | Denominator only | Cannot reverse named-hypothesis ranking |
| Individuation ($\Delta_e$) | The identity and structure of $E$ | All likelihood terms | Numerator and denominator | Can change rankings |
| Redistribution ($\Delta_r$) | Prior ratio $P(H_i)/P(H_j)$ | Prior ratio, hence posterior ratio | Prior terms | Can reverse the winner |

The fact that they operate on different inputs --- $\lambda$, the evidence structure, and the prior vector --- is what makes the compounding question non-trivial. If they were three manifestations of a single free parameter, their combined effect might be no worse than any one alone. But because they are independently variable, the question arises: what happens when all three are present simultaneously?

Section 1 noted that the standard Bayesian defence treats each gap as "small in practice." The moderate-case numbers reviewed here suggest that each gap is already substantial in isolation: 20--40 points for the catch-all, 30--45 points for individuation, 15--25 points for redistribution. But even if each is compressed to a charitable 15 percentage points of indeterminacy, the compounding analysis in Section 3 will show that the simultaneous presence of all three produces a compound indeterminacy exceeding 60 percentage points --- not because the gaps are individually large, but because they multiply.

### References

- Carnap, Rudolf (1950). *Logical Foundations of Probability*. University of Chicago Press.
- de Finetti, Bruno (1937). "La prévision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincaré* 7(1): 1--68.
- Earman, James (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Edwards, Ward, Harold Lindman, and Leonard J. Savage (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review* 70(3): 193--242. DOI: [10.1037/h0044139](https://doi.org/10.1037/h0044139).
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." *Philosophy of Science* 68 (Proceedings): S123--S140. [PhilPapers](https://philpapers.org/rec/FITABA).
- Kaye, Max (2026a). "Catch-All Collapse: The Catch-All Likelihood Problem for Bayesian Epistemology." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Savage, Leonard J. (1954). *The Foundations of Statistics*. John Wiley & Sons.
- Shimony, Abner (1970). "Scientific Inference." In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories*, 79--172. Pittsburgh: University of Pittsburgh Press.
- Skyrms, Brian (1990). *The Dynamics of Rational Deliberation*. Harvard University Press.
- Stanford, P. Kyle (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.
