# Brainstorm: Compelling Concrete Examples for "Computational Incoherence"

**Created:** 2026-04-03  
**Purpose:** Identify vivid, real-world examples that make abstract computational impossibility tangible for each paper section.

---

## 1. Section 2 -- Logical Omniscience as Constitutive

### The Problem
Christensen's pi-digits example is standard: probabilism requires anyone who knows the definition of pi to be certain of every digit. But this feels like a curiosity rather than a scientific problem. We need an example where logical omniscience failure bites *in actual scientific reasoning*.

### Candidate Examples

#### A. The Spectral Gap Problem (BEST -- undecidable, not merely NP-hard)

In 2015, Cubitt, Perez-Garcia, and Wolf proved that determining whether a quantum many-body system has a spectral gap (the energy difference between ground state and first excited state) is *undecidable* -- equivalent to the halting problem. (Published in *Nature*, 2015, doi:10.1038/nature16059.)

**Why this works for the paper:** Consider two quantum Hamiltonians H1 and H2 that differ only in local interaction terms. A Bayesian agent reasoning about condensed matter physics needs to assign probabilities to "H1 predicts a gapped phase" and "H2 predicts a gapless phase." But determining whether H1 entails "gapped" requires solving a problem *no algorithm can solve in general*. The logical consequences of the theories are undecidable. A logically omniscient agent would know all such consequences; a real agent cannot even in principle determine them for arbitrary systems.

This is not merely an NP-hard problem -- it is *undecidable*. The agent cannot approximate the answer, cannot verify a claimed answer, cannot even bound her uncertainty about the logical consequences of a well-specified physical theory.

**Concrete scenario:** A physicist assigns P(gapped | H1) = 0.7 based on perturbative arguments. Unknown to her, H1 logically entails a gapless spectrum (the answer is deterministic given the theory). Her credence of 0.7 for a proposition that is logically determined to be false is exactly the kind of incoherence that probabilism prohibits -- but detecting it requires solving an undecidable problem.

#### B. Protein Folding: Same Sequence, Same Structure?

The protein folding problem -- predicting the 3D structure from the amino acid sequence -- is NP-hard in general lattice models (Berger and Leighton, 1998; Crescenzi et al., 1998). Two theories of protein function might predict different folding outcomes for the same sequence. Recognizing that they actually predict the *same* structure (because two different folding pathways lead to the same minimum-energy conformation) requires solving an NP-hard optimization problem.

**Why this works:** It is a familiar, high-profile scientific problem. A Bayesian agent evaluating two competing protein models needs to know whether they make the same or different predictions. Determining this requires solving an NP-hard problem. The agent must either (a) be logically omniscient and instantly know the answer, or (b) accept that her probability assignments may be incoherent because she cannot track the logical relationships between theories and their consequences.

#### C. Drug Interaction Predictions: Combinatorial Explosion

A pharmacologist reasoning about polypharmacy (patients on multiple drugs) faces a combinatorial explosion: with n drugs, there are 2^n possible interaction profiles. Whether "Drug A + Drug B + Drug C is safe" follows from the individual drug profiles and known pairwise interactions is a constraint satisfaction problem that can encode NP-hard instances.

**Why this works:** Extremely practical. A Bayesian agent who assigns probabilities to drug safety propositions must track the logical consequences of biochemical theories across exponentially many combinations. No bounded agent can do this.

#### D. Climate Model Equivalence

Two climate models with different parameterizations may make identical predictions for a given forcing scenario. Determining whether they are predictively equivalent requires comparing the outputs of complex nonlinear dynamical systems -- a problem that is at minimum intractable and may be undecidable for sufficiently expressive model classes.

### Recommendation for Paper
**Lead with the spectral gap example** (undecidable -- the strongest possible result, published in *Nature*, and directly about physics). Use protein folding as a secondary example (NP-hard, more familiar to a broad audience). Mention the drug interaction case as a practical illustration.

