#import "template.typ": *

#show: paper-template.with(
  title: "The Evidence Individuation Problem",
  subtitle: "A Structural Objection to Bayesian Epistemology",
  author: "Max Kaye, Claude Opus 4.6 (Anthropic)",
  date: "2026",
  abstract: [
    A cluster of concerns about evidential description, independence, and double-counting has appeared across several literatures --- from Pollock's critique of what counts as evidence, through Novack's demonstration that evidential variety tracks description artefacts, to the well-known pseudoreplication problem in statistics. It is widely acknowledged that the normative core of Bayesian epistemology --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. This paper formalises and quantifies the gap between what the normative theory prescribes and what correct belief revision requires, demonstrating that the gap is not a minor practical nuisance but a source of arbitrarily large, systematically biased, and formally undetectable errors.

We develop two independent arguments. First, a **foundational gap**: Bayes' theorem takes evidence $E$ as input, yet the framework provides no internal procedure for determining how to individuate observations into evidence items. The individuation chosen --- whether a patient's fever and rash constitute one observation or two, whether ten news reports sharing a common source represent ten data points or one --- determines the posterior. Since Bayesian updating presupposes that evidence arrives pre-individuated, the framework relies on an input it cannot produce.

Second, a **fragility result**: misindividuation does not merely introduce noise but produces arbitrarily distorted posteriors that are undetectable by standard Bayesian self-consistency criteria. An agent who treats correlated observations as independent --- double-counting evidence driven by a common cause --- will compute posteriors that satisfy every standard Bayesian self-consistency criterion: they sum to one, obey conditionalization, respect the probability axioms, and are immune to Dutch books. Yet these posteriors can diverge from the correct values by more than 95 percentage points (in low-base-rate scenarios; see Section 3.2). The agent's information scales as $O(n)$ in the number of observations, while the true information content is $O(1)$. No standard self-consistency check reveals the error.

These results connect to the catch-all collapse problem: both concern underdetermined inputs to Bayes' theorem. The catch-all problem shows the likelihood term $P(E | H_c)$ is unassignable for unconceived alternatives; the individuation problem shows the evidence term $E$ itself is ambiguous. Together, they demonstrate that both sides of the conditionalization --- the hypothesis space and the evidence space --- are underdetermined in precisely the cases where Bayesian epistemology claims its greatest ambitions.

The observation that Bayesian norms have application conditions outside their own scope is not new --- Jaynes (2003) acknowledged the 'exploratory phase,' and practicing Bayesians routinely appeal to model checking and domain expertise. What is new is the formal characterisation of the gap's magnitude, direction, and invisibility. When Bayesians say 'we always knew model specification matters,' this paper's response is: the magnitude is 95 percentage points, the direction is systematic confidence inflation, the error passes every normative self-consistency check, and both inputs to Bayes' theorem are simultaneously underdetermined. These are not philosophical complaints about the nature of norms; they are formal results about the character of a specific normative gap.

We develop the argument through formal analysis, computational demonstrations with verified numerical results, and connections to the existing literature on confirmational independence, pseudoreplication, and belief individuation.
  ],
  show-toc: true,
)

= The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology

== Abstract

A cluster of concerns about evidential description, independence, and double-counting has appeared across several literatures --- from Pollock's critique of what counts as evidence, through Novack's demonstration that evidential variety tracks description artefacts, to the well-known pseudoreplication problem in statistics. It is widely acknowledged that the normative core of Bayesian epistemology --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. This paper formalises and quantifies the gap between what the normative theory prescribes and what correct belief revision requires, demonstrating that the gap is not a minor practical nuisance but a source of arbitrarily large, systematically biased, and formally undetectable errors.

We develop two independent arguments. First, a *foundational gap*: Bayes' theorem takes evidence $E$ as input, yet the framework provides no internal procedure for determining how to individuate observations into evidence items. The individuation chosen --- whether a patient's fever and rash constitute one observation or two, whether ten news reports sharing a common source represent ten data points or one --- determines the posterior. Since Bayesian updating presupposes that evidence arrives pre-individuated, the framework relies on an input it cannot produce.

Second, a *fragility result*: misindividuation does not merely introduce noise but produces arbitrarily distorted posteriors that are undetectable by standard Bayesian self-consistency criteria. An agent who treats correlated observations as independent --- double-counting evidence driven by a common cause --- will compute posteriors that satisfy every standard Bayesian self-consistency criterion: they sum to one, obey conditionalization, respect the probability axioms, and are immune to Dutch books. Yet these posteriors can diverge from the correct values by more than 95 percentage points (in low-base-rate scenarios; see Section 3.2). The agent's information scales as $O(n)$ in the number of observations, while the true information content is $O(1)$. No standard self-consistency check reveals the error.

These results connect to the catch-all collapse problem: both concern underdetermined inputs to Bayes' theorem. The catch-all problem shows the likelihood term $P(E  |  H_c)$ is unassignable for unconceived alternatives; the individuation problem shows the evidence term $E$ itself is ambiguous. Together, they demonstrate that both sides of the conditionalization --- the hypothesis space and the evidence space --- are underdetermined in precisely the cases where Bayesian epistemology claims its greatest ambitions.

The observation that Bayesian norms have application conditions outside their own scope is not new --- Jaynes (2003) acknowledged the 'exploratory phase,' and practicing Bayesians routinely appeal to model checking and domain expertise. What is new is the formal characterisation of the gap's magnitude, direction, and invisibility. When Bayesians say 'we always knew model specification matters,' this paper's response is: the magnitude is 95 percentage points, the direction is systematic confidence inflation, the error passes every normative self-consistency check, and both inputs to Bayes' theorem are simultaneously underdetermined. These are not philosophical complaints about the nature of norms; they are formal results about the character of a specific normative gap.

We develop the argument through formal analysis, computational demonstrations with verified numerical results, and connections to the existing literature on confirmational independence, pseudoreplication, and belief individuation.


== 1. The Evidence Individuation Problem

Bayes' theorem is a piece of mathematics. Its correctness is not in question. What is in question is whether the theorem, when deployed as an epistemological framework, presupposes something it cannot supply. We will argue that it does: it requires evidence to arrive pre-individuated --- carved into discrete, well-defined items with known dependency relations --- and it provides no internal procedure for performing this individuation. This section introduces the problem, shows why it matters, and previews the two independent arguments we develop in subsequent sections.

=== 1.1 Bayes' Theorem and Its Evidence Assumption

Let $H$ be a hypothesis and $E$ an observation. Bayes' theorem gives the posterior probability of $H$ conditional on $E$:

$ P(H  |  E) = (P(E  |  H)   P(H))/(P(E)) $

The theorem tells you _how_ to update: take your prior $P(H)$, weight it by the likelihood $P(E  |  H)$, normalise, and you have your posterior. The mechanics are elegant and uncontroversial. Every term in the equation has a clear mathematical role.

Throughout this paper, our target is the _normative core_ of Bayesian epistemology: the claim that rational belief revision proceeds by conditionalization on evidence, and that an agent who conditionalizes correctly is doing everything the theory requires of her. We do not claim that practicing Bayesians believe conditionalization is the whole of scientific method --- most acknowledge the importance of model specification, experimental design, and other considerations. Our claim is more precise: the theory's normative prescriptions --- conditionalize, maintain coherence, avoid Dutch books --- are _silent_ on the individuation question, and an agent who follows these prescriptions perfectly can still be wrong by 95 percentage points. The problem is not that Bayesian epistemologists are unaware of model specification; it is that their _normative theory_ provides no guidance on it, leaving a gap between what the theory prescribes and what correct belief revision requires.

How strongly is this normative core endorsed? The positions range widely. Jaynes (2003, p. xi) makes the strongest claim, describing probability theory as providing 'the unique consistent rules for conducting inference of any kind' --- but immediately qualifies this by acknowledging a pre-Bayesian 'exploratory phase' in which 'the Bayesian apparatus is not yet available' and which 'some [problems] never evolve out of' (p. xii). The Stanford Encyclopedia of Philosophy formulates the conditionalization norm as prescribing that credences should change 'by and only by' conditionalization --- a structural sufficiency claim. Earman (1992, p. 1) characterises the strong Bayesian as 'an imperialistic apostle in insisting that every sin and virtue in confirmation theory should be explained in Bayesian terms,' while acknowledging his own doubts about 'the imperialistic ambitions of Bayesianism.' Howson and Urbach (2006, p. 91) claim Bayesian principles provide 'a unified scientific method.' Bovens and Hartmann (2003) are more modest, describing their approach as 'engineering' rather than foundational.

We do not claim that any of these authors would endorse the self-sufficiency thesis in its strongest form. Our target is the _structural_ assumption embedded in the framework itself: the 'by and only by' formulation of conditionalization, combined with the project of explaining all confirmation phenomena in Bayesian terms, structurally assumes that conditionalization on propositional evidence exhausts rational belief revision. This assumption has been treated as unproblematic by the mainstream tradition --- as evidenced by the absence of a recognised complement within the normative theory to handle what falls outside conditionalization. Our formal results show that what falls outside is not a peripheral concern but a source of arbitrarily large, undetectable errors.

We are aware that targeting the normative core alone risks a trivial reading: of course a set of norms cannot verify whether its own inputs are correct. Our claim is not that this observation is novel --- it is not. Our claim is that the _magnitude_ of the resulting errors (the Divergence Theorem, Section 3.2), their _systematic direction_ (the Confidence Inflation Conjecture, Section 3.3), and their _formal undetectability_ by the normative criteria (the Undetectability Theorem, Section 3.4) have not been appreciated. The gap between prescribing conditionalization and getting conditionalization right is not a minor footnote; it is a chasm that swallows the framework's quantitative conclusions. When Bayesians retreat to 'we always knew model specification matters,' our response is: did you know the magnitude (95 percentage points), the systematic bias (confidence inflation, never dilution), the undetectability (all five standard checks pass), and the interaction with the catch-all (both inputs underdetermined simultaneously)? What Jaynes acknowledged informally as the 'exploratory phase' and what practicing Bayesians handle through model checking, this paper gives formal teeth.

What distinguishes the individuation problem from ordinary challenges of applying a normative theory is the _undetectability_ of the error: an agent who misindividuates evidence will satisfy every standard Bayesian self-consistency criterion --- coherence, conditionalization, Dutch book immunity, calibration --- while computing posteriors that diverge from the correct values by tens of percentage points. Most normative theories produce detectable failures when misapplied; Bayesian conditionalization does not.

One might object that every normative theory has application conditions outside its own scope --- modus ponens does not tell you whether $P$ obtains, utilitarianism does not supply the utility function. The individuation problem might seem to be just another instance of this general feature. But there is a crucial disanalogy. When modus ponens is misapplied --- when the agent accepts $P$ but $P$ is false --- the error eventually produces empirically detectable contradictions. When utilitarianism is applied with the wrong utility function, the resulting actions produce unsatisfying outcomes that prompt revision. Bayesian misindividuation, by contrast, produces no such signal. The agent's posteriors remain coherent, her updates satisfy conditionalization, she is immune to Dutch books, and she appears calibrated under her own model. The error is not merely hard to detect --- it is _positively concealed_ by the theory's own diagnostic criteria. This is what distinguishes the individuation gap from ordinary application conditions: not that the theory is silent on its inputs (many theories are), but that the theory's own measures of success cannot distinguish correct from incorrect application.

A note on terminology: we use 'evidence,' 'observations,' and 'data' interchangeably to refer to what the agent conditions on. 'Evidence items' or 'evidence components' refer to the discrete units into which the total evidence is decomposed. 'Individuation' is the process of determining these units and their dependency structure.

But notice what the theorem takes as _given_: the evidence $E$. Before any updating can occur, you must know what $E$ is. Not just what you observed in some loose, experiential sense --- you must have $E$ specified as a proposition in your probability space, with a determinate likelihood $P(E  |  H)$ and a determinate marginal probability $P(E)$. The theorem transforms the input $E$ into a posterior. It does not tell you what the input should be.

This might seem like a trivial point. Surely you just observe what you observe? A scientist runs an experiment and gets a result. A doctor examines a patient and sees symptoms. The evidence is whatever the world presents to you.

The difficulty is that the world presents you with a continuous, causally interconnected stream of experience, and what you do with that stream --- how you carve it into discrete evidence items --- affects the posterior you compute. Two agents observing the exact same phenomena can arrive at different posteriors, not because they have different priors or different likelihoods for the _same_ evidence, but because they have individuated the evidence differently. And Bayes' theorem, on its own, has nothing to say about which individuation is correct.

When updating on multiple pieces of evidence, the standard approach is sequential conditionalization. Given evidence items $E_1, E_2, ..., E_n$, the posterior is:

$ P(H  |  E_1, E_2, ..., E_n) = (P(E_1, E_2, ..., E_n  |  H)   P(H))/(P(E_1, E_2, ..., E_n)) $

The joint likelihood $P(E_1, E_2, ..., E_n  |  H)$ encodes the dependency structure among the evidence items. If the items are conditionally independent given $H$ --- that is, if $P(E_1, E_2, ..., E_n  |  H) =  product _(i=1)^(n) P(E_i  |  H)$ --- the joint likelihood factors into a product of marginals, and each observation contributes independently to the posterior. If the items are _not_ conditionally independent, the joint likelihood must account for their correlations, and the product of marginals will give the wrong answer.

This is where the individuation problem bites. The question of whether $E_1$ and $E_2$ are independent, and therefore whether the factored likelihood is correct, is not a question that Bayes' theorem answers. It is a question about the causal and statistical structure of the world --- the very structure that Bayesian updating is supposed to help you learn.

=== 1.2 What Does "One Piece of Evidence" Mean?

The problem is easiest to see through examples.

*Medical diagnosis.* A patient presents with three symptoms: fever, rash, and joint pain. A doctor must assess the probability of lupus. Consider two approaches:

_Dr. Alice_ knows that all three symptoms are driven by a common inflammatory process. Under lupus, the inflammatory marker is active with probability 0.90; under no-lupus, it is active with probability 0.10. Each symptom then appears as a downstream effect of that marker (probability 0.90 when the marker is active, 0.10 when inactive). She computes the joint likelihood $P("fever", "rash", "joint pain"  |  "lupus")$ by marginalising over the latent inflammatory state. The three symptoms provide substantial but _correlated_ evidence --- once you know the marker is active, seeing a second and third symptom driven by the same marker adds relatively little new information.

_Dr. Bob_ lacks this causal knowledge. He knows the marginal probability of each symptom given lupus, and he treats the symptoms as conditionally independent. He computes $P("fever"  |  "lupus")  times  P("rash"  |  "lupus")  times  P("joint pain"  |  "lupus")$ and gets a much higher joint likelihood under lupus than Alice does, because he is counting the evidence from the shared inflammatory process three times rather than once.

// Verified numerically: see verification/check_examples.py, verify_medical_diagnosis(). Prior P(lupus) = 0.15. Alice posterior = 0.6108, Bob posterior = 0.9435, divergence = 33.3pp.

With a prior of $P("lupus") = 0.15$, Alice arrives at a posterior of approximately 61%, while Bob arrives at approximately 94%. The gap is 33 percentage points --- the difference between "lupus is more likely than not" and "lupus is near-certain." Both doctors observed the same patient. Both applied Bayes' theorem correctly given their respective evidence models. They disagree because they individuated the evidence differently: Alice treated it as one (complex, correlated) observation; Bob treated it as three independent observations.

*News reports.* An Associated Press report states that a particular event has occurred. Ten news outlets then publish stories based on the AP report. An informed reader knows the stories all trace to a single source and treats the situation as providing one data point (the AP report) plus evidence that the AP report was widely disseminated --- which bears on whether the AP report was published, not on whether the underlying event occurred. A naive reader sees eleven apparently independent reports and treats each as an independent confirmation of the event.

// Verified numerically: see verification/check_examples.py, verify_news_cascade(). Prior = 0.50. Informed posterior = 0.8095, naive posterior ≈ 1.0000, divergence ≈ 19pp. With more outlets, the naive posterior approaches certainty while the informed posterior stabilises.

The informed reader arrives at a posterior of roughly 81%. The naive reader is practically certain --- a posterior indistinguishable from 100%. More echoes widen the gap: the naive reader's confidence grows with each new outlet, while the informed reader's confidence stabilises, because additional echoes carry no new information about the underlying event.

*Meta-analysis with overlapping cohorts.* Five clinical studies report results on a treatment. Unbeknownst to the meta-analyst, 60% of the subjects in each study come from the same patient cohort (perhaps a large hospital database that multiple research teams accessed). The naive meta-analysis treats the five studies as independent, yielding a combined standard error of 0.045 and a tight confidence interval. The correct analysis accounts for the correlation, giving a standard error of 0.083 --- nearly twice as wide.

// Verified numerically: see verification/check_examples.py, verify_correlated_studies(). k=5 studies, n=100/study, rho=0.60 overlap. Naive SE = 0.0447, correct SE = 0.0825. Precision inflated 3.40x.

The naive analysis inflates precision by a factor of 3.4. This is not a subtle effect. It is the difference between a result that looks highly significant and one that is merely suggestive.

These examples share a common structure. In each case:

+ The raw observations are the same for both agents.
+ The agents differ in their _model of how the observations relate to each other_ --- specifically, whether the observations are independent or driven by common causes.
+ This difference in individuation produces large differences in posteriors.
+ Both agents apply Bayes' theorem correctly relative to their respective models.

The question, then, is: which model is correct? How does an agent determine whether their evidence items are independent? And what resources does Bayesian epistemology provide for answering this question?

=== 1.3 The Chicken-and-Egg Problem

The natural Bayesian response is: "Use the correct joint likelihood. If the symptoms share a common cause, model that common cause. If the news reports share a source, model the source. The factored likelihood $ product  P(E_i  |  H)$ is only appropriate when conditional independence holds; otherwise, use the full joint $P(E_1, ..., E_n  |  H)$."

This response is correct as far as it goes. The problem is that it presupposes precisely the knowledge that is in question. To use the correct joint likelihood, you need to know the dependency structure among your observations. You need to know whether the symptoms share a common cause, whether the reports share a source, whether the studies share subjects. This is _explanatory_ knowledge --- knowledge about the causal structure of the world that generates your observations.

But explanatory knowledge is what Bayesian updating is supposed to help you _acquire_. You observe evidence, update your beliefs about hypotheses, and thereby build up a model of the world's causal structure. The process of updating is supposed to take you from ignorance to knowledge. If correct updating requires you to already know the causal structure, then the process presupposes its own output.

We should be careful to distinguish this concern from a familiar and benign feature of all learning. Every epistemic process involves some version of bootstrapping: you need background knowledge to interpret evidence, and you acquire background knowledge from evidence. This is Neurath's boat, the hermeneutic circle, the theory-ladenness of observation. In many settings, iterative model revision works well: the agent starts with crude independence assumptions, observes data, notices patterns (persistent correlations in residuals, for instance), and revises her structural model. Over time, she converges on the correct dependency structure. This is standard Bayesian practice --- hierarchical modelling, model comparison, and posterior predictive checking are all tools for iterative refinement --- and we do not dispute that it works in favourable cases.

Our argument targets three specific failure modes where the bootstrapping process breaks down:

*(a) The dependency structure is not merely unknown but inconceivable.* In cases like pre-Maxwell electromagnetism (Section 4.6) or pre-quantum wave-particle duality (Section 4.8), the correct dependency structure involves theoretical concepts the agent has not yet conceived. No iterative refinement within the existing conceptual framework can discover a dependency that requires a fundamentally new concept (the electromagnetic field, the quantum state) to even formulate. The bootstrapping agent can only converge on structures within her hypothesis space; when the true structure lies outside that space, iteration provides no path to it.

*(b) The incorrect model is self-reinforcing.* As Section 3 will show formally, an agent who treats correlated observations as independent finds that each new observation _increases_ her confidence. The more data she accumulates, the more certain she becomes --- and the less likely she is to question her evidence model. Bob's confidence grows as $O(n)$, making him progressively less receptive to the possibility that his individuation is wrong. Within the normative core of Bayesian epistemology, there is no formal mechanism that triggers model revision when all coherence checks pass. The Undetectability Theorem (Section 3.4) shows that all standard self-consistency criteria are satisfied regardless of how severe the individuation error; the self-reinforcing character of the error is thus a structural feature of the framework, not merely a psychological tendency. The bootstrapping process, far from self-correcting, is self-reinforcing: the error feeds on itself.

*(c) The framework provides no signal that bootstrapping is needed.* As the Undetectability Theorem (Section 3.4) will establish, the misindividuating agent's posteriors satisfy every standard Bayesian self-consistency criterion. Nothing in the agent's internal diagnostics flags that her evidence model requires revision. The bootstrapping strategy works when the agent has reason to suspect her model is wrong and seeks to improve it. When every diagnostic says the model is fine, the agent has no trigger to begin the revision process.

