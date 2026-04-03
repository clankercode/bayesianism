## 5. Bayesian Defenses and Why They Fail

The foundational gap (Section 2) and the formal divergence results (Section 3) present a structural challenge: Bayesian epistemology presupposes that evidence arrives pre-individuated, provides no internal procedure for individuation, and produces arbitrarily distorted posteriors when individuation is wrong. The eight examples in Section 4 show this is not an abstract worry but a recurring feature of actual scientific reasoning. This section considers seven defenses a Bayesian might offer. We present each at its strongest before showing why it fails against the specific problem of evidence individuation.

### 5.1 "Just Use the Correct Joint Likelihood"

#### The Defense, Steelmanned

The most natural Bayesian response is that the problem dissolves once you model dependencies correctly. If observations $E_1, \ldots, E_n$ are correlated, a competent Bayesian should not treat them as independent. Instead, she should write down the joint likelihood $P(E_1, \ldots, E_n \mid H)$, which captures whatever correlations exist. The joint likelihood is the correct object; treating observations as independent is a modelling error, not a foundational problem. The Bayesian framework *permits* joint likelihoods --- indeed, it requires them in general. Fitelson (2001) formalises the relevant notion of confirmational independence and shows that screening-off conditions determine when sequential updating is valid. The framework has the resources; the user just needs to deploy them. Stegenga and Menon (2017) further complicate the picture: they distinguish ontic independence (physically separate evidence sources) from probabilistic independence (the screening-off condition), and show that the former does not guarantee the latter. Even evidence from separate instruments or experiments may fail to be probabilistically independent if they share a common cause.

#### Why It Fails

The defense presupposes knowledge of the dependency structure --- the very thing that correct individuation requires. How does the agent acquire this knowledge? Three routes present themselves, each failing.

**(a) She already knows the dependency structure.** If the agent already knows which observations are correlated, how strongly, and through what mechanism, then she can indeed write down the correct joint likelihood. But this knowledge is precisely the explanatory understanding that Bayesian updating on evidence is supposed to help her acquire. A physician who already knows that fever, rash, and joint pain share a common inflammatory pathway does not need Bayesian updating to learn this --- she already has the medical theory. The defense works only for agents who do not need it.

**(b) She learns it from data.** The agent might try to learn the dependency structure empirically --- estimating correlations from observed data. But estimating correlations requires a model of what is being correlated, which itself requires individuation decisions. To estimate the correlation between "fever" and "rash," she must first decide that these are the relevant evidence variables, that they are the right level of granularity, and that she has correctly identified the sample space. Each of these decisions is an individuation choice. The learning procedure presupposes what it is supposed to establish.

**(c) She uses a hierarchical model.** This routes to the defense considered in Section 5.3 below, which faces its own difficulties.

The defense also underestimates the problem's scope. In many of the cases considered in Section 4 --- the news cascade, the dark matter evidence, the electromagnetism unification --- the correlation structure is not merely unknown but *unknowable* without the very theoretical advance that the evidence was supposed to support. Pre-Maxwell, no physicist could have written down the correct joint likelihood for electrical and magnetic observations, because the correlation between them was the content of the unconceived theory.

### 5.2 "This Is Just Model Misspecification"

#### The Defense, Steelmanned

Every inferential framework can be misapplied. A frequentist who uses the wrong test statistic, a likelihoodist who computes the wrong likelihood ratio, a machine learning practitioner who trains on biased data --- all suffer from model misspecification. The evidence individuation problem, on this view, is simply the Bayesian instance of a universal difficulty. It shows that Bayesian reasoning requires correct inputs to produce correct outputs --- a tautology that applies to any framework. Bovens and Hartmann (2003) explicitly treat the dependency structure as a modelling input; the framework accommodates different structures, and the modeller's job is to choose wisely. Blaming Bayesianism for incorrect modelling choices is like blaming arithmetic for a bookkeeper's errors.

#### Why It Fails

The defense is correct that all frameworks can be misapplied. But Bayesianism does not present itself as merely one inferential tool among many. It claims --- in the strongest versions advanced by Jaynes (2003), Howson and Urbach (2006), and the broader Bayesian epistemology program --- to be the *general-purpose epistemological framework* for rational belief revision. If Bayesian epistemology requires correct specification of the dependency structure but cannot provide it, then it is not the self-sufficient framework it claims to be. The inputs it needs (what counts as evidence, how evidence items relate to each other) lie outside the framework's scope.

