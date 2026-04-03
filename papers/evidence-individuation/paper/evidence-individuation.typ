#import "../../../shared/templates/academic-paper.typ": *

#show: paper-template.with(
  title: "The Evidence Individuation Problem",
  subtitle: "A Structural Objection to Self-Sufficient Bayesian Epistemology",
  author: "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)",
  date: "2026",
  abstract: [
    This paper targets orthodox precise-credence Bayesian epistemology construed as a self-sufficient account of rational belief revision. Its normative core --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. We formalise and quantify this gap, showing that it is not a minor practical nuisance but a source of arbitrarily large and diagnostically elusive errors.

We develop two independent arguments. First, a *foundational gap*: Bayes' theorem takes evidence $E$ as input, yet the framework provides no internal procedure for determining how to individuate observations into evidence items. The individuation chosen --- whether a patient's symptoms constitute one observation or three, whether ten news reports sharing a common source represent ten data points or one --- determines the posterior. The framework relies on an input it cannot produce.

Second, a *fragility result*: misindividuation can produce arbitrarily distorted posteriors that are undetectable by the standard self-consistency criteria canvassed here. An agent who treats correlated observations as independent will compute posteriors that satisfy coherence, conditionalization, Dutch book immunity, and the other internal checks discussed below, yet diverge from the correct values by more than 95 percentage points in low-base-rate scenarios. The agent's information scales as $O(n)$ while the true information content is $O(1)$.

These results connect to the catch-all collapse: the catch-all problem shows the likelihood term $P(E  |  H_c)$ is underdetermined for unconceived alternatives; the individuation problem shows the evidence term $E$ itself is underdetermined. Together, they reveal a two-input problem for any view that treats conditionalization alone as a complete epistemology for open-world inquiry.

What is new is the formal characterisation of the gap's magnitude (95 percentage points in a worked low-base-rate case), its directional structure (a broad proved regime of confidence inflation, plus numerical confirmation in all examples discussed here), and the weakness of standard internal Bayesian checks as diagnostics of misindividuation. These are formal results about the character of a specific normative gap, not generic complaints that model specification matters.
  ],
  show-toc: true,
)

= The Evidence Individuation Problem: A Structural Objection to Self-Sufficient Bayesian Epistemology

== Abstract

This paper targets orthodox precise-credence Bayesian epistemology construed as a self-sufficient account of rational belief revision. Its normative core --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. We formalise and quantify this gap, showing that it is not a minor practical nuisance but a source of arbitrarily large and diagnostically elusive errors.

We develop two independent arguments. First, a *foundational gap*: Bayes' theorem takes evidence $E$ as input, yet the framework provides no internal procedure for determining how to individuate observations into evidence items. The individuation chosen --- whether a patient's symptoms constitute one observation or three, whether ten news reports sharing a common source represent ten data points or one --- determines the posterior. The framework relies on an input it cannot produce.

Second, a *fragility result*: misindividuation can produce arbitrarily distorted posteriors that are undetectable by the standard self-consistency criteria canvassed here. An agent who treats correlated observations as independent will compute posteriors that satisfy coherence, conditionalization, Dutch book immunity, and the other internal checks discussed below, yet diverge from the correct values by more than 95 percentage points in low-base-rate scenarios. The agent's information scales as $O(n)$ while the true information content is $O(1)$.

These results connect to the catch-all collapse: the catch-all problem shows the likelihood term $P(E  |  H_c)$ is underdetermined for unconceived alternatives; the individuation problem shows the evidence term $E$ itself is underdetermined. Together, they reveal a two-input problem for any view that treats conditionalization alone as a complete epistemology for open-world inquiry.

What is new is the formal characterisation of the gap's magnitude (95 percentage points in a worked low-base-rate case), its directional structure (a broad proved regime of confidence inflation, plus numerical confirmation in all examples discussed here), and the weakness of standard internal Bayesian checks as diagnostics of misindividuation. These are formal results about the character of a specific normative gap, not generic complaints that model specification matters.


== 1. The Evidence Individuation Problem

Bayes' theorem is a piece of mathematics. Its correctness is not in question. What is in question is whether the theorem, when deployed as an epistemological framework, presupposes something it cannot supply. We will argue that it does: it requires evidence to arrive pre-individuated --- carved into discrete, well-defined items with known dependency relations --- and it provides no internal procedure for performing this individuation. This section introduces the problem, shows why it matters, and previews the two independent arguments we develop in subsequent sections.

=== 1.1 Bayes' Theorem and Its Evidence Assumption

Let $H$ be a hypothesis and $E$ an observation. Bayes' theorem gives the posterior probability of $H$ conditional on $E$:

$ P(H  |  E) = (P(E  |  H)   P(H))/(P(E)) $

The theorem tells you _how_ to update: take your prior $P(H)$, weight it by the likelihood $P(E  |  H)$, normalise, and you have your posterior. The mechanics are elegant and uncontroversial. Every term in the equation has a clear mathematical role.

Throughout this paper, our target is *orthodox precise-credence Bayesian epistemology construed as a self-sufficient account of rational belief revision*. By this we mean the view that rational updating is exhausted by conditionalization on evidence plus the familiar coherence constraints. We do not claim that practicing Bayesians take conditionalization to be the whole of scientific method --- most acknowledge the importance of model specification, experimental design, and other considerations. Our claim is narrower and more specific: the theory's thin normative core --- conditionalize, maintain coherence, avoid Dutch books --- is _silent_ on the individuation question, and an agent who follows these prescriptions perfectly can still be wrong by 95 percentage points. The problem is not that Bayesians are unaware of model specification; it is that this self-sufficient version of the theory provides no internal guidance on it.

This self-sufficiency thesis is not always stated in maximal form, but it recurs often enough to be a live target. Strevens writes that Bayes' rule "offers itself as the complete story as to how to take evidence into account" (2006, p. 3). Jaynes (2003, p. xi) goes furthest, describing probability theory as "the unique consistent rules for conducting inference of any kind," though he immediately qualifies this by acknowledging a pre-Bayesian "exploratory phase" in which "the Bayesian apparatus is not yet available" and which "some [problems] never evolve out of" (p. xii). These are not fringe formulations; they express a recurring ambition to treat conditionalization plus coherence as a complete account of rational belief revision once the inputs are in hand.

How strongly is this ambition endorsed? The positions range widely. Earman (1992, p. 1) characterises the strong Bayesian as "an imperialistic apostle in insisting that every sin and virtue in confirmation theory should be explained in Bayesian terms," while acknowledging his own doubts about "the imperialistic ambitions of Bayesianism." Howson and Urbach (2006, p. 91) present Bayesian principles as a unified scientific method. Bovens and Hartmann (2003), by contrast, are more modest and explicitly present their approach as engineering rather than a complete philosophical foundation. The paper's target is the more ambitious, self-sufficiency reading, not every modest use of Bayesian tools.

Beyond the academic literature, the aspiration appears very clearly in the rationalist community. Yudkowsky writes that when "you can use the exact Bayesian calculation that uses every scrap of available knowledge, you are done. You will never find a statistical method that yields a better answer" (Yudkowsky 2008). Claims of this sort vary in care and scope, but they share a common structure: they present the probability calculus as sufficient for the epistemic task once the inputs are fixed, without acknowledging a gap between what the calculus prescribes and what correct application requires.

Notably, no source we surveyed explicitly claims that model specification --- including the individuation of evidence --- is internal to Bayesian epistemology. It is uniformly treated as an external input. The sufficiency thesis is thus a thesis about what happens _after_ the inputs have been specified, not a thesis that claims to specify them.

We do not claim that every cited author would endorse the self-sufficiency thesis in its strongest form. Our target is the _structural_ assumption that once the evidence proposition and its likelihoods are specified, conditionalization plus coherence exhaust what rational belief revision requires. Our formal results show that what falls outside this thin core is not a peripheral concern but a source of arbitrarily large errors that its own standard internal checks do not reveal.

We are aware that targeting the thin normative core alone risks a trivial reading: of course a set of norms cannot verify whether its own inputs are correct. Our claim is not that this observation is novel. It is that the _magnitude_ of the resulting errors (the Divergence Theorem, Section 3.2), their directional structure (the Confidence Inflation Theorem in its proved regime, Section 3.3), and their diagnostic invisibility to the standard internal criteria (Section 3.4) have not been appreciated. When Bayesians retreat to "we always knew model specification matters," our response is: did you know the magnitude (95 percentage points), the asymmetry (a broad regime of confidence inflation), the weakness of the standard internal checks, and the interaction with the catch-all (both inputs underdetermined simultaneously)? What Jaynes acknowledged informally as the "exploratory phase," this paper gives formal teeth.

What distinguishes the individuation problem from ordinary application conditions is the _undetectability_ of the error. One might object that every normative theory has application conditions outside its own scope --- modus ponens does not tell you whether $P$ obtains, utilitarianism does not supply the utility function. But when modus ponens is misapplied, the error eventually produces empirically detectable contradictions. Bayesian misindividuation produces no such signal. The agent's posteriors remain coherent, her updates satisfy conditionalization, she is immune to Dutch books, and she appears calibrated under her own model. The error is _positively concealed_ by the theory's own diagnostic criteria.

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

*(a) The dependency structure is not merely unknown but inconceivable.* In cases like pre-Maxwell electromagnetism (Section 4.4), the correct dependency structure involves theoretical concepts the agent has not yet conceived. No iterative refinement within the existing conceptual framework can discover a dependency that requires a fundamentally new concept (the electromagnetic field) to even formulate. The bootstrapping agent can only converge on structures within her hypothesis space; when the true structure lies outside that space, iteration provides no path to it.

*(b) The incorrect model is self-reinforcing.* As Section 3 will show formally, an agent who treats correlated observations as independent finds that each new observation _increases_ her confidence. The more data she accumulates, the more certain she becomes --- and the less likely she is to question her evidence model. Bob's confidence grows as $O(n)$, making him progressively less receptive to the possibility that his individuation is wrong. Within the normative core of Bayesian epistemology, there is no formal mechanism that triggers model revision when all coherence checks pass. Section 3.4 shows that the standard internal self-consistency criteria are satisfied regardless of how severe the individuation error; the self-reinforcing character of the error is thus a structural feature of the framework, not merely a psychological tendency. The bootstrapping process, far from self-correcting, is self-reinforcing: the error feeds on itself.

*(c) The framework provides no signal that bootstrapping is needed.* As Section 3.4 will establish, the misindividuating agent's posteriors satisfy every standard Bayesian self-consistency criterion considered there. Nothing in the agent's internal diagnostics flags that her evidence model requires revision. The bootstrapping strategy works when the agent has reason to suspect her model is wrong and seeks to improve it. When every diagnostic says the model is fine, the agent has no trigger to begin the revision process.

One might hope to determine the dependency structure empirically --- run statistical tests for independence, check correlations. But testing for independence requires a _model_ that already embodies individuation assumptions (is the right variable "fever" and "rash," or "inflammatory response"?), and the results must be interpreted in light of a prior model whose structure is exactly what is at issue. Pearl (2009, p. 40) is explicit: commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph encoding the causal structure, and behind every causal claim there must lie some causal assumption not testable in observational studies.

This, then, is the chicken-and-egg problem at the heart of evidence individuation --- not a claim that no learning is possible, but a claim that the learning process is not guaranteed to converge, is not self-correcting when it fails, and provides no internal signal that correction is needed. Correct updating requires correct individuation. Correct individuation requires causal-structural knowledge. And in the cases that matter most --- frontier science, novel theoretical unifications, dependency structures that lie outside the agent's current conceptual repertoire --- causal-structural knowledge is precisely what the agent lacks and what the updating process cannot reliably supply.

=== 1.4 Related Work

