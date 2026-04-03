# The Smuggling Theorem: How Bayesian Encoding of IBE Conceals Explanatory Commitments
### Why Bayesian Epistemology Cannot Be the Logic of Science

Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI) | 2026

---

# The Smuggling Theorem: How Bayesian Encoding of IBE Conceals Explanatory Commitments

## Abstract

The debate over whether Bayesian epistemology subsumes Inference to the Best Explanation (IBE) has proceeded on a shared assumption: that the evidence on which agents update is pre-individuated --- given as a fixed set of data items with determinate dependency relations. The leading positions in that debate typically treat the evidence term $E$ in Bayes' theorem as settled before the question of priors arises. This paper removes that assumption using a recent result showing that evidence individuation is hypothesis-dependent: how observations are parsed into evidence items depends on substantive theoretical commitments about the causal structure of the data-generating process (Kaye 2026b).

When this result is brought to bear on the Bayesianism--IBE debate, a previously unrecognised problem emerges. In the target class of compatibilist cases --- where explanatory commitments concern unification, simplicity, or common-cause structure --- the same explanatory framework that guides prior-setting can also constrain how evidence is individuated. An agent working within a common-cause framework will tend to treat correlated observations as manifestations of one process; an agent working within a separate-cause framework will tend to model the same observations as independent data points. Since individuation determines the effective likelihoods, the posterior is shaped twice by the same explanatory framework: once through the prior and once through the induced evidence model. The independent epistemic contribution of Bayes' theorem is therefore diminished across rival frameworks: the formal machinery still computes updates within a framework, but it no longer supplies an independent cross-framework check.

We prove a Smuggling Theorem formalising the model-divergence part of this picture. In a medical diagnosis scenario, two agents with the same prior probability for the target disease but different explanatory frameworks (one treating symptoms as manifestations of a common cause, the other treating them as independent indicators) reach opposite diagnostic conclusions from the same raw symptom profile --- a 51.7-percentage-point gap driven entirely by the individuation difference, not by any prior disagreement. Both agents satisfy every standard Bayesian self-consistency criterion. In the paper's matched 10-percentage-point prior-difference comparison, the individuation-driven gap exceeds the prior-driven gap by a factor of 3.4. The broader philosophical significance of this construction depends on the Section 2 argument that, in the target compatibilist cases, explanatory commitments constrain both prior-setting and evidence modelling.

Explicit IBE does not eliminate every hidden commitment, but it makes the relevant explanatory commitments more visible and criticisable than Bayesian encoding does. When a scientist argues that the symptoms share a common cause and should therefore be treated as one datum, the individuation decision is on the surface of the argument. When the same judgment is encoded in a Bayesian prior and evidence model, it can disappear into the formal apparatus while appearing to be "just a prior" or "just a likelihood." More explicit causal-modeling approaches partially mitigate this opacity by representing dependency structures in inspectable models, but the choice of causal model is itself an explanatory judgment that Bayesian norms do not independently settle. The upshot is a restricted but significant anti-subsumption result: in open-world cases where explanatory commitments help fix the evidence model, strong compatibilist claims that Bayesianism fully captures IBE are overstated.

## 1. Introduction: The Assumed Boundary

The debate over whether Bayesianism can accommodate inference to the best explanation (IBE) has produced a rich literature spanning three decades. Incompatibilists argue the two are in conflict; compatibilists argue they can be reconciled. This paper identifies an assumption shared by all sides of the debate --- that the evidence $D$ in Bayes' theorem arrives pre-individuated, its identity fixed before the question of IBE even arises --- and shows that removing this assumption transforms the debate's central question. What looked like a dispute about how explanatory preferences enter probabilistic inputs turns out to be, in the target compatibilist cases, a dispute about whether the same explanatory framework also fixes the evidence model.

### 1.1 The Debate Landscape

Three positions have shaped the relationship between Bayesianism and IBE.

**Incompatibilism.** Van Fraassen (1989, pp. 160--70) argued that IBE and Bayesian conditionalization are incompatible. His argument, cast as a dialogue between an orthodox Bayesian ("Peter") and a preacher of IBE, turns on what Henderson (2014, p. 692) calls the "boosting" interpretation: IBE adds bonus probability to explanatory hypotheses beyond what conditionalization on the evidence would warrant. If the Bayesian's posterior already reflects the evidence, then any further boost violates conditionalization. Van Fraassen uses this to argue that IBE is an unsuitable rule of inference, since it falls foul of the dynamic Dutch-book arguments that justify conditionalization (van Fraassen 1989, pp. 166--9).

**Constraint-based compatibilism.** In response, several authors argued that the conflict dissolves when IBE is understood not as a rival updating rule but as a guide to setting Bayesian inputs. On this view, explanatory considerations constrain the assignment of priors and likelihoods rather than competing with conditionalization. Okasha (2000, p. 703) argued that van Fraassen had produced an "idiosyncratic" interpretation of IBE; the explanationist need not be adding a post-conditionalization boost but rather using explanatory reasoning to determine the probabilities that feed into Bayes' theorem. Lipton (2004, pp. 113, 120) developed this further, arguing that the Bayesian does not provide a ready practical procedure for assigning probabilities and that explanatory considerations supply the missing guidance, especially when agents are poor at abstract probabilistic calculation. Weisberg (2009, p. 136) framed the marriage more formally: IBE should be used to constrain priors and likelihoods within the "powerful and well-studied formal framework" that Bayesianism provides, with explanatory considerations having "normative primacy" in determining which hypotheses receive higher prior probability (Weisberg 2009, p. 139).

Henderson (2014, p. 693) groups these proposals under the label "constraint-based compatibilism," characterising their shared core as follows: "The basic idea is that explanatory considerations constrain how Bayesian probabilities are assigned." The differences among constraint-based compatibilists concern whether the role of IBE is descriptive (Lipton: people actually do use explanatory heuristics to set probabilities) or normative (Weisberg: they *should*), and whether IBE constrains the priors, the likelihoods, or both.

**Emergent compatibilism.** Henderson proposes an alternative on which IBE and Bayesianism may be compatible not because explanatory considerations are used to *constrain* Bayesian probabilities, but because explanatory structure can *emerge* from Bayesian inference when priors over parameters are set in independently motivated ways (Henderson 2014, pp. 699, 709). On this view, the Bayesian need not deliberately add an explanatory bonus; rather, the treatment of general theories can itself favor theories whose core structure does more of the predictive work.

For general theories --- those comprising core claims plus adjustable auxiliary hypotheses --- the Bayesian likelihood is computed by integrating over the theory's free parameters $\theta$:

$$Pr(D \mid T) = \int Pr(D \mid \theta, T) \, Pr(\theta \mid T) \, d\theta$$

(Henderson 2014, p. 709). When the prior over parameters $Pr(\theta \mid T)$ is distributed broadly across the parameter space, theories whose core claims (rather than auxiliary parameters) do the explanatory work receive higher likelihoods. The Copernican theory gets a higher likelihood than the Ptolemaic theory not because the Bayesian encodes a preference for Copernicus, but because the Ptolemaic theory's extra epicyclic parameters spread probability over many parameter settings that do not fit the data, diluting the average likelihood. Explanatory virtues like simplicity and unification thus emerge from the Bayesian formalism with natural priors, rather than being imposed on it.

Henderson's conclusion is that "the methods would be compatible, not because they can be amalgamated, but rather because they capture substantially similar epistemic considerations" (Henderson 2014, p. 712). On this picture, IBE and Bayesianism are complementary descriptions of inference at different levels of granularity, much as thermodynamics and statistical mechanics are complementary descriptions of thermal phenomena.

### 1.2 The Shared Assumption

Despite their disagreements, all three positions share an assumption that has gone unexamined: the evidence $D$ is treated as a fixed, pre-individuated input to the inference. The debate concerns what happens *after* $D$ is given --- whether IBE competes with conditionalization (van Fraassen), constrains the prior and likelihood assignments that process $D$ (Lipton, Weisberg, Okasha), or emerges from natural probability assignments over the hypothesis and parameter spaces that $D$ is evaluated against (Henderson). At no point does any participant ask: *what determines the identity of $D$ itself?*

This is not a hidden or implicit assumption. It is visible in the formal apparatus each author employs. Van Fraassen's (1989, pp. 160--70) Preacher/Peter dialogue begins with a fixed hypothesis space and a sequence of die-throw outcomes yielding repeated aces. There is no question about whether each throw is an independent evidence item or whether the sequence should be treated as a single complex observation. Henderson's (2014, p. 709) likelihood integral $Pr(D \mid T) = \int Pr(D \mid \theta, T) Pr(\theta \mid T) d\theta$ integrates over the parameters of the theory but holds $D$ fixed. The Copernican and Ptolemaic Bayesians in her Section 7.1.3 observe the same data --- sidereal and synodic periods of the planets --- individuated in the same way. Weisberg (2009, pp. 138--9) discusses IBE's role in constraining priors given "the relevant data" without pausing to ask how the data are carved. Lipton (2004, p. 114) likewise treats the evidence term as already settled when he discusses judging how likely the evidence is on a hypothesis by considering how well the hypothesis would explain it.

This shared assumption is understandable. The debate was framed around the question of whether explanatory considerations play a role in Bayesian inference, and holding the evidence fixed is a natural way to isolate the question. But it is not an innocent idealisation. As we will argue, in the target class of compatibilist cases the identity of $D$ can itself depend on explanatory commitments of exactly the kind at stake in the debate, and this creates a common-source dependency that none of the existing positions can comfortably accommodate.

### 1.3 What Paper 2 Showed

In a companion paper (Kaye 2026b), we established that evidence individuation is hypothesis-dependent: the correct way to parse observations into evidence items depends on substantive theoretical commitments about the causal structure of the domain. The argument proceeds through two results.

First, a *foundational gap*: Bayesian epistemology's normative core --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. The requirement of total evidence (Carnap 1950, p. 211) requires conditioning on the total available evidence, but it does not specify how that total evidence should be structured. Whether a patient's fever, rash, and joint pain constitute three independent evidence items or three correlated manifestations of a single inflammatory process is a question the framework cannot answer --- yet the posterior depends on the answer.

Second, an *undetectability result*: an agent who individuates evidence incorrectly --- treating correlated observations as independent, for example --- will compute posteriors that satisfy every standard Bayesian self-consistency criterion. Her beliefs are coherent, she conditionalizes correctly, she is immune to Dutch books, and she appears calibrated under her own model. Yet her posteriors can diverge from the correct values by more than 95 percentage points, with the divergence growing without bound as observations accumulate. The error is not merely large; it is positively concealed by the framework's own diagnostic criteria.

These results show that $D$ in Bayes' theorem is not an innocent input. It carries substantive theoretical commitments --- about common causes, dependency structures, the correct granularity of observation --- that shape the posterior at least as powerfully as the prior does. Crucially, different theoretical frameworks imply different individuations of the same raw observations, and Bayesian self-consistency criteria cannot discriminate between them.

### 1.4 Preview: Removing the Shared Assumption

What happens to the IBE-Bayesianism debate when we remove the assumption of pre-individuated evidence?

The consequences are most severe for the compatibilist positions --- both constraint-based and emergent --- because these positions claim that Bayesianism can accommodate IBE by encoding explanatory preferences in the prior, the likelihood, or both. When the evidence is pre-individuated, this encoding is a one-way street: the explanatory commitment enters the prior, the prior combines with a fixed likelihood and fixed evidence to produce the posterior, and the posterior reflects the explanatory commitment. The formal machinery of Bayes' theorem mediates between the explanatory input and the probabilistic output.

