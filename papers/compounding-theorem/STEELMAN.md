# Steelmanning the Bayesian Response to the Compounding Claim

## Date: 2026-04-03

## Purpose

Before writing the paper, we need to articulate the strongest possible Bayesian defenses against the compounding thesis. Each defense is stated in its most charitable form, then analyzed for whether it survives.

---

## Defense 1: "The gaps are correlated, so independent compounding overestimates the problem"

### Strongest Form
The three gaps are not independent free parameters. A competent Bayesian agent's catch-all assignment, evidence individuation, and redistribution strategy are all informed by the same domain knowledge. An agent who sets lambda = 0.5 (moderate catch-all) is also the kind of agent who individuates evidence carefully and redistributes conservatively. The "worst case" where all three gaps simultaneously hit their extreme values is unrealistic --- the extreme of one gap constrains the others. Therefore, the multiplicative bound is a loose upper bound that overstates practical compounding.

### Analysis
This is the strongest defense and deserves careful treatment. There are two sub-responses:

**(a) Correlation can make compounding worse, not better.** If the gaps are positively correlated --- meaning the conditions that maximize catch-all indeterminacy also maximize individuation indeterminacy --- then the compound indeterminacy is *larger* than independent compounding would predict. The defense assumes negative correlation (expertise constrains all gaps simultaneously), but positive correlation (ignorance in one domain correlates with ignorance in others) is at least as plausible.

**(b) The defense concedes the point.** Even if domain expertise constrains all three gaps simultaneously, this constraining is done by *non-Bayesian* judgment. The compound gap shows how much work the external input must do. The Bayesian framework provides no internal mechanism for this coordination --- it's the agent's domain knowledge, not Bayes' theorem, that reduces the compound gap. This reinforces rather than undermines the thesis that Bayesian epistemology requires external content to function.

**(c) The bound is achievable, not merely theoretical.** We can construct scenarios where reasonable agents disagree on all three gaps simultaneously (e.g., two cosmologists with different views on dark matter, different approaches to evidence combination, and different strategies for handling MOND variants). The extremes are not pathological.

### Verdict: Defense weakened but not eliminated. Must acknowledge that domain-expertise correlation reduces the *practical* compound gap. But must show (a) the reduction is not guaranteed, (b) the defense concedes the structural point, and (c) achievable scenarios exist.

---

## Defense 2: "Domain expertise constrains all gaps simultaneously to negligible levels"

### Strongest Form
In mature sciences, domain expertise pins down the catch-all likelihood (physicists have strong intuitions about what unconceived alternatives would predict), evidence individuation (experimental methodology tells you how to individuate), and redistribution (the scientific community has norms for how to handle new hypotheses). Each gap is effectively zero, so the compound is also zero. The compounding theorem is technically correct but vacuously true --- it applies only to agents who lack domain expertise, and such agents shouldn't be using Bayesian methods anyway.

### Analysis
**(a) This is the "Bayesianism is fine when supplemented by non-Bayesian expertise" defense.** It concedes that the framework alone is incomplete. The compounding theorem quantifies how much work the supplement must do.

**(b) "Effectively zero" is empirically false.** Papers 1--3 provide concrete cases where domain experts disagree on catch-all likelihoods (cosmologists on dark matter), evidence individuation (epidemiologists on symptom correlation), and redistribution (ecologists on mechanism decomposition). If experts disagree, the gap is not zero.

**(c) The defense proves too much.** If domain expertise eliminates all three gaps, it eliminates them individually too --- and then Papers 1--3 are also vacuously true. But Papers 1--3 have already shown that individual gaps are not eliminated by domain expertise. The compound case follows.

### Verdict: Defense fails. It assumes a level of expert consensus that does not exist in the cases we analyze, and it concedes the structural point (framework requires external content).

---

## Defense 3: "Imprecise probabilities handle this correctly"

### Strongest Form
The imprecise probability framework (Walley 1991, Augustin et al. 2014) was designed precisely for situations where inputs are uncertain. Instead of a single posterior, the agent maintains a credal set (a set of probability distributions compatible with their knowledge). When multiple inputs are uncertain, the credal set is the product of the individual uncertainty sets --- which is exactly the multiplicative compounding the paper describes. This is a feature of the framework, not a bug. The imprecise Bayesian says: "Yes, the compound indeterminacy is large. That's the correct representation of my epistemic state. I should report wide intervals, not pretend to know more than I do."

