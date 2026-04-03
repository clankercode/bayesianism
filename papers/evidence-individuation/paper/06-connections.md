## 6. Both Inputs Are Underdetermined

Bayes' theorem computes a posterior from two inputs: a hypothesis space $\{H_1, \ldots, H_n, H_c\}$ and evidence $E$. The preceding sections have shown that the evidence input is underdetermined --- the posterior depends on how observations are individuated, and the framework provides no internal procedure for individuation. This section connects this result to the catch-all collapse established in Kaye (2026), shows that the two problems compound each other, and draws out the implications.

### 6.1 The Catch-All Collapse

Kaye (2026) established that in open-world scientific reasoning --- where the true theory may not yet have been conceived --- Bayesian posteriors depend on an unassignable parameter: the catch-all likelihood $P(E \mid H_c)$, the probability of the evidence given that every considered theory is wrong. The Bayesian faces a trilemma: assign this parameter a definite value (arbitrary, since the catch-all ranges over unconceived theories whose predictions are unknowable), leave it unspecified (reducing posteriors to functions of a free parameter), or eliminate the catch-all by claiming exhaustiveness (historically falsified and equivalent to certainty that no unconceived alternative exists).

The quantitative consequences are substantial. In a representative scenario, the posterior of the leading hypothesis ranges from 22% to 59% --- a 37-percentage-point spread --- depending solely on the catch-all likelihood. Under sequential updating, agents who agree on everything except the catch-all likelihood diverge to a 75-percentage-point gap, with the divergence growing rather than shrinking with additional evidence. Fourteen standard Bayesian defenses were each shown to succeed only in restricted domains where the catch-all is absent by construction.

The catch-all collapse is a problem about the *hypothesis space* input to Bayes' theorem. The framework requires an exhaustive partition of hypotheses with determinate likelihoods, and in open-world settings this requirement cannot be met.

### 6.2 Evidence Individuation

The present paper has established a parallel result for the *evidence* input. Bayes' theorem takes evidence $E$ as given, but the framework is silent on what constitutes a single piece of evidence --- on how raw observations should be partitioned, whether apparent replications share a common cause, and when evidence from different domains should be combined or kept separate.

The formal results of Section 3 show that misindividuation does not merely introduce noise but produces arbitrarily distorted posteriors. An agent who treats $n$ correlated observations as independent computes posteriors that diverge from the correct values by up to 30 percentage points for $n = 50$ (Demo 1) and 45 percentage points for correlated medical symptoms (Demo 2). These distorted posteriors satisfy every Bayesian self-consistency criterion --- coherence, conditionalization, Dutch book immunity --- and are undetectable by standard Bayesian self-consistency criteria.

### 6.3 The Two-Input Problem

Bayes' theorem in its standard form is:

$$P(H \mid E) = \frac{P(E \mid H) \, P(H)}{P(E)}$$

This equation requires two inputs: the hypothesis $H$ (drawn from a hypothesis space) and the evidence $E$. The catch-all collapse shows that $H$ is underdetermined: the hypothesis space carries a free parameter the framework cannot assign. Evidence individuation shows that $E$ is underdetermined: what counts as $E$ depends on individuation choices the framework cannot make.

These are not the same problem. The catch-all concerns the *denominator* --- the exhaustive partition of hypotheses over which the total evidence is computed. Evidence individuation concerns the *conditioned-on event* --- the identity of $E$ itself. But they share a common structural root: Bayesian conditionalization presupposes that its inputs are fully specified, and in open-world scientific reasoning, neither input can be fully specified from within the framework.

The two underdeterminations can compound each other. In the standard posterior formula with a catch-all:

$$P(H_i \mid E) = \frac{P(E \mid H_i) \, P(H_i)}{\sum_j P(E \mid H_j) P(H_j) + P(E \mid H_c) P(H_c)}$$

the catch-all likelihood $P(E \mid H_c)$ and the identity of $E$ are *both* free parameters. Different individuation choices produce different values for every likelihood term $P(E \mid H_j)$ in the numerator and denominator, and the catch-all likelihood adds an additional free parameter on top of this. The posterior is a function of two independent sources of indeterminacy, and neither can compensate for or cancel out the other.

Consider a concrete example. An agent reasoning about dark matter has three sources of underdetermination:

1. **The catch-all**: What is $P(E \mid H_c)$ --- the probability of the observed evidence given that neither dark matter nor any of her named alternatives is correct? This is the catch-all collapse.