When the evidence is *not* pre-individuated, the encoding becomes circular. In the target cases, an explanatory commitment encoded in the prior does not merely influence the posterior through the prior term. The same explanatory framework can also constrain how the agent individuates her evidence --- because the framework that generates the prior also constrains what counts as one observation versus several, what dependency structure the observations exhibit, and therefore what likelihood function is used. The prior shapes one input, the evidence model shapes the other, and both trace back to the same explanatory source. Bayes' theorem is still mediating within a framework, but it is no longer providing an independent cross-framework check.

We call this the *smuggling problem*: the explanatory commitment is smuggled through the Bayesian formalism, emerging in the posterior as if it were a product of conditionalization on evidence, when in fact the evidential model was itself shaped by the same commitment. Section 2 argues for the mechanism linking explanatory framework, prior-setting, and evidence modelling in the target compatibilist cases. Section 3 constructs a formal scenario demonstrating the resulting model divergence and proves the Smuggling Theorem in that narrower formal sense. Section 4 argues that explicit IBE makes the relevant commitments more transparent and criticizable than Bayesian encoding does. Section 5 shows that the standard Bayesian defense --- "the prior can encode everything" --- is actually a concession of the smuggling problem rather than a response to it. Section 6 connects the result to the catch-all collapse and the winner-reversal problem, and Section 7 concludes.

A note on scope: we are not arguing that IBE is a correct mode of inference, nor that Bayesianism is useless. Our claim is targeted: the specific strong thesis that *Bayesianism subsumes IBE* --- that explanatory inference is fully captured by Bayesian conditionalization with appropriate priors --- fails in the open-world cases where explanatory commitments help fix the evidence model. This "strong subsumption thesis" is a composite characterisation that may be bolder than any single interlocutor's published position; the compatibilist literature speaks of IBE being "located within" (Weisberg 2009, p. 136) or "capturing substantially similar considerations to" (Henderson 2014, p. 712) the Bayesian framework, rather than using the word "subsumption." We target the natural reading of those claims: that once explanatory preferences are encoded in Bayesian inputs, the formal machinery does the rest and nothing epistemically important is lost. Explicit causal-modelling approaches (directed acyclic graphs, structural equation models) narrow the scope of our critique by making dependency structures inspectable; Section 4.5 addresses this important qualification in detail. Our strongest claims apply to open-world cases where the candidate structural family is not yet fixed in an inspectable causal model. This is a claim about the relationship between two inferential frameworks, not a verdict on either.

### References

- Carnap, Rudolf (1950). *Logical Foundations of Probability*. University of Chicago Press.
- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- Okasha, Samir (2000). "Van Fraassen's Critique of Inference to the Best Explanation." *Studies in History and Philosophy of Science* 31(4): 691--710. DOI: [10.1016/S0039-3681(00)00016-9](https://doi.org/10.1016/S0039-3681(00)00016-9)
- van Fraassen, Bas C. (1989). *Laws and Symmetry*. Oxford: Oxford University Press.
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)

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

Here is the key observation: in the target compatibilist cases, *the same judgment that favours $H_{\text{unify}}$ also pushes toward a correlated individuation of the evidence.* If the agent takes $H_{\text{unify}}$ to be the better explanatory framework --- that the phenomena share a common cause --- then that judgment supports an evidence model in which the observations are correlated. An agent might maintain structural uncertainty by explicitly modelling both dependency structures and placing a prior over them (Bayesian model comparison); Section 3.6 addresses this response. But the compatibilist agent who has already committed to a unifying framework --- as the constraint-based strategy envisions, with explanatory preferences guiding her probability assignments --- has adopted a causal picture that bears on the evidence model, not just the prior. In that case she should compute the joint likelihood by marginalising over the latent common cause:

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

### 2.4 The Common-Source Dependency

When evidence individuation is independent of the prior --- as the IBE-Bayesianism literature has assumed --- the inference proceeds in a single direction:

$$\text{Explanatory judgment} \rightarrow \text{Prior} \rightarrow \text{[combine with fixed likelihood and evidence]} \rightarrow \text{Posterior}$$

The explanatory judgment enters once, through the prior. The likelihood and evidence are independent of the judgment. Bayes' theorem combines the judgment-laden prior with the judgment-free evidence to produce a posterior that is genuinely constrained by both.

When evidence individuation is hypothesis-dependent, the picture changes:

$$\text{Explanatory judgment} \rightarrow \text{Prior } P(H)$$

$$\text{Explanatory judgment} \rightarrow \text{Individuation} \rightarrow \text{Likelihood } P(D \mid H)$$

Both pathways then feed into the posterior $P(H \mid D)$. The explanatory judgment enters *twice*: once through the prior and once through the induced individuation that shapes the likelihood. Bayes' theorem combines two inputs that were both determined by the same source. The posterior is a function of the explanatory judgment twice over --- a common-source dependency in which both inputs trace back to the same explanatory commitment.

This common-source dependency does not arise for every Bayesian inference. It arises specifically when the prior encodes explanatory preferences about the causal or structural features of the domain --- that is, precisely when the compatibilist strategy is being employed. An agent who assigns priors on non-explanatory grounds (by symmetry, by maximum entropy, or by arbitrary stipulation) may avoid the link between prior and individuation. But such an agent is not encoding IBE in her prior, and the compatibilist thesis does not apply to her.

The dependency is not circular in the logical sense --- the posterior does not feed back into the prior or the individuation. The agent is not deriving a contradiction. She is doing something subtler and, we will argue, more problematic: she is using a single explanatory commitment to set both the prior and the evidence model, then combining them through Bayes' theorem as if they were independent constraints. The result is that, across rival explanatory framings, the posterior is jointly shaped by the explanatory judgment through both channels --- prior and individuation --- amplifying the judgment's influence beyond what either channel alone would produce. The formal machinery of conditionalization, which is supposed to mediate between prior beliefs and empirical evidence, still computes a genuine update, but it no longer adds an independent cross-framework constraint once both inputs have been jointly determined.

#### Objection: The prior and the individuation are independently determined by background knowledge

A sophisticated Bayesian might respond as follows: the prior and the individuation are not determined by *each other*. They are both determined by the agent's background knowledge, which includes her understanding of the domain's causal structure. This background knowledge informs the prior (she assigns higher probability to theories consistent with her understanding) and the individuation (she models dependencies consistent with her understanding). The connection between prior and individuation is not a problematic dependency; it is the consistent application of a shared knowledge base.

This response has force, and we should be precise about what it does and does not establish. It correctly identifies the mediating variable: background knowledge, not the prior itself, determines the individuation. The prior does not *cause* the individuation in any direct sense.

#### Response

But the response concedes the essential point. If background knowledge --- which, in the compatibilist framework, *is* the explanatory judgment --- determines both the prior and the individuation, then the explanatory judgment is doing the decisive cross-framework inferential work. Bayes' theorem receives a prior that reflects the judgment and evidence that has been individuated according to the judgment, and it returns a posterior that reflects the judgment. The theorem still computes a consequence of those inputs; what it no longer provides is an independent way of selecting among rival explanatory framings of the same observations.

In the standard picture, the answer is clear: Bayes' theorem contributes the *evidence*. The prior encodes what the agent believed before seeing the data; the likelihood encodes what the data say; the posterior combines the two. The theorem's value lies in disciplining the prior with empirical information. But when the individuation of that empirical information is itself determined by the same explanatory framework that generated the prior, the "empirical discipline" is compromised. The data have been parsed in a way that is consistent with the prior, so the posterior merely ratifies what the prior (and the explanatory framework behind it) already determined.

The background-knowledge response reframes the smuggling but does not eliminate it. Instead of "the prior determines the individuation," we have "a single explanatory judgment determines both the prior and the individuation." The formal consequence is the same for the target cases: Bayes' theorem combines two inputs that trace back to the same source, and its output is doubly constrained by that source across rival explanatory framings --- amplifying the judgment's grip on the posterior beyond what prior-setting alone would achieve.

To be clear, this is not an objection to using background knowledge. Every inferential framework uses background knowledge. The objection is specifically to the compatibilist claim that Bayes' theorem provides an independent formal framework that *subsumes* IBE. If the explanatory judgment does the work of setting both the prior and the individuation, and Bayes' theorem merely recombines what the judgment produced, then the theorem has not subsumed the explanatory judgment. It has been subsumed *by* it.

### 2.5 What This Section Establishes

We have argued that, in cases involving unification, common causes, or structural simplicity, the explanatory framework that generates a Bayesian agent's prior can also constrain how she individuates her evidence. This is not an incidental correlation but a structural feature of the target cases: the explanatory commitment concerns the causal structure of the domain, and that causal-structural judgment bears both on which theories are favoured (the prior) and on how observations relate to each other (the individuation).

This claim is narrower than it might appear. We have not argued that *all* prior assignments determine individuations, nor that *all* individuation choices are shaped by explanatory preferences. The link holds specifically for the class of explanatory preferences --- unification, common-cause reasoning, structural simplicity --- that are central to the IBE-Bayesianism debate. Since these are precisely the cases where the compatibilist strategy is deployed, the link is relevant to the compatibilist thesis even if it does not generalise beyond it.

The next section constructs a formal scenario in which the common-source dependency is quantified: two agents with the same prior but different IBE-inspired explanatory frameworks process the same raw data, reach opposite conclusions, and cannot be distinguished by any Bayesian self-consistency criterion. A later decomposition then reintroduces moderate prior differences to compare their contribution with the individuation effect.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- Myrvold, Wayne (2003). "A Bayesian Account of the Virtue of Unification." *Philosophy of Science* 70(2): 399--423. DOI: [10.1086/375475](https://doi.org/10.1086/375475)
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)

## 3. The Smuggling Theorem

Section 2 argued on philosophical grounds that, in the target compatibilist cases, the explanatory framework which generates a Bayesian agent's prior can also constrain how she individuates her evidence. This section makes the model-divergence part of that argument formal. We construct a scenario in which two agents --- sharing the same prior and the same raw observations --- reach opposite conclusions about a diagnostic question, not because they disagree about the prior probability of the hypothesis, but because their different explanatory frameworks induce different evidence individuations that produce different likelihoods. We then prove the Smuggling Theorem in a narrower and more defensible form: under a single stream of raw data, alternative explanatory frameworks can generate large, norm-undetectable posterior divergence, and in the worked case that individuation-driven divergence dominates the prior-driven effect.

The construction adapts the common-cause model of Kaye (2026b, Section 3) to the IBE context. The key difference from that earlier work is that the two agents here do not differ in knowledge: neither knows the "true" dependency structure while the other is ignorant. Instead, both are applying IBE-inspired explanatory frameworks that generate different but internally consistent causal models. The divergence arises not from ignorance but from a substantive explanatory disagreement that the Bayesian formalism cannot adjudicate.

### 3.1 Setup

We illustrate the construction with a medical diagnosis scenario chosen for concreteness. The philosophical point applies to any case where rival explanatory frameworks induce different dependency structures --- including the Copernicus/Ptolemy case of Section 2.3, which is the more natural target of the paper's argument. The medical scenario is not a critique of Bayesian diagnostic practice, where the evidence model is typically fixed by clinical expertise.

A physician faces a diagnostic question: does the patient have disease $D$? She observes $n$ symptoms $X_1, \ldots, X_n$, all of which are positive ($X_i = 1$ for all $i$). Her prior probability is $P(D) = \pi$.

Two explanatory frameworks compete:

Let $X^+$ denote the all-positive symptom profile: $X_1 = \cdots = X_n = 1$.

- **The unification framework.** Disease $D$ operates through a single latent pathological process $Z$ --- an inflammatory marker, a hormonal pathway, a viral load --- that, when active, produces all $n$ symptoms. The symptoms are correlated observations of this shared cause. Under disease, the marker is active with probability $p_D$; under no disease, it is active with probability $p_{\neg D}$ (where $0 < p_{\neg D} < p_D < 1$, reflecting that the marker is more likely when the disease is present). Each symptom is a noisy indicator of $Z$: conditional on $Z$, the symptom is present with probability $1 - \delta$ if $Z$ is active and with probability $\delta$ if $Z$ is inactive, where $\delta \in (0, 0.5)$ is a small noise parameter.

