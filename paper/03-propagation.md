## 3. Propagation: The Arbitrariness Isn't Small

The catch-all trilemma (Section 2) established that the catch-all likelihood $\lambda = P(E \mid H_c)$ is either assigned arbitrarily, left unspecified, or eliminated by an unjustified exhaustiveness claim. This section asks the quantitative follow-up: *how much does the arbitrary parameter matter?* We prove that the indeterminacy introduced by $\lambda$ is not a rounding error that can be safely ignored. It is a dominant source of variation in posterior calculations, producing spreads of tens of percentage points in realistic scenarios. Moreover, the indeterminacy grows with sequential updating rather than washing out --- two agents who agree on everything except $\lambda$ will *diverge* over time, not converge.

We also prove, and state honestly, a structural limitation of this result: the catch-all controls absolute confidence in named hypotheses, not their relative ranking. The ratio $P(H_i \mid E) / P(H_j \mid E)$ is invariant under changes to $\lambda$. This means the catch-all cannot reverse the ordering among named hypotheses. What it *can* do is shift an agent's confidence from 90% to 30%, or make the catch-all itself the dominant hypothesis. The difference between "I am 90% confident this theory is correct" and "I am 30% confident" is epistemically enormous, even when both agents agree on which named theory is best.

### 3.1 Setup and Notation

We work with a hypothesis space $\mathcal{H} = \{H_1, \ldots, H_n, H_c\}$, where the $H_i$ are named (conceived) hypotheses and $H_c$ is the catch-all. Denote:

- $p_i = P(H_i)$ for the named priors, $p_c = P(H_c)$ for the catch-all prior, with $\sum_{i=1}^{n} p_i + p_c = 1$.
- $l_i = P(E \mid H_i)$ for the named likelihoods.
- $\lambda = P(E \mid H_c)$ for the catch-all likelihood, treated as a free parameter in $[0, 1]$.
- $S = \sum_{j=1}^{n} p_j \, l_j$, the total evidence contributed by named hypotheses.

These quantities are all the inputs to a single Bayesian update. The named priors $p_i$ and likelihoods $l_i$ may themselves involve judgment, but they are at least *about something definite*: how probable is a specific theory, and how well does that theory predict the evidence? The catch-all likelihood $\lambda$, by contrast, is about how well *theories you have not thought of* predict the evidence. The propagation theorem quantifies how this single unknowable parameter shapes the entire posterior distribution.

### 3.2 The Posterior Indeterminacy Theorem

**Theorem (Posterior Indeterminacy).** *Under the setup above, and provided $P(E) = S + p_c \lambda > 0$ (i.e., the evidence is not impossible given all hypotheses combined), for each named hypothesis $H_i$:*

$$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$

*and for the catch-all:*

$$P(H_c \mid E) = \frac{p_c \, \lambda}{S + p_c \, \lambda}$$

*Proof.* By Bayes' theorem, $P(H_i \mid E) = P(E \mid H_i) \, P(H_i) / P(E)$. The total evidence, by the law of total probability applied to the partition $\{H_1, \ldots, H_n, H_c\}$, is:

$$P(E) = \sum_{j=1}^{n} P(E \mid H_j) \, P(H_j) + P(E \mid H_c) \, P(H_c) = S + p_c \, \lambda$$

Substituting: $P(H_i \mid E) = p_i \, l_i / (S + p_c \, \lambda)$. The catch-all posterior follows identically: $P(H_c \mid E) = p_c \, \lambda / (S + p_c \, \lambda)$. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_theorem() -->

The result is elementary --- it is simply Bayes' theorem with the total evidence written explicitly. Its importance lies not in its difficulty but in what it makes visible. The posterior of every named hypothesis is a function of $\lambda$ through the denominator $S + p_c \lambda$. This is a hyperbolic dependence: $P(H_i \mid E)$ is a smooth, monotonically decreasing function of $\lambda$, with its maximum at $\lambda = 0$ and its minimum at $\lambda = 1$. The catch-all likelihood does not enter as a correction term or a higher-order effect. It sits in the denominator, on equal footing with $S$, scaling the absolute value of every posterior simultaneously.

The question is now: how large is this scaling?

### 3.3 Corollary 1: The Range of Indeterminacy

**Corollary 1 (Range).** *Provided $S > 0$ (i.e., at least one named hypothesis assigns nonzero probability to the evidence), as $\lambda$ varies over $[0, 1]$, the posterior $P(H_i \mid E)$ ranges over the interval:*

$$\left[\frac{p_i \, l_i}{S + p_c}, \; \frac{p_i \, l_i}{S}\right]$$

*The width of this interval is:*

