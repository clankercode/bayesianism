# Audit: Missing Bayesian Defenses

**Date:** 2026-04-02
**Purpose:** Identify Bayesian defenses not addressed in Section 4 ("Failed Defenses") that a sophisticated Bayesian interlocutor might raise against the catch-all argument.

**Current defenses addressed (8):**
1. Convergence / "Priors Wash Out" (4.1)
2. Subjective Coherence (4.2)
3. Maximum Entropy / Jaynes (4.3)
4. Solomonoff Induction (4.4)
5. Model Conditioning (4.5)
6. Calibration / Track Record (4.6)
7. Imprecise Probabilities (4.7)
8. Hierarchical Bayes / Hyperpriors (4.8)

---

## Defense A: Iterative Model Expansion (Open Universe Models)

### The Defense, at Its Strongest

A sophisticated Bayesian does not commit to a fixed hypothesis space and then update forever within it. In practice, Bayesian reasoning is *iterative*: you start with a model, collect data, run posterior predictive checks, and when the model fails --- when the data look implausible under all named hypotheses --- you *expand* the model. You add new hypotheses, restructure the space, and re-initialize. The catch-all is never a permanent fixture; it is a temporary placeholder that triggers model expansion when its posterior grows large enough.

This defense can be formalized. Gelman's workflow of "model building, inference, model checking, model expansion" (Gelman et al. 2013, Ch. 6; Gelman et al. 2020, "Bayesian Workflow") treats the Bayesian apparatus as one phase within a larger loop. Box's dictum --- "all models are wrong, but some are useful" --- is operationalized: you use a model until it breaks, then you fix it. The catch-all is never assigned a likelihood in practice; it functions as an anomaly detector. When the posterior predictive distribution fails to match the data, the practitioner expands the model, and the old catch-all is replaced by new named hypotheses.

The strongest version: "You are attacking a straw Bayesian who picks a hypothesis space once and is stuck forever. Real Bayesian reasoning is a dynamic process. The catch-all never needs a precise likelihood because it never stays in the model long enough to matter. It is a sentinel, not a load-bearing parameter."

### Assessment

This defense has genuine force as a description of Bayesian *practice*, but it does not resolve the catch-all problem for Bayesian *epistemology*. Three issues:

**First, at every snapshot of the iterative process, the catch-all problem is fully present.** The agent at time $t$ has a model $\{H_1, \ldots, H_n, H_c\}$ and needs posteriors. Those posteriors depend on $P(E \mid H_c)$. The fact that the agent will later expand the model does not help her *now*. At every time step, the formalism demands a number it cannot supply. The iterative defense defers the problem rather than solving it; it trades one instance of the catch-all problem for a sequence of instances.

**Second, the "anomaly detection" framing smuggles in extra-Bayesian reasoning.** What triggers model expansion? Not Bayes' theorem --- Bayes' theorem has no "model failure" output. The decision to expand the model is driven by posterior predictive checks, residual analysis, or domain expertise --- all of which are judgments that sit outside the Bayesian calculus. If the justification for Bayesian epistemology is "Bayes plus extra-Bayesian anomaly detection," then the epistemological work is partly non-Bayesian, and the claim that Bayesianism is "the logic of science" is weakened.

**Third, the expansion itself reintroduces the catch-all problem.** When the agent adds $H_{n+1}$ to the space, the new model has a new catch-all $H_c' = H_c \setminus H_{n+1}$. Where do the new priors and likelihoods come from? The paper's Section 5.2 already shows that hypothesis-space refinement is the catch-all problem in a different costume: the posterior shift depends entirely on the relationship between $P(E \mid H_{n+1})$ and the old $P(E \mid H_c)$, and the latter was never determined. The iterative process does not escape the catch-all; it re-encounters it at every expansion step.

**Partial overlap with existing defenses:** The iterative defense overlaps with Section 4.5 (model conditioning) and Section 5.2 (hypothesis-space reformulation), but it is distinct enough in framing --- emphasizing the *process* rather than a static snapshot --- that a Bayesian will raise it as a separate point.

### Rating: **MUST ADDRESS**

This will be one of the first objections a practicing Bayesian raises, because it reflects how they actually work. The paper's current treatment in Section 5.2 (hypothesis-space refinement) addresses the static version but does not directly engage the dynamic/iterative framing. A brief subsection or a paragraph within an existing defense showing that the iterative process does not escape the catch-all at any step would close this gap.