- **The separation framework.** The symptoms arise from separate, independent mechanisms. Each symptom has its own probability of being present under disease and under no disease, and these probabilities are numerically equal to the marginal rates implied by the unification model --- but the symptoms are conditionally independent given the disease status.

The two frameworks agree on every *per-symptom* probability. They disagree on one thing: whether the symptoms are correlated through a shared cause or independent of each other. This disagreement is an explanatory commitment about the causal structure of the disease --- exactly the kind of commitment that IBE-inspired priors encode.

**Alice (the unifier)** adopts the unification framework. She computes the joint likelihood by marginalising over the latent cause $Z$:

$$P(X^+ \mid H)_{\text{Alice}} = p_H \cdot (1 - \delta)^n + (1 - p_H) \cdot \delta^n$$

where $p_H$ is the probability of the marker being active under hypothesis $H$ (either $p_D$ or $p_{\neg D}$).

**Bob (the splitter)** adopts the separation framework. He computes the likelihood as a product of independent marginal probabilities:

$$P(X^+ \mid H)_{\text{Bob}} = r_H^n$$

where $r_H = p_H(1 - \delta) + (1 - p_H)\delta$ is the per-symptom marginal probability --- the same marginal that Alice's model implies. Bob's per-symptom likelihoods are numerically correct; what differs is the joint.

Both Alice and Bob use the same prior $P(D) = \pi$. The only difference is the evidence model: the joint likelihood function each uses to process the same raw observations.

### 3.2 The Induced Individuations

The connection to evidence individuation is direct. Alice's model implies that the $n$ symptoms carry the information content of approximately one observation (the latent marker $Z$, observed $n$ times through noisy channels). Bob's model implies that the $n$ symptoms carry the information content of $n$ independent observations. The explanatory framework determines the effective sample size.

This can be made precise through log-likelihood ratios. Define the log-likelihood ratio under each framework:

$$\Lambda_{\text{Alice}}(n) = \log \frac{P(X^+ \mid D)_{\text{Alice}}}{P(X^+ \mid \neg D)_{\text{Alice}}} \qquad \Lambda_{\text{Bob}}(n) = \log \frac{P(X^+ \mid D)_{\text{Bob}}}{P(X^+ \mid \neg D)_{\text{Bob}}}$$

As $n$ grows:

- Alice's log-likelihood ratio converges to $\log(p_D / p_{\neg D})$, a finite constant. The standing assumption $0 < p_{\neg D} < p_D < 1$ ensures this quantity is well-defined. No matter how many correlated symptoms she observes, her evidence saturates --- the information content approaches a fixed limit. Her effective sample size converges to $\log(p_D / p_{\neg D}) / \log(r_D / r_{\neg D})$ observations (in Bob's units); in the worked example below, this is approximately $1.3$.

- Bob's log-likelihood ratio grows as $n \cdot \log(r_D / r_{\neg D})$, increasing linearly without bound. Each symptom adds the full per-observation information increment, as if it were an entirely new piece of evidence.

The ratio of their log-likelihood ratios grows as $O(n)$: at $n = 5$, Bob's LLR is 3.9 times Alice's; at $n = 10$, it is 7.7 times; at $n = 50$, it is 38.6 times.

<!-- Verified numerically: Alice LLR converges to 1.0986 (= log(3)); Bob LLR = n * 0.8473.
At n=5: Alice=1.0986, Bob=4.2365, ratio=3.86. At n=10: ratio=7.71. At n=50: ratio=38.56.
Alice ESS converges to 1.297. See demos/smuggling_paper_numbers.py -->

### 3.3 The Divergence

We instantiate the construction with the following parameters. The disease has a base rate of $\pi = 0.20$. Under disease, the latent marker is active with probability $p_D = 0.75$; under no disease, with probability $p_{\neg D} = 0.25$. The noise parameter is $\delta = 0.10$. Both agents share this prior and these per-symptom probabilities. They observe $n = 5$ symptoms, all positive.

Under these parameters, the per-symptom marginal rates are $r_D = 0.700$ and $r_{\neg D} = 0.300$, identical for both agents at the per-observation level.

**Alice's computation.** Her likelihood ratio is $P(X^+ \mid D) / P(X^+ \mid \neg D) = 0.4429 / 0.1476 = 3.00$. Combined with the prior odds of $0.20 / 0.80 = 0.25$, her posterior odds are $0.75$, giving a posterior probability of $P(D \mid X^+)_{\text{Alice}} = 42.9\%$.

**Bob's computation.** His likelihood ratio is $0.700^5 / 0.300^5 = 0.1681 / 0.00243 = 69.2$. Combined with the same prior odds of $0.25$, his posterior odds are $17.3$, giving a posterior probability of $P(D \mid X^+)_{\text{Bob}} = 94.5\%$.

<!-- Verified numerically: Alice posterior = 0.4286 (42.9%), Bob posterior = 0.9453 (94.5%).
L_A_disease = 0.442870, L_A_no = 0.147630, LR_A = 2.9999.
L_B_disease = 0.168070, L_B_no = 0.002430, LR_B = 69.1646.
See demos/smuggling_paper_numbers.py -->

Alice and Bob reach *opposite conclusions from the same raw observations with the same prior*. Alice's posterior of 42.9% is below 0.5 --- she does not diagnose disease $D$. Bob's posterior of 94.5% is well above 0.5 --- he diagnoses with high confidence. The gap is 51.7 percentage points. A clinical decision (treat or not) turns entirely on the explanatory framework, not on any difference in prior beliefs or observed symptoms.

The opposite-conclusion result is not an artefact of the specific prior $\pi = 0.20$. For any prior in the range $(0.014, 0.250)$ --- a wide interval spanning more than a decade of base rates --- Alice and Bob reach opposite diagnostic conclusions from the same five symptoms. Below $\pi = 0.014$, even Bob's amplified evidence is insufficient to cross the 0.5 threshold; above $\pi = 0.250$, even Alice's saturated evidence is sufficient. But for the entire range between these values, the explanatory framework alone determines the diagnosis.

<!-- Verified numerically: Alice posterior = 0.50 at pi = 0.2500; Bob posterior = 0.50 at pi = 0.0143.
Any prior in (0.0143, 0.2500) gives opposite conclusions. See demos/smuggling_paper_numbers.py -->

As $n$ increases, the gap stabilises at approximately 57 percentage points: Alice's posterior converges to $42.9\%$ (her evidence saturates) while Bob's posterior converges to $100\%$ (his evidence grows without bound). The width of the opposite-conclusion prior interval also grows: with more symptoms, Bob's threshold drops further while Alice's remains fixed, widening the range of priors for which the explanatory framework alone determines the conclusion.

| $n$ | Alice posterior | Bob posterior | Gap (pp) | LR (Alice) | LR (Bob) |
|:---:|:-:|:-:|:-:|:-:|:-:|
| 2 | 42.1% | 57.6% | 15.6 | 2.90 | 5.44 |
| 3 | 42.8% | 76.1% | 33.3 | 2.99 | 12.7 |
| 5 | 42.9% | 94.5% | 51.7 | 3.00 | 69.2 |
| 8 | 42.9% | 99.5% | 56.7 | 3.00 | 879 |
| 10 | 42.9% | 99.9% | 57.1 | 3.00 | 4,784 |
| 20 | 42.9% | 100.0% | 57.1 | 3.00 | 22.9 million |

*Table 1. Posterior probabilities for disease $D$ given all-positive symptoms, with shared prior $\pi = 0.20$. Parameters: $p_D = 0.75$, $p_{\neg D} = 0.25$, $\delta = 0.10$. Alice (joint likelihood) and Bob (factored likelihood) share the same per-symptom marginal rates ($r_D = 0.700$, $r_{\neg D} = 0.300$). All values verified numerically.*

<!-- Verified numerically: all values match. See demos/smuggling_paper_numbers.py -->

### 3.4 Decomposition: Individuation Dominates the Prior

The scenario above isolates the individuation effect by giving both agents the same prior. In the full smuggling scenario, the IBE-inspired explanatory framework determines *both* the prior and the individuation. We now decompose the total posterior gap into its components to show that the individuation effect dominates the prior effect.

Consider a more realistic scenario in which Alice and Bob also differ modestly in their priors --- as the compatibilist says they should, since their explanatory preferences inform their probability assignments. Let Alice have prior $\pi_A = 0.15$ and Bob have prior $\pi_B = 0.25$. The prior difference is a moderate 10 percentage points.

With $n = 5$ all-positive symptoms:

- **Full gap** (different priors AND different individuations): Alice's posterior is 34.6%, Bob's posterior is 95.8%. The gap is 61.2 percentage points.

- **Individuation-only gap** (same prior $\pi = 0.20$, different individuations): The gap is 51.7 percentage points, as computed in Section 3.3.

- **Prior-only gap** (different priors $\pi_A = 0.15$ vs $\pi_B = 0.25$, same individuation): Using Alice's correlated individuation, the gap is 15.4 percentage points. Using Bob's independent individuation, the gap is 3.4 percentage points.

In this matched 10-percentage-point prior-difference comparison, the individuation-only gap exceeds the prior-only gap by a factor of 3.4 (compared to Alice's individuation) to 15.2 (compared to Bob's). Even comparing the individuation effect to the most generous prior-only estimate within this setup, the individuation effect contributes more than three times as much to the posterior divergence.

<!-- Verified numerically: Full gap = 61.2pp (Alice 34.6%, Bob 95.8%).
Individuation-only = 51.7pp. Prior-only (Alice's model) = 15.4pp. Prior-only (Bob's model) = 3.4pp.
Ratios: 51.7/15.4 = 3.4x, 51.7/3.4 = 15.2x. See demos/smuggling_paper_numbers.py -->

This decomposition answers a natural objection: "The divergence is just the usual Bayesian disagreement from different priors, dressed up in new language." It is not. The prior difference contributes at most 15 percentage points; the individuation difference contributes 52 percentage points. If both agents used the same individuation --- either Alice's or Bob's --- they would agree on the diagnosis (both above or both below 0.5, for a wide range of priors). It is the individuation, not the prior, that drives them to opposite conclusions.

The result is particularly stark once the Section 2 bridge premise is granted. On that premise, the unifier's framework supports a correlated evidence model, which saturates quickly and produces modest likelihood ratios, while the splitter's framework supports a factored evidence model, which accumulates without bound and produces enormous likelihood ratios. At $n = 5$, Bob's likelihood ratio is 23 times Alice's. At $n = 10$, it is 1,595 times. At $n = 20$, it exceeds 7.6 million times. In the worked case, the explanatory-framework choice therefore affects the order of magnitude of the evidence.

<!-- Verified numerically: LR ratios: n=5: 69.16/3.00 = 23x. n=10: 4783.74/3.00 = 1595x.
n=20: 22884198/3.00 = 7,628,066x. See demos/smuggling_paper_numbers.py -->

### 3.5 The Smuggling Theorem

The example of Section 3.3 demonstrates the effect for specific parameters. The following theorem establishes the more general claims this paper actually needs: asymptotic divergence between the rival individuations and opposite-conclusion intervals over a non-empty range of priors.

**Theorem (Smuggling).** *Consider a binary hypothesis $D$ and $n$ observations generated from the common-cause model of Section 3.1, with $p_D > p_{\neg D}$ and $\delta \in (0, 0.5)$. Let $P_{\text{joint}}(D \mid X^+, \pi)$ denote the posterior under Alice's joint likelihood and $P_{\text{fact}}(D \mid X^+, \pi)$ denote the posterior under Bob's factored likelihood, both with prior $\pi$. Then:*