---

## 2. Section 3 -- Intractability: A Concrete Small Network

### The Problem
We need a Bayesian network small enough to fit on a page but with enough structure that exact inference is demonstrably hard. The key parameter is *treewidth*: exact inference via variable elimination or junction tree algorithms runs in time exponential in the treewidth. We need a network where the treewidth is high enough to be intractable even for moderate size.

### Candidate Examples

#### A. The "Medical Diagnosis Grid" (RECOMMENDED)

Construct a 4x4 grid-structured Bayesian network (16 nodes) representing:
- 4 diseases (D1...D4) on one axis
- 4 symptoms (S1...S4) on another axis
- Each symptom depends on its adjacent diseases
- Each disease can cause its adjacent symptoms
- Diseases can also interact with each other (comorbidity edges)

**Structure:** A 4x4 grid Markov random field / Bayesian network, where each node has up to 4 parents/neighbors. The treewidth of an n x n grid is n, so a 4x4 grid has treewidth 4. Variable elimination runs in time O(2^4) = O(16) per step -- still tractable.

**Scaling argument:** An 8x8 grid (64 nodes, representing 8 diseases and 8 symptoms) has treewidth 8, requiring O(2^8) = 256 operations per step. A 20x20 grid (400 nodes) has treewidth 20, requiring O(2^20) ~ 10^6 operations per step. A 100x100 grid -- still modest by real medical standards -- has treewidth 100, requiring O(2^100) ~ 10^30 operations per step. *This is the medical diagnosis problem for 100 interacting diseases and 100 symptoms.*

**Why this works:** The construction is simple, the medical framing is intuitive, and the scaling is dramatic. We can show a small network that is tractable, then scale it to realistic medical complexity and show it becomes intractable. The gap between "toy model" and "real medicine" is bridged by a single parameter (grid size).

#### B. Cooper's Original Construction

Cooper (1990) proved NP-hardness by reducing 3SAT to Bayesian network inference. His construction produces networks where each node has indegree less than 4. A 3SAT instance with 10 variables and 20 clauses produces a network of roughly 50 nodes -- small enough to describe on a page. For randomly generated 3SAT instances at the phase transition (clause-to-variable ratio ~ 4.27), exact inference on the corresponding network is already hard in practice.

**Why this works:** It directly instantiates the hardness proof. The network is small, and we can actually run the computation and show timing results.

#### C. The "QMR-DT" Network

The Quick Medical Reference -- Decision Theoretic (QMR-DT) network is a real Bayesian network used in medical diagnosis with ~600 diseases and ~4000 symptoms. It is known to be intractable for exact inference. We could describe a small subnetwork (say, 15 nodes) that already shows the characteristic multiply-connected structure that makes inference hard.

### Recommendation for Paper
**Use the medical diagnosis grid** (simple, intuitive, scalable). Present the 4x4 grid as a worked example, then show the scaling argument to demonstrate that real medical diagnosis is intractable. Cite Cooper's construction as the formal result, and mention QMR-DT as a real-world instance. Include a computational demo that times exact inference on grids of increasing size.

---

## 3. Section 4 -- No-Escape Theorem: Three Horns

### The Problem
We need three vivid mini-scenarios illustrating each horn of the trilemma: an agent can have any two of {coherence, responsiveness, computability} but not all three.

### Horn 1: Coherent + Computable but Unresponsive -- "The Dogmatist"

**Scenario: The Stubborn Weatherman**

A weather forecaster always predicts "30% chance of rain" regardless of barometric pressure, satellite imagery, or any other data. His credences satisfy the probability axioms perfectly (P(rain) = 0.3, P(not-rain) = 0.7, these sum to 1, etc.). His forecast is computable in O(1) time. But he is completely unresponsive to evidence -- his "Bayesian updating" is a constant function.

