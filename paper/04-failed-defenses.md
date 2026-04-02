## 4. Failed Defenses

The catch-all trilemma (Section 2) and the propagation results (Section 3) present a structural challenge to Bayesian epistemology: in open-world reasoning, posteriors depend on an unassignable parameter, and this dependence is not small. This section considers eight defenses a Bayesian might offer. We present each at its strongest before showing why it fails against the specific problem of the catch-all likelihood. Where a defense has partial validity --- where it succeeds in a restricted domain or establishes something genuinely useful --- we say so.

### 4.1 "Priors Wash Out" --- The Convergence Defense

#### The Defense, Steelmanned

The most natural Bayesian response to worries about arbitrary inputs is the appeal to convergence. The core result, associated with Savage and further developed by Edwards, Lindman, and Savage (1963), states that Bayesian agents with different priors but the same likelihood function will, given enough evidence, converge to the same posterior. <!-- CITATION_NEEDED: Edwards, Lindman, and Savage 1963, "Bayesian Statistical Inference for Psychological Research" --> This is not a vague promissory note; it is a theorem. Under regularity conditions, the posterior is asymptotically dominated by the likelihood, and the prior's influence shrinks to zero.

The strongest version runs: Alice gives quantum mechanics a prior of 0.6, Bob gives it 0.3. No matter. As evidence accumulates, the likelihood overwhelms the prior disagreement. Provided both agents assign non-zero prior to the true hypothesis, their posteriors converge. Earman (1992, Ch. 6) calls this "one of the most important results in Bayesian theory." <!-- CITATION_NEEDED: verify Earman 1992, Ch. 6, exact wording --> Howson and Urbach (2006) treat convergence as the Bayesian answer to the problem of the priors: subjectivity is epistemically tolerable because it is epistemically temporary. <!-- CITATION_NEEDED: Howson and Urbach 2006, *Scientific Reasoning: The Bayesian Approach*, specific discussion of convergence -->

#### Why It Fails Against the Catch-All

The convergence defense addresses the wrong parameter. The convergence theorems concern the prior $P(H_i)$ --- they show that differences in prior probability assignments wash out under sufficient evidence. But the catch-all problem is primarily about the likelihood $P(E \mid H_c)$, not the prior $P(H_c)$. These are structurally different quantities, and the convergence theorems do not apply to the latter.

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

The subjective Bayesian tradition, developed by de Finetti (1937) and Savage (1954), offers a different response: abandon the search for uniquely correct priors and likelihoods. <!-- CITATION_NEEDED: de Finetti 1937, "La prévision: ses lois logiques, ses sources subjectives"; Savage 1954, *The Foundations of Statistics* --> Rationality, on this view, is *coherence* --- the avoidance of Dutch Books (sets of bets that guarantee a net loss). The Dutch Book theorem shows that any incoherent set of credences can be exploited by a bookie, and conversely, any coherent set cannot. <!-- CITATION_NEEDED: standard Dutch Book theorem, see e.g. de Finetti 1937 or Ramsey 1926 -->

The strongest version acknowledges the catch-all problem and embraces it. Different agents may assign different values to $P(E \mid H_c)$. This is fine, the subjectivist says, because different people have different background information and intuitions. What matters is that each individual's beliefs are internally consistent. Over time, those with better catch-all assignments will make better predictions. Howson and Urbach (2006) develop this line, arguing that subjectivity honestly represents uncertainty rather than papering over it with false objectivity. <!-- CITATION_NEEDED: Howson and Urbach 2006, Ch. 3, specific defense of subjective priors -->

#### Why It Concedes the Point

The subjective defense does not resolve the catch-all problem. It accepts it. And in accepting it, it concedes that Bayesian epistemology cannot, even in principle, determine what an agent should believe about scientific hypotheses in open-world settings.

The coherence requirement is *trivially satisfiable* with respect to the catch-all. Any value of $P(E \mid H_c)$ in $[0, 1]$ is coherent. Setting $P(E \mid H_c) = 0.01$ is coherent. Setting $P(E \mid H_c) = 0.99$ is coherent. The resulting posteriors are wildly different --- as verified numerically, the posterior for the leading hypothesis ranges from 0.32 to 0.59 in a standard three-hypothesis scenario as $P(E \mid H_c)$ varies across its full range --- but both assignments avoid Dutch Books. Coherence does not constrain the catch-all at all.

<!-- Verified numerically: see verification/check_section4_defenses.py, verify_coherence_trivial() -->

