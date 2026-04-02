## 4. Failed Defenses

The catch-all trilemma (Section 2) and the propagation results (Section 3) present a structural challenge to Bayesian epistemology: in open-world reasoning, posteriors depend on an unassignable parameter, and this dependence is not small. This section considers fourteen defenses a Bayesian might offer. We present each at its strongest before showing why it fails against the specific problem of the catch-all likelihood. Where a defense has partial validity --- where it succeeds in a restricted domain or establishes something genuinely useful --- we say so.

**Sections 4.1--4.4: Framework-internal repairs** --- convergence, coherence, MaxEnt, and Solomonoff induction. These attempt to fix Bayesianism from within, using the framework's own resources to resolve or dissolve the catch-all problem.

### 4.1 "Priors Wash Out" --- The Convergence Defense

#### The Defense, Steelmanned

The most natural Bayesian response to worries about arbitrary inputs is the appeal to convergence. The core result, associated with Savage and further developed by Edwards, Lindman, and Savage (1963, pp. 193--242), states that Bayesian agents with different priors but the same likelihood function will, given enough evidence, converge to the same posterior. This is not a vague promissory note; it is a theorem. Under regularity conditions, the posterior is asymptotically dominated by the likelihood, and the prior's influence shrinks to zero.

The strongest version runs: Alice gives quantum mechanics a prior of 0.6, Bob gives it 0.3. No matter. As evidence accumulates, the likelihood overwhelms the prior disagreement. Provided both agents assign non-zero prior to the true hypothesis, their posteriors converge. Earman (1992) treats convergence as one of the most important results in Bayesian theory, discussing it as the principal Bayesian response to the problem of objectivity. Howson and Urbach (2006, 3rd ed.) treat convergence as the Bayesian answer to the problem of the priors: subjectivity is epistemically tolerable because it is epistemically temporary.

#### Why It Fails Against the Catch-All

The convergence defense addresses the wrong parameter. The relevant convergence results --- the merging of opinions theorem (Blackwell and Dubins 1962, pp. 882--886), which requires that agents share the same likelihood functions, and Doob's consistency theorem (Doob 1949, pp. 23--27), which assumes the true hypothesis is in the agent's hypothesis space --- concern the prior $P(H_i)$. They show that differences in prior probability assignments wash out under sufficient evidence. But the catch-all problem is primarily about the likelihood $P(E \mid H_c)$, not the prior $P(H_c)$. These are structurally different quantities, and the convergence theorems do not apply to the latter.

Recall the posterior with a catch-all: $P(H_i \mid E) = P(E \mid H_i) P(H_i) / [S + P(E \mid H_c) P(H_c)]$, where $S = \sum_j P(E \mid H_j) P(H_j)$. Convergence theorems show that $P(H_i)$ in the numerator eventually reflects evidence rather than the initial assignment. But $P(E \mid H_c)$ appears in the denominator and enters *every update*. It is not a prior that gets refined --- it is a likelihood, used as given at each step of conditionalization.

Convergence theorems assume the likelihood function is *fixed and known*. When two agents share the same likelihoods but differ in priors, convergence follows. When they differ in catch-all likelihoods, they have different likelihood functions. The convergence theorems do not speak to this case. Their preconditions are violated.

The numerical consequences are stark. Consider two agents who agree on everything --- same priors $P(H_1) = 0.30$, $P(H_2) = 0.25$, $P(H_3) = 0.15$, $P(H_c) = 0.30$ and same named likelihoods $P(E \mid H_1) = 0.7$, $P(E \mid H_2) = 0.4$, $P(E \mid H_3) = 0.3$ --- except the catch-all likelihood. Alice sets $P(E \mid H_c) = 0.1$; Bob sets $P(E \mid H_c) = 0.8$. (This is a distinct scenario from the Alice/Bob example in Section 2.1, which used $P(E \mid H_3) = 0.6$ and $P(E \mid H_c) = 0.9$ for Bob; the present scenario uses different named likelihoods to isolate convergence failure under repeated updating.) After observing 20 pieces of identical evidence:

<!-- Verified numerically: see verification/check_section4_defenses.py, verify_convergence_failure() -->

| Updates | Alice $P(H_1 \mid E)$ | Bob $P(H_1 \mid E)$ | Difference |
|:---:|:---:|:---:|:---:|
| 1 | 0.546 | 0.353 | 0.193 |
| 5 | 0.945 | 0.333 | 0.613 |
| 10 | 0.997 | 0.208 | 0.789 |
| 20 | 1.000 | 0.065 | 0.935 |

The agents do not converge. They *diverge*. After 20 updates, Alice is essentially certain that $H_1$ is correct, while Bob assigns it barely 6% probability. Bob's posterior is instead dominated by the catch-all, at $P(H_c \mid E) \approx 0.94$. The reason is structural: Alice's catch-all has a likelihood ratio of $P(E \mid H_c) / P(E \mid H_1) = 0.1/0.7 \approx 0.14$, so each piece of evidence shrinks the catch-all's posterior. Bob's catch-all has a likelihood ratio of $0.8/0.7 \approx 1.14$, so each piece of evidence *grows* the catch-all's posterior. Evidence pushes them in opposite directions.

This is not a pathological edge case. Bob is simply expressing the view that unconceived alternatives are at least as good at predicting the evidence as the best named theory --- a defensible position given the historical track record. And yet it produces a posterior that diverges without bound from Alice's.

The convergence defense has a second failure. Even when $P(E \mid H_c)$ is low enough for the catch-all to shrink, convergence theorems require that the *true hypothesis* is in the agent's space. If the true theory is in the catch-all --- as it historically often has been --- then the agent converges toward the best *false* theory. The priors wash out in favor of the wrong hypothesis, and this process looks like successful Bayesian reasoning from the agent's perspective.

#### Partial Validity

The convergence theorems are genuine and important. In closed-world problems where the hypothesis space is truly exhaustive and all likelihoods are known, convergence provides a powerful guarantee. The defense fails not because the theorems are wrong, but because the catch-all problem violates their preconditions in exactly the cases where Bayesian epistemology is supposed to do its most important work.

### 4.2 "Subjective Bayes: Any Coherent Prior Is Fine"

#### The Defense, Steelmanned

The subjective Bayesian tradition, developed by de Finetti (1937, pp. 1--68) and Savage (1954), offers a different response: abandon the search for uniquely correct priors and likelihoods. Rationality, on this view, is *coherence* --- the avoidance of Dutch Books (sets of bets that guarantee a net loss). The Dutch Book theorem shows that any incoherent set of credences can be exploited by a bookie, and conversely, any coherent set cannot (Ramsey 1926, pp. 156--198; de Finetti 1937, pp. 1--68).

The strongest version acknowledges the catch-all problem and embraces it. Different agents may assign different values to $P(E \mid H_c)$. This is fine, the subjectivist says, because different people have different background information and intuitions. What matters is that each individual's beliefs are internally consistent. Over time, those with better catch-all assignments will make better predictions. Howson and Urbach (2006, 3rd ed.) develop this line, arguing that subjectivity honestly represents uncertainty rather than papering over it with false objectivity.

#### Why It Concedes the Point

The subjective defense does not resolve the catch-all problem. It accepts it. And in accepting it, it concedes that Bayesian epistemology cannot, even in principle, determine what an agent should believe about scientific hypotheses in open-world settings.

The coherence requirement is *trivially satisfiable* with respect to the catch-all. Any value of $P(E \mid H_c)$ in $[0, 1]$ is coherent. Setting $P(E \mid H_c) = 0.01$ is coherent. Setting $P(E \mid H_c) = 0.99$ is coherent. The resulting posteriors are wildly different --- as verified numerically, the posterior for the leading hypothesis ranges from 0.32 to 0.59 in a standard three-hypothesis scenario as $P(E \mid H_c)$ varies across its full range --- but both assignments avoid Dutch Books. Coherence does not constrain the catch-all at all.

<!-- Verified numerically: see verification/check_section4_defenses.py, verify_coherence_trivial() -->

This means that two "rational" subjective Bayesians, facing identical evidence, can reach opposite conclusions. Alice walks away confident in $H_1$; Bob walks away thinking the catch-all dominates. Both are coherent. Both updated correctly given their assumptions. Neither can accuse the other of irrationality. And neither the framework nor the evidence provides any way to adjudicate between them.

If this is what Bayesian epistemology amounts to --- "your posterior is whatever it is, and as long as you're coherent, you're rational" --- then Bayesianism is not an epistemology. It is a *consistency constraint*. Useful, certainly: coherence rules out some clearly irrational belief states. But a consistency constraint is not a theory of how evidence bears on hypotheses. Boolean logic is also a consistency constraint, and no one claims it is a complete epistemology.

The comparison here is not to an external ideal but to Bayesianism's own advertised claims. When Jaynes titles his book *Probability Theory: The Logic of Science*, or when Yudkowsky presents Bayesian reasoning as the normative framework for belief revision, they claim more than mere coherence. A coherence constraint that imposes no constraints on the most consequential parameter in open-world reasoning --- the catch-all likelihood that determines whether posteriors favor named theories or unconceived alternatives --- is a very weak constraint indeed.