The observation that evidence individuation is problematic for Bayesian epistemology is not wholly new. Pollock argues that Bayesian conditionalization faces a fundamental problem about what counts as evidence and at what level it should be described (Pollock, "Problems for Bayesian Epistemology," unpublished). Novack (2007) demonstrates that Bayesian accounts of evidential variety track artefacts of evidence description rather than genuine features. Jones (2018) shows that Analysis of Competing Hypotheses yields different outputs depending on how evidence is individuated. Stegenga (2011) argues that individuation of evidence modes is complex and requires criteria external to the probabilistic framework. On the independence side, Fitelson (2001) formalises confirmational independence and screening-off but takes the evidence partition as given (see Section 2.2); Stegenga and Menon (2017) distinguish ontic from probabilistic independence; and the higher-order-evidence literature (Feldman 2009; Kelly 2010) asks when apparent multiplicity of evidence is real versus artefactual. Bovens and Hartmann (2003) develop Bayesian networks for modelling evidence reliability but treat network structure as an input. Gelman and Shalizi (2013) argue that successful Bayesian practice depends on model checking that goes beyond conditionalization --- an argument that overlaps with our claim about self-sufficiency.

*What this paper adds.* The contribution of this paper is not the observation that evidence individuation is problematic --- that insight has antecedents in the work cited above. Our contribution is to formalise and quantify what was previously a vague informal acknowledgment: (1) we prove that the posterior divergence from misindividuation is unbounded, exceeding 95 percentage points in a worked low-base-rate case (the Divergence Theorem); (2) we establish a broad proved regime in which the error is biased toward confidence inflation, and verify the same pattern numerically in all examples discussed here (the Confidence Inflation Theorem); (3) we show that the error passes every standard internal self-consistency check discussed in Section 3.4; and (4) we connect the individuation problem to the catch-all collapse (Kaye 2026), showing that both inputs to Bayes' theorem are simultaneously underdetermined.

=== 1.5 Two Independent Arguments

The evidence individuation problem generates two distinct arguments against the self-sufficiency of Bayesian epistemology. They share a common source but are logically independent: either could succeed even if the other failed.

*Argument A: The Gap.* Orthodox precise Bayesian epistemology, construed as a self-sufficient account of rational belief revision, is foundationally incomplete under structural uncertainty. The framework specifies how to update given evidence $E$ and a likelihood function $P(E  |  H)$, but provides no procedure for determining how to individuate observations into evidence items or how to determine their dependency structure. This is not a peripheral technical detail --- it is a load-bearing input to every application of the theorem. Carnap's total evidence requirement demands that the agent condition on all available evidence, but "all available evidence" is ambiguous when observations have hidden common causes. The framework presupposes that evidence arrives in a form the framework itself cannot produce.

This argument is developed in Section 2. It examines the standard responses --- "condition on everything," "use the correct joint likelihood," "determine independence empirically" --- and shows that each either presupposes the knowledge in question or displaces the problem without resolving it.

*Argument B: The Fragility.* Even if one could resolve the gap, the consequences of getting it wrong are catastrophic and hard to diagnose from within the thin normative core. An agent who treats correlated observations as independent computes posteriors that can diverge from the correct values by more than 95 percentage points, with the naive agent's information scaling as $O(n)$ while the true information content is $O(1)$. Crucially, the error is not exposed by the standard self-consistency checks discussed in Section 3.4. This argument is developed in Section 3.

// Verified numerically: see verification/check_divergence_theorem.py, verify_divergence_grows(). With prior=0.02, max divergence reaches 95.5pp. Alice LLR is O(1) (ratio 1.0000 for n=500/n=10), Bob LLR is O(n) (ratio 50.0000).
// Verified numerically: see verification/check_undetectability.py. All five checks (posteriors sum to 1, conditionalization, no Dutch book, probability axioms, self-calibration) PASS for the misindividuating agent.

The two arguments compound each other and connect to the catch-all collapse (Kaye 2026): the catch-all problem concerns the _hypothesis side_ of Bayes' theorem (the likelihood $P(E  |  H_c)$ for unconceived alternatives is unassignable); the individuation problem concerns the _evidence side_ (the evidence term $E$ itself is ambiguous). Both inputs are underdetermined in open-world settings.

The paper proceeds as follows. Section 2 develops the Gap argument. Section 3 develops the Fragility argument with formal results. Section 4 presents worked examples. Section 5 considers Bayesian defenses. Section 6 connects to the catch-all collapse. Section 7 presents computational demonstrations. Section 8 concludes.

=== References

- Bovens, Luc, and Stephan Hartmann (2003). _Bayesian Epistemology_. Oxford University Press.
- Feldman, Richard (2009). "Evidentialism, Higher-Order Evidence, and Disagreement." _Episteme_ 6(3): 294--312. DOI: #link("https://doi.org/10.3366/E1742360009000781")[10.3366/E1742360009000781]
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." _Philosophy of Science_ 68 (Proceedings): S123--S140. #link("https://philpapers.org/rec/FITABA")[PhilPapers]
- Earman, John (1992). _Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory_. Cambridge, MA: MIT Press.
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." _British Journal of Mathematical and Statistical Psychology_ 66(1): 8--38. DOI: #link("https://doi.org/10.1111/j.2044-8317.2011.02037.x")[10.1111/j.2044-8317.2011.02037.x]. PMC: #link("https://www.ncbi.nlm.nih.gov/pmc/articles/PMC4476974/")[PMC4476974]
- Howson, Colin, and Peter Urbach (2006). _Scientific Reasoning: The Bayesian Approach_ (3rd ed.). Chicago: Open Court.
- Jaynes, E. T. (2003). _Probability Theory: The Logic of Science_. Cambridge: Cambridge University Press.
- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." _Intelligence and National Security_ 33(2): 273--289. DOI: #link("https://doi.org/10.1080/02684527.2017.1395948")[10.1080/02684527.2017.1395948]
- Kelly, Thomas (2010). "Peer Disagreement and Higher Order Evidence." In R. Feldman and T. Warfield (eds.), _Disagreement_. Oxford University Press, pp. 111--174.
- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" _Philosophy of Science_ 74(5): 691--701. #link("https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/does-evidential-variety-depend-on-how-the-evidence-is-described/5EFD8FBAB2D62F44595EFFF96888CDA9")[Cambridge]
- Pearl, Judea (2009). _Causality: Models, Reasoning, and Inference_ (2nd ed.). Cambridge University Press.
- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript (Pollock died in 2009; the paper was never published). #link("https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf")[PDF]
- Stegenga, Jacob (2011). _Multimodal Evidence_. PhD dissertation, University of California, San Diego. #link("https://escholarship.org/uc/item/2x54p2rw")[eScholarship]
- Stegenga, Jacob, and Tarun Menon (2017). "Robustness and Independent Evidence." _Philosophy of Science_ 84(3): 414--435. DOI: #link("https://doi.org/10.1086/692145")[10.1086/692145]
- Strevens, Michael (2006). "The Bayesian Approach to the Philosophy of Science." In D. Borchert (ed.), _Encyclopedia of Philosophy_, 2nd ed. Detroit: Macmillan Reference USA. #link("https://strevens.org/research/simplexuality/Bayes.pdf")[PDF]
- Yudkowsky, Eliezer (2008). "Beautiful Probability." _LessWrong_, January 14, 2008. #link("https://www.lesswrong.com/s/js6nse2CokeER8Rex/p/CwWR8gJHj8hz4HChs")[LessWrong]


== 2. The Foundational Incompleteness

The first argument is straightforward. The normative core of Bayesian epistemology --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. This silence is uncontroversial; practicing Bayesians have always acknowledged that model specification matters. The question of what counts as evidence for Bayesian conditionalization has been raised before --- most directly by Pollock, who argues that Bayesian epistemology faces a fundamental problem about the level at which evidence should be described (Pollock, "Problems for Bayesian Epistemology"). This section develops that observation by examining the total evidence requirement, considering the standard responses, and showing why each fails --- establishing that the gap between what the normative theory prescribes and what correct belief revision requires is not a minor practical nuisance but a foundational feature whose consequences the subsequent sections will quantify.

=== 2.1 The Total Evidence Requirement

Carnap (1950, p. 211) formulated what is now called the _requirement of total evidence_: a rational agent must condition on all available evidence. You cannot cherry-pick observations that support your preferred hypothesis and ignore the rest. If you have seen the fever, the rash, and the joint pain, you must condition on all three.

The requirement is widely accepted. It is, in one form or another, a standard constraint in every serious Bayesian epistemology. Titelbaum (2022, Ch. 4) discusses it in the context of Bayesian updating and certainty. Earman (1992, Ch. 5) connects it to the problem of old evidence. No Bayesian denies it.

Even Titelbaum's comprehensive treatment of Bayesian epistemology --- the most thorough recent account --- does not address the individuation question. His discussion of conditionalization (Ch. 4) assumes evidence arrives as a well-defined proposition in the agent's probability space. This is not a criticism of Titelbaum; it reflects the standard practice of the field. But it confirms that the individuation problem falls outside the scope of what the normative theory addresses.

But "total evidence" is ambiguous in a way that is rarely acknowledged. Consider a patient who presents with fever, rash, and joint pain. The total evidence requirement says: condition on everything. But what is "everything"? At least three answers are available:

*(a)* Three independent observations: $E = E_("fever")  and  E_("rash")  and  E_("joint pain")$, with the joint likelihood factored as $P(E_("fever")  |  H)  dot  P(E_("rash")  |  H)  dot  P(E_("joint pain")  |  H)$.

*(b)* One complex observation: $E = E_("inflammatory syndrome")$, where the three symptoms are understood as manifestations of a single underlying inflammatory process, and the likelihood is $P(E_("inflammatory syndrome")  |  H)$.

*(c)* Three observations with a specified dependency structure: $E = E_("fever")  and  E_("rash")  and  E_("joint pain")$, with the joint likelihood computed by marginalising over the latent inflammatory marker:

$ P(E_("fever"), E_("rash"), E_("joint pain")  |  H) =  sum _{z  i dot n  {0,1}} P(Z = z  |  H)  product _(i) P(E_i  |  Z = z) $

All three approaches "condition on all available evidence" in the sense that none ignores any observation. They differ in how the evidence is _structured_ --- in what counts as a single item and how items relate to each other. The total evidence requirement, as standardly formulated, does not discriminate among them. It says "use everything" but does not say how to parse the everything.

This ambiguity is not innocuous. Approach (a) double-counts the information from the common cause and inflates the posterior, as we showed in Section 1. Approach (b) avoids the double-counting but loses the fine-grained structure of the evidence. Approach (c) gets the right answer but requires knowledge of the latent variable $Z$ and its relationship to the symptoms --- knowledge the agent may not have.

Novack (2007) demonstrated a closely related point: Bayesian accounts of evidential variety track artefacts of how evidence is described rather than genuine features of the evidence itself. Whether a body of evidence counts as "varied" depends on how it is individuated, not on any intrinsic property of the evidence. Our argument extends this from variety assessments to posterior probabilities.

The problem generalises. Whenever observations share common causes, the "total evidence" can be carved at different joints. Is the evidence from galaxy rotation curves, gravitational lensing, and cosmic microwave background observations three independent lines of evidence for dark matter, or three correlated consequences of a single underlying mass distribution? The answer depends on the causal structure of the universe --- specifically, on whether there exists a common cause (a dark matter distribution) that screens off the observations from each other. If such a common cause exists, treating the three observations as independent overstates the evidence. If it does not --- if, say, the observations are genuinely driven by three different physical mechanisms --- then treating them as independent may be correct.

The total evidence requirement tells you to condition on all three observations. It does not tell you whether to factor the likelihood or marginalise over a latent cause. The answer to that question is precisely the evidence individuation problem.

=== 2.2 Standard Responses and Why They Fail

Bayesians have several natural responses to the individuation problem. We consider the main ones and argue that each either presupposes the knowledge in question or displaces the problem without resolving it.

==== "Just condition on everything you observe"

The most common informal response is: don't worry about individuation. Condition on the conjunction of all your observations. If you see fever, rash, and joint pain, condition on the conjunction $E_("fever")  and  E_("rash")  and  E_("joint pain")$ and compute $P(H  |  E_("fever"), E_("rash"), E_("joint pain"))$ using the full joint likelihood.

