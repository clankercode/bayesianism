## 3. The Smuggling Theorem

Section 2 argued on philosophical grounds that, in the target compatibilist cases, the explanatory framework which generates a Bayesian agent's prior can also constrain how she individuates her evidence. This section makes the model-divergence part of that argument formal. We construct a scenario in which two agents --- sharing the same prior and the same raw observations --- reach opposite conclusions about a diagnostic question, not because they disagree about the prior probability of the hypothesis, but because their different explanatory frameworks induce different evidence individuations that produce different likelihoods. We then prove the Smuggling Theorem in a narrower and more defensible form: under a single stream of raw data, alternative explanatory frameworks can generate large, norm-undetectable posterior divergence, and in the worked case that individuation-driven divergence dominates the prior-driven effect.

The construction adapts the common-cause model of Kaye (2026b, Section 3) to the IBE context. The key difference from that earlier work is that the two agents here do not differ in knowledge: neither knows the "true" dependency structure while the other is ignorant. Instead, both are applying IBE-inspired explanatory frameworks that generate different but internally consistent causal models. The divergence arises not from ignorance but from a substantive explanatory disagreement that the Bayesian formalism cannot adjudicate.

### 3.1 Setup

A physician faces a diagnostic question: does the patient have disease $D$? She observes $n$ symptoms $X_1, \ldots, X_n$, all of which are positive ($X_i = 1$ for all $i$). Her prior probability is $P(D) = \pi$.

Two explanatory frameworks compete:

Let $X^+$ denote the all-positive symptom profile: $X_1 = \cdots = X_n = 1$.

- **The unification framework.** Disease $D$ operates through a single latent pathological process $Z$ --- an inflammatory marker, a hormonal pathway, a viral load --- that, when active, produces all $n$ symptoms. The symptoms are correlated observations of this shared cause. Under disease, the marker is active with probability $p_D$; under no disease, it is active with probability $p_{\neg D}$ (where $0 < p_{\neg D} < p_D < 1$, reflecting that the marker is more likely when the disease is present). Each symptom is a noisy indicator of $Z$: conditional on $Z$, the symptom is present with probability $1 - \delta$ if $Z$ is active and with probability $\delta$ if $Z$ is inactive, where $\delta \in (0, 0.5)$ is a small noise parameter.

- **The separation framework.** The symptoms arise from separate, independent mechanisms. Each symptom has its own probability of being present under disease and under no disease, and these probabilities are numerically equal to the marginal rates implied by the unification model --- but the symptoms are conditionally independent given the disease status.

The two frameworks agree on every *per-symptom* probability. They disagree on one thing: whether the symptoms are correlated through a shared cause or independent of each other. This disagreement is an explanatory commitment about the causal structure of the disease --- exactly the kind of commitment that IBE-inspired priors encode.

**Alice (the unifier)** adopts the unification framework. She computes the joint likelihood by marginalising over the latent cause $Z$:

$$P(X^+ \mid H)_{\text{Alice}} = p_H \cdot (1 - \delta)^n + (1 - p_H) \cdot \delta^n$$

where $p_H$ is the probability of the marker being active under hypothesis $H$ (either $p_D$ or $p_{\neg D}$).

**Bob (the splitter)** adopts the separation framework. He computes the likelihood as a product of independent marginal probabilities:

$$P(X^+ \mid H)_{\text{Bob}} = r_H^n$$

where $r_H = p_H(1 - \delta) + (1 - p_H)\delta$ is the per-symptom marginal probability --- the same marginal that Alice's model implies. Bob's per-symptom likelihoods are numerically correct; what differs is the joint.

Both Alice and Bob use the same prior $P(D) = \pi$. The only difference is the evidence model: the joint likelihood function each uses to process the same raw observations.

### 3.2 The Induced Individuations

The connection to evidence individuation is direct. Alice's model implies that the $n$ symptoms carry the information content of approximately one observation (the latent marker $Z$, observed $n$ times through noisy channels). Bob's model implies that the $n$ symptoms carry the information content of $n$ independent observations. The explanatory framework determines the effective sample size.

This can be made precise through log-likelihood ratios. Define the log-likelihood ratio under each framework:

$$\Lambda_{\text{Alice}}(n) = \log \frac{P(X^+ \mid D)_{\text{Alice}}}{P(X^+ \mid \neg D)_{\text{Alice}}} \qquad \Lambda_{\text{Bob}}(n) = \log \frac{P(X^+ \mid D)_{\text{Bob}}}{P(X^+ \mid \neg D)_{\text{Bob}}}$$

As $n$ grows:

- Alice's log-likelihood ratio converges to $\log(p_D / p_{\neg D})$, a finite constant. The standing assumption $0 < p_{\neg D} < p_D < 1$ ensures this quantity is well-defined. No matter how many correlated symptoms she observes, her evidence saturates --- the information content approaches a fixed limit. Her effective sample size converges to $\log(p_D / p_{\neg D}) / \log(r_D / r_{\neg D})$ observations (in Bob's units); in the worked example below, this is approximately $1.3$.

- Bob's log-likelihood ratio grows as $n \cdot \log(r_D / r_{\neg D})$, increasing linearly without bound. Each symptom adds the full per-observation information increment, as if it were an entirely new piece of evidence.

The ratio of their log-likelihood ratios grows as $O(n)$: at $n = 5$, Bob's LLR is 3.9 times Alice's; at $n = 10$, it is 7.7 times; at $n = 50$, it is 38.6 times.

<!-- Verified numerically: Alice LLR converges to 1.0986 (= log(3)); Bob LLR = n * 0.8473.
At n=5: Alice=1.0986, Bob=4.2365, ratio=3.86. At n=10: ratio=7.71. At n=50: ratio=38.56.
Alice ESS converges to 1.297. See demos/smuggling_paper_numbers.py -->

### 3.3 The Divergence

We instantiate the construction with the following parameters. The disease has a base rate of $\pi = 0.20$. Under disease, the latent marker is active with probability $p_D = 0.75$; under no disease, with probability $p_{\neg D} = 0.25$. The noise parameter is $\delta = 0.10$. Both agents share this prior and these per-symptom probabilities. They observe $n = 5$ symptoms, all positive.

Under these parameters, the per-symptom marginal rates are $r_D = 0.700$ and $r_{\neg D} = 0.300$, identical for both agents at the per-observation level.

**Alice's computation.** Her likelihood ratio is $P(X^+ \mid D) / P(X^+ \mid \neg D) = 0.4429 / 0.1476 = 3.00$. Combined with the prior odds of $0.20 / 0.80 = 0.25$, her posterior odds are $0.75$, giving a posterior probability of $P(D \mid X^+)_{\text{Alice}} = 42.9\%$.

**Bob's computation.** His likelihood ratio is $0.700^5 / 0.300^5 = 0.1681 / 0.00243 = 69.2$. Combined with the same prior odds of $0.25$, his posterior odds are $17.3$, giving a posterior probability of $P(D \mid X^+)_{\text{Bob}} = 94.5\%$.

<!-- Verified numerically: Alice posterior = 0.4286 (42.9%), Bob posterior = 0.9453 (94.5%).
L_A_disease = 0.442870, L_A_no = 0.147630, LR_A = 2.9999.
L_B_disease = 0.168070, L_B_no = 0.002430, LR_B = 69.1646.
See demos/smuggling_paper_numbers.py -->

Alice and Bob reach *opposite conclusions from the same raw observations with the same prior*. Alice's posterior of 42.9% is below 0.5 --- she does not diagnose disease $D$. Bob's posterior of 94.5% is well above 0.5 --- he diagnoses with high confidence. The gap is 51.7 percentage points. A clinical decision (treat or not) turns entirely on the explanatory framework, not on any difference in prior beliefs or observed symptoms.

The opposite-conclusion result is not an artefact of the specific prior $\pi = 0.20$. For any prior in the range $(0.014, 0.250)$ --- a wide interval spanning more than a decade of base rates --- Alice and Bob reach opposite diagnostic conclusions from the same five symptoms. Below $\pi = 0.014$, even Bob's amplified evidence is insufficient to cross the 0.5 threshold; above $\pi = 0.250$, even Alice's saturated evidence is sufficient. But for the entire range between these values, the explanatory framework alone determines the diagnosis.

<!-- Verified numerically: Alice posterior = 0.50 at pi = 0.2500; Bob posterior = 0.50 at pi = 0.0143.
Any prior in (0.0143, 0.2500) gives opposite conclusions. See demos/smuggling_paper_numbers.py -->

