---
title: "Attacks on the Proposed Resolutions of D13 and D14"
slug: d13-d14-attack
created: 2026-04-02
parent: 2026-04-02-catch-all-collapse-tree.md
parent_nodes: D13, D14
status: draft
scope: Bayesian counter-attacks against proposed resolutions for D13 ("simpler means = likelihoodism") and D14 ("all epistemologies converge in open-world settings")
---

# Attacks on the Proposed Resolutions of D13 and D14

## Context

The revised rescue/retreat criterion (R2.3) says:

> A response counts as a rescue if it delivers **epistemically actionable guidance not achievable by simpler means** (e.g., likelihoodism without Bayesian priors).

Two open nodes challenge this criterion:

- **D13:** The boundary between "Bayesian" and "non-Bayesian" is contested. What counts as "simpler means"?
- **D14:** If all epistemologies converge on the same outputs in open-world settings, none passes the distinctiveness test.

Proposed resolutions have been offered:

- **D13 resolution:** "Simpler means = likelihoodism (Royall, Sober). Bayesian epistemology adds nothing beyond likelihoodism in open-world settings."
- **D14 resolution:** "All epistemologies converge in open-world settings. The convergence is the paper's point."

This document attacks both proposed resolutions from the perspective of a sophisticated Bayesian philosopher.

---

## Attacks on the D13 Resolution

### D13.1: Likelihoodism Cannot Handle Nuisance Parameters Without Bayesian Marginalization

**Claim.** The identification of "simpler means" with likelihoodism fails because likelihoodism is incomplete in a way that requires Bayesian operations to remedy. In realistic scientific inference, nuisance parameters are ubiquitous, and likelihoodism has no native resources for handling them.

**Argument.**

1. **The problem.** A likelihood ratio $P(E \mid H_1) / P(E \mid H_2)$ compares two simple hypotheses. But scientific hypotheses are almost never simple. A hypothesis like "general relativity is correct" does not specify a single likelihood; it specifies a family of likelihoods parameterized by constants (the cosmological constant, initial conditions, measurement parameters, etc.). To compute $P(E \mid H_1)$ for a composite hypothesis, one must integrate out the nuisance parameters --- and integration requires a measure over them.

2. **Likelihoodism's gap.** Royall (1997) and Sober (2008) develop likelihoodism for simple-vs-simple comparisons. When confronted with composite hypotheses, the likelihoodist has three options: (a) condition on maximum-likelihood estimates of nuisance parameters (profile likelihood), (b) integrate nuisance parameters out using a prior (marginal likelihood), or (c) restrict attention to cases where nuisance parameters are absent. Option (a) is not a likelihood operation --- it is a frequentist procedure. Option (b) is explicitly Bayesian: integration against a prior is the defining Bayesian operation. Option (c) restricts likelihoodism to toy problems.

3. **The scope of the problem.** Nuisance parameters are not an edge case. In particle physics, the likelihood for "the Standard Model is correct" involves dozens of free parameters. In cosmology, the likelihood for "Lambda-CDM is correct" involves at least six cosmological parameters plus instrumental calibration parameters. In any medical trial, the likelihood involves treatment effects, baseline rates, and patient-specific parameters. Likelihoodism in its pure form cannot address any of these without borrowing Bayesian machinery. The claim that Bayesianism "adds nothing beyond likelihoodism" is therefore false in the overwhelming majority of real scientific inference problems. What Bayesianism adds is precisely the ability to handle nuisance parameters --- an ability likelihoodism lacks.

4. **The paper's oversight.** The paper's R2.3 criterion asks whether Bayesian machinery provides "epistemically actionable guidance not achievable by simpler means." Nuisance-parameter marginalization is epistemically actionable guidance (it produces a definite likelihood for a composite hypothesis) that is not achievable by likelihoodism alone (likelihoodism has no account of how to integrate nuisance parameters). The Bayesian therefore passes the distinctiveness test at R2.3 on this ground alone.

**Assessment of strength.** Strong. This is a well-known limitation of likelihoodism acknowledged even by its proponents. Royall (1997, Ch. 7) explicitly notes the difficulty and does not resolve it within pure likelihood theory. The paper must either show that nuisance-parameter handling is irrelevant to the "general epistemology" question or explain how likelihoodism handles composite hypotheses without Bayesian integration.

---

### D13.2: Likelihoodism Cannot Aggregate Evidence Across Experiments