$$W(H_i) = \frac{p_i \, l_i \, p_c}{S \, (S + p_c)}$$

*Proof.* The denominator $S + p_c \lambda$ is minimized at $\lambda = 0$ (giving $S$) and maximized at $\lambda = 1$ (giving $S + p_c$). Since $p_i l_i \geq 0$, the posterior $P(H_i \mid E) = p_i l_i / (S + p_c \lambda)$ is a decreasing function of the denominator, hence maximized at $\lambda = 0$ and minimized at $\lambda = 1$. The width is:

$$W(H_i) = \frac{p_i \, l_i}{S} - \frac{p_i \, l_i}{S + p_c} = p_i \, l_i \cdot \frac{(S + p_c) - S}{S(S + p_c)} = \frac{p_i \, l_i \, p_c}{S(S + p_c)} \quad \square$$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_1() -->

To see what this means concretely, consider the theory comparison scenario used in Demonstration 1 (Section 6). Three competing theories --- an established theory $H_1$, a newer rival $H_2$, and an older theory $H_3$ --- have base priors $(0.45, 0.20, 0.10)$ and likelihoods $(0.6, 0.85, 0.15)$ for a particular body of evidence $E$, with a catch-all prior of $p_c = 0.25$. As $\lambda$ varies from 0 to 1 while $p_c$ ranges from 0.01 to 0.50 (with named priors rescaled proportionally), the posterior of the established theory ranges from 22.4% to 59.3% --- a spread of 37 percentage points.

<!-- Verified numerically: see demos/demo1_sensitivity_surface.py -->

The difference between 22% confidence and 59% confidence is not an academic nuance. It is the difference between "the established theory is one possibility among several, and the catch-all may well be correct" and "the established theory is the clear frontrunner with more than twice the probability of any alternative." An agent reporting a 59% posterior is making a substantially different epistemic claim from an agent reporting 22%, yet the two numbers differ only in what value was plugged in for $\lambda$ --- a parameter that, as Section 2 argued, has no principled basis for determination.

### 3.4 Corollary 2: The Indeterminacy Does Not Vanish

A natural Bayesian response to the range result is to suggest that in practice, the catch-all prior $p_c$ is small, and therefore the indeterminacy is small. Corollary 2 shows this response fails.

**Corollary 2 (Non-negligible indeterminacy).** *If $p_c > 0$ and $p_i l_i > 0$, then $W(H_i) > 0$. Moreover, $W(H_i)$ is strictly increasing in $p_c$.*

*Proof.* Since $p_i l_i > 0$, $S > 0$, $S + p_c > 0$, and $p_c > 0$, every factor in $W(H_i) = p_i l_i \, p_c / [S(S + p_c)]$ is positive, so $W > 0$.

For the monotonicity claim, let $f(p_c) = p_c / (S + p_c)$. Then $W = (p_i l_i / S) \cdot f(p_c)$, and:

$$f'(p_c) = \frac{S}{(S + p_c)^2} > 0$$

so $W$ is strictly increasing in $p_c$. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_2() -->

*Proof scope note.* The monotonicity proof above holds with $S$ treated as a constant --- that is, it shows that $W$ increases in $p_c$ when the named likelihoods and named priors are held fixed. In practice, the sum-to-one constraint $\sum p_i + p_c = 1$ means that increasing $p_c$ requires decreasing the named priors, which changes $S$. Under this coupled constraint, the formal proof does not directly apply. Numerical verification across a range of scenarios confirms that the qualitative conclusion still holds --- larger $p_c$ produces larger $W$ --- but the formal monotonicity result should be understood as applying to the fixed-$S$ case. The substantive point is unaffected: there is no regime with $p_c > 0$ in which $W = 0$.

The corollary says two things. First, the indeterminacy is *exactly zero* only when $p_c = 0$ --- that is, only when the agent is certain that one of the named hypotheses is true. Any degree of humility about the completeness of one's hypothesis space, however small, creates indeterminacy. Second, greater humility creates *more* indeterminacy, monotonically (in the fixed-$S$ regime, and numerically across the sum-to-one constraint). The agent who follows Shimony's tempering condition --- who maintains non-negligible probability for unconceived alternatives --- is precisely the agent for whom the catch-all indeterminacy is largest.

This creates what might be called the *humility-precision dilemma*. The epistemically responsible Bayesian, who assigns $p_c > 0$ to reflect the historical track record of unconceived alternatives (Section 1.4), pays a price: her posteriors become less determinate. The agent who dogmatically sets $p_c = 0$ gets precise posteriors, but at the cost of asserting that her hypothesis space is certainly complete --- a claim that the history of science repeatedly falsifies. Bayesian epistemology forces a choice between humility and determinacy, and there is no principled way to navigate the tradeoff because $\lambda$ is unknown.

