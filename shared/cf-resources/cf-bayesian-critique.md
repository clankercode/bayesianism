# Critical Fallibilism's Critique of Bayesian Epistemology

## A Primer for the Bayesian Inconsistencies Project

---

## 1. CF's Core Epistemological Position

Critical Fallibilism (CF) is an epistemology developed by Elliot Temple, building on Karl Popper's critical rationalism (CR) and incorporating ideas from Ayn Rand's Objectivism and Eli Goldratt's Theory of Constraints. Its core epistemological claims are:

**Knowledge grows by conjecture and criticism, not by justification.** Following Popper, CF holds that we learn by proposing conjectures (guesses, theories, explanations) and then subjecting them to criticism. Ideas that survive criticism are tentatively accepted; ideas that are refuted by criticism are rejected. There is no positive justification --- no way to establish that an idea is true or probably true. We can only find and correct errors.

**Ideas are evaluated in a binary way: refuted or non-refuted.** This is CF's most distinctive contribution beyond Popper's CR. Rather than evaluating ideas on a spectrum of confidence (strong/weak, more/less supported), CF holds that a criticism either identifies a decisive error in an idea or it does not. There are no degrees of refutation. An idea with zero known errors is non-refuted; an idea with one or more known errors is refuted. As Temple puts it: "Our tool is refutation not support. Either an idea has been refuted or it hasn't."

**Probability is not a core part of epistemology.** CF does not reject probability theory or statistics as mathematical tools useful in science and engineering. What it rejects is the use of probabilities as evaluations of ideas, theories, or hypotheses. Probability applies to repeatable physical events (dice, coin flips, radioactive decay); it does not apply to the evaluation of explanatory theories. The question "how probable is general relativity?" is, on this view, confused.

**Fallibilism is taken seriously.** We are unavoidably capable of making mistakes. This is not a reason for paralysis or scepticism --- it means we should focus on finding and correcting errors rather than seeking guarantees of truth. Knowledge is conjectural, tentative, and open to revision, but it is still genuine knowledge.

## 2. CF's Specific Objections to Bayesianism

CF's critique of Bayesianism runs along several lines, drawing on the Popperian tradition and adding its own emphasis:

### 2.1. Bayesianism is Justificationist

The deepest objection is that Bayesian epistemology is a form of justificationism --- the view that ideas should be supported, confirmed, or made probable by evidence. In the Bayesian framework, evidence raises or lowers the probability of a hypothesis, and rational belief is a matter of having the right credences given the evidence. Popper argued that this entire framework is mistaken. Confirming evidence cannot establish or make probable the parts of a theory that go beyond the evidence (the Popper-Miller theorem, 1983). We should instead seek to criticise and eliminate theories, not to justify them.

### 2.2. The Negation Problem (Deutsch)

David Deutsch has argued that if a theory T (e.g., "the sun is powered by nuclear fusion") has explanatory value, its negation ~T ("the sun is not powered by nuclear fusion") has none. But probability requires P(T) + P(~T) = 1. If the explanatory value of T were represented by a probability q, then ~T would have probability 1-q --- implying 1-q units of explanatory value for a claim with zero explanatory content. This shows that explanatory value and probability are fundamentally different kinds of assessment.

### 2.3. The Structurelessness of Bayesian Theory Failure

Deutsch has also argued that Bayesianism offers a "structureless conception of how theories can fail." In the Bayesian framework, theories gain credence through confirmation and lose it through disconfirmation. But this misses the structure of criticism: most theories in science are rejected not because they fail a direct experimental test, but because they are poor explanations --- they are ad hoc, have no mechanism, are internally inconsistent, fail to connect to neighbouring theories, etc. Bayesian epistemology has no apparatus for this kind of structured criticism. It reduces all evaluation to a single number (credence), losing the rich structure of critical arguments.

### 2.4. Probability Does Not Apply to Ideas

Following Popper, CF holds that probability applies to events in the world, not to ideas. You can assign a probability to a coin landing heads; you cannot meaningfully assign a probability to "quantum mechanics is true." The question is not well-defined: over what sample space? With what measure? Bayesians interpret this as subjective credence, but Temple (following Popper) argues that subjective confidence is not a valid basis for epistemology. What matters is whether a theory survives criticism, not how confident someone feels about it.

