# Bayesian Reviewer Report: "The Smuggling Theorem"

**Reviewer stance:** Adversarial collaborator steelmanning the strongest Bayesian/compatibilist positions.
**Target audiences:** LessWrong rationalists; Critical Fallibilism readers; professional epistemologists.
**Date:** 2026-04-03

---

## Overall Assessment

This is a well-structured, carefully qualified paper that identifies a genuine and previously unexamined structural issue in the IBE-Bayesianism compatibility debate. The core insight --- that encoding explanatory preferences in the prior simultaneously determines evidence individuation, creating a double determination --- is novel and philosophically significant. The formal construction is sound and the numerical claims are verified.

However, the paper has several vulnerabilities that a sophisticated Bayesian (Henderson, Howson, Sprenger, or a LessWrong-style rationalist) could exploit. Some of these are presentation issues; others are substantive gaps that need addressing before the argument can withstand the strongest counterattacks. The most serious concern is that the transparency asymmetry of Section 4 is not genuinely asymmetric --- IBE has structurally analogous hidden commitments that the paper does not acknowledge.

**Verdict:** Strong draft with 2 critical issues, 5 moderate issues, and 4 minor issues. The core argument (Sections 2--3) is the paper's real strength. Sections 4--5 need the most work.

---

## Review of Section 1 (Introduction)

### Summary
Sets up the three-position landscape (incompatibilism, constraint-based compatibilism, emergent compatibilism), identifies the shared assumption of pre-individuated evidence, and previews the smuggling argument.

### Issues Found

#### [MODERATE] Henderson's emergent compatibilism is characterised accurately but incompletely

- **Problem:** The paper correctly presents Henderson's marginal likelihood argument and the Copernicus/Ptolemy example. However, it omits a key feature of Henderson's position: she explicitly argues that emergent compatibilism avoids the objection that explanatory considerations are "imposed from outside" (Henderson 2014, pp. 699--700). Henderson's point is that the Bayesian need not *decide* to encode IBE --- it falls out of principled probability assignments. The paper's later argument (Section 5.4) that emergent compatibilism is "more vulnerable" to smuggling than constraint-based compatibilism needs to engage with this feature more carefully. Henderson would likely respond: "My Bayesian is not encoding IBE at all; she is just doing probability theory with natural priors, and the explanatory structure is a *consequence*, not an input. Your smuggling argument requires the explanatory judgment to be an *input* that determines the prior, but in my framework it is an *output*."
- **Best Bayesian response:** Henderson would distinguish between (a) using IBE to *set* the prior (constraint-based) and (b) the prior *producing* IBE-like results as a byproduct (emergent). The smuggling argument targets (a) but claims to also hit (b). Henderson would deny this: in (b), there is no "explanatory judgment" upstream that determines both the prior and the individuation. There is only a prior chosen on independent grounds (e.g., maximum entropy, symmetry, reference priors), and the explanatory structure emerges downstream.
- **Suggestion:** Section 5.4 should directly address the response: "Even in emergent compatibilism, the choice of 'natural' prior is not theory-free. The decision to spread probability uniformly over one parameterisation rather than another *is* an explanatory commitment about the theory's structure." The paper gestures at this but needs to make it sharper. Provide a concrete example where two different "natural" parameterisations of the same theory yield different individuations.

#### [MINOR] The scope disclaimer in Section 1.4 is good but could be stronger

- **Problem:** The paper says it is not arguing that IBE is correct or Bayesianism useless. This is the right move, but a LessWrong reader will still suspect a hidden agenda. The disclaimer would be more credible if it acknowledged a specific case where Bayesian encoding of IBE works well (i.e., where evidence *is* pre-individuated).
- **Suggestion:** Add one sentence giving a concrete positive example: "In cases where the individuation is determined by the experimental design rather than the theory --- randomised controlled trials with pre-registered outcome measures, for instance --- the standard compatibilist picture holds without modification."

### Strengths
- Excellent literature coverage; the three-position taxonomy is fair and well-sourced.
- The "shared assumption" identification is genuinely novel. I am not aware of any prior author who has explicitly noted that all three positions assume pre-individuated evidence.
- Citations are precise with page numbers throughout.

---

## Review of Section 2 (The Prior-Individuation Link)