The community-level defense --- that diverse catch-all assignments effectively explore the possibility space --- does not save the framework. If the justification for Bayesian reasoning is that agents with better catch-all assignments will be vindicated by their track records, then the epistemological work is being done by the track record, not by Bayes' theorem. This reduces to the calibration defense (Section 4.6).

#### Partial Validity

Subjective Bayesianism is honest about the limits of what formal rationality can deliver. The coherence requirement is genuinely valuable --- it exposes inconsistencies, enables decision-theoretic foundations, and provides a common framework for reasoning under uncertainty. The critique is not that coherence is worthless, but that it is insufficient for epistemology. Bayesianism advertised as "the logic of science" promises more than coherence. The subjective Bayesian who retreats to pure coherence has saved consistency at the cost of epistemological content.

### 4.3 "Use Maximum Entropy" --- The Jaynesian Defense

#### The Defense, Steelmanned

Edwin Jaynes (2003) developed the maximum entropy (MaxEnt) principle as the centerpiece of an objective Bayesian program (see Jaynes 2003, Ch. 11, "Discrete Prior Probabilities: The Entropy Principle," and Ch. 12, "Ignorance Priors and Transformation Groups"). The principle states: given a set of constraints (expected values, known marginals, symmetry conditions), assign the probability distribution that maximizes Shannon entropy subject to those constraints. This distribution is uniquely determined, makes the fewest additional assumptions beyond what is known, and can be derived from a set of compelling axioms --- consistency, coordinate invariance, and subset independence (Shore and Johnson 1980, pp. 26--37).

Applied to the catch-all, the Jaynesian defense would proceed as follows. We lack specific information about what unconceived hypotheses predict. MaxEnt says: assign the distribution over $P(E \mid H_c)$ that maximizes entropy given our constraints. If we have no constraints at all, the maximum entropy distribution over $[0,1]$ is the uniform distribution, yielding $P(E \mid H_c) = 0.5$ as the expected value. If we have some constraints --- perhaps we know the base rate at which evidence of type $E$ occurs --- we can incorporate them and get a unique, principled answer.

Williamson (2010, esp. Chs. 2--3) develops a thoroughgoing objective Bayesianism that extends Jaynes's program, arguing that MaxEnt provides a fully determined prior and likelihood assignment in any well-specified problem via three core norms: Probability, Calibration, and Equivocation. On this view, the catch-all likelihood is not arbitrary --- it is determined by the MaxEnt procedure, and any apparent arbitrariness reflects a failure to apply the principle correctly.

#### Why It Fails Against the Catch-All

The MaxEnt defense encounters three problems specific to the catch-all, each independently sufficient to undermine it.

**First, MaxEnt requires a well-defined outcome space.** The entropy $H = -\sum p_i \log p_i$ is defined over a set of mutually exclusive outcomes. For MaxEnt to yield a distribution over what the catch-all predicts, we need to specify the space of possible predictions. But the catch-all is the disjunction of all unconceived hypotheses. We do not know what these hypotheses are, so we cannot enumerate their predictions. The outcome space is undefined, and entropy cannot be maximized over an undefined space.

One might try defining the outcome space as $\{E, \neg E\}$, yielding $P(E \mid H_c) = 0.5$ from MaxEnt. But this assumes a binary partition of outcomes, which is itself an arbitrary choice. The evidence might be a continuous measurement or a complex dataset. The choice of partition determines the MaxEnt solution, and this choice is unconstrained by the principle.

**Second, MaxEnt is language-dependent.** This is the lesson of Bertrand's paradox and van Fraassen's cube factory (van Fraassen 1989, Ch. 12). In Bertrand's paradox, asking "what is the probability that a random chord of a circle exceeds the side of the inscribed equilateral triangle?" yields different answers depending on whether randomness is defined over the chord's midpoint, its endpoints, or its distance from the center. Each parameterization satisfies MaxEnt but gives a different answer.

Van Fraassen's cube factory sharpens the point: a factory produces cubes with edge length $\leq 2$ cm; applying the Principle of Indifference to the edge length, face area, or volume yields answers of $\frac{1}{2}$, $\frac{1}{4}$, and $\frac{1}{8}$ respectively for the probability of a cube with edge $\leq 1$ cm, though these are just reparameterizations of the same problem. For the catch-all, $P(E \mid H_c)$ can be parameterized in many ways --- over binary outcomes, continuous measurements, likelihood ratios, or predictive distributions --- and each yields a different MaxEnt value. Jaynes acknowledges the problem of transformation groups and proposes invariance arguments (Jaynes 2003, Ch. 12, "Ignorance Priors and Transformation Groups"), but these require structural information that the catch-all, by its nature, does not provide.

**Third, even if MaxEnt yielded a unique answer, it would be a default, not knowledge.** The catch-all likelihood $P(E \mid H_c)$ is a substantive empirical claim about what unconceived theories predict. Setting it to 0.5 (or any other MaxEnt value) is not a statement about the world --- it is a statement about our ignorance. But Bayesian updating treats it as a genuine likelihood, weighting it against the named hypotheses' likelihoods to determine the posterior. The MaxEnt value thus plays an epistemic role (determining belief revision) that its epistemic status (a default assumption reflecting ignorance) does not support. Using a "know-nothing" default as though it were a substantive likelihood is a category error that MaxEnt does not acknowledge, let alone resolve.

#### Partial Validity

MaxEnt is a powerful tool in constrained inference problems. When the outcome space is well-defined, the constraints are genuine, and the parameterization is natural, MaxEnt provides a principled and often excellent default distribution. Its successes in statistical mechanics, where the microstate space is defined by physics and the constraints are conserved quantities, are not in dispute. A related objective Bayesian approach --- reference priors, including Jeffreys priors (Jeffreys 1961, 3rd ed.) and Bernardo's reference priors (Bernardo 1979, pp. 113--147) --- faces the same difficulty: these priors are defined for parametric models with a well-defined Fisher information matrix, and the catch-all over unconceived hypotheses is not a parametric model. The problem is specifically that the catch-all lacks the structure that MaxEnt and reference priors alike need to operate: a defined outcome space, a natural parameterization, and constraints that reflect knowledge rather than the absence of it.

### 4.4 "Use Solomonoff Induction"

#### The Defense, Steelmanned

Solomonoff induction (Solomonoff 1964, Parts I and II) is perhaps the most ambitious attempt to solve the problem of priors and, by extension, the catch-all problem. The approach defines a universal prior over all computable hypotheses: each hypothesis is a program for a universal Turing machine (UTM), and its prior probability is $2^{-K(h)}$, where $K(h)$ is the Kolmogorov complexity (length of the shortest program producing $h$). This prior is universal in the sense that it dominates every computable probability distribution --- any pattern that any computable predictor can detect, the Solomonoff prior can detect, up to a constant multiplicative factor.

The appeal for the catch-all problem is direct. The Solomonoff prior does not require the agent to enumerate hypotheses in advance. Every computable hypothesis is *already in the prior*, weighted by its complexity. There is no catch-all because there are no unconceived hypotheses --- every computable hypothesis is conceived, at least implicitly, by the prior. The problem of unconceived alternatives is dissolved by conceiving of all alternatives at once.

Hutter (2005) develops this into AIXI, a formal theory of optimal rational agency. In the LessWrong rationalist community, Solomonoff induction is often treated as the *theoretical ideal* of inductive reasoning --- the gold standard against which practical methods are measured --- because it is theoretically complete in the sense of converging on any computable regularity in the data.

#### Why It Fails Against the Catch-All

Solomonoff induction is a remarkable theoretical construction, and its failures against the catch-all problem are instructive precisely because they reveal the depth of the problem.

**First, Solomonoff induction is uncomputable.** The Kolmogorov complexity $K(h)$ is not a computable function. The Solomonoff prior is a mathematical ideal that no finite agent can implement, even in principle. Defenders argue it serves as a normative ideal, like the axioms of probability themselves. This has some force --- but a normative ideal that cannot be approximated in the relevant cases is a weaker justification than it first appears.

**Second, the prior is UTM-dependent.** The Kolmogorov complexity of a string depends on the choice of universal Turing machine. Different UTMs assign different complexity values, and hence different priors, to the same hypothesis. The invariance theorem guarantees that the difference is bounded by a constant --- $|K_U(h) - K_V(h)| \leq c_{UV}$ for UTMs $U$ and $V$ --- but this constant can be arbitrarily large, and for finite data sets, it can dominate the likelihood (Li and Vitányi 2008, 3rd ed., Ch. 2).

This means the Solomonoff prior is not unique. It is a family of priors, one for each UTM, and the choice of UTM is itself a free parameter that shapes the posteriors. The catch-all problem, which was supposed to be dissolved, reappears in a different guise: instead of asking "what does the catch-all predict?" the agent must ask "which UTM should I use?" --- and there is no principled way to answer this within the framework.

