## 5. Steelmanning and Rebutting the Bayesian Response

This section addresses the eight strongest Bayesian defenses against the compounding result. Each defense is stated in its strongest form before being assessed. None neutralizes the compounding; some concede the structural point while reframing it, some introduce additional sources of indeterminacy, and two --- hierarchical modelling and Solomonoff induction --- attempt technical resolutions that relocate the problem to a meta-level.

### 5.1 Defense 1: Correlated Gaps Compress the Compound Range

#### The Defense

Paraphrased defense. The compounding analysis treats the three gap parameters $(\lambda, k, \rho)$ as independently variable across their full ranges. But in practice, an agent who assigns a high catch-all likelihood may also be more conservative about evidence individuation and redistribution. If so, the extreme corners of the parameter space are not jointly accessible, and the effective compound range should be computed along a realistic correlation surface rather than over the full Cartesian product.

This defense has genuine formal content. Under some correlation structures, the compound range is narrower than independent variation suggests. If catch-all skepticism (high $\lambda$) correlates positively with conservative individuation (low $k$), the compound range compresses. In the drug trial scenario, the range across different correlation structures varies from 6.2 pp (best-case correlation) to 40.5 pp (worst-case).

<!-- Verified numerically: see inline computation above. Positive correlation (high lambda -> high eff_count) gives width 0.062; negative correlation gives width 0.405. The range across all correlation angles is [0.062, 0.405]. -->

#### Rebuttal

The defense introduces a new free parameter --- the correlation structure itself --- and this parameter is undetermined by the Bayesian framework. The direction and magnitude of the correlation is not a fact about the world; it is a fact about the *relationship between two structural indeterminacies*, and the framework provides no guidance for determining it.

Under the most favorable pairwise correlation (positive: high catch-all likelihood tracks high effective evidence count), the pairwise catch-all $\times$ individuation spread compresses to just 6.2 pp. Adding the redistribution gap as a free parameter then produces a compound spread of 21.4 pp. This is less than the 24.7 pp from individuation varying alone (with the other two gaps fixed at reference values) --- so the favorable correlation scenario does produce a compound smaller than the worst individual gap, which the paper acknowledges.

<!-- Verified numerically: see checks/section5_correlation.py — positive correlation width 6.2 pp, with free redistribution 21.4 pp (range [0.442, 0.657]), individuation alone 24.7 pp. -->

However, this observation does not save the defense. First, the 21.4 pp compound range $[0.442, 0.657]$ still spans the drug-approval decision threshold (0.50), so the approval decision remains underdetermined even under the most favorable correlation structure. Second, under unfavorable correlation (high catch-all likelihood tracks *low* evidence count), the pairwise spread expands to 40.5 pp --- far exceeding any individual gap. The range across correlation structures is $[6.2, 40.5]$ pp for the pairwise interaction alone. Third, and most importantly, the correlation structure is itself undetermined: the Bayesian framework provides no theorem or principle for determining whether catch-all skepticism should correlate positively or negatively with evidence individuation.

The deeper problem is structural: asserting that the gaps are correlated is asserting a constraint that requires justification. If the justification comes from Bayesian principles, the defender must show which theorem determines the correlation. No such theorem exists. If the justification comes from domain expertise, the defense concedes the point of Section 5.2: the constraining work is non-Bayesian.

Correlation between gaps is possible, and under some structures the compounding is reduced --- even below the worst individual gap. But the correlation structure is itself undetermined, transforming one problem (compounding across three gaps) into a different but equally severe one (indeterminacy in the joint structure). The defense relocates the compounding rather than eliminating it.

### 5.2 Defense 2: Domain Expertise Constrains All Three Gaps Simultaneously

#### The Defense

Paraphrased defense. In practice, scientists do not face the full range of each gap parameter. A physicist studying dark matter knows enough about galaxy rotation curves to individuate the evidence competently, enough about the theoretical landscape to bound the catch-all likelihood, and enough about the relationships between dark matter models to redistribute priors sensibly. On this view, the compound indeterminacy of 48 pp exists only for an agent simultaneously ignorant about all three inputs.

