# Future Idea: The Inference-to-the-Best-Explanation Smuggling Theorem

## Status

- State: linked to active paper
- Paper: papers/ibe-smuggling/paper

## Summary

Bayesian epistemology claims to subsume Inference to the Best Explanation (IBE): any explanatory preference can be encoded in the prior, so IBE is either reducible to Bayesianism or at best a useful heuristic for setting priors. This paper proves that the "encoding" is not innocent --- it requires the Bayesian to make precisely the explanatory judgments IBE makes, but to hide them in the prior rather than making them explicit. Moreover, when evidence individuation is hypothesis-dependent (our Paper 2 result), the smuggling becomes structurally worse: the Bayesian who tries to capture explanatory preferences in the prior must also capture individuation preferences in the likelihood, and the two interact in ways that the Bayesian framework cannot track. IBE, by contrast, can make these judgments explicitly because it does not pretend to be purely formal.

The headline result is a formal construction: two Bayesian agents with different IBE-inspired priors, processing the same raw data, reach opposite conclusions --- not merely because their priors differ (the old, well-known point), but because their priors *induce different evidence individuations*, which in turn determine different likelihoods, which feed back into posterior assessments that should inform future priors. This creates a double circularity that is invisible within the Bayesian framework but transparent within explicit IBE.

---

## Detailed Description

### Motivation

The relationship between Bayesianism and IBE is one of the most active debates in contemporary philosophy of science. The debate has three main positions:

1. **Incompatibilism** (van Fraassen 1989): IBE and Bayesianism are incompatible because IBE involves "boosting" the probabilities of explanatory hypotheses beyond what conditionalization warrants.

2. **Constraint-based compatibilism** (Okasha 2000; Lipton 2004; Weisberg 2009): IBE is compatible with Bayesianism because explanatory considerations serve as constraints on the assignment of priors and/or likelihoods. IBE guides the Bayesian by helping her set probabilities she would otherwise be at a loss to assign.

3. **Emergent compatibilism** (Henderson 2014): IBE and Bayesianism capture substantially similar epistemic considerations. Under certain natural prior assignments, a Bayesian who reasons on her own terms will end up favouring the same hypotheses that an explanationist would favour --- not because IBE constrains the priors, but because the Bayesian likelihood naturally reflects explanatory virtues like simplicity and unification.

All three positions share a common assumption: **the evidence is pre-individuated**. Van Fraassen's Preacher-Peter dialogue assumes a well-defined sequence of die throws. Lipton's constraint-based account assumes that the Bayesian knows what the evidence is and merely needs help assigning probabilities to it. Henderson's emergent compatibilism assumes a fixed hypothesis space with well-defined likelihoods, then shows that "natural" priors produce IBE-like results. None of these authors considers the possibility that explanatory commitments might determine not just *how probable* the evidence is under each hypothesis, but *what the evidence is* --- that is, how raw observations are individuated into the evidence items that enter Bayes' theorem.

Our Paper 2 (the evidence individuation paper) has shown that evidence individuation is not a peripheral concern but a source of arbitrarily large, undetectable posterior distortions. This paper asks: what happens to the Bayesianism-IBE debate when we drop the assumption that evidence is pre-individuated?

### The Core Argument

#### Step 1: The Standard Encoding Claim

The Bayesian claim that IBE can be "encoded" in the prior proceeds as follows. Suppose an explanationist prefers hypothesis $H_1$ over $H_2$ because $H_1$ provides a better explanation of the phenomena. The Bayesian says: this preference is captured by setting $P(H_1) > P(H_2)$, or by recognising that the likelihood $P(E \mid H_1) > P(E \mid H_2)$ when $H_1$ explains the evidence better. Either way, the explanatory preference is representable within the Bayesian formalism. No separate IBE rule is needed.

