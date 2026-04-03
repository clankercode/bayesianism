## 2. The Foundational Incompleteness

The first argument is straightforward. The normative core of Bayesian epistemology --- conditionalization, coherence, Dutch book immunity --- is silent on how observations should be individuated into evidence items. This silence is uncontroversial; practicing Bayesians have always acknowledged that model specification matters. The question of what counts as evidence for Bayesian conditionalization has been raised before --- most directly by Pollock, who argues that Bayesian epistemology faces a fundamental problem about the level at which evidence should be described (Pollock, "Problems for Bayesian Epistemology"). This section develops that observation by examining the total evidence requirement, considering the standard responses, and showing why each fails --- establishing that the gap between what the normative theory prescribes and what correct belief revision requires is not a minor practical nuisance but a foundational feature whose consequences the subsequent sections will quantify.

### 2.1 The Total Evidence Requirement

Carnap (1950, p. 211) formulated what is now called the *requirement of total evidence*: a rational agent must condition on all available evidence. You cannot cherry-pick observations that support your preferred hypothesis and ignore the rest. If you have seen the fever, the rash, and the joint pain, you must condition on all three.

The requirement is widely accepted. It is, in one form or another, a standard constraint in every serious Bayesian epistemology. Titelbaum (2022, Ch. 4) discusses it in the context of Bayesian updating and certainty. Earman (1992, Ch. 5) connects it to the problem of old evidence. No Bayesian denies it.

Even Titelbaum's comprehensive treatment of Bayesian epistemology --- the most thorough recent account --- does not address the individuation question. His discussion of conditionalization (Ch. 4) assumes evidence arrives as a well-defined proposition in the agent's probability space. This is not a criticism of Titelbaum; it reflects the standard practice of the field. But it confirms that the individuation problem falls outside the scope of what the normative theory addresses.

But "total evidence" is ambiguous in a way that is rarely acknowledged. Consider a patient who presents with fever, rash, and joint pain. The total evidence requirement says: condition on everything. But what is "everything"? At least three answers are available:

**(a)** Three independent observations: $E = E_{\text{fever}} \wedge E_{\text{rash}} \wedge E_{\text{joint pain}}$, with the joint likelihood factored as $P(E_{\text{fever}} \mid H) \cdot P(E_{\text{rash}} \mid H) \cdot P(E_{\text{joint pain}} \mid H)$.

**(b)** One complex observation: $E = E_{\text{inflammatory syndrome}}$, where the three symptoms are understood as manifestations of a single underlying inflammatory process, and the likelihood is $P(E_{\text{inflammatory syndrome}} \mid H)$.

**(c)** Three observations with a specified dependency structure: $E = E_{\text{fever}} \wedge E_{\text{rash}} \wedge E_{\text{joint pain}}$, with the joint likelihood computed by marginalising over the latent inflammatory marker:

$$P(E_{\text{fever}}, E_{\text{rash}}, E_{\text{joint pain}} \mid H) = \sum_{z \in \{0,1\}} P(Z = z \mid H) \prod_{i} P(E_i \mid Z = z)$$

All three approaches "condition on all available evidence" in the sense that none ignores any observation. They differ in how the evidence is *structured* --- in what counts as a single item and how items relate to each other. The total evidence requirement, as standardly formulated, does not discriminate among them. It says "use everything" but does not say how to parse the everything.

This ambiguity is not innocuous. Approach (a) double-counts the information from the common cause and inflates the posterior, as we showed in Section 1. Approach (b) avoids the double-counting but loses the fine-grained structure of the evidence. Approach (c) gets the right answer but requires knowledge of the latent variable $Z$ and its relationship to the symptoms --- knowledge the agent may not have.

Novack (2007) demonstrated a closely related point: Bayesian accounts of evidential variety track artefacts of how evidence is described rather than genuine features of the evidence itself. Whether a body of evidence counts as "varied" depends on how it is individuated, not on any intrinsic property of the evidence. Our argument extends this from variety assessments to posterior probabilities.

The problem generalises. Whenever observations share common causes, the "total evidence" can be carved at different joints. Is the evidence from galaxy rotation curves, gravitational lensing, and cosmic microwave background observations three independent lines of evidence for dark matter, or three correlated consequences of a single underlying mass distribution? The answer depends on the causal structure of the universe --- specifically, on whether there exists a common cause (a dark matter distribution) that screens off the observations from each other. If such a common cause exists, treating the three observations as independent overstates the evidence. If it does not --- if, say, the observations are genuinely driven by three different physical mechanisms --- then treating them as independent may be correct.

