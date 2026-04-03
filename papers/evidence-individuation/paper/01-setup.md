## 1. The Evidence Individuation Problem

Bayes' theorem is a piece of mathematics. Its correctness is not in question. What is in question is whether the theorem, when deployed as an epistemological framework, presupposes something it cannot supply. We will argue that it does: it requires evidence to arrive pre-individuated --- carved into discrete, well-defined items with known dependency relations --- and it provides no internal procedure for performing this individuation. This section introduces the problem, shows why it matters, and previews the two independent arguments we develop in subsequent sections.

### 1.1 Bayes' Theorem and Its Evidence Assumption

Let $H$ be a hypothesis and $E$ an observation. Bayes' theorem gives the posterior probability of $H$ conditional on $E$:

$$P(H \mid E) = \frac{P(E \mid H) \, P(H)}{P(E)}$$

The theorem tells you *how* to update: take your prior $P(H)$, weight it by the likelihood $P(E \mid H)$, normalise, and you have your posterior. The mechanics are elegant and uncontroversial. Every term in the equation has a clear mathematical role.

Throughout this paper, our target is the *normative core* of Bayesian epistemology: the claim that rational belief revision proceeds by conditionalization on evidence, and that an agent who conditionalizes correctly is doing everything the theory requires of her. We do not claim that practicing Bayesians believe conditionalization is the whole of scientific method --- most acknowledge the importance of model specification, experimental design, and other considerations. Our claim is more precise: the theory's normative prescriptions --- conditionalize, maintain coherence, avoid Dutch books --- are *silent* on the individuation question, and an agent who follows these prescriptions perfectly can still be wrong by 95 percentage points. The problem is not that Bayesian epistemologists are unaware of model specification; it is that their *normative theory* provides no guidance on it, leaving a gap between what the theory prescribes and what correct belief revision requires.

How strongly is this normative core endorsed? The positions range widely. Jaynes (2003, p. xi) makes the strongest claim, describing probability theory as providing 'the unique consistent rules for conducting inference of any kind' --- but immediately qualifies this by acknowledging a pre-Bayesian 'exploratory phase' in which 'the Bayesian apparatus is not yet available' and which 'some [problems] never evolve out of' (p. xii). The Stanford Encyclopedia of Philosophy formulates the conditionalization norm as prescribing that credences should change 'by and only by' conditionalization --- a structural sufficiency claim. Earman (1992, p. 1) characterises the strong Bayesian as 'an imperialistic apostle in insisting that every sin and virtue in confirmation theory should be explained in Bayesian terms,' while acknowledging his own doubts about 'the imperialistic ambitions of Bayesianism.' Howson and Urbach (2006, p. 91) claim Bayesian principles provide 'a unified scientific method.' Bovens and Hartmann (2003) are more modest, describing their approach as 'engineering' rather than foundational.

We do not claim that any of these authors would endorse the self-sufficiency thesis in its strongest form. Our target is the *structural* assumption embedded in the framework itself: the 'by and only by' formulation of conditionalization, combined with the project of explaining all confirmation phenomena in Bayesian terms, structurally assumes that conditionalization on propositional evidence exhausts rational belief revision. This assumption has been treated as unproblematic by the mainstream tradition --- as evidenced by the absence of a recognised complement within the normative theory to handle what falls outside conditionalization. Our formal results show that what falls outside is not a peripheral concern but a source of arbitrarily large, undetectable errors.

We are aware that targeting the normative core alone risks a trivial reading: of course a set of norms cannot verify whether its own inputs are correct. Our claim is not that this observation is novel --- it is not. Our claim is that the *magnitude* of the resulting errors (the Divergence Theorem, Section 3.2), their *systematic direction* (the Confidence Inflation Conjecture, Section 3.3), and their *formal undetectability* by the normative criteria (the Undetectability Theorem, Section 3.4) have not been appreciated. The gap between prescribing conditionalization and getting conditionalization right is not a minor footnote; it is a chasm that swallows the framework's quantitative conclusions. When Bayesians retreat to 'we always knew model specification matters,' our response is: did you know the magnitude (95 percentage points), the systematic bias (confidence inflation, never dilution), the undetectability (all five standard checks pass), and the interaction with the catch-all (both inputs underdetermined simultaneously)? What Jaynes acknowledged informally as the 'exploratory phase' and what practicing Bayesians handle through model checking, this paper gives formal teeth.