2. **The evidence identity**: Is $E$ a single integrated dataset combining rotation curves, lensing, and CMB measurements? Or is it three separate evidence items $E_1, E_2, E_3$ to be updated on sequentially? The posterior differs depending on the choice.

3. **The interaction**: If $E$ is split into three items, the catch-all likelihood must be assessed for each item separately --- $P(E_1 \mid H_c)$, $P(E_2 \mid H_c)$, $P(E_3 \mid H_c)$ --- tripling the number of free parameters. If $E$ is combined, a single catch-all likelihood $P(E \mid H_c)$ is needed, but its value depends on the combined evidence in a way that is not determined by the separate assessments.

The two-input problem means that the total indeterminacy in the posterior is worse than either the catch-all collapse or the individuation problem alone would suggest. The framework has not one but two structural gaps at its foundation.

### 6.4 The Unification Interaction

The electromagnetism case from Section 4 shows that the catch-all collapse and evidence individuation are not merely parallel problems running side by side. They *compound* each other in a way that creates a triple failure.

**Before Maxwell**, a Bayesian agent faces two apparently separate inference problems:

- *Electrical phenomena*: The hypothesis space includes various electrical theories (Coulomb's law variants, fluid theories of electricity, etc.) plus a catch-all.
- *Magnetic phenomena*: The hypothesis space includes various magnetic theories (theories of magnetic poles, Ampere's force law, etc.) plus a catch-all.

The agent treats these as separate problems because she has no reason to connect them. She updates her electrical hypotheses on electrical evidence and her magnetic hypotheses on magnetic evidence.

The unified theory --- Maxwell's electromagnetism --- lives in the **catch-all of both** inference problems. It is an unconceived alternative in both hypothesis spaces simultaneously. This is the catch-all collapse operating twice.

But it is also an *evidence individuation failure*. The electrical and magnetic observations are not independent bodies of evidence --- they are manifestations of a single underlying electromagnetic field. A compass needle deflected by an electric current (Oersted's experiment) is simultaneously electrical evidence and magnetic evidence, because the distinction between the two is an artifact of the pre-unification conceptual framework. The agent who treats electrical and magnetic evidence as independent is double-counting evidence that really supports one underlying phenomenon.

And it is a *hypothesis space fragmentation*: what should be a single inference problem (what is the correct theory of electromagnetism?) has been split into two problems (what is the correct theory of electricity? what is the correct theory of magnetism?) because the agent lacks the unifying concept.

These three failures compound each other:

1. **Catch-all collapse** (twice): The true theory is unconceived in both hypothesis spaces. The agent assigns an arbitrary catch-all likelihood in each, and the arbitrariness affects both inferences independently.

2. **Evidence individuation failure**: The two bodies of evidence are correlated through the shared electromagnetic field, but the agent treats them as independent. She effectively double-counts the evidence, inflating her confidence in theories within each separate domain.

3. **Hypothesis space fragmentation**: By running two separate inferences instead of one, the agent forecloses the possibility of the evidence *jointly* supporting a unified theory. The evidence that most supports unification --- observations where electrical and magnetic effects co-occur --- is split between two inference problems and cannot play its proper evidential role.

The unification interaction illustrates --- through a single but historically important case --- that the catch-all collapse and evidence individuation are not merely parallel problems. In cases of theoretical unification, they are *the same problem* viewed from different angles, and they produce a compound failure more severe than either alone. Whether this compounding is a general feature of open-world reasoning or specific to unification episodes is an open question; but the electromagnetism case, together with the structurally parallel wave-particle duality case (Section 4.8), suggests the interaction is not an isolated curiosity.

### 6.5 Connection to Winner Reversal

A brief connection to a further result. Winner reversal --- the phenomenon where expanding the hypothesis space causes the previously leading hypothesis to lose its top position --- shows that the hypothesis-space input can reverse conclusions. Evidence individuation shows that the evidence-space input can also reverse conclusions: reinterpreting what the evidence is (e.g., recognising that ten news reports derive from a single source) can shift the posterior by 18 percentage points (Demo 3) or 45 percentage points (Demo 2), enough to reverse a diagnostic or policy conclusion. Both sides of Bayes' theorem are subject to conclusion-reversing reinterpretations that the framework cannot adjudicate internally.

### References

- Kaye, Max (2026). "The Catch-All Collapse." Manuscript.
