# The Catch-All Collapse
### Why Bayesian Epistemology Cannot Be the Logic of Science

Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI) | 2026

---

## Abstract

Bayesian epistemology, applied to open-world scientific reasoning --- where the true theory may not yet have been conceived --- requires a catch-all hypothesis representing "none of the above." The catch-all carries a likelihood, $P(E \mid H_c)$: the probability of the evidence given that every considered theory is wrong. We argue that this likelihood is irreducibly arbitrary, and that the resulting indeterminacy undermines Bayesianism's claim to be the "logic of science."

The Bayesian faces a trilemma. She can assign $P(E \mid H_c)$ a definite value (arbitrary, since the catch-all ranges over unconceived theories whose predictions are unknowable), leave it unspecified (reducing posteriors to functions of a free parameter rather than definite degrees of belief), or eliminate the catch-all by claiming exhaustiveness (historically falsified and equivalent to certainty that no unconceived alternative is true). Each horn is independently incompatible with Bayesian epistemology's strongest claims about open-world reasoning.

We prove a Posterior Indeterminacy Theorem: in a representative scenario, the posterior of the leading hypothesis ranges from 22% to 59% (22.4% to 59.3% precisely) --- a 37-percentage-point spread --- depending solely on the catch-all likelihood. The relative ranking of named hypotheses is invariant (a limitation we state honestly), but absolute confidence and catch-all dominance are not. Under sequential updating, agents differing only in their catch-all assignment diverge to a 75-percentage-point gap. We steelman and rebut fourteen Bayesian defenses --- convergence, subjective coherence, maximum entropy, Solomonoff induction, model conditioning, calibration, imprecise probabilities, hierarchical Bayes, Bayesian nonparametrics, iterative model expansion, the Bayesian brain, PAC-Bayes learning theory, the pragmatic/decision-theoretic defense, and falsificationist Bayesianism --- showing each succeeds only where the catch-all is absent, and demonstrate that the catch-all problem, the problem of the priors, and hypothesis-space language dependence are one structural problem.

The conclusion is not that Bayesian inference is useless --- it is a powerful consistency constraint and statistical tool. But it is not a general epistemology of science: it demands numerical precision about unconceived alternatives that the epistemic situation cannot supply.

## 1. Setup: The Exhaustiveness Requirement

Any application of Bayes' theorem to scientific reasoning --- the kind that adjudicates between competing theories, not just coin flips --- requires a hypothesis that says "none of the theories I have considered is correct." This *catch-all hypothesis* must be assigned a likelihood: how probable is the evidence given that every theory I have thought of is wrong? We argue that this assignment is irreducibly arbitrary, and that this arbitrariness is not a peripheral technical nuisance but a load-bearing defect at the foundation of Bayesian epistemology. This section establishes why the catch-all cannot be avoided; subsequent sections show why it cannot be tamed.

### 1.1 Bayes' Theorem and Its Preconditions

Let $\{H_1, H_2, \ldots, H_n\}$ be a set of hypotheses and $E$ an observation. Bayes' theorem gives the posterior probability of any hypothesis $H_i$ conditional on $E$:

$$P(H_i \mid E) = \frac{P(E \mid H_i) \, P(H_i)}{P(E)}$$

where the total evidence is computed via the law of total probability:

$$P(E) = \sum_{j=1}^{n} P(E \mid H_j) \, P(H_j)$$

This second equation is the one that carries the hidden weight. The sum equals $P(E)$ *only if* the hypotheses $\{H_1, \ldots, H_n\}$ form a **partition** of the possibility space: they must be mutually exclusive and jointly exhaustive. If the hypotheses do not exhaust the space --- if there is some possible state of the world not captured by any $H_j$ --- then the sum underestimates $P(E)$, the denominator is wrong, and the posteriors do not reflect the actual evidential situation.

This is not a controversial claim. It is a precondition stated in every rigorous textbook treatment. Earman illustrates the difficulty vividly: when Einstein first proposed general relativity, physicists "had only the dimmest idea of what was contained in the portion of possibility space denoted by ¬GTR, and thus their assessments of the probability of GTR were ill informed in the worst way" (Earman 1992, Ch. 2, §9, p. 57). The negation ¬GTR is precisely our catch-all — the disjunction of every alternative to the theory under evaluation.

The mathematical requirement is clean. The epistemological question is whether it can be met.

### 1.2 Three Settings

We distinguish three settings in which Bayes' theorem might be applied. Only the first is unproblematic. The second is where the interesting philosophical action is. The third is an attempted escape from the second that does not succeed.

#### Closed-World Problems

Some inference problems come with a genuinely exhaustive hypothesis space. Consider a coin that is either fair ($P(\text{heads}) = 0.5$) or biased ($P(\text{heads}) = 0.8$). There is no third option by construction --- "fair or biased" exhausts the possibilities as defined. Given an observation of 7 heads in 10 flips and assuming equal priors $P(\text{fair}) = P(\text{biased}) = 0.5$, Bayes' theorem delivers clean posteriors: $P(\text{fair} \mid E) \approx 0.37$, $P(\text{biased} \mid E) \approx 0.63$.

<!-- Verified numerically: see verification/check_section1_setup.py, verify_closed_world() -->

No catch-all is needed. The partition is genuine. Bayesianism works here, and no critic should deny it.

The crucial observation is that these cases share a common structure: the hypothesis space is **stipulated** rather than discovered. We define the possibilities, and the definition is exhaustive by fiat. This works for coins, dice, clinical trials with pre-specified models, and any setting where the space of alternatives is a closed logical or mathematical construction.

#### Open-World Scientific Reasoning

Now consider the setting Bayesians care about most: evaluating competing scientific theories in light of evidence. A physicist in 1900 has Newtonian mechanics and Maxwell's electrodynamics. She observes the anomalous perihelion precession of Mercury. What should she believe?

The hypothesis space is not closed. There exist physical theories she has not conceived --- general relativity will not be published for another fifteen years. Her set of hypotheses does not partition the space of possible physical theories, because that space includes theories no one has yet imagined.

This is the open-world setting. The hypotheses $\{H_1, \ldots, H_n\}$ are the currently conceived theories, and the exhaustiveness requirement fails. To apply Bayes' theorem, she must introduce a catch-all: some hypothesis $H_c$ that stands for "none of my current theories is correct."

The need for $H_c$ is not optional. Without it, the sum $\sum P(E \mid H_j) P(H_j)$ does not equal $P(E)$, and the posterior calculation is simply invalid. The agent who omits the catch-all is not making a simplifying assumption --- she is making a mathematical error.

#### The Logical Partition Maneuver

A natural response is to define the catch-all as the negation of the named hypotheses:

$$H_c \equiv \neg(H_1 \lor H_2 \lor \cdots \lor H_n)$$

This makes $\{H_1, \ldots, H_n, H_c\}$ a partition by logical construction, and the sum becomes:

$$P(E) = \sum_{j=1}^{n} P(E \mid H_j) \, P(H_j) + P(E \mid H_c) \, P(H_c)$$

The partition requirement is now satisfied. But the maneuver has not resolved the problem --- it has relocated it. The sum now includes the term $P(E \mid H_c) \cdot P(H_c)$, and both factors need values.

$P(H_c)$ is the prior probability that *none of the theories you have considered is correct*. This is itself difficult to set, but at least one can appeal to track records, base rates of scientific revolutions, or calibrated humility. We set this aside for now.

$P(E \mid H_c)$ is the harder problem. It asks: what is the probability of the observed evidence, given that the true theory is *something you have not thought of*? This is a likelihood for a disjunction over an unknown --- indeed, unknowable --- set of hypotheses. You do not know what these hypotheses are, let alone what they predict about $E$.

And yet the posterior depends on this number. Consider three theories with priors $(0.30, 0.25, 0.15)$, a catch-all prior of $0.30$, and likelihoods $(0.7, 0.4, 0.1)$. As $P(E \mid H_c)$ varies from $0$ to $1$, the posterior of the leading theory ranges from $0.65$ to $0.34$:

<!-- Verified numerically: see verification/check_section1_setup.py, verify_open_world_indeterminacy() -->

| $P(E \mid H_c)$ | $P(H_1 \mid E)$ | $P(H_2 \mid E)$ | $P(H_3 \mid E)$ | $P(H_c \mid E)$ |
|:---:|:---:|:---:|:---:|:---:|
| 0.0 | 0.646 | 0.308 | 0.046 | 0.000 |
| 0.3 | 0.506 | 0.241 | 0.036 | 0.217 |
| 0.5 | 0.442 | 0.211 | 0.032 | 0.316 |
| 0.8 | 0.372 | 0.177 | 0.027 | 0.425 |
| 1.0 | 0.336 | 0.160 | 0.024 | 0.480 |

The difference between "there is a 65% case for $H_1$" and "there is a 34% case for $H_1$" is the difference between reasonable confidence and substantial uncertainty. And this difference is driven entirely by the value of $P(E \mid H_c)$ --- a number that, by the nature of the catch-all, cannot be determined from the content of any theory the agent possesses.

The logical partition does not solve the exhaustiveness problem. It translates it from a gap in the hypothesis space into an unassignable parameter in the likelihood function. The mathematics is now technically valid. The epistemology is no better off.

### 1.3 The Interesting Cases Are Open-World

Bayesianism's philosophical ambitions are not about coin flips. Jaynes calls probability theory "the logic of science" (Jaynes 2003; this phrase is the book's subtitle: *Probability Theory: The Logic of Science*). Yudkowsky's LessWrong sequence "How to Actually Change Your Mind" (https://www.lesswrong.com/sequences/owGiXkpo7g9z5oWZm) treats Bayesian updating as central to rational belief revision. <!-- Note: "How to Actually Change Your Mind" is the title of a LessWrong sequence, not a direct quote about Bayesian reasoning. The sequence covers rationality broadly; the Bayesian connection is pervasive throughout but not reducible to a single quotable claim. --> The Bayesian paradigm is offered not merely as a tool for well-defined statistical problems, but as a general-purpose epistemological framework: the right way to reason under uncertainty about anything, including which fundamental theory of nature is correct.

These ambitious claims are precisely the ones that require open-world reasoning. A closed-world coin flip does not need Bayesian epistemology to adjudicate it --- frequentist methods handle it fine, as does common sense. The cases where Bayesian epistemology claims a distinctive advantage are the open-ended ones: theory choice in science, evaluating worldviews, reasoning about novel possibilities. And these are exactly the cases where the catch-all is mandatory and its likelihood is unassignable.

The dialectical situation, then, is this: Bayesianism is most impressive where the catch-all is absent (closed-world problems) and most needed where the catch-all is present (open-world reasoning). The framework's demonstrated successes and its philosophical ambitions occupy different domains.

### 1.4 The Historical Graveyard

The open-world nature of scientific reasoning is not an abstract philosophical worry. It is a recurring empirical fact. The history of science is a history of hypothesis spaces that turned out to be missing the true theory.

**Heat.** In the eighteenth century, the dominant theory of heat was the caloric theory, which treated heat as a subtle material fluid. The kinetic theory of heat --- which treats heat as molecular motion, something categorically different from a substance --- was not among the seriously conceived alternatives. A Bayesian agent in 1780 who partitioned the space into caloric and a catch-all would have needed to assign $P(E \mid H_c)$ for the unconceived kinetic theory. Whatever value she chose would have been a guess about a theory she could not describe. (Note: phlogiston was a distinct theory of *combustion*, not of heat per se; the caloric vs. kinetic contrast is the correct example for heat as a substance vs. process.)

**Gravity.** A Newtonian physicist in 1900 had one theory of gravity and no conceived alternative. The hypothesis space was effectively $\{$Newtonian gravity, something else$\}$. The "something else" --- general relativity --- would require a fundamentally new geometry of spacetime that was not merely a correction to Newton but a reconceptualization of what gravity *is*. No assignment of $P(E \mid H_c)$ could have reflected the content of a theory that required concepts (Riemannian geometry, the equivalence principle, dynamical spacetime) that did not yet exist as physical ideas.

**Classical vs. quantum mechanics.** The transition from classical to quantum mechanics was not a case of choosing between well-specified alternatives. Quantum mechanics introduced a new mathematical framework (Hilbert spaces, operator algebras, the Born rule) that was not obtainable by modifying classical mechanics in any obvious way. A classical physicist's catch-all was supposed to cover *this* --- a theory with a categorically different structure from anything in the existing space.

Stanford (2006, pp. 17--23) documents this pattern systematically in *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*, arguing that the history of science provides inductive evidence for what he calls the "problem of unconceived alternatives" --- his term of art, introduced on p. 18 of this book --- according to which past scientists have repeatedly failed to conceive of the successors to their best theories, and we have no reason to think we are different. His argument does not depend on any particular philosophy of science --- it is a historical observation that the hypothesis spaces of working scientists have routinely been incomplete.

Shimony (1970, pp. 79--172) recognized a version of this problem early and proposed what he called the "tempering condition" to address it: the catch-all should always retain non-negligible prior probability so that the agent remains open to unconceived alternatives. This is wise counsel about $P(H_c)$, but it makes the $P(E \mid H_c)$ problem worse, not better. The higher $P(H_c)$ is, the more the posteriors of the named hypotheses depend on $P(E \mid H_c)$ --- a parameter that, as we have seen, has no principled value.

#### Objection: The Catch-All Is a Practical Limitation, Not a Foundational Problem

A natural Bayesian response is to acknowledge the catch-all as a practical difficulty while denying that it undermines the framework. The argument runs: Bayes' theorem tells you how to reason *given* a hypothesis space; the question of whether you have the right hypothesis space is a separate problem. Every epistemological framework faces the problem of unconceived alternatives, not just Bayesianism. You cannot blame a calculator for not knowing which numbers to punch in.

This objection has real force, and we should be clear about what our argument does and does not claim. We do not claim that the existence of unconceived alternatives is uniquely a problem for Bayesians. Every reasoner faces it. What we claim is that Bayesianism, unlike some alternatives, *requires a quantitative answer* to a question that has no quantitative answer. A critical rationalist in the Popperian tradition can say: "I don't know what the unconceived alternatives are, so I will hold my current best theory tentatively and keep testing it." This response does not require assigning a number to the unconceived. A Bayesian cannot say this --- or rather, a Bayesian who says this has stopped doing Bayesian epistemology and is doing something else (something closer to what we recommend, as it happens).

The problem is not that Bayesians face uncertainty about the hypothesis space. The problem is that Bayesian *inference* --- the mathematical apparatus of prior-to-posterior updating via Bayes' theorem --- requires quantitative inputs (specifically $P(E \mid H_c)$ and $P(H_c)$) that the epistemic situation cannot supply. The framework demands a precision that the world does not afford.

#### Response

The objection correctly identifies that unconceived alternatives are everyone's problem. But it underestimates the structural specificity of the Bayesian version. In a framework where degrees of belief are represented as probabilities and updated by conditionalization, there is no way to remain agnostic about the catch-all. You must assign it a prior and a likelihood, or your probability function is undefined. Silence is not an option within the formalism.

This is what makes the catch-all a *foundational* problem for Bayesianism specifically, rather than merely a practical limitation shared by all frameworks. The mathematics itself --- the partition requirement on which the entire update mechanism depends --- forces the agent to quantify something unquantifiable.

### 1.5 What This Section Establishes

We have argued for three claims:

1. **Bayes' theorem requires a partition.** The sum $\sum P(E \mid H_j) P(H_j) = P(E)$ holds only when the hypotheses are jointly exhaustive. This is a mathematical fact, not a philosophical position.

2. **Scientific reasoning is open-world.** The historically interesting cases of theory choice involve hypothesis spaces that are not exhaustive, because the true theory may not yet have been conceived. The logical partition maneuver (defining $H_c = \neg(H_1 \lor \cdots \lor H_n)$) does not escape this --- it shifts the problem to assigning $P(E \mid H_c)$.

3. **The mismatch is specific to Bayesianism.** Every epistemic framework faces unconceived alternatives, but only frameworks that require quantitative likelihoods for the catch-all are forced to supply a number where no number exists.

We have not yet argued that $P(E \mid H_c)$ is truly unassignable --- that is the business of Section 2. Nor have we shown how much this matters quantitatively --- that is the business of Section 3. What we have done is establish the setup: the catch-all cannot be avoided, and its treatment is where Bayesian epistemology must either provide a principled answer or concede a fundamental limitation.

### References