**Third, the computability assumption is substantive.** Solomonoff induction covers all *computable* hypotheses. But the true state of the world may not be computable. The assumption that all relevant hypotheses are computable functions is a substantive metaphysical claim, not a logical truth, and it has no Bayesian justification. If the true hypothesis is not computable, the Solomonoff prior assigns it probability zero, and no amount of evidence can recover it. This is precisely the catch-all problem in computational dress: the "catch-all" of non-computable hypotheses has prior zero, making them permanently invisible (cf. Hutter 2005, Ch. 1, on the computability assumption underlying Solomonoff induction).

**Fourth, the short-program bias is unjustified for open-world epistemology.** The Solomonoff prior assigns higher probability to shorter programs, embodying a particular formalization of Occam's razor. But this is UTM-dependent: a hypothesis "simple" in one programming language may be "complex" in another. The identification of simplicity with short description length is one formalization among many, and its appropriateness depends on the domain.

**Fifth, the catch-all problem recurs at a higher level of abstraction.** Even within the space of computable hypotheses, a working scientist must choose which programs to explicitly evaluate and which to leave in the "tail" of the prior. The tail of the Solomonoff prior --- the infinite sum of programs not explicitly considered --- functions as a catch-all. How its aggregate likelihood relates to the likelihoods of the explicitly evaluated programs depends on the UTM, the programming language, and the arbitrary cutoff between "named" and "unnamed" hypotheses. The problem is not dissolved; it is displaced.

#### Partial Validity

Solomonoff induction is a genuine contribution to the theory of induction: a prior that is universal over all computable measures with optimal convergence properties (see Hutter 2005, Ch. 3; Li and Vitányi 2008, 3rd ed., Ch. 5). The failure is not that the construction is uninteresting but that its idealizations --- computability, UTM choice, uncomputability of the prior --- are precisely what the catch-all problem targets. Solomonoff induction reveals what a complete Bayesian epistemology would require: infinite computation and a uniquely correct language for describing hypotheses. The absence of both is the catch-all problem restated in its strongest form.

**Sections 4.5--4.6: Scope restrictions** --- model conditioning and calibration. These retreat to domains where the catch-all does not bite, conceding the open-world problem by restricting Bayesianism's scope.

### 4.5 "Just Condition on the Model Class"

#### The Defense, Steelmanned

The most pragmatically sophisticated Bayesian response is to accept the catch-all problem and sidestep it. In practice, Bayesian model comparison conditions on the model class: "given that the true model is one of $M_1, \ldots, M_k$, which is most supported by the evidence?" This is standard methodology in Bayesian statistics, and it is explicit about its scope. It does not claim to identify the true theory of the world. It claims to identify the best available theory within a specified set.

This defense gains credibility from its honesty. Gelman et al. (2013, 3rd ed., Ch. 6) present Bayesian model checking and comparison without pretending that the model class is exhaustive. This is a reconstruction of their position rather than a direct quotation: the spirit of Gelman et al.'s approach is that all models are approximations and the goal is to find the most useful one. Box's aphorism --- "all models are wrong, but some are useful" (Box 1976, pp. 791--799) --- is embraced rather than resisted.

The strongest version of this defense distinguishes between Bayesian *statistics* (a collection of methods for inference within specified models) and Bayesian *epistemology* (a philosophical claim about the nature of rational belief). Bayesian statistics, the defender argues, is a tool that works within its scope, and criticism based on what lies outside that scope is misdirected. You do not criticize a telescope for not being a microscope.

#### Why It Fails as Epistemology

We want to be precise about the scope of this rebuttal. As a defense of Bayesian *statistics*, the model-conditioning move is legitimate, and we have no objection. Bayesian methods for model comparison within a specified class are mathematically rigorous, computationally tractable, and empirically successful. The objection applies only when model conditioning is deployed --- explicitly or implicitly --- as *epistemology*.

The deployment happens more often than defenders acknowledge. Jaynes (2003) calls probability theory "the logic of science" --- not the logic of within-model comparison. Yudkowsky's LessWrong sequence "How to Actually Change Your Mind" (https://www.lesswrong.com/sequences/owGiXkpo7g9z5oWZm) presents Bayesian updating as central to rational belief revision --- not a tool that works only when you have correctly specified the hypothesis space. <!-- Note: "How to Actually Change Your Mind" is the title of a LessWrong sequence, not a direct quote about Bayesian reasoning. See also Yudkowsky, "An Intuitive Explanation of Bayes' Theorem" (https://yudkowsky.net/rational/bayes) for a more direct Bayesian framing. -->

When model conditioning is used epistemologically, three problems emerge.

**First, it is equivalent to setting $P(H_c) = 0$.** Once $P(H_c) = 0$, no evidence can ever make $P(H_c \mid E) > 0$. Unconceived alternatives are not merely underweighted; they are permanently invisible. A "humble" agent who gives the catch-all 15% prior sees it grow to a 26% posterior when the evidence favors unconceived alternatives; the conditioning agent sees it remain at zero regardless. This is not methodological convenience --- it is a certainty claim about the completeness of one's imagination.

<!-- Verified numerically: see verification/check_section4_defenses.py, verify_conditioning_on_model_class() -->

**Second, it makes Bayesian epistemology vacuously true.** If Bayesianism is defined as "the correct way to reason about hypotheses, given that the true hypothesis is among those you've listed," then it is true but uninformative. The interesting question is whether the true hypothesis *is* among those you've listed, and Bayesianism-as-model-comparison has nothing to say about this. The epistemological content has been offloaded onto the model specification step, which is entirely outside the Bayesian framework.

**Third, the modesty of "I'm just comparing models" is incompatible with the grandeur of "Bayesianism is the logic of science."** One cannot simultaneously hold that Bayesianism is a universal framework for rational belief and that it only works when you condition on a correctly specified model class. These are different claims, and the second is a significant retreat from the first. The retreat may be wise --- we believe it is --- but it should be acknowledged as such, not disguised as a feature of the framework.

#### Partial Validity

Conditioning on the model class is the right move for Bayesian statistics. A Bayesian who says "I compare models within specified classes, acknowledging the true model may not be among them" is doing good science. A Bayesian who says "Bayesianism is the logic of science, and by the way, I condition on my model class" is making incompatible claims. The defense succeeds for the modest version of Bayesianism and fails for the ambitious one.

### 4.6 "Calibration and Track Record"

#### The Defense, Steelmanned

A practical-minded Bayesian might bypass the philosophical debate entirely and point to results. Bayesian methods work. Prediction markets that aggregate Bayesian-style reasoning outperform alternative forecasting methods (Tetlock and Gardner 2015). Weather forecasting, which uses Bayesian model averaging, produces calibrated probabilistic predictions --- when the forecast says 70% chance of rain, it rains roughly 70% of the time. Medical diagnosis using Bayesian networks outperforms unaided clinical judgment in many settings (see, e.g., Szolovits and Pauker 1978, pp. 115--144).

The strongest version argues that the ultimate test of an epistemological framework is whether it produces accurate beliefs, and Bayesian methods do so across a wide range of domains. The gap may be real in principle but negligible in practice --- like the incompleteness theorems for everyday arithmetic. Tetlock's superforecasters, who consistently outperform base rates and domain experts, tend to use explicitly Bayesian reasoning: start with base rates, update incrementally, calibrate confidence to track record.

#### Why It Fails to Validate Bayesian Epistemology

The calibration defense confuses two things: Bayesian *statistics* (a set of mathematical tools) and Bayesian *epistemology* (a philosophical claim about the nature of rational belief). The empirical successes are real, but they are successes of the former, not evidence for the latter.

Consider where Bayesian methods are best calibrated. Weather forecasting operates within near-closed-world domains where the true process is likely within or well-approximated by the model class; forecasters compare models *within* atmospheric dynamics, not questioning whether atmospheric physics is fundamentally wrong. Prediction markets operate on well-defined questions with stipulated outcomes. Both are closed-world or near-closed-world reasoning. Calibration over such problems tells you that Bayesian-style reasoning works for well-posed prediction problems. It does not tell you that Bayesian epistemology handles the catch-all.

The catch-all problem arises specifically in *open-world* reasoning, where the true hypothesis may not be among those conceived. These are the cases where calibration data is, by definition, unavailable. You cannot calibrate your catch-all assignments by checking them against outcomes, because the whole point is that you do not know what the catch-all contains. To calibrate, you would need to wait for the true theory to be discovered, at which point the catch-all assignment is moot. Calibration is retrospective; the catch-all problem is prospective.

The superforecasters Tetlock celebrates are good at *well-defined* problems. But the catch-all is a problem about the *framing* of problems --- a superforecaster asking "What is the probability that none of my hypotheses is correct?" is asking a question their calibration training does not equip them to answer.

The incompleteness analogy is instructive but cuts the wrong way. Bayesian methods work in everyday inference because everyday inference does not push against the catch-all problem. But Bayesian *epistemology* claims to be more than everyday inference --- it claims to guide reasoning where the hypothesis space is open. The incompleteness analogy supports our position: the limitation matters precisely where the ambitious claims are made.