The total evidence requirement tells you to condition on all three observations. It does not tell you whether to factor the likelihood or marginalise over a latent cause. The answer to that question is precisely the evidence individuation problem.

### 2.2 Standard Responses and Why They Fail

Bayesians have several natural responses to the individuation problem. We consider the main ones and argue that each either presupposes the knowledge in question or displaces the problem without resolving it.

#### "Just condition on everything you observe"

The most common informal response is: don't worry about individuation. Condition on the conjunction of all your observations. If you see fever, rash, and joint pain, condition on the conjunction $E_{\text{fever}} \wedge E_{\text{rash}} \wedge E_{\text{joint pain}}$ and compute $P(H \mid E_{\text{fever}}, E_{\text{rash}}, E_{\text{joint pain}})$ using the full joint likelihood.

This response is correct --- and it is exactly the problem, restated. To condition on the conjunction, you need the joint likelihood $P(E_{\text{fever}}, E_{\text{rash}}, E_{\text{joint pain}} \mid H)$. This is not determined by the marginal likelihoods $P(E_{\text{fever}} \mid H)$, $P(E_{\text{rash}} \mid H)$, and $P(E_{\text{joint pain}} \mid H)$ alone. The joint likelihood depends on the correlation structure among the symptoms, which depends on whether they share a common cause.

Writing down the conjunction does not eliminate the individuation question. It relocates it: from "how many pieces of evidence do I have?" to "what is the dependency structure among my observations?" These are the same question in different notation. The agent who knows that fever and rash are both caused by inflammation and conditions on their conjunction *using the correct joint likelihood* gets the right answer. The agent who writes down the same conjunction but *factors the likelihood* as if the observations were independent gets the wrong answer. Both agents "conditioned on everything." They differed in their model of how the observations relate.

#### "Use the correct joint likelihood $P(X, Y \mid H)$"

A more sophisticated response acknowledges the dependency issue and says: the Bayesian agent should specify the full joint distribution over observables, not just the marginals. If she knows the dependency structure, she can compute the correct joint likelihood and get the right posterior.

This is the strongest Bayesian response, and it is entirely correct as a statement of what the agent *should* do. The problem is that it presupposes the answer to the question we are asking. To specify the correct joint distribution, you need to know which observations are dependent and which are independent. You need to know the causal structure that generates your evidence.

Fitelson (2001) provides the best available Bayesian formalisation of evidence independence. He defines *confirmational independence*: $E_1$ and $E_2$ are confirmationally independent regarding $H$ if and only if each has the same confirmational impact on $H$ whether taken alone or after the other has been conditionalised on. A sufficient condition is *screening-off*: both $H$ and $\lnot H$ screen off the evidence items from each other. That is:

$$P(E_1 \mid E_2, H) = P(E_1 \mid H) \quad \text{and} \quad P(E_1 \mid E_2, \lnot H) = P(E_1 \mid \lnot H)$$

Fitelson's analysis is rigorous and illuminating. But it is entirely *conditional*: given evidence items $E_1$ and $E_2$ and a probability model, what formal properties should independence satisfy? He never addresses how an agent *determines* that $E_1$ and $E_2$ are the right partition of evidence, or how the agent *establishes* whether the screening-off condition holds. The probability function --- including the dependency structure it encodes --- is taken as given.

This is not a criticism of Fitelson's work. It is a diagnosis of where the explanatory burden lies. Fitelson answered the question "what follows from independence?" He did not address the question "how do you know evidence is independent?" The former is a question within Bayesian epistemology. The latter is a question *about* Bayesian epistemology --- about whether the framework is self-sufficient or requires external inputs.

#### "Determine independence empirically"

A third response concedes that the dependency structure is not known a priori but argues that it can be learned from data. Collect enough observations, run tests for conditional independence, and thereby determine the correct model.

This response has practical merit. In many real-world applications --- clinical trials, survey research, machine learning --- practitioners do exactly this. They examine residual correlations, fit structural equation models, or use algorithms for causal discovery (Spirtes, Glymour, and Scheines 2000) to learn about dependency structures from data.
But as a philosophical response to the individuation problem, it fails to break the circle. Statistical tests for independence require a model. To test whether $X_1$ and $X_2$ are conditionally independent given $H$, you must specify a probability distribution that encodes some assumption about their joint structure. The null hypothesis of the test already presupposes a decomposition of the observational space into variables whose independence is being tested. And the choice of that decomposition --- is it $X_1$ = "fever" and $X_2$ = "rash," or $X_1$ = "inflammatory response" --- is itself an individuation decision.