This response is correct --- and it is exactly the problem, restated. To condition on the conjunction, you need the joint likelihood $P(E_("fever"), E_("rash"), E_("joint pain")  |  H)$. This is not determined by the marginal likelihoods $P(E_("fever")  |  H)$, $P(E_("rash")  |  H)$, and $P(E_("joint pain")  |  H)$ alone. The joint likelihood depends on the correlation structure among the symptoms, which depends on whether they share a common cause.

Writing down the conjunction does not eliminate the individuation question. It relocates it: from "how many pieces of evidence do I have?" to "what is the dependency structure among my observations?" These are the same question in different notation. The agent who knows that fever and rash are both caused by inflammation and conditions on their conjunction _using the correct joint likelihood_ gets the right answer. The agent who writes down the same conjunction but _factors the likelihood_ as if the observations were independent gets the wrong answer. Both agents "conditioned on everything." They differed in their model of how the observations relate.

==== "Use the correct joint likelihood $P(X, Y  |  H)$"

A more sophisticated response acknowledges the dependency issue and says: the Bayesian agent should specify the full joint distribution over observables, not just the marginals. If she knows the dependency structure, she can compute the correct joint likelihood and get the right posterior.

This is the strongest Bayesian response, and it is entirely correct as a statement of what the agent _should_ do. The problem is that it presupposes the answer to the question we are asking. To specify the correct joint distribution, you need to know which observations are dependent and which are independent. You need to know the causal structure that generates your evidence.

Fitelson (2001) provides the best available Bayesian formalisation of evidence independence. He defines _confirmational independence_: $E_1$ and $E_2$ are confirmationally independent regarding $H$ if and only if each has the same confirmational impact on $H$ whether taken alone or after the other has been conditionalised on. A sufficient condition is _screening-off_: both $H$ and $ not  H$ screen off the evidence items from each other. That is:

$ P(E_1  |  E_2, H) = P(E_1  |  H) quad "and" quad P(E_1  |  E_2,  not  H) = P(E_1  |   not  H) $

Fitelson's analysis is rigorous and illuminating. But it is entirely _conditional_: given evidence items $E_1$ and $E_2$ and a probability model, what formal properties should independence satisfy? He never addresses how an agent _determines_ that $E_1$ and $E_2$ are the right partition of evidence, or how the agent _establishes_ whether the screening-off condition holds. The probability function --- including the dependency structure it encodes --- is taken as given.

This is not a criticism of Fitelson's work. It is a diagnosis of where the explanatory burden lies. Fitelson answered the question "what follows from independence?" He did not address the question "how do you know evidence is independent?" The former is a question within Bayesian epistemology. The latter is a question _about_ Bayesian epistemology --- about whether the framework is self-sufficient or requires external inputs.

==== "Determine independence empirically"

A third response concedes that the dependency structure is not known a priori but argues that it can be learned from data. Collect enough observations, run tests for conditional independence, and thereby determine the correct model.

This response has practical merit. In many real-world applications --- clinical trials, survey research, machine learning --- practitioners do exactly this. They examine residual correlations, fit structural equation models, or use algorithms for causal discovery (Spirtes, Glymour, and Scheines 2000) to learn about dependency structures from data.
But as a philosophical response to the individuation problem, it fails to break the circle. Statistical tests for independence require a model. To test whether $X_1$ and $X_2$ are conditionally independent given $H$, you must specify a probability distribution that encodes some assumption about their joint structure. The null hypothesis of the test already presupposes a decomposition of the observational space into variables whose independence is being tested. And the choice of that decomposition --- is it $X_1$ = "fever" and $X_2$ = "rash," or $X_1$ = "inflammatory response" --- is itself an individuation decision.

Even causal discovery algorithms, which are among the most powerful tools available, require assumptions. Pearl (2009, pp. 50--51) describes the Causal Markov Condition and the Faithfulness Condition as the foundational assumptions of causal Bayesian networks. These are substantive metaphysical claims about the relationship between causal structure and probabilistic structure. They may well be true, but they are not outputs of Bayesian reasoning. They are inputs --- and they encode precisely the kind of structural knowledge that the individuation problem demands.

The empirical strategy works when you can iterate: make an initial individuation assumption, collect data, test it, revise, and repeat. Over time, you may converge on the correct model. But this iterative process is not exhausted by Bayesian conditionalization on a fixed evidence model. It is something more like scientific inquiry in the broad sense --- forming models, testing them, and revising them. It requires model comparison, model criticism, and model revision in addition to Bayes' theorem. These are valuable epistemic activities, but their availability does not establish that self-sufficient Bayesian epistemology is complete.

==== "Use hierarchical models with priors over dependency structures"

The most technically sophisticated response is to go hierarchical. Instead of committing to a single dependency structure, place a prior over possible structures --- perhaps a prior over directed acyclic graphs, or over correlation matrices --- and update on the data. The posterior will then be a mixture over structures, weighted by their fit to the data.

This response is appealing, and it is the basis of much modern Bayesian practice. But it does not solve the foundational problem. It displaces it.

The prior over dependency structures is itself a probability distribution that must be specified. What goes into this prior? How do you determine the space of possible structures? How do you assign prior probabilities to each structure? These are individuation questions at a higher level of abstraction. The agent must individuate the _space of possible individuation schemes_ and assign priors to each. This requires background knowledge about what kinds of dependencies are possible --- which is causal-structural knowledge of exactly the kind the framework was supposed to help produce.

Moreover, the hierarchical move presupposes that the correct structure is _in the hypothesis space_. If the agent's set of candidate structures does not include the true one --- if the true dependency structure is "unconceived" in the same sense that the true scientific theory may be unconceived --- then the hierarchical prior does not help. The agent ends up with a mixture over wrong structures, none of which captures the true dependencies. This is the catch-all problem, translated from the hypothesis space to the model-structure space.

The hierarchical response is a practical improvement. It is not a philosophical solution. It pushes the individuation problem up one level without eliminating it.

=== 2.3 Asymmetry with Other Frameworks

We do not claim that the individuation problem is unique to Bayesianism. Every framework that processes empirical evidence must confront the question of how that evidence is structured (Jones 2018 demonstrates this for Analysis of Competing Hypotheses). The asymmetry we claim is that the _consequences_ of the problem differ across frameworks, and Bayesianism's consequences are distinctively severe.

The core asymmetry is that Bayesianism's commitment to precise posteriors forces a definite answer to the individuation question, and --- as the Undetectability result (Section 3.4) will show --- its diagnostic criteria cannot detect when the answer is wrong. A posterior $P(H  |  E)$ is a single real number. Computing it requires a definite prior, a definite likelihood, and a definite marginal --- all presupposing that $E$ has been individuated and its dependency structure specified. A Bayesian agent who says "I don't know whether my evidence is independent" does not have a well-defined posterior.

Other frameworks can remain agnostic. A critical rationalist can hold her corroboration assessment tentatively, conditional on the individuation being correct, and direct inquiry toward resolving the individuation question. A likelihoodist (Royall 1997) can report the likelihood ratio under _each_ candidate individuation as the framework's final output --- "Under independence, the ratio favours $H_1$ by 100:1; under the correlated model, by 5:1" --- without collapsing the range into a single number. The imprecise probability response (Walley 1991) partially addresses the asymmetry by allowing a set of posteriors, but this concedes the force of our objection for precise-credence Bayesianism: if individuation uncertainty forces imprecise probabilities, then orthodox Bayesianism is not self-sufficient for the cases that matter most.

=== 2.4 Relationship to the Old Evidence Problem

The evidence individuation problem is distinct from the old evidence problem (Glymour 1980), which concerns _when_ evidence counts, but the connection is closer than generally recognised. Earman (1992, pp. 132--133) comes nearest to our concern, suggesting that "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted" (p. 133). Our argument shows that the double-counting problem is far more general than Earman's framing: it arises whenever observations share a common cause, whenever information cascades echo a single source, whenever studies draw on overlapping data. The "methodological truism" is indeed a truism, but Bayesianism provides no internal mechanism for enforcing it.

The problems share a deep theme: Bayesianism's treatment of evidence is underspecified. The framework tells you how to process evidence once you have it in the right form, but it does not tell you how to get the evidence into the right form.

=== 2.5 The Belief Individuation Parallel

The evidence individuation problem has a structural analogue on the belief side. Moretti and Akiba (2007) demonstrated that all major probabilistic measures of coherence are sensitive to how beliefs are individuated: logically equivalent belief sets can receive drastically different coherence scores depending on how the beliefs are parsed into separate propositions. Our argument is the evidence-side counterpart. Where Moretti and Akiba showed that _belief_ individuation affects coherence assessments, we show that _evidence_ individuation affects the _posterior probability itself_ --- the central output of the Bayesian framework, not an auxiliary measure.

The evidence case is worse in one respect: in the belief case, the agent has access to her own beliefs and can, in principle, reflect on whether she has individuated them correctly. In the evidence case, the agent may have no access to the causal structure that determines the correct individuation. Whether fever and rash share a common inflammatory cause is a fact about the world, not about the agent's mental states.

=== 2.6 What This Section Establishes

We have argued that Bayesian epistemology, construed as a self-sufficient account of rational belief revision, is foundationally incomplete. The standard responses either presuppose the knowledge in question, displace the problem to a higher level, or require stepping outside the framework (Section 2.2). The asymmetry with other frameworks (Section 2.3) shows that Bayesianism's commitment to precise posteriors makes the consequences distinctively severe.

We have not yet shown that _getting the individuation wrong_ is catastrophic. The next section argues that the consequences of misindividuation are not merely suboptimal but arbitrarily distorted, and invisible to every internal consistency check the Bayesian framework provides.

=== References

- Bovens, Luc, and Stephan Hartmann (2003). _Bayesian Epistemology_. Oxford University Press.
- Carnap, Rudolf (1950). _Logical Foundations of Probability_. University of Chicago Press.
- Earman, James (1992). _Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory_. MIT Press.
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." _Philosophy of Science_ 68 (Proceedings): S123--S140. #link("https://philpapers.org/rec/FITABA")[PhilPapers]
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

Section 2 established the foundational gap: orthodox precise Bayesian conditionalization requires evidence as input but provides no internal procedure for individuating observations into evidence items. This section makes the gap quantitatively precise. We construct a minimal model in which two agents --- identical in priors, identical in their likelihoods for the named hypothesis, differing only in whether they know the dependency structure among observations --- can diverge in their posteriors by an arbitrarily large amount. The divergence is not a rounding error. It exceeds 95 percentage points in low-base-rate regimes, it grows without bound as observations accumulate, and it is not exposed by the standard internal Bayesian self-consistency checks discussed below.

The formal results of this section are:

+ *The Divergence Theorem* (Section 3.2): The posterior gap between a correctly individuating agent and a naive agent can be made arbitrarily close to 1.
+ *The Confidence Inflation Theorem* (Section 3.3): In a broad analytic regime, and in every example numerically checked here, misindividuation inflates confidence rather than diluting it.
+ *Undetectability by standard self-consistency criteria* (Section 3.4): The naive agent's beliefs satisfy every standard internal criterion considered here.
+ *Quantitative examples* (Section 3.5): Concrete numbers for medicine.
+ *Information-theoretic interpretation* (Section 3.6): The effective sample size ratio between the two agents grows without bound.

=== 3.1 The Setup

Consider a binary hypothesis $H$ (true or false) and a sequence of $n$ observations $X_1, ..., X_n$. The observations are generated by a latent common cause $Z$, which is itself influenced by whether $H$ is true. Specifically:

- *Latent cause*: $Z \sim "Bernoulli"(p)$ under $H$, and $Z \sim "Bernoulli"(q)$ under $ not  H$, where $p  !=  q$.
- *Observations*: Each $X_i = Z  xor  "Bernoulli"(delta)$, where $delta  i dot n  (0, 0.5)$ is a small flip probability and $ xor $ denotes XOR (exclusive or --- the output is 1 if exactly one input is 1). Conditional on $Z$, the observations are independent.

We use the XOR (exclusive or) noise model rather than additive noise because it preserves binary outcomes, keeps the algebra clean, and makes the key quantities (marginal likelihoods, joint likelihoods) expressible in closed form. The qualitative results --- unbounded divergence, undetectability --- do not depend on this specific noise model.

