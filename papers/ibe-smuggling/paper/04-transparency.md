## 4. The Transparency Asymmetry

This section argues that explicit IBE and Bayesian encoding of IBE differ in a property we call *transparency*: the structural availability of an inference's substantive commitments for external criticism. When explanatory reasoning proceeds through IBE, the commitments that drive the conclusion --- which explanatory virtues are weighted, how the evidence is parsed, what counts as "best" --- are part of the inferential output and can be challenged directly. When the same commitments are encoded in a Bayesian prior, they are compressed into a number that carries no information about the reasoning that generated it. When those commitments also implicitly determine the evidence individuation (Section 2), a second layer of opacity is added: the likelihood function, typically treated as a "given" in Bayesian analysis, is contaminated by explanatory judgments that neither the agent nor her critics can easily identify. Explicit IBE avoids the double circularity of Section 2.4 not because it makes better inferences, but because its commitments are visible and therefore criticizable.

### 4.1 What Transparency Means

We use "transparency" in a specific, structural sense. An inference procedure is transparent to the extent that its substantive commitments --- the judgments that make a difference to the conclusion --- are explicitly represented in the procedure's output or articulation in a form that permits criticism. Transparency is not introspective access: we are not asking whether an agent can report her own mental states. It is a property of the inference's *structure*. A transparent inference wears its commitments on its sleeve; an opaque one buries them in inputs that are treated as given.

The relevant question is not whether the agent *could* explain her reasoning if pressed. It is whether the inferential framework *requires* the reasoning to be articulated in a form that exposes it to challenge. A framework that demands articulation of explanatory commitments provides more purchase for criticism than one that accepts a number as input and asks no further questions.

This notion of transparency connects to a familiar theme in philosophy of science. Popper (1963, p. 36) argued that scientific theories should be "formulated clearly enough for [them] to be discussed critically." The point generalises beyond theories to inferential procedures: a procedure whose commitments are hidden from criticism is less epistemically productive than one whose commitments are exposed, because hidden commitments cannot be tested, revised, or refuted. We do not need to accept Popper's falsificationism to accept the narrower claim that criticizability is an epistemic virtue.

### 4.2 IBE's Transparency

When an agent reasons by inference to the best explanation, her explanatory commitments are part of the inferential output. She concludes that $H$ is the best explanation of the evidence, and in doing so she commits to:

1. **A parsing of the evidence.** The phenomena to be explained are specified as part of the inference. The agent says: "These are the facts that need explaining" --- and this specification is available for challenge. A critic can respond: "You have misdescribed the phenomena; what you call three independent facts are really three manifestations of one process."

2. **A set of explanatory virtues.** The agent appeals to specific features --- simplicity, unification, mechanism, scope --- in judging $H$ to be the "best" explanation. These appeals are part of the argument, not hidden inputs. A critic can respond: "Your notion of simplicity is the wrong one for this domain" or "You are weighting unification too heavily relative to predictive precision."

3. **A comparison class.** The agent has considered certain alternatives and judged $H$ superior. The alternatives and the basis for comparison are part of the reasoning and can be challenged: "You have not considered theory $T'$, which explains the evidence equally well without positing unobservables."

Lipton (2004, p. 56) makes this structural point when he argues that IBE involves a two-stage process of *generation* (identifying candidate explanations) and *selection* (choosing the best among them). Both stages involve substantive commitments, and both are available for criticism because they are part of the explicit reasoning. The explanationist does not simply announce a conclusion; she presents a case that can be interrogated at every step.

This does not mean that IBE practitioners always make their commitments fully explicit, or that they never smuggle in hidden assumptions. The claim is about the *structure* of the inference, not the *practice* of any particular reasoner. IBE as a mode of inference structurally requires that the basis for the explanatory judgment be articulable, because the judgment *is* the inference. The agent who says "$H$ is the best explanation" without being able to say *why* has not performed IBE; she has made an assertion.

### 4.3 Bayesian Encoding's Opacity

When explanatory commitments are encoded in a Bayesian prior, the structural situation is different. The prior $P(H) = 0.7$ carries no information about *why* 0.7, what explanatory considerations generated it, or how those considerations interact with other aspects of the inference. A critic who disagrees has no foothold: she can offer a different number ($P(H) = 0.3$), but she cannot engage with the *reasoning* that produced the number, because the reasoning has been compressed away.

This is not merely a practical inconvenience. It is a structural feature of the Bayesian formalism. Bayes' theorem takes as input a prior probability, not an explanatory argument. The formalism does not represent explanatory structure; it represents degrees of belief. When an explanatory judgment --- "Copernicus provides a more unified explanation than Ptolemy" --- is translated into a prior probability --- "$P(H_{\text{Copernicus}}) = 0.7$" --- information is lost. The structured judgment (which appeals to unification, identifies the relevant phenomena, and specifies how the explanation works) is replaced by a single number that could have been generated by any reasoning process whatsoever, or by no reasoning process at all.

