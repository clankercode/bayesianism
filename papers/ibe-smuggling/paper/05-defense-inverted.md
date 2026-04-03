## 5. The "Prior Encodes Everything" Defense Inverted

This section examines the standard Bayesian defense of compatibilism --- that the prior can encode any relevant information, including explanatory preferences --- and argues that in the context of hypothesis-dependent evidence individuation, this defense inverts: the more the prior encodes, the less the formal machinery of Bayes' theorem contributes independently across rival explanatory frameworks. When the prior encodes explanatory preferences that also constrain both the initial plausibility of hypotheses and (via the mechanism of Section 2) the individuation of evidence, conditionalization becomes a recombination of inputs that were jointly determined by a single explanatory judgment. Given the Section 2 linkage claim, the defense intended to show that Bayesianism can accommodate IBE instead suggests that Bayesianism, in accommodating IBE, has less independent cross-framework work to do than the compatibilist picture suggests.

### 5.1 The Defense

The compatibilist strategy for reconciling Bayesianism with IBE has a simple core: explanatory preferences enter through the prior, and Bayes' theorem does the rest. The strategy has been articulated in several forms.

Lipton (2004, p. 115) argues that explanatory considerations constrain the assignment of prior probabilities: hypotheses that provide better explanations of the existing evidence should receive higher priors. This is not a violation of Bayesian norms; it is a way of filling the gap that the Bayesian formalism leaves open. Bayesianism tells you *how* to update, but "it does not provide a recipe we can readily follow" for setting priors (Lipton 2004, p. 113). IBE supplies what the formalism lacks.

Weisberg (2009, p. 139) makes the constraint normative: explanatory power *should* determine priors, because systematising power is an epistemic virtue. The Bayesian who assigns higher prior probability to more explanatory theories is not merely following a useful heuristic; she is doing what rationality requires.

Henderson (2014, p. 699) generalises the strategy. Rather than viewing IBE as an external constraint imposed on the Bayesian formalism, she argues that explanatory structure "emerges" from Bayesian inference with natural priors. The Bayesian need not consciously encode explanatory preferences; the formalism, properly applied, automatically rewards explanatory virtues like simplicity and unification (Henderson 2014, pp. 708--10).

