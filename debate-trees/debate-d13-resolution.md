---
title: "Resolution Debate: D13.1 and D13.5"
slug: d13-resolution
created: 2026-04-02
parent: 2026-04-02-catch-all-collapse-tree.md
parent_nodes: D13.1, D13.5
status: draft
scope: Adversarial continuation of the two remaining open sub-branches under D13 until one side has a decisive criticism with no adequate reply, or until the reply adequately addresses the criticism.
---

# Resolution Debate: D13.1 (Nuisance Parameters) and D13.5 (Intentional Incompleteness)

## Context

The parent tree ([2026-04-02-catch-all-collapse-tree.md](./2026-04-02-catch-all-collapse-tree.md)) identifies two open sub-debates under D13 as part of the root-resolving frontier:

1. **D13.1 vs R13.1a** --- Does likelihoodism's inability to handle nuisance parameters without Bayesian marginalization undermine the "simpler means" comparison?
2. **D13.5 vs R13.5a** --- Does likelihoodism's intentional incompleteness rig the comparison, or is honest incompleteness a virtue?

This document continues each branch, playing both sides, until resolution or decisive impasse.

---

## Branch 1: D13.1 (Nuisance Parameters) vs R13.1a

### Starting positions

**D13.1 (Bayesian attacker):** Likelihoodism cannot handle nuisance parameters without Bayesian marginalization. Composite hypotheses require integrating out nuisance parameters --- a Bayesian operation. If likelihoodism needs Bayesian help for this, it is not genuinely independent, and the "simpler means" comparison is invalid.

**R13.1a (Defender):** Marginalization works in closed-world settings (well-defined parameter spaces). The catch-all is not a nuisance parameter --- it is a structurally unknowable quantity. The Bayesian completions break precisely where they are needed most.

### Round 1: Bayesian counter-attack on R13.1a

- [D13.1a][D][open][inferred] The distinction between "nuisance parameter" and "structurally unknowable quantity" is not as clean as R13.1a claims. The argument depends on a sharp boundary between closed-world nuisance parameters (where marginalization works) and the open-world catch-all (where it does not). But in real scientific practice, the boundary is gradual, not sharp.

  Consider: in a cosmological model comparison, the "nuisance parameters" include the dark energy equation of state, the number of neutrino species, and instrumental calibration parameters. Some of these are well-constrained by independent data (closed-world-like). Others --- the dark energy equation of state at high redshift, say --- are barely constrained and depend on modeling assumptions that themselves might be wrong. At the extreme, a parameter whose prior is almost entirely driven by theoretical prejudice rather than data is functionally closer to the catch-all than to a well-determined nuisance parameter. There is a continuum from "well-defined nuisance parameter in a closed world" to "structurally unknowable catch-all quantity," and R13.1a draws a sharp line where reality offers a gradient.

  This matters for the "simpler means" comparison: if likelihoodism needs Bayesian marginalization for any nuisance parameter that is not perfectly well-constrained, and the degree of constraint shades continuously into the catch-all regime, then the domain where likelihoodism is self-sufficient shrinks to toy problems where all parameters are sharply identified.

### Round 2: Defense strengthens R13.1a