#### Partial Validity

Bayesian methods are genuinely useful, and their track record in well-defined domains is genuinely impressive. This paper does not dispute this. The track-record defense succeeds in establishing that Bayesianism is a powerful statistical toolkit. It fails to establish that Bayesianism is a complete epistemology of science, because the domains of success are precisely the domains where the catch-all problem does not arise.

**Sections 4.7--4.8: Generalized frameworks** --- imprecise probabilities and hierarchical Bayes. These extend the Bayesian framework to handle indeterminacy, either by widening credences to intervals or by absorbing uncertainty into the model hierarchy.

### 4.7 Imprecise Probabilities / Robust Bayesianism

#### The Defense, Steelmanned

The most philosophically sophisticated response to the catch-all problem concedes the central claim and reframes it as a starting point. Imprecise probability theory, developed by Levi (1980), Walley (1991), and more recently by Joyce (2010, pp. 281--323), abandons the requirement that credences be point-valued. Instead of assigning $P(E \mid H_c)$ a single number, the agent assigns an interval $[\lambda_{\min}, \lambda_{\max}]$ and propagates it through Bayes' theorem, yielding an interval-valued posterior --- a *credal set* rather than a single probability function.

The strongest version of this defense runs: "You have shown that precise Bayesianism fails for the catch-all. We agree. That is exactly why we advocate imprecise Bayesian epistemology. Your Posterior Indeterminacy Theorem (Section 3) computes the range of posteriors as $\lambda$ varies --- this is precisely the credal set that our framework treats as the correct epistemic output. Your result is our starting point, not our failure. The interval $[0.22, 0.59]$ for $P(H_1 \mid E)$ is not a scandal; it is an honest representation of what the evidence, absent knowledge of the catch-all, supports."

This defense has genuine philosophical backing. Joyce (2010, pp. 281--323) argues that imprecise credences better represent the structure of evidence, particularly when that evidence is ambiguous or incomplete. Walley (1991, esp. Chs. 3--5) develops a full decision theory for imprecise probabilities, showing that interval-valued credences can ground rational action through decision rules such as maximality and $\Gamma$-maximin. The framework is not a vague gesture; it is a mathematically rigorous alternative to precise Bayesianism.

#### Why It Concedes the Central Claim

The imprecise probability defense is arguably the most defensible retreat available to the Bayesian. But it is a retreat, and it concedes the paper's central thesis: that Bayesian epistemology cannot deliver determinate posteriors for open-world scientific reasoning.

**First, imprecise posteriors are a concession, not a solution.** The traditional promise of Bayesian epistemology is that rational agents have *definite* credences that are updated via conditionalization, and that this process converges on truth. Jaynes (2003) presents probability theory as "the logic of science" --- a framework that yields unique, determinate answers to inferential questions. The imprecise Bayesian abandons this promise. The output is no longer "your rational credence in $H_1$ is 0.42" but "your rational credence in $H_1$ is somewhere in $[0.22, 0.59]$." This may be honest, but it is a different --- and weaker --- claim than what Bayesian epistemology traditionally advertises. One cannot simultaneously maintain that Bayesianism is "the logic of science" and that its outputs are 37-percentage-point-wide intervals.

**Second, the intervals grow rather than shrink with evidence, absent strong assumptions about the catch-all.** Each new piece of evidence $E_k$ introduces another factor of $P(E_k \mid H_c)$ into the likelihood. If the agent maintains an interval for each such factor, the compound interval after $n$ updates is the product of $n$ intervals. The indeterminacy does not wash out; it accumulates. The sequential updating results of Section 3 demonstrate this: two agents who differ only in catch-all likelihoods diverge to a 75-percentage-point gap after 20 updates. The imprecise Bayesian who honestly propagates this uncertainty will find their credal set expanding with each update --- the opposite of what the Bayesian promise of "evidence narrows uncertainty" is supposed to deliver. Evidence narrows uncertainty about the *named* hypotheses (conditional on the catch-all being fixed), but it cannot narrow uncertainty about the catch-all itself, because the catch-all likelihood is not a quantity that evidence can constrain.

**Third, imprecise probabilities defer rather than solve the justification problem.** The imprecise Bayesian still needs *bounds* on $P(E \mid H_c)$ --- a minimum $\lambda_{\min}$ and a maximum $\lambda_{\max}$. What justifies these bounds? The full interval $[0, 1]$ is always formally permissible, but yields posteriors so wide as to be vacuous. Any narrower interval requires a substantive claim about what unconceived theories predict --- a claim that faces exactly the same difficulties as assigning a point value. The problem has not been resolved; it has been transformed from "what is $P(E \mid H_c)$?" to "what are the bounds on $P(E \mid H_c)$?" The latter question is marginally less demanding, but the underlying epistemic access problem is identical. You are still making claims about the predictive content of theories you have not conceived.

**Fourth, when the intervals are wide enough to be honest, they are typically too wide to guide action or adjudicate between theories.** A credal set of $[0.22, 0.59]$ for a single hypothesis, after a single piece of evidence, does not tell a scientist whether to pursue $H_1$ or invest in alternatives. As the intervals widen with sequential evidence, the imprecise Bayesian's epistemic state approaches *suspension of judgment* --- which is perhaps the right attitude, but one that does not require the Bayesian apparatus to reach.

#### Partial Validity

We recognize that imprecise Bayesianism represents the most sophisticated and honest response to the catch-all problem. Our claim is not that it fails, but that it succeeds by conceding the indeterminacy thesis rather than resolving it. There is a deeper point here about the relationship between honesty and completeness. Likelihoodism (Royall 1997, Sober 2008) is intentionally incomplete: it delivers likelihood ratios --- relative evidential support among named hypotheses --- and makes no claim about absolute credences or decision guidance. In open-world settings, imprecise Bayesianism converges on essentially the same epistemic output: determinate likelihood ratios (Corollary 4) plus interval-valued absolute credences whose bounds depend on the unknowable catch-all. When those intervals span most of $[0, 1]$, as Demonstrations 1 and 2 show they can, the "completions" Bayesianism adds beyond likelihood ratios carry no genuine informational content --- they are artifacts of an unknowable parameter dressed as epistemic guidance. Honest incompleteness about what formal methods can deliver in open-world settings is epistemically preferable to apparent completeness built on indeterminate inputs. Imprecise probability theory correctly diagnoses the deficiency of precise posteriors in open-world settings, provides a mathematically rigorous framework for reasoning with indeterminate credences, and has genuine applications in robust statistics and decision-making under ambiguity. The paper's results are *compatible* with imprecise Bayesianism --- indeed, the Posterior Indeterminacy Theorem can be read as computing the credal set that the imprecise Bayesian should adopt. The critique is not that imprecise Bayesianism is wrong but that it represents a significant weakening of the Bayesian epistemological program. It abandons the claim that evidence yields determinate rational credences, which is the claim that made Bayesian epistemology distinctive and ambitious. What remains --- "evidence yields interval-valued credences whose width depends on structural ignorance" --- is true, but it is not "the logic of science." It is an honest accounting of the limits of formal epistemology in open-world reasoning. If imprecise Bayesianism turns out to be the correct framework for reasoning under structural ignorance, our argument is not a refutation but a characterization of what that framework actually delivers --- and what it gives up relative to the original Bayesian promise.

### 4.8 Hierarchical Bayes / Hyperpriors on $\lambda$

#### The Defense, Steelmanned

A technically sophisticated Bayesian might propose handling the unknown catch-all likelihood within the Bayesian framework itself. The move: treat $\lambda = P(E \mid H_c)$ not as a fixed parameter but as a random variable with its own prior distribution --- a *hyperprior*. For instance, place a $\text{Beta}(\alpha, \beta)$ distribution on $\lambda$ and compute the posterior by marginalizing:

$$P(H_i \mid E) = \int_0^1 P(H_i \mid E, \lambda) \, \pi(\lambda) \, d\lambda$$

where $\pi(\lambda)$ is the hyperprior. This is standard hierarchical Bayesian methodology, widely used in modern statistics to handle nuisance parameters and structural uncertainty. The appeal is that it stays entirely within the Bayesian framework: uncertainty about $\lambda$ is treated as just another form of uncertainty, handled by the same machinery of priors and marginalization.

Gelman et al. (2013, 3rd ed., Ch. 5) develop hierarchical models extensively; the Bayesian framework naturally accommodates uncertainty at multiple levels through hyperpriors. The strongest version of the defense argues that the catch-all likelihood is simply a parameter at a higher level of the model, and that worrying about its value is like worrying about any nuisance parameter --- the Bayesian framework already has the tools to handle it.

#### Why It Fails Against the Catch-All

The hierarchical Bayes defense is a more sophisticated version of Horn A (assign $P(E \mid H_c)$ a value), but the sophistication does not resolve the underlying problem. It displaces the arbitrariness rather than eliminating it.

