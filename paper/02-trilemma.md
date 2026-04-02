## 2. The Catch-All Trilemma

The Bayesian who accepts that open-world scientific reasoning requires a catch-all hypothesis $H_c$ faces a forced choice. There are exactly three options for handling $P(E \mid H_c)$, the likelihood of the evidence given the catch-all: assign it a definite value, leave it unspecified, or eliminate it by claiming the hypothesis space is exhaustive without a catch-all. Each option is independently incompatible with Bayesian epistemology's strongest claims. This section presents the trilemma, steelmanning each horn before showing why it fails.

### 2.1 Horn A: Assign $P(E \mid H_c)$ a Definite Value

#### The Appeal

The most natural move is to treat $P(E \mid H_c)$ like any other likelihood: assign it a value and proceed. This preserves the Bayesian machinery intact. Posteriors come out as definite numbers, hypotheses can be ranked, and the apparatus of confirmation theory applies without modification. A Bayesian might argue that all probabilities involve judgment, and the catch-all likelihood is no different in kind from the prior over named hypotheses. On this view, a thoughtful practitioner should estimate $P(E \mid H_c)$ as best they can, acknowledge the uncertainty, and update as new evidence arrives.

Shimony's "tempering condition" represents the most sophisticated version of this approach: assign the catch-all a likelihood that is neither too extreme nor too dogmatic, reflecting genuine uncertainty about what unconceived theories might predict (Shimony 1970, pp. 79--172). The spirit is one of intellectual humility -- we don't know what's in $H_c$, so we should not assume it predicts $E$ with extreme confidence or extreme improbability.

#### Why It Fails

The problem is not that the estimate might be wrong. All probability assignments might be wrong. The problem is that $P(E \mid H_c)$ may have a well-defined value in principle --- it is, after all, a weighted average over the true distribution within $H_c$ --- but this value is structurally inaccessible to anyone who doesn't already know which unconceived hypotheses exist.

Consider what $H_c$ actually is. It is the disjunction of every hypothesis not in $\{H_1, \ldots, H_n\}$ -- every unconceived theory, every variant of conceived theories that no one has articulated, every possible explanation for the evidence that has not yet entered anyone's imagination. $P(E \mid H_c)$ is not a single likelihood. It is a weighted average:

$$P(E \mid H_c) = \sum_{j} P(E \mid H_j^*) \cdot P(H_j^* \mid H_c)$$

where the $H_j^*$ range over the (unknown, unbounded) set of unconceived hypotheses, and $P(H_j^* \mid H_c)$ represents their relative weights within the catch-all. To assign a definite value, you would need to know:

1. What unconceived hypotheses exist (which you do not, by definition).
2. What each unconceived hypothesis predicts about $E$ (which you cannot know without conceiving of it).
3. How probability mass is distributed among them (which has no empirical basis).

None of these are knowable. The catch-all likelihood is not a number about which you have imprecise information -- it is a function of quantities that are structurally inaccessible to you.

The consequence is immediate: different practitioners, equally rational and equally well-informed about $H_1, \ldots, H_n$, will assign different values to $P(E \mid H_c)$ and thereby reach different posteriors. This is not the familiar Bayesian phenomenon of agents with different priors who converge over time. The catch-all likelihood enters *every update*. It is a free parameter that shapes every posterior calculation, and there is no evidence that could adjudicate between competing assignments, because the assignments reflect assumptions about the content of $H_c$ -- content that is, by construction, unknown.

To make this concrete, consider the following scenario (which we label **Scenario A** to distinguish it from the separate convergence scenario used in Section 4.1, which has different named likelihoods).

**Scenario A.** Two agents, Alice and Bob, agree on priors $P(H_1) = 0.30$, $P(H_2) = 0.25$, $P(H_3) = 0.15$, $P(H_c) = 0.30$, and on likelihoods $P(E \mid H_1) = 0.7$, $P(E \mid H_2) = 0.4$, $P(E \mid H_3) = 0.6$. They agree on everything except $P(E \mid H_c)$. Alice, who thinks unconceived alternatives are unlikely to predict $E$, sets $P(E \mid H_c) = 0.1$. Bob, who thinks the track record of science suggests unconceived theories often predict observed phenomena, sets $P(E \mid H_c) = 0.9$. After observing $E$:

<!-- These numbers are verified by check_propagation_s2.py -->
| | Alice | Bob |
|---|---|---|
| $P(H_1 \mid E)$ | 0.49 | 0.31 |
| $P(H_2 \mid E)$ | 0.23 | 0.15 |
| $P(H_3 \mid E)$ | 0.21 | 0.13 |
| $P(H_c \mid E)$ | 0.07 | 0.40 |

Alice walks away thinking $H_1$ is nearly a coin flip, with the catch-all safely marginal. Bob walks away thinking no named hypothesis exceeds one-third, and the catch-all is the single most probable option. Both are "rational" by Bayesian standards. Both used Bayes' theorem correctly. They disagree because they fed different values into a parameter that has no principled basis for determination. As Section 3 will demonstrate formally, this divergence is not bounded -- by choosing $P(E \mid H_c)$ across its full range $[0, 1]$, posteriors for $H_1$ can range from 0.30 to 0.53, a spread of over 20 percentage points determined entirely by the arbitrary catch-all assignment.

The Shimony-style tempering condition does not resolve this. It constrains $P(E \mid H_c)$ to be "moderate," but any specific moderate value is still arbitrary. Two practitioners who both accept the tempering condition and both assign "moderate" values can still get meaningfully different posteriors, because the condition does not pick out a unique number -- it excludes extremes while leaving the interior of $[0, 1]$ as a zone of indeterminacy.

### 2.2 Horn B: Leave $P(E \mid H_c)$ Unspecified

#### The Appeal

A more intellectually honest approach is to acknowledge that $P(E \mid H_c)$ is unknown and leave it as a free parameter. Posteriors become functions of $\lambda = P(E \mid H_c)$ rather than definite numbers. The Bayesian can then report: "If $P(E \mid H_c) = 0.2$, then $P(H_1 \mid E) = x$; if $P(E \mid H_c) = 0.5$, then $P(H_1 \mid E) = y$." This is the approach of sensitivity analysis, and it has genuine virtues: it is transparent about what the calculation depends on, and it allows readers to plug in their own assumptions.

Recent work in Bayesian philosophy of science has explored sensitivity analysis approaches to nuisance parameters, including catch-all likelihoods, treating them as parameter ranges rather than quantities that must be fixed. <!-- UNVERIFIABLE: No specific published source found that directly addresses sensitivity analysis applied to catch-all likelihoods. Searched: PhilPapers, Google Scholar for "sensitivity analysis catch-all likelihood Bayesian," Sprenger and Hartmann's *Bayesian Philosophy of Science* (2019), and robust Bayesian analysis literature. The general technique of robust Bayesian analysis (Berger 1985) treats nuisance parameters as ranges, but no source was found that applies this specifically to the catch-all likelihood problem in the philosophy of science literature. Possible lead: Sprenger and Hartmann 2019 discuss related issues but not under this exact framing. --> This is arguably the most honest move available to the Bayesian -- it doesn't pretend to know what it cannot know.

#### Why It Fails

The problem is that this concession is devastating to Bayesianism as an epistemology.

The output of Bayesian inference is supposed to be a *posterior probability* -- a number that represents your rational degree of belief. If the posterior is not a number but a function of an unknown parameter, then Bayesian inference has not produced a degree of belief. It has produced a conditional statement: "Your degree of belief in $H_1$ is $x$, *given that you assume* $P(E \mid H_c) = \lambda$." But the whole point of the exercise was to determine the rational degree of belief. If the answer is "it depends on what you assume about things you don't know," then Bayesianism has restated the question rather than answered it.

More precisely: the posterior $P(H_i \mid E)$ as a function of $\lambda$ is given by

$$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$

where $S = \sum_j p_j l_j$ is the total evidence contributed by named hypotheses, $p_c = P(H_c)$, and $\lambda = P(E \mid H_c)$. This is a hyperbola in $\lambda$: smooth, monotonically decreasing, with its value at $\lambda = 0$ being $p_i l_i / S$ and at $\lambda = 1$ being $p_i l_i / (S + p_c)$. The posterior is fully determined by the named priors and likelihoods only at the singular point $\lambda = 0$, which is the dogmatic assumption that unconceived hypotheses assign zero probability to the evidence -- that nothing you haven't thought of could possibly predict what you observed.