*(i) (Divergence.) For the all-positive observation profile $X^+$, for each prior $\pi \in (0, 1)$ there exists $N(\pi)$ such that for all $n > N(\pi)$:*

$$P_{\text{fact}}(D \mid X^+, \pi) - P_{\text{joint}}(D \mid X^+, \pi) > 0$$

*That is, for sufficiently large $n$, the factored (splitting) individuation assigns a higher posterior to $D$ on the all-positive profile than the joint (unifying) individuation does.*

*(ii) (Opposite conclusions.) Define $\pi^*_{\text{joint}}(n)$ and $\pi^*_{\text{fact}}(n)$ as the priors at which each agent's posterior equals exactly $0.5$. Then $\pi^*_{\text{fact}}(n) < \pi^*_{\text{joint}}(n)$ for all sufficiently large $n$, and $\pi^*_{\text{fact}}(n) \to 0$ while $\pi^*_{\text{joint}}(n) \to p_{\neg D} / (p_D + p_{\neg D})$. For any prior $\pi \in (\pi^*_{\text{fact}}(n), \, \pi^*_{\text{joint}}(n))$, the two agents reach opposite conclusions: $P_{\text{joint}} < 0.5 < P_{\text{fact}}$.*

*Proof.*

Part (i). Alice's log-likelihood ratio converges to $\Lambda_{\text{Alice}} \to \log(p_D / p_{\neg D})$, a finite positive constant. Bob's log-likelihood ratio $\Lambda_{\text{Bob}} = n \cdot \log(r_D / r_{\neg D})$ grows without bound (since $r_D > r_{\neg D}$ follows from $p_D > p_{\neg D}$ and $\delta < 0.5$). For any prior $\pi$, the posterior is a monotone increasing function of the log-likelihood ratio plus the log prior odds. Since $\Lambda_{\text{Bob}}(n) > \Lambda_{\text{Alice}}(n)$ for all sufficiently large $n$, Bob's posterior exceeds Alice's.

Part (ii). The prior at which the posterior equals $0.5$ is $\pi^* = 1/(1 + L)$, where $L$ is the likelihood ratio. Alice's likelihood ratio converges to $p_D / p_{\neg D}$, so $\pi^*_{\text{joint}} \to 1/(1 + p_D/p_{\neg D}) = p_{\neg D}/(p_D + p_{\neg D})$. Bob's likelihood ratio grows without bound, so $\pi^*_{\text{fact}} \to 0$. The interval $(\pi^*_{\text{fact}}, \pi^*_{\text{joint}})$ is non-empty for all sufficiently large $n$, and its width approaches $p_{\neg D}/(p_D + p_{\neg D})$.

$\square$

For the parameters of Section 3.3 ($p_D = 0.75$, $p_{\neg D} = 0.25$, $\delta = 0.10$), the opposite-conclusion interval at $n = 5$ is $(0.014, 0.250)$ --- a range encompassing any base rate from rare to moderately common. Under Alice's joint individuation, the achievable posterior range (sweeping $\pi$ from 0.01 to 0.99) is $[0.03, 0.997]$ at $n = 10$; under Bob's factored individuation, the achievable range is $[0.98, 1.00]$. This broad reachable range is not, by itself, a smuggling-specific theorem --- varying priors already changes posteriors in ordinary Bayesian settings. Its significance here is comparative: two explanatory frameworks that process the same raw observations carve that reachable range very differently, and the cross-individuation gap in the worked case dwarfs the gap produced by prior variation alone.

<!-- Verified numerically: Alice range at n=10: [0.0294, 0.9966]. Bob range: [0.9797, 1.0000].
Combined range (any individuation + any prior): [0.0030, 1.0000].
See demos/smuggling_paper_numbers.py -->

The theorem's content, stated plainly, is conditional on the Section 2 linkage claim: if an IBE-inspired explanatory framework helps fix both the prior and the evidence model, then the posterior is not an independent product of prior and evidence across rival frameworks. The explanatory framework affects the posterior twice --- once through the prior and once through the induced individuation's effect on the likelihood --- and the second channel is the dominant one in the worked case. The data still matter within a fixed framework, but they do not by themselves determine which framework, and hence which posterior path, is correct.

### 3.6 Neither Agent Violates Any Bayesian Norm

The force of the smuggling construction depends on the fact that *both* agents are fully Bayesian. If one agent could be identified as violating a Bayesian norm, the construction would show only that incorrect Bayesian reasoning produces incorrect results --- which is trivially true. We therefore verify that both Alice and Bob satisfy every standard Bayesian self-consistency criterion.

1. **Probability axioms.** Both agents' posteriors are in $[0, 1]$ and their beliefs over the hypothesis space sum to 1. This holds by construction: both apply Bayes' theorem with well-defined likelihoods.

2. **Conditionalization.** Both agents update by conditioning on the observed data using Bayes' theorem. Alice conditions on the joint observation; Bob conditions on each symptom sequentially. Bob's sequential updating produces the same result as batch updating: his posterior after updating on $X_1, \ldots, X_n$ one at a time equals his posterior from a single batch update using the product likelihood $r_D^n$. This has been verified numerically to machine precision.

3. **Coherence under the stipulated model.** Both agents maintain normalized probability assignments at every step of the update. Given their stipulated likelihoods and prior, neither exhibits any internal arithmetic incoherence in the worked case.

4. **No internal contradiction between model and update rule.** Each agent's posterior is the result of standard Bayesian updating within her own evidence model. This is weaker than an empirical calibration theorem, but it is the only point needed here: the divergence does not come from either agent violating her own update rule.

5. **Valid likelihoods.** All likelihood values are valid probabilities in $(0, 1]$, and the likelihood ratios are well-defined positive reals.

<!-- Verified numerically: All five checks pass for both agents at n=5, pi=0.20.
Sequential vs batch for Bob: diff = 0.00e+00.
See demos/smuggling_paper_numbers.py -->

The diagnostic gap between Alice and Bob --- 51.7 percentage points from the same raw observations and same prior --- is invisible to the standard internal checks applied here. This result applies the Undetectability Theorem of Kaye (2026b, Section 3.4): an agent whose evidence model is wrong in the specific way described (treating correlated observations as independent, or vice versa) can satisfy standard Bayesian criteria while computing posteriors that diverge arbitrarily from those computed under the alternative model. In the Paper 2 construction, one agent was "correct" and the other was "wrong" because one knew the true dependency structure and the other did not. In the present construction, neither agent can claim to be correct on Bayesian grounds alone. Both have internally consistent explanatory frameworks; both generate internally consistent evidence models; both update correctly given their respective models. The question of which individuation is correct is an explanatory question --- about the causal structure of the disease --- that the bare conditionalization step does not answer.

#### Objection: Bayesian model comparison resolves the disagreement

A sophisticated Bayesian might respond: the disagreement between Alice and Bob is precisely a model comparison problem, and Bayesian model comparison is the standard tool for resolving it. Place a prior over the two evidence models (Alice's correlated model $M_A$ and Bob's independent model $M_B$), compute the marginal likelihood of the data under each model (the Bayes factor), and update. If the symptoms are truly correlated, $M_A$ will accumulate higher marginal likelihood; if truly independent, $M_B$ will. The Bayesian framework can accommodate structural uncertainty through hierarchical modelling, Bayesian model averaging, or posterior model probabilities --- this is textbook Bayesian practice, not an exotic extension.

#### Response

This response has more technical substance than the informal version ("gather more data"). Bayesian model comparison is indeed the standard tool for structural uncertainty, and we take it seriously. However, it does not by itself rescue the strong compatibilist thesis, for three reasons.

First, the response concedes our central claim: the evidence model is not determined by the bare conditionalization step but requires substantive investigation into the causal structure of the domain. The Bayesian who resolves the impasse by computing Bayes factors across causal models is doing something beyond applying Bayes' theorem to pre-given evidence with a pre-given likelihood. She is investigating whether the symptoms share a common cause --- a question about causal structure that the Bayes factor can quantify once the competing models are stipulated, but cannot generate from scratch.

Whether this additional causal investigation counts as "explanatory inference external to Bayesianism" or as "Bayesian inference at a higher level" is itself a substantive question. The Bayesian who maintains that model comparison is just more Bayesian inference has a coherent position: she is placing a prior over model space and updating. But this framing concedes that the bare conditionalization step at the object level does not determine the evidence model; a further layer of inference is needed. And the further layer --- *which models to compare* and *what causal structures they encode* --- involves judgments (about plausible causal structures, relevant dependency patterns, which structural families are worth entertaining) that the formalism treats as inputs rather than outputs. The resolution of the individuation question therefore requires substantive judgment about causal structure that goes beyond the object-level conditionalization step, whether or not one calls that judgment "explanatory."

Second, the strategy of placing a prior over evidence models introduces a further layer of explanatory commitment. The prior over models --- which causal structures are more plausible a priori? --- is itself shaped by the agent's explanatory understanding of the domain. We do not claim this meta-level problem has exactly the same common-source dependency structure as the object level; demonstrating that would require a separate construction. But the meta-level is not obviously benign in the open-world cases at issue: when the theoretical dispute concerns which causal family is correct, the agent's explanatory preferences will inform her prior over models, which will influence which structural family she favors under ambiguous data. Moreover, the marginal likelihood $P(X^+ \mid M_A) = \int P(X^+ \mid \theta, M_A) P(\theta \mid M_A) d\theta$ evaluates the same raw observation profile $X^+$ under Alice's correlated model, while $P(X^+ \mid M_B)$ evaluates that same profile under Bob's independent model. Model comparison can rank these stipulated models, but it does not by itself determine which structural family should have been on the table in the first place. The smuggling problem is therefore not removed by adding a meta-level; the need for explanatory judgment reappears at the meta-level.

Third, many cases of scientific interest involve dependency structures that are difficult to settle empirically without the very theoretical advance at issue. The examples of Section 2.3 (Copernicus/Ptolemy) and Kaye (2026b, Section 4.3--4.4: gravitational lensing, electromagnetism) are of this kind: the correct individuation is part of the theoretical content that the evidence is supposed to support. In such cases, Bayesian model comparison can still be attempted, but it does not by itself free the agent from prior explanatory commitments about which structural families are worth comparing.

### 3.7 Convergence Does Not Close the Gap

#### Objection: Evidence swamps the prior in the long run

A Bayesian might invoke convergence theorems (Savage 1954; Blackwell and Dubins 1962): in the long run, evidence swamps the prior and agents converge, regardless of their starting points. If convergence also swamps the individuation difference, the smuggling problem might be transient --- a temporary disagreement that dissolves as data accumulate.

#### Response

The construction of Sections 3.2--3.3 directly addresses this objection, though the connection to the convergence literature deserves to be made explicit. Standard convergence theorems guarantee that agents who share a likelihood model (or whose models have common support) will converge as evidence accumulates. But Alice and Bob do not share a likelihood model --- their different individuations produce different likelihood functions from the same raw observations. They are effectively using different statistical models, and convergence theorems do not guarantee convergence across misspecified models.

The formal construction shows that the divergence is not transient but *permanent and growing*. Alice's log-likelihood ratio converges to a finite limit ($\log(p_D / p_{\neg D})$, approximately 1.10 in the worked case), while Bob's grows without bound ($n \cdot \log(r_D / r_{\neg D})$). As $n$ increases, Alice's posterior stabilises near 42.9% while Bob's posterior converges to 100%. The agents do not converge; they asymptotically separate. More evidence makes the disagreement *worse*, not better, because each additional observation is processed through the rival individuation --- adding nearly zero effective information for Alice (evidence saturation) but a full independent observation for Bob.