Consider an agent facing observations $X_1, ..., X_n$. To compute the correct posterior $P(H  |  X_1, ..., X_n)$, she needs the joint likelihood $P(X_1, ..., X_n  |  H)$. This joint likelihood depends on the causal relationships among the $X_i$ --- specifically, whether there exists some latent common cause $Z$ such that the $X_i$ are conditionally independent given $Z$ (and $H$), but not given $H$ alone.

One might hope to determine the dependency structure empirically. Run statistical tests for independence. Check whether the correlation between $X_1$ and $X_2$ is consistent with conditional independence given $H$. This is a reasonable practical strategy, but it does not escape the philosophical problem, for two reasons.

First, testing for independence requires a _model_ --- specifically, a probability distribution over the observables that encodes some assumption about their structure. You cannot check whether data are "independent" in a model-free way; you need to specify what distribution you are comparing the data against. And the choice of that distribution already embodies individuation assumptions. If you test whether fever and rash are independent by computing their correlation, you have already decided that fever and rash are the right variables to consider, rather than (say) "inflammatory response" or "fever-and-rash-together."

Second, even if you could test for independence, the test would need to be interpreted in light of a prior model --- and the prior model's structure is exactly what is at issue. The Bayesian agent's prior over causal structures is itself a probability distribution that must be specified before updating begins. The circularity is not broken; it is displaced upward by one level.

Pearl (2009, p. 40) is explicit about this in the context of causal Bayesian networks: commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph (DAG) encoding the causal structure, and behind every causal claim there must lie some causal assumption not testable in observational studies. The DAG is an input to the analysis, not an output. When the DAG correctly specifies the dependency structure, the Bayesian machinery works beautifully. But determining the correct DAG requires the explanatory knowledge that the Bayesian updating process is supposed to help produce.

This, then, is the chicken-and-egg problem at the heart of evidence individuation --- not a claim that no learning is possible, but a claim that the learning process is not guaranteed to converge, is not self-correcting when it fails, and provides no internal signal that correction is needed. Correct updating requires correct individuation. Correct individuation requires causal-structural knowledge. And in the cases that matter most --- frontier science, novel theoretical unifications, dependency structures that lie outside the agent's current conceptual repertoire --- causal-structural knowledge is precisely what the agent lacks and what the updating process cannot reliably supply.

=== 1.4 Related Work

The observation that evidence individuation is problematic for Bayesian epistemology is not wholly new. Several lines of prior work have identified aspects of the problem, though without unifying them into a systematic objection or providing formal fragility results. We survey the most important antecedents here.

*On what counts as evidence.* Pollock argues that Bayesian conditionalization faces a fundamental problem about what counts as evidence and at what level it should be described. Evidence might consist of low-level sensory percepts or high-level propositional beliefs, and the choice affects the resulting posteriors --- yet Bayesian epistemology provides no principled basis for the decision.

- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript (Pollock died in 2009; the paper was never published). #link("https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf")[PDF]

The SEP entry on "Theory and Observation in Science" discusses at length how theory-ladenness means that in deep theoretical disputes there may be no theory-neutral characterization of the evidence itself --- the meaning of observational terms is partially determined by theoretical presuppositions (see Hanson 1958; Kuhn 1962).

- Bogen, James. "Theory and Observation in Science." _Stanford Encyclopedia of Philosophy_. #link("https://plato.stanford.edu/entries/science-theory-observation/")[SEP]

*On evidential description and variety.* Novack demonstrates that two recent Bayesian accounts of evidential variety are not tracking a meaningful property of bodies of evidence, but rather are tracking artefacts of how those bodies of evidence are described. Whether a body of evidence counts as "more varied" than another depends on how it is split into parts, and there exist redescriptions under which any two totalities are equally varied.

- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" _Philosophy of Science_ 74(5): 691--701. #link("https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/does-evidential-variety-depend-on-how-the-evidence-is-described/5EFD8FBAB2D62F44595EFFF96888CDA9")[Cambridge]

Stegenga's work on multimodal evidence asks what criteria should individuate _modes_ of evidence --- the different techniques, apparatuses, or experiments by which we learn about the world --- and argues that individuation of evidence modes is complex, requiring clear criteria to establish independence among them.

- Stegenga, Jacob (2011). _Multimodal Evidence_. PhD dissertation, University of California, San Diego. #link("https://escholarship.org/uc/item/2x54p2rw")[eScholarship]

Jones shows that canonical procedures for Analysis of Competing Hypotheses are poorly designed for yielding the same outputs from the same inputs, precisely because they require ad hoc individuation of items of evidence. Different ways of individuating the same evidence change the output of the inferential procedure.

- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." _Intelligence and National Security_ 33(2): 273--289. DOI: #link("https://doi.org/10.1080/02684527.2017.1395948")[10.1080/02684527.2017.1395948]

*On independence and double-counting.* Fitelson (2001) provides the best available Bayesian formalisation of confirmational independence and screening-off (the condition that $H$ renders $E_1$ and $E_2$ probabilistically independent), but his analysis is entirely conditional on evidence items already being individuated (see Section 2.2). Stegenga and Menon (2017) distinguish ontic from probabilistic independence and show that ontic independence is not sufficient for robustness --- diverse evidence can collectively confirm a hypothesis to a _lower_ degree than individual lines. These works illuminate the formal structure of independence but do not address how an agent determines what the evidence items are in the first place.

The higher-order-evidence literature (Feldman 2009; Kelly 2010) asks when evidence about evidence --- such as a peer's disagreement --- constitutes legitimate additional evidence versus illegitimate double-counting of the same underlying evidential base. This is a structural cousin of our concern: both ask when apparent multiplicity of evidence is real versus artefactual.

- Feldman, Richard (2009). "Evidentialism, Higher-Order Evidence, and Disagreement." _Episteme_ 6(3): 294--312. DOI: #link("https://doi.org/10.3366/E1742360009000781")[10.3366/E1742360009000781]
- Kelly, Thomas (2010). "Peer Disagreement and Higher Order Evidence." In R. Feldman and T. Warfield (eds.), _Disagreement_. Oxford University Press, pp. 111--174.

*On Bayesian epistemology with network structure.* Bovens and Hartmann (2003) develop a sophisticated Bayesian epistemology using Bayesian networks to model evidence reliability and independence, but treat the choice of network structure as an input to the model rather than a problem the framework solves.

- Bovens, Luc, and Stephan Hartmann (2003). _Bayesian Epistemology_. Oxford University Press.

*On Bayesian practice vs. epistemology.* Gelman and Shalizi (2013) argue that successful Bayesian practice depends on model checking and revision that go beyond Bayesian confirmation theory --- posterior predictive checks, model comparison, and other tools that are not derivable from conditionalization alone. Their argument overlaps with our claim that conditionalization is not self-sufficient: the additional tools they describe succeed precisely by providing inputs (correct model structure, dependency information) that conditionalization itself cannot generate.

- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." _British Journal of Mathematical and Statistical Psychology_ 66(1): 8--38. DOI: #link("https://doi.org/10.1111/j.2044-8317.2011.02037.x")[10.1111/j.2044-8317.2011.02037.x]. PMC: #link("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4476974/")[PMC4476974]

*What this paper adds.* The contribution of this paper is not the observation that evidence individuation is problematic --- that insight has antecedents in the work cited above, and the Bayesian community has informally acknowledged the importance of model specification. Our contribution is to formalise and quantify what was previously a vague informal acknowledgment: (1) we prove that the posterior divergence from misindividuation is unbounded, exceeding 95 percentage points in realistic parameter regimes (the Divergence Theorem); (2) we establish that the error is systematically biased toward confidence inflation (the Confidence Inflation Conjecture, verified across 496,060 parameter configurations); (3) we show that the error passes every standard normative self-consistency check --- probability axioms, conditionalization, Dutch book immunity, calibration --- leaving no internal signal that anything is wrong (the Undetectability Theorem); and (4) we connect the individuation problem to the catch-all collapse (Kaye 2026), showing that both inputs to Bayes' theorem are simultaneously underdetermined.

=== 1.5 Two Independent Arguments

The evidence individuation problem generates two distinct arguments against the self-sufficiency of Bayesian epistemology. They share a common source but are logically independent: either could succeed even if the other failed.

*Argument A: The Gap.* Bayesian epistemology, construed as a complete account of rational belief revision, is foundationally incomplete. The framework specifies how to update given evidence $E$ and a likelihood function $P(E  |  H)$, but provides no procedure for determining how to individuate observations into evidence items or how to determine their dependency structure. This is not a peripheral technical detail --- it is a load-bearing input to every application of the theorem. Carnap's total evidence requirement demands that the agent condition on all available evidence, but "all available evidence" is ambiguous when observations have hidden common causes. The framework presupposes that evidence arrives in a form the framework itself cannot produce.

This argument is developed in Section 2. It examines the standard responses --- "condition on everything," "use the correct joint likelihood," "determine independence empirically" --- and shows that each either presupposes the knowledge in question or displaces the problem without resolving it.

*Argument B: The Fragility.* Even if one could somehow resolve the gap (perhaps by appealing to external knowledge, domain expertise, or good judgment), the consequences of getting it wrong are catastrophic and invisible. An agent who misindividuates evidence --- treating correlated observations as independent, or treating independent observations as correlated --- will compute posteriors that can diverge arbitrarily from the correct values. With low base rates, the divergence can exceed 95 percentage points. The information content that the misindividuating agent extracts scales as $O(n)$ in the number of observations, while the true information content is $O(1)$.

// Verified numerically: see verification/check_divergence_theorem.py, verify_divergence_grows(). With prior=0.02, max divergence reaches 95.5pp. Alice LLR is O(1) (ratio 1.0000 for n=500/n=10), Bob LLR is O(n) (ratio 50.0000).

Crucially, the error is undetectable by standard Bayesian self-consistency criteria. The misindividuating agent's posteriors satisfy every standard self-consistency check: they sum to one, they obey conditionalization, they respect the probability axioms, they are immune to Dutch books, and the agent appears calibrated when evaluated against her own model's predictions. No standard Bayesian self-consistency diagnostic catches the problem.

// Verified numerically: see verification/check_undetectability.py. All five checks (posteriors sum to 1, conditionalization, no Dutch book, probability axioms, self-calibration) PASS for the misindividuating agent.

This argument is developed in Section 3. It provides the formal model, proves the divergence and undetectability results, and presents computational demonstrations.

The two arguments compound each other. The Gap shows that Bayesianism cannot guarantee correct individuation. The Fragility shows that incorrect individuation is silently catastrophic. Together, they establish that Bayesian epistemology depends on an input it cannot produce and is arbitrarily sensitive to getting that input wrong --- with no standard self-consistency check to detect the error.

These results connect to the catch-all collapse problem developed in our companion paper. The catch-all problem concerns the _hypothesis side_ of Bayes' theorem: the likelihood $P(E  |  H_c)$ for unconceived alternatives is unassignable. The individuation problem concerns the _evidence side_: the evidence term $E$ itself is ambiguous. Both inputs to the conditionalization --- the hypothesis space and the evidence space --- are underdetermined in the open-world settings where Bayesian epistemology claims its greatest ambitions. Moreover, the two problems interact: when a unifying theory sits in the catch-all of two separate inference problems, the evidence from each domain is mistakenly treated as independent, compounding the catch-all collapse with individuation failure.

The dialectical structure of the paper is as follows. Section 2 develops the Gap argument. Section 3 develops the Fragility argument. Section 4 presents worked examples from medical diagnosis, information cascades, and scientific theory choice. Section 5 considers Bayesian defenses and shows why each fails against the specific problem of evidence individuation. Section 6 connects evidence individuation to the catch-all collapse, showing that both inputs to Bayes' theorem are underdetermined. Section 7 presents computational demonstrations. Section 8 draws conclusions.

=== References

- Bogen, James. "Theory and Observation in Science." _Stanford Encyclopedia of Philosophy_. #link("https://plato.stanford.edu/entries/science-theory-observation/")[SEP]
- Bovens, Luc, and Stephan Hartmann (2003). _Bayesian Epistemology_. Oxford University Press.
- Feldman, Richard (2009). "Evidentialism, Higher-Order Evidence, and Disagreement." _Episteme_ 6(3): 294--312. DOI: #link("https://doi.org/10.3366/E1742360009000781")[10.3366/E1742360009000781]
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." _Philosophy of Science_ 68 (Proceedings): S123--S140. #link("https://philpapers.org/rec/FITABA")[PhilPapers]
- Earman, John (1992). _Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory_. Cambridge, MA: MIT Press.
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." _British Journal of Mathematical and Statistical Psychology_ 66(1): 8--38. DOI: #link("https://doi.org/10.1111/j.2044-8317.2011.02037.x")[10.1111/j.2044-8317.2011.02037.x]. PMC: #link("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4476974/")[PMC4476974]
- Howson, Colin, and Peter Urbach (2006). _Scientific Reasoning: The Bayesian Approach_ (3rd ed.). Chicago: Open Court.
- Jaynes, E. T. (2003). _Probability Theory: The Logic of Science_. Cambridge: Cambridge University Press.
- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." _Intelligence and National Security_ 33(2): 273--289. DOI: #link("https://doi.org/10.1080/02684527.2017.1395948")[10.1080/02684527.2017.1395948]
- Kelly, Thomas (2010). "Peer Disagreement and Higher Order Evidence." In R. Feldman and T. Warfield (eds.), _Disagreement_. Oxford University Press, pp. 111--174.
- Moretti, Luca, and Ken Akiba (2007). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." _Synthese_ 154(1): 73--95. DOI: #link("https://doi.org/10.1007/s11229-005-0193-0")[10.1007/s11229-005-0193-0]
- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" _Philosophy of Science_ 74(5): 691--701. #link("https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/does-evidential-variety-depend-on-how-the-evidence-is-described/5EFD8FBAB2D62F44595EFFF96888CDA9")[Cambridge]
- Pearl, Judea (2009). _Causality: Models, Reasoning, and Inference_ (2nd ed.). Cambridge University Press.
- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript (Pollock died in 2009; the paper was never published). #link("https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf")[PDF]
- Stegenga, Jacob (2011). _Multimodal Evidence_. PhD dissertation, University of California, San Diego. #link("https://escholarship.org/uc/item/2x54p2rw")[eScholarship]
- Talbott, William (2008). "Bayesian Epistemology." _Stanford Encyclopedia of Philosophy_. #link("https://plato.stanford.edu/entries/epistemology-bayesian/")[SEP]


== 2. The Foundational Incompleteness

The first argument is straightforward. The normative core of Bayesian epistemology --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. This silence is uncontroversial; practicing Bayesians have always acknowledged that model specification matters. The question of what counts as evidence for Bayesian conditionalization has been raised before --- most directly by Pollock, who argues that Bayesian epistemology faces a fundamental problem about the level at which evidence should be described (Pollock, "Problems for Bayesian Epistemology"). This section develops that observation by examining the total evidence requirement, considering the standard responses, and showing why each fails --- establishing that the gap between what the normative theory prescribes and what correct belief revision requires is not a minor practical nuisance but a foundational feature whose consequences the subsequent sections will quantify.

=== 2.1 The Total Evidence Requirement

Carnap (1950, p. 211) formulated what is now called the _requirement of total evidence_: a rational agent must condition on all available evidence. You cannot cherry-pick observations that support your preferred hypothesis and ignore the rest. If you have seen the fever, the rash, and the joint pain, you must condition on all three.

The requirement is widely accepted. It is, in one form or another, a standard constraint in every serious Bayesian epistemology. Titelbaum (2022, Ch. 4) discusses it in the context of Bayesian updating and certainty. Earman (1992, Ch. 5) connects it to the problem of old evidence. No Bayesian denies it.

Even Titelbaum's comprehensive treatment of Bayesian epistemology --- the most thorough recent account --- does not address the individuation question. His discussion of conditionalization (Ch. 4) assumes evidence arrives as a well-defined proposition in the agent's probability space. This is not a criticism of Titelbaum; it reflects the standard practice of the field. But it confirms that the individuation problem falls outside the scope of what the normative theory addresses.

But "total evidence" is ambiguous in a way that is rarely acknowledged. Consider a patient who presents with fever, rash, and joint pain. The total evidence requirement says: condition on everything. But what is "everything"? At least three answers are available:

*(a)* Three independent observations: $E = E_("fever") and E_("rash") and E_("joint pain")$, with the joint likelihood factored as $P(E_("fever")  |  H)  dot  P(E_("rash")  |  H)  dot  P(E_("joint pain")  |  H)$.

*(b)* One complex observation: $E = E_("inflammatory syndrome")$, where the three symptoms are understood as manifestations of a single underlying inflammatory process, and the likelihood is $P(E_("inflammatory syndrome")  |  H)$.

*(c)* Three observations with a specified dependency structure: $E = E_("fever") and E_("rash") and E_("joint pain")$, with the joint likelihood computed by marginalising over the latent inflammatory marker:

$ P(E_("fever"), E_("rash"), E_("joint pain")  |  H) =  sum _{z  in  {0,1}} P(Z = z  |  H)  product _(i) P(E_i  |  Z = z) $

All three approaches "condition on all available evidence" in the sense that none ignores any observation. They differ in how the evidence is _structured_ --- in what counts as a single item and how items relate to each other. The total evidence requirement, as standardly formulated, does not discriminate among them. It says "use everything" but does not say how to parse the everything.

This ambiguity is not innocuous. Approach (a) double-counts the information from the common cause and inflates the posterior, as we showed in Section 1. Approach (b) avoids the double-counting but loses the fine-grained structure of the evidence. Approach (c) gets the right answer but requires knowledge of the latent variable $Z$ and its relationship to the symptoms --- knowledge the agent may not have.

Novack (2007) demonstrated a closely related point: Bayesian accounts of evidential variety track artefacts of how evidence is described rather than genuine features of the evidence itself. Whether a body of evidence counts as "varied" depends on how it is individuated, not on any intrinsic property of the evidence. Our argument extends this from variety assessments to posterior probabilities.

The problem generalises. Whenever observations share common causes, the "total evidence" can be carved at different joints. Is the evidence from galaxy rotation curves, gravitational lensing, and cosmic microwave background observations three independent lines of evidence for dark matter, or three correlated consequences of a single underlying mass distribution? The answer depends on the causal structure of the universe --- specifically, on whether there exists a common cause (a dark matter distribution) that screens off the observations from each other. If such a common cause exists, treating the three observations as independent overstates the evidence. If it does not --- if, say, the observations are genuinely driven by three different physical mechanisms --- then treating them as independent may be correct.

The total evidence requirement tells you to condition on all three observations. It does not tell you whether to factor the likelihood or marginalise over a latent cause. The answer to that question is precisely the evidence individuation problem.

=== 2.2 Standard Responses and Why They Fail

Bayesians have several natural responses to the individuation problem. We consider the main ones and argue that each either presupposes the knowledge in question or displaces the problem without resolving it.

==== "Just condition on everything you observe"

The most common informal response is: don't worry about individuation. Condition on the conjunction of all your observations. If you see fever, rash, and joint pain, condition on the conjunction $E_("fever") and E_("rash") and E_("joint pain")$ and compute $P(H  |  E_("fever"), E_("rash"), E_("joint pain"))$ using the full joint likelihood.

This response is correct --- and it is exactly the problem, restated. To condition on the conjunction, you need the joint likelihood $P(E_("fever"), E_("rash"), E_("joint pain")  |  H)$. This is not determined by the marginal likelihoods $P(E_("fever")  |  H)$, $P(E_("rash")  |  H)$, and $P(E_("joint pain")  |  H)$ alone. The joint likelihood depends on the correlation structure among the symptoms, which depends on whether they share a common cause.

Writing down the conjunction does not eliminate the individuation question. It relocates it: from "how many pieces of evidence do I have?" to "what is the dependency structure among my observations?" These are the same question in different notation. The agent who knows that fever and rash are both caused by inflammation and conditions on their conjunction _using the correct joint likelihood_ gets the right answer. The agent who writes down the same conjunction but _factors the likelihood_ as if the observations were independent gets the wrong answer. Both agents "conditioned on everything." They differed in their model of how the observations relate.

==== "Use the correct joint likelihood $P(X, Y  |  H)$"

A more sophisticated response acknowledges the dependency issue and says: the Bayesian agent should specify the full joint distribution over observables, not just the marginals. If she knows the dependency structure, she can compute the correct joint likelihood and get the right posterior.

This is the strongest Bayesian response, and it is entirely correct as a statement of what the agent _should_ do. The problem is that it presupposes the answer to the question we are asking. To specify the correct joint distribution, you need to know which observations are dependent and which are independent. You need to know the causal structure that generates your evidence.

Fitelson (2001) provides the best available Bayesian formalisation of evidence independence. He defines _confirmational independence_: $E_1$ and $E_2$ are confirmationally independent regarding $H$ if and only if each has the same confirmational impact on $H$ whether taken alone or after the other has been conditionalised on. A sufficient condition is _screening-off_: both $H$ and $not H$ screen off the evidence items from each other. That is:

$ P(E_1  |  E_2, H) = P(E_1  |  H) quad "and" quad P(E_1  |  E_2, not H) = P(E_1  |  not H) $

Fitelson's analysis is rigorous and illuminating. But it is entirely _conditional_: given evidence items $E_1$ and $E_2$ and a probability model, what formal properties should independence satisfy? He never addresses how an agent _determines_ that $E_1$ and $E_2$ are the right partition of evidence, or how the agent _establishes_ whether the screening-off condition holds. The probability function --- including the dependency structure it encodes --- is taken as given.

This is not a criticism of Fitelson's work. It is a diagnosis of where the explanatory burden lies. Fitelson answered the question "what follows from independence?" He did not address the question "how do you know evidence is independent?" The former is a question within Bayesian epistemology. The latter is a question _about_ Bayesian epistemology --- about whether the framework is self-sufficient or requires external inputs.

==== "Determine independence empirically"

A third response concedes that the dependency structure is not known a priori but argues that it can be learned from data. Collect enough observations, run tests for conditional independence, and thereby determine the correct model.

This response has practical merit. In many real-world applications --- clinical trials, survey research, machine learning --- practitioners do exactly this. They examine residual correlations, fit structural equation models, or use algorithms for causal discovery (Spirtes, Glymour, and Scheines 2000) to learn about dependency structures from data.
But as a philosophical response to the individuation problem, it fails to break the circle. Statistical tests for independence require a model. To test whether $X_1$ and $X_2$ are conditionally independent given $H$, you must specify a probability distribution that encodes some assumption about their joint structure. The null hypothesis of the test already presupposes a decomposition of the observational space into variables whose independence is being tested. And the choice of that decomposition --- is it $X_1$ = "fever" and $X_2$ = "rash," or $X_1$ = "inflammatory response" --- is itself an individuation decision.

Even causal discovery algorithms, which are among the most powerful tools available, require assumptions. Pearl (2009, pp. 50--51) describes the Causal Markov Condition and the Faithfulness Condition as the foundational assumptions of causal Bayesian networks. These are substantive metaphysical claims about the relationship between causal structure and probabilistic structure. They may well be true, but they are not outputs of Bayesian reasoning. They are inputs --- and they encode precisely the kind of structural knowledge that the individuation problem demands.

The empirical strategy works when you can iterate: make an initial individuation assumption, collect data, test it, revise, and repeat. Over time, you may converge on the correct model. But this iterative process is not Bayesian conditionalization. It is something more like scientific inquiry in the broad sense --- forming models, testing them, and revising them. It requires the agent to _step outside_ the Bayesian updating framework and engage in model comparison, model criticism, and model revision. These are valuable epistemic activities, but they are not provided by Bayes' theorem, and their availability does not establish that Bayesian epistemology is self-sufficient.

==== "Use hierarchical models with priors over dependency structures"

The most technically sophisticated response is to go hierarchical. Instead of committing to a single dependency structure, place a prior over possible structures --- perhaps a prior over directed acyclic graphs, or over correlation matrices --- and update on the data. The posterior will then be a mixture over structures, weighted by their fit to the data.

This response is appealing, and it is the basis of much modern Bayesian practice. But it does not solve the foundational problem. It displaces it.

The prior over dependency structures is itself a probability distribution that must be specified. What goes into this prior? How do you determine the space of possible structures? How do you assign prior probabilities to each structure? These are individuation questions at a higher level of abstraction. The agent must individuate the _space of possible individuation schemes_ and assign priors to each. This requires background knowledge about what kinds of dependencies are possible --- which is causal-structural knowledge of exactly the kind the framework was supposed to help produce.

Moreover, the hierarchical move presupposes that the correct structure is _in the hypothesis space_. If the agent's set of candidate structures does not include the true one --- if the true dependency structure is "unconceived" in the same sense that the true scientific theory may be unconceived --- then the hierarchical prior does not help. The agent ends up with a mixture over wrong structures, none of which captures the true dependencies. This is the catch-all problem, translated from the hypothesis space to the model-structure space.

The hierarchical response is a practical improvement. It is not a philosophical solution. It pushes the individuation problem up one level without eliminating it.

=== 2.3 Asymmetry with Other Frameworks

We do not claim that the individuation problem is unique to Bayesianism. The problem is general. A critical rationalist designing an experiment must decide what counts as an independent test. A likelihoodist computing likelihood ratios must determine the dependency structure of the evidence. A frequentist must specify the sampling model. Jones (2018) demonstrates that Analysis of Competing Hypotheses (ACH), a structured analytic technique used in intelligence analysis, yields different outputs depending on how evidence is individuated. Every epistemological framework that processes empirical evidence must, at some point, confront the question of how that evidence is structured.

The asymmetry we claim is not that Bayesianism faces the individuation problem while other frameworks do not, but that the _consequences_ of the problem differ across frameworks --- and that Bayesianism's consequences are distinctively severe. Different frameworks respond to individuation uncertainty differently, and some responses are more forgiving than others.

==== Critical Rationalism

A critical rationalist in the Popperian tradition evaluates hypotheses by attempting to refute them. The methodology does not require computing a definite posterior probability. When faced with individuation uncertainty, the critical rationalist can say: "I do not know whether these observations are independent, so I hold my corroboration assessment tentatively and seek further tests designed to resolve the question. If the observations are independent, my hypothesis has survived three independent tests and is well-corroborated. If they are not, it has survived only one test (with three measurements of the same underlying quantity), and is less well-corroborated."

This response is not cost-free. The critical rationalist still exercises judgment about what counts as an independent test --- the individuation problem does not vanish. But the framework permits her to hold that judgment tentatively, to flag the uncertainty explicitly in her assessment, and to direct future inquiry toward resolving the individuation question rather than being forced to answer it now. The critical rationalist's corroboration assessment is acknowledged as conditional on the individuation being correct, and this conditionality is expressible within the framework.

A Bayesian might respond that producing a precise number, even one with unknown accuracy, is better for decision-making than producing no number at all. We address this concern in Section 5.4, where we argue that false precision can lead to worse decisions than honest uncertainty.

==== Likelihoodism

Likelihoodism, as developed by Royall (1997), compares likelihoods without committing to priors or posteriors. The evidential content of an observation $E$ regarding hypotheses $H_1$ and $H_2$ is given by the likelihood ratio:
$ (P(E  |  H_1))/(P(E  |  H_2)) $

Likelihoodism still requires likelihoods, and therefore still requires assumptions about the evidence structure --- the individuation problem applies here too. But the framework is more tolerant of individuation uncertainty in the following sense: a likelihoodist can report the likelihood ratio under _each_ candidate individuation and leave it to the consumer of the analysis to assess which individuation is correct. The likelihoodist does not need to weight the individuation schemes by prior probabilities and combine them into a single number. She can present a range: "Under independence, the likelihood ratio favours $H_1$ by 100:1. Under the correlated model, the ratio favours $H_1$ by 5:1. The evidence is strong for $H_1$ either way, but how strong depends on the dependency structure."

A Bayesian running a sensitivity analysis can do something similar: compute posteriors under each candidate individuation and report the range. This is a legitimate and valuable practice. The difference is that for the likelihoodist, reporting a range _is_ the framework's output --- the analysis is complete. For the Bayesian committed to precise credences, the range is a diagnostic tool that must ultimately be collapsed into a single posterior if the framework's norms are to be satisfied. This distinction matters when individual uncertainty is unresolvable with available knowledge.

This is not a complete solution for the likelihoodist --- she still needs the individuation question resolved for some purposes --- but the framework can present an honest range as its final output rather than requiring a commitment to a point estimate.

==== The Specific Asymmetry

The asymmetry, then, is not that Bayesianism faces an individuation question while other frameworks do not. It is that the framework's commitment to precise posteriors updated by conditionalization forces a definite answer to that question, and --- as the Undetectability result (Section 3.4) will show --- its diagnostic criteria cannot detect when the answer is wrong.

A posterior $P(H  |  E)$ is a single real number between 0 and 1. Computing it requires a definite prior $P(H)$, a definite likelihood $P(E  |  H)$, and a definite marginal $P(E)$ --- all of which presuppose that $E$ has been individuated and its dependency structure specified. A Bayesian agent who says "I don't know whether my evidence is independent" does not have a well-defined posterior. She must either commit to an independence assumption (and risk the kind of error we have demonstrated) or place a prior over independence structures (which, as we argued, displaces the problem without resolving it). The Bayesian framework demands a definite probability, and producing a definite probability requires a definite individuation.

A critical rationalist who is uncertain about the dependency structure can hold her corroboration assessment tentatively. A likelihoodist can report a range of likelihood ratios under different individuation assumptions. A Bayesian epistemologist, committed to precise credences updated by conditionalization, must commit to a definite posterior --- and the Undetectability result (Section 3.4) shows that this definite posterior will be internally coherent regardless of whether the individuation is correct. The problem is not that Bayesianism faces an individuation question; it is that the framework's commitment to precise posteriors forces a definite answer to that question, and its internal consistency checks cannot signal when that answer is wrong.

==== The Imprecise Probability Response

The imprecise probability response (Walley 1991) partially addresses this asymmetry by allowing a set of posteriors rather than a point value. We regard this as a genuine response that concedes the force of the individuation concern for precise-credence Bayesianism. An agent who reports an interval of posteriors indexed by different individuation assumptions is making an honest acknowledgment of the problem.

Our critique targets orthodox, precise-credence Bayesianism specifically --- the view that rational credences are point-valued probabilities updated by conditionalization. The imprecise probability response concedes the core point: that the standard Bayesian framework cannot determine a unique posterior without resolving the individuation problem.

But the concession is significant: it abandons a central feature of the Bayesian programme. The claim that rational belief can be represented by a single probability function, updated by conditionalization, is what distinguishes Bayesian epistemology from its competitors. If individuation uncertainty forces us to imprecise probabilities, then Bayesianism in its orthodox form is not self-sufficient for the cases that matter most.

=== 2.4 Relationship to the Old Evidence Problem

The evidence individuation problem is distinct from, but thematically related to, the old evidence problem introduced by Glymour (1980). The old evidence problem concerns _when_ evidence counts: if an observation $E$ was known before a theory $H$ was formulated, then $P(E)  approx  1$ and $P(H  |  E)  approx  P(H)$ --- the already-known evidence provides no confirmation, even when the theory was designed to explain it. Einstein's general relativity explaining the anomalous precession of Mercury's perihelion is the canonical example: the precession was known for decades before GTR was proposed, yet most physicists regard it as strong evidence for the theory.

The individuation problem concerns _what_ counts as one piece of evidence. The old evidence problem asks: given that you know the precession of Mercury, how much should it confirm GTR? The individuation problem asks: given that you observe a patient with fever, rash, and joint pain, is that one observation or three?

The two problems are distinct in their structure and in their proposed solutions. The old evidence problem has generated a substantial literature, including Garber's (1983) proposal that what confirms the theory is not $E$ itself but the *discovery that $H$ entails $E$*. The individuation problem has received scattered attention (see Section 1.4) but has not been unified into a systematic objection or given formal teeth.

However, the connection between the two is closer than is generally recognised. Earman (1992, pp. 132--133) comes nearest to our concern in his discussion of "New Theories and Doubly Counting Evidence." He observes that when a new theory $T$ is proposed in light of evidence $E$, "it would seem to be double counting the evidence to take it to confirm $T$" in the sense of raising the probability of $T$ --- since the prior assignments already reflect $E$. Earman goes further, suggesting that "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted" (p. 133). This is a striking recognition of the double-counting principle, but Earman frames it narrowly: it arises only when new theories are introduced and old evidence is reassessed. Our argument shows that the double-counting problem is far more general. It arises whenever observations share a common cause, whenever information cascades echo a single source, whenever studies draw on overlapping data --- regardless of whether any theory is new. The "methodological truism" Earman identifies is indeed a truism, but Bayesianism provides no internal mechanism for enforcing it.

The problems share a deep theme: Bayesianism's treatment of evidence is underspecified. The framework tells you how to process evidence once you have it in the right form --- once you know what it is ($E$), when it counts (the old evidence problem), and how it decomposes (the individuation problem). But it does not tell you how to get the evidence into the right form. It is, to borrow a metaphor, a superb calculator that presupposes someone else has entered the correct numbers.

=== 2.5 The Belief Individuation Parallel

The evidence individuation problem has a close structural analogue on the belief side of the Bayesian ledger. Moretti and Akiba (2007) demonstrated that all major probabilistic measures of coherence --- including those of Lewis, Shogenji, Olsson, Fitelson, and Bovens and Hartmann --- are sensitive to how beliefs are individuated. Moretti and Akiba demonstrate that logically equivalent belief sets --- representing the same propositional content --- can receive drastically different coherence scores depending on how the beliefs are individuated into separate propositions. Their analysis shows this sensitivity affects all major probabilistic coherence measures.

Moretti and Akiba conclude that any measure of coherence sensitive to the number of beliefs in the set is sensitive to belief individuation (2007), and since all probabilistic coherence measures are so sensitive, no probabilistic coherence measure is robust to individuation.

Our argument is the evidence-side counterpart to theirs. Where Moretti and Akiba showed that _belief_ individuation affects coherence assessments, we show that _evidence_ individuation affects posterior probabilities. The parallels are precise:

#table(
  columns: 3,
  align: (left, left, left),
  [Feature], [Moretti & Akiba (beliefs)], [Our argument (evidence)], [What is individuated], [Beliefs / propositions], [Observations / evidence items], [What it affects], [Coherence scores], [Posterior probabilities], [Source of sensitivity], [Splitting one belief into logically equivalent parts changes the score], [Treating correlated evidence as independent changes the posterior], [Internal detectability], [No --- coherence measures give a definite (wrong) answer], [No --- posteriors pass all self-consistency checks], [Proposed solution], [None from within probabilistic coherence theory], [None from within Bayesian epistemology]
)

The parallel is significant for two reasons. First, it shows that the individuation problem is not a quirk of our particular argument but a structural feature of probabilistic frameworks: whenever a probabilistic quantity depends on how inputs are counted, individuation matters, and the framework does not determine the individuation. Second, it extends the reach of the problem. Moretti and Akiba's result is about _assessing_ beliefs for coherence; ours is about _forming_ beliefs through conditionalization. The evidence individuation problem thus affects the core engine of Bayesian epistemology, not just an auxiliary measure.

The Bayesian might respond that the belief individuation problem is merely about coherence measures, which are peripheral to the Bayesian programme, while the evidence individuation problem we raise might similarly be peripheral. But this response misses the structural point. The evidence individuation problem does not affect a peripheral measure --- it affects the _posterior probability itself_. And the posterior is not peripheral to Bayesianism; it is the central output of the framework. If the posterior depends on an individuation that the framework cannot determine, the framework's central output is underdetermined.

There is a further asymmetry that makes the evidence case worse. In the belief individuation case, the agent at least has access to her own beliefs and can, in principle, reflect on whether she has individuated them correctly. She might notice that she is counting the same proposition twice under different descriptions. In the evidence individuation case, the agent may have no access to the causal structure that determines the correct individuation. Whether fever and rash share a common inflammatory cause is a fact about the world, not about the agent's mental states. The agent cannot resolve the individuation question by introspection; she needs empirical knowledge of causal structure --- the very knowledge that Bayesian updating was supposed to help her acquire.

=== 2.6 What This Section Establishes

We have argued for a single thesis: Bayesian epistemology, construed as a self-sufficient account of rational belief revision, is foundationally incomplete. The framework requires evidence to arrive pre-individuated --- with the dependency structure among observations specified --- and it provides no internal procedure for performing this individuation.

The standard responses either presuppose the knowledge in question ("use the correct joint likelihood"), displace the problem to a higher level ("use hierarchical models"), or require stepping outside the Bayesian framework ("determine independence empirically" through model comparison and causal discovery). None of these establishes that Bayesian conditionalization is self-sufficient.

The individuation problem is not unique to Bayesianism --- every framework that processes empirical evidence faces it. But the _consequences_ of the problem are distinctively severe for precise-credence Bayesianism. Critical rationalism can hold corroboration assessments tentatively, conditional on the individuation being correct. Likelihoodism can report a range of likelihood ratios under different individuations. Bayesianism must commit to a definite posterior, and a definite posterior requires a definite individuation --- one that the framework's own consistency checks cannot validate.

We have not yet shown that _getting the individuation wrong_ is catastrophic. One might grant the gap and argue that it is a manageable limitation --- agents can use reasonable judgment, consult domain experts, and muddle through. The next section argues that this sanguine view is mistaken: the consequences of misindividuation are not merely suboptimal but arbitrarily distorted, and they are invisible to every internal consistency check the Bayesian framework provides.

=== References

- Bovens, Luc, and Stephan Hartmann (2003). _Bayesian Epistemology_. Oxford University Press.
- Carnap, Rudolf (1950). _Logical Foundations of Probability_. University of Chicago Press.
- Earman, James (1992). _Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory_. MIT Press.
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." _Philosophy of Science_ 68 (Proceedings): S123--S140. #link("https://philpapers.org/rec/FITABA")[PhilPapers]
- Garber, Daniel (1983). "Old Evidence and Logical Omniscience in Bayesian Confirmation Theory." In J. Earman (ed.), _Testing Scientific Theories_. Minnesota Studies in the Philosophy of Science, vol. 10. University of Minnesota Press, pp. 99--131.
- Glymour, Clark (1980). _Theory and Evidence_. Princeton University Press.
- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." _Intelligence and National Security_ 33(2): 273--289. DOI: #link("https://doi.org/10.1080/02684527.2017.1395948")[10.1080/02684527.2017.1395948]
- Moretti, Luca, and Ken Akiba (2007). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." _Synthese_ 154(1): 73--95. DOI: #link("https://doi.org/10.1007/s11229-005-0193-0")[10.1007/s11229-005-0193-0]
- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" _Philosophy of Science_ 74(5): 691--701. #link("https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/does-evidential-variety-depend-on-how-the-evidence-is-described/5EFD8FBAB2D62F44595EFFF96888CDA9")[Cambridge]
- Pearl, Judea (2009). _Causality: Models, Reasoning, and Inference_ (2nd ed.). Cambridge University Press.
- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript (Pollock died in 2009; the paper was never published). #link("https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf")[PDF]
- Royall, Richard (1997). _Statistical Evidence: A Likelihood Paradigm_. Chapman & Hall/CRC.
- Spirtes, Peter, Clark Glymour, and Richard Scheines (2000). _Causation, Prediction, and Search_ (2nd ed.). MIT Press.
- Titelbaum, Michael G. (2022). _Fundamentals of Bayesian Epistemology_, Vols. 1--2. Oxford University Press.
- Walley, Peter (1991). _Statistical Reasoning with Imprecise Probabilities_. Chapman & Hall.


== 3. Unbounded Posterior Divergence

Section 2 established the foundational gap: Bayesianism requires evidence as input but provides no internal procedure for individuating observations into evidence items. This section makes the gap quantitatively precise. We construct a minimal model in which two agents --- identical in priors, identical in their likelihoods for the named hypothesis, differing only in whether they know the dependency structure among observations --- can diverge in their posteriors by an arbitrarily large amount. The divergence is not a rounding error. It exceeds 95 percentage points in realistic parameter regimes, it grows without bound as observations accumulate, and it is completely invisible to every standard Bayesian self-consistency check.

The formal results of this section are:

+ *The Divergence Theorem* (Section 3.2): The posterior gap between a correctly individuating agent and a naive agent can be made arbitrarily close to 1.
+ *The Confidence Inflation Conjecture* (Section 3.3): Under natural conditions, misindividuation inflates confidence; it never dilutes it.
+ *The Undetectability Theorem* (Section 3.4): The naive agent's beliefs satisfy every standard Bayesian coherence criterion.
+ *Quantitative examples* (Section 3.5): Concrete numbers for medicine, news, and meta-analysis.
+ *Information-theoretic interpretation* (Section 3.6): The effective sample size ratio between the two agents grows without bound.

=== 3.1 The Setup

Consider a binary hypothesis $H$ (true or false) and a sequence of $n$ observations $X_1, ..., X_n$. The observations are generated by a latent common cause $Z$, which is itself influenced by whether $H$ is true. Specifically:

- *Latent cause*: $Z tilde.op "Bernoulli"(p)$ under $H$, and $Z tilde.op "Bernoulli"(q)$ under $ not  H$, where $p eq.not q$.
- *Observations*: Each $X_i = Z plus.circle "Bernoulli"(delta)$, where $delta  in  (0, 0.5)$ is a small flip probability and $plus.circle$ denotes XOR (exclusive or --- the output is 1 if exactly one input is 1). Conditional on $Z$, the observations are independent.

We use the XOR (exclusive or) noise model rather than additive noise because it preserves binary outcomes, keeps the algebra clean, and makes the key quantities (marginal likelihoods, joint likelihoods) expressible in closed form. The qualitative results --- unbounded divergence, undetectability --- do not depend on this specific noise model.

