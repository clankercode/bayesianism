# Future Idea: The Self-Repair Problem — Why Bayesianism Cannot Revise Its Own Foundations

## Status

- State: future idea only
- Paper: none yet

## Summary

Bayesian conditionalization is defined within a fixed mathematical structure: a sample space, a sigma-algebra, a hypothesis partition, and an evidence partition. Scientific inference routinely requires *operations on that structure itself* — criticizing and replacing the model, re-individuating the evidence, revising the hypothesis space. We call these **structural operations** and argue that none of them can be performed by a Bayesian agent using only conditionalization and coherence. Our three existing papers (catch-all collapse, evidence individuation, winner reversal) are each instances of this single deeper problem: Bayesian updating has no resources for operations on its own structure. This paper unifies those results into a **No-Self-Repair Theorem** and formalizes the model-criticism gap identified (but not proved) by Gelman & Shalizi (2013).

The thesis: a Bayesian agent that discovers its framework is defective — wrong hypothesis space, wrong evidence grain, wrong model — cannot fix the problem using the tools Bayesian epistemology provides. Every repair requires stepping outside the framework. Since real science is constituted by such repairs, Bayesianism is structurally incomplete as an epistemology of science.

---

## Detailed Description

### 1. The Core Claim: Structural Operations Are Extra-Bayesian

Define a **Bayesian structure** as a tuple $(\Omega, \mathcal{F}, \mathcal{H}, \mathcal{E}, P)$ where $\Omega$ is the sample space, $\mathcal{F}$ the sigma-algebra, $\mathcal{H} = \{H_1, \ldots, H_n, H_c\}$ the hypothesis partition, $\mathcal{E}$ the evidence partition, and $P$ the probability measure. Conditionalization is a map *within* this structure: $P \mapsto P(\cdot \mid E)$. It updates the measure while leaving $\Omega, \mathcal{F}, \mathcal{H}, \mathcal{E}$ fixed.

A **structural operation** is any operation that changes $\Omega$, $\mathcal{F}$, $\mathcal{H}$, or $\mathcal{E}$. Three are essential to science:

1. **Model criticism**: Evaluating whether $(\Omega, \mathcal{F}, \mathcal{H}, \mathcal{E})$ is adequate for purpose $P$ — whether the model structure captures what matters about the world.
2. **Evidence re-individuation**: Changing $\mathcal{E}$ — revising what counts as one piece of evidence, refining or coarsening the grain.
3. **Hypothesis space revision**: Changing $\mathcal{H}$ — adding, removing, subdividing, or restructuring hypotheses.

The claim: conditionalization cannot perform any of these operations. It is a function from probability measures to probability measures, not a function from structures to structures.

### 2. Model Criticism: Formalizing Gelman & Shalizi

Gelman & Shalizi (2013) argued that "model checking and model revision" are "crucial aspects of Bayesian models" that "fall outside the scope of Bayesian confirmation theory" and that "the most successful forms of Bayesian statistics do not actually support" inductivism but "accord much better with sophisticated forms of hypothetico-deductivism" (Gelman & Shalizi 2013, abstract; DOI: [10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x)). Their central observation: Bayesian practice at its best involves posterior predictive checks — generating data from the fitted model and comparing to actual data — which operate by the logic of *falsification*, not conditionalization. If the model's predictions are systematically wrong, the model is revised — an operation outside Bayes' theorem.

We aim to formalize this as an impossibility. The key insight: model criticism requires a **discrepancy measure** $T(D, \theta)$ — a function that quantifies how the model's implications diverge from the data. But the choice of $T$ is not derivable from the model $M$ itself. It requires knowledge of *what could go wrong* with $M$, which presupposes an external standpoint. The Bayesian might respond: "put a prior over discrepancy measures." But then who checks *that* meta-model? This generates an infinite regress, or terminates in a non-Bayesian judgment.