As $n$ increases, the gap stabilises at approximately 57 percentage points: Alice's posterior converges to $42.9\%$ (her evidence saturates) while Bob's posterior converges to $100\%$ (his evidence grows without bound). The width of the opposite-conclusion prior interval also grows: with more symptoms, Bob's threshold drops further while Alice's remains fixed, widening the range of priors for which the explanatory framework alone determines the conclusion.

| $n$ | Alice posterior | Bob posterior | Gap (pp) | LR (Alice) | LR (Bob) |
|:---:|:-:|:-:|:-:|:-:|:-:|
| 2 | 42.1% | 57.7% | 15.6 | 2.90 | 5.44 |
| 3 | 42.8% | 76.1% | 33.3 | 2.99 | 12.7 |
| 5 | 42.9% | 94.5% | 51.7 | 3.00 | 69.2 |
| 8 | 42.9% | 99.6% | 56.7 | 3.00 | 879 |
| 10 | 42.9% | 99.9% | 57.1 | 3.00 | 4,784 |
| 20 | 42.9% | 100.0% | 57.1 | 3.00 | 22.9 million |

*Table 1. Posterior probabilities for disease $D$ given all-positive symptoms, with shared prior $\pi = 0.20$. Parameters: $p_D = 0.75$, $p_{\neg D} = 0.25$, $\delta = 0.10$. Alice (joint likelihood) and Bob (factored likelihood) share the same per-symptom marginal rates ($r_D = 0.700$, $r_{\neg D} = 0.300$). All values verified numerically.*

<!-- Verified numerically: all values match. See demos/smuggling_paper_numbers.py -->

### 3.4 Decomposition: Individuation Dominates the Prior

The scenario above isolates the individuation effect by giving both agents the same prior. In the full smuggling scenario, the IBE-inspired explanatory framework determines *both* the prior and the individuation. We now decompose the total posterior gap into its components to show that the individuation effect dominates the prior effect.

Consider a more realistic scenario in which Alice and Bob also differ modestly in their priors --- as the compatibilist says they should, since their explanatory preferences inform their probability assignments. Let Alice have prior $\pi_A = 0.15$ and Bob have prior $\pi_B = 0.25$. The prior difference is a moderate 10 percentage points.

With $n = 5$ all-positive symptoms:

- **Full gap** (different priors AND different individuations): Alice's posterior is 34.6%, Bob's posterior is 95.8%. The gap is 61.2 percentage points.

- **Individuation-only gap** (same prior $\pi = 0.20$, different individuations): The gap is 51.7 percentage points, as computed in Section 3.3.

- **Prior-only gap** (different priors $\pi_A = 0.15$ vs $\pi_B = 0.25$, same individuation): Using Alice's correlated individuation, the gap is 15.4 percentage points. Using Bob's independent individuation, the gap is 3.4 percentage points.

In this matched 10-percentage-point prior-difference comparison, the individuation-only gap exceeds the prior-only gap by a factor of 3.4 (compared to Alice's individuation) to 15.2 (compared to Bob's). Even comparing the individuation effect to the most generous prior-only estimate within this setup, the individuation effect contributes more than three times as much to the posterior divergence.

<!-- Verified numerically: Full gap = 61.2pp (Alice 34.6%, Bob 95.8%).
Individuation-only = 51.7pp. Prior-only (Alice's model) = 15.4pp. Prior-only (Bob's model) = 3.4pp.
Ratios: 51.7/15.4 = 3.4x, 51.7/3.4 = 15.2x. See demos/smuggling_paper_numbers.py -->

This decomposition answers a natural objection: "The divergence is just the usual Bayesian disagreement from different priors, dressed up in new language." It is not. The prior difference contributes at most 15 percentage points; the individuation difference contributes 52 percentage points. If both agents used the same individuation --- either Alice's or Bob's --- they would agree on the diagnosis (both above or both below 0.5, for a wide range of priors). It is the individuation, not the prior, that drives them to opposite conclusions.

The result is particularly stark once the Section 2 bridge premise is granted. On that premise, the unifier's framework supports a correlated evidence model, which saturates quickly and produces modest likelihood ratios, while the splitter's framework supports a factored evidence model, which accumulates without bound and produces enormous likelihood ratios. At $n = 5$, Bob's likelihood ratio is 23 times Alice's. At $n = 10$, it is 1,595 times. At $n = 20$, it exceeds 7.6 million times. In the worked case, the explanatory-framework choice therefore affects the order of magnitude of the evidence.