### 2.5. The Infinite Regress of Priors

Bayesian updating requires a prior distribution. Where does the prior come from? If from evidence, then that evidence must also be processed via a prior, leading to infinite regress. If from convention (maximum entropy, Solomonoff, etc.), then the posterior inherits the arbitrariness of the convention. CF regards this as a symptom of the underlying justificationist error: the search for positive foundations where none exist.

## 3. How CF Avoids the Problems Our Papers Identify

Our project has identified several structural problems in Bayesian epistemology: the catch-all collapse, evidence individuation, winner reversal, and computational incoherence. CF avoids all of these because it does not use the machinery that generates them.

### 3.1. The Catch-All Collapse

Our catch-all paper shows that P(E|Hc) --- the likelihood of evidence given "none of the above" --- is irreducibly arbitrary, producing posterior indeterminacy of 37+ percentage points. CF avoids this entirely: it does not assign probabilities to hypotheses at all. When a scientist considers that all current theories might be wrong, this is handled not by a catch-all likelihood term but by the recognition that all knowledge is conjectural. You hold your best non-refuted theory tentatively, ready to replace it if a criticism or a better conjecture arrives. No numerical probability over unconceived alternatives is needed.

### 3.2. Evidence Individuation

Our individuation paper shows that Bayesianism is silent on how to carve observations into evidence items, and that different individuations produce arbitrarily different posteriors. CF avoids this because it does not use evidence to compute a probability. Evidence plays a different role: it is used in critical arguments. A piece of evidence is relevant if it constitutes or supports a criticism of an idea. The question "should this count as one piece of evidence or three?" does not arise in the same form, because evidence is not being fed into a probability formula. What matters is whether the evidence, however carved, supports a decisive criticism.

### 3.3. Winner Reversal

Our winner-reversal paper shows that expanding the hypothesis space can reverse which hypothesis "wins," because Bayesianism provides no principled rule for redistributing priors. CF avoids this because ideas are not ranked by probability. A new hypothesis does not "steal" prior mass from existing ones. It is simply a new conjecture to be evaluated by criticism. If the new conjecture survives criticism and an old one does not, you adopt the new one. If both survive, you have a genuine open problem requiring further criticism. The machinery of prior redistribution is absent.

### 3.4. Computational Incoherence

Our planned computational-incoherence paper argues that no bounded agent can maintain Bayesian coherence because the probability axioms presuppose logical omniscience. CF explicitly rejects the need for logical omniscience. Binary evaluation (refuted/non-refuted) does not require tracking all logical relationships between all propositions. You identify criticisms as you encounter them, correct errors as you find them, and accept fallibility about what errors remain undiscovered. The framework is inherently compatible with bounded, error-prone agents --- indeed, it is designed for them.

## 4. What Would CF Say About Our Results?

CF would likely regard our results as demonstrations of the failures predicted by Popper's critique of justificationism:

1. **The catch-all collapse** shows that you cannot assign probabilities to the full space of theories because the full space is not and cannot be known. This is a formalisation of Popper's point that scientific theories are conjectures about an open-ended reality.

2. **Evidence individuation** shows that even the inputs to Bayes' theorem are underdetermined. This reflects the Popperian insight that observations are always theory-laden --- what counts as "the evidence" depends on background knowledge and interpretive choices, not on a neutral input stream.

3. **Winner reversal** shows that non-evidential modelling choices determine Bayesian conclusions. This is a symptom of the framework's dependence on priors, which CF regards as the price of trying to justify beliefs numerically rather than evaluating them critically.

4. **Computational incoherence** shows that the Bayesian ideal is unrealisable. CF would see this as unsurprising: an epistemology designed for logically omniscient agents was never going to work for fallible ones.

CF's answer to "what should you believe?" is: believe whatever survives criticism. This does not require priors, likelihoods, catch-all terms, evidence individuation rules, or logical omniscience. It requires the ability to generate conjectures and evaluate criticisms --- which are the things humans and scientists actually do.

## 5. Key Sources

### Critical Fallibilism (Elliot Temple)

