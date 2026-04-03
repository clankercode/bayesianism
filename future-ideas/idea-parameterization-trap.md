# Future Idea: The Parameterization Trap

## Status

- State: future idea only
- Paper: none yet

## Summary

When the hypothesis space is continuous, the posterior depends on an arbitrary choice of parameterization --- how the parameter space is coordinatized. This is not a mere statistical technicality but a genuine epistemological defect of the same kind as catch-all collapse (Paper 1), evidence individuation (Paper 2), and winner reversal (Paper 3). Parameterization is a *fourth underdetermined input* to Bayes' theorem: the framework specifies an update rule but leaves entirely open the representational choice that determines what the rule produces.

The paper would show that (a) "non-informative" priors are parameterization-dependent in ways that flip scientific conclusions, (b) conditioning itself becomes parameterization-dependent for measure-zero events (the Borel-Kolmogorov paradox), (c) the standard defenses (Jeffreys priors, reference priors, maximum entropy) all fail or reintroduce the dependence they claim to eliminate, and (d) the resulting indeterminacy has concrete consequences in ecology, geophysics, and cosmology. The unifying thesis across all four papers: Bayesianism specifies an update rule but leaves underdetermined the inputs that the rule requires.

**Working title:** *The Parameterization Trap: How Coordinate Choice Undermines Bayesian Inference*

---

## Detailed Description

### The Core Problem

For continuous parameter spaces, a Bayesian agent must choose a parameterization --- a coordinate system on the space of hypotheses --- before assigning a prior. This choice is not epistemically neutral:

1. **A flat prior on theta is not flat on f(theta) for any nonlinear f.** A "uniform" prior on a probability p (range [0,1]) becomes a non-uniform prior on the log-odds log(p/(1-p)), and vice versa. The prior that looks "non-informative" in one coordinate system is informative in every other.

2. **MAP estimates change under reparameterization.** The maximum a posteriori parameter value depends on the coordinate system, because the Jacobian of the transformation shifts the mode of the posterior density. Unlike maximum likelihood estimates, MAP estimates are not reparameterization-invariant.

3. **Bayes factors are parameterization-dependent.** The marginal likelihood integral, which determines Bayes factors for model comparison, changes under reparameterization of the parameter space. This means the Bayesian verdict on which model is better supported by the data can reverse under a coordinate change.

4. **Conditioning on measure-zero events is parameterization-dependent.** The Borel-Kolmogorov paradox demonstrates that conditioning on a specific parameter value (a measure-zero event in continuous space) yields different conditional distributions depending on how the conditioning event is approached --- which is determined by the parameterization.

### Why This Matters Epistemologically

The parameterization problem is structurally identical to the problems identified in our first three papers:

| Paper | Underdetermined Input | Consequence |
|-------|----------------------|-------------|
| 1. Catch-All Collapse | P(E\|H_c) --- the catch-all likelihood | Posterior ranges over a 37-point spread |
| 2. Evidence Individuation | What counts as "one piece of evidence" | Posteriors diverge by 95+ points |
| 3. Winner Reversal | How to redistribute priors when hypotheses are added | Winning hypothesis reverses |
| **4. Parameterization Trap** | **Which coordinate system describes the parameter space** | **Scientific conclusions reverse** |

In each case, Bayesian epistemology demands a specific numerical input that the epistemic situation cannot supply, and different choices yield different --- sometimes opposite --- conclusions. The parameterization trap extends this critique from discrete hypothesis spaces (Papers 1--3) to the continuous parameter spaces that dominate real scientific inference.

### The Theoretical Foundation

**Bertrand's Paradox (1889)** provides the simplest entry point. "Choose a random chord of a circle" admits at least three natural parameterizations (random midpoint, random endpoints, random distance from center), each inducing a different "uniform" distribution and yielding different probabilities for the chord being longer than the side of an inscribed equilateral triangle (1/2, 1/3, or 1/4). This is not a puzzle about circles --- it is a demonstration that "uniform prior" is meaningless without a prior choice of parameterization.

Shackel's recent monograph (*Bertrand's Paradox and the Principle of Indifference*, Routledge, 2024) provides an extended philosophical analysis, arguing that even maximum entropy --- the strongest objective Bayesian attempt to resolve parameterization dependence --- cannot solve Bertrand's paradox.
<!-- Note: Verify Shackel publication year; Routledge listing found but year may be 2024 or 2025 -->