Henderson (2014, p. 699) acknowledges a version of this point when she distinguishes constraint-based compatibilism from emergent compatibilism. Her objection to constraint-based compatibilism is that it provides no "independent motivation" for using IBE to constrain priors --- the Bayesian just *does* it, without the formalism generating any reason for the constraints. Henderson's emergent compatibilism is designed to address this by showing that explanatory structure emerges from natural priors without being imposed. But as we argued in Section 2, even emergent compatibilism encodes explanatory preferences in the prior (through the choice of "natural" parameter distributions), and the emergence of explanatory structure does not make the prior's explanatory commitments transparent --- it makes them harder to see.

### 4.4 The Individuation Layer

The prior is already opaque. The prior-induced individuation (Section 2) adds a second layer of opacity that is, in some respects, worse.

In standard Bayesian practice, the likelihood function $P(D \mid H)$ is treated as relatively uncontroversial compared to the prior. Bayesians who disagree about priors often agree on likelihoods, and the Bayesian literature frequently treats the likelihood as the objective component of the inference --- the part that represents what the data say, as opposed to the prior, which represents what the agent believed before seeing the data. The phrase "letting the data speak" captures this attitude: the likelihood is where the data's voice enters the inference.

But Section 2 showed that when the prior encodes explanatory preferences about causal structure, it implicitly determines the individuation of the evidence, which in turn determines the likelihood. The likelihood is no longer the data's independent voice; it is an echo of the prior's explanatory commitments. A Bayesian who assigns a higher prior to a unifying theory is thereby committed to an evidence model in which observations are correlated via a common cause (Section 2.2), which produces a different likelihood from the factored model implied by a non-unifying theory. The likelihood has been contaminated by the prior.

This contamination is less visible than the prior itself. Bayesian practitioners routinely scrutinise prior choices and conduct sensitivity analyses over alternative priors. The individuation of evidence, by contrast, is typically fixed before the analysis begins and never varied. It is part of the "model specification" that precedes Bayesian inference, and it is rarely subjected to the same critical examination as the prior. As a result, the explanatory commitments encoded in the individuation are even more hidden than those encoded in the prior.

The two layers of opacity compound each other. A critic who notices that the prior encodes an explanatory preference might demand justification for the prior. But even if the prior is defended or modified, the individuation remains fixed --- still silently reflecting the explanatory framework that generated the original prior. To fully expose the explanatory commitments encoded in the Bayesian inference, a critic would need to (a) identify the prior's explanatory basis, (b) trace the link from that basis to the induced individuation, and (c) evaluate whether the individuation is correct independently of the explanatory preference that generated it. The Bayesian formalism provides no tools for any of these steps.

#### Objection: Bayesian priors are transparent too

A sophisticated Bayesian might respond that priors are not as opaque as we have suggested. In careful Bayesian practice, the agent reports not just the prior but the reasoning behind it. Prior elicitation protocols (e.g., O'Hagan et al. 2006) are specifically designed to make the considerations underlying a prior explicit and subject to scrutiny. Sensitivity analysis --- computing posteriors under a range of alternative priors --- is standard practice and serves precisely the function of exposing the inference's dependence on prior commitments. A careful Bayesian who reports her prior, explains its basis, and conducts sensitivity analysis is being fully transparent.

<!-- CITATION_NEEDED: O'Hagan et al. (2006) or similar prior elicitation reference — verify exact title and publication details -->

#### Response

This response has force for the prior itself, and we acknowledge that careful Bayesian practice involves more transparency about priors than the bare formalism requires. But the objection does not address the individuation layer, and it concedes an important structural point.

First, the transparency of priors in careful practice is a feature of *Bayesian statistical methodology*, not of the Bayesian formalism. The formalism takes a number as input; it does not require an explanation. That careful practitioners supply explanations is a tribute to their scientific judgment, not a feature of the framework. By contrast, IBE *structurally* requires the explanatory basis to be articulated --- the inference *is* the explanatory argument. The difference is between a framework that demands transparency and one that permits it.

Second, and more importantly, even the most careful sensitivity analysis over priors does not expose the individuation. The standard practice is to vary $P(H)$ while holding the evidence model fixed. But if the prior and the individuation are jointly determined by the same explanatory framework (Section 2), then varying the prior while holding the individuation fixed is an incomplete analysis: it explores one dimension of the explanatory commitment while leaving the other dimension unexamined. A Bayesian who reports "my posterior is 0.8 under my preferred prior and 0.6 under a sceptical prior" has not addressed the possibility that both calculations use an individuation that was determined by the same explanatory judgment that generated the preferred prior. The sensitivity analysis is conducted *within* the explanatory framework, not *across* frameworks.

### 4.5 What This Section Establishes

We have argued that explicit IBE and Bayesian encoding of IBE differ in a structural property: transparency. IBE makes its explanatory commitments part of the inferential output, where they are available for criticism. Bayesian encoding compresses those commitments into a prior and an induced individuation, where they are hidden from the formalism's own diagnostic tools.

This asymmetry does not, by itself, show that IBE is a superior mode of inference. Transparency is an epistemic virtue, but it is not the only one. A transparent inference that reaches the wrong conclusion is not better than an opaque inference that reaches the right one. The asymmetry becomes significant in combination with the double circularity of Section 2 and the smuggling construction of Section 3: when the Bayesian formalism adds no independent constraint (because the explanatory judgment determines both inputs), the loss of transparency is a cost with no compensating benefit. The formal machinery conceals commitments that it does not independently constrain. This is the argument of the next section.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- Popper, Karl R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul.