This is not an exotic failure case for convergence theorems. It is a direct consequence of the individuation difference: convergence requires shared evidential structure, and that shared structure is precisely what the smuggling problem shows is not guaranteed when explanatory frameworks differ. The Bayesian who wishes to invoke convergence must first resolve the individuation disagreement --- which returns us to the model-comparison problem of Section 3.6.

### 3.8 What This Section Establishes

We have constructed a formal scenario in which two Bayesian agents, sharing the same prior and the same raw observations, reach opposite diagnostic conclusions because their different IBE-inspired explanatory frameworks induce different evidence individuations. In the matched 10-percentage-point prior-difference comparison of Section 3.4, the individuation effect dominates the prior effect by a factor of 3.4x, and more generally the individuation-induced component is the primary driver of the divergence in the worked case.

The Smuggling Theorem generalises the example in a narrower sense: it shows that rival evidence models applied to the same raw observations can produce systematically divergent posteriors, opposite decisions over a wide prior interval, and asymptotic separation in evidential force. In the worked case, the individuation channel contributes more to the posterior gap than prior variation does. Both agents satisfy the internal Bayesian checks applied here, and neither can be identified as "incorrect" by Bayesian standards alone. The theorem by itself establishes model divergence under rival evidence models; its philosophical use against strong compatibilism depends on the Section 2 argument that these rival evidence models are connected to the explanatory commitments at issue in the IBE-Bayesianism debate.

These are formal results about a specific class of cases --- those involving common-cause structure, where the explanatory framework determines whether observations are correlated or independent. We do not claim that every Bayesian inference exhibits the smuggling effect. The claim is restricted to the cases where the compatibilist strategy is deployed: cases where explanatory preferences (unification, common-cause reasoning, structural simplicity) are encoded in the prior. Since these are precisely the cases that the compatibilist literature highlights as successes of the Bayesian accommodation of IBE, the restriction does not weaken the force of the result against the compatibilist thesis.

A note on the relationship between the philosophical and formal arguments. Section 2 established that an explanatory framework provides *rational pressure* toward a particular individuation --- the judgment that symptoms share a common cause *supports* a correlated evidence model. The formal construction of this section assumes the stronger condition that the framework *determines* the individuation: Alice fully adopts the correlated model, Bob fully adopts the independent model. The gap between rational pressure and determination is real. An agent who maintains explicit structural uncertainty --- modelling both dependency structures with a prior over them (Section 3.6) --- has not let the framework fully determine the individuation. For such an agent, the formal divergence is attenuated. But the anti-subsumption argument does not require the strongest reading. Even rational pressure short of determination compromises the independence of the evidential check, because the agent's explanatory framework shifts the probability mass toward the individuation that supports the framework's conclusions. The formal construction demonstrates what happens when the rational pressure is followed to its endpoint; the philosophical argument shows that even partial influence along this path reduces the independent constraining role that the compatibilist thesis attributes to Bayes' theorem.

The next section argues that explicit IBE makes these explanatory commitments more transparent and available for criticism than Bayesian encoding does, rather than concealing them in a prior and evidence model whose connection is easy to miss.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.

## 4. The Transparency Asymmetry

This section argues that explicit IBE and Bayesian encoding of IBE differ in a property we call *transparency*: the structural availability of an inference's substantive commitments for external criticism. When explanatory reasoning proceeds through IBE, the commitments that drive the conclusion --- which explanatory virtues are weighted, how the evidence is parsed, what counts as "best" --- are part of the inferential output and can be challenged directly. When the same commitments are encoded in a Bayesian prior, they are compressed into a number that carries no information about the reasoning that generated it. When those commitments also constrain the evidence individuation (Section 2), a second layer of opacity is added: the likelihood function, typically treated as a "given" in Bayesian analysis, can inherit explanatory judgments that neither the agent nor her critics can easily identify. Explicit IBE does not eliminate every hidden commitment, but it makes this particular commitment more visible and therefore more criticizable.

### 4.1 What Transparency Means

We use "transparency" in a specific, structural sense. An inference procedure is transparent to the extent that its substantive commitments --- the judgments that make a difference to the conclusion --- are explicitly represented in the procedure's output or articulation in a form that permits criticism. Transparency is not introspective access: we are not asking whether an agent can report her own mental states. It is a property of the inference's *structure*. A transparent inference wears its commitments on its sleeve; an opaque one buries them in inputs that are treated as given.

The relevant question is not whether the agent *could* explain her reasoning if pressed. It is whether the inferential framework *requires* the reasoning to be articulated in a form that exposes it to challenge. A framework that demands articulation of explanatory commitments provides more purchase for criticism than one that accepts a number as input and asks no further questions.

This notion of transparency connects to a familiar theme in philosophy of science. Popper (1963, p. 36) emphasizes that scientific claims should be stated in a form open to critical discussion. The point generalises beyond theories to inferential procedures: a procedure whose commitments are hidden from criticism is less epistemically productive than one whose commitments are exposed, because hidden commitments cannot be tested, revised, or refuted. We do not need to accept Popper's falsificationism, or his rejection of IBE, to accept the narrower claim that criticisability is an epistemic virtue.

### 4.2 IBE's Transparency

When an agent reasons by inference to the best explanation, her explanatory commitments are part of the inferential output. She concludes that $H$ is the best explanation of the evidence, and in doing so she commits to:

1. **A parsing of the evidence.** The phenomena to be explained are specified as part of the inference. The agent says: "These are the facts that need explaining" --- and this specification is available for challenge. A critic can respond: "You have misdescribed the phenomena; what you call three independent facts are really three manifestations of one process."

2. **A set of explanatory virtues.** The agent appeals to specific features --- simplicity, unification, mechanism, scope --- in judging $H$ to be the "best" explanation. These appeals are part of the argument, not hidden inputs. A critic can respond: "Your notion of simplicity is the wrong one for this domain" or "You are weighting unification too heavily relative to predictive precision."

3. **A comparison class.** The agent has considered certain alternatives and judged $H$ superior. The alternatives and the basis for comparison are part of the reasoning and can be challenged: "You have not considered theory $T'$, which explains the evidence equally well without positing unobservables."

Lipton's discussion of *generation* and *selection* in IBE (2004, ch. 9, esp. pp. 148--151) makes this structural point. Both stages involve substantive commitments, and both are available for criticism because they are part of the explicit reasoning. The explanationist does not simply announce a conclusion; she presents a case that can be interrogated at every step.

This does not mean that IBE practitioners always make their commitments fully explicit, or that they never smuggle in hidden assumptions. The claim is about the *structure* of the inference, not the *practice* of any particular reasoner. IBE as a mode of inference structurally requires that the basis for the explanatory judgment be articulable, because the judgment *is* the inference. The agent who says "$H$ is the best explanation" without being able to say *why* has not performed IBE; she has made an assertion.

### 4.3 Bayesian Encoding's Opacity

When explanatory commitments are encoded in a Bayesian prior, the structural situation is different. The prior $P(H) = 0.7$ carries no information about *why* 0.7, what explanatory considerations generated it, or how those considerations interact with other aspects of the inference. A critic who disagrees has no foothold: she can offer a different number ($P(H) = 0.3$), but she cannot engage with the *reasoning* that produced the number, because the reasoning has been compressed away.

This is not merely a practical inconvenience. It is a structural feature of the Bayesian formalism. Bayes' theorem takes as input a prior probability, not an explanatory argument. The formalism does not represent explanatory structure; it represents degrees of belief. When an explanatory judgment --- "Copernicus provides a more unified explanation than Ptolemy" --- is translated into a prior probability --- "$P(H_{\text{Copernicus}}) = 0.7$" --- information is lost. The structured judgment (which appeals to unification, identifies the relevant phenomena, and specifies how the explanation works) is replaced by a single number that could have been generated by any reasoning process whatsoever, or by no reasoning process at all.

Henderson (2014, p. 699) acknowledges a version of this point when she distinguishes constraint-based compatibilism from emergent compatibilism. Her objection to constraint-based compatibilism is that it provides no "independent motivation" for using IBE to constrain priors --- the Bayesian just *does* it, without the formalism generating any reason for the constraints. Henderson's emergent compatibilism is designed to address this by showing that explanatory structure emerges from natural priors without being imposed. But as we argued in Section 2, even emergent compatibilism encodes explanatory preferences in the prior (through the choice of "natural" parameter distributions), and the emergence of explanatory structure does not make the prior's explanatory commitments transparent --- it makes them harder to see.

### 4.4 The Individuation Layer

The prior is already opaque. The prior-induced individuation (Section 2) adds a second layer of opacity that is, in some respects, worse.

In standard Bayesian practice, the likelihood function $P(D \mid H)$ is treated as relatively uncontroversial compared to the prior. Bayesians who disagree about priors often agree on likelihoods, and the Bayesian literature frequently treats the likelihood as the objective component of the inference --- the part that represents what the data say, as opposed to the prior, which represents what the agent believed before seeing the data. The phrase "letting the data speak" captures this attitude: the likelihood is where the data's voice enters the inference.

But Section 2 showed that when the prior encodes explanatory preferences about causal structure, the same explanatory framework can also constrain the individuation of the evidence, which in turn determines the likelihood. The likelihood is no longer simply the data's independent voice; across rival frameworks it can become an echo of the same explanatory commitments that shaped the prior. A Bayesian who assigns a higher prior to a unifying theory is thereby pushed toward an evidence model in which observations are correlated via a common cause (Section 2.2), which produces a different likelihood from the factored model implied by a non-unifying theory.

This contamination is less visible than the prior itself. Bayesian practitioners routinely scrutinise prior choices and conduct sensitivity analyses over alternative priors. The individuation of evidence, by contrast, is typically fixed before the analysis begins and never varied. It is part of the "model specification" that precedes Bayesian inference, and it is rarely subjected to the same critical examination as the prior. As a result, the explanatory commitments encoded in the individuation are even more hidden than those encoded in the prior.

The two layers of opacity compound each other. A critic who notices that the prior encodes an explanatory preference might demand justification for the prior. But even if the prior is defended or modified, the individuation remains fixed --- still silently reflecting the explanatory framework that generated the original prior. To fully expose the explanatory commitments encoded in the Bayesian inference, a critic would need to (a) identify the prior's explanatory basis, (b) trace the link from that basis to the induced individuation, and (c) evaluate whether the individuation is correct independently of the explanatory preference that generated it. The Bayesian formalism provides no tools for any of these steps.

#### Objection: Bayesian priors are transparent too

