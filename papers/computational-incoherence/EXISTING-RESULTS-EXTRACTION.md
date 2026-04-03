# Existing Results Extraction for "Computational Incoherence: Why No Tractable Agent Can Be Bayesian"

Date: 2026-04-03

Purpose: citation-ready extraction of exact results, numbers, and formulations from the three existing papers named in the task.

## 1. Catch-All Collapse

Sources read: `papers/catch-all-collapse/paper/00-abstract.md` through `papers/catch-all-collapse/paper/07-conclusion.md`

### 1.1 Posterior Indeterminacy Theorem

Primary theorem statement.

Source: `papers/catch-all-collapse/paper/03-propagation.md:20-26`

> **Theorem (Posterior Indeterminacy).** *Under the setup above, and provided $P(E) = S + p_c \lambda > 0$ (i.e., the evidence is not impossible given all hypotheses combined), for each named hypothesis $H_i$:*
>
> $$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$
>
> *and for the catch-all:*
>
> $$P(H_c \mid E) = \frac{p_c \, \lambda}{S + p_c \, \lambda}$$

Citation-ready quantitative range.

Source: `papers/catch-all-collapse/paper/03-propagation.md:56-60`

> As $\lambda$ varies from 0 to 1 while $p_c$ ranges from 0.01 to 0.50 (with named priors rescaled proportionally), the posterior of the established theory ranges from 22.4% to 59.3% --- a spread of 37 percentage points.

Cross-check from the abstract.

Source: `papers/catch-all-collapse/paper/00-abstract.md:7`

> We prove a Posterior Indeterminacy Theorem: in a representative scenario, the posterior of the leading hypothesis ranges from 22% to 59% (22.4% to 59.3% precisely) --- a 37-percentage-point spread --- depending solely on the catch-all likelihood.

Cross-check from Demo 1 output.

Source: `papers/catch-all-collapse/paper/06-computational-demos.md:17-23`

> Key findings:
>   P(H1 (Established)|E) range: [0.2241, 0.5934]
>   Width of indeterminacy: 0.3693
>   This means: depending on catch-all assumptions,
>   confidence in the established theory ranges from 22.4% to 59.3%.

### 1.2 Corollary 4 (Ratio Invariance)

Source: `papers/catch-all-collapse/paper/03-propagation.md:116-126`

> **Corollary 4 (Ratio invariance).** *For any two named hypotheses $H_i$, $H_j$ with $p_j l_j > 0$:*
>
> $$\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i \, l_i}{p_j \, l_j}$$
>
> *This ratio is independent of $\lambda$.*

Important gloss used later in the paper.

Source: `papers/catch-all-collapse/paper/03-propagation.md:130-140`

> This result is critical for an honest assessment of the propagation problem. It means the catch-all likelihood *cannot reverse the ordering among named hypotheses*. If $H_1$ beats $H_2$ at $\lambda = 0$, then $H_1$ beats $H_2$ at every $\lambda$.

### 1.3 Divergent Agents Result

The paper's exact sequential-updating claim.

Source: `papers/catch-all-collapse/paper/06-computational-demos.md:45-55`

> Final posteriors after all evidence:
>   Agent 1: P(H1|E) = 0.9608, P(Hc|E) = 0.0000
>   Agent 2: P(H1|E) = 0.2131, P(Hc|E) = 0.7782
>   Divergence in P(H1|E): 0.7477
>   Divergence in P(Hc|E): 0.7782
>
>   Divergence at step 1: 0.1826
>   Divergence at step 8: 0.7477
>   Trend: INCREASING

Compressed statement used in summaries.

Source: `papers/catch-all-collapse/paper/06-computational-demos.md:57-61`

> After eight rounds of evidence, Agent 1 is 96% confident in H1. Agent 2 is only 21% confident in H1, with 78% of her probability on the catch-all. The divergence in their assessments of H1 grew from 0.18 after the first evidence item to 0.75 after the eighth --- more than four times larger.

Also stated in the conclusion.

Source: `papers/catch-all-collapse/paper/07-conclusion.md:9`

