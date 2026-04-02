# Literature Review: The Evidence Individuation Problem

## Executive Summary

**The evidence individuation problem — as a foundational critique of Bayesian epistemology — appears to be a genuine gap in the literature.** The existing literature extensively discusses what follows *given* assumptions about evidence independence, how to *model* different independence structures, and what confirmation measures behave well under independence. But no one has squarely confronted the foundational point that Bayesianism presupposes evidence arrives pre-individuated, provides no internal procedure for individuation, and that getting it wrong leads to arbitrarily distorted posteriors that are undetectable from within the framework.

**Decision gate: PASS — proceed as planned.**

---

## Sources Reviewed

### 1. Fitelson (2001), "A Bayesian Account of Independent Evidence with Applications"

**Citation**: Fitelson, B. (2001). "A Bayesian Account of Independent Evidence with Applications." *Philosophy of Science* 68 (Proceedings): S123-S140. Also developed in Ch. 3 of his PhD dissertation, *Studies in Bayesian Confirmation Theory*, University of Wisconsin-Madison. [PhilPapers](https://philpapers.org/rec/FITABA)

**What it argues**: Fitelson provides the best available Bayesian *formalisation* of evidence independence. He defines *confirmational independence*: E₁ and E₂ are confirmationally independent regarding H iff each has the same confirmational impact on H whether taken alone or after the other has been conditionalised on. A sufficient condition is **screening-off**: both H and ¬H screen off the items of evidence from each other.

**Does it address the foundational question?** **No.** Fitelson's analysis is entirely *conditional*: given items E₁ and E₂ and a probability model, what formal properties should independence satisfy? He never addresses how an agent *knows* or *determines* that E₁ and E₂ are the right way to partition evidence, or how the agent establishes whether screening-off holds. The probability function is taken as given.

**Assessment**: Answers "what follows given independence?" but not "how do you know evidence is independent?" This is exactly the gap we identified.

### 2. Bovens & Hartmann (2003), *Bayesian Epistemology*

**Citation**: Bovens, L. and Hartmann, S. (2003). *Bayesian Epistemology*. Oxford: Oxford University Press.

**What it argues**: Uses Bayesian Network methodology to model alternative assumptions about information sources. Develops models of testimony scenarios involving independent witnesses of varying reliability. Can construct models with "more or less dependent witnesses."

**Does it address how independence is determined?** Independence is treated as a **modelling assumption**, not something the agent establishes. The choice of which network structure to use — which encodes the independence relations — is a modelling decision made by the theorist, not derived from within the Bayesian framework.

**Assessment**: Goes further than Fitelson in explicitly modelling different independence structures, but independence is an *input* to their models, not an *output*. The foundational question remains unanswered.

### 3. Titelbaum (2022), *Fundamentals of Bayesian Epistemology* (2 vols)

**Citation**: Titelbaum, M.G. (2022). *Fundamentals of Bayesian Epistemology*, Vols. 1-2. Oxford: Oxford University Press.

**What it covers**: The most comprehensive recent Bayesian epistemology textbook. Discusses evidence and certainty (§4.2), total evidence and the Monty Hall problem, conditional independence and screening off (Ch. 3), the problem of old evidence, and various challenges to Bayesian updating.

**Does it address evidence individuation?** Based on table of contents analysis and reviews: **no**. No section or chapter addresses what constitutes a single piece of evidence, how to partition total evidence into independent components, or what happens when your partition is wrong. If this problem were well-known, one would expect it to appear in a comprehensive 2022 textbook covering challenges to Bayesianism.

**Assessment**: Significant negative result — the problem's absence from the most comprehensive recent textbook suggests it is not a recognised problem in the field.

### 4. Earman (1992), *Bayes or Bust?*

**Citation**: Earman, J. (1992). *Bayes or Bust? A Critical Examination of Bayesian Confirmation Theory*. MIT Press.

Earman is a sophisticated Bayesian sympathizer who acknowledges problems honestly. Ch. 5, Section 6 (pp. 132-133) is titled "New Theories and Doubly Counting Evidence" — this appears to be the closest existing treatment to our concern in the canonical Bayesian epistemology literature. The section addresses how evidence should be counted when new theories are introduced. Further investigation of this section is recommended to ensure our paper engages with Earman's treatment where it overlaps with our argument.

### 5. Glymour (1980), *Theory and Evidence* — the Old Evidence Problem

**Citation**: Glymour, C. (1980). *Theory and Evidence*. University of Chicago Press.

**Relationship to individuation**: The old-evidence problem (evidence known before a theory is formulated gets P(E|background) ≈ 1 and thus provides no confirmation) is related but distinct. Both concern the *identity* of evidence — old evidence asks "when does evidence count?", individuation asks "what counts as one piece of evidence?" They are distinct issues but share the theme that Bayesianism's treatment of evidence is underspecified.

### 6. Achinstein (2001), *The Book of Evidence*

**Citation**: Achinstein, P. (2001). *The Book of Evidence*. Oxford University Press. [OUP](https://academic.oup.com/book/5529)

**What it argues**: Rejects the standard Bayesian conception of evidence (E is evidence for H iff P(H|E) > P(H)) as too weak. Argues that what counts as evidence requires an *explanatory connection* between evidence and hypothesis.

**Assessment**: Relevant because Achinstein's critique implies evidence is not just a formal input but has substantive content. However, he does not develop the specific individuation/double-counting problem.

### 7. Moretti & Akiba (2004), "Probabilistic Measures of Coherence and the Problem of Belief Individuation"

**Citation**: Moretti, L. and Akiba, K. (2005). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." *Synthese* 145: 247-271. [Springer](https://link.springer.com/article/10.1007/s11229-005-0193-0) / [PhilSci-Archive](https://philsci-archive.pitt.edu/1966/)

**What it argues**: All major probabilistic coherence measures (Lewis, Shogenji, Olsson, Fitelson, Bovens & Hartmann) are sensitive to how beliefs/propositions are individuated: logically equivalent belief sets representing the same information can receive drastically different coherence scores.

**Assessment**: **The closest structural analogue to our argument**, but on the *belief/proposition* side rather than the *evidence/observation* side. Our paper is the evidence-side counterpart to their result. This parallel should be noted explicitly in the paper.

### 8. Stegenga & Menon (2017), "Robustness and Independent Evidence"

**Citation**: Stegenga, J. and Menon, T. (2017). "Robustness and Independent Evidence." *Philosophy of Science* 84(3): 414-435. [Cambridge](https://www.cambridge.org/core/journals/philosophy-of-science/article/abs/robustness-and-independent-evidence/8290E8E25A574B9B861CE507BA8BDF57)

**What it argues**: Distinguishes ontic independence (evidence depends on different materials/assumptions/theories) from probabilistic independence. Key result: ontic independence is *not sufficient* for robustness — OI evidence can collectively confirm a hypothesis to a *lower* degree than individual lines. Only conditional probabilistic independence (CPI) guarantees diverse evidence boosts confirmation.

**Assessment**: Highly relevant — shows that even the standard philosophical apparatus for thinking about evidence diversity has problems. Presupposes evidence items are already individuated.

### 9. Hurlbert (1984) on Pseudoreplication

**Citation**: Hurlbert, S.H. (1984). "Pseudoreplication and the Design of Ecological Field Experiments." *Ecological Monographs* 54(2): 187-211. [PDF](https://www.uvm.edu/~ngotelli/Bio%20264/Hurlbert.pdf)

**What it argues**: Pseudoreplication — treating non-independent observations as independent in statistical inference — was found in 27% of ecological studies surveyed. With a modest within-group correlation of 0.30, actual Type I error rate jumps from 0.05 to 0.37.

**Has anyone connected this to Bayesian epistemology?** **No.** The entire pseudoreplication literature remains within statistics and experimental design. The connection to foundational problems in Bayesian epistemology appears to be **unmade**. This is a genuine gap we can fill.

### 10. Senn (2009), "Overstating the evidence — double counting in meta-analysis"

**Citation**: Senn, S. (2009). "Overstating the evidence — double counting in meta-analysis and related problems." *BMC Medical Research Methodology* 9:10. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC2653069/)

**What it argues**: Catalogs mechanisms of double-counting in meta-analysis: simple double counting, double counting of study aspects, inappropriate imputation, spurious precision from treating nested observations as independent.

**Assessment**: Treats double-counting as a practical statistical problem requiring specific fixes (decoupling, multilevel models), not as evidence of a foundational epistemological gap. Excellent ammunition for examples.

### 11. Friederich (2019), "Fine-tuning as Old Evidence, Double Counting, and the Multiverse"

**Citation**: Friederich, S. (2019). *International Studies in the Philosophy of Science* 32(2). [PhilSci-Archive PDF](https://philsci-archive.pitt.edu/16784/1/Fine%20tuning%20as%20Old%20Evidence%20Double%20Counting%20and%20the%20Multiverse.pdf)

**What it argues**: Addresses double-counting in fine-tuning arguments. Concludes "the warning of double counting is helpful, but that double counting can in principle be avoided."

**Assessment**: Treats double-counting as a *practical hazard* that careful Bayesians can dodge, not as a *structural* problem. We argue the opposite.

### 12. Pearl (2009), *Causality* — Causal Bayesian Networks

**Citation**: Pearl, J. (2009). *Causality: Models, Reasoning, and Inference* (2nd ed.). Cambridge University Press.

**Can causal DAGs solve the individuation problem?** Pearl's framework provides d-separation for reading off conditional independence from a DAG. If you have the right DAG, you can correctly determine which observations are independent and avoid double-counting.

**But**: Pearl is explicit that "ALL causal conclusions in nonexperimental settings must be based on untested, judgmental assumptions." The DAG must come from domain knowledge (not Bayesian) or structure-learning algorithms (which require data modelled with independence assumptions). The problem is **relocated, not solved**.

**Assessment**: This is the strongest Bayesian response. Our rebuttal is clean: specifying the DAG requires the explanatory knowledge that updating on evidence is supposed to produce — the same chicken-and-egg problem.

### 13. De Finetti — Exchangeability

De Finetti's representation theorem says exchangeable sequences can be represented as conditionally independent given a latent parameter. This does **not** solve the individuation problem because:
1. It *presupposes* exchangeability — deciding whether observations are exchangeable is itself an epistemic judgment requiring background knowledge
2. It applies to sequences of identically-typed observations — many individuation problems involve heterogeneous evidence (rotation curves + lensing + CMB are not exchangeable)

### 14. Wheeler & Scheines (2013), "Coherence and Confirmation through Causation"

**Citation**: Wheeler, G. and Scheines, R. (2013). *Mind* 122(485): 135-170. [PDF](https://www.cmu.edu/dietrich/philosophy/docs/scheines/Wheeler_Scheines_Mind.pdf)

**What it argues**: The connection between coherence and confirmation is mediated by causal relationships among evidence and hypothesis. Causal structure determines whether coherence boosts, makes no difference to, or reduces confirmation.

**Assessment**: Supports our argument that getting the causal/dependency structure right is essential to correct updating, and that this structure is not derivable from Bayesian principles alone.

---

## Summary Table

| Source | Addresses individuation? | Foundational critique? | Provides Bayesian answer? |
|--------|------------------------|----------------------|--------------------------|
| Fitelson (2001) | Partial — defines independence | No — conditional analysis | No — presupposes individuation |
| Bovens & Hartmann (2003) | Partial — models structures | No — treats as input | No — modeler's choice |
| Titelbaum (2022) | Not at all | N/A | N/A |
| Earman (1992) | TBC | TBC | TBC |
| Glymour (1980) | Adjacent (old evidence) | Yes, for old evidence | No |
| Achinstein (2001) | Partial — critiques evidence concept | Partial | No |
| Moretti & Akiba (2004) | Yes — for beliefs (not evidence) | Yes — for belief individuation | No |
| Stegenga & Menon (2017) | Partial — independence types | Partial | No |
| Hurlbert (1984) | No — statistics only | No | N/A |
| Senn (2009) | No — practical meta-analysis | No | N/A |
| Pearl (2009) | Provides tools | No — requires external DAG | Relocates, doesn't solve |
| De Finetti | No | No | Presupposes exchangeability |

## What Is Novel in Our Framing

1. **The foundational gap**: Bayesianism's conditionalization rule requires evidence E as input, but how E is individuated determines the posterior, and the framework provides no internal procedure for this.
2. **The fragility result**: Misindividuation produces arbitrarily wrong posteriors that are internally coherent — undetectable from within the framework.
3. **The chicken-and-egg**: Correct individuation requires explanatory knowledge that updating is supposed to help acquire.
4. **The evidence-side counterpart to Moretti & Akiba**: They showed belief individuation sensitivity; we show evidence individuation sensitivity.
5. **The connection to catch-all collapse**: Both inputs to Bayes' theorem are underdetermined — and they interact (see the unification/electromagnetism case).
6. **Bridging statistics and epistemology**: Connecting pseudoreplication (well-known in statistics) to foundational Bayesian epistemology (never done).

## Strongest Bayesian Responses to Anticipate

1. **"Just use the correct joint likelihood"** — presupposes knowledge of dependency structure
2. **"Use causal Bayesian networks"** — requires the DAG, which requires the knowledge updating was supposed to produce
3. **"This is just model misspecification"** — true, but Bayesianism claims to be the general-purpose epistemological framework; if it requires correct specification it cannot provide, it is not self-sufficient
4. **"Use hierarchical models with priors over dependency structures"** — pushes the catch-all problem up one level
5. **"Exchangeability handles this"** — presupposes what it needs to establish, doesn't apply to heterogeneous evidence
6. **"The problem is merely practical"** — a "perfectly knowledgeable agent" who already knows the dependency structure doesn't need Bayesian updating to learn it