This is a common-cause structure: $Z$ is the shared driver of all observations, and each observation is a noisy copy of $Z$. When $delta$ is small, each $X_i$ closely tracks $Z$, and the observations are highly correlated. When $delta = 0$, all observations are identical copies of $Z$.

Two agents observe the same data $X = (X_1, ..., X_n)$ and share the same prior $P(H) = pi$. They differ in one respect: their evidence models.

*Alice* knows the generative structure. She recognises that the observations share a common cause $Z$ and computes the correct joint likelihood by marginalising over $Z$:

$ P(X  |  H)_("Alice") =  sum _{z  i dot n  {0,1}} P(Z = z  |  H)  product _(i=1)^(n) P(X_i  |  Z = z) $

For the case where all $n$ observations equal 1 (all-positive), this simplifies to:

$ P(X = 1  |  H)_("Alice") = p  dot  (1-delta)^n + (1-p)  dot  delta^n $

As $n  ->  o dot o$, the $delta^n$ term vanishes (since $delta < 0.5$), and Alice's likelihood converges to $p$. Her evidence saturates: no matter how many correlated observations she sees, the information content approaches a finite limit.

*Bob* does not know about $Z$. He treats the observations as conditionally independent given $H$, using the correct marginal likelihood for each individual observation but multiplying them as if they were independent:

$ P(X  |  H)_("Bob") =  product _(i=1)^(n) P(X_i  |  H) = [p  dot  (1-delta) + (1-p)  dot  delta]^n $

Bob's per-observation marginal $P(X_i = 1  |  H) = p(1-delta) + (1-p)delta$ is correct. Each factor in his product is exactly the right number. What is wrong is the product itself: the observations are not independent, so the joint likelihood is not the product of the marginals.

Crucially, Bob's likelihood does not converge. It is an $n$th power and thus drives his posterior toward 0 or 1 as $n$ grows, regardless of the actual information content of the data.

Both agents apply Bayes' theorem identically. Both condition on the same observations. Both use the same prior. The only difference is the evidence model: Alice updates once on the joint observation, Bob updates $n$ times on what he treats as independent observations. The mathematics of conditionalization is applied correctly by both. The divergence arises entirely from _what they take to be one piece of evidence_. This is the formal counterpart of Earman's (1992, pp. 132--133) observation that evidence should not be doubly counted: Bob's error is precisely that he counts the evidential force of the common cause $Z$ once for each observation, rather than once in total.

=== 3.2 The Divergence Theorem

*Theorem (Unbounded Posterior Divergence).* *Let $p > q$ (so $H$ favours $Z = 1$ more than $ not  H$ does), and let $delta  i dot n  (0, 0.5)$. For any target divergence $D  i dot n  (0, 1)$ and any signal-to-noise separation $epsilon.alt > 0$ with $p - q > epsilon.alt$, there exists $N$ such that for all $n > N$:*

$ |P_("Alice")(H  |  X) - P_("Bob")(H  |  X)| > D $

*when $X = 1$ (all observations positive).*

_Proof sketch._ The proof turns on the different asymptotic behaviour of the two agents' log-likelihood ratios. Define $Lambda_("Alice")(n) =  log  (P(X  |  H)_("Alice"))/(P(X  |   not  H)_("Alice"))$ and $Lambda_("Bob")(n) =  log  (P(X  |  H)_("Bob"))/(P(X  |   not  H)_("Bob"))$.

For Alice:

$ Lambda_("Alice")(n) =  log  (p(1-delta)^n + (1-p)delta^n)/(q(1-delta)^n + (1-q)delta^n) $

As $n  ->  o dot o$, the $delta^n$ terms vanish, and:

$ Lambda_("Alice")(n)  ->   log  (p)/(q) $

This is a finite constant. Alice's log-likelihood ratio is $O(1)$: it converges to $ log (p/q)$ and stays there.

// Verified numerically: Alice's LLR ratio at n=500 vs n=10 is 1.0000. See verification/check_divergence_theorem.py, verify_information_scaling()

For Bob:

$ Lambda_("Bob")(n) = n  log  (p(1-delta) + (1-p)delta)/(q(1-delta) + (1-q)delta) $

Let $r_H = p(1-delta) + (1-p)delta$ and $r_( not  H) = q(1-delta) + (1-q)delta$ be the per-observation marginals. Since $p > q$ and $delta < 0.5$, we have $r_H > r_( not  H)$, so $ log (r_H / r_( not  H)) > 0$, and:

$ Lambda_("Bob")(n) = n  dot   log  (r_H)/(r_( not  H))  ->  o dot o $

Bob's log-likelihood ratio is $O(n)$: it grows linearly and without bound.

// Verified numerically: Bob's LLR ratio at n=500 vs n=10 is 50.0000. See verification/check_divergence_theorem.py, verify_information_scaling()

Since the posterior is a monotone function of the log-likelihood ratio via:

$ P(H  |  X) = (1)/(1 +  exp (-Lambda(n) -  log  (pi)/(1-pi))) $

Alice's posterior converges to a finite value $P_("Alice")^* = (pi p)/(pi p + (1-pi) q)$ while Bob's posterior converges to 1. The gap $|P_("Alice")^* - 1|$ is positive whenever $P_("Alice")^* < 1$, which holds whenever $q > 0$ and $pi < 1$. Since the gap approaches $1 - P_("Alice")^*$ from below, for any $D < 1 - P_("Alice")^*$ there exists $N$ such that the gap exceeds $D$ for all $n > N$.

To achieve $D$ close to 1, use a low base rate. When $pi$ is small and $q > 0$, $P_("Alice")^*$ is small, and the gap approaches $1 - P_("Alice")^*$. With $pi = 0.02$, $p = 0.7$, $q = 0.3$, and $delta = 0.05$, the asymptotic gap is $1 - (0.02  times  0.7)/(0.02  times  0.7 + 0.98  times  0.3)  approx  0.955$. $square$

// Verified numerically: max divergence reaches 0.9545 with these parameters. See verification/check_divergence_theorem.py, verify_divergence_grows()

The all-positive observation pattern $X = 1$ is used for expository clarity; the qualitative results hold for arbitrary observation patterns. For a general observation sequence with fraction $f$ of positive observations, Bob's log-likelihood ratio becomes $Lambda_("Bob")(n) = n [f  dot   log (r_H/r_( not  H)) + (1-f)  dot   log ((1-r_H)/(1-r_( not  H)))]$. Since $r_H > r_( not  H)$ implies $(1-r_H) < (1-r_( not  H))$, the two per-observation log-likelihood ratios have opposite signs, and the coefficient of $n$ vanishes at exactly one critical fraction $f^* =  log (1-r_H)/(1-r_( not  H)) / [ log (1-r_H)/(1-r_( not  H)) -  log (r_H)/(r_( not  H))]$. For the standard parameters ($p = 0.7, q = 0.3, delta = 0.05$), this critical fraction is $f^* = 0.5$ --- the observation pattern carries zero net per-observation evidence for either hypothesis. For all other fractions, Bob's LLR grows as $O(n)$ while Alice's converges to a finite constant, and unbounded divergence follows by the same argument as above. The result also extends beyond the binary XOR model: in a continuous latent variable model ($Z \sim cal(N)(mu_H, sigma_z^2)$ under $H$, $X_i  |  Z \sim cal(N)(Z, sigma_epsilon.alt^2)$), Alice's log-likelihood ratio converges to $(mu_H - mu_( not  H))(bar(x) - bar(mu)) / sigma_z^2$ where $bar(mu) = (mu_H + mu_( not  H))/2$ while Bob's grows as $O(n)$, confirming that the divergence is a generic consequence of misindividuation, not an artefact of the binary model.

// Verified numerically: divergence grows with n for mixed observations (70% positive, 30% positive, random patterns, and continuous Gaussian model). Critical fraction f*=0.5 for standard parameters. See verification/check_mixed_observations.py

The theorem's content is stark. Two agents who agree on everything --- the same prior, the same per-observation likelihoods, the same data --- can reach posteriors that differ by more than 95 percentage points. The difference is driven entirely by whether they treat their observations as one piece of evidence (Alice) or $n$ pieces (Bob). No amount of shared information can bring them into agreement, because the disagreement is not about any empirical fact. It is about how to individuate the evidence they already share.

=== 3.3 The Confidence Inflation Theorem

The Divergence Theorem shows that the gap _can_ be large. The following result shows that, in a broad analytic regime, the gap is always in the same direction: Bob is always more confident than Alice, never less.

*Theorem (Confidence Inflation).* *Under the setup of Section 3.1, suppose additionally that $p + q  >=  1$ --- that is, that the latent signal probabilities under $H$ and $ not  H$ sum to at least 1. Then for all $n  >=  2$, Bob's posterior is at least as far from the prior as Alice's. That is, $|P_("Bob")(H  |  X) - pi|  >=  |P_("Alice")(H  |  X) - pi|$.*

The condition $p + q  >=  1$ has a natural interpretation: it requires that the latent cause $Z$ is, on balance, more likely to be present than absent when averaging across both hypotheses. This holds whenever the observation is genuinely diagnostic --- when seeing $X_i = 1$ is evidence for $H$ over $ not  H$ in the strong sense that the marginal likelihoods straddle 0.5. In scientific contexts where observations are selected precisely because they are diagnostic, this condition is the norm rather than the exception.

The condition holds whenever $q  >=  1 - p$. It is satisfied by the paper's standard example ($p = 0.7, q = 0.3$, where $p + q = 1.0$), by the news cascade example ($p = 0.9, q = 0.2$, where $p + q = 1.1$), and by the Section 1.2 medical example ($p = 0.90, q = 0.10$, where $p + q = 1.0$, on the boundary). The Section 3.5 medical example ($p = 0.80, q = 0.15$, where $p + q = 0.95$) falls just below the condition but has been verified numerically to satisfy the inequality for its specific parameters across all $n$ from 2 to 100. Below $p + q = 1$, violations can occur for sufficiently large $delta$: when $q$ is small relative to $1 - p$, Alice's marginalisation over $Z$ extracts more discriminative information from the rare-$Z$ branch than Bob's product formula does.

_Proof sketch._ The proof proceeds in three steps. Set $a = 1 - delta$, $b = delta$, $r = a/b > 1$. Both agents' likelihood ratios are expressible in terms of the Mobius transformation $f(t) = (p  dot  t + 1-p)/(q  dot  t + 1-q)$: Alice computes $L_A(n) = f(r^n)$ and Bob computes $L_B(n) = [f(r)]^n$. The theorem thus reduces to showing $[f(r)]^n  >=  f(r^n)$ for all $n  >=  1$ and $r > 1$.

*Step 1 (Reformulation).* Define $h(s) =  log  f(e^s)$ for $s  >=  0$. Then $L_A(n) = e^(h(nu))$ and $L_B(n) = e^(n  dot  h(u))$ where $u =  log  r > 0$. The inequality becomes $n  dot  h(u)  >=  h(nu)$.

*Step 2 (Concavity).* We have $h(0) = 0$ (since $f(1) = 1$). Computing the second derivative yields $h''(s) = (p-q)  dot  e^s  dot  [(1-p)(1-q) - (p  dot  q)  dot  e^(2s)] / D(s)^2$ where $D(s) > 0$. The sign factor $(1-p)(1-q) - (p  dot  q)  dot  e^(2s)$ equals $1 - p - q$ at $s = 0$ --- which is $ <=  0$ when $p + q  >=  1$ --- and is strictly decreasing in $s$. Hence $h''(s)  <=  0$ for all $s  >=  0$, establishing that $h$ is concave on $[0, o dot o)$.

*Step 3 (Conclusion).* A concave function through the origin satisfies $h(s)/s$ non-increasing: for $0 < u  <=  nu$, we have $h(u)/u  >=  h(nu)/(nu)$, so $n  dot  h(u)  >=  h(nu)$. Exponentiating gives $[f(r)]^n  >=  f(r^n)$, i.e., $L_B(n)  >=  L_A(n)$. Since both agents share the same prior and the posterior is a strictly increasing function of the likelihood ratio, Bob's posterior is at least as far from the prior as Alice's. The inequality is strict for $n  >=  2$ (by strict concavity on $(0, o dot o)$). $square$