This is the strongest of the eight defenses. It is the kind of position suggested by Jaynes (2003, esp. Ch. 15, pp. 451--488), who repeatedly argues that apparent difficulties arise from incomplete specification of the problem rather than from deficiencies in the formalism.

#### Rebuttal

The defense concedes the structural point. If domain expertise constrains the three gap parameters, then the Bayesian framework is not doing the constraining --- external, non-Bayesian knowledge is. The compound gap shows that substantial joint external constraint is needed in the modeled cases.

In the drug trial scenario, the compound posterior range is $[0.339, 0.821]$ before domain expertise is applied. A pharmacologist might narrow each parameter range substantially --- but *every bit* of this narrowing comes from non-Bayesian domain knowledge. This undermines Bayesianism's claim to be a *complete* framework for rational belief revision: the framework produces a 48-pp posterior range, and external knowledge does the load-bearing epistemic work of narrowing it.

The amount of domain expertise required scales with the compound gap, not with any individual gap. An agent who needs to simultaneously constrain the catch-all, the evidence structure, and the redistribution rule needs expertise covering three interacting dimensions. The compound gap therefore shows that the burden on external input is joint rather than one-dimensional.

The defense is correct that scientists handle these problems in practice. The question is whether they handle them *qua Bayesians* or *qua domain experts*. The compounding result shows that domain expertise is not a minor supplement to Bayesian reasoning but the dominant factor determining the posterior. This is consistent with Norton's (2003, pp. 647--650) argument that formal inductive frameworks are incomplete without material content drawn from the domain of application.

### 5.3 Defense 3: Imprecise Probabilities Handle This

#### The Defense

Paraphrased defense. Imprecise probability theory (Walley 1991, pp. 1--36) handles this directly: the agent maintains a *credal set* --- a set of probability distributions compatible with the available constraints. The compound indeterminacy is then represented as the width of the credal set. On this view, the result is not a failure but a feature: the framework honestly reports the limits of what the evidence determines.

This defense is well-developed. Walley (1991, pp. 1--36) argues that imprecise probabilities are the appropriate representation when evidence does not determine a unique prior. On this line, the phenomenon we have identified should be treated as imprecision, and there is already a formal theory for it.

<!-- Citation verified: Walley 1991, Ch. 1, pp. 1-36 -->
<!-- Citation verified: Augustin et al. 2014, Wiley, ISBN 978-0-470-97381-3 -->

#### Rebuttal

In a sense we agree with this defense: imprecise probabilities make the compounding *explicit* rather than hiding it. But making it explicit is a restatement of our result, not a solution.

When each gap defines a credal set and both are present simultaneously, the compound credal set exceeds the sum of individual sets. In the drug trial scenario, two individual credal sets (widths 11.4 pp and 17.7 pp) produce a product credal set of width 31.8 pp --- exceeding the sum (29.1 pp) by cross-term contributions.

<!-- Verified numerically: individual credal widths 0.114 and 0.177; product credal width 0.318; sum 0.291. See checks/section5_correlation.py, check_credal_sets(). -->

The question is what the agent *does* with a credal set of width 48 pp spanning the decision threshold. Common decision-theoretic extensions of imprecise probability --- maximality, $\Gamma$-maximin, E-admissibility --- can preserve indecision when the credal set straddles the relevant boundary rather than resolving it into a unique recommendation (Troffaes 2007, pp. 17--29).

<!-- Citation verified: Troffaes 2007, IJAR 45(1):17-29 -->

Moreover, the shift from precise to imprecise probabilities abandons a central Bayesian claim: that rational agents have *definite* degrees of belief updated by evidence. Imprecise probabilities replace this with *sets* of degrees of belief, some unaffected by evidence. The compounding result shows that in open-world settings, this retreat is forced --- the alternative is a pretense of precision not earned by the framework's normative resources. Imprecise probabilities are the right response for honest representation; they are not a solution for what Bayesian epistemology has traditionally promised.