**Claim.** Likelihoodism provides a snapshot comparison of two hypotheses given a single body of evidence. It has no native framework for combining evidence from different experiments, different modalities, or different domains. Evidence aggregation requires something like a prior or a coherence framework --- which is what Bayesianism provides.

**Argument.**

1. **The aggregation problem.** Suppose Experiment A yields a likelihood ratio of 5:1 favoring $H_1$ over $H_2$, and Experiment B yields a likelihood ratio of 3:1 favoring $H_2$ over $H_1$. What should an agent believe? Pure likelihoodism says: Experiment A favors $H_1$; Experiment B favors $H_2$. Full stop. It has no mechanism for combining these two pieces of evidence into a single assessment.

2. **Bayesian aggregation is principled.** A Bayesian treats the experiments sequentially: update on A, then update on B (or equivalently, multiply likelihoods if experiments are independent given the hypotheses). The result is a single posterior ratio that incorporates both experiments. This sequential aggregation is not an optional add-on; it is the core of Bayesian learning. Without it, scientific evidence remains a collection of disconnected snapshots, each favoring some hypothesis over another, with no way to form an overall picture.

3. **Likelihoodist responses are inadequate.** A likelihoodist might say: "Multiply the likelihood ratios across experiments." But this presupposes that the experiments are independent given the hypotheses --- a substantive assumption that itself requires justification. In the Bayesian framework, independence assumptions are made explicit in the model. In likelihoodism, they are smuggled in via the aggregation rule with no formal apparatus for questioning them. Moreover, if one allows multiplication of likelihood ratios, one has effectively adopted sequential Bayesian updating with a flat prior --- so the "simpler means" turns out to be a special case of Bayesianism, not an alternative to it.

4. **Real science requires aggregation.** No scientific conclusion rests on a single experiment. The case for general relativity aggregates the perihelion precession of Mercury, the deflection of light, gravitational redshift, gravitational waves, and many other phenomena. The case for natural selection aggregates evidence from paleontology, genetics, comparative anatomy, and observed speciation. Likelihoodism, taken as a self-sufficient framework, can evaluate each piece of evidence separately but cannot combine them into an overall assessment. This is not a minor limitation; it is a failure to capture the central activity of scientific reasoning.

**Assessment of strength.** Strong. This is a structural limitation of likelihoodism, not merely a practical inconvenience. The paper's claim that likelihoodism constitutes "simpler means" that achieves the same ends as Bayesianism fails precisely because likelihoodism does not achieve the same end of evidence aggregation.

---

### D13.3: Likelihoodism Has No Account of Diachronic Learning

**Claim.** Likelihoodism gives a synchronic comparison: "given this evidence, $H_1$ is better supported than $H_2$." It has no account of how an agent's beliefs should evolve over time in response to new evidence. Bayesianism's conditionalization rule is a diachronic norm --- it tells you how to update. Likelihoodism has no comparable norm.

**Argument.**

1. **The static/dynamic distinction.** An epistemology must do more than rank hypotheses at a moment. It must say how an agent should change her mind when new evidence arrives. Bayesianism provides this through conditionalization: given prior credences and new evidence, Bayes' theorem determines new credences. This is a complete diachronic story. Likelihoodism provides only a series of synchronic comparisons: at time $t_1$, the evidence favors $H_1$; at time $t_2$, the evidence favors $H_2$. There is no rule for how the agent's overall epistemic state should track this sequence.

2. **The agent's predicament.** Consider a scientist who has seen ten experiments, seven favoring $H_1$ and three favoring $H_2$, with varying magnitudes. She needs to decide whether to act on $H_1$. Likelihoodism tells her the current balance of evidence. It does not tell her how confident she should be, how to weight earlier experiments against later ones, or how to handle the possibility that her evidence is misleading. Bayesianism, even with imprecise priors, provides a framework for all of these. The claim that Bayesianism "adds nothing beyond likelihoodism" ignores this entire dimension of epistemic guidance.

3. **The learning-process objection cuts both ways with respect to the catch-all.** The paper argues that sequential Bayesian updating amplifies catch-all indeterminacy (Section 3.8). This is true. But it is also true that sequential updating within the named-hypothesis space works correctly and delivers convergence (the priors-wash-out result for named hypotheses). Likelihoodism cannot even state this distinction, because it has no notion of updating. The fact that Bayesian updating has a specific, identifiable pathology (catch-all amplification) is, paradoxically, a strength: it means the framework is precise enough to diagnose its own failure modes. Likelihoodism is not precise enough to fail in an identifiable way --- it simply has nothing to say about diachronic inference.