This means that two "rational" subjective Bayesians, facing identical evidence, can reach opposite conclusions. Alice walks away confident in $H_1$; Bob walks away thinking the catch-all dominates. Both are coherent. Both updated correctly given their assumptions. Neither can accuse the other of irrationality. And neither the framework nor the evidence provides any way to adjudicate between them.

If this is what Bayesian epistemology amounts to --- "your posterior is whatever it is, and as long as you're coherent, you're rational" --- then Bayesianism is not an epistemology. It is a *consistency constraint*. Useful, certainly: coherence rules out some clearly irrational belief states. But a consistency constraint is not a theory of how evidence bears on hypotheses. Boolean logic is also a consistency constraint, and no one claims it is a complete epistemology.

The community-level defense --- that diverse catch-all assignments effectively explore the possibility space --- does not save the framework. If the justification for Bayesian reasoning is that agents with better catch-all assignments will be vindicated by their track records, then the epistemological work is being done by the track record, not by Bayes' theorem. This reduces to the calibration defense (Section 4.6).

#### Partial Validity

Subjective Bayesianism is honest about the limits of what formal rationality can deliver. The coherence requirement is genuinely valuable --- it exposes inconsistencies, enables decision-theoretic foundations, and provides a common framework for reasoning under uncertainty. The critique is not that coherence is worthless, but that it is insufficient for epistemology. Bayesianism advertised as "the logic of science" promises more than coherence. The subjective Bayesian who retreats to pure coherence has saved consistency at the cost of epistemological content.

### 4.3 "Use Maximum Entropy" --- The Jaynesian Defense

#### The Defense, Steelmanned

Edwin Jaynes (2003) developed the maximum entropy (MaxEnt) principle as the centerpiece of an objective Bayesian program. <!-- CITATION_NEEDED: Jaynes 2003, *Probability Theory: The Logic of Science*, Ch. 11-12 on MaxEnt --> The principle states: given a set of constraints (expected values, known marginals, symmetry conditions), assign the probability distribution that maximizes Shannon entropy subject to those constraints. This distribution is uniquely determined, makes the fewest additional assumptions beyond what is known, and can be derived from a set of compelling axioms --- consistency, coordinate invariance, and subset independence (Shore and Johnson 1980). <!-- CITATION_NEEDED: Shore and Johnson 1980, "Axiomatic Derivation of the Principle of Maximum Entropy and the Principle of Minimum Cross-Entropy" -->

Applied to the catch-all, the Jaynesian defense would proceed as follows. We lack specific information about what unconceived hypotheses predict. MaxEnt says: assign the distribution over $P(E \mid H_c)$ that maximizes entropy given our constraints. If we have no constraints at all, the maximum entropy distribution over $[0,1]$ is the uniform distribution, yielding $P(E \mid H_c) = 0.5$ as the expected value. If we have some constraints --- perhaps we know the base rate at which evidence of type $E$ occurs --- we can incorporate them and get a unique, principled answer.

Williamson (2010) develops a thoroughgoing objective Bayesianism that extends Jaynes's program, arguing that MaxEnt provides a fully determined prior and likelihood assignment in any well-specified problem. <!-- CITATION_NEEDED: Williamson 2010, *In Defence of Objective Bayesianism*, specific treatment of MaxEnt priors --> On this view, the catch-all likelihood is not arbitrary --- it is determined by the MaxEnt procedure, and any apparent arbitrariness reflects a failure to apply the principle correctly.

#### Why It Fails Against the Catch-All

The MaxEnt defense encounters three problems specific to the catch-all, each independently sufficient to undermine it.

**First, MaxEnt requires a well-defined outcome space.** The entropy $H = -\sum p_i \log p_i$ is defined over a set of mutually exclusive outcomes. For MaxEnt to yield a distribution over what the catch-all predicts, we need to specify the space of possible predictions. But the catch-all is the disjunction of all unconceived hypotheses. We do not know what these hypotheses are, so we cannot enumerate their predictions. The outcome space is undefined, and entropy cannot be maximized over an undefined space.

One might try defining the outcome space as $\{E, \neg E\}$, yielding $P(E \mid H_c) = 0.5$ from MaxEnt. But this assumes a binary partition of outcomes, which is itself an arbitrary choice. The evidence might be a continuous measurement or a complex dataset. The choice of partition determines the MaxEnt solution, and this choice is unconstrained by the principle.

**Second, MaxEnt is language-dependent.** This is the lesson of Bertrand's paradox and van Fraassen's cube factory. <!-- CITATION_NEEDED: van Fraassen 1989, *Laws and Symmetry*, Ch. 12 on the cube factory --> In Bertrand's paradox, asking "what is the probability that a random chord of a circle exceeds the side of the inscribed equilateral triangle?" yields different answers depending on whether randomness is defined over the chord's midpoint, its endpoints, or its distance from the center. Each parameterization satisfies MaxEnt but gives a different answer.