Henderson (2014) develops the most sophisticated version of this claim. She argues that for *specific hypotheses* (like van Fraassen's biased die), explanatory "loveliness" amounts to nothing more than the expectedness of the evidence given the hypothesis --- which is just the likelihood. For *general theories* (like the Copernican vs. Ptolemaic theories), the explanatory virtue of depending on core claims rather than auxiliary hypotheses is reflected in how the Bayesian likelihood averages over parameters:

$$P(D \mid T) = \int P(D \mid \theta, T) P(\theta \mid T) d\theta$$

When a theory's core claims make the data expected without fine-tuning of parameters, the averaged likelihood is high. When the theory requires auxiliary hypotheses to fit the data, the averaged likelihood is diluted by the many parameter settings that produce poor fit. Henderson argues this is the Bayesian analogue of explanatory loveliness, and it emerges naturally from the Bayesian framework rather than being imposed from outside.

#### Step 2: What the Encoding Presupposes

The encoding claim works when evidence is pre-individuated. But consider what happens when it is not.

Henderson's Copernicus-Ptolemy example illustrates the problem precisely. She analyses both theories' ability to explain retrograde motion, the coincidence between retrograde motion and opposition, and the relationship between sidereal and synodic periods (her Equation 3: $|1/P - 1/E| = 1/S$). Henderson argues that the Copernican theory explains these as consequences of its core claim (sun-centred orbits) while the Ptolemaic theory requires auxiliary epicycle hypotheses tuned to match the data.

But notice: the question of whether retrograde motion, the opposition coincidence, and the period relationship are *three independent pieces of evidence* or *three correlated consequences of a single underlying orbital geometry* depends on which theory is true. Under the Copernican theory, all three follow from heliocentric orbits --- they are strongly correlated through the shared underlying causal structure (the Sun being at the centre). Under the Ptolemaic theory, each requires a separate auxiliary hypothesis (a separate epicycle tuning), making them more nearly independent. The correct joint likelihood --- the object Henderson analyses --- depends on the dependency structure among observations, and this dependency structure is *hypothesis-dependent*.

This is the evidence individuation problem of our Paper 2, instantiated in precisely the case Henderson uses to argue for emergent compatibilism. The Bayesian who tries to compute $P(D \mid T)$ for the Copernican theory must decide whether to treat the three phenomena as correlated (as the Copernican theory implies) or independent (as a pre-theoretical stance might suggest). The answer to this question is itself a theoretical commitment --- an explanatory judgment about the causal structure of the solar system --- that must be made *before* the likelihood can be computed, not as a result of the computation.

#### Step 3: The Double Circularity

When evidence individuation is hypothesis-dependent, the Bayesian who tries to encode IBE in the prior faces a double circularity:

1. **Prior encodes explanatory preference.** The Bayesian sets $P(H_1) > P(H_2)$ because $H_1$ is deemed a better explanation.

2. **Explanatory preference determines individuation.** $H_1$'s explanatory structure implies a certain causal model, which in turn determines how observations should be individuated --- which observations share common causes, which are independent, which are redundant.

3. **Individuation determines likelihood.** The evidence individuation determines the joint likelihood $P(E_1, E_2, \ldots, E_n \mid H_1)$. Different individuations produce different likelihoods, potentially by arbitrarily large amounts (Paper 2, Divergence Theorem).

4. **Likelihood determines posterior.** The posterior depends on both the prior and the likelihood. Since both are influenced by the explanatory preference, the posterior is doubly dependent on the explanatory judgment.

5. **Posterior should inform prior.** In sequential reasoning, today's posterior becomes tomorrow's prior. The explanatory judgment thus propagates through the entire chain of reasoning.

The circularity is: *the explanatory commitment that sets the prior also determines what counts as evidence, which determines the likelihood, which determines whether the explanatory commitment was warranted.* At no point in this chain does the Bayesian framework provide an independent check. The prior, the likelihood, and the evidence are all co-determined by the same explanatory judgment.

IBE does not face this circularity in the same way. An explanationist who prefers Copernicus over Ptolemy because the Copernican theory explains the period relations from its core claims is making an *explicit* judgment that these phenomena are consequences of a single underlying structure. The explanatory commitment is transparent: it is the content of the explanation itself. The explanationist does not pretend that her judgment about evidence structure is independent of her theoretical commitments. The Bayesian, by contrast, must assign a definite likelihood $P(E \mid H)$ that is supposed to be determined by $H$ alone --- but this likelihood depends on an individuation that is itself an explanatory judgment about the causal structure $H$ posits. The explanatory judgment is hidden in the formalism rather than made explicit.

#### Step 4: The Formal Construction

We construct a scenario demonstrating that IBE-inspired Bayesian priors can induce opposite conclusions through the individuation mechanism, not merely through prior differences.

**Setup.** Two Bayesian agents, Alice and Bob, are evaluating hypotheses about a disease. Raw data: a patient presents with symptoms $S_1, S_2, S_3, S_4, S_5$ and has been exposed to environmental factor $F$.

**Alice** favours a *unified disease model* $H_U$: a single underlying pathological process (triggered by $F$) causes all five symptoms via a shared latent mechanism. Her explanatory preference for unification leads her to:
- Set $P(H_U) > P(H_S)$ (where $H_S$ is a *separate-causes model* positing that $F$ triggers two independent pathological processes, one causing $S_1, S_2, S_3$ and another causing $S_4, S_5$).
- Individuate the evidence accordingly: she treats the five symptoms as a *single complex observation* driven by one common cause, computing the joint likelihood by marginalising over the shared latent state.

**Bob** favours the *separate-causes model* $H_S$: two independent pathological processes cause different symptom clusters. His explanatory preference leads him to:
- Set $P(H_S) > P(H_U)$.
- Individuate the evidence accordingly: he treats $\{S_1, S_2, S_3\}$ as one evidence cluster and $\{S_4, S_5\}$ as another, with the two clusters independent given the hypothesis. He further treats symptoms within each cluster as conditionally independent.

The key insight: Alice and Bob differ not only in their priors but in their *evidence models*. Alice's individuation (one complex observation) produces a joint likelihood that saturates with additional correlated symptoms --- once you know the latent mechanism is active, seeing more symptoms driven by it adds diminishing information. Bob's individuation (two clusters of independent symptoms) produces a joint likelihood that grows multiplicatively with each symptom. By the Divergence Theorem of Paper 2, the gap between their posteriors can be made arbitrarily large.

**The critical point.** This divergence *cannot be attributed solely to the prior difference*. Even if we force Alice and Bob to start with identical priors $P(H_U) = P(H_S) = 0.5$, their posteriors will still diverge --- potentially by tens of percentage points --- because they are computing different likelihoods from the same raw data, and the likelihood difference is driven by the individuation, which is driven by the explanatory commitment. The prior difference and the individuation difference are both effects of the same underlying cause: the explanatory judgment about disease structure.

**Contrast with explicit IBE.** An explanationist evaluating the two models would say: "I judge $H_U$ to be the better explanation because it provides a unified account of all five symptoms from a single mechanism, whereas $H_S$ requires two independent mechanisms --- a less lovely explanation. My preference for $H_U$ is an explicit judgment about the causal structure, and I acknowledge that this judgment also determines what I count as one observation versus many." The explanatory commitment, the individuation decision, and the theoretical preference are all on the table, all open to criticism. The Bayesian version hides the individuation decision inside the likelihood function, making it appear as if the formalism is doing work that is actually done by an unexpressed explanatory judgment.

#### Step 5: Why This Cannot Happen with Explicit IBE

In explicit IBE, the explanatory commitments are *transparent*. When an explanationist says "the Copernican theory is a better explanation because it explains retrograde motion, the opposition coincidence, and the period relations as consequences of a single structural feature (heliocentrism)," she is simultaneously:

- Stating her explanatory preference (Copernicus over Ptolemy)
- Stating the individuation she is using (three phenomena treated as correlated consequences of one cause)
- Making both judgments available for criticism

A critic can say: "Your preference for Copernicus depends on treating those three phenomena as correlated. If they are independent, the explanatory advantage disappears." The explanationist can respond by defending her causal model --- but the point is that the causal model and the explanatory preference are both explicit and both criticisable. Neither is hidden.

In the Bayesian encoding, by contrast, the individuation decision is hidden in the likelihood function. A Bayesian who reports $P(H \mid E) = 0.85$ has produced a single number that obscures the chain of judgments that produced it. A critic who questions the result must work backward from the posterior to uncover the prior, the likelihood, and the individuation --- and the Bayesian framework provides no systematic way to do this because it treats the likelihood as a function of $H$ and $E$ alone, not as a function of $H$, $E$, and the individuation scheme.

### Henderson and Lipton: What Changes

Henderson (2014) argued that constraint-based compatibilism "does not provide a wholly satisfactory response" to van Fraassen's incompatibilist challenge (p. 712) because it fails to identify a genuine "hole" in the Bayesian framework that explanatory considerations fill. Instead, she proposed "emergent compatibilism": under natural priors, the Bayesian likelihood already captures explanatory virtues, so IBE "emerges" from the Bayesian account without being imposed on it.

Our argument shows that emergent compatibilism has a hidden assumption: that the evidence is pre-individuated. When it is not:

1. **Henderson's "natural priors" are not neutral.** Henderson argues that spreading prior probability density uniformly over a theory's parameter space is a "natural" choice whose motivation is "independent of considerations of which of the two theories one regards as more explanatory" (pp. 709--710). But the parameter space itself --- how it is structured, what counts as one parameter versus many --- depends on how the theory organises its explanatory content. The Copernican parameter space (orbital periods and radii for sun-centred orbits) and the Ptolemaic parameter space (deferent and epicycle periods, radii, and phases) are not just different sizes; they reflect different explanatory structures. Choosing to spread priors uniformly over one space rather than the other is already an explanatory commitment about which structure is "natural."

2. **Henderson's "averaged likelihood" presupposes individuation.** The key formal object in Henderson's argument is the Bayesian likelihood averaged over parameters: $P(D \mid T) = \int P(D \mid \theta, T) P(\theta \mid T) d\theta$. But this integral presupposes that $D$ --- the data --- has been individuated. If $D$ consists of "retrograde motion, opposition coincidence, and period relation," the integral averages over parameter settings that simultaneously fit all three. If $D$ is instead individuated as three separate items, the Bayesian updates sequentially, and the averaged likelihood for each item may differ from the averaged likelihood for the conjunction. Henderson's argument goes through only if the individuation is fixed, and fixing it requires the very explanatory judgment Henderson claims emerges from the formalism.

3. **Lipton's constraint-based account acquires a new hole.** Lipton (2004) argued that explanatory considerations help the Bayesian assign priors and likelihoods --- they fill gaps that the Bayesian framework leaves open. Henderson objected that Lipton had not identified a genuine gap. Our argument identifies one: the evidence individuation. The Bayesian framework is genuinely silent on how to individuate evidence, and explanatory considerations can fill this gap. But if explanatory considerations fill the individuation gap, they are no longer merely "constraining" the priors --- they are determining what the evidence *is*, which is a far more fundamental role than anything Lipton proposed.

4. **Van Fraassen's incompatibilism gains unexpected support.** Van Fraassen (1989) argued that IBE involves adding "bonus probability" to explanatory hypotheses beyond what conditionalization warrants. Henderson convincingly showed that van Fraassen's "boosting" interpretation is unmotivated. But our argument identifies a different sense in which IBE goes beyond conditionalization: not by boosting posteriors, but by determining what the evidence is that enters the conditionalization. An IBE-guided individuation produces different evidence than a non-IBE individuation, and therefore a different posterior. The "extra" that IBE contributes is not a probability boost but an *evidence determination* --- and this is something conditionalization genuinely cannot do.

### The Six Points of the Argument

1. **The Henderson/Lipton debate assumed pre-individuated evidence.** Henderson's emergent compatibilism and Lipton's constraint-based compatibilism both take $E$ as given and ask how IBE relates to the assignment of $P(H)$ and $P(E \mid H)$. Neither considers the possibility that explanatory commitments determine $E$ itself.

2. **Evidence individuation changes the debate.** When evidence individuation is hypothesis-dependent (Paper 2, Sections 4.4--4.8), the IBE-encoding problem becomes structurally worse. The Bayesian who tries to capture explanatory preferences in the prior must also capture individuation preferences in the likelihood. The two are not independent degrees of freedom --- they are co-determined by the same explanatory judgment.

3. **Formal construction: IBE-inspired priors induce different individuations.** Two Bayesian agents with different explanatory preferences, processing identical raw data, reach opposite conclusions --- not because their priors differ (they can even start with equal priors), but because their explanatory commitments induce different evidence individuations, which produce different likelihoods.

4. **This cannot happen with explicit IBE.** When explanatory commitments are transparent --- as they are in IBE --- the individuation decision is visible, criticisable, and revisable. The explanationist who individuates evidence based on her theory's causal model acknowledges that the individuation is a theoretical commitment. The Bayesian who does the same thing hides the commitment in the likelihood function.

5. **The double circularity.** Prior encodes explanatory preference $\to$ explanatory preference determines individuation $\to$ individuation determines likelihood $\to$ likelihood determines posterior $\to$ posterior informs future prior. This is a closed loop with no external checkpoint. The Bayesian framework provides no way to break the circle because each step is formally correct: the prior is a legitimate probability, the individuation produces a legitimate joint likelihood, the posterior follows by conditionalization, and all self-consistency checks pass.

6. **The significance.** This is not just "priors are subjective" (an old point that Bayesians have responses to). It is "priors secretly determine what counts as evidence" --- a claim that goes beyond prior subjectivity to structural feedback between supposedly independent inputs to Bayes' theorem. The standard Bayesian response to prior sensitivity --- "collect more evidence and the prior washes out" --- fails here because the evidence itself is prior-dependent. More data does not resolve the disagreement; it *amplifies* it (Paper 2, Divergence Theorem: the gap grows with $n$, not shrinks).

### Why This Matters for Philosophy of Science

The Bayesianism-IBE debate is not merely a turf war between two camps in epistemology. It concerns whether scientific reasoning can be reduced to a formal calculus or whether it essentially involves informal explanatory judgment that no formalism can capture. The standard positions are:

- **Bayesian triumphalism**: IBE is just a rough-and-ready approximation to Bayesian reasoning. Everything IBE does, Bayesianism does better, more precisely, and with formal justification.
- **Compatibilism**: IBE and Bayesianism capture different aspects of the same thing. They are compatible and mutually illuminating.
- **Incompatibilism**: IBE and Bayesianism are genuinely different methods, and at least one of them is wrong about something.

Our argument supports a fourth position:

- **Structural priority of IBE**: Bayesianism cannot function without making explanatory judgments of precisely the kind IBE makes explicit. The "encoding" of IBE in the prior is not a reduction but a concealment. Bayesianism does not subsume IBE; it *presupposes* IBE (or something very like it) at the level of evidence individuation, while pretending to be purely formal.

This has implications for several active debates:

1. **The scientific realism debate.** If Bayesian confirmation is IBE-dependent at the level of evidence individuation, then anti-realist arguments against IBE (like van Fraassen's) apply with full force to Bayesian confirmation as well. You cannot use Bayesianism to avoid IBE-based arguments for realism, because Bayesianism already contains IBE.

2. **The problem of unconceived alternatives.** Stanford's (2006) problem of unconceived alternatives is typically posed as a problem for IBE: we cannot infer to the best explanation if the best explanation has not yet been conceived. Our catch-all collapse paper (Paper 1) showed that the same problem afflicts Bayesianism. The present paper adds a further dimension: even among conceived hypotheses, the Bayesian cannot determine the correct evidence individuation without making the kind of explanatory judgment that IBE makes explicit --- and this judgment is vulnerable to the same unconceived-alternatives worry, since the correct individuation may require a theory that has not yet been conceived (see Paper 2, Sections 4.4--4.8: gravitational lensing, electromagnetism, dark matter, wave-particle duality).

3. **The role of explanation in science.** If our argument is correct, explanation is not a peripheral virtue that helps scientists set priors --- it is a structural prerequisite for evidence processing. Without explanatory judgments about causal structure, the Bayesian cannot even determine what her evidence is, let alone what it supports. This elevates explanation from a "nice to have" to a "cannot do without" in the epistemology of science.

---

## Methodology

### Formal Framework

1. **Formalise the evidence individuation induced by explanatory commitments.** Define an *individuation function* $\mathcal{I}_H : \mathcal{O} \to \mathcal{E}$ that maps raw observations $\mathcal{O}$ to evidence descriptions $\mathcal{E}$ as a function of the hypothesis $H$. Different hypotheses with different causal structures induce different individuation functions. Show that the standard Bayesian framework has no place for this function --- it assumes $\mathcal{E}$ is given, not derived from $H$.

2. **Prove the Smuggling Theorem.** For any two hypotheses $H_1, H_2$ that differ in their explanatory structure (specifically, in the causal dependencies they posit among observables), there exist raw observations $\mathcal{O}$ such that:
   - $\mathcal{I}_{H_1}(\mathcal{O}) \neq \mathcal{I}_{H_2}(\mathcal{O})$ (different individuations)
   - $P(H_1 \mid \mathcal{I}_{H_1}(\mathcal{O})) > P(H_2 \mid \mathcal{I}_{H_1}(\mathcal{O}))$ but $P(H_2 \mid \mathcal{I}_{H_2}(\mathcal{O})) > P(H_1 \mid \mathcal{I}_{H_2}(\mathcal{O}))$ (the "winner" depends on the individuation)
   - Both posteriors satisfy all standard Bayesian self-consistency criteria (from Paper 2, Undetectability Theorem)

   This shows that the Bayesian encoding of IBE is *self-confirming*: an agent who adopts an explanatory preference and individuates accordingly will find that her evidence supports her preference. The confirmation is circular but formally undetectable.

3. **Prove the Circularity Theorem.** In sequential updating, an agent who starts with an IBE-inspired prior and individuates evidence according to the causal model implied by her preferred hypothesis will, after updating, have a posterior that is more extreme than the correct posterior (where "correct" means the posterior computed using the true causal model's individuation). The error grows with the number of updates (by the Divergence Theorem of Paper 2), creating a positive feedback loop: explanatory preference $\to$ individuation $\to$ inflated posterior $\to$ strengthened explanatory preference $\to$ ...

4. **Prove the Transparency Theorem.** Show that in explicit IBE, the individuation decision is a consequence of the explanatory commitment and is therefore available for criticism whenever the explanation is criticised. In the Bayesian encoding, the individuation decision is hidden in the likelihood function and is not recoverable from the posterior alone. Formalise this as an information-theoretic result: the posterior $P(H \mid E)$ does not contain enough information to determine whether $E$ was correctly individuated, whereas an IBE judgment "H is the best explanation of the observations because..." does contain enough information to identify the individuation used.

### Computational Demonstrations

1. **Demo 1: The Medical Diagnosis Scenario.** Two Bayesian agents with different explanatory preferences (unified disease vs. separate causes) process the same five symptoms. Show how their posteriors diverge as a function of the number of symptoms, with the divergence driven by individuation differences rather than prior differences. Include a version where both agents start with identical priors, demonstrating that the divergence is not a prior artefact.

2. **Demo 2: The Copernicus-Ptolemy Case.** Implement Henderson's example but with explicit individuation differences. Show that the Bayesian likelihood for the Copernican theory depends on whether retrograde motion, opposition, and period relations are treated as correlated or independent --- and that the correlation assumption is itself a commitment to Copernican causal structure.

3. **Demo 3: The Self-Confirming Cycle.** Simulate sequential updating over 50 rounds by an agent whose explanatory preference induces her individuation. Show the positive feedback loop: prior $\to$ individuation $\to$ posterior $\to$ strengthened prior $\to$ more extreme individuation $\to$ more extreme posterior. Compare with the correct posterior computed using the true causal model.

4. **Demo 4: Transparency Comparison.** Given a posterior $P(H \mid E) = 0.85$, show that multiple different individuation schemes could have produced this number (posterior underdetermines individuation). Given an IBE judgment "H is the best explanation because it unifies phenomena X, Y, Z through mechanism M," show that the individuation is recoverable (the explanation determines the individuation).

### Languages and Tools

- Python for computational demonstrations (matplotlib for figures)
- Typst for the final paper
- Possibly a side-by-side formal comparison (IBE judgment vs. Bayesian posterior) presented as a table

---

## Key Challenges / Open Questions

1. **Engaging with Henderson charitably.** Henderson's emergent compatibilism is the most sophisticated existing position on the Bayesianism-IBE relationship. Our argument must engage with it carefully and show that the individuation problem creates difficulties that Henderson did not consider, without strawmanning her position. The key move: Henderson's argument works perfectly when evidence is pre-individuated. Our contribution is showing what happens when it is not, and arguing that in the most interesting scientific cases (theory change, unification), it never is.

2. **What exactly is "explicit IBE"?** We need a precise enough characterisation of IBE to make the transparency claim rigorous. The claim is that IBE makes its individuation decisions explicit as part of the explanatory content. But IBE itself is not a fully formalised framework --- there is no canonical "IBE calculus" the way there is a Bayesian calculus. We need to be careful not to attribute more precision to IBE than it actually has. The resolution may be: the advantage of IBE is not that it has a formal procedure for individuation (it does not) but that it does not *hide* the individuation decision. The decision is part of the explanation and is therefore available for criticism. The problem with Bayesianism is not that it lacks a formal procedure (both frameworks lack one) but that it hides the decision it *does* make inside the likelihood function.

3. **The "just use the correct joint likelihood" response.** The strongest Bayesian response to the individuation problem (Paper 2, Section 2.2) is: specify the full joint distribution over observables. Our argument must show that this response, applied to the IBE debate, concedes the point. To specify the correct joint distribution, you need to know the causal structure --- which is the explanatory content of the hypothesis. The Bayesian who specifies the correct joint distribution *is* making an IBE-like judgment; she is just expressing it in probabilistic notation rather than explanatory language.

4. **Scope of the argument.** Does the argument apply to all cases where Bayesianism claims to subsume IBE, or only to cases involving evidence individuation? If the latter, the argument is less sweeping but more defensible. The answer is probably: the argument applies specifically to cases where hypotheses differ in the causal dependencies they posit among observables --- which includes most scientifically interesting cases (theory change, unification, causal inference) but excludes some toy cases (van Fraassen's biased die, where the evidence individuation is unambiguous).

5. **The relationship between this paper and Idea 4 (CR Handles Individuation).** Both papers argue that an alternative to Bayesianism handles individuation better. This paper argues that IBE handles it better by making individuation transparent; Idea 4 argues that critical rationalism handles it better by making individuation part of the theory under test. These are compatible and potentially complementary arguments, but they should be written so that each stands alone.

6. **Is the double circularity genuinely vicious?** A Bayesian might respond that the circularity is benign: the prior, likelihood, and individuation are all *parts* of the same model, and there is nothing wrong with a model being internally consistent. Our response: internal consistency is not the issue. The issue is that the model's correctness cannot be checked by the framework's own criteria (Undetectability Theorem). A self-confirming cycle that passes all internal checks is indistinguishable from a correctly functioning inference --- and that is precisely the problem.

7. **Lipton's inconsistency.** Henderson (2014, p. 696, fn. 8) notes that Lipton appears inconsistent: he regards simplicity and unification as essential explanatory virtues that constrain priors, but also acknowledges that these considerations depend on all the data (past and present), making it unclear how they can constrain *prior* probabilities, which are supposed to be set before the new data arrives. Our argument might be able to sharpen this inconsistency: the explanatory considerations that constrain priors also determine the individuation of the data they are supposed to be set before seeing.

---

## Success Criteria

1. **A clean Smuggling Theorem** showing that IBE-inspired Bayesian priors induce individuation differences that produce posterior divergences *beyond* what the prior difference alone would predict.

2. **A Circularity Theorem** showing that sequential updating with IBE-induced individuation creates a positive feedback loop that amplifies the initial explanatory preference.

3. **A Transparency Theorem** showing that IBE makes its individuation decisions recoverable from the explanatory judgment while the Bayesian encoding does not.

4. **Engagement with Henderson (2014)** that is fair, charitable, and shows precisely where the pre-individuation assumption enters her argument and what happens when it is dropped.

5. **At least two computational demonstrations** making the abstract argument concrete with numerical examples.

6. **A clear statement** of the fourth position on the Bayesianism-IBE debate: structural priority of IBE at the level of evidence individuation.

---

## Connections to Existing Work

### Our Papers

- **Paper 1 (Catch-All Collapse):** The catch-all problem shows the hypothesis space is underdetermined. Combined with the individuation problem, we get the "two-input problem" (Paper 2, Section 6.3). This paper adds a third dimension: the explanatory judgment that determines the prior also determines the individuation, so the two free inputs to Bayes' theorem are not independently free but are co-determined by a single non-Bayesian judgment.

- **Paper 2 (Evidence Individuation):** This paper builds directly on Paper 2's core results. The Divergence Theorem provides the quantitative backbone: individuation differences produce arbitrarily large posterior differences. The Undetectability Theorem provides the invisibility: self-consistency checks cannot catch the error. The examples from Paper 2 Sections 4.4--4.8 (gravitational lensing, electromagnetism, dark matter, wave-particle duality) provide case studies where individuation depends on the very theory under test.

- **Paper 3 (Winner Reversal):** Winner reversal shows that adding hypotheses can reverse which hypothesis wins. The present paper shows that changing explanatory commitments can also reverse which hypothesis wins, via a different mechanism (individuation change rather than prior redistribution).

### External Literature

| Source | Relationship |
|--------|-------------|
| Henderson (2014), "Bayesianism and Inference to the Best Explanation," *BJPS* 65, 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020) | Primary interlocutor. Our argument shows her emergent compatibilism depends on a pre-individuation assumption she does not discuss. |
| Lipton (2004), *Inference to the Best Explanation*, 2nd ed. Routledge. | Constraint-based compatibilism. Our argument identifies a genuine gap (individuation) that Lipton's account can fill --- but filling it means IBE is doing more fundamental work than Lipton suggested. |
| Van Fraassen (1989), *Laws and Symmetry*. Oxford University Press. | Incompatibilism. Our argument provides unexpected support for a *different* kind of incompatibility than van Fraassen proposed: not probability boosting, but evidence determination. |
| Okasha (2000), "Van Fraassen's Critique of Inference to the Best Explanation," *Studies in HPS* 31, 691--710. | Early constraint-based compatibilism. Also assumes pre-individuated evidence. |
| Weisberg (2009), "Locating IBE in the Bayesian Framework," *Synthese* 167, 125--44. | Normative compatibilism. Argues explanatory considerations should constrain priors. Our argument: they also constrain individuation, which is a deeper role. |
| Huemer (2009a), "Explanationist Aid for the Theory of Inductive Logic," *BJPS* 60, 345--75. | "Explanatory priority" as a basis for IBE. Our argument: explanatory priority also determines individuation priority. |
| Douven (2022), *The Art of Abduction*. MIT Press. <!-- UNVERIFIABLE: year may be 2021 or 2022; need to check --> | Recent comprehensive treatment of IBE and its relationship to Bayesianism. Should be engaged with if the argument there differs from Henderson/Lipton. |
| Stanford (2006), *Exceeding Our Grasp*. Oxford University Press. | Problem of unconceived alternatives. Our argument adds the dimension that correct individuation may require unconceived theories. |
| Schupbach (2014), "Is the Bad Lot Objection Just Misguided?" *Erkenntnis* 79, 55--64. <!-- UNVERIFIABLE: check exact year and page range --> | Defence of IBE against the bad lot objection. Relevant to the question of whether IBE's transparency is a genuine advantage. |
| Salmon (2001), "Explanation and Confirmation: A Bayesian Critique of Inference to the Best Explanation," in Hon and Rakover (eds.), *Explanation: Theoretical Approaches and Applications*. Kluwer. <!-- UNVERIFIABLE: exact year and page range --> | Bayesian critique of IBE. Our argument partially reverses the direction: Bayesianism depends on IBE, not the other way around. |
| Climenhaga (2017), "How Explanation Guides Confirmation," *Philosophy of Science* 84(2), 359--368. <!-- UNVERIFIABLE: check exact page range --> | Argues that explanatory considerations guide confirmation through the likelihood. Related to but distinct from our argument, which is about how they guide individuation. |

### Our Other Future Ideas

- **Idea 1 (Bayesian Regress):** The IBE smuggling problem contributes to the regress: at each level of the hierarchical Bayesian response, IBE-like judgments are smuggled in through individuation decisions.
- **Idea 4 (CR Handles Individuation):** Complementary argument. This paper shows IBE handles individuation better than Bayesianism; Idea 4 shows CR handles it better. Both show Bayesianism is not self-sufficient for individuation.
- **Idea 8 (Compounding Theorem):** The IBE-individuation interaction is another source of compounding between structural gaps.

---

## Estimated Complexity

**Medium.**

- **Literature engagement (Medium).** Need careful reading of Henderson 2014 (already done), Lipton 2004 (key sections), and van Fraassen 1989 (key sections). Should also check Douven 2022 and Climenhaga 2017 for recent developments. Estimated 1--2 sessions.
- **Formal framework and theorems (Medium).** The Smuggling Theorem and Circularity Theorem build directly on Paper 2's existing results. The main new formal contribution is the individuation function $\mathcal{I}_H$ and the proof that IBE-induced individuation creates self-confirming cycles. Estimated 2--3 sessions.
- **Computational demonstrations (Easy-Medium).** Standard Python work. The medical diagnosis scenario can be adapted from Paper 2's existing verification scripts. The Copernicus-Ptolemy case needs new modelling but is conceptually straightforward. Estimated 1--2 sessions.
- **Writing and polish (Medium).** The paper needs to be positioned carefully relative to a well-developed literature. The narrative must be precise about what is new (the individuation dimension) and what is old (the subjectivity of priors). Estimated 2--3 sessions.

**Total estimate: 6--10 focused sessions.** This is a medium-complexity paper that builds naturally on Paper 2 and engages with a well-defined literature. The main risk is not formal difficulty but rhetorical: ensuring the argument is clearly distinguished from the old "priors are subjective" objection.