More precisely: the posterior $P(\theta \mid D, M)$ is a complete summary of what $M$ says about $\theta$ given $D$. But "is $M$ adequate?" is not a question about $\theta$ — it is a question about $M$ itself. No amount of information about $P(\theta \mid D, M)$ can answer it, because $M$ is not a random variable within $M$; it is the fixed frame within which all probabilities are defined. The model cannot evaluate itself because it is the lens through which all evaluation occurs.

### 3. Evidence Re-Individuation: The Irreversibility of Updating

Our evidence individuation paper (Paper 2) proved that how observations are individuated into evidence items determines the posterior, with no internal criterion for choosing the "right" individuation. The self-repair dimension adds a temporal and irreversibility argument:

Once a Bayesian agent has updated on evidence $E$ individuated one way (say, treating $n$ correlated observations as $n$ independent evidence items), there is no Bayesian operation to "undo" the individuation and try again. The agent's posterior is now $P(\cdot \mid E_1, E_2, \ldots, E_n)$. To re-individuate — collapsing those $n$ items into one composite $E^*$ — the agent cannot simply conditionalize on something new. It would need to:

- Recognize that its current posterior is based on a mis-individuation (model criticism — already shown to be extra-Bayesian).
- Determine the correct individuation (no internal procedure exists).
- Reconstruct what its posterior *would have been* under the correct individuation — which requires access to the prior, all the evidence, and a re-computation outside the sequential update framework.

This is not "updating on new evidence." It is discarding a computation and starting over with different structural assumptions. The Bayesian framework has no operation for this.

### 4. Hypothesis Space Revision: No Principled Redistribution

Our catch-all collapse paper (Paper 1) showed that the catch-all likelihood $P(E \mid H_c)$ is indeterminate, making posteriors functions of a free parameter. Our winner-reversal paper (Paper 3) showed that adding a new hypothesis can reverse the ranking of existing hypotheses, with no principled redistribution rule.

The self-repair dimension: when a Bayesian agent determines that its hypothesis space is inadequate — a key hypothesis is missing, or an existing hypothesis should be subdivided — it faces a structural revision that conditionalization cannot perform. Specifically:

- **Adding a hypothesis**: probability mass must be redistributed. Our winner-reversal result (Theorem 2) shows that under any asymmetric redistribution, the winner among original hypotheses can reverse. There is no unique Bayesian rule for redistribution; the ratio-conservation rule of Wenmackers & Romeijn (2016) is an additional axiom with no Bayesian justification.
- **Removing a hypothesis**: where does the freed probability mass go? Again, no principled rule exists.
- **Subdividing a hypothesis**: how the parts inherit the original's probability depends on the subdivision, not on any evidence or prior — another free parameter.

Each of these is a structural operation that the framework cannot constrain.

### 5. The "Two-Level" Defense and Why It Fails

The most sophisticated Bayesian response is hierarchical Bayes: place a prior not just over hypotheses within a model but over models themselves, and let conditionalization select the right model. This is the "just go up a level" defense.

It fails for three reasons:

**(a) The meta-model has the same problems.** A hierarchical Bayesian model $\mathcal{M} = \{M_1, M_2, \ldots, M_k\}$ with a prior $P(M_i)$ is itself a Bayesian structure — with its own hypothesis space (the models), its own catch-all (unconceived models), and its own evidence individuation. Every problem we identify at the object level recurs at the meta-level: the meta-catch-all has no principled likelihood, the meta-evidence has no principled individuation, and adding a new model to $\mathcal{M}$ can reverse the ranking of existing models.

**(b) The regress is vicious.** "Who checks the meta-model?" demands either an infinite tower of meta-meta-models (each with the same structural problems) or a termination point that is not itself Bayesian. The Bayesian who says "just go up a level" must eventually stop going up, and wherever they stop, the self-repair problem reappears.

**(c) The space-of-all-models has no principled prior.** Bayesian model comparison via $P(M_i \mid D) \propto P(D \mid M_i) P(M_i)$ requires a prior over models. But the "space of all models" is not a well-defined mathematical object with a natural measure. Any prior over models is itself a structural assumption that cannot be derived from within the framework.