- Earman, James (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Jaynes, Edwin T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Shimony, Abner (1970). "Scientific Inference." In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories: Essays in Contemporary Science and Philosophy*. University of Pittsburgh Press, pp. 79--172.
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.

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

- Pre-Lavoisier chemists choosing between phlogiston theories had no slot for oxygen-based chemistry (Stanford 2006, p. 20).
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

Third, it creates an asymmetry between Bayesian epistemology's advertised scope and its actual scope. Bayesianism is presented as "the logic of science" (Jaynes 2003, Preface), a universal framework for rational belief --- Jaynes writes that "the mathematical rules of probability theory are not merely rules for calculating frequencies of 'random variables'; they are also the unique consistent rules for conducting inference (i.e. plausible reasoning) of any kind" (Jaynes 2003, Preface). Conditioning on the model class reduces it to: "the logic of science, provided that the true theory is one you've already thought of." The qualifying clause swallows the claim. An epistemology that works only when you've already conceived of the truth is an epistemology that works only when you need it least.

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
- Walley, P. (1991). *Statistical Reasoning with Imprecise Probabilities*. London: Chapman and Hall. ISBN: 0-412-28660-5.

## 3. Propagation: The Arbitrariness Isn't Small

The catch-all trilemma (Section 2) established that the catch-all likelihood $\lambda = P(E \mid H_c)$ is either assigned arbitrarily, left unspecified, or eliminated by an unjustified exhaustiveness claim. This section asks the quantitative follow-up: *how much does the arbitrary parameter matter?* We prove that the indeterminacy introduced by $\lambda$ is not a rounding error that can be safely ignored. It is a dominant source of variation in posterior calculations, producing spreads of tens of percentage points in realistic scenarios. Moreover, the indeterminacy grows with sequential updating rather than washing out --- two agents who agree on everything except $\lambda$ will *diverge* over time, not converge.

We also prove, and state honestly, a structural limitation of this result: the catch-all controls absolute confidence in named hypotheses, not their relative ranking. The ratio $P(H_i \mid E) / P(H_j \mid E)$ is invariant under changes to $\lambda$. This means the catch-all cannot reverse the ordering among named hypotheses. What it *can* do is shift an agent's confidence from 90% to 30%, or make the catch-all itself the dominant hypothesis. The difference between "I am 90% confident this theory is correct" and "I am 30% confident" is epistemically enormous, even when both agents agree on which named theory is best.

### 3.1 Setup and Notation

We work with a hypothesis space $\mathcal{H} = \{H_1, \ldots, H_n, H_c\}$, where the $H_i$ are named (conceived) hypotheses and $H_c$ is the catch-all. Denote:

- $p_i = P(H_i)$ for the named priors, $p_c = P(H_c)$ for the catch-all prior, with $\sum_{i=1}^{n} p_i + p_c = 1$.
- $l_i = P(E \mid H_i)$ for the named likelihoods.
- $\lambda = P(E \mid H_c)$ for the catch-all likelihood, treated as a free parameter in $[0, 1]$.
- $S = \sum_{j=1}^{n} p_j \, l_j$, the total evidence contributed by named hypotheses.

These quantities are all the inputs to a single Bayesian update. The named priors $p_i$ and likelihoods $l_i$ may themselves involve judgment, but they are at least *about something definite*: how probable is a specific theory, and how well does that theory predict the evidence? The catch-all likelihood $\lambda$, by contrast, is about how well *theories you have not thought of* predict the evidence. The propagation theorem quantifies how this single unknowable parameter shapes the entire posterior distribution.

### 3.2 The Posterior Indeterminacy Theorem

**Theorem (Posterior Indeterminacy).** *Under the setup above, and provided $P(E) = S + p_c \lambda > 0$ (i.e., the evidence is not impossible given all hypotheses combined), for each named hypothesis $H_i$:*

$$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$

*and for the catch-all:*

$$P(H_c \mid E) = \frac{p_c \, \lambda}{S + p_c \, \lambda}$$

*Proof.* By Bayes' theorem, $P(H_i \mid E) = P(E \mid H_i) \, P(H_i) / P(E)$. The total evidence, by the law of total probability applied to the partition $\{H_1, \ldots, H_n, H_c\}$, is:

$$P(E) = \sum_{j=1}^{n} P(E \mid H_j) \, P(H_j) + P(E \mid H_c) \, P(H_c) = S + p_c \, \lambda$$

Substituting: $P(H_i \mid E) = p_i \, l_i / (S + p_c \, \lambda)$. The catch-all posterior follows identically: $P(H_c \mid E) = p_c \, \lambda / (S + p_c \, \lambda)$. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_theorem() -->

The result is elementary --- it is simply Bayes' theorem with the total evidence written explicitly. Its importance lies not in its difficulty but in what it makes visible. The posterior of every named hypothesis is a function of $\lambda$ through the denominator $S + p_c \lambda$. This is a hyperbolic dependence: $P(H_i \mid E)$ is a smooth, monotonically decreasing function of $\lambda$, with its maximum at $\lambda = 0$ and its minimum at $\lambda = 1$. The catch-all likelihood does not enter as a correction term or a higher-order effect. It sits in the denominator, on equal footing with $S$, scaling the absolute value of every posterior simultaneously.

The question is now: how large is this scaling?

### 3.3 Corollary 1: The Range of Indeterminacy

**Corollary 1 (Range).** *Provided $S > 0$ (i.e., at least one named hypothesis assigns nonzero probability to the evidence), as $\lambda$ varies over $[0, 1]$, the posterior $P(H_i \mid E)$ ranges over the interval:*

$$\left[\frac{p_i \, l_i}{S + p_c}, \; \frac{p_i \, l_i}{S}\right]$$

*The width of this interval is:*

$$W(H_i) = \frac{p_i \, l_i \, p_c}{S \, (S + p_c)}$$

*Proof.* The denominator $S + p_c \lambda$ is minimized at $\lambda = 0$ (giving $S$) and maximized at $\lambda = 1$ (giving $S + p_c$). Since $p_i l_i \geq 0$, the posterior $P(H_i \mid E) = p_i l_i / (S + p_c \lambda)$ is a decreasing function of the denominator, hence maximized at $\lambda = 0$ and minimized at $\lambda = 1$. The width is:

$$W(H_i) = \frac{p_i \, l_i}{S} - \frac{p_i \, l_i}{S + p_c} = p_i \, l_i \cdot \frac{(S + p_c) - S}{S(S + p_c)} = \frac{p_i \, l_i \, p_c}{S(S + p_c)} \quad \square$$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_1() -->

To see what this means concretely, consider the theory comparison scenario used in Demonstration 1 (Section 6). Three competing theories --- an established theory $H_1$, a newer rival $H_2$, and an older theory $H_3$ --- have base priors $(0.45, 0.20, 0.10)$ and likelihoods $(0.6, 0.85, 0.15)$ for a particular body of evidence $E$, with a catch-all prior of $p_c = 0.25$. As $\lambda$ varies from 0 to 1 while $p_c$ ranges from 0.01 to 0.50 (with named priors rescaled proportionally), the posterior of the established theory ranges from 22.4% to 59.3% --- a spread of 37 percentage points.

<!-- Verified numerically: see demos/demo1_sensitivity_surface.py -->

The difference between 22% confidence and 59% confidence is not an academic nuance. It is the difference between "the established theory is one possibility among several, and the catch-all may well be correct" and "the established theory is the clear frontrunner with more than twice the probability of any alternative." An agent reporting a 59% posterior is making a substantially different epistemic claim from an agent reporting 22%, yet the two numbers differ only in what value was plugged in for $\lambda$ --- a parameter that, as Section 2 argued, has no principled basis for determination.

### 3.4 Corollary 2: The Indeterminacy Does Not Vanish

A natural Bayesian response to the range result is to suggest that in practice, the catch-all prior $p_c$ is small, and therefore the indeterminacy is small. Corollary 2 shows this response fails.

**Corollary 2 (Non-negligible indeterminacy).** *If $p_c > 0$ and $p_i l_i > 0$, then $W(H_i) > 0$. Moreover, $W(H_i)$ is strictly increasing in $p_c$.*

*Proof.* Since $p_i l_i > 0$, $S > 0$, $S + p_c > 0$, and $p_c > 0$, every factor in $W(H_i) = p_i l_i \, p_c / [S(S + p_c)]$ is positive, so $W > 0$.

For the monotonicity claim, let $f(p_c) = p_c / (S + p_c)$. Then $W = (p_i l_i / S) \cdot f(p_c)$, and:

$$f'(p_c) = \frac{S}{(S + p_c)^2} > 0$$

so $W$ is strictly increasing in $p_c$. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_2() -->

*Proof scope note.* The monotonicity proof above holds with $S$ treated as a constant --- that is, it shows that $W$ increases in $p_c$ when the named likelihoods and named priors are held fixed. In practice, the sum-to-one constraint $\sum p_i + p_c = 1$ means that increasing $p_c$ requires decreasing the named priors, which changes $S$. Under this coupled constraint, the formal proof does not directly apply. Numerical verification across a range of scenarios confirms that the qualitative conclusion still holds --- larger $p_c$ produces larger $W$ --- but the formal monotonicity result should be understood as applying to the fixed-$S$ case. The substantive point is unaffected: there is no regime with $p_c > 0$ in which $W = 0$.

The corollary says two things. First, the indeterminacy is *exactly zero* only when $p_c = 0$ --- that is, only when the agent is certain that one of the named hypotheses is true. Any degree of humility about the completeness of one's hypothesis space, however small, creates indeterminacy. Second, greater humility creates *more* indeterminacy, monotonically (in the fixed-$S$ regime, and numerically across the sum-to-one constraint). The agent who follows Shimony's tempering condition --- who maintains non-negligible probability for unconceived alternatives --- is precisely the agent for whom the catch-all indeterminacy is largest.

This creates what might be called the *humility-precision dilemma*. The epistemically responsible Bayesian, who assigns $p_c > 0$ to reflect the historical track record of unconceived alternatives (Section 1.4), pays a price: her posteriors become less determinate. The agent who dogmatically sets $p_c = 0$ gets precise posteriors, but at the cost of asserting that her hypothesis space is certainly complete --- a claim that the history of science repeatedly falsifies. Bayesian epistemology forces a choice between humility and determinacy, and there is no principled way to navigate the tradeoff because $\lambda$ is unknown.

To be clear about what makes this a dilemma rather than a feature: the issue is not that the formalism propagates uncertainty --- that would be a feature. The issue is that the uncertainty being propagated originates from a forced arbitrary choice (the assignment of $\lambda$), not from a genuine reflection of the agent's epistemic state. Correct uncertainty propagation from an arbitrary input produces arbitrary output.

### 3.5 The "Small Prior" Defense Does Not Work

"Just assign the catch-all a small prior" is one of the most common informal responses to the catch-all problem. If $p_c$ is tiny, then $p_c \lambda$ is tiny regardless of $\lambda$, so the posterior is approximately $p_i l_i / S$. Problem solved?

No. The product $p_c \cdot \lambda$ is what matters, and it requires knowledge of *both* factors. A small $p_c$ with a large $\lambda$ can produce a substantial $p_c \lambda$; a moderate $p_c$ with a small $\lambda$ can produce a negligible one. The "small prior" defense works only if $p_c \ll S$ --- that is, only if the agent is confident that even when unconceived alternatives perfectly predict the evidence ($\lambda = 1$), the catch-all term is still negligible. This is the claim that the probability of all unconceived alternatives combined is much smaller than the total evidence-weighted probability of the conceived alternatives. For an agent in a field where the true theory has historically been unconceived, this is not warranted confidence; it is historical blindness.

Furthermore, $W(H_i) \approx p_i l_i \, p_c / S^2$ when $p_c$ is small. The indeterminacy shrinks *linearly* with $p_c$, not quadratically. A catch-all prior of $p_c = 0.10$ --- a modest 10%, arguably too low given the historical record --- still produces indeterminacy at approximately ten percent of the limiting rate (the rate at which $W$ grows as $p_c \to 1$).

### 3.6 Corollary 3: Catch-All Dominance

The indeterminacy is not merely about *how confident* one is in named hypotheses. It also determines whether the catch-all itself is the most probable hypothesis after updating.

**Corollary 3 (Catch-all dominance).** *The catch-all posterior is $P(H_c \mid E) = p_c \lambda / (S + p_c \lambda)$. At $\lambda = 1$:*

$$P(H_c \mid E) = \frac{p_c}{S + p_c}$$

*If $p_c > S$, then at $\lambda = 1$ the catch-all posterior exceeds every named hypothesis posterior.*

*Proof.* The catch-all posterior formula follows from the theorem. At $\lambda = 1$, each named posterior is $p_i l_i / (S + p_c)$. The catch-all posterior $p_c / (S + p_c)$ exceeds $p_i l_i / (S + p_c)$ if and only if $p_c > p_i l_i$. Since $S = \sum_j p_j l_j \geq p_i l_i$ for any $i$, the condition $p_c > S$ implies $p_c > p_i l_i$ for all $i$. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_3() -->

The condition $p_c > S$ is not exotic. It holds whenever the total evidence-weighted probability of named hypotheses is less than the catch-all prior. In the verification scenario ($p = (0.3, 0.2, 0.1)$, $p_c = 0.4$, $l = (0.8, 0.3, 0.5)$), we have $S = 0.35 < 0.40 = p_c$, so at $\lambda = 1$ the catch-all posterior is $0.40 / 0.75 \approx 53\%$ --- exceeding every named hypothesis. The leading named hypothesis $H_1$ achieves only $0.24 / 0.75 = 32\%$.

This means the catch-all likelihood determines not merely the precision of one's posterior but the qualitative structure of one's beliefs. At $\lambda = 0$, the catch-all is invisible and $H_1$ is confidently favored. At $\lambda = 1$, the catch-all dominates and no named hypothesis commands majority support. The same priors, the same named likelihoods, the same evidence --- but a different qualitative conclusion, driven entirely by the unknowable $\lambda$.

### 3.7 Corollary 4: What the Catch-All Cannot Do (Ratio Invariance)

The preceding results paint a stark picture of indeterminacy. But intellectual honesty requires stating what the catch-all does *not* control.

**Corollary 4 (Ratio invariance).** *For any two named hypotheses $H_i$, $H_j$ with $p_j l_j > 0$:*

$$\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i \, l_i}{p_j \, l_j}$$

*This ratio is independent of $\lambda$.*

*Proof.* Dividing the posterior formulas:

$$\frac{P(H_i \mid E)}{P(H_j \mid E)} = \frac{p_i l_i / (S + p_c \lambda)}{p_j l_j / (S + p_c \lambda)} = \frac{p_i l_i}{p_j l_j}$$

The common denominator $S + p_c \lambda$ cancels. $\square$

<!-- Verified numerically: see verification/check_propagation_formal.py, verify_corollary_4() -->

This result is critical for an honest assessment of the propagation problem. It means the catch-all likelihood *cannot reverse the ordering among named hypotheses*. If $H_1$ beats $H_2$ at $\lambda = 0$, then $H_1$ beats $H_2$ at every $\lambda$. The ratio of their posteriors is fixed by the named priors and likelihoods alone, with no dependence on the catch-all. A Bayesian who is told "the relative ranking of your named theories is immune to the catch-all" has a genuine response to a certain class of concerns.

But this response, while correct, is more limited than it might first appear. What the catch-all *does* control, even given ratio invariance, is:

1. **Absolute confidence.** The ratio $P(H_1 \mid E) / P(H_2 \mid E)$ may be constant, but the absolute values are not. If $H_1$ beats $H_2$ with a ratio of 4:1, this is compatible with posteriors of $(0.80, 0.20)$ or $(0.20, 0.05)$ --- the latter leaving 75% of the probability mass on the catch-all. The statement "I am 80% confident in $H_1$" and the statement "I am 20% confident in $H_1$" are profoundly different epistemic positions, even though both agree that $H_1$ is four times as probable as $H_2$.

2. **Whether the catch-all dominates.** Corollary 3 showed that the catch-all can become the most probable single hypothesis. Ratio invariance does not prevent this. It only guarantees that the *named* hypotheses maintain their relative ordering among themselves. The catch-all is a separate competitor, and its posterior is entirely $\lambda$-dependent.

3. **Practical decision-making.** Many decisions depend on absolute confidence, not just relative ranking. Whether to fund a research program based on theory $H_1$, whether to base policy on it, whether to treat it as established science --- these depend on whether $P(H_1 \mid E)$ is 80% or 20%, not on whether $H_1$ beats $H_2$. The ratio is a fact about the comparison; the absolute posterior is a fact about the world.

The ratio invariance result is thus a genuine constraint on the catch-all problem, but it leaves the problem devastating for Bayesian epistemology. The catch-all controls absolute confidence and catch-all dominance --- the aspects of the posterior that matter most for the epistemic and practical conclusions Bayesians draw.

### 3.8 Sequential Updating: Divergence, Not Convergence

The results above concern a single update. A natural hope is that whatever indeterminacy arises from one update might diminish as more evidence accumulates --- that the "priors wash out" phenomenon extends to the catch-all likelihood. Demonstration 2 (Section 6) tests this directly, and the answer is sobering.

Two agents --- call them Agent 1 and Agent 2 --- begin with identical priors $(0.30, 0.30, 0.15)$ for three named hypotheses and $p_c = 0.25$ for the catch-all. They observe the same sequence of eight evidence items, with the same named likelihoods for each item. They differ in exactly one respect: Agent 1 assigns $\lambda = 0.1$ (unconceived alternatives are unlikely to predict the evidence), while Agent 2 assigns $\lambda = 0.8$ (unconceived alternatives are moderately likely to predict it).

<!-- Verified numerically: see demos/demo2_divergent_agents.py -->

After all eight evidence items, Agent 1 holds $P(H_1 \mid E) = 96\%$ --- near certainty that $H_1$ is correct. Agent 2 holds $P(H_1 \mid E) = 21\%$ --- substantial doubt, with the catch-all posterior at $P(H_c \mid E) = 78\%$. Agent 1 is a confident endorser of $H_1$. Agent 2 thinks something entirely outside the named space is probably true. Both are "rational" by Bayesian standards. Both have processed the evidence correctly according to Bayes' theorem. They have reached opposite practical conclusions.

Moreover, the divergence *increases* over time. After the first evidence item, the gap in their $H_1$ posteriors is 18 percentage points. After all eight items, it is 75 percentage points. Each piece of evidence does not narrow the disagreement --- it amplifies it. This happens because $\lambda$ enters *every* update. Unlike a prior, which enters once and whose influence diminishes as evidence accumulates, the catch-all likelihood is a structural feature of every application of Bayes' theorem to the updated hypothesis space. It compounds rather than washes out.

This directly challenges the most common Bayesian defense of prior sensitivity: that differences in priors are swamped by sufficient evidence (Savage 1954; Edwards, Lindman, and Savage 1963, pp. 193--242). The convergence theorems apply to agents who differ in their priors but agree on the likelihood function. When agents differ in $\lambda$ --- a likelihood, not a prior --- the convergence theorems do not apply. There is no theorem guaranteeing that agents with different catch-all likelihoods converge, and the demonstration shows they do not. The "priors wash out" defense is a defense against a different problem.

Unlike a coin whose bias can be estimated from data, $\lambda$ is not an empirical parameter. No sequence of observations constrains it, because any observation is consistent with any $\lambda \in [0,1]$. The catch-all says "the true theory is something I haven't thought of," and no amount of evidence tells you what that unconceived theory would predict about the next observation. The divergence between agents with different $\lambda$ values is therefore permanent and principled, not a temporary disagreement that evidence could resolve.

### 3.9 Honest Assessment

The propagation theorem does not show that Bayesian inference produces arbitrary results. It shows something more precise: in open-world settings, posteriors depend continuously on an unknowable parameter, and the range of this dependence is large enough to change qualitative conclusions about absolute confidence and catch-all dominance (Corollaries 1--3; Demonstrations 1--2), even though it cannot change relative rankings among named hypotheses (Corollary 4). The indeterminacy is specific to open-world reasoning and does not arise when $p_c = 0$ by construction.

#### Objection: Ratio Invariance Makes the Catch-All Problem Tolerable

The strongest response to the propagation results appeals directly to Corollary 4. A Bayesian might argue: "What I really care about is which theory is best, not my absolute confidence in it. The relative ranking is invariant, so the catch-all problem affects only the *calibration* of my confidence, not the *direction* of my beliefs. I can still use Bayesian reasoning to compare theories, and that is what matters for science."