What distinguishes the individuation problem from ordinary challenges of applying a normative theory is the *undetectability* of the error: an agent who misindividuates evidence will satisfy every standard Bayesian self-consistency criterion --- coherence, conditionalization, Dutch book immunity, calibration --- while computing posteriors that diverge from the correct values by tens of percentage points. Most normative theories produce detectable failures when misapplied; Bayesian conditionalization does not.

One might object that every normative theory has application conditions outside its own scope --- modus ponens does not tell you whether $P$ obtains, utilitarianism does not supply the utility function. The individuation problem might seem to be just another instance of this general feature. But there is a crucial disanalogy. When modus ponens is misapplied --- when the agent accepts $P$ but $P$ is false --- the error eventually produces empirically detectable contradictions. When utilitarianism is applied with the wrong utility function, the resulting actions produce unsatisfying outcomes that prompt revision. Bayesian misindividuation, by contrast, produces no such signal. The agent's posteriors remain coherent, her updates satisfy conditionalization, she is immune to Dutch books, and she appears calibrated under her own model. The error is not merely hard to detect --- it is *positively concealed* by the theory's own diagnostic criteria. This is what distinguishes the individuation gap from ordinary application conditions: not that the theory is silent on its inputs (many theories are), but that the theory's own measures of success cannot distinguish correct from incorrect application.

A note on terminology: we use 'evidence,' 'observations,' and 'data' interchangeably to refer to what the agent conditions on. 'Evidence items' or 'evidence components' refer to the discrete units into which the total evidence is decomposed. 'Individuation' is the process of determining these units and their dependency structure.

But notice what the theorem takes as *given*: the evidence $E$. Before any updating can occur, you must know what $E$ is. Not just what you observed in some loose, experiential sense --- you must have $E$ specified as a proposition in your probability space, with a determinate likelihood $P(E \mid H)$ and a determinate marginal probability $P(E)$. The theorem transforms the input $E$ into a posterior. It does not tell you what the input should be.

This might seem like a trivial point. Surely you just observe what you observe? A scientist runs an experiment and gets a result. A doctor examines a patient and sees symptoms. The evidence is whatever the world presents to you.

The difficulty is that the world presents you with a continuous, causally interconnected stream of experience, and what you do with that stream --- how you carve it into discrete evidence items --- affects the posterior you compute. Two agents observing the exact same phenomena can arrive at different posteriors, not because they have different priors or different likelihoods for the *same* evidence, but because they have individuated the evidence differently. And Bayes' theorem, on its own, has nothing to say about which individuation is correct.

When updating on multiple pieces of evidence, the standard approach is sequential conditionalization. Given evidence items $E_1, E_2, \ldots, E_n$, the posterior is:

$$P(H \mid E_1, E_2, \ldots, E_n) = \frac{P(E_1, E_2, \ldots, E_n \mid H) \, P(H)}{P(E_1, E_2, \ldots, E_n)}$$

The joint likelihood $P(E_1, E_2, \ldots, E_n \mid H)$ encodes the dependency structure among the evidence items. If the items are conditionally independent given $H$ --- that is, if $P(E_1, E_2, \ldots, E_n \mid H) = \prod_{i=1}^{n} P(E_i \mid H)$ --- the joint likelihood factors into a product of marginals, and each observation contributes independently to the posterior. If the items are *not* conditionally independent, the joint likelihood must account for their correlations, and the product of marginals will give the wrong answer.

This is where the individuation problem bites. The question of whether $E_1$ and $E_2$ are independent, and therefore whether the factored likelihood is correct, is not a question that Bayes' theorem answers. It is a question about the causal and statistical structure of the world --- the very structure that Bayesian updating is supposed to help you learn.

### 1.2 What Does "One Piece of Evidence" Mean?

The problem is easiest to see through examples.

**Medical diagnosis.** A patient presents with three symptoms: fever, rash, and joint pain. A doctor must assess the probability of lupus. Consider two approaches:

*Dr. Alice* knows that all three symptoms are driven by a common inflammatory process. Under lupus, the inflammatory marker is active with probability 0.90; under no-lupus, it is active with probability 0.10. Each symptom then appears as a downstream effect of that marker (probability 0.90 when the marker is active, 0.10 when inactive). She computes the joint likelihood $P(\text{fever}, \text{rash}, \text{joint pain} \mid \text{lupus})$ by marginalising over the latent inflammatory state. The three symptoms provide substantial but *correlated* evidence --- once you know the marker is active, seeing a second and third symptom driven by the same marker adds relatively little new information.

*Dr. Bob* lacks this causal knowledge. He knows the marginal probability of each symptom given lupus, and he treats the symptoms as conditionally independent. He computes $P(\text{fever} \mid \text{lupus}) \times P(\text{rash} \mid \text{lupus}) \times P(\text{joint pain} \mid \text{lupus})$ and gets a much higher joint likelihood under lupus than Alice does, because he is counting the evidence from the shared inflammatory process three times rather than once.

<!-- Verified numerically: see verification/check_examples.py, verify_medical_diagnosis(). Prior P(lupus) = 0.15. Alice posterior = 0.6108, Bob posterior = 0.9435, divergence = 33.3pp. -->

With a prior of $P(\text{lupus}) = 0.15$, Alice arrives at a posterior of approximately 61%, while Bob arrives at approximately 94%. The gap is 33 percentage points --- the difference between "lupus is more likely than not" and "lupus is near-certain." Both doctors observed the same patient. Both applied Bayes' theorem correctly given their respective evidence models. They disagree because they individuated the evidence differently: Alice treated it as one (complex, correlated) observation; Bob treated it as three independent observations.

**News reports.** An Associated Press report states that a particular event has occurred. Ten news outlets then publish stories based on the AP report. An informed reader knows the stories all trace to a single source and treats the situation as providing one data point (the AP report) plus evidence that the AP report was widely disseminated --- which bears on whether the AP report was published, not on whether the underlying event occurred. A naive reader sees eleven apparently independent reports and treats each as an independent confirmation of the event.

<!-- Verified numerically: see verification/check_examples.py, verify_news_cascade(). Prior = 0.50. Informed posterior = 0.8095, naive posterior ≈ 1.0000, divergence ≈ 19pp. With more outlets, the naive posterior approaches certainty while the informed posterior stabilises. -->

The informed reader arrives at a posterior of roughly 81%. The naive reader is practically certain --- a posterior indistinguishable from 100%. More echoes widen the gap: the naive reader's confidence grows with each new outlet, while the informed reader's confidence stabilises, because additional echoes carry no new information about the underlying event.

**Meta-analysis with overlapping cohorts.** Five clinical studies report results on a treatment. Unbeknownst to the meta-analyst, 60% of the subjects in each study come from the same patient cohort (perhaps a large hospital database that multiple research teams accessed). The naive meta-analysis treats the five studies as independent, yielding a combined standard error of 0.045 and a tight confidence interval. The correct analysis accounts for the correlation, giving a standard error of 0.083 --- nearly twice as wide.

<!-- Verified numerically: see verification/check_examples.py, verify_correlated_studies(). k=5 studies, n=100/study, rho=0.60 overlap. Naive SE = 0.0447, correct SE = 0.0825. Precision inflated 3.40x. -->

The naive analysis inflates precision by a factor of 3.4. This is not a subtle effect. It is the difference between a result that looks highly significant and one that is merely suggestive.

These examples share a common structure. In each case:

1. The raw observations are the same for both agents.
2. The agents differ in their *model of how the observations relate to each other* --- specifically, whether the observations are independent or driven by common causes.
3. This difference in individuation produces large differences in posteriors.
4. Both agents apply Bayes' theorem correctly relative to their respective models.

The question, then, is: which model is correct? How does an agent determine whether their evidence items are independent? And what resources does Bayesian epistemology provide for answering this question?

### 1.3 The Chicken-and-Egg Problem

The natural Bayesian response is: "Use the correct joint likelihood. If the symptoms share a common cause, model that common cause. If the news reports share a source, model the source. The factored likelihood $\prod P(E_i \mid H)$ is only appropriate when conditional independence holds; otherwise, use the full joint $P(E_1, \ldots, E_n \mid H)$."

This response is correct as far as it goes. The problem is that it presupposes precisely the knowledge that is in question. To use the correct joint likelihood, you need to know the dependency structure among your observations. You need to know whether the symptoms share a common cause, whether the reports share a source, whether the studies share subjects. This is *explanatory* knowledge --- knowledge about the causal structure of the world that generates your observations.

