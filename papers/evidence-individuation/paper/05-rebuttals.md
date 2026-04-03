## 5. Bayesian Defenses and Why They Fail

The foundational gap (Section 2) and the formal divergence results (Section 3) present a structural challenge for self-sufficient Bayesian epistemology: it presupposes that evidence arrives pre-individuated, provides no internal procedure for individuation, and produces arbitrarily distorted posteriors when individuation is wrong. The examples in Section 4 show this is not an abstract worry but a recurring feature of actual scientific reasoning. This section considers the most important defenses a Bayesian might offer. We present each at its strongest before showing why it fails against the specific problem of evidence individuation.

### 5.1 "Just Use the Correct Joint Likelihood"

#### The Defense, Steelmanned

The most natural Bayesian response is that the problem dissolves once you model dependencies correctly. If observations $E_1, \ldots, E_n$ are correlated, a competent Bayesian should not treat them as independent. Instead, she should write down the joint likelihood $P(E_1, \ldots, E_n \mid H)$, which captures whatever correlations exist. The joint likelihood is the correct object; treating observations as independent is a modelling error, not a foundational problem. The Bayesian framework *permits* joint likelihoods --- indeed, it requires them in general. Fitelson (2001) formalises the relevant notion of confirmational independence and shows that screening-off conditions determine when sequential updating is valid. The framework has the resources; the user just needs to deploy them. Stegenga and Menon (2017) further complicate the picture: they distinguish ontic independence (physically separate evidence sources) from probabilistic independence (the screening-off condition), and show that the former does not guarantee the latter. Even evidence from separate instruments or experiments may fail to be probabilistically independent if they share a common cause.

#### Why It Fails

The defense presupposes knowledge of the dependency structure --- the very thing that correct individuation requires. How does the agent acquire this knowledge? Three routes present themselves, each failing.

**(a) She already knows the dependency structure.** If the agent already knows which observations are correlated, how strongly, and through what mechanism, then she can indeed write down the correct joint likelihood. But this knowledge is precisely the explanatory understanding that Bayesian updating on evidence is supposed to help her acquire. A physician who already knows that fever, rash, and joint pain share a common inflammatory pathway may still need Bayesian updating within that model; what she does not need Bayesian updating to do is determine the relevant dependency structure in the first place.

**(b) She learns it from data.** The agent might try to learn the dependency structure empirically --- estimating correlations from observed data. But estimating correlations requires a model of what is being correlated, which itself requires individuation decisions. To estimate the correlation between "fever" and "rash," she must first decide that these are the relevant evidence variables, that they are the right level of granularity, and that she has correctly identified the sample space. Each of these decisions is an individuation choice. The learning procedure presupposes what it is supposed to establish.

**(c) She uses a hierarchical model.** Rather than committing to a single individuation, the agent places a prior over possible dependency structures and lets the data adjudicate. This is a core Bayesian technique with well-understood theory. But it pushes the individuation problem up one level without solving it. The prior over dependency structures must itself be specified: the agent must enumerate candidate structures, parameterise them, and assign priors --- decisions requiring the background knowledge the framework is supposed to help acquire. The space of possible structures grows combinatorially and includes structures the agent has not conceived, reintroducing the catch-all problem at the meta-level (Kaye 2026). In the electromagnetism case, no enumeration of plausible dependency structures before Maxwell would have included the unification, because the unification was the theoretical advance itself.

The defense also underestimates the problem's scope. In many of the cases considered in Section 4 --- the news cascade, the dark matter evidence, the electromagnetism unification --- the correlation structure is not merely unknown but *unknowable* without the very theoretical advance that the evidence was supposed to support. Pre-Maxwell, no physicist could have written down the correct joint likelihood for electrical and magnetic observations, because the correlation between them was the content of the unconceived theory.

### 5.2 "This Is Just Model Misspecification"

#### The Defense, Steelmanned

Every inferential framework can be misapplied. A frequentist who uses the wrong test statistic, a likelihoodist who computes the wrong likelihood ratio, a machine learning practitioner who trains on biased data --- all suffer from model misspecification. The evidence individuation problem, on this view, is simply the Bayesian instance of a universal difficulty. It shows that Bayesian reasoning requires correct inputs to produce correct outputs --- a tautology that applies to any framework. Bovens and Hartmann (2003) explicitly treat the dependency structure as a modelling input; the framework accommodates different structures, and the modeller's job is to choose wisely. Blaming Bayesianism for incorrect modelling choices is like blaming arithmetic for a bookkeeper's errors.