> Under sequential updating, agents differing only in their catch-all assignment diverge to a 75-percentage-point gap (Demo 2).

### 1.4 Fourteen Defense Rebuttals

Best concise extraction is the paper's own summary table.

Source: `papers/catch-all-collapse/paper/04-failed-defenses.md:388-403`

| Defense | One-line rebuttal from the paper's own summary |
| --- | --- |
| Convergence (4.1) | Fails for "Open-world reasoning where $P(E \mid H_c)$ differs between agents" |
| Subjective coherence (4.2) | Fails for "Determining what to believe about the catch-all" |
| MaxEnt (4.3) | Fails for "Undefined outcome spaces (the catch-all)" |
| Solomonoff (4.4) | Fails for "Any practical epistemic situation (uncomputability, UTM dependence)" |
| Model conditioning (4.5) | Fails for "Bayesian epistemology as a theory of rational belief" |
| Calibration (4.6) | Fails for "Open-world reasoning where the catch-all is mandatory" |
| Imprecise probabilities (4.7) | Fails for "Delivering the determinate credences Bayesian epistemology promises" |
| Hierarchical Bayes (4.8) | Fails for "The catch-all, where no level has empirical access" |
| Bayesian nonparametrics (4.9) | Fails for "Open-world reasoning (base measure IS the catch-all)" |
| Iterative model expansion (4.10) | Fails for "Every snapshot still has the catch-all; expansion is extra-Bayesian" |
| Bayesian brain (4.11) | Fails for "Open-world scientific reasoning (equivocation: descriptive vs. normative)" |
| PAC-Bayes (4.12) | Fails for "Posterior correctness as degrees of belief" |
| Pragmatic / decision-theoretic (4.13) | Fails for "Epistemological claims (concedes the thesis)" |
| Falsificationist Bayesianism (4.14) | Fails for 'The "logic of science" claim (concedes it for a weaker claim)' |

Summary sentence used by the section.

Source: `papers/catch-all-collapse/paper/04-failed-defenses.md:405-409`

> The common thread is a scope restriction. Each defense works where the catch-all is absent or ignorable, and fails where the catch-all is present and consequential.

### 1.5 Logical Omniscience / Computational Constraints

No occurrence of the exact phrase `logical omniscience` was found in the requested paper files. The closest relevant passages are about the logical partition maneuver and computational limits.

Logical-partition point.

Source: `papers/catch-all-collapse/paper/01-setup.md:45-55,75`

> The partition requirement is now satisfied. But the maneuver has not resolved the problem --- it has relocated it.
>
> The logical partition does not solve the exhaustiveness problem. It translates it from a gap in the hypothesis space into an unassignable parameter in the likelihood function.

Solomonoff / finite-agent computational point.

Source: `papers/catch-all-collapse/paper/04-failed-defenses.md:114-120,128`

> **First, Solomonoff induction is uncomputable.** The Kolmogorov complexity $K(h)$ is not a computable function. The Solomonoff prior is a mathematical ideal that no finite agent can implement, even in principle.
>
> **Second, the prior is UTM-dependent.**
>
> **Third, the computability assumption is substantive.**
>
> Solomonoff induction reveals what a complete Bayesian epistemology would require: infinite computation and a uniquely correct language for describing hypotheses.

Scope-limited tractability point.

Source: `papers/catch-all-collapse/paper/04-failed-defenses.md:144`

> Bayesian methods for model comparison within a specified class are mathematically rigorous, computationally tractable, and empirically successful.

## 2. Evidence Individuation

Sources read: `papers/evidence-individuation/paper/00-abstract.md` through `papers/evidence-individuation/paper/08-conclusion.md`

### 2.1 Foundational Gap Argument

Abstract formulation.

Source: `papers/evidence-individuation/paper/00-abstract.md:7`

> We develop two independent arguments. First, a **foundational gap**: Bayes' theorem takes evidence $E$ as input, yet the framework provides no internal procedure for determining how to individuate observations into evidence items. The individuation chosen --- whether a patient's symptoms constitute one observation or three, whether ten news reports sharing a common source represent ten data points or one --- determines the posterior. The framework relies on an input it cannot produce.

