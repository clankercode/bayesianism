# Brainstorm: The Compounding Problem

## Date: 2026-04-03

## Core Insight: Why Multiplicative, Not Additive?

The key formal insight is that the posterior is a *ratio* (numerator / denominator), and the three gaps affect both numerator and denominator simultaneously. When multiple free parameters enter a ratio, their effects multiply rather than add.

### The Unified Posterior Formula

With all three gaps present, the posterior for hypothesis H_i is:

```
P(H_i | E_j; lambda, rho) = p_i(rho) * l_i(E_j) / [S(E_j, rho) + p_c(rho) * lambda]
```

where:
- `E_j` is one of multiple possible evidence individuations (gap 2)
- `lambda` is the catch-all likelihood, free in [0, 1] (gap 1)
- `rho` is the redistribution parameter, affecting all priors `p_i(rho)` and `p_c(rho)` (gap 3)
- `S(E_j, rho) = sum_k p_k(rho) * l_k(E_j)` is the total named-hypothesis evidence
- `l_i(E_j) = P(E_j | H_i)` is the likelihood under individuation j

Each free parameter affects the posterior through a different mechanism:
- `lambda` enters the denominator additively (inside `p_c * lambda`)
- `E_j` enters both numerator and denominator (through `l_i` and `S`)
- `rho` enters both numerator and denominator (through `p_i` and `p_c` and `S`)

The multiplicative compounding arises because varying `lambda` while `E_j` and `rho` are also free gives a *wider* range than the sum of the individual ranges. This is because the sensitivity `dP/dlambda` depends on `E_j` and `rho`, so the "worst case" for lambda is different under different individuations and redistributions.

## Alternative Framings

### Framing 1: Volume of the Posterior Polytope
- Think of the three gaps as defining a 3D parameter space: (lambda, j, rho)
- Each point in this space gives a different posterior distribution
- The "indeterminacy" is the volume (or diameter) of the set of achievable posteriors
- Individual gaps give 1D slices; the compound gap is the full 3D volume
- Volume of a box > sum of edge lengths (obviously)
- This is a geometric way to see why compounding is multiplicative

### Framing 2: Information-Theoretic
- Each gap represents missing information (entropy) about an input to Bayes' theorem
- Missing information about independent inputs adds (Shannon additivity)
- But the inputs are NOT independent --- they interact through the posterior formula
- The *mutual information* between the gaps creates additional indeterminacy
- Total missing information > sum of individual missing information

### Framing 3: Interval Arithmetic
- Treat each gap as an interval: lambda in [a, b], S in [c, d], p_c in [e, f]
- The posterior is a rational function of these intervals
- Interval arithmetic for rational functions gives wider output intervals than summing individual widths
- This is well-studied in numerical analysis; we can cite interval arithmetic literature
- The formal compounding theorem is essentially an interval arithmetic result applied to the Bayesian posterior

### Framing 4: The "Swiss Cheese" Model (Reason's Model)
- In safety engineering, the Swiss cheese model says accidents happen when holes in multiple layers of defense align
- Similarly, each Bayesian gap is a "hole" in the framework
- Any one hole might be manageable
- But when holes align --- when the catch-all assignment that maximizes indeterminacy happens to be the one that also makes individuation most sensitive, and redistribution amplifies both --- the compound effect is catastrophic
- This is not just multiplicative compounding of *ranges*; it's about the worst-case *alignment* of the gaps

## Key Scenarios to Explore

### Scenario A: Dark Matter (from Paper 2, Section 6.3)
- Three hypotheses: cold dark matter (CDM), modified gravity (MOND), catch-all
- Evidence: galaxy rotation curves, gravitational lensing, CMB power spectrum
- Catch-all gap: what does P(E | H_c) equal?
- Individuation gap: is the evidence one integrated dataset or three separate items?
- Redistribution gap: what happens when we subdivide MOND into MOND variants?
- **Advantage:** realistic, well-known, already partially analyzed
- **Disadvantage:** may need to simplify for clarity

### Scenario B: Medical Diagnosis (from Paper 2, Demo 2)
- Disease A vs. Disease B vs. neither (catch-all)
- Evidence: correlated symptoms (fever, rash, joint pain)
- Catch-all gap: probability of symptoms given an unknown disease
- Individuation gap: three symptoms vs. one syndrome vs. two clusters
- Redistribution gap: what if Disease A splits into subtypes?
- **Advantage:** intuitive, easy to visualize
- **Disadvantage:** may seem less consequential than a scientific case

