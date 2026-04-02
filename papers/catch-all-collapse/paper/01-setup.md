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
