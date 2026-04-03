# Measure-Theoretic and Continuous-Space Paradoxes in Bayesian Reasoning

**Research Report -- April 2026**

## 1. Overview and Motivation

Bayesian epistemology requires that rational agents represent their beliefs as probability distributions and update via conditionalization. When the hypothesis space is finite and discrete, this machinery works cleanly (modulo our existing critiques: catch-all collapse, evidence individuation, winner reversal). But realistic scientific inference almost always involves *continuous* parameter spaces -- physical constants, model parameters, spatial coordinates, field strengths. The move to continuous spaces introduces a family of measure-theoretic problems that are not mere technical inconveniences but genuine sources of epistemic indeterminacy. This report surveys the most important such problems and assesses their potential as a fourth paper in our series.

---

## 2. The Borel-Kolmogorov Paradox: Conditioning Is Not Well-Defined

### The Problem

When P(B) > 0, conditional probability P(A|B) = P(A and B)/P(B) is well-defined. When P(B) = 0 -- which happens routinely for specific parameter values in continuous spaces -- the ratio formula breaks down entirely. The Borel-Kolmogorov paradox demonstrates that different ways of approaching the same measure-zero conditioning event yield *different* conditional distributions.

The classic example: a random variable uniformly distributed on the unit sphere. Conditioning on a great circle (a measure-zero event) gives different answers depending on whether you parameterize the problem using latitude/longitude, Cartesian projections, or other coordinate systems. Each parameterization induces a different limiting sequence of non-zero-measure events converging to the great circle, and these limits disagree.

### Epistemological Significance

Three philosophical analyses are particularly relevant:

**Rescorla (2015)** argues that the paradox reveals a deep connection between probability and *intensionality*. An agent's way of *representing* a conditioning event rationally influences her credal assignment, even for an ideal agent with infinite computational capacity. This is a "Frege case" for probability: co-referential descriptions of the same event can rationally mandate different credences. The paradox persists even when we move to conditional expectations (the Kolmogorov-standard resolution), because the choice of sub-sigma-algebra used to define the conditional expectation is itself a representational choice.
-- Rescorla, Michael. "Some Epistemological Ramifications of the Borel-Kolmogorov Paradox." *Synthese* 192 (2015): 735--767. [doi:10.1007/s11229-014-0586-z](https://link.springer.com/article/10.1007/s11229-014-0586-z)

**Gyenis, Hofer-Szabo, and Redei (2017)** offer a deflationary response: using conditional expectations (the mathematically correct notion of conditionalization in measure theory), the paradox dissolves. Different parameterizations are not computing "the same" conditional probability differently -- they are computing *different* conditional expectations relative to *different* sub-sigma-algebras, and the apparent conflict is a category error.
-- Gyenis, Zalan, Gabor Hofer-Szabo, and Miklos Redei. "Conditioning Using Conditional Expectations: The Borel-Kolmogorov Paradox." *Synthese* 194 (2017): 2595--2630. [doi:10.1007/s11229-016-1070-8](https://link.springer.com/article/10.1007/s11229-016-1070-8)

**Meehan and Zhang (2021)** push back against the deflationary view, arguing that the paradox arises just as forcefully for *physical probability* (chance), not just epistemic probability. They formulate the paradox carefully in physical settings and show it is "a puzzle for everyone, regardless of one's preferred probability formalism."
-- Meehan, Alexander, and Snow Zhang. "The Borel-Kolmogorov Paradox Is Your Paradox Too: A Puzzle for Conditional Physical Probability." *Philosophy of Science* 88, no. 5 (2021): 868--877. [PhilSci Archive preprint](https://philsci-archive.pitt.edu/18434/)

### Assessment

The Borel-Kolmogorov paradox is well-studied philosophically. The key unresolved tension is between the Gyenis-Redei deflationary resolution (the paradox is a pseudo-paradox) and the Rescorla/Meehan-Zhang view (the paradox reveals genuine representational dependence in conditionalization). For our purposes, the important point is: *even the deflationary resolution concedes that conditionalization requires choosing a sub-sigma-algebra*, and this choice is not determined by probability theory itself.

---

## 3. Improper Priors and Non-Conglomerability

### The Problem

"Non-informative" priors (uniform over an infinite space, Jeffreys priors, reference priors) are typically *improper* -- they do not integrate to 1 and are not genuine probability distributions. They are widely used in Bayesian practice under the rationale that the resulting posteriors are proper. But this rationale conceals several paradoxes.

**Stone's Paradox / The Flatland Paradox.** A person takes a random walk on a 2D grid, buries treasure, then takes one final random step. An observer sees the final position. Using a flat improper prior over all grid positions, the Bayesian posterior assigns probability 3/4 to an event whose true frequency is 1/4. The Bayesian agent's calibration is *systematically wrong*, and the error does not wash out with more data -- it is a structural artifact of the improper prior. The root cause is *non-conglomerability*: the conditional probabilities P(A|x) = 3/4 for every observation x, yet the marginal P(A) = 1/4, a logical impossibility for proper probabilities.
-- Stone, M. "Strong Inconsistency from Uniform Priors." *Journal of the American Statistical Association* 71, no. 353 (1976): 114--116.
-- Wasserman, Larry. "Flat Priors in Flatland: Stone's Paradox." *Normal Deviate* blog, 2012. [Link](https://normaldeviate.wordpress.com/2012/12/08/flat-priors-in-flatland-stones-paradox/)

**Schervish, Seidenfeld, and Kadane (1984)** proved that *every* finitely additive probability (the kind that improper priors normalize to) is non-conglomerable in some partition. This is not a pathology of specific priors but a theorem about the entire class.
-- Schervish, Mark J., Teddy Seidenfeld, and Joseph B. Kadane. "The Extent of Non-Conglomerability of Finitely Additive Probabilities." *Zeitschrift fur Wahrscheinlichkeitstheorie und verwandte Gebiete* 66, no. 2 (1984): 205--226. [doi:10.1007/BF00531529](https://link.springer.com/article/10.1007/BF00531529)

**Kadane, Schervish, and Seidenfeld (1996)** showed that with improper priors, a Bayesian can design an experiment whose conclusion is predetermined -- "reasoning to a foregone conclusion." The data literally cannot change the agent's mind, because the improper prior has already fixed the answer.
-- Kadane, Joseph B., Mark J. Schervish, and Teddy Seidenfeld. "Reasoning to a Foregone Conclusion." *Journal of the American Statistical Association* 91, no. 435 (1996): 1228--1235. [CMU preprint](https://www.cmu.edu/dietrich/philosophy/docs/seidenfeld/Reasoning%20to%20a%20Foregone%20Conclusion.pdf)

### Assessment

The improper prior literature is well-developed in statistics but *under-appreciated in epistemology*. The standard Bayesian epistemologist's response is "just use proper priors." But this is question-begging in exactly the way our catch-all paper exposes: for continuous parameter spaces, there is no principled way to assign a proper prior without smuggling in representational assumptions that do real epistemic work. The Jaynes defense (treat improper priors as limits of proper priors) has been shown to fail in specific cases -- the limiting behavior can depend on *which* sequence of proper priors you choose.

---

## 4. The Marginalization Paradox

### The Problem

Dawid, Stone, and Zidek (1973) identified cases where marginalizing over a nuisance parameter before versus after computing the posterior gives *different answers*. Specifically: compute the joint posterior for (theta, phi), then marginalize over phi to get P(theta|data); alternatively, marginalize the prior over phi first to get a marginal prior for theta, compute the reduced likelihood, and apply Bayes' theorem. With proper priors, these must agree. With improper priors, they can disagree -- sometimes radically.

-- Dawid, A. P., M. Stone, and J. V. Zidek. "Marginalization Paradoxes in Bayesian and Structural Inference." *Journal of the Royal Statistical Society, Series B* 35, no. 2 (1973): 189--233. [JSTOR](https://www.jstor.org/stable/2984907)

Jaynes (1980, and in *Probability Theory: The Logic of Science*, Ch. 15) argued that the paradox arises from misusing improper priors -- treating sigma-finite measures as if they were probability distributions. His resolution: always approach improper priors as limits of proper priors, and the paradox disappears if you take limits correctly.

But this "resolution" merely relocates the problem: *which* limiting sequence of proper priors should you use? Different sequences can give different answers, and there is no purely Bayesian criterion for choosing among them. The marginalization paradox thus connects directly to our catch-all collapse argument: both expose inputs to Bayesian inference that are underdetermined by the framework itself.

### Assessment

Moderate novelty as a standalone argument (it has been discussed in statistics since 1973), but high value as part of a unified critique showing that continuous-space Bayesian reasoning introduces *multiple* sources of indeterminacy beyond the catch-all.

---

## 5. Parameterization Dependence: The Deepest Problem

### The Problem

For continuous models, the choice of parameterization affects:

1. **Which prior is "uniform"**: A flat prior on theta is not flat on f(theta) for nonlinear f. Bertrand's paradox is the classic illustration -- "random chord of a circle" admits multiple natural parameterizations, each inducing a different uniform distribution and different posterior.

2. **Which prior is "non-informative"**: Jeffreys priors achieve a form of reparameterization invariance, but only for the Fisher information metric, and only for one-parameter models. For multi-parameter models, Jeffreys' rule fails and must be replaced by reference priors, which themselves depend on ordering nuisance parameters.

3. **Model comparison via Bayes factors**: The marginal likelihood integral changes under reparameterization, so Bayes factors -- the Bayesian tool for model comparison -- are parameterization-dependent.

4. **MAP estimates**: Maximum a posteriori estimates are not reparameterization-invariant (unlike MLEs). The "most probable" parameter value depends on how you describe the parameter space.

**Lele (2020)** demonstrates devastating practical consequences: in wildlife population analysis, different parameterizations of the same biological model (probability scale vs. logit scale) yield different conservation conclusions from "non-informative" Bayesian analysis. He identifies five specific pathologies: subjective inference masquerading as objective, cryptic biases from induced priors, unrealistic independence assumptions, compromised prediction intervals, and MCMC reparameterization influencing scientific conclusions.
-- Lele, Subhash R. "Consequences of Lack of Parameterization Invariance of Non-informative Bayesian Analysis for Wildlife Management." *Frontiers in Ecology and Evolution* 7 (2020): 501. [doi:10.3389/fevo.2019.00501](https://www.frontiersin.org/articles/10.3389/fevo.2019.00501/full)

**Mosegaard and Curtis (2024)** demonstrate that for physical inverse problems, standard Bayesian inference is *inconsistent under reparameterization*. Computing the probability of the same physical event under velocity vs. slowness parameterizations gives contradictory answers. Different data parameterizations (Cartesian, trigonometric, energy transforms) yield conflicting noise variance estimates. Trans-dimensional model selection produces opposite conclusions about optimal dimensionality depending on coordinate choice. Their paper shows these are not edge cases but routine features of applied Bayesian inference in the physical sciences.
-- Mosegaard, Klaus, and Andrew Curtis. "Inconsistency and Acausality in Bayesian Inference for Physical Problems." *arXiv preprint* 2411.13570 (2024). [arxiv.org/abs/2411.13570](https://arxiv.org/abs/2411.13570)

### Assessment

This is the most promising angle for a paper. Parameterization dependence is (a) unavoidable in scientific practice, (b) produces genuinely different scientific conclusions, and (c) has no resolution within Bayesian epistemology itself. The Bayesian has no internal procedure for choosing a parameterization, just as we showed they have no internal procedure for choosing a catch-all likelihood or individuating evidence.

---

## 6. The Sigma-Algebra Problem

### The Problem

A Bayesian agent must define a probability space (Omega, F, P), which requires choosing a sigma-algebra F -- the collection of events to which probabilities are assigned. Different sigma-algebras yield different probability spaces and potentially different inferences. The choice of sigma-algebra determines:

- Which events are measurable (can be assigned probabilities)
- Which conditional expectations exist (affecting conditionalization)
- Which random variables are well-defined

Hajek (2003) argues forcefully that conditional probability should be treated as primitive rather than defined via the ratio formula, in part because the ratio formula cannot handle the measure-zero cases that arise inevitably in continuous spaces. He proves a "Four Horn" theorem: every probability assignment has uncountably many "trouble spots" where the ratio analysis fails.
-- Hajek, Alan. "What Conditional Probability Could Not Be." *Synthese* 137 (2003): 273--323. [doi:10.1023/B:SYNT.0000004904.91112.16](https://link.springer.com/article/10.1023/B:SYNT.0000004904.91112.16)

### Assessment

The sigma-algebra problem is real but somewhat abstract for a standalone paper. It works best as supporting material for the parameterization dependence argument: the choice of sigma-algebra is one of the representational choices that Bayesianism presupposes but cannot justify internally.

---

## 7. Connection to Existing Papers

These measure-theoretic problems connect to our existing critiques in a structured way:

| Problem | Underdetermined Input | Existing Paper Connection |
|---|---|---|
| Catch-all collapse | P(E\|H_c) -- the catch-all likelihood | Paper 1 |
| Evidence individuation | What counts as "one piece of evidence" | Paper 2 |
| Winner reversal | How to redistribute probability when hypotheses are added | Paper 3 |
| **Parameterization dependence** | **Which description of parameter space to use** | **Paper 4 (proposed)** |
| Borel-Kolmogorov | Which limiting sequence defines the conditional | Supports Paper 4 |
| Improper priors / non-conglomerability | Whether and how to normalize over infinite spaces | Supports Paper 4 |
| Marginalization paradox | Order of integration over nuisance parameters | Supports Paper 4 |
| Sigma-algebra choice | Which events are measurable | Supports Paper 4 |

The unifying theme across all four papers: *Bayesian epistemology specifies an update rule but leaves underdetermined the inputs that the rule requires.* Paper 4 would show that the move to continuous spaces introduces a new family of underdetermined inputs beyond those identified in Papers 1--3.

---

## 8. Novelty Assessment

**What exists already:**
- The individual paradoxes are well-known in probability theory and mathematical statistics.
- Philosophical analyses of the Borel-Kolmogorov paradox exist (Rescorla 2015, Gyenis et al. 2017, Meehan and Zhang 2021).
- Hajek (2003) makes the case against ratio-defined conditional probability.
- Mosegaard and Curtis (2024) is a recent, strong critique from the physics side.

**What would be novel:**
- No existing paper *unifies* these measure-theoretic problems as instances of a single epistemological defect in Bayesianism (representational underdetermination).
- No existing paper connects the parameterization problem to the catch-all collapse, evidence individuation, and winner reversal as a *fourth* underdetermined input.
- The Mosegaard-Curtis results are very recent (2024) and have not yet been incorporated into the philosophical literature.
- Nobody has framed these problems in terms of our "structural gap" template: identifying the input, showing it is underdetermined, demonstrating that different choices lead to different scientific conclusions, and showing Bayesianism provides no internal resolution.

**Risk:** The Bayesian response will be "use proper priors and the right parameterization." Our counter must be: (a) "the right parameterization" is not determined by probability theory, (b) the choice has real epistemic consequences (Lele's wildlife examples, Mosegaard-Curtis physics examples), and (c) this is structurally identical to the catch-all problem -- an apparently innocent "just choose correctly" that conceals genuine indeterminacy.

---

## 9. Proposed Paper: "The Parameterization Trap"

**Working title:** *The Parameterization Trap: How Coordinate Choice Undermines Bayesian Inference in Continuous Spaces*

**Thesis:** For continuous parameter spaces, Bayesian inference is parameterization-dependent in ways that are epistemically significant and have no resolution internal to Bayesian epistemology. This constitutes a fourth underdetermined input to Bayes' theorem, alongside the catch-all likelihood, evidence individuation, and hypothesis-space composition.

**Structure:**

1. **Introduction**: The promise and peril of Bayesian inference in continuous spaces. Scientific inference routinely involves continuous parameters.

2. **The Parameterization Problem (core argument)**:
   - Bertrand's paradox as the simplest case
   - Formal statement: for any nonlinear reparameterization, "non-informative" priors transform to informative ones
   - Theorem: the posterior distribution P(theta in A | data) depends on the choice of parameterization whenever the prior is not reparameterization-invariant (which it generically is not for multi-parameter models)

3. **Computational demonstrations**:
   - Demo 1: Bertrand's paradox -- three "uniform" priors, three different posteriors (classic, accessible)
   - Demo 2: Physical inverse problem following Mosegaard-Curtis -- velocity vs. slowness gives contradictory probability assignments for the same physical event
   - Demo 3: Bayesian model comparison -- Bayes factor reversal under reparameterization (two models, parameterize one differently, the winning model changes)
   - Demo 4: Wildlife management following Lele -- same data, same biological model, different parameterizations, opposite conservation recommendations

4. **The Borel-Kolmogorov connection**: Conditioning itself becomes parameterization-dependent for measure-zero events, compounding the prior-sensitivity problem.

5. **The improper prior trap**: "Non-informative" priors are the standard response to parameterization anxiety, but they introduce non-conglomerability, marginalization paradoxes, and reasoning-to-foregone-conclusions.

6. **No internal resolution**: Bayesianism provides no procedure for choosing a parameterization, just as it provides no procedure for setting the catch-all likelihood or individuating evidence. Candidate solutions (Jeffreys priors, reference priors, maximum entropy) all fail for multi-parameter models or reintroduce the dependence they claim to eliminate.

7. **Rebuttals section**: Address invariant-prior defenses, "just use proper priors," the conditional-expectations resolution of Borel-Kolmogorov, and the argument from long-run convergence.

8. **Conclusion**: The structural gap pattern -- Bayesianism specifies an update rule but leaves underdetermined the representational framework within which that rule operates.

**Estimated scope:** 15--20 pages, 4 computational demos, moderate mathematical formalism.

**Key references to engage:**
- Rescorla 2015, Gyenis et al. 2017, Meehan and Zhang 2021 (Borel-Kolmogorov)
- Schervish, Seidenfeld, and Kadane 1984, 1996 (non-conglomerability, foregone conclusions)
- Dawid, Stone, and Zidek 1973 (marginalization paradox)
- Hajek 2003 (conditional probability)
- Lele 2020 (parameterization in ecology)
- Mosegaard and Curtis 2024 (parameterization in physics)
- Jaynes 2003 (the improper-prior defense and its limits)
- Gelman and Shalizi 2013 (philosophy and practice of Bayesian statistics)

---

## 10. Recommendation

**Priority: High.** This paper would:

1. Open a genuinely new front in our critique (continuous spaces, not just discrete hypothesis spaces)
2. Connect to real scientific practice more directly than our other papers (physicists, ecologists, and engineers all face parameterization choices daily)
3. Leverage very recent work (Mosegaard and Curtis 2024) not yet absorbed by philosophers
4. Follow our established structural-gap template, making it a natural fourth paper
5. Have natural computational demos that are visually compelling

The main challenge will be making the measure theory accessible to a philosophical audience without losing rigor. The Bertrand's paradox entry point helps -- it is intuitive and requires no measure theory to state.