- [R13.1b][R][open][inferred] The continuum objection (D13.1a) conflates epistemic difficulty with structural inaccessibility. These are categorically different.

  A poorly constrained nuisance parameter (e.g., the dark energy equation of state at high redshift) is epistemically difficult: we lack data, and the prior does much of the work. But it is not structurally inaccessible. The parameter has a well-defined meaning within the model, a well-defined parameter space (typically a subset of the reals), and a well-defined likelihood function conditioned on any value of the parameter. New data (e.g., from future surveys) could in principle sharply constrain it. The prior is a placeholder for missing data, and the Bayesian apparatus works as designed: the prior reflects current ignorance, and the posterior improves with evidence.

  The catch-all is structurally different. It is not a parameter within any model. It is the weighted average of likelihoods across all unconceived theories. Its "parameter space" is the set of all theories not yet conceived --- a set whose cardinality, membership, and structure are unknowable in principle, not merely unknown in practice. No future data can constrain it, because constraining it requires knowing what theories you have not thought of.

  The distinction is: (a) a quantity that is hard to determine but exists within a well-specified mathematical framework versus (b) a quantity that cannot be determined because its very domain of definition is inaccessible. Nuisance parameters are type (a). The catch-all likelihood is type (b). The fact that there is a continuum of difficulty within type (a) does not blur the boundary with type (b), because the boundary is not about degree of difficulty --- it is about structural accessibility.

  Likelihoodism's reliance on Bayesian marginalization for type-(a) problems is a reliance on Bayesian *statistics* (computation within well-specified models), which the paper explicitly concedes works fine (Section 7.2). The paper's target is Bayesian *epistemology* --- the claim that Bayes' theorem provides rational belief guidance in open-world settings where the catch-all is present. Borrowing a computational technique from a framework is not the same as depending on that framework's epistemological claims.

### Round 3: Bayesian counter-attack

- [D13.1b][D][open][inferred] R13.1b concedes that likelihoodism borrows Bayesian marginalization for nuisance parameters and tries to contain the damage by distinguishing Bayesian "statistics" from Bayesian "epistemology." But this distinction is harder to maintain than it appears.

  Marginalization is not a mere computational technique. It embodies a substantive epistemic commitment: that uncertainty about a nuisance parameter should be handled by averaging over a probability distribution on that parameter, weighted by a prior. This is the core Bayesian idea --- representing uncertainty via probability distributions and averaging over them. A likelihoodist who marginalizes has adopted the central Bayesian epistemic move. The fact that the parameter space is "well-defined" does not change the nature of the operation; it changes only its reliability.

  If likelihoodism can borrow the Bayesian epistemic move of marginalization whenever the parameter space is well-defined, why can a Bayesian not say the same about the catch-all? "I apply Bayesian marginalization wherever the parameter space is well-enough defined, and I acknowledge that the catch-all is at the limit where this breaks down --- but the breakdown is a matter of degree, not a categorical failure." The defender wants to say likelihoodism can borrow Bayesian operations selectively while Bayesianism is condemned for trying to extend them. This is an asymmetric standard.

### Round 4: Defense reply

- [R13.1c][R][open][inferred] The asymmetry is real and justified by the logical structure of the respective claims.

  Likelihoodism's core claim is modest: "the likelihood ratio P(E|H1)/P(E|H2) measures the evidential support E provides for H1 over H2." This claim does not depend on marginalization. When a likelihoodist marginalizes to handle composite hypotheses, the resulting marginalized likelihood is used to compute a likelihood ratio --- the output is still a comparative evidential statement, not an absolute credence. The likelihoodist's use of marginalization is instrumentally borrowing a technique to compute a quantity (the marginal likelihood) that feeds into the likelihoodist's own output format (a ratio). The likelihoodist never claims that the marginalization-derived quantity is a rational degree of belief.

  Bayesian epistemology's core claim is ambitious: "Bayes' theorem, applied to a complete partition with priors, delivers rational degrees of belief." This claim requires marginalization to work correctly over the *entire* partition, including the catch-all. When marginalization breaks down for the catch-all, the core Bayesian claim fails --- not a peripheral technique, but the central promise.

  The asymmetry is: likelihoodism borrows a technique but does not stake its core claim on the technique working in every setting. Bayesian epistemology stakes its core claim on the technique working universally. When the technique fails in one domain (the catch-all), likelihoodism loses nothing central; Bayesian epistemology loses its distinctive promise. This is not an asymmetric standard applied from outside --- it is a consequence of the different ambitions of the two frameworks.

### Round 5: Bayesian final attempt

