# Bayesianism vs. Actual Scientific Practice: Structural Mismatches

## Research Report

**Date:** 2026-04-03
**Status:** Initial research survey
**Related to:** future paper on structural mismatches between Bayesian epistemology and scientific inference

---

## 1. Theory Change, Revolution, and the Fixed-Space Problem

### The Core Issue

Bayesian conditionalization presupposes a fixed hypothesis space. All probabilities are defined over a sigma-algebra that must be specified *before* any updating occurs. Scientific revolutions, by contrast, involve changes to the hypothesis space itself: new concepts are introduced, old concepts change meaning, and the very language of inquiry shifts. This is not merely an implementation difficulty; it is a structural limitation.

Earman (1992, ch. 7) distinguishes "weak revolutions" (a previously unarticulated theory within the existing possibility space is made explicit) from "strong revolutions" (a genuinely new conceptual possibility is introduced). Standard Bayesian conditionalization can handle the former -- the new theory was always "there" in the catch-all -- but not the latter. Earman's own assessment is that paradigm shift "is not governed by conditionalization and so is, strictly speaking, a non-Bayesian process" (Earman 1992, p. 196).

### Open-Minded Bayesianism

Wenmackers & Romeijn (2016) propose "open-minded Bayesianism," which introduces a *second* update rule (beyond conditionalization) to handle the birth of new hypotheses. When a new theory arrives, probability mass is "shaved off" the catch-all and redistributed. This requires conserving probability ratios among old hypotheses.

**Critical assessment:** This is precisely the kind of patch that our existing work targets. The catch-all collapse paper shows that P(E|H_c) is indeterminate; the winner-reversal paper shows that redistribution is arbitrary and can reverse rankings. Wenmackers & Romeijn's framework *requires* a principled way to decompose the catch-all, but they do not solve the decomposition problem -- they assume it can be done. Their "ratio conservation" rule is itself an additional axiom with no Bayesian justification; it is smuggled in from outside the framework.

### Incommensurability

The deeper problem is Kuhnian incommensurability. When "mass" in Newtonian mechanics and "mass" in relativistic mechanics refer to different quantities, the Bayesian cannot straightforwardly assign posterior probabilities that compare the two theories, because the propositions they express do not live in the same algebra. Recent work (see the SEP entry on incommensurability, updated 2025) explores "taxonomic incommensurability" where some propositions expressible in one framework are inexpressible in another. To capture this formally, researchers depart from standard Bayesianism by assuming credence functions defined over *partially overlapping* algebras -- but this is no longer Bayesian updating in any standard sense.