**The Borel-Kolmogorov Paradox** deepens the problem. For a uniform distribution on the unit sphere, conditioning on a great circle (a measure-zero event) gives different results depending on the coordinate system used. Rescorla (2015) argues this reveals a "Frege case" for probability: co-referential descriptions of the same event rationally mandate different credences. Gyenis, Hofer-Szabo, and Redei (2017) offer a deflationary resolution (the apparent conflict is a category error between different conditional expectations), but even their resolution concedes that conditionalization *requires choosing a sub-sigma-algebra* --- a representational choice not determined by probability theory.

### Devastating Scientific Examples

**Wildlife conservation (Lele 2020).** In population viability analysis for the San Joaquin Kit Fox and occupancy modeling for amphibian populations (American Toad), different parameterizations of the same biological model yield different conservation conclusions from "non-informative" Bayesian analysis. Lele identifies five specific pathologies:

1. Subjective inferences masquerade as objective (flat prior) analyses
2. Induced priors on parameter functions are not flat, introducing cryptic biases
3. Independent priors for multiparameter models create unrealistic constraints on derived parameters
4. Bayesian prediction intervals may have incorrect coverage, leading to decision errors
5. MCMC reparameterization for computational efficiency can alter scientific conclusions

These are not hypothetical --- they affect real management decisions about endangered species.

**Physical inverse problems (Mosegaard and Curtis 2024).** In a simple tomographic problem with two wave-speed parameters:
- In velocity parameterization: the posterior density is constant over the valid interval
- In slowness parameterization (s = 1/v): the posterior becomes proportional to v^2

The same physical situation yields mathematically incompatible probability assignments. Their paper provides three additional demonstrations:

- **Hierarchical Bayes with data transformations:** Estimating unknown data uncertainty sigma by maximizing evidence under three parameterizations of the same data: Cartesian (sigma = 0.467), trigonometric transform (sigma = 1.029), energy transform (sigma = 1.500). Three different answers from the same data.
- **Trans-dimensional model selection reversal:** Comparing 1-parameter vs. 2-parameter models: Cartesian data representation yields Bayes factor B = 2.13 (favors 2 parameters), spherical data representation yields B = 0.69 (favors 1 parameter). The winning model reverses under reparameterization.
- **Hypothesis testing:** Testing whether a parameter exceeds a threshold: one parameterization gives 0% probability with 100% certainty; another gives 10.7% probability with 89.9% confidence.

### Why Standard Defenses Fail

**Jeffreys priors** achieve reparameterization invariance for one-parameter models (the prior density transforms correctly under coordinate changes because it is proportional to the square root of the Fisher information). But for multi-parameter models, the Jeffreys prior produces known pathologies --- it is "too diffuse" or "too concentrated" --- and must be replaced by reference priors.

**Reference priors (Berger and Bernardo 1992)** are designed to be "objective" but depend on (a) which parameter is the quantity of interest, (b) the ordering of nuisance parameters in the sequential construction, and (c) the grouping structure of the parameter vector. For a model with m parameters, there are (m-1)! different reference priors for each parameter of interest. The reference prior for theta_1 when the nuisance ordering is (theta_2, theta_3) may differ from the reference prior when the ordering is (theta_3, theta_2). The parameterization dependence is relocated, not eliminated.

**Maximum entropy** selects the distribution that maximizes entropy subject to constraints. But entropy itself is parameterization-dependent: it is defined relative to a base measure, and different base measures (= different parameterizations) yield different maximum-entropy distributions. The principle of maximum entropy cannot resolve parameterization dependence because it inherits it.

**"Just use proper priors."** This is the standard subjective Bayesian retreat, but it is question-begging in exactly the way our catch-all paper exposes. For continuous spaces, there is no principled way to assign a proper prior without smuggling in representational assumptions that do real epistemic work. The choice of prior encodes a parameterization (it says "these regions of parameter space are equally plausible"), and that parameterization is not determined by the data or by probability theory.

**Improper priors as limits of proper priors (Jaynes).** Jaynes (2003, Ch. 15) argued that improper priors should be treated as limits of sequences of proper priors, and paradoxes arise from not taking limits carefully. But this relocates the problem: *which* limiting sequence? Different sequences can converge to different answers. The marginalization paradox (Dawid, Stone, and Zidek 1973) demonstrates exactly this: marginalizing over a nuisance parameter before vs. after computing the posterior gives different answers with improper priors, and the Jaynes resolution depends on which proper-prior sequence you choose as the limit.