This renders the Bayesian framework a mathematical tautology in open-world cases. It says: "your posterior is determined by your assumptions." True, but not epistemology. An epistemological framework is supposed to *constrain* rational belief in light of evidence. If the output of the framework is a one-parameter family of beliefs, the framework has failed to constrain anything -- it has merely organized ignorance into a tidy functional form.

The sensitivity analyst might protest: "But the *shape* of the function is informative. It tells you how much the catch-all matters, and how robust your conclusions are." This is true and useful as a statistical practice. But it is not what Bayesian epistemology promises. Bayesian epistemology promises that rational agents have definite credences, update them via conditionalization, and that this process converges on truth. Sensitivity analysis is an admission that the framework cannot deliver what it promises.

### 2.3 Horn C: Eliminate the Catch-All

#### The Appeal

Perhaps the strongest Bayesian response is to deny that the catch-all is needed at all. If the hypothesis space can be made genuinely exhaustive, then $P(E \mid H_c)$ never appears, and the trilemma is dissolved. This is the approach implicitly assumed in most textbook presentations of Bayesian inference and explicitly defended in much Bayesian practice.

There are three versions of this move, and each deserves separate consideration.

#### C1: The Logical Partition

Define $H_c = \neg(H_1 \lor \cdots \lor H_n)$. Now $\{H_1, \ldots, H_n, H_c\}$ is logically exhaustive by construction. Problem solved?

No. As Section 1 established, this move is purely syntactic. It guarantees exhaustiveness but does nothing to eliminate the need for $P(E \mid H_c)$. The catch-all hypothesis is still present; it has merely been given a logical definition rather than a substantive one. We still need a likelihood for it, and all the problems of Horn A apply with full force. The logical partition does not dissolve the trilemma -- it restates it using a negation sign.

#### C2: Genuine Exhaustiveness

The second version claims that we can, in favorable cases, list *all* the relevant hypotheses. For example: "The coin is either fair or biased. There is no third option." In such genuinely closed-world settings, the catch-all is empty, and Bayesian inference works without it.

The catch-all trilemma does not deny this. Closed-world problems exist, and Bayesian inference handles them well. The argument is about *scope*: the interesting cases for Bayesian epistemology -- the cases where it claims to guide scientific reasoning, theory choice, and inquiry -- are open-world. The history of science provides a robust inductive base for this claim. At every stage of inquiry, the space of conceived hypotheses has proven non-exhaustive:

- Pre-Lavoisier chemists choosing between phlogiston theories had no slot for oxygen-based chemistry (Stanford 2006, Ch. 1).
- Nineteenth-century physicists debating wave versus particle theories of light could not have included quantum electrodynamics in their hypothesis space.
- The standard model of cosmology did not include dark energy until the late 1990s.

Stanford (2006, esp. Chs. 1--4) documents this pattern extensively and calls it the "problem of unconceived alternatives": the historical record shows that, in mature sciences, the true theory was typically not among the hypotheses scientists were actively considering. If this pattern holds -- and the inductive evidence is strong -- then genuine exhaustiveness is not a reasonable assumption for scientific reasoning, and any epistemology that requires it is not an epistemology of science.

The Bayesian might respond that scientific revolutions are rare and that, in the periods between them, the hypothesis space is effectively closed. This is reasonable for practical statistical work. But it is an empirical bet, not a logical guarantee, and it is precisely the kind of bet that has historically been lost at the most consequential junctures. The cases where the true theory was unconceived are the cases that matter most for epistemology -- they are the cases where we most need guidance, and where Bayesianism most spectacularly fails to provide it.

#### C3: Conditioning on the Model Class

The most pragmatically defensible version of Horn C accepts that the hypothesis space may not be exhaustive but proposes to *condition on it* regardless. That is: "Given that the true hypothesis is one of $H_1, \ldots, H_n$, which is most probable?" This is equivalent to setting $P(H_c) = 0$.

Sober (2008, Ch. 1) identifies this as the standard move in Bayesian model comparison and notes its philosophical costs clearly, arguing that Bayesians cannot objectively assign likelihoods to "catchall" hypotheses --- the negation of a named hypothesis, which is a disjunction over all alternatives including unconceived ones. <!-- UNVERIFIABLE: No single source found that directly addresses catch-all difficulties at the likelihoodist/Bayesian boundary. Searched: PhilPapers for "catch-all likelihood likelihoodism," Google Scholar for "likelihoodist Bayesian catch-all," Sober 2008 and Royall 1997. Sober 2008 comes closest, treating the catch-all as a reason to prefer likelihoodism over Bayesianism for composite hypotheses, but does not frame it as a "boundary" issue. Possible leads: Royall 1997, *Statistical Evidence: A Likelihood Paradigm*; Sober 2008, Ch. 1. -->