But explanatory knowledge is what Bayesian updating is supposed to help you *acquire*. You observe evidence, update your beliefs about hypotheses, and thereby build up a model of the world's causal structure. The process of updating is supposed to take you from ignorance to knowledge. If correct updating requires you to already know the causal structure, then the process presupposes its own output.

We should be careful to distinguish this concern from a familiar and benign feature of all learning. Every epistemic process involves some version of bootstrapping: you need background knowledge to interpret evidence, and you acquire background knowledge from evidence. This is Neurath's boat, the hermeneutic circle, the theory-ladenness of observation. In many settings, iterative model revision works well: the agent starts with crude independence assumptions, observes data, notices patterns (persistent correlations in residuals, for instance), and revises her structural model. Over time, she converges on the correct dependency structure. This is standard Bayesian practice --- hierarchical modelling, model comparison, and posterior predictive checking are all tools for iterative refinement --- and we do not dispute that it works in favourable cases.

Our argument targets three specific failure modes where the bootstrapping process breaks down:

**(a) The dependency structure is not merely unknown but inconceivable.** In cases like pre-Maxwell electromagnetism (Section 4.6) or pre-quantum wave-particle duality (Section 4.8), the correct dependency structure involves theoretical concepts the agent has not yet conceived. No iterative refinement within the existing conceptual framework can discover a dependency that requires a fundamentally new concept (the electromagnetic field, the quantum state) to even formulate. The bootstrapping agent can only converge on structures within her hypothesis space; when the true structure lies outside that space, iteration provides no path to it.

**(b) The incorrect model is self-reinforcing.** As Section 3 will show formally, an agent who treats correlated observations as independent finds that each new observation *increases* her confidence. The more data she accumulates, the more certain she becomes --- and the less likely she is to question her evidence model. Bob's confidence grows as $O(n)$, making him progressively less receptive to the possibility that his individuation is wrong. Within the normative core of Bayesian epistemology, there is no formal mechanism that triggers model revision when all coherence checks pass. The Undetectability Theorem (Section 3.4) shows that all standard self-consistency criteria are satisfied regardless of how severe the individuation error; the self-reinforcing character of the error is thus a structural feature of the framework, not merely a psychological tendency. The bootstrapping process, far from self-correcting, is self-reinforcing: the error feeds on itself.

**(c) The framework provides no signal that bootstrapping is needed.** As the Undetectability Theorem (Section 3.4) will establish, the misindividuating agent's posteriors satisfy every standard Bayesian self-consistency criterion. Nothing in the agent's internal diagnostics flags that her evidence model requires revision. The bootstrapping strategy works when the agent has reason to suspect her model is wrong and seeks to improve it. When every diagnostic says the model is fine, the agent has no trigger to begin the revision process.

Consider an agent facing observations $X_1, \ldots, X_n$. To compute the correct posterior $P(H \mid X_1, \ldots, X_n)$, she needs the joint likelihood $P(X_1, \ldots, X_n \mid H)$. This joint likelihood depends on the causal relationships among the $X_i$ --- specifically, whether there exists some latent common cause $Z$ such that the $X_i$ are conditionally independent given $Z$ (and $H$), but not given $H$ alone.

One might hope to determine the dependency structure empirically. Run statistical tests for independence. Check whether the correlation between $X_1$ and $X_2$ is consistent with conditional independence given $H$. This is a reasonable practical strategy, but it does not escape the philosophical problem, for two reasons.

First, testing for independence requires a *model* --- specifically, a probability distribution over the observables that encodes some assumption about their structure. You cannot check whether data are "independent" in a model-free way; you need to specify what distribution you are comparing the data against. And the choice of that distribution already embodies individuation assumptions. If you test whether fever and rash are independent by computing their correlation, you have already decided that fever and rash are the right variables to consider, rather than (say) "inflammatory response" or "fever-and-rash-together."

Second, even if you could test for independence, the test would need to be interpreted in light of a prior model --- and the prior model's structure is exactly what is at issue. The Bayesian agent's prior over causal structures is itself a probability distribution that must be specified before updating begins. The circularity is not broken; it is displaced upward by one level.