**Non-conglomerability (Schervish, Seidenfeld, and Kadane 1984).** Every finitely additive probability --- the kind that improper priors normalize to --- is non-conglomerable in some partition. This is not a pathology of specific priors but a theorem about the entire class. The practical consequence: an agent using an improper prior can have a posterior P(A|x) = 3/4 for every possible observation x, while the marginal P(A) = 1/4 (Stone's paradox / the Flatland paradox). The Bayesian agent's calibration is systematically wrong, and the error does not wash out with more data.

**Reasoning to a foregone conclusion (Kadane, Schervish, and Seidenfeld 1996).** With improper priors, a Bayesian agent can design an experiment whose conclusion is predetermined --- the data literally cannot change the agent's mind, because the improper prior has already fixed the answer.

---

## Methodology

### Formal Analysis

1. **State the parameterization dependence theorem precisely.** For any nonlinear reparameterization phi = f(theta), a prior pi(theta) that is "non-informative" (uniform, Jeffreys, maximum entropy) in the theta-parameterization induces a prior pi*(phi) = pi(f^{-1}(phi)) |det J_{f^{-1}}(phi)| that is generically not "non-informative" in the phi-parameterization. The posterior P(theta in A | data) therefore depends on the choice of parameterization.

2. **Prove a Bayes factor reversal theorem.** Construct a two-model comparison where the Bayes factor favors Model 1 under one parameterization and Model 2 under a reparameterization of the same parameter space. This is the continuous-space analogue of our winner reversal result.

3. **Formalize the connection to our structural-gap template.** Each paper identifies an input I to Bayes' theorem such that: (a) I is required for the computation, (b) I is not determined by the framework, (c) different choices of I yield different conclusions. Paper 4's I is the parameterization / coordinate system.

### Computational Demonstrations

**Demo 1: Bertrand's Paradox --- Three Priors, Three Posteriors.** Implement the three classical parameterizations (random midpoint, random endpoints, random distance). Show that each induces a different "uniform" prior on chord length, compute posteriors after observing a noisy chord-length measurement, and display the three different posterior distributions on the same plot. This is the entry-level demonstration --- intuitive, requires no measure theory.

**Demo 2: Velocity vs. Slowness Inversion (following Mosegaard and Curtis 2024).** Implement a simple two-parameter seismic tomography problem. Compute the posterior for v_1 = v_2 in velocity parameterization and in slowness parameterization. Display the contradictory posterior densities side by side. Then compute a hypothesis test (is the velocity difference above some threshold?) and show the contradictory conclusions.

**Demo 3: Bayes Factor Reversal Under Reparameterization.** Construct a model comparison (e.g., linear vs. quadratic regression) where the Bayes factor favors one model in the natural parameterization and the other model in a nonlinear reparameterization. Visualize the marginal likelihoods and their dependence on the coordinate system.

**Demo 4: Wildlife Management (following Lele 2020).** Implement a simplified survival-analysis or occupancy model with two parameterizations (probability scale vs. logit scale). Show that a "non-informative" analysis yields different conservation conclusions --- e.g., "population declining" vs. "insufficient evidence of decline" --- depending solely on the parameterization. Use realistic parameter values from the kit fox or amphibian examples.

**Demo 5 (optional): Cosmological Parameterization.** The dark energy equation of state w is parameterized as w(z) = w_0 + w_a * z/(1+z) (Chevallier-Polarski-Linder), but alternative parameterizations exist. Show that Bayesian constraints on w_0 and w_a depend on the parameterization chosen, affecting conclusions about whether dark energy is consistent with a cosmological constant.

### Languages

- Python for all computational demonstrations (using NumPy, SciPy, matplotlib)
- Typst for the final paper (using our shared template)

---

## Success Criteria

1. **A clear, formally stated parameterization dependence result** showing that the posterior is not an intrinsic property of the data and hypothesis but depends on an arbitrary coordinate choice.

2. **At least one Bayes factor reversal demonstration** where the winning model changes under reparameterization --- the continuous-space analogue of Paper 3's winner reversal.

3. **At least two real-science examples** (ecology and physics) where parameterization choice produces different scientific conclusions, drawn from Lele (2020) and Mosegaard and Curtis (2024).

4. **A systematic rebuttal of the main Bayesian defenses** (Jeffreys priors, reference priors, maximum entropy, proper-prior retreat, long-run convergence), showing each either fails for multi-parameter models or relocates rather than eliminates the parameterization dependence.

5. **An explicit connection to the structural-gap template** established in Papers 1--3, making the case that parameterization is the fourth underdetermined input and completing the argument that both sides of conditionalization --- the hypothesis space (Papers 1, 3, 4) and the evidence space (Paper 2) --- are underdetermined.

6. **Accessible presentation** --- the Bertrand's paradox entry point should make the paper readable by philosophers without measure-theory background, while the formal results and scientific examples provide rigor.

---

## Key Challenges / Open Questions

1. **The deflationary response to Borel-Kolmogorov.** Gyenis, Hofer-Szabo, and Redei (2017) argue the Borel-Kolmogorov paradox dissolves once we use conditional expectations (the mathematically correct notion). We need to either rebut this or concede it while arguing the parameterization problem persists independently of the Borel-Kolmogorov resolution. The strongest line: even the deflationary resolution concedes that conditionalization requires choosing a sub-sigma-algebra, and this is itself a representational choice --- so the parameterization dependence is relocated to a different level, not eliminated.

2. **Differential-geometric invariance.** There is a sophisticated Bayesian response involving Riemannian geometry on the parameter space: define priors using the Fisher information metric, which is intrinsic (coordinate-free). This works for one-parameter exponential families but fails for multi-parameter models, model comparison, and non-exponential families. We need to engage this response carefully and show exactly where it breaks down.

3. **"This is the problem of the priors, not a new problem."** Bayesians may argue that parameterization dependence is just one aspect of the well-known problem of prior specification and does not constitute a new objection. Our counter: (a) the catch-all paper already showed the problem of the priors is more severe than generally acknowledged, (b) parameterization dependence is *additional* to prior choice --- even after fixing a prior distribution, reparameterization changes the posterior, (c) the scientific examples show this is not a philosophical abstraction but a source of real inferential failures.

4. **Scope management.** The measure-theoretic material (Borel-Kolmogorov, non-conglomerability, marginalization paradox, sigma-algebra choice) could easily fill a paper on its own. We need to be disciplined about what serves the parameterization argument and what is a digression. The Borel-Kolmogorov paradox and the marginalization paradox are directly relevant; non-conglomerability and Stone's paradox are supporting examples; the sigma-algebra problem is background.

5. **Making measure theory accessible.** The philosophical audience may not be comfortable with measure theory. The paper needs a two-track strategy: intuitive examples (Bertrand's paradox, the velocity/slowness flip) for accessibility, with formal results in clearly marked sections or appendices for rigor.

6. **The Mosegaard-Curtis rebuttal.** A response paper (arXiv 2603.27038) has already appeared arguing that Mosegaard and Curtis's critique is based on misunderstandings of conditional densities and Bayes' rule. We need to read this response carefully and assess whether it undermines the examples we want to use, or whether it merely offers the deflationary Borel-Kolmogorov response in a new guise.

---

## Connections to Existing Work

### Our Papers

- **Paper 1 (Catch-All Collapse):** The parameterization trap is the continuous-space analogue of the catch-all problem. The catch-all shows that P(E|H_c) is underdetermined for discrete spaces; the parameterization trap shows that the prior P(theta) and the posterior P(theta|E) are underdetermined for continuous spaces. Both are instances of the same structural gap: Bayesianism demands numerical precision about inputs the epistemic situation cannot supply.

- **Paper 2 (Evidence Individuation):** Evidence individuation concerns the *left* side of conditionalization (what counts as E); parameterization concerns the *right* side (the hypothesis/parameter space). Together, they show both sides are underdetermined.

- **Paper 3 (Winner Reversal):** Winner reversal shows that the posterior ranking of hypotheses depends on how prior mass is redistributed when the hypothesis space is expanded. The Bayes factor reversal under reparameterization is an analogous result for continuous spaces: the posterior model ranking depends on how the parameter space is coordinatized.

- **Future Idea (Bayesian Agent from Scratch):** The hypothesis-birth problem is about how an agent starting from a catch-all dynamically introduces hypotheses. The parameterization trap adds a further dimension: even after the hypotheses are introduced, the agent must choose how to parameterize them, and this choice is itself underdetermined.

### External Literature

- **Rescorla (2015)** --- Argues the Borel-Kolmogorov paradox reveals representational dependence in conditionalization ("Frege cases" for probability). *Synthese* 192: 735--767. [doi:10.1007/s11229-014-0586-z](https://doi.org/10.1007/s11229-014-0586-z)

- **Gyenis, Hofer-Szabo, and Redei (2017)** --- Deflationary resolution of the Borel-Kolmogorov paradox via conditional expectations. *Synthese* 194: 2595--2630. [doi:10.1007/s11229-016-1070-8](https://doi.org/10.1007/s11229-016-1070-8)

- **Meehan and Zhang (2021)** --- The Borel-Kolmogorov paradox arises for physical probability (chance), not just epistemic probability. *Philosophy of Science* 88(5): 868--877. [PhilSci Archive](https://philsci-archive.pitt.edu/18434/)

- **Lele (2020)** --- Five pathologies of parameterization dependence in wildlife management. *Frontiers in Ecology and Evolution* 7: 501. [doi:10.3389/fevo.2019.00501](https://doi.org/10.3389/fevo.2019.00501)

- **Mosegaard and Curtis (2024)** --- Parameterization inconsistency and acausality in Bayesian inference for physical problems, with concrete examples (velocity/slowness, data transformations, trans-dimensional model selection). arXiv preprint 2411.13570. [arxiv.org/abs/2411.13570](https://arxiv.org/abs/2411.13570)

- **Dawid, Stone, and Zidek (1973)** --- The marginalization paradox: marginalizing before vs. after gives different answers with improper priors. *Journal of the Royal Statistical Society, Series B* 35(2): 189--213. [doi:10.1111/j.2517-6161.1973.tb00952.x](https://doi.org/10.1111/j.2517-6161.1973.tb00952.x)

- **Stone (1976)** --- Strong inconsistency from uniform priors (the Flatland paradox). *Journal of the American Statistical Association* 71(353): 114--116.

- **Schervish, Seidenfeld, and Kadane (1984)** --- Every finitely additive probability is non-conglomerable in some partition. *Zeitschrift fur Wahrscheinlichkeitstheorie und verwandte Gebiete* 66(2): 205--226. [doi:10.1007/BF00531529](https://doi.org/10.1007/BF00531529)

- **Kadane, Schervish, and Seidenfeld (1996)** --- Reasoning to a foregone conclusion with improper priors. *Journal of the American Statistical Association* 91(435): 1228--1235. [CMU preprint](https://www.cmu.edu/dietrich/philosophy/docs/seidenfeld/Reasoning%20to%20a%20Foregone%20Conclusion.pdf)

- **Hajek (2003)** --- Conditional probability should be primitive; the ratio formula fails at measure-zero events. *Synthese* 137: 273--323. [doi:10.1023/B:SYNT.0000004904.91112.16](https://doi.org/10.1023/B:SYNT.0000004904.91112.16)

- **Jaynes (2003)** --- *Probability Theory: The Logic of Science*. Cambridge University Press. Chapter 15 on paradoxes and the improper-prior defense.

- **Gelman and Shalizi (2013)** --- Argue that successful Bayesian practice does not support Bayesian inductivism. *British Journal of Mathematical and Statistical Psychology* 66(1): 8--38. [doi:10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x)

- **Berger and Bernardo (1992)** --- Reference priors for multi-parameter models; depend on parameter ordering. In *Bayesian Statistics 4*, eds. Bernardo et al., Oxford University Press, 35--60.

- **Shackel (2024)** --- *Bertrand's Paradox and the Principle of Indifference*. Routledge. Extended philosophical analysis of why maximum entropy cannot resolve parameterization dependence. <!-- UNVERIFIABLE: exact publication year; Routledge listing found but may be 2024 or 2025 -->

- **Robert (2007)** --- *The Bayesian Choice: From Decision-Theoretic Foundations to Computational Implementation*. 2nd ed. Springer. Textbook treatment of Jeffreys priors, reference priors, and invariance.

---

## Estimated Complexity

**Medium-High.** The formal arguments are not technically deep (the parameterization dependence theorem is essentially a change-of-variables calculation), but the paper must:

- Make measure theory accessible to a philosophical audience without losing rigor
- Engage carefully with the deflationary Borel-Kolmogorov response and the differential-geometric invariance defense
- Develop 3--4 computational demonstrations with publication-quality plots
- Navigate a large literature spanning probability theory, Bayesian statistics, philosophy of science, ecology, and geophysics
- Address the Mosegaard-Curtis rebuttal paper (arXiv 2603.27038) to ensure our scientific examples are robust
- Connect to our existing trilogy without being merely repetitive

**Estimated effort:**
- Literature review and engagement with defenses: 2--3 sessions
- Formal arguments and proofs: 1--2 sessions
- Computational demonstrations: 2--3 sessions
- Writing and revision: 3--4 sessions
- Total: 8--12 focused sessions

**Dependencies:** None --- this paper can be written independently of the other three. However, it would benefit from the other papers being at least in draft form, so the structural-gap template is well-established and we can reference specific results from Papers 1--3.