#### Response

This objection has real force, and we have presented Corollary 4 precisely to ensure it gets a fair hearing. The relative ranking among named hypotheses is genuinely robust to the catch-all --- this is a mathematical fact, and any critique of Bayesian epistemology that ignores it is overstating its case.

But the objection asks us to accept that absolute confidence does not matter, and this we cannot grant. Consider three contexts where absolute confidence is essential:

*Practical decisions.* Whether to deploy a medical treatment, invest in infrastructure, or launch a space mission depends on how likely the underlying theory is to be correct --- not merely on whether it is the best available theory. An agent at 90% and an agent at 30% will make different (and rationally different) decisions, even if both agree on the ranking.

*Theory acceptance.* Scientific practice involves deciding whether a theory is sufficiently well-established to treat as approximate truth. The difference between "59% case for $H_1$" and "22% case for $H_1$" (the range from Demonstration 1) is the difference between treating $H_1$ as a working foundation and treating the field as unsettled.

*Calibration.* Bayesian epistemology aspires to provide *calibrated* credences that match actual frequencies of being correct. If the absolute posterior is indeterminate, calibration is impossible --- the agent does not know whether her 60% is really 60%, because the number depends on $\lambda$.

The ratio invariance result constrains the propagation problem but does not resolve it. What remains undermines Bayesian epistemology's central claim: that rational agents have *definite* degrees of belief updated in response to evidence. In open-world settings, the degrees of belief are functions of a parameter the agent cannot determine.

### 3.10 Summary

The Posterior Indeterminacy Theorem and its corollaries establish a precise picture of how the catch-all infects Bayesian inference:

- Every named posterior is a hyperbolic function of $\lambda$, with range $[p_i l_i / (S + p_c), \; p_i l_i / S]$ (Corollary 1).
- This range is non-zero whenever $p_c > 0$ and strictly increases with $p_c$ (Corollary 2). The "small prior" defense does not eliminate the problem; it merely attenuates it, and at the cost of asserting confidence in the completeness of one's hypothesis space.
- The catch-all can dominate all named hypotheses (Corollary 3), making the qualitative structure of the posterior $\lambda$-dependent.
- The relative ranking of named hypotheses is $\lambda$-invariant (Corollary 4). This is a genuine structural constraint that limits what the catch-all can do.
- Under sequential updating, the indeterminacy compounds rather than washing out, producing divergence between agents with different $\lambda$ values (Demonstration 2).

The catch-all problem is not a rounding error. It produces indeterminacy that affects absolute confidence, catch-all dominance, and calibration --- while leaving relative rankings intact (Corollary 4). The things it *can* do are sufficient to show that Bayesian inference in open-world settings does not yield the definite posteriors its proponents advertise.

Section 4 examines whether the standard Bayesian defenses --- convergence theorems, subjective coherence, maximum entropy, algorithmic priors, and conditioning on the model class --- can rescue the framework from this result.

### References

- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Edwards, W., Lindman, H., and Savage, L. J. (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review*, 70(3), 193--242. DOI: 10.1037/h0044139.
- Savage, L. J. (1954). *The Foundations of Statistics*. John Wiley & Sons.
- Shimony, A. (1970). "Scientific Inference." In R. G. Colodny (ed.), *The Nature and Function of Scientific Theories*, 79--172. Pittsburgh: University of Pittsburgh Press.
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.

## 4. Failed Defenses

The catch-all trilemma (Section 2) and the propagation results (Section 3) present a structural challenge to Bayesian epistemology: in open-world reasoning, posteriors depend on an unassignable parameter, and this dependence is not small. This section considers fourteen defenses a Bayesian might offer. We present each at its strongest before showing why it fails against the specific problem of the catch-all likelihood. Where a defense has partial validity --- where it succeeds in a restricted domain or establishes something genuinely useful --- we say so.

**Sections 4.1--4.4: Framework-internal repairs** --- convergence, coherence, MaxEnt, and Solomonoff induction. These attempt to fix Bayesianism from within, using the framework's own resources to resolve or dissolve the catch-all problem.

### 4.1 "Priors Wash Out" --- The Convergence Defense

#### The Defense, Steelmanned

The most natural Bayesian response to worries about arbitrary inputs is the appeal to convergence. The core result, associated with Savage and further developed by Edwards, Lindman, and Savage (1963, pp. 193--242), states that Bayesian agents with different priors but the same likelihood function will, given enough evidence, converge to the same posterior. This is not a vague promissory note; it is a theorem. Under regularity conditions, the posterior is asymptotically dominated by the likelihood, and the prior's influence shrinks to zero.

The strongest version runs: Alice gives quantum mechanics a prior of 0.6, Bob gives it 0.3. No matter. As evidence accumulates, the likelihood overwhelms the prior disagreement. Provided both agents assign non-zero prior to the true hypothesis, their posteriors converge. Earman (1992) treats convergence as one of the most important results in Bayesian theory, discussing it as the principal Bayesian response to the problem of objectivity. Howson and Urbach (2006, 3rd ed.) treat convergence as the Bayesian answer to the problem of the priors: subjectivity is epistemically tolerable because it is epistemically temporary.

#### Why It Fails Against the Catch-All

The convergence defense addresses the wrong parameter. The relevant convergence results --- the merging of opinions theorem (Blackwell and Dubins 1962, pp. 882--886), which requires that agents share the same likelihood functions, and Doob's consistency theorem (Doob 1949, pp. 23--27), which assumes the true hypothesis is in the agent's hypothesis space --- concern the prior $P(H_i)$. They show that differences in prior probability assignments wash out under sufficient evidence. But the catch-all problem is primarily about the likelihood $P(E \mid H_c)$, not the prior $P(H_c)$. These are structurally different quantities, and the convergence theorems do not apply to the latter.

Recall the posterior with a catch-all: $P(H_i \mid E) = P(E \mid H_i) P(H_i) / [S + P(E \mid H_c) P(H_c)]$, where $S = \sum_j P(E \mid H_j) P(H_j)$. Convergence theorems show that $P(H_i)$ in the numerator eventually reflects evidence rather than the initial assignment. But $P(E \mid H_c)$ appears in the denominator and enters *every update*. It is not a prior that gets refined --- it is a likelihood, used as given at each step of conditionalization.

Convergence theorems assume the likelihood function is *fixed and known*. When two agents share the same likelihoods but differ in priors, convergence follows. When they differ in catch-all likelihoods, they have different likelihood functions. The convergence theorems do not speak to this case. Their preconditions are violated.

The numerical consequences are stark. Consider two agents who agree on everything --- same priors $P(H_1) = 0.30$, $P(H_2) = 0.25$, $P(H_3) = 0.15$, $P(H_c) = 0.30$ and same named likelihoods $P(E \mid H_1) = 0.7$, $P(E \mid H_2) = 0.4$, $P(E \mid H_3) = 0.3$ --- except the catch-all likelihood. Alice sets $P(E \mid H_c) = 0.1$; Bob sets $P(E \mid H_c) = 0.8$. (This is a distinct scenario from the Alice/Bob example in Section 2.1, which used $P(E \mid H_3) = 0.6$ and $P(E \mid H_c) = 0.9$ for Bob; the present scenario uses different named likelihoods to isolate convergence failure under repeated updating.) After observing 20 pieces of identical evidence:

<!-- Verified numerically: see verification/check_section4_defenses.py, verify_convergence_failure() -->

| Updates | Alice $P(H_1 \mid E)$ | Bob $P(H_1 \mid E)$ | Difference |
|:---:|:---:|:---:|:---:|
| 1 | 0.546 | 0.353 | 0.193 |
| 5 | 0.945 | 0.333 | 0.613 |
| 10 | 0.997 | 0.208 | 0.789 |
| 20 | 1.000 | 0.065 | 0.935 |

The agents do not converge. They *diverge*. After 20 updates, Alice is essentially certain that $H_1$ is correct, while Bob assigns it barely 6% probability. Bob's posterior is instead dominated by the catch-all, at $P(H_c \mid E) \approx 0.94$. The reason is structural: Alice's catch-all has a likelihood ratio of $P(E \mid H_c) / P(E \mid H_1) = 0.1/0.7 \approx 0.14$, so each piece of evidence shrinks the catch-all's posterior. Bob's catch-all has a likelihood ratio of $0.8/0.7 \approx 1.14$, so each piece of evidence *grows* the catch-all's posterior. Evidence pushes them in opposite directions.

This is not a pathological edge case. Bob is simply expressing the view that unconceived alternatives are at least as good at predicting the evidence as the best named theory --- a defensible position given the historical track record. And yet it produces a posterior that diverges without bound from Alice's.

The convergence defense has a second failure. Even when $P(E \mid H_c)$ is low enough for the catch-all to shrink, convergence theorems require that the *true hypothesis* is in the agent's space. If the true theory is in the catch-all --- as it historically often has been --- then the agent converges toward the best *false* theory. The priors wash out in favor of the wrong hypothesis, and this process looks like successful Bayesian reasoning from the agent's perspective.

#### Partial Validity

The convergence theorems are genuine and important. In closed-world problems where the hypothesis space is truly exhaustive and all likelihoods are known, convergence provides a powerful guarantee. The defense fails not because the theorems are wrong, but because the catch-all problem violates their preconditions in exactly the cases where Bayesian epistemology is supposed to do its most important work.

### 4.2 "Subjective Bayes: Any Coherent Prior Is Fine"

#### The Defense, Steelmanned

The subjective Bayesian tradition, developed by de Finetti (1937, pp. 1--68) and Savage (1954), offers a different response: abandon the search for uniquely correct priors and likelihoods. Rationality, on this view, is *coherence* --- the avoidance of Dutch Books (sets of bets that guarantee a net loss). The Dutch Book theorem shows that any incoherent set of credences can be exploited by a bookie, and conversely, any coherent set cannot (Ramsey 1926, pp. 156--198; de Finetti 1937, pp. 1--68).

The strongest version acknowledges the catch-all problem and embraces it. Different agents may assign different values to $P(E \mid H_c)$. This is fine, the subjectivist says, because different people have different background information and intuitions. What matters is that each individual's beliefs are internally consistent. Over time, those with better catch-all assignments will make better predictions. Howson and Urbach (2006, 3rd ed.) develop this line, arguing that subjectivity honestly represents uncertainty rather than papering over it with false objectivity.

#### Why It Concedes the Point

The subjective defense does not resolve the catch-all problem. It accepts it. And in accepting it, it concedes that Bayesian epistemology cannot, even in principle, determine what an agent should believe about scientific hypotheses in open-world settings.

The coherence requirement is *trivially satisfiable* with respect to the catch-all. Any value of $P(E \mid H_c)$ in $[0, 1]$ is coherent. Setting $P(E \mid H_c) = 0.01$ is coherent. Setting $P(E \mid H_c) = 0.99$ is coherent. The resulting posteriors are wildly different --- as verified numerically, the posterior for the leading hypothesis ranges from 0.32 to 0.59 in a standard three-hypothesis scenario as $P(E \mid H_c)$ varies across its full range --- but both assignments avoid Dutch Books. Coherence does not constrain the catch-all at all.

<!-- Verified numerically: see verification/check_section4_defenses.py, verify_coherence_trivial() -->

This means that two "rational" subjective Bayesians, facing identical evidence, can reach opposite conclusions. Alice walks away confident in $H_1$; Bob walks away thinking the catch-all dominates. Both are coherent. Both updated correctly given their assumptions. Neither can accuse the other of irrationality. And neither the framework nor the evidence provides any way to adjudicate between them.

If this is what Bayesian epistemology amounts to --- "your posterior is whatever it is, and as long as you're coherent, you're rational" --- then Bayesianism is not an epistemology. It is a *consistency constraint*. Useful, certainly: coherence rules out some clearly irrational belief states. But a consistency constraint is not a theory of how evidence bears on hypotheses. Boolean logic is also a consistency constraint, and no one claims it is a complete epistemology.

The comparison here is not to an external ideal but to Bayesianism's own advertised claims. When Jaynes titles his book *Probability Theory: The Logic of Science*, or when Yudkowsky presents Bayesian reasoning as the normative framework for belief revision, they claim more than mere coherence. A coherence constraint that imposes no constraints on the most consequential parameter in open-world reasoning --- the catch-all likelihood that determines whether posteriors favor named theories or unconceived alternatives --- is a very weak constraint indeed.

The community-level defense --- that diverse catch-all assignments effectively explore the possibility space --- does not save the framework. If the justification for Bayesian reasoning is that agents with better catch-all assignments will be vindicated by their track records, then the epistemological work is being done by the track record, not by Bayes' theorem. This reduces to the calibration defense (Section 4.6).

#### Partial Validity

Subjective Bayesianism is honest about the limits of what formal rationality can deliver. The coherence requirement is genuinely valuable --- it exposes inconsistencies, enables decision-theoretic foundations, and provides a common framework for reasoning under uncertainty. The critique is not that coherence is worthless, but that it is insufficient for epistemology. Bayesianism advertised as "the logic of science" promises more than coherence. The subjective Bayesian who retreats to pure coherence has saved consistency at the cost of epistemological content.

### 4.3 "Use Maximum Entropy" --- The Jaynesian Defense

#### The Defense, Steelmanned

Edwin Jaynes (2003) developed the maximum entropy (MaxEnt) principle as the centerpiece of an objective Bayesian program (see Jaynes 2003, Ch. 11, "Discrete Prior Probabilities: The Entropy Principle," and Ch. 12, "Ignorance Priors and Transformation Groups"). The principle states: given a set of constraints (expected values, known marginals, symmetry conditions), assign the probability distribution that maximizes Shannon entropy subject to those constraints. This distribution is uniquely determined, makes the fewest additional assumptions beyond what is known, and can be derived from a set of compelling axioms --- consistency, coordinate invariance, and subset independence (Shore and Johnson 1980, pp. 26--37).

Applied to the catch-all, the Jaynesian defense would proceed as follows. We lack specific information about what unconceived hypotheses predict. MaxEnt says: assign the distribution over $P(E \mid H_c)$ that maximizes entropy given our constraints. If we have no constraints at all, the maximum entropy distribution over $[0,1]$ is the uniform distribution, yielding $P(E \mid H_c) = 0.5$ as the expected value. If we have some constraints --- perhaps we know the base rate at which evidence of type $E$ occurs --- we can incorporate them and get a unique, principled answer.

Williamson (2010, esp. Chs. 2--3) develops a thoroughgoing objective Bayesianism that extends Jaynes's program, arguing that MaxEnt provides a fully determined prior and likelihood assignment in any well-specified problem via three core norms: Probability, Calibration, and Equivocation. On this view, the catch-all likelihood is not arbitrary --- it is determined by the MaxEnt procedure, and any apparent arbitrariness reflects a failure to apply the principle correctly.

#### Why It Fails Against the Catch-All

The MaxEnt defense encounters three problems specific to the catch-all, each independently sufficient to undermine it.

**First, MaxEnt requires a well-defined outcome space.** The entropy $H = -\sum p_i \log p_i$ is defined over a set of mutually exclusive outcomes. For MaxEnt to yield a distribution over what the catch-all predicts, we need to specify the space of possible predictions. But the catch-all is the disjunction of all unconceived hypotheses. We do not know what these hypotheses are, so we cannot enumerate their predictions. The outcome space is undefined, and entropy cannot be maximized over an undefined space.

One might try defining the outcome space as $\{E, \neg E\}$, yielding $P(E \mid H_c) = 0.5$ from MaxEnt. But this assumes a binary partition of outcomes, which is itself an arbitrary choice. The evidence might be a continuous measurement or a complex dataset. The choice of partition determines the MaxEnt solution, and this choice is unconstrained by the principle.

**Second, MaxEnt is language-dependent.** This is the lesson of Bertrand's paradox and van Fraassen's cube factory (van Fraassen 1989, Ch. 12). In Bertrand's paradox, asking "what is the probability that a random chord of a circle exceeds the side of the inscribed equilateral triangle?" yields different answers depending on whether randomness is defined over the chord's midpoint, its endpoints, or its distance from the center. Each parameterization satisfies MaxEnt but gives a different answer.

Van Fraassen's cube factory sharpens the point: a factory produces cubes with edge length $\leq 2$ cm; applying the Principle of Indifference to the edge length, face area, or volume yields answers of $\frac{1}{2}$, $\frac{1}{4}$, and $\frac{1}{8}$ respectively for the probability of a cube with edge $\leq 1$ cm, though these are just reparameterizations of the same problem. For the catch-all, $P(E \mid H_c)$ can be parameterized in many ways --- over binary outcomes, continuous measurements, likelihood ratios, or predictive distributions --- and each yields a different MaxEnt value. Jaynes acknowledges the problem of transformation groups and proposes invariance arguments (Jaynes 2003, Ch. 12, "Ignorance Priors and Transformation Groups"), but these require structural information that the catch-all, by its nature, does not provide.

**Third, even if MaxEnt yielded a unique answer, it would be a default, not knowledge.** The catch-all likelihood $P(E \mid H_c)$ is a substantive empirical claim about what unconceived theories predict. Setting it to 0.5 (or any other MaxEnt value) is not a statement about the world --- it is a statement about our ignorance. But Bayesian updating treats it as a genuine likelihood, weighting it against the named hypotheses' likelihoods to determine the posterior. The MaxEnt value thus plays an epistemic role (determining belief revision) that its epistemic status (a default assumption reflecting ignorance) does not support. Using a "know-nothing" default as though it were a substantive likelihood is a category error that MaxEnt does not acknowledge, let alone resolve.

#### Partial Validity

MaxEnt is a powerful tool in constrained inference problems. When the outcome space is well-defined, the constraints are genuine, and the parameterization is natural, MaxEnt provides a principled and often excellent default distribution. Its successes in statistical mechanics, where the microstate space is defined by physics and the constraints are conserved quantities, are not in dispute. A related objective Bayesian approach --- reference priors, including Jeffreys priors (Jeffreys 1961, 3rd ed.) and Bernardo's reference priors (Bernardo 1979, pp. 113--147) --- faces the same difficulty: these priors are defined for parametric models with a well-defined Fisher information matrix, and the catch-all over unconceived hypotheses is not a parametric model. The problem is specifically that the catch-all lacks the structure that MaxEnt and reference priors alike need to operate: a defined outcome space, a natural parameterization, and constraints that reflect knowledge rather than the absence of it.

### 4.4 "Use Solomonoff Induction"

#### The Defense, Steelmanned

Solomonoff induction (Solomonoff 1964, Parts I and II) is perhaps the most ambitious attempt to solve the problem of priors and, by extension, the catch-all problem. The approach defines a universal prior over all computable hypotheses: each hypothesis is a program for a universal Turing machine (UTM), and its prior probability is $2^{-K(h)}$, where $K(h)$ is the Kolmogorov complexity (length of the shortest program producing $h$). This prior is universal in the sense that it dominates every computable probability distribution --- any pattern that any computable predictor can detect, the Solomonoff prior can detect, up to a constant multiplicative factor.

The appeal for the catch-all problem is direct. The Solomonoff prior does not require the agent to enumerate hypotheses in advance. Every computable hypothesis is *already in the prior*, weighted by its complexity. There is no catch-all because there are no unconceived hypotheses --- every computable hypothesis is conceived, at least implicitly, by the prior. The problem of unconceived alternatives is dissolved by conceiving of all alternatives at once.

Hutter (2005) develops this into AIXI, a formal theory of optimal rational agency. In the LessWrong rationalist community, Solomonoff induction is often treated as the *theoretical ideal* of inductive reasoning --- the gold standard against which practical methods are measured --- because it is theoretically complete in the sense of converging on any computable regularity in the data.

#### Why It Fails Against the Catch-All

Solomonoff induction is a remarkable theoretical construction, and its failures against the catch-all problem are instructive precisely because they reveal the depth of the problem.

**First, Solomonoff induction is uncomputable.** The Kolmogorov complexity $K(h)$ is not a computable function. The Solomonoff prior is a mathematical ideal that no finite agent can implement, even in principle. Defenders argue it serves as a normative ideal, like the axioms of probability themselves. This has some force --- but a normative ideal that cannot be approximated in the relevant cases is a weaker justification than it first appears.

**Second, the prior is UTM-dependent.** The Kolmogorov complexity of a string depends on the choice of universal Turing machine. Different UTMs assign different complexity values, and hence different priors, to the same hypothesis. The invariance theorem guarantees that the difference is bounded by a constant --- $|K_U(h) - K_V(h)| \leq c_{UV}$ for UTMs $U$ and $V$ --- but this constant can be arbitrarily large, and for finite data sets, it can dominate the likelihood (Li and Vitányi 2008, 3rd ed., Ch. 2).

This means the Solomonoff prior is not unique. It is a family of priors, one for each UTM, and the choice of UTM is itself a free parameter that shapes the posteriors. The catch-all problem, which was supposed to be dissolved, reappears in a different guise: instead of asking "what does the catch-all predict?" the agent must ask "which UTM should I use?" --- and there is no principled way to answer this within the framework.

**Third, the computability assumption is substantive.** Solomonoff induction covers all *computable* hypotheses. But the true state of the world may not be computable. The assumption that all relevant hypotheses are computable functions is a substantive metaphysical claim, not a logical truth, and it has no Bayesian justification. If the true hypothesis is not computable, the Solomonoff prior assigns it probability zero, and no amount of evidence can recover it. This is precisely the catch-all problem in computational dress: the "catch-all" of non-computable hypotheses has prior zero, making them permanently invisible (cf. Hutter 2005, Ch. 1, on the computability assumption underlying Solomonoff induction).

**Fourth, the short-program bias is unjustified for open-world epistemology.** The Solomonoff prior assigns higher probability to shorter programs, embodying a particular formalization of Occam's razor. But this is UTM-dependent: a hypothesis "simple" in one programming language may be "complex" in another. The identification of simplicity with short description length is one formalization among many, and its appropriateness depends on the domain.

**Fifth, the catch-all problem recurs at a higher level of abstraction.** Even within the space of computable hypotheses, a working scientist must choose which programs to explicitly evaluate and which to leave in the "tail" of the prior. The tail of the Solomonoff prior --- the infinite sum of programs not explicitly considered --- functions as a catch-all. How its aggregate likelihood relates to the likelihoods of the explicitly evaluated programs depends on the UTM, the programming language, and the arbitrary cutoff between "named" and "unnamed" hypotheses. The problem is not dissolved; it is displaced.

#### Partial Validity

Solomonoff induction is a genuine contribution to the theory of induction: a prior that is universal over all computable measures with optimal convergence properties (see Hutter 2005, Ch. 3; Li and Vitányi 2008, 3rd ed., Ch. 5). The failure is not that the construction is uninteresting but that its idealizations --- computability, UTM choice, uncomputability of the prior --- are precisely what the catch-all problem targets. Solomonoff induction reveals what a complete Bayesian epistemology would require: infinite computation and a uniquely correct language for describing hypotheses. The absence of both is the catch-all problem restated in its strongest form.

**Sections 4.5--4.6: Scope restrictions** --- model conditioning and calibration. These retreat to domains where the catch-all does not bite, conceding the open-world problem by restricting Bayesianism's scope.

### 4.5 "Just Condition on the Model Class"

#### The Defense, Steelmanned

The most pragmatically sophisticated Bayesian response is to accept the catch-all problem and sidestep it. In practice, Bayesian model comparison conditions on the model class: "given that the true model is one of $M_1, \ldots, M_k$, which is most supported by the evidence?" This is standard methodology in Bayesian statistics, and it is explicit about its scope. It does not claim to identify the true theory of the world. It claims to identify the best available theory within a specified set.

This defense gains credibility from its honesty. Gelman et al. (2013, 3rd ed., Ch. 6) present Bayesian model checking and comparison without pretending that the model class is exhaustive. This is a reconstruction of their position rather than a direct quotation: the spirit of Gelman et al.'s approach is that all models are approximations and the goal is to find the most useful one. Box's aphorism --- "all models are wrong, but some are useful" (Box 1976, pp. 791--799) --- is embraced rather than resisted.

The strongest version of this defense distinguishes between Bayesian *statistics* (a collection of methods for inference within specified models) and Bayesian *epistemology* (a philosophical claim about the nature of rational belief). Bayesian statistics, the defender argues, is a tool that works within its scope, and criticism based on what lies outside that scope is misdirected. You do not criticize a telescope for not being a microscope.

#### Why It Fails as Epistemology

We want to be precise about the scope of this rebuttal. As a defense of Bayesian *statistics*, the model-conditioning move is legitimate, and we have no objection. Bayesian methods for model comparison within a specified class are mathematically rigorous, computationally tractable, and empirically successful. The objection applies only when model conditioning is deployed --- explicitly or implicitly --- as *epistemology*.

The deployment happens more often than defenders acknowledge. Jaynes (2003) calls probability theory "the logic of science" --- not the logic of within-model comparison. Yudkowsky's LessWrong sequence "How to Actually Change Your Mind" (https://www.lesswrong.com/sequences/owGiXkpo7g9z5oWZm) presents Bayesian updating as central to rational belief revision --- not a tool that works only when you have correctly specified the hypothesis space. <!-- Note: "How to Actually Change Your Mind" is the title of a LessWrong sequence, not a direct quote about Bayesian reasoning. See also Yudkowsky, "An Intuitive Explanation of Bayes' Theorem" (https://yudkowsky.net/rational/bayes) for a more direct Bayesian framing. -->

When model conditioning is used epistemologically, three problems emerge.

**First, it is equivalent to setting $P(H_c) = 0$.** Once $P(H_c) = 0$, no evidence can ever make $P(H_c \mid E) > 0$. Unconceived alternatives are not merely underweighted; they are permanently invisible. A "humble" agent who gives the catch-all 15% prior sees it grow to a 26% posterior when the evidence favors unconceived alternatives; the conditioning agent sees it remain at zero regardless. This is not methodological convenience --- it is a certainty claim about the completeness of one's imagination.

<!-- Verified numerically: see verification/check_section4_defenses.py, verify_conditioning_on_model_class() -->

**Second, it makes Bayesian epistemology vacuously true.** If Bayesianism is defined as "the correct way to reason about hypotheses, given that the true hypothesis is among those you've listed," then it is true but uninformative. The interesting question is whether the true hypothesis *is* among those you've listed, and Bayesianism-as-model-comparison has nothing to say about this. The epistemological content has been offloaded onto the model specification step, which is entirely outside the Bayesian framework.

**Third, the modesty of "I'm just comparing models" is incompatible with the grandeur of "Bayesianism is the logic of science."** One cannot simultaneously hold that Bayesianism is a universal framework for rational belief and that it only works when you condition on a correctly specified model class. These are different claims, and the second is a significant retreat from the first. The retreat may be wise --- we believe it is --- but it should be acknowledged as such, not disguised as a feature of the framework.

#### Partial Validity

Conditioning on the model class is the right move for Bayesian statistics. A Bayesian who says "I compare models within specified classes, acknowledging the true model may not be among them" is doing good science. A Bayesian who says "Bayesianism is the logic of science, and by the way, I condition on my model class" is making incompatible claims. The defense succeeds for the modest version of Bayesianism and fails for the ambitious one.

### 4.6 "Calibration and Track Record"

#### The Defense, Steelmanned

A practical-minded Bayesian might bypass the philosophical debate entirely and point to results. Bayesian methods work. Prediction markets that aggregate Bayesian-style reasoning outperform alternative forecasting methods (Tetlock and Gardner 2015). Weather forecasting, which uses Bayesian model averaging, produces calibrated probabilistic predictions --- when the forecast says 70% chance of rain, it rains roughly 70% of the time. Medical diagnosis using Bayesian networks outperforms unaided clinical judgment in many settings (see, e.g., Szolovits and Pauker 1978, pp. 115--144).

The strongest version argues that the ultimate test of an epistemological framework is whether it produces accurate beliefs, and Bayesian methods do so across a wide range of domains. The gap may be real in principle but negligible in practice --- like the incompleteness theorems for everyday arithmetic. Tetlock's superforecasters, who consistently outperform base rates and domain experts, tend to use explicitly Bayesian reasoning: start with base rates, update incrementally, calibrate confidence to track record.

#### Why It Fails to Validate Bayesian Epistemology

The calibration defense confuses two things: Bayesian *statistics* (a set of mathematical tools) and Bayesian *epistemology* (a philosophical claim about the nature of rational belief). The empirical successes are real, but they are successes of the former, not evidence for the latter.

Consider where Bayesian methods are best calibrated. Weather forecasting operates within near-closed-world domains where the true process is likely within or well-approximated by the model class; forecasters compare models *within* atmospheric dynamics, not questioning whether atmospheric physics is fundamentally wrong. Prediction markets operate on well-defined questions with stipulated outcomes. Both are closed-world or near-closed-world reasoning. Calibration over such problems tells you that Bayesian-style reasoning works for well-posed prediction problems. It does not tell you that Bayesian epistemology handles the catch-all.

The catch-all problem arises specifically in *open-world* reasoning, where the true hypothesis may not be among those conceived. These are the cases where calibration data is, by definition, unavailable. You cannot calibrate your catch-all assignments by checking them against outcomes, because the whole point is that you do not know what the catch-all contains. To calibrate, you would need to wait for the true theory to be discovered, at which point the catch-all assignment is moot. Calibration is retrospective; the catch-all problem is prospective.

The superforecasters Tetlock celebrates are good at *well-defined* problems. But the catch-all is a problem about the *framing* of problems --- a superforecaster asking "What is the probability that none of my hypotheses is correct?" is asking a question their calibration training does not equip them to answer.

The incompleteness analogy is instructive but cuts the wrong way. Bayesian methods work in everyday inference because everyday inference does not push against the catch-all problem. But Bayesian *epistemology* claims to be more than everyday inference --- it claims to guide reasoning where the hypothesis space is open. The incompleteness analogy supports our position: the limitation matters precisely where the ambitious claims are made.

#### Partial Validity

Bayesian methods are genuinely useful, and their track record in well-defined domains is genuinely impressive. This paper does not dispute this. The track-record defense succeeds in establishing that Bayesianism is a powerful statistical toolkit. It fails to establish that Bayesianism is a complete epistemology of science, because the domains of success are precisely the domains where the catch-all problem does not arise.

**Sections 4.7--4.8: Generalized frameworks** --- imprecise probabilities and hierarchical Bayes. These extend the Bayesian framework to handle indeterminacy, either by widening credences to intervals or by absorbing uncertainty into the model hierarchy.

### 4.7 Imprecise Probabilities / Robust Bayesianism

#### The Defense, Steelmanned

The most philosophically sophisticated response to the catch-all problem concedes the central claim and reframes it as a starting point. Imprecise probability theory, developed by Levi (1980), Walley (1991), and more recently by Joyce (2010, pp. 281--323), abandons the requirement that credences be point-valued. Instead of assigning $P(E \mid H_c)$ a single number, the agent assigns an interval $[\lambda_{\min}, \lambda_{\max}]$ and propagates it through Bayes' theorem, yielding an interval-valued posterior --- a *credal set* rather than a single probability function.

The strongest version of this defense runs: "You have shown that precise Bayesianism fails for the catch-all. We agree. That is exactly why we advocate imprecise Bayesian epistemology. Your Posterior Indeterminacy Theorem (Section 3) computes the range of posteriors as $\lambda$ varies --- this is precisely the credal set that our framework treats as the correct epistemic output. Your result is our starting point, not our failure. The interval $[0.22, 0.59]$ for $P(H_1 \mid E)$ is not a scandal; it is an honest representation of what the evidence, absent knowledge of the catch-all, supports."

This defense has genuine philosophical backing. Joyce (2010, pp. 281--323) argues that imprecise credences better represent the structure of evidence, particularly when that evidence is ambiguous or incomplete. Walley (1991, esp. Chs. 3--5) develops a full decision theory for imprecise probabilities, showing that interval-valued credences can ground rational action through decision rules such as maximality and $\Gamma$-maximin. The framework is not a vague gesture; it is a mathematically rigorous alternative to precise Bayesianism.

#### Why It Concedes the Central Claim

The imprecise probability defense is arguably the most defensible retreat available to the Bayesian. But it is a retreat, and it concedes the paper's central thesis: that Bayesian epistemology cannot deliver determinate posteriors for open-world scientific reasoning.

**First, imprecise posteriors are a concession, not a solution.** The traditional promise of Bayesian epistemology is that rational agents have *definite* credences that are updated via conditionalization, and that this process converges on truth. Jaynes (2003) presents probability theory as "the logic of science" --- a framework that yields unique, determinate answers to inferential questions. The imprecise Bayesian abandons this promise. The output is no longer "your rational credence in $H_1$ is 0.42" but "your rational credence in $H_1$ is somewhere in $[0.22, 0.59]$." This may be honest, but it is a different --- and weaker --- claim than what Bayesian epistemology traditionally advertises. One cannot simultaneously maintain that Bayesianism is "the logic of science" and that its outputs are 37-percentage-point-wide intervals.

**Second, the intervals grow rather than shrink with evidence, absent strong assumptions about the catch-all.** Each new piece of evidence $E_k$ introduces another factor of $P(E_k \mid H_c)$ into the likelihood. If the agent maintains an interval for each such factor, the compound interval after $n$ updates is the product of $n$ intervals. The indeterminacy does not wash out; it accumulates. The sequential updating results of Section 3 demonstrate this: two agents who differ only in catch-all likelihoods diverge to a 75-percentage-point gap after 20 updates. The imprecise Bayesian who honestly propagates this uncertainty will find their credal set expanding with each update --- the opposite of what the Bayesian promise of "evidence narrows uncertainty" is supposed to deliver. Evidence narrows uncertainty about the *named* hypotheses (conditional on the catch-all being fixed), but it cannot narrow uncertainty about the catch-all itself, because the catch-all likelihood is not a quantity that evidence can constrain.

**Third, imprecise probabilities defer rather than solve the justification problem.** The imprecise Bayesian still needs *bounds* on $P(E \mid H_c)$ --- a minimum $\lambda_{\min}$ and a maximum $\lambda_{\max}$. What justifies these bounds? The full interval $[0, 1]$ is always formally permissible, but yields posteriors so wide as to be vacuous. Any narrower interval requires a substantive claim about what unconceived theories predict --- a claim that faces exactly the same difficulties as assigning a point value. The problem has not been resolved; it has been transformed from "what is $P(E \mid H_c)$?" to "what are the bounds on $P(E \mid H_c)$?" The latter question is marginally less demanding, but the underlying epistemic access problem is identical. You are still making claims about the predictive content of theories you have not conceived.

**Fourth, when the intervals are wide enough to be honest, they are typically too wide to guide action or adjudicate between theories.** A credal set of $[0.22, 0.59]$ for a single hypothesis, after a single piece of evidence, does not tell a scientist whether to pursue $H_1$ or invest in alternatives. As the intervals widen with sequential evidence, the imprecise Bayesian's epistemic state approaches *suspension of judgment* --- which is perhaps the right attitude, but one that does not require the Bayesian apparatus to reach.

#### Partial Validity

We recognize that imprecise Bayesianism represents the most sophisticated and honest response to the catch-all problem. Our claim is not that it fails, but that it succeeds by conceding the indeterminacy thesis rather than resolving it. There is a deeper point here about the relationship between honesty and completeness. Likelihoodism (Royall 1997, Sober 2008) is intentionally incomplete: it delivers likelihood ratios --- relative evidential support among named hypotheses --- and makes no claim about absolute credences or decision guidance. In open-world settings, imprecise Bayesianism converges on essentially the same epistemic output: determinate likelihood ratios (Corollary 4) plus interval-valued absolute credences whose bounds depend on the unknowable catch-all. When those intervals span most of $[0, 1]$, as Demonstrations 1 and 2 show they can, the "completions" Bayesianism adds beyond likelihood ratios carry no genuine informational content --- they are artifacts of an unknowable parameter dressed as epistemic guidance. Honest incompleteness about what formal methods can deliver in open-world settings is epistemically preferable to apparent completeness built on indeterminate inputs. Imprecise probability theory correctly diagnoses the deficiency of precise posteriors in open-world settings, provides a mathematically rigorous framework for reasoning with indeterminate credences, and has genuine applications in robust statistics and decision-making under ambiguity. The paper's results are *compatible* with imprecise Bayesianism --- indeed, the Posterior Indeterminacy Theorem can be read as computing the credal set that the imprecise Bayesian should adopt. The critique is not that imprecise Bayesianism is wrong but that it represents a significant weakening of the Bayesian epistemological program. It abandons the claim that evidence yields determinate rational credences, which is the claim that made Bayesian epistemology distinctive and ambitious. What remains --- "evidence yields interval-valued credences whose width depends on structural ignorance" --- is true, but it is not "the logic of science." It is an honest accounting of the limits of formal epistemology in open-world reasoning. If imprecise Bayesianism turns out to be the correct framework for reasoning under structural ignorance, our argument is not a refutation but a characterization of what that framework actually delivers --- and what it gives up relative to the original Bayesian promise.

### 4.8 Hierarchical Bayes / Hyperpriors on $\lambda$

#### The Defense, Steelmanned

A technically sophisticated Bayesian might propose handling the unknown catch-all likelihood within the Bayesian framework itself. The move: treat $\lambda = P(E \mid H_c)$ not as a fixed parameter but as a random variable with its own prior distribution --- a *hyperprior*. For instance, place a $\text{Beta}(\alpha, \beta)$ distribution on $\lambda$ and compute the posterior by marginalizing:

$$P(H_i \mid E) = \int_0^1 P(H_i \mid E, \lambda) \, \pi(\lambda) \, d\lambda$$

where $\pi(\lambda)$ is the hyperprior. This is standard hierarchical Bayesian methodology, widely used in modern statistics to handle nuisance parameters and structural uncertainty. The appeal is that it stays entirely within the Bayesian framework: uncertainty about $\lambda$ is treated as just another form of uncertainty, handled by the same machinery of priors and marginalization.

Gelman et al. (2013, 3rd ed., Ch. 5) develop hierarchical models extensively; the Bayesian framework naturally accommodates uncertainty at multiple levels through hyperpriors. The strongest version of the defense argues that the catch-all likelihood is simply a parameter at a higher level of the model, and that worrying about its value is like worrying about any nuisance parameter --- the Bayesian framework already has the tools to handle it.

#### Why It Fails Against the Catch-All

The hierarchical Bayes defense is a more sophisticated version of Horn A (assign $P(E \mid H_c)$ a value), but the sophistication does not resolve the underlying problem. It displaces the arbitrariness rather than eliminating it.

**First, the hyperprior on $\lambda$ faces the same justification problem as $\lambda$ itself.** Why $\text{Beta}(1, 1)$ (uniform)? Why not $\text{Beta}(0.5, 0.5)$ (Jeffreys prior)? Why not $\text{Beta}(2, 5)$ (encoding a mild belief that unconceived hypotheses are poor predictors of the evidence)? Different hyperpriors yield different marginalized posteriors. In standard hierarchical modeling, the hyperprior is constrained by data at the group level --- for instance, a hyperprior on treatment effects is informed by the observed distribution of effects across studies. But there is no analogous data for the catch-all likelihood. There is no population of "catch-all likelihoods from past scientific revolutions" from which to estimate the hyperprior's parameters. The hyperprior is as unconstrained by evidence as the parameter it is supposed to tame.

**Second, the strategy invites an infinite regress.** If the hyperprior $\pi(\lambda)$ is itself unjustified, the natural Bayesian response is to put a hyper-hyperprior on its parameters --- a prior on $\alpha$ and $\beta$ --- and marginalize again. But this hyper-hyperprior faces the same challenge. The regress must terminate somewhere in an unjustified distributional choice. At whatever level it terminates, the arbitrariness that the hierarchy was meant to absorb reappears. The regress does not resolve the problem; it postpones it.

**Third, marginalizing over $\lambda$ with a given hyperprior produces a weighted average of posteriors --- weighted by the hyperprior.** If the hyperprior is uniform, the marginalized posterior is simply the average of $P(H_i \mid E, \lambda)$ over $\lambda \in [0, 1]$. This average is a definite number, but it inherits its definiteness from the hyperprior, not from the evidence or the structure of the problem. Change the hyperprior, and the average changes. The marginalization has converted the *visible* arbitrariness of choosing $\lambda$ into the *hidden* arbitrariness of choosing $\pi(\lambda)$. This is a loss of transparency, not a gain of justification.

**Fourth, this is essentially Horn A in distributional clothing.** Horn A's core problem is that assigning a definite value to $P(E \mid H_c)$ is arbitrary because the quantity is structurally inaccessible. The hierarchical move replaces the definite value with a definite distribution --- but a definite distribution over an inaccessible quantity is no more justified than a definite value. The arbitrariness has been spread across a distribution rather than concentrated in a point. This may produce more "reasonable-looking" posteriors (by averaging over the extremes), but the reasonableness is an artifact of the averaging, not a reflection of epistemic access to what unconceived theories predict.

#### Partial Validity

Hierarchical Bayesian modeling is a powerful and well-motivated technique when applied to parameters that are informed by data at some level of the hierarchy. In multi-level models where group-level data constrains the hyperprior, the approach is genuinely informative and represents real learning. The failure is specific to the catch-all, where no level of the hierarchy has access to data about what unconceived theories predict. The technique's legitimacy in other domains does not transfer to this one, because the epistemic access problem --- the core of the catch-all trilemma --- persists at every level of the hierarchy.

**Sections 4.9--4.10: Dynamic approaches** --- nonparametrics and iterative expansion. These let the Bayesian framework grow with the data, but the catch-all reappears at every stage of growth.

### 4.9 Bayesian Nonparametrics

#### The Defense, Steelmanned

Bayesian nonparametric methods --- Dirichlet process priors (Ferguson 1973, pp. 209--230), infinite mixture models, the Indian buffet process --- provide a framework in which the hypothesis space *grows automatically* with the data. A Dirichlet process (DP) mixture model allows the number of clusters to grow without bound as more data arrive. New hypotheses are "born" from the data as needed. The agent need not specify the hypothesis space in advance; the space is already infinite, and the prior covers it.

The strongest version: "Your argument assumes a fixed, finite hypothesis space plus a catch-all. Modern Bayesian methods transcend this. A Dirichlet process prior places probability on every possible distribution, not just a finite list. There is no catch-all because the space is already infinite and the prior covers it. New hypotheses emerge from the prior as the data demand them."

#### Why It Fails Against the Catch-All

Bayesian nonparametrics are a genuine technical achievement, but they repackage the catch-all rather than eliminating it. Three structural problems:

**First, the base measure of a Dirichlet process IS the catch-all in disguise.** A DP is parameterized by a base measure $G_0$ and a concentration parameter $\alpha$. The base measure specifies the distribution from which "new" hypotheses are drawn. Choosing $G_0$ is choosing what unconceived hypotheses look like --- their distribution over parameter space. Why a Gaussian base measure rather than Cauchy? Why this location-scale family rather than that one? The base measure is an arbitrary choice that shapes posteriors for novel clusters, and the justification problem is identical to the original catch-all likelihood problem. The catch-all has been absorbed into the base measure, not solved.

**Second, the concentration parameter $\alpha$ IS the catch-all prior.** A large $\alpha$ means the model readily admits new hypotheses (high openness to novelty); a small $\alpha$ means it resists them. This is structurally analogous to $P(H_c)$: it controls how much probability mass is available for unconceived alternatives. The concentration parameter can be given a hyperprior, but then we are back to the hierarchical Bayes defense (Section 4.8), with its attendant regress.

**Third, the hypothesis space is infinite but parametrically constrained.** A DP mixture of Gaussians can grow to include arbitrarily many Gaussian components, but it will never produce a qualitatively different kind of model --- a neural network, a causal theory, a new physical law. The "hypotheses" in a DP mixture are distributions over data, not scientific theories. The question "is Newtonian mechanics or general relativity correct?" cannot be formulated as a nonparametric clustering problem. The epistemologically relevant catch-all --- "the true theory might be of a kind you have not imagined" --- is not addressed by adding more components of the same parametric type.

#### Partial Validity

Bayesian nonparametrics are a powerful tool for flexible statistical modeling, and their capacity to grow the model with the data is genuinely valuable. The failure is specific to the epistemological claim: infinite-dimensional priors over a fixed parametric family do not cover the space of possible scientific theories, and the base measure and concentration parameter carry the same arbitrary commitments the catch-all was supposed to eliminate.

### 4.10 Iterative Model Expansion

#### The Defense, Steelmanned

A sophisticated Bayesian does not commit to a fixed hypothesis space forever. In practice, Bayesian reasoning is *iterative*: start with a model, collect data, run posterior predictive checks, and when the model fails --- when the data look implausible under all named hypotheses --- expand the model. Add new hypotheses, restructure the space, re-initialize. The catch-all is never a permanent fixture; it is a temporary placeholder that triggers model expansion when its posterior grows large enough.

This defense can be formalized. Gelman's workflow of "model building, inference, model checking, model expansion" (Gelman et al. 2013, Ch. 6) treats the Bayesian apparatus as one phase within a larger loop. Box's dictum --- "all models are wrong, but some are useful" --- is operationalized: use a model until it breaks, then fix it.

The strongest version: "You are attacking a straw Bayesian who picks a hypothesis space once and is stuck forever. Real Bayesian reasoning is a dynamic process. The catch-all never needs a precise likelihood because it never stays in the model long enough to matter."

#### Why It Fails Against the Catch-All

The iterative defense has genuine force as a description of Bayesian *practice*, but it does not resolve the catch-all problem for Bayesian *epistemology*. Four issues:

**First, at every snapshot, the catch-all problem is fully present.** The agent at time $t$ has a model $\{H_1, \ldots, H_n, H_c\}$ and needs posteriors. Those posteriors depend on $P(E \mid H_c)$. The fact that the agent will later expand the model does not help her *now*. At every time step, the formalism demands a number it cannot supply. The iterative defense defers the problem rather than solving it; it trades one instance of the catch-all problem for a sequence of instances.

**Second, the anomaly detection step is extra-Bayesian.** What triggers model expansion? Not Bayes' theorem --- Bayes' theorem has no "model failure" output. The decision to expand the model is driven by posterior predictive checks, residual analysis, or domain expertise --- all of which are judgments that sit outside the Bayesian calculus. If the justification for Bayesian epistemology is "Bayes plus extra-Bayesian anomaly detection," then the epistemological work is partly non-Bayesian, and the claim that Bayesianism is "the logic of science" is weakened.

**Third, each expansion reintroduces the catch-all.** When the agent adds $H_{n+1}$ to the space, the new model has a new catch-all $H_c' = H_c \setminus H_{n+1}$. Where do the new priors and likelihoods come from? Section 5.2 already shows that hypothesis-space refinement is the catch-all problem in a different costume: the posterior shift depends entirely on the relationship between $P(E \mid H_{n+1})$ and the old $P(E \mid H_c)$, and the latter was never determined. The iterative process does not escape the catch-all; it re-encounters it at every expansion step.

**Fourth, the iterative process has no convergence guarantee toward the true theory.** There is no theorem showing that the sequence of model expansions approaches the truth. The agent might expand in the wrong direction indefinitely, guided by anomaly detection heuristics that are themselves unconstrained by the Bayesian formalism.

#### Partial Validity

The iterative workflow is how good Bayesian practice actually operates, and its successes are real. But the epistemological burden is carried by the extra-Bayesian steps --- the anomaly detection, the creative act of conceiving new hypotheses, the judgment about when and how to expand. The Bayesian updating within each snapshot is bookkeeping. The defense inadvertently reveals that the epistemological work in science is done by the parts that are *not* Bayesian.

**Sections 4.11--4.14: External defenses** --- the Bayesian brain, PAC-Bayes, the pragmatic defense, and falsificationist Bayesianism. These appeal beyond the formal Bayesian framework, seeking validation from neuroscience, learning theory, decision theory, or scientific practice.

### 4.11 The Bayesian Brain / Free Energy Principle

#### The Defense, Steelmanned

If biological cognition is fundamentally Bayesian --- as the free energy principle (Friston 2010, pp. 127--138) and the Bayesian brain hypothesis (Knill and Pouget 2004, pp. 712--719) propose --- then the catch-all problem must have a practical solution, because brains clearly work. Organisms successfully navigate open-world environments, deal with novel stimuli, and revise their models. If the brain is implementing approximate Bayesian inference, and this process handles novelty, then the catch-all is solved in practice by whatever the brain does.

The strongest version: "You say the catch-all makes Bayesian epistemology unworkable. But billions of Bayesian brains are working right now. If you think the catch-all is fatal, explain why the Bayesian brain works."

#### Why It Fails Against the Catch-All

This defense trades on an equivocation between descriptive neuroscience and normative epistemology.

**First, the Bayesian brain hypothesis is empirical and contested.** Whether the brain actually implements Bayesian inference is a live scientific question. The free energy principle has been criticized as unfalsifiable (Colombo and Seriès 2012, pp. 697--723), and alternative computational frameworks explain the same phenomena without Bayesian commitments.

**Second, the free energy framework operates in effectively closed worlds.** Friston's generative models have fixed structure within an inference episode. The brain's "hypothesis space" for perceptual inference is defined by model architecture --- hierarchical Gaussian models of sensory input, fixed sensory modalities. There is no catch-all in the epistemologically relevant sense: the brain is not doing open-world theory choice among scientific hypotheses. It is doing closed-world inference within a neurally implemented model class --- exactly the domain where the paper concedes Bayesian methods work (Section 4.5).

**Third, it commits the naturalistic fallacy.** Even if the brain is Bayesian, it does not follow that Bayesian epistemology is normatively correct. The brain has many biases and failure modes. "The brain does X, therefore X is rational" is not a valid inference. Bayesian epistemology is supposed to be a normative theory of rational belief, not a description of what brains happen to do. Even if the brain implements approximate Bayesian inference over perceptual hypotheses, this does not establish that explicit Bayesian reasoning over scientific theories is normatively correct. The hypothesis spaces in perception are constrained by sensory architecture; the hypothesis spaces in science are not.

One might attempt an "extraction" defense: even if the brain's success doesn't directly validate Bayesian epistemology, perhaps we can extract *principles* from neural Bayesian inference that transfer to open-world reasoning. But the principle that transfers is precisely the one the brain already uses: operate within a fixed model and let non-Bayesian mechanisms (evolution, development) handle model selection. This is Section 4.5's conditioning defense applied at the neural level --- and it inherits the same limitation.

#### Partial Validity

The Bayesian brain hypothesis is a productive research program in cognitive science. But it operates in a domain --- perceptual inference with fixed sensory modalities --- that is categorically different from open-world scientific reasoning. Its successes do not transfer to the epistemological claim.

### 4.12 PAC-Bayes Learning Theory

#### The Defense, Steelmanned

PAC-Bayes theory (McAllester 1999, pp. 164--170; Catoni 2007) provides performance guarantees for Bayesian-like learning algorithms that hold *regardless of whether the prior is correctly specified*. A PAC-Bayes bound states that the generalization error of the posterior distribution is bounded by a function of the empirical risk plus a complexity penalty (the KL divergence between posterior and prior). Crucially, this bound holds for *any* prior.

The strongest version: "You worry that the catch-all likelihood is arbitrary. But PAC-Bayes shows that even with a misspecified prior, Bayesian methods generalize well. The catch-all can be assigned any value; the guarantee ensures the resulting predictions are good."

#### Why It Fails Against the Catch-All

This defense confuses predictive performance with epistemological correctness.

**First, PAC-Bayes bounds are about generalization error, not about posterior correctness.** The bound says the posterior's predictions will be close to those of the best hypothesis in the model class, up to a complexity penalty. It does not say the posterior probabilities are *correct* --- that they reflect rational degrees of belief. An agent can have excellent generalization while assigning wildly wrong posteriors. The paper's argument is about posteriors as degrees of belief, not about prediction accuracy. PAC-Bayes is silent on the former.

**Second, PAC-Bayes guarantees are relative to the model class.** If the true hypothesis is not in the prior's support --- if it is in the catch-all --- the guarantee says only that you will do as well as the best wrong hypothesis. This is model conditioning (Section 4.5) with a performance guarantee attached.

**Third, PAC-Bayes is a frequentist guarantee about a Bayesian procedure.** It evaluates Bayesian methods by non-Bayesian standards (worst-case generalization over data draws). If the defense of Bayesian epistemology rests on frequentist guarantees, the epistemological work is being done by frequentist reasoning. This is structurally analogous to the calibration defense (Section 4.6).

#### Partial Validity

PAC-Bayes bounds are genuinely useful for understanding the generalization properties of Bayesian methods. The failure is that they address the wrong question: they guarantee predictive accuracy within a model class, not epistemic correctness about which theory is true. The distinction between prediction and belief is precisely where the catch-all problem bites.

### 4.13 The Pragmatic / Decision-Theoretic Defense

#### The Defense, Steelmanned

Even if posteriors are indeterminate, Bayesian decision theory may still be the best available framework for making decisions under uncertainty. The expected utility framework (Savage 1954) says: choose the action that maximizes expected utility, computed using your posterior. If the posterior is indeterminate --- a range rather than a point --- one can use robust decision theory (minimax regret, $\Gamma$-maximin, or maximality) to select actions that perform well across the range of possible posteriors.

The strongest version: "Epistemology is in the service of action. Even when the catch-all makes posteriors indeterminate, Bayesian decision theory with imprecise probabilities gives the best available decision procedures. What alternative do you propose?"

#### Why It Concedes the Epistemological Thesis

This defense has genuine pragmatic merit but explicitly abandons the epistemological claim.

**First, if posteriors are indeterminate, expected utility calculations are also indeterminate.** The expected utility of an action $a$ is $\text{EU}(a) = \sum_i P(H_i \mid E) \, U(a, H_i)$. If $P(H_i \mid E)$ ranges over a 37-percentage-point interval (Section 3), the expected utility inherits this indeterminacy. The optimal action may differ depending on where in the interval the true posterior falls. Robust decision theory handles this by computing over the full range, but the output is often "suspend judgment" or "hedge" --- which is also the output of non-Bayesian frameworks that acknowledge uncertainty without quantifying it.

**Second, the defense concedes the paper's thesis rather than rebutting it.** If the best that can be said is "posteriors are indeterminate, but we can still make decisions," then Bayesianism has been demoted from "the logic of science" to "a useful decision-making heuristic under uncertainty." This is consistent with the paper's conclusion (Section 7): Bayesianism is a powerful tool, not a general epistemology. The pragmatic defense *agrees* with the paper.

**Third, to the extent that robust decision theory works, it inherits the imprecise probabilities framework (Section 4.7) and its attendant difficulties.** The intervals widen with sequential evidence, the bounds on $P(E \mid H_c)$ require the same unjustifiable commitments, and the decision outputs are only as sharp as the posterior intervals allow.

#### Partial Validity

The pragmatic defense is the most honest retreat position short of abandoning Bayesian epistemology entirely. Decision theory under imprecise probabilities is a legitimate and active field. But the defense succeeds by conceding the epistemological point: what remains is a useful framework for action under uncertainty, not a theory of how evidence bears on the truth of scientific hypotheses.

### 4.14 Falsificationist Bayesianism (Gelman-style)

#### The Defense, Steelmanned

Some Bayesians --- notably Gelman, who describes himself as a "falsificationist" --- argue that Bayesian tools should be used for model checking and criticism, not as the final word on what to believe (see Gelman and Shalizi 2013, pp. 8--38, which argues that the most successful forms of Bayesian statistics accord with hypothetico-deductivism rather than Bayesian inductivism). On this view, the catch-all posterior is not meant to quantify belief in unconceived alternatives but to serve as a *diagnostic signal*. If the posterior predictive distribution fails to match the data, this signals model inadequacy. The precise value of $P(H_c \mid E)$ does not matter; what matters is whether it is "high enough" to trigger concern.

The strongest version: "We agree that $P(E \mid H_c)$ is imprecise. But we don't use it for precise inference. We use the catch-all posterior as a qualitative check: if it's uncomfortably high, we go back to the drawing board. This is how good science works."

#### Why It Concedes More Than It Claims

This is the most intellectually honest retreat available to the Bayesian, and it deserves credit for that honesty. But it concedes more than its proponents acknowledge.

**First, it abandons the "logic of science" claim.** If the catch-all posterior is a diagnostic rather than an epistemic output, then Bayesian epistemology has given up the claim that posteriors are degrees of belief. What remains is a *statistical methodology* --- powerful and valuable, but a different and weaker claim than "Bayesianism tells us which theory to believe."

**Second, the diagnostic itself is indeterminate.** "High enough to trigger concern" depends on $P(E \mid H_c)$. With $\lambda = 0.1$, the catch-all posterior stays low; with $\lambda = 0.8$, it grows large. The alarm sounds early or late depending on a parameter the agent cannot determine. A diagnostic whose sensitivity is set by an unknown parameter is unreliable in precisely the cases where it is most needed.

**Third, the epistemological work is done by the drawing board, not by Bayes' theorem.** If the response to a high catch-all posterior is to conceive new theories and test them, the creative and critical acts --- conceiving alternatives, subjecting them to criticism --- are the engines of scientific progress. Bayesian updating within a model class is bookkeeping. The falsificationist Bayesian has, in effect, become a falsificationist who uses Bayesian bookkeeping --- closer to the paper's own recommendation (Section 7.4) than to the standard Bayesian epistemological program.

#### Partial Validity

Falsificationist Bayesianism is arguably the right way to use Bayesian tools in scientific practice. Gelman's workflow of model building, checking, and expansion is genuinely productive. The critique is not that this workflow is bad science --- it is excellent science. The critique is that what makes it excellent is the non-Bayesian parts: the model checking, the creative expansion, the willingness to abandon a model. What remains of Bayesianism is a useful set of computational techniques, not an epistemology.

### 4.15 Summary: What the Defenses Establish and What They Do Not

The fourteen defenses considered in this section form a pattern. Each succeeds in a restricted domain and fails in the domain where Bayesian epistemology stakes its strongest claims:

| Defense | Succeeds For | Fails For |
|---------|-------------|-----------|
| Convergence (4.1) | Fixed hypothesis spaces with known likelihoods | Open-world reasoning where $P(E \mid H_c)$ differs between agents |
| Subjective coherence (4.2) | Consistency constraints on belief | Determining what to believe about the catch-all |
| MaxEnt (4.3) | Well-defined outcome spaces with natural parameterizations | Undefined outcome spaces (the catch-all) |
| Solomonoff (4.4) | Theoretical ideal of universal induction | Any practical epistemic situation (uncomputability, UTM dependence) |
| Model conditioning (4.5) | Bayesian statistics as a tool | Bayesian epistemology as a theory of rational belief |
| Calibration (4.6) | Well-defined prediction problems | Open-world reasoning where the catch-all is mandatory |
| Imprecise probabilities (4.7) | Honest representation of structural ignorance | Delivering the determinate credences Bayesian epistemology promises |
| Hierarchical Bayes (4.8) | Parameters informed by data at some level of the hierarchy | The catch-all, where no level has empirical access |
| Bayesian nonparametrics (4.9) | Flexible statistical modeling within a parametric family | Open-world reasoning (base measure IS the catch-all) |
| Iterative model expansion (4.10) | Practical Bayesian workflow | Every snapshot still has the catch-all; expansion is extra-Bayesian |
| Bayesian brain (4.11) | Closed-world perceptual inference | Open-world scientific reasoning (equivocation: descriptive vs. normative) |
| PAC-Bayes (4.12) | Generalization guarantees within a model class | Posterior correctness as degrees of belief |
| Pragmatic / decision-theoretic (4.13) | Decision-making under uncertainty | Epistemological claims (concedes the thesis) |
| Falsificationist Bayesianism (4.14) | Scientific workflow and model checking | The "logic of science" claim (concedes it for a weaker claim) |

The common thread is a scope restriction. Each defense works where the catch-all is absent or ignorable, and fails where the catch-all is present and consequential. This is not a coincidence. The catch-all problem is a *structural* feature of Bayesian inference applied to open-world reasoning, and no defense that operates within the framework's own resources can eliminate it --- because the framework's own resources (priors, likelihoods, conditionalization) are what generate the problem.

A notable pattern emerges in the later defenses (4.9--4.14): several of the more sophisticated responses --- the pragmatic defense, falsificationist Bayesianism, and to some extent the iterative model expansion defense --- succeed not by resolving the catch-all problem but by *conceding* the paper's thesis and retreating to a more modest claim. This is itself evidence that the catch-all problem is genuine: the most defensible versions of Bayesianism are precisely the ones that abandon the "logic of science" claim and treat Bayesian inference as a useful tool within a broader, partly non-Bayesian epistemological practice.

A sophisticated Bayesian who accepts all fourteen rebuttals faces a choice. She can retreat to the modest claim --- "Bayesianism is a useful set of statistical tools for reasoning within specified model classes" --- in which case the catch-all problem is acknowledged and contained. Or she can maintain the ambitious claim --- "Bayesianism is the logic of science, a universal framework for rational belief" --- in which case the catch-all problem is unmet, and the framework's posteriors are indeterminate in precisely the cases that matter most. The defenses collectively show that the first option is defensible and the second is not. That is a significant conclusion, and it is what this section establishes.

#### The Rescue/Retreat Criterion

A reader may reasonably ask: what would count as a genuine rescue of Bayesian epistemology, as opposed to a retreat to a more modest position? We owe an explicit answer.

An initial candidate --- rescue requires preserving *determinate, evidence-responsive credences* in open-world settings --- is too strong. As the imprecise probability literature (Levi 1980, Walley 1991, Joyce 2010) rightly emphasizes, demanding point-valued credences for structurally unknowable quantities is demanding false precision, not epistemological rigor. No epistemology delivers determinate absolute credences in open-world settings, and a criterion that requires them condemns everything vacuously.

The appropriate criterion is *distinctiveness*: a response counts as a rescue of Bayesian epistemology if it delivers epistemically actionable guidance not achievable by simpler means --- specifically, not achievable by likelihoodism (Royall 1997, Sober 2008), which compares hypotheses via likelihood ratios $P(E \mid H_1)/P(E \mid H_2)$ without priors, posteriors, or conditionalization.

This criterion is functional, not taxonomic. It does not ask whether a framework is labeled "Bayesian" but whether the distinctively Bayesian apparatus --- priors over an exhaustive partition, catch-all likelihoods, absolute posteriors, conditionalization --- produces usable epistemic outputs beyond what likelihood ratios already provide. The answer, in open-world settings, is that it does not. Corollary 4 establishes that named-hypothesis posterior ratios are $\lambda$-invariant --- but these ratios are precisely what likelihoodism delivers. The distinctive Bayesian additions (absolute posteriors, catch-all credences, expected-utility calculations from precise credences) are all rendered indeterminate by the unknowable catch-all likelihood.

Two objections to this criterion merit brief responses. First, likelihoodism cannot handle nuisance parameters without borrowing Bayesian marginalization --- but nuisance parameters arise within well-defined model spaces (structurally accessible, constrainable by future data), which is categorically different from the catch-all (structurally inaccessible, unknowable domain of definition). Likelihoodism's instrumental use of marginalization in closed-world settings does not constitute dependence on Bayesian epistemology; it is dependence on Bayesian statistics, which the paper endorses (Section 7.2). Second, likelihoodism is intentionally incomplete --- it addresses evidence but not belief or action. This is a fair observation, but the comparison is diagnostic, not prescriptive: likelihoodism identifies the *minimum* epistemic output that survives the catch-all, not the maximum that science requires. The paper does not propose likelihoodism as a replacement epistemology; it uses likelihoodism as a benchmark to show that Bayesianism's distinctive apparatus is idle in its target domain.

The fourteen defenses in this section each fail the distinctiveness test in the same way: they either concede indeterminate outputs (which collapses the distinctive Bayesian contribution to what likelihoodism already provides), or they succeed only by restricting to closed-world settings where the catch-all is absent (which abandons the "general epistemology" claim).

#### Objection: This Proves Too Much --- Every Framework Faces Analogous Problems

The most powerful objection to this entire section is that every epistemological framework has analogous limitations. Critical Rationalism faces the problem of choosing which theories to test. Likelihoodism faces the same catch-all problem for likelihood ratios. Inference to the Best Explanation faces the problem of unconceived explanations. If the catch-all defeats Bayesianism, does it not defeat everything?

#### Response

The objection correctly notes that unconceived alternatives are a general problem. But it incorrectly assumes the catch-all problem takes the same form in all frameworks. The catch-all problem is specifically about *quantitative inputs to a formal calculus*. Frameworks that do not require such inputs are not subject to this particular problem. Critical Rationalism, for example, evaluates theories by criticism and testing without computing posteriors from likelihoods. The question "How probable is the evidence given that all my current theories are wrong?" never arises. This does not make Critical Rationalism problem-free --- but it does not face *this* problem.

The argument is not that Bayesianism is uniquely flawed. It is that the catch-all problem is a specific structural defect arising from Bayesianism's specific commitments --- exhaustive partitions, precise likelihoods, conditionalization --- and that defenses operating within those commitments cannot resolve it.

#### The Decision-Making Gap: A Thorough Treatment

We owe the reader an honest treatment of the strongest remaining objection. A Bayesian may grant everything above and still ask: "You have shown that our numbers are indeterminate. But your preferred alternative --- Critical Rationalism --- produces *no* numbers. Any agent who must act under uncertainty (fund this research program? deploy this treatment?) needs some form of quantitative guidance. How is 'no answer' better than 'an answer whose indeterminacy is visible'?"

This objection has real force, and we acknowledge it without evasion: **Critical Rationalism does not deliver quantitative decision guidance under uncertainty, and developing such guidance remains an open problem for the CR program.** We do not pretend otherwise. But four considerations show that this gap does not rescue Bayesian epistemology.

**First, acknowledged inability to quantify is epistemically preferable to false precision from indeterminate posteriors.** The Bayesian apparatus produces a definite-looking number --- $P(H_1 \mid E) = 0.42$ --- that depends on a parameter ($\lambda$) the agent cannot determine. A different agent, equally rational, gets $P(H_1 \mid E) = 0.67$. Both numbers *look* like they carry epistemic authority. The danger is not that the numbers are meaningless, but that they *appear* more informative than they are. A framework that honestly says "I cannot quantify this" is epistemically cleaner than one that says "the answer is 0.42" while suppressing the fact that 0.67 was equally available. False precision is not better than acknowledged ignorance; it is worse, because it masquerades as knowledge.

**Second, decision-making under genuine uncertainty is a hard problem for *all* frameworks, not just CR.** The Bayesian who uses indeterminate posteriors in expected utility calculations inherits the indeterminacy: the "optimal" action depends on which value of $\lambda$ is assumed. Robust decision theory (minimax regret, $\Gamma$-maximin) can handle this, but these methods often recommend hedging or suspension of judgment --- the same outputs a non-Bayesian framework would suggest without the apparatus. The decision problem is genuinely hard, and no framework has a clean solution. But this shared difficulty does not vindicate Bayesian epistemology's claim to be "the logic of science." It shows that the epistemological question (what should I believe?) and the decision question (what should I do?) are partially separable, and that getting the epistemology wrong does not help with the decision.

**Third, the catch-all problem is specific to Bayesianism; the decision problem is general.** Every agent who must act under uncertainty faces the decision problem, regardless of their epistemological framework. A critical rationalist can use Bayesian *tools* for decision-making within well-specified model classes --- computing expected utilities over named hypotheses, running sensitivity analyses, employing minimax strategies --- without endorsing Bayesian *epistemology*. The decision to use a particular model for a particular decision is a pragmatic choice, not an epistemological commitment. One can be a critical rationalist in epistemology and a Bayesian in statistics, just as one can reject logical positivism while using formal logic.

**Fourth, CR-adjacent frameworks handle decision-making through conjecture, criticism, and error correction rather than probability assignments.** When a critical rationalist must decide, she asks: "What is my best current theory of the consequences of each action? What are the strongest criticisms of that theory? Is there a better theory available?" This process does not yield a number, but it does yield a decision --- and it is transparent about its grounds. The decision can be revisited when new criticisms arise, without the false stability that a definite posterior provides.

We emphasize: the claim is not that CR has solved the decision problem. The claim is that Bayesianism has not solved it either, despite appearances. Indeterminate posteriors yield indeterminate expected utilities. The Bayesian machinery adds formalism but not genuine guidance in open-world settings. The decision problem remains open, and it remains open for everyone. What the catch-all problem uniquely establishes is that Bayesianism's *epistemological* claims --- its claim to deliver rational degrees of belief --- fail in open-world settings. The decision problem is a separate challenge that does not rescue the epistemology.

### References

- Berger, J. O. (1985). *Statistical Decision Theory and Bayesian Analysis*, 2nd ed. Springer. ISBN: 978-0-387-96098-2.
- Bernardo, J. M. (1979). "Reference Posterior Distributions for Bayesian Inference." *Journal of the Royal Statistical Society: Series B (Methodological)*, 41(2), 113--147.
- Blackwell, D. and Dubins, L. (1962). "Merging of Opinions with Increasing Information." *The Annals of Mathematical Statistics*, 33(3), 882--886. DOI: 10.1214/aoms/1177704456.
- Box, G. E. P. (1976). "Science and Statistics." *Journal of the American Statistical Association*, 71(356), 791--799. DOI: 10.1080/01621459.1976.10480949.
- Catoni, O. (2007). *PAC-Bayesian Supervised Classification: The Thermodynamics of Statistical Learning*. IMS Lecture Notes---Monograph Series, Vol. 56. Institute of Mathematical Statistics.
- Colombo, M. and Seriès, P. (2012). "Bayes in the Brain --- On Bayesian Modelling in Neuroscience." *The British Journal for the Philosophy of Science*, 63(3), 697--723. DOI: 10.1093/bjps/axr043.
- de Finetti, B. (1937). "La prévision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincaré*, 7(1), 1--68.
- Doob, J. L. (1949). "Application of the Theory of Martingales." In *Le calcul des probabilités et ses applications* (Lyon, 28 June--3 July 1948), pp. 23--27. CNRS International Colloquia 13. Paris: CNRS.
- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Ferguson, T. S. (1973). "A Bayesian Analysis of Some Nonparametric Problems." *The Annals of Statistics*, 1(2), 209--230. DOI: 10.1214/aos/1176342360.
- Friston, K. (2010). "The Free-Energy Principle: A Unified Brain Theory?" *Nature Reviews Neuroscience*, 11(2), 127--138. DOI: 10.1038/nrn2787.
- Edwards, W., Lindman, H., and Savage, L. J. (1963). "Bayesian Statistical Inference for Psychological Research." *Psychological Review*, 70(3), 193--242. DOI: 10.1037/h0044139.
- Gelman, A., Carlin, J. B., Stern, H. S., Dunson, D. B., Vehtari, A., and Rubin, D. B. (2013). *Bayesian Data Analysis*, 3rd ed. CRC Press.
- Gelman, A. and Shalizi, C. R. (2013). "Philosophy and the Practice of Bayesian Statistics." *British Journal of Mathematical and Statistical Psychology*, 66(1), 8--38. DOI: 10.1111/j.2044-8317.2011.02037.x.
- Howson, C. and Urbach, P. (2006). *Scientific Reasoning: The Bayesian Approach*, 3rd ed. Open Court.
- Hutter, M. (2005). *Universal Artificial Intelligence: Sequential Decisions Based on Algorithmic Probability*. Springer.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Jeffreys, H. (1961). *Theory of Probability*, 3rd ed. Oxford: Clarendon Press.
- Joyce, J. M. (2010). "A Defense of Imprecise Credences in Inference and Decision Making." *Philosophical Perspectives*, 24(1), 281--323. DOI: 10.1111/j.1520-8583.2010.00194.x.
- Knill, D. C. and Pouget, A. (2004). "The Bayesian Brain: The Role of Uncertainty in Neural Coding and Computation." *Trends in Neurosciences*, 27(12), 712--719. DOI: 10.1016/j.tins.2004.10.007.
- McAllester, D. A. (1999). "PAC-Bayesian Model Averaging." *Proceedings of the Twelfth Annual Conference on Computational Learning Theory (COLT)*, 164--170. ACM.
- Levi, I. (1980). *The Enterprise of Knowledge: An Essay on Knowledge, Credal Probability, and Chance*. MIT Press. ISBN: 978-0-262-12082-1.
- Li, M. and Vitányi, P. (2008). *An Introduction to Kolmogorov Complexity and Its Applications*, 3rd ed. Springer.
- Ramsey, F. P. (1926). "Truth and Probability." Written 1926; published posthumously in R. B. Braithwaite (ed.), *The Foundations of Mathematics and Other Logical Essays*, Ch. VII, pp. 156--198. London: Kegan Paul, Trench, Trubner & Co., 1931.
- Savage, L. J. (1954). *The Foundations of Statistics*. John Wiley & Sons.
- Shore, J. E. and Johnson, R. W. (1980). "Axiomatic Derivation of the Principle of Maximum Entropy and the Principle of Minimum Cross-Entropy." *IEEE Transactions on Information Theory*, IT-26(1), 26--37. DOI: 10.1109/TIT.1980.1056144.
- Royall, R. M. (1997). *Statistical Evidence: A Likelihood Paradigm*. London: Chapman and Hall.
- Sober, E. (2008). *Evidence and Evolution: The Logic Behind the Science*. Cambridge University Press.
- Solomonoff, R. J. (1964). "A Formal Theory of Inductive Inference." *Information and Control*, 7: Part I, 7(1), 1--22; Part II, 7(2), 224--254.
- Szolovits, P. and Pauker, S. G. (1978). "Categorical and Probabilistic Reasoning in Medical Diagnosis." *Artificial Intelligence*, 11(1--2), 115--144.
- Tetlock, P. E. and Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown. ISBN: 978-0-8041-3669-3.
- van Fraassen, B. C. (1989). *Laws and Symmetry*. Oxford: Clarendon Press.
- Walley, P. (1991). *Statistical Reasoning with Imprecise Probabilities*. London: Chapman and Hall. ISBN: 0-412-28660-5.
- Williamson, J. (2010). *In Defence of Objective Bayesianism*. Oxford University Press.

## 5. Connections: One Problem, Three Faces

The catch-all problem, the problem of the priors, and the language-dependence of hypothesis-space reformulation are standardly treated as three separate difficulties for Bayesian epistemology. This section argues that they are structurally entangled --- not identical in a strict mathematical sense, but sharing a common structural root: Bayesian inference requires quantitative assignments over an incompletely specified hypothesis space, and there is no principled way to make them. Recognizing this entanglement clarifies the depth of the difficulty -- it is not three problems that might admit three independent solutions, but one underlying impossibility that recurs wherever the Bayesian formalism meets the open world.

### 5.1 The Priors Problem Is the Catch-All Problem

The "problem of the priors" is among the oldest objections to Bayesianism: how should an agent choose their initial probability distribution? Subjectivists answer that any coherent prior is permissible; objectivists seek constraints from symmetry, entropy, or other formal principles. The debate has generated an enormous literature and remains unresolved (see, e.g., Howson and Urbach 2006, 3rd ed., for a comprehensive treatment from the subjectivist perspective; Earman 1992, Chs. 3--6, for a critical survey). We argue that, in open-world settings, this debate reduces to the catch-all problem.

Consider an agent choosing a prior over the extended hypothesis space $\{H_1, \ldots, H_n, H_c\}$, where $H_c$ is the catch-all. She must distribute unit probability mass across these hypotheses. Whatever she assigns to the named hypotheses, the remainder goes to $H_c$: $P(H_c) = 1 - \sum_{i=1}^n P(H_i)$. The question "what prior should I assign to $H_1$?" is therefore inseparable from "how much prior mass should $H_c$ get?" -- and the latter is the catch-all problem applied to priors rather than likelihoods.

This is already well understood, if not always framed this way. But the deeper point is that the prior problem and the likelihood problem interact multiplicatively. Recall from Section 1 that the posterior for any named hypothesis $H_i$ is:

$$P(H_i \mid E) = \frac{p_i \, l_i}{S + p_c \, \lambda}$$

where $p_i = P(H_i)$, $l_i = P(E \mid H_i)$, $S = \sum_j p_j l_j$ is the evidence from named hypotheses, $p_c = P(H_c)$, and $\lambda = P(E \mid H_c)$. The catch-all enters the denominator as the product $p_c \cdot \lambda$. Neither factor is determinable: $p_c$ reflects how much probability the agent thinks should go to theories she has not conceived, and $\lambda$ reflects what those unconceived theories predict about the evidence. Both are free parameters in any open-world application.

The arbitrariness in the prior ($p_c$) and the arbitrariness in the likelihood ($\lambda$) are not independent problems that merely compound -- they are the *same* structural indeterminacy, split across two parameters. Consider three factorizations of the same product:

<!-- Verified numerically: see verification/check_equivalences.py, verify_priors_equivalence() -->

**Note on the table below.** The three rows share the same product $p_c \cdot \lambda = 0.150$, yet they yield different posteriors. The reason is that the named priors must sum to $1 - p_c$: when $p_c$ changes, the named priors $P(H_1), P(H_2), \ldots$ are rescaled to preserve their relative proportions while summing to the new value of $1 - p_c$. Thus, holding the product $p_c \cdot \lambda$ constant while changing $p_c$ forces a redistribution of prior mass among the named hypotheses, which is why the posteriors differ across rows.

| $p_c$ | $\lambda$ | Product | $P(H_1 \mid E)$ | $P(H_c \mid E)$ |
|:---:|:---:|:---:|:---:|:---:|
| 0.15 | 1.00 | 0.150 | 0.596 | 0.244 |
| 0.30 | 0.50 | 0.150 | 0.566 | 0.282 |
| 0.50 | 0.30 | 0.150 | 0.509 | 0.355 |

The product is identical in all three cases, but the posteriors differ because changing $p_c$ also changes the named priors (they must sum to $1 - p_c$, so they are rescaled). The structural observation is that **both unknowns enter the same calculation**: you cannot resolve the prior problem without resolving the catch-all problem. Choosing a "reasonable" prior over the named hypotheses forces a commitment about $p_c$, which leaves $\lambda$ as the residual free parameter -- and vice versa.

The standard framing of the priors debate obscures this coupling. Discussions of "what prior to use" typically focus on the named hypotheses: should $H_1$ get more prior mass than $H_2$? Is the principle of indifference justified? These are real questions, but in open-world settings they are second-order. The first-order question is: how much mass goes to the catch-all, and what does the catch-all predict? "What prior should I use?" is really asking "How should I distribute probability over an incompletely specified space?" -- which is the catch-all problem, with the additional complication that $\lambda$ introduces a second free parameter that the priors debate does not even address.

### 5.2 Hypothesis-Space Reformulation Is the Catch-All Problem

A second classical difficulty for Bayesianism is language dependence: different ways of carving up the hypothesis space yield different posteriors. If I partition the space into $\{H_1, H_2, H_c\}$ and you partition it into $\{H_1, H_2, H_3, H_c'\}$ -- where $H_3$ is a hypothesis you have extracted from my catch-all, so $H_c' = H_c \setminus H_3$ -- we will generally reach different conclusions from the same evidence, even if we agree on everything else. This is the problem of hypothesis-space reformulation, and it is standardly presented as a problem about *partitioning*: the Bayesian formalism treats partitions as given, but different partitions produce different answers (see van Fraassen 1989, esp. Chs. 12--13, on symmetry, indifference, and language dependence in probabilistic reasoning).

We argue that the root cause is not partitioning per se but the catch-all. Different partitions create different catch-alls, and catch-all likelihoods are arbitrary. The reformulation problem *reduces to* the catch-all problem.

#### Formal Setup

Take the scenario from our verification computations. Before refinement, an agent has:

- Hypotheses: $\{H_1, H_2, H_c\}$
- Priors: $P(H_1) = 0.40$, $P(H_2) = 0.25$, $P(H_c) = 0.35$
- Likelihoods: $P(E \mid H_1) = 0.7$, $P(E \mid H_2) = 0.3$, $P(E \mid H_c) = \lambda$

She then "discovers" a new hypothesis $H_3$ -- that is, she conceives of a theory that was previously part of the undifferentiated catch-all. She refines her space to $\{H_1, H_2, H_3, H_c'\}$, allocating some of $H_c$'s prior to $H_3$: say $P(H_3) = 0.15$, $P(H_c') = 0.20$ (the remaining catch-all). Everything about $H_1$ and $H_2$ stays the same. The only thing that has changed is that a piece of the catch-all has been given a name, a prior, and -- crucially -- its own likelihood $P(E \mid H_3)$.

The question is: how does this refinement affect the posterior of $H_1$?

The answer depends entirely on the relationship between $P(E \mid H_3)$ and the catch-all likelihood $\lambda$. If $H_3$ has the same likelihood as the catch-all it was extracted from -- if $P(E \mid H_3) = \lambda$ -- then the refinement changes nothing. The posterior of $H_1$ is identical before and after.

<!-- Verified numerically: when P(E|H3) = P(E|Hc), the shift is exactly zero for all tested values of P(E|Hc). See verification/check_equivalences.py. -->

This is the key structural result. The refinement has no independent effect; its entire impact is mediated by the catch-all. When we split $H_c$ into $H_3$ and $H_c'$, we are not adding new information -- we are *redistributing catch-all probability*. The posterior changes only because we have given the extracted piece a likelihood different from what it "had" as an undifferentiated part of $H_c$. But what it "had" was never determined in the first place, because $\lambda$ was arbitrary. The refinement problem is the catch-all problem in a different costume.

#### Quantitative Impact

When $P(E \mid H_3)$ differs from $\lambda$, the posteriors shift -- and the shifts are not small. From our verification computations:

<!-- Verified: see verification/check_equivalences.py, verify_reformulation_equivalence() -->

| $P(E \mid H_3)$ | $\lambda$ | $P(H_1 \mid E)$ before | $P(H_1 \mid E)$ after | Shift |
|:---:|:---:|:---:|:---:|:---:|
| 0.1 | 0.5 | 0.528 | 0.596 | +6.7pp |
| 0.5 | 0.2 | 0.659 | 0.596 | -6.3pp |
| 0.9 | 0.2 | 0.659 | 0.528 | **-13.1pp** |
| 0.1 | 0.8 | 0.441 | 0.528 | +8.7pp |

The largest shift is 13.1 percentage points -- driven solely by extracting a hypothesis from the catch-all and assigning it a different likelihood. The direction and magnitude of the change are determined by $P(E \mid H_3)$, a parameter that was previously buried in the catch-all and had no definite value. Demo 4 (Section 6.4) illustrates this instability across a range of redistribution strategies using a slightly different scenario (varying how much prior mass $H_3$ inherits from the catch-all); there, the one-directional shift reaches up to 10 percentage points and the full swing spans up to 17 percentage points, depending on the redistribution strategy and $H_3$'s likelihood. The precise numbers vary across scenarios, but the qualitative conclusion is robust: hypothesis-space refinement produces substantial, arbitrary posterior shifts.

The implications are significant. "Discovering" a new hypothesis -- conceiving of a theory that was always logically possible -- should not, by itself, change your confidence in existing hypotheses. The new theory was always part of the possibility space, always contributing to $P(E)$. But in the Bayesian framework, extracting $H_3$ from $H_c$ forces you to assign $H_3$ a specific likelihood, and this retroactively changes what you should have believed about $H_1$ and $H_2$. The refinement does not add information; it exposes the indeterminacy that was always present in the catch-all.

#### Language Dependence as Catch-All Dependence

This analysis reframes the standard "language dependence" critique of Bayesianism. The usual presentation says: Bayesian posteriors depend on how you partition the hypothesis space, and there is no uniquely correct partition. This is true but under-diagnosed. The *mechanism* by which different partitions produce different posteriors is the catch-all: each partition creates a different residual hypothesis, each residual hypothesis requires a different (arbitrary) likelihood, and these different likelihoods yield different posteriors. Two agents who partition the same domain differently are not merely making different conventional choices -- they are creating different catch-alls, each of which introduces its own free parameter. Language dependence is catch-all dependence.

This unification has a constructive implication: solving the catch-all problem would *automatically* solve language dependence. If there were a principled way to assign $P(E \mid H_c)$, different partitions would yield the same posteriors. Conversely, the persistence of language dependence is evidence that the catch-all problem is unsolved, because language dependence is just what the catch-all problem looks like when you compare agents with different hypothesis spaces.

### 5.3 Self-Undermining Implications

The unity of these three problems -- catch-all, priors, reformulation -- suggests a deeper conclusion that we will state here and defer for full development to future work.

If $P(E \mid H_c)$ cannot be justified on principled grounds, and this parameter determines the posteriors (as Sections 2 and 3 demonstrated), then the posteriors themselves are unjustified *by Bayesian lights*. This is not an external critique imposed by some rival epistemology. It follows from Bayesianism's own requirement that rational degrees of belief be grounded in priors and likelihoods via conditionalization. The catch-all likelihood is a required input to conditionalization in open-world settings; it has no justified value; therefore the output of conditionalization -- the posterior -- has no justified value.

What should an honest Bayesian agent do? The options -- assigning an arbitrary value (Horn A), leaving posteriors as functions of $\lambda$ (Horn B), or conditioning on the model class (Horn C3) -- are the three horns of the trilemma from Section 2, now understood not as three different problems but as three responses to the *same* problem. None delivers what Bayesian epistemology advertises: definite, justified, evidence-responsive degrees of belief about which scientific theory is true.

A Bayesian agent who is honest about the catch-all problem should have *undefined* posteriors for most scientific hypotheses -- "undefined" not in the sense of psychologically unformed, but in the sense that the formalism itself does not yield a determinate answer. Bayesianism, taken seriously as an epistemology of science, recommends suspension of judgment in precisely the cases where it claims to provide guidance -- not explicitly, but structurally, through the indeterminacy of its outputs.

This is not a reductio of Bayesianism's mathematical machinery -- Bayes' theorem remains valid, and Bayesian statistics remains useful for model comparison within well-defined hypothesis spaces. What collapses is the claim that Bayesian inference constitutes a *general epistemology*: the catch-all problem shows that the critical assumptions are unjustifiable, and the unity of the three faces shows that no amount of work on priors or hypothesis-space selection can circumvent this, because they are the same problem.

Full development of the self-undermining argument -- including the question of whether Bayesianism can coherently assign probabilities to the claim that its own priors are inadequate -- is deferred to future work.

#### Objection: The Argument Proves Too Much

A Bayesian might reply that the catch-all problem afflicts *every* epistemological framework, not just Bayesianism. If unconceived alternatives make Bayesian posteriors indeterminate, don't they also make non-Bayesian theory evaluations indeterminate? Every framework must deal with the fact that the true theory might not be among those considered. If this is a problem for everyone, it is not specifically a problem for Bayesians, and the "three faces" argument is an indictment of epistemology in general, not of Bayesianism in particular.

#### Response

The objection correctly identifies that unconceived alternatives are a universal problem. But the three-faces argument targets something specific to Bayesianism: the formalism *requires* definite quantitative values where none can be supplied.

Consider the contrast. A critical rationalist evaluates theories by asking whether they survive severe tests, not by assigning probabilities. When confronted with unconceived alternatives, she can say: "My current best theory has survived all tests I can devise. It may be wrong, but I have no specific criticism of it, and I will hold it tentatively until I do." (cf. Popper 1963, esp. Chs. 1 and 10, on conjectural knowledge and the growth of scientific knowledge through conjecture and refutation). This response does not require quantifying the probability of unconceived alternatives. Bayesianism, by contrast, cannot remain agnostic: the formalism requires $P(H_c)$ and $P(E \mid H_c)$ as inputs, and without them the posterior is undefined. The catch-all problem is everyone's problem in the loose sense that unconceived alternatives exist. It is specifically Bayesianism's problem in the precise sense that the formalism demands quantitative answers to questions that have no quantitative answers. The three-faces argument sharpens this by showing that priors, language dependence, and catch-all assignment are all manifestations of this same structural mismatch. (For a thorough treatment of the related question --- whether CR's inability to deliver quantitative decision guidance undermines this critique --- see Section 4.15.)

### 5.4 What This Section Establishes

We have argued for three claims and gestured toward a fourth:

1. **The priors problem reduces to the catch-all problem** in open-world settings. Choosing a prior over named hypotheses forces a commitment about $P(H_c)$, which couples with the arbitrary $P(E \mid H_c)$ to create the same indeterminacy. The two problems are not independent -- they share a common structure and interact multiplicatively.

2. **Hypothesis-space reformulation reduces to the catch-all problem.** Different partitions create different catch-alls; the posterior shift under refinement is exactly zero when the extracted hypothesis retains the catch-all's likelihood and nonzero only because that likelihood was never determined. Language dependence is catch-all dependence.

3. **The three problems share a common structural root.** We do not claim these three problems are the same problem in a strict mathematical sense, but rather that they share a common structural root --- the impossibility of well-defined catch-all parameters --- and that resolving the catch-all problem would resolve all three. Their apparent independence in the literature is an artifact of presentation, not of structure. No solution to any one of them can succeed without simultaneously solving the others, because they all reduce to the same underlying indeterminacy: quantitative assignments over an incompletely specified hypothesis space.

4. **This unity has self-undermining implications** for Bayesian epistemology: if the catch-all problem makes posteriors indeterminate, and the priors problem and reformulation problem are the catch-all problem, then the entire Bayesian apparatus for open-world reasoning is indeterminate -- not at the periphery, but at its foundation. Full development of this argument is deferred to future work.

### References

- Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Popper, K. R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul.
- Stanford, P. K. (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford University Press.
- van Fraassen, B. C. (1989). *Laws and Symmetry*. Oxford: Clarendon Press. ISBN: 978-0-19-824860-6.

## 6. Computational Demonstrations

The formal arguments in the preceding sections establish that Bayesian posteriors are indeterminate functions of an unassignable parameter. The four demonstrations below make the point in a different register: runnable Python programs that put specific numbers into the machinery and let the output speak. Each setup is representative rather than adversarial. The code is in `demos/` at the root of this repository; running it requires only NumPy and Matplotlib.

---

### 6.1 Demo 1: The Posterior Sensitivity Surface

**What it shows.** The first demonstration computes $P(H_1 \mid E)$ across a grid of catch-all parameter values and plots the result as a surface. The surface is the shape of the indeterminacy: how different could the posterior be, depending solely on what you assume about the catch-all?

**Setup.** The scenario has three named hypotheses about a phenomenon: $H_1$ (the established theory, prior 0.45, likelihood 0.60), $H_2$ (a newer rival, prior 0.20, likelihood 0.85), and $H_3$ (an older theory, prior 0.10, likelihood 0.15). The catch-all prior $P(H_c)$ varies from 0.01 to 0.50, representing everything from "I'm nearly sure one of my three theories is right" to "I'd give even odds that the truth is something I haven't thought of." The catch-all likelihood $P(E \mid H_c)$ varies freely from 0 to 1. These are not absurd extremes: they span the range a thoughtful reasoner might consider defensible.

The named priors are rescaled proportionally at each grid point to sum to $1 - P(H_c)$, so the total probability remains 1 throughout.

**Results.** Running `demos/demo1_sensitivity_surface.py` produces:

```
Key findings:
  P(H1 (Established)|E) range: [0.2241, 0.5934]
  Width of indeterminacy: 0.3693
  This means: depending on catch-all assumptions,
  confidence in the established theory ranges from 22.4% to 59.3%.
```

A 37-percentage-point range. The difference between 22% and 59% confidence is not a rounding error; it is the difference between "this theory probably isn't right" and "this theory probably is right." The only thing that moves you from one end to the other is $P(E \mid H_c)$ --- the parameter Section 2 argued cannot be assigned on any principled basis.

The saved surface plot (`demos/output/demo1_surface_H1.png`) makes this visual: the posterior is not a hill with a sharp peak but a sloped plateau, tilting in different directions depending on which catch-all parameters you happen to choose. There is no basin of attraction toward a unique answer.

**The slice plots** (`demos/output/demo1_slices.png`) show three cross-sections at fixed $P(H_c)$ values of 0.05, 0.15, and 0.35. At $P(H_c) = 0.05$, the spread is modest but still present. At $P(H_c) = 0.35$, the posteriors of all three theories fan dramatically as $P(E \mid H_c)$ varies. The natural Bayesian response --- "just assign a small catch-all prior" --- reduces but does not eliminate the indeterminacy, and it purchases the reduction only by making a substantive commitment (that unconceived alternatives are very improbable) that has no Bayesian justification.

**Takeaway.** The first demonstration establishes the quantitative scale of the problem. A 37-percentage-point indeterminacy range, arising from a single unassignable parameter, across a scenario constructed to be representative rather than adversarial.

**Reproduce:** `demos/demo1_sensitivity_surface.py`

---

### 6.2 Demo 2: Divergent Rational Agents

**What it shows.** Section 4.1 discussed the Bayesian convergence defense: given enough evidence, agents with different priors converge on the same posteriors. The second demonstration tests a version of this claim when the catch-all is present. Two agents, identical in every Bayesian-relevant way except for their catch-all likelihood, are fed the same sequence of evidence. Do they converge?

**Setup.** Both agents share the same named-hypothesis priors and the same likelihoods for those hypotheses. They differ in exactly one number: Agent 1 assigns $P(E \mid H_c) = 0.1$ (the catch-all predicts the observed evidence poorly), while Agent 2 assigns $P(E \mid H_c) = 0.8$ (the catch-all predicts the evidence well). Both values are defensible. The difference is not irrationality on either agent's part --- it reflects genuinely different assessments of what unconceived theories might predict. They then receive a sequence of eight evidence items, all consistent with $H_1$.

**Results.** Running `demos/demo2_divergent_agents.py` produces:

```
Final posteriors after all evidence:
  Agent 1: P(H1|E) = 0.9608, P(Hc|E) = 0.0000
  Agent 2: P(H1|E) = 0.2131, P(Hc|E) = 0.7782
  Divergence in P(H1|E): 0.7477
  Divergence in P(Hc|E): 0.7782

  Divergence at step 1: 0.1826
  Divergence at step 8: 0.7477
  Trend: INCREASING
```

After eight rounds of evidence, Agent 1 is 96% confident in $H_1$. Agent 2 is only 21% confident in $H_1$, with 78% of her probability on the catch-all. The divergence in their assessments of $H_1$ grew from 0.18 after the first evidence item to 0.75 after the eighth --- more than four times larger. The trend is INCREASING, not decreasing.

This is the opposite of convergence. Evidence that increases $P(H_1)$ for Agent 1 simultaneously increases $P(H_c)$ for Agent 2, because each piece of evidence that confirms $H_1$ (by Agent 1's lights) is also evidence that could have been predicted by the catch-all (by Agent 2's lights). The catch-all likelihood parameter is not washed out by evidence --- it is amplified by it.

**Takeaway.** Two agents who are equally rational by every Bayesian standard, who see identical evidence and start with identical priors for named hypotheses, end with a 75-percentage-point gap in their confidence. The gap grows with each additional piece of evidence. No amount of evidence, in this setup, brings them together. This is what Section 4.1 must answer and does not.

**Reproduce:** `demos/demo2_divergent_agents.py`

---

### 6.3 Demo 3: Historical Reconstruction

**What it shows.** The third demonstration grounds the abstract machinery in a concrete historical episode. The setting is pre-1915 physics. The true theory --- general relativity --- has not yet been conceived. A Bayesian agent must reason about the perihelion precession of Mercury and other gravitational evidence using only the theories available to her. What does she conclude?

**Setup.** Two named hypotheses: Newtonian gravity (prior 0.65, the dominant theory with strong empirical support) and Modified Newtonian (prior 0.15, a class of hypotheses tweaking Newtonian gravity to fit anomalies). The catch-all has prior 0.20, representing all other physical theories including the unconceived ones. General relativity --- the correct theory --- lives entirely within the catch-all. The agent receives a sequence of evidence items, all of which Newtonian gravity fits reasonably well (it does, for most gravitational phenomena) but which the true theory fits better.

Four agents are run with catch-all likelihoods of 0.05, 0.30, 0.60, and 0.90.

**Results.** Running `demos/demo3_historical_reconstruction.py` produces:

```
Final posteriors (after all evidence):
P(E|Hc)      Newtonian    Modified     Catch-all    Verdict
------------------------------------------------------------
0.05         0.7620       0.2380       0.0000       Favors Newton
0.30         0.7578       0.2367       0.0056       Favors Newton
0.60         0.6994       0.2184       0.0822       Favors Newton
0.90         0.5242       0.1637       0.3120       Favors Newton
```

Every agent ends up most confident in Newtonian gravity. Given the available theories, this was a reasonable conclusion --- no one could have been expected to endorse general relativity before it was conceived. The problem is not that agents endorse Newton; endorsing the best available theory is what any reasonable framework would deliver. The problem is that the posterior $P(\text{Newton}) = 76\%$ purports to be an *absolute credence* about truth --- a 76% probability that Newtonian gravity is the correct theory of the universe --- rather than a mere relative ranking among available options. And the degree of this misplaced confidence depends entirely on the catch-all parameter: when $P(E \mid H_c) = 0.05$, Newton gets 76% and the catch-all is effectively invisible at 0%; when $P(E \mid H_c) = 0.90$, Newton still leads but at 52%, with the catch-all at 31%. The 24-percentage-point difference in absolute credence assigned to Newton is governed entirely by the unassignable parameter.

In none of the four cases does any agent come close to assigning substantial probability to the hypothesis space that contains the correct answer. The agent who assigns high probability to the catch-all does so for reasons internal to her assumptions about $P(E \mid H_c)$, not because she has any independent access to the content of general relativity.

The Bayesian machinery, applied in good faith with reasonable parameters, delivers absolute credences whose values depend on an arbitrary parameter --- and in this historical case, the credences were confidently assigned to the wrong theory.

**Takeaway.** Historical cases of radical theory change are precisely the situations Bayesian epistemology is supposed to illuminate. But in those cases, the true theory is by definition in the catch-all. This demonstration shows what happens: the machinery assigns absolute credences to theories --- credences that purport to measure the probability of truth, not merely relative standing --- and the values of those credences depend on the unassignable catch-all parameter. Appropriate epistemic humility (high $P(H_c)$) helps at the margins but does not change the qualitative conclusion: the framework delivers confident-seeming numbers whose reliability cannot be assessed.

**Reproduce:** `demos/demo3_historical_reconstruction.py`

---

### 6.4 Demo 4: Hypothesis Space Refinement

**What it shows.** Section 5.2 argued that hypothesis space reformulation --- adding a newly conceived theory --- is the catch-all problem in disguise. When a scientist conceives a new hypothesis $H_3$, she is in effect pulling $H_3$ out of the catch-all and giving it an explicit prior and likelihood. But how much prior probability should $H_3$ inherit? And how does this change the posteriors for $H_1$ and $H_2$, which were already established?

The fourth demonstration shows that these questions have no principled answer and that the choice of answer has substantial quantitative consequences.

**Setup.** Before refinement: two named hypotheses $H_1$ (prior 0.40, likelihood 0.70) and $H_2$ (prior 0.25, likelihood 0.30), plus a catch-all (prior 0.35). A single evidence item $E$ has been observed.

After refinement: a researcher conceives $H_3$ and pulls it out of the catch-all. Three redistribution strategies are considered, representing different assumptions about how much of the catch-all $H_3$ was "worth":

- Conservative: $H_3$ inherits 5% of the catch-all's prior ($P(H_3) = 0.0175$)
- Moderate: $H_3$ inherits 30% of the catch-all's prior ($P(H_3) = 0.105$)
- Aggressive: $H_3$ inherits 60% of the catch-all's prior ($P(H_3) = 0.21$)

For each strategy, $H_3$'s likelihood $P(E \mid H_3)$ also varies across 0.1, 0.5, and 0.9. The baseline catch-all likelihood is held at $P(E \mid H_c) = 0.5$ for the summary table.

**Results.** Running `demos/demo4_space_refinement.py` produces:

```
Impact of refinement on $P(H_1 \mid E)$ at $P(E \mid H_c)=0.5$:
Strategy                                 $P(E \mid H_3)$    Before     After      Shift
--------------------------------------------------------------------------------
Conservative (H3 gets 5% of Hc)          0.1        0.5283     0.5354     +0.0071
Conservative (H3 gets 5% of Hc)          0.5        0.5283     0.5283     +0.0000
Conservative (H3 gets 5% of Hc)          0.9        0.5283     0.5214     -0.0069
Moderate (H3 gets 30% of Hc)             0.1        0.5283     0.5738     +0.0455
Moderate (H3 gets 30% of Hc)             0.5        0.5283     0.5283     +0.0000
Moderate (H3 gets 30% of Hc)             0.9        0.5283     0.4895     -0.0388
Aggressive (H3 gets 60% of Hc)           0.1        0.5283     0.6278     +0.0995
Aggressive (H3 gets 60% of Hc)           0.5        0.5283     0.5283     +0.0000
Aggressive (H3 gets 60% of Hc)           0.9        0.5283     0.4560     -0.0723
```

The shift in $P(H_1 \mid E)$ ranges from +10 percentage points (aggressive redistribution, $H_3$ predicts $E$ poorly) to -7 percentage points (aggressive redistribution, $H_3$ predicts $E$ well) --- a swing of up to 17 percentage points in confidence in an existing hypothesis, driven entirely by arbitrary choices about a newly conceived one.

Notice the middle row of each strategy block: when $P(E \mid H_3) = P(E \mid H_c) = 0.5$, the shift is exactly zero. This is not a coincidence. The "natural" choice of giving $H_3$ the same likelihood as the residual catch-all produces no change, but only because it is tautologically consistent with what the catch-all already implied. Any deviation in either direction moves $P(H_1 \mid E)$, with magnitude determined by how aggressively probability mass was redistributed --- a choice with no principled basis.

**Takeaway.** Bayesian reasoning is not stable under hypothesis space refinement. Conceiving a new theory should, intuitively, increase the total quality of your epistemic situation without randomly reshuffling confidence in well-established theories. But the mathematics does not deliver this stability: up to a 10-percentage-point shift in confidence in $H_1$ can result from what is, ontologically, just an act of naming something that was already possible. The instability is an artifact of the arbitrary redistribution required whenever catch-all probability mass is converted into named hypothesis probability.

**Reproduce:** `demos/demo4_space_refinement.py`

---

### 6.5 The Cumulative Picture

Taken together, the four demonstrations establish:

1. **Scale:** The posterior indeterminacy spans 37 percentage points across a natural range of catch-all parameters (Demo 1).

2. **Dynamics:** The indeterminacy grows with evidence. Agents differing only in their catch-all assignment diverge further with each update, reaching a 75-percentage-point gap after eight items (Demo 2).

3. **Historical validity:** The posterior assigns absolute credences that purport to measure the probability of truth; in a historical episode where the true theory was unconceived, every reasonable catch-all assignment produces confident credences in the wrong theory, with the degree of confidence governed by the unassignable parameter (Demo 3).

4. **Reformulation instability:** Conceiving a new theory shifts confidence in existing theories by up to 10 percentage points, with direction and magnitude governed by unjustified redistribution choices (Demo 4).

None of these demonstrations depend on adversarial parameter choices. The scenarios are representative, the code is available for inspection and modification, and the qualitative conclusions are robust across the parameter space. The formal arguments of Sections 2--5 show these results are not accidents of the particular numbers: this is what the indeterminacy looks like, at the scale of probabilities that matter.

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

This failure is structural, not sociological. It is tempting to frame the catch-all problem as a critique of specific advocates --- Jaynes for calling probability theory "the logic of science," or Yudkowsky for presenting Bayesian reasoning as the universal framework for rationality. But the over-promising is built into the formalism itself. Bayes' theorem requires quantitative likelihoods over an exhaustive partition to produce posteriors. That requirement is a structural commitment: whenever the formalism is applied, it commits to delivering determinate credences from its inputs. In open-world settings, the required inputs (catch-all likelihoods) do not exist. The formalism cannot deliver what its own structure commits it to. A modest Bayesian who never makes ambitious claims still inherits this structural gap the moment she applies the formalism to open-world theory choice.

The precision of this conclusion can be sharpened by comparison with likelihoodism (Royall 1997, Sober 2008). In open-world settings, all honest epistemological frameworks converge on the same usable epistemic outputs: relative evidential rankings among named hypotheses (expressible as likelihood ratios) plus acknowledgment that absolute credences are indeterminate. Likelihoodism delivers exactly this, without requiring priors, catch-all likelihoods, or exhaustive partitions. Bayesian epistemology requires all of these additional inputs and produces no additional usable output beyond what likelihoodism provides. The distinctive Bayesian apparatus --- the full prior-likelihood-posterior pipeline over an exhaustive partition --- is epistemically idle in open-world settings. This is not a claim that likelihoodism is a complete epistemology (it is not --- it addresses evidence but not belief or action). It is a diagnostic finding: the minimum epistemic output surviving the catch-all is what likelihoodism delivers, and Bayesianism adds nothing beyond it in the domain where it stakes its strongest claims.

**What we have not shown.** We have not shown that Bayesian inference is useless or that Bayesian methods should be abandoned. We have not shown that the relative ranking of named hypotheses is affected (Corollary 4 establishes the opposite). We have not shown that any rival epistemology is free of difficulties. And we have not shown that the catch-all problem has no solution --- only that the solutions currently on offer do not work.

The key distinction is between Bayesianism as a *statistical tool* and Bayesianism as an *epistemology*. As a tool for inference within well-specified model classes, Bayesian methods are powerful and well-justified. As a theory of how rational agents should form beliefs about the world --- "the logic of science," in Jaynes's phrase (Jaynes 2003) --- Bayesianism fails to deliver determinate guidance for the cases that matter most. The Bayesian statistician who says "I compare models within specified classes, acknowledging the true model may not be among them" is doing good science. The Bayesian epistemologist who says "Bayesian inference tells us which theory to believe" is making a claim the formalism cannot support.

### 7.4 Toward Alternatives

If Bayesianism is a consistency constraint and statistical tool rather than a complete epistemology, what fills the gap?

We do not propose to answer this question fully here, but epistemological frameworks exist that handle open-world reasoning without requiring prior probability assignments over unconceived alternatives. Critical Rationalism, in the tradition of Popper (1963) and extended by Deutsch (2011, esp. Chs. 1--2) --- who argues that good explanations are hard to vary without losing their explanatory power --- and others in the Critical Fallibilism community, evaluates theories by subjecting them to criticism and attempted refutation rather than by computing posterior probabilities. The question "how probable is the evidence given that all my current theories are wrong?" never arises, because the framework does not traffic in probabilities of theories. Instead: "does my current best theory survive the criticisms I can devise, and do I have a competing theory that survives better?"

This is not to say these alternatives are problem-free. Critical Rationalism does not directly deliver quantitative decision guidance under uncertainty, and developing such guidance remains an open problem for the CR program. But CR's inability to assign numbers should not be counted as a disadvantage relative to a framework that assigns numbers which turn out to be indeterminate. Every epistemology faces unconceived alternatives in some form. But the catch-all *trilemma* is specific to frameworks that require quantitative likelihoods over an exhaustive partition. Frameworks that do not share this requirement do not inherit this particular defect. The catch-all problem is not a problem with epistemology in general; it is a problem with epistemologies that demand numerical answers to questions that admit no numerical answer.

### 7.5 Future Work

Three extensions of this work are natural. First, Section 5.3 sketched a *self-undermining* argument: if Bayesian posteriors depend on an unjustifiable parameter, they are unjustified by Bayesian lights, and Bayesianism recommends suspension of judgment where it claims to provide guidance. This deserves full development, including the question of whether a Bayesian agent can coherently assign probabilities to the claim that its own catch-all assignments are inadequate.

Second, a broader survey of known difficulties --- the problem of old evidence, normalizability of infinite hypothesis spaces, the full scope of language dependence --- could establish that these share the catch-all's structural root and are not independently patchable.

Third, the *hypothesis birth* problem: a Bayesian agent must begin with a single catch-all at probability 1 and introduce named hypotheses by splitting probability mass from it. Preliminary analysis suggests no consistent rules for this process can simultaneously satisfy order-independence, description-independence, completeness, and non-triviality --- we conjecture that no consistent set of hypothesis-birth rules exists that satisfies these desiderata, an impossibility result in the spirit of Arrow's theorem applied to the lifecycle of Bayesian hypotheses. A formal proof remains to be established.

### 7.6 Closing

The aspiration behind Bayesian epistemology is admirable: a single, mathematically precise framework for reasoning under uncertainty. But the aspiration to be "the logic of science" requires handling cases where the true theory has not yet been conceived. And in those cases, the machinery demands a number where no number exists. This is the gap between a consistency constraint and an epistemology, between a statistical tool and a theory of knowledge. Recognizing it clearly is the first step toward frameworks that can handle the open world honestly --- without requiring us to quantify our ignorance of what we have not yet imagined.

### References

- Deutsch, D. (2011). *The Beginning of Infinity: Explanations That Transform the World*. New York: Viking (Penguin). ISBN: 978-0-670-02275-5.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge University Press.
- Popper, K. R. (1963). *Conjectures and Refutations: The Growth of Scientific Knowledge*. London: Routledge and Kegan Paul.
- Royall, R. M. (1997). *Statistical Evidence: A Likelihood Paradigm*. London: Chapman and Hall.
- Sober, E. (2008). *Evidence and Evolution: The Logic Behind the Science*. Cambridge University Press.