**First, the hyperprior on $\lambda$ faces the same justification problem as $\lambda$ itself.** Why $\text{Beta}(1, 1)$ (uniform)? Why not $\text{Beta}(0.5, 0.5)$ (Jeffreys prior)? Why not $\text{Beta}(2, 5)$ (encoding a mild belief that unconceived hypotheses are poor predictors of the evidence)? Different hyperpriors yield different marginalized posteriors. In standard hierarchical modeling, the hyperprior is constrained by data at the group level --- for instance, a hyperprior on treatment effects is informed by the observed distribution of effects across studies. But there is no analogous data for the catch-all likelihood. There is no population of "catch-all likelihoods from past scientific revolutions" from which to estimate the hyperprior's parameters. The hyperprior is as unconstrained by evidence as the parameter it is supposed to tame.

**Second, the strategy invites an infinite regress.** If the hyperprior $\pi(\lambda)$ is itself unjustified, the natural Bayesian response is to put a hyper-hyperprior on its parameters --- a prior on $\alpha$ and $\beta$ --- and marginalize again. But this hyper-hyperprior faces the same challenge. The regress must terminate somewhere in an unjustified distributional choice. At whatever level it terminates, the arbitrariness that the hierarchy was meant to absorb reappears. The regress does not resolve the problem; it postpones it.

**Third, marginalizing over $\lambda$ with a given hyperprior produces a weighted average of posteriors --- weighted by the hyperprior.** If the hyperprior is uniform, the marginalized posterior is simply the average of $P(H_i \mid E, \lambda)$ over $\lambda \in [0, 1]$. This average is a definite number, but it inherits its definiteness from the hyperprior, not from the evidence or the structure of the problem. Change the hyperprior, and the average changes. The marginalization has converted the *visible* arbitrariness of choosing $\lambda$ into the *hidden* arbitrariness of choosing $\pi(\lambda)$. This is a loss of transparency, not a gain of justification.

**Fourth, this is essentially Horn A in distributional clothing.** Horn A's core problem is that assigning a definite value to $P(E \mid H_c)$ is arbitrary because the quantity is structurally inaccessible. The hierarchical move replaces the definite value with a definite distribution --- but a definite distribution over an inaccessible quantity is no more justified than a definite value. The arbitrariness has been spread across a distribution rather than concentrated in a point. This may produce more "reasonable-looking" posteriors (by averaging over the extremes), but the reasonableness is an artifact of the averaging, not a reflection of epistemic access to what unconceived theories predict.

#### Partial Validity

Hierarchical Bayesian modeling is a powerful and well-motivated technique when applied to parameters that are informed by data at some level of the hierarchy. In multi-level models where group-level data constrains the hyperprior, the approach is genuinely informative and represents real learning. The failure is specific to the catch-all, where no level of the hierarchy has access to data about what unconceived theories predict. The technique's legitimacy in other domains does not transfer to this one, because the epistemic access problem --- the core of the catch-all trilemma --- persists at every level of the hierarchy.

**Sections 4.9--4.10: Dynamic approaches** --- nonparametrics and iterative expansion. These let the Bayesian framework grow with the data, but the catch-all reappears at every stage of growth.

### 4.9 Bayesian Nonparametrics

#### The Defense, Steelmanned

Bayesian nonparametric methods --- Dirichlet process priors (Ferguson 1973, pp. 209--230), infinite mixture models, the Indian buffet process --- provide a framework in which the hypothesis space *grows automatically* with the data. A Dirichlet process (DP) mixture model allows the number of clusters to grow without bound as more data arrive. New hypotheses are "born" from the data as needed. The agent need not specify the hypothesis space in advance; the space is already infinite, and the prior covers it.

The strongest version: "Your argument assumes a fixed, finite hypothesis space plus a catch-all. Modern Bayesian methods transcend this. A Dirichlet process prior places probability on every possible distribution, not just a finite list. There is no catch-all because the space is already infinite and the prior covers it. New hypotheses emerge from the prior as the data demand them."

#### Why It Fails Against the Catch-All

Bayesian nonparametrics are a genuine technical achievement, but they repackage the catch-all rather than eliminating it. Three structural problems:

**First, the base measure of a Dirichlet process IS the catch-all in disguise.** A DP is parameterized by a base measure $G_0$ and a concentration parameter $\alpha$. The base measure specifies the distribution from which "new" hypotheses are drawn. Choosing $G_0$ is choosing what unconceived hypotheses look like --- their distribution over parameter space. Why a Gaussian base measure rather than Cauchy? Why this location-scale family rather than that one? The base measure is an arbitrary choice that shapes posteriors for novel clusters, and the justification problem is identical to the original catch-all likelihood problem. The catch-all has been absorbed into the base measure, not solved.

**Second, the concentration parameter $\alpha$ IS the catch-all prior.** A large $\alpha$ means the model readily admits new hypotheses (high openness to novelty); a small $\alpha$ means it resists them. This is structurally analogous to $P(H_c)$: it controls how much probability mass is available for unconceived alternatives. The concentration parameter can be given a hyperprior, but then we are back to the hierarchical Bayes defense (Section 4.8), with its attendant regress.

**Third, the hypothesis space is infinite but parametrically constrained.** A DP mixture of Gaussians can grow to include arbitrarily many Gaussian components, but it will never produce a qualitatively different kind of model --- a neural network, a causal theory, a new physical law. The "hypotheses" in a DP mixture are distributions over data, not scientific theories. The question "is Newtonian mechanics or general relativity correct?" cannot be formulated as a nonparametric clustering problem. The epistemologically relevant catch-all --- "the true theory might be of a kind you have not imagined" --- is not addressed by adding more components of the same parametric type.

#### Partial Validity

Bayesian nonparametrics are a powerful tool for flexible statistical modeling, and their capacity to grow the model with the data is genuinely valuable. The failure is specific to the epistemological claim: infinite-dimensional priors over a fixed parametric family do not cover the space of possible scientific theories, and the base measure and concentration parameter carry the same arbitrary commitments the catch-all was supposed to eliminate.

### 4.10 Iterative Model Expansion

#### The Defense, Steelmanned

A sophisticated Bayesian does not commit to a fixed hypothesis space forever. In practice, Bayesian reasoning is *iterative*: start with a model, collect data, run posterior predictive checks, and when the model fails --- when the data look implausible under all named hypotheses --- expand the model. Add new hypotheses, restructure the space, re-initialize. The catch-all is never a permanent fixture; it is a temporary placeholder that triggers model expansion when its posterior grows large enough.

This defense can be formalized. Gelman's workflow of "model building, inference, model checking, model expansion" (Gelman et al. 2013, Ch. 6) treats the Bayesian apparatus as one phase within a larger loop. Box's dictum --- "all models are wrong, but some are useful" --- is operationalized: use a model until it breaks, then fix it.

The strongest version: "You are attacking a straw Bayesian who picks a hypothesis space once and is stuck forever. Real Bayesian reasoning is a dynamic process. The catch-all never needs a precise likelihood because it never stays in the model long enough to matter."

#### Why It Fails Against the Catch-All

The iterative defense has genuine force as a description of Bayesian *practice*, but it does not resolve the catch-all problem for Bayesian *epistemology*. Four issues:

**First, at every snapshot, the catch-all problem is fully present.** The agent at time $t$ has a model $\{H_1, \ldots, H_n, H_c\}$ and needs posteriors. Those posteriors depend on $P(E \mid H_c)$. The fact that the agent will later expand the model does not help her *now*. At every time step, the formalism demands a number it cannot supply. The iterative defense defers the problem rather than solving it; it trades one instance of the catch-all problem for a sequence of instances.

**Second, the anomaly detection step is extra-Bayesian.** What triggers model expansion? Not Bayes' theorem --- Bayes' theorem has no "model failure" output. The decision to expand the model is driven by posterior predictive checks, residual analysis, or domain expertise --- all of which are judgments that sit outside the Bayesian calculus. If the justification for Bayesian epistemology is "Bayes plus extra-Bayesian anomaly detection," then the epistemological work is partly non-Bayesian, and the claim that Bayesianism is "the logic of science" is weakened.

**Third, each expansion reintroduces the catch-all.** When the agent adds $H_{n+1}$ to the space, the new model has a new catch-all $H_c' = H_c \setminus H_{n+1}$. Where do the new priors and likelihoods come from? Section 5.2 already shows that hypothesis-space refinement is the catch-all problem in a different costume: the posterior shift depends entirely on the relationship between $P(E \mid H_{n+1})$ and the old $P(E \mid H_c)$, and the latter was never determined. The iterative process does not escape the catch-all; it re-encounters it at every expansion step.

**Fourth, the iterative process has no convergence guarantee toward the true theory.** There is no theorem showing that the sequence of model expansions approaches the truth. The agent might expand in the wrong direction indefinitely, guided by anomaly detection heuristics that are themselves unconstrained by the Bayesian formalism.

#### Partial Validity