Even causal discovery algorithms, which are among the most powerful tools available, require assumptions. Pearl (2009, pp. 50--51) describes the Causal Markov Condition and the Faithfulness Condition as the foundational assumptions of causal Bayesian networks. These are substantive metaphysical claims about the relationship between causal structure and probabilistic structure. They may well be true, but they are not outputs of Bayesian reasoning. They are inputs --- and they encode precisely the kind of structural knowledge that the individuation problem demands.

The empirical strategy works when you can iterate: make an initial individuation assumption, collect data, test it, revise, and repeat. Over time, you may converge on the correct model. But this iterative process is not Bayesian conditionalization. It is something more like scientific inquiry in the broad sense --- forming models, testing them, and revising them. It requires the agent to *step outside* the Bayesian updating framework and engage in model comparison, model criticism, and model revision. These are valuable epistemic activities, but they are not provided by Bayes' theorem, and their availability does not establish that Bayesian epistemology is self-sufficient.

#### "Use hierarchical models with priors over dependency structures"

The most technically sophisticated response is to go hierarchical. Instead of committing to a single dependency structure, place a prior over possible structures --- perhaps a prior over directed acyclic graphs, or over correlation matrices --- and update on the data. The posterior will then be a mixture over structures, weighted by their fit to the data.

This response is appealing, and it is the basis of much modern Bayesian practice. But it does not solve the foundational problem. It displaces it.

The prior over dependency structures is itself a probability distribution that must be specified. What goes into this prior? How do you determine the space of possible structures? How do you assign prior probabilities to each structure? These are individuation questions at a higher level of abstraction. The agent must individuate the *space of possible individuation schemes* and assign priors to each. This requires background knowledge about what kinds of dependencies are possible --- which is causal-structural knowledge of exactly the kind the framework was supposed to help produce.

Moreover, the hierarchical move presupposes that the correct structure is *in the hypothesis space*. If the agent's set of candidate structures does not include the true one --- if the true dependency structure is "unconceived" in the same sense that the true scientific theory may be unconceived --- then the hierarchical prior does not help. The agent ends up with a mixture over wrong structures, none of which captures the true dependencies. This is the catch-all problem, translated from the hypothesis space to the model-structure space.

The hierarchical response is a practical improvement. It is not a philosophical solution. It pushes the individuation problem up one level without eliminating it.

### 2.3 Asymmetry with Other Frameworks

We do not claim that the individuation problem is unique to Bayesianism. The problem is general. A critical rationalist designing an experiment must decide what counts as an independent test. A likelihoodist computing likelihood ratios must determine the dependency structure of the evidence. A frequentist must specify the sampling model. Jones (2018) demonstrates that Analysis of Competing Hypotheses (ACH), a structured analytic technique used in intelligence analysis, yields different outputs depending on how evidence is individuated. Every epistemological framework that processes empirical evidence must, at some point, confront the question of how that evidence is structured.

The asymmetry we claim is not that Bayesianism faces the individuation problem while other frameworks do not, but that the *consequences* of the problem differ across frameworks --- and that Bayesianism's consequences are distinctively severe. Different frameworks respond to individuation uncertainty differently, and some responses are more forgiving than others.

#### Critical Rationalism

A critical rationalist in the Popperian tradition evaluates hypotheses by attempting to refute them. The methodology does not require computing a definite posterior probability. When faced with individuation uncertainty, the critical rationalist can say: "I do not know whether these observations are independent, so I hold my corroboration assessment tentatively and seek further tests designed to resolve the question. If the observations are independent, my hypothesis has survived three independent tests and is well-corroborated. If they are not, it has survived only one test (with three measurements of the same underlying quantity), and is less well-corroborated."

This response is not cost-free. The critical rationalist still exercises judgment about what counts as an independent test --- the individuation problem does not vanish. But the framework permits her to hold that judgment tentatively, to flag the uncertainty explicitly in her assessment, and to direct future inquiry toward resolving the individuation question rather than being forced to answer it now. The critical rationalist's corroboration assessment is acknowledged as conditional on the individuation being correct, and this conditionality is expressible within the framework.