- [D13.1c][D][open][inferred] Even granting R13.1c's argument about asymmetric ambitions, the "simpler means" comparison at R2.3 is still misleading. The comparison claims that Bayesianism "adds nothing beyond likelihoodism" in open-world settings. But this is only true if one restricts attention to the open-world catch-all problem. In the vast middle ground --- composite hypotheses with imperfectly constrained nuisance parameters, where marginalization works but is not trivially justified --- Bayesianism provides genuine guidance that likelihoodism-without-marginalization does not. The R2.3 criterion asks about "epistemically actionable guidance not achievable by simpler means." In this middle ground, Bayesian marginalization IS epistemically actionable guidance not achievable by pure likelihoodism. The paper's conclusion should acknowledge this scope limitation.

### Round 6: Defense final reply

- [R13.1d][R][open][inferred] Acknowledged and already accommodated. The paper explicitly states (Section 7.2--7.3) that Bayesian methods work well in closed-world and near-closed-world settings, including those where nuisance parameters are handled by marginalization. The R2.3 criterion is applied specifically to the open-world epistemological claim --- it asks whether Bayesianism delivers additional actionable guidance *in the domain where it claims to be "the logic of science."* In well-defined model-comparison settings, Bayesianism delivers more than likelihoodism; the paper concedes this. In open-world settings where the catch-all is operative, the additional Bayesian apparatus (priors over the full partition, the catch-all likelihood, absolute posteriors) produces indeterminate outputs. The "simpler means" comparison is scoped to this domain. D13.1c's objection amounts to "Bayesianism works well in closed-world settings" --- which is not in dispute.

### Branch 1 Assessment

The debate has converged. Both sides agree on the following:

1. Likelihoodism cannot handle nuisance parameters without borrowing marginalization, which is a Bayesian-originated technique.
2. This borrowing is legitimate and does not make likelihoodism dependent on Bayesian *epistemology*, because the likelihoodist uses marginalization instrumentally within well-defined model spaces, not as a claim about rational belief in open-world settings.
3. The distinction between a nuisance parameter (well-defined parameter space, structurally accessible, constrainable by future data) and the catch-all (structurally inaccessible, not constrainable by future data) is categorical, not merely one of degree --- even though there is a continuum of *epistemic difficulty* within the nuisance-parameter category.
4. The "simpler means" comparison at R2.3 is scoped to open-world settings. In closed-world and near-closed-world settings, Bayesian marginalization genuinely adds value beyond pure likelihoodism, and the paper already concedes this.

**Resolution:** R13.1a is strengthened by the debate and adequately addresses D13.1. The nuisance parameter objection does not undermine the paper's core argument because: (i) the structural distinction between nuisance parameters and the catch-all is well-grounded, (ii) likelihoodism's instrumental borrowing of marginalization does not constitute dependence on Bayesian epistemology, and (iii) the "simpler means" comparison is explicitly scoped to the open-world domain where the catch-all operates.

D13.1 should be marked **resolved-incorrect**. R13.1a (as strengthened through R13.1b--R13.1d) should be marked **resolved-correct**.

---

## Branch 2: D13.5 (Intentional Incompleteness) vs R13.5a

### Starting positions

**D13.5 (Bayesian attacker):** Likelihoodism is intentionally incomplete (Royall restricts it to evidence, excluding belief and action). Using an incomplete framework as baseline rigs the comparison --- of course a framework that answers fewer questions looks "simpler."

**R13.5a (Defender):** The incompleteness is the point: likelihoodism is honest about what formal methods can deliver in open-world settings. Bayesianism's "completions" require inputs unavailable for the catch-all. Apparent completeness built on indeterminate inputs is worse than honest incompleteness.

### Round 1: Bayesian counter-attack on R13.5a