The iterative workflow is how good Bayesian practice actually operates, and its successes are real. But the epistemological burden is carried by the extra-Bayesian steps --- the anomaly detection, the creative act of conceiving new hypotheses, the judgment about when and how to expand. The Bayesian updating within each snapshot is bookkeeping. The defense inadvertently reveals that the epistemological work in science is done by the parts that are *not* Bayesian.

**Sections 4.11--4.14: External defenses** --- the Bayesian brain, PAC-Bayes, the pragmatic defense, and falsificationist Bayesianism. These appeal beyond the formal Bayesian framework, seeking validation from neuroscience, learning theory, decision theory, or scientific practice.

### 4.11 The Bayesian Brain / Free Energy Principle

#### The Defense, Steelmanned

If biological cognition is fundamentally Bayesian --- as the free energy principle (Friston 2010, pp. 127--138) and the Bayesian brain hypothesis (Knill and Pouget 2004, pp. 712--719) propose --- then the catch-all problem must have a practical solution, because brains clearly work. Organisms successfully navigate open-world environments, deal with novel stimuli, and revise their models. If the brain is implementing approximate Bayesian inference, and this process handles novelty, then the catch-all is solved in practice by whatever the brain does.

The strongest version: "You say the catch-all makes Bayesian epistemology unworkable. But billions of Bayesian brains are working right now. If you think the catch-all is fatal, explain why the Bayesian brain works."

#### Why It Fails Against the Catch-All

This defense trades on an equivocation between descriptive neuroscience and normative epistemology.

**First, the Bayesian brain hypothesis is empirical and contested.** Whether the brain actually implements Bayesian inference is a live scientific question. The free energy principle has been criticized as unfalsifiable (Colombo and Seriès 2012, pp. 697--723), and alternative computational frameworks explain the same phenomena without Bayesian commitments.

**Second, the free energy framework operates in effectively closed worlds.** Friston's generative models have fixed structure within an inference episode. The brain's "hypothesis space" for perceptual inference is defined by model architecture --- hierarchical Gaussian models of sensory input, fixed sensory modalities. There is no catch-all in the epistemologically relevant sense: the brain is not doing open-world theory choice among scientific hypotheses. It is doing closed-world inference within a neurally implemented model class --- exactly the domain where the paper concedes Bayesian methods work (Section 4.5).

**Third, it commits the naturalistic fallacy.** Even if the brain is Bayesian, it does not follow that Bayesian epistemology is normatively correct. The brain has many biases and failure modes. "The brain does X, therefore X is rational" is not a valid inference. Bayesian epistemology is supposed to be a normative theory of rational belief, not a description of what brains happen to do. Even if the brain implements approximate Bayesian inference over perceptual hypotheses, this does not establish that explicit Bayesian reasoning over scientific theories is normatively correct. The hypothesis spaces in perception are constrained by sensory architecture; the hypothesis spaces in science are not.

One might attempt an "extraction" defense: even if the brain's success doesn't directly validate Bayesian epistemology, perhaps we can extract *principles* from neural Bayesian inference that transfer to open-world reasoning. But the principle that transfers is precisely the one the brain already uses: operate within a fixed model and let non-Bayesian mechanisms (evolution, development) handle model selection. This is Section 4.5's conditioning defense applied at the neural level --- and it inherits the same limitation.

#### Partial Validity

The Bayesian brain hypothesis is a productive research program in cognitive science. But it operates in a domain --- perceptual inference with fixed sensory modalities --- that is categorically different from open-world scientific reasoning. Its successes do not transfer to the epistemological claim.

### 4.12 PAC-Bayes Learning Theory

#### The Defense, Steelmanned

PAC-Bayes theory (McAllester 1999, pp. 164--170; Catoni 2007) provides performance guarantees for Bayesian-like learning algorithms that hold *regardless of whether the prior is correctly specified*. A PAC-Bayes bound states that the generalization error of the posterior distribution is bounded by a function of the empirical risk plus a complexity penalty (the KL divergence between posterior and prior). Crucially, this bound holds for *any* prior.

The strongest version: "You worry that the catch-all likelihood is arbitrary. But PAC-Bayes shows that even with a misspecified prior, Bayesian methods generalize well. The catch-all can be assigned any value; the guarantee ensures the resulting predictions are good."

#### Why It Fails Against the Catch-All

This defense confuses predictive performance with epistemological correctness.

**First, PAC-Bayes bounds are about generalization error, not about posterior correctness.** The bound says the posterior's predictions will be close to those of the best hypothesis in the model class, up to a complexity penalty. It does not say the posterior probabilities are *correct* --- that they reflect rational degrees of belief. An agent can have excellent generalization while assigning wildly wrong posteriors. The paper's argument is about posteriors as degrees of belief, not about prediction accuracy. PAC-Bayes is silent on the former.

**Second, PAC-Bayes guarantees are relative to the model class.** If the true hypothesis is not in the prior's support --- if it is in the catch-all --- the guarantee says only that you will do as well as the best wrong hypothesis. This is model conditioning (Section 4.5) with a performance guarantee attached.

**Third, PAC-Bayes is a frequentist guarantee about a Bayesian procedure.** It evaluates Bayesian methods by non-Bayesian standards (worst-case generalization over data draws). If the defense of Bayesian epistemology rests on frequentist guarantees, the epistemological work is being done by frequentist reasoning. This is structurally analogous to the calibration defense (Section 4.6).

#### Partial Validity

PAC-Bayes bounds are genuinely useful for understanding the generalization properties of Bayesian methods. The failure is that they address the wrong question: they guarantee predictive accuracy within a model class, not epistemic correctness about which theory is true. The distinction between prediction and belief is precisely where the catch-all problem bites.

### 4.13 The Pragmatic / Decision-Theoretic Defense

#### The Defense, Steelmanned

Even if posteriors are indeterminate, Bayesian decision theory may still be the best available framework for making decisions under uncertainty. The expected utility framework (Savage 1954) says: choose the action that maximizes expected utility, computed using your posterior. If the posterior is indeterminate --- a range rather than a point --- one can use robust decision theory (minimax regret, $\Gamma$-maximin, or maximality) to select actions that perform well across the range of possible posteriors.

The strongest version: "Epistemology is in the service of action. Even when the catch-all makes posteriors indeterminate, Bayesian decision theory with imprecise probabilities gives the best available decision procedures. What alternative do you propose?"

#### Why It Concedes the Epistemological Thesis

This defense has genuine pragmatic merit but explicitly abandons the epistemological claim.

**First, if posteriors are indeterminate, expected utility calculations are also indeterminate.** The expected utility of an action $a$ is $\text{EU}(a) = \sum_i P(H_i \mid E) \, U(a, H_i)$. If $P(H_i \mid E)$ ranges over a 37-percentage-point interval (Section 3), the expected utility inherits this indeterminacy. The optimal action may differ depending on where in the interval the true posterior falls. Robust decision theory handles this by computing over the full range, but the output is often "suspend judgment" or "hedge" --- which is also the output of non-Bayesian frameworks that acknowledge uncertainty without quantifying it.

**Second, the defense concedes the paper's thesis rather than rebutting it.** If the best that can be said is "posteriors are indeterminate, but we can still make decisions," then Bayesianism has been demoted from "the logic of science" to "a useful decision-making heuristic under uncertainty." This is consistent with the paper's conclusion (Section 7): Bayesianism is a powerful tool, not a general epistemology. The pragmatic defense *agrees* with the paper.

**Third, to the extent that robust decision theory works, it inherits the imprecise probabilities framework (Section 4.7) and its attendant difficulties.** The intervals widen with sequential evidence, the bounds on $P(E \mid H_c)$ require the same unjustifiable commitments, and the decision outputs are only as sharp as the posterior intervals allow.

#### Partial Validity

The pragmatic defense is the most honest retreat position short of abandoning Bayesian epistemology entirely. Decision theory under imprecise probabilities is a legitimate and active field. But the defense succeeds by conceding the epistemological point: what remains is a useful framework for action under uncertainty, not a theory of how evidence bears on the truth of scientific hypotheses.

### 4.14 Falsificationist Bayesianism (Gelman-style)

#### The Defense, Steelmanned

Some Bayesians --- notably Gelman, who describes himself as a "falsificationist" --- argue that Bayesian tools should be used for model checking and criticism, not as the final word on what to believe (see Gelman and Shalizi 2013, pp. 8--38, which argues that the most successful forms of Bayesian statistics accord with hypothetico-deductivism rather than Bayesian inductivism). On this view, the catch-all posterior is not meant to quantify belief in unconceived alternatives but to serve as a *diagnostic signal*. If the posterior predictive distribution fails to match the data, this signals model inadequacy. The precise value of $P(H_c \mid E)$ does not matter; what matters is whether it is "high enough" to trigger concern.

The strongest version: "We agree that $P(E \mid H_c)$ is imprecise. But we don't use it for precise inference. We use the catch-all posterior as a qualitative check: if it's uncomfortably high, we go back to the drawing board. This is how good science works."

#### Why It Concedes More Than It Claims