Longer statement from the paper's setup.

Source: `papers/evidence-individuation/paper/01-setup.md:100-104`

> **Argument A: The Gap.** Bayesian epistemology, construed as a complete account of rational belief revision, is foundationally incomplete. The framework specifies how to update given evidence $E$ and a likelihood function $P(E \mid H)$, but provides no procedure for determining how to individuate observations into evidence items or how to determine their dependency structure. This is not a peripheral technical detail --- it is a load-bearing input to every application of the theorem. Carnap's total evidence requirement demands that the agent condition on all available evidence, but "all available evidence" is ambiguous when observations have hidden common causes. The framework presupposes that evidence arrives in a form the framework itself cannot produce.

### 2.2 Fragility Result

Abstract summary.

Source: `papers/evidence-individuation/paper/00-abstract.md:9`

> Second, a **fragility result**: misindividuation produces arbitrarily distorted posteriors that are undetectable by standard Bayesian self-consistency criteria. An agent who treats correlated observations as independent will compute posteriors that satisfy every standard criterion --- coherence, conditionalization, Dutch book immunity --- yet diverge from the correct values by more than 95 percentage points. The agent's information scales as $O(n)$ while the true information content is $O(1)$. No standard self-consistency check reveals the error.

Exact theorem statement.

Source: `papers/evidence-individuation/paper/03-the-fragility.md:48-52`

> **Theorem (Unbounded Posterior Divergence).** *Let $p > q$ (so $H$ favours $Z = 1$ more than $\neg H$ does), and let $\delta \in (0, 0.5)$. For any target divergence $D \in (0, 1)$ and any signal-to-noise separation $\varepsilon > 0$ with $p - q > \varepsilon$, there exists $N$ such that for all $n > N$:*
>
> $$|P_{\text{Alice}}(H \mid \mathbf{X}) - P_{\text{Bob}}(H \mid \mathbf{X})| > D$$
>
> *when $\mathbf{X} = \mathbf{1}$ (all observations positive).*

Exact 95.5pp asymptotic example.

Source: `papers/evidence-individuation/paper/03-the-fragility.md:84-88`

> To achieve $D$ close to 1, use a low base rate. When $\pi$ is small and $q > 0$, $P_{\text{Alice}}^*$ is small, and the gap approaches $1 - P_{\text{Alice}}^*$. With $\pi = 0.02$, $p = 0.7$, $q = 0.3$, and $\delta = 0.05$, the asymptotic gap is $1 - \frac{0.02 \times 0.7}{0.02 \times 0.7 + 0.98 \times 0.3} \approx 0.955$.

Exact information-scaling contrast.

Source: `papers/evidence-individuation/paper/03-the-fragility.md:64-78`

> Alice's log-likelihood ratio is $O(1)$: it converges to $\log(p/q)$ and stays there.
>
> Bob's log-likelihood ratio is $O(n)$: it grows linearly and without bound.

Concrete demo values used later in summaries.

Source: `papers/evidence-individuation/paper/07-computational-demos.md:16-24`

> n= 1:  Alice = 0.6800 (68.0%)    Bob = 0.680000 (68.00%)    Gap = 0.0000
> n= 5:  Alice = 0.7000 (70.0%)    Bob = 0.977442 (97.74%)    Gap = 0.2774
> n=10:  Alice = 0.7000 (70.0%)    Bob = 0.999468 (99.95%)    Gap = 0.2995
> n=20:  Alice = 0.7000 (70.0%)    Bob = 1.000000 (100.00%)    Gap = 0.3000
> n=50:  Alice = 0.7000 (70.0%)    Bob = 1.000000 (100.00%)    Gap = 0.3000

Source: `papers/evidence-individuation/paper/07-computational-demos.md:43-49`

> Prior:                 5.0%
> Dr. Alice (joint):     21.8%
> Dr. Bob (independent): 66.7%
> Divergence:            44.9 percentage points
> Bob/Alice ratio:       3.06x

### 2.3 The Five Self-Consistency Checks the Misindividuating Agent Passes