<!-- Verified numerically: LR ratios: n=5: 69.16/3.00 = 23x. n=10: 4783.74/3.00 = 1595x.
n=20: 22884198/3.00 = 7,628,066x. See demos/smuggling_paper_numbers.py -->

### 3.5 The Smuggling Theorem

The example of Section 3.3 demonstrates the effect for specific parameters. The following theorem establishes the more general claims this paper actually needs: asymptotic divergence between the rival individuations and opposite-conclusion intervals over a non-empty range of priors.

**Theorem (Smuggling).** *Consider a binary hypothesis $D$ and $n$ observations generated from the common-cause model of Section 3.1, with $p_D > p_{\neg D}$ and $\delta \in (0, 0.5)$. Let $P_{\text{joint}}(D \mid X^+, \pi)$ denote the posterior under Alice's joint likelihood and $P_{\text{fact}}(D \mid X^+, \pi)$ denote the posterior under Bob's factored likelihood, both with prior $\pi$. Then:*

*(i) (Divergence.) For the all-positive observation profile $X^+$, for each prior $\pi \in (0, 1)$ there exists $N(\pi)$ such that for all $n > N(\pi)$:*

$$P_{\text{fact}}(D \mid X^+, \pi) - P_{\text{joint}}(D \mid X^+, \pi) > 0$$

*That is, for sufficiently large $n$, the factored (splitting) individuation assigns a higher posterior to $D$ on the all-positive profile than the joint (unifying) individuation does.*

*(ii) (Opposite conclusions.) Define $\pi^*_{\text{joint}}(n)$ and $\pi^*_{\text{fact}}(n)$ as the priors at which each agent's posterior equals exactly $0.5$. Then $\pi^*_{\text{fact}}(n) < \pi^*_{\text{joint}}(n)$ for all sufficiently large $n$, and $\pi^*_{\text{fact}}(n) \to 0$ while $\pi^*_{\text{joint}}(n) \to p_{\neg D} / (p_D + p_{\neg D})$. For any prior $\pi \in (\pi^*_{\text{fact}}(n), \, \pi^*_{\text{joint}}(n))$, the two agents reach opposite conclusions: $P_{\text{joint}} < 0.5 < P_{\text{fact}}$.*

*Proof.*

Part (i). Alice's log-likelihood ratio converges to $\Lambda_{\text{Alice}} \to \log(p_D / p_{\neg D})$, a finite positive constant. Bob's log-likelihood ratio $\Lambda_{\text{Bob}} = n \cdot \log(r_D / r_{\neg D})$ grows without bound (since $r_D > r_{\neg D}$ follows from $p_D > p_{\neg D}$ and $\delta < 0.5$). For any prior $\pi$, the posterior is a monotone increasing function of the log-likelihood ratio plus the log prior odds. Since $\Lambda_{\text{Bob}}(n) > \Lambda_{\text{Alice}}(n)$ for all sufficiently large $n$, Bob's posterior exceeds Alice's.

Part (ii). The prior at which the posterior equals $0.5$ is $\pi^* = 1/(1 + L)$, where $L$ is the likelihood ratio. Alice's likelihood ratio converges to $p_D / p_{\neg D}$, so $\pi^*_{\text{joint}} \to 1/(1 + p_D/p_{\neg D}) = p_{\neg D}/(p_D + p_{\neg D})$. Bob's likelihood ratio grows without bound, so $\pi^*_{\text{fact}} \to 0$. The interval $(\pi^*_{\text{fact}}, \pi^*_{\text{joint}})$ is non-empty for all sufficiently large $n$, and its width approaches $p_{\neg D}/(p_D + p_{\neg D})$.

$\square$

For the parameters of Section 3.3 ($p_D = 0.75$, $p_{\neg D} = 0.25$, $\delta = 0.10$), the opposite-conclusion interval at $n = 5$ is $(0.014, 0.250)$ --- a range encompassing any base rate from rare to moderately common. Under Alice's joint individuation, the achievable posterior range (sweeping $\pi$ from 0.01 to 0.99) is $[0.03, 0.997]$ at $n = 10$; under Bob's factored individuation, the achievable range is $[0.98, 1.00]$. This broad reachable range is not, by itself, a smuggling-specific theorem --- varying priors already changes posteriors in ordinary Bayesian settings. Its significance here is comparative: two explanatory frameworks that process the same raw observations carve that reachable range very differently, and the cross-individuation gap in the worked case dwarfs the gap produced by prior variation alone.