The full proof, including the strictness argument and monotonicity of the gap, is given in the supplementary materials.

_Numerical verification._ The theorem has also been verified computationally across 609,700 parameter configurations with $p + q  >=  1$, $delta  i dot n  (0, 0.5)$, and $n$ up to 500, with zero violations. Every parameter configuration used in this paper's examples has been verified individually.

// Verified numerically: 609,700 configurations with p+q >= 1, delta in (0, 0.5), n up to 500: zero violations. All paper-specific configurations also verified.

The theorem has an important practical implication: in the analytic regime where $p + q  >=  1$, _double-counting evidence inflates confidence rather than diluting it_. An agent who mistakenly treats correlated observations as independent will be more confident in whichever direction the evidence points. This means the error is systematically biased, not merely noisy. A physician who treats three correlated symptoms as independent does not end up with a noisier diagnosis; in the parameter settings studied here she ends up with a diagnosis that is too confident. A news consumer who treats ten echoes of the same report as independent does not end up more uncertain; she ends up more certain than the evidence warrants.

=== 3.4 Undetectability by Standard Self-Consistency Criteria

The most troubling feature of the divergence is that Bob cannot detect his error using any standard Bayesian self-consistency check.

We emphasise that properties (i)--(iii) below --- the probability axioms, conditionalization, and Dutch book immunity --- are satisfied trivially by any application of Bayes' theorem to any model, correct or not. They are properties of the _updating rule_, not of the _evidence model_. We include them because they constitute the standard criteria by which Bayesian epistemology evaluates an agent's rationality: an agent who satisfies (i)--(iii) is, by the lights of the normative theory, doing everything the theory asks. The significance of the theorem is not that these properties are hard to satisfy --- they are not --- but that satisfying them provides no assurance that the evidence model is correct.

*Proposition (Undetectability by Standard Self-Consistency Criteria).* _Bob's beliefs at every step of his sequential updating satisfy:_

+ *Probability axioms.* $P_("Bob")(H  |  X)  i dot n  [0, 1]$, and $P_("Bob")(H  |  X) + P_("Bob")( not  H  |  X) = 1$.

+ *Conditionalization.* Each sequential update $P_(n+1)(H) = (P_n(H)  dot  P(X_(n+1)  |  H))/(P_n(H)  dot  P(X_(n+1)  |  H) + P_n( not  H)  dot  P(X_(n+1)  |   not  H))$ is a valid application of Bayes' theorem.

+ *Dutch book immunity.* At every step, $P_("Bob")$ is a coherent probability function. No Dutch book can be constructed against Bob based on his stated credences.

+ *Self-calibration under own model.* If data are generated from Bob's own model (i.i.d. observations), his posteriors are calibrated: when he assigns credence $p$, the hypothesis is true approximately fraction $p$ of the time.

_Proof._ Claims (i)--(iii) follow from the structural properties of Bayesian updating. Bob applies Bayes' theorem with well-defined conditional probabilities at each step. His per-observation likelihood $P(X_i = 1  |  H) = p(1-delta) + (1-p)delta$ is a valid probability (in $[0,1]$), and conditioning on it via Bayes' theorem preserves the probability axioms and coherence (de Finetti 1937). Conditionalization holds by construction: Bob _defines_ his posterior at step $n+1$ as the result of conditioning his step-$n$ distribution on $X_(n+1)$, using his per-observation likelihoods. This is a valid instance of Bayes' theorem regardless of whether the observations are actually independent. Dutch book immunity follows from coherence: any coherent probability function is immune to Dutch books (Ramsey 1926; de Finetti 1937).

// Verified numerically: posteriors sum to 1 at every step (max error: 0.00e+00), conditionalization holds (max error: 0.00e+00), no Dutch book exploitable (max expected gain: 1.11e-16), probability axioms satisfied (0 violations in 100 steps). See verification/check_undetectability.py

Claim (iv) requires more care. Self-calibration is a frequentist property: an agent is calibrated if, among all cases where she assigns credence $p$ to $H$, the hypothesis is true approximately fraction $p$ of the time. Under Bob's own model, the observations are i.i.d. If data are generated from this model and Bob updates sequentially, his posteriors will be calibrated --- this is a standard result in Bayesian statistics (Dawid 1982). Self-calibration under one's own model is a relatively weak property --- it is nearly tautological that an agent whose data matches her model will appear calibrated. We include it because it completes the standard battery of Bayesian self-consistency criteria, not because it is individually impressive. The critical qualification is _under his own model_. Under the true model (where observations are correlated), Bob's posteriors are not calibrated. But Bob has no way to detect this discrepancy without external validation against the true data-generating process.

// Verified numerically: Bob passes self-calibration with max calibration error 0.078 across 1000 trials. See verification/check_undetectability.py, verify_self_calibration()

The proposition is deliberately modest in its individual checks --- each is trivially satisfied by any correct application of Bayes' theorem. The force of the result is cumulative: an agent who passes _every_ standard internal check considered here can still be wrong by 95 percentage points. The checks that the thin normative theory provides are necessary conditions for rationality; they are not remotely sufficient for correct belief revision. They constrain the updating procedure but say nothing about whether the evidence model is correct. Bob's error is not in how he updates but in what he takes to be the evidence. His beliefs are internally consistent, probabilistically coherent, immune to exploitation, and calibrated by his own lights. They are also wrong by up to 95.5 percentage points. This is what distinguishes the individuation gap from the ordinary application conditions of normative theories: not merely that the theory is silent on an input (many theories are), but that the theory's own diagnostic criteria provide no warning that the input has gone wrong.

We stress the scope of the claim. It is established only for these five internal criteria. We do not claim that no conceivable diagnostic could detect the error. _Posterior predictive checks_ and related model-criticism tools can reveal some forms of mismatch without prior access to the true dependency structure. But they do so only relative to extra choices --- a richer model class, discrepancy statistics, and empirical comparison procedures --- that go beyond the thin normative core of probability axioms, conditionalization, and Dutch book arguments. That is precisely our point: such tools may be excellent Bayesian practice, but they are not generated by self-sufficient conditionalization alone.

=== 3.5 Quantitative Examples

The abstract model of Sections 3.1--3.4 instantiates concretely. We present a concrete example, verified numerically, to show that the divergence is not an artefact of extreme parameter choices.

==== Low-Base-Rate Screening

The abstract's 95-percentage-point headline is not merely asymptotic. It appears in a concrete low-base-rate case already at moderate sample sizes. Let $pi = 0.02$, $p = 0.70$, $q = 0.30$, and $delta = 0.05$. After ten correlated positive observations, Alice's posterior is 4.5% while Bob's is 97.5% --- a gap of 92.9 percentage points. By fifty observations, Alice remains at 4.5% while Bob is effectively at 100%, yielding a gap of 95.45 percentage points.

// Verified numerically: prior=0.02, p=0.70, q=0.30, delta=0.05. n=10 gives Alice 4.55%, Bob 97.46%, gap 92.9pp. n=50 gives Alice 4.55%, Bob ~100%, gap 95.45pp.

This is the low-base-rate screening regime behind the theorem's headline number. It is not meant as the most representative everyday case; it is the clearest concrete instantiation of the asymptotic result. The next example returns to the more clinically familiar three-symptom case.

==== Medical Diagnosis

Returning to the lupus example of Section 1.2, we now instantiate it within the formal model of Section 3.1. The parameters are: base rate $pi = 0.05$, latent marker probabilities $p = 0.80$ (under lupus) and $q = 0.15$ (under no-lupus), and symptom noise $delta = 0.10$. With all three symptoms present, Alice (who marginalises over the shared inflammatory marker) obtains a posterior of 22%, while Bob (who multiplies marginal likelihoods) obtains 67% --- a gap of 45 percentage points. With a higher base rate ($pi = 0.15$), the gap narrows to 39 percentage points but remains clinically consequential: Alice at 48%, Bob at 87%.

// Verified numerically: prior=0.05 gives Alice 21.79%, Bob 66.70%, gap 44.9pp (with p=0.80, q=0.15, delta=0.10). Prior=0.15 gives Alice 48.30%, Bob 87.04%, gap 38.7pp (same parameters).

Further quantitative examples --- including news cascades (19pp gap) --- are developed in Section 4. In every case, the divergence is large enough to change practical decisions, and Bob's beliefs are internally coherent.

=== 3.6 Information-Theoretic Interpretation

The divergence has a clean information-theoretic characterisation. Alice's effective sample size converges to approximately 1 for any $n$: her log-likelihood ratio converges to $ log (p/q)  approx  0.847$ and remains constant. Bob's effective sample size is $n$: his log-likelihood ratio scales linearly (7.54 at $n = 10$, 75.38 at $n = 100$, 376.89 at $n = 500$). The effective sample size ratio is approximately $n : 1$. Bob believes he has $n$ independent data points. Alice knows he has approximately one. The more evidence Bob accumulates, the _more wrong_ he becomes.

// Verified numerically: Alice's LLR is 0.8473 for all n from 10 to 500. Bob's LLR scales exactly linearly (ratio n=500/n=10 = 50.0000). See verification/check_divergence_theorem.py, verify_information_scaling()

Hurlbert (1984) identified the statistical version of this problem as _pseudoreplication_: treating non-independent observations as independent. He found 27% of ecological studies committed this error. Scariano and Davenport (1987), as reported in Lazic (2010), showed that even modest correlations ($rho = 0.30$) inflated Type I error rates from 5% to 37%. Our contribution is to show that pseudoreplication is a manifestation of a foundational gap in Bayesian epistemology. The statistical fix (use the correct model) begs the epistemological question (how do you know the correct model?).

The information-theoretic perspective also clarifies why the Section 3.4 diagnostic result holds. Coherence is a _synchronic_ property --- it concerns the internal consistency of a probability assignment at a single time. Whether the information content attributed to evidence matches its actual information content is a _diachronic_ and _external_ property that coherence cannot capture.

=== References

- Dawid, A. P. (1982). "The Well-Calibrated Bayesian." _Journal of the American Statistical Association_ 77(379): 605--613. DOI: 10.1080/01621459.1982.10477856.
- de Finetti, B. (1937). "La prévision: ses lois logiques, ses sources subjectives." _Annales de l'Institut Henri Poincaré_ 7(1): 1--68. English translation in Kyburg & Smokler (eds.), _Studies in Subjective Probability_ (1964).
- Hurlbert, S. H. (1984). "Pseudoreplication and the Design of Ecological Field Experiments." _Ecological Monographs_ 54(2): 187--211.
- Lazic, S. E. (2010). "The Problem of Pseudoreplication in Neuroscientific Studies." _BMC Neuroscience_ 11:5. DOI: #link("https://doi.org/10.1186/1471-2202-11-5")[10.1186/1471-2202-11-5]
- Ramsey, F. P. (1926). "Truth and Probability." In _The Foundations of Mathematics and Other Logical Essays_, ed. R. B. Braithwaite. London: Kegan Paul (1931), pp. 156--198.
- Scariano, S. M. and Davenport, J. M. (1987). "The Effects of Violations of Independence Assumptions in the One-Way ANOVA." _American Statistician_ 41(2): 123--129. DOI: #link("https://doi.org/10.1080/00031305.1987.10475459")[10.1080/00031305.1987.10475459]


== 4. Evidence Individuation in Practice

The formal model of Section 3 establishes that misindividuation can produce arbitrarily large posterior distortions that are not exposed by the standard internal criteria discussed there. This section shows that the problem is not confined to an abstract parameter regime. We present four examples --- two practical, two from the history of physics. The first two are direct illustrations of the formal problem: two agents observe the same phenomena, individuate the evidence differently, and arrive at substantially different posteriors. The latter two are *interaction cases*: they show how evidence individuation can become entangled with theory change, catch-all failure, and conceptual unification.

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

=== Transition: From Practical to Foundational