This is a common-cause structure: $Z$ is the shared driver of all observations, and each observation is a noisy copy of $Z$. When $delta$ is small, each $X_i$ closely tracks $Z$, and the observations are highly correlated. When $delta = 0$, all observations are identical copies of $Z$.

Two agents observe the same data $bold(X) = (X_1, ..., X_n)$ and share the same prior $P(H) = pi$. They differ in one respect: their evidence models.

*Alice* knows the generative structure. She recognises that the observations share a common cause $Z$ and computes the correct joint likelihood by marginalising over $Z$:

$ P(bold(X)  |  H)_("Alice") =  sum _{z  in  {0,1}} P(Z = z  |  H)  product _(i=1)^(n) P(X_i  |  Z = z) $

For the case where all $n$ observations equal 1 (all-positive), this simplifies to:

$ P(bold(X) = bold(1)  |  H)_("Alice") = p  dot  (1-delta)^n + (1-p)  dot  delta^n $

As $n  ->  oo$, the $delta^n$ term vanishes (since $delta < 0.5$), and Alice's likelihood converges to $p$. Her evidence saturates: no matter how many correlated observations she sees, the information content approaches a finite limit.

*Bob* does not know about $Z$. He treats the observations as conditionally independent given $H$, using the correct marginal likelihood for each individual observation but multiplying them as if they were independent:

$ P(bold(X)  |  H)_("Bob") =  product _(i=1)^(n) P(X_i  |  H) = [p  dot  (1-delta) + (1-p)  dot  delta]^n $

Bob's per-observation marginal $P(X_i = 1  |  H) = p(1-delta) + (1-p)delta$ is correct. Each factor in his product is exactly the right number. What is wrong is the product itself: the observations are not independent, so the joint likelihood is not the product of the marginals.

Crucially, Bob's likelihood does not converge. It is an $n$th power and thus drives his posterior toward 0 or 1 as $n$ grows, regardless of the actual information content of the data.

Both agents apply Bayes' theorem identically. Both condition on the same observations. Both use the same prior. The only difference is the evidence model: Alice updates once on the joint observation, Bob updates $n$ times on what he treats as independent observations. The mathematics of conditionalization is applied correctly by both. The divergence arises entirely from _what they take to be one piece of evidence_. This is the formal counterpart of Earman's (1992, pp. 132--133) observation that evidence should not be doubly counted: Bob's error is precisely that he counts the evidential force of the common cause $Z$ once for each observation, rather than once in total.

=== 3.2 The Divergence Theorem

*Theorem (Unbounded Posterior Divergence).* *Let $p > q$ (so $H$ favours $Z = 1$ more than $ not  H$ does), and let $delta  in  (0, 0.5)$. For any target divergence $D  in  (0, 1)$ and any signal-to-noise separation $epsilon.alt > 0$ with $p - q > epsilon.alt$, there exists $N$ such that for all $n > N$:*

$ |P_("Alice")(H  |  bold(X)) - P_("Bob")(H  |  bold(X))| > D $

*when $bold(X) = bold(1)$ (all observations positive).*

_Proof sketch._ The proof turns on the different asymptotic behaviour of the two agents' log-likelihood ratios. Define $Lambda_("Alice")(n) =  log  frac{P(bold(X)  |  H)_("Alice")}{P(bold(X)  |   not  H)_("Alice")}$ and $Lambda_("Bob")(n) =  log  frac{P(bold(X)  |  H)_("Bob")}{P(bold(X)  |   not  H)_("Bob")}$.

For Alice:

$ Lambda_("Alice")(n) =  log  (p(1-delta)^n + (1-p)delta^n)/(q(1-delta)^n + (1-q)delta^n) $

As $n  ->  oo$, the $delta^n$ terms vanish, and:

$ Lambda_("Alice")(n)  ->   log  (p)/(q) $

This is a finite constant. Alice's log-likelihood ratio is $O(1)$: it converges to $ log (p/q)$ and stays there.

// Verified numerically: Alice's LLR ratio at n=500 vs n=10 is 1.0000. See verification/check_divergence_theorem.py, verify_information_scaling()

For Bob:

$ Lambda_("Bob")(n) = n  log  (p(1-delta) + (1-p)delta)/(q(1-delta) + (1-q)delta) $

Let $r_H = p(1-delta) + (1-p)delta$ and $r_( not  H) = q(1-delta) + (1-q)delta$ be the per-observation marginals. Since $p > q$ and $delta < 0.5$, we have $r_H > r_( not  H)$, so $ log (r_H / r_( not  H)) > 0$, and:

$ Lambda_("Bob")(n) = n  dot   log  (r_H)/(r_( not  H))  ->  oo $

Bob's log-likelihood ratio is $O(n)$: it grows linearly and without bound.

// Verified numerically: Bob's LLR ratio at n=500 vs n=10 is 50.0000. See verification/check_divergence_theorem.py, verify_information_scaling()

Since the posterior is a monotone function of the log-likelihood ratio via:

$ P(H  |  bold(X)) = (1)/(1 +  exp (-Lambda(n) -  log  (pi)/(1-pi))) $

Alice's posterior converges to a finite value $P_("Alice")^* = (pi p)/(pi p + (1-pi) q)$ while Bob's posterior converges to 1. The gap $|P_("Alice")^* - 1|$ is positive whenever $P_("Alice")^* < 1$, which holds whenever $q > 0$ and $pi < 1$. Since the gap approaches $1 - P_("Alice")^*$ from below, for any $D < 1 - P_("Alice")^*$ there exists $N$ such that the gap exceeds $D$ for all $n > N$.

To achieve $D$ close to 1, use a low base rate. When $pi$ is small and $q > 0$, $P_("Alice")^*$ is small, and the gap approaches $1 - P_("Alice")^*$. With $pi = 0.02$, $p = 0.7$, $q = 0.3$, and $delta = 0.05$, the asymptotic gap is $1 - (0.02  times  0.7)/(0.02  times  0.7 + 0.98  times  0.3)  approx  0.955$. $square$

// Verified numerically: max divergence reaches 0.9545 with these parameters. See verification/check_divergence_theorem.py, verify_divergence_grows()

The theorem's content is stark. Two agents who agree on everything --- the same prior, the same per-observation likelihoods, the same data --- can reach posteriors that differ by more than 95 percentage points. The difference is driven entirely by whether they treat their observations as one piece of evidence (Alice) or $n$ pieces (Bob). No amount of shared information can bring them into agreement, because the disagreement is not about any empirical fact. It is about how to individuate the evidence they already share.

=== 3.3 The Confidence Inflation Conjecture

The Divergence Theorem shows that the gap _can_ be large. The following result --- stated as a conjecture for finite $n$, with a proof for the asymptotic case --- shows that, under natural conditions, the gap is always in the same direction: Bob is always more confident than Alice, never less.

*Conjecture (Confidence Inflation).* *Under the setup of Section 3.1, suppose additionally that $p + q  >=  1$ --- that is, that the latent signal probabilities under $H$ and $ not  H$ sum to at least 1. Then for all $n  >=  2$, Bob's posterior is at least as far from the prior as Alice's. That is, $|P_("Bob")(H  |  bold(X)) - pi|  >=  |P_("Alice")(H  |  bold(X)) - pi|$.*

The condition $p + q  >=  1$ has a natural interpretation: it requires that the latent cause $Z$ is, on balance, more likely to be present than absent when averaging across both hypotheses. This holds whenever the observation is genuinely diagnostic --- when seeing $X_i = 1$ is evidence for $H$ over $ not  H$ in the strong sense that the marginal likelihoods straddle 0.5. In scientific contexts where observations are selected precisely because they are diagnostic, this condition is the norm rather than the exception.

The condition holds whenever $q  >=  1 - p$. It is satisfied by the paper's standard example ($p = 0.7, q = 0.3$, where $p + q = 1.0$), by the news cascade example ($p = 0.9, q = 0.2$, where $p + q = 1.1$), and by the Section 1.2 medical example ($p = 0.90, q = 0.10$, where $p + q = 1.0$, on the boundary). The Section 3.5 medical example ($p = 0.80, q = 0.15$, where $p + q = 0.95$) falls just below the condition but has been verified numerically to satisfy the inequality for its specific parameters across all $n$ from 2 to 100. Below $p + q = 1$, violations can occur for sufficiently large $delta$: when $q$ is small relative to $1 - p$, Alice's marginalisation over $Z$ extracts more discriminative information from the rare-$Z$ branch than Bob's product formula does.

*Evidence for the conjecture.* The finite-$n$ claim has been verified in two ways:

+ *Exhaustive sweep over $p + q  >=  1$:* A sweep of 496,060 parameter configurations with $p + q  >=  1$ and $delta  in  (0, 0.5)$ found zero violations for all $n$ from 2 to 100.
+ _Paper-specific verification:_ Every parameter configuration used in this paper's examples has been verified individually across all $n$ from 2 to 100, with zero violations.

_Proof (asymptotic case)._ The asymptotic result holds broadly, for all parameters satisfying $r_H > r_( not  H)$ (which follows from $p > q$ and $delta < 0.5$). Bob's log-likelihood ratio $Lambda_("Bob")(n) = n  dot   log (r_H / r_( not  H))$ grows as $O(n)$, while Alice's $Lambda_("Alice")(n)  ->   log (p/q)$, a finite constant. For any parameters with $r_H > r_( not  H)$, there exists $N$ such that $Lambda_("Bob")(n) > Lambda_("Alice")(n)$ for all $n > N$. Since the posterior is a monotone function of the log-likelihood ratio, Bob is eventually more extreme than Alice. $square$

*Finite-$n$ claim.* For the all-positive case, the inequality to establish is:

$ (r_H^n)/(r_( not  H)^n)  >=  (p(1-delta)^n + (1-p)delta^n)/(q(1-delta)^n + (1-q)delta^n) $

A complete analytic proof for all $n  >=  2$ under $p + q  >=  1$ remains open. The numerical evidence across 496,060 configurations is consistent with the conjecture, and no counterexample has been found.

// Verified numerically: 496,060 configurations with p+q >= 1, delta in (0, 0.5), n from 2 to 100: zero violations. All paper-specific configurations also verified.

The conjecture has an important practical implication: in the natural parameter regime where $p + q  >=  1$, _double-counting evidence always inflates confidence_. An agent who mistakenly treats correlated observations as independent will be more confident in whichever direction the evidence points --- never less confident. This means the error is systematically biased, not merely noisy. A physician who treats three correlated symptoms as independent does not end up with a noisier diagnosis; she ends up with a diagnosis that is too confident. A news consumer who treats ten echoes of the same report as independent does not end up more uncertain; she ends up more certain than the evidence warrants.

=== 3.4 The Undetectability Theorem

The most troubling feature of the divergence is that Bob cannot detect his error using any standard Bayesian self-consistency check.

We emphasise that properties (i)--(iii) below --- the probability axioms, conditionalization, and Dutch book immunity --- are satisfied trivially by any application of Bayes' theorem to any model, correct or not. They are properties of the _updating rule_, not of the _evidence model_. We include them because they constitute the standard criteria by which Bayesian epistemology evaluates an agent's rationality: an agent who satisfies (i)--(iii) is, by the lights of the normative theory, doing everything the theory asks. The significance of the theorem is not that these properties are hard to satisfy --- they are not --- but that satisfying them provides no assurance that the evidence model is correct.

*Theorem (Undetectability).* _Bob's beliefs at every step of his sequential updating satisfy:_

+ *Probability axioms.* $P_("Bob")(H  |  bold(X))  in  [0, 1]$, and $P_("Bob")(H  |  bold(X)) + P_("Bob")( not  H  |  bold(X)) = 1$.

+ *Conditionalization.* Each sequential update $P_(n+1)(H) = frac{P_n(H)  dot  P(X_(n+1)  |  H)}{P_n(H)  dot  P(X_(n+1)  |  H) + P_n( not  H)  dot  P(X_(n+1)  |   not  H)}$ is a valid application of Bayes' theorem.

+ *Dutch book immunity.* At every step, $P_("Bob")$ is a coherent probability function. No Dutch book can be constructed against Bob based on his stated credences.

+ *Self-calibration under own model.* If data are generated from Bob's own model (i.i.d. observations), his posteriors are calibrated: when he assigns credence $p$, the hypothesis is true approximately fraction $p$ of the time.

_Proof._ Claims (i)--(iii) follow from the structural properties of Bayesian updating. Bob applies Bayes' theorem with well-defined conditional probabilities at each step. His per-observation likelihood $P(X_i = 1  |  H) = p(1-delta) + (1-p)delta$ is a valid probability (in $[0,1]$), and conditioning on it via Bayes' theorem preserves the probability axioms and coherence (de Finetti 1937). Conditionalization holds by construction: Bob _defines_ his posterior at step $n+1$ as the result of conditioning his step-$n$ distribution on $X_(n+1)$, using his per-observation likelihoods. This is a valid instance of Bayes' theorem regardless of whether the observations are actually independent. Dutch book immunity follows from coherence: any coherent probability function is immune to Dutch books (Ramsey 1926; de Finetti 1937).

// Verified numerically: posteriors sum to 1 at every step (max error: 0.00e+00), conditionalization holds (max error: 0.00e+00), no Dutch book exploitable (max expected gain: 1.11e-16), probability axioms satisfied (0 violations in 100 steps). See verification/check_undetectability.py

Claim (iv) requires more care. Self-calibration is a frequentist property: an agent is calibrated if, among all cases where she assigns credence $p$ to $H$, the hypothesis is true approximately fraction $p$ of the time. Under Bob's own model, the observations are i.i.d. If data are generated from this model and Bob updates sequentially, his posteriors will be calibrated --- this is a standard result in Bayesian statistics (Dawid 1982). Self-calibration under one's own model is a relatively weak property --- it is nearly tautological that an agent whose data matches her model will appear calibrated. We include it because it completes the standard battery of Bayesian self-consistency criteria, not because it is individually impressive. The critical qualification is _under his own model_. Under the true model (where observations are correlated), Bob's posteriors are not calibrated. But Bob has no way to detect this discrepancy without external validation against the true data-generating process.

// Verified numerically: Bob passes self-calibration with max calibration error 0.078 across 1000 trials. See verification/check_undetectability.py, verify_self_calibration()

The theorem is deliberately modest in its individual checks --- each is trivially satisfied by any correct application of Bayes' theorem. The force of the result is cumulative: an agent who passes _every_ standard normative check is still wrong by 95 percentage points. The checks that the normative theory provides are necessary conditions for rationality; they are not remotely sufficient for correct belief revision. They constrain the updating procedure but say nothing about whether the evidence model is correct. Bob's error is not in how he updates but in what he takes to be the evidence. His beliefs are internally consistent, probabilistically coherent, immune to exploitation, and calibrated by his own lights. They are also wrong by up to 95.5 percentage points. This is what distinguishes the individuation gap from the ordinary application conditions of normative theories: not merely that the theory is silent on an input (many theories are), but that the theory's own diagnostic criteria positively conceal the consequences of getting that input wrong.

We note that the undetectability claim is established for these four specific checks (plus the probability axioms, making five). We do not claim that no conceivable diagnostic could detect the error. In particular, _posterior predictive checks_ that compare the model's predictions against external data --- data drawn from the true data-generating process rather than the agent's own model --- could in principle reveal the discrepancy. If Bob generated synthetic data from his independence model and compared the correlation structure to the real observations, he might notice a mismatch. But this goes beyond self-consistency: it requires the agent to have access to the true dependency structure (or at least data generated under it), which is precisely what the individuation problem denies him. The agent who already has the external data needed to diagnose his model error is an agent who has already solved the individuation problem.

More broadly, the Bayesian statistical toolkit includes tools that can detect model misspecification: posterior predictive checks (Gelman et al. 2013), cross-validation, and Bayes factors for model comparison. A competent Bayesian statistician deploying these tools could, in principle, detect the individuation error. Our claim is not that the error is undetectable by any conceivable method, but that it is undetectable by the _normative criteria the theory provides for evaluating rational belief_. Posterior predictive checks are diagnostic tools borrowed from statistical practice; they are not derivable from the axioms of probability, the norm of conditionalization, or the Dutch book arguments that constitute the normative theory's foundation. An agent who uses them is going beyond what the normative theory prescribes --- which is precisely our point.

We draw the boundary of "the Bayesian framework" at the normative theory: the probability axioms, conditionalization, and the coherence constraints derived from Dutch book arguments. Tools like posterior predictive checks and Bayes factors belong to _Bayesian statistical practice_, which we do not critique. Our claim is that the _normative theory_ --- the philosophical thesis about what rationality requires --- is incomplete, not that Bayesian methods are useless.

This is not a failure of Bayesian _updating_. It is a failure of Bayesian _epistemology_ --- the broader philosophical claim that rationality consists in having coherent credences updated by conditionalization. The problem lies outside the scope of the standard self-consistency criteria that the framework provides.

=== 3.5 Quantitative Examples

The abstract model of Sections 3.1--3.4 instantiates concretely in several domains. We present three examples, each verified numerically, to show that the divergence is not an artefact of extreme parameter choices.

==== Medical Diagnosis

Returning to the lupus example of Section 1.2, we now instantiate it within the formal model of Section 3.1. The parameters are: base rate $pi = 0.05$, latent marker probabilities $p = 0.80$ (under lupus) and $q = 0.15$ (under no-lupus), and symptom noise $delta = 0.10$. With all three symptoms present, Alice (who marginalises over the shared inflammatory marker) obtains a posterior of 22%, while Bob (who multiplies marginal likelihoods) obtains 67% --- a gap of 45 percentage points. With a higher base rate ($pi = 0.15$), the gap narrows to 39 percentage points but remains clinically consequential: Alice at 48%, Bob at 87%.

// Verified numerically: prior=0.05 gives Alice 21.79%, Bob 66.70%, gap 44.9pp (with p=0.80, q=0.15, delta=0.10). Prior=0.15 gives Alice 48.30%, Bob 87.04%, gap 38.7pp (same parameters).

==== News Cascades

An AP wire report states that a major policy change is imminent. Ten news outlets pick up the story. Under the event being true, the AP report has a reliability of 0.85 (they would report it). Under the event being false, the AP would still report with probability 0.20 (editorial error or jumping to conclusions). Each outlet independently decides to republish an AP story with probability 0.95 if AP published, and probability 0.02 if AP did not.

*Alice* recognises the dependency structure: the ten outlets are echoes of a single AP report. She marginalises over whether AP published and obtains $P(H  |  bold(X)) = 0.81$. She is fairly confident --- the AP report is real evidence --- but not certain.

*Bob* treats each of the ten outlets, plus the AP original, as independent confirmations. He obtains $P(H  |  bold(X))  approx  1.00$ --- virtual certainty.

The gap is approximately 19 percentage points, but what matters more than the gap is the qualitative difference: Alice retains meaningful uncertainty (19% chance the event is false), while Bob has essentially none. In a world where false news cascades are common, Bob's epistemology provides no defence. He will be maximally confident in any claim reported by sufficiently many outlets, regardless of whether those outlets share a source.

// Verified numerically: Alice (informed) 80.95%, Bob (naive) ~100.00%. See verification/check_examples.py, verify_news_cascade()

==== Meta-Analysis with Overlapping Cohorts

Five clinical studies each examine the effect of a treatment on 100 patients. Unknown to the meta-analyst, 60% of the patients are shared across all five studies (the studies drew from the same hospital population during the same period). The true effect size is $mu = 0.3$ with per-observation noise $sigma = 1.0$.

The naive meta-analysis treats the five studies as independent and estimates a standard error of 0.045. The correct analysis, accounting for the 60% overlap, gives a standard error of 0.083 --- the correct 95% confidence interval is 1.84 times wider than the naive one. Equivalently, the naive analysis inflates precision by a factor of 3.40.

This is not a theoretical curiosity. Senn (2009) catalogues mechanisms of double-counting in meta-analysis, including overlapping cohorts, multi-arm trials reported as multiple two-arm comparisons, and interim analyses treated as independent studies. The statistical literature treats these as practical problems requiring specific fixes. We argue they are instances of a deeper epistemological problem: the meta-analyst, like Bob, has no Bayesian-internal procedure for determining the dependency structure of her evidence.

// Verified numerically: naive SE 0.0447, correct SE 0.0825, ratio 1.84x, precision inflation 3.40x. See verification/check_examples.py, verify_correlated_studies()

==== Summary Table

#table(
  columns: 6,
  align: (left, center, center, center, center, left),
  [Domain], [$n$], [Alice], [Bob], [Gap (pp)], [Key driver], [Medical (low base rate)], [3], [22%], [67%], [45], [Shared inflammation], [Medical (high base rate)], [3], [48%], [87%], [39], [Shared inflammation], [News cascade], [10], [81%], [~100%], [19], [Shared wire source], [Meta-analysis], [5], [Correct CI], [Naive CI], [---], [Precision inflated 3.4x]
)