**Assessment of strength.** Strong. The absence of a diachronic learning rule is widely regarded as likelihoodism's most serious limitation (see Fitelson 2007 for discussion). Sober (2008, pp. 32--33) acknowledges that likelihoodism does not directly address belief revision and suggests that a likelihoodist can "borrow" Bayesian updating when needed --- but this concedes that Bayesianism adds something likelihoodism lacks.

---

### D13.4: Dutch Book Coherence Is a Distinctively Bayesian Contribution

**Claim.** Bayesian coherence constraints --- derived from Dutch Book arguments and their generalizations --- provide a normative framework for rational belief management that likelihoodism does not and cannot provide. This is a distinctive Bayesian contribution that survives in open-world settings.

**Argument.**

1. **Dutch Book arguments establish that rational credences must satisfy the probability axioms.** This is not a trivial result. It provides a *normative foundation* for probabilistic reasoning: an agent whose credences violate the axioms is vulnerable to sure loss. Likelihoodism has no comparable normative foundation. It tells you what the evidence says about two hypotheses, but it does not tell you what constraints rationality imposes on your overall credal state.

2. **The Dutch Book norm applies in open-world settings.** Even when the catch-all is present, the Dutch Book argument still constrains the agent's credences: they must form a probability distribution over $\{H_1, \ldots, H_n, H_c\}$. The catch-all problem shows that the *specific values* are underdetermined, but the *structural constraint* (they must sum to 1, they must be non-negative, they must update by conditionalization) is not. This structural constraint is distinctively Bayesian. Likelihoodism provides no such constraint and is compatible with credal states that violate the probability axioms.

3. **Generalized Dutch Book arguments apply to updating.** The diachronic Dutch Book argument (Lewis 1999) shows that an agent who updates by any rule other than conditionalization is vulnerable to sure loss across time. This constrains the agent's learning rule, not just her static credences. Likelihoodism has no learning rule and therefore no diachronic coherence constraint. The Bayesian who says "my credences are underdetermined within a range, but within that range they must satisfy the probability axioms and update by conditionalization" has said something that likelihoodism cannot say and that constitutes genuine epistemic guidance.

4. **The paper's own retreat from precise credences does not eliminate the Dutch Book contribution.** Imprecise Bayesianism, which the paper treats as a retreat, still satisfies a generalized Dutch Book constraint: the credal set must consist of probability functions, and each function in the set must update by conditionalization. This is a non-trivial normative constraint that narrows the space of rational credal states. Likelihoodism imposes no such constraint. The "simpler means" therefore fails to replicate what Bayesianism provides, even in its imprecise form.

**Assessment of strength.** Moderate-to-strong. The paper could respond that Dutch Book coherence is a consistency constraint, not an epistemology --- that it tells you how to avoid irrationality but not what to believe. This is the position the paper already takes (Section 7.2: "As a coherence constraint, the framework is powerful"). But the R2.3 criterion asks whether Bayesianism provides "epistemically actionable guidance not achievable by simpler means." Coherence constraints are actionable (they rule out credal states) and not achievable by likelihoodism. The paper must explain why coherence alone does not count as epistemically actionable.

---

### D13.5: The Comparison to Likelihoodism Is Itself Question-Begging

**Claim.** The proposed resolution of D13 identifies "simpler means" with likelihoodism and then asserts that Bayesianism adds nothing beyond it. But likelihoodism is widely regarded as an *incomplete* epistemological framework precisely because it lacks what Bayesianism provides. Using an incomplete framework as the baseline for "simpler means" rigs the comparison.

**Argument.**