The first two examples --- medical diagnosis and news cascades --- involve dependency structures that are, in principle, discoverable from data or institutional knowledge. (Further practical examples, including correlated datasets in meta-analysis and gravitational-wave detection, are discussed in the supplementary materials.) The remaining examples are different in kind. They are not offered as clean Section-3-style counterexamples in which a Bayesian uniquely fails while some rival framework straightforwardly succeeds. The point is narrower: once the relevant unifying theory is available, Bayesian machinery can represent the correct individuation. What conditionalization alone does *not* tell the agent is how to reach that representation in the first place. These historical cases therefore illustrate interaction between evidence individuation, theory-ladenness, and the catch-all problem.

=== 4.3 Gravitational Lensing

When light from a distant quasar passes near a massive foreground galaxy, general relativity predicts that the light will be bent, producing multiple images of the same source. In the most dramatic cases --- Einstein crosses and Einstein rings --- a single quasar appears as four distinct point sources arranged symmetrically around the lensing galaxy. The first such system, the "Twin Quasar" Q0957+561, was discovered by Walsh, Carswell, and Weymann in 1979, and its identification as a gravitational lens rather than two distinct objects required spectroscopic confirmation that both images had identical redshifts and spectral features.
The individuation problem here is stark. An astronomer who does not know about gravitational lensing sees four point sources in a quad-lensed system and counts four quasars --- four independent observations of active galactic nuclei at that redshift. An astronomer who understands general relativity and lensing geometry sees one quasar observed four times through four different light paths. The evidence for the existence of a quasar at that position and redshift is one observation, not four. If the four images are naively treated as independent detections, the inferred population density of high-redshift quasars is inflated by a factor of four, and the confidence in the existence of this particular object is overcounted.

What makes this example philosophically relevant is not that Bayesianism could never accommodate the correct individuation once lensing theory is in hand. Of course it can. The point is that conditionalization alone does not tell a pre-theoretic agent whether the four points should count as four independent detections or one multiply imaged source. That determination depends on optical and gravitational theory. Historically, lensing observations were never the sole support for general relativity, and they should not be presented as if they were. The case is best read as illustrating theory-laden individuation: what counts as one observation already depends on a theoretical representation of the phenomenon.

=== 4.4 Electromagnetism (Maxwell)

Before Maxwell's unification in the 1860s, electrical and magnetic phenomena were studied as separate domains of physics. Coulomb's law described the force between charges; Ampere's force law described the interaction between current-carrying wires; Faraday's law described electromagnetic induction. These were treated as bodies of evidence for _different_ theories in _different_ hypothesis spaces. A Bayesian agent in 1850 would reasonably run two separate inferences: one about the nature of electrical forces, using electrical evidence, and one about the nature of magnetic forces, using magnetic evidence. The evidence from each domain would be treated as independent because the agent had no theoretical reason to connect them.

Maxwell's equations revealed that the two domains are one phenomenon. Electric fields and magnetic fields are components of a single electromagnetic field tensor. Oersted's 1820 observation that a current-carrying wire deflects a compass needle is simultaneously electrical evidence and magnetic evidence, because the distinction between the two categories is an artifact of the pre-unification conceptual framework. The "independent" bodies of evidence were correlated all along --- correlated through the shared underlying electromagnetic field that neither domain's theories acknowledged.

This case is best read as an interaction between the evidence individuation problem and the catch-all collapse developed in Kaye (2026), not as a pure Section-3-style double-counting theorem. *First*, the unified theory lived in the _catch-all of both_ hypothesis spaces: Maxwell's electromagnetism was an unconceived alternative for the electrical inference and for the magnetic inference simultaneously. *Second*, once the unified theory is available, it reveals that the two bodies of evidence are not independent bodies of support for two separate domains but manifestations of one underlying electromagnetic structure. *Third*, the pre-unification framing fragments what should eventually become one inference problem into two. A Bayesian in 1850 could update coherently within the electrical and magnetic models then available; the point is that conditionalization alone does not generate the shift to the unified representation in which the evidence is correctly organised.

=== 4.5 Summary

(Further examples --- including dark matter, wave-particle duality, and LIGO gravitational-wave detection --- are discussed in the supplementary materials. Those cases, like electromagnetism, are best read as interaction cases rather than as clean formal counterparts of Section 3.)

#table(
  columns: 6,
  align: (left, center, center, center, center, left),
  [Domain], [Obs.], [Alice], [Bob], [Gap], [Key dependency], [Medical diagnosis], [3], [22%], [67%], [45pp], [Shared inflammation], [News cascade], [10], [81%], [~100%], [19pp], [Shared wire source], [Gravitational lensing], [4], [1 quasar], [4 quasars], [4x count], [Shared source via GR], [Electromagnetism], [many], [1 force], [2 forces], [---], [Shared EM field]
)

The examples progress from cases where the dependency structure can, in principle, be learned from the data (medical diagnosis, news cascades) to cases where the relevant evidential partition is itself theory-laden (gravitational lensing, electromagnetism). In the first group, the individuation problem appears in its cleanest and most directly formalised form. In the second group, the point is more exploratory: correct evidence structure depends on theoretical representation and can interact with unconceived alternatives.

Three patterns emerge. First, the practical examples instantiate the confidence-inflation pattern established analytically in Section 3.3's proved regime and numerically in the examples studied here. Second, in the practical cases, the error is not exposed by the internal criteria discussed in Section 3.4. Third, the historical cases suggest that evidence individuation can interact with catch-all collapse and hypothesis-space fragmentation, a connection developed more explicitly in Section 6.

=== References

- Bikhchandani, S., Hirshleifer, D., and Welch, I. (1992). "A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades." _Journal of Political Economy_ 100(5): 992--1026. DOI: #link("https://doi.org/10.1086/261849")[10.1086/261849]
- Kaye, Max (2026). "Catch-All Collapse." Manuscript.
- Walsh, D., Carswell, R.F., and Weymann, R.J. (1979). "0957+561 A, B: Twin Quasistellar Objects or Gravitational Lens?" _Nature_ 279: 381--384. DOI: #link("https://doi.org/10.1038/279381a0")[10.1038/279381a0]


== 5. Bayesian Defenses and Why They Fail

The foundational gap (Section 2) and the formal divergence results (Section 3) present a structural challenge for self-sufficient Bayesian epistemology: it presupposes that evidence arrives pre-individuated, provides no internal procedure for individuation, and produces arbitrarily distorted posteriors when individuation is wrong. The examples in Section 4 show this is not an abstract worry but a recurring feature of actual scientific reasoning. This section considers the most important defenses a Bayesian might offer. We present each at its strongest before showing why it fails against the specific problem of evidence individuation.

=== 5.1 "Just Use the Correct Joint Likelihood"

==== The Defense, Steelmanned

The most natural Bayesian response is that the problem dissolves once you model dependencies correctly. If observations $E_1, ..., E_n$ are correlated, a competent Bayesian should not treat them as independent. Instead, she should write down the joint likelihood $P(E_1, ..., E_n  |  H)$, which captures whatever correlations exist. The joint likelihood is the correct object; treating observations as independent is a modelling error, not a foundational problem. The Bayesian framework _permits_ joint likelihoods --- indeed, it requires them in general. Fitelson (2001) formalises the relevant notion of confirmational independence and shows that screening-off conditions determine when sequential updating is valid. The framework has the resources; the user just needs to deploy them. Stegenga and Menon (2017) further complicate the picture: they distinguish ontic independence (physically separate evidence sources) from probabilistic independence (the screening-off condition), and show that the former does not guarantee the latter. Even evidence from separate instruments or experiments may fail to be probabilistically independent if they share a common cause.

==== Why It Fails

The defense presupposes knowledge of the dependency structure --- the very thing that correct individuation requires. How does the agent acquire this knowledge? Three routes present themselves, each failing.

*(a) She already knows the dependency structure.* If the agent already knows which observations are correlated, how strongly, and through what mechanism, then she can indeed write down the correct joint likelihood. But this knowledge is precisely the explanatory understanding that Bayesian updating on evidence is supposed to help her acquire. A physician who already knows that fever, rash, and joint pain share a common inflammatory pathway may still need Bayesian updating within that model; what she does not need Bayesian updating to do is determine the relevant dependency structure in the first place.

*(b) She learns it from data.* The agent might try to learn the dependency structure empirically --- estimating correlations from observed data. But estimating correlations requires a model of what is being correlated, which itself requires individuation decisions. To estimate the correlation between "fever" and "rash," she must first decide that these are the relevant evidence variables, that they are the right level of granularity, and that she has correctly identified the sample space. Each of these decisions is an individuation choice. The learning procedure presupposes what it is supposed to establish.

*(c) She uses a hierarchical model.* Rather than committing to a single individuation, the agent places a prior over possible dependency structures and lets the data adjudicate. This is a core Bayesian technique with well-understood theory. But it pushes the individuation problem up one level without solving it. The prior over dependency structures must itself be specified: the agent must enumerate candidate structures, parameterise them, and assign priors --- decisions requiring the background knowledge the framework is supposed to help acquire. The space of possible structures grows combinatorially and includes structures the agent has not conceived, reintroducing the catch-all problem at the meta-level (Kaye 2026). In the electromagnetism case, no enumeration of plausible dependency structures before Maxwell would have included the unification, because the unification was the theoretical advance itself.

The defense also underestimates the problem's scope. In many of the cases considered in Section 4 --- the news cascade, the dark matter evidence, the electromagnetism unification --- the correlation structure is not merely unknown but _unknowable_ without the very theoretical advance that the evidence was supposed to support. Pre-Maxwell, no physicist could have written down the correct joint likelihood for electrical and magnetic observations, because the correlation between them was the content of the unconceived theory.

=== 5.2 "This Is Just Model Misspecification"

==== The Defense, Steelmanned

Every inferential framework can be misapplied. A frequentist who uses the wrong test statistic, a likelihoodist who computes the wrong likelihood ratio, a machine learning practitioner who trains on biased data --- all suffer from model misspecification. The evidence individuation problem, on this view, is simply the Bayesian instance of a universal difficulty. It shows that Bayesian reasoning requires correct inputs to produce correct outputs --- a tautology that applies to any framework. Bovens and Hartmann (2003) explicitly treat the dependency structure as a modelling input; the framework accommodates different structures, and the modeller's job is to choose wisely. Blaming Bayesianism for incorrect modelling choices is like blaming arithmetic for a bookkeeper's errors.

==== Why It Fails

The defense is correct that all frameworks can be misapplied. But Bayesianism does not always present itself as merely one inferential tool among many. In its more ambitious forms, it presents conditionalization and coherence as the _general-purpose epistemological framework_ for rational belief revision. If that self-sufficient version of Bayesian epistemology requires correct specification of the dependency structure but cannot provide it, then it is not self-sufficient. The inputs it needs (what counts as evidence, how evidence items relate to each other) lie outside the thin normative core.

Jaynes himself concedes the point. He acknowledges that "we have no formal theory at all on the process of 'optimal hypothesis formulation'" (2003, p. 518) and that the probability calculus "does not have the creative imagination to invent new hypotheses for us" (p. 515). Model specification --- which includes evidence individuation --- is prior to the Bayesian apparatus, not part of it.

This matters because the individuation problem interacts with the catch-all collapse established in Kaye (2026). The catch-all paper showed that the hypothesis-space input to Bayes' theorem --- specifically, the catch-all likelihood $P(E  |  H_c)$ --- is a free parameter the framework cannot assign. The present paper shows that the evidence input is similarly underdetermined. A framework that cannot specify _either_ of its two central inputs --- the hypothesis space or the evidence --- is not merely subject to the universal hazard of misspecification. The gap between providing the update rule and providing correct inputs to the update rule is quantifiably enormous (posterior divergences exceeding 95 percentage points), directionally asymmetric in the proved regime of Section 3.3, and not exposed by the standard internal criteria discussed in Section 3.4.

The model-misspecification defense also fails to account for the weakness of the thin theory's _internal_ diagnostics. A Bayesian agent who double-counts correlated evidence produces posteriors that satisfy every internal consistency criterion canvassed in Section 3.4: they are coherent, they sum to one, they obey conditionalization, and they are immune to Dutch books. Posterior predictive checks, residual analysis, or cross-validation can often flag problems, and we do not deny that. But they do so only by adding richer diagnostic machinery beyond the probability axioms and the bare conditionalization norm. They can reveal mismatch without already knowing the true structure; what they do not do is make self-sufficient conditionalization complete.