#### Why It Fails

The defense is correct that all frameworks can be misapplied. But Bayesianism does not always present itself as merely one inferential tool among many. In its more ambitious forms, it presents conditionalization and coherence as the *general-purpose epistemological framework* for rational belief revision. If that self-sufficient version of Bayesian epistemology requires correct specification of the dependency structure but cannot provide it, then it is not self-sufficient. The inputs it needs (what counts as evidence, how evidence items relate to each other) lie outside the thin normative core.

Jaynes himself concedes the point. He acknowledges that "we have no formal theory at all on the process of 'optimal hypothesis formulation'" (2003, p. 518) and that the probability calculus "does not have the creative imagination to invent new hypotheses for us" (p. 515). Model specification --- which includes evidence individuation --- is prior to the Bayesian apparatus, not part of it.

This matters because the individuation problem interacts with the catch-all collapse established in Kaye (2026). The catch-all paper showed that the hypothesis-space input to Bayes' theorem --- specifically, the catch-all likelihood $P(E \mid H_c)$ --- is a free parameter the framework cannot assign. The present paper shows that the evidence input is similarly underdetermined. A framework that cannot specify *either* of its two central inputs --- the hypothesis space or the evidence --- is not merely subject to the universal hazard of misspecification. The gap between providing the update rule and providing correct inputs to the update rule is quantifiably enormous (posterior divergences exceeding 95 percentage points), directionally asymmetric in the proved regime of Section 3.3, and not exposed by the standard internal criteria discussed in Section 3.4.

The model-misspecification defense also fails to account for the weakness of the thin theory's *internal* diagnostics. A Bayesian agent who double-counts correlated evidence produces posteriors that satisfy every internal consistency criterion canvassed in Section 3.4: they are coherent, they sum to one, they obey conditionalization, and they are immune to Dutch books. Posterior predictive checks, residual analysis, or cross-validation can often flag problems, and we do not deny that. But they do so only by adding richer diagnostic machinery beyond the probability axioms and the bare conditionalization norm. They can reveal mismatch without already knowing the true structure; what they do not do is make self-sufficient conditionalization complete.

The robust Bayesian literature makes the same point in a different register. Robustness analysis studies how posterior conclusions vary across *chosen families* of priors and likelihoods (Berger 1994). That is an important response, but it concedes rather than eliminates the problem here: once multiple evidence structures are admitted, the output is a family of posteriors whose spread depends on a user-specified family. Robust Bayes quantifies the underdetermination; it does not tell the agent which family of individuation structures is the right one.

#### A note on convergence theorems

We note that the classical convergence theorems (Savage 1954, Ch. 3; Edwards, Lindman, and Savage 1963) --- often cited as showing that priors wash out with enough evidence --- assume a *shared likelihood function* across agents. Alice and Bob do not share a likelihood function: they disagree about the dependency structure of the evidence, which affects the likelihood itself. The convergence theorems therefore do not apply to the individuation problem: agents who disagree about individuation will not converge, because their disagreement is about the evidence model, not the prior.

#### The "merely practical" variant

A related defense holds that the problem is merely practical: a sufficiently knowledgeable agent would individuate correctly. But this is self-undermining. An agent who already knows the causal structure of the world may still use Bayesian updating within that structure; what she does not need Bayesian updating to do is *identify* the dependency structure. The "perfectly knowledgeable agent" defense presupposes the outcome of inquiry to justify the tool of inquiry. The strongest version appeals to the Bayesian workflow described by Gelman and Shalizi (2013): posterior predictive checks, cross-validation, and model comparison. If that defense succeeds, it concedes our central point: bare conditionalization alone is insufficient, and successful inquiry requires additional resources for model criticism.

### 5.3 "Model Checking Is Just Higher-Order Conditionalization"

#### The Defense, Steelmanned