A sophisticated Bayesian might respond that priors are not as opaque as we have suggested. In careful Bayesian practice, the agent reports not just the prior but the reasoning behind it. Prior-elicitation protocols (O'Hagan et al. 2006) are specifically designed to make the considerations underlying a prior explicit and subject to scrutiny. Sensitivity analysis --- computing posteriors under a range of alternative priors --- is standard practice and serves precisely the function of exposing the inference's dependence on prior commitments. A careful Bayesian who reports her prior, explains its basis, and conducts sensitivity analysis is being fully transparent.

#### Response

This response has force for the prior itself, and we acknowledge that careful Bayesian practice involves more transparency about priors than the bare formalism requires. But the objection does not address the individuation layer, and it concedes an important structural point.

First, the transparency of priors in careful practice is a feature of *Bayesian statistical methodology*, not of the Bayesian formalism. The formalism takes a number as input; it does not require an explanation. That careful practitioners supply explanations is a tribute to their scientific judgment, not a feature of the framework. By contrast, IBE *structurally* requires the explanatory basis to be articulated --- the inference *is* the explanatory argument. The difference is between a framework that demands transparency and one that permits it.

Second, and more importantly, even the most careful sensitivity analysis over priors does not expose the individuation. The standard practice is to vary $P(H)$ while holding the evidence model fixed. But if the prior and the individuation are jointly determined by the same explanatory framework (Section 2), then varying the prior while holding the individuation fixed is an incomplete analysis: it explores one dimension of the explanatory commitment while leaving the other dimension unexamined. A Bayesian who reports "my posterior is 0.8 under my preferred prior and 0.6 under a sceptical prior" has not addressed the possibility that both calculations use an individuation that was determined by the same explanatory judgment that generated the preferred prior. The sensitivity analysis is conducted *within* the explanatory framework, not *across* frameworks.

### 4.5 The Causal Bayesian Response

#### Objection: Causal models make individuation transparent

A sophisticated Bayesian working in the causal modelling tradition might object that our transparency argument targets only the subjective Bayesian who represents everything through degrees of belief. Causal Bayesians represent dependency structures explicitly in directed acyclic graphs (DAGs) or structural equation models (Pearl 2000; Spirtes, Glymour, and Scheines 2000). On this view, Alice's common-cause model and Bob's independent-causes model are not hidden in their priors --- they are distinct, inspectable causal models that are separate inputs to the inference. The DAG specifying that a latent variable $Z$ generates correlated observations is a transparent, criticisable commitment, not an opaque numerical prior. The individuation decision is part of the causal model specification, which is visible and available for challenge. This response, if successful, would substantially narrow the scope of our transparency asymmetry.

#### Response

We concede the genuine force of this objection. Causal DAGs do make individuation more transparent than the bare subjective Bayesian framework. An agent who specifies a DAG in which symptoms $s_1, \ldots, s_n$ share a common cause $Z$ has made her individuation commitment explicit in a way that the agent who simply assigns $P(H) = 0.7$ has not. The DAG is inspectable, its assumptions are identifiable, and a critic can challenge the posited causal structure directly. To the extent that Bayesian inference is conducted within an explicit causal modelling framework, the first layer of opacity we identified --- the hiddenness of the individuation --- is genuinely reduced.

But this concession does not eliminate our target, for three reasons.

**First**, the DAG structure itself is a theoretical commitment that fixes the individuation --- it is not a Bayesian output. The question "Should these observations be modelled as effects of a common cause or as independent processes?" is a question about causal structure. Bayesian norms (coherence, conditionalization, the probability axioms) do not by themselves determine which DAG to adopt. Our target is the strong subsumption thesis: in open-world cases where explanatory judgment is needed to generate or fix the candidate structural family, the causal model remains an external input to the formalism.

**Second**, the causal Bayesian response sharpens the paper's scope. We argue that the individuation must be specified *before* Bayesian updating can proceed, using reasoning that is not itself the bare conditionalization step. The causal Bayesian makes this point vivid: the DAG is a separate input that must be fixed prior to computing likelihoods and posteriors. The causal modelling framework therefore narrows our target from Bayesian practice in general to the stronger claim that Bayesianism subsumes explanatory reasoning even when the relevant structural family is not yet fixed.

**Third**, the causal Bayesian response narrows the scope of the smuggling problem but does not eliminate it. When two agents share a causal model (agree on the DAG), the individuation is indeed transparent and the smuggling problem does not arise --- their disagreement, if any, is confined to priors over parameters within the shared model, which is the well-behaved case our argument does not target. But when agents disagree about causal structure --- Alice's common-cause DAG versus Bob's independent-causes DAG --- the causal Bayesian framework does not, by itself, fix which structural family should be compared independently of explanatory judgment. It offers a language for *expressing* competing causal theories and tools for ranking stipulated models, but the choice of which causal models to treat as serious contenders remains an explanatory commitment that the formalism takes as input.

The bootstrapping problem here is still serious, even if stated more carefully. An agent who lacks the explanatory knowledge to judge between competing DAGs can certainly attempt Bayesian model comparison, but doing so presupposes a prior decision about which causal models to compare and how to parameterise them. In many of the open-world cases that matter here, those modelling choices are bound up with the very theoretical dispute at issue. The causal Bayesian framework therefore makes the *locus* of the explanatory commitment more visible, but it does not make the commitment dispensable.

In sum, the causal Bayesian tradition represents an important advance in making structural commitments explicit, and it narrows the transparency asymmetry substantially. Our claim is not that causal Bayesians are simply doing IBE under another name. It is narrower: in the open-world cases targeted here, explicit causal modelling still presupposes antecedent judgment about which structural family or evidence partition to compare, so it does not by itself vindicate the strongest subsumption thesis.

### 4.6 Concession: IBE Has Its Own Hidden Commitments

We should be honest about the limits of the transparency asymmetry. IBE has structurally analogous hidden commitments that our argument does not eliminate:

1. **Virtue weighting.** When an IBE reasoner judges that $H$ is the "best" explanation, she has implicitly weighted simplicity against unification against scope against mechanism. This weighting is rarely articulated and is arguably as opaque as a Bayesian prior. The IBE practitioner says "$H$ is best" without specifying whether she weighted simplicity at 0.6 and unification at 0.4, or some other combination.

2. **The comparison class.** IBE infers to the best explanation *among those considered*. The comparison class --- which alternatives the agent happened to think of --- is rarely fully articulated and is structurally analogous to the Bayesian catch-all problem that our own research programme has identified as a major vulnerability (Kaye 2026a).

These are genuine opacity problems for IBE. We do not claim that IBE is globally transparent while Bayesianism is globally opaque. The asymmetry we identify is narrower and more specific: it concerns the *individuation* commitment in particular. In IBE, the individuation decision is part of the explanatory argument and is therefore articulable and criticisable --- the reasoner says "these symptoms share a common cause, and I treat them as one datum for that reason." In Bayesian encoding, the individuation is absorbed into the likelihood function via the prior-individuation link (Section 2), where it is invisible to the formalism's own diagnostic tools. IBE's virtue-weighting may be opaque, but its individuation is transparent. Bayesian encoding's prior may be transparent (when carefully elicited), but its individuation is hidden.

The paper's argument therefore does not rest on a general claim that "IBE is transparent and Bayesianism is opaque." It rests on the specific claim that Bayesian encoding adds an *additional layer* of opacity --- the individuation-via-prior link --- that IBE does not have, and that this additional layer is the one that (per Sections 2--3) drives the posterior divergence.

### 4.7 What This Section Establishes

We have argued that explicit IBE and Bayesian encoding of IBE differ on a specific dimension of transparency: the individuation commitment. IBE makes this commitment part of the inferential output; Bayesian encoding compresses it into the likelihood function via the prior-individuation link, where it is hidden from standard diagnostic tools including sensitivity analysis.

This asymmetry does not, by itself, show that IBE is a superior mode of inference. Both frameworks have hidden commitments, and transparency is not the only epistemic virtue. The asymmetry becomes significant in combination with the common-source dependency of Section 2 and the smuggling construction of Section 3: when the Bayesian formalism adds no independent constraint on the individuation (because the explanatory judgment determines both inputs), the additional layer of opacity is a cost with no compensating benefit. The formal machinery conceals a commitment that it does not independently constrain. This is the argument of the next section.

*A note on probabilistic measures of explanatory power.* Schupbach and Sprenger (2011) and Sprenger and Hartmann (2019) have developed Bayesian measures of explanatory power that formalise explanatory virtues within the probabilistic framework. These measures make explanatory considerations more explicit within Bayesian inference and could be seen as partially bridging the transparency gap. However, they operate on pre-individuated evidence and pre-specified likelihoods --- they measure how well a hypothesis explains evidence that has already been parsed into propositions with determinate probabilistic relationships. They do not address the prior question of how the evidence should be individuated, which is the locus of the smuggling problem. Probabilistic measures of explanatory power are thus compatible with our argument: they provide a useful tool within a fixed evidence model, but they do not determine which evidence model to use.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- O'Hagan, Anthony, Caitlin E. Buck, Alireza Daneshkhah, J. Richard Eiser, Paul H. Garthwaite, David J. Jenkinson, Jeremy E. Oakley, and Tim Rakow (2006). *Uncertain Judgements: Eliciting Experts' Probabilities*. Chichester: Wiley. DOI: [10.1002/0470033312](https://doi.org/10.1002/0470033312)
- Pearl, Judea (2000). *Causality: Models, Reasoning, and Inference*. Cambridge: Cambridge University Press.
- Popper, Karl R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul.
- Schupbach, Jonah N. and Jan Sprenger (2011). "The Logic of Explanatory Power." *Philosophy of Science* 78(1): 105--127. DOI: [10.1086/658111](https://doi.org/10.1086/658111)
- Spirtes, Peter, Clark Glymour, and Richard Scheines (2000). *Causation, Prediction, and Search* (2nd ed.). Cambridge, MA: MIT Press.
- Sprenger, Jan and Stephan Hartmann (2019). *Bayesian Philosophy of Science*. Oxford: Oxford University Press.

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

Given the Section 2 linkage claim, the defense intended to show that Bayesianism subsumes IBE instead suggests that explanatory judgment is doing more of the epistemic work than the compatibilist picture acknowledges: the explanatory framework constrains the range of reachable posteriors and predetermines the direction of the update, even though the specific data realisation still selects among outcomes within the framework. Bayes' theorem computes a genuine posterior from the specific data, but its cross-framework constraining role is diminished once the framework has shaped both prior and evidence model.

### 5.3 The Discipline Objection

The most natural Bayesian response is that conditionalization provides rational discipline even when the prior is laden with explanatory commitments. The argument runs as follows: whatever the source of the prior, conditionalization forces the agent to update in a specific, mathematically determined way. The prior fixes a starting point; the evidence moves the agent from that starting point in a direction and by an amount that are uniquely determined by Bayes' theorem. This is genuine discipline. Even if the prior encodes an explanatory preference, the posterior might diverge significantly from the prior if the evidence is sufficiently surprising. The formalism constrains the agent: she cannot simply believe whatever her explanatory framework suggests, because the data might push back.

This response would be compelling if the evidence were independent of the prior. But when the same explanatory framework shapes both prior and individuation (Section 2), the "pushback" from the data is weakened across rival frameworks. The data have been parsed in a way that is consistent with that framework. An agent whose prior favours a unifying theory individuates her evidence in a way that reflects the unifying causal structure, producing a likelihood that is favourable to the unifying theory. An agent whose prior favours separate mechanisms individuates the same raw observations in a way that reflects independence, producing a likelihood that is favourable to the separating theory. Each agent's data "push" mainly within the framework she already adopted.

The formal construction of Section 3 makes this concrete. Two agents with the same prior but different IBE-inspired explanatory frameworks process the same raw observations and reach opposite conclusions, with the posterior gap driven primarily by the individuation difference rather than the prior difference. Section 3.4 then shows that this remains true when moderate prior differences are reintroduced. The discipline of conditionalization is real in the sense that each agent conditionalizes correctly given her evidence model. But the evidence model is not given; it is determined by the same explanatory framework that produced the prior. The discipline constrains the inference *within* an explanatory framework but provides no constraint *across* frameworks. An agent who has chosen her explanatory framework has already determined her posterior up to the noise introduced by the specific data realisation; conditionalization merely computes the result.

To put it differently: conditionalization disciplines the *updating rule*, not the *inputs to the update*. When both inputs (prior and individuation-determined likelihood) are functions of the same explanatory judgment, an analogy may help. Conditionalization is like insisting that a calculator performs arithmetic correctly while the user chooses which numbers to enter. The analogy is imperfect --- the data *do* select among possible outcomes within a framework, so the "user" cannot dictate an arbitrary answer. But the analogy captures the key asymmetry: the calculator's arithmetic is impeccable, yet the range of reachable answers is constrained by the user's input choices. When those input choices are themselves shaped by the same explanatory commitment, the calculator's discipline is formal rather than substantive across rival framings.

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

### 5.5 Objective Bayesianism and Maximum Entropy

#### Objection: Objective priors avoid the smuggling problem

A Bayesian in the tradition of Jaynes (2003) might respond that the smuggling problem arises from *subjective* prior-setting, where the agent's explanatory preferences colour her probability assignments. Objective Bayesianism avoids this by using maximum-entropy priors: given a set of known constraints (expected values, symmetries, or other testable information), the maximum-entropy distribution is the uniquely determined prior that is maximally non-committal beyond those constraints. On this view, the prior is not encoding explanatory preferences at all --- it is encoding *constraints* in the most impartial way possible. If the prior is not laden with explanatory commitments, the prior-individuation link of Section 2 does not engage, and the smuggling problem does not arise.

#### Response

Maximum-entropy priors are indeed less vulnerable to the smuggling problem than explicitly IBE-laden priors, and we acknowledge this as a genuine narrowing of our target. But the escape is incomplete, for two reasons.

First, the maximum-entropy formulation requires specifying the *constraint set*: which measurable quantities to treat as known, which moments or expectations to hold fixed, and which variable space to define the entropy over. In the open-world cases at issue, this specification is itself a structural judgment about the domain. An agent choosing whether to include a correlation constraint between symptoms (because she believes they share a common cause) or to omit it (because she believes they are independent) is making precisely the kind of explanatory judgment that Section 2 identified as linking prior-setting to individuation. The constraint set determines the max-entropy prior, and the same causal-structural understanding that shapes the constraint set also bears on how observations should be individuated. Jaynes (2003, ch. 11) himself emphasised that the choice of "testable information" to include in the max-entropy formulation is a substantive judgment, not a mechanical procedure.

Second, a Jaynesian might respond that maximum entropy applies not only to the prior over hypotheses but to the *full joint distribution* over hypotheses and data, deriving the likelihood from the same principle. On this view, $P(D \mid H)$ is not a separate input but a consequence of applying max-entropy to the joint distribution subject to all testable constraints. This is a stronger position than our initial framing suggests, and we should engage with it directly. The response is that deriving the likelihood from max-entropy over the joint distribution still requires specifying which constraints govern the joint --- including whether observations are correlated or independent given the hypothesis. In the open-world cases at issue, whether the symptoms exhibit a common-cause dependency structure is precisely the question under investigation; it is not settled by background testable information independently of the theoretical dispute. A Jaynesian might argue that correlation structure is itself empirically testable, but in the cases that matter here --- where the correct causal model is part of what is being established --- the test requires the very theoretical framework at issue. The max-entropy program over the full joint distribution is therefore subject to the same individuation question at the level of constraint-set specification, even if it resolves the question for the prior alone.

The objective Bayesian response therefore narrows the smuggling problem by removing one channel (the prior is no longer laden with explanatory preferences) but leaves the other channel (the individuation-determined likelihood) intact. In cases where the evidence model is settled by the constraint set or by background knowledge that is independent of the hypotheses at issue, the narrowing may be complete. But in the open-world cases targeted here --- where the correct dependency structure is part of what is being investigated --- the individuation channel remains, and maximum entropy alone does not close it.

A related defense appeals to universal priors: a Solomonoff-style prior assigns nonzero weight to every computable evidence model, potentially resolving the individuation problem by marginalising over all dependency structures. This defense faces the same structural issue as the model-comparison response of Section 3.6: it concedes that the individuation must be inferred rather than given, and the universal prior itself depends on the choice of reference machine --- a structural commitment that reintroduces prior-dependence at the meta-level. The defense also faces well-known limitations (uncomputability, sensitivity to the reference machine) that make it a theoretical possibility rather than an implementable resolution. We note the defense for completeness but do not treat it as a serious challenge to the argument.

### 5.6 The "That's the Point" Response

A final Bayesian response deserves consideration. The Bayesian might say: "Of course the prior does a lot of work. That is the *point* of Bayesian epistemology. The framework provides a principled way to combine prior beliefs with evidence. If the prior encodes explanatory preferences, and the posterior reflects those preferences, that is exactly what the framework is designed to do. You are describing a feature, not a bug."

This response has a grain of truth. Bayesian epistemology is designed to combine prior beliefs with evidence, and it does so. The question is whether the combination is *genuinely informative* --- whether the posterior tells you something that neither the prior nor the evidence alone could tell you.

In the standard picture, the answer is yes. The prior encodes what you believed; the evidence tells you something new; the posterior is a principled combination that reflects both. The posterior is informative because it combines two independent sources of information.

When the same explanatory framework constrains the individuation, the answer is qualified. The "two sources" are not independent: the framework shaped the evidence model, so the likelihood is partially a reflection of the same commitments that shaped the prior. Bayes' theorem still performs a valid and non-trivial computation --- different data realisations (which symptoms are present, which are absent) produce different posteriors even within the same explanatory framework, and this computation is genuinely informative about the specific evidential situation. But the *direction* and much of the *magnitude* of the update are predetermined by the explanatory framework that generated both the prior and the individuation. The framework constrains the posterior to a region that the explanatory judgment already identified as plausible, and the data selects a specific point within that region. The independent contribution of the Bayesian machinery is reduced from "combining two independent sources" to "computing a specific consequence of a single source."

This is the inversion of the defense. The Bayesian says: "The prior can encode everything, and Bayes' theorem handles the rest." We respond: "When the explanatory framework encoded in the prior also fixes the individuation --- including, via the mechanism of Section 2, the causal structure that shapes the likelihood --- then 'the rest' is less than it appears. Bayes' theorem computes a specific posterior from specific data, which is non-trivial, but the explanatory judgment has already constrained which posteriors are reachable. The independent epistemic contribution of the formal machinery is diminished in proportion to that framework's grip on the evidence model."

The strongest compatibilist thesis was that Bayesianism *subsumes* IBE: explanatory inference is a special case of Bayesian inference, properly understood. The smuggling argument inverts this in the target class of cases: when evidence individuation is hypothesis-dependent, Bayesian inference with IBE-inspired inputs looks less like a framework that subsumes explanation and more like a framework that records the consequences of prior explanatory choices. The formal machinery is still doing real within-framework work, but the independent cross-framework contribution is smaller than the compatibilist intended.

### 5.7 Does This Critique Prove Too Much?

A natural worry about any critique of Bayesianism is that it may prove too much: if the argument applies equally to all epistemologies, it is a critique of epistemology in general rather than of Bayesianism specifically, and it loses its force as an anti-subsumption argument.

We take this worry seriously. Theory-ladenness of observation is a well-known general problem (Duhem, Kuhn, and others have argued that theoretical commitments shape what counts as evidence). If our argument were simply "theoretical commitments shape evidence," it would apply to IBE, Critical Rationalism, reliabilism, and every other epistemological framework. That would be an interesting observation about epistemology, but not a reason to reject the specific compatibilist claim that Bayesianism subsumes IBE.

Our argument is not the general theory-ladenness claim. It targets a *specific mechanism* that arises from the compatibilist strategy: when explanatory preferences are encoded in Bayesian inputs, the same preferences can constrain both the prior and the individuation, and the formal machinery of Bayes' theorem --- which was supposed to provide independent empirical discipline --- recombines inputs that were jointly shaped by a single explanatory source. The common-source dependency (Section 2.4) is not a feature of epistemology in general; it is a feature of the *specific claim* that Bayesian conditionalization with IBE-laden priors captures explanatory inference.

IBE does not face this particular problem because it does not claim to provide a formal apparatus that independently constrains explanatory inference. IBE *is* explanatory inference. If an IBE reasoner's evidence parsing reflects her explanatory framework, that is part of the inference, visible and criticisable (Section 4). There is no formal step that is supposed to be providing independent discipline and fails to do so. The critique targets the gap between what the compatibilist claims Bayes' theorem contributes (independent empirical constraint) and what it actually contributes once explanatory preferences shape both inputs (formal recombination of jointly determined quantities).

Similarly, Critical Rationalism (Popper 1963) does not claim that its inferential machinery provides independent probabilistic discipline over theory choice; it proposes that theories are tested by attempted refutation. Whether theory-ladenness affects refutation is a genuine question for that framework, but it is a *different* question from the one this paper addresses.

We should note that the individuation problem does affect likelihoodism and any other framework that takes evidence as a fixed input to a formal inference. A likelihoodist who computes likelihood ratios faces the same question of how to individuate the evidence, and different individuations will produce different likelihood ratios. This is a genuine vulnerability for those frameworks. But it is not the vulnerability this paper targets: likelihoodism does not claim to *subsume* IBE, so the anti-subsumption conclusion is unaffected. The individuation problem is a broader issue for formal epistemology; the smuggling problem --- the specific common-source dependency through which IBE-laden priors also shape the evidence model --- is the paper's distinctive contribution.

The critique therefore does not prove too much. It targets a specific structural feature of the compatibilist strategy --- the encoding of explanatory preferences in Bayesian inputs and the consequent common-source dependency through the formalism --- that is not shared by frameworks that do not claim to subsume explanatory reasoning via conditionalization.

### 5.8 What This Section Establishes

We have argued that the "prior encodes everything" defense, when applied in contexts where evidence individuation is hypothesis-dependent, inverts from a strength to a weakness. The more the prior encodes --- particularly explanatory preferences about causal structure --- the more the same explanatory framework constrains the individuation, and the less the formal machinery of Bayes' theorem contributes independently. Conditionalization provides discipline over the updating rule but not over the inputs, and when both inputs (prior and individuation-determined likelihood) are functions of the same explanatory judgment, the discipline is formal rather than substantive. Henderson's emergent compatibilism does not escape this problem; it conceals it behind the language of naturalness.

This conclusion is limited in scope. We are not arguing that priors are always uninformative, or that Bayesian inference is always vacuous. In cases where the evidence is genuinely pre-individuated --- where the individuation is determined by features of the domain that are independent of the hypotheses under consideration --- the standard picture holds: the prior encodes one source of information, the evidence provides another, and Bayes' theorem combines them informatively. Our argument applies specifically to cases where the compatibilist strategy is deployed: where the prior encodes explanatory preferences about the causal or structural features of the domain, and those preferences constrain the individuation. These are, as we noted in Section 2.5, precisely the cases that are central to the IBE-Bayesianism debate.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Jaynes, Edwin T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- Popper, Karl R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul.
- van Fraassen, Bas C. (1989). *Laws and Symmetry*. Oxford: Oxford University Press.
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)

## 6. Connections and Implications

This section connects the smuggling argument to the broader research programme and draws out its implications for the philosophy of science. We show that the smuggling problem, combined with the catch-all collapse (Kaye 2026a) and evidence individuation (Kaye 2026b), reveals that all three inputs to Bayesian inference in certain open-world settings --- the hypothesis space, the evidence, and the connection between them --- are underdetermined by explanatory judgments that the framework cannot produce. We then argue that strong subsumption theses (Bayesianism fully subsumes IBE) fail in the class of cases where explanatory commitments help fix the evidence model, and we state carefully what this does and does not show.

### 6.1 Three Inputs, Three Underdeterminations

Bayes' theorem requires three categories of input: a hypothesis space, an evidence specification, and the probabilistic connections between them. The three papers in this research programme have shown that each is underdetermined in open-world scientific reasoning. The catch-all collapse (Kaye 2026a, Section 3) showed that the hypothesis space includes a catch-all whose likelihood is a free parameter, producing posterior ranges from 22% to 59% and a 75-percentage-point gap under sequential updating. The evidence individuation problem (Kaye 2026b) showed that how observations are parsed into evidence items is a substantive judgment, with rival individuations diverging by more than 95 percentage points undetectably. The present paper has shown that the prior and the individuation are not independently determined in the target compatibilist cases, creating a common-source dependency that diminishes the cross-framework constraining role of Bayes' theorem.

These underdeterminations are not redundant --- they concern the *completeness* of the hypothesis space, the *identity* of the evidence, and the *independence* of the probabilistic connections, respectively --- but they compound each other. In the open-world cases studied here, the framework's standard internal diagnostics do not by themselves resolve any of the three.

### 6.2 Connection to Winner Reversal

The winner-reversal phenomenon (Kaye 2026c, Section 3) showed that expanding the hypothesis space can reverse the ranking of existing hypotheses, even when the new hypothesis itself does not win. The smuggling problem suggests a possible additional mechanism: when introducing a new hypothesis alters the agent's explanatory framework, the resulting individuation change can affect the likelihoods of *all* hypotheses, not just the new one. An agent who adds a unifying hypothesis may both redistribute prior mass and shift to a correlated evidence model, potentially reversing the ranking of original hypotheses through likelihood changes alone --- even under symmetric prior redistribution. We flag this as a speculative extension, not a theorem established here.

### 6.3 The Subsumption Thesis in Open-World Reasoning

The compatibilist literature has moved toward the view that Bayesianism can accommodate IBE, a position developed by Lipton (2004), Weisberg (2009), and Henderson (2014). As noted in Section 1.4, these authors frame the accommodation in different terms --- "locating IBE within" Bayesianism (Weisberg), IBE and Bayesianism "capturing substantially similar epistemic considerations" (Henderson) --- rather than using the word "subsumption." We target the natural reading of these claims: that once explanatory preferences are encoded in Bayesian inputs, the formal machinery provides the epistemic work, and nothing essential is lost. This "strong subsumption thesis" may be bolder than any single interlocutor's published position; if so, our argument shows where the line is, which is itself useful for the debate. The thesis, as we characterise it, claims that explanatory inference is fully captured by Bayesian conditionalization with appropriate priors: anything IBE can do, Bayesianism can do, and Bayesianism also provides the formal precision and self-consistency guarantees that IBE lacks.

The smuggling argument does not refute this thesis in its weakest form. In closed-world settings --- where the hypothesis space is genuinely exhaustive and the evidence is pre-individuated --- the subsumption may hold. The Bayesian can encode explanatory preferences in the prior, conditionalize on pre-parsed evidence, and produce posteriors that track explanatory structure. Nothing in our argument challenges this.

But the subsumption thesis is typically advanced as a claim about scientific reasoning in general, not just about reasoning within well-specified models. Henderson (2014, p. 712) argues that IBE and Bayesianism "capture substantially similar epistemic considerations"; Weisberg (2009, p. 136) proposes locating IBE within "the powerful and well-studied formal framework" of Bayesianism. These are claims about the general relationship between the two modes of inference, not claims restricted to closed-world settings.

In the open-world settings of interest here, the strong subsumption thesis fails. The smuggling argument shows that Bayesian encoding of IBE does not preserve the content of the explanatory inference once explanatory commitments help fix the evidence model. When explanatory commitments are translated into priors, information is lost (Section 4): the structured judgment about which theory provides the best explanation, why, and how the evidence should be parsed is compressed into a number. When the same explanatory framework also constrains the individuation, the formal machinery no longer supplies an independent cross-framework constraint (Section 5): the posterior is a function of the explanatory judgment twice over, and Bayes' theorem mainly computes consequences internal to a framework whose evidential structure has already been fixed. The subsumption of IBE into Bayesianism is therefore not a neutral embedding that preserves content; it is a lossy compression that conceals commitments and weakens the independence of the evidential check in the target class of cases where explanatory commitments help fix the evidence model.

This does not mean that IBE should replace Bayesianism. IBE has its own well-known difficulties --- the underdetermination of explanatory virtues, the lack of formal precision, the problem of choosing among competing explanations. Our claim is narrower: the specific thesis that Bayesianism *subsumes* IBE fails in the class of open-world cases where evidence individuation is not independent of explanatory commitments.

### 6.4 What This Does Not Show

We conclude by stating carefully what this paper's argument does not establish.

**Not an argument that IBE is correct.** We have shown that Bayesian encoding of IBE is lossy and circular, but this does not vindicate IBE as a mode of inference. IBE may have its own fatal problems. Our argument is about the *relationship* between two frameworks, not a verdict on either.

**Not an argument that Bayesianism is useless.** The catch-all collapse (Paper 1), the evidence individuation problem (Paper 2), and the smuggling theorem (this paper) concern Bayesianism *as a general epistemology of science*. They do not concern Bayesianism as a statistical tool for inference within well-specified models. Model comparison, parameter estimation, prediction, and decision-making under uncertainty all remain domains where Bayesian methods are powerful and well-justified. The critique is about foundations, not about practice.

**Not undermined by the pragmatic track record of Bayesian methods.** A natural response to foundational critiques is to point to Bayesian methods' practical success: spam filters, medical diagnosis systems, and machine-learning models that work. This response has genuine force, but it does not address our argument. The practical successes typically occur in *closed-world* settings where the hypothesis space is well-specified and the evidence model is fixed by domain expertise or calibration data --- precisely the settings where our critique does not apply (Section 5.8). In those settings, Bayesian inference is a powerful computational tool, and its track record is well-earned. Our argument targets the *epistemological* claim that Bayesianism subsumes explanatory reasoning in open-world scientific contexts. The practical success of Bayesian statistics within well-specified models is fully compatible with the claim that Bayesian epistemology cannot fully capture the role of explanatory judgment in fixing those models.

**Not an argument that the problems are insoluble.** We have shown that the current compatibilist positions (constraint-based and emergent) do not handle hypothesis-dependent evidence individuation. It remains possible that a future version of the compatibilist thesis could address this problem --- perhaps by requiring that individuation be specified independently of the prior and subjected to its own justificatory standards. We have identified the problem; we have not shown it is unfixable.

**Not an argument from ignorance.** Our argument does not depend on the Bayesian being ignorant of the individuation problem. Even a Bayesian who is fully aware that her prior influences her individuation faces the common-source dependency: awareness does not break the link between explanatory commitments and evidence structure. The dependency is structural, not psychological.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Kaye, Max (2026a). "The Catch-All Collapse: How Unconceived Alternatives Undermine Bayesian Confirmation." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)

## 7. Conclusion

The debate over whether Bayesianism can accommodate inference to the best explanation has been conducted, for three decades, under a shared assumption: that the evidence $D$ in Bayes' theorem is pre-individuated --- its identity fixed before the question of IBE arises. This paper has shown what happens when the assumption is removed.

### 7.1 What Was Established

When evidence individuation is hypothesis-dependent --- when the correct parsing of observations into evidence items depends on the same theoretical commitments at stake in the inference --- the standard compatibilist strategy of encoding IBE preferences in the prior creates a common-source dependency. In the target cases, the explanatory framework that generates the prior also constrains the individuation, the individuation determines the likelihood, and the likelihood shapes the posterior. Bayes' theorem receives core probabilistic inputs that were jointly constrained by a single explanatory judgment, and its output is correspondingly shaped by that judgment. The formal machinery of conditionalization still computes genuine updates within a fixed framework, but it does not supply an independent cross-framework empirical check when the framework itself heavily constrains the evidence model.

The argument proceeded through five steps. Section 1 identified the shared assumption of pre-individuated evidence in the IBE-Bayesianism literature, from van Fraassen's (1989) incompatibilism through Lipton's (2004) and Weisberg's (2009) constraint-based compatibilism to Henderson's (2014) emergent compatibilism. Section 2 established the mechanism by which explanatory commitments can jointly constrain prior-setting and evidence individuation in the target class of cases, using Henderson's Copernicus/Ptolemy example to illustrate the link. Section 3 constructed a formal scenario demonstrating that two IBE-inspired Bayesian agents, processing the same raw data under the same prior, reach opposite conclusions because their different explanatory frameworks induce different individuations --- and that neither violates any Bayesian norm. It then showed that moderate prior differences do less work than the individuation difference in the worked case. Section 4 argued that explicit IBE makes these commitments more transparent and criticizable, while Bayesian encoding conceals them. Section 5 showed that the "prior encodes everything" defense inverts: the more the prior encodes, the less independent work the formal machinery can do across rival explanatory frameworks.

Each step was qualified to reflect its actual scope. The prior-individuation link (Section 2) was shown for the class of explanatory preferences --- unification, common causes, structural simplicity --- that are central to the IBE-Bayesianism debate, not for all prior assignments. The transparency asymmetry (Section 4) is a structural property of the two frameworks, not a claim about individual practitioners. The inversion of the defense (Section 5) applies to cases where the compatibilist strategy is deployed, not to all Bayesian inference.

### 7.2 What Remains Open

Several questions are left open by this paper.

**Whether the smuggling problem is fixable.** We have shown that the current compatibilist positions do not handle hypothesis-dependent evidence individuation. It remains possible that a modified compatibilism could address the problem --- perhaps by requiring that individuation be justified independently of the prior, or by developing formal tools for sensitivity analysis across individuations rather than just across priors. We have identified the structural gap; we have not shown it is permanently unfillable.

**The formal construction without Section 3.** This paper's argument is primarily philosophical, relying on the prior-individuation link (Section 2) and the transparency and inversion arguments (Sections 4--5). The formal construction of Section 3 provides quantitative illustration, but the philosophical argument stands independently. Whether the formal construction can be strengthened --- for example, by providing tighter bounds on the individuation-induced component of the posterior gap, or by extending the construction to continuous hypothesis spaces --- is a technical question we leave for future work.

**The scope of the prior-individuation link.** We argued that explanatory preferences about causal structure can also constrain individuation in the target cases. Whether the link extends to other types of explanatory preferences --- mechanism, analogy, fertility --- is an open question. The link is clearest for unification and common-cause reasoning, which are the focus of the IBE-Bayesianism literature, but its full scope remains to be explored.

**Henderson's emergent compatibilism.** Section 5.4 argued that emergent compatibilism does not escape the smuggling problem because "natural" priors still encode explanatory commitments. A full assessment of emergent compatibilism would require engaging with the technical details of Henderson's marginal likelihood argument in greater depth than space permits here, particularly the question of whether there exists a genuinely theory-neutral choice of parameter prior that avoids the prior-individuation link. We conjecture that no such choice exists in cases involving competing causal structures, but this remains to be demonstrated.

### 7.3 The Paper's Contribution

This paper contributes to the IBE-Bayesianism debate by identifying a previously unrecognised consequence of a previously unexamined assumption. The consequence is the smuggling problem: Bayesian encoding of IBE preferences creates a common-source dependency through the prior-individuation link, substantially reducing Bayes' theorem's independent constraining role across rival explanatory frameworks. The assumption is pre-individuated evidence: that the identity of $D$ is settled before the question of IBE arises.

Neither the consequence nor the assumption was accessible to the existing debate. The consequence requires the prior-individuation link, which depends on the hypothesis-dependence of evidence individuation established in Kaye (2026b). The assumption was shared by all participants and visible only once the evidence individuation problem was formalised.

The paper's conclusion is not that IBE is superior to Bayesianism, or that Bayesianism should be abandoned. It is that the strong thesis of subsumption --- that Bayesianism can fully capture explanatory inference by encoding IBE preferences in the prior --- fails in the open-world cases examined here, where explanatory commitments help fix the evidence model. The encoding conceals commitments that explicit IBE makes more transparent, and the formal machinery does not provide an independent check strong enough to restore subsumption once the explanatory framework also fixes the evidence model. This is a claim about the relationship between two inferential frameworks, and it invites a response from compatibilists that takes evidence individuation seriously --- a response that, to our knowledge, has not yet been offered.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- van Fraassen, Bas C. (1989). *Laws and Symmetry*. Oxford: Oxford University Press.
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)