The robust Bayesian literature makes the same point in a different register. Robustness analysis studies how posterior conclusions vary across _chosen families_ of priors and likelihoods (Berger 1994). That is an important response, but it concedes rather than eliminates the problem here: once multiple evidence structures are admitted, the output is a family of posteriors whose spread depends on a user-specified family. Robust Bayes quantifies the underdetermination; it does not tell the agent which family of individuation structures is the right one.

==== A note on convergence theorems

We note that the classical convergence theorems (Savage 1954, Ch. 3; Edwards, Lindman, and Savage 1963) --- often cited as showing that priors wash out with enough evidence --- assume a _shared likelihood function_ across agents. Alice and Bob do not share a likelihood function: they disagree about the dependency structure of the evidence, which affects the likelihood itself. The convergence theorems therefore do not apply to the individuation problem: agents who disagree about individuation will not converge, because their disagreement is about the evidence model, not the prior.

==== The "merely practical" variant

A related defense holds that the problem is merely practical: a sufficiently knowledgeable agent would individuate correctly. But this is self-undermining. An agent who already knows the causal structure of the world may still use Bayesian updating within that structure; what she does not need Bayesian updating to do is _identify_ the dependency structure. The "perfectly knowledgeable agent" defense presupposes the outcome of inquiry to justify the tool of inquiry. The strongest version appeals to the Bayesian workflow described by Gelman and Shalizi (2013): posterior predictive checks, cross-validation, and model comparison. If that defense succeeds, it concedes our central point: bare conditionalization alone is insufficient, and successful inquiry requires additional resources for model criticism.

=== 5.3 "Model Checking Is Just Higher-Order Conditionalization"

==== The Defense, Steelmanned

A sophisticated Bayesian can accept everything in the previous section and still resist the paper's conclusion. She grants that object-level conditionalization on a fixed evidence model is not enough. But this, she says, is not a problem for Bayesianism because model checking and model revision are themselves Bayesian. Let $M_1, ..., M_k$ be candidate evidence models --- say, an i.i.d. model and a latent-common-cause model. The agent places priors over these models, chooses discrepancy statistics or predictive targets, and updates on the data. On this view, posterior predictive checking and structure learning are simply higher-order conditionalization over evidence models. Nothing "outside Bayesianism" is needed; the framework is recursive rather than incomplete.

==== Why It Fails

This reply succeeds only in a restricted sense that already grants the paper's main point.

*First, it works only relative to a pre-specified meta-model space.* If the relevant candidates are already in hand --- for example, an i.i.d. model and a latent-common-cause model --- then Bayesian updating can indeed choose between them. We grant this. But the crucial question is where that meta-space comes from. The recursive move does not generate it; it presupposes it.

*Second, the same representation problem recurs one level up.* To compare evidence models, the agent must already have decided how to represent the observations: as fever/rash/joint-pain, as inflammatory syndrome, as wire reports plus echoes, and so on. Those are individuation choices. The higher-order Bayesian machinery operates _after_ the data have been carved into variables and discrepancy statistics.

*Third, posterior predictive checking can reveal mismatch without fully specifying the true dependency structure, but only relative to chosen diagnostics.* A correlation-sensitive discrepancy statistic may reveal that an i.i.d. model is failing. That is genuine progress. But it does not by itself supply the correct replacement structure, and it will miss failures that the chosen discrepancies do not track. The same gap therefore reappears at the meta-level: Bayesian updating can compare the models you have represented, not invent the decisive unconceived one.

The recursive Bayesian reply thus relocates the gap rather than closing it. It shows that Bayesian methods can be extremely useful once a sufficiently rich model class and representation are available. It does not show that self-sufficient conditionalization can generate those resources from within its own thin normative core.

=== 5.4 "Use Causal Bayesian Networks"

==== The Defense, Steelmanned

Pearl's (2009) causal Bayesian networks provide a rigorous framework for representing and reasoning about dependencies. A directed acyclic graph (DAG) encodes which variables causally influence which others; the d-separation criterion (Pearl's graphical criterion for reading conditional independence from a directed acyclic graph) reads off conditional independencies from the graph structure. If the agent has the correct DAG, she can determine exactly which observations are independent, which are correlated, and what the correct factorisation of the joint likelihood is. Causal Bayesian networks solve the individuation problem by making the dependency structure an explicit, formal part of the model. Wheeler and Scheines (2013) show that causal structure determines the connection between coherence and confirmation, further demonstrating that getting the causal structure right is both necessary and sufficient for correct evidential reasoning.

==== Why It Fails

The defense relocates the problem rather than solving it. Pearl (2009, p. 40) is himself explicit about this: behind every causal claim there must lie some causal assumption that is not discernible from the joint distribution and hence not testable in observational studies; commencing causal analysis requires untested, judgmental assumptions about the directed acyclic graph.

The DAG must come from outside the Bayesian framework. It must be supplied by domain expertise, theoretical knowledge, or experimental intervention --- none of which are outputs of Bayesian conditionalization. The question "what is the correct DAG for these observations?" is precisely the individuation question in causal clothing.

Structure-learning algorithms --- procedures that attempt to infer the DAG from data --- do not escape the circularity. These algorithms require data, and the data must be organised into variables with defined sample spaces and measurement protocols. The choice of variables is itself an individuation decision: whether to represent a patient's condition as "fever" and "rash" (two variables) or "febrile rash syndrome" (one variable) determines the space of DAGs the algorithm can discover. The algorithm operates downstream of the individuation choice, not upstream of it.

Moreover, Pearl's framework assumes that the relevant causal variables have been identified. In the cases that most concern us --- where evidence from apparently separate domains turns out to be connected by an unconceived theory --- the correct causal variables are unknown precisely because the unifying theory has not yet been conceived. Pre-Maxwell, no causal DAG included "electromagnetic field" as a variable connecting electrical and magnetic observations. The causal structure that would have solved the individuation problem was the theoretical advance itself.

Wheeler and Scheines (2013) reinforce rather than undermine this point. Their result that causal structure determines the coherence-confirmation link shows that _getting the structure right is essential_. But the structure is not a Bayesian output --- it is a Bayesian input. The framework's correctness is conditional on an input it cannot generate.

=== 5.5 "Solomonoff Induction Solves This"

==== The Defense, Steelmanned

Solomonoff's (1964) universal prior assigns nonzero probability to every computable hypothesis, including hypotheses that encode arbitrary dependency structures among observations. A Solomonoff agent does not need to pre-specify whether observations are independent, because the universal prior already contains programs that generate correlated observations from latent common causes, programs that generate independent observations, and every other computable dependency structure. As the agent accumulates data, the posterior concentrates on programs whose output matches the observed sequence --- including programs that correctly model the correlations. The individuation problem is thus solved in principle: a sufficiently powerful Bayesian agent with the universal prior would eventually learn the correct dependency structure from data alone.

==== Why It Fails

The defense fails on three grounds, each independently sufficient.

*First, Solomonoff induction is uncomputable.* The universal prior is defined over all computable functions, and computing the posterior requires summing over this infinite space --- a task that is itself not computable. No finite agent can implement Solomonoff induction. This is not a practical limitation that might be overcome with more computing power; it is a theorem (the uncomputability of the Kolmogorov complexity function). Any real agent must use an approximation, and the choice of approximation reintroduces the individuation problem: the approximation must decide which dependency structures to include in its truncated hypothesis space, which is an individuation decision.

*Second, the representation problem precedes the computation.* Even granting an oracle for the universal prior, the agent must represent her observations as a sequence of symbols in some alphabet. The question of what counts as "one observation" --- whether the data stream is parsed as (fever, rash, joint-pain) or as (inflammatory-syndrome) --- is prior to the Solomonoff computation. The universal prior is defined over binary strings, and the encoding of observations into binary strings embeds individuation choices. Two encodings that carve the observation stream differently will, in general, yield different posterior weightings over programs. The representation is an input to the computation, not an output of it.

*Third, approximations inherit the individuation problem.* Practical approximations to Solomonoff induction --- such as AIXI (Hutter 2005) and its computable variants, or minimum description length (MDL) methods --- must choose a reference class of programs, a time bound on computation, or a model class over which to optimise. Each of these choices embeds assumptions about what kinds of dependency structures are worth considering, how observations should be parsed, and what level of granularity is appropriate. These are individuation decisions made by the designer of the approximation, not discovered by the approximation itself. The problem is not solved; it is displaced from the agent to the agent's designer.

=== 5.6 Summary