This matters because the individuation problem interacts with the catch-all collapse established in Kaye (2026). The catch-all paper showed that the hypothesis-space input to Bayes' theorem --- specifically, the catch-all likelihood $P(E \mid H_c)$ --- is a free parameter the framework cannot assign. The present paper shows that the evidence input is similarly underdetermined. A framework that cannot specify *either* of its two central inputs --- the hypothesis space or the evidence --- is not merely subject to the universal hazard of misspecification. The gap between providing the update rule and providing correct inputs to the update rule is quantifiably enormous (posterior divergences exceeding 95 percentage points), systematically biased (confidence inflation, not noise), and formally invisible to the normative criteria the theory provides (all five standard checks pass).

The model-misspecification defense also fails to account for the *undetectability* of individuation errors. A Bayesian agent who double-counts correlated evidence produces posteriors that satisfy every internal consistency criterion: they are coherent, they sum to one, they obey conditionalization, and they are immune to Dutch books. No standard Bayesian self-consistency diagnostic reveals the error. This is unlike many forms of model misspecification in statistics, where residual analysis, posterior predictive checks, or cross-validation can flag problems. Posterior predictive checks against external data could in principle detect the error --- but this requires access to the true dependency structure, which is precisely what the individuation problem denies.

#### A note on convergence theorems

We note that the classical convergence theorems (Savage 1954, Ch. 3; Edwards, Lindman, and Savage 1963) --- often cited as showing that priors wash out with enough evidence --- assume a *shared likelihood function* across agents. Alice and Bob do not share a likelihood function: they disagree about the dependency structure of the evidence, which affects the likelihood itself. Alice computes $P(E_1, \ldots, E_n \mid H)$ as a joint likelihood accounting for correlations; Bob computes $\prod_i P(E_i \mid H)$ as a product of marginals. These are different mathematical objects, not different priors over the same model. The convergence theorems therefore do not apply to the individuation problem: agents who disagree about individuation will not converge, because their disagreement is about the evidence model, not the prior. No amount of shared data resolves a disagreement at the level of the likelihood function.

### 5.3 "Use Hierarchical Bayesian Models"

#### The Defense, Steelmanned

Hierarchical Bayesian modelling provides a principled way to handle uncertainty about model structure, including dependency structures. Rather than committing to a single individuation, the agent places a prior distribution over possible dependency structures and lets the data adjudicate. If she is uncertain whether observations are independent or correlated, she can include both models in a higher-level analysis, assign priors to each, and update. The posterior over structures reflects the evidence about which structure is correct. This is not an ad hoc patch but a core Bayesian technique with well-understood theory and extensive practical application.

#### Why It Fails

The hierarchical defense pushes the individuation problem up one level without solving it.

**First, enumerating possible structures reintroduces the catch-all problem.** To place a prior over dependency structures, the agent must enumerate the candidate structures. But the space of possible dependency structures grows combinatorially with the number of observations, and --- crucially --- includes structures the agent has not conceived. The correct dependency structure might involve latent variables, feedback loops, or theoretical connections that are not in the agent's model space. The catch-all problem, which Kaye (2026) established for hypothesis spaces, reappears at the meta-level: the agent needs a catch-all over dependency structures she has not thought of, and this catch-all carries an unassignable likelihood.

**Second, the prior over structures is itself an individuation decision.** Choosing which structures to include in the hierarchy, how to parameterise them, and what prior to assign each --- these are all decisions that require the background knowledge the framework is supposed to help acquire. The prior over structures is not "letting the data decide"; it is pre-specifying which decisions the data is allowed to make.

**Third, hierarchical models do not help with the hardest cases.** In the electromagnetism case, the correct structure is one in which electrical and magnetic phenomena share a common underlying field. No enumeration of plausible dependency structures in the pre-Maxwell era would have included this possibility, because the unification was the theoretical advance itself. Hierarchical modelling can adjudicate between structures the agent has conceived; it cannot discover structures she has not.

### 5.4 "The Problem Is Merely Practical"

#### The Defense, Steelmanned

A sufficiently knowledgeable agent --- one who understands the causal structure of the world, the mechanisms generating her observations, and the correlations among them --- would individuate evidence correctly. The individuation problem is not a problem of principle but of practice: it reflects human ignorance, not a structural limitation of the Bayesian framework. In principle, Bayes' theorem with the correct joint likelihood over the correct evidence partition yields the correct posterior. That humans sometimes lack the knowledge to specify these correctly is an empirical limitation, not a philosophical one. The framework itself is sound; the difficulty lies in its application.

