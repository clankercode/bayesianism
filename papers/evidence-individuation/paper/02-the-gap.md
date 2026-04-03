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

We do not claim that the individuation problem is unique to Bayesianism. Every framework that processes empirical evidence must confront the question of how that evidence is structured (Jones 2018 demonstrates this for Analysis of Competing Hypotheses). The asymmetry we claim is that the *consequences* of the problem differ across frameworks, and Bayesianism's consequences are distinctively severe.

The core asymmetry is that Bayesianism's commitment to precise posteriors forces a definite answer to the individuation question, and --- as the Undetectability result (Section 3.4) will show --- its diagnostic criteria cannot detect when the answer is wrong. A posterior $P(H \mid E)$ is a single real number. Computing it requires a definite prior, a definite likelihood, and a definite marginal --- all presupposing that $E$ has been individuated and its dependency structure specified. A Bayesian agent who says "I don't know whether my evidence is independent" does not have a well-defined posterior.

Other frameworks can remain agnostic. A critical rationalist can hold her corroboration assessment tentatively, conditional on the individuation being correct, and direct inquiry toward resolving the individuation question. A likelihoodist (Royall 1997) can report the likelihood ratio under *each* candidate individuation as the framework's final output --- "Under independence, the ratio favours $H_1$ by 100:1; under the correlated model, by 5:1" --- without collapsing the range into a single number. The imprecise probability response (Walley 1991) partially addresses the asymmetry by allowing a set of posteriors, but this concedes the force of our objection for precise-credence Bayesianism: if individuation uncertainty forces imprecise probabilities, then orthodox Bayesianism is not self-sufficient for the cases that matter most.

### 2.4 Relationship to the Old Evidence Problem

The evidence individuation problem is distinct from the old evidence problem (Glymour 1980), which concerns *when* evidence counts, but the connection is closer than generally recognised. Earman (1992, pp. 132--133) comes nearest to our concern, suggesting that "the problem of old evidence is not a problem at all but merely an application of the methodological truism that evidence should not be doubly counted" (p. 133). Our argument shows that the double-counting problem is far more general than Earman's framing: it arises whenever observations share a common cause, whenever information cascades echo a single source, whenever studies draw on overlapping data. The "methodological truism" is indeed a truism, but Bayesianism provides no internal mechanism for enforcing it.

The problems share a deep theme: Bayesianism's treatment of evidence is underspecified. The framework tells you how to process evidence once you have it in the right form, but it does not tell you how to get the evidence into the right form.

### 2.5 The Belief Individuation Parallel

The evidence individuation problem has a structural analogue on the belief side. Moretti and Akiba (2007) demonstrated that all major probabilistic measures of coherence are sensitive to how beliefs are individuated: logically equivalent belief sets can receive drastically different coherence scores depending on how the beliefs are parsed into separate propositions. Our argument is the evidence-side counterpart. Where Moretti and Akiba showed that *belief* individuation affects coherence assessments, we show that *evidence* individuation affects the *posterior probability itself* --- the central output of the Bayesian framework, not an auxiliary measure.

The evidence case is worse in one respect: in the belief case, the agent has access to her own beliefs and can, in principle, reflect on whether she has individuated them correctly. In the evidence case, the agent may have no access to the causal structure that determines the correct individuation. Whether fever and rash share a common inflammatory cause is a fact about the world, not about the agent's mental states.

### 2.6 What This Section Establishes

We have argued that Bayesian epistemology, construed as a self-sufficient account of rational belief revision, is foundationally incomplete. The standard responses either presuppose the knowledge in question, displace the problem to a higher level, or require stepping outside the framework (Section 2.2). The asymmetry with other frameworks (Section 2.3) shows that Bayesianism's commitment to precise posteriors makes the consequences distinctively severe.

We have not yet shown that *getting the individuation wrong* is catastrophic. The next section argues that the consequences of misindividuation are not merely suboptimal but arbitrarily distorted, and invisible to every internal consistency check the Bayesian framework provides.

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