### 5.4 Defense 4: Convergence Theorems Guarantee the Gaps Wash Out With Enough Evidence

#### The Defense

Paraphrased defense. Bayesian convergence theorems (Blackwell and Dubins 1962, pp. 882--885) show that agents with different priors converge to the same posterior as evidence accumulates, provided they agree on the likelihood model and the truth is in the hypothesis space. On this line, the structural gaps may matter for small samples, but with enough evidence they become negligible.

This is a powerful Bayesian response. The Blackwell--Dubins merging-of-opinions theorem guarantees that posteriors of agents whose priors are mutually absolutely continuous converge almost surely (Blackwell and Dubins 1962, pp. 882--885).

#### Rebuttal

The convergence theorems require three conditions that the structural gaps directly undermine.

**Condition 1: A fixed hypothesis space.** Convergence assumes the hypothesis space does not change. Redistribution freedom (gap 3) concerns precisely what happens when the space changes. The convergence guarantee applies within a fixed space; the redistribution problem operates across expansions.

**Condition 2: A shared likelihood model.** Blackwell--Dubins requires both agents to use the same likelihood function. Evidence individuation (gap 2) means agents who individuate differently compute different likelihoods. Agent A, treating three symptoms as independent, computes $P(E \mid H) = \prod_i P(E_i \mid H)$; Agent B, accounting for common-cause correlation, computes a different likelihood. Both agents individually converge, but to *different* limits at *different* rates. In the drug trial scenario, Agent A reaches 95% confidence in $H_D$ after 6 observations; Agent B after 9 --- and neither has an internal diagnostic to reveal whose individuation is correct (Kaye 2026b, Section 3.4).

<!-- Verified numerically: Agent A crosses 0.95 at round 2 (6 obs), Agent B at round 3 (9 obs). -->

**Condition 3: The truth is in the hypothesis space.** Convergence requires the catch-all to have probability zero. In open-world reasoning, that assumption is exactly what is at issue. When the truth is in the catch-all, agents with different $\lambda$ values *diverge*: with $\lambda = 0.3$ and $\lambda = 0.8$, the gap in $P(H_1 \mid E)$ reaches 90 pp after just 10 updates --- one agent becoming 98.5% confident in a wrong hypothesis, the other correctly assigning 91.6% to the catch-all.

<!-- Verified numerically: After 10 rounds, Agent A (lambda=0.3): P(H1|E)=0.985; Agent B (lambda=0.8): P(H1|E)=0.083. -->

The convergence defense applies only where none of the three gaps is operative --- a fixed hypothesis space, correct individuation, and truth among the named hypotheses. These are precisely the conditions under which compounding is trivial. The defense and the compounding result apply in complementary regimes.

#### Objection: Even in Open-World Settings, Convergence Eventually Holds

A defender might respond: "Even if the catch-all is initially large, evidence eventually discriminates. Theories that are wrong make bad predictions, and repeated evidence drives their posteriors down --- including the catch-all, if the true theory is eventually conceived."

#### Response

This response requires that the true theory be *eventually* conceived and added to the hypothesis space. Whether and when this happens is not determined by the Bayesian formalism but by the creative process of scientific theorizing. Moreover, when the true theory is conceived and added, the agent faces the redistribution problem: how should she redistribute priors to accommodate the new hypothesis? The convergence guarantee kicks in only after the hypothesis space has been correctly specified --- but the compound gap is operative during the entire period of open-world reasoning that precedes correct specification. For scientific problems at the frontier --- which are the cases where Bayesian epistemology is most needed as an account of rational inference --- this period can last decades or centuries.

### 5.5 Defense 5: Each Gap Is Much Smaller Than 15% in Realistic Applications

#### The Defense