1. **Likelihoodism's known incompleteness.** Likelihoodism (Royall 1997, Sober 2008) is explicitly a theory of *evidence*, not a theory of *belief* or *decision*. It tells you what the evidence says. It does not tell you what to believe or what to do. This is not a controversial claim --- it is how likelihoodism's own proponents describe it. Royall (1997, pp. 4--5) distinguishes three questions: "What does the evidence say?" (likelihoodism's domain), "What should I believe?" (the Bayesian's domain), and "What should I do?" (the decision theorist's domain). Likelihoodism answers only the first.

2. **The rigged comparison.** The R2.3 criterion asks whether Bayesianism provides guidance "not achievable by simpler means." If "simpler means" is defined as a framework that answers fewer questions (only "what does the evidence say?"), then of course it is "simpler" --- it does less. But the question is whether the additional questions Bayesianism answers ("what should I believe?", "what should I do?") are answerable at all in open-world settings. The paper argues they are not answerable *determinately*. But "not answerable determinately" is not the same as "not answerable at all." A framework that provides interval-valued answers to all three questions may be preferable to a framework that provides precise answers to one question and silence on the other two.

3. **Occam's razor for epistemologies cuts both ways.** The implicit argument is: likelihoodism is simpler and achieves the same results, so prefer it (Occam's razor). But Occam's razor recommends the simplest theory *that explains the data*. If the data includes the fact that scientists need to make decisions, aggregate evidence, handle nuisance parameters, and update beliefs over time --- and likelihoodism cannot do any of these --- then likelihoodism does not explain the data. A framework that answers more questions, even imperfectly, may be the simpler adequate theory, because the alternative requires supplementing likelihoodism with ad hoc additions (frequentist nuisance-parameter handling, informal aggregation, etc.) that collectively amount to an incoherent patchwork.

4. **The paper's own argument depends on Bayesian concepts.** The paper's formal results --- the Posterior Indeterminacy Theorem, the catch-all trilemma, the three-faces argument --- are stated in Bayesian terms. The paper *uses* Bayesian machinery to show the limits of Bayesian machinery. This is legitimate and powerful. But it also demonstrates that Bayesian concepts (posteriors, priors, likelihoods over partitions, conditionalization) are doing genuine intellectual work that likelihoodism's sparser toolkit cannot replicate. You cannot even *state* the catch-all problem in purely likelihoodist terms, because likelihoodism does not traffic in posteriors.

**Assessment of strength.** Moderate. The paper can respond that the comparison to likelihoodism is meant to be diagnostic, not prescriptive --- that the point is not to endorse likelihoodism but to identify the minimum that open-world reasoning delivers (likelihood ratios among named hypotheses) and show that Bayesianism adds nothing further in that setting. But this response concedes D13.1--D13.3: Bayesianism demonstrably adds nuisance-parameter handling, evidence aggregation, and diachronic learning. The paper would need to argue that none of these additions works reliably in open-world settings --- a much stronger claim than the current text supports.

---

## Attacks on the D14 Resolution

### D14.1: If All Frameworks Converge, the Paper Has Not Shown Anything Specific to Bayesianism

**Claim.** The proposed resolution --- "All epistemologies converge in open-world settings; the convergence is the paper's point" --- is a concession that the paper's argument proves too much. If every framework faces the same limitation in open-world settings, the paper has identified a feature of open-world reasoning, not a defect of Bayesianism. This is precisely the "proves too much" objection (D3) repackaged, and the paper has already claimed to have refuted it.

**Argument.**

1. **The paper's own response to D3.** The paper addresses the "proves too much" objection in Section 4 and the parent debate tree (D3, resolved-incorrect). The response is that Bayesianism is "specially vulnerable because it requires precise quantitative inputs over an exhaustive partition." But the D14 resolution now says all frameworks converge to the same outputs. If all frameworks converge, then Bayesianism's special vulnerability is irrelevant --- it reaches the same place everyone else does, just via a harder path. The paper cannot simultaneously maintain (a) Bayesianism is specially damaged and (b) all frameworks converge to the same outputs. These claims are in tension.

2. **The structural contradiction.** If all epistemologies converge on "likelihood ratios among named hypotheses plus honest ignorance about absolute credences," then:
   - Bayesianism delivers this (via Corollary 4 plus acknowledged catch-all indeterminacy).
   - Likelihoodism delivers this (by construction --- likelihood ratios are its native output).
   - Critical Rationalism delivers this (by ranking theories via criticism and acknowledging fallibility).

   The paper's thesis is that Bayesianism *fails* as a general epistemology. But if it converges to the same output as the alternatives, and the alternatives are not said to fail, then either Bayesianism does not fail (it achieves parity) or the alternatives also fail (the paper proves too much). The D14 resolution tries to have it both ways.

3. **The paper needs a divergence result, not a convergence result.** To show that Bayesianism is specifically defective, the paper needs to identify something that other frameworks achieve and Bayesianism does not, or something Bayesianism claims that others do not and cannot deliver. The convergence claim undermines the first strategy. The second strategy (Bayesianism over-promises) is the substance of the paper's argument, but the D14 resolution abandons it by saying the convergence itself is the point. If convergence is the point, the paper is about open-world reasoning in general, not about Bayesianism specifically.