#### Why It Fails

The defense is self-undermining. An agent who already knows the causal structure of the world --- who already understands which observations are correlated, through what mechanisms, and to what degree --- does not need Bayesian updating to learn the dependency structure. She already has the theoretical knowledge that the evidence was supposed to help her acquire. The "perfectly knowledgeable agent" defense presupposes the outcome of inquiry to justify the tool of inquiry.

This is a specific instance of a general pattern. Bayesian epistemology is supposed to be a framework for learning from evidence --- for moving from ignorance toward knowledge. If the framework works only when the agent already possesses the knowledge it is supposed to produce, it is circular. The defense proves too much: a perfectly knowledgeable agent would also have no catch-all problem (she knows all the relevant hypotheses), no problem of the priors (she knows the correct prior distribution), and no problem of old evidence (she can correctly assess the evidential relevance of every datum). An epistemological framework that works only in conditions of complete knowledge is not an epistemological framework at all.

The strongest version of this defense appeals to the Bayesian workflow described by Gelman and Shalizi (2013): posterior predictive checks, cross-validation, and model comparison. This point has been made forcefully by Gelman and Shalizi, who argue that successful Bayesian practice depends on model checking and revision that go beyond conditionalization. The Bayesian agent does not need to solve the individuation problem a priori --- she solves it empirically by checking her model's predictions against the data. If this defense succeeds, it concedes the paper's central point: that Bayesian conditionalization alone is insufficient. The agent requires additional tools --- tools that go beyond updating and that involve checking the model against external reality. This is not Bayesianism solving the individuation problem; it is the agent stepping outside the Bayesian framework to do model criticism, then returning to the framework with a corrected model. The individuation problem is solved not by conditionalization but by the theoretical insight that informs the model correction.

Similarly, Bayes factors for comparing an independence model against a correlated model require both models to be in the agent's model space --- requiring her to have conceived of the correlated model and specified its structure. This reconnects to the catch-all problem: the model space must include the correct dependency structure, and the agent who has not conceived of the relevant common cause cannot include it.

The practical/in-principle distinction also obscures the real structure of the difficulty. The problem is not that individuation is *hard* (though it is); it is that correct individuation requires *the theoretical knowledge that updating was supposed to produce*. This is a chicken-and-egg problem, not a practical limitation. You need the theory to correctly individuate the evidence, but you need the evidence (correctly individuated) to arrive at the theory.

### 5.5 "Use Causal Bayesian Networks"

#### The Defense, Steelmanned

Pearl's (2009) causal Bayesian networks provide a rigorous framework for representing and reasoning about dependencies. A directed acyclic graph (DAG) encodes which variables causally influence which others; the d-separation criterion (Pearl's graphical criterion for reading conditional independence from a directed acyclic graph) reads off conditional independencies from the graph structure. If the agent has the correct DAG, she can determine exactly which observations are independent, which are correlated, and what the correct factorisation of the joint likelihood is. Causal Bayesian networks solve the individuation problem by making the dependency structure an explicit, formal part of the model. Wheeler and Scheines (2013) show that causal structure determines the connection between coherence and confirmation, further demonstrating that getting the causal structure right is both necessary and sufficient for correct evidential reasoning.

#### Why It Fails

The defense relocates the problem rather than solving it. Pearl (2009, p. 40) is himself explicit about this: behind every causal claim there must lie some causal assumption that is not discernible from the joint distribution and hence not testable in observational studies; commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph.

The DAG must come from outside the Bayesian framework. It must be supplied by domain expertise, theoretical knowledge, or experimental intervention --- none of which are outputs of Bayesian conditionalization. The question "what is the correct DAG for these observations?" is precisely the individuation question in causal clothing.

Structure-learning algorithms --- procedures that attempt to infer the DAG from data --- do not escape the circularity. These algorithms require data, and the data must be organised into variables with defined sample spaces and measurement protocols. The choice of variables is itself an individuation decision: whether to represent a patient's condition as "fever" and "rash" (two variables) or "febrile rash syndrome" (one variable) determines the space of DAGs the algorithm can discover. The algorithm operates downstream of the individuation choice, not upstream of it.