- [D13.5a][D][open][inferred] "Honest incompleteness" is not epistemology --- it is abdication. Scientists need to make decisions: fund this research program or that one, approve this drug or not, act on this climate model or not. An epistemological framework that can only say "the evidence favors H1 over H2 by a factor of 10, but I have nothing to say about what you should believe or do" is not a framework for science --- it is a framework for one narrow aspect of science (evidential assessment) that deliberately refuses to engage with the rest.

  The R13.5a reply claims that Bayesianism's completions "require inputs unavailable for the catch-all." But this overstates what is unavailable. Even in open-world settings, Bayesianism with imprecise priors can deliver interval-valued credences, robust decision recommendations (Gamma-maximin, maximality), and posterior predictive distributions that incorporate model uncertainty. These outputs are imprecise but not vacuous. A policy-maker facing a climate decision would rather have "the probability of catastrophic warming is between 15% and 45%, which under any decision rule recommends mitigation spending" than "the likelihood ratio is 10:1, figure out the rest yourself."

  The paper cannot use likelihoodism as the "simpler means" baseline and then excuse its inability to guide belief or action by calling that inability a virtue. A baseline framework must be capable of the same *type* of output to be a fair comparator. If the defense concedes that likelihoodism cannot guide belief or action, the "simpler means" comparison is not comparing like with like.

### Round 2: Defense strengthens R13.5a

