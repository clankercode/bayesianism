## 2. The Prior-Individuation Link

This section argues that when a Bayesian agent's prior encodes explanatory preferences --- whether through constraint-based compatibilism or emergent compatibilism --- those preferences can also constrain how the agent individuates her evidence. The prior and the individuation are therefore not always independent inputs to Bayes' theorem; in the target cases they are joint outputs of a single explanatory judgment. We do not claim that every prior assignment entails a unique individuation. The claim is narrower: in cases where the explanatory preference concerns unification, common causes, or structural simplicity --- precisely the cases that dominate the IBE-Bayesianism literature --- the preference simultaneously constrains both the prior and the evidence model.

### 2.1 How Explanatory Preferences Enter the Prior

The compatibilist project, in both its constraint-based and emergent forms, requires a mechanism by which explanatory considerations influence Bayesian probabilities. Section 1 described these mechanisms. Here we examine them more closely, because the mechanism that connects explanation to the prior also connects explanation to the individuation.

**Constraint-based mechanisms.** Lipton (2004, p. 115) argues that explanatory considerations help determine priors: if a hypothesis provides a better explanation of the existing evidence, it should receive a higher prior probability. He also indicates that explanatory considerations shape likelihood judgments as well: one way we judge how likely the evidence is on a hypothesis is by considering how well the hypothesis would explain that evidence (Lipton 2004, p. 114). On Lipton's picture, the explanatory judgment is doing substantive work in setting both inputs to Bayes' theorem. This is not a deficiency of Lipton's proposal; it is the whole point. The Bayesian formalism alone does not provide a "recipe we can readily follow" (Lipton 2004, p. 113), so explanatory reasoning fills the gap.

Weisberg (2009, p. 139) makes the constraint normative rather than merely descriptive: higher prior probability *should* be assigned to more systematising theories, because systematising power is an epistemic virtue. The constraint operates on both priors (more systematic theories get higher $P(T)$) and on conditional probabilities (if $T$ provides a better explanation of $D$ than $T'$ does, then we should assign $Pr(T \mid D) > Pr(T' \mid D)$; Weisberg 2009, pp. 138--9).

**Emergent mechanisms.** Henderson (2014, pp. 708--11) argues that explanatory considerations need not be explicitly encoded as constraints. Instead, they emerge from the Bayesian formalism when the prior over a theory's parameters is spread "naturally" over the parameter space. The Bayesian likelihood for a general theory $T$ with free parameters $\theta$ is:

$$Pr(D \mid T) = \int Pr(D \mid \theta, T) \, Pr(\theta \mid T) \, d\theta$$

When $Pr(\theta \mid T)$ is spread broadly --- reflecting the absence of information about which parameter values are correct --- theories with fewer free parameters get higher average likelihoods, because their predictions are concentrated in a smaller region of parameter space. The result is an automatic penalty for complexity that mirrors the explanatory virtue of simplicity. Henderson (2014, p. 710) notes that "in the Copernican theory, the prior probability for specific models is only distributed over cases in which Equation 3 holds, whereas the Ptolemaic prior is spread out over a larger parameter space that includes many possibilities that do not fit the relation."

Both mechanisms --- constraint-based and emergent --- share a common feature: they connect the Bayesian's probability assignments to her explanatory framework. Whether the connection is imposed (Lipton, Weisberg) or emergent (Henderson), the agent's explanatory understanding of the domain shapes her probabilities. This much is uncontroversial; it is the compatibilist thesis itself.

### 2.2 How Explanatory Preferences Determine Individuation

The connection we now draw has not, to our knowledge, been made in the literature. An explanatory preference for a unifying or common-cause theory is not merely a judgment about which hypothesis is more plausible. In the target class of cases, it is also evidence about the causal structure of the domain --- and therefore about the dependency structure among observations. The bridge from explanatory preference to evidence model is an additional premise of the argument, not something the formal result by itself derives.

Consider the general case. An agent faces two hypotheses:

- $H_{\text{unify}}$: The observed phenomena $X_1, \ldots, X_n$ share a common cause $Z$. They are correlated observations of a single underlying process.
- $H_{\text{separate}}$: The phenomena $X_1, \ldots, X_n$ are produced by separate, independent mechanisms. They are genuinely independent observations.

These hypotheses differ in their explanatory structure. $H_{\text{unify}}$ explains the phenomena by positing a single mechanism, exhibiting the explanatory virtue of unification. $H_{\text{separate}}$ explains each phenomenon independently, requiring $n$ separate mechanisms.

Both the constraint-based compatibilist and the emergent compatibilist will tend to assign $H_{\text{unify}}$ a higher probability --- the constraint-based compatibilist because unification is an explanatory virtue that should constrain the prior (Weisberg 2009, p. 139), the emergent compatibilist because $H_{\text{unify}}$ has fewer free parameters and thus receives a higher average likelihood under natural priors (Henderson 2014, pp. 708--10; see also Myrvold 2003).