Moreover, Pearl's framework assumes that the relevant causal variables have been identified. In the cases that most concern us --- where evidence from apparently separate domains turns out to be connected by an unconceived theory --- the correct causal variables are unknown precisely because the unifying theory has not yet been conceived. Pre-Maxwell, no causal DAG included "electromagnetic field" as a variable connecting electrical and magnetic observations. The causal structure that would have solved the individuation problem was the theoretical advance itself.

Wheeler and Scheines (2013) reinforce rather than undermine this point. Their result that causal structure determines the coherence-confirmation link shows that *getting the structure right is essential*. But the structure is not a Bayesian output --- it is a Bayesian input. The framework's correctness is conditional on an input it cannot generate.

### 5.6 "Exchangeability and de Finetti"

#### The Defense, Steelmanned

De Finetti's representation theorem provides an elegant treatment of sequences of observations. If an agent judges a sequence of observations to be *exchangeable* --- if her probability assignments are invariant under permutation of the observations --- then the observations can be represented as conditionally independent given a latent parameter. This transforms the individuation problem into a parameter estimation problem: the agent treats the observations as conditionally independent draws from a distribution indexed by the latent parameter, and updates her beliefs about the parameter as observations accumulate. Exchangeability is a natural judgment in many scientific contexts --- repeated measurements, experimental replications, survey responses --- and de Finetti's theorem shows that it suffices to ground a Bayesian treatment without requiring prior knowledge of the true data-generating process.

#### Why It Fails

The exchangeability defense encounters two problems, each independently sufficient.

**First, exchangeability is itself a substantive judgment requiring background knowledge.** To judge that observations are exchangeable, the agent must assess whether the order of observation matters --- whether the data-generating process treats each observation symmetrically. This requires understanding *what* the data-generating process is, which is often the very thing the agent is trying to learn. A physician who judges that three patients' symptoms are exchangeable (interchangeable in her probability model) must already know enough about the disease mechanism to determine that patient identity is irrelevant and that no systematic differences (age, genetics, prior treatment) break the symmetry. If she lacks this knowledge --- as she typically does at the frontier of medical understanding --- she cannot justify the exchangeability judgment.

The exchangeability assumption is not a "default" or "innocuous" starting point. Diaconis and Freedman (1980, "Finite Exchangeable Sequences," *Annals of Probability* 8(4): 745--764) showed that exchangeability judgments can be highly sensitive to background assumptions, and that the de Finetti representation is not robust to violations. Judging observations exchangeable when they are not --- because a latent variable creates correlations the agent does not recognise --- produces the same inflated posteriors as naive independent updating.

**Second, exchangeability does not apply to heterogeneous evidence.** The most interesting cases of evidence individuation involve *different kinds* of evidence bearing on the same hypothesis. Galaxy rotation curves, gravitational lensing measurements, and cosmic microwave background anisotropies all bear on the dark matter hypothesis, but they are not exchangeable --- they are fundamentally different types of observations with different likelihoods, different error structures, and different theoretical connections to the hypothesis. De Finetti's theorem provides no guidance on how to combine heterogeneous evidence, which is precisely where the individuation problem bites hardest.