**Why it bites:** This agent is *formally* a Bayesian (his credences are coherent probabilities). He is *computationally* efficient (trivially so). But he is epistemically useless. The Dutch book argument says he cannot be exploited -- but only because his credences never change, so there is no sequence of bets that extracts money from his updates. He achieves invulnerability by being dead.

**Variation -- The Prior-Locked Scientist:** A scientist who carefully assigns coherent priors to "H: general relativity" and "not-H" based on theoretical considerations, then refuses to update on any experimental evidence (gravitational wave detections, perihelion measurements, etc.) because updating would require computing likelihoods that are intractable. She maintains coherence by freezing her beliefs.

### Horn 2: Responsive + Computable but Incoherent -- "The Heuristic Reasoner"

**Scenario: The Base-Rate Neglecting Doctor**

A doctor uses a fast heuristic for diagnosis: if the patient has a cough, increase P(pneumonia) by 0.15; if fever, increase by 0.20; if chest X-ray positive, increase by 0.30. This is responsive (it reacts to evidence) and computable (simple addition). But it can produce P(pneumonia) > 1 if all symptoms are present. Worse: it assigns P(pneumonia | cough) + P(not-pneumonia | cough) != 1. The doctor is Dutch-bookable.

**Why it bites:** This is essentially how real clinical reasoning works -- using heuristic adjustments rather than exact Bayesian updating. Every real doctor, every real scientist, every real AI system operates in this horn of the trilemma. The Dutch book argument says this agent is "irrational" -- but she is the only one who actually responds to evidence in polynomial time.

**Variation -- The Naive Bayes Classifier:** A machine learning system that assumes all features are conditionally independent (naive Bayes). This is computable and responsive to evidence, but the conditional independence assumption is almost always violated, producing incoherent probability estimates. Naive Bayes classifiers famously produce probabilities near 0 or 1 even when the true uncertainty is moderate -- they are systematically overconfident due to violated independence assumptions. This is a real, widely-deployed system that sits squarely in Horn 2.

### Horn 3: Coherent + Responsive but Uncomputable -- "The Laplacian Demon"

**Scenario: Solomonoff's Ideal Agent**

Consider a Solomonoff inductor: an agent who maintains a coherent universal prior over all computable hypotheses, weighted by description length, and updates by exact Bayesian conditionalization. This agent is provably coherent (its credences satisfy the probability axioms) and provably responsive (it converges to the true distribution for any computable data source). But computing the posterior requires summing over *all* programs of a given length, which is equivalent to solving the halting problem. The agent is coherent, responsive, and uncomputable.

**Why it bites:** This is the *ideal* Bayesian agent -- the one that Bayesian epistemology holds up as the standard of rationality. And it is provably uncomputable. It is not merely impractical; it is impossible to implement even with unlimited (finite) time, because the halting problem is undecidable.

**Variation -- The Perfect Climate Modeler:** An agent who maintains coherent credences over all possible climate models, correctly computes P(temperature data | model) for each, and updates via exact conditionalization. This agent would need to evaluate the logical consequences of every climate model -- including models complex enough to embed Turing-complete computations -- making exact updating equivalent to the halting problem.

### Recommendation for Paper
**Use The Stubborn Weatherman, The Base-Rate Neglecting Doctor, and Solomonoff's Ideal Agent** as the three scenarios. They form a vivid triad: the dead forecaster, the fallible healer, and the impossible oracle. The Naive Bayes Classifier variation is excellent for the AI subsection.

---

## 4. Section 5 -- Catch-All Uncomputability: Historical Case

### The Problem
We need a historical scientific case where the catch-all was *substantively wrong* because the true theory was so different from anything conceived that the catch-all's predictions were wildly off. The best case will show not just that an alternative was unconceived, but that the unconceived alternative made predictions that were *structurally different* from anything in the catch-all's support.

### Candidate Examples

#### A. The Ultraviolet Catastrophe (BEST)