<!-- Verified numerically: Alice range at n=10: [0.0294, 0.9966]. Bob range: [0.9797, 1.0000].
Combined range (any individuation + any prior): [0.0030, 1.0000].
See demos/smuggling_paper_numbers.py -->

The theorem's content, stated plainly, is conditional on the Section 2 linkage claim: if an IBE-inspired explanatory framework helps fix both the prior and the evidence model, then the posterior is not an independent product of prior and evidence across rival frameworks. The explanatory framework affects the posterior twice --- once through the prior and once through the induced individuation's effect on the likelihood --- and the second channel is the dominant one in the worked case. The data still matter within a fixed framework, but they do not by themselves determine which framework, and hence which posterior path, is correct.

### 3.6 Neither Agent Violates Any Bayesian Norm

The force of the smuggling construction depends on the fact that *both* agents are fully Bayesian. If one agent could be identified as violating a Bayesian norm, the construction would show only that incorrect Bayesian reasoning produces incorrect results --- which is trivially true. We therefore verify that both Alice and Bob satisfy every standard Bayesian self-consistency criterion.

1. **Probability axioms.** Both agents' posteriors are in $[0, 1]$ and their beliefs over the hypothesis space sum to 1. This holds by construction: both apply Bayes' theorem with well-defined likelihoods.

2. **Conditionalization.** Both agents update by conditioning on the observed data using Bayes' theorem. Alice conditions on the joint observation; Bob conditions on each symptom sequentially. Bob's sequential updating produces the same result as batch updating: his posterior after updating on $X_1, \ldots, X_n$ one at a time equals his posterior from a single batch update using the product likelihood $r_D^n$. This has been verified numerically to machine precision.

3. **Coherence under the stipulated model.** Both agents maintain normalized probability assignments at every step of the update. Given their stipulated likelihoods and prior, neither exhibits any internal arithmetic incoherence in the worked case.

4. **No internal contradiction between model and update rule.** Each agent's posterior is the result of standard Bayesian updating within her own evidence model. This is weaker than an empirical calibration theorem, but it is the only point needed here: the divergence does not come from either agent violating her own update rule.

5. **Valid likelihoods.** All likelihood values are valid probabilities in $(0, 1]$, and the likelihood ratios are well-defined positive reals.

<!-- Verified numerically: All five checks pass for both agents at n=5, pi=0.20.
Sequential vs batch for Bob: diff = 0.00e+00.
See demos/smuggling_paper_numbers.py -->

The diagnostic gap between Alice and Bob --- 51.7 percentage points from the same raw observations and same prior --- is invisible to the standard internal checks applied here. This result applies the Undetectability Theorem of Kaye (2026b, Section 3.4): an agent whose evidence model is wrong in the specific way described (treating correlated observations as independent, or vice versa) can satisfy standard Bayesian criteria while computing posteriors that diverge arbitrarily from those computed under the alternative model. In the Paper 2 construction, one agent was "correct" and the other was "wrong" because one knew the true dependency structure and the other did not. In the present construction, neither agent can claim to be correct on Bayesian grounds alone. Both have internally consistent explanatory frameworks; both generate internally consistent evidence models; both update correctly given their respective models. The question of which individuation is correct is an explanatory question --- about the causal structure of the disease --- that the bare conditionalization step does not answer.

#### Objection: Bayesian model comparison resolves the disagreement

A sophisticated Bayesian might respond: the disagreement between Alice and Bob is precisely a model comparison problem, and Bayesian model comparison is the standard tool for resolving it. Place a prior over the two evidence models (Alice's correlated model $M_A$ and Bob's independent model $M_B$), compute the marginal likelihood of the data under each model (the Bayes factor), and update. If the symptoms are truly correlated, $M_A$ will accumulate higher marginal likelihood; if truly independent, $M_B$ will. The Bayesian framework can accommodate structural uncertainty through hierarchical modelling, Bayesian model averaging, or posterior model probabilities --- this is textbook Bayesian practice, not an exotic extension.

#### Response