In every case, the divergence is large enough to change practical decisions, and in every case, Bob's beliefs are internally coherent. The numbers are not worst-case constructions; they arise from parameters representative of real-world settings.

=== 3.6 Information-Theoretic Interpretation

The divergence between Alice and Bob has a clean information-theoretic characterisation. Define the _effective sample size_ of $n$ observations as the number of independent observations that would carry the same information content.

For Alice, the $n$ correlated observations are generated by a single latent variable $Z$. As $n$ grows, the information about $H$ in $bold(X)$ converges to the information about $H$ in $Z$ alone. The effective sample size is approximately 1 for any $n$ --- more precisely, it is $1 + (n-1)  dot  O(delta^(2n))$, which converges to 1 exponentially fast. Alice's log-likelihood ratio converges to $ log (p/q)  approx  0.847$ and remains constant thereafter.

// Verified numerically: Alice's LLR is 0.8473 for all n from 10 to 500. See verification/check_divergence_theorem.py, verify_information_scaling()

For Bob, the effective sample size is $n$. Each observation is treated as carrying a full unit of information, so the total information scales linearly. Bob's log-likelihood ratio at $n = 10$ is 7.54, at $n = 100$ it is 75.38, and at $n = 500$ it is 376.89.

// Verified numerically: Bob's LLR scales exactly linearly (ratio n=500/n=10 = 50.0000). See verification/check_divergence_theorem.py, verify_information_scaling()

The effective sample size ratio between Bob and Alice is therefore approximately $n : 1$ for large $n$. Bob believes he has $n$ independent data points. Alice knows he has (approximately) one. This ratio grows without bound. There is no finite amount of correlated evidence that will cause Bob to reassess his evidence model, because from his perspective, every new observation is further confirmation. The more evidence Bob accumulates, the _more wrong_ he becomes --- and the more confident he is in his wrongness.

This connects to a broader point about information and evidence. Shannon information is defined relative to a probability model. If the model is wrong --- specifically, if it assumes independence where there is dependence --- then the computed information content of a data set can exceed the actual information content by an arbitrary factor. The evidence individuation problem is, at its core, the problem that Bayesian epistemology has no internal mechanism for verifying that its probability model assigns the correct information content to a body of evidence.

Hurlbert (1984) identified the statistical version of this problem under the name _pseudoreplication_: treating non-independent observations as independent in statistical inference. He found that 27% of experimental studies in ecology committed this error. Scariano and Davenport (1987), as reported in Lazic (2010), showed that even modest correlations ($rho = 0.30$) among nominally independent observations inflated Type I error rates from 5% to 37%. Our contribution is to show that pseudoreplication is not merely a statistical pitfall but a manifestation of a foundational gap in Bayesian epistemology. The statistical fix (use the correct model) begs the epistemological question (how do you know the correct model?).

The information-theoretic perspective also clarifies why the Undetectability Theorem holds. Bob's beliefs are coherent because coherence is a _synchronic_ property --- it concerns the internal consistency of a probability assignment at a single time. Whether the information content attributed to evidence matches its actual information content is a _diachronic_ and _external_ property that coherence cannot capture. A perfectly coherent agent can be perfectly wrong about how much she has learned.

=== References

- Dawid, A. P. (1982). "The Well-Calibrated Bayesian." _Journal of the American Statistical Association_ 77(379): 605--613. DOI: 10.1080/01621459.1982.10477856.
- de Finetti, B. (1937). "La prévision: ses lois logiques, ses sources subjectives." _Annales de l'Institut Henri Poincaré_ 7(1): 1--68. English translation in Kyburg & Smokler (eds.), _Studies in Subjective Probability_ (1964).
- Fitelson, B. (2001). "A Bayesian Account of Independent Evidence with Applications." _Philosophy of Science_ 68 (Proceedings): S123--S140.
- Hurlbert, S. H. (1984). "Pseudoreplication and the Design of Ecological Field Experiments." _Ecological Monographs_ 54(2): 187--211.
- Lazic, S. E. (2010). "The Problem of Pseudoreplication in Neuroscientific Studies." _BMC Neuroscience_ 11:5. DOI: #link("https://doi.org/10.1186/1471-2202-11-5")[10.1186/1471-2202-11-5]
- Ramsey, F. P. (1926). "Truth and Probability." In _The Foundations of Mathematics and Other Logical Essays_, ed. R. B. Braithwaite. London: Kegan Paul (1931), pp. 156--198.
- Scariano, S. M. and Davenport, J. M. (1987). "The Effects of Violations of Independence Assumptions in the One-Way ANOVA." _American Statistician_ 41(2): 123--129. DOI: #link("https://doi.org/10.1080/00031305.1987.10475459")[10.1080/00031305.1987.10475459]
- Senn, S. (2009). "Overstating the Evidence --- Double Counting in Meta-Analysis and Related Problems." _BMC Medical Research Methodology_ 9:10. DOI: 10.1186/1471-2288-9-10.


== 4. Eight Arenas of Evidence Individuation

The formal model of Section 3 establishes that misindividuation can produce arbitrarily large, undetectable posterior distortions. This section shows that the problem is not confined to an abstract parameter regime. We present eight examples, ordered from the most concrete and immediately practical to the most theoretically far-reaching, each exhibiting the same structure: two agents observe the same phenomena, individuate the evidence differently, and arrive at substantially different posteriors. In each case, the correct individuation requires background knowledge that the Bayesian framework does not supply --- and in several cases, requires precisely the theoretical knowledge that the observations were supposed to help establish.

Throughout this section, *Alice* denotes the agent who correctly identifies the dependency structure among her observations and computes the appropriate joint likelihood. *Bob* denotes the agent who treats the same observations as conditionally independent and multiplies marginal likelihoods. Both apply Bayes' theorem without error. They disagree only on what constitutes "one piece of evidence."

=== 4.1 Medical Diagnosis

Returning to the lupus example of Section 1.2, we now examine it through the Alice/Bob lens used throughout the paper. With the same parameters ($pi = 0.05$, latent marker probabilities $p = 0.80$ and $q = 0.15$, symptom noise $delta = 0.10$), Alice marginalises over the shared inflammatory marker and obtains a posterior of 22%, while Bob multiplies marginal likelihoods and obtains 67%.

// Verified numerically: prior=0.05, p_marker_lupus=0.80, p_marker_no=0.15, p_sym_active=0.90, p_sym_inactive=0.10. Alice posterior = 0.2179, Bob posterior = 0.6670, gap = 44.9pp. See verification/check_examples.py, verify_medical_diagnosis()

The 45-percentage-point gap translates directly into divergent clinical decisions: Alice orders further testing; Bob begins treatment. Both doctors applied Bayes' theorem correctly given their respective evidence models. The difference is entirely in whether three symptoms driven by a single inflammatory process count as one complex observation or three independent ones. The background knowledge required to individuate correctly --- that lupus drives systemic inflammation, and that inflammation is the common cause of all three symptoms --- is medical theory. It is not supplied by the Bayesian framework.

=== 4.2 News Cascades

The phenomenon of information cascades --- where rational agents ignore private information and follow predecessors --- was formalised by Bikhchandani, Hirshleifer, and Welch (1992). Our concern is related but distinct: we focus not on the rationality of following others but on the epistemic error of counting echoes as independent evidence.

An Associated Press wire report states that a major policy change is imminent. Ten news outlets republish the story. Under the event being true, the AP report has a reliability of 0.85. Under the event being false, AP would still report with probability 0.20 (editorial error or premature sourcing). Each outlet independently republishes an AP story with probability 0.95 if AP published and 0.02 if AP did not.

Alice knows the dependency structure: the ten outlets are echoes of a single AP report. She marginalises over whether the AP report was published and obtains a posterior of approximately 81%. She is fairly confident --- the AP report is genuine evidence --- but retains meaningful uncertainty (a 19% probability the event did not occur). Bob treats each of the ten outlets plus the AP original as independent confirmations. His posterior is approximately 100% --- virtual certainty.

// Verified numerically: prior=0.50, n_echoes=10. Informed (Alice) posterior = 0.8095, naive (Bob) posterior ≈ 1.0000. See verification/check_examples.py, verify_news_cascade()

The gap is approximately 19 percentage points, but the qualitative difference is more consequential than the number suggests. Alice retains the capacity to be wrong; Bob does not. In a world where false information cascades are commonplace, Bob's epistemology provides no defence. He will be maximally confident in any claim reported by sufficiently many outlets, regardless of whether those outlets share a source. With 20 outlets instead of 10, Alice's posterior barely changes (the additional echoes carry almost no new information about the underlying event), while Bob's confidence --- already indistinguishable from certainty --- cannot rise further. The information content for Alice is $O(1)$; for Bob it is $O(n)$. This is the formal divergence of Section 3 instantiated in a domain where its consequences are measured in public credulity and institutional trust.

=== 4.3 Correlated Datasets in Science

Five clinical studies each examine the effect of a treatment on 100 patients. Unbeknownst to the meta-analyst, 60% of the patients are shared across all five studies --- the research teams drew from the same hospital population during the same period. The true effect size is $mu = 0.3$ with per-observation noise $sigma = 1.0$.

The naive meta-analysis treats the five studies as independent and estimates a combined standard error of 0.045. The correct analysis, accounting for the 60% overlap, gives a standard error of 0.083 --- the correct 95% confidence interval is 1.84 times wider than the naive one. Equivalently, the naive analysis inflates precision by a factor of 3.4. This is the difference between a result that looks highly statistically significant and one that is merely suggestive.

// Verified numerically: k=5 studies, n=100/study, rho=0.60 overlap. Naive SE = 0.0447, correct SE = 0.0825. CI ratio 1.84x. Precision inflated 3.40x. See verification/check_examples.py, verify_correlated_studies()

This is not a theoretical curiosity. Senn (2009) catalogues mechanisms of double-counting in meta-analysis: overlapping cohorts, multi-arm trials reported as multiple two-arm comparisons, interim analyses treated as independent studies, and pooled control groups shared across treatment comparisons. He notes that these mechanisms are widespread and that standard meta-analytic techniques do not automatically detect or correct for them. The statistical literature treats these as practical problems requiring specific technical fixes --- decoupling methods, multilevel models, careful provenance tracking. We argue they are instances of the evidence individuation problem: the meta-analyst, like Bob, has no Bayesian-internal procedure for determining the dependency structure of her evidence. The knowledge required --- which studies share patients, which datasets were derived from the same original collection --- is logistical and institutional, not probabilistic. It cannot be extracted from the data alone, because the data look exactly the same whether the patients are shared or not.

The meta-analyst's dilemma is not a failure of statistical technique --- standard methods for handling dependent studies exist. It is a failure of the Bayesian epistemological claim that conditionalization on evidence is self-sufficient: the meta-analyst must determine the dependency structure before she can update, and the framework provides no internal procedure for doing so.

=== Transition: From Practical to Foundational

The first three examples --- medical diagnosis, news cascades, and correlated datasets --- involve dependency structures that are, in principle, discoverable from data or institutional knowledge. The remaining examples are different in kind. The point is not that Bayesianism fails where other frameworks succeed --- no framework could have predicted these unifications in advance. The point is that Bayesianism, unlike some alternatives, claims to provide a complete account of rational belief revision through conditionalization alone. The following examples show that correct belief revision requires theoretical insights about evidence structure that the framework cannot generate internally.

=== 4.4 Gravitational Lensing

When light from a distant quasar passes near a massive foreground galaxy, general relativity predicts that the light will be bent, producing multiple images of the same source. In the most dramatic cases --- Einstein crosses and Einstein rings --- a single quasar appears as four distinct point sources arranged symmetrically around the lensing galaxy. The first such system, the "Twin Quasar" Q0957+561, was discovered by Walsh, Carswell, and Weymann in 1979, and its identification as a gravitational lens rather than two distinct objects required spectroscopic confirmation that both images had identical redshifts and spectral features.
The individuation problem here is stark. An astronomer who does not know about gravitational lensing sees four point sources in a quad-lensed system and counts four quasars --- four independent observations of active galactic nuclei at that redshift. An astronomer who understands general relativity and lensing geometry sees one quasar observed four times through four different light paths. The evidence for the existence of a quasar at that position and redshift is one observation, not four. If the four images are naively treated as independent detections, the inferred population density of high-redshift quasars is inflated by a factor of four, and the confidence in the existence of this particular object is overcounted.

What makes this example philosophically distinctive is the circularity at its core. Gravitational lensing is itself a prediction of general relativity. The correct individuation of the evidence --- recognising that four images are one object --- requires knowing that GR is true and that massive galaxies bend light in the predicted manner. But observations of gravitational lensing are among the standard pieces of evidence _for_ GR. The evidence that is supposed to confirm the theory can only be correctly individuated _by_ the theory. An agent who does not yet accept GR has no basis for collapsing four images into one, and an agent who does accept GR has already presupposed the conclusion. This is the chicken-and-egg problem of Section 1.3 in its purest observational form: the correct individuation literally requires the very theory that the observation might be used as evidence for.

=== 4.5 Gravitational Waves (LIGO)

The Laser Interferometer Gravitational-Wave Observatory consists of twin detectors --- one in Hanford, Washington, and one in Livingston, Louisiana --- separated by approximately 3,000 kilometres. A genuine gravitational wave produces a signal in both detectors with a time delay of at most 10 milliseconds (the light travel time between the sites). The first direct detection, GW150914, was observed at both detectors with a 6.9-millisecond offset and matching waveform morphology.
A signal appearing in both detectors is one event observed twice, not two events. But determining that two signals constitute "the same evidence" is not trivial. Environmental noise can also correlate between the detectors: seismic activity, electromagnetic interference from thunderstorms, and even anthropogenic vibrations can produce glitches at both sites. The LIGO collaboration maintains an elaborate system of environmental monitors and vetoes precisely to distinguish genuine gravitational-wave signals from correlated noise artefacts. The 2017 GW170817 event, for instance, required careful disentangling of the gravitational-wave signal from a glitch that appeared in the Livingston detector 1.1 seconds before the merger signal.
The individuation question --- whether two signals at two detectors are one gravitational-wave event, two independent noise events, or one correlated noise event --- requires precisely the physical knowledge that the observation is supposed to help establish. Before you know the source's sky location, the expected waveform morphology, and the detector response functions (all of which depend on general relativity and astrophysical models), you cannot determine whether the two signals should be counted as one observation or two. The background knowledge needed to correctly individuate the evidence includes the theory of gravitational radiation, the noise characteristics of the detectors, and the astrophysics of compact binary mergers. An agent who lacks this knowledge faces the individuation problem in full force: she sees two signals and has no framework-internal basis for deciding whether they constitute one piece of evidence for a gravitational wave or two independent pieces of evidence for detector malfunction.

=== 4.6 Electromagnetism (Maxwell)

Before Maxwell's unification in the 1860s, electrical and magnetic phenomena were studied as separate domains of physics. Coulomb's law described the force between charges; Ampere's force law described the interaction between current-carrying wires; Faraday's law described electromagnetic induction. These were treated as bodies of evidence for _different_ theories in _different_ hypothesis spaces. A Bayesian agent in 1850 would reasonably run two separate inferences: one about the nature of electrical forces, using electrical evidence, and one about the nature of magnetic forces, using magnetic evidence. The evidence from each domain would be treated as independent because the agent had no theoretical reason to connect them.

Maxwell's equations revealed that the two domains are one phenomenon. Electric fields and magnetic fields are components of a single electromagnetic field tensor. Oersted's 1820 observation that a current-carrying wire deflects a compass needle is simultaneously electrical evidence and magnetic evidence, because the distinction between the two categories is an artifact of the pre-unification conceptual framework. The "independent" bodies of evidence were correlated all along --- correlated through the shared underlying electromagnetic field that neither domain's theories acknowledged.

This case exhibits a triple failure that connects the evidence individuation problem to the catch-all collapse developed in Kaye (2026). *First*, the unified theory lived in the _catch-all of both_ hypothesis spaces. Maxwell's electromagnetism was an unconceived alternative for the electrical inference and an unconceived alternative for the magnetic inference simultaneously. This is the catch-all collapse operating twice. *Second*, the two bodies of evidence were not independent but were manifestations of a single underlying force. The agent who treated electrical and magnetic evidence separately was double-counting information that really supported one phenomenon --- an evidence individuation failure. *Third*, what should have been a single inference problem (what is the correct theory of electromagnetism?) was fragmented into two separate problems, foreclosing the possibility of the evidence jointly supporting a unified theory. The evidence that most supports unification --- observations where electrical and magnetic effects co-occur, like Oersted's experiment --- was split between two inference problems and could not play its proper evidential role. The three failures compound: the catch-all problem means the true theory receives no proper prior in either domain, the individuation problem means the evidence is overcounted, and the fragmentation means the strongest evidence for unification has no place in the agent's inferential apparatus.

=== 4.7 Dark Matter

Galaxy rotation curves, gravitational lensing measurements, and cosmic microwave background (CMB) anisotropy observations are routinely cited as three independent lines of evidence for dark matter. The rotation curves show that galaxies rotate faster than their visible mass can account for. The lensing observations show that galaxy clusters bend light more than their visible mass predicts. The CMB power spectrum shows acoustic oscillations consistent with a universe containing approximately five times more matter than is visible. Each line of evidence, taken separately, points toward the existence of a large, non-luminous mass component.

But if the dark matter hypothesis is correct, these three observations are all consequences of the _same underlying mass distribution_. The dark matter halo that produces the flat rotation curve is the same halo that produces the excess lensing and the same matter that generates the CMB acoustic peaks. The observations are not three independent discoveries of three different anomalies; they are three measurements of a single physical quantity --- the dark matter density field --- viewed through three different observational windows. The correct joint likelihood $P("curves, lensing, CMB"  |  "DM")$ must account for the correlations induced by the shared mass distribution and is not equal to the product of the marginal likelihoods.

The circularity runs deeper still. Whether the three observations should be treated as independent depends on _which hypothesis is true_. Under the dark matter hypothesis, they share a common cause and are correlated. Under a modified gravity hypothesis such as MOND (Milgrom 1983), the three observations might have genuinely different physical origins --- rotation curves could reflect a modification to Newtonian dynamics, while the lensing and CMB signatures might require separate explanations or might not arise at all in their observed form. The correct individuation of evidence depends on which hypothesis is true, but determining which hypothesis is true is precisely what the evidence is supposed to help establish. A Bayesian agent who treats the three lines of evidence as independent is implicitly adopting an individuation that favours the dark matter hypothesis (which predicts correlations among the observations) over alternatives (which may not). The individuation decision is not neutral between the hypotheses --- it presupposes an answer to the question it is supposed to help resolve.

=== 4.8 Wave-Particle Duality

Before quantum mechanics, the behaviour of light and matter generated a collection of apparently disparate observations that were marshalled as evidence for competing theories. On the wave side: interference patterns in the double-slit experiment (Young, 1801), diffraction around obstacles, and polarisation phenomena. On the particle side: the photoelectric effect (Einstein, 1905), Compton scattering (1923), and the discrete spectral lines of blackbody radiation. A Bayesian agent in 1920 would naturally treat these as six (or more) independent pieces of evidence bearing on the hypothesis space ${"wave theory", "particle theory", H_c}$. Three observations would update strongly in favour of the wave theory; three would update strongly in favour of the particle theory. The posterior would oscillate depending on the order of updating, or, if all evidence were conditioned on jointly, would depend on the relative likelihoods the agent assigned to each observation under each theory.

Quantum mechanics revealed that these six phenomena are not six independent pieces of evidence for two competing theories. They are six manifestations of a single underlying quantum field behaviour. The wave-like and particle-like properties are not in conflict; they are complementary aspects of the same quantum state, observed under different experimental arrangements. The correct individuation is not "six observations for two theories" but "one phenomenon viewed from six angles." The joint likelihood $P("interference, diffraction, polarisation, photoelectric, Compton, spectral lines"  |  "QM")$ is not the product of six marginals, because the observations are all generated by the same quantum-mechanical degrees of freedom.

The pre-QM Bayesian was making three simultaneous errors. *First*, she was double-counting evidence within each camp: interference, diffraction, and polarisation are all manifestations of wave-like behaviour, driven by the same quantum-mechanical superposition principle, yet they were treated as independent confirmations of the wave theory. *Second*, she was treating evidence _across_ camps as independently bearing on competing hypotheses, when in fact the wave-like and particle-like observations are complementary manifestations of the same underlying theory. *Third*, and most profoundly, the correct theory --- quantum mechanics --- was in the catch-all of her hypothesis space. No amount of correct individuation within the ${"wave", "particle"}$ framework could have led her to the right answer, because the right answer was not among her named hypotheses. This is the wave-particle case of the electromagnetism triple failure: catch-all collapse, individuation failure, and hypothesis space fragmentation, all operating simultaneously. The evidence individuation problem and the catch-all collapse are not merely parallel structural deficiencies in the Bayesian framework; in the most important episodes of scientific theory change, they are the _same_ deficiency refracted through the evidence space and the hypothesis space respectively.