Pearl (2009, p. 40) is explicit about this in the context of causal Bayesian networks: commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph (DAG) encoding the causal structure, and behind every causal claim there must lie some causal assumption not testable in observational studies. The DAG is an input to the analysis, not an output. When the DAG correctly specifies the dependency structure, the Bayesian machinery works beautifully. But determining the correct DAG requires the explanatory knowledge that the Bayesian updating process is supposed to help produce.

This, then, is the chicken-and-egg problem at the heart of evidence individuation --- not a claim that no learning is possible, but a claim that the learning process is not guaranteed to converge, is not self-correcting when it fails, and provides no internal signal that correction is needed. Correct updating requires correct individuation. Correct individuation requires causal-structural knowledge. And in the cases that matter most --- frontier science, novel theoretical unifications, dependency structures that lie outside the agent's current conceptual repertoire --- causal-structural knowledge is precisely what the agent lacks and what the updating process cannot reliably supply.

### 1.4 Related Work

The observation that evidence individuation is problematic for Bayesian epistemology is not wholly new. Several lines of prior work have identified aspects of the problem, though without unifying them into a systematic objection or providing formal fragility results. We survey the most important antecedents here.

**On what counts as evidence.** Pollock argues that Bayesian conditionalization faces a fundamental problem about what counts as evidence and at what level it should be described. Evidence might consist of low-level sensory percepts or high-level propositional beliefs, and the choice affects the resulting posteriors --- yet Bayesian epistemology provides no principled basis for the decision.

- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript (Pollock died in 2009; the paper was never published). [PDF](https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf)

The SEP entry on "Theory and Observation in Science" discusses at length how theory-ladenness means that in deep theoretical disputes there may be no theory-neutral characterization of the evidence itself --- the meaning of observational terms is partially determined by theoretical presuppositions (see Hanson 1958; Kuhn 1962).