### 6. Connection to Kelly: Ockham's Razor as a Non-Bayesian Operation

Kevin Kelly's Ockham efficiency theorem provides a concrete example of a scientific virtue that has a rigorous justification but is irreducibly non-Bayesian. Kelly proved that among convergent methods — methods that eventually reach the truth — those that always prefer the simplest theory compatible with experience and hold onto it while it remains simplest are uniquely optimal: they minimize worst-case retractions en route to convergence (Kelly 2007, *Theoretical Computer Science* 383: 270--289, DOI: [10.1016/j.tcs.2007.03.050](https://doi.org/10.1016/j.tcs.2007.03.050)).

Kelly explicitly contrasts this with the Bayesian approach: "Bayesian explanations of Ockham's razor are based on a circular appeal to a prior bias toward simple possibilities" (Kelly, [Ockham's Razor project page](https://www.andrew.cmu.edu/user/kk3n/ockham/Ockham.htm)). The efficiency justification does not assume the truth is simple — it shows that *preferring simplicity is the optimal strategy regardless of where the truth turns out to lie*, because it minimizes the number of opinion changes needed to get there. This is a topological and computational result about the *structure of the inquiry problem*, not about probabilities at all.

For our purposes: Ockham's razor as Kelly understands it is a structural operation — it guides theory *selection* and *revision*, not probability updating. The Bayesian encoding of simplicity through priors (higher prior to simpler hypotheses) conflates two different things: how *probable* a theory is versus how *efficient* it is as a step in inquiry. Kelly shows that the efficiency justification is the right one, and it is not expressible in terms of conditionalization.

### 7. Connection to Kuhn/Lakatos: Theory Change as Structural Revision

Scientific revolutions, in Kuhn's sense, involve changes to the conceptual framework itself — new concepts, new standards of evidence, new explanatory ideals. As Earman (1992, p. 196) put it, paradigm shift "is not governed by conditionalization and so is, strictly speaking, a non-Bayesian process."

Lakatos's methodology of scientific research programmes provides a more rationalist account but still one that is irreducible to conditionalization. A research programme has a "hard core" (protected from refutation) and a "protective belt" (adjusted in response to anomalies). The decision to abandon one programme for another is based on comparing their track records of novel predictions — a *meta-level* assessment of the programmes' progressiveness or degeneracy. This assessment is not an instance of Bayesian updating; it is a structural judgment about which framework to inhabit.

Our paper can formalize why these are not just implementation difficulties but principled impossibilities: conditionalization is a map within a structure, and theory change is a map between structures. These are categorically different operations.

### 8. Connection to Mayo: Severe Testing as Extra-Bayesian Assessment

Mayo's error-statistical framework (Mayo 1996, 2018) holds that a hypothesis is well-supported only if it has passed a **severe test** — a test with a high probability of detecting the error, were the error present. The severity principle: "Data provide good evidence for a claim only to the extent it has been subjected to and passes a test that probably would have found flaws, were they present" (Mayo 2018, *Statistical Inference as Severe Testing*, Cambridge University Press, p. 5).

Severity is a property of the *testing procedure*, not of the posterior probability of the hypothesis. It asks: "How capable was this method of finding a flaw in this claim?" This is an extra-model question — it requires evaluating the test's sensitivity to errors the model might make, which requires standing outside the model to consider alternative ways the world might be.

This connects directly to our self-repair argument: a Bayesian agent cannot assess the severity of its own tests because severity is defined in terms of error probabilities under alternatives the agent's model may not contain.

### 9. Connection to Shalizi: Misspecification Convergence

Shalizi (2009) proved that under model misspecification (when the true data-generating process is not in the hypothesis space — the generic real-world case), the Bayesian posterior concentrates on the hypothesis that minimizes KL-divergence to the truth (*Electronic Journal of Statistics* 3: 1039--1074, DOI: [10.1214/09-EJS485](https://doi.org/10.1214/09-EJS485)). But as Gelman & Shalizi (2013, pp. 16--17) note, "what Bayesian updating does when the model is false (i.e., in reality, always) is to try to concentrate the posterior on the best attainable approximations to the distribution of the data... But depending on *how* the model is misspecified, and how $\theta$ represents the parameters of scientific interest, the impact of misspecification on inferring the latter can range from non-existent to profound."

This is a self-repair failure in a precise sense: the agent converges, but it converges to the *best available wrong answer*, and it has no way to know that it is wrong, or how wrong, without stepping outside the model. The posterior concentrates, giving the *appearance* of certainty, while the model is misspecified in ways the posterior cannot detect.

### 10. Computational Demonstration Ideas

**Demo 1: The stuck agent.** Simulate a Bayesian agent that updates on evidence using a mis-individuated evidence partition (treating correlated observations as independent). Show that: (a) the agent's posterior converges confidently to a wrong answer, (b) the agent satisfies all standard Bayesian consistency checks, (c) the agent cannot detect the mis-individuation from within its framework. Then simulate a "meta-agent" that applies a non-Bayesian diagnostic (e.g., checking for residual correlation patterns) and recovers the correct answer.

**Demo 2: The hypothesis space trap.** Simulate a Bayesian agent in a world where the true hypothesis is not in the initial space. Show the agent converging to the KL-closest hypothesis (per Shalizi). Then show that when the true hypothesis is added, the posteriors depend entirely on the redistribution rule — demonstrating that the "repair" is not determined by anything in the Bayesian framework.

**Demo 3: The model criticism loop.** Simulate the hierarchical Bayes defense: an agent with a prior over models. Show that the meta-model has the same structural vulnerabilities — its own catch-all, its own individuation problem. Demonstrate the regress by adding a meta-meta-model and showing the problem reappears.

**Demo 4: Bayesian vs. Ockham-efficient agent.** Compare a Bayesian agent (with priors encoding simplicity) to an agent following Kelly's Ockham-efficiency strategy in a problem where the truth is in a complex region of the hypothesis space. Show that the Bayesian agent takes longer to converge because its prior bias toward simplicity is not the same as efficiency-optimal simplicity preference.

---

## Methodology

### Formal Analysis
- Define "Bayesian structure" and "structural operation" precisely.
- State and prove the **No-Self-Repair Theorem**: for each of the three structural operations (model criticism, evidence re-individuation, hypothesis space revision), prove that no sequence of conditionalizations within a Bayesian structure $S$ can produce a transition to a different structure $S'$.
- Formalize the **model-criticism impossibility**: prove that the adequacy of a model $M$ is not determinable from $P(\theta \mid D, M)$ alone — specifically, that for any posterior, there exist both adequate and inadequate models that produce it.
- Formalize the **hierarchical regress**: prove that any hierarchical resolution of the self-repair problem at level $n$ generates the same problem at level $n+1$.
- Connect to existing results: show that catch-all collapse (Paper 1), evidence individuation fragility (Paper 2), and winner reversal (Paper 3) are all instances of the No-Self-Repair Theorem.

### Computational Demonstrations
- Python scripts for all four demos above.
- Publication-quality figures showing: convergence under misspecification, divergence under different individuation schemes, sensitivity to redistribution rules, and the hierarchical regress.

### Steelmanning
- Invoke the bayesian-reviewer skill to generate the strongest possible Bayesian response to the self-repair argument.
- Key anticipated defenses to address:
  - "Bayesianism is a theory of updating, not a theory of model construction" — address why this retreat is fatal to Bayesianism-as-epistemology.
  - "Hierarchical Bayes handles this" — the regress argument.
  - "Bayesian nonparametrics give infinite-dimensional hypothesis spaces" — still fixed structures; the sample space and evidence partition remain unrevised.
  - "Bayesian decision theory can guide model selection" — the utility function is another structural assumption outside the framework.
  - "Good practice patches fix this" — precisely our point: the patches are non-Bayesian.
  - Wenmackers & Romeijn's open-minded Bayesianism — their ratio-conservation rule is an additional axiom with no Bayesian justification, and our winner-reversal result shows it is not uniquely forced.
  - Solomonoff induction — uncomputability, UTM dependence, and it still operates within a fixed structure (computable functions over a fixed alphabet).

### Writing and Review
- Use the write-philosophy-paper skill for drafting sections.
- Use math-proof-checker for all formal results.
- Use argument-reasoning-checker for logical structure.
- Use quote-checker for all citations.

---

## Success Criteria

1. **A clear No-Self-Repair Theorem** that is: (a) precisely stated, (b) non-trivially true (not just a definitional consequence of how we set up the framework), (c) connected to real scientific practice, and (d) surprising to at least some Bayesians.
2. **Formalization of the model-criticism impossibility** that goes beyond Gelman & Shalizi's argument-by-example to a provable claim.
3. **Unification of our three existing papers** as instances of a single structural limitation — demonstrating that catch-all collapse, evidence individuation fragility, and winner reversal are not isolated curiosities but manifestations of the same underlying problem.
4. **Computational demonstrations** that make the impossibility tangible — showing agents trapped by structural assumptions they cannot diagnose or revise.
5. **Thorough engagement with the strongest Bayesian responses** — especially hierarchical Bayes, Bayesian nonparametrics, and open-minded Bayesianism — showing that each either generates a regress, smuggles in non-Bayesian elements, or fails to address the structural problem.
6. **Clear positioning relative to existing critiques** — Gelman & Shalizi, Mayo, Kelly, Norton, Earman — showing what is new (the formal unification and impossibility results) and what is borrowed (the motivating insights).

---

## Key Challenges / Open Questions

1. **Trivially-versus-substantively true.** The biggest risk is that the No-Self-Repair Theorem is too easy — of course conditionalization doesn't change the sample space; that is just what "conditionalization" means. The theorem needs to say something non-trivial: that there is no *natural extension* of conditionalization that handles structural revision while preserving Bayesian desiderata (coherence, Dutch-book immunity, convergence). This requires carefully defining what would count as a "Bayesian structural operation" and showing that nothing satisfying the definition works.

2. **Scope of the claim.** We are arguing that Bayesianism is incomplete as an *epistemology of science*, not that Bayesian methods are useless. The paper must be disciplined about this distinction. The target is the strong claim (explicit or implicit in much of the literature) that Bayesian conditionalization plus coherence provides a *complete* account of rational belief revision. We are showing it does not.

3. **The formalization of model criticism.** Gelman & Shalizi's insight is compelling but informal. Turning "model checking is non-Bayesian" into a theorem requires a precise definition of "model checking" that is neither so narrow as to be trivially external nor so broad as to include operations that are genuinely Bayesian. The definition we need: model criticism is an operation that takes $(M, D)$ and returns a verdict on $M$'s adequacy — and this verdict cannot be extracted from $P(\theta \mid D, M)$ alone. The proof would show that for any posterior, there exist both adequate and inadequate models producing it.

4. **The hierarchical regress.** We need to show that the regress is *vicious* (in the technical philosophical sense), not merely a benign infinite chain. The argument: at each level, the structural problems (catch-all, individuation, winner reversal) reappear, so no finite tower of hierarchical models resolves the issue. But Bayesians may argue that in practice, a few levels suffice. We need to show that the *principled* problem remains even if *practical* approximations are acceptable — since our target is the epistemological claim, not the statistical toolbox.

5. **Relation to Solomonoff induction.** Solomonoff induction is the strongest Bayesian response to the hypothesis-space problem: assign a prior over all computable hypotheses from the start. But: (a) the prior depends on the choice of universal Turing machine (a structural assumption), (b) the prior is uncomputable (so it cannot be implemented, even in principle, by a finite agent), (c) the evidence partition is still fixed (observations come as binary strings in a fixed encoding), and (d) it says nothing about model criticism — the agent cannot assess whether the computable-function framework itself is adequate.

6. **What alternative do we offer?** The paper is primarily critical, but readers will ask: "If not Bayesianism, then what?" We should gesture toward the answer without overcommitting: scientific inference is *pluralistic*, involving multiple irreducible operations (updating, model checking, theory construction, simplicity-guided search) that no single formal framework captures. Kelly's efficiency-based approach, Mayo's error statistics, and Popperian critical rationalism each capture aspects that Bayesianism misses. The point is not to replace Bayesianism with another monism but to show that epistemological monism fails.

7. **Is this really one paper?** The material here could fill a monograph. We need to be disciplined about what goes into this paper versus what is spun off. The core contribution is the No-Self-Repair Theorem and its connection to our three existing papers. The connections to Kelly, Mayo, Kuhn/Lakatos, and Norton are important but can be sketched rather than fully developed.

---

## Connections to Existing Work

### Our Papers
- **Paper 1 (Catch-All Collapse):** The catch-all likelihood $P(E \mid H_c)$ is indeterminate. This is an instance of the self-repair problem: the hypothesis space contains a structurally defective component (the catch-all) that cannot be repaired by conditionalization — it would require structural revision (decomposing the catch-all into specific hypotheses).
- **Paper 2 (Evidence Individuation):** Misindividuation produces arbitrarily distorted posteriors undetectable by consistency checks. This is an instance of the self-repair problem: the evidence partition is structurally defective, and no conditionalization can reveal or fix the defect.
- **Paper 3 (Winner Reversal):** Adding a hypothesis can reverse the ranking of existing hypotheses. This is an instance of the self-repair problem: hypothesis space revision has effects that are not determined by conditionalization or any Bayesian rule.

### External Literature
- **Gelman & Shalizi (2013):** Our primary predecessor on the model-criticism point. We formalize what they argue informally. Full citation: "Philosophy and the Practice of Bayesian Statistics," *British Journal of Mathematical and Statistical Psychology* 66: 8--38, DOI: [10.1111/j.2044-8317.2011.02037.x](https://doi.org/10.1111/j.2044-8317.2011.02037.x). Preprint: [Columbia](https://sites.stat.columbia.edu/gelman/research/published/philosophy.pdf).
- **Kelly (2007):** Ockham efficiency — simplicity justified by convergence speed, not priors. "Ockham's Razor, Empirical Complexity, and Truth-Finding Efficiency," *Theoretical Computer Science* 383: 270--289, DOI: [10.1016/j.tcs.2007.03.050](https://doi.org/10.1016/j.tcs.2007.03.050). Also: Kelly (2010), "Simplicity, Truth, and Probability," in Bandyopadhyay & Forster (eds.), *Handbook on the Philosophy of Statistics*, Elsevier, pp. 983--1024.
- **Mayo (1996, 2018):** Error statistics and severe testing. *Error and the Growth of Experimental Knowledge*, Chicago, 1996. *Statistical Inference as Severe Testing*, Cambridge, 2018.
- **Shalizi (2009):** Bayesian convergence under misspecification. "Dynamics of Bayesian Updating with Dependent Data and Misspecified Models," *Electronic Journal of Statistics* 3: 1039--1074, DOI: [10.1214/09-EJS485](https://doi.org/10.1214/09-EJS485). arXiv: [0901.1342](https://arxiv.org/abs/0901.1342).
- **Wenmackers & Romeijn (2016):** Open-minded Bayesianism. "New Theory about Old Evidence: A Framework for Open-Minded Bayesianism," *Synthese* 193(4): 1225--1250, DOI: [10.1007/s11229-014-0632-x](https://doi.org/10.1007/s11229-014-0632-x).
- **Earman (1992):** *Bayes or Bust? A Critical Account of Bayesian Confirmation Theory*, MIT Press, especially ch. 7 on theory change. [PDF](http://fitelson.org/confirmation/earman_bayes_or_bust.pdf).
- **Norton (2003, 2021):** Material theory of induction — all induction is local, no universal formal framework. *The Material Theory of Induction*, University of Calgary Press, 2021. [Open access](https://press.ucalgary.ca/books/9781773852539/).
- **Sprenger & Hartmann (2019):** *Bayesian Philosophy of Science*, OUP, especially ch. 10 on simplicity — useful as the strongest Bayesian position to argue against. They concede that Bayesian model selection techniques "cannot justify a particular appropriate weight of simplicity."
- **Lakatos (1978):** *The Methodology of Scientific Research Programmes*, Cambridge University Press. Theory change as research programme succession — not reducible to conditionalization.
- **Douven (2013):** IBE-style updating can outperform Bayesian conditionalization by accuracy measures. "Inference to the Best Explanation, Dutch Books, and Inaccuracy Minimisation," *Philosophical Quarterly* 63: 428--444.

### Future-Idea Connections
- **Bayesian Agent from Scratch** (`future-ideas/bayesian-agent-from-scratch.md`): The hypothesis-birth impossibility result is a closely related project. The self-repair paper takes a broader view (covering model criticism and evidence re-individuation, not just hypothesis birth) but the hypothesis-birth paper could be a companion piece or a section of this one.

---

## Estimated Complexity

**High.** This is the most ambitious paper in the project — it unifies our three existing results, formalizes a well-known but unproved insight (Gelman & Shalizi), and engages with the deepest Bayesian responses.

- **Formal work (No-Self-Repair Theorem):** 3--4 focused sessions. The main difficulty is making the impossibility non-trivial — defining "Bayesian structural operation" precisely enough that the impossibility is surprising but honestly stated. The model-criticism impossibility (showing the posterior underdetermines model adequacy) is moderately novel and should be achievable. The unification with our three existing results requires careful formalization but the conceptual work is already done in the research report.
- **Computational demonstrations:** 2--3 sessions. The demos are conceptually straightforward once the formal framework is clear; the main work is producing clean, publication-quality figures.
- **Steelmanning and response to objections:** 2--3 sessions. The hierarchical Bayes response requires the most care — we need to show the regress is vicious without strawmanning. The Solomonoff response requires technical precision. Open-minded Bayesianism requires connecting to our existing winner-reversal results.
- **Writing:** 3--4 sessions for a full draft. The paper structure follows the research report closely but needs to be tightened and made accessible.
- **Review cycle:** 1--2 sessions using bayesian-reviewer, math-proof-checker, argument-reasoning-checker.

**Total estimate:** 12--16 focused sessions (roughly 4--6 weeks at current pace).

**Dependencies:** Papers 1--3 should be finalized first, since this paper references their results. The formal framework should be reviewed by the math-proof-checker before significant writing begins.

---

## Proposed Paper Structure

1. **Introduction:** The Bayesian completeness claim vs. the reality of scientific practice. Not "scientists don't compute posteriors" (a straw target) but "conditionalization cannot perform operations that science requires."
2. **Framework:** Define Bayesian structure, structural operation, and the three types (model criticism, evidence re-individuation, hypothesis space revision).
3. **The Model-Criticism Impossibility:** Formalize Gelman & Shalizi. Prove that model adequacy is not determinable from the posterior. Discuss posterior predictive checks as a non-Bayesian operation smuggled into Bayesian practice.
4. **The Evidence Re-Individuation Problem:** Summarize Paper 2's results. Prove irreversibility: a mis-individuated update cannot be corrected by further conditionalization.
5. **The Hypothesis Space Revision Problem:** Summarize Papers 1 and 3's results. Prove that no conditionalization-compatible rule determines redistribution.
6. **The No-Self-Repair Theorem:** Unified result. All three structural operations are extra-Bayesian and jointly essential to science. Define precisely what "self-repair" would require and prove that conditionalization + coherence cannot provide it.
7. **The Hierarchical Defense and Its Failure:** Show the regress. Each level of hierarchy reproduces the structural problems of the level below.
8. **Connections:** Position relative to Kelly (efficiency-based simplicity), Mayo (severe testing), Kuhn/Lakatos (theory change), Norton (material induction), Shalizi (misspecification convergence).
9. **What Follows:** Bayesianism is a powerful consistency constraint and statistical tool, but not a complete epistemology of science. Scientific inference is irreducibly pluralistic.