### Analysis
**(a) This is the best technical defense.** The imprecise probability framework *does* correctly represent the compound indeterminacy. The question is whether this counts as a defense of *Bayesian epistemology* or as a concession to our critique.

**(b) Wide credal sets undermine Bayesian decision-making.** If the credal set is so wide that P(H_1 | E) ranges from 0.10 to 0.70, the agent cannot make sharp decisions. Most decision-theoretic applications of Bayesianism require reasonably precise posteriors. The imprecise framework preserves coherence at the cost of action-guidance --- which is one of Bayesianism's main selling points.

**(c) The defense relocates the problem.** The imprecise Bayesian still needs to determine the *boundaries* of each uncertainty set. How wide should the catch-all interval be? What range of individuations should be considered? These boundary choices are themselves uncertain and underdetermined --- generating a second-order compounding problem.

**(d) Most Bayesian epistemologists do not use imprecise probabilities.** The "each problem is small" defense we target comes from the mainstream precise-probability Bayesian tradition. Imprecise Bayesians have already abandoned that defense. Our paper's target is the mainstream view.

### Verdict: Defense is technically valid but concedes the structural point. The imprecise framework correctly represents the compounding but cannot eliminate it, and the representation undermines the action-guiding claims of Bayesian epistemology. Engage respectfully --- imprecise probabilities are allies, not opponents.

---

## Defense 4: "Convergence theorems guarantee the gaps wash out with enough evidence"

### Strongest Form
As evidence accumulates, Bayesian posteriors converge to the truth (under standard regularity conditions). Even if the initial compound indeterminacy is large, sufficient evidence will overwhelm the prior, the catch-all, and any individuation errors. The compounding is a finite-sample phenomenon that vanishes asymptotically.

### Analysis
**(a) Convergence requires correct individuation.** If the agent misindividuates evidence (Paper 2), the "effective sample size" may be much smaller than the nominal sample size. An agent who double-counts evidence from a common cause computes posteriors that diverge from the truth at rate O(n) rather than converging. Convergence theorems assume the likelihood is correctly specified --- which presupposes correct individuation.

**(b) Convergence requires a fixed hypothesis space.** If the hypothesis space is open to expansion (Paper 3), the convergence guarantee breaks down. Adding new hypotheses resets the prior, and redistribution freedom means the "converged" posterior can be perturbed at any time.

**(c) Paper 1 showed sequential updating *widens* the catch-all gap.** Two agents who agree on everything except lambda diverge to a 75-percentage-point gap under sequential updating. The catch-all gap does not wash out; it grows. This is because the catch-all enters the denominator of every update, and the cumulative effect is exponential, not convergent.

**(d) Asymptotic convergence is irrelevant to finite agents.** Scientific reasoning happens with finite evidence in finite time. If the compound gap is 60% after all available evidence has been processed, the convergence guarantee (which requires infinite evidence under ideal conditions) provides no comfort.

### Verdict: Defense fails on multiple grounds. Convergence requires exactly the structural conditions (correct individuation, fixed hypothesis space, known catch-all) whose absence defines the three gaps.

---

## Defense 5: "Each gap is much smaller than 15% in realistic applications"

### Strongest Form
The paper sets each gap at ~15% to demonstrate compounding, but this is a straw-man parameter choice. In actual scientific practice, each gap is much smaller --- perhaps 2-3%. At 3% each, the compound gap is only 9.3% (vs. 9% additive). The multiplicative premium (0.3 percentage points) is negligible. The compounding theorem is correct but practically irrelevant.

### Analysis
**(a) Papers 1--3 established that individual gaps are NOT 2-3%.** Paper 1's Posterior Indeterminacy Theorem gives a 37-point spread (lambda ranging [0, 1]). Even restricting lambda to "reasonable" values [0.3, 0.7] gives a ~15-point spread. Paper 2's moderate cases (not the pathological n=50 case) give 15-45 point divergences. Paper 3 shows winner reversal, which is an effectively infinite indeterminacy in the ranking.