Important note: the theorem text numbers four items, but the paper repeatedly describes "five standard checks" by splitting the first item into two separate checks.

The theorem itself.

Source: `papers/evidence-individuation/paper/03-the-fragility.md:129-138`

> **Theorem (Undetectability).** *Bob's beliefs at every step of his sequential updating satisfy:*
>
> 1. **Probability axioms.** $P_{\text{Bob}}(H \mid \mathbf{X}) \in [0, 1]$, and $P_{\text{Bob}}(H \mid \mathbf{X}) + P_{\text{Bob}}(\neg H \mid \mathbf{X}) = 1$.
>
> 2. **Conditionalization.** Each sequential update $P_{n+1}(H) = \frac{P_n(H) \cdot P(X_{n+1} \mid H)}{P_n(H) \cdot P(X_{n+1} \mid H) + P_n(\neg H) \cdot P(X_{n+1} \mid \neg H)}$ is a valid application of Bayes' theorem.
>
> 3. **Dutch book immunity.** At every step, $P_{\text{Bob}}$ is a coherent probability function.
>
> 4. **Self-calibration under own model.** If data are generated from Bob's own model (i.i.d. observations), his posteriors are calibrated

The paper's own five-check breakdown from the verification note.

Source: `papers/evidence-individuation/paper/01-setup.md:107`

> All five checks (posteriors sum to 1, conditionalization, no Dutch book, probability axioms, self-calibration) PASS for the misindividuating agent.

For citation purposes, the five checks are:

1. Probability axioms
2. Posteriors sum to 1
3. Conditionalization
4. Dutch book immunity
5. Self-calibration under Bob's own model

### 2.4 Confidence Inflation: Current Draft Status

Important textual note: the requested paper files do not currently contain a `Confidence Inflation Lemma`. The current draft uses `Conjecture (Confidence Inflation)` with a stronger condition than the old `r_H > 0.5 > r_{\neg H}` restriction.

Current exact statement.

Source: `papers/evidence-individuation/paper/03-the-fragility.md:96-100`

> **Conjecture (Confidence Inflation).** *Under the setup of Section 3.1, suppose additionally that $p + q \geq 1$ --- that is, that the latent signal probabilities under $H$ and $\neg H$ sum to at least 1. Then for all $n \geq 2$, Bob's posterior is at least as far from the prior as Alice's. That is, $|P_{\text{Bob}}(H \mid \mathbf{X}) - \pi| \geq |P_{\text{Alice}}(H \mid \mathbf{X}) - \pi|$.*

Natural-language gloss.

Source: `papers/evidence-individuation/paper/03-the-fragility.md:121`

> in the natural parameter regime where $p + q \geq 1$, *double-counting evidence always inflates confidence*. An agent who mistakenly treats correlated observations as independent will be more confident in whichever direction the evidence points --- never less confident.

Asymptotic result actually proved.

Source: `papers/evidence-individuation/paper/03-the-fragility.md:111`

> *Proof (asymptotic case).* The asymptotic result holds broadly, for all parameters satisfying $r_H > r_{\neg H}$ (which follows from $p > q$ and $\delta < 0.5$).

Restriction requested in the task.

- The string `r_H > 0.5 > r_{\neg H}` does not appear in the requested paper files.
- The current paper instead uses `p + q \ge 1` for the finite-`n` conjecture and `r_H > r_{\neg H}` for the asymptotic proof.
- If the new paper intends to cite a "Confidence Inflation Lemma," that wording is out of date relative to the present draft.

### 2.5 Logical / Theoretical Reasoning Required for Individuation

Dependency-structure knowledge is explanatory knowledge.

Source: `papers/evidence-individuation/paper/01-setup.md:72-75`

> To use the correct joint likelihood, you need to know the dependency structure among your observations. You need to know whether the symptoms share a common cause, whether the reports share a source, whether the studies share subjects. This is *explanatory* knowledge --- knowledge about the causal structure of the world that generates your observations.
>
> But explanatory knowledge is what Bayesian updating is supposed to help you *acquire*.

Chicken-and-egg summary.

Source: `papers/evidence-individuation/paper/01-setup.md:88`