A Bayesian might respond that producing a precise number, even one with unknown accuracy, is better for decision-making than producing no number at all. We address this concern in Section 5.4, where we argue that false precision can lead to worse decisions than honest uncertainty.

#### Likelihoodism

Likelihoodism, as developed by Royall (1997), compares likelihoods without committing to priors or posteriors. The evidential content of an observation $E$ regarding hypotheses $H_1$ and $H_2$ is given by the likelihood ratio:
$$\frac{P(E \mid H_1)}{P(E \mid H_2)}$$

Likelihoodism still requires likelihoods, and therefore still requires assumptions about the evidence structure --- the individuation problem applies here too. But the framework is more tolerant of individuation uncertainty in the following sense: a likelihoodist can report the likelihood ratio under *each* candidate individuation and leave it to the consumer of the analysis to assess which individuation is correct. The likelihoodist does not need to weight the individuation schemes by prior probabilities and combine them into a single number. She can present a range: "Under independence, the likelihood ratio favours $H_1$ by 100:1. Under the correlated model, the ratio favours $H_1$ by 5:1. The evidence is strong for $H_1$ either way, but how strong depends on the dependency structure."

A Bayesian running a sensitivity analysis can do something similar: compute posteriors under each candidate individuation and report the range. This is a legitimate and valuable practice. The difference is that for the likelihoodist, reporting a range *is* the framework's output --- the analysis is complete. For the Bayesian committed to precise credences, the range is a diagnostic tool that must ultimately be collapsed into a single posterior if the framework's norms are to be satisfied. This distinction matters when individual uncertainty is unresolvable with available knowledge.

This is not a complete solution for the likelihoodist --- she still needs the individuation question resolved for some purposes --- but the framework can present an honest range as its final output rather than requiring a commitment to a point estimate.

#### The Specific Asymmetry

The asymmetry, then, is not that Bayesianism faces an individuation question while other frameworks do not. It is that the framework's commitment to precise posteriors updated by conditionalization forces a definite answer to that question, and --- as the Undetectability result (Section 3.4) will show --- its diagnostic criteria cannot detect when the answer is wrong.

A posterior $P(H \mid E)$ is a single real number between 0 and 1. Computing it requires a definite prior $P(H)$, a definite likelihood $P(E \mid H)$, and a definite marginal $P(E)$ --- all of which presuppose that $E$ has been individuated and its dependency structure specified. A Bayesian agent who says "I don't know whether my evidence is independent" does not have a well-defined posterior. She must either commit to an independence assumption (and risk the kind of error we have demonstrated) or place a prior over independence structures (which, as we argued, displaces the problem without resolving it). The Bayesian framework demands a definite probability, and producing a definite probability requires a definite individuation.

A critical rationalist who is uncertain about the dependency structure can hold her corroboration assessment tentatively. A likelihoodist can report a range of likelihood ratios under different individuation assumptions. A Bayesian epistemologist, committed to precise credences updated by conditionalization, must commit to a definite posterior --- and the Undetectability result (Section 3.4) shows that this definite posterior will be internally coherent regardless of whether the individuation is correct. The problem is not that Bayesianism faces an individuation question; it is that the framework's commitment to precise posteriors forces a definite answer to that question, and its internal consistency checks cannot signal when that answer is wrong.

#### The Imprecise Probability Response

The imprecise probability response (Walley 1991) partially addresses this asymmetry by allowing a set of posteriors rather than a point value. We regard this as a genuine response that concedes the force of the individuation concern for precise-credence Bayesianism. An agent who reports an interval of posteriors indexed by different individuation assumptions is making an honest acknowledgment of the problem.

Our critique targets orthodox, precise-credence Bayesianism specifically --- the view that rational credences are point-valued probabilities updated by conditionalization. The imprecise probability response concedes the core point: that the standard Bayesian framework cannot determine a unique posterior without resolving the individuation problem.

But the concession is significant: it abandons a central feature of the Bayesian programme. The claim that rational belief can be represented by a single probability function, updated by conditionalization, is what distinguishes Bayesian epistemology from its competitors. If individuation uncertainty forces us to imprecise probabilities, then Bayesianism in its orthodox form is not self-sufficient for the cases that matter most.

### 2.4 Relationship to the Old Evidence Problem