A sophisticated Bayesian can accept everything in the previous section and still resist the paper's conclusion. She grants that object-level conditionalization on a fixed evidence model is not enough. But this, she says, is not a problem for Bayesianism because model checking and model revision are themselves Bayesian. Let $M_1, \ldots, M_k$ be candidate evidence models --- say, an i.i.d. model and a latent-common-cause model. The agent places priors over these models, chooses discrepancy statistics or predictive targets, and updates on the data. On this view, posterior predictive checking and structure learning are simply higher-order conditionalization over evidence models. Nothing "outside Bayesianism" is needed; the framework is recursive rather than incomplete.

#### Why It Fails

This reply succeeds only in a restricted sense that already grants the paper's main point.

**First, it works only relative to a pre-specified meta-model space.** If the relevant candidates are already in hand --- for example, an i.i.d. model and a latent-common-cause model --- then Bayesian updating can indeed choose between them. We grant this. But the crucial question is where that meta-space comes from. The recursive move does not generate it; it presupposes it.

**Second, the same representation problem recurs one level up.** To compare evidence models, the agent must already have decided how to represent the observations: as fever/rash/joint-pain, as inflammatory syndrome, as wire reports plus echoes, and so on. Those are individuation choices. The higher-order Bayesian machinery operates *after* the data have been carved into variables and discrepancy statistics.

**Third, posterior predictive checking can reveal mismatch without fully specifying the true dependency structure, but only relative to chosen diagnostics.** A correlation-sensitive discrepancy statistic may reveal that an i.i.d. model is failing. That is genuine progress. But it does not by itself supply the correct replacement structure, and it will miss failures that the chosen discrepancies do not track. The same gap therefore reappears at the meta-level: Bayesian updating can compare the models you have represented, not invent the decisive unconceived one.

The recursive Bayesian reply thus relocates the gap rather than closing it. It shows that Bayesian methods can be extremely useful once a sufficiently rich model class and representation are available. It does not show that self-sufficient conditionalization can generate those resources from within its own thin normative core.

### 5.4 "Use Causal Bayesian Networks"

#### The Defense, Steelmanned

Pearl's (2009) causal Bayesian networks provide a rigorous framework for representing and reasoning about dependencies. A directed acyclic graph (DAG) encodes which variables causally influence which others; the d-separation criterion (Pearl's graphical criterion for reading conditional independence from a directed acyclic graph) reads off conditional independencies from the graph structure. If the agent has the correct DAG, she can determine exactly which observations are independent, which are correlated, and what the correct factorisation of the joint likelihood is. Causal Bayesian networks solve the individuation problem by making the dependency structure an explicit, formal part of the model. Wheeler and Scheines (2013) show that causal structure determines the connection between coherence and confirmation, further demonstrating that getting the causal structure right is both necessary and sufficient for correct evidential reasoning.

#### Why It Fails

The defense relocates the problem rather than solving it. Pearl (2009, p. 40) is himself explicit about this: behind every causal claim there must lie some causal assumption that is not discernible from the joint distribution and hence not testable in observational studies; commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph.

The DAG must come from outside the Bayesian framework. It must be supplied by domain expertise, theoretical knowledge, or experimental intervention --- none of which are outputs of Bayesian conditionalization. The question "what is the correct DAG for these observations?" is precisely the individuation question in causal clothing.

Structure-learning algorithms --- procedures that attempt to infer the DAG from data --- do not escape the circularity. These algorithms require data, and the data must be organised into variables with defined sample spaces and measurement protocols. The choice of variables is itself an individuation decision: whether to represent a patient's condition as "fever" and "rash" (two variables) or "febrile rash syndrome" (one variable) determines the space of DAGs the algorithm can discover. The algorithm operates downstream of the individuation choice, not upstream of it.

Moreover, Pearl's framework assumes that the relevant causal variables have been identified. In the cases that most concern us --- where evidence from apparently separate domains turns out to be connected by an unconceived theory --- the correct causal variables are unknown precisely because the unifying theory has not yet been conceived. Pre-Maxwell, no causal DAG included "electromagnetic field" as a variable connecting electrical and magnetic observations. The causal structure that would have solved the individuation problem was the theoretical advance itself.