> Correct updating requires correct individuation. Correct individuation requires causal-structural knowledge. And in the cases that matter most --- frontier science, novel theoretical unifications, dependency structures that lie outside the agent's current conceptual repertoire --- causal-structural knowledge is precisely what the agent lacks and what the updating process cannot reliably supply.

Theory-laden individuation in gravitational lensing.

Source: `papers/evidence-individuation/paper/04-examples.md:36`

> the correct individuation literally requires the very theory that the observation might be used as evidence for.

Theory-laden individuation in electromagnetism.

Source: `papers/evidence-individuation/paper/04-examples.md:42-44`

> The "independent" bodies of evidence were correlated all along --- correlated through the shared underlying electromagnetic field that neither domain's theories acknowledged.

General conclusion.

Source: `papers/evidence-individuation/paper/08-conclusion.md:35`

> the inputs require the kind of theoretical, explanatory knowledge that inquiry is supposed to produce.

## 3. Winner Reversal

Source read: `papers/winner-reversal/paper/winner-reversal.md`

### 3.1 Theorem 1 (Fixed Prior Ratio Impossibility)

Source: `papers/winner-reversal/paper/winner-reversal.md:29-32`

> **Theorem 1.** **Let $\{H_1, H_2\}$ be a hypothesis space with priors $P(H_1), P(H_2)$ and likelihoods $P(E \mid H_1), P(E \mid H_2)$. Suppose $H_1$ wins: $P(H_1 \mid E) > P(H_2 \mid E)$. Now expand to $\{H_1, H_2, H_3\}$ with new priors $P'(H_1), P'(H_2), P'(H_3)$ satisfying:**
>
> $$(P'(H_1))/(P'(H_2)) = (P(H_1))/(P(H_2))$$
> **Then $H_1$ still wins against $H_2$: $P'(H_1 \mid E) > P'(H_2 \mid E)$. This holds regardless of $P'(H_3)$, $P(E \mid H_3)$, or the absolute values of $P'(H_1)$ and $P'(H_2)$.**

Immediate corollary.

Source: `papers/winner-reversal/paper/winner-reversal.md:44`

> **Corollary.** Proportional redistribution (taking the same fraction from each prior to fund $H_3$) preserves the prior ratio and therefore cannot cause winner reversal.

### 3.2 Theorem 2 (Reversal Under Asymmetric Redistribution)

Source: `papers/winner-reversal/paper/winner-reversal.md:51`

> **Theorem 2.** **For any pair of hypotheses $\{H_1, H_2\}$ where $H_1$ wins, there exists a hypothesis $H_3$ and a prior redistribution such that $H_2$ wins in $\{H_1, H_2, H_3\}$ and $H_3$ does not win.**

Constructive result used in the proof.

Source: `papers/winner-reversal/paper/winner-reversal.md:55-64`

> Choose any $H_3$ with $P(E \mid H_3)$ small enough that $H_3$ will not win (e.g., $P(E \mid H_3) = 0$).
>
> Choosing such $\delta$ gives $P'(H_2 \mid E) > P'(H_1 \mid E)$. Since $P(E \mid H_3) = 0$, we have $P'(H_3 \mid E) = 0$, so $H_3$ does not win.

### 3.3 Subdivision Variant

Ecology example.

Source: `papers/winner-reversal/paper/winner-reversal.md:119-124`

> **Consistent decomposition:** With sub-likelihoods that average to 0.70 --- specifically $P(E \mid H_{1A}) = 0.60$ and $P(E \mid H_{1B}) = 0.82$ (weighted average: $0.60 \times \frac{30}{55} + 0.82 \times \frac{25}{55} = 0.70$) --- the composite predator posterior is guaranteed to equal the original $0.631$. No reversal at the composite level.
>
> But at the individual level, **both** sub-mechanisms lose to climate:
>
> $$P'(H_{1A} \mid E) = \frac{0.60 \times 0.30}{0.610} = 0.295, \quad P'(H_{1B} \mid E) = \frac{0.82 \times 0.25}{0.610} = 0.336, \quad P'(H_2 \mid E) = \frac{0.50 \times 0.45}{0.610} = 0.369$$
> Climate wins over every individual predator mechanism ($0.369 > 0.336 > 0.295$), even though the likelihoods are fully consistent with the original composite and the "Invasive Predator" composite posterior ($0.295 + 0.336 = 0.631$) is unchanged.