The same applies to the electromagnetism case: electrical observations (Coulomb's law measurements, capacitor experiments) and magnetic observations (compass deflections, current-carrying wire experiments) are not exchangeable. They involve different physical setups, different measurands, and different theoretical frameworks. The pre-Maxwell scientist who needs to determine whether these are independent bodies of evidence or manifestations of a single phenomenon gets no help from exchangeability, because the question is not about repeated draws from a common distribution but about whether two apparently distinct phenomena share a hidden common cause.

### 5.7 "Solomonoff Induction Solves This"

#### The Defense, Steelmanned

Solomonoff's (1964) universal prior assigns nonzero probability to every computable hypothesis, including hypotheses that encode arbitrary dependency structures among observations. A Solomonoff agent does not need to pre-specify whether observations are independent, because the universal prior already contains programs that generate correlated observations from latent common causes, programs that generate independent observations, and every other computable dependency structure. As the agent accumulates data, the posterior concentrates on programs whose output matches the observed sequence --- including programs that correctly model the correlations. The individuation problem is thus solved in principle: a sufficiently powerful Bayesian agent with the universal prior would eventually learn the correct dependency structure from data alone.

#### Why It Fails

The defense fails on three grounds, each independently sufficient.

**First, Solomonoff induction is uncomputable.** The universal prior is defined over all computable functions, and computing the posterior requires summing over this infinite space --- a task that is itself not computable. No finite agent can implement Solomonoff induction. This is not a practical limitation that might be overcome with more computing power; it is a theorem (the uncomputability of the Kolmogorov complexity function). Any real agent must use an approximation, and the choice of approximation reintroduces the individuation problem: the approximation must decide which dependency structures to include in its truncated hypothesis space, which is an individuation decision.

**Second, the representation problem precedes the computation.** Even granting an oracle for the universal prior, the agent must represent her observations as a sequence of symbols in some alphabet. The question of what counts as "one observation" --- whether the data stream is parsed as (fever, rash, joint-pain) or as (inflammatory-syndrome) --- is prior to the Solomonoff computation. The universal prior is defined over binary strings, and the encoding of observations into binary strings embeds individuation choices. Two encodings that carve the observation stream differently will, in general, yield different posterior weightings over programs. The representation is an input to the computation, not an output of it.

**Third, approximations inherit the individuation problem.** Practical approximations to Solomonoff induction --- such as AIXI (Hutter 2005) and its computable variants, or minimum description length (MDL) methods --- must choose a reference class of programs, a time bound on computation, or a model class over which to optimise. Each of these choices embeds assumptions about what kinds of dependency structures are worth considering, how observations should be parsed, and what level of granularity is appropriate. These are individuation decisions made by the designer of the approximation, not discovered by the approximation itself. The problem is not solved; it is displaced from the agent to the agent's designer.

### 5.8 Summary

Each of the seven defenses succeeds in a restricted domain. The joint likelihood defense works when the agent already knows the dependency structure. Hierarchical models work when the agent can enumerate the relevant structures. Causal Bayesian networks work when the correct DAG is available. Exchangeability works for homogeneous repeated observations whose symmetry the agent can verify. Solomonoff induction solves the problem in the limit --- but the limit is uncomputable, and every computable approximation reintroduces the individuation choices at the level of representation and model class.

But these restricted domains are precisely the cases where the individuation problem does not arise, or where the solution appeals to resources outside the Bayesian framework itself. In the cases that matter --- where the agent is learning about the dependency structure, where the correct individuation requires theoretical knowledge she does not yet possess, where heterogeneous evidence must be combined across domains --- the defenses presuppose what they need to establish. The structural gap between what the Bayesian framework requires (pre-individuated evidence with known dependency structure) and what the epistemic situation provides (raw observations whose relationships are unknown) is not closed by any of these proposals.

### References

- Bovens, Luc, and Stephan Hartmann (2003). *Bayesian Epistemology*. Oxford University Press.
- Edwards, Ward, Harold Lindman, and Leonard J. Savage (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review* 70(3): 193--242. DOI: [10.1037/h0044139](https://doi.org/10.1037/h0044139)
- Diaconis, Persi, and David Freedman (1980). "Finite Exchangeable Sequences." *Annals of Probability* 8(4): 745--764. DOI: [10.1214/aop/1176994663](https://doi.org/10.1214/aop/1176994663)
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." *Philosophy of Science* 68 (Proceedings): S123--S140. DOI: [10.1086/392903](https://doi.org/10.1086/392903)
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." *British Journal of Mathematical and Statistical Psychology* 66(1): 8--38. DOI: [10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x). PMC: [PMC4476974](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4476974/)
- Howson, Colin, and Peter Urbach (2006). *Scientific Reasoning: The Bayesian Approach* (3rd ed.). Open Court.
- Hutter, Marcus (2005). *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*. Springer.
- Jaynes, Edwin T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Kaye, Max (2026). "The Catch-All Collapse." Manuscript.
- Pearl, Judea (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Savage, Leonard J. (1954). *The Foundations of Statistics*. New York: John Wiley & Sons.
- Solomonoff, Ray J. (1964). "A Formal Theory of Inductive Inference." *Information and Control* 7(1): 1--22. DOI: [10.1016/S0019-9958(64)90131-7](https://doi.org/10.1016/S0019-9958(64)90131-7)
- Stegenga, Jacob, and Tarun Menon (2017). "Robustness and Independent Evidence." *Philosophy of Science* 84(3): 414--435. DOI: [10.1086/692145](https://doi.org/10.1086/692145)
- Walley, Peter (1991). *Statistical Reasoning with Imprecise Probabilities*. Chapman & Hall.
- Wheeler, Gregory, and Richard Scheines (2013). "Coherence and Confirmation through Causation." *Mind* 122(485): 135--170.