### Scenario C: Theory Choice in Physics (inspired by Paper 2, Section 6.4)
- Pre-Maxwell electromagnetism: electrical vs. magnetic theories + catch-all
- Evidence: Oersted's experiment (needle deflection by electric current)
- All three gaps present: catch-all (unified theory unconceived), individuation (is this electrical or magnetic evidence?), redistribution (what if we split one theory?)
- **Advantage:** historically grounded, illustrates all three gaps naturally
- **Disadvantage:** may be too similar to material already in Paper 2

### Recommendation: Use Scenario A (dark matter) as primary, Scenario B (medical) as secondary/validation

## Formal Structure Options

### Option 1: Single Compounding Theorem with Corollaries
- Main theorem: general multiplicative bound
- Corollary 1: independent gaps (cross-terms zero) --- lower bound
- Corollary 2: maximally correlated gaps --- upper bound
- Corollary 3: the "15% each -> 60% compound" result as a special case

### Option 2: Three Pairwise Theorems + One Three-Way Theorem
- Theorem A: catch-all x individuation compounding
- Theorem B: catch-all x redistribution compounding  
- Theorem C: individuation x redistribution compounding
- Theorem D: three-way compounding (incorporates A, B, C plus cross-term)

### Option 3: Interval Arithmetic Framework
- Define the posterior as a function of three interval-valued parameters
- Apply standard interval arithmetic to get the output interval
- The "theorem" is just the observation that interval arithmetic on rational functions is multiplicative
- **Advantage:** rigorous, well-grounded in existing math
- **Disadvantage:** may seem less novel (just applying interval arithmetic)

### Recommendation: Option 1 (single theorem with corollaries). It's the cleanest and most impactful statement. Use interval arithmetic as the proof technique but don't frame it as "just" interval arithmetic --- the novelty is in identifying the three specific structural gaps and showing they interact.

## Visualization Ideas

1. **3D parameter space plot**: axes are (lambda, individuation_index, rho), color is posterior value. Shows the full "indeterminacy volume."
2. **Stacked bar chart**: individual contributions + pairwise interactions + three-way interaction = total indeterminacy. Makes the multiplicative structure visible.
3. **Sensitivity surface**: how the sensitivity to lambda changes as a function of individuation and redistribution. Shows the cross-terms visually.
4. **Comparison plot**: compound indeterminacy vs. sum of individual indeterminacies as a function of individual gap size. Shows the divergence growing with gap size.

## Potential Weaknesses to Address

1. **"The theorem is trivially true"**: Yes, interval arithmetic on rational functions gives wider intervals than summing widths. But the *application* is novel --- showing that three specific structural gaps in Bayesian epistemology interact this way.

2. **"The gaps are never all present simultaneously"**: In closed-world applications (e.g., coin flipping), true. But the paper targets open-world scientific reasoning, where all three are present. This is the domain where Bayesianism claims to be most powerful.

3. **"The individual gap sizes (15%) are too large"**: The sensitivity analysis shows the multiplicative effect persists at any non-zero gap size. Even at 5% each, the compound is 15.8% vs. 15% additive --- a meaningful difference. At 10% each, 33.1% vs. 30%.

4. **"This just shows that multiple uncertainties compound --- that's obvious"**: The non-obvious part is (a) the specific structural nature of the gaps, (b) that they interact through cross-terms (not independently), and (c) that the "each problem is small" defense, which is the standard Bayesian response, implicitly assumes independence and additivity.

## Connections to Other Papers in the Project

- **Paper 1 (Catch-All Collapse)**: Provides Delta_c. Section 5.1 already discusses prior-likelihood coupling, which is the catch-all x redistribution interaction.
- **Paper 2 (Evidence Individuation)**: Provides Delta_e. Section 6 already discusses the two-input problem (catch-all x individuation) and hints at compounding.
- **Paper 3 (Winner Reversal)**: Provides Delta_r. Shows that redistribution can reverse the winner entirely.
- **This paper**: Shows that the three deltas multiply, not add. It's the synthesis that transforms the project from "here are three problems" to "here is one devastating compound problem."