---

## Defense B: Predictive Processing / The Bayesian Brain (Karl Friston's Free Energy Principle)

### The Defense, at Its Strongest

If biological cognition is fundamentally Bayesian --- as the free energy principle (Friston 2010) and the Bayesian brain hypothesis (Knill and Pouget 2004; Clark 2013) propose --- then the catch-all problem must have a practical solution, because brains clearly work. Organisms successfully navigate open-world environments, deal with novel stimuli, and revise their models of the world. If the brain is implementing approximate Bayesian inference (variational free energy minimization), and if this process handles novelty and surprise effectively, then the catch-all problem is solved in practice by whatever the brain does.

The strongest version: "You say the catch-all makes Bayesian epistemology unworkable. But billions of Bayesian brains are working right now. The free energy framework shows how: organisms minimize surprise (free energy) by updating generative models. When surprise is high --- when no current model predicts the data well --- the organism restructures its model. The catch-all is handled implicitly through the precision-weighting of prediction errors. If you think the catch-all is fatal, you need to explain why the Bayesian brain works."

### Assessment

This defense trades on an equivocation between Bayesian *inference* (a mathematical procedure) and Bayesian *epistemology* (a normative theory of belief).

**First, the Bayesian brain hypothesis is empirical and contested.** Whether the brain actually implements Bayesian inference is a live scientific question, not a settled fact. The free energy principle has been criticized as unfalsifiable (Colombo and Seriès 2012), and alternative computational frameworks (predictive coding, reinforcement learning, heuristic-based cognition) explain the same phenomena without Bayesian commitments. Even granting the Bayesian brain, the argument from "brains work" to "the catch-all is solved" is a non sequitur: brains may work *despite* getting catch-all assignments wrong, or they may work only in effectively closed-world domains (perceptual inference, motor control) where the catch-all is negligible.

**Second, the free energy framework operates in effectively closed worlds.** Friston's generative models have fixed structure within an inference episode. The "hypothesis space" for perceptual inference is defined by the model architecture (e.g., hierarchical Gaussian models of sensory input). There is no catch-all in the sense relevant to the paper: the brain is not doing open-world theory choice among scientific hypotheses. It is doing closed-world inference within a neurally implemented model class. This is exactly the domain where the paper already concedes Bayesian methods work (Section 4.5, model conditioning).