Here is the key observation: in the target compatibilist cases, *the same judgment that favours $H_{\text{unify}}$ also pushes toward a correlated individuation of the evidence.* If the agent takes $H_{\text{unify}}$ to be the better explanatory framework --- that the phenomena share a common cause --- then, absent a separate reason to keep structural uncertainty open, that judgment supports an evidence model in which the observations are correlated. In that case she should compute the joint likelihood by marginalising over the latent common cause:

$$P(X_1, \ldots, X_n \mid H) = \sum_{z} P(Z = z \mid H) \prod_{i} P(X_i \mid Z = z)$$

If instead she believes $H_{\text{separate}}$ is more likely --- that the phenomena are independent --- then, in the same target cases, that judgment supports a factored likelihood:

$$P(X_1, \ldots, X_n \mid H) = \prod_{i} P(X_i \mid H)$$

The explanatory judgment does not enter the inference once, through the prior. In these cases it can enter twice: once through the prior (which hypothesis gets higher initial probability) and once through the individuation (which likelihood function is used to process the evidence). The prior and the individuation need not be fully independent inputs determined by separate considerations. In the target cases, they are jointly constrained by a single explanatory commitment about the causal structure of the domain.

### 2.3 The Mechanism Illustrated: Copernicus and Ptolemy

Henderson's (2014, pp. 703--6) Copernicus/Ptolemy example --- the most developed illustration in the emergent compatibilism literature --- makes this link concrete.

Both the Copernican and Ptolemaic theories aim to explain planetary retrograde motion. In the Copernican system, retrograde motion is a consequence of the core claim that planets orbit the sun: when the Earth overtakes an outer planet, the planet appears to move backward against the stars (Henderson 2014, p. 704). This core mechanism also entails a specific relationship between a planet's synodic period $S$ (the time between successive oppositions) and its sidereal period $P$ (the time to complete one orbit):

$$\left|\frac{1}{P} - \frac{1}{E}\right| = \frac{1}{S}$$

where $E$ is the Earth's orbital period (Henderson 2014, p. 703, Equation 3). This relationship holds for *all* planets as a consequence of the shared heliocentric geometry. In the Ptolemaic system, retrograde motion is produced by planet-specific epicycles, and the synodic-sidereal relation holds only for specific choices of epicyclic parameters (Henderson 2014, p. 706).

Henderson uses this example to argue for emergent compatibilism: the Bayesian likelihood, computed with natural priors over the parameter space, automatically favours the Copernican theory because its core claims concentrate probability over parameter settings that satisfy the observed relation, while the Ptolemaic theory spreads probability over a larger space including many settings that do not (Henderson 2014, p. 710).

Now consider what the Copernican and Ptolemaic explanatory frameworks imply about evidence individuation. Under the Copernican theory, observations of different planets are linked by a shared mechanism: heliocentric orbits. The retrograde motion of Mars and the retrograde motion of Jupiter are both consequences of Earth's orbital motion relative to an outer planet. The synodic periods of Mars and Jupiter are both determined by the same equation involving Earth's orbital period. This shared mechanism induces correlations across planetary observations. If you have observed Mars's synodic period and it conforms to the heliocentric prediction, this is evidence about the shared mechanism --- evidence that also bears on what you should expect for Jupiter.

Under the Ptolemaic theory, by contrast, each planet's motion is explained by its own deferent and epicycle, with independently adjustable parameters. The synodic period of Mars is determined by Mars's epicyclic parameters; the synodic period of Jupiter is determined by Jupiter's epicyclic parameters. There is no shared mechanism linking them. Observations of different planets are, to a greater degree, evidentially independent.

A Bayesian who favours the Copernican theory --- whether through a constraint-based prior or through emergent likelihood weighting --- thereby has reason to treat cross-planet observations as correlated via the heliocentric mechanism. A Bayesian who favours the Ptolemaic theory has corresponding reason to treat cross-planet observations as more independent. These are different evidence individuations, and they produce different likelihoods for the same raw data.

This is not wholly separate from the prior assignment. In the target cases, it is the same underlying explanatory commitment doing double duty. The Copernican explanatory framework that generates the higher prior for the heliocentric theory also supports the correlated evidence model; the Ptolemaic explanatory framework that generates the higher prior for the geocentric theory also supports the more independent evidence model. The prior and the individuation are therefore not freely variable relative to the explanatory commitment, even if a Bayesian can still represent residual structural uncertainty at a higher level.

### 2.4 The Double Circularity

When evidence individuation is independent of the prior --- as the IBE-Bayesianism literature has assumed --- the inference proceeds in a single direction:

$$\text{Explanatory judgment} \rightarrow \text{Prior} \rightarrow \text{[combine with fixed likelihood and evidence]} \rightarrow \text{Posterior}$$

The explanatory judgment enters once, through the prior. The likelihood and evidence are independent of the judgment. Bayes' theorem combines the judgment-laden prior with the judgment-free evidence to produce a posterior that is genuinely constrained by both.

When evidence individuation is hypothesis-dependent, the picture changes:

$$\text{Explanatory judgment} \rightarrow \text{Prior } P(H)$$