Van Fraassen's cube factory sharpens the point: MaxEnt over a cube's side length (uniform on $[0,1]$) differs from MaxEnt over its face area (uniform on $[0,1]$), though the two are deterministically related. For the catch-all, $P(E \mid H_c)$ can be parameterized in many ways --- over binary outcomes, continuous measurements, likelihood ratios, or predictive distributions --- and each yields a different MaxEnt value. Jaynes acknowledges the problem of transformation groups and proposes invariance arguments, but these require structural information that the catch-all, by its nature, does not provide. <!-- CITATION_NEEDED: Jaynes 2003 on transformation groups and their role in MaxEnt -->

**Third, even if MaxEnt yielded a unique answer, it would be a default, not knowledge.** The catch-all likelihood $P(E \mid H_c)$ is a substantive empirical claim about what unconceived theories predict. Setting it to 0.5 (or any other MaxEnt value) is not a statement about the world --- it is a statement about our ignorance. But Bayesian updating treats it as a genuine likelihood, weighting it against the named hypotheses' likelihoods to determine the posterior. The MaxEnt value thus plays an epistemic role (determining belief revision) that its epistemic status (a default assumption reflecting ignorance) does not support. Using a "know-nothing" default as though it were a substantive likelihood is a category error that MaxEnt does not acknowledge, let alone resolve.

#### Partial Validity

MaxEnt is a powerful tool in constrained inference problems. When the outcome space is well-defined, the constraints are genuine, and the parameterization is natural, MaxEnt provides a principled and often excellent default distribution. Its successes in statistical mechanics, where the microstate space is defined by physics and the constraints are conserved quantities, are not in dispute. The problem is specifically that the catch-all lacks the structure that MaxEnt needs to operate: a defined outcome space, a natural parameterization, and constraints that reflect knowledge rather than the absence of it.

### 4.4 "Use Solomonoff Induction"

#### The Defense, Steelmanned

Solomonoff induction (Solomonoff 1964) is perhaps the most ambitious attempt to solve the problem of priors and, by extension, the catch-all problem. <!-- CITATION_NEEDED: Solomonoff 1964, "A Formal Theory of Inductive Inference" --> The approach defines a universal prior over all computable hypotheses: each hypothesis is a program for a universal Turing machine (UTM), and its prior probability is $2^{-K(h)}$, where $K(h)$ is the Kolmogorov complexity (length of the shortest program producing $h$). This prior is universal in the sense that it dominates every computable probability distribution --- any pattern that any computable predictor can detect, the Solomonoff prior can detect, up to a constant multiplicative factor.

The appeal for the catch-all problem is direct. The Solomonoff prior does not require the agent to enumerate hypotheses in advance. Every computable hypothesis is *already in the prior*, weighted by its complexity. There is no catch-all because there are no unconceived hypotheses --- every computable hypothesis is conceived, at least implicitly, by the prior. The problem of unconceived alternatives is dissolved by conceiving of all alternatives at once.

Hutter (2005) develops this into AIXI, a formal theory of optimal rational agency. <!-- CITATION_NEEDED: Hutter 2005, *Universal Artificial Intelligence* --> In the LessWrong rationalist community, Solomonoff induction is often treated as the *theoretical ideal* of inductive reasoning --- the gold standard against which practical methods are measured --- because it is theoretically complete in the sense of converging on any computable regularity in the data. <!-- Note: an earlier draft attributed the phrase "the last invention that needs to be made" to Yudkowsky in connection with Solomonoff induction; this could not be verified and has been removed. The phrase is associated with the AGI context more broadly. -->

#### Why It Fails Against the Catch-All

Solomonoff induction is a remarkable theoretical construction, and its failures against the catch-all problem are instructive precisely because they reveal the depth of the problem.

**First, Solomonoff induction is uncomputable.** The Kolmogorov complexity $K(h)$ is not a computable function. The Solomonoff prior is a mathematical ideal that no finite agent can implement, even in principle. Defenders argue it serves as a normative ideal, like the axioms of probability themselves. This has some force --- but a normative ideal that cannot be approximated in the relevant cases is a weaker justification than it first appears.