- Bogen, James. "Theory and Observation in Science." *Stanford Encyclopedia of Philosophy*. [SEP](https://plato.stanford.edu/entries/science-theory-observation/)

**On evidential description and variety.** Novack demonstrates that two recent Bayesian accounts of evidential variety are not tracking a meaningful property of bodies of evidence, but rather are tracking artefacts of how those bodies of evidence are described. Whether a body of evidence counts as "more varied" than another depends on how it is split into parts, and there exist redescriptions under which any two totalities are equally varied.

- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" *Philosophy of Science* 74(5): 691--701. [Cambridge](https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/does-evidential-variety-depend-on-how-the-evidence-is-described/5EFD8FBAB2D62F44595EFFF96888CDA9)

Stegenga's work on multimodal evidence asks what criteria should individuate *modes* of evidence --- the different techniques, apparatuses, or experiments by which we learn about the world --- and argues that individuation of evidence modes is complex, requiring clear criteria to establish independence among them.

- Stegenga, Jacob (2011). *Multimodal Evidence*. PhD dissertation, University of California, San Diego. [eScholarship](https://escholarship.org/uc/item/2x54p2rw)

Jones shows that canonical procedures for Analysis of Competing Hypotheses are poorly designed for yielding the same outputs from the same inputs, precisely because they require ad hoc individuation of items of evidence. Different ways of individuating the same evidence change the output of the inferential procedure.

- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." *Intelligence and National Security* 33(2): 273--289. DOI: [10.1080/02684527.2017.1395948](https://doi.org/10.1080/02684527.2017.1395948)

**On independence and double-counting.** Fitelson (2001) provides the best available Bayesian formalisation of confirmational independence and screening-off (the condition that $H$ renders $E_1$ and $E_2$ probabilistically independent), but his analysis is entirely conditional on evidence items already being individuated (see Section 2.2). Stegenga and Menon (2017) distinguish ontic from probabilistic independence and show that ontic independence is not sufficient for robustness --- diverse evidence can collectively confirm a hypothesis to a *lower* degree than individual lines. These works illuminate the formal structure of independence but do not address how an agent determines what the evidence items are in the first place.

The higher-order-evidence literature (Feldman 2009; Kelly 2010) asks when evidence about evidence --- such as a peer's disagreement --- constitutes legitimate additional evidence versus illegitimate double-counting of the same underlying evidential base. This is a structural cousin of our concern: both ask when apparent multiplicity of evidence is real versus artefactual.

- Feldman, Richard (2009). "Evidentialism, Higher-Order Evidence, and Disagreement." *Episteme* 6(3): 294--312. DOI: [10.3366/E1742360009000781](https://doi.org/10.3366/E1742360009000781)
- Kelly, Thomas (2010). "Peer Disagreement and Higher Order Evidence." In R. Feldman and T. Warfield (eds.), *Disagreement*. Oxford University Press, pp. 111--174.

**On Bayesian epistemology with network structure.** Bovens and Hartmann (2003) develop a sophisticated Bayesian epistemology using Bayesian networks to model evidence reliability and independence, but treat the choice of network structure as an input to the model rather than a problem the framework solves.

- Bovens, Luc, and Stephan Hartmann (2003). *Bayesian Epistemology*. Oxford University Press.

**On Bayesian practice vs. epistemology.** Gelman and Shalizi (2013) argue that successful Bayesian practice depends on model checking and revision that go beyond Bayesian confirmation theory --- posterior predictive checks, model comparison, and other tools that are not derivable from conditionalization alone. Their argument overlaps with our claim that conditionalization is not self-sufficient: the additional tools they describe succeed precisely by providing inputs (correct model structure, dependency information) that conditionalization itself cannot generate.

- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." *British Journal of Mathematical and Statistical Psychology* 66(1): 8--38. DOI: [10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x). PMC: [PMC4476974](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4476974/)

**What this paper adds.** The contribution of this paper is not the observation that evidence individuation is problematic --- that insight has antecedents in the work cited above, and the Bayesian community has informally acknowledged the importance of model specification. Our contribution is to formalise and quantify what was previously a vague informal acknowledgment: (1) we prove that the posterior divergence from misindividuation is unbounded, exceeding 95 percentage points in realistic parameter regimes (the Divergence Theorem); (2) we establish that the error is systematically biased toward confidence inflation (the Confidence Inflation Conjecture, verified across 496,060 parameter configurations); (3) we show that the error passes every standard normative self-consistency check --- probability axioms, conditionalization, Dutch book immunity, calibration --- leaving no internal signal that anything is wrong (the Undetectability Theorem); and (4) we connect the individuation problem to the catch-all collapse (Kaye 2026), showing that both inputs to Bayes' theorem are simultaneously underdetermined.

### 1.5 Two Independent Arguments

The evidence individuation problem generates two distinct arguments against the self-sufficiency of Bayesian epistemology. They share a common source but are logically independent: either could succeed even if the other failed.

**Argument A: The Gap.** Bayesian epistemology, construed as a complete account of rational belief revision, is foundationally incomplete. The framework specifies how to update given evidence $E$ and a likelihood function $P(E \mid H)$, but provides no procedure for determining how to individuate observations into evidence items or how to determine their dependency structure. This is not a peripheral technical detail --- it is a load-bearing input to every application of the theorem. Carnap's total evidence requirement demands that the agent condition on all available evidence, but "all available evidence" is ambiguous when observations have hidden common causes. The framework presupposes that evidence arrives in a form the framework itself cannot produce.

This argument is developed in Section 2. It examines the standard responses --- "condition on everything," "use the correct joint likelihood," "determine independence empirically" --- and shows that each either presupposes the knowledge in question or displaces the problem without resolving it.

**Argument B: The Fragility.** Even if one could somehow resolve the gap (perhaps by appealing to external knowledge, domain expertise, or good judgment), the consequences of getting it wrong are catastrophic and invisible. An agent who misindividuates evidence --- treating correlated observations as independent, or treating independent observations as correlated --- will compute posteriors that can diverge arbitrarily from the correct values. With low base rates, the divergence can exceed 95 percentage points. The information content that the misindividuating agent extracts scales as $O(n)$ in the number of observations, while the true information content is $O(1)$.

<!-- Verified numerically: see verification/check_divergence_theorem.py, verify_divergence_grows(). With prior=0.02, max divergence reaches 95.5pp. Alice LLR is O(1) (ratio 1.0000 for n=500/n=10), Bob LLR is O(n) (ratio 50.0000). -->

Crucially, the error is undetectable by standard Bayesian self-consistency criteria. The misindividuating agent's posteriors satisfy every standard self-consistency check: they sum to one, they obey conditionalization, they respect the probability axioms, they are immune to Dutch books, and the agent appears calibrated when evaluated against her own model's predictions. No standard Bayesian self-consistency diagnostic catches the problem.

<!-- Verified numerically: see verification/check_undetectability.py. All five checks (posteriors sum to 1, conditionalization, no Dutch book, probability axioms, self-calibration) PASS for the misindividuating agent. -->

This argument is developed in Section 3. It provides the formal model, proves the divergence and undetectability results, and presents computational demonstrations.

The two arguments compound each other. The Gap shows that Bayesianism cannot guarantee correct individuation. The Fragility shows that incorrect individuation is silently catastrophic. Together, they establish that Bayesian epistemology depends on an input it cannot produce and is arbitrarily sensitive to getting that input wrong --- with no standard self-consistency check to detect the error.

These results connect to the catch-all collapse problem developed in our companion paper. The catch-all problem concerns the *hypothesis side* of Bayes' theorem: the likelihood $P(E \mid H_c)$ for unconceived alternatives is unassignable. The individuation problem concerns the *evidence side*: the evidence term $E$ itself is ambiguous. Both inputs to the conditionalization --- the hypothesis space and the evidence space --- are underdetermined in the open-world settings where Bayesian epistemology claims its greatest ambitions. Moreover, the two problems interact: when a unifying theory sits in the catch-all of two separate inference problems, the evidence from each domain is mistakenly treated as independent, compounding the catch-all collapse with individuation failure.

The dialectical structure of the paper is as follows. Section 2 develops the Gap argument. Section 3 develops the Fragility argument. Section 4 presents worked examples from medical diagnosis, information cascades, and scientific theory choice. Section 5 considers Bayesian defenses and shows why each fails against the specific problem of evidence individuation. Section 6 connects evidence individuation to the catch-all collapse, showing that both inputs to Bayes' theorem are underdetermined. Section 7 presents computational demonstrations. Section 8 draws conclusions.

### References

- Bogen, James. "Theory and Observation in Science." *Stanford Encyclopedia of Philosophy*. [SEP](https://plato.stanford.edu/entries/science-theory-observation/)
- Bovens, Luc, and Stephan Hartmann (2003). *Bayesian Epistemology*. Oxford University Press.
- Feldman, Richard (2009). "Evidentialism, Higher-Order Evidence, and Disagreement." *Episteme* 6(3): 294--312. DOI: [10.3366/E1742360009000781](https://doi.org/10.3366/E1742360009000781)
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." *Philosophy of Science* 68 (Proceedings): S123--S140. [PhilPapers](https://philpapers.org/rec/FITABA)
- Earman, John (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. Cambridge, MA: MIT Press.
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." *British Journal of Mathematical and Statistical Psychology* 66(1): 8--38. DOI: [10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x). PMC: [PMC4476974](https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4476974/)
- Howson, Colin, and Peter Urbach (2006). *Scientific Reasoning: The Bayesian Approach* (3rd ed.). Chicago: Open Court.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." *Intelligence and National Security* 33(2): 273--289. DOI: [10.1080/02684527.2017.1395948](https://doi.org/10.1080/02684527.2017.1395948)
- Kelly, Thomas (2010). "Peer Disagreement and Higher Order Evidence." In R. Feldman and T. Warfield (eds.), *Disagreement*. Oxford University Press, pp. 111--174.
- Moretti, Luca, and Ken Akiba (2007). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." *Synthese* 154(1): 73--95. DOI: [10.1007/s11229-005-0193-0](https://doi.org/10.1007/s11229-005-0193-0)
- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" *Philosophy of Science* 74(5): 691--701. [Cambridge](https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/does-evidential-variety-depend-on-how-the-evidence-is-described/5EFD8FBAB2D62F44595EFFF96888CDA9)
- Pearl, Judea (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript (Pollock died in 2009; the paper was never published). [PDF](https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf)
- Stegenga, Jacob (2011). *Multimodal Evidence*. PhD dissertation, University of California, San Diego. [eScholarship](https://escholarship.org/uc/item/2x54p2rw)
- Talbott, William (2008). "Bayesian Epistemology." *Stanford Encyclopedia of Philosophy*. [SEP](https://plato.stanford.edu/entries/epistemology-bayesian/)