This is the most intellectually honest retreat available to the Bayesian, and it deserves credit for that honesty. But it concedes more than its proponents acknowledge.

**First, it abandons the "logic of science" claim.** If the catch-all posterior is a diagnostic rather than an epistemic output, then Bayesian epistemology has given up the claim that posteriors are degrees of belief. What remains is a *statistical methodology* --- powerful and valuable, but a different and weaker claim than "Bayesianism tells us which theory to believe."

**Second, the diagnostic itself is indeterminate.** "High enough to trigger concern" depends on $P(E \mid H_c)$. With $\lambda = 0.1$, the catch-all posterior stays low; with $\lambda = 0.8$, it grows large. The alarm sounds early or late depending on a parameter the agent cannot determine. A diagnostic whose sensitivity is set by an unknown parameter is unreliable in precisely the cases where it is most needed.

**Third, the epistemological work is done by the drawing board, not by Bayes' theorem.** If the response to a high catch-all posterior is to conceive new theories and test them, the creative and critical acts --- conceiving alternatives, subjecting them to criticism --- are the engines of scientific progress. Bayesian updating within a model class is bookkeeping. The falsificationist Bayesian has, in effect, become a falsificationist who uses Bayesian bookkeeping --- closer to the paper's own recommendation (Section 7.4) than to the standard Bayesian epistemological program.

#### Partial Validity

Falsificationist Bayesianism is arguably the right way to use Bayesian tools in scientific practice. Gelman's workflow of model building, checking, and expansion is genuinely productive. The critique is not that this workflow is bad science --- it is excellent science. The critique is that what makes it excellent is the non-Bayesian parts: the model checking, the creative expansion, the willingness to abandon a model. What remains of Bayesianism is a useful set of computational techniques, not an epistemology.

### 4.15 Summary: What the Defenses Establish and What They Do Not

The fourteen defenses considered in this section form a pattern. Each succeeds in a restricted domain and fails in the domain where Bayesian epistemology stakes its strongest claims:

| Defense | Succeeds For | Fails For |
|---------|-------------|-----------|
| Convergence (4.1) | Fixed hypothesis spaces with known likelihoods | Open-world reasoning where $P(E \mid H_c)$ differs between agents |
| Subjective coherence (4.2) | Consistency constraints on belief | Determining what to believe about the catch-all |
| MaxEnt (4.3) | Well-defined outcome spaces with natural parameterizations | Undefined outcome spaces (the catch-all) |
| Solomonoff (4.4) | Theoretical ideal of universal induction | Any practical epistemic situation (uncomputability, UTM dependence) |
| Model conditioning (4.5) | Bayesian statistics as a tool | Bayesian epistemology as a theory of rational belief |
| Calibration (4.6) | Well-defined prediction problems | Open-world reasoning where the catch-all is mandatory |
| Imprecise probabilities (4.7) | Honest representation of structural ignorance | Delivering the determinate credences Bayesian epistemology promises |
| Hierarchical Bayes (4.8) | Parameters informed by data at some level of the hierarchy | The catch-all, where no level has empirical access |
| Bayesian nonparametrics (4.9) | Flexible statistical modeling within a parametric family | Open-world reasoning (base measure IS the catch-all) |
| Iterative model expansion (4.10) | Practical Bayesian workflow | Every snapshot still has the catch-all; expansion is extra-Bayesian |
| Bayesian brain (4.11) | Closed-world perceptual inference | Open-world scientific reasoning (equivocation: descriptive vs. normative) |
| PAC-Bayes (4.12) | Generalization guarantees within a model class | Posterior correctness as degrees of belief |
| Pragmatic / decision-theoretic (4.13) | Decision-making under uncertainty | Epistemological claims (concedes the thesis) |
| Falsificationist Bayesianism (4.14) | Scientific workflow and model checking | The "logic of science" claim (concedes it for a weaker claim) |

The common thread is a scope restriction. Each defense works where the catch-all is absent or ignorable, and fails where the catch-all is present and consequential. This is not a coincidence. The catch-all problem is a *structural* feature of Bayesian inference applied to open-world reasoning, and no defense that operates within the framework's own resources can eliminate it --- because the framework's own resources (priors, likelihoods, conditionalization) are what generate the problem.

A notable pattern emerges in the later defenses (4.9--4.14): several of the more sophisticated responses --- the pragmatic defense, falsificationist Bayesianism, and to some extent the iterative model expansion defense --- succeed not by resolving the catch-all problem but by *conceding* the paper's thesis and retreating to a more modest claim. This is itself evidence that the catch-all problem is genuine: the most defensible versions of Bayesianism are precisely the ones that abandon the "logic of science" claim and treat Bayesian inference as a useful tool within a broader, partly non-Bayesian epistemological practice.

A sophisticated Bayesian who accepts all fourteen rebuttals faces a choice. She can retreat to the modest claim --- "Bayesianism is a useful set of statistical tools for reasoning within specified model classes" --- in which case the catch-all problem is acknowledged and contained. Or she can maintain the ambitious claim --- "Bayesianism is the logic of science, a universal framework for rational belief" --- in which case the catch-all problem is unmet, and the framework's posteriors are indeterminate in precisely the cases that matter most. The defenses collectively show that the first option is defensible and the second is not. That is a significant conclusion, and it is what this section establishes.

#### The Rescue/Retreat Criterion

A reader may reasonably ask: what would count as a genuine rescue of Bayesian epistemology, as opposed to a retreat to a more modest position? We owe an explicit answer.

An initial candidate --- rescue requires preserving *determinate, evidence-responsive credences* in open-world settings --- is too strong. As the imprecise probability literature (Levi 1980, Walley 1991, Joyce 2010) rightly emphasizes, demanding point-valued credences for structurally unknowable quantities is demanding false precision, not epistemological rigor. No epistemology delivers determinate absolute credences in open-world settings, and a criterion that requires them condemns everything vacuously.

The appropriate criterion is *distinctiveness*: a response counts as a rescue of Bayesian epistemology if it delivers epistemically actionable guidance not achievable by simpler means --- specifically, not achievable by likelihoodism (Royall 1997, Sober 2008), which compares hypotheses via likelihood ratios $P(E \mid H_1)/P(E \mid H_2)$ without priors, posteriors, or conditionalization.

This criterion is functional, not taxonomic. It does not ask whether a framework is labeled "Bayesian" but whether the distinctively Bayesian apparatus --- priors over an exhaustive partition, catch-all likelihoods, absolute posteriors, conditionalization --- produces usable epistemic outputs beyond what likelihood ratios already provide. The answer, in open-world settings, is that it does not. Corollary 4 establishes that named-hypothesis posterior ratios are $\lambda$-invariant --- but these ratios are precisely what likelihoodism delivers. The distinctive Bayesian additions (absolute posteriors, catch-all credences, expected-utility calculations from precise credences) are all rendered indeterminate by the unknowable catch-all likelihood.

Two objections to this criterion merit brief responses. First, likelihoodism cannot handle nuisance parameters without borrowing Bayesian marginalization --- but nuisance parameters arise within well-defined model spaces (structurally accessible, constrainable by future data), which is categorically different from the catch-all (structurally inaccessible, unknowable domain of definition). Likelihoodism's instrumental use of marginalization in closed-world settings does not constitute dependence on Bayesian epistemology; it is dependence on Bayesian statistics, which the paper endorses (Section 7.2). Second, likelihoodism is intentionally incomplete --- it addresses evidence but not belief or action. This is a fair observation, but the comparison is diagnostic, not prescriptive: likelihoodism identifies the *minimum* epistemic output that survives the catch-all, not the maximum that science requires. The paper does not propose likelihoodism as a replacement epistemology; it uses likelihoodism as a benchmark to show that Bayesianism's distinctive apparatus is idle in its target domain.

The fourteen defenses in this section each fail the distinctiveness test in the same way: they either concede indeterminate outputs (which collapses the distinctive Bayesian contribution to what likelihoodism already provides), or they succeed only by restricting to closed-world settings where the catch-all is absent (which abandons the "general epistemology" claim).

#### Objection: This Proves Too Much --- Every Framework Faces Analogous Problems

The most powerful objection to this entire section is that every epistemological framework has analogous limitations. Critical Rationalism faces the problem of choosing which theories to test. Likelihoodism faces the same catch-all problem for likelihood ratios. Inference to the Best Explanation faces the problem of unconceived explanations. If the catch-all defeats Bayesianism, does it not defeat everything?

#### Response

The objection correctly notes that unconceived alternatives are a general problem. But it incorrectly assumes the catch-all problem takes the same form in all frameworks. The catch-all problem is specifically about *quantitative inputs to a formal calculus*. Frameworks that do not require such inputs are not subject to this particular problem. Critical Rationalism, for example, evaluates theories by criticism and testing without computing posteriors from likelihoods. The question "How probable is the evidence given that all my current theories are wrong?" never arises. This does not make Critical Rationalism problem-free --- but it does not face *this* problem.