### Summary
Argues that explanatory preferences (unification, common causes) simultaneously determine both the prior and the evidence individuation, creating a "double circularity." Uses Henderson's Copernicus/Ptolemy example to illustrate.

### Issues Found

#### [CRITICAL] The prior-individuation link is asserted more than demonstrated for the emergent case

- **Problem:** The argument is convincing for constraint-based compatibilism, where the agent explicitly encodes explanatory preferences. For emergent compatibilism, the link is more tenuous. The paper claims (Section 2.2) that "the same judgment that favours $H_{\text{unify}}$ also determines the individuation." But in Henderson's framework, the agent does not make a judgment favouring $H_{\text{unify}}$ --- she assigns a broad prior over the parameter space, and the Bayesian likelihood does the work. The agent's "explanatory framework" is not a separate input; it is constituted by her probabilistic model. The paper needs to show that the probabilistic model (the specific choice of likelihood function and parameter prior) *entails* a particular individuation, not just that an agent who *believes* in unification will *choose* a particular individuation.
- **Best Bayesian response:** "You are confusing two things: (1) the agent's explanatory beliefs, which are informal and pre-formal, and (2) the agent's probabilistic model, which is the formal object that enters Bayes' theorem. In careful Bayesian practice, the probabilistic model is justified on its own terms --- by goodness of fit, by cross-validation, by predictive accuracy --- not by appeal to explanatory virtues. The model *implies* a dependency structure (and hence an individuation), but the model was not chosen *because of* an explanatory preference; it was chosen because it fits the data. The double circularity requires the prior and the individuation to trace back to the same *explanatory* source. If they trace back to the same *empirical* source (the data), there is no circularity."
- **Suggestion:** This is the strongest Bayesian counter to the entire paper. The paper needs a direct response. I suggest adding to Section 2.4 a paragraph along these lines: "The Bayesian who selects her model by goodness of fit faces a bootstrapping problem: the 'fit' of a model depends on how the data are individuated, and the individuation depends on the model. The agent cannot evaluate fit without first committing to a model that specifies the dependency structure, and that commitment is the explanatory judgment we are identifying. The empirical defence pushes the circularity back one step but does not eliminate it." This connects to the regress argument in Section 3.6 (the response to the "correct evidence model can be determined empirically" objection), but it needs to be made here in Section 2 where the link is first established.

#### [MODERATE] The Copernicus/Ptolemy illustration (Section 2.3) may overstate the individuation difference

- **Problem:** The paper claims that under Copernicus, cross-planet observations are "correlated via the shared heliocentric mechanism," while under Ptolemy they are "more independent." This is qualitatively right but quantitatively unclear. Even under Ptolemy, the planets share a common framework (uniform circular motion, nested spheres, the deferent-epicycle machinery). The observations are not *fully* independent under Ptolemy; they are modestly correlated through the shared geometric framework. The paper presents the contrast as sharper than it may be.
- **Best Bayesian response:** "The Ptolemaic and Copernican models differ in *degree* of correlation, not in *kind*. Both models imply some cross-planet dependence; the Copernican model just implies more. Your binary contrast (joint vs. factored likelihood) exaggerates the difference. In reality, both likelihoods would be somewhere between fully joint and fully factored."
- **Suggestion:** Acknowledge this explicitly: "The Copernican/Ptolemaic contrast is illustrative rather than exact. Both theories imply some cross-planet dependence; the difference is in degree. The formal construction of Section 3 isolates the extreme case (fully correlated vs. fully independent) to demonstrate the maximum possible effect. Real-world cases will typically involve intermediate dependency structures, but the qualitative point --- that different explanatory frameworks imply different dependency structures and hence different likelihoods --- holds across the spectrum."

#### [MODERATE] The "background knowledge" objection and response (Section 2.4) needs strengthening