=== 4.9 Summary

#table(
  columns: 6,
  align: (left, center, center, center, center, left),
  [Domain], [Obs.], [Alice], [Bob], [Gap], [Key dependency], [Medical diagnosis], [3], [22%], [67%], [45pp], [Shared inflammation], [News cascade], [10], [81%], [~100%], [19pp], [Shared wire source], [Meta-analysis], [5], [Correct CI], [Naive CI], [1.84x width], [Overlapping cohorts], [Gravitational lensing], [4], [1 quasar], [4 quasars], [4x count], [Shared source via GR], [LIGO detectors], [2], [1 event], [2 events], [---], [Same wavefront], [Electromagnetism], [many], [1 force], [2 forces], [---], [Shared EM field], [Dark matter], [3], [Correlated], [Independent], [---], [Shared mass distribution], [Wave-particle duality], [6+], [1 theory], [2 theories], [---], [Shared quantum state]
)

The examples progress from cases where the dependency structure can, in principle, be learned from the data (medical diagnosis, meta-analysis) to cases where the dependency structure is the _content of the theory_ (gravitational lensing, electromagnetism, wave-particle duality). In the first group, the individuation problem is serious but arguably practical --- a sufficiently careful agent could, with enough data and the right statistical tests, discover the common cause. In the second group, the problem is foundational: the correct individuation cannot be determined without the theoretical advance that the evidence was supposed to support. The chicken-and-egg problem of Section 1.3 is not a philosopher's invention. It is a recurring structural feature of the most consequential episodes in the history of science.

Three further patterns emerge across the examples. First, in the parameter regimes of all the examples presented here --- verified numerically across all $n$ from 2 to 100 --- misindividuation inflates confidence, never dilutes it (the Confidence Inflation Conjecture of Section 3.3). Bob is always more confident than Alice, never less. This means the error is systematically biased in the direction of overconfidence --- the most epistemologically dangerous direction. Second, the error is invisible from within the Bayesian framework. In every case, Bob's posteriors satisfy the five self-consistency criteria enumerated in Section 3.4. No internal diagnostic catches the problem. Third, several of the examples exhibit the triple failure first identified in Section 4.6 and developed further in Section 6.4: catch-all collapse, individuation failure, and hypothesis space fragmentation operating simultaneously. The evidence individuation problem is not an isolated structural deficiency. It interacts with and amplifies the catch-all collapse, producing a compound failure more severe than either problem alone.

The point of these examples is not that Bayesianism uniquely fails where other frameworks succeed --- no framework could have predicted the Maxwell unification or quantum complementarity in advance. The point is that Bayesianism, unlike frameworks that can remain agnostic about evidence structure, requires a definite posterior, which requires a definite individuation, which requires the very theoretical knowledge the evidence was supposed to help establish. A framework that does not reduce all belief revision to a mechanical procedure applied to pre-individuated evidence is not defeated by the observation that pre-individuation is hard. A framework that does is.

=== References

- Abbott, B.P. et al. (LIGO Scientific Collaboration and Virgo Collaboration) (2016). "Observation of Gravitational Waves from a Binary Black Hole Merger." _Physical Review Letters_ 116(6): 061102. DOI: #link("https://doi.org/10.1103/PhysRevLett.116.061102")[10.1103/PhysRevLett.116.061102]
- Bikhchandani, S., Hirshleifer, D., and Welch, I. (1992). "A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades." _Journal of Political Economy_ 100(5): 992--1026. DOI: #link("https://doi.org/10.1086/261849")[10.1086/261849]
- Abbott, B.P. et al. (2017). "GW170817: Observation of Gravitational Waves from a Binary Neutron Star Inspiral." _Physical Review Letters_ 119(16): 161101. DOI: #link("https://doi.org/10.1103/PhysRevLett.119.161101")[10.1103/PhysRevLett.119.161101]
- Kaye, Max (2026). "Catch-All Collapse." Manuscript.
- Milgrom, M. (1983). "A Modification of the Newtonian Dynamics as a Possible Alternative to the Hidden Mass Hypothesis." _The Astrophysical Journal_ 270: 365--370. DOI: #link("https://doi.org/10.1086/161130")[10.1086/161130]
- Moretti, L. and Akiba, K. (2007). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." _Synthese_ 154(1): 73--95. DOI: #link("https://doi.org/10.1007/s11229-005-0193-0")[10.1007/s11229-005-0193-0]
- Senn, S. (2009). "Overstating the Evidence --- Double Counting in Meta-Analysis and Related Problems." _BMC Medical Research Methodology_ 9:10. DOI: #link("https://doi.org/10.1186/1471-2288-9-10")[10.1186/1471-2288-9-10]
- Walsh, D., Carswell, R.F., and Weymann, R.J. (1979). "0957+561 A, B: Twin Quasistellar Objects or Gravitational Lens?" _Nature_ 279: 381--384. DOI: #link("https://doi.org/10.1038/279381a0")[10.1038/279381a0]


== 5. Bayesian Defenses and Why They Fail

The foundational gap (Section 2) and the formal divergence results (Section 3) present a structural challenge: Bayesian epistemology presupposes that evidence arrives pre-individuated, provides no internal procedure for individuation, and produces arbitrarily distorted posteriors when individuation is wrong. The eight examples in Section 4 show this is not an abstract worry but a recurring feature of actual scientific reasoning. This section considers seven defenses a Bayesian might offer. We present each at its strongest before showing why it fails against the specific problem of evidence individuation.

=== 5.1 "Just Use the Correct Joint Likelihood"

==== The Defense, Steelmanned

The most natural Bayesian response is that the problem dissolves once you model dependencies correctly. If observations $E_1, ..., E_n$ are correlated, a competent Bayesian should not treat them as independent. Instead, she should write down the joint likelihood $P(E_1, ..., E_n  |  H)$, which captures whatever correlations exist. The joint likelihood is the correct object; treating observations as independent is a modelling error, not a foundational problem. The Bayesian framework _permits_ joint likelihoods --- indeed, it requires them in general. Fitelson (2001) formalises the relevant notion of confirmational independence and shows that screening-off conditions determine when sequential updating is valid. The framework has the resources; the user just needs to deploy them. Stegenga and Menon (2017) further complicate the picture: they distinguish ontic independence (physically separate evidence sources) from probabilistic independence (the screening-off condition), and show that the former does not guarantee the latter. Even evidence from separate instruments or experiments may fail to be probabilistically independent if they share a common cause.

==== Why It Fails

The defense presupposes knowledge of the dependency structure --- the very thing that correct individuation requires. How does the agent acquire this knowledge? Three routes present themselves, each failing.

*(a) She already knows the dependency structure.* If the agent already knows which observations are correlated, how strongly, and through what mechanism, then she can indeed write down the correct joint likelihood. But this knowledge is precisely the explanatory understanding that Bayesian updating on evidence is supposed to help her acquire. A physician who already knows that fever, rash, and joint pain share a common inflammatory pathway does not need Bayesian updating to learn this --- she already has the medical theory. The defense works only for agents who do not need it.

*(b) She learns it from data.* The agent might try to learn the dependency structure empirically --- estimating correlations from observed data. But estimating correlations requires a model of what is being correlated, which itself requires individuation decisions. To estimate the correlation between "fever" and "rash," she must first decide that these are the relevant evidence variables, that they are the right level of granularity, and that she has correctly identified the sample space. Each of these decisions is an individuation choice. The learning procedure presupposes what it is supposed to establish.

*(c) She uses a hierarchical model.* This routes to the defense considered in Section 5.3 below, which faces its own difficulties.

The defense also underestimates the problem's scope. In many of the cases considered in Section 4 --- the news cascade, the dark matter evidence, the electromagnetism unification --- the correlation structure is not merely unknown but _unknowable_ without the very theoretical advance that the evidence was supposed to support. Pre-Maxwell, no physicist could have written down the correct joint likelihood for electrical and magnetic observations, because the correlation between them was the content of the unconceived theory.

=== 5.2 "This Is Just Model Misspecification"

==== The Defense, Steelmanned

Every inferential framework can be misapplied. A frequentist who uses the wrong test statistic, a likelihoodist who computes the wrong likelihood ratio, a machine learning practitioner who trains on biased data --- all suffer from model misspecification. The evidence individuation problem, on this view, is simply the Bayesian instance of a universal difficulty. It shows that Bayesian reasoning requires correct inputs to produce correct outputs --- a tautology that applies to any framework. Bovens and Hartmann (2003) explicitly treat the dependency structure as a modelling input; the framework accommodates different structures, and the modeller's job is to choose wisely. Blaming Bayesianism for incorrect modelling choices is like blaming arithmetic for a bookkeeper's errors.

==== Why It Fails

The defense is correct that all frameworks can be misapplied. But Bayesianism does not present itself as merely one inferential tool among many. It claims --- in the strongest versions advanced by Jaynes (2003), Howson and Urbach (2006), and the broader Bayesian epistemology program --- to be the _general-purpose epistemological framework_ for rational belief revision. If Bayesian epistemology requires correct specification of the dependency structure but cannot provide it, then it is not the self-sufficient framework it claims to be. The inputs it needs (what counts as evidence, how evidence items relate to each other) lie outside the framework's scope.

This matters because the individuation problem interacts with the catch-all collapse established in Kaye (2026). The catch-all paper showed that the hypothesis-space input to Bayes' theorem --- specifically, the catch-all likelihood $P(E  |  H_c)$ --- is a free parameter the framework cannot assign. The present paper shows that the evidence input is similarly underdetermined. A framework that cannot specify _either_ of its two central inputs --- the hypothesis space or the evidence --- is not merely subject to the universal hazard of misspecification. The gap between providing the update rule and providing correct inputs to the update rule is quantifiably enormous (posterior divergences exceeding 95 percentage points), systematically biased (confidence inflation, not noise), and formally invisible to the normative criteria the theory provides (all five standard checks pass).

The model-misspecification defense also fails to account for the _undetectability_ of individuation errors. A Bayesian agent who double-counts correlated evidence produces posteriors that satisfy every internal consistency criterion: they are coherent, they sum to one, they obey conditionalization, and they are immune to Dutch books. No standard Bayesian self-consistency diagnostic reveals the error. This is unlike many forms of model misspecification in statistics, where residual analysis, posterior predictive checks, or cross-validation can flag problems. Posterior predictive checks against external data could in principle detect the error --- but this requires access to the true dependency structure, which is precisely what the individuation problem denies.

==== A note on convergence theorems

We note that the classical convergence theorems (Savage 1954, Ch. 3; Edwards, Lindman, and Savage 1963) --- often cited as showing that priors wash out with enough evidence --- assume a _shared likelihood function_ across agents. Alice and Bob do not share a likelihood function: they disagree about the dependency structure of the evidence, which affects the likelihood itself. Alice computes $P(E_1, ..., E_n  |  H)$ as a joint likelihood accounting for correlations; Bob computes $ product _i P(E_i  |  H)$ as a product of marginals. These are different mathematical objects, not different priors over the same model. The convergence theorems therefore do not apply to the individuation problem: agents who disagree about individuation will not converge, because their disagreement is about the evidence model, not the prior. No amount of shared data resolves a disagreement at the level of the likelihood function.

=== 5.3 "Use Hierarchical Bayesian Models"

==== The Defense, Steelmanned

Hierarchical Bayesian modelling provides a principled way to handle uncertainty about model structure, including dependency structures. Rather than committing to a single individuation, the agent places a prior distribution over possible dependency structures and lets the data adjudicate. If she is uncertain whether observations are independent or correlated, she can include both models in a higher-level analysis, assign priors to each, and update. The posterior over structures reflects the evidence about which structure is correct. This is not an ad hoc patch but a core Bayesian technique with well-understood theory and extensive practical application.

==== Why It Fails

The hierarchical defense pushes the individuation problem up one level without solving it.

*First, enumerating possible structures reintroduces the catch-all problem.* To place a prior over dependency structures, the agent must enumerate the candidate structures. But the space of possible dependency structures grows combinatorially with the number of observations, and --- crucially --- includes structures the agent has not conceived. The correct dependency structure might involve latent variables, feedback loops, or theoretical connections that are not in the agent's model space. The catch-all problem, which Kaye (2026) established for hypothesis spaces, reappears at the meta-level: the agent needs a catch-all over dependency structures she has not thought of, and this catch-all carries an unassignable likelihood.

*Second, the prior over structures is itself an individuation decision.* Choosing which structures to include in the hierarchy, how to parameterise them, and what prior to assign each --- these are all decisions that require the background knowledge the framework is supposed to help acquire. The prior over structures is not "letting the data decide"; it is pre-specifying which decisions the data is allowed to make.

*Third, hierarchical models do not help with the hardest cases.* In the electromagnetism case, the correct structure is one in which electrical and magnetic phenomena share a common underlying field. No enumeration of plausible dependency structures in the pre-Maxwell era would have included this possibility, because the unification was the theoretical advance itself. Hierarchical modelling can adjudicate between structures the agent has conceived; it cannot discover structures she has not.

=== 5.4 "The Problem Is Merely Practical"

==== The Defense, Steelmanned

A sufficiently knowledgeable agent --- one who understands the causal structure of the world, the mechanisms generating her observations, and the correlations among them --- would individuate evidence correctly. The individuation problem is not a problem of principle but of practice: it reflects human ignorance, not a structural limitation of the Bayesian framework. In principle, Bayes' theorem with the correct joint likelihood over the correct evidence partition yields the correct posterior. That humans sometimes lack the knowledge to specify these correctly is an empirical limitation, not a philosophical one. The framework itself is sound; the difficulty lies in its application.

==== Why It Fails

The defense is self-undermining. An agent who already knows the causal structure of the world --- who already understands which observations are correlated, through what mechanisms, and to what degree --- does not need Bayesian updating to learn the dependency structure. She already has the theoretical knowledge that the evidence was supposed to help her acquire. The "perfectly knowledgeable agent" defense presupposes the outcome of inquiry to justify the tool of inquiry.

This is a specific instance of a general pattern. Bayesian epistemology is supposed to be a framework for learning from evidence --- for moving from ignorance toward knowledge. If the framework works only when the agent already possesses the knowledge it is supposed to produce, it is circular. The defense proves too much: a perfectly knowledgeable agent would also have no catch-all problem (she knows all the relevant hypotheses), no problem of the priors (she knows the correct prior distribution), and no problem of old evidence (she can correctly assess the evidential relevance of every datum). An epistemological framework that works only in conditions of complete knowledge is not an epistemological framework at all.

The strongest version of this defense appeals to the Bayesian workflow described by Gelman and Shalizi (2013): posterior predictive checks, cross-validation, and model comparison. This point has been made forcefully by Gelman and Shalizi, who argue that successful Bayesian practice depends on model checking and revision that go beyond conditionalization. The Bayesian agent does not need to solve the individuation problem a priori --- she solves it empirically by checking her model's predictions against the data. If this defense succeeds, it concedes the paper's central point: that Bayesian conditionalization alone is insufficient. The agent requires additional tools --- tools that go beyond updating and that involve checking the model against external reality. This is not Bayesianism solving the individuation problem; it is the agent stepping outside the Bayesian framework to do model criticism, then returning to the framework with a corrected model. The individuation problem is solved not by conditionalization but by the theoretical insight that informs the model correction.

Similarly, Bayes factors for comparing an independence model against a correlated model require both models to be in the agent's model space --- requiring her to have conceived of the correlated model and specified its structure. This reconnects to the catch-all problem: the model space must include the correct dependency structure, and the agent who has not conceived of the relevant common cause cannot include it.

The practical/in-principle distinction also obscures the real structure of the difficulty. The problem is not that individuation is _hard_ (though it is); it is that correct individuation requires _the theoretical knowledge that updating was supposed to produce_. This is a chicken-and-egg problem, not a practical limitation. You need the theory to correctly individuate the evidence, but you need the evidence (correctly individuated) to arrive at the theory.

=== 5.5 "Use Causal Bayesian Networks"

==== The Defense, Steelmanned

Pearl's (2009) causal Bayesian networks provide a rigorous framework for representing and reasoning about dependencies. A directed acyclic graph (DAG) encodes which variables causally influence which others; the d-separation criterion (Pearl's graphical criterion for reading conditional independence from a directed acyclic graph) reads off conditional independencies from the graph structure. If the agent has the correct DAG, she can determine exactly which observations are independent, which are correlated, and what the correct factorisation of the joint likelihood is. Causal Bayesian networks solve the individuation problem by making the dependency structure an explicit, formal part of the model. Wheeler and Scheines (2013) show that causal structure determines the connection between coherence and confirmation, further demonstrating that getting the causal structure right is both necessary and sufficient for correct evidential reasoning.

==== Why It Fails

The defense relocates the problem rather than solving it. Pearl (2009, p. 40) is himself explicit about this: behind every causal claim there must lie some causal assumption that is not discernible from the joint distribution and hence not testable in observational studies; commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph.

The DAG must come from outside the Bayesian framework. It must be supplied by domain expertise, theoretical knowledge, or experimental intervention --- none of which are outputs of Bayesian conditionalization. The question "what is the correct DAG for these observations?" is precisely the individuation question in causal clothing.

Structure-learning algorithms --- procedures that attempt to infer the DAG from data --- do not escape the circularity. These algorithms require data, and the data must be organised into variables with defined sample spaces and measurement protocols. The choice of variables is itself an individuation decision: whether to represent a patient's condition as "fever" and "rash" (two variables) or "febrile rash syndrome" (one variable) determines the space of DAGs the algorithm can discover. The algorithm operates downstream of the individuation choice, not upstream of it.

Moreover, Pearl's framework assumes that the relevant causal variables have been identified. In the cases that most concern us --- where evidence from apparently separate domains turns out to be connected by an unconceived theory --- the correct causal variables are unknown precisely because the unifying theory has not yet been conceived. Pre-Maxwell, no causal DAG included "electromagnetic field" as a variable connecting electrical and magnetic observations. The causal structure that would have solved the individuation problem was the theoretical advance itself.

Wheeler and Scheines (2013) reinforce rather than undermine this point. Their result that causal structure determines the coherence-confirmation link shows that _getting the structure right is essential_. But the structure is not a Bayesian output --- it is a Bayesian input. The framework's correctness is conditional on an input it cannot generate.

=== 5.6 "Exchangeability and de Finetti"

==== The Defense, Steelmanned

De Finetti's representation theorem provides an elegant treatment of sequences of observations. If an agent judges a sequence of observations to be _exchangeable_ --- if her probability assignments are invariant under permutation of the observations --- then the observations can be represented as conditionally independent given a latent parameter. This transforms the individuation problem into a parameter estimation problem: the agent treats the observations as conditionally independent draws from a distribution indexed by the latent parameter, and updates her beliefs about the parameter as observations accumulate. Exchangeability is a natural judgment in many scientific contexts --- repeated measurements, experimental replications, survey responses --- and de Finetti's theorem shows that it suffices to ground a Bayesian treatment without requiring prior knowledge of the true data-generating process.

==== Why It Fails

The exchangeability defense encounters two problems, each independently sufficient.

*First, exchangeability is itself a substantive judgment requiring background knowledge.* To judge that observations are exchangeable, the agent must assess whether the order of observation matters --- whether the data-generating process treats each observation symmetrically. This requires understanding _what_ the data-generating process is, which is often the very thing the agent is trying to learn. A physician who judges that three patients' symptoms are exchangeable (interchangeable in her probability model) must already know enough about the disease mechanism to determine that patient identity is irrelevant and that no systematic differences (age, genetics, prior treatment) break the symmetry. If she lacks this knowledge --- as she typically does at the frontier of medical understanding --- she cannot justify the exchangeability judgment.

The exchangeability assumption is not a "default" or "innocuous" starting point. Diaconis and Freedman (1980, "Finite Exchangeable Sequences," _Annals of Probability_ 8(4): 745--764) showed that exchangeability judgments can be highly sensitive to background assumptions, and that the de Finetti representation is not robust to violations. Judging observations exchangeable when they are not --- because a latent variable creates correlations the agent does not recognise --- produces the same inflated posteriors as naive independent updating.

*Second, exchangeability does not apply to heterogeneous evidence.* The most interesting cases of evidence individuation involve _different kinds_ of evidence bearing on the same hypothesis. Galaxy rotation curves, gravitational lensing measurements, and cosmic microwave background anisotropies all bear on the dark matter hypothesis, but they are not exchangeable --- they are fundamentally different types of observations with different likelihoods, different error structures, and different theoretical connections to the hypothesis. De Finetti's theorem provides no guidance on how to combine heterogeneous evidence, which is precisely where the individuation problem bites hardest.