**Third, to the extent that brains handle novelty, they do so via mechanisms that are not Bayesian inference.** Surprise triggers model restructuring (updating the generative model's *structure*, not just its parameters). This is analogous to the iterative model expansion defense (Defense A above), and inherits the same problems: the restructuring step is not itself Bayesian, and the new model has a new catch-all.

**Fourth, the "ought from is" problem.** Even if the brain is Bayesian, it does not follow that Bayesian epistemology is normatively correct. The brain has many biases and failure modes. The claim that "the brain does X, therefore X is rational" is a naturalistic fallacy. Bayesian epistemology is supposed to be a normative theory of rational belief, not a description of what brains happen to do.

### Rating: **SHOULD ADDRESS**

A Bayesian with cognitive science background will raise this, but it is easier to deflect than the iterative defense because the equivocation between descriptive and normative is well-understood in philosophy. A brief remark noting that the Bayesian brain operates in effectively closed perceptual worlds and that normative epistemology is not settled by descriptive neuroscience would suffice.

---

## Defense C: Bayesian Nonparametrics (Dirichlet Process Priors, Infinite Mixture Models)

### The Defense, at Its Strongest

Bayesian nonparametric methods --- Dirichlet process priors (Ferguson 1973), the Indian buffet process (Griffiths and Ghahramani 2011), infinite mixture models, Gaussian process regression --- provide a framework in which the hypothesis space *grows automatically* with the data. A Dirichlet process mixture model, for example, allows the number of clusters to grow without bound as more data arrive. The model does not require the agent to specify the number of hypotheses in advance; new hypotheses are "born" from the data as needed. The catch-all is handled implicitly: the Dirichlet process prior assigns nonzero probability to every possible partition of the data, including partitions that invoke arbitrarily many clusters.

The strongest version: "Your argument assumes a fixed, finite hypothesis space plus a catch-all. Modern Bayesian methods transcend this. A Dirichlet process prior over the space of distributions places probability on every possible distribution, not just a finite list. There is no catch-all because the space is already infinite and the prior covers it. New hypotheses emerge from the prior as the data demand them."

### Assessment

Bayesian nonparametrics are a genuine and impressive technical achievement, but they do not resolve the catch-all problem for epistemology. The reasons are structural:

**First, "growing the hypothesis space" is not the same as "covering all hypotheses."** A Dirichlet process mixture model can add new clusters, but the *type* of hypothesis is fixed: it is always a mixture of distributions from a base measure. A DP mixture of Gaussians can grow to include arbitrarily many Gaussian components, but it will never produce a qualitatively different kind of model (e.g., a neural network, a physical theory, a causal model). The hypothesis space is infinite but *parametrically* constrained. The catch-all in the epistemological sense --- "the true theory might be of a kind you have not imagined" --- is not addressed by adding more components of the same type.

**Second, the base measure of a Dirichlet process IS the catch-all in disguise.** A Dirichlet process is parameterized by a base measure $G_0$ and a concentration parameter $\alpha$. The base measure specifies the distribution from which new hypotheses are drawn. Choosing $G_0$ is choosing what "unconceived hypotheses" look like --- their distribution over parameter space. This is precisely the catch-all likelihood problem in a continuous setting: What distribution should new, unconceived hypotheses follow? Why Gaussian rather than Cauchy? Why this base measure rather than that one? The base measure is an arbitrary choice that shapes posteriors, especially for novel clusters. The catch-all problem has been absorbed into the base measure, not solved.

**Third, the concentration parameter $\alpha$ controls how readily new hypotheses are admitted, and it is itself a free parameter.** A large $\alpha$ means many small clusters (high openness to novelty); a small $\alpha$ means few large clusters (low openness). This is structurally analogous to $P(H_c)$: it determines how much probability mass is available for unconceived alternatives. The concentration parameter can be given a hyperprior, but then we are back to the hierarchical Bayes defense (Section 4.8), with its attendant regress.

**Fourth, Bayesian nonparametrics operate over *statistical* hypothesis spaces, not *scientific* hypothesis spaces.** The "hypotheses" in a DP mixture are distributions over data, not scientific theories. The question "is Newtonian mechanics or general relativity correct?" cannot be formulated as a nonparametric clustering problem. The paper's argument targets Bayesian epistemology's claim to adjudicate between scientific theories, not its capacity to fit flexible statistical models. Bayesian nonparametrics are a powerful statistical tool, not an epistemological solution.

### Rating: **MUST ADDRESS**

This is the defense most likely to come from a technically sophisticated Bayesian statistician or machine learning researcher. They will genuinely believe that infinite-dimensional priors dissolve the catch-all, and the rebuttal --- that the base measure IS the catch-all --- is not obvious without explanation. This should be addressed, perhaps as a brief addition to the Solomonoff section (4.4) or as its own short subsection, since the structural similarity (the catch-all reappears in the base measure/UTM choice) is the same pattern.

---

## Defense D: Reference Priors / Jeffreys Priors (Objective Bayesianism)

### The Defense, at Its Strongest

The objective Bayesian tradition (Bernardo 1979; Berger, Bernardo, and Sun 2009) develops *reference priors* --- priors that are derived from the structure of the statistical model rather than from subjective judgment. Jeffreys priors, the best known, are defined as $\pi(\theta) \propto \sqrt{\det I(\theta)}$, where $I(\theta)$ is the Fisher information matrix. These priors are invariant under reparameterization and maximize the expected Kullback-Leibler divergence between prior and posterior (i.e., they are "maximally noninformative" in an information-theoretic sense). Reference priors extend this to multiparameter settings.

Applied to the catch-all: perhaps a reference prior on $\lambda = P(E \mid H_c)$ could be derived from the structure of the problem, giving a principled, non-arbitrary assignment. The Jeffreys prior for a Bernoulli parameter is $\text{Beta}(0.5, 0.5)$, which might serve as an objective baseline for the catch-all likelihood.

### Assessment

This defense is already partially addressed by Sections 4.3 (MaxEnt) and 4.8 (Hierarchical Bayes), but the specific reference-prior framing deserves explicit treatment because it is the most technically precise version of the objectivist program.

**First, Jeffreys priors require a parametric model.** The Fisher information matrix $I(\theta)$ is defined for a parametric statistical model $\{f(x \mid \theta) : \theta \in \Theta\}$. But the catch-all is not a parametric model --- it is a disjunction of unknown hypotheses. There is no likelihood function $f(x \mid \lambda)$ from which to compute Fisher information, because $\lambda$ is not a parameter of a well-defined statistical model. It is an aggregate over an undefined space. The machinery of reference priors simply does not apply.

**Second, even if a reference prior could be computed, it would face the language-dependence problem.** Reference priors are invariant under reparameterization of $\theta$, but the catch-all likelihood can be parameterized in multiple ways (as a probability, as a log-odds ratio, as a likelihood ratio relative to a named hypothesis), and these are not related by smooth reparameterization of the same model. Different parameterizations correspond to different models, and reference priors give different answers for different models.

**Third, the deeper issue is the same as for MaxEnt.** A reference prior on $\lambda$ is a statement about ignorance, not about the world. Using it as a genuine likelihood in Bayes' theorem gives it an epistemic role its epistemic status does not support. The category error identified in Section 4.3 applies with equal force.

### Rating: **SHOULD ADDRESS**

This will come up in conversations with objective Bayesians (Berger, Bernardo school), but it is close enough to the existing MaxEnt defense that a brief mention or footnote noting that reference priors face the same structural problem (no parametric model for the catch-all) would suffice. It does not require a full subsection.

---

## Defense E: PAC-Bayes and Learning-Theoretic Guarantees

### The Defense, at Its Strongest

PAC-Bayes theory (McAllester 1999; Catoni 2007; Alquier 2024) provides performance guarantees for Bayesian-like learning algorithms that hold *regardless of whether the prior is correctly specified*. A PAC-Bayes bound states that, with high probability over the training data, the generalization error of the posterior distribution is bounded by a function of the empirical risk plus a complexity penalty (the KL divergence between posterior and prior). Crucially, this bound holds for *any* prior --- it does not require the prior to "contain the truth."

The defense: "You worry that the catch-all likelihood is arbitrary. But PAC-Bayes shows that even with a misspecified prior, Bayesian methods generalize well. The prior doesn't need to be 'right' --- it just needs to be not too far from the posterior that the data select. The catch-all can be assigned any value; the PAC-Bayes guarantee ensures the resulting predictions are good."

### Assessment

This defense confuses predictive performance with epistemological correctness.

**First, PAC-Bayes bounds are about generalization error, not about posterior correctness.** The bound says the posterior's predictions will be close to those of the best hypothesis in the model class, up to a complexity penalty. It does not say the posterior probabilities are *correct* --- that they reflect the actual probability of each hypothesis. An agent can have excellent generalization (low prediction error) while assigning wildly wrong posteriors. The paper's argument is about posteriors as *degrees of belief*, not about prediction accuracy. PAC-Bayes is silent on the former.

**Second, PAC-Bayes guarantees are relative to the model class.** The bound compares the posterior to the best hypothesis *in the support of the prior*. If the true hypothesis is not in the prior's support (i.e., if it is in the catch-all), the guarantee says only that you will do as well as the best wrong hypothesis. This is model conditioning (Section 4.5) with a performance guarantee attached --- useful, but not an answer to the catch-all problem.

**Third, the KL divergence penalty means the choice of prior matters.** A bad prior leads to a large KL term and thus a weak bound. The catch-all likelihood affects which hypotheses the posterior concentrates on, and thus affects the KL divergence. The PAC-Bayes bound does not neutralize prior misspecification; it *quantifies* its cost. The catch-all problem is still present, just measured in bits rather than probability points.

**Fourth, PAC-Bayes is a frequentist guarantee about a Bayesian procedure.** It evaluates Bayesian methods by non-Bayesian standards (worst-case generalization over data draws). If the defense of Bayesian epistemology rests on frequentist guarantees, the epistemological work is being done by frequentist reasoning, not by Bayesianism. This is structurally analogous to the calibration defense (Section 4.6): the justification is external to the framework.

### Rating: **SHOULD ADDRESS**

This will come from the machine learning community. It is a sophisticated objection, but the rebuttal is clean: PAC-Bayes is about prediction, not belief; about the model class, not the open world. A brief paragraph noting the distinction between generalization guarantees and posterior correctness, and the overlap with Section 4.6 (calibration), would handle it.

---

## Defense F: Pragmatic / Decision-Theoretic Defense

### The Defense, at Its Strongest

Even if posteriors are indeterminate, Bayesian decision theory may still be the best available framework for making decisions under uncertainty. The expected utility framework (Savage 1954) says: choose the action that maximizes expected utility, computed using your posterior. If the posterior is indeterminate (a range rather than a point), one can use robust decision theory --- e.g., minimax regret, $\Gamma$-maximin, or maximality --- to select actions that perform well across the range of possible posteriors. The indeterminacy of the catch-all may matter for epistemology (what to believe) but not for decision theory (what to do), because the optimal action may be robust across the range of posteriors the catch-all creates.

The strongest version: "Epistemology is in the service of action. If the best action is the same regardless of the catch-all likelihood, then the catch-all problem is practically irrelevant. And even when it isn't, Bayesian decision theory with imprecise probabilities (Walley 1991) gives the best available decision procedures. What alternative do you propose?"

### Assessment

This defense has genuine pragmatic merit but concedes the epistemological point.

**First, it explicitly abandons the epistemological claim.** If the defense is "posteriors are indeterminate, but decisions can still be made," then the defender has conceded that Bayesianism fails as an epistemology of science and retreated to the claim that it is a useful decision framework. This is consistent with the paper's conclusion (Section 7): Bayesianism is a powerful tool, not a general epistemology. The pragmatic defense *agrees* with the paper's thesis.

**Second, the claim that optimal actions are robust to the catch-all is empirically false in many cases.** Section 3.7 already notes this: whether to fund a research program, whether to base policy on a theory, whether to treat a theory as established --- these decisions depend on absolute confidence, not just relative ranking. When $P(H_1 \mid E)$ ranges from 22% to 59%, the action implications are very different (e.g., invest heavily vs. hedge broadly). Robust decision theory handles this by computing actions over the full range, but the output is often "suspend judgment" or "hedge" --- which is also the output of non-Bayesian frameworks that acknowledge uncertainty without quantifying it.

**Third, robust decision theory under imprecise probabilities is essentially the imprecise Bayesianism defense (Section 4.7) applied to decisions.** The paper already addresses this. The pragmatic framing adds the observation that the decision may be robust even when the posterior is not, but this observation is domain-specific and does not rehabilitate Bayesian epistemology.

### Rating: **SHOULD ADDRESS**

This is a natural retreat position, and a sophisticated Bayesian will take it. The key point is that it *concedes* the paper's thesis rather than rebutting it. A brief paragraph noting this concession --- perhaps as a remark in Section 4.9 (Summary) or Section 7 (Conclusion) --- would handle it. The paper already comes close to saying this in Section 7.2 ("What Bayesianism Gets Right") but could make the concession point more explicit.

---

## Defense G: Pluralist Bayesianism / Prior Robustness / Community of Priors

### The Defense, at Its Strongest

Rather than seeking a single correct prior (or catch-all likelihood), the Bayesian can work with a *community of priors* --- a set of probability functions representing the range of reasonable opinion. If the posteriors computed from all priors in the community agree on a conclusion (e.g., "$H_1$ is most probable"), then that conclusion is robust and can be endorsed despite prior indeterminacy. This is the approach of robust Bayesian analysis (Berger 1985, 1994) and is related to but distinct from imprecise probabilities: rather than representing a single agent's indeterminate credences, it represents the range of a community of agents with different but reasonable priors.

The strongest version: "We don't need a unique posterior. We need conclusions that are robust across reasonable priors. The catch-all introduces a free parameter; we vary it and check which conclusions survive. Those that survive are the genuinely evidence-supported ones."

### Assessment

This defense is already largely addressed by Section 4.7 (Imprecise Probabilities), but the *community of priors* framing adds a social/intersubjective dimension that deserves brief comment.

**First, the catch-all makes robustness much harder to achieve.** Corollary 4 (ratio invariance) shows that relative rankings among named hypotheses are robust to the catch-all. This is a genuine robustness result. But absolute confidence is not robust (Corollary 1: 22% to 59% range), and catch-all dominance is not robust (Corollary 3). The set of "conclusions that survive across the community" is quite thin: it includes relative rankings but excludes confidence levels, catch-all assessments, and many practically relevant judgments.

**Second, the "community of reasonable priors" requires a criterion of reasonableness.** Which catch-all likelihoods are "reasonable"? The full range $[0, 1]$ is coherent (Section 4.2). A scientist who thinks unconceived alternatives likely predict the evidence ($\lambda = 0.8$) is not being unreasonable, given the historical track record (Section 1.4). Restricting the community to narrow the range of $\lambda$ requires substantive judgments about what unconceived theories predict --- the very judgments the catch-all problem says cannot be made.

**Third, to the extent that pluralist Bayesianism works, it delivers the same outputs as the paper's own analysis.** The paper's Corollary 4 (ratio invariance) already identifies what is robust, and the Posterior Indeterminacy Theorem identifies what is not. A pluralist Bayesian who honestly varies the catch-all across its full range will reach the same conclusions as the paper: relative rankings are robust, absolute confidence is not. The pluralist defense, fully developed, converges with the paper's thesis.

### Rating: **OPTIONAL**

This is close enough to imprecise probabilities (Section 4.7) that an additional treatment is not strictly necessary. If space permits, a remark noting that pluralist Bayesianism / prior robustness, when applied to the catch-all, delivers the paper's own Corollary 4 as the extent of its robustness results, would be elegant. But omitting it is defensible.

---

## Defense H: Bayesian Model Averaging (BMA) and Model Uncertainty

### The Defense, at Its Strongest

Bayesian model averaging (Hoeting et al. 1999) explicitly accounts for model uncertainty by averaging predictions across a set of models, weighted by their posterior model probabilities. The framework naturally handles the possibility that no single model is correct: the posterior predictive distribution is a weighted mixture of each model's predictions. This seems to directly address the catch-all: model uncertainty is built into the framework, not swept under the rug.

### Assessment

BMA is essentially model conditioning (Section 4.5) plus averaging: you still condition on the set of models being the complete set, then average over them. The catch-all is outside the model set, and BMA has no way to include it. The posterior model probabilities $P(M_k \mid \text{data})$ are computed assuming one of the specified models is correct, which is Horn C of the trilemma. BMA is a powerful statistical tool, but it operates within a closed model class and does not address the open-world catch-all.

### Rating: **OPTIONAL**

This is a special case of model conditioning (Section 4.5) and does not need separate treatment unless a reviewer specifically raises it.

---

## Defense I: The "Catch-All Is Small in Practice" Defense (Empirical Bayesianism)

### The Defense, at Its Strongest

Empirical Bayesians (Robbins 1956; Efron 2010) set priors (and by extension, catch-all parameters) using the data itself, through methods like cross-validation, marginal likelihood maximization, or plug-in estimates. In many practical settings, the data constrain the catch-all effectively: if all named models fit the data well, the catch-all's posterior stays small regardless of its prior. The argument: in practice, for well-studied problems, the catch-all is dominated by evidence, and the theoretical indeterminacy the paper identifies does not manifest.

### Assessment

**First, this is the calibration defense (Section 4.6) in a statistical-methods guise.** The argument from practical success in well-defined problems is already addressed. Empirical Bayes works because the problems where it is applied are effectively closed-world (the model class is rich enough to include good approximations of the truth). The paper's argument is about *open-world* settings where the truth might be outside the model class entirely.

**Second, using the data to set the catch-all is circular.** If $\lambda$ is estimated from the data, and then the data are used to compute the posterior, the catch-all likelihood is no longer a prior or likelihood in the Bayesian sense --- it is a data-dependent parameter. This conflates the roles of prior information and evidence, undermining the coherence of the Bayesian framework. Strict Bayesians reject empirical Bayes for exactly this reason; the defense cannot simultaneously be Bayesian and empirical.

**Third, "small in practice" is an empirical claim about particular problems, not a resolution of the structural issue.** The paper's argument is about the *structure* of Bayesian epistemology, not about whether practitioners can get good results in specific domains. They can --- the paper concedes this repeatedly (Sections 4.5, 4.6, 7.2).

### Rating: **OPTIONAL**

This is covered by the existing calibration and model-conditioning defenses. A sentence noting that empirical Bayes inherits both the circularity problem and the scope limitation would be sufficient if raised.

---

## Defense J: The Falsificationist Bayesian ("The Catch-All as Anomaly Detection")

### The Defense, at Its Strongest

Some Bayesians (notably Gelman, who describes himself as a "falsificationist Bayesian") argue that the posterior over the catch-all is not meant to quantify belief in unconceived alternatives but to serve as a *model-checking device*. If $P(H_c \mid E)$ is high, this is a signal that the named models are inadequate and that the scientist should look for new theories. The precise value of $P(H_c \mid E)$ does not matter; what matters is whether it is "high enough" to trigger concern. On this view, the catch-all is a diagnostic, not an epistemic output.

The strongest version: "We agree that $P(E \mid H_c)$ is imprecise. But we don't use it for precise inference. We use the catch-all posterior as a qualitative check: if it's uncomfortably high, we go back to the drawing board. This is how good science works."

### Assessment

**First, this defense concedes the paper's thesis.** If the catch-all posterior is not an epistemic output but a diagnostic, then Bayesian epistemology has abandoned the claim that posteriors are degrees of belief. The "logic of science" becomes "a heuristic for model checking" --- useful, but a different and weaker claim.

**Second, the diagnostic use is itself indeterminate.** "High enough to trigger concern" depends on $P(E \mid H_c)$. With $\lambda = 0.1$, the catch-all posterior stays low; with $\lambda = 0.8$, it grows large. The diagnostic triggers at different points depending on the arbitrary catch-all assignment. The alarm sounds early or late depending on a parameter the agent cannot determine. This is not a reliable diagnostic; it is a diagnostic whose sensitivity is set by an unknown parameter.

**Third, if the response to a high catch-all posterior is to "go back to the drawing board," the epistemological work is being done by the drawing board, not by Bayes' theorem.** The creative act of conceiving new theories, and the critical act of testing them, are the engines of scientific progress. Bayesian updating within a model class is bookkeeping. The falsificationist Bayesian has, in effect, become a falsificationist who uses Bayesian bookkeeping --- which is closer to the paper's recommendation (Section 7.4) than to the standard Bayesian epistemological program.

### Rating: **SHOULD ADDRESS**

This defense is philosophically interesting because it represents the most *modest* possible Bayesianism --- essentially conceding the epistemological point while retaining the framework as a tool. It is distinct from model conditioning (4.5) in that it emphasizes the *diagnostic* role of the catch-all rather than simply ignoring it. A brief treatment would strengthen Section 4.9's argument that the successful versions of Bayesianism are precisely the modest ones.

---

## Defense K: Martingale / Supermartingale Arguments ("Bayesian Updating Is Guaranteed to Improve")

### The Defense, at Its Strongest

Under mild conditions, Bayesian posteriors form a martingale: the expected posterior after seeing future evidence equals the current posterior. Moreover, the expected logarithmic score (a proper scoring rule) of a Bayesian agent's predictions can only improve or stay the same. This means Bayesian updating is *self-improving* in a precise, theorem-backed sense: even if the initial assignments are imperfect, the updating process is guaranteed not to make things worse (in expected score) over time.

The defense: "Even if the catch-all likelihood is wrong, Bayesian updating is a self-correcting process. The martingale property ensures that my predictions improve with evidence. The initial error in the catch-all washes out as I accumulate data."

### Assessment

**First, the martingale property holds for the posteriors of a *specific* agent with *fixed* likelihoods.** It does not guarantee convergence across agents with different likelihoods. Two agents with different $P(E \mid H_c)$ values each form their own martingale --- but the martingales can diverge, as Demo 2 shows. The martingale property says each agent is internally coherent; it does not say they will agree or that either is correct.

**Second, the scoring-rule improvement is relative to the agent's own model.** A Bayesian agent's log-score improves relative to her own likelihood assignments, including her catch-all. But if the catch-all likelihood is wrong, the agent's scores improve toward the wrong target. She becomes better and better at the wrong task. The guarantee is about *internal consistency of the updating process*, not about *approximation to external truth*.

**Third, this is a variant of the convergence defense (Section 4.1).** The paper already argues that convergence theorems assume shared likelihoods, and the catch-all problem is precisely about differing likelihoods. The martingale framing is more technically precise but structurally identical.

### Rating: **OPTIONAL**

This is a technical restatement of the convergence defense and is already covered by Section 4.1. Only worth mentioning if a technically oriented reviewer raises it specifically.

---

## Defense L: Minimum Description Length (MDL) and Prequential Analysis

### The Defense, at Its Strongest

MDL (Rissanen 1978; Grünwald 2007) provides a non-Bayesian justification for Bayesian-like model selection procedures. The MDL principle selects the model that provides the shortest description of the data (model complexity + data fit). MDL model selection is asymptotically equivalent to Bayesian model selection in many settings, but its justification does not depend on priors being "correct" --- it depends on the coding scheme, which can be derived from the data.

The defense: "Even if you reject Bayesian epistemology, the same calculations are justified by MDL / information-theoretic principles. The catch-all problem is a problem for the *Bayesian interpretation* of the mathematics, not for the mathematics itself."

### Assessment

This defense is interesting but largely concedes the paper's argument. The paper's thesis is that Bayesian *epistemology* fails, not that the mathematical tools are useless. MDL provides an alternative justification for similar mathematical operations, but it does so by abandoning the epistemological interpretation (posteriors as degrees of belief) in favor of an information-theoretic one (shortest description). This is precisely the kind of move the paper recommends: use the mathematical tools, but do not treat the outputs as rational degrees of belief about which theory is true.

MDL also faces its own version of the catch-all problem: the choice of coding scheme determines model selection, and the "catch-all" of all possible coding schemes is not addressed. But this is MDL's problem, not Bayesianism's, and is outside the paper's scope.

### Rating: **OPTIONAL**

This is tangential. It supports rather than undermines the paper's conclusion. Only worth mentioning if a reviewer raises it.

---

## Summary and Prioritization

| Defense | Rating | Currently Addressed? | Action Needed |
|---------|--------|---------------------|---------------|
| A. Iterative Model Expansion | MUST ADDRESS | Partially (5.2) | Explicit subsection or substantial paragraph |
| B. Bayesian Brain / Free Energy | SHOULD ADDRESS | No | Brief paragraph |
| C. Bayesian Nonparametrics | MUST ADDRESS | No | Subsection or substantial paragraph |
| D. Reference Priors / Jeffreys | SHOULD ADDRESS | Partially (4.3) | Brief note or footnote |
| E. PAC-Bayes | SHOULD ADDRESS | No | Brief paragraph |
| F. Pragmatic / Decision-Theoretic | SHOULD ADDRESS | Partially (4.7, 7.2) | Explicit concession paragraph |
| G. Pluralist Bayesianism | OPTIONAL | Mostly (4.7) | Remark if space permits |
| H. Bayesian Model Averaging | OPTIONAL | Yes (4.5) | None needed |
| I. Empirical Bayes | OPTIONAL | Yes (4.5, 4.6) | None needed |
| J. Falsificationist Bayesian | SHOULD ADDRESS | No | Brief paragraph in 4.9 |
| K. Martingale Arguments | OPTIONAL | Yes (4.1) | None needed |
| L. MDL / Prequential | OPTIONAL | No | None needed |

### Top Priority Additions

1. **Bayesian Nonparametrics (C):** The single biggest gap. A technically sophisticated Bayesian will immediately point to Dirichlet process priors as dissolving the need for a catch-all. The rebuttal --- that the base measure IS the catch-all, and the concentration parameter IS the catch-all prior --- is strong but needs to be stated explicitly. This is the defense most likely to fool a casual reader into thinking the problem is solved.

2. **Iterative Model Expansion (A):** The second biggest gap. This is how practicing Bayesians actually work, and the paper needs to engage with the dynamic/iterative framing directly. The static analysis in Section 5.2 is correct but does not explicitly address the "I never need a global catch-all because I'm always expanding" claim.

3. **Falsificationist Bayesian (J):** Important because it represents the most intellectually honest retreat position. Addressing it strengthens the paper's concluding argument that the defensible versions of Bayesianism converge with the paper's recommendations.

4. **PAC-Bayes (E):** Important for the ML audience. The rebuttal (prediction vs. belief; model class vs. open world) is clean and should be stated.

5. **Decision-Theoretic (F):** Important because it is the pragmatist's last stand. The key point --- that it concedes the epistemological thesis --- needs to be made explicit.

### Defenses That Are Genuinely Already Covered

- Bayesian Model Averaging: a special case of model conditioning (4.5).
- Empirical Bayes: a combination of calibration (4.6) and model conditioning (4.5).
- Martingale arguments: a restatement of the convergence defense (4.1).
- MDL: tangential and supportive of the paper's conclusion.
- Pluralist Bayesianism: largely subsumed by imprecise probabilities (4.7), with Corollary 4 already serving as the robustness result.

### Note on Reference Priors (D)

The MaxEnt section (4.3) is close but not perfectly aligned, because MaxEnt and reference priors are distinct objectivist programs. The MaxEnt critique focuses on language dependence and the undefined outcome space. The reference-prior critique adds that the Fisher information machinery *requires a parametric model*, and the catch-all is not one. A sentence or footnote in 4.3 noting this would be sufficient.