- **Problem:** The paper raises the objection that background knowledge, not the prior, mediates both the prior and the individuation. The response --- "this concedes the essential point" --- is too quick. A Bayesian would press further: "Background knowledge is *supposed* to inform both the prior and the model. That is a feature of rational inference, not a bug. When my background knowledge tells me that symptoms share a common cause, I should both (a) assign higher prior to the common-cause disease and (b) model the symptoms as correlated. These are not two separate effects of a single 'explanatory judgment'; they are two separate and independently justified consequences of knowing something about the domain. The 'double circularity' is really just 'using your knowledge consistently.'"
- **Best Bayesian response:** The Bayesian would invoke the distinction between *using knowledge consistently* and *double-counting*. The paper claims the latter, but the Bayesian will say it is the former. Consistent use of background knowledge is a virtue, not a vice. The posterior is supposed to reflect everything the agent knows, including knowledge about causal structure.
- **Suggestion:** The response needs to distinguish *two types* of consistent knowledge use: (A) knowledge that constrains both the prior and the likelihood *independently* (e.g., knowing that a coin is fair constrains both the prior on heads and the likelihood of observed sequences, but the prior on heads and the likelihood of sequences are independently determined by the fairness knowledge); and (B) knowledge that *jointly determines* the prior and the likelihood in a way that makes them non-independent (e.g., knowing that symptoms share a common cause determines both the prior on disease and the correlation structure of the evidence, and the two effects compound rather than independently constrain). The paper's argument is that IBE-inspired priors produce case (B), not case (A). Making this distinction explicit would significantly strengthen the argument.

### Strengths
- The formal presentation of the common-cause vs. independent-cause models is clean and correct.
- The paper correctly identifies that the link holds specifically for causal-structural explanatory preferences, and does not overextend the claim.
- The acknowledgment that "not every prior assignment entails a unique individuation" is an important qualification that adds credibility.

---

## Review of Section 3 (The Smuggling Theorem)

### Summary
Constructs a formal scenario (Alice the unifier vs. Bob the splitter) with same prior, same raw data, opposite conclusions. Proves the Smuggling Theorem showing the posterior is a free parameter controlled by the explanatory framework.

### Issues Found

#### [MODERATE] The construction is clean but the "same prior" framing is potentially misleading

- **Problem:** Alice and Bob share the same prior $P(D) = 0.20$, but they have *different probabilistic models* (different likelihood functions). In standard Bayesian terminology, they are doing inference under different models. The Bayesian response is: "Of course different models give different posteriors. That is not smuggling; that is model selection. The right Bayesian approach is to put a prior over models (Alice's correlated model vs. Bob's independent model) and let the data adjudicate." The paper addresses this objection in Section 3.6, but the address is incomplete.
- **Best Bayesian response:** "Your Alice and Bob are not two agents doing the same inference differently; they are two agents with different models. Bayesian model selection --- computing the Bayes factor between the two models --- is the standard tool for resolving such disagreements. You claim (Section 3.6) that model selection introduces a regress, but this is not obvious: at some level, the dependency structure is empirically testable. Alice's model predicts specific correlations among symptoms; Bob's model predicts independence. These predictions are empirically distinguishable. The fact that both agents pass self-consistency checks does not mean the models cannot be distinguished; it means that *internal* consistency is not *external* validity. Bayesians have always known this."
- **Suggestion:** The paper should concede more explicitly that Bayesian model selection can in principle resolve Alice-vs.-Bob disagreements when the dependency structure is empirically testable. The smuggling argument's force comes from cases where *it is not empirically testable* --- where the dependency structure is part of the theoretical content at issue. Emphasise that the construction is designed to illustrate the structural problem, not to claim that all Alice/Bob disagreements are permanently irresolvable. The paper already gestures at this in Section 3.6 ("many cases of scientific interest involve dependency structures that cannot be resolved empirically without the very theoretical advance at issue"), but this qualification should be more prominent, perhaps in Section 3.1 itself.

#### [MINOR] The "free parameter" language in Part (iii) of the theorem is slightly too strong

- **Problem:** Part (iii) says "the posterior is a free parameter controlled by the explanatory framework, not constrained by the data." But the posterior *is* constrained by the data in the following sense: given a fixed individuation and a fixed prior, the posterior is uniquely determined by the data. The "free parameter" characterisation is about the freedom to choose the individuation, not about freedom within a fixed model. The language could be read as claiming that data have no evidential force whatsoever, which is not the paper's actual claim.
- **Suggestion:** Rephrase: "The posterior is not uniquely constrained by the data and the prior; the explanatory framework introduces an additional degree of freedom --- the individuation --- that can shift the posterior across nearly the full range $(0, 1)$." This is more precise and harder to dismiss.

#### [MINOR] The 3.4x factor comparison could be challenged