**Assessment of strength.** Strong. This exposes a genuine tension in the paper's argumentative strategy. The paper wants to say both "Bayesianism is specifically damaged" and "all frameworks end up in the same place." It can resolve this tension by clarifying that its target is the *claim* (not the framework) --- i.e., the claim that Bayesianism delivers more than the convergence output. But then D14 is resolved not by "all frameworks converge" but by "Bayesianism claims to deliver more and cannot," which is a different and more defensible resolution that does not invoke convergence.

---

### D14.2: The Convergence Claim Is Empirically False

**Claim.** Bayesian methods with even rough priors empirically outperform pure likelihood methods in a wide range of practical settings. The claim that all frameworks "converge on the same outputs" is refuted by the empirical record.

**Argument.**

1. **Regularization and shrinkage.** Bayesian priors function as regularizers. In high-dimensional settings (genomics, neuroimaging, NLP), Bayesian methods with informative or hierarchical priors dramatically outperform maximum likelihood estimation, which is the inference procedure most naturally associated with likelihoodism. The difference is not marginal --- it is often the difference between a usable model and one that overfits catastrophically. This is a case where Bayesian machinery (priors) adds something that "simpler means" cannot achieve.

2. **Hierarchical models.** Bayesian hierarchical models --- the paper's Section 4.8 defense --- are the state of the art for borrowing strength across related inference problems (meta-analysis, multi-level modeling, small-area estimation). These models have no likelihoodist analog. They require priors at every level of the hierarchy. The outputs (shrunken estimates, posterior predictive distributions) are not achievable by likelihoodism. This is not a theoretical nicety; it is the basis for medical treatment guidelines, educational testing, and economic forecasting.

3. **Prediction markets and calibration.** Bayesian reasoning underlies the best-performing prediction markets and forecasting systems (Tetlock and Gardner 2015). Forecasters who update their beliefs via something approximating Bayesian conditionalization outperform those who do not. The calibration data shows that Bayesian updating, even with imperfect priors, produces better-calibrated credences than alternative approaches. If all frameworks converged, there would be no performance difference. There is.

4. **The open-world caveat does not rescue the convergence claim.** The paper might respond that these successes are all in closed-world or near-closed-world settings. But many of them involve genuine open-world uncertainty: will this drug work in a new population? Will this economic model apply in a novel crisis? Will this AI system behave safely in deployment? These are settings where the true model may not be among those considered. Bayesian methods outperform in these settings not despite the catch-all problem but because rough priors are better than no priors --- they provide structure that pure likelihood methods lack.

**Assessment of strength.** Moderate-to-strong. The paper can respond that empirical performance in practice is not the same as epistemological adequacy in principle --- that Bayesian methods can be useful without Bayesian epistemology being correct. This is a legitimate distinction, and the paper makes it (Section 7.2). But the D14 resolution does not make this distinction; it claims convergence of outputs, which the empirical record contradicts. The resolution needs to be more carefully stated.

---

### D14.3: Likelihoodism Has No Account of What to Do with Likelihood Ratios

**Claim.** Even granting that all frameworks converge on likelihood ratios as the deterministic output in open-world settings, likelihoodism provides no account of what to *do* with those ratios. Bayesianism does --- even imprecise Bayesianism does. This is a genuine, practical, epistemically relevant difference that the convergence claim elides.

**Argument.**

1. **The action gap.** A likelihood ratio tells you that the evidence favors $H_1$ over $H_2$ by a factor of, say, 10. Now what? Should you believe $H_1$? Act on it? Fund research based on it? Likelihoodism is silent. Royall (1997) explicitly separates the question of evidence (likelihoodism's domain) from the questions of belief and action (not likelihoodism's domain). The convergence claim says all frameworks deliver the same likelihood ratios. Even if true, the question of what to do with them remains, and only Bayesianism (or a decision-theoretic extension of some other framework) answers it.

2. **Bayesian decision theory is a genuine addition.** Expected utility maximization requires credences, not just likelihood ratios. An agent facing a decision (whether to deploy a treatment, build infrastructure, invest in research) needs to weight outcomes by their probability. Likelihood ratios provide relative support but not the absolute credences needed for expected utility calculations. Even imprecise Bayesianism, which the paper treats as a retreat, supports robust decision theories ($\Gamma$-maximin, maximality) that are defined over credal sets. These decision theories provide actionable guidance in a way that "the likelihood ratio is 10:1" does not.