- [Introduction to Critical Fallibilism](https://criticalfallibilism.com/introduction-to-critical-fallibilism/) --- Overview of CF's core principles
- [Introduction to Critical Rationalism](https://criticalfallibilism.com/introduction-to-critical-rationalism/) --- CF's presentation of the Popperian foundations
- [Yes or No Philosophy](https://criticalfallibilism.com/yes-or-no-philosophy/) --- The argument for binary evaluation of ideas
- [Ideas Should Be Judged as Refuted or Non-Refuted](https://criticalfallibilism.com/ideas-should-be-judged-as-refuted-or-non-refuted/) --- Detailed case against degree-based evaluation
- [Uncertainty and Binary Epistemology](https://criticalfallibilism.com/uncertainty-and-binary-epistemology/) --- How CF handles uncertainty without probabilities
- [Bayes and Induction](https://curi.us/1417-bayes-and-induction) --- Temple's direct critique of Bayesian reasoning
- [Rejecting Gradations of Certainty](https://curi.us/1917-rejecting-gradations-of-certainty) --- Against probabilistic degrees of belief
- [Criticism of Eliezer Yudkowsky on Karl Popper](https://curi.us/2063-criticism-of-eliezer-yudkowsky-on-karl-popper) --- Response to Yudkowsky's claim that Popperianism is a special case of Bayesianism

### David Deutsch

- [Simple Refutation of the 'Bayesian' Philosophy of Science](https://www.daviddeutsch.org.uk/2014/08/simple-refutation-of-the-bayesian-philosophy-of-science/) --- The negation argument and structurelessness critique
- [Against Bayesianism (podcast with Joe Walker)](https://josephnoelwalker.com/139-david-deutsch/) --- Extended discussion of the Popper-Miller theorem, explanation vs. credence, and the limits of probability; April 2022

### Karl Popper

- *The Logic of Scientific Discovery* (1959) --- The foundational rejection of induction and probability as epistemology
- *Conjectures and Refutations* (1963) --- The conjecture-and-criticism model of knowledge growth
- *Objective Knowledge* (1972) --- Popper's mature epistemology, including explicit critique of Bayesianism
- Popper, K. and Miller, D. (1983). "A proof of the impossibility of inductive probability." *Nature*, 302, 687--688. --- The Popper-Miller theorem showing probabilistic support is never inductive

### Academic Literature: CR vs. Bayesianism

- Albert, M. (2017). "How Bayesian Rationality Fails and Critical Rationality Works." *Homo Oeconomicus*, 34(4), 313--341. [doi:10.1007/s41412-017-0062-3](https://link.springer.com/article/10.1007/s41412-017-0062-3) --- Argues Bayesian recipes fail in both large and small worlds; critical rationality succeeds
- Masrani, V. (2020). [Critical Rationalism and Bayesian Epistemology](https://vmasrani.github.io/blog/2020/vaden_second_response/) --- Detailed response arguing CR's decision-making framework is superior to maximum expected utility
- Warny, C. (2022). [Taking Bayesianism Seriously](https://cwarny.medium.com/taking-bayesianism-seriously-8440a2a16a9b) --- Shows strict self-consistency in Bayesianism leads to contradictions; draws on Deutsch and Popper

### LessWrong Debates

- [Bayesianism versus Critical Rationalism](https://www.lesswrong.com/posts/7wzZsPdhXiAStKANw/bayesianism-versus-critical-rationalism) --- Overview of the debate between the two traditions
- [Bayesian Epistemology vs Popper](https://www.lesswrong.com/posts/YewDsZEMryWTv5Fxf/bayesian-epistemology-vs-popper) --- Temple's post on LessWrong arguing against the Bayesian subsumption of Popper
- [Simple Refutation of the 'Bayesian' Philosophy of Science (LessWrong discussion)](https://www.lesswrong.com/posts/QjxYbo9yotsAH647Z/simple-refutation-of-the-bayesian-philosophy-of-science) --- Community discussion of Deutsch's argument

### Other

- Ngo, R. [Why I'm Not a Bayesian](https://www.mindthefuture.info/p/why-im-not-a-bayesian) --- Arguments about fuzzy truth-values and model-based reasoning, with connections to Popper