The argument is not that Bayesianism is uniquely flawed. It is that the catch-all problem is a specific structural defect arising from Bayesianism's specific commitments --- exhaustive partitions, precise likelihoods, conditionalization --- and that defenses operating within those commitments cannot resolve it.

#### The Decision-Making Gap: A Thorough Treatment

We owe the reader an honest treatment of the strongest remaining objection. A Bayesian may grant everything above and still ask: "You have shown that our numbers are indeterminate. But your preferred alternative --- Critical Rationalism --- produces *no* numbers. Any agent who must act under uncertainty (fund this research program? deploy this treatment?) needs some form of quantitative guidance. How is 'no answer' better than 'an answer whose indeterminacy is visible'?"

This objection has real force, and we acknowledge it without evasion: **Critical Rationalism does not deliver quantitative decision guidance under uncertainty, and developing such guidance remains an open problem for the CR program.** We do not pretend otherwise. But four considerations show that this gap does not rescue Bayesian epistemology.

**First, acknowledged inability to quantify is epistemically preferable to false precision from indeterminate posteriors.** The Bayesian apparatus produces a definite-looking number --- $P(H_1 \mid E) = 0.42$ --- that depends on a parameter ($\lambda$) the agent cannot determine. A different agent, equally rational, gets $P(H_1 \mid E) = 0.67$. Both numbers *look* like they carry epistemic authority. The danger is not that the numbers are meaningless, but that they *appear* more informative than they are. A framework that honestly says "I cannot quantify this" is epistemically cleaner than one that says "the answer is 0.42" while suppressing the fact that 0.67 was equally available. False precision is not better than acknowledged ignorance; it is worse, because it masquerades as knowledge.

**Second, decision-making under genuine uncertainty is a hard problem for *all* frameworks, not just CR.** The Bayesian who uses indeterminate posteriors in expected utility calculations inherits the indeterminacy: the "optimal" action depends on which value of $\lambda$ is assumed. Robust decision theory (minimax regret, $\Gamma$-maximin) can handle this, but these methods often recommend hedging or suspension of judgment --- the same outputs a non-Bayesian framework would suggest without the apparatus. The decision problem is genuinely hard, and no framework has a clean solution. But this shared difficulty does not vindicate Bayesian epistemology's claim to be "the logic of science." It shows that the epistemological question (what should I believe?) and the decision question (what should I do?) are partially separable, and that getting the epistemology wrong does not help with the decision.

**Third, the catch-all problem is specific to Bayesianism; the decision problem is general.** Every agent who must act under uncertainty faces the decision problem, regardless of their epistemological framework. A critical rationalist can use Bayesian *tools* for decision-making within well-specified model classes --- computing expected utilities over named hypotheses, running sensitivity analyses, employing minimax strategies --- without endorsing Bayesian *epistemology*. The decision to use a particular model for a particular decision is a pragmatic choice, not an epistemological commitment. One can be a critical rationalist in epistemology and a Bayesian in statistics, just as one can reject logical positivism while using formal logic.

**Fourth, CR-adjacent frameworks handle decision-making through conjecture, criticism, and error correction rather than probability assignments.** When a critical rationalist must decide, she asks: "What is my best current theory of the consequences of each action? What are the strongest criticisms of that theory? Is there a better theory available?" This process does not yield a number, but it does yield a decision --- and it is transparent about its grounds. The decision can be revisited when new criticisms arise, without the false stability that a definite posterior provides.

We emphasize: the claim is not that CR has solved the decision problem. The claim is that Bayesianism has not solved it either, despite appearances. Indeterminate posteriors yield indeterminate expected utilities. The Bayesian machinery adds formalism but not genuine guidance in open-world settings. The decision problem remains open, and it remains open for everyone. What the catch-all problem uniquely establishes is that Bayesianism's *epistemological* claims --- its claim to deliver rational degrees of belief --- fail in open-world settings. The decision problem is a separate challenge that does not rescue the epistemology.

### References

- Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis*, 2nd ed. Springer. ISBN: 978-0-387-96098-2.
- Bernardo, J. M. (1979). "Reference Posterior Distributions for Bayesian Inference." *Journal of the Royal Statistical Society: Series B (Methodological)*, 41(2), 113--147.
- Blackwell, D. and Dubins, L. (1962). "Merging of Opinions with Increasing Information." *The Annals of Mathematical Statistics*, 33(3), 882--886. DOI: 10.1214/aoms/1177704456.
- Box, G. E. P. (1976). "Science and Statistics." *Journal of the American Statistical Association*, 71(356), 791--799. DOI: 10.1080/01621459.1976.10480949.
- Catoni, O. (2007). *PAC-Bayesian Supervised Classification: The Thermodynamics of Statistical Learning*. IMS Lecture Notes---Monograph Series, Vol. 56. Institute of Mathematical Statistics.
- Colombo, M. and Seriès, P. (2012). "Bayes in the Brain --- On Bayesian Modelling in Neuroscience." *The British Journal for the Philosophy of Science*, 63(3), 697--723. DOI: 10.1093/bjps/axr043.
- de Finetti, B. (1937). "La prévision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincaré*, 7(1), 1--68.
- Doob, J. L. (1949). "Application of the Theory of Martingales." In *Le calcul des probabilités et ses applications* (Lyon, 28 June--3 July 1948), pp. 23--27. CNRS International Colloquia 13. Paris: CNRS.
- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Ferguson, T. S. (1973). "A Bayesian Analysis of Some Nonparametric Problems." *The Annals of Statistics*, 1(2), 209--230. DOI: 10.1214/aos/1176342360.
- Friston, K. (2010). "The Free-Energy Principle: A Unified Brain Theory?" *Nature Reviews Neuroscience*, 11(2), 127--138. DOI: 10.1038/nrn2787.
- Edwards, W., Lindman, H., and Savage, L. J. (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review*, 70(3), 193--242. DOI: 10.1037/h0044139.
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., and Rubin, D. B. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press.
- Gelman, A. and Shalizi, C. R. (2013). "Philosophy and the Practice of Bayesian Statistics." *British Journal of Mathematical and Statistical Psychology*, 66(1), 8--38. DOI: 10.1111/j.2044-8317.2011.02037.x.
- Howson, C. and Urbach, P. (2006). *Scientific Reasoning: The Bayesian Approach*, 3rd ed. Open Court.
- Hutter, M. (2005). *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*. Springer.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Jeffreys, H. (1961). *Theory of Probability*, 3rd ed. Oxford: Clarendon Press.
- Joyce, J. M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." *Philosophical Perspectives*, 24(1), 281--323. DOI: 10.1111/j.1520-8583.2010.00194.x.
- Knill, D. C. and Pouget, A. (2004). "The Bayesian Brain: The Role of Uncertainty in Neural Coding and Computation." *Trends in Neurosciences*, 27(12), 712--719. DOI: 10.1016/j.tins.2004.10.007.
- McAllester, D. A. (1999). "PAC-Bayesian Model Averaging." *Proceedings of the Twelfth Annual Conference on Computational Learning Theory (COLT)*, 164--170. ACM.
- Levi, I. (1980). *The Enterprise of Knowledge: An Essay on Knowledge, Credal Probability, and Chance*. MIT Press. ISBN: 978-0-262-12082-1.
- Li, M. and Vitányi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications*, 3rd ed. Springer.
- Ramsey, F. P. (1926). "Truth and Probability." Written 1926; published posthumously in R. B. Braithwaite (ed.), *The Foundations of Mathematics and Other Logical Essays*, Ch. VII, pp. 156--198. London: Kegan Paul, Trench, Trubner & Co., 1931.
- Savage, L. J. (1954). *The Foundations of Statistics*. John Wiley & Sons.
- Shore, J. E. and Johnson, R. W. (1980). "Axiomatic Derivation of the Principle of Maximum Entropy and the Principle of Minimum Cross-Entropy." *IEEE Transactions on Information Theory*, IT-26(1), 26--37. DOI: 10.1109/TIT.1980.1056144.
- Royall, R. M. (1997). *Statistical Evidence: A Likelihood Paradigm*. London: Chapman and Hall.
- Sober, E. (2008). *Evidence and Evolution: The Logic Behind the Science*. Cambridge University Press.
- Solomonoff, R. J. (1964). "A Formal Theory of Inductive Inference." *Information and Control*, 7: Part I, 7(1), 1--22; Part II, 7(2), 224--254.
- Szolovits, P. and Pauker, S. G. (1978). "Categorical and Probabilistic Reasoning in Medical Diagnosis." *Artificial Intelligence*, 11(1--2), 115--144.
- Tetlock, P. E. and Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown. ISBN: 978-0-8041-3669-3.
- van Fraassen, B. C. (1989). *Laws and Symmetry*. Oxford: Clarendon Press.
- Walley, P. (1991). *Statistical Reasoning with Imprecise Probabilities*. London: Chapman and Hall. ISBN: 0-412-28660-5.
- Williamson, J. (2010). *In Defence of Objective Bayesianism*. Oxford University Press.