3. **The convergence claim is vacuous without an account of action.** Suppose all frameworks converge on "likelihood ratios plus honest ignorance." A framework that stops there (likelihoodism) is less useful than a framework that adds decision-theoretic guidance (Bayesianism), even if that guidance is imprecise. The convergence claim treats the shared output (likelihood ratios) as the only relevant output. But the outputs that differ --- credences (even imprecise ones), decision rules, posterior predictive distributions --- are precisely the outputs that matter for scientific practice. The convergence is real but uninteresting; the divergence is where the action is.

4. **The scientist's actual predicament.** A climate scientist who has computed likelihood ratios for various emissions scenarios needs to advise policymakers. "Scenario A is 8 times as likely as Scenario B given the evidence" is helpful but insufficient. The policymaker needs to know: "How likely is it that we face catastrophic warming?" This requires an absolute credence, not a ratio. Likelihoodism cannot provide it. Bayesianism can --- imprecisely, as an interval --- but an imprecise answer to the right question is more useful than a precise answer to the wrong question.

**Assessment of strength.** Strong. This attack does not depend on any controversial philosophical claim. It points out a straightforward gap in what the convergence claim establishes: even if all frameworks agree on likelihood ratios, they disagree on what to do with them, and Bayesianism's answer to this question (however imprecise) is something likelihoodism cannot provide.

---

### D14.4: The Convergence Framing Concedes That Bayesianism Works as Well as Anything Else

**Claim.** If all frameworks converge to the same outputs in open-world settings, then Bayesianism is no worse than any alternative. The paper's thesis is that Bayesianism *fails* as a general epistemology. But a framework that performs as well as every alternative has not failed --- it has reached parity. The convergence resolution therefore undermines the paper's own conclusion.

**Argument.**

1. **Failure requires a comparator.** To say Bayesianism "fails" implies there is a standard it does not meet, or a competitor that does better. If all frameworks converge, there is no competitor that does better. The paper's standard --- determinate credences --- is one that (by D11) no framework meets. So Bayesianism fails only in the sense that everything fails. This is not a useful sense of "failure." It is the "proves too much" objection, and the D14 resolution entrenches rather than avoids it.

2. **The paper's conclusion needs revision under convergence.** If convergence is accepted, the paper's conclusion should be not "Bayesian epistemology fails" but "no framework delivers determinate credences in open-world settings, and Bayesianism's distinctive contribution reduces to coherence constraints plus the formal apparatus of likelihood ratios." This is a much weaker conclusion than the paper draws. It says Bayesianism over-promised, not that it failed. The difference matters: a framework that over-promised but delivers as much as any alternative is worth keeping (with revised advertising), not worth abandoning.

3. **The Bayesian's constructive response.** Under the convergence framing, a sophisticated Bayesian can say: "I agree that no framework delivers determinate absolute credences in open-world settings. I offer the following package: (a) determinate likelihood ratios among named hypotheses (Corollary 4), (b) coherence constraints on credal states (Dutch Book), (c) a diachronic learning rule (conditionalization), (d) a decision theory for acting under imprecise credences ($\Gamma$-maximin or maximality), and (e) a formal framework for handling nuisance parameters (marginalization). Likelihoodism provides only (a). Critical Rationalism provides none of (a)-(e) in formal terms. My framework provides the most complete --- if imperfect --- package for open-world reasoning." The convergence resolution provides no rebuttal to this constructive response.

**Assessment of strength.** Strong. This is the central tension in the D14 resolution: convergence is incompatible with the paper's claim that Bayesianism specifically fails. The paper must choose between "Bayesianism fails specifically" (which requires showing non-convergence or showing a competitor that does better) and "all frameworks converge" (which makes the failure non-specific).

---

## Summary Assessment