Each defense succeeds in a restricted domain. The joint likelihood defense (including hierarchical variants) works when the agent already knows or can enumerate the relevant dependency structures. Higher-order Bayesian model checking works when the relevant meta-model space, representation, and diagnostics are already in hand. Causal Bayesian networks work when the correct DAG is available. Solomonoff induction solves the problem in the limit --- but the limit is uncomputable, and every computable approximation reintroduces individuation choices. (Two further defenses deserve brief mention. De Finetti's exchangeability representation transforms the individuation problem into parameter estimation, but exchangeability is itself a substantive judgment requiring background knowledge, and it does not apply to heterogeneous evidence --- the most important cases involve different _kinds_ of observations bearing on the same hypothesis. The "merely practical" defense is addressed as a variant of the model-misspecification defense in Section 5.2.)

These restricted domains are precisely the cases where the individuation problem does not arise, or where the solution appeals to resources outside the Bayesian framework. In the cases that matter --- where the correct individuation requires theoretical knowledge the agent does not yet possess --- the defenses presuppose what they need to establish.

=== References

- Bovens, Luc, and Stephan Hartmann (2003). _Bayesian Epistemology_. Oxford University Press.
- Berger, James O. (1994). "An Overview of Robust Bayesian Analysis." _TEST_ 3(1): 5--124. DOI: #link("https://doi.org/10.1007/BF02562676")[10.1007/BF02562676]
- Edwards, Ward, Harold Lindman, and Leonard J. Savage (1963). "Bayesian Statistical Inference for Psychological Research." _Psychological Review_ 70(3): 193--242. DOI: #link("https://doi.org/10.1037/h0044139")[10.1037/h0044139]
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
- Wheeler, Gregory, and Richard Scheines (2013). "Coherence and Confirmation through Causation." _Mind_ 122(485): 135--170.


== 6. Both Inputs Are Underdetermined

Bayes' theorem computes a posterior from two inputs: a hypothesis space ${H_1, ..., H_n, H_c}$ and evidence $E$. The preceding sections have shown that the evidence input is underdetermined --- the posterior depends on how observations are individuated, and the framework provides no internal procedure for individuation. This section connects this result to the catch-all collapse established in Kaye (2026), shows that the two problems compound each other, and draws out the implications.

=== 6.1 The Catch-All Collapse

Kaye (2026) established that in open-world scientific reasoning --- where the true theory may not yet have been conceived --- Bayesian posteriors depend on an unassignable parameter: the catch-all likelihood $P(E  |  H_c)$, the probability of the evidence given that every considered theory is wrong. The catch-all ranges over unconceived theories whose predictions are unknowable, so the Bayesian faces a trilemma: assign this parameter a definite value (arbitrary), leave it unspecified (reducing posteriors to functions of a free parameter), or eliminate it by claiming exhaustiveness (historically falsified). In a representative scenario, the posterior of the leading hypothesis ranges from 22% to 59% --- a 37-percentage-point spread --- depending solely on the catch-all likelihood, and agents who agree on everything except $P(E  |  H_c)$ diverge to a 75-percentage-point gap under sequential updating.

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

The unification interaction illustrates --- through a single but historically important case --- that the catch-all collapse and evidence individuation are not merely parallel problems. In cases of theoretical unification, they are _the same problem_ viewed from different angles, and they produce a compound failure more severe than either alone. (Further examples exhibiting this same triple-failure structure, including wave-particle duality and dark matter, are discussed in the supplementary materials.)

=== 6.5 Connection to Winner Reversal

A brief connection to a further result. Winner reversal --- the phenomenon where expanding the hypothesis space causes the previously leading hypothesis to lose its top position --- shows that the hypothesis-space input can reverse conclusions. Evidence individuation shows that the evidence-space input can also reverse conclusions: reinterpreting what the evidence is (e.g., recognising that ten news reports derive from a single source) can shift the posterior by 19 percentage points (Section 4.2) or 45 percentage points (Demo 2), enough to reverse a diagnostic or policy conclusion. Both sides of Bayes' theorem are subject to conclusion-reversing reinterpretations that the framework cannot adjudicate internally.

=== References

- Kaye, Max (2026). "The Catch-All Collapse." Manuscript.


== 7. Computational Demonstrations

The formal arguments in the preceding sections establish that Bayesian posteriors are sensitive to an input --- the individuation of evidence --- that the framework cannot determine. The two demonstrations below make the point in a different register: runnable Python programs that put specific numbers into the machinery and let the output speak. Each setup is representative rather than adversarial. The code is in `demos/` at the root of this paper's directory; running it requires only NumPy and Matplotlib.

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
=== 7.3 The Cumulative Picture

(Two additional demonstrations --- a news cascade and a correlation sensitivity analysis --- are available in the supplementary code (`demos/demo3_news_cascade.py` and `demos/demo4_correlation_sensitivity.py`). The news cascade demo shows Alice stabilising at 82% while Bob reaches virtual certainty from the same wire-service echoes. The correlation sensitivity demo shows that the individuation problem is continuous, not binary: any misestimation of the dependency structure produces a corresponding posterior error.)

Taken together, the demonstrations establish that the posterior divergence between correctly and incorrectly individuating agents reaches 30--45 percentage points in representative parameter regimes, does not diminish with additional observations, and shifts practical decisions (clinical diagnosis, information assessment). None depend on adversarial parameter choices. The formal results of Section 3 --- the Divergence Theorem, the Confidence Inflation Theorem in its proved regime, and the diagnostic result of Section 3.4 --- predict exactly the patterns these demonstrations exhibit.

The paper's 95-percentage-point headline comes from a less representative but still concrete low-base-rate regime rather than from these illustrative demos. With $pi = 0.02$, $p = 0.70$, $q = 0.30$, and $delta = 0.05$, ten correlated positive observations already yield Alice at 4.5% and Bob at 97.5%, a gap of 92.9 percentage points; by fifty observations the gap reaches 95.45 percentage points (Section 3.5). The demos in this section are therefore best read as representative decision-shifting cases, while Section 3.5 supplies the explicit worked instance of the theorem's extreme regime.


== 8. Conclusion

=== 8.1 The Argument in Summary

This paper's contribution is not the observation that Bayesian norms have application conditions --- every norm does. It is the formal demonstration that, for orthodox precise Bayesian conditionalization construed as a self-sufficient epistemology, the application gap can be quantifiably enormous (Divergence Theorem: posteriors diverge by more than 95 percentage points in a worked low-base-rate case), directionally asymmetric (Confidence Inflation Theorem: in the proved regime $p + q  >=  1$, and in all numerically checked examples here, misindividuation inflates confidence rather than diluting it), and not exposed by the standard internal self-consistency criteria canvassed in Section 3.4. These are not generic complaints that model specification matters; they are formal results about the magnitude and character of a specific normative gap.

The _gap argument_ (Section 2) showed that Bayes' theorem takes evidence $E$ as input but the thin normative core provides no internal procedure for determining how to individuate observations into evidence items or ascertain their dependency structure --- a load-bearing input that the framework presupposes but cannot produce. The _fragility argument_ (Sections 3 and 7) showed that getting the individuation wrong is not merely noisy but can be silently catastrophic: an agent who treats correlated observations as independent computes posteriors that diverge from the correct values by up to 30 percentage points (Demo 1), 45 percentage points (Demo 2), and more than 95 percentage points in the low-base-rate screening regime of Section 3.5, with the naive agent's information growing as $O(n)$ while the true information content is $O(1)$. These distorted posteriors satisfy the internal self-consistency criteria enumerated in Section 3.4. The two arguments are logically independent: either could succeed even if the other failed. Together, they establish that the gap between what self-sufficient conditionalization prescribes and what correct belief revision requires is far larger than informal acknowledgments of "model specification matters" suggest.

=== 8.2 What Bayesianism Gets Right

In _closed-world_ settings --- where observations arrive with known dependency relations and the hypothesis space is exhaustive by construction --- Bayesian inference is excellent. Clinical trials with pre-registered endpoints, signal detection in engineered systems: these are domains where evidence individuation is settled by the experimental design itself, and Bayesian methods deliver calibrated results. Nothing in this paper challenges those successes.

What we dispute is the inference from "Bayesian methods work in well-defined domains" to "self-sufficient Bayesian conditionalization is the epistemology of science." The individuation problem arises in the messy, causally tangled, open-ended settings where scientific reasoning actually operates --- precisely the settings where that stronger epistemological ambition is most tempting and least secure.

=== 8.3 What This Paper Establishes --- And What It Does Not

*What we have shown.* The evidence individuation problem lies outside the scope of the thin normative core of orthodox precise Bayesianism. The consequences of incorrect individuation can be catastrophic (divergences of tens of percentage points, growing without bound, and exceeding 95 percentage points in a worked low-base-rate case), and the standard internal criteria of Section 3.4 do not reveal the error. This is a structural result: self-sufficient conditionalization lacks the resources to guarantee correct individuation.

*What we have not shown.* We have not shown that Bayesian inference is useless within well-specified models, that misindividuation is common in practice, or that any rival epistemology fully solves the individuation problem. We have not shown that every form of Bayesian practice is defective; model criticism, hierarchical modelling, and Bayesian workflow can be excellent once the relevant model classes and diagnostics are in hand. Nor have we shown an unconditional theorem that misindividuation always inflates confidence: the analytic result is proved for $p + q  >=  1$, and the same pattern is verified numerically in all examples studied here.

Even Jaynes, who comes closest to claiming completeness, acknowledges that Bayesian methods require problems to have "enough structure to determine all the needed apparatus" and that some problems "never evolve out of the exploratory phase" (2003, p. xii). Our contribution is to show that getting this prerequisite wrong produces errors of quantifiable magnitude (the Divergence Theorem) that are not exposed by the framework's standard internal criteria. A Bayesian who accepts our formal results and says "we always knew model specification matters" has conceded the gap's existence. Our response is that the magnitude, asymmetry, and diagnostic weakness of the gap are far stronger than that slogan suggests.

The key distinction is between Bayesianism as a _within-model statistical tool_ and Bayesianism as a _self-sufficient epistemology_. The Bayesian statistician who says "I fit a hierarchical model with a specified correlation structure" is doing good work. The Bayesian epistemologist who says "rational belief revision just is conditionalization on the evidence" is making a stronger claim --- one that presupposes the individuation problem has already been solved.

=== 8.4 The Cumulative Case

Together with the catch-all collapse (Kaye 2026), this paper shows that both inputs to Bayes' theorem can be underdetermined in open-world settings: the hypothesis space carries the unresolved catch-all likelihood $P(E  |  H_c)$, and the evidence space carries the unresolved individuation structure. These are not two instances of the same problem, but they interact and compound (Section 6.4). The historical unification cases suggest this interaction concretely: catch-all pressure, evidence individuation, and hypothesis-space fragmentation can all be present at once.

This is not death by a thousand cuts. It is two structural gaps at the foundation of any self-sufficient conditionalization picture. Bayes' theorem requires a fully specified hypothesis space and fully individuated evidence. In open-world scientific reasoning, neither can be supplied in a guaranteed, framework-internal, theory-neutral way.

=== 8.5 Toward Alternatives

If Bayesian epistemology is best understood as a coherence constraint and within-model statistical tool rather than as a complete epistemology, what fills the gap?

We do not propose to answer this question fully here, but the structural insight is worth stating clearly. Both inputs to Bayes' theorem --- the hypothesis space and the evidence space --- can be underdetermined in open-world reasoning. Any framework that aspires to reduce all belief revision to a mechanical procedure applied to these inputs inherits pressure from that underdetermination, because the inputs require the kind of theoretical, explanatory knowledge that inquiry is supposed to produce. Any adequate epistemology for open-world settings must therefore have resources for reasoning under structural uncertainty: the ability to proceed when the dependency structure among observations is unknown, the evidence space is not fully carved, and the hypothesis space may be incomplete. This is a constraint on candidate epistemologies, not an argument that one named alternative is already complete.

Several existing frameworks have features that address this constraint in different ways. _Imprecise probability_ frameworks (Walley 1991; Joyce 2010) allow the agent to represent uncertainty about the evidence model by maintaining a set of probability functions rather than a single one, avoiding the false precision that the individuation problem generates. _Likelihoodism_ (Royall 1997) evaluates the relative support for hypotheses without requiring normalised posteriors, which reduces (though does not eliminate) the sensitivity to individuation choices. _Model-based machine learning_ (Bishop 2013) treats the model structure as an explicit design choice subject to empirical validation, rather than as a pre-given input to a fixed update rule.

_Critical rationalism_ (Popper 1963) evaluates theories by subjecting them to criticism and attempted refutation rather than by computing posterior probabilities. The question "what is the dependency structure among these observations?" does not vanish under critical rationalism --- it remains a substantive question about the world --- but it plays a different role. Rather than being a prerequisite for the updating machinery, it is one of many questions that competing theories must address. A theory that correctly predicts the dependency structure (as Maxwell's electromagnetism predicted the connection between electrical and magnetic phenomena) is preferred over one that does not, but the preference is expressed through criticism and explanation, not through a likelihood calculation that requires the dependency structure as an input. The framework does not require the agent to commit to a specific individuation before reasoning can proceed.

We do not claim that any of these alternatives fully solves the individuation problem. Determining the causal structure of the world is hard under any framework. But the structural point stands: a framework that can proceed in a state of acknowledged ignorance about evidence structure --- whether by maintaining imprecise credences, by evaluating explanatory merit without requiring numerical posteriors, or by treating model structure as a conjecture subject to criticism --- is better positioned to handle the open-ended settings where the individuation problem arises than one that requires a definite individuation as input to every inference.

We note this possibility with the same modesty we applied in the companion paper. None of the alternatives mentioned above directly delivers quantitative decision guidance under uncertainty in the way that Bayesian methods do within well-specified models, and developing such guidance remains an open problem across epistemology. But the inability to assign numbers should not be counted as a disadvantage relative to a framework whose numbers are shown to be functions of underdetermined inputs. Every epistemology must face the fact that the world's causal structure is not given in advance. The question is whether a framework can proceed honestly in the face of that ignorance, or whether it papers over the ignorance with numbers that carry an appearance of precision they do not possess.

=== References

- Bishop, C. M. (2013). "Model-Based Machine Learning." _Philosophical Transactions of the Royal Society A_ 371(1984): 20120222. DOI: #link("https://doi.org/10.1098/rsta.2012.0222")[10.1098/rsta.2012.0222]
- Jaynes, E. T. (2003). _Probability Theory: The Logic of Science_. Cambridge: Cambridge University Press.
- Joyce, J. M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." _Philosophical Perspectives_ 24(1): 281--323. DOI: #link("https://doi.org/10.1111/j.1520-8583.2010.00194.x")[10.1111/j.1520-8583.2010.00194.x]
- Kaye, M. (2026). "The Catch-All Collapse: A Structural Problem for Bayesian Epistemology." Manuscript.
- Popper, K. R. (1963). _Conjectures and Refutations: The Growth of Scientific Knowledge_. London: Routledge and Kegan Paul.
- Royall, R. (1997). _Statistical Evidence: A Likelihood Paradigm_. London: Chapman & Hall.
- Walley, P. (1991). _Statistical Reasoning with Imprecise Probabilities_. London: Chapman & Hall.

#line(length: 100%)
*Supplementary materials note.* Supplementary materials including additional examples (correlated datasets, LIGO, dark matter, wave-particle duality), additional computational demonstrations (news cascade, correlation sensitivity), and all verification code are available in the paper's repository.
