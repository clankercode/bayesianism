## 7. Conclusion

### 7.1 The Argument in Summary

Bayesian epistemology, applied to open-world scientific reasoning, requires a catch-all hypothesis --- "none of the theories I have considered is correct." This is a mathematical precondition for Bayes' theorem whenever the hypothesis space might be incomplete, which is to say, whenever the reasoning is interesting. The catch-all carries a likelihood $P(E \mid H_c)$: how probable is the evidence, given that the true theory is something I have not conceived? This parameter has no principled value. It is a function of the content of unconceived theories --- content that is, by definition, inaccessible.

The Bayesian faces a trilemma (Section 2). Assign $P(E \mid H_c)$ a definite value --- but any value is arbitrary, and different assignments produce different posteriors with no fact of the matter between them. Leave it unspecified --- but then posteriors are functions of a free parameter, and the framework has restated the question rather than answered it. Eliminate the catch-all by claiming exhaustiveness --- but this is either a logical maneuver that relocates the problem or a substantive claim the history of science repeatedly falsifies. Each horn is independently incompatible with Bayesian epistemology's strongest claims about open-world scientific reasoning.

The Posterior Indeterminacy Theorem (Section 3) makes the damage quantitative. The posterior of the leading hypothesis ranges from 22% to 59% --- a 37-percentage-point spread --- depending solely on the catch-all likelihood. The relative ranking of named hypotheses is $\lambda$-invariant (Corollary 4), a structural constraint we have stated honestly. But absolute confidence and catch-all dominance are not. Under sequential updating, agents differing only in their catch-all assignment diverge to a 75-percentage-point gap (Demo 2). Fourteen standard Bayesian defenses each succeed in restricted domains but fail where the catch-all is present (Section 4). And the catch-all problem, the problem of the priors, and hypothesis-space reformulation are one structural problem in three guises (Section 5).

### 7.2 What Bayesianism Gets Right

It would be dishonest to conclude without acknowledging what Bayesian reasoning genuinely accomplishes. As a *coherence constraint*, the framework is powerful: it rules out Dutch Books, exposes inconsistencies, and provides a precise language for reasoning under uncertainty.

In *closed-world* settings --- where the hypothesis space is genuinely exhaustive --- Bayesian inference is excellent. Clinical trials, weather forecasting, model comparison within a defined class, prediction markets: these are domains where the catch-all is absent by construction, and Bayesian methods deliver calibrated, successful results. Nothing in this paper challenges those successes. We dispute only the inference from "Bayesian methods work in well-defined domains" to "Bayesianism is the logic of science."

### 7.3 What This Paper Establishes --- And What It Does Not

**What we have shown.** Bayesian epistemology fails as a *general epistemology of science* --- as a framework for determining rational degrees of belief when the true theory might not yet have been conceived. The formalism requires quantitative inputs that the epistemic situation cannot supply, producing indeterminate posteriors where guidance is most needed.

**What we have not shown.** We have not shown that Bayesian inference is useless or that Bayesian methods should be abandoned. We have not shown that the relative ranking of named hypotheses is affected (Corollary 4 establishes the opposite). We have not shown that any rival epistemology is free of difficulties. And we have not shown that the catch-all problem has no solution --- only that the solutions currently on offer do not work.

The key distinction is between Bayesianism as a *statistical tool* and Bayesianism as an *epistemology*. As a tool for inference within well-specified model classes, Bayesian methods are powerful and well-justified. As a theory of how rational agents should form beliefs about the world --- "the logic of science," in Jaynes's phrase (Jaynes 2003) --- Bayesianism fails to deliver determinate guidance for the cases that matter most. The Bayesian statistician who says "I compare models within specified classes, acknowledging the true model may not be among them" is doing good science. The Bayesian epistemologist who says "Bayesian inference tells us which theory to believe" is making a claim the formalism cannot support.

### 7.4 Toward Alternatives

If Bayesianism is a consistency constraint and statistical tool rather than a complete epistemology, what fills the gap?

We do not propose to answer this question fully here, but epistemological frameworks exist that handle open-world reasoning without requiring prior probability assignments over unconceived alternatives. Critical Rationalism, in the tradition of Popper (1963) and extended by Deutsch (2011) --- who argues that good explanations are hard to vary without losing their explanatory power --- and others in the Critical Fallibilism community, evaluates theories by subjecting them to criticism and attempted refutation rather than by computing posterior probabilities. <!-- CITATION_NEEDED: Deutsch 2011, *The Beginning of Infinity*, relevant chapters on epistemology --> The question "how probable is the evidence given that all my current theories are wrong?" never arises, because the framework does not traffic in probabilities of theories. Instead: "does my current best theory survive the criticisms I can devise, and do I have a competing theory that survives better?"

This is not to say these alternatives are problem-free. Critical Rationalism does not directly deliver quantitative decision guidance under uncertainty, and developing such guidance remains an open problem for the CR program. But CR's inability to assign numbers should not be counted as a disadvantage relative to a framework that assigns numbers which turn out to be indeterminate. Every epistemology faces unconceived alternatives in some form. But the catch-all *trilemma* is specific to frameworks that require quantitative likelihoods over an exhaustive partition. Frameworks that do not share this requirement do not inherit this particular defect. The catch-all problem is not a problem with epistemology in general; it is a problem with epistemologies that demand numerical answers to questions that admit no numerical answer.

### 7.5 Future Work

Three extensions of this work are natural. First, Section 5.3 sketched a *self-undermining* argument: if Bayesian posteriors depend on an unjustifiable parameter, they are unjustified by Bayesian lights, and Bayesianism recommends suspension of judgment where it claims to provide guidance. This deserves full development, including the question of whether a Bayesian agent can coherently assign probabilities to the claim that its own catch-all assignments are inadequate.

Second, a broader survey of known difficulties --- the problem of old evidence, normalizability of infinite hypothesis spaces, the full scope of language dependence --- could establish that these share the catch-all's structural root and are not independently patchable.

Third, the *hypothesis birth* problem: a Bayesian agent must begin with a single catch-all at probability 1 and introduce named hypotheses by splitting probability mass from it. Preliminary analysis suggests no consistent rules for this process can simultaneously satisfy order-independence, description-independence, completeness, and non-triviality --- we conjecture that no consistent set of hypothesis-birth rules exists that satisfies these desiderata, an impossibility result in the spirit of Arrow's theorem applied to the lifecycle of Bayesian hypotheses. A formal proof remains to be established.

### 7.6 Closing

The aspiration behind Bayesian epistemology is admirable: a single, mathematically precise framework for reasoning under uncertainty. But the aspiration to be "the logic of science" requires handling cases where the true theory has not yet been conceived. And in those cases, the machinery demands a number where no number exists. This is the gap between a consistency constraint and an epistemology, between a statistical tool and a theory of knowledge. Recognizing it clearly is the first step toward frameworks that can handle the open world honestly --- without requiring us to quantify our ignorance of what we have not yet imagined.

### References

- Deutsch, D. (2011). *The Beginning of Infinity: Explanations That Transform the World*. Viking. <!-- CITATION_NEEDED: verify publisher and year -->
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Popper, K. R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. Routledge.