**(b) The sensitivity analysis addresses this directly.** We show compound/additive ratio as a function of individual gap size. The ratio is always >= 1 and increases monotonically. Even at 5% individual gaps, the compound is 15.8% vs. 15% additive --- and the *ratio* (1.053) is the same regardless of scale.

**(c) The burden is on the defender.** If the claim is that each gap is <3%, the defender must show this with concrete analysis --- which requires specifying the catch-all likelihood, the correct individuation, and the proper redistribution. But specifying these is exactly what the gaps prevent.

### Verdict: Defense fails because it underestimates individual gap sizes (contradicting Papers 1--3) and because establishing that gaps are small requires the very inputs that the gaps concern.

---

## Defense 6: "The paper double-counts --- the three gaps are really one gap"

### Strongest Form
The catch-all problem, evidence individuation, and prior redistribution are all manifestations of one underlying problem: model specification uncertainty. There is one source of indeterminacy (the agent's incomplete model of the world), and the paper artificially splits it into three "gaps" to make the compounding argument work. If properly analyzed as a single gap, the indeterminacy is no worse than what any one of the three papers already established.

### Analysis
**(a) The three gaps operate on different formal inputs.** The catch-all operates on lambda (a likelihood parameter). Evidence individuation operates on E (the identity of the conditioned-on event). Prior redistribution operates on the prior vector (p_1, ..., p_n, p_c). These are formally distinct inputs to Bayes' theorem. Varying one while holding the others fixed changes the posterior. This is not double-counting --- it's three degrees of freedom, not one.

**(b) They can be varied independently.** An agent can fix their evidence individuation and redistribution while varying lambda (this is the experiment in Paper 1). An agent can fix lambda and redistribution while varying individuation (this is the experiment in Paper 2). An agent can fix lambda and individuation while varying redistribution (this is the experiment in Paper 3). If they were "really one gap," you could not vary them independently.

**(c) The interactions prove they're distinct.** If the three gaps were one gap, there would be no cross-terms --- the "interaction" between a gap and itself is just the gap. The fact that catch-all sensitivity depends on individuation (Section 3.2.1) and redistribution (Section 3.2.2) proves they are distinct parameters that interact.

**(d) Paper 1 Section 5 already addresses this partially.** The catch-all problem, the priors problem, and language dependence were shown to be "one structural problem" in the sense of sharing a common root --- but they remain formally distinct parameters that contribute independently to posterior indeterminacy. The compounding theorem is precisely about this: distinct parameters from a common root that nevertheless compound multiplicatively.

### Verdict: Defense fails. The three gaps are formally distinct (different inputs, independently variable, non-zero cross-terms). The common structural root does not imply they are one degree of freedom.

---

## Summary Table

| Defense | Strength | Survives? | Treatment in paper |
|---------|----------|-----------|-------------------|
| D1: Correlated gaps reduce compounding | Strong | Partially | Acknowledge correlation can reduce practical compounding; show it can also increase it; note it concedes the structural point |
| D2: Domain expertise eliminates all gaps | Medium | No | Concedes framework incompleteness; experts disagree on all three gaps in practice |
| D3: Imprecise probabilities handle it | Strong (technical) | Partially (concedes structural point) | Engage respectfully; note it represents but doesn't solve the compounding; undermines action-guidance |
| D4: Convergence washes out gaps | Weak | No | Convergence requires exactly the conditions the gaps deny |
| D5: Individual gaps much smaller than 15% | Medium | No | Contradicts Papers 1--3; burden on defender to establish small gaps |
| D6: Three gaps are really one | Medium | No | Formally distinct inputs, independently variable, non-zero cross-terms |

## Implications for Paper Structure

- D1 (correlation) and D3 (imprecise probabilities) are the strongest defenses and need the most careful treatment.
- D1 requires us to be honest about the *practical* vs. *structural* distinction: the multiplicative bound is achievable but not always achieved. The paper should present both the worst-case bound and a "realistic correlation" analysis.
- D3 requires respectful engagement with imprecise probabilities as a partially successful response, while noting it concedes the structural critique.
- D4 and D5 are the most commonly deployed defenses in practice (by LessWrong rationalists especially), so they need clear, decisive rebuttals even though they are formally weaker.
