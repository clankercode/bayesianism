# Novel Research Directions: Quantitative Catch-All Analysis in Bayesian Epistemology

## Project Context

This document captures two potentially original research contributions identified during a systematic investigation of mathematical inconsistencies in Bayesian epistemology. The investigation progressed through several stages:

1. **Literature survey** of known problems (old evidence, catch-all hypothesis, prior indeterminacy, convergence limitations, regularity-additivity trilemma, etc.)
2. **Framework development** ("λ-Bayesianism") — a parameterized extension of Bayesian updating that treats the catch-all likelihood as a free parameter rather than a fixed value, producing interval-valued posteriors
3. **Incompatibility analysis** — attempted to unify the known problems into a single impossibility theorem (the "Bayesian Hexalemma")
4. **Honest novelty audit** — determined that most of the work was derivative of existing literature (Earman 1992, Norton 2019, Sterkenburg & de Heide 2022, Wenmackers & Romeijn 2016, Walley 1991)

The two directions below survived the novelty audit as potentially original contributions that nobody appears to have published.

---

## Direction 1: Quantitative Catch-All Sensitivity on Historical Confirmation Cases

### The gap in the literature

Kyle Stanford (2006, *Exceeding Our Grasp*) argued **qualitatively** that unconceived alternatives undermine scientific inference — scientists have historically failed to conceive of the theories that later replaced their accepted ones. Bayesians have responded **qualitatively** that this concern is overblown, that convergence results rescue the framework, and that the catch-all is negligible in practice.

Neither side has produced **numbers**. The core unanswered question:

> For paradigm cases of Bayesian confirmation (GR confirmed by Mercury's perihelion, quantum mechanics confirmed by spectral lines, etc.), **what catch-all mass u is required to break the confirmation**? Is that mass historically plausible?

### What "break the confirmation" means formally

Using the standard Bayesian setup with catch-all:

$$P(H_i|E) = \frac{P(E|H_i) \cdot P(H_i)}{\sum_j P(E|H_j) \cdot P(H_j) + P(E|H_c) \cdot P(H_c)}$$

The catch-all likelihood P(E|Hc) is unknown, ranging over some interval. This makes the posterior interval-valued. "Breaking" the confirmation means: the posterior interval for the confirmed hypothesis spans a decision-relevant threshold (typically 0.5), so that depending on the catch-all's actual value, the hypothesis might or might not be more probable than not.

A key structural result simplifies the analysis: **the relative ordering of conceived hypotheses is always independent of the catch-all** (the likelihood ratios between conceived hypotheses cancel in the denominator). So the catch-all can only break the confirmation of Hᵢ against the *unconceived alternatives as a whole*, not against other conceived hypotheses.

The critical threshold: P(Hᵢ|E) > 0.5 robustly (for all catch-all values) iff:

$$\ell_i p_i > \frac{D + u}{2}$$

where ℓᵢ = P(E|Hᵢ), pᵢ = P(Hᵢ), D = Σⱼ ℓⱼpⱼ (total conceived evidence mass), and u = P(Hc).

Solving for the maximum u that still allows robust confirmation:

$$u < 2\ell_i p_i - D$$

### What needs to be computed for each case

For each historical confirmation episode:

1. **Identify the hypothesis space as understood at the time.** What theories were live options? What was the catch-all (what alternatives were acknowledged as possible but unspecified)?

2. **Reconstruct defensible priors.** This is the hardest part and requires careful intellectual history. Sources: scientific correspondence, textbook assessments, contemporary review articles, betting markets if available. The priors should reflect the scientific community's credences *before* the confirming evidence, not hindsight.

3. **Determine likelihoods.** P(E|Hᵢ) for each conceived hypothesis. These are usually well-defined because the theories make specific predictions.

4. **Compute the robustness threshold.** What catch-all mass u breaks the confirmation? Present this as: "The confirmation of H by E is robust if and only if the agent assigns less than X% probability to all unconceived alternatives combined."

5. **Assess historical plausibility of that threshold.** Given what scientists knew at the time, was it reasonable to assign that little mass to the catch-all? Use Stanford's historical analysis as a benchmark.

### Candidate cases (prioritized)

**High priority — paradigm Bayesian confirmation cases:**

1. **Mercury's perihelion confirming GR (1915-1919).** Well-documented. Known alternatives: Newtonian gravity + perturbations, Vulcan hypothesis, Nordström's scalar gravity. The precession was known for decades (old evidence angle too). Rich historical record.

2. **Eddington's eclipse expedition confirming GR (1919).** Novel prediction. But the data was noisy and the confirmation was contested at the time. Good case for showing how catch-all mass interacts with evidence quality.

3. **Spectral line predictions of quantum mechanics (1920s-1930s).** Multiple precise predictions. Interesting because the cumulative effect of many confirming instances should shrink the catch-all's influence — this tests how quickly evidence overcomes catch-all uncertainty.

4. **Confirmation of the Higgs boson (2012).** Modern case with explicit statistical methodology. The 5σ threshold is essentially a likelihood ratio criterion. How does the catch-all interact with the frequentist significance threshold?

**Medium priority — cases where the catch-all turned out to contain the truth:**

5. **Phlogiston vs. oxygen theory of combustion.** Before Lavoisier's oxygen theory was conceived, phlogiston was "confirmed" by combustion evidence. What was the catch-all mass, and should rational agents have assigned more to it?

6. **Caloric theory of heat.** "Confirmed" by heat conduction evidence, later replaced by kinetic theory.

These retrospective cases are valuable because we know the truth was in the catch-all. If the robustness analysis shows the confirmation was catch-all-fragile, that's evidence the framework is diagnostically useful.

### Expected outcomes and their significance

- **If robustness thresholds are typically low (u < 0.1 breaks things):** Stanford's argument has strong quantitative bite. Even modest uncertainty about unconceived alternatives undermines standard confirmation claims. This would be a significant result.

- **If robustness thresholds are typically high (u > 0.3 needed to break things):** Bayesian confirmation is more robust than critics claim. The catch-all problem is theoretically real but practically minor for well-confirmed theories. Also a significant result, in the other direction.

- **If thresholds vary dramatically across cases:** The catch-all's importance is case-specific and depends on the structure of the evidence and hypothesis space. This would motivate Direction 2 (understanding what drives the variation).

### Key methodological challenge

The priors must be defensible, not cherry-picked. The adversarial review correctly noted that the preliminary Mercury example used P(Hc) = 0.4, which is arguably too high. The research must:

- Use multiple prior assignments and report sensitivity
- Ground priors in historical evidence (contemporary scientific opinion)
- Present results as "the confirmation is robust for u < X" rather than "the confirmation fails" — let the reader judge whether X is plausible
- Be transparent about which assumptions drive the results

---

## Direction 2: Domain-Constrained Catch-All Bounds

### The gap in the literature

The standard treatment of the catch-all (Shimony 1970, Earman 1992, Sober 2008) characterizes P(E|Hc) as "undefined" or "arbitrary" because the catch-all is a disjunction of all unconceived theories. But this overstates the indeterminacy. Unconceived theories aren't arbitrary mathematical objects — they're constrained by the domain they operate in.

A catch-all for gravity theories is constrained by:
- Conservation of energy and momentum
- Lorentz invariance (or some generalization)
- Dimensional consistency
- Reducing to Newtonian gravity in the weak-field limit
- Consistency with all other established physics

These constraints restrict what unconceived gravity theories can predict, which narrows the range of P(E|Hc).

The unanswered formal question:

> Given a set of domain constraints (symmetry groups, conservation laws, limiting behaviors), **what is the achievable range of P(E|Hc) across all theories satisfying those constraints?**

### Formal setup

Let 𝓗c be the space of all theories consistent with ¬(H₁ ∨ ... ∨ Hₙ) AND a set of domain constraints C₁, ..., Cₘ. Each theory H ∈ 𝓗c defines a likelihood P(E|H). The catch-all likelihood is:

$$P(E|H_c) = \int_{\mathcal{H}_c} P(E|H) \, d\mu(H)$$

where μ is some measure over theories in the catch-all.

The **domain-constrained catch-all interval** is:

$$I_C(E) = \left[\inf_\mu \int P(E|H) d\mu(H), \; \sup_\mu \int P(E|H) d\mu(H)\right]$$

where the inf and sup are over all probability measures μ on 𝓗c.

If each H ∈ 𝓗c individually predicts P(E|H) ∈ [a, b] (due to domain constraints), then I_C(E) ⊆ [a, b]. The interval may be strictly smaller if the constraints create correlations between different theories' predictions.

### Research questions

1. **For specific domains (gravity, quantum mechanics, thermodynamics), how narrow is I_C(E)?** This requires formalizing the domain constraints as mathematical conditions on the theory space and computing the achievable prediction range.

2. **Which types of constraints are most effective at narrowing the interval?** Symmetry constraints? Limiting behavior? Dimensional analysis? This would tell us which scientific knowledge is most valuable for catch-all management.

3. **How does the interval width depend on the specificity of the evidence?** Precise numerical predictions (Mercury precesses by exactly 43"/century) should constrain differently than qualitative evidence (light bends near the sun). The relationship between evidence specificity and catch-all narrowing is a tractable formal question.

4. **Is there a general bound relating the number/type of constraints to the interval width?** Something like: "m independent symmetry constraints narrow the catch-all interval by at most a factor of f(m)" would be a powerful general result.

### Why this is tractable

Unlike the full catch-all problem (which is provably intractable without domain knowledge), the domain-constrained version is a well-posed optimization problem. For specific physical domains, the constraints can be formalized using:

- Group theory (symmetry constraints)
- Dimensional analysis (Buckingham π theorem)
- Effective field theory (limiting behavior constraints)
- Information geometry (constraints on the space of probability distributions over observables)

The tools exist; nobody has applied them to the catch-all problem specifically.

### Connection to Direction 1

Directions 1 and 2 are complementary:

- Direction 2 provides the **methodology**: how to compute constrained catch-all intervals
- Direction 1 provides the **application**: computing those intervals for specific historical cases

Together they answer: "How much does the catch-all actually matter in real science, given domain knowledge?"

---

## Supporting Materials

### The λ-Bayesianism framework (computational scaffolding)

Three versions of the framework document exist:

- **v1** (lambda-bayesianism.md): Initial formulation. Contains errors (λ=0 in range, overstated regularity claims, missed collapse theorem).
- **v2** (lambda-bayesianism-v2.md): Corrected version with collapse theorem, revised range, self-assessment, and scorecard.
- **v3** (lambda-bayesianism-v3-cited.md): External review. Reinterprets collapse as chain-rule identity, introduces process semantics, rectangular credal processes, and reverse Bayesianism for expansion. Best positioned in the literature.

Key results that are useful as computational tools (even though they're not novel contributions):

| Result | Statement | Use |
|---|---|---|
| Conceived-order invariance | Relative ranking of conceived hypotheses is independent of catch-all | Simplifies analysis: catch-all only affects absolute posteriors, not relative rankings |
| History-likelihood collapse | After k evidence steps, posteriors depend on catch-all only through a single scalar q = Q(h) | Reduces computational complexity: one-dimensional sensitivity analysis suffices |
| Confusion zone | Hᵢ is confused with catch-all iff ε·u < ℓᵢpᵢ < (1-ε)·u | Directly gives the robustness threshold for Direction 1 |
| Posterior geometry | Posterior set is a line segment in the simplex, parameterized by catch-all odds ratio | Clean visualization of the catch-all's effect |

### The incompatibility survey (background context)

The initial literature survey covers eight problem areas:

1. Conditionalization failures (old evidence, certainty)
2. Prior assignment indeterminacy
3. Catch-all hypothesis
4. Language dependence
5. Jeffrey conditionalization pathologies
6. Dutch book argument gaps
7. Regularity-additivity-dogmatism trilemma
8. Convergence theorem limitations

This is derivative (covers Earman 1992, Norton 2019, Hájek 2003-2012, etc.) but useful as a reference for identifying which existing results are relevant to each case study.

### Key references for the novel directions

**On unconceived alternatives (the qualitative debate that Direction 1 would quantify):**
- Stanford, P.K. (2006). *Exceeding Our Grasp.* Oxford UP.
- Magnus, P.D. (2010). "Inductions, Red Herrings, and the Best Explanation for the Mixed Record of Science." *BJPS* 61(4): 803-819.
- Saatsi, J. (2009). "Grasping at Realist Straws." *Metascience* 18: 355-363.

**On the catch-all problem (the theoretical basis):**
- Shimony, A. (1970). "Scientific inference."
- Earman, J. (1992). *Bayes or Bust?* Chapters on the catch-all.
- Sober, E. (2008). *Evidence and Evolution.* Chapter 1.
- Wenmackers, S. and Romeijn, J-W. (2016). "New theory about old evidence." *Synthese* 193(4): 1225-1250.
- Sterkenburg, T. and de Heide, R. (2022). "On the truth-convergence of open-minded Bayesianism." *Review of Symbolic Logic* 15(1): 64-100.

**On imprecise probability (the mathematical framework):**
- Walley, P. (1991). *Statistical Reasoning with Imprecise Probabilities.*
- Berger, J. (1984). "The robust Bayesian viewpoint." In *Robustness of Bayesian Analyses.*
- De Cooman, G. and Hermans, F. (2008). "Imprecise probability trees." *Artificial Intelligence* 172(11): 1400-1427.

**On domain constraints and theory space structure (relevant to Direction 2):**
- Effective field theory literature (Georgi 1993, Manohar 2018)
- Buckingham π theorem applications
- Information geometry (Amari & Nagaoka 2000)

### Adversarial review findings (important caveats)

The Bayesian adversarial review identified several objections that the novel directions must address:

1. **Prior sensitivity.** Historical case studies must use multiple defensible prior assignments, not cherry-picked values. Report results as "robust for u < X" and let the reader judge.

2. **Physical constraints matter.** The catch-all interval is narrower than [0,1] in practice. Direction 2 directly addresses this; Direction 1 should incorporate domain constraints rather than using the unconstrained interval.

3. **The "model-relative" escape.** A Bayesian can say "I don't need absolute truth-tracking, I need the best model in my class." The research should address whether catch-all sensitivity matters even for model-relative inference.

4. **Stanford is contested.** Don't treat the unconceived alternatives argument as established fact. Present it as one position and let the quantitative results speak for themselves.

---

## Suggested Work Plan

### Phase 1: Methodology (Direction 2, partial)
- Formalize domain-constrained catch-all intervals for one specific domain (gravity is the natural choice — richest historical record, well-understood constraints)
- Compute the constrained interval I_C(E) for Mercury's perihelion evidence under standard physical constraints
- This produces the methodology needed for Phase 2

### Phase 2: Case Studies (Direction 1)
- Start with Mercury/GR as the flagship case (most data, most discussed in philosophy of science)
- Compute robustness thresholds with defensible historical priors
- Extend to 3-4 additional cases
- Compare thresholds across cases, identify patterns

### Phase 3: General Theory (Direction 2, full)
- Characterize which types of constraints narrow the interval most
- Attempt general bounds relating constraint structure to interval width
- Connect to effective field theory / information geometry if tractable

### Phase 4: Writeup
- Frame as: "We quantify the catch-all problem for the first time, showing [result] about when Bayesian confirmation is and isn't robust to unconceived alternatives"
- Position relative to Stanford debate and imprecise probability literature
- Include the λ-Bayesianism framework as computational methodology (appendix), not as the main contribution