In all three versions, the core move is the same: explanatory preferences enter the Bayesian inference through the prior (and, in Henderson's version, through natural parameter distributions that shape the likelihood), and Bayes' theorem combines these preferences with the evidence to produce a posterior. The defense's conclusion is that Bayesianism is flexible enough to accommodate IBE without modification. The prior can encode everything; therefore, nothing lies outside the Bayesian framework.

This defense is widely regarded as successful. It answers van Fraassen's (1989, pp. 160--70) incompatibilism by showing that IBE need not compete with conditionalization, and it has become the default position in much of the philosophy of science literature. We will argue that it fails specifically when evidence individuation is hypothesis-dependent --- a condition that, as Section 1.2 noted, has been assumed away in the literature but is present in precisely the cases where the compatibilist strategy is deployed.

### 5.2 The Inversion

The defense asks us to accept that the prior encodes explanatory preferences. We grant this. The defense asks us to accept that Bayes' theorem then combines the prior with the evidence to produce a posterior that reflects both the explanatory preferences and the empirical data. This is where the argument breaks down.

Section 2 argued that when the prior encodes explanatory preferences about causal structure --- unification, common causes, structural simplicity --- those preferences can also constrain how the agent individuates her evidence in the target cases. The explanatory framework that generates the prior can therefore also constrain the evidence model. The prior and the individuation are not fully independent relative to that underlying explanatory commitment.

Consider the inferential pathway:

1. The agent's explanatory framework $\mathcal{E}$ generates a prior $P(H)$ that favours explanatory hypotheses.
2. The same framework $\mathcal{E}$ constrains the individuation of observations into evidence items --- because the explanatory framework specifies the causal structure that determines which observations are correlated.
3. The individuation determines the likelihood $P(D \mid H)$ --- because whether observations are treated as independent or correlated affects the joint probability.
4. Bayes' theorem combines the prior and the likelihood to produce the posterior $P(H \mid D)$.

In the target cases, the key probabilistic inputs to step 4 are significantly shaped by $\mathcal{E}$. The prior came from $\mathcal{E}$ (step 1). The likelihood came from $\mathcal{E}$ via the individuation (steps 2--3). Bayes' theorem in step 4 is computing:

$$P(H \mid D) = \frac{P_{\mathcal{E}}(D \mid H) \cdot P_{\mathcal{E}}(H)}{P_{\mathcal{E}}(D)}$$

where the subscript $\mathcal{E}$ indicates that both the prior and the likelihood are functions of the explanatory framework. The posterior is a function of $\mathcal{E}$ and the raw observations alone. What has Bayes' theorem contributed?

In the standard picture --- where evidence is pre-individuated --- the answer is clear: Bayes' theorem contributes *empirical discipline*. The prior encodes what the agent believed before seeing the data; the likelihood encodes what the data say; the theorem combines the two. The agent's explanatory preferences enter through the prior, but they are disciplined by the data through the likelihood. The posterior reflects both, and neither dominates.

When the evidence is not pre-individuated, this picture collapses. The "discipline" that the likelihood is supposed to provide is itself a product of the explanatory framework. The agent who favours a unifying explanation gets both a higher prior for the unifying hypothesis and a likelihood function that reflects the unifying causal structure --- a likelihood that, as Section 3 demonstrated, can differ dramatically from the rival framework's likelihood while processing the same raw observations. The data do not independently constrain the inference; they have been parsed according to the same framework that generated the prior.

Given the Section 2 linkage claim, the defense intended to show that Bayesianism subsumes IBE instead suggests that explanatory judgment is doing more of the epistemic work than the compatibilist picture acknowledges, while Bayes' theorem largely computes consequences of a judgment that has already shaped both prior and evidence model.

### 5.3 The Discipline Objection

The most natural Bayesian response is that conditionalization provides rational discipline even when the prior is laden with explanatory commitments. The argument runs as follows: whatever the source of the prior, conditionalization forces the agent to update in a specific, mathematically determined way. The prior fixes a starting point; the evidence moves the agent from that starting point in a direction and by an amount that are uniquely determined by Bayes' theorem. This is genuine discipline. Even if the prior encodes an explanatory preference, the posterior might diverge significantly from the prior if the evidence is sufficiently surprising. The formalism constrains the agent: she cannot simply believe whatever her explanatory framework suggests, because the data might push back.

This response would be compelling if the evidence were independent of the prior. But when the same explanatory framework shapes both prior and individuation (Section 2), the "pushback" from the data is weakened across rival frameworks. The data have been parsed in a way that is consistent with that framework. An agent whose prior favours a unifying theory individuates her evidence in a way that reflects the unifying causal structure, producing a likelihood that is favourable to the unifying theory. An agent whose prior favours separate mechanisms individuates the same raw observations in a way that reflects independence, producing a likelihood that is favourable to the separating theory. Each agent's data "push" mainly within the framework she already adopted.

The formal construction of Section 3 makes this concrete. Two agents with the same prior but different IBE-inspired explanatory frameworks process the same raw observations and reach opposite conclusions, with the posterior gap driven primarily by the individuation difference rather than the prior difference. Section 3.4 then shows that this remains true when moderate prior differences are reintroduced. The discipline of conditionalization is real in the sense that each agent conditionalizes correctly given her evidence model. But the evidence model is not given; it is determined by the same explanatory framework that produced the prior. The discipline constrains the inference *within* an explanatory framework but provides no constraint *across* frameworks. An agent who has chosen her explanatory framework has already determined her posterior up to the noise introduced by the specific data realisation; conditionalization merely computes the result.

To put it differently: conditionalization disciplines the *updating rule*, not the *inputs to the update*. When both inputs (prior and individuation-determined likelihood) are functions of the same explanatory judgment, disciplining the updating rule is like insisting that a calculator performs arithmetic correctly while allowing the user to choose which numbers to enter. The calculator's arithmetic is impeccable; the answer is still whatever the user wanted it to be.

#### Objection: Conditionalization provides discipline even with laden priors --- the agent is constrained to update in a specific direction

A Bayesian might press the discipline objection further: even if the individuation is influenced by the prior, the *direction* of the update is determined by the data, not the prior. If the data are surprising (low $P(D \mid H)$), the posterior will move toward $\neg H$ regardless of the prior. The agent cannot fully control the posterior because she cannot control how surprising the data are.

#### Response

This objection holds when the individuation is fixed. When the individuation varies with the explanatory framework, the agent does not need to control how surprising the data are, because she controls what counts as "the data." The same raw observations can be more or less surprising depending on how they are individuated. Under a unifying framework, the observations are correlated and their joint occurrence is not surprising (the common cause explains their co-occurrence). Under a separating framework, the same observations are independent and their joint occurrence is moderately surprising (each had to occur separately). The "surprisingness" of the data --- the denominator $P(D)$ --- is itself a function of the explanatory framework.

Section 3's construction illustrates this directly. Agent A, whose framework posits a common cause, finds the observations unsurprising: the symptoms co-occur because the common cause is active. Agent B, whose framework posits independence, finds those same raw observations more surprising: each symptom had to arise independently. The "pushback from the data" is experienced differently because the same raw observations are evaluated under different evidential partitions, not because the agents literally observe different phenomena.

### 5.4 Henderson's Emergent Compatibilism Under Scrutiny

Henderson's (2014, p. 699) emergent compatibilism is the most sophisticated version of the defense, and it deserves separate treatment. On her view, IBE "emerges" from Bayesian inference with natural priors, rather than being explicitly encoded. The Bayesian need not deliberately encode explanatory preferences; the formalism, properly applied with natural priors, automatically produces results that track explanatory virtues. The emergence is from the formalism itself, not from the agent's imposition of external constraints.

Henderson's key formal move is the marginal likelihood integral:

$$Pr(D \mid T) = \int Pr(D \mid \theta, T) \, Pr(\theta \mid T) \, d\theta$$

(Henderson 2014, p. 709). When the parameter prior $Pr(\theta \mid T)$ is spread broadly --- reflecting genuine uncertainty about parameter values --- simpler theories automatically receive higher marginal likelihoods because their predictions are concentrated in a smaller region of parameter space. Explanatory virtues emerge from the formalism without being imposed.

This is an attractive picture, and it is the strongest version of the compatibilist defense. But it does not escape the smuggling problem for two reasons.

First, the choice of "natural" parameter prior $Pr(\theta \mid T)$ is itself a substantive commitment. Henderson's discussion works only when the parameter prior is distributed broadly across the parameter space in the relevant way. But "uniform" is not a theory-free concept. A uniform distribution over one parameterisation is a non-uniform distribution over a reparameterisation (the Jeffreys prior addresses this, but at the cost of introducing its own theoretical commitments about invariance). The choice of parameter space, the choice of parameterisation, and the choice of "natural" prior over that parameterisation all encode commitments about the theory's structure --- commitments that are explanatory in nature, even if they are not labelled as such.

Second, and more directly relevant to our argument: the marginal likelihood integral holds $D$ fixed. Henderson's formal apparatus integrates over the parameter space but not over possible individuations of the data. The integral computes "the probability of *this* data under *this* theory, averaged over parameter settings." But "this data" is not pre-given; it is the result of an individuation that, as Section 2 argued, depends on the same theoretical commitments that shape the parameter prior.

Henderson's Copernicus/Ptolemy example (Section 7.1.3 of Henderson 2014) illustrates both points. The Copernican Bayesian integrates over orbital parameters with a prior that reflects heliocentric geometry. The Ptolemaic Bayesian integrates over epicyclic parameters with a prior that reflects geocentric geometry. Henderson shows that the Copernican marginal likelihood is higher because the heliocentric theory concentrates predictions more efficiently. But as we argued in Section 2.3, the two Bayesians also differ in their evidence individuation: the Copernican treats cross-planet observations as correlated (via the shared heliocentric mechanism), while the Ptolemaic treats them as more independent (planet-specific epicycles). This individuation difference affects the likelihoods $Pr(D \mid \theta, T)$ inside the integral, not just the parameter prior $Pr(\theta \mid T)$ outside it.

Emergent compatibilism does not escape the smuggling problem. It makes the smuggling harder to see, because the explanatory preferences are encoded in "natural" choices that appear theory-free. But the appearance is misleading: the "natural" choices encode the same explanatory commitments that constraint-based compatibilism encodes explicitly, and they constrain individuation through the same mechanism. If anything, emergent compatibilism is more vulnerable to the smuggling critique than constraint-based compatibilism, because the latter at least makes the explanatory input visible (the agent consciously chooses to let IBE constrain her prior), while the former conceals it behind the language of "naturalness" and "emergence."

### 5.5 The "That's the Point" Response

A final Bayesian response deserves consideration. The Bayesian might say: "Of course the prior does a lot of work. That is the *point* of Bayesian epistemology. The framework provides a principled way to combine prior beliefs with evidence. If the prior encodes explanatory preferences, and the posterior reflects those preferences, that is exactly what the framework is designed to do. You are describing a feature, not a bug."

This response has a grain of truth. Bayesian epistemology is designed to combine prior beliefs with evidence, and it does so. The question is whether the combination is *genuinely informative* --- whether the posterior tells you something that neither the prior nor the evidence alone could tell you.

In the standard picture, the answer is yes. The prior encodes what you believed; the evidence tells you something new; the posterior is a principled combination that reflects both. The posterior is informative because it combines two independent sources of information.

When the same explanatory framework constrains the individuation, the answer is qualified. The "two sources" are not independent: the framework shaped the evidence model, so the likelihood is partially a reflection of the same commitments that shaped the prior. Bayes' theorem still performs a valid and non-trivial computation --- different data realisations (which symptoms are present, which are absent) produce different posteriors even within the same explanatory framework, and this computation is genuinely informative about the specific evidential situation. But the *direction* and much of the *magnitude* of the update are predetermined by the explanatory framework that generated both the prior and the individuation. The framework constrains the posterior to a region that the explanatory judgment already identified as plausible, and the data selects a specific point within that region. The independent contribution of the Bayesian machinery is reduced from "combining two independent sources" to "computing a specific consequence of a single source."

This is the inversion of the defense. The Bayesian says: "The prior can encode everything, and Bayes' theorem handles the rest." We respond: "When the explanatory framework encoded in the prior also fixes the individuation --- including, via the mechanism of Section 2, the causal structure that shapes the likelihood --- then 'the rest' is less than it appears. Bayes' theorem computes a specific posterior from specific data, which is non-trivial, but the explanatory judgment has already constrained which posteriors are reachable. The independent epistemic contribution of the formal machinery is diminished in proportion to that framework's grip on the evidence model."

The strongest compatibilist thesis was that Bayesianism *subsumes* IBE: explanatory inference is a special case of Bayesian inference, properly understood. The smuggling argument inverts this in the target class of cases: when evidence individuation is hypothesis-dependent, Bayesian inference with IBE-inspired inputs looks less like a framework that subsumes explanation and more like a framework that records the consequences of prior explanatory choices. The formal machinery is still doing real within-framework work, but the independent cross-framework contribution is smaller than the compatibilist intended.

### 5.6 What This Section Establishes

We have argued that the "prior encodes everything" defense, when applied in contexts where evidence individuation is hypothesis-dependent, inverts from a strength to a weakness. The more the prior encodes --- particularly explanatory preferences about causal structure --- the more the same explanatory framework constrains the individuation, and the less the formal machinery of Bayes' theorem contributes independently. Conditionalization provides discipline over the updating rule but not over the inputs, and when both inputs (prior and individuation-determined likelihood) are functions of the same explanatory judgment, the discipline is formal rather than substantive. Henderson's emergent compatibilism does not escape this problem; it conceals it behind the language of naturalness.

This conclusion is limited in scope. We are not arguing that priors are always uninformative, or that Bayesian inference is always vacuous. In cases where the evidence is genuinely pre-individuated --- where the individuation is determined by features of the domain that are independent of the hypotheses under consideration --- the standard picture holds: the prior encodes one source of information, the evidence provides another, and Bayes' theorem combines them informatively. Our argument applies specifically to cases where the compatibilist strategy is deployed: where the prior encodes explanatory preferences about the causal or structural features of the domain, and those preferences constrain the individuation. These are, as we noted in Section 2.5, precisely the cases that are central to the IBE-Bayesianism debate.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- van Fraassen, Bas C. (1989). *Laws and Symmetry*. Oxford: Oxford University Press.
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)