To be clear about what makes this a dilemma rather than a feature: the issue is not that the formalism propagates uncertainty --- that would be a feature. The issue is that the uncertainty being propagated originates from a forced arbitrary choice (the assignment of $\lambda$), not from a genuine reflection of the agent's epistemic state. Correct uncertainty propagation from an arbitrary input produces arbitrary output.

### 3.5 The "Small Prior" Defense Does Not Work

"Just assign the catch-all a small prior" is one of the most common informal responses to the catch-all problem. If $p_c$ is tiny, then $p_c \lambda$ is tiny regardless of $\lambda$, so the posterior is approximately $p_i l_i / S$. Problem solved?

No. The product $p_c \cdot \lambda$ is what matters, and it requires knowledge of *both* factors. A small $p_c$ with a large $\lambda$ can produce a substantial $p_c \lambda$; a moderate $p_c$ with a small $\lambda$ can produce a negligible one. The "small prior" defense works only if $p_c \ll S$ --- that is, only if the agent is confident that even when unconceived alternatives perfectly predict the evidence ($\lambda = 1$), the catch-all term is still negligible. This is the claim that the probability of all unconceived alternatives combined is much smaller than the total evidence-weighted probability of the conceived alternatives. For an agent in a field where the true theory has historically been unconceived, this is not warranted confidence; it is historical blindness.

Furthermore, $W(H_i) \approx p_i l_i \, p_c / S^2$ when $p_c$ is small. The indeterminacy shrinks *linearly* with $p_c$, not quadratically. A catch-all prior of $p_c = 0.10$ --- a modest 10%, arguably too low given the historical record --- still produces indeterminacy at approximately ten percent of the limiting rate (the rate at which $W$ grows as $p_c \to 1$).

### 3.6 Corollary 3: Catch-All Dominance

The indeterminacy is not merely about *how confident* one is in named hypotheses. It also determines whether the catch-all itself is the most probable hypothesis after updating.

**Corollary 3 (Catch-all dominance).** *The catch-all posterior is $P(H_c \mid E) = p_c \lambda / (S + p_c \lambda)$. At $\lambda = 1$:*

$$P(H_c \mid E) = \frac{p_c}{S + p_c}$$

*If $p_c > S$, then at $\lambda = 1$ the catch-all posterior exceeds every named hypothesis posterior.*

*Proof.* The catch-all posterior formula follows from the theorem. At $\lambda = 1$, each named posterior is $p_i l_i / (S + p_c)$. The catch-all posterior $p_c / (S + p_c)$ exceeds $p_i l_i / (S + p_c)$ if and only if $p_c > p_i l_i$. Since $S = \sum_j p_j l_j \geq p_i l_i$ for any $i$, the condition $p_c > S$ implies $p_c > p_i l_i$ for all $i$. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_3() -->

The condition $p_c > S$ is not exotic. It holds whenever the total evidence-weighted probability of named hypotheses is less than the catch-all prior. In the verification scenario ($p = (0.3, 0.2, 0.1)$, $p_c = 0.4$, $l = (0.8, 0.3, 0.5)$), we have $S = 0.35 < 0.40 = p_c$, so at $\lambda = 1$ the catch-all posterior is $0.40 / 0.75 \approx 53\%$ --- exceeding every named hypothesis. The leading named hypothesis $H_1$ achieves only $0.24 / 0.75 = 32\%$.

This means the catch-all likelihood determines not merely the precision of one's posterior but the qualitative structure of one's beliefs. At $\lambda = 0$, the catch-all is invisible and $H_1$ is confidently favored. At $\lambda = 1$, the catch-all dominates and no named hypothesis commands majority support. The same priors, the same named likelihoods, the same evidence --- but a different qualitative conclusion, driven entirely by the unknowable $\lambda$.

### 3.7 Corollary 4: What the Catch-All Cannot Do (Ratio Invariance)

The preceding results paint a stark picture of indeterminacy. But intellectual honesty requires stating what the catch-all does *not* control.

**Corollary 4 (Ratio invariance).** *For any two named hypotheses $H_i$, $H_j$ with $p_j l_j > 0$:*

$$\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i \, l_i}{p_j \, l_j}$$

*This ratio is independent of $\lambda$.*

*Proof.* Dividing the posterior formulas:

$$\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i l_i / (S + p_c \lambda)}{p_j l_j / (S + p_c \lambda)} = \frac{p_i l_i}{p_j l_j}$$

The common denominator $S + p_c \lambda$ cancels. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_4() -->