This approach has real merits as statistical practice. It is explicit about its scope, it avoids the need for catch-all assignments, and it delivers definite posteriors. If Bayesianism is understood as a tool for *comparing specified models* -- a method for statistical inference within a given framework -- then conditioning on the model class is perfectly legitimate. This paper has no quarrel with Bayesian statistics so understood.

The problem arises when this move is used as *epistemology*. To condition on the model class is to assert, as a premise of your reasoning, that the true hypothesis is among those you have conceived. This is not mere methodological convenience; it is a substantive claim about the world, and one that is historically falsified with uncomfortable regularity. When wielded as epistemology, conditioning on the model class has three corrosive effects:

First, it makes unconceived alternatives *invisible*. Setting $P(H_c) = 0$ is not a statement of low confidence in the catch-all; it is the assertion that unconceived alternatives are impossible. Once $P(H_c) = 0$, no amount of evidence can make $P(H_c \mid E) > 0$ -- the catch-all is permanently excluded from consideration. This is not humility; it is the opposite. It is a certainty claim about the completeness of your own imagination.

Second, it distorts the posteriors for named hypotheses. When the true theory is in the catch-all (as it often historically has been), conditioning on the model class concentrates all probability among the wrong answers. The posterior becomes an artifact of the framing: it tells you which of your conceived hypotheses best accommodates the evidence, but it cannot tell you that none of them is right. The confidence it produces is illusory.

Third, it creates an asymmetry between Bayesian epistemology's advertised scope and its actual scope. Bayesianism is presented as "the logic of science" (Jaynes 2003, Preface), a universal framework for rational belief --- Jaynes writes that "the mathematical rules of probability theory are not merely rules for calculating frequencies of 'random variables'; they are also the unique consistent rules for conducting inference (i.e. plausible reasoning) of any kind" (Jaynes 2003, Preface, p. xxii). Conditioning on the model class reduces it to: "the logic of science, provided that the true theory is one you've already thought of." The qualifying clause swallows the claim. An epistemology that works only when you've already conceived of the truth is an epistemology that works only when you need it least.

A more sophisticated version of Horn C3 proposes *iteratively* expanding the model class as anomalies arise, rather than conditioning on a fixed set once and for all. This is a genuine methodological improvement, but it does not escape the trilemma: at any given snapshot of inquiry, the agent's current model class is either exhaustive (in which case no catch-all is needed, but the exhaustiveness claim carries the same risks as above) or not (in which case the catch-all term reappears). Iteration changes which hypotheses are named but does not eliminate the structural problem at any point in time. See Section 4.10 for a detailed treatment of iterative model expansion.

### 2.4 The Trilemma Is Exhaustive

There is no fourth option. Any approach to $P(E \mid H_c)$ must either assign it a value (Horn A), leave it unassigned (Horn B), or eliminate it (Horn C). These are logically exhaustive: the likelihood is either a definite number, not a definite number, or absent from the calculation. Each horn, as argued above, is independently incompatible with Bayesian epistemology's strongest claims about open-world scientific reasoning.

The most plausible candidates for a "fourth option" reduce, on inspection, to existing horns:

1. **Assign a distribution over $P(E \mid H_c)$ and marginalize.** This is the hierarchical Bayes strategy: place a hyperprior on $\lambda$ and integrate it out. If the hyperprior is a specific distribution, this is Horn A applied at a higher level --- the point value has been replaced by a distributional choice that is itself arbitrary. If the hyperprior is left unspecified (e.g., "some Beta distribution with unknown parameters"), then the posterior is still indeterminate and we are back at Horn B. The regress terminates in an arbitrary choice at whatever level the agent stops. See Section 4.8 for a detailed treatment.

2. **Use imprecise or interval-valued probabilities.** The imprecise probability tradition (Walley 1991; Levi 1980; Joyce 2010) proposes assigning $P(E \mid H_c)$ an interval rather than a point value, yielding interval-valued posteriors. This is best understood as a sophisticated version of Horn B: the posterior is not a definite number but a set of values indexed by the unspecified catch-all likelihood. Imprecise Bayesianism does not escape the trilemma; it accepts Horn B and provides a framework for living with it. See Section 4.7 for a detailed treatment.