Medical example.

Source: `papers/winner-reversal/paper/winner-reversal.md:178-181`

> **Consistent decomposition:** With $P(E \mid H_{1A}) = 0.85$ and $P(E \mid H_{1B}) = 0.75$ (averaging to $0.80$):
>
> $$P'(H_{1A} \mid E) = \frac{0.170}{0.500} = 0.340, \quad P'(H_{1B} \mid E) = \frac{0.150}{0.500} = 0.300, \quad P'(H_2 \mid E) = \frac{0.180}{0.500} = 0.360$$
> **Healthy wins at the individual level** ($0.360 > 0.340 > 0.300$), even though the composite Disease posterior is exactly $0.640$ --- unchanged.

General subdivision takeaway.

Source: `papers/winner-reversal/paper/winner-reversal.md:246,257`

> **Subdivision naturally breaks proportionality.** When $H_1$ is split into $H_{1A}$ and $H_{1B}$, the prior mass of $H_1$ is divided while $H_2$ keeps its full share.
>
> **Consistent decomposition does not escape the problem.** Even when the sub-likelihoods are constrained to average to the original composite --- neutralising the objection that the decomposition "changed the evidence" --- individual sub-hypotheses can still lose to the competing hypothesis (as demonstrated in the consistent-decomposition examples in Sections 4 and 5).

Also potentially useful if a formal addition/subdivision impossibility is needed.

Source: `papers/winner-reversal/paper/winner-reversal.md:336-342`

> **Theorem 3 (Impossibility of Well-Behaved Hypothesis Birth).** *No hypothesis-birth rule can simultaneously satisfy the following three properties:*
>
> **(a) Ordering Preservation Under Addition.**
>
> **(b) Naturality Under Subdivision.**
>
> **(c) Non-Triviality.**

### 3.4 Likelihoodist Comparison

Source: `papers/winner-reversal/paper/winner-reversal.md:278-282`

> **Response:** This is false for at least one prominent alternative. In a likelihoodist framework (Royall 1997; Sober 2008), the evidence for $H_1$ over $H_2$ is measured by the likelihood ratio $P(E \mid H_1) / P(E \mid H_2)$. This ratio is a property of the two hypotheses and the evidence alone --- it does not depend on the hypothesis space, the priors, or the existence of any other hypothesis. Adding $H_3$ cannot change the likelihood ratio between $H_1$ and $H_2$.
>
> In the Bayesian framework, by contrast, the posterior ratio $P(H_1 \mid E) / P(H_2 \mid E)$ depends on the prior ratio, which depends on how mass is distributed across the full hypothesis space. Winner reversal is a *specifically Bayesian* pathology, not a generic framing effect.

## 4. High-Level Citation Notes

1. `catch-all-collapse` is cleanly citeable for:
   - Posterior indeterminacy as dependence on free catch-all likelihood
   - Exact 22.4% to 59.3% range
   - Exact Corollary 4 ratio-invariance statement
   - 75pp sequential divergence after 8 evidence items

2. `evidence-individuation` is cleanly citeable for:
   - Foundational gap formulation
   - Unbounded divergence theorem and exact 95.5pp example
   - O(1) vs O(n) information-scaling claim
   - Undetectability / five-check result

3. `evidence-individuation` is not currently cleanly citeable for a "Confidence Inflation Lemma" phrased that way.
   - The current draft contains a `Conjecture (Confidence Inflation)` with condition `p + q >= 1`.
   - If the new paper wants exact fidelity to current wording, cite it as a conjecture, not a lemma.

4. `winner-reversal` is cleanly citeable for:
   - Theorem 1 fixed-prior-ratio impossibility
   - Theorem 2 asymmetric-redistribution possibility
   - consistent-decomposition subdivision reversals
   - the likelihoodist invariance contrast