This result is critical for an honest assessment of the propagation problem. It means the catch-all likelihood *cannot reverse the ordering among named hypotheses*. If $H_1$ beats $H_2$ at $\lambda = 0$, then $H_1$ beats $H_2$ at every $\lambda$. The ratio of their posteriors is fixed by the named priors and likelihoods alone, with no dependence on the catch-all. A Bayesian who is told "the relative ranking of your named theories is immune to the catch-all" has a genuine response to a certain class of concerns.

But this response, while correct, is more limited than it might first appear. What the catch-all *does* control, even given ratio invariance, is:

1. **Absolute confidence.** The ratio $P(H_1 \mid E) / P(H_2 \mid E)$ may be constant, but the absolute values are not. If $H_1$ beats $H_2$ with a ratio of 4:1, this is compatible with posteriors of $(0.80, 0.20)$ or $(0.20, 0.05)$ --- the latter leaving 75% of the probability mass on the catch-all. The statement "I am 80% confident in $H_1$" and the statement "I am 20% confident in $H_1$" are profoundly different epistemic positions, even though both agree that $H_1$ is four times as probable as $H_2$.

2. **Whether the catch-all dominates.** Corollary 3 showed that the catch-all can become the most probable single hypothesis. Ratio invariance does not prevent this. It only guarantees that the *named* hypotheses maintain their relative ordering among themselves. The catch-all is a separate competitor, and its posterior is entirely $\lambda$-dependent.

3. **Practical decision-making.** Many decisions depend on absolute confidence, not just relative ranking. Whether to fund a research program based on theory $H_1$, whether to base policy on it, whether to treat it as established science --- these depend on whether $P(H_1 \mid E)$ is 80% or 20%, not on whether $H_1$ beats $H_2$. The ratio is a fact about the comparison; the absolute posterior is a fact about the world.

The ratio invariance result is thus a genuine constraint on the catch-all problem, but it leaves the problem devastating for Bayesian epistemology. The catch-all controls absolute confidence and catch-all dominance --- the aspects of the posterior that matter most for the epistemic and practical conclusions Bayesians draw.

### 3.8 Sequential Updating: Divergence, Not Convergence

The results above concern a single update. A natural hope is that whatever indeterminacy arises from one update might diminish as more evidence accumulates --- that the "priors wash out" phenomenon extends to the catch-all likelihood. Demonstration 2 (Section 6) tests this directly, and the answer is sobering.

Two agents --- call them Agent 1 and Agent 2 --- begin with identical priors $(0.30, 0.30, 0.15)$ for three named hypotheses and $p_c = 0.25$ for the catch-all. They observe the same sequence of eight evidence items, with the same named likelihoods for each item. They differ in exactly one respect: Agent 1 assigns $\lambda = 0.1$ (unconceived alternatives are unlikely to predict the evidence), while Agent 2 assigns $\lambda = 0.8$ (unconceived alternatives are moderately likely to predict it).

<!-- Verified numerically: see demos/demo2_divergent_agents.py -->

After all eight evidence items, Agent 1 holds $P(H_1 \mid E) = 96\%$ --- near certainty that $H_1$ is correct. Agent 2 holds $P(H_1 \mid E) = 21\%$ --- substantial doubt, with the catch-all posterior at $P(H_c \mid E) = 78\%$. Agent 1 is a confident endorser of $H_1$. Agent 2 thinks something entirely outside the named space is probably true. Both are "rational" by Bayesian standards. Both have processed the evidence correctly according to Bayes' theorem. They have reached opposite practical conclusions.

Moreover, the divergence *increases* over time. After the first evidence item, the gap in their $H_1$ posteriors is 18 percentage points. After all eight items, it is 75 percentage points. Each piece of evidence does not narrow the disagreement --- it amplifies it. This happens because $\lambda$ enters *every* update. Unlike a prior, which enters once and whose influence diminishes as evidence accumulates, the catch-all likelihood is a structural feature of every application of Bayes' theorem to the updated hypothesis space. It compounds rather than washes out.

This directly challenges the most common Bayesian defense of prior sensitivity: that differences in priors are swamped by sufficient evidence (Savage 1954; Edwards, Lindman, and Savage 1963). <!-- CITATION_NEEDED: verify specific convergence theorem references --> The convergence theorems apply to agents who differ in their priors but agree on the likelihood function. When agents differ in $\lambda$ --- a likelihood, not a prior --- the convergence theorems do not apply. There is no theorem guaranteeing that agents with different catch-all likelihoods converge, and the demonstration shows they do not. The "priors wash out" defense is a defense against a different problem.