| Node | Target | Strength | Key Move |
|------|--------|----------|----------|
| D13.1 | Likelihoodism can't handle nuisance parameters | Strong | Pure likelihoodism needs Bayesian marginalization for composite hypotheses |
| D13.2 | Likelihoodism can't aggregate evidence | Strong | No native framework for combining evidence across experiments |
| D13.3 | Likelihoodism has no diachronic learning rule | Strong | Synchronic comparisons are not an epistemology |
| D13.4 | Dutch Book coherence is distinctively Bayesian | Moderate-Strong | Normative framework for rational belief that likelihoodism lacks |
| D13.5 | Comparison to likelihoodism is question-begging | Moderate | Likelihoodism is incomplete by design; using it as the baseline rigs the comparison |
| D14.1 | Convergence claim contradicts "specifically damaged" | Strong | Paper cannot maintain both "Bayes is specially vulnerable" and "all converge" |
| D14.2 | Convergence claim is empirically false | Moderate-Strong | Bayesian methods outperform in practice, even in open-world-adjacent settings |
| D14.3 | Likelihood ratios alone are not actionable | Strong | Bayesianism provides decision guidance that likelihoodism structurally cannot |
| D14.4 | Convergence concedes Bayesianism works as well as anything | Strong | If all converge, none has "failed" --- the thesis is undermined |

## Interactions and Mutual Support

The D13 attacks form a cumulative case: likelihoodism lacks nuisance-parameter handling (D13.1), evidence aggregation (D13.2), diachronic learning (D13.3), and normative coherence constraints (D13.4). Each of these is a capacity Bayesianism provides. Together they show that the identification "simpler means = likelihoodism" fails because likelihoodism is not a viable standalone epistemology.

The D14 attacks form a dilemma for the paper:

- **If convergence holds:** Bayesianism has not failed (D14.4), and the paper has shown a general feature of open-world reasoning, not a specific defect of Bayesianism (D14.1).
- **If convergence does not hold:** Bayesian methods outperform (D14.2), and the distinctive Bayesian contributions (decision theory, coherence, diachronic learning) constitute genuine additions over likelihoodism (D14.3).

Either way, the paper's conclusion --- that Bayesianism specifically fails as a general epistemology --- is not supported by the D14 resolution.

The D13 and D14 attacks also interact: the D13 attacks (Bayesianism adds X, Y, Z beyond likelihoodism) directly undermine the D14 convergence claim (if Bayesianism adds nothing, all converge). If Bayesianism adds genuine capabilities (D13.1--D13.4), then frameworks do NOT converge (refuting D14), and those capabilities constitute the distinctive Bayesian contribution the R2.3 criterion demands.

## Recommended Priority for Paper Authors

1. **D13.1 + D13.2 + D13.3** --- these are technically precise, well-established in the literature, and collectively devastating to the "simpler means = likelihoodism" identification. The paper must either show that nuisance parameters, evidence aggregation, and diachronic learning are irrelevant to the "general epistemology" question, or abandon the likelihoodism comparison.
2. **D14.1 + D14.4** --- these expose a structural incoherence in the paper's argumentative strategy. The paper must choose between the "specifically damaged" thesis and the convergence claim.
3. **D14.3** --- this is the practical objection that will resonate most with working scientists. Likelihood ratios without decision theory are not enough for science.
4. **D13.4 + D13.5** --- these are philosophically important but less immediately threatening than the technical objections.
5. **D14.2** --- important for intellectual honesty but the paper's closed-world/open-world distinction may partially deflect it.

## Sources

- Parent tree: [2026-04-02-catch-all-collapse-tree.md](./2026-04-02-catch-all-collapse-tree.md)
- Attack context: [debate-rescue-criterion-attack.md](./debate-rescue-criterion-attack.md)
- Defense context: [debate-rescue-criterion-defend.md](./debate-rescue-criterion-defend.md)
- Paper sections: [03-propagation.md](../paper/03-propagation.md), [04-failed-defenses.md](../paper/04-failed-defenses.md), [05-connections.md](../paper/05-connections.md), [07-conclusion.md](../paper/07-conclusion.md)
- Royall, R. (1997). *Statistical Evidence: A Likelihood Paradigm*. Chapman and Hall.
- Sober, E. (2008). *Evidence and Evolution: The Logic Behind the Science*. Cambridge University Press.
- Fitelson, B. (2007). "Likelihoodism, Bayesianism, and Relational Confirmation." *Synthese*, 156, 473--489.
- Tetlock, P. E. and Gardner, D. (2015). *Superforecasting: The Art and Science of Prediction*. Crown.
- Lewis, D. (1999). "Why Conditionalize?" In *Papers in Metaphysics and Epistemology*. Cambridge University Press.
- Walley, P. (1991). *Statistical Reasoning with Imprecise Probabilities*. Chapman and Hall.

## Change Log

- 2026-04-02: created with five attacks on the D13 resolution and four attacks on the D14 resolution.
