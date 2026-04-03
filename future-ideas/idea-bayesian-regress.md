# Future Idea: The Bayesian Regress --- Why "Just Go Up a Level" Never Terminates

## Status

- State: future idea only
- Paper: none yet

## Summary

The most common Bayesian response to structural critiques is hierarchical: "put a prior over models," "put a prior over individuation schemes," "put a prior over hypothesis spaces." This paper proves that hierarchical Bayes does not resolve but *relocates* each structural problem, generating an infinite regress where each level requires exactly the same kind of unjustified input the previous level was supposed to handle.

The regress is not merely philosophical --- like the traditional regress of justification in epistemology --- but *formal*: at each level $k$, the posterior indeterminacy from level $k-1$ is absorbed into a new distributional choice at level $k$, but this new choice introduces fresh indeterminacy of the same structural kind and comparable magnitude. We prove that the total indeterminacy does not converge to zero: the regress is genuine, not asymptotically negligible.

The key novel contribution is formalizing this regress *simultaneously* across three independent structural problems --- catch-all collapse, evidence individuation, and prior redistribution under hypothesis-space expansion --- showing that the hierarchical escape route fails identically in all three cases because the structure of the problem is preserved at each level. This transforms scattered "the regress is a worry" remarks in the literature into a unified formal result.

**Working title:** *The Bayesian Regress: Why Hierarchical Escape Routes Never Terminate*

---

## Detailed Description

### 1. The Target: The Hierarchical Defense

Across the philosophical and statistical literature, the hierarchical Bayesian defense appears as the "sophisticated" response to almost every structural critique. When a critic identifies an unjustified input to Bayes' theorem --- an arbitrary catch-all likelihood, an underdetermined evidence partition, an unconstrained redistribution rule --- the Bayesian's reflexive response is: "treat that input as a random variable and put a prior over it."

This move is not ad hoc. Hierarchical modeling is a core technique in modern Bayesian statistics (Gelman et al., *Bayesian Data Analysis*, 3rd ed., 2013, Ch. 5), and it works excellently in many applied settings. Multi-level models in psychology, ecology, and epidemiology routinely absorb nuisance parameters into hyperpriors and let data adjudicate. The defense is therefore credible: it points to a general-purpose technique with a strong track record.

But the track record is earned in domains where the hyperprior is *empirically constrained*. In hierarchical models for clinical trials, for instance, the hyperprior over treatment effects is informed by the observed distribution of effects across studies. The catch-all likelihood, the evidence individuation scheme, and the redistribution rule are not empirically constrained in the same way --- they concern the structure of the problem itself, not parameters within it. The hierarchical defense, applied to structural problems, generates a regress.

Our three existing papers each identify this regress in passing:
- **Catch-all collapse** (Paper 1, Section 4.8): "If the hyperprior $\pi(\lambda)$ is itself unjustified, the natural Bayesian response is to put a hyper-hyperprior on its parameters... The regress must terminate somewhere in an unjustified distributional choice."
- **Evidence individuation** (Paper 2, Section 5.3): "The hierarchical defense pushes the individuation problem up one level without solving it."
- **Self-repair problem** (future idea): "Who checks the meta-model? demands either an infinite tower of meta-meta-models... or a termination point that is not itself Bayesian."

What is missing is a *formal* treatment showing that the regress is not merely a philosophical worry but a provable structural feature: the problem is preserved at each level, and the total indeterminacy does not diminish.

### 2. The Three Regresses, Formalized

#### 2.1 The Catch-All Regress

**Level 0.** The posterior $P(H_i \mid E)$ depends on the catch-all likelihood $\lambda_0 = P(E \mid H_c)$, which is a free parameter on $[0, 1]$. Our Paper 1 proves that varying $\lambda_0$ produces a 37-percentage-point spread in the posterior of the leading hypothesis. The Bayesian cannot assign $\lambda_0$ a definite value without unjustified commitment.

**Level 1 (hierarchical escape).** Treat $\lambda_0$ as a random variable with hyperprior $\pi_1(\lambda_0 \mid \theta_1)$, where $\theta_1$ parameterizes the hyperprior (e.g., $\theta_1 = (\alpha_1, \beta_1)$ for a Beta hyperprior). Marginalize:

$$P(H_i \mid E) = \int_0^1 P(H_i \mid E, \lambda_0) \, \pi_1(\lambda_0 \mid \theta_1) \, d\lambda_0$$

This produces a definite posterior --- but only conditional on $\theta_1$. The choice of $\theta_1$ is now the free parameter. Different hyperprior shapes (uniform, Jeffreys, informative) yield different marginalized posteriors. The indeterminacy has been absorbed, not eliminated.

**Level 2.** Treat $\theta_1$ as a random variable with hyper-hyperprior $\pi_2(\theta_1 \mid \theta_2)$. Marginalize again:

$$P(H_i \mid E) = \int \int P(H_i \mid E, \lambda_0) \, \pi_1(\lambda_0 \mid \theta_1) \, \pi_2(\theta_1 \mid \theta_2) \, d\lambda_0 \, d\theta_1$$

The posterior is now a function of $\theta_2$.

**Level $k$.** At each level, the posterior is:

$$P(H_i \mid E) = \int \cdots \int P(H_i \mid E, \lambda_0) \prod_{j=1}^{k} \pi_j(\theta_{j-1} \mid \theta_j) \, d\theta_0 \cdots d\theta_{k-1}$$

This is a definite number conditional on $\theta_k$. The structural problem --- an unjustified distributional commitment about what unconceived alternatives predict --- is preserved at each level.

**The key claim to prove:** the indeterminacy does not vanish. Specifically, define $I_k$ as the range of $P(H_i \mid E)$ as $\theta_k$ varies over its admissible domain. The claim is that $I_k$ does not converge to zero as $k \to \infty$. This requires showing that marginalization with respect to each hyperprior does not "wash out" the dependence on the next level's parameters faster than new dependence is introduced.

**Sketch of proof approach.** The marginalization at level $k$ computes a weighted average of posteriors, weighted by $\pi_k$. A weighted average of values in $[a, b]$ lies in $[a, b]$, so the range cannot *increase*. But it also cannot decrease below a positive bound, because: (a) the extreme values of $\pi_k$ (point masses at the endpoints of the admissible domain) reproduce the full range of level $k-1$, so the range is achieved in the limit; (b) the admissible domain for $\theta_k$ does not shrink (each level's hyperprior space is as unconstrained as the previous level's); and (c) the mapping from $\theta_k$ to the marginalized posterior is continuous and generically surjective onto an interval whose width depends on the functional form of $\pi_k$, not on the level number.

A tighter result: if each hyperprior family includes point masses as limiting cases, then $I_k = I_0$ for all $k$ --- the regress preserves the *full* original indeterminacy. The hierarchy has done nothing at all.

#### 2.2 The Evidence Individuation Regress

**Level 0.** The posterior depends on how observations are individuated into evidence items. Paper 2 shows that treating $n$ correlated observations as independent versus as a single composite observation can produce posteriors differing by 95+ percentage points. The individuation choice $\mathcal{E}_0$ is a free structural parameter.

**Level 1 (hierarchical escape).** Place a prior over individuation schemes: $P(\mathcal{E}_0 = \mathcal{E}_i) = w_i$, where $\{\mathcal{E}_1, \ldots, \mathcal{E}_m\}$ is a set of candidate individuation schemes. Compute a marginalized posterior:

$$P(H \mid \text{obs}) = \sum_i w_i \, P(H \mid E^{(\mathcal{E}_i)})$$

where $E^{(\mathcal{E}_i)}$ is the evidence under individuation scheme $\mathcal{E}_i$.

This introduces three new free parameters:
- (a) The set of candidate schemes $\{\mathcal{E}_1, \ldots, \mathcal{E}_m\}$ --- which is itself an individuation decision (what counts as a "candidate" scheme?).
- (b) The weights $w_i$ --- a prior over individuation schemes, which requires *meta-evidence* to justify.
- (c) The individuation of the meta-evidence itself --- how do we individuate the observations that bear on which individuation scheme is correct?

**Level 2.** To determine the weights $w_i$, the agent needs meta-evidence about which individuation is correct. But this meta-evidence must itself be individuated. Place a prior over meta-individuation schemes. This requires meta-meta-evidence, individuated at the meta-meta-level...

**The structural preservation:** The individuation problem has a distinctive feature that makes the regress especially vicious. At each level, the problem is not merely parametric (choosing numbers within a fixed structure) but *structural* (choosing the structure itself). A prior over individuation schemes is not like a prior over a continuous parameter; it is a prior over different *mathematical objects* (different sigma-algebras, different joint distributions, different likelihood functions). Each level of the hierarchy requires specifying a prior over a qualitatively different kind of object, and the justification for each such prior faces exactly the same structural gap as the original individuation choice.

**The key claim:** unlike the catch-all regress, where the indeterminacy is parametric and one can at least coherently define the regress formally, the individuation regress is *categorical*: each level involves a different mathematical category (priors over evidence partitions, priors over priors over evidence partitions, etc.), and there is no natural limiting construction that resolves it. The regress does not converge because there is no well-defined notion of convergence for a sequence of objects in increasingly abstract categories.

#### 2.3 The Prior Redistribution Regress

**Level 0.** When a new hypothesis $H_3$ is added to $\{H_1, H_2\}$, prior mass must be redistributed. Our winner-reversal paper (Paper 3) shows that different redistribution rules can reverse the ranking of existing hypotheses. There is no unique Bayesian rule for redistribution.

**Level 1 (hierarchical escape).** Place a prior over redistribution rules: $P(R = R_j) = v_j$, where $\{R_1, \ldots, R_l\}$ is a set of candidate rules. Compute a marginalized posterior:

$$P(H_i \mid E, H_3\text{ added}) = \sum_j v_j \, P(H_i \mid E, R_j)$$

This requires:
- (a) Enumerating candidate redistribution rules --- which is itself a structural decision.
- (b) Assigning weights $v_j$ --- a prior over redistribution rules.
- (c) When a new *redistribution rule* is conceived (perhaps prompted by the conception of $H_3$), the prior over redistribution rules must itself be redistributed. How? By a meta-redistribution rule. The problem reappears.