Unlike a coin whose bias can be estimated from data, $\lambda$ is not an empirical parameter. No sequence of observations constrains it, because any observation is consistent with any $\lambda \in [0,1]$. The catch-all says "the true theory is something I haven't thought of," and no amount of evidence tells you what that unconceived theory would predict about the next observation. The divergence between agents with different $\lambda$ values is therefore permanent and principled, not a temporary disagreement that evidence could resolve.

### 3.9 Honest Assessment

The propagation theorem does not show that Bayesian inference produces arbitrary results. It shows something more precise: in open-world settings, posteriors depend continuously on an unknowable parameter, and the range of this dependence is large enough to change qualitative conclusions about absolute confidence and catch-all dominance (Corollaries 1--3; Demonstrations 1--2), even though it cannot change relative rankings among named hypotheses (Corollary 4). The indeterminacy is specific to open-world reasoning and does not arise when $p_c = 0$ by construction.

#### Objection: Ratio Invariance Makes the Catch-All Problem Tolerable

The strongest response to the propagation results appeals directly to Corollary 4. A Bayesian might argue: "What I really care about is which theory is best, not my absolute confidence in it. The relative ranking is invariant, so the catch-all problem affects only the *calibration* of my confidence, not the *direction* of my beliefs. I can still use Bayesian reasoning to compare theories, and that is what matters for science."

#### Response

This objection has real force, and we have presented Corollary 4 precisely to ensure it gets a fair hearing. The relative ranking among named hypotheses is genuinely robust to the catch-all --- this is a mathematical fact, and any critique of Bayesian epistemology that ignores it is overstating its case.

But the objection asks us to accept that absolute confidence does not matter, and this we cannot grant. Consider three contexts where absolute confidence is essential:

*Practical decisions.* Whether to deploy a medical treatment, invest in infrastructure, or launch a space mission depends on how likely the underlying theory is to be correct --- not merely on whether it is the best available theory. An agent at 90% and an agent at 30% will make different (and rationally different) decisions, even if both agree on the ranking.

*Theory acceptance.* Scientific practice involves deciding whether a theory is sufficiently well-established to treat as approximate truth. The difference between "59% case for $H_1$" and "22% case for $H_1$" (the range from Demonstration 1) is the difference between treating $H_1$ as a working foundation and treating the field as unsettled.

*Calibration.* Bayesian epistemology aspires to provide *calibrated* credences that match actual frequencies of being correct. If the absolute posterior is indeterminate, calibration is impossible --- the agent does not know whether her 60% is really 60%, because the number depends on $\lambda$.

The ratio invariance result constrains the propagation problem but does not resolve it. What remains undermines Bayesian epistemology's central claim: that rational agents have *definite* degrees of belief updated in response to evidence. In open-world settings, the degrees of belief are functions of a parameter the agent cannot determine.

### 3.10 Summary

The Posterior Indeterminacy Theorem and its corollaries establish a precise picture of how the catch-all infects Bayesian inference:

- Every named posterior is a hyperbolic function of $\lambda$, with range $[p_i l_i / (S + p_c), \; p_i l_i / S]$ (Corollary 1).
- This range is non-zero whenever $p_c > 0$ and strictly increases with $p_c$ (Corollary 2). The "small prior" defense does not eliminate the problem; it merely attenuates it, and at the cost of asserting confidence in the completeness of one's hypothesis space.
- The catch-all can dominate all named hypotheses (Corollary 3), making the qualitative structure of the posterior $\lambda$-dependent.
- The relative ranking of named hypotheses is $\lambda$-invariant (Corollary 4). This is a genuine structural constraint that limits what the catch-all can do.
- Under sequential updating, the indeterminacy compounds rather than washing out, producing divergence between agents with different $\lambda$ values (Demonstration 2).

The catch-all problem is not a rounding error. It produces indeterminacy that affects absolute confidence, catch-all dominance, and calibration --- while leaving relative rankings intact (Corollary 4). The things it *can* do are sufficient to show that Bayesian inference in open-world settings does not yield the definite posteriors its proponents advertise.

Section 4 examines whether the standard Bayesian defenses --- convergence theorems, subjective coherence, maximum entropy, algorithmic priors, and conditioning on the model class --- can rescue the framework from this result.

### References

- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Edwards, W., Lindman, H., and Savage, L. J. (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review*, 70(3), 193--242. <!-- CITATION_NEEDED: verify exact pages -->
- Savage, L. J. (1954). *The Foundations of Statistics*. Wiley.
- Shimony, A. (1970). "Scientific Inference." In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories*, 79--172. Pittsburgh: University of Pittsburgh Press.
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.