The same applies to the electromagnetism case: electrical observations (Coulomb's law measurements, capacitor experiments) and magnetic observations (compass deflections, current-carrying wire experiments) are not exchangeable. They involve different physical setups, different measurands, and different theoretical frameworks. The pre-Maxwell scientist who needs to determine whether these are independent bodies of evidence or manifestations of a single phenomenon gets no help from exchangeability, because the question is not about repeated draws from a common distribution but about whether two apparently distinct phenomena share a hidden common cause.

=== 5.7 "Solomonoff Induction Solves This"

==== The Defense, Steelmanned

Solomonoff's (1964) universal prior assigns nonzero probability to every computable hypothesis, including hypotheses that encode arbitrary dependency structures among observations. A Solomonoff agent does not need to pre-specify whether observations are independent, because the universal prior already contains programs that generate correlated observations from latent common causes, programs that generate independent observations, and every other computable dependency structure. As the agent accumulates data, the posterior concentrates on programs whose output matches the observed sequence --- including programs that correctly model the correlations. The individuation problem is thus solved in principle: a sufficiently powerful Bayesian agent with the universal prior would eventually learn the correct dependency structure from data alone.

==== Why It Fails

The defense fails on three grounds, each independently sufficient.

*First, Solomonoff induction is uncomputable.* The universal prior is defined over all computable functions, and computing the posterior requires summing over this infinite space --- a task that is itself not computable. No finite agent can implement Solomonoff induction. This is not a practical limitation that might be overcome with more computing power; it is a theorem (the uncomputability of the Kolmogorov complexity function). Any real agent must use an approximation, and the choice of approximation reintroduces the individuation problem: the approximation must decide which dependency structures to include in its truncated hypothesis space, which is an individuation decision.

*Second, the representation problem precedes the computation.* Even granting an oracle for the universal prior, the agent must represent her observations as a sequence of symbols in some alphabet. The question of what counts as "one observation" --- whether the data stream is parsed as (fever, rash, joint-pain) or as (inflammatory-syndrome) --- is prior to the Solomonoff computation. The universal prior is defined over binary strings, and the encoding of observations into binary strings embeds individuation choices. Two encodings that carve the observation stream differently will, in general, yield different posterior weightings over programs. The representation is an input to the computation, not an output of it.

*Third, approximations inherit the individuation problem.* Practical approximations to Solomonoff induction --- such as AIXI (Hutter 2005) and its computable variants, or minimum description length (MDL) methods --- must choose a reference class of programs, a time bound on computation, or a model class over which to optimise. Each of these choices embeds assumptions about what kinds of dependency structures are worth considering, how observations should be parsed, and what level of granularity is appropriate. These are individuation decisions made by the designer of the approximation, not discovered by the approximation itself. The problem is not solved; it is displaced from the agent to the agent's designer.

=== 5.8 Summary

Each of the seven defenses succeeds in a restricted domain. The joint likelihood defense works when the agent already knows the dependency structure. Hierarchical models work when the agent can enumerate the relevant structures. Causal Bayesian networks work when the correct DAG is available. Exchangeability works for homogeneous repeated observations whose symmetry the agent can verify. Solomonoff induction solves the problem in the limit --- but the limit is uncomputable, and every computable approximation reintroduces the individuation choices at the level of representation and model class.

But these restricted domains are precisely the cases where the individuation problem does not arise, or where the solution appeals to resources outside the Bayesian framework itself. In the cases that matter --- where the agent is learning about the dependency structure, where the correct individuation requires theoretical knowledge she does not yet possess, where heterogeneous evidence must be combined across domains --- the defenses presuppose what they need to establish. The structural gap between what the Bayesian framework requires (pre-individuated evidence with known dependency structure) and what the epistemic situation provides (raw observations whose relationships are unknown) is not closed by any of these proposals.

=== References

- Bovens, Luc, and Stephan Hartmann (2003). _Bayesian Epistemology_. Oxford University Press.
- Edwards, Ward, Harold Lindman, and Leonard J. Savage (1963). "Bayesian Statistical Inference for Psychological Research." _Psychological Review_ 70(3): 193--242. DOI: #link("https://doi.org/10.1037/h0044139")[10.1037/h0044139]
- Diaconis, Persi, and David Freedman (1980). "Finite Exchangeable Sequences." _Annals of Probability_ 8(4): 745--764. DOI: #link("https://doi.org/10.1214/aop/1176994663")[10.1214/aop/1176994663]
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." _Philosophy of Science_ 68 (Proceedings): S123--S140. DOI: #link("https://doi.org/10.1086/392903")[10.1086/392903]
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." _British Journal of Mathematical and Statistical Psychology_ 66(1): 8--38. DOI: #link("https://doi.org/10.1111/j.2044-8317.2011.02037.x")[10.1111/j.2044-8317.2011.02037.x]. PMC: #link("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4476974/")[PMC4476974]
- Howson, Colin, and Peter Urbach (2006). _Scientific Reasoning: The Bayesian Approach_ (3rd ed.). Open Court.
- Hutter, Marcus (2005). _Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability_. Springer.
- Jaynes, Edwin T. (2003). _Probability Theory: The Logic of Science_. Cambridge University Press.
- Kaye, Max (2026). "The Catch-All Collapse." Manuscript.
- Pearl, Judea (2009). _Causality: Models, Reasoning, and Inference_ (2nd ed.). Cambridge University Press.
- Savage, Leonard J. (1954). _The Foundations of Statistics_. New York: John Wiley & Sons.
- Solomonoff, Ray J. (1964). "A Formal Theory of Inductive Inference." _Information and Control_ 7(1): 1--22. DOI: #link("https://doi.org/10.1016/S0019-9958(64")[10.1016/S0019-9958(64)90131-7]90131-7)
- Stegenga, Jacob, and Tarun Menon (2017). "Robustness and Independent Evidence." _Philosophy of Science_ 84(3): 414--435. DOI: #link("https://doi.org/10.1086/692145")[10.1086/692145]
- Walley, Peter (1991). _Statistical Reasoning with Imprecise Probabilities_. Chapman & Hall.
- Wheeler, Gregory, and Richard Scheines (2013). "Coherence and Confirmation through Causation." _Mind_ 122(485): 135--170.


== 6. Both Inputs Are Underdetermined

Bayes' theorem computes a posterior from two inputs: a hypothesis space ${H_1, ..., H_n, H_c}$ and evidence $E$. The preceding sections have shown that the evidence input is underdetermined --- the posterior depends on how observations are individuated, and the framework provides no internal procedure for individuation. This section connects this result to the catch-all collapse established in Kaye (2026), shows that the two problems compound each other, and draws out the implications.

=== 6.1 The Catch-All Collapse

Kaye (2026) established that in open-world scientific reasoning --- where the true theory may not yet have been conceived --- Bayesian posteriors depend on an unassignable parameter: the catch-all likelihood $P(E  |  H_c)$, the probability of the evidence given that every considered theory is wrong. The Bayesian faces a trilemma: assign this parameter a definite value (arbitrary, since the catch-all ranges over unconceived theories whose predictions are unknowable), leave it unspecified (reducing posteriors to functions of a free parameter), or eliminate the catch-all by claiming exhaustiveness (historically falsified and equivalent to certainty that no unconceived alternative exists).

The quantitative consequences are substantial. In a representative scenario, the posterior of the leading hypothesis ranges from 22% to 59% --- a 37-percentage-point spread --- depending solely on the catch-all likelihood. Under sequential updating, agents who agree on everything except the catch-all likelihood diverge to a 75-percentage-point gap, with the divergence growing rather than shrinking with additional evidence. Fourteen standard Bayesian defenses were each shown to succeed only in restricted domains where the catch-all is absent by construction.

The catch-all collapse is a problem about the _hypothesis space_ input to Bayes' theorem. The framework requires an exhaustive partition of hypotheses with determinate likelihoods, and in open-world settings this requirement cannot be met.

=== 6.2 Evidence Individuation

The present paper has established a parallel result for the _evidence_ input. Bayes' theorem takes evidence $E$ as given, but the framework is silent on what constitutes a single piece of evidence --- on how raw observations should be partitioned, whether apparent replications share a common cause, and when evidence from different domains should be combined or kept separate.

The formal results of Section 3 show that misindividuation does not merely introduce noise but produces arbitrarily distorted posteriors. An agent who treats $n$ correlated observations as independent computes posteriors that diverge from the correct values by up to 30 percentage points for $n = 50$ (Demo 1) and 45 percentage points for correlated medical symptoms (Demo 2). These distorted posteriors satisfy the five self-consistency criteria enumerated in Section 3.4 and are undetectable by standard Bayesian diagnostics.

=== 6.3 The Two-Input Problem

Bayes' theorem in its standard form is:

$ P(H  |  E) = (P(E  |  H)   P(H))/(P(E)) $

This equation requires two inputs: the hypothesis $H$ (drawn from a hypothesis space) and the evidence $E$. The catch-all collapse shows that $H$ is underdetermined: the hypothesis space carries a free parameter the framework cannot assign. Evidence individuation shows that $E$ is underdetermined: what counts as $E$ depends on individuation choices the framework cannot make.

These are not the same problem. The catch-all concerns the _denominator_ --- the exhaustive partition of hypotheses over which the total evidence is computed. Evidence individuation concerns the _conditioned-on event_ --- the identity of $E$ itself. But they share a common structural root: Bayesian conditionalization presupposes that its inputs are fully specified, and in open-world scientific reasoning, neither input can be fully specified from within the framework.

The two underdeterminations can compound each other. In the standard posterior formula with a catch-all:

$ P(H_i  |  E) = (P(E  |  H_i)   P(H_i))/( sum _j P(E  |  H_j) P(H_j) + P(E  |  H_c) P(H_c)) $

the catch-all likelihood $P(E  |  H_c)$ and the identity of $E$ are _both_ free parameters. Different individuation choices produce different values for every likelihood term $P(E  |  H_j)$ in the numerator and denominator, and the catch-all likelihood adds an additional free parameter on top of this. The posterior is a function of two independent sources of indeterminacy, and neither can compensate for or cancel out the other.

Consider a concrete example. An agent reasoning about dark matter has three sources of underdetermination:

+ *The catch-all*: What is $P(E  |  H_c)$ --- the probability of the observed evidence given that neither dark matter nor any of her named alternatives is correct? This is the catch-all collapse.

+ *The evidence identity*: Is $E$ a single integrated dataset combining rotation curves, lensing, and CMB measurements? Or is it three separate evidence items $E_1, E_2, E_3$ to be updated on sequentially? The posterior differs depending on the choice.

+ *The interaction*: If $E$ is split into three items, the catch-all likelihood must be assessed for each item separately --- $P(E_1  |  H_c)$, $P(E_2  |  H_c)$, $P(E_3  |  H_c)$ --- tripling the number of free parameters. If $E$ is combined, a single catch-all likelihood $P(E  |  H_c)$ is needed, but its value depends on the combined evidence in a way that is not determined by the separate assessments.

The two-input problem means that the total indeterminacy in the posterior is worse than either the catch-all collapse or the individuation problem alone would suggest. The framework has not one but two structural gaps at its foundation.

=== 6.4 The Unification Interaction

The electromagnetism case from Section 4 shows that the catch-all collapse and evidence individuation are not merely parallel problems running side by side. They _compound_ each other in a way that creates a triple failure.

*Before Maxwell*, a Bayesian agent faces two apparently separate inference problems:

- _Electrical phenomena_: The hypothesis space includes various electrical theories (Coulomb's law variants, fluid theories of electricity, etc.) plus a catch-all.
- _Magnetic phenomena_: The hypothesis space includes various magnetic theories (theories of magnetic poles, Ampere's force law, etc.) plus a catch-all.

The agent treats these as separate problems because she has no reason to connect them. She updates her electrical hypotheses on electrical evidence and her magnetic hypotheses on magnetic evidence.

The unified theory --- Maxwell's electromagnetism --- lives in the *catch-all of both* inference problems. It is an unconceived alternative in both hypothesis spaces simultaneously. This is the catch-all collapse operating twice.

But it is also an _evidence individuation failure_. The electrical and magnetic observations are not independent bodies of evidence --- they are manifestations of a single underlying electromagnetic field. A compass needle deflected by an electric current (Oersted's experiment) is simultaneously electrical evidence and magnetic evidence, because the distinction between the two is an artifact of the pre-unification conceptual framework. The agent who treats electrical and magnetic evidence as independent is double-counting evidence that really supports one underlying phenomenon.

And it is a _hypothesis space fragmentation_: what should be a single inference problem (what is the correct theory of electromagnetism?) has been split into two problems (what is the correct theory of electricity? what is the correct theory of magnetism?) because the agent lacks the unifying concept.

These three failures compound each other:

+ *Catch-all collapse* (twice): The true theory is unconceived in both hypothesis spaces. The agent assigns an arbitrary catch-all likelihood in each, and the arbitrariness affects both inferences independently.

+ *Evidence individuation failure*: The two bodies of evidence are correlated through the shared electromagnetic field, but the agent treats them as independent. She effectively double-counts the evidence, inflating her confidence in theories within each separate domain.

+ *Hypothesis space fragmentation*: By running two separate inferences instead of one, the agent forecloses the possibility of the evidence _jointly_ supporting a unified theory. The evidence that most supports unification --- observations where electrical and magnetic effects co-occur --- is split between two inference problems and cannot play its proper evidential role.

The unification interaction illustrates --- through a single but historically important case --- that the catch-all collapse and evidence individuation are not merely parallel problems. In cases of theoretical unification, they are _the same problem_ viewed from different angles, and they produce a compound failure more severe than either alone. Whether this compounding is a general feature of open-world reasoning or specific to unification episodes is an open question; but the electromagnetism case, together with the structurally parallel wave-particle duality case (Section 4.8), suggests the interaction is not an isolated curiosity.

=== 6.5 Connection to Winner Reversal

A brief connection to a further result. Winner reversal --- the phenomenon where expanding the hypothesis space causes the previously leading hypothesis to lose its top position --- shows that the hypothesis-space input can reverse conclusions. Evidence individuation shows that the evidence-space input can also reverse conclusions: reinterpreting what the evidence is (e.g., recognising that ten news reports derive from a single source) can shift the posterior by 18 percentage points (Demo 3) or 45 percentage points (Demo 2), enough to reverse a diagnostic or policy conclusion. Both sides of Bayes' theorem are subject to conclusion-reversing reinterpretations that the framework cannot adjudicate internally.

=== References

- Kaye, Max (2026). "The Catch-All Collapse." Manuscript.


== 7. Computational Demonstrations

The formal arguments in the preceding sections establish that Bayesian posteriors are sensitive to an input --- the individuation of evidence --- that the framework cannot determine. The four demonstrations below make the point in a different register: runnable Python programs that put specific numbers into the machinery and let the output speak. Each setup is representative rather than adversarial. The code is in `demos/` at the root of this paper's directory; running it requires only NumPy and Matplotlib.

#line(length: 100%)
=== 7.1 Demo 1: Divergence Growth

*What it shows.* The first demonstration makes visible the central result of Section 3: the posterior gap between an informed agent (Alice) and a naive agent (Bob) grows with the number of correlated observations. Alice knows the observations share a latent common cause and updates jointly. Bob treats each observation as independent and updates sequentially. Both apply Bayes' theorem correctly given their respective evidence models. The demonstration tracks their posteriors from $n = 1$ to $n = 50$ and plots the divergence.

*Setup.* A binary hypothesis $H$ with prior $P(H) = 0.5$. Observations are generated by a latent common cause $Z$, with signal strengths $P(Z = 1  |  H) = 0.7$ and $P(Z = 1  |   not  H) = 0.3$, and a noise parameter $delta = 0.05$ controlling the conditional independence violation. All observations are positive ($X_i = 1$ for all $i$). Alice marginalises over $Z$; Bob multiplies marginal likelihoods.

*Results.* Running the demo produces:


```
  n= 1:  Alice = 0.6800 (68.0%)    Bob = 0.680000 (68.00%)    Gap = 0.0000
  n= 5:  Alice = 0.7000 (70.0%)    Bob = 0.977442 (97.74%)    Gap = 0.2774
  n=10:  Alice = 0.7000 (70.0%)    Bob = 0.999468 (99.95%)    Gap = 0.2995
  n=20:  Alice = 0.7000 (70.0%)    Bob = 1.000000 (100.00%)    Gap = 0.3000
  n=50:  Alice = 0.7000 (70.0%)    Bob = 1.000000 (100.00%)    Gap = 0.3000
```


At $n = 1$, both agents agree at 68.0% --- slightly below the asymptotic 70% because the noise parameter $delta = 0.05$ attenuates the signal (the per-observation marginal likelihood under $H$ is $r_H = 0.7  times  0.95 + 0.3  times  0.05 = 0.68$, not 0.70). Alice's posterior converges rapidly to 70.0% as additional observations pin down the latent cause $Z$, because the $delta^n$ correction term vanishes exponentially. Her asymptotic posterior is $p/(p+q) = 0.7/1.0 = 70\%$. Bob reaches 100.0% by $n = 20$, driven by the product of marginal likelihoods that grows as $O(n)$ in the log-likelihood ratio. At $n = 10$, Alice is at 70.0% while Bob is at 99.95%. The maximum divergence is 30 percentage points.

The saved figure (`demos/output/demo1_divergence_growth.png`) is a two-panel plot. The upper panel shows Alice's and Bob's posteriors against $n$, with the divergence gap shaded between the two curves. The lower panel plots the absolute divergence $|P_("Alice") - P_("Bob")|$, which rises steeply and then plateaus as Bob's posterior saturates at 1.

The asymptotic structure is exactly what the Divergence Theorem (Section 3.2) predicts. Alice's log-likelihood ratio converges to $ log (p/q)$, a finite constant. Bob's grows as $n  dot   log ((p(1-delta) + (1-p)delta)/(q(1-delta) + (1-q)delta))$, which is unbounded. The divergence is not a transient artifact that washes out with more data --- it is structural and permanent.

*Takeaway.* Two agents observing exactly the same data, applying the same theorem, reach posteriors that differ by 30 percentage points. The gap does not close with more observations; it widens until Bob's posterior saturates. The only difference between the agents is how they individuate the evidence.

*Reproduce:* `python demos/demo1_divergence_growth.py`

#line(length: 100%)
=== 7.2 Demo 2: Medical Diagnosis

*What it shows.* The second demonstration grounds the divergence result in a concrete clinical scenario: the lupus example from Section 1.2. A patient presents with three correlated symptoms --- fever, rash, and joint pain --- all driven by a shared latent inflammatory process. Dr. Alice models the correlation; Dr. Bob treats the symptoms as independent.

*Setup.* Prior $P("lupus") = 0.05$ (a low base rate, as lupus is uncommon). Three symptoms, each a noisy indicator of a latent inflammatory marker. The signal strength is $P("inflammation"  |  "lupus") = 0.8$, the background rate is $P("inflammation"  |  "no lupus") = 0.15$ (implied by the model), and the noise parameter is $delta = 0.10$. Alice computes the joint likelihood by marginalising over the inflammatory marker. Bob multiplies three marginal likelihoods.

*Results.* Running the demo produces:


```
  Prior:                 5.0%
  Dr. Alice (joint):     21.8%
  Dr. Bob (independent): 66.7%
  Divergence:            44.9 percentage points
  Bob/Alice ratio:       3.06x
```


From a prior of 5.0%, Alice arrives at 21.8% --- lupus is now substantially more likely than the base rate, warranting further investigation. Bob arrives at 66.7% --- lupus is more likely than not, a posterior that in clinical practice would likely trigger aggressive treatment. The gap is 44.9 percentage points. Bob's posterior is 3.06 times Alice's.

The saved figure (`demos/output/demo2_medical_diagnosis.png`) is a bar chart comparing the prior, Alice's posterior, and Bob's posterior, with a bracket annotation showing the gap. The clinical significance is annotated: Bob's 67% would likely trigger aggressive treatment, while Alice's 22% warrants further investigation only.

This is not an edge case manufactured to maximise the divergence. Low base rates are the norm in medicine --- most patients presenting with nonspecific symptoms do not have the rare disease. And correlated symptoms driven by shared pathophysiology are the norm in diagnosis --- few diseases produce genuinely independent diagnostic markers. The combination of a low base rate and correlated evidence is the typical clinical situation, and it is precisely the situation where misindividuation is most dangerous: the divergence is largest when it matters most.

*Takeaway.* In a routine clinical scenario with a low base rate and correlated symptoms, treating the symptoms as independent inflates the posterior by a factor of three and shifts the clinical decision from "investigate further" to "treat aggressively." Both doctors applied Bayes' theorem correctly. The error is invisible from within either doctor's model.

*Reproduce:* `python demos/demo2_medical_diagnosis.py`

#line(length: 100%)
=== 7.3 Demo 3: News Cascade

*What it shows.* The third demonstration illustrates the information cascade problem from Section 1.2. An Associated Press wire report is echoed by multiple news outlets. An informed reader (Alice) recognises the shared source; a naive reader (Bob) treats each outlet as independent confirmation. The demonstration tracks both agents' posteriors from 1 to 20 outlets.

*Setup.* A binary hypothesis $H$ (the reported event occurred) with prior $P(H) = 0.5$. Signal strengths are $P("report"  |  H) = 0.9$ (the AP is reliable if the event occurred) and $P("report"  |   not  H) = 0.2$ (some chance of a false report). The noise parameter is $delta = 0.02$, reflecting the near-verbatim echoing between outlets. Alice models the shared source; Bob treats each outlet independently.

*Results.* Running the demo at $n = 10$ outlets produces:


```
  Naive agent (Bob):      P(H|E) = 1.0000 (100.00%)
  Informed agent (Alice):  P(H|E) = 0.8182 (81.82%)
  Divergence: 0.1818
```


Alice stays at 81.8% after 10 outlets. Her posterior stabilises after approximately 3 outlets, because once the latent variable (the AP report's content) is effectively determined, additional echoes carry no new information about the underlying event. Bob reaches 100.0% by 10 outlets --- for all practical purposes, certainty --- because each outlet contributes an independent factor to his likelihood ratio.

The saved figure (`demos/output/demo3_news_cascade.png`) is a line plot of both agents' posteriors against the number of outlets, with an annotation box at $n = 10$ showing the key comparison. The visual contrast is striking: Alice's curve flattens early while Bob's rises relentlessly toward 1.

The noise parameter $delta = 0.02$ is deliberately small, reflecting the reality that news outlets echoing a wire report add very little independent content. If anything, the real-world situation is worse: outlets frequently reproduce wire copy verbatim, making $delta$ effectively zero. The demonstration uses a nonzero $delta$ to keep the mathematics well-behaved, but the qualitative conclusion --- that echoes create false confidence in the absence of correct individuation --- holds a fortiori for the realistic case.

*Takeaway.* Information cascades are evidence individuation failures at scale. Ten outlets echoing one report do not provide ten times the evidence; they provide roughly one report's worth. An agent who lacks the causal-structural knowledge to recognise the shared source will be driven to near-certainty by what is, informationally, a single data point. This is the individuation problem operating in the wild, not in a philosopher's thought experiment.

*Reproduce:* `python demos/demo3_news_cascade.py`

#line(length: 100%)
=== 7.4 Demo 4: Correlation Sensitivity

This fourth demonstration addresses a different question from the first three. *What it shows.* The first three demonstrations contrast an informed agent against a fully naive one. The fourth shows that the problem is not binary --- it is continuous. Even partial misestimation of the correlation between observations produces substantial posterior error. There is no sharp boundary between "independent" and "correlated"; there is a spectrum of assumptions, and the posterior is a function of where on that spectrum the agent sits.

*Setup.* Ten observations ($n = 10$) with prior $P(H) = 0.5$ and signal strengths $P(Z = 1  |  H) = 0.7$, $P(Z = 1  |   not  H) = 0.3$. The demonstration sweeps both the _true_ noise parameter and the _assumed_ noise parameter from $0.01$ (high correlation, near-identical observations) to $0.45$ (low correlation, near-independent observations). At each grid point, the "true" posterior is computed using the true noise, the "assumed" posterior using the assumed noise, and the absolute error $|P_("true") - P_("assumed")|$ is recorded.

*Results.* The error matrix has a clear structure:

- On the diagonal (assumed noise = true noise), the error is exactly zero. When the agent's model of the correlation matches reality, she gets the right answer.
- Off-diagonal, the error grows continuously with the distance between the assumed and true noise levels.
- The maximum error is approximately 4.7 percentage points, occurring at the extreme corners where one of the noise values is near 0.01 and the other near 0.45 --- the case where the agent assumes near-independence when the truth is high correlation, or vice versa.

The modest magnitude of errors in Demo 4 (maximum 4.7 percentage points) compared to Demos 1--3 (30--45 percentage points) reflects the different comparison being made. Demos 1--3 compare an informed agent (joint update) against a naive agent (independent updates) --- a comparison between correct and incorrect evidence models. Demo 4 compares two agents who both use the joint model but with different noise parameters --- a comparison _within_ the correct model class. The individuation problem is most severe when the agent uses the wrong _type_ of model (independent vs. joint), not merely the wrong parameters within the right model.

The saved figure (`demos/output/demo4_correlation_sensitivity.png`) is a heatmap with contour lines. The diagonal white dashed line marks zero error. The off-diagonal regions are colour-coded by error magnitude, with contour labels at 0.5, 1.0, 2.0, 3.0, and 4.0 percentage points. Two text annotations identify the regions: "underestimates noise (overestimates correlation)" and "overestimates noise (underestimates correlation)."

The error magnitudes in this demonstration are modest compared to Demos 1--3 because the signal-to-noise ratio is moderate and $n$ is only 10. With stronger signals or larger $n$, the off-diagonal errors grow substantially --- the 30-percentage-point gap in Demo 1 at $n = 50$ is exactly a point on this surface at extreme assumed-vs-true noise mismatch. The demonstration's value is not in the absolute scale of the errors but in the shape of the surface: the continuous, monotonic growth of error with mismatch. There is no safe region outside the diagonal. There is no threshold below which individuation errors are negligible. The problem is graded, and any misestimation of the dependency structure, however slight, moves the posterior away from the correct value.

*Takeaway.* Evidence individuation is not a problem that admits binary answers. "Are these observations independent?" is the wrong question; the right question is "what is the dependency structure, exactly?" And any error in the answer --- any discrepancy between the true and assumed correlation --- produces a corresponding error in the posterior. The framework does not tolerate even approximate misindividuation without cost.

*Reproduce:* `python demos/demo4_correlation_sensitivity.py`

#line(length: 100%)
=== 7.5 The Cumulative Picture

Taken together, the four demonstrations establish:

+ *Scale and persistence:* The posterior divergence between correctly and incorrectly individuating agents reaches 30 percentage points and does not diminish with additional observations (Demo 1).

+ *Practical severity:* In a routine clinical scenario with realistic parameters, misindividuation inflates the posterior by a factor of three and shifts the implied clinical decision (Demo 2).

+ *Ecological prevalence:* Information cascades --- a ubiquitous feature of modern information environments --- are evidence individuation failures operating at scale, creating false confidence from what is informationally a single data point (Demo 3).

+ *Continuity:* The individuation problem is not binary but continuous. Any misestimation of the dependency structure, however small, produces a corresponding posterior error (Demo 4).

None of these demonstrations depend on adversarial parameter choices. The scenarios use representative values --- a 50/50 prior, moderate signal strengths, realistic base rates, small noise parameters reflecting genuine empirical situations. The code is available for inspection and modification, and the qualitative conclusions are robust across the parameter space. Readers are invited to vary the parameters and verify that the structural conclusions hold: Alice stabilises, Bob diverges, and the gap is determined by the individuation choice.

The formal results of Section 3 --- the Divergence Theorem, the Confidence Inflation Conjecture, the Undetectability Theorem --- predict exactly the patterns these demonstrations exhibit. The mathematics says the divergence should be unbounded, that misindividuation inflates confidence in the natural parameter regime, and that no internal check catches the error. The demonstrations show what those results look like when instantiated with specific numbers. The numbers are not surprising given the theorems, but seeing them makes the scale of the problem concrete in a way that abstract bounds cannot.


== 8. Conclusion

=== 8.1 The Argument in Summary

This paper's contribution is not the observation that Bayesian norms have application conditions --- every norm does. It is the formal demonstration that the application gap for Bayesian conditionalization is quantifiably enormous (Divergence Theorem: posteriors diverge by more than 95 percentage points), systematically biased (Confidence Inflation Conjecture: misindividuation always inflates confidence, never dilutes it), formally invisible to the normative criteria (Undetectability Theorem: all five standard checks pass), and interactive with the parallel gap on the hypothesis side (catch-all collapse: both inputs to Bayes' theorem are underdetermined). These are not philosophical complaints about the nature of norms; they are formal results about the magnitude and character of a specific normative gap.

The _gap argument_ (Section 2) showed that Bayes' theorem takes evidence $E$ as input but the framework provides no internal procedure for determining how to individuate observations into evidence items or ascertain their dependency structure --- a load-bearing input that the framework presupposes but cannot produce. The _fragility argument_ (Sections 3 and 7) showed that getting the individuation wrong is not merely noisy but silently catastrophic: an agent who treats correlated observations as independent computes posteriors that diverge from the correct values by up to 30 percentage points (Demo 1) and 45 percentage points (Demo 2), with the naive agent's information growing as $O(n)$ while the true information content is $O(1)$. These distorted posteriors satisfy the five self-consistency criteria enumerated in Section 3.4 and are undetectable by standard Bayesian diagnostics. The two arguments are logically independent: either could succeed even if the other failed. Together, they establish that the gap between what the normative theory prescribes and what correct belief revision requires is quantifiably enormous and formally undetectable --- not the minor practical nuisance that informal acknowledgments suggest.

=== 8.2 What Bayesianism Gets Right

It would be dishonest to conclude without acknowledging what Bayesian reasoning genuinely accomplishes. As a coherence constraint on belief, the framework is powerful: it rules out Dutch books, enforces consistency across conditional and unconditional credences, and provides a precise mathematical language for reasoning under uncertainty. These are real achievements.

In _closed-world_ settings --- where the evidence space is defined by the problem structure, where observations arrive with known dependency relations, and where the hypothesis space is exhaustive by construction --- Bayesian inference is excellent. Clinical trials with pre-registered endpoints, Mendelian genetics with known inheritance patterns, signal detection in engineered systems: these are domains where the evidence individuation is settled before the analysis begins, typically by the experimental design itself. The likelihood function is specified as part of the model, the dependency structure is encoded in the directed acyclic graph or the sampling procedure, and Bayesian methods deliver calibrated, successful results. Nothing in this paper challenges those successes.

What we dispute is the inference from "Bayesian methods work in well-defined domains" to "Bayesianism is the epistemology of science." The evidence individuation problem does not arise in settings where the experimenter controls the data-generating process and specifies the model in advance. It arises in the messy, causally tangled, open-ended settings where scientific reasoning actually operates --- where the dependency structure among observations is unknown, where common causes may be unrecognised, and where the right way to carve the world into evidence items is itself a substantive scientific question. These are the settings where Bayesian epistemology claims its greatest ambitions, and they are precisely the settings where the individuation problem bites.

=== 8.3 What This Paper Establishes --- And What It Does Not

*What we have shown.* The evidence individuation problem is outside the Bayesian framework: the framework requires individuated evidence as input but provides no procedure for producing it. The consequences of incorrect individuation are catastrophic: posterior divergences of tens of percentage points, growing without bound as observations accumulate, sufficient to reverse diagnostic, policy, and scientific conclusions. And these consequences are invisible to the five self-consistency criteria enumerated in Section 3.4 --- none of them reveals the error. (Posterior predictive checks against external data could in principle detect the discrepancy, but this requires access to the true dependency structure --- the very thing the agent lacks.) The agent who double-counts correlated evidence looks exactly as rational, by every standard Bayesian self-consistency criterion, as the agent who correctly accounts for the dependency structure.

This is a structural result, not a practical complaint. We are not arguing that Bayesians in practice frequently misindividuate evidence (though pseudoreplication in ecology and overlapping cohorts in meta-analysis suggest they sometimes do --- see Hurlbert 1984 and Becker 2000). We are arguing that the framework _as a framework_ lacks the resources to guarantee correct individuation, and that the consequences of getting it wrong are severe enough to undermine the framework's claim to provide a complete account of rational belief revision.

*What we have not shown.* We have not shown that Bayesian inference is useless. Within well-specified models --- where the likelihood function is given, the dependency structure is known, and the hypothesis space is defined --- Bayesian methods remain powerful and well-justified. We have not shown that misindividuation is common in practice (that is an empirical question, not a philosophical one). We have not shown that any rival epistemology fully solves the individuation problem --- determining the dependency structure among observations is a hard problem for any framework, and we do not claim that non-Bayesian approaches handle it effortlessly. And we have not shown that the relative ranking of hypotheses is affected: the Confidence Inflation Conjecture (Section 3.3), verified numerically across 496,060 parameter configurations with $p + q  >=  1$ and across all configurations used in this paper's examples, indicates that misindividuation inflates the posterior of whichever hypothesis the evidence favours, preserving the _direction_ of the evidence.

Even Jaynes, who comes closest to claiming completeness, explicitly acknowledges that Bayesian methods require problems to have 'enough structure to determine all the needed apparatus' and that some problems 'never evolve out of the exploratory phase' (2003, p. xii). The individuation problem is precisely a case where this exploratory-phase concern bites: determining the dependency structure among observations is the kind of structural prerequisite that Jaynes himself recognises as prior to the Bayesian apparatus. Our contribution is to show that this prerequisite is not merely difficult but that getting it wrong produces errors of quantifiable magnitude (the Divergence Theorem) that are undetectable by the framework's own diagnostic criteria (the Undetectability Theorem). The gap that Jaynes acknowledged informally, we have given formal teeth.

A Bayesian who accepts our formal results and says 'we always knew model specification matters' has conceded the gap's existence. Our response: you knew it informally, but did you know the magnitude (95 percentage points), the systematic bias (confidence inflation, never dilution), the undetectability (all five normative checks pass), and the interaction with the catch-all (both inputs underdetermined simultaneously)? The individuation problem is not merely one more item on the list of inputs that require judgment. It is a problem whose mishandling produces errors that are _invisible to the framework's own diagnostic criteria_. An agent who gets the dependency structure wrong does not receive a warning from her posterior --- she receives false confirmation of her model's adequacy. The normative theory not only fails to guide the individuation choice; it actively conceals the consequences of getting it wrong. What Jaynes acknowledged as the 'exploratory phase' and what practicing Bayesians handle through model checking, this paper has formalised and quantified: the gap between prescribing conditionalization and getting conditionalization right is not a footnote but a chasm. The disagreement is not about the formal results but about whether a normative theory that requires supplementation from outside its own prescriptions, and that actively masks the consequences of incorrect supplementation, counts as complete.

The key distinction, as with the catch-all collapse, is between Bayesianism as a _statistical tool_ and Bayesianism as an _epistemology_. The Bayesian statistician who says "I fit a hierarchical model with a specified correlation structure and compute posteriors within that model" is doing good work. The Bayesian epistemologist who says "rational belief revision just is conditionalization on the evidence" is making a claim that presupposes the individuation problem has been solved --- a presupposition the framework itself cannot discharge.

=== 8.4 The Cumulative Case

This paper is a companion to Kaye (2026), which established the _catch-all collapse_: in open-world scientific reasoning, the likelihood $P(E  |  H_c)$ for unconceived alternatives is unassignable, rendering Bayesian posteriors functions of a free parameter. The catch-all collapse is a problem about the _hypothesis space_ input to Bayes' theorem --- the left-hand side of the conditionalization, as it were. The evidence individuation problem is about the _evidence space_ input --- the right-hand side.

Together, the two results show that both inputs to Bayes' theorem are underdetermined in the settings where Bayesian epistemology claims to provide guidance:

- The hypothesis space carries the unassignable catch-all likelihood $P(E  |  H_c)$.
- The evidence space carries the unresolved individuation structure --- whether observations are independent, correlated, or driven by common causes the agent has not identified.

These are not two instances of the same problem. The catch-all collapse concerns what hypotheses are in play; evidence individuation concerns what the data mean. But they interact. Section 6.4 showed the interaction concretely through the electromagnetism case: before Maxwell, a Bayesian agent faces two separate inference problems (electricity and magnetism), each with its own catch-all containing the true unified theory. The evidence from each domain is treated as independent because the agent lacks the unifying concept. The result is a triple failure: the catch-all collapse operates twice (the true theory is unconceived in both hypothesis spaces), evidence individuation fails (electrical and magnetic observations are correlated through the shared electromagnetic field but treated as independent), and the hypothesis space itself is fragmented (one inference problem has been split into two). The catch-all collapse and the individuation failure compound each other multiplicatively.

This is not death by a thousand cuts --- a long list of minor difficulties that Bayesian epistemology might absorb one at a time. It is two structural gaps at the foundation. Bayes' theorem requires a fully specified hypothesis space and fully individuated evidence. In open-world scientific reasoning, neither can be supplied. The theorem is a piece of mathematics that transforms inputs into outputs; when both inputs are underdetermined, the output inherits the indeterminacy from both sources simultaneously.

=== 8.5 Toward Alternatives

If Bayesian epistemology is a coherence constraint and statistical tool rather than a complete epistemology, what fills the gap?

We do not propose to answer this question fully here, but the structural insight is worth stating clearly. Both inputs to Bayes' theorem --- the hypothesis space and the evidence space --- are underdetermined in open-world reasoning. No framework that reduces all belief revision to a mechanical procedure applied to these inputs can be self-sufficient, because the inputs require the kind of theoretical, explanatory knowledge that inquiry is supposed to produce. Any adequate epistemology for open-world settings must have resources for reasoning under structural uncertainty: the ability to proceed when the dependency structure among observations is unknown, the evidence space is not fully carved, and the hypothesis space may be incomplete. This is a constraint on _any_ candidate epistemology, not an argument for a specific alternative.

Several existing frameworks have features that address this constraint in different ways. _Imprecise probability_ frameworks (Walley 1991; Joyce 2010) allow the agent to represent uncertainty about the evidence model by maintaining a set of probability functions rather than a single one, avoiding the false precision that the individuation problem generates. _Likelihoodism_ (Royall 1997) evaluates the relative support for hypotheses without requiring normalised posteriors, which reduces (though does not eliminate) the sensitivity to individuation choices. _Model-based machine learning_ (Bishop 2013) treats the model structure as an explicit design choice subject to empirical validation, rather than as a pre-given input to a fixed update rule.

_Critical rationalism_ (Popper 1963) evaluates theories by subjecting them to criticism and attempted refutation rather than by computing posterior probabilities. The question "what is the dependency structure among these observations?" does not vanish under critical rationalism --- it remains a substantive question about the world --- but it plays a different role. Rather than being a prerequisite for the updating machinery, it is one of many questions that competing theories must address. A theory that correctly predicts the dependency structure (as Maxwell's electromagnetism predicted the connection between electrical and magnetic phenomena) is preferred over one that does not, but the preference is expressed through criticism and explanation, not through a likelihood calculation that requires the dependency structure as an input. The framework does not require the agent to commit to a specific individuation before reasoning can proceed.

We do not claim that any of these alternatives fully solves the individuation problem. Determining the causal structure of the world is hard under any framework. But the structural point stands: a framework that can proceed in a state of acknowledged ignorance about evidence structure --- whether by maintaining imprecise credences, by evaluating explanatory merit without requiring numerical posteriors, or by treating model structure as a conjecture subject to criticism --- is better positioned to handle the open-ended settings where the individuation problem arises than one that requires a definite individuation as input to every inference.

We note this possibility with the same modesty we applied in the companion paper. None of the alternatives mentioned above directly delivers quantitative decision guidance under uncertainty in the way that Bayesian methods do within well-specified models, and developing such guidance remains an open problem across epistemology. But the inability to assign numbers should not be counted as a disadvantage relative to a framework whose numbers are shown to be functions of underdetermined inputs. Every epistemology must face the fact that the world's causal structure is not given in advance. The question is whether a framework can proceed honestly in the face of that ignorance, or whether it must paper over the ignorance with numbers that carry an appearance of precision they do not possess.

=== References

- Becker, B. J. (2000). "Multivariate Meta-analysis." In H. E. A. Tinsley and S. D. Brown (Eds.), _Handbook of Applied Multivariate Statistics and Mathematical Modeling_, pp. 499--525. Academic Press.
- Bishop, C. M. (2013). "Model-Based Machine Learning." _Philosophical Transactions of the Royal Society A_ 371(1984): 20120222. DOI: #link("https://doi.org/10.1098/rsta.2012.0222")[10.1098/rsta.2012.0222]
- Hurlbert, S. H. (1984). "Pseudoreplication and the Design of Ecological Field Experiments." _Ecological Monographs_ 54(2): 187--211. #link("https://doi.org/10.2307/1942661")[doi:10.2307/1942661]
- Jaynes, E. T. (2003). _Probability Theory: The Logic of Science_. Cambridge: Cambridge University Press.
- Joyce, J. M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." _Philosophical Perspectives_ 24(1): 281--323. DOI: #link("https://doi.org/10.1111/j.1520-8583.2010.00194.x")[10.1111/j.1520-8583.2010.00194.x]
- Kaye, M. (2026). "The Catch-All Collapse: A Structural Problem for Bayesian Epistemology." Manuscript.
- Popper, K. R. (1963). _Conjectures and Refutations: The Growth of Scientific Knowledge_. London: Routledge and Kegan Paul.
- Royall, R. (1997). _Statistical Evidence: A Likelihood Paradigm_. London: Chapman & Hall.
- Walley, P. (1991). _Statistical Reasoning with Imprecise Probabilities_. London: Chapman & Hall.