**The structural preservation:** The redistribution problem is about what happens when the hypothesis space *changes*. Any hierarchical model that includes a prior over redistribution rules is itself a fixed hypothesis space that will eventually need to change (when a new class of redistribution rules is conceived). The meta-level faces exactly the same problem: an expandable space with no principled rule for expansion.

### 3. The Formal Regress Theorem

**Theorem (Regress Preservation).** Let $\mathcal{P}$ be any of the three structural problems (catch-all, individuation, redistribution). At each level $k$ of the hierarchical construction:

1. **Structural isomorphism:** The meta-problem at level $k+1$ has the same mathematical structure as the problem at level $k$. Specifically, the meta-problem requires an input of the same kind (a distributional commitment over a structurally inaccessible quantity), and the posterior is a function of this input with non-degenerate range.

2. **Indeterminacy non-convergence:** Let $I_k$ denote the diameter (maximal range) of the posterior of any hypothesis as the free parameter at level $k$ varies over its admissible domain. Then $\liminf_{k \to \infty} I_k > 0$.

3. **No finite resolution:** There exists no finite $K$ such that the hierarchical construction at level $K$ produces a unique posterior independent of all free parameters.

**Proof strategy for (2):** For the catch-all regress, the admissible domain at each level is a space of probability distributions (hyperpriors over the previous level's parameters). This space always contains point masses, which reduce the level-$k$ marginalized posterior to the level-$(k-1)$ posterior with specific parameter values. Since the level-$(k-1)$ posterior ranges over an interval of width $I_{k-1}$, the level-$k$ posterior also ranges over at least this interval. Hence $I_k \geq I_{k-1}$ in the limit where point masses are admissible, giving $I_k \geq I_0 > 0$ for all $k$.

For the individuation and redistribution regresses, the argument is even stronger: the objects at each level are qualitatively different (priors over structures versus priors over priors over structures), so there is no natural sense in which the problem "shrinks."

**Proving structural isomorphism:** This requires a precise definition of "structural problem." We define a structural problem as a tuple $(S, X, F)$ where:
- $S$ is a space of structural choices (catch-all likelihoods, individuation schemes, redistribution rules)
- $X$ is a posterior quantity of interest
- $F: S \to X$ is the map from structural choice to posterior

The hierarchical escape produces a new structural problem $(S', X, F')$ where:
- $S'$ is a space of priors over $S$ (i.e., probability distributions on $S$)
- $F'(\pi) = \int F(s) \, d\pi(s)$ is the marginalized posterior

The claim is that $(S', X, F')$ is structurally isomorphic to $(S, X, F)$ in the relevant sense: $S'$ is at least as large as $S$ (contains more free parameters), $F'$ has non-degenerate range (not all priors give the same marginal), and the justification problem for choosing $\pi \in S'$ is of the same kind as the justification problem for choosing $s \in S$ (both concern distributional commitments about structurally inaccessible quantities).

### 4. Indeterminacy Does Not Converge: The Non-Washing-Out Result

The most important formal contribution is showing that the indeterminacy genuinely fails to converge to zero. The Bayesian might hope that, even if each level introduces new free parameters, the *influence* of these parameters diminishes at higher levels --- that higher-order hyperpriors matter less and less, making the regress "asymptotically negligible" even if infinite.

We show this hope is unfounded for structural problems.

**Contrast with standard hierarchical models.** In well-specified hierarchical models with empirical data at every level, higher-order hyperpriors do become irrelevant: the data at each level constrains the hyperprior, and the posterior concentrates. This is why hierarchical Bayes works in practice. The key difference: in standard applications, the data *at each level* is informative about the parameter *at that level*. For structural problems, there is no data at the meta-level. The "data" that would constrain a hyperprior over catch-all likelihoods would be observations of what unconceived theories predict --- which is oxymoronic.

**Formal result (Non-Convergence Lemma).** Let $I_k$ be the posterior indeterminacy at level $k$ as defined above. For the catch-all regress, under any sequence of hyperprior families $\{\Pi_k\}_{k=1}^{\infty}$ where each $\Pi_k$ includes all distributions on the admissible domain of the level-$(k-1)$ parameter:

$$I_k = I_0 \quad \text{for all } k$$

That is, the indeterminacy is not merely non-vanishing but *exactly preserved* at every level. The hierarchy accomplishes literally nothing.

**Proof sketch.** The key observation is that if $\Pi_k$ contains point masses, then for any value $x$ in the range of $F_{k-1}$, there exists a $\pi_k \in \Pi_k$ such that $F_k(\pi_k) = x$ (namely, the point mass at the preimage of $x$ under $F_{k-1}$). Hence the range of $F_k$ contains the range of $F_{k-1}$. But the range of $F_k$ is also contained in the convex hull of the range of $F_{k-1}$ (since marginalization computes a weighted average). If the range of $F_{k-1}$ is an interval $[a, b]$, the range of $F_k$ is also $[a, b]$.

**What if we restrict to "reasonable" hyperpriors?** The Bayesian might object: "Point masses are degenerate. No reasonable Bayesian would use a point mass hyperprior." But restricting to "reasonable" hyperpriors merely restricts $\Pi_k$, which reduces $I_k$ below $I_0$. The question then becomes: what determines "reasonableness"? Any criterion for restricting the hyperprior family is itself a structural commitment --- a prior over "reasonable priors" --- that generates the same regress. The restriction is a non-Bayesian judgment masquerading as a Bayesian one.

### 5. Addressing the Strongest Bayesian Defenses

#### 5.1 "Convergence Theorems Show the Regress Is Harmless"

The classical convergence theorems (Savage 1954, Ch. 3; Doob 1949; Blackwell and Dubins 1962) show that Bayesian agents with different priors but the same likelihood function converge to agreement as data accumulates. The Bayesian might argue: "Even if the hierarchy doesn't resolve the problem in finite data, it washes out asymptotically."

**Why this fails.** Convergence theorems assume:
- (a) A shared likelihood function (violated when individuation differs, as our Paper 2 shows).
- (b) A fixed hypothesis space (violated when hypotheses are added, as our Paper 3 shows).
- (c) The true hypothesis is in the space (violated by the catch-all problem, by definition).
- (d) Most importantly: the convergence is *within* a fixed level of the hierarchy. Two agents who share a likelihood and hypothesis space but differ in their hyperprior will converge in their posterior *conditional on a fixed hyperparameter value*. But they will not converge in their *marginalized* posterior unless the data also constrains the hyperparameter --- which, for structural parameters, it does not.

The convergence theorems are theorems about washing out prior disagreements. The regress concerns structural disagreements that are not priors in the relevant sense.

#### 5.2 "Pragmatic Truncation: Just Stop at a Reasonable Level"

The Bayesian might concede the formal regress but argue that in practice, a few levels of hierarchy suffice, and the choice of where to stop is a pragmatic matter, not a principled one.

**Why this matters for our argument.** We are not arguing that hierarchical Bayes is useless in practice. We are arguing that it fails as a *principled* resolution of the structural problems --- that is, it fails to restore Bayesianism's claim to be a complete epistemology of science. If the stopping point is a "pragmatic judgment," then the pragmatic judgment is doing the epistemological work that Bayesianism was supposed to do. This is precisely our thesis: Bayesian inference is a powerful consistency constraint and statistical tool, but it is not self-sufficient --- it requires non-Bayesian inputs at the foundation.

The pragmatic truncation defense is, in effect, an admission that our critique is correct. The Bayesian who says "just stop where the hyperprior doesn't matter much" is making a non-Bayesian judgment about which structural assumptions are safe to freeze. This judgment is based on domain expertise, model criticism, or other considerations that lie outside conditionalization and coherence.

#### 5.3 "Bayesian Nonparametrics Avoid the Regress"

Bayesian nonparametric methods (Dirichlet process priors, Gaussian process priors, etc.) place priors over infinite-dimensional spaces, potentially avoiding the need for a hierarchy. The Bayesian might argue that a sufficiently rich nonparametric prior renders the regress moot.

**Why this fails.** As our Paper 1 (Section 4.9) shows, nonparametric methods repackage the catch-all rather than eliminating it. The base measure of a Dirichlet process is the catch-all in disguise: it specifies what "new" hypotheses look like. The concentration parameter controls openness to novelty. Both are free parameters that generate the same structural problem at the nonparametric level.

Moreover, the individuation regress is not addressed by nonparametrics at all. A Gaussian process prior over functions does not determine how observations are individuated into evidence items. The redistribution regress is not addressed either: when a new *kind* of model is conceived (not just a new function within the existing nonparametric space), the prior must be revised in ways that nonparametrics cannot accommodate.

#### 5.4 "Solomonoff Induction Resolves the Hierarchy"

Solomonoff induction places a prior over all computable hypotheses, weighted by algorithmic complexity. Since the hypothesis space is already "universal" (containing all computable functions), there is no need for hierarchy --- the prior covers everything from the start.

**Why this fails.** (a) The prior depends on the choice of universal Turing machine --- a structural assumption that generates its own regress (a prior over UTMs?). (b) The prior is uncomputable and therefore cannot be implemented even in principle by a finite agent. (c) The evidence partition is fixed (observations arrive as binary strings in a fixed encoding) --- the individuation problem is untouched. (d) The "universality" is relative to computability --- it excludes uncomputable hypotheses, and the catch-all over uncomputable alternatives is the same structural problem at a different level.

Most fundamentally: Solomonoff induction operates within a fixed structure (computable functions over a fixed alphabet with a fixed encoding of observations). It is the most sophisticated version of Horn C from our catch-all trilemma --- claiming exhaustiveness by fiat. The claim that all relevant hypotheses are computable is not itself a computable hypothesis; it is a structural commitment external to the framework.

#### 5.5 "The Regress Is Benign --- Like the Regress of Reasons in Ordinary Reasoning"

A philosophically sophisticated Bayesian might argue that the hierarchical regress is no worse than the familiar regress of reasons in epistemology: every belief requires justification, which requires further justification, ad infinitum. If foundationalism, coherentism, or pragmatism can resolve *that* regress, analogous moves can resolve the Bayesian one.

**Why this comparison fails.** The traditional regress of reasons is about *propositional* justification --- one belief supporting another. The Bayesian regress is about *structural* determination --- one mathematical object (a hyperprior) being required to define another (a marginalized posterior). The two regresses differ in kind:

- The traditional regress can be resolved by coherentism (a web of mutually supporting beliefs) or by foundationalism (basic beliefs that need no further support). Neither resolution applies to the Bayesian regress, because: (a) coherentism requires the beliefs to be about the same kind of thing, whereas the Bayesian hierarchy involves increasingly abstract objects (priors, priors over priors, etc.); (b) foundationalism requires a stopping point that is self-justifying, but no hyperprior is self-justifying --- its justification problem is structurally identical to the previous level's.

- The traditional regress is about *whether* a belief is justified. The Bayesian regress is about *what number* a posterior takes. The latter is more demanding: you cannot coherently leave it unresolved (because the whole point of Bayesian inference is to produce definite degrees of belief).

### 6. The Dilemma for the Bayesian

The regress result forces the Bayesian into a dilemma:

**(A) Accept the infinite regress.** The hierarchy never terminates, and the posterior is formally undefined (it depends on free parameters at every level). This is Horn B of our catch-all trilemma, writ large: the posterior is a function of infinitely many free parameters, not a definite degree of belief. Bayesianism then fails as a theory of rational belief, because it does not produce beliefs.

**(B) Truncate at some finite level.** The hierarchy stops at level $K$, and the level-$K$ parameters are fixed by non-Bayesian judgment (domain expertise, "reasonableness," pragmatic convention). This concedes our central thesis: Bayesian inference requires non-Bayesian foundations. The structural problems are resolved by stepping outside the framework, not by going up levels within it.

**(C) Appeal to a non-hierarchical resolution.** Abandon the hierarchical defense and seek a different resolution to the structural problems (e.g., objective Bayesianism, calibration-based approaches). But our three papers have already argued against these alternatives --- the hierarchical defense was the last major unaddressed response.

All three horns concede, in different ways, that Bayesianism is not self-sufficient as an epistemology of scientific inference.

### 7. Relation to the Self-Repair Problem

This paper is closely related to the "Self-Repair Problem" future idea but is narrower and sharper. The self-repair paper argues broadly that Bayesian agents cannot revise their own structural assumptions. The regress paper focuses specifically on the hierarchical defense --- the claim that structural problems can be absorbed into higher-level Bayesian models --- and proves that this specific defense fails.

The two papers are complementary:
- **Self-repair** establishes the impossibility of Bayesian self-revision (a negative result about what conditionalization *cannot do*).
- **Bayesian regress** shows that the most natural attempt to circumvent the impossibility --- hierarchical Bayes --- generates an infinite regress (a negative result about the *proposed workaround*).

If the self-repair paper is written first, the regress paper can be a focused companion piece. If the regress paper is written first, it naturally motivates the broader self-repair argument. Either ordering works, but the regress paper is more tightly scoped and likely easier to write.

### 8. Why This Is Not Already in the Literature

Several authors have noted the hierarchical regress in passing:
- Gelman and Shalizi (2013, p. 15) note that model checking "falls outside the scope of Bayesian confirmation theory" but do not formalize a regress argument.
- Our Paper 1 (Section 4.8) identifies the regress for the catch-all but does not prove non-convergence or generalize to other structural problems.
- Norton (2021, *The Material Theory of Induction*, Ch. 2) argues that all formal inductive frameworks require "material" (domain-specific, non-formal) inputs but does not formalize this as a regress across specific structural problems.
- Earman (1992, p. 196) notes that theory change is "not governed by conditionalization" but does not connect this to the hierarchical defense.

What is genuinely new:
1. **Simultaneous formalization across three structural problems**, showing the regress is a general feature of hierarchical responses to structural critiques, not a quirk of any one problem.
2. **The non-convergence result** (Section 4), showing that indeterminacy is preserved exactly at each level of the hierarchy, not merely non-vanishing.
3. **The structural isomorphism claim** (Section 3), showing that the meta-problem at each level has the same mathematical form as the original problem.
4. **The dilemma** (Section 6), forcing the Bayesian to choose between an infinite regress, pragmatic truncation, or abandonment of the hierarchical defense.

---

## Methodology

### Formal Analysis

1. **Define the regress construction precisely** for each of the three structural problems. The construction should be mechanically clear: given a structural problem at level $k$, the hierarchical escape produces a new problem at level $k+1$, and the mapping from level $k$ to level $k+1$ is a well-defined operation.

2. **Prove the Regress Preservation Theorem** (Section 3). This requires:
   - A precise definition of "structural problem" as a tuple $(S, X, F)$.
   - A precise definition of the hierarchical escape as a map $\mathcal{H}: (S, X, F) \mapsto (S', X, F')$.
   - A proof that $\mathcal{H}$ preserves the structural properties that make the problem problematic (non-degenerate range of $F'$, inaccessibility of the "correct" element of $S'$).

3. **Prove the Non-Convergence Lemma** (Section 4). This requires:
   - For the catch-all regress: show that the range of the marginalized posterior, as a function of the hyperprior parameters, equals the range of the original posterior as a function of the catch-all likelihood. The proof uses the fact that point masses are in the hyperprior family.
   - For the individuation regress: show that the range is preserved because the meta-individuation problem is structurally identical to the original.
   - For the redistribution regress: show that the range is preserved because meta-redistribution is structurally identical to redistribution.

4. **State the dilemma cleanly** as a formal consequence of the theorem and lemma.

### Computational Demonstrations

**Demo 1: The Catch-All Regress Tower.** For a simple 3-hypothesis scenario (from Paper 1), compute the posterior indeterminacy at levels 0, 1, 2, 3, ... of the hierarchy. At each level, vary the free parameter (hyperprior parameters) over its admissible range and plot the resulting range of the marginalized posterior. Show that the range does not shrink.

- At level 0: vary $\lambda_0 = P(E \mid H_c) \in [0, 1]$, plot $P(H_1 \mid E)$ as a function of $\lambda_0$.
- At level 1: fix a Beta hyperprior family, vary $(\alpha_1, \beta_1) \in (0, \infty)^2$, plot the range of $\int P(H_1 \mid E, \lambda_0) \, \text{Beta}(\lambda_0; \alpha_1, \beta_1) \, d\lambda_0$ as a function of $(\alpha_1, \beta_1)$.
- At level 2: fix a hyperprior family on $(\alpha_1, \beta_1)$, vary its parameters, plot the resulting range.
- Show visually that the indeterminacy bands do not narrow.

**Demo 2: The Individuation Regress.** Implement the two-doctor scenario from Paper 2 (Alice treats observations as independent, Bob accounts for correlation). Construct a hierarchical model with a prior over $\{$Alice's individuation, Bob's individuation$\}$. Show that the marginalized posterior is a weighted average of Alice's and Bob's posteriors, where the weight is the prior over individuation schemes. Vary the weight and show that the range of the marginalized posterior spans the full interval from Alice's posterior to Bob's posterior. Then add a "meta-level" with a prior over the weight, and show the range is preserved.

**Demo 3: The Redistribution Regress.** Implement the winner-reversal scenario from Paper 3. Place a prior over redistribution rules. Show that the marginalized posterior depends on the prior over redistribution rules, with range spanning the original winner-reversal indeterminacy. Add a meta-level (prior over priors over redistribution rules) and show the range is preserved.

**Demo 4 (summary figure): Three Regresses Side by Side.** A single figure with three panels, one for each structural problem, showing the indeterminacy band at levels 0 through 4 of the hierarchy. The visual message: the bands do not narrow; the hierarchy does nothing.

### Steelmanning

The paper must take the hierarchical defense seriously. Key steelmanning targets:

1. **"In practice, 2--3 levels suffice."** Acknowledge that this is empirically true in well-specified hierarchical models, and explain precisely why it fails for structural problems (no data at the meta-level to constrain the hyperprior).

2. **"The prior washes out."** Distinguish between prior-washing-out (which occurs for parameters within a model, given enough data) and structure-washing-out (which does not occur, because structure is not a parameter).

3. **"Objective Bayes provides principled hyperpriors."** Engage with maximum entropy, reference priors, and Jeffreys priors as potential candidates for principled hyperpriors at each level. Show that each either relocates the problem (the base measure for maximum entropy, the parameter ordering for reference priors) or is parameterization-dependent (Jeffreys priors in multi-parameter settings --- connect to the Parameterization Trap idea).

4. **"The regress is harmless because each level matters less."** This is the strongest response and requires the most careful rebuttal. The Non-Convergence Lemma is the formal response. The intuitive response: each level matters less only if there is data constraining each level, which there is not for structural problems.

### Writing and Review

- Draft in markdown sections following the proposed paper structure below.
- Use the math-proof-checker skill for the Regress Preservation Theorem and Non-Convergence Lemma.
- Use the bayesian-reviewer skill to test the argument against the strongest possible Bayesian responses.
- Use the argument-reasoning-checker skill for logical structure.
- Use the quote-checker skill for all citations.

---

## Success Criteria

1. **A clear Regress Preservation Theorem** that is precisely stated, non-trivially true, and applies to all three structural problems simultaneously.

2. **A Non-Convergence Lemma** showing that the indeterminacy at each level of the hierarchy is bounded below by a positive constant (ideally equal to the original indeterminacy).

3. **Computational demonstrations** that make the non-convergence visually compelling --- showing indeterminacy bands that do not narrow as levels are added.

4. **A clean dilemma** (accept the regress, truncate pragmatically, or abandon the defense) that forces the Bayesian into an uncomfortable choice, where each horn concedes something significant.

5. **Thorough engagement with the strongest Bayesian responses** --- especially the "each level matters less" defense and the convergence-theorems defense --- showing precisely where and why they fail for structural problems.

6. **Clear positioning relative to the self-repair paper**: if both are written, the regress paper should be a tightly scoped companion that can stand alone but also serves as a key lemma for the self-repair argument.

---

## Key Challenges / Open Questions

1. **Is the non-convergence result trivial?** The fact that point masses reproduce the full original range is elementary. The question is whether restricting to "smooth" hyperpriors (excluding point masses) makes the indeterminacy converge. If it does, then the non-convergence result is weaker --- it holds only in the limit that includes degenerate hyperpriors. We need to investigate whether smooth hyperpriors genuinely reduce indeterminacy, or whether the range under smooth hyperpriors still spans a substantial interval. Preliminary intuition: for the Beta family, the range is $(I_0 / (1 + \alpha + \beta)) \cdot (\text{something})$ as $(\alpha, \beta) \to (0, 0)$, so it covers the full interval, but for large $(\alpha, \beta)$ the marginalized posterior concentrates near the hyperprior mean. The question is whether the hyperprior mean can be set to produce any target marginalized posterior --- which it can, since the Beta mean $\alpha/(\alpha + \beta)$ ranges over $(0, 1)$.

2. **Distinguishing structural from parametric problems.** The Bayesian will argue that the catch-all likelihood is "just another parameter." Our argument depends on a principled distinction between structural inputs (where no data constrains the choice) and parametric inputs (where data at some level does constrain). This distinction needs a clean formal definition.

3. **The Bayesian "who cares?" response.** Some Bayesians will shrug and say: "Of course the hierarchy doesn't resolve the problem. We never claimed it did. We claimed it makes the problem manageable, and it does." This is the pragmatic truncation defense (Section 5.2), and our response is that it concedes our thesis. But we need to state the thesis precisely enough that this concession is clearly a concession, not a trivial observation.

4. **Scope: regress paper vs. self-repair paper.** The regress argument is a component of the broader self-repair argument. Should this be a standalone paper or a section of the self-repair paper? The decision depends on whether the regress argument has enough formal content to fill a paper on its own. The current outline suggests it does (the three regresses, the formal theorem, the non-convergence lemma, the computational demos, the steelmanning), but this needs to be assessed once the formal work is done.

5. **Connection to foundationalist epistemology.** The regress has a clear analogy to the foundationalist-coherentist debate in epistemology. We should engage this connection carefully without letting the paper become a general epistemology paper. The focus should remain on the *specific* regress generated by the hierarchical Bayesian defense, not on epistemological regresses in general.

6. **What counts as "the same kind of problem"?** The structural isomorphism claim (the meta-problem has the "same form" as the original problem) needs a precise definition of "same form." If we define it too loosely, the claim is trivially true but uninformative. If we define it too tightly, the claim might fail for one of the three problems. The right level of precision: the meta-problem requires a distributional commitment over a structurally inaccessible quantity, where "structurally inaccessible" means no empirical data at any level of the hierarchy can resolve it.

---

## Connections to Existing Work

### Our Papers

- **Paper 1 (Catch-All Collapse), Section 4.8:** Identifies the hierarchical regress for the catch-all in four paragraphs. The regress paper formalizes and extends this into a general theorem with non-convergence proof.

- **Paper 2 (Evidence Individuation), Section 5.3:** Identifies the hierarchical regress for individuation in three paragraphs. The regress paper adds the meta-individuation argument (individuating meta-evidence) and proves structural preservation.

- **Paper 3 (Winner Reversal):** The redistribution problem is the focus of this paper, and the hierarchical defense (prior over redistribution rules) is briefly mentioned in the steelman-rebuttals. The regress paper extends this into a full regress argument.

- **Future idea (Self-Repair Problem):** The regress paper is a focused component of the broader self-repair argument, specifically addressing Section 5 ("The 'Two-Level' Defense and Why It Fails") of the self-repair outline. The regress paper could serve as a standalone paper or as a key section of the self-repair paper.

- **Future idea (Parameterization Trap):** The parameterization trap provides a fourth structural problem where the hierarchical defense also fails --- a prior over parameterizations requires a parameterization of the parameter-space-of-parameterizations. This could be mentioned as an additional instance of the regress, strengthening the case for generality.

- **Future idea (Compounding Theorem):** The compounding theorem shows that multiple structural gaps interact multiplicatively. The regress paper shows that attempting to resolve these gaps hierarchically does not eliminate them. Together: the gaps are large, they compound, and the most natural repair strategy fails.

### External Literature

- **Gelman and Shalizi (2013):** "Philosophy and the Practice of Bayesian Statistics," *British Journal of Mathematical and Statistical Psychology* 66(1): 8--38. DOI: [10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x). The model-criticism gap is the broadest statement of the problem our regress paper formalizes for the specific case of hierarchical escape.

- **Norton (2021):** *The Material Theory of Induction*, University of Calgary Press. [Open access](https://press.ucalgary.ca/books/9781773852539/). Norton's thesis --- that all induction requires "material" (domain-specific) inputs that no formal framework can supply --- is the broadest philosophical claim our regress result instantiates. Our contribution: naming the specific loci (catch-all, individuation, redistribution) where material inputs are required, and proving that hierarchical extension does not eliminate them.

- **Earman (1992):** *Bayes or Bust? A Critical Account of Bayesian Confirmation Theory*, MIT Press. Especially Ch. 7 on theory change and the acknowledgment (p. 196) that paradigm shift "is not governed by conditionalization." [PDF](http://fitelson.org/confirmation/earman_bayes_or_bust.pdf).

- **Savage (1954):** *The Foundations of Statistics*, Wiley. The convergence theorem (Ch. 3) is the primary formal result we must engage when arguing that the regress does not wash out. We need to show precisely why Savage's theorem does not apply to the hierarchical regress over structural parameters.

- **Blackwell and Dubins (1962):** "Merging of Opinions with Increasing Information," *The Annals of Mathematical Statistics* 33(3): 882--886. DOI: [10.1214/aoms/1177704456](https://doi.org/10.1214/aoms/1177704456). The strongest convergence result for Bayesian agents. We need to show its assumptions (absolute continuity of priors, shared likelihood) fail for structural disagreements.

- **Gelman et al. (2013):** *Bayesian Data Analysis*, 3rd ed., CRC Press. Ch. 5 on hierarchical models provides the technical framework for the defense we are critiquing. We should engage with specific examples from this text to show where hierarchy works (within models, with data at every level) and where it fails (for structural parameters without data).

- **Berger (1985):** *Statistical Decision Theory and Bayesian Analysis*, 2nd ed., Springer. Discussion of hierarchical priors and their sensitivity to hyperprior choice provides technical background.

- **Wenmackers and Romeijn (2016):** "New Theory about Old Evidence: A Framework for Open-Minded Bayesianism," *Synthese* 193(4): 1225--1250. DOI: [10.1007/s11229-014-0632-x](https://doi.org/10.1007/s11229-014-0632-x). Their ratio-conservation rule for hypothesis-space expansion is a specific redistribution rule; the regress paper shows that any such rule requires a meta-rule for revising the redistribution rule itself.

- **Sprenger and Hartmann (2019):** *Bayesian Philosophy of Science*, Oxford University Press. Chapter 10 on simplicity priors and the concession that "the appropriate weight of simplicity" cannot be justified within the framework provides a specific example of pragmatic truncation that concedes our point.

- **Solomonoff (1964):** "A Formal Theory of Inductive Inference," *Information and Control* 7(1): 1--22 and 7(2): 224--254. DOI: [10.1016/S0019-9958(64)90223-2](https://doi.org/10.1016/S0019-9958(64)90223-2). The strongest possible prior-specification scheme, which we argue still faces the regress (UTM dependence, fixed evidence encoding).

- **Hutter (2005):** *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*, Springer. Extends Solomonoff to decision-making; inherits the UTM dependence and evidence-encoding problems.

- **Kelly (2007):** "Ockham's Razor, Empirical Complexity, and Truth-Finding Efficiency," *Theoretical Computer Science* 383(2--3): 270--289. DOI: [10.1016/j.tcs.2007.03.050](https://doi.org/10.1016/j.tcs.2007.03.050). Kelly's efficiency-based justification for simplicity does not require a hierarchy and is therefore immune to the regress --- a constructive contrast showing that non-Bayesian approaches avoid the problem.

---

## Estimated Complexity

**Medium.** This paper is narrower and more focused than the self-repair paper. The core contribution is a single theorem (Regress Preservation) with a supporting lemma (Non-Convergence), instantiated across three structural problems.

- **Formal work (theorem and lemma):** 1--2 sessions. The non-convergence result via point masses is straightforward; the structural isomorphism definition requires care but is not technically deep.
- **Computational demonstrations:** 1--2 sessions. The demos are variations on computations already done for Papers 1--3; the new element is stacking levels and plotting the indeterminacy bands.
- **Steelmanning and response to objections:** 1--2 sessions. The convergence-theorems response and the "each level matters less" response require the most care.
- **Writing:** 2--3 sessions.
- **Review cycle:** 1 session.

**Total estimate:** 6--10 focused sessions (roughly 2--4 weeks at current pace).

**Dependencies:** Papers 1--3 should be at least in solid draft form, since this paper references their specific results. The formal definitions should be reviewed by the math-proof-checker before significant writing begins.

---

## Proposed Paper Structure

1. **Introduction.** The hierarchical defense is the most common and most sophisticated Bayesian response to structural critiques. We prove it generates an infinite regress that does not converge.

2. **Background.** Recap the three structural problems (catch-all, individuation, redistribution) briefly, with references to Papers 1--3. State the hierarchical defense in its strongest form.

3. **The Three Regresses.** Formalize the hierarchical escape for each problem. Show the regress construction explicitly for levels 0, 1, 2 in each case. Define the structural isomorphism precisely.

4. **The Regress Preservation Theorem.** Unified formal result: the meta-problem at each level has the same structural form as the original. Prove structural isomorphism.

5. **The Non-Convergence Lemma.** Prove that posterior indeterminacy does not diminish across levels. The point-mass argument for exact preservation. Discussion of restricted hyperprior families.

6. **Addressing Defenses.** Convergence theorems, pragmatic truncation, nonparametrics, Solomonoff, the "benign regress" analogy. Each gets a subsection.

7. **The Dilemma.** State the three-horned dilemma cleanly. Show that each horn concedes the thesis.

8. **Computational Demonstrations.** Summary of the numerical results, with figures showing indeterminacy bands at multiple hierarchy levels.

9. **Conclusion.** The hierarchical defense fails to rescue Bayesianism from structural critiques. The most common response to "your framework has unjustified inputs" --- namely, "just add another level" --- does not work because the inputs at the new level are of exactly the same kind. Bayesian inference remains a powerful tool within a given model; it cannot justify the model itself.