**Second, the prior is UTM-dependent.** The Kolmogorov complexity of a string depends on the choice of universal Turing machine. Different UTMs assign different complexity values, and hence different priors, to the same hypothesis. The invariance theorem guarantees that the difference is bounded by a constant --- $|K_U(h) - K_V(h)| \leq c_{UV}$ for UTMs $U$ and $V$ --- but this constant can be arbitrarily large, and for finite data sets, it can dominate the likelihood. <!-- CITATION_NEEDED: Li and Vitányi 2008, *An Introduction to Kolmogorov Complexity and Its Applications*, invariance theorem -->

This means the Solomonoff prior is not unique. It is a family of priors, one for each UTM, and the choice of UTM is itself a free parameter that shapes the posteriors. The catch-all problem, which was supposed to be dissolved, reappears in a different guise: instead of asking "what does the catch-all predict?" the agent must ask "which UTM should I use?" --- and there is no principled way to answer this within the framework.

**Third, the computability assumption is substantive.** Solomonoff induction covers all *computable* hypotheses. But the true state of the world may not be computable. The assumption that all relevant hypotheses are computable functions is a substantive metaphysical claim, not a logical truth, and it has no Bayesian justification. If the true hypothesis is not computable, the Solomonoff prior assigns it probability zero, and no amount of evidence can recover it. This is precisely the catch-all problem in computational dress: the "catch-all" of non-computable hypotheses has prior zero, making them permanently invisible. <!-- CITATION_NEEDED: this point is made in various places; see e.g. Hutter 2005 on the scope assumptions of Solomonoff induction -->

**Fourth, the short-program bias is unjustified for open-world epistemology.** The Solomonoff prior assigns higher probability to shorter programs, embodying a particular formalization of Occam's razor. But this is UTM-dependent: a hypothesis "simple" in one programming language may be "complex" in another. The identification of simplicity with short description length is one formalization among many, and its appropriateness depends on the domain.

**Fifth, the catch-all problem recurs at a higher level of abstraction.** Even within the space of computable hypotheses, a working scientist must choose which programs to explicitly evaluate and which to leave in the "tail" of the prior. The tail of the Solomonoff prior --- the infinite sum of programs not explicitly considered --- functions as a catch-all. How its aggregate likelihood relates to the likelihoods of the explicitly evaluated programs depends on the UTM, the programming language, and the arbitrary cutoff between "named" and "unnamed" hypotheses. The problem is not dissolved; it is displaced.

#### Partial Validity

Solomonoff induction is a genuine contribution to the theory of induction: a prior that is universal over all computable measures with optimal convergence properties. <!-- CITATION_NEEDED: Solomonoff convergence theorem, see Hutter 2005 or Li and Vitányi 2008 --> The failure is not that the construction is uninteresting but that its idealizations --- computability, UTM choice, uncomputability of the prior --- are precisely what the catch-all problem targets. Solomonoff induction reveals what a complete Bayesian epistemology would require: infinite computation and a uniquely correct language for describing hypotheses. The absence of both is the catch-all problem restated in its strongest form.

### 4.5 "Just Condition on the Model Class"

#### The Defense, Steelmanned

The most pragmatically sophisticated Bayesian response is to accept the catch-all problem and sidestep it. In practice, Bayesian model comparison conditions on the model class: "given that the true model is one of $M_1, \ldots, M_k$, which is most supported by the evidence?" This is standard methodology in Bayesian statistics, and it is explicit about its scope. It does not claim to identify the true theory of the world. It claims to identify the best available theory within a specified set.

This defense gains credibility from its honesty. Gelman et al. (2013) present Bayesian model checking and comparison without pretending that the model class is exhaustive; the spirit of their approach is that all models are approximations and the goal is to find the most useful one. <!-- Note: an earlier draft presented this as a direct quote from Gelman et al. (2013); the phrasing is a paraphrase rather than a verbatim quotation, so quotation marks have been removed. CITATION_NEEDED: verify the specific passage in Gelman et al. 2013 being paraphrased. --> Box's aphorism --- "all models are wrong, but some are useful" --- is embraced rather than resisted. <!-- CITATION_NEEDED: Box 1976, "Science and Statistics" -->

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

A practical-minded Bayesian might bypass the philosophical debate entirely and point to results. Bayesian methods work. Prediction markets that aggregate Bayesian-style reasoning outperform alternative forecasting methods (Tetlock and Gardner 2015). <!-- CITATION_NEEDED: Tetlock and Gardner 2015, *Superforecasting*, specific findings on calibration --> Weather forecasting, which uses Bayesian model averaging, produces calibrated probabilistic predictions --- when the forecast says 70% chance of rain, it rains roughly 70% of the time. Medical diagnosis using Bayesian networks outperforms unaided clinical judgment in many settings. <!-- CITATION_NEEDED: specific studies on Bayesian networks in medical diagnosis -->