This response has more technical substance than the informal version ("gather more data"). Bayesian model comparison is indeed the standard tool for structural uncertainty, and we take it seriously. However, it does not by itself rescue the strong compatibilist thesis, for three reasons.

First, the response concedes our central claim: the evidence model is not determined by the bare conditionalization step but requires substantive investigation into the causal structure of the domain. The Bayesian who resolves the impasse by computing Bayes factors across causal models is not using Bayes' theorem alone to subsume IBE. She is doing causal reasoning --- investigating whether the symptoms share a common cause --- which is itself a form of explanatory inference. The Bayes factor between $M_A$ and $M_B$ quantifies the evidence's fit to each stipulated model class, but *which models to compare* and *what causal structures they encode* are explanatory commitments that the formalism treats as inputs. The resolution of the individuation question therefore still requires explanatory judgment beyond the bare conditionalization step.

Second, the strategy of placing a prior over evidence models introduces a regress. The prior over models is itself an explanatory commitment --- which causal structures are more plausible a priori? --- and it interacts with the individuation in the same way: the agent's explanatory preferences about causal structure will inform her prior over models, which will influence which structural family she favors under ambiguous data. Moreover, the marginal likelihood $P(X^+ \mid M_A) = \int P(X^+ \mid \theta, M_A) P(\theta \mid M_A) d\theta$ evaluates the same raw observation profile $X^+$ under Alice's correlated model, while $P(X^+ \mid M_B)$ evaluates that same profile under Bob's independent model. Model comparison can rank these stipulated models, but it does not by itself determine which structural family should have been on the table in the first place. The smuggling problem is therefore not removed by adding a meta-level; the need for explanatory judgment reappears at the meta-level.

Third, many cases of scientific interest involve dependency structures that are difficult to settle empirically without the very theoretical advance at issue. The examples of Section 2.3 (Copernicus/Ptolemy) and Kaye (2026b, Section 4.3--4.4: gravitational lensing, electromagnetism) are of this kind: the correct individuation is part of the theoretical content that the evidence is supposed to support. In such cases, Bayesian model comparison can still be attempted, but it does not by itself free the agent from prior explanatory commitments about which structural families are worth comparing.

### 3.7 What This Section Establishes

We have constructed a formal scenario in which two Bayesian agents, sharing the same prior and the same raw observations, reach opposite diagnostic conclusions because their different IBE-inspired explanatory frameworks induce different evidence individuations. In the matched 10-percentage-point prior-difference comparison of Section 3.4, the individuation effect dominates the prior effect by a factor of 3.4x, and more generally the individuation-induced component is the primary driver of the divergence in the worked case.

The Smuggling Theorem generalises the example in a narrower sense: it shows that rival evidence models applied to the same raw observations can produce systematically divergent posteriors, opposite decisions over a wide prior interval, and asymptotic separation in evidential force. In the worked case, the individuation channel contributes more to the posterior gap than prior variation does. Both agents satisfy the internal Bayesian checks applied here, and neither can be identified as "incorrect" by Bayesian standards alone. The theorem by itself establishes model divergence under rival evidence models; its philosophical use against strong compatibilism depends on the Section 2 argument that these rival evidence models are connected to the explanatory commitments at issue in the IBE-Bayesianism debate.

These are formal results about a specific class of cases --- those involving common-cause structure, where the explanatory framework determines whether observations are correlated or independent. We do not claim that every Bayesian inference exhibits the smuggling effect. The claim is restricted to the cases where the compatibilist strategy is deployed: cases where explanatory preferences (unification, common-cause reasoning, structural simplicity) are encoded in the prior. Since these are precisely the cases that the compatibilist literature highlights as successes of the Bayesian accommodation of IBE, the restriction does not weaken the force of the result against the compatibilist thesis.

The next section argues that explicit IBE makes these explanatory commitments more transparent and available for criticism than Bayesian encoding does, rather than concealing them in a prior and evidence model whose connection is easy to miss.

### References

- de Finetti, B. (1937). "La prevision: ses lois logiques, ses sources subjectives." *Annales de l'Institut Henri Poincare* 7(1): 1--68. English translation in Kyburg & Smokler (eds.), *Studies in Subjective Probability* (1964).
- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Ramsey, F. P. (1926). "Truth and Probability." In *The Foundations of Mathematics and Other Logical Essays*, ed. R. B. Braithwaite. London: Kegan Paul (1931), pp. 156--198.