**Key sources:**
- Earman, J. (1992). *Bayes or Bust? A Critical Account of Bayesian Confirmation Theory.* MIT Press, ch. 7. [Available: http://fitelson.org/confirmation/earman_bayes_or_bust.pdf]
- Wenmackers, S. & Romeijn, J.-W. (2016). "New Theory about Old Evidence: A Framework for Open-Minded Bayesianism." *Synthese* 193(4): 1225-1250. DOI: 10.1007/s11229-014-0632-x
- Henderson, L., Goodman, N.D., Tenenbaum, J.B. & Woodward, J.F. (2010). "The Structure and Dynamics of Scientific Theories: A Hierarchical Bayesian Perspective." *Philosophy of Science* 77: 172-200. DOI: 10.1086/651320
- SEP entry on Incommensurability (Spring 2025 edition): https://plato.stanford.edu/archives/spr2025/entries/incommensurability/

---

## 2. Inference to the Best Explanation (IBE) vs. Bayesianism

### The Debate

Three positions exist on the IBE-Bayesianism relationship:

1. **Incompatibilism** (van Fraassen 1989): IBE and Bayesianism have incompatible updating rules. Any probabilistic version of IBE that "boosts" explanatory hypotheses beyond what conditionalization delivers violates Dutch Book arguments.

2. **Constraint-based compatibilism** (Lipton 2004, Weisberg 2009): Explanatory considerations constrain the assignment of priors and likelihoods, serving as heuristics that guide the Bayesian. IBE fills in where Bayesianism is "silent" (hypothesis generation, prior assignment).

3. **Emergent compatibilism** (Henderson 2014): Under "natural" priors, Bayesian conditionalization *automatically* favors explanatory hypotheses. IBE emerges from Bayesian updating rather than constraining it. Henderson shows this for the Copernicus-Ptolemy case: the Copernican theory has higher marginal likelihood because its core claims explain phenomena without relying heavily on auxiliary hypotheses, which means a spread-out prior penalizes the Ptolemaic theory's extra free parameters.

### What Henderson Actually Shows (and Doesn't)

Henderson's "emergent compatibilism" is the most sophisticated recent account. She argues convincingly that for general theories (not just simple point hypotheses), the Bayesian likelihood can reflect explanatory virtue: theories that explain more from their core claims, with less reliance on auxiliaries, naturally get higher marginal likelihoods when priors are spread uniformly.

**Critical assessment:** Henderson's argument works only given "natural" priors -- but what counts as "natural" is doing all the explanatory work. The choice to spread priors uniformly over the parameter space of each theory is itself an explanatory judgment (simpler theories have smaller parameter spaces and thus get less diluted). Henderson acknowledges this is not a complete vindication: "to vindicate the normative status of IBE, we would need to be able to justify fully the choice of the 'natural' prior" (Henderson 2014, p. 711). This is precisely the gap our catch-all and evidence-individuation results exploit.

### Douven's Simulation Results

Igor Douven (2013, 2017, and ongoing work) has used computer simulations to compare IBE-style updating with standard Bayesian conditionalization. His results show that an "explanationist" updating rule (EXPL) that gives a bonus to the best explanation can outperform strict Bayesian updating on accuracy measures (Brier score, log score) in certain settings. This is a striking result: it means that *even by Bayesians' own accuracy-based standards*, IBE can do better than conditionalization.

**Critical assessment for us:** Douven's results are provocative but require care. The settings where EXPL outperforms Bayes are typically those with small samples and many hypotheses -- exactly the settings where prior choice matters most and where our catch-all/redistribution results bite hardest. This could be a natural ally for our project.

### Schupbach's Formal Measure of Explanatory Power

Schupbach & Sprenger (2011) identified seven adequacy conditions for a measure of explanatory power and proved that exactly one measure satisfies all of them. Schupbach (2017, 2023) has argued that this measure is already implicit in Bayesian probabilities, supporting a version of emergent compatibilism. But importantly, the measure depends on having well-defined likelihoods -- which loops back to our catch-all problem.

**Key sources:**
- Henderson, L. (2014). "Bayesianism and Inference to the Best Explanation." *BJPS* 65(4): 687-715. DOI: 10.1093/bjps/axt020
- van Fraassen, B.C. (1989). *Laws and Symmetry.* Oxford University Press, ch. 7.
- Douven, I. (2013). "Inference to the Best Explanation, Dutch Books, and Inaccuracy Minimisation." *Philosophical Quarterly* 63: 428-444.
- Schupbach, J. (2017). "Inference to the Best Explanation, Cleaned Up and Made Respectable." In K. McCain & T. Poston (eds.), *Best Explanations*, OUP. [Available: https://jonahschupbach.com/documents/IBE.pdf]
- Schupbach, J. (2023). "On the Logical Structure of Best Explanations." *Philosophy of Science* 90. <!-- CITATION_NEEDED: exact pages -->

---

## 3. Simplicity and Theoretical Virtues

### The Bayesian Reduction Claim

The standard Bayesian response to the role of simplicity is that it can be encoded in priors: simpler hypotheses get higher prior probability. This can be formalized via Solomonoff induction (shorter programs get higher prior), BIC (Bayesian Information Criterion penalizes parameters), or Minimum Description Length (Grunwald 2007).

### Kelly's Ockham Efficiency Results

Kevin Kelly (CMU) has developed the most compelling argument that simplicity is *not* reducible to prior probability. His "Ockham efficiency" framework shows that among convergent methods (methods that eventually reach the truth), those that minimize *mind changes* before convergence are exactly those that prefer simpler theories. This is a topological/computational result about the *shape of the problem*, not about prior probabilities.

Kelly's key insight: Bayesians have tried to justify Ockham's razor through priors, but this is circular -- it amounts to "simpler theories are more likely because we assigned them higher probability." Kelly shows instead that simplicity preference is justified by *efficiency of inquiry*: it gets you to the truth with fewer reversals of opinion, regardless of what the truth turns out to be. This is a non-probabilistic, topological justification that Bayesianism cannot replicate.

**Critical assessment for us:** Kelly's work is highly relevant. It shows a concrete case where a virtue of scientific reasoning (parsimony) has a rigorous justification that is *not* Bayesian and *cannot be made Bayesian without loss*. The Bayesian encoding of simplicity through priors conflates two different things: how probable a theory is versus how efficient it is to pursue that theory as a conjecture.

Sprenger & Hartmann (2019, ch. 10) address simplicity and model selection, but they ultimately concede that Bayesian model selection techniques (BIC, MML) operate in a "philosophically eclectic, instrumental fashion more tuned to practical applications than to philosophical foundations" and "cannot justify a particular appropriate weight of simplicity in model selection." This is a significant concession from Bayesianism's most thorough recent defenders.

**Key sources:**
- Kelly, K.T. (1996). *The Logic of Reliable Inquiry.* Oxford University Press.
- Kelly, K.T. (2010). "Simplicity, Truth, and Probability." In P. Bandyopadhyay & M. Forster (eds.), *Handbook on the Philosophy of Statistics*, pp. 983-1024. Elsevier. [Available: https://philpapers.org/rec/KELSTA-7]
- Sprenger, J. & Hartmann, S. (2019). *Bayesian Philosophy of Science.* Oxford University Press, ch. 10.
- Grunwald, P.D. (2007). *The Minimum Description Length Principle.* MIT Press.

---

## 4. Model Checking and Model Criticism: The Non-Bayesian Step

### Gelman & Shalizi's Central Argument

This is the strongest existing critique along the lines we are pursuing. Gelman & Shalizi (2013) argue that:

1. The most successful Bayesian statistical practice is better understood as *hypothetico-deductive* than as inductive.
2. Crucial aspects of Bayesian practice -- model checking, model revision, model expansion -- fall *outside the scope of Bayesian confirmation theory.*
3. The prior is not a representation of subjective belief but a *testable assumption* of the model, functioning more like a regularization device.
4. Model checking via posterior predictive checks operates by the logic of *falsification* (if the model's implications are violated, revise the model), not by the logic of *conditionalization* (update probabilities within a fixed model).

Their key quote: "In our view, the account of the last paragraph is crucially mistaken. The data-analysis process -- Bayesian or otherwise -- does not end with calculating parameter estimates or posterior distributions. Rather, the model can then be *checked*, by comparing the implications of the fitted model to the empirical evidence." (Gelman & Shalizi 2013, p. 12/p. 10 of preprint)

### The Structural Gap

The formal point is this: Bayesian conditionalization is an *intra-model* operation. It tells you how to update beliefs *within* a given model. But model checking is an *extra-model* operation: it asks whether the model itself is adequate. These are logically distinct activities:

- **Intra-model:** Given model M with parameters theta, what is P(theta|data)?
- **Extra-model:** Is model M any good? Should we replace it with M'?

Bayesian confirmation theory provides a complete answer to the first question but is structurally silent on the second. The standard Bayesian response -- "just put a prior over models and compute P(M|data)" -- fails for exactly the reasons our existing papers identify: the "space of all models" has no principled prior, the catch-all absorbs all unconceived models, and adding new models can reverse the ranking of old ones.

### Connection to Mayo's Error Statistics

Mayo (1996, 2018) provides a complementary critique from the frequentist side. Her "severe testing" framework holds that a hypothesis is well-supported only if it has passed a test that had a high probability of detecting the error, were the error present. This is fundamentally about the *properties of the testing procedure*, not about the posterior probability of the hypothesis. Mayo argues that Bayesianism cannot account for why certain tests are better than others -- severity is not a Bayesian concept.

**Critical assessment for us:** The Gelman-Shalizi argument is the strongest existing version of the "structural mismatch" critique, and it comes from practicing Bayesian statisticians. Their point that model checking is non-Bayesian is essentially correct and under-appreciated. However, they don't formalize the impossibility -- they argue by example and analogy. A formal theorem showing that model criticism *cannot* be reduced to Bayesian updating would be a significant contribution.

**Key sources:**
- Gelman, A. & Shalizi, C.R. (2013). "Philosophy and the Practice of Bayesian Statistics." *Br J Math Stat Psychol* 66: 8-38. DOI: 10.1111/j.2044-8317.2011.02037.x [Preprint: http://www.stat.columbia.edu/~gelman/research/published/philosophy.pdf]
- Mayo, D.G. (2018). *Statistical Inference as Severe Testing: How to Get Beyond the Statistics Wars.* Cambridge University Press.
- Mayo, D.G. (1996). *Error and the Growth of Experimental Knowledge.* University of Chicago Press.
- Box, G.E.P. (1980). "Sampling and Bayes' Inference in Scientific Modelling and Robustness." *JRSS-A* 143: 383-430.

---

## 5. Experiment Design and Evidence Seeking

### The Gap

Bayesianism is a theory of *how to update on evidence you already have*, not a theory of *which evidence to seek*. Bayesian experimental design does exist (Lindley 1956; Chaloner & Verducci 1995; recent review: Rainforth et al. 2023), and it works by maximizing expected information gain (reduction in Shannon entropy of the posterior). But this faces several issues:

1. **It presupposes the model:** Bayesian optimal design maximizes expected information gain *relative to the current model*. If the model is misspecified (as it always is in practice), the "optimal" experiment may be uninformative about what actually matters.

2. **It cannot discover model inadequacy:** The experiments that reveal a model is wrong are often *not* the ones that are optimal for discriminating between the model's own hypotheses. Gelman's statistical practice examples (the redistricting case) show that the most important discoveries came from *checking* the model, not from optimizing within it.

3. **Computational intractability in realistic cases:** The computational cost required to run the myopic (one-step-ahead) strategy severely limits applicability, as computing the posterior at each stage is expensive and maximizing expected information gain requires Monte Carlo integration over the joint observation and parameter space.

**Critical assessment:** This is a real limitation but perhaps less central for our paper than the model-checking gap. The Bayesian can plausibly respond that experiment design is a decision-theoretic problem that Bayesian decision theory handles in principle, even if computation is hard. The deeper issue is that the *goals* of experiment design in practice (finding model failures, discovering unexpected phenomena) are not well captured by maximizing expected information gain within a fixed model.

---

## 6. Norton's Material Theory of Induction

John Norton (2003, 2021) argues that there are no universal inductive inference schemas -- all inductive inference is *local*, grounded in domain-specific material facts rather than formal rules. This is a direct challenge to Bayesianism as a universal epistemology.

Norton's critique is that Bayesianism cannot adequately handle states of *ignorance* -- situations where we lack background knowledge to set priors. The material theory allows different formal models of belief (intervals, ranking functions, etc.) adapted to different inferential contexts, rather than insisting on a single probabilistic framework.

**Critical assessment:** Norton's work is philosophically powerful but somewhat orthogonal to our project's formal/constructive approach. We could cite it as a broader framework that our specific results support, but his arguments are more at the meta-level than at the level of proving specific impossibility results.

**Key sources:**
- Norton, J.D. (2003). "A Material Theory of Induction." *Philosophy of Science* 70: 647-670. DOI: 10.1086/378858
- Norton, J.D. (2021). *The Material Theory of Induction.* University of Calgary Press. [Available: https://press.ucalgary.ca/books/9781773852539/]

---

## 7. Shalizi's Misspecification Results

Shalizi (2009) proves formal results about Bayesian updating under model misspecification. When none of the hypotheses in the model is true (the generic real-world case), the posterior concentrates on the hypothesis that minimizes KL-divergence to the truth. But:

- This "closest" hypothesis may not be close to the truth in scientifically relevant ways.
- The posterior may not concentrate at all (oscillating between multiple minima).
- The convergence says nothing about what scientists care about: whether the model's parameters have meaningful interpretations.

Gelman & Shalizi (2013, pp. 16-17) summarize: "what Bayesian updating does when the model is false (i.e., in reality, always) is to try to concentrate the posterior on the best attainable approximations to the distribution of the data, 'best' being measured by likelihood. But depending on *how* the model is misspecified, and how theta represents the parameters of scientific interest, the impact of misspecification on inferring the latter can range from non-existent to profound."

**Key source:**
- Shalizi, C.R. (2009). "Dynamics of Bayesian Updating with Dependent Data and Misspecified Models." *Electronic Journal of Statistics* 3: 1039-1074. DOI: 10.1214/09-EJS485 [Available: https://arxiv.org/abs/0901.1342]

---

## Assessment: What Is Novel for Us?

### What is already well covered in the literature

- The IBE-Bayesianism debate has been thoroughly explored (van Fraassen, Lipton, Okasha, Henderson, Douven, Schupbach). Adding another voice here requires a genuinely new angle.
- The model checking point is well made by Gelman & Shalizi (2013), though not formalized as an impossibility.
- Kelly's simplicity results are well established.

### Where there is genuine novelty available

1. **Formalizing the model-checking impossibility.** No one has proved a theorem of the form: "No operation definable within Bayesian conditionalization can serve as model criticism in sense X." Gelman & Shalizi argue by example; we could prove it. The key insight: model criticism requires comparing the model's predictions to data using a *test statistic* chosen for its ability to detect specific failures. The choice of test statistic is not derivable from the model itself -- it requires external knowledge of what *could go wrong*. This could be formalized as: the set of "informative" test statistics for model M is not determinable from M's own posterior.

2. **Connecting our three existing results to the model-checking gap.** Our catch-all collapse, evidence individuation, and winner reversal results can all be reframed as instances of the model-checking problem: they show that the Bayesian framework has *internal* structural deficits that cannot be detected or repaired from within. The catch-all has no principled likelihood (so model comparison fails); evidence individuation is arbitrary (so the data that check the model are indeterminate); hypothesis addition reverses winners (so the model space is unstable). These are all cases where the framework fails to provide the resources needed for self-correction.

3. **A unified "No Self-Repair Theorem."** Conjecture: A Bayesian agent operating strictly within the rules of Bayesian confirmation theory (conditionalization, coherence) cannot detect or correct the following kinds of errors in its own framework: (a) misspecification of the hypothesis space, (b) misidentification of evidence granularity, (c) sensitivity to hypothesis space composition. This would unify our three existing papers and the model-checking critique into a single impossibility result.

---

## Concrete Paper Proposal: "The Self-Repair Problem for Bayesian Epistemology"

### Thesis

Bayesian confirmation theory lacks the internal resources to diagnose and correct its own structural assumptions. We prove that three operations essential to scientific practice -- *model criticism*, *evidence re-individuation*, and *hypothesis space revision* -- cannot be performed by a Bayesian agent using only the tools of conditionalization and coherence. Scientific practice requires stepping *outside* the Bayesian framework at structurally essential points, and these external steps are not eliminable even in principle.

### Structure

1. **Introduction:** The "Bayesian agent" idealization vs. actual scientific practice. Not the familiar "scientists don't compute posteriors" complaint, but a structural claim about what conditionalization *can* and *cannot* do.

2. **The Model-Checking Gap (new contribution):** Formalize Gelman & Shalizi's insight. Define "model criticism" as: given data D and model M, determine whether M is adequate for purpose P. Prove that this operation requires information not contained in P(theta|D,M) -- specifically, it requires a *discrepancy measure* T that is not derivable from M. The Bayesian response "just put a prior over discrepancy measures" leads to infinite regress (who checks *that* model?).

3. **The Catch-All Connection:** The model M always implicitly contains a catch-all "none of the above" hypothesis. Our existing catch-all collapse result shows P(E|H_c) is indeterminate. This means model comparison (even within the Bayesian framework) is indeterminate whenever the catch-all is relevant -- which is always, in practice.

4. **The Evidence Re-Individuation Problem:** When model checking reveals a problem, the scientist often needs to *re-describe* the evidence (finer grain, different features, new variables). Our evidence individuation result shows this redescription changes the posteriors. The Bayesian framework has no principled way to determine the "right" grain of evidence from within.

5. **The Hypothesis Space Revision Problem:** When model checking suggests the current space is wrong, new hypotheses must be introduced. Our winner-reversal result shows this is not innocuous -- it can reverse the ranking of existing hypotheses, with no principled redistribution rule.

6. **The No-Self-Repair Theorem:** Unified result showing that (2)-(5) are not isolated problems but manifestations of a single structural limitation: Bayesian conditionalization is a map *within* a fixed structure (sigma-algebra, hypothesis space, evidence description), and has no resources for operations *on* that structure. All three essential self-repair operations (model criticism, evidence re-individuation, hypothesis space revision) require stepping outside.

7. **Relation to Existing Critiques:** Position our result relative to Gelman & Shalizi, Mayo, Kelly, and Norton. Our contribution is the formal unification and the specific impossibility results.

### Estimated Novelty and Difficulty

- The model-checking impossibility (Section 2) is moderately novel -- the insight exists in Gelman & Shalizi but the formalization would be new.
- The unified theorem (Section 6) is genuinely novel if we can pull it off. The difficulty is making it rigorous without being trivial.
- The connection to our existing three papers (Sections 3-5) is the main value-add: showing that catch-all collapse, evidence individuation, and winner reversal are all instances of the self-repair problem.

### Risk Assessment

The main risk is that the impossibility result may be too easy (trivially true given how we define terms) or too hard (requiring formalisms we can't complete). The sweet spot is a result that is: (a) surprising to Bayesians, (b) clearly stated, and (c) connected to real scientific practice.

---

## Summary of Key Authors and Recent Work

| Author(s) | Key Contribution | Year | Relevance |
|-----------|-----------------|------|-----------|
| Gelman & Shalizi | Model checking is non-Bayesian; Bayesian practice is hypothetico-deductive | 2013 | Central -- our paper formalizes their key insight |
| Henderson | Emergent compatibilism for IBE; Bayesian likelihood reflects explanatory virtue | 2014 | Shows limits of "IBE reduces to Bayes" -- requires "natural" priors |
| Douven | IBE updating can outperform Bayesian conditionalization in simulations | 2013-2023 | Supports our claim that strict Bayesianism is insufficient |
| Kelly | Ockham efficiency: simplicity justified by convergence speed, not priors | 1996-2010 | Shows simplicity is irreducibly non-Bayesian |
| Sprenger & Hartmann | Comprehensive Bayesian philosophy of science; concede limits on simplicity | 2019 | Useful as the strongest Bayesian position to argue against |
| Mayo | Error statistics and severe testing as non-Bayesian foundations | 1996-2018 | Complementary critique from the frequentist side |
| Wenmackers & Romeijn | Open-minded Bayesianism with second update rule for new theories | 2016 | Shows theory change requires non-Bayesian additions |
| Norton | Material theory of induction: all inductive inference is local | 2003-2021 | Broader anti-formalist framework compatible with our results |
| Shalizi | Formal results on Bayesian updating under misspecification | 2009 | Technical foundation for the model-checking critique |
| Schupbach | Formal measure of explanatory power within Bayesian framework | 2011-2023 | Shows what Bayesianism *can* capture re: explanation |

---

## Next Steps

1. **Read Kelly (2010) in detail** for the Ockham efficiency argument -- this is the strongest formal result showing a scientific virtue that cannot be reduced to Bayesian priors.
2. **Read Sprenger & Hartmann (2019), especially ch. 10-11** for the most careful Bayesian treatment of simplicity and objectivity -- we need to steelman before we critique.
3. **Attempt to formalize** the model-checking impossibility: define "model criticism" precisely, prove that it requires information not derivable from the posterior.
4. **Write a sketch proof** of the No-Self-Repair Theorem and check it with the math-proof-checker skill.
5. **Draft paper outline** with specific theorem statements and connect to existing three papers.