The strongest version argues that the ultimate test of an epistemological framework is whether it produces accurate beliefs, and Bayesian methods do so across a wide range of domains. The gap may be real in principle but negligible in practice --- like the incompleteness theorems for everyday arithmetic. Tetlock's superforecasters, who consistently outperform base rates and domain experts, tend to use explicitly Bayesian reasoning: start with base rates, update incrementally, calibrate confidence to track record.

#### Why It Fails to Validate Bayesian Epistemology

The calibration defense confuses two things: Bayesian *statistics* (a set of mathematical tools) and Bayesian *epistemology* (a philosophical claim about the nature of rational belief). The empirical successes are real, but they are successes of the former, not evidence for the latter.

Consider where Bayesian methods are best calibrated. Weather forecasting operates within well-specified physics; forecasters compare models *within* atmospheric dynamics, not questioning whether atmospheric physics is fundamentally wrong. Prediction markets operate on well-defined questions with stipulated outcomes. Both are closed-world or near-closed-world reasoning. Calibration over such problems tells you that Bayesian-style reasoning works for well-posed prediction problems. It does not tell you that Bayesian epistemology handles the catch-all.

The catch-all problem arises specifically in *open-world* reasoning, where the true hypothesis may not be among those conceived. These are the cases where calibration data is, by definition, unavailable. You cannot calibrate your catch-all assignments by checking them against outcomes, because the whole point is that you do not know what the catch-all contains. To calibrate, you would need to wait for the true theory to be discovered, at which point the catch-all assignment is moot. Calibration is retrospective; the catch-all problem is prospective.

The superforecasters Tetlock celebrates are good at *well-defined* problems. But the catch-all is a problem about the *framing* of problems --- a superforecaster asking "What is the probability that none of my hypotheses is correct?" is asking a question their calibration training does not equip them to answer.

The incompleteness analogy is instructive but cuts the wrong way. Bayesian methods work in everyday inference because everyday inference does not push against the catch-all problem. But Bayesian *epistemology* claims to be more than everyday inference --- it claims to guide reasoning where the hypothesis space is open. The incompleteness analogy supports our position: the limitation matters precisely where the ambitious claims are made.

#### Partial Validity

Bayesian methods are genuinely useful, and their track record in well-defined domains is genuinely impressive. This paper does not dispute this. The track-record defense succeeds in establishing that Bayesianism is a powerful statistical toolkit. It fails to establish that Bayesianism is a complete epistemology of science, because the domains of success are precisely the domains where the catch-all problem does not arise.

### 4.7 Imprecise Probabilities / Robust Bayesianism

#### The Defense, Steelmanned

The most philosophically sophisticated response to the catch-all problem concedes the central claim and reframes it as a starting point. Imprecise probability theory, developed by Levi (1980), Walley (1991), and more recently by Joyce (2010), abandons the requirement that credences be point-valued. <!-- CITATION_NEEDED: Levi 1980, *The Enterprise of Knowledge*; Walley 1991, *Statistical Reasoning with Imprecise Probabilities*; Joyce 2010, "A Defense of Imprecise Credences in Inference and Decision Making" --> Instead of assigning $P(E \mid H_c)$ a single number, the agent assigns an interval $[\lambda_{\min}, \lambda_{\max}]$ and propagates it through Bayes' theorem, yielding an interval-valued posterior --- a *credal set* rather than a single probability function.

The strongest version of this defense runs: "You have shown that precise Bayesianism fails for the catch-all. We agree. That is exactly why we advocate imprecise Bayesian epistemology. Your Posterior Indeterminacy Theorem (Section 3) computes the range of posteriors as $\lambda$ varies --- this is precisely the credal set that our framework treats as the correct epistemic output. Your result is our starting point, not our failure. The interval $[0.22, 0.59]$ for $P(H_1 \mid E)$ is not a scandal; it is an honest representation of what the evidence, absent knowledge of the catch-all, supports."

This defense has genuine philosophical backing. Joyce (2010) argues that imprecise credences better represent the structure of evidence, particularly when that evidence is ambiguous or incomplete. <!-- CITATION_NEEDED: Joyce 2010, specific arguments for imprecise credences under ambiguity --> Walley (1991) develops a full decision theory for imprecise probabilities, showing that interval-valued credences can ground rational action through decision rules such as maximality and $\Gamma$-maximin. <!-- CITATION_NEEDED: Walley 1991, Ch. 5 on decision theory with imprecise probabilities --> The framework is not a vague gesture; it is a mathematically rigorous alternative to precise Bayesianism.