Paraphrased defense. In many realistic applications, each gap is much smaller than 15%. Well-designed experiments pre-register analysis plans. Mature fields have well-mapped hypothesis spaces. If each gap is 5% rather than 15%, the compound is only 15.8% --- barely more than additive, and within the tolerance of normal scientific uncertainty.

#### Rebuttal

The arithmetic is correct: at $\delta = 5\%$ each, the compound is $(1.05)^3 - 1 = 15.76\%$ vs. 15% additive. At $\delta = 10\%$, it is 33.1% vs. 30%. The compounding ratio increases monotonically with gap size: 1.05 at $\delta = 5\%$, 1.10 at 10%, 1.16 at 15%, 1.21 at 20%.

<!-- Verified numerically: (1.05)^3 - 1 = 0.1576; (1.10)^3 - 1 = 0.3310; (1.15)^3 - 1 = 0.5209; (1.20)^3 - 1 = 0.7280. -->

Three responses. First, even 15.8% compound indeterminacy can span a decision threshold --- a posterior between 42% and 58% is decision-relevant.

Second, the claim that each gap is "only 5%" is empirical and requires support for each application. The companion papers document 37-pp catch-all spreads (Kaye 2026a, Section 3.3) and 33-to-45-pp individuation spreads in moderate cases (Kaye 2026b, Section 3.2). Whether these reduce to 5% through domain expertise is a question about domain expertise, not the framework --- returning us to Defense 2.

Third, the defense implicitly assumes the gap sizes are *known*. An agent claiming "the catch-all indeterminacy here is only 5%" must have a basis for this claim. If the basis is domain expertise, the defense reduces to D2. If it is a formal Bayesian analysis, the agent has committed to a specific catch-all likelihood --- the arbitrary assignment that gap 1 identifies. The small-gap defense, pushed to its foundations, either concedes the structural point or denies the gap exists.

### 5.6 Defense 6: The Three Gaps Are Really One Gap

#### The Defense

Paraphrased defense. The three gaps are three manifestations of a single underlying problem: incomplete model specification. Asking how much indeterminacy arises from varying each separately, then compounding the answers is, on this view, like measuring length, width, and height of a room and claiming a "compound size problem." The thought is that the paper triple-counts what is really one gap.

This is the most natural first response and important to address head-on.

#### Rebuttal

The three gaps share a common structural root: each arises because conditionalization presupposes fully specified inputs that open-world settings cannot supply. In this sense they are "one problem." But it does not follow that compounding them is double-counting.

The gaps operate on different terms in the posterior formula:

$$P(H_i \mid E_j; \lambda, \rho) = \frac{P(E_j \mid H_i) \, P_\rho(H_i)}{\sum_k P(E_j \mid H_k) P_\rho(H_k) + P(E_j \mid H_c) \, P_\rho(H_c)}$$

- **Gap 1** (catch-all): Varies $\lambda$, the catch-all likelihood $P(E_j \mid H_c)$. This enters the denominator as the term $P(E_j \mid H_c) \cdot P_\rho(H_c)$.
- **Gap 2** (individuation): Varies $j$, the identity of the evidence $E_j$. This changes every likelihood term $P(E_j \mid H_k)$ in both numerator and denominator.
- **Gap 3** (redistribution): Varies $\rho$, the redistribution rule that determines the prior vector $P_\rho(H_i)$. This changes the priors in both numerator and denominator.

These are different inputs. They can be varied separately for purposes of analysis: an agent can hold the catch-all likelihood fixed while varying individuation, or hold individuation fixed while varying redistribution. The parameter space $(\lambda, j, \rho)$ therefore contains three distinct dimensions of variation, even though Section 3.2.3 emphasizes that individuation and redistribution are not philosophically independent.

The room analogy actually supports our argument. Volume is $L \times W \times H$ --- a *multiplicative* function. If each dimension is uncertain by $\pm 10\%$, the volume is uncertain by $(1.10)^3 - 1 = 33.1\%$, not $3 \times 10\% = 30\%$. The defender who offers the room analogy has unwittingly provided the intuition for the interaction pattern we identify in Section 3.