Wheeler and Scheines (2013) reinforce rather than undermine this point. Their result that causal structure determines the coherence-confirmation link shows that *getting the structure right is essential*. But the structure is not a Bayesian output --- it is a Bayesian input. The framework's correctness is conditional on an input it cannot generate.

### 5.5 "Solomonoff Induction Solves This"

#### The Defense, Steelmanned

Solomonoff's (1964) universal prior assigns nonzero probability to every computable hypothesis, including hypotheses that encode arbitrary dependency structures among observations. A Solomonoff agent does not need to pre-specify whether observations are independent, because the universal prior already contains programs that generate correlated observations from latent common causes, programs that generate independent observations, and every other computable dependency structure. As the agent accumulates data, the posterior concentrates on programs whose output matches the observed sequence --- including programs that correctly model the correlations. The individuation problem is thus solved in principle: a sufficiently powerful Bayesian agent with the universal prior would eventually learn the correct dependency structure from data alone.

#### Why It Fails

The defense fails on three grounds, each independently sufficient.

**First, Solomonoff induction is uncomputable.** The universal prior is defined over all computable functions, and computing the posterior requires summing over this infinite space --- a task that is itself not computable. No finite agent can implement Solomonoff induction. This is not a practical limitation that might be overcome with more computing power; it is a theorem (the uncomputability of the Kolmogorov complexity function). Any real agent must use an approximation, and the choice of approximation reintroduces the individuation problem: the approximation must decide which dependency structures to include in its truncated hypothesis space, which is an individuation decision.

**Second, the representation problem precedes the computation.** Even granting an oracle for the universal prior, the agent must represent her observations as a sequence of symbols in some alphabet. The question of what counts as "one observation" --- whether the data stream is parsed as (fever, rash, joint-pain) or as (inflammatory-syndrome) --- is prior to the Solomonoff computation. The universal prior is defined over binary strings, and the encoding of observations into binary strings embeds individuation choices. Two encodings that carve the observation stream differently will, in general, yield different posterior weightings over programs. The representation is an input to the computation, not an output of it.

**Third, approximations inherit the individuation problem.** Practical approximations to Solomonoff induction --- such as AIXI (Hutter 2005) and its computable variants, or minimum description length (MDL) methods --- must choose a reference class of programs, a time bound on computation, or a model class over which to optimise. Each of these choices embeds assumptions about what kinds of dependency structures are worth considering, how observations should be parsed, and what level of granularity is appropriate. These are individuation decisions made by the designer of the approximation, not discovered by the approximation itself. The problem is not solved; it is displaced from the agent to the agent's designer.

### 5.6 Summary

Each defense succeeds in a restricted domain. The joint likelihood defense (including hierarchical variants) works when the agent already knows or can enumerate the relevant dependency structures. Higher-order Bayesian model checking works when the relevant meta-model space, representation, and diagnostics are already in hand. Causal Bayesian networks work when the correct DAG is available. Solomonoff induction solves the problem in the limit --- but the limit is uncomputable, and every computable approximation reintroduces individuation choices. (Two further defenses deserve brief mention. De Finetti's exchangeability representation transforms the individuation problem into parameter estimation, but exchangeability is itself a substantive judgment requiring background knowledge, and it does not apply to heterogeneous evidence --- the most important cases involve different *kinds* of observations bearing on the same hypothesis. The "merely practical" defense is addressed as a variant of the model-misspecification defense in Section 5.2.)

These restricted domains are precisely the cases where the individuation problem does not arise, or where the solution appeals to resources outside the Bayesian framework. In the cases that matter --- where the correct individuation requires theoretical knowledge the agent does not yet possess --- the defenses presuppose what they need to establish.

### References

- Bovens, Luc, and Stephan Hartmann (2003). *Bayesian Epistemology*. Oxford University Press.
- Berger, James O. (1994). "An Overview of Robust Bayesian Analysis." *TEST* 3(1): 5--124. DOI: [10.1007/BF02562676](https://doi.org/10.1007/BF02562676)
- Edwards, Ward, Harold Lindman, and Leonard J. Savage (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review* 70(3): 193--242. DOI: [10.1037/h0044139](https://doi.org/10.1037/h0044139)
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
- Wheeler, Gregory, and Richard Scheines (2013). "Coherence and Confirmation through Causation." *Mind* 122(485): 135--170.