**Before 1900:** Classical physics (Maxwell's electrodynamics + statistical mechanics) predicted that a blackbody radiator would emit *infinite energy* at short wavelengths (the Rayleigh-Jeans law). The hypothesis space for 19th-century physicists consisted of:
- H1: Classical electrodynamics with various models of the radiator
- H_c: "Something else" (the catch-all)

The catch-all was implicitly constrained by what was conceivable: all alternatives were variations on classical continuous-energy models. *No one conceived of energy quantization* -- the idea that energy could only be emitted in discrete packets of size E = hf. This was not merely a different parameter value or a different model within the existing framework; it was a fundamentally different kind of theory that violated the continuity assumptions built into the entire hypothesis space.

**Why the catch-all failed computationally:** Even if a 19th-century Bayesian had tried to compute P(blackbody data | H_c), she would have been averaging over theories that all predicted the ultraviolet catastrophe (or mild variations of it). The true theory -- Planck's quantization -- was outside the logical space she could explore. Computing P(E | H_c) requires determining the predictions of unconceived alternatives, and the prediction of quantization (a discrete spectrum with exponential cutoff) bears no resemblance to anything the classical catch-all could produce.

**The devastating detail:** The classical prediction is not just slightly wrong -- it predicts *infinite* energy output. The ratio P(data | quantum)/P(data | classical catch-all) is not merely large but *infinite*. This is the most extreme possible case of the catch-all failing.

#### B. The Luminiferous Aether before Relativity

**Before 1905:** The hypothesis space for the propagation of light consisted of:
- H1: Light propagates through a luminiferous aether (with various mechanical properties)
- H_c: "Something else"

The catch-all was implicitly constrained to aether-like theories -- some medium through which waves propagate. The true theory (special relativity: light propagates at c in all reference frames, with no medium needed) was not a variation on the aether; it was the *rejection* of the entire framework in which the catch-all was defined.

**Why this works:** The Michelson-Morley experiment (1887) gave a null result that was inexplicable under any aether theory. Physicists like Lorentz and FitzGerald proposed ad hoc modifications (length contraction) that saved the aether hypothesis. The catch-all -- "some other aether model" -- was being continuously patched. The true theory eliminated the concept the catch-all was organized around.

#### C. Continental Drift before Plate Tectonics

**Before 1960s:** Geologists observed that continents fit together like puzzle pieces, that identical fossils appeared on different continents, and that mountain ranges aligned across oceans. The hypothesis space was:
- H1: Continents were always in their current positions (fixist geology)
- H2: Land bridges (now sunken) connected the continents
- H_c: "Something else"

Wegener's continental drift hypothesis (1912) was widely rejected because no known mechanism could move continents through the ocean floor. The catch-all implicitly excluded any theory requiring continents to move. The true theory -- plate tectonics, where continents ride on moving tectonic plates driven by mantle convection -- required an entirely new understanding of the Earth's interior.

**Why this works:** The evidence (fossil distributions, geological matching) was explained by land bridges within the catch-all. The true explanation -- continental movement -- was outside the space of conceived alternatives for decades, despite the evidence pointing toward it.

#### D. Stomach Ulcers before H. pylori

**Before 1982:** The medical hypothesis space for peptic ulcers was:
- H1: Ulcers are caused by excess stomach acid (exacerbated by stress and diet)
- H_c: "Something else"

The catch-all was implicitly constrained to chemical/behavioral causes. The true cause -- a bacterial infection (*Helicobacter pylori*) -- was outside the conceived space. Bacteria were assumed unable to survive in stomach acid. The evidence (acid secretion patterns, stress correlations) was all interpreted through the acid-excess lens, and the catch-all could not generate the prediction "antibiotics will cure ulcers."

### Recommendation for Paper
**Lead with the ultraviolet catastrophe** -- it is the most dramatic (infinite vs. finite prediction), the most well-known, and the most clearly illustrates the computational point: the catch-all was averaging over a space of theories that could not generate the true prediction. Use the aether/relativity case as a secondary example. The H. pylori case is compelling for a general audience but the computational angle is weaker.

---

## 5. Section 6 -- Evidence Individuation as Logical Failure

### The Problem
We need a real case where scientists initially treated observations as independent evidence and later discovered a common cause that meant the observations were correlated. The discovery should have substantive consequences for the posterior.

### Candidate Examples

#### A. Hormone Replacement Therapy and Heart Disease (BEST)

**The story:** Throughout the 1980s and 1990s, over 30 observational studies consistently showed that women taking hormone replacement therapy (HRT) had lower rates of heart disease. Each study was treated as independent evidence for the hypothesis "HRT protects against heart disease." The accumulated evidence seemed overwhelming -- a textbook case of independent confirmation converging on the truth.

**The common cause:** In 2002, the Women's Health Initiative (WHI) randomized controlled trial revealed that HRT actually *increased* cardiovascular risk. The observational studies had been confounded by the "healthy user bias": women who chose to take HRT were systematically healthier, wealthier, better-educated, more compliant with medical advice, and more likely to exercise. This shared characteristic (health-consciousness / socioeconomic status) was a *common cause* of both HRT use and reduced heart disease.

**The individuation failure:** The 30+ observational studies were not independent evidence for HRT's benefit. They were 30+ measurements of the same confound. A Bayesian agent who treated them as independent confirmations -- updating her posterior multiplicatively with each new study -- would become extraordinarily confident in a false conclusion. The posterior probability of "HRT protects" would approach 1 with each "independent" study, when in fact each study was providing essentially the same (misleading) information.

**Why this is perfect for our argument:** Recognizing that 30 observational studies share a common cause (healthy user bias) requires causal reasoning about the data-generating process -- exactly the kind of logical inference that a logically omniscient agent would perform automatically but that bounded agents demonstrably fail to perform (as decades of medical practice showed). This is evidence individuation failure *in the wild*, with lethal consequences (many women were prescribed HRT for cardioprotection based on this evidence).

#### B. GWAS Population Stratification in Genomics

**The story:** In genome-wide association studies (GWAS), researchers test whether genetic variants (SNPs) are associated with a disease or trait. Early GWAS treated different genetic loci as providing independent evidence. But population structure -- the fact that study participants come from genetically distinct subpopulations -- creates correlations between SNPs across the genome (linkage disequilibrium varies by population). A SNP that appears to be associated with a disease may actually be associated with ancestry, which is in turn associated with the disease through environmental factors.

**The common cause:** Population structure acts as a common cause: it influences both the distribution of genetic variants and the disease prevalence (via correlated environmental exposures). Multiple apparently independent genetic associations are actually reflections of the same underlying population stratification.

**Why this works:** This is a massive, ongoing problem in genomics. Failure to account for population structure has produced hundreds of false-positive genetic associations. The individuation failure -- treating multiple confounded SNP associations as independent evidence -- is precisely the kind of logical failure our argument predicts.

#### C. The Replication Crisis in Psychology

**The story:** In the 2000s-2010s, hundreds of psychology studies appeared to independently confirm various effects (ego depletion, social priming, power posing, etc.). Each study was treated as independent evidence. The 2015 Reproducibility Project found that fewer than half of 100 tested studies could be replicated.

**The common cause:** Many of the original studies shared common methodological causes of false positives: small sample sizes, flexible analysis pipelines (researcher degrees of freedom), publication bias (only positive results published), and p-hacking. These were not independent evidence for the effects; they were multiple manifestations of a shared methodological environment that systematically inflated apparent effect sizes.

**Why this works:** The "independent studies" were correlated through shared methodological biases -- a common cause that a logically omniscient agent would have detected but that the scientific community failed to detect for years.

#### D. Multiple Climate Proxies Sharing Common Causes

Temperature reconstructions for paleoclimate use multiple "independent" proxies: tree rings, ice cores, ocean sediments, coral records. But these proxies can be correlated through common causes other than temperature -- e.g., CO2 fertilization affects both tree ring width and ocean chemistry. When proxies are treated as independent evidence for past temperatures, the resulting reconstruction is overconfident.

### Recommendation for Paper
**Lead with HRT** -- it is the most dramatic, most well-documented, and most consequential. The story arc is perfect: 30+ studies, decades of medical practice, lethal consequences, and a clean resolution showing the common cause. The GWAS example is excellent as a secondary case (ongoing, technical, genomics audience). The replication crisis is broader and more familiar but the "common cause" structure is less clean. Use the climate proxy example only in passing.

---

## 6. The AI Angle

### The Problem
If we include a brief subsection on AI implications, what is the most compelling example of an AI system that fails to be Bayesian due to computational constraints?

### Candidate Examples

#### A. Variational Inference Mode Collapse (BEST for technical audience)

**The phenomenon:** Variational inference (VI), the dominant approximation method for large-scale Bayesian inference, minimizes KL(q || p) where q is a tractable approximation to the true posterior p. This objective systematically:
1. **Underestimates variance** -- the approximation is too confident
2. **Collapses modes** -- when the true posterior is multimodal (multiple explanations are plausible), VI picks one mode and ignores the others
3. **Produces uncorrelated approximations** -- mean-field VI assumes posterior independence between variables, even when they are strongly correlated

**Concrete demonstration:** In a mixture model with k components, the true posterior has k! modes (one for each permutation of component labels). VI typically collapses onto a single mode, assigning near-zero probability to the other k!-1 explanations. The resulting "posterior" is a terrible approximation that is simultaneously overconfident (assigns too much mass to one explanation) and incoherent (fails to account for the symmetry of the problem).

**Why this is devastating for Bayesianism:** VI is the *best available* computationally tractable Bayesian approximation for large-scale problems. If the best approximation systematically underestimates uncertainty, collapses modes, and produces incoherent probability estimates, then "approximate Bayesianism" does not merely fail to reach the ideal -- it fails in *predictable, systematic, directional* ways. These are not random approximation errors; they are structural distortions that push the agent away from Bayesian rationality in specific directions.

#### B. LLMs as Miscalibrated "Bayesian" Agents

**The phenomenon:** Large language models (GPT, Claude, etc.) are sometimes described as approximate Bayesian reasoners (their training on large corpora could be seen as a form of posterior updating). Recent studies show:
- All frontier models are *systematically overconfident* (stating high confidence in wrong answers)
- Reasoning enhancements (chain-of-thought, extended thinking) make calibration *worse*, not better -- more computation degrades rather than improves probabilistic coherence
- The best-calibrated model (Claude Opus 4.5 in one study) still shows substantial calibration errors (ECE = 0.120)

**Why this works:** LLMs are the most powerful computational agents humans have built. If even they cannot achieve Bayesian calibration -- and if more computation makes calibration *worse* -- this is a vivid illustration of the no-escape theorem. The problem is not merely insufficient compute; it is that the computational strategies available to bounded agents systematically distort probability assignments.

**The paradox of reasoning:** The finding that reasoning enhancements *degrade* calibration is particularly striking. A Bayesian agent should become more calibrated with more reasoning. But actual computational agents become *less* calibrated because reasoning introduces systematic biases (anchoring, overconfidence, narrative coherence). More computation does not converge toward Bayesian ideals.

#### C. MCMC Non-Convergence in High Dimensions

**The phenomenon:** Markov Chain Monte Carlo (MCMC), the gold standard for Bayesian posterior computation, requires convergence of the Markov chain to the target distribution. In high-dimensional spaces (hundreds or thousands of parameters), MCMC chains:
- Take exponentially long to mix (explore the full posterior)
- Get trapped in local modes for arbitrarily long periods
- Produce samples that look converged by standard diagnostics but are actually exploring only a small fraction of the posterior

**Concrete example:** In Bayesian neural networks (thousands of parameters), MCMC chains that appear converged by R-hat and ESS diagnostics have been shown to explore different modes when run from different initializations. The "posterior samples" from one chain may assign high probability to predictions that the "posterior samples" from another chain assign low probability to. Two formally identical Bayesian agents, differing only in their random seeds, reach contradictory conclusions.

#### D. Naive Bayes in Spam Filtering

**The phenomenon:** Naive Bayes spam filters assume words in an email are conditionally independent given spam/not-spam. This assumption is wildly false (words like "Nigerian" and "prince" are not independent in spam). Despite this incoherence, naive Bayes works surprisingly well for classification but produces *terrible* probability estimates -- it routinely assigns P(spam) > 0.9999 or P(spam) < 0.0001, even when the true probability should be moderate.

**Why this works for a general audience:** Everyone understands spam filtering. Naive Bayes is the simplest Bayesian classifier, deployed at massive scale. Its probability estimates are provably incoherent (due to the false independence assumption), but it remains the fastest and often best classifier for high-dimensional sparse data. This is Horn 2 of the trilemma at industrial scale: responsive, computable, incoherent.

### Recommendation for Paper
**Lead with variational inference mode collapse** (the most technically precise failure mode of the best available Bayesian approximation). Use **LLM miscalibration** as the zeitgeist example (everyone knows about LLMs; showing they fail at Bayesian reasoning despite enormous compute makes the argument tangible). Mention **naive Bayes** for a familiar illustration of the responsive-computable-incoherent horn.

---

## Cross-Cutting Themes

Several themes emerge across these examples:

1. **The best approximations fail systematically, not randomly.** Variational inference underestimates uncertainty. Naive Bayes overestimates confidence. LLMs are systematically overconfident. The approximation errors are not noise -- they have *direction*. This matters because the Bayesian defense "approximation is good enough" assumes approximation errors are well-behaved. They are not.

2. **More computation can make things worse.** LLM reasoning enhancements degrade calibration. Running MCMC longer can get it more deeply trapped in a local mode. Adding more variables to a Bayesian network makes approximate inference less reliable, not more. The Bayesian ideal is not a basin of attraction that computational agents converge toward with more resources.

3. **The scientific examples involve real stakes.** HRT killed people (women prescribed HRT for cardioprotection who suffered heart attacks). GWAS false positives waste billions in follow-up studies. The ultraviolet catastrophe was not merely wrong but *infinitely* wrong. These are not philosopher's thought experiments.

4. **Logical omniscience failures cascade.** The spectral gap undecidability means the agent cannot compute likelihoods. The catch-all uncomputability means she cannot compute the denominator. The evidence individuation failure (HRT) means she cannot compute the numerator correctly. Every input to Bayes' theorem is infected.

---

## Summary Table

| Section | Lead Example | Secondary Example | Tertiary |
|---------|-------------|-------------------|----------|
| 2 (Logical omniscience) | Spectral gap undecidability | Protein folding NP-hardness | Drug interactions |
| 3 (Intractability) | Medical diagnosis grid network | Cooper's 3SAT reduction | QMR-DT real network |
| 4 (No-escape, Horn 1) | The Stubborn Weatherman | Prior-Locked Scientist | -- |
| 4 (No-escape, Horn 2) | Base-Rate Neglecting Doctor | Naive Bayes Classifier | -- |
| 4 (No-escape, Horn 3) | Solomonoff Inductor | Perfect Climate Modeler | -- |
| 5 (Catch-all) | Ultraviolet catastrophe | Luminiferous aether | H. pylori |
| 6 (Individuation) | HRT and healthy user bias | GWAS population stratification | Replication crisis |
| AI subsection | VI mode collapse | LLM miscalibration | Naive Bayes spam |