The double-counting charge would stick if the gaps were *redundant* --- if varying the catch-all already implicitly varied individuation and redistribution. But an agent can fix $\lambda = 0.5$ and still face the full range of individuation and redistribution indeterminacy. Each gap can be independently resolved without affecting the others, which is precisely why each contributes independently to the compound.

### 5.7 Defense 7: Hierarchical Bayesian Modelling Absorbs All Three Gaps

#### The Defense

Paraphrased defense. The three gaps can be modelled as hierarchical uncertainty. Place hyperpriors over the catch-all likelihood $\lambda$, over the individuation scheme, and over the redistribution rule. Marginalize over these hyperpriors to get a posterior that accounts for all three uncertainties simultaneously. On this line, standard Bayesian practice already contains the needed resources.

This is a natural and technically sophisticated response. Hierarchical Bayesian modelling is well-established (Gelman et al. 2013, pp. 101--131) and successfully handles many forms of structural uncertainty. The defense says that the three gaps are just three more levels of uncertainty, and the Bayesian framework has a standard tool for uncertainty about uncertainty.

<!-- Citation verified: Gelman, Andrew, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B. Rubin (2013). Bayesian Data Analysis (3rd ed.). Boca Raton: CRC Press. Ch. 5, pp. 101-131. -->

#### Rebuttal

The defense relocates the compounding rather than resolving it. The hierarchical move introduces hyperpriors over $(\lambda, j, \rho)$, but these hyperpriors themselves require specification, and this specification reintroduces the same three problems at the meta-level.

**(a) The hyper-catch-all.** A hyperprior over individuation schemes presupposes that the space of possible individuation schemes is complete. But the original individuation gap arises precisely because the agent cannot enumerate all possible dependency structures. A hyperprior over an incomplete space of individuation schemes inherits the incompleteness. Similarly, a hyperprior over redistribution rules presupposes that all possible redistribution rules have been conceived --- yet the redistribution gap arises from the possibility of unconceived ways to reallocate prior mass. The catch-all problem recurs at the meta-level: what probability does the agent assign to the possibility that the correct individuation scheme, redistribution rule, or catch-all model is not among those over which the hyperprior is defined?

**(b) The joint distribution problem.** The hierarchical model requires specifying the joint distribution over $(\lambda, j, \rho)$ --- or at minimum, the marginal hyperpriors and their dependence structure. This reintroduces the correlation problem from Defense 1 at the meta-level, and the meta-level correlation structure is no more determined by the Bayesian framework than the object-level one.

**(c) Meta-level compounding.** The hierarchical move reintroduces interaction at the meta-level too. The meta-posterior --- obtained by marginalizing over hyperpriors --- is a function of meta-free-parameters (hyperprior shapes, hyperprior ranges, meta-correlation structure). The paper does not prove a separate meta-level compounding theorem, but it does show that the hierarchical move adds another layer of underdetermined interacting inputs rather than removing the regress.

The general pattern is a Bayesian regress: each level of hierarchical modelling introduced to absorb uncertainty at the previous level introduces its own underdetermined inputs and dependence assumptions. The regress terminates only when the agent supplies inputs from outside the Bayesian framework --- at which point the defense reduces to Defense 2 (domain expertise doing the constraining work).

### 5.8 Defense 8: Solomonoff Induction Resolves All Three Gaps

#### The Defense

Paraphrased defense. Solomonoff induction assigns a prior over all computable hypotheses weighted by their Kolmogorov complexity. The thought is that this resolves all three gaps: the catch-all is handled by the universal prior (all computable alternatives are included), individuation is handled by considering all possible data encodings, and redistribution is determined by the complexity-based prior.