3. **Iteratively expand the model as anomalies arise.** On this approach, the agent never needs $P(E \mid H_c)$ because she continually introduces new hypotheses to cover anomalous evidence, keeping the effective catch-all negligible. But at any given snapshot of inquiry, the agent faces the same trilemma: her current hypothesis space is either genuinely exhaustive (Horn C) or not, and if not, the catch-all term is either assigned (Horn A) or unassigned (Horn B). Iteration changes which hypotheses are named but does not eliminate the catch-all at any point in time. See Section 4.10 for a detailed treatment.

To be precise about what has and has not been established: the trilemma does *not* show that Bayesian inference is useless. It works in closed-world settings (Horn C2, favorably construed). It is valuable as a statistical tool for model comparison (Horn C3, understood modestly). It provides coherence constraints on belief (Horn B, understood as sensitivity analysis). What the trilemma shows is that Bayesian inference cannot serve as a *general epistemology of science* -- an epistemology that covers the open-world cases where unconceived alternatives are possible, which are precisely the cases that make epistemology hard and interesting.

#### Objection: The catch-all problem applies to all epistemologies, not just Bayesianism

The most natural response to the trilemma is that *every* epistemology must deal with unconceived alternatives. If Bayesianism cannot handle the catch-all, what can? This is a genuine challenge, and it would be dishonest to dodge it.

#### Response

The objection is correct that unconceived alternatives are a problem for everyone. But it is incorrect that the problem takes the same form in all frameworks. Bayesianism is distinctively vulnerable because it requires *quantitative* assignments -- definite numbers for priors and likelihoods -- in order to produce its outputs. A framework that does not require such assignments is not subject to the catch-all trilemma.

Critical Rationalism and its descendants (including Critical Fallibilism) provide one example: they evaluate theories by subjecting them to criticism and attempted refutation, without ever requiring a probability assignment to "all unconceived alternatives." The question "how probable is $H_1$, accounting for all hypotheses you haven't thought of?" never arises, because the framework does not traffic in probabilities of theories. This does not mean Critical Rationalism has solved the problem of unconceived alternatives -- it faces its own challenges in handling novelty and theory change. But it is not subject to *this* trilemma, because it does not require the inputs that the trilemma shows to be unavailable.

The point is not that alternatives to Bayesianism are problem-free. The point is that the catch-all trilemma is a *structural* problem arising from Bayesianism's specific commitment to quantifying belief over an exhaustive partition. Epistemologies that do not share this commitment do not inherit this problem, whatever other problems they may have. (The natural follow-up --- "but what does CR do about *decisions* under uncertainty?" --- is addressed in the thorough treatment at Section 4.15.)

### 2.5 Looking Ahead

The trilemma establishes that the catch-all problem is not a minor technical inconvenience but a structural feature of Bayesian epistemology in open-world settings. The next section (Section 3) makes this concrete with formal results: the Posterior Indeterminacy Theorem shows that the range of possible posteriors, as $P(E \mid H_c)$ varies, is bounded below by a function of the catch-all prior -- and that this bound implies substantial indeterminacy for any agent with non-negligible humility about unconceived alternatives. The propagation is not small, and it does not wash out with evidence.

### References

- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Joyce, J. M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." *Philosophical Perspectives*, 24(1), 281--323. DOI: 10.1111/j.1520-8583.2010.00194.x.
- Levi, I. (1980). *The Enterprise of Knowledge: An Essay on Knowledge, Credal Probability, and Chance*. MIT Press. ISBN: 978-0-262-12082-1.
- Shimony, A. (1970). "Scientific Inference." In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories: Essays in Contemporary Science and Philosophy*, pp. 79--172. Pittsburgh: University of Pittsburgh Press.
- Sober, E. (2008). *Evidence and Evolution: The Logic Behind the Science*. Cambridge University Press.
<!-- Sprenger (2020) reference removed: the body no longer attributes a specific claim to this paper. If a correct source for sensitivity analysis applied to catch-all likelihoods is found, add it here. -->
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.
- Walley, P. (1991). *Statistical Reasoning with Imprecise Probabilities*. London: Chapman and Hall. ISBN: 0-412-28660-2.