#### Why It Concedes the Central Claim

The imprecise probability defense is arguably the most defensible retreat available to the Bayesian. But it is a retreat, and it concedes the paper's central thesis: that Bayesian epistemology cannot deliver determinate posteriors for open-world scientific reasoning.

**First, imprecise posteriors are a concession, not a solution.** The traditional promise of Bayesian epistemology is that rational agents have *definite* credences that are updated via conditionalization, and that this process converges on truth. Jaynes (2003) presents probability theory as "the logic of science" --- a framework that yields unique, determinate answers to inferential questions. The imprecise Bayesian abandons this promise. The output is no longer "your rational credence in $H_1$ is 0.42" but "your rational credence in $H_1$ is somewhere in $[0.22, 0.59]$." This may be honest, but it is a different --- and weaker --- claim than what Bayesian epistemology traditionally advertises. One cannot simultaneously maintain that Bayesianism is "the logic of science" and that its outputs are 37-percentage-point-wide intervals.

**Second, the intervals grow rather than shrink with evidence, absent strong assumptions about the catch-all.** Each new piece of evidence $E_k$ introduces another factor of $P(E_k \mid H_c)$ into the likelihood. If the agent maintains an interval for each such factor, the compound interval after $n$ updates is the product of $n$ intervals. The indeterminacy does not wash out; it accumulates. The sequential updating results of Section 3 demonstrate this: two agents who differ only in catch-all likelihoods diverge to a 75-percentage-point gap after 20 updates. The imprecise Bayesian who honestly propagates this uncertainty will find their credal set expanding with each update --- the opposite of what the Bayesian promise of "evidence narrows uncertainty" is supposed to deliver. Evidence narrows uncertainty about the *named* hypotheses (conditional on the catch-all being fixed), but it cannot narrow uncertainty about the catch-all itself, because the catch-all likelihood is not a quantity that evidence can constrain.

**Third, imprecise probabilities defer rather than solve the justification problem.** The imprecise Bayesian still needs *bounds* on $P(E \mid H_c)$ --- a minimum $\lambda_{\min}$ and a maximum $\lambda_{\max}$. What justifies these bounds? The full interval $[0, 1]$ is always formally permissible, but yields posteriors so wide as to be vacuous. Any narrower interval requires a substantive claim about what unconceived theories predict --- a claim that faces exactly the same difficulties as assigning a point value. The problem has not been resolved; it has been transformed from "what is $P(E \mid H_c)$?" to "what are the bounds on $P(E \mid H_c)$?" The latter question is marginally less demanding, but the underlying epistemic access problem is identical. You are still making claims about the predictive content of theories you have not conceived.

**Fourth, when the intervals are wide enough to be honest, they are typically too wide to guide action or adjudicate between theories.** A credal set of $[0.22, 0.59]$ for a single hypothesis, after a single piece of evidence, does not tell a scientist whether to pursue $H_1$ or invest in alternatives. As the intervals widen with sequential evidence, the imprecise Bayesian's epistemic state approaches *suspension of judgment* --- which is perhaps the right attitude, but one that does not require the Bayesian apparatus to reach.

#### Partial Validity

Imprecise probability theory is the most intellectually honest version of Bayesian epistemology in the face of the catch-all problem. It correctly diagnoses the deficiency of precise posteriors in open-world settings, provides a mathematically rigorous framework for reasoning with indeterminate credences, and has genuine applications in robust statistics and decision-making under ambiguity. The paper's results are *compatible* with imprecise Bayesianism --- indeed, the Posterior Indeterminacy Theorem can be read as computing the credal set that the imprecise Bayesian should adopt. The critique is not that imprecise Bayesianism is wrong but that it represents a significant weakening of the Bayesian epistemological program. It abandons the claim that evidence yields determinate rational credences, which is the claim that made Bayesian epistemology distinctive and ambitious. What remains --- "evidence yields interval-valued credences whose width depends on structural ignorance" --- is true, but it is not "the logic of science." It is an honest accounting of the limits of formal epistemology in open-world reasoning.

### 4.8 Hierarchical Bayes / Hyperpriors on $\lambda$

#### The Defense, Steelmanned

A technically sophisticated Bayesian might propose handling the unknown catch-all likelihood within the Bayesian framework itself. The move: treat $\lambda = P(E \mid H_c)$ not as a fixed parameter but as a random variable with its own prior distribution --- a *hyperprior*. For instance, place a $\text{Beta}(\alpha, \beta)$ distribution on $\lambda$ and compute the posterior by marginalizing:

$$P(H_i \mid E) = \int_0^1 P(H_i \mid E, \lambda) \, \pi(\lambda) \, d\lambda$$

where $\pi(\lambda)$ is the hyperprior. This is standard hierarchical Bayesian methodology, widely used in modern statistics to handle nuisance parameters and structural uncertainty. The appeal is that it stays entirely within the Bayesian framework: uncertainty about $\lambda$ is treated as just another form of uncertainty, handled by the same machinery of priors and marginalization.

Gelman et al. (2013) develop hierarchical models extensively and note that "the Bayesian framework naturally accommodates uncertainty at multiple levels" through hyperpriors. <!-- CITATION_NEEDED: Gelman et al. 2013, specific discussion of hierarchical priors and hyperpriors --> The strongest version of the defense argues that the catch-all likelihood is simply a parameter at a higher level of the model, and that worrying about its value is like worrying about any nuisance parameter --- the Bayesian framework already has the tools to handle it.

#### Why It Fails Against the Catch-All

The hierarchical Bayes defense is a more sophisticated version of Horn A (assign $P(E \mid H_c)$ a value), but the sophistication does not resolve the underlying problem. It displaces the arbitrariness rather than eliminating it.

**First, the hyperprior on $\lambda$ faces the same justification problem as $\lambda$ itself.** Why $\text{Beta}(1, 1)$ (uniform)? Why not $\text{Beta}(0.5, 0.5)$ (Jeffreys prior)? Why not $\text{Beta}(2, 5)$ (encoding a mild belief that unconceived hypotheses are poor predictors of the evidence)? Different hyperpriors yield different marginalized posteriors. In standard hierarchical modeling, the hyperprior is constrained by data at the group level --- for instance, a hyperprior on treatment effects is informed by the observed distribution of effects across studies. But there is no analogous data for the catch-all likelihood. There is no population of "catch-all likelihoods from past scientific revolutions" from which to estimate the hyperprior's parameters. The hyperprior is as unconstrained by evidence as the parameter it is supposed to tame.

**Second, the strategy invites an infinite regress.** If the hyperprior $\pi(\lambda)$ is itself unjustified, the natural Bayesian response is to put a hyper-hyperprior on its parameters --- a prior on $\alpha$ and $\beta$ --- and marginalize again. But this hyper-hyperprior faces the same challenge. The regress must terminate somewhere in an unjustified distributional choice. At whatever level it terminates, the arbitrariness that the hierarchy was meant to absorb reappears. The regress does not resolve the problem; it postpones it.

**Third, marginalizing over $\lambda$ with a given hyperprior produces a weighted average of posteriors --- weighted by the hyperprior.** If the hyperprior is uniform, the marginalized posterior is simply the average of $P(H_i \mid E, \lambda)$ over $\lambda \in [0, 1]$. This average is a definite number, but it inherits its definiteness from the hyperprior, not from the evidence or the structure of the problem. Change the hyperprior, and the average changes. The marginalization has converted the *visible* arbitrariness of choosing $\lambda$ into the *hidden* arbitrariness of choosing $\pi(\lambda)$. This is a loss of transparency, not a gain of justification.

**Fourth, this is essentially Horn A in distributional clothing.** Horn A's core problem is that assigning a definite value to $P(E \mid H_c)$ is arbitrary because the quantity is structurally inaccessible. The hierarchical move replaces the definite value with a definite distribution --- but a definite distribution over an inaccessible quantity is no more justified than a definite value. The arbitrariness has been spread across a distribution rather than concentrated in a point. This may produce more "reasonable-looking" posteriors (by averaging over the extremes), but the reasonableness is an artifact of the averaging, not a reflection of epistemic access to what unconceived theories predict.

#### Partial Validity

Hierarchical Bayesian modeling is a powerful and well-motivated technique when applied to parameters that are informed by data at some level of the hierarchy. In multi-level models where group-level data constrains the hyperprior, the approach is genuinely informative and represents real learning. The failure is specific to the catch-all, where no level of the hierarchy has access to data about what unconceived theories predict. The technique's legitimacy in other domains does not transfer to this one, because the epistemic access problem --- the core of the catch-all trilemma --- persists at every level of the hierarchy.

### 4.9 Summary: What the Defenses Establish and What They Do Not

The eight defenses considered in this section form a pattern. Each succeeds in a restricted domain and fails in the domain where Bayesian epistemology stakes its strongest claims:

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