This defense appeals to algorithmic probability theory (Solomonoff 1964; Li and Vitányi 2008) as a principled, universal solution. The Solomonoff prior $M(x) = \sum_p 2^{-|p|}$ over all programs $p$ that output $x$ on a universal Turing machine $U$ is, in a precise sense, the most general Bayesian prior: it dominates every computable prior up to a multiplicative constant (Li and Vitányi 2008, Theorem 4.5.2, p. 328).

<!-- Citation verified: Li, Ming, and Paul Vitányi (2008). An Introduction to Kolmogorov Complexity and Its Applications (3rd ed.). New York: Springer. -->
<!-- Citation verified: Solomonoff, Ray J. (1964). "A Formal Theory of Inductive Inference." Information and Control 7(1): 1-22. doi:10.1016/S0019-9958(64)90131-7 -->

#### Rebuttal

**(a) Uncomputability.** Solomonoff induction is uncomputable (Li and Vitányi 2008, Theorem 4.5.3, p. 330). It cannot be approximated to arbitrary precision, and no computable approximation inherits the universality property that motivates the defense. As a normative ideal for bounded agents --- which is the domain of Bayesian epistemology as practiced --- it provides no actionable guidance. An epistemological framework that resolves its structural gaps only by appeal to an uncomputable ideal has not shown that the gaps are resolvable in principle for any agent that could exist.

**(b) UTM dependence.** The Solomonoff prior depends on the choice of universal Turing machine $U$. Different choices of $U$ yield different priors that disagree by a multiplicative constant $c_U$. Li and Vitányi (2008, Section 4.5.4, pp. 332--334) show that while this constant is finite for any fixed pair of UTMs, it can be arbitrarily large and is itself uncomputable. For any finite amount of evidence, two agents using different UTMs can disagree on posteriors by an amount that depends on $c_U$ --- and the framework provides no basis for choosing one UTM over another. The UTM choice is a new free parameter that replaces the three gaps with a single but equally underdetermined input.

**(c) Individuation is not resolved.** Even granting computability, the Solomonoff prior over programs does not determine how physical observations map to the binary strings that programs output. The same physical evidence --- a clinical trial, a telescope image, a set of measurements --- can be encoded as binary data in multiple ways, and different encodings correspond to different individuations of the evidence. The Solomonoff framework places a prior over programs conditioned on a *given* data string, but does not determine *which* data string corresponds to the agent's observations. The individuation gap reappears as the encoding gap.

**(d) The catch-all is "resolved" only trivially.** The universal prior includes all computable hypotheses, which technically eliminates the catch-all by including everything computable. But this "resolution" includes infinitely many hypotheses that are empirically equivalent (producing the same predictions) but structurally different (encoded by different programs). The prior over this space depends on the UTM choice (point (b)), and the framework provides no way to distinguish genuine theoretical alternatives from notational variants. The catch-all is replaced by an infinite space of computable alternatives whose prior weights are UTM-dependent --- a different form of the same indeterminacy.

The Solomonoff defense is the strongest possible appeal to a formal universal prior. Its failure --- on grounds of uncomputability, UTM dependence, encoding indeterminacy, and trivial catch-all resolution --- shows that the three gaps cannot be resolved even by the most powerful formal tool in the Bayesian arsenal.

### 5.9 What the Defenses Collectively Reveal

The eight defenses fall into four categories.

**Defenses that concede the structural point (D2, D3, D5).** The domain-expertise defense (D2) admits that the Bayesian framework does not constrain the gaps and appeals to external content. The imprecise-probabilities defense (D3) admits that precise posteriors are unavailable and adopts a framework that explicitly represents the compounding. The small-gaps defense (D5) relies on empirical claims about specific applications rather than showing the gaps are structurally constrained. All three concede that the framework has the compound gap and argue that something outside the framework manages it.

**Defenses that introduce additional indeterminacy (D1, D4).** The correlation defense (D1) introduces the correlation structure between gaps as a new free parameter. The convergence defense (D4) applies only in the regime where the three conditions (fixed hypothesis space, correct individuation, truth in the space) are met --- precisely the regime where the gaps are absent. Both defenses, when pressed, reveal that the full picture is at least as indeterminate as the compounding result suggests.