- [R13.5b][R][open][inferred] D13.5a conflates two claims the paper carefully distinguishes.

  **Claim 1 (the paper's actual claim):** In open-world settings, the *formal epistemic outputs* of Bayesian epistemology (determinate posteriors, precise belief-revision norms) reduce to the same content as likelihoodism's outputs (relative evidential support among named hypotheses), because the distinctive Bayesian additions (absolute posteriors, catch-all credences) are rendered indeterminate by the unknowable catch-all likelihood.

  **Claim 2 (what D13.5a attributes to the paper):** Likelihoodism is a complete epistemology and should replace Bayesianism.

  The paper does not make Claim 2. Section 7.3 explicitly states: "We have not shown that any rival epistemology is free of difficulties." Section 7.4 discusses Critical Rationalism as a candidate for the additional structure needed beyond evidential assessment, not likelihoodism. Likelihoodism is used as a *diagnostic benchmark* --- a minimal framework whose outputs can be compared with Bayesianism's to identify what the Bayesian apparatus *distinctively adds*. If the distinctive additions are all indeterminate in open-world settings, then the Bayesian apparatus is epistemically idle in that domain, regardless of whether the benchmark itself is complete.

  The policy-maker example in D13.5a actually supports the defense: the interval "between 15% and 45%" sounds useful, but where do those bounds come from? From the catch-all likelihood range. The paper's Demonstration 1 shows the posterior for H1 ranging from 22% to 59% depending on the catch-all. The interval is not "imprecise but informative" --- it is "the artifact of an unknowable parameter, with bounds that shift depending on the range of catch-all values one considers." A policy-maker who is told "15% to 45%" without being told "and those bounds reflect arbitrary choices about an unknowable parameter" is being given apparent precision without actual epistemic content. The likelihoodist who says "the likelihood ratio is 10:1" is giving the policy-maker the genuine informational content (relative evidential support) without the illusory wrapping.

### Round 3: Bayesian counter-attack

- [D13.5b][D][open][inferred] R13.5b's "diagnostic benchmark" framing is clever but ultimately circular. The argument is:

  1. Use likelihoodism as a benchmark.
  2. Observe that Bayesianism's distinctive additions are indeterminate in open-world settings.
  3. Conclude that Bayesianism adds nothing beyond the benchmark.

  But step (1) already presupposes that likelihoodism's outputs are the right outputs to measure against. If one used a different benchmark --- say, imprecise Bayesianism, or a decision-theoretic framework --- the "distinctive additions" would look different, and the verdict might change.

  More precisely: the choice of benchmark determines what counts as "distinctive." Likelihoodism produces only likelihood ratios, so anything beyond likelihood ratios counts as a Bayesian "addition." If the benchmark were imprecise Bayesianism, the "distinctive addition" of precise Bayesianism would be only the precision --- and the catch-all problem would be diagnosed as a problem with precision specifically, not with the Bayesian framework as such. The paper's conclusion depends on the benchmark choice, making it less robust than claimed.

### Round 4: Defense reply

- [R13.5c][R][open][inferred] The benchmark choice is not arbitrary; it is principled. The paper's question is: "What does Bayesian epistemology distinctively add to scientific reasoning in open-world settings?" To answer this, one needs a comparison point. The comparison point should be the *minimal* framework that delivers the outputs all frameworks agree on. Likelihoodism is this minimal framework: it delivers likelihood ratios, which are the one output that survives the catch-all problem (Corollary 4 shows named-hypothesis ratios are invariant under changes to the catch-all likelihood).

  If one used imprecise Bayesianism as the benchmark, the question would become: "What does precise Bayesianism add beyond imprecise Bayesianism?" This is a less interesting question, because imprecise Bayesianism is itself a retreat from Bayesian epistemology's core promises. The paper's question is about the *program* of Bayesian epistemology --- the claim that Bayes' theorem provides "the logic of science" --- not about one specific variant. The minimal benchmark (likelihoodism) is the right one because it isolates the *maximum possible* distinctive contribution of the Bayesian apparatus.

  Furthermore, the benchmark choice does not affect the paper's central finding: the catch-all likelihood is unknowable, and any framework that requires it as input produces indeterminate outputs in open-world settings. This finding holds regardless of whether likelihoodism, imprecise Bayesianism, or Critical Rationalism is the comparison point. The benchmark merely helps illustrate what is lost; the structural finding is independent of the benchmark.

### Round 5: Bayesian final attempt

- [D13.5c][D][open][inferred] Conceding R13.5c's point about the structural finding, one final objection remains: even as a diagnostic benchmark, likelihoodism's intentional incompleteness makes the comparison misleading to the reader. When the paper says "Bayesianism adds nothing beyond likelihoodism in open-world settings," a natural reading is "likelihoodism suffices for scientific reasoning in open-world settings." But it does not --- as Royall, Sober, and even the paper's own Section 7.4 acknowledge. The paper should be more explicit that the comparison is diagnostic, not prescriptive, and that the question of what fills the gap left by both frameworks (in the domains of belief and action) is an open problem addressed tentatively in Section 7.4 but not resolved.

### Round 6: Defense final reply

- [R13.5d][R][open][inferred] Agreed. This is a presentation concern, not a substantive objection. The paper should (and largely does, in Sections 7.3--7.4) make clear that:

  (a) The comparison to likelihoodism is diagnostic: it identifies the *floor* of what open-world reasoning delivers, not a *ceiling* of what scientists need.
  (b) Likelihoodism is not proposed as a complete replacement for Bayesian epistemology.
  (c) The gap between likelihoodism's outputs and what science requires is real and is an open problem for all frameworks, not just Bayesianism.
  (d) The paper's point is that Bayesianism does not fill this gap in open-world settings, despite claiming to --- not that the gap does not exist.

  If D13.5c's concern is that the paper's phrasing could be clearer on this point, that is a valid editorial note, not a substantive criticism of the argument. The argument stands: likelihoodism's intentional incompleteness does not rig the comparison, because the comparison is diagnostic (what does Bayesianism distinctively add?) rather than prescriptive (what framework should scientists adopt?).

### Branch 2 Assessment

The debate has converged. Both sides agree on:

1. Likelihoodism is intentionally incomplete: it addresses evidence but not belief or action.
2. This incompleteness does not rig the comparison, because the comparison is diagnostic: it asks what Bayesianism *distinctively adds* in open-world settings, using the minimal surviving output (likelihood ratios) as the baseline.
3. The paper does not claim likelihoodism is a complete replacement for Bayesian epistemology.
4. The gap between likelihoodism's outputs and what science requires is real and is an open problem for all frameworks.
5. Bayesianism's "completions" (absolute posteriors, precise belief revision, decision-theoretic outputs) are rendered indeterminate by the catch-all in open-world settings, so they do not successfully fill the gap.
6. The paper should be (and largely is) explicit that the likelihoodism comparison is diagnostic, not prescriptive.

**Resolution:** R13.5a is strengthened by the debate and adequately addresses D13.5. The intentional-incompleteness objection does not undermine the paper's argument because: (i) the comparison is diagnostic, not prescriptive, (ii) likelihoodism is used as a minimal benchmark to identify distinctive Bayesian contributions, not as a proposed replacement, (iii) the gap between likelihood ratios and what science needs is acknowledged as an open problem for all frameworks, and (iv) Bayesianism's attempts to fill that gap are indeterminate in precisely the open-world settings where they are most needed.

D13.5 should be marked **resolved-incorrect**. R13.5a (as strengthened through R13.5b--R13.5d) should be marked **resolved-correct**.

---

## Proposed Tree Updates

The following updates are proposed for [2026-04-02-catch-all-collapse-tree.md](./2026-04-02-catch-all-collapse-tree.md).

### Node status changes

```
D13.1: open -> resolved-incorrect
R13.1a: open -> resolved-correct
D13.5: open -> resolved-incorrect
R13.5a: open -> resolved-correct
```

### New nodes under D13.1 / R13.1a

```
- [D13.1][D][resolved-incorrect][inferred] Likelihoodism cannot handle nuisance parameters without Bayesian marginalization. Composite hypotheses require integrating out nuisance parameters — a Bayesian operation.
  - [R13.1a][R][resolved-correct][inferred] Marginalization works in closed-world settings (well-defined parameter spaces). The catch-all is not a nuisance parameter — it's a structurally unknowable quantity. The Bayesian completions break precisely where they're needed most.
    - [D13.1a][D][resolved-incorrect][inferred] The nuisance-parameter/catch-all distinction is not sharp — there is a continuum of epistemic difficulty from well-constrained parameters to the structurally unknowable catch-all.
      - [R13.1b][R][resolved-correct][inferred] The distinction is between structural accessibility (a parameter with a well-defined space, likelihood function, and constrainability by future data) and structural inaccessibility (the catch-all, whose domain of definition is unknowable). This is categorical, not a matter of degree, even though there is a continuum of difficulty within structurally accessible parameters.
        - [D13.1b][D][resolved-incorrect][inferred] A likelihoodist who marginalizes has adopted the core Bayesian epistemic move (averaging over a probability distribution weighted by a prior). This makes likelihoodism dependent on Bayesian epistemology, not just Bayesian statistics.
          - [R13.1c][R][resolved-correct][inferred] The asymmetry is in the claims: likelihoodism borrows marginalization instrumentally to compute likelihood ratios within well-defined models, without staking its core claim on the technique working universally. Bayesian epistemology stakes its core claim on the technique working universally. When the technique fails for the catch-all, likelihoodism loses nothing central; Bayesian epistemology loses its distinctive promise.
            - [D13.1c][D][resolved-incorrect][inferred] The "simpler means" comparison is still misleading: in the middle ground of imperfectly constrained nuisance parameters, Bayesian marginalization genuinely adds value beyond pure likelihoodism.
              - [R13.1d][R][resolved-correct][inferred] Agreed and already accommodated: the paper concedes Bayesian methods work well in closed-world and near-closed-world settings (Section 7.2–7.3). The "simpler means" comparison at R2.3 is scoped to open-world settings where the catch-all is operative.
```

### New nodes under D13.5 / R13.5a

```
- [D13.5][D][resolved-incorrect][inferred] Likelihoodism is intentionally incomplete (Royall restricts it to evidence, excluding belief and action). Using an incomplete framework as baseline rigs the comparison.
  - [R13.5a][R][resolved-correct][inferred] The incompleteness is the point: likelihoodism is honest about what formal methods can deliver in open-world settings. Bayesianism's "completions" require inputs unavailable for the catch-all. Apparent completeness built on indeterminate inputs is worse than honest incompleteness.
    - [D13.5a][D][resolved-incorrect][inferred] "Honest incompleteness" is abdication, not epistemology. Scientists need to make decisions. Even imprecise Bayesian outputs (interval credences, robust decision rules) are more useful than a framework that refuses to guide belief or action.
      - [R13.5b][R][resolved-correct][inferred] The paper does not claim likelihoodism is a complete epistemology or should replace Bayesianism. Likelihoodism is a diagnostic benchmark: it identifies the minimum output surviving the catch-all (likelihood ratios). The Bayesian "additions" (absolute posteriors, catch-all credences) are indeterminate in open-world settings — the interval bounds are artifacts of an unknowable parameter, not genuinely informative constraints.
        - [D13.5b][D][resolved-incorrect][inferred] The "diagnostic benchmark" framing is circular: the choice of likelihoodism as benchmark determines what counts as a "distinctive addition." A different benchmark (e.g., imprecise Bayesianism) would yield a different verdict.
          - [R13.5c][R][resolved-correct][inferred] The benchmark choice is principled: the minimum framework delivering the outputs all frameworks agree on (likelihood ratios, which survive the catch-all per Corollary 4). The structural finding — that the catch-all likelihood is unknowable and any framework requiring it produces indeterminate outputs — holds regardless of the benchmark.
            - [D13.5c][D][resolved-incorrect][inferred] Even as a diagnostic benchmark, the comparison is misleading if readers take "adds nothing beyond likelihoodism" as "likelihoodism suffices." The paper should be explicit that the comparison is diagnostic, not prescriptive.
              - [R13.5d][R][resolved-correct][inferred] Agreed as a presentation concern, not a substantive objection. The paper already does this in Sections 7.3–7.4. The argument stands: the comparison is diagnostic, likelihoodism is not a proposed replacement, and the gap between likelihood ratios and what science needs is an open problem for all frameworks.
```

### Updated Root-Resolving Frontier

With D13.1 and D13.5 resolved, the remaining open sub-debates under D13/D14 are:

- [D14.1] vs [R14.1a]: Is over-promising the same as failing? (R14.1a argues yes — the gap between promise and delivery is the specific failure.)
- [D14.4] vs [R14.4a]: Same question restated. (R14.4a agrees the language should be "over-promises" and argues this IS failure as an epistemology.)

### Updated Change Log entry

```
- 2026-04-02: Adversarial debate on D13.1 and D13.5. Both resolved in favor of the defense:
  D13.1 (nuisance parameters): the structural distinction between nuisance parameters (structurally accessible, well-defined parameter space) and the catch-all (structurally inaccessible, unknowable domain) is categorical; likelihoodism's instrumental borrowing of marginalization does not constitute dependence on Bayesian epistemology; the "simpler means" comparison is scoped to open-world settings.
  D13.5 (intentional incompleteness): the likelihoodism comparison is diagnostic (identifying what Bayesianism distinctively adds), not prescriptive (recommending likelihoodism as a replacement); the gap between likelihood ratios and what science needs is acknowledged as an open problem for all frameworks; Bayesianism's completions are indeterminate in open-world settings.
```

---

## Sources

- Parent tree: [2026-04-02-catch-all-collapse-tree.md](./2026-04-02-catch-all-collapse-tree.md)
- Attack context: [debate-d13-d14-attack.md](./debate-d13-d14-attack.md)
- Defense context: [debate-d13-d14-defend.md](./debate-d13-d14-defend.md)
- Paper sections: [02-trilemma.md](../paper/02-trilemma.md), [04-failed-defenses.md](../paper/04-failed-defenses.md), [07-conclusion.md](../paper/07-conclusion.md)
- Royall, R. (1997). *Statistical Evidence: A Likelihood Paradigm*. Chapman and Hall.
- Sober, E. (2008). *Evidence and Evolution: The Logic Behind the Science*. Cambridge University Press.

## Change Log

- 2026-04-02: Created with adversarial debate on D13.1 and D13.5, both resolved in favor of the defense.