The evidence individuation problem is distinct from, but thematically related to, the old evidence problem introduced by Glymour (1980). The old evidence problem concerns *when* evidence counts: if an observation $E$ was known before a theory $H$ was formulated, then $P(E) \approx 1$ and $P(H \mid E) \approx P(H)$ --- the already-known evidence provides no confirmation, even when the theory was designed to explain it. Einstein's general relativity explaining the anomalous precession of Mercury's perihelion is the canonical example: the precession was known for decades before GTR was proposed, yet most physicists regard it as strong evidence for the theory.

The individuation problem concerns *what* counts as one piece of evidence. The old evidence problem asks: given that you know the precession of Mercury, how much should it confirm GTR? The individuation problem asks: given that you observe a patient with fever, rash, and joint pain, is that one observation or three?

The two problems are distinct in their structure and in their proposed solutions. The old evidence problem has generated a substantial literature, including Garber's (1983) proposal that what confirms the theory is not $E$ itself but the *discovery that $H$ entails $E$*. The individuation problem has received scattered attention (see Section 1.4) but has not been unified into a systematic objection or given formal teeth.

However, the connection between the two is closer than is generally recognised. Earman (1992, pp. 132--133) comes nearest to our concern in his discussion of "New Theories and Doubly Counting Evidence." He observes that when a new theory $T$ is proposed in light of evidence $E$, "it would seem to be double counting the evidence to take it to confirm $T$" in the sense of raising the probability of $T$ --- since the prior assignments already reflect $E$. Earman goes further, suggesting that "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted" (p. 133). This is a striking recognition of the double-counting principle, but Earman frames it narrowly: it arises only when new theories are introduced and old evidence is reassessed. Our argument shows that the double-counting problem is far more general. It arises whenever observations share a common cause, whenever information cascades echo a single source, whenever studies draw on overlapping data --- regardless of whether any theory is new. The "methodological truism" Earman identifies is indeed a truism, but Bayesianism provides no internal mechanism for enforcing it.

The problems share a deep theme: Bayesianism's treatment of evidence is underspecified. The framework tells you how to process evidence once you have it in the right form --- once you know what it is ($E$), when it counts (the old evidence problem), and how it decomposes (the individuation problem). But it does not tell you how to get the evidence into the right form. It is, to borrow a metaphor, a superb calculator that presupposes someone else has entered the correct numbers.

### 2.5 The Belief Individuation Parallel

The evidence individuation problem has a close structural analogue on the belief side of the Bayesian ledger. Moretti and Akiba (2007) demonstrated that all major probabilistic measures of coherence --- including those of Lewis, Shogenji, Olsson, Fitelson, and Bovens and Hartmann --- are sensitive to how beliefs are individuated. Moretti and Akiba demonstrate that logically equivalent belief sets --- representing the same propositional content --- can receive drastically different coherence scores depending on how the beliefs are individuated into separate propositions. Their analysis shows this sensitivity affects all major probabilistic coherence measures.

Moretti and Akiba conclude that any measure of coherence sensitive to the number of beliefs in the set is sensitive to belief individuation (2007), and since all probabilistic coherence measures are so sensitive, no probabilistic coherence measure is robust to individuation.

Our argument is the evidence-side counterpart to theirs. Where Moretti and Akiba showed that *belief* individuation affects coherence assessments, we show that *evidence* individuation affects posterior probabilities. The parallels are precise:

| Feature | Moretti & Akiba (beliefs) | Our argument (evidence) |
|:--------|:--------------------------|:------------------------|
| What is individuated | Beliefs / propositions | Observations / evidence items |
| What it affects | Coherence scores | Posterior probabilities |
| Source of sensitivity | Splitting one belief into logically equivalent parts changes the score | Treating correlated evidence as independent changes the posterior |
| Internal detectability | No --- coherence measures give a definite (wrong) answer | No --- posteriors pass all self-consistency checks |
| Proposed solution | None from within probabilistic coherence theory | None from within Bayesian epistemology |

The parallel is significant for two reasons. First, it shows that the individuation problem is not a quirk of our particular argument but a structural feature of probabilistic frameworks: whenever a probabilistic quantity depends on how inputs are counted, individuation matters, and the framework does not determine the individuation. Second, it extends the reach of the problem. Moretti and Akiba's result is about *assessing* beliefs for coherence; ours is about *forming* beliefs through conditionalization. The evidence individuation problem thus affects the core engine of Bayesian epistemology, not just an auxiliary measure.