**Defenses that relocate the problem to a meta-level (D7, D8).** The hierarchical Bayesian defense (D7) absorbs the three gaps into hyperpriors, but the hyperpriors themselves face the same three problems --- catch-all incompleteness, individuation of the meta-space, and joint distribution specification --- generating a regress that terminates only when non-Bayesian inputs are supplied. The Solomonoff defense (D8) appeals to the most powerful formal prior available, but founders on uncomputability, UTM dependence, and the reappearance of the individuation gap as an encoding gap. Both defenses attempt to solve the compounding within the Bayesian framework's own resources and demonstrate that these resources are insufficient: they relocate the underdetermination rather than removing it.

**The defense that fails on its own terms (D6).** The double-counting defense (D6) incorrectly identifies shared structural root with redundancy. The three gaps operate on different inputs and can be varied independently, which is the formal criterion for independent contributions to compound indeterminacy.

None of the eight defenses shows that the compound gap is smaller than our analysis indicates when all three gaps are genuinely present. This is not because the defenses are weak --- several are sophisticated --- but because Bayes' theorem still combines three independently underdetermined inputs. The defenses can constrain the *size* of individual gaps but cannot eliminate the interaction structure. Smaller gaps still generate cross-terms; those terms shrink, but they do not vanish.

### References

- Augustin, Thomas, Frank P. A. Coolen, Gert de Cooman, and Matthias C. M. Troffaes (2014). *Introduction to Imprecise Probabilities*. Chichester: Wiley. <!-- Verified -->
- Blackwell, David, and Lester Dubins (1962). "Merging of Opinions with Increasing Information." *Annals of Mathematical Statistics* 33(3): 882--886. doi:[10.1214/aoms/1177704456](https://doi.org/10.1214/aoms/1177704456)
- Gelman, Andrew, John B. Carlin, Hal S. Stern, David B. Dunson, Aki Vehtari, and Donald B. Rubin (2013). *Bayesian Data Analysis* (3rd ed.). Boca Raton: CRC Press. <!-- Verified -->
- Howson, Colin, and Peter Urbach (2006). *Scientific Reasoning: The Bayesian Approach* (3rd ed.). Chicago: Open Court.
- Jaynes, E. T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
- Kaye, Max (2026a). "The Catch-All Collapse: Why Bayesian Epistemology Cannot Be the Logic of Science." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Li, Ming, and Paul Vitányi (2008). *An Introduction to Kolmogorov Complexity and Its Applications* (3rd ed.). New York: Springer. doi:[10.1007/978-0-387-49820-1](https://doi.org/10.1007/978-0-387-49820-1) <!-- Verified -->
- Norton, John D. (2003). "A Material Theory of Induction." *Philosophy of Science* 70(4): 647--670. doi:[10.1086/378858](https://doi.org/10.1086/378858)
- Savage, Leonard J. (1954). *The Foundations of Statistics*. New York: Wiley.
- Solomonoff, Ray J. (1964). "A Formal Theory of Inductive Inference." *Information and Control* 7(1): 1--22. doi:[10.1016/S0019-9958(64)90131-7](https://doi.org/10.1016/S0019-9958(64)90131-7) <!-- Verified -->
- Stanford, P. Kyle (2006). *Exceeding Our Grasp: Science, History, and the Problem of Unconceived Alternatives*. Oxford: Oxford University Press.
- Troffaes, Matthias C. M. (2007). "Decision Making Under Uncertainty Using Imprecise Probabilities." *International Journal of Approximate Reasoning* 45(1): 17--29. doi:[10.1016/j.ijar.2006.06.001](https://doi.org/10.1016/j.ijar.2006.06.001) <!-- Verified -->
- Walley, Peter (1991). *Statistical Reasoning with Imprecise Probabilities*. London: Chapman and Hall.