The common thread is a scope restriction. Each defense works where the catch-all is absent or ignorable, and fails where the catch-all is present and consequential. This is not a coincidence. The catch-all problem is a *structural* feature of Bayesian inference applied to open-world reasoning, and no defense that operates within the framework's own resources can eliminate it --- because the framework's own resources (priors, likelihoods, conditionalization) are what generate the problem.

A sophisticated Bayesian who accepts all eight rebuttals faces a choice. She can retreat to the modest claim --- "Bayesianism is a useful set of statistical tools for reasoning within specified model classes" --- in which case the catch-all problem is acknowledged and contained. Or she can maintain the ambitious claim --- "Bayesianism is the logic of science, a universal framework for rational belief" --- in which case the catch-all problem is unmet, and the framework's posteriors are indeterminate in precisely the cases that matter most. The defenses collectively show that the first option is defensible and the second is not. That is a significant conclusion, and it is what this section establishes.

#### Objection: This Proves Too Much --- Every Framework Faces Analogous Problems

The most powerful objection to this entire section is that every epistemological framework has analogous limitations. Critical Rationalism faces the problem of choosing which theories to test. Likelihoodism faces the same catch-all problem for likelihood ratios. Inference to the Best Explanation faces the problem of unconceived explanations. If the catch-all defeats Bayesianism, does it not defeat everything?

#### Response

The objection correctly notes that unconceived alternatives are a general problem. But it incorrectly assumes the catch-all problem takes the same form in all frameworks. The catch-all problem is specifically about *quantitative inputs to a formal calculus*. Frameworks that do not require such inputs are not subject to this particular problem. Critical Rationalism, for example, evaluates theories by criticism and testing without computing posteriors from likelihoods. The question "How probable is the evidence given that all my current theories are wrong?" never arises. This does not make Critical Rationalism problem-free --- but it does not face *this* problem.

The argument is not that Bayesianism is uniquely flawed. It is that the catch-all problem is a specific structural defect arising from Bayesianism's specific commitments --- exhaustive partitions, precise likelihoods, conditionalization --- and that defenses operating within those commitments cannot resolve it.

### References

- Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis*, 2nd ed. Springer. <!-- CITATION_NEEDED: verify edition and year -->
- Box, G. E. P. (1976). "Science and Statistics." *Journal of the American Statistical Association*, 71(356), 791--799.
- de Finetti, B. (1937). "La prévision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincaré*, 7(1), 1--68.
- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Edwards, W., Lindman, H., and Savage, L. J. (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review*, 70(3), 193--242. <!-- CITATION_NEEDED: verify exact volume and pages for Edwards, Lindman, and Savage 1963 -->
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., and Rubin, D. B. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press.
- Howson, C. and Urbach, P. (2006). *Scientific Reasoning: The Bayesian Approach*, 3rd ed. Open Court.
- Hutter, M. (2005). *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*. Springer.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Joyce, J. M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." *Philosophical Perspectives*, 24(1), 281--323. <!-- CITATION_NEEDED: verify exact volume and pages for Joyce 2010 -->
- Levi, I. (1980). *The Enterprise of Knowledge: An Essay on Knowledge, Credal Probability, and Chance*. MIT Press. <!-- CITATION_NEEDED: verify publisher and year -->
- Li, M. and Vitányi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications*, 3rd ed. Springer.
- Ramsey, F. P. (1926). "Truth and Probability." In *The Foundations of Mathematics and Other Logical Essays*, R. B. Braithwaite (ed.), 156--198. Routledge and Kegan Paul, 1931. <!-- CITATION_NEEDED: verify publication history of Ramsey 1926 -->
- Savage, L. J. (1954). *The Foundations of Statistics*. John Wiley & Sons.
- Shore, J. E. and Johnson, R. W. (1980). "Axiomatic Derivation of the Principle of Maximum Entropy and the Principle of Minimum Cross-Entropy." *IEEE Transactions on Information Theory*, 26(1), 26--37. <!-- CITATION_NEEDED: verify exact volume and pages -->
- Solomonoff, R. J. (1964). "A Formal Theory of Inductive Inference." *Information and Control*, 7(1--2), 1--22, 224--254. <!-- CITATION_NEEDED: verify the split page ranges for Solomonoff 1964 -->
- Tetlock, P. E. and Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown.
- van Fraassen, B. C. (1989). *Laws and Symmetry*. Oxford University Press.
- Walley, P. (1991). *Statistical Reasoning with Imprecise Probabilities*. Chapman and Hall. <!-- CITATION_NEEDED: verify publisher -->
- Williamson, J. (2010). *In Defence of Objective Bayesianism*. Oxford University Press.