$$\text{Explanatory judgment} \rightarrow \text{Individuation} \rightarrow \text{Likelihood } P(D \mid H)$$

Both pathways then feed into the posterior $P(H \mid D)$. The explanatory judgment enters *twice*: once through the prior and once through the induced individuation that shapes the likelihood. Bayes' theorem combines two inputs that were both determined by the same source. The posterior is a function of the explanatory judgment twice over --- a double circularity.

This double circularity does not arise for every Bayesian inference. It arises specifically when the prior encodes explanatory preferences about the causal or structural features of the domain --- that is, precisely when the compatibilist strategy is being employed. An agent who assigns priors on non-explanatory grounds (by symmetry, by maximum entropy, or by arbitrary stipulation) may avoid the link between prior and individuation. But such an agent is not encoding IBE in her prior, and the compatibilist thesis does not apply to her.

The circularity is also not vicious in the logical sense. The agent is not deriving a contradiction. She is doing something subtler and, we will argue, more problematic: she is using a single explanatory commitment to set both the prior and the evidence model, then combining them through Bayes' theorem as if they were independent constraints. The result is that the posterior is overdetermined by the explanatory judgment. The formal machinery of conditionalization, which is supposed to mediate between prior beliefs and empirical evidence, still computes a genuine update, but it no longer adds an independent cross-framework constraint once both inputs have been jointly determined.

#### Objection: The prior and the individuation are independently determined by background knowledge

A sophisticated Bayesian might respond as follows: the prior and the individuation are not determined by *each other*. They are both determined by the agent's background knowledge, which includes her understanding of the domain's causal structure. This background knowledge informs the prior (she assigns higher probability to theories consistent with her understanding) and the individuation (she models dependencies consistent with her understanding). The connection between prior and individuation is not a circularity; it is the consistent application of a shared knowledge base.

This response has force, and we should be precise about what it does and does not establish. It correctly identifies the mediating variable: background knowledge, not the prior itself, determines the individuation. The prior does not *cause* the individuation in any direct sense.

#### Response

But the response concedes the essential point. If background knowledge --- which, in the compatibilist framework, *is* the explanatory judgment --- determines both the prior and the individuation, then the explanatory judgment is doing the decisive cross-framework inferential work. Bayes' theorem receives a prior that reflects the judgment and evidence that has been individuated according to the judgment, and it returns a posterior that reflects the judgment. The theorem still computes a consequence of those inputs; what it no longer provides is an independent way of selecting among rival explanatory framings of the same observations.

In the standard picture, the answer is clear: Bayes' theorem contributes the *evidence*. The prior encodes what the agent believed before seeing the data; the likelihood encodes what the data say; the posterior combines the two. The theorem's value lies in disciplining the prior with empirical information. But when the individuation of that empirical information is itself determined by the same explanatory framework that generated the prior, the "empirical discipline" is compromised. The data have been parsed in a way that is consistent with the prior, so the posterior merely ratifies what the prior (and the explanatory framework behind it) already determined.

The background-knowledge response reframes the smuggling but does not eliminate it. Instead of "the prior determines the individuation," we have "a single explanatory judgment determines both the prior and the individuation." The formal consequence is the same for the target cases: Bayes' theorem combines two inputs that trace back to the same source, and its output is overdetermined by that source across rival explanatory framings.

To be clear, this is not an objection to using background knowledge. Every inferential framework uses background knowledge. The objection is specifically to the compatibilist claim that Bayes' theorem provides an independent formal framework that *subsumes* IBE. If the explanatory judgment does the work of setting both the prior and the individuation, and Bayes' theorem merely recombines what the judgment produced, then the theorem has not subsumed the explanatory judgment. It has been subsumed *by* it.

### 2.5 What This Section Establishes

We have argued that, in cases involving unification, common causes, or structural simplicity, the explanatory framework that generates a Bayesian agent's prior can also constrain how she individuates her evidence. This is not an incidental correlation but a structural feature of the target cases: the explanatory commitment concerns the causal structure of the domain, and that causal-structural judgment bears both on which theories are favoured (the prior) and on how observations relate to each other (the individuation).

This claim is narrower than it might appear. We have not argued that *all* prior assignments determine individuations, nor that *all* individuation choices are shaped by explanatory preferences. The link holds specifically for the class of explanatory preferences --- unification, common-cause reasoning, structural simplicity --- that are central to the IBE-Bayesianism debate. Since these are precisely the cases where the compatibilist strategy is deployed, the link is relevant to the compatibilist thesis even if it does not generalise beyond it.

The next section constructs a formal scenario in which the double circularity is quantified: two agents with the same prior but different IBE-inspired explanatory frameworks process the same raw data, reach opposite conclusions, and cannot be distinguished by any Bayesian self-consistency criterion. A later decomposition then reintroduces moderate prior differences to compare their contribution with the individuation effect.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- Myrvold, Wayne (2003). "A Bayesian Account of the Virtue of Unification." *Philosophy of Science* 70(2): 399--423. DOI: [10.1086/375475](https://doi.org/10.1086/375475)
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)