The Bayesian might respond that the belief individuation problem is merely about coherence measures, which are peripheral to the Bayesian programme, while the evidence individuation problem we raise might similarly be peripheral. But this response misses the structural point. The evidence individuation problem does not affect a peripheral measure --- it affects the *posterior probability itself*. And the posterior is not peripheral to Bayesianism; it is the central output of the framework. If the posterior depends on an individuation that the framework cannot determine, the framework's central output is underdetermined.

There is a further asymmetry that makes the evidence case worse. In the belief individuation case, the agent at least has access to her own beliefs and can, in principle, reflect on whether she has individuated them correctly. She might notice that she is counting the same proposition twice under different descriptions. In the evidence individuation case, the agent may have no access to the causal structure that determines the correct individuation. Whether fever and rash share a common inflammatory cause is a fact about the world, not about the agent's mental states. The agent cannot resolve the individuation question by introspection; she needs empirical knowledge of causal structure --- the very knowledge that Bayesian updating was supposed to help her acquire.

### 2.6 What This Section Establishes

We have argued for a single thesis: Bayesian epistemology, construed as a self-sufficient account of rational belief revision, is foundationally incomplete. The framework requires evidence to arrive pre-individuated --- with the dependency structure among observations specified --- and it provides no internal procedure for performing this individuation.

The standard responses either presuppose the knowledge in question ("use the correct joint likelihood"), displace the problem to a higher level ("use hierarchical models"), or require stepping outside the Bayesian framework ("determine independence empirically" through model comparison and causal discovery). None of these establishes that Bayesian conditionalization is self-sufficient.

The individuation problem is not unique to Bayesianism --- every framework that processes empirical evidence faces it. But the *consequences* of the problem are distinctively severe for precise-credence Bayesianism. Critical rationalism can hold corroboration assessments tentatively, conditional on the individuation being correct. Likelihoodism can report a range of likelihood ratios under different individuations. Bayesianism must commit to a definite posterior, and a definite posterior requires a definite individuation --- one that the framework's own consistency checks cannot validate.

We have not yet shown that *getting the individuation wrong* is catastrophic. One might grant the gap and argue that it is a manageable limitation --- agents can use reasonable judgment, consult domain experts, and muddle through. The next section argues that this sanguine view is mistaken: the consequences of misindividuation are not merely suboptimal but arbitrarily distorted, and they are invisible to every internal consistency check the Bayesian framework provides.

### References

- Bovens, Luc, and Stephan Hartmann (2003). *Bayesian Epistemology*. Oxford University Press.
- Carnap, Rudolf (1950). *Logical Foundations of Probability*. University of Chicago Press.
- Earman, James (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Fitelson, Branden (2001). "A Bayesian Account of Independent Evidence with Applications." *Philosophy of Science* 68 (Proceedings): S123--S140. [PhilPapers](https://philpapers.org/rec/FITABA)
- Garber, Daniel (1983). "Old Evidence and Logical Omniscience in Bayesian Confirmation Theory." In J. Earman (ed.), *Testing Scientific Theories*. Minnesota Studies in the Philosophy of Science, vol. 10. University of Minnesota Press, pp. 99--131.
- Glymour, Clark (1980). *Theory and Evidence*. Princeton University Press.
- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." *Intelligence and National Security* 33(2): 273--289. DOI: [10.1080/02684527.2017.1395948](https://doi.org/10.1080/02684527.2017.1395948)
- Moretti, Luca, and Ken Akiba (2007). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." *Synthese* 154(1): 73--95. DOI: [10.1007/s11229-005-0193-0](https://doi.org/10.1007/s11229-005-0193-0)
- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" *Philosophy of Science* 74(5): 691--701. [Cambridge](https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/does-evidential-variety-depend-on-how-the-evidence-is-described/5EFD8FBAB2D62F44595EFFF96888CDA9)
- Pearl, Judea (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.
- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript (Pollock died in 2009; the paper was never published). [PDF](https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf)
- Royall, Richard (1997). *Statistical Evidence: A Likelihood Paradigm*. Chapman & Hall/CRC.
- Spirtes, Peter, Clark Glymour, and Richard Scheines (2000). *Causation, Prediction, and Search* (2nd ed.). MIT Press.
- Titelbaum, Michael G. (2022). *Fundamentals of Bayesian Epistemology*, Vols. 1--2. Oxford University Press.
- Walley, Peter (1991). *Statistical Reasoning with Imprecise Probabilities*. Chapman & Hall.