- **Problem:** The paper compares the individuation-only gap (51.7 pp) to the prior-only gap (15.4 pp using Alice's individuation) and reports a ratio of 3.4x. But the prior-only gap depends on how much the priors differ. The paper uses a 10-percentage-point prior difference (0.15 vs. 0.25). A Bayesian could use a larger prior difference to narrow the ratio. With priors of 0.01 vs. 0.50 (a 49-pp difference), the prior-only gap under Alice's individuation would be larger.
- **Suggestion:** Acknowledge that the 3.4x factor depends on the assumed prior difference, and note that for *any* fixed prior difference, the individuation effect grows without bound as $n$ increases (Alice's LR saturates while Bob's diverges). The asymptotic dominance of the individuation effect is the real result; the 3.4x is just the $n=5$ instantiation.

### Strengths
- The mathematics is clean and correct. I verified the key computations independently.
- The medical diagnosis framing is well-chosen --- concrete, intuitive, and avoids exotic thought experiments.
- Table 1 is effective at showing the divergence growth.
- The asymptotic analysis (Alice saturates, Bob diverges) is the most compelling quantitative result.
- The self-consistency verification (Section 3.6) is thorough and correctly identifies that both agents satisfy all standard Bayesian norms.

---

## Review of Section 4 (The Transparency Asymmetry)

### Summary
Argues that IBE makes its explanatory commitments transparent and criticisable, while Bayesian encoding hides them in priors and (via the individuation link) in likelihoods.

### Issues Found

#### [CRITICAL] The transparency asymmetry is not genuinely asymmetric --- IBE has analogous hidden commitments

- **Problem:** This is the paper's most vulnerable section. The argument claims that IBE "structurally requires" its commitments to be articulated, while Bayesianism "structurally permits" opacity. But IBE has its own structural opacity problems that the paper does not acknowledge:

  1. **The weighting of explanatory virtues is hidden in IBE.** When an IBE reasoner says "H is the best explanation because it is simpler and more unified," she has implicitly weighted simplicity and unification against other virtues (scope, mechanism, fertility). This weighting is rarely articulated and is arguably as opaque as a Bayesian prior. The IBE practitioner does not say "I weight simplicity at 0.6 and unification at 0.4"; she says "H is best" and expects the listener to accept the implicit weighting. A Bayesian would respond: "Your claim that IBE is transparent because the agent says *why* H is best is like saying a judge is transparent because she says 'the defendant is guilty.' The *reasoning* behind the verdict --- the weighting of competing considerations --- is exactly as hidden in IBE as in Bayesianism."

  2. **The individuation problem applies to IBE too.** The paper argues that IBE makes individuation transparent because the agent says "these are the facts that need explaining." But the IBE agent's individuation is just as theory-laden as the Bayesian's. The IBE agent who says "these three symptoms are manifestations of a common cause" is making the same theory-laden individuation judgment that the paper criticises the Bayesian for making. The difference is that the IBE agent *announces* the judgment, but this announcement does not make the judgment *less theory-laden* or *more justified*. Announcement is not justification. The Bayesian prior is a number without justification; the IBE verdict is a judgment without justification. Both need external validation; neither gets it from the framework itself.

  3. **The comparison class in IBE is hidden.** Section 4.2 lists "a comparison class" as one of IBE's transparent commitments: the agent has considered certain alternatives and judged H superior. But in practice, the comparison class is rarely fully articulated. The IBE reasoner considers the alternatives she happens to have thought of, and her conclusion depends on what she has *not* considered as much as on what she has. This is structurally identical to the Bayesian catch-all problem, which the paper's own research programme has identified as a major Bayesian vulnerability. If the catch-all is a problem for Bayesianism, the comparison class is an equally serious problem for IBE.

- **Best Bayesian response:** "Your transparency argument proves too much. You say IBE is transparent because the agent articulates her reasoning. But articulation is cheap. I can articulate my Bayesian reasoning too: 'I assign P(H) = 0.7 because H is simpler and more unified.' The articulation is identical to the IBE agent's. You say the Bayesian formalism does not *require* articulation, while IBE does. But IBE does not require articulation of the *weighting of explanatory virtues*, which is where the real work is done. Both frameworks require some articulation and leave some commitments implicit. The asymmetry you identify is at most a difference of degree, not kind."

- **Suggestion:** This is the section that most needs revision. Options:
  1. **Concede and reframe.** Acknowledge that IBE has analogous hidden commitments (virtue-weighting, comparison class selection) and argue that the *specific* commitment that is hidden differs between the two frameworks. In IBE, the individuation is transparent but the virtue-weighting is hidden. In Bayesian encoding, the individuation is hidden (because it is absorbed into the likelihood). The paper's argument is specifically about the *individuation* commitment, and on that specific dimension, the asymmetry holds.
  2. **Distinguish degrees of opacity.** Argue that while both frameworks have hidden commitments, Bayesian encoding adds a *layer* of opacity (the individuation-via-prior link) that IBE does not have. The IBE agent's hidden commitments (virtue-weighting) are at least *articulable in principle* within the framework, while the Bayesian's individuation commitment is *invisible in principle* --- the framework does not even represent it.
  3. **Redefine the claim.** The transparency claim should not be "IBE is transparent and Bayesianism is opaque" but rather "IBE's opacity is of a different kind from Bayesian opacity, and the Bayesian kind is specifically harmful because it conceals the individuation commitment that (per Sections 2--3) drives the posterior." This is a narrower claim but more defensible.

#### [MODERATE] The Popper citation (Section 4.1) is a double-edged sword

- **Problem:** Citing Popper on criticisability is strategically risky. Popper rejected IBE as firmly as he rejected Bayesianism. He would not accept the paper's premise that IBE is a legitimate mode of inference; he would say both IBE and Bayesianism are forms of inductivism and both should be replaced by conjectures and refutations. A LessWrong reader familiar with Popper will notice this and may think the paper is confused about its philosophical allies. A CF reader will also notice that Popper's notion of criticisability goes much further than the paper's "transparency" --- Popper requires *empirical refutability*, not just articulability.
- **Suggestion:** Either (a) drop the Popper citation and frame transparency in terms of the philosophy of science literature on model transparency (e.g., Winsberg 2010 on simulation models, or the machine learning interpretability literature), or (b) acknowledge explicitly that Popper would reject both IBE and Bayesianism, and that the paper is borrowing *only* the narrow claim about criticisability as an epistemic virtue, not Popper's broader anti-inductivism. Option (b) is better for the CF audience.

#### [MINOR] Section 4.4's claim about sensitivity analysis is overstated

- **Problem:** The paper says "even the most careful sensitivity analysis over priors does not expose the individuation." This is true of standard prior sensitivity analysis, but it ignores the practice of *model comparison* and *model criticism* in applied Bayesian statistics (Gelman et al. 2013, Chapter 6). Applied Bayesians routinely compare models with different dependency structures (e.g., hierarchical vs. non-hierarchical models), which is precisely a sensitivity analysis over individuations. The paper is attacking a version of Bayesian practice that is less sophisticated than what careful practitioners actually do.
- **Best Bayesian response:** "We do vary the individuation. It is called model comparison. We compute Bayes factors between a hierarchical model (your Alice) and a non-hierarchical model (your Bob), and we let the data decide. Your claim that we never vary the individuation is empirically false."
- **Suggestion:** Acknowledge that model comparison exists and addresses the individuation question in some cases. The paper's point should be reframed: model comparison treats the individuation as a *hypothesis to be tested* rather than a *pre-given input*, which concedes the paper's central claim that the individuation is not pre-given. The Bayesian who does model comparison is implicitly agreeing that the individuation is hypothesis-dependent --- which is the paper's thesis.

### Strengths
- The structural distinction between "framework demands transparency" and "framework permits transparency" is a genuine and useful distinction.
- The observation that the individuation layer is "less visible than the prior" is correct and important.

---

## Review of Section 5 (The "Prior Encodes Everything" Defense Inverted)

### Summary
Argues that the "prior can encode anything" defense becomes self-defeating when the prior also determines the individuation: the more the prior encodes, the less Bayes' theorem contributes independently.

### Issues Found

#### [MODERATE] The "pass-through" / "vacuous" characterisation is too strong

- **Problem:** The paper repeatedly characterises Bayes' theorem as a "pass-through" that "adds nothing" when the prior determines the individuation. This is rhetorical overreach. Even when the prior and the individuation are jointly determined by the same explanatory framework, Bayes' theorem still does *something*: it computes the specific posterior from the specific prior and the specific data realisation. Different data realisations (some symptoms positive, some negative) produce different posteriors even within the same explanatory framework. The framework determines the *direction* and *magnitude* of the update, but the specific data determine the *actual* update. This is not "nothing."
- **Best Bayesian response:** "Your characterisation of Bayes' theorem as a 'pass-through' is like saying arithmetic is a pass-through because 2 + 3 was already determined once you chose 2 and 3. Of course the answer is determined by the inputs. That is what computation *is*. The question is whether the computation is *informative*, and it is: the posterior tells you the specific consequence of your framework + data combination, which is a non-trivial computation even if both inputs were determined by the same framework."
- **Suggestion:** Soften the "pass-through" language. The more precise claim is: "Bayes' theorem provides no *independent empirical constraint* when the prior determines the individuation, because the 'empirical' input (the likelihood) has already been shaped by the same framework that generated the prior. The computation is valid but the result is overdetermined by the framework --- the data constrain the posterior only *within* the framework, not *across* frameworks." This is less rhetorically punchy but more defensible.

#### [MODERATE] Henderson's emergent compatibilism deserves a more detailed engagement (Section 5.4)

- **Problem:** Section 5.4 argues that emergent compatibilism "conceals [smuggling] behind the language of naturalness." The argument has two parts: (1) "natural" priors encode explanatory commitments, and (2) the marginal likelihood integral holds $D$ fixed. Part (2) is the stronger point but is underdeveloped. Henderson's integral $Pr(D \mid T) = \int Pr(D \mid \theta, T) Pr(\theta \mid T) d\theta$ integrates over parameters but not over individuation choices. The paper should develop this: Henderson's formalism treats the data model (the functional form of $Pr(D \mid \theta, T)$) as given, and the individuation is embedded in this functional form. The paper correctly identifies that the functional form encodes individuation choices, but it should make the argument more formally precise.
- **Suggestion:** Add a concrete example. Under the Copernican model, $Pr(D \mid \theta, T_{\text{Cop}})$ models cross-planet observations as correlated (they share the Earth-year parameter). Under the Ptolemaic model, $Pr(D \mid \theta, T_{\text{Ptol}})$ models them as less correlated (each planet has its own epicyclic parameters). The marginal likelihood integral computes the average fit over parameters, but it does so using a likelihood function whose dependency structure was determined by the theory. Henderson's emergent result --- that the Copernican likelihood is higher --- is partly driven by this dependency structure, not just by the parameter-space volume effect she highlights. This would make the Section 5.4 argument much more concrete.

### Strengths
- The "calculator" analogy (Section 5.3) is effective: "insisting that a calculator performs arithmetic correctly while allowing the user to choose which numbers to enter."
- The inversion move --- showing that the defense becomes a concession --- is the paper's single most effective rhetorical strategy.
- The "That's the Point" response (Section 5.5) is well-handled.

---

## Review of Section 6 (Connections and Implications)

### Summary
Connects the smuggling theorem to the catch-all collapse and evidence individuation problems, argues for the failure of the subsumption thesis in open-world reasoning.

### Issues Found

#### [MINOR] The "three underdeterminations" framing risks audience fatigue

- **Problem:** The paper presents three separate but compounding problems (catch-all collapse, evidence individuation, smuggling). A Bayesian reader may feel that the paper is piling on rather than making a single sharp argument. The risk is that the compounding claim --- "all three inputs are underdetermined" --- is read as "we have three separate complaints, each individually non-fatal," rather than "there is a systematic structural problem."
- **Suggestion:** Emphasise the *systematic* character: the three problems are not independent complaints but manifestations of a single underlying issue --- that the Bayesian formalism's inputs require substantive theoretical/explanatory judgments that the formalism itself cannot produce or constrain. This framing makes the compounding argument more than the sum of its parts.

#### [MINOR] The winner-reversal connection (Section 6.2) is speculative

- **Problem:** The claim that individuation changes can produce winner reversals is plausible but undemonstrated. No formal construction or numerical example is provided. This contrasts with the careful verification in Section 3.
- **Suggestion:** Either provide a brief numerical example or explicitly flag this as a conjecture for future work: "We conjecture that individuation-induced winner reversals can occur under symmetric prior redistribution, but the formal demonstration is left for future work."

### Strengths
- The "what this does not show" subsection (6.4) is exemplary. The four disclaimers are precisely the ones needed to prevent misreading.
- The analogy to thermodynamics/statistical mechanics (from Henderson's own framing) is well-deployed.

---

## Review of Section 7 (Conclusion)

### Summary
Summarises the argument, states open questions, and formulates the paper's contribution.

### Issues Found

#### [MINOR] The "open questions" could acknowledge the strongest outstanding Bayesian counter more explicitly

- **Problem:** Section 7.2 lists open questions but does not include the most important one: *Can the Bayesian break the prior-individuation link by justifying the individuation on empirical grounds independent of the prior?* The paper addresses this in Section 3.6 but does not list it as an open question. A sophisticated Bayesian reading the conclusion will feel that the paper has dismissed this response too quickly.
- **Suggestion:** Add to Section 7.2: "Whether the prior-individuation link can be broken by empirical calibration of the evidence model --- using held-out data, cross-validation, or experimental design to validate the dependency structure independently of the theoretical prior --- is an important open question. We argued in Section 3.6 that this strategy introduces a regress, but a full assessment requires engagement with the Bayesian model-selection literature that is beyond the scope of this paper."

### Strengths
- The conclusion is appropriately modest and well-scoped.
- The framing of the contribution --- "identifying a previously unrecognised consequence of a previously unexamined assumption" --- is accurate and effective.

---

## Cross-Cutting Issues

### Would Henderson accept the characterisation of her emergent compatibilism?

**Partially.** Henderson would likely accept:
- The description of her marginal likelihood argument (Sections 1.1, 2.1, 5.4)
- The Copernicus/Ptolemy example (Section 2.3), which faithfully represents her Section 7.1.3
- The claim that her formalism holds $D$ fixed (Section 5.4)

Henderson would likely reject:
- The claim that her "natural" priors encode "explanatory commitments" (Section 5.4). She would argue that the commitments are *constitutive of the model*, not "encoded in the prior." The model is the formal object; the explanatory structure is a property of the model, not a hidden input to it. The paper conflates "the model has explanatory structure" with "the modeller has encoded an explanatory preference."
- The claim that emergent compatibilism is "more vulnerable" to smuggling than constraint-based compatibilism (Section 5.4, last paragraph). Henderson would argue the opposite: because emergent compatibilism does not start from explanatory preferences, there is no explanatory judgment to smuggle. The paper needs to show that even model-constitutive commitments create the prior-individuation link, which is a stronger claim than the one currently made.

### Is the "double circularity" argument fair?

**Mostly fair, with one significant gap.** The argument is fair as applied to constraint-based compatibilism (Lipton, Weisberg), where the agent explicitly uses explanatory preferences to set priors. The circularity is genuine: the explanatory judgment determines both the prior and the individuation.

The argument is less clearly fair as applied to emergent compatibilism (Henderson), where the agent does not start from explanatory preferences. The paper needs to close the gap between "the model has explanatory structure" (Henderson's claim) and "the modeller has made an explanatory judgment" (the paper's premise). These are not the same thing. A model can have explanatory structure that the modeller did not deliberately encode --- Henderson's entire point is that the structure *emerges*. The paper argues that the "emergence" is illusory because the model specification embeds explanatory commitments. This may be correct, but it needs more careful argument than the paper currently provides.

### What compatibilist responses does the paper miss?

1. **The hierarchical Bayesian response.** A sophisticated Bayesian can put a prior over individuation models (Alice's vs. Bob's) and update on the data. This is standard hierarchical Bayesian methodology. The paper addresses this in Section 3.6 but dismisses it as introducing a "regress." The dismissal is too quick. In practice, hierarchical Bayesian models often converge to the correct dependency structure given enough data. The paper should engage with the practical success of hierarchical Bayesian methods and explain why this practical success does not rescue the compatibilist thesis at the philosophical level.

2. **The Solomonoff/algorithmic complexity response.** A LessWrong reader will immediately think: "Use Solomonoff induction. The universal prior automatically handles model selection, including individuation. The simplest program that generates the data will encode the correct dependency structure." The paper does not engage with this at all. While Solomonoff induction has its own well-known problems (uncomputability, dependence on the choice of universal Turing machine), it represents the strongest version of the "prior encodes everything" defense and needs at least a footnote.

3. **The objective Bayesian response.** Jaynes-style objective Bayesians would argue that the correct individuation is determined by the maximum entropy principle: the agent should use the least informative evidence model consistent with her constraints. If the agent has no information about dependency structure, she should use the factored (independent) model by default, since it encodes fewer assumptions. This gives a principled tie-breaker that the paper's argument does not consider.

4. **The predictive performance response.** A pragmatic Bayesian might respond: "Both Alice and Bob make different predictions about future data (e.g., partial symptom patterns). The agent whose model makes better predictions will be vindicated empirically. The fact that they currently disagree is a feature, not a bug: it shows that the models make different empirical claims that can be tested." The paper addresses a version of this in Section 3.6 but does not engage with the predictive framework directly.

### Does IBE have analogous hidden commitments to the transparency asymmetry?

**Yes, and this is the paper's biggest vulnerability.** As detailed in the Section 4 review above, IBE has at least three kinds of hidden commitments:

1. **Virtue-weighting opacity.** The relative weight given to simplicity, unification, mechanism, scope, and other explanatory virtues is almost never explicitly stated in IBE reasoning. It is at least as opaque as a Bayesian prior.

2. **Background-theory dependence of "best."** What counts as the "best" explanation depends on background theoretical commitments that may be just as theory-laden as the individuation choices the paper criticises. The IBE reasoner who judges Copernicus "better" is relying on background commitments about what counts as a good explanation in astronomy --- commitments that are no more transparent than the Bayesian's choice of evidence model.

3. **The comparison class problem.** The set of candidate explanations considered is rarely exhaustive and is shaped by the same theoretical commitments that determine what counts as "best." This is the IBE analogue of the catch-all problem, and it is structurally identical.

The paper should acknowledge these and argue that the *specific* transparency relevant to its argument --- transparency of the *individuation commitment* --- is present in IBE and absent in Bayesian encoding. This is a defensible narrower claim.

---

## Summary of Issues

| # | Severity | Section | Issue |
|---|----------|---------|-------|
| 1 | CRITICAL | 2 | Prior-individuation link is asserted more than demonstrated for emergent compatibilism |
| 2 | CRITICAL | 4 | Transparency asymmetry is not genuinely asymmetric; IBE has analogous hidden commitments |
| 3 | MODERATE | 1 | Henderson's emergent compatibilism is characterised accurately but incompletely |
| 4 | MODERATE | 2 | Copernicus/Ptolemy illustration may overstate the individuation difference |
| 5 | MODERATE | 2 | Background-knowledge objection response needs strengthening |
| 6 | MODERATE | 3 | "Same prior" framing may be misleading; model selection response needs engagement |
| 7 | MODERATE | 5 | "Pass-through" / "vacuous" characterisation is too strong |
| 8 | MODERATE | 5 | Henderson's emergent compatibilism deserves more detailed formal engagement |
| 9 | MINOR | 1 | Scope disclaimer could be strengthened with a positive Bayesian example |
| 10 | MINOR | 3 | "Free parameter" language slightly too strong |
| 11 | MINOR | 3 | 3.4x factor comparison depends on assumed prior difference |
| 12 | MINOR | 4 | Popper citation is double-edged |
| 13 | MINOR | 4 | Sensitivity analysis claim ignores model comparison practice |
| 14 | MINOR | 6 | Winner-reversal connection is speculative/undemonstrated |
| 15 | MINOR | 7 | Open questions should include empirical calibration response |

---

## Recommendations for Revision Priority

1. **Address the transparency asymmetry** (Critical #2). This is the most exploitable weakness. Concede IBE's hidden commitments and narrow the claim to individuation-specific transparency.

2. **Strengthen the emergent compatibilism engagement** (Critical #1, Moderate #3, #8). Henderson's position is the strongest target. The paper needs to show that even "emergent" explanatory structure creates the prior-individuation link --- that model-constitutive commitments function as explanatory judgments even when not deliberately encoded.

3. **Engage with hierarchical Bayes and model selection** (Moderate #6). The Bayesian who puts a prior over individuation models is doing exactly what the paper recommends (treating individuation as a hypothesis). Acknowledge this and explain why it does not rescue the subsumption thesis.

4. **Soften the "vacuous/pass-through" rhetoric** (Moderate #7). The core argument is strong enough to stand without overstatement. Overstated rhetoric gives the Bayesian an easy target.

5. **Add a footnote on Solomonoff induction** (missing response #2). The LessWrong audience will notice its absence.
