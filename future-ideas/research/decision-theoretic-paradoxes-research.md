# Decision-Theoretic Paradoxes and Dynamic Inconsistency in Bayesian Agents

## Research Report

**Date:** 2026-04-03  
**Status:** Initial research survey  
**Relation to project:** Potential fourth paper in the Bayesian inconsistencies series

---

## 1. Overview and Motivation

Our existing papers identify three structural problems with Bayesian epistemology: catch-all collapse (the likelihood $P(E \mid H_c)$ is irreducibly arbitrary), evidence individuation (the framework cannot determine what counts as "one piece of evidence"), and winner reversal (adding hypotheses can reverse which original hypothesis wins). All three concern inputs to Bayes' theorem that the framework cannot determine from within.

This report surveys a complementary angle: decision-theoretic paradoxes and dynamic inconsistencies that arise *downstream* of Bayesian belief formation. Even granting that an agent has well-defined credences, can those credences lead to paradoxical decisions, dynamically inconsistent trajectories, or situations where the framework underdetermines rational action? And crucially, can we show that our already-identified structural problems *amplify* these downstream failures?

---

## 2. Sleeping Beauty and Self-Locating Beliefs

### The Problem

The Sleeping Beauty problem asks: when Beauty awakens with no memory of prior awakenings, what should her credence be that a fair coin landed heads? Thirders say 1/3; halfers say 1/2. Both claim to be "the Bayesian answer."

### Current State of the Debate

The problem remains genuinely unresolved after more than two decades. Key recent contributions:

- **Titelbaum (2008, 2013)** develops a general theory of self-locating belief updating and defends the thirder position, arguing that once the problem is correctly modeled within a Bayesian framework, the thirder solution satisfies standard rationality principles. However, **Moss (2012)** provides a counterexample to Titelbaum's framework, forcing revisions.
- A **2020 formal analysis** (published in *Erkenntnis*, "Bayesian Beauty") shows that there are two equally legitimate definitions of expected inaccuracy that give rise to different, inconsistent diachronic norms, and both norms are rationally permissible. This entails that *both* the halfer and thirder solutions are rationally permissible within the Bayesian framework.
- The problem has attracted attention as a paradigmatic example of how self-locating uncertainty creates problems for the Bayesian principles of Conditionalization and Reflection simultaneously.

### Assessment for Our Project

**This is gold for us.** The Sleeping Beauty problem is not merely an ambiguity---it is an instance where the Bayesian framework gives two incompatible answers, each supported by valid Bayesian reasoning, with no framework-internal way to adjudicate. This parallels our catch-all and individuation results: the framework requires an input (how to handle self-locating uncertainty) that it cannot produce. The fact that accuracy-based approaches yield two different norms is particularly striking, since accuracy arguments are supposed to be the strongest modern justification for Bayesian norms.

### Key Sources

- Elga, A. (2000). "Self-Locating Belief and the Sleeping Beauty Problem." *Analysis* 60(2):143--147. DOI: [10.1093/analys/60.2.143](https://doi.org/10.1093/analys/60.2.143)
- Lewis, D. (2001). "Sleeping Beauty: Reply to Elga." *Analysis* 61(3):171--176. DOI: [10.1093/analys/61.3.171](https://doi.org/10.1093/analys/61.3.171)
- Titelbaum, M. G. (2008). "The Relevance of Self-Locating Beliefs." *The Philosophical Review* 117(4):555--605. [PhilPapers](https://philpapers.org/rec/TITSC)
- Marcoci, A. (2020). "Bayesian Beauty." *Erkenntnis* 85:711--735. DOI: [10.1007/s10670-019-00212-4](https://link.springer.com/article/10.1007/s10670-019-00212-4)
- Titelbaum, M. G. (2013). "Ten Reasons to Care About the Sleeping Beauty Problem." *Philosophy Compass* 8(11):1003--1017. [PhilPapers](https://philpapers.org/rec/TITTRT)

---

## 3. Reflection Principle Violations

### The Problem

Van Fraassen's reflection principle states that your current credence in $A$ should equal your expected future credence in $A$: $P_t(A \mid P_{t'}(A) = r) = r$ for $t' > t$. This seems like a minimal rationality constraint. When does Bayesian updating violate it?

### Current State

- **Briggs (2009)**, "Distorted Reflection" (*The Philosophical Review* 118(1):59--85), shows that Reflection is derivable from the probability axioms only under strong idealizing assumptions---specifically, that the agent is *certain* she will conditionalize on veridical evidence. She formulates "Qualified Reflection" and "Distorted Reflection" principles that apply when this certainty is absent. Crucially, she argues that the Dutch book for Reflection reveals only "self-doubt" (a non-blameworthy epistemic frailty), whereas the Dutch book for conditionalization reveals genuine incoherence.
- **Rescorla (2023)**, "Reflecting on Diachronic Dutch Books" (*Nous* 57(3):511--538), argues that once we properly elucidate the notion of "sure loss," agents who violate Reflection are not genuinely Dutch-bookable. He isolates a principled difference between the Dutch book argument for conditionalization (which may succeed) and the Dutch book argument for Reflection (which fails). Van Fraassen (2023) responds in the same issue.
- **Easwaran and Stern (forthcoming)**, "Diachronic and Interpersonal Coherence," argue that there are cases where diachronic coherence is rationally required and cases where it is not---challenging the blanket assumption that temporal coherence is always demanded.

### Assessment

The Reflection literature reveals a deep tension: Bayesianism simultaneously demands conditionalization (which implies Reflection under ideal conditions) and permits uncertainty about one's own future updating (which violates Reflection). This is relevant to our project because an agent uncertain about her catch-all likelihood at a future time violates Reflection *necessarily*---she knows her credences may shift depending on how the catch-all is resolved, but cannot predict the resolution. Our catch-all indeterminacy thus generates Reflection violations as a downstream consequence.

### Key Sources

- Van Fraassen, B. C. (1984). "Belief and the Will." *Journal of Philosophy* 81(5):235--256. DOI: [10.2307/2026388](https://doi.org/10.2307/2026388)
- Briggs, R. (2009). "Distorted Reflection." *The Philosophical Review* 118(1):59--85. [PDF](https://pgrim.org/philosophersannual/29articles/briggsdistorted.pdf)
- Rescorla, M. (2023). "Reflecting on Diachronic Dutch Books." *Nous* 57(3):511--538. DOI: [10.1111/nous.12409](https://onlinelibrary.wiley.com/doi/10.1111/nous.12409)
- Van Fraassen, B. C. (2023). "Reflection and Conditionalization: Comments on Michael Rescorla." *Nous* 57(3):539--549. DOI: [10.1111/nous.12416](https://onlinelibrary.wiley.com/doi/abs/10.1111/nous.12416)
- Easwaran, K. & Stern, R. (forthcoming). "Diachronic and Interpersonal Coherence." In *Towards an Expansive Epistemology*, eds. Flowerree & Reed. [PhilArchive](https://philarchive.org/rec/EASDAI-3)

---

## 4. Dutch Book Arguments Reconsidered

### The Problem

Dutch Book arguments are the classic justification for probabilistic coherence. Are they as compelling as advertised?

### Current State

The debate is active and the arguments are under serious pressure from multiple directions:

- **Gallow (2019)**, "Diachronic Dutch Books and Evidential Import" (*Philosophy and Phenomenological Research* 99(1):49--80), shows that the standard diachronic Dutch Book theorems require non-trivial assumptions about which evidence the agent might acquire. When these assumptions are relaxed, non-conditionalizers become Dutch-Book-immune while conditionalizers become Dutch-bookable. This is a direct threat to the standard argument for conditionalization.
- **Rescorla (2023)** distinguishes between the Dutch book for conditionalization (defensible) and the Dutch book for Reflection (indefensible), as noted above.
- **Fusco (2026)**, "Imaging and the Diachronic Dutch Book" (*Philosophy and Phenomenological Research*), argues that Lewis's imaging---an alternative to conditionalization motivated by causal decision theory---can resist the diachronic Dutch Book objection.
- **De Bona and Staffel (2022)**, "Updating Incoherent Credences" (*Philosophy and Phenomenological Research* 105:435--460), extend Dutch strategy arguments to agents with incoherent starting credences, showing that even the notion of "what conditionalization means" becomes non-trivial when idealization assumptions are relaxed.
- **Hajek** has persistently argued that Dutch Book arguments prove less than commonly assumed. His "Czech Book" argument shows that parallel reasoning can be used to argue *against* probabilistic coherence. The standard response (reformulating with "fair or favorable" bets) introduces additional assumptions.

### Assessment

The Dutch Book literature is messy and getting messier. The core finding: Dutch Book arguments work only under idealizing assumptions (known evidence partition, certainty of future conditionalization, precise credences). Each of our three identified problems (catch-all, individuation, winner reversal) violates one or more of these assumptions. This means the standard Dutch Book justification for Bayesian norms *does not apply* in the cases where our critiques bite. This is a strong connective result.

### Key Sources

- Hajek, A. (2005). "Scotching Dutch Books?" *Philosophical Perspectives* 19:139--151. [PDF](http://fitelson.org/probability/hajek_sdb.pdf)
- Hajek, A. (2008). "Dutch Book Arguments." In *The Oxford Handbook of Rational and Social Choice*. [PDF](http://fitelson.org/probability/hajek_dba.pdf)
- Gallow, J. D. (2019). "Diachronic Dutch Books and Evidential Import." *Philosophy and Phenomenological Research* 99(1):49--80. [PhilArchive](https://philarchive.org/rec/GALDDB)
- De Bona, G. & Staffel, J. (2022). "Updating Incoherent Credences." *Philosophy and Phenomenological Research* 105:435--460. DOI: [10.1111/phpr.12827](https://onlinelibrary.wiley.com/doi/10.1111/phpr.12827)
- Fusco, M. (2026). "Imaging and the Diachronic Dutch Book." *Philosophy and Phenomenological Research*. DOI: [10.1111/phpr.70065](https://onlinelibrary.wiley.com/doi/10.1111/phpr.70065)

---

## 5. Information Aversion

### The Problem

Good (1967) proved that a Bayesian expected-utility maximizer should always prefer free, relevant information to ignorance. Can a rational agent ever prefer *not* to learn something?

### Current State

- **Neth (2023)**, "Rational Aversion to Information" (arXiv:2309.12374; also at [PhilSci-Archive](https://philsci-archive.pitt.edu/22540/)), shows that Good's theorem depends on the assumption that the agent is *certain* she will update by conditionalization. Once we allow "modesty"---uncertainty about whether one will conditionalize correctly---rational agents can be *required* to reject free and relevant information. Neth identifies three forms of modesty (uncertainty about priors, update policy, and evidence) and argues that accuracy-first epistemology faces serious challenges in accommodating them.
- Experimental work (e.g., the 2023 paper in *Journal of Economic Theory* on testing negative value of information) confirms that in ambiguity-averse agents, information can break existing hedges, making its expected value negative for approximately 49% of experimental participants.

### Assessment

**Highly relevant.** Neth's result is devastating in combination with our catch-all paper. An agent who is uncertain about her catch-all likelihood (which she should be, since it is irreducibly arbitrary) is "modest" in exactly Neth's sense. She cannot be certain she will conditionalize correctly, because the catch-all indeterminacy means different resolutions of the catch-all yield different posteriors. By Neth's theorem, such an agent can be rationally required to *avoid* free information. This means catch-all indeterminacy has a downstream decision-theoretic consequence: it can make Bayesian agents information-averse, violating one of the supposed virtues of Bayesian reasoning (that it always values learning).

### Key Sources

- Good, I. J. (1967). "On the Principle of Total Evidence." *British Journal for the Philosophy of Science* 17(4):319--321. DOI: [10.1093/bjps/17.4.319](https://doi.org/10.1093/bjps/17.4.319)
- Neth, S. (2023). "Rational Aversion to Information." arXiv:2309.12374. [PDF](https://arxiv.org/pdf/2309.12374)
- Qu, X., Benoit, J.-P., & Dubra, J. (2023). "Testing Negative Value of Information and Ambiguity Aversion." *Journal of Economic Theory*. DOI: [10.1016/j.jet.2023.105654](https://www.sciencedirect.com/science/article/pii/S0022053123001266)

---

## 6. EDT vs. CDT: Bayesian Underdetermination of Action

### The Problem

Evidential decision theory (EDT) and causal decision theory (CDT) both claim Bayesian foundations. They share the same probability assignments but differ in how those probabilities determine expected utility. In Newcomb's problem, EDT says one-box; CDT says two-box.

### Current State

- **Bales (2018)**, "Decision-Theoretic Pluralism" (*The Philosophical Quarterly* 68(273):801--816), proposes that rational permissibility is an indeterminate notion, with EDT and CDT each corresponding to one sharpening. This explicitly concedes that Bayesian credences underdetermine action.
- **Kment (2023)**, "Decision, Causality, and Predetermination" (*Philosophy and Phenomenological Research*), argues that the choice between EDT and CDT depends on assumptions about causation and determinism that go beyond the Bayesian framework.
- **Fusco (2026)** argues that causal decision theorists should update by *imaging* rather than conditionalization, which means that the choice of decision theory affects not just action selection but *belief revision itself*---the Bayesian updating rule is not decision-theoretically neutral.

### Assessment

**Important structural point.** The EDT/CDT split shows that Bayesian credences are necessary but not sufficient for rational action. The same credences, combined with different decision theories, yield incompatible actions. This is an underdetermination result at the action level, complementing our underdetermination results at the belief level (catch-all, individuation, winner reversal). The combination is potent: if both beliefs and the belief-to-action mapping are underdetermined, Bayesianism provides far less constraint on rational behavior than advertised.

Fusco's result is especially interesting: if CDT requires imaging rather than conditionalization, then the decision theory you adopt determines your *updating rule*, meaning the "Bayesian" label itself becomes ambiguous---different Bayesians with different decision theories don't just act differently, they *believe* differently after seeing the same evidence.

### Key Sources

- Bales, A. (2018). "Decision-Theoretic Pluralism." *The Philosophical Quarterly* 68(273):801--816. DOI: [10.1093/pq/pqy005](https://academic.oup.com/pq/article/68/273/801/5039118)
- Kment, B. (2023). "Decision, Causality, and Predetermination." *Philosophy and Phenomenological Research*. DOI: [10.1111/phpr.12935](https://onlinelibrary.wiley.com/doi/10.1111/phpr.12935)
- Fusco, M. (2026). "Imaging and the Diachronic Dutch Book." *Philosophy and Phenomenological Research*. DOI: [10.1111/phpr.70065](https://onlinelibrary.wiley.com/doi/10.1111/phpr.70065)

---

## 7. Dynamic Inconsistency and Diachronic Incoherence

### The Problem

Can a sequence of individually rational Bayesian updates produce a globally irrational trajectory? Can the agent at $t_3$ hold beliefs that the agent at $t_1$ would have rejected, even though every individual update was correct?

### Current State

- **Easwaran and Stern (forthcoming)** argue that diachronic coherence requirements are sometimes rationally binding and sometimes not, depending on context. Standard Bayesian arguments for diachronic coherence "prove too much"---by parallel reasoning, they would require *interpersonal* coherence (that different agents' credences should agree), which is absurd.
- **De Bona and Staffel (2022)** show that extending conditionalization to incoherent agents is non-trivial. The "correct" extension depends on which incoherence measure you use, and different measures yield different update recommendations.
- The accuracy-first approach (Pettigrew 2016; Briggs and Pettigrew 2020) was supposed to provide a clean justification for conditionalization via accuracy dominance. But **Nielsen (2021)** ("Accuracy-Dominance and Conditionalization," *Philosophical Studies*) found a counterexample showing one of Briggs and Pettigrew's claims is false, rendering their argument unsound. Corrected theorems exist but require stronger assumptions.

### Assessment

The dynamic inconsistency literature is underdeveloped relative to the synchronic coherence literature. Most Bayesian arguments focus on "your credences at a single time should be coherent." The diachronic arguments are weaker, more contested, and dependent on stronger assumptions. This is relevant because our catch-all and winner reversal problems are essentially *diachronic*: they arise when the hypothesis space changes over time (new theories are conceived, old ones are refined). The Bayesian framework has no robust account of how beliefs should cohere across such changes, and the existing diachronic arguments don't cover these cases.

### Key Sources

- Briggs, R. & Pettigrew, R. (2020). "An Accuracy-Dominance Argument for Conditionalization." *Nous* 54(1):162--181. DOI: [10.1111/nous.12258](https://onlinelibrary.wiley.com/doi/abs/10.1111/nous.12258)
- Nielsen, M. (2021). "Accuracy-Dominance and Conditionalization." *Philosophical Studies* 178:3217--3236. DOI: [10.1007/s11098-020-01598-6](https://link.springer.com/article/10.1007/s11098-020-01598-6)
- Titelbaum, M. G. (2022). *Fundamentals of Bayesian Epistemology*, 2 vols. Oxford University Press. [OUP](https://global.oup.com/academic/product/fundamentals-of-bayesian-epistemology-1-9780198707608)

---

## 8. Novel Angle: Our Problems Generate Decision-Theoretic Paradoxes

### The Core Proposal

We can construct scenarios where our already-identified structural problems (catch-all, individuation, winner reversal) have concrete decision-theoretic consequences. The key insight: if Bayesian credences are underdetermined (as our papers show), then any decision based on those credences inherits the underdetermination.

### Scenario 1: Catch-All Indeterminacy Reverses a Decision

A pharmaceutical company must decide whether to pursue Drug A or Drug B based on a Bayesian analysis. The hypothesis space includes $H_A$ (Drug A works), $H_B$ (Drug B works), and a catch-all $H_C$ (neither works / some unconceived mechanism is operative). Our catch-all paper shows the posterior $P(H_A \mid E)$ ranges from (say) 0.35 to 0.65 depending on the catch-all likelihood assignment. If Drug A is pursued when $P(H_A \mid E) > 0.5$ and Drug B otherwise, then *the decision depends entirely on the catch-all resolution*. Different equally-rational Bayesian agents, facing identical evidence, will make opposite decisions. The expected utility calculation inherits the 37-percentage-point posterior spread from the catch-all.

### Scenario 2: Evidence Individuation Changes Treatment Recommendations

A doctor observes multiple correlated symptoms. If treated as independent evidence items, the posterior for a diagnosis crosses a treatment threshold. If treated as a single correlated observation (which they are), the posterior stays below the threshold. The patient receives or does not receive treatment depending on an individuation choice that Bayesian epistemology cannot adjudicate. This scenario can be made fully concrete with numbers from our evidence individuation paper.

### Scenario 3: Winner Reversal as a Dynamic Decision Problem

An agent must invest in one of two technologies. At $t_1$, with hypothesis space $\{H_1, H_2\}$, Bayesian analysis favors $H_1$. At $t_2$, a new possibility $H_3$ is conceived, and prior redistribution (via any non-proportional scheme) causes $H_2$ to become favored. The agent who invested in $H_1$ at $t_1$ now faces a loss, *not because of new evidence*, but because of a hypothesis-space expansion. The agent at $t_1$ would have rejected the beliefs of the agent at $t_2$, yet every individual update was "correct." This is diachronic incoherence driven by winner reversal.

### Scenario 4: Catch-All Indeterminacy Generates Information Aversion

By Neth (2023), an agent uncertain about her updating rule can rationally prefer ignorance. An agent aware of catch-all indeterminacy *is* uncertain about her future updating---she knows that different catch-all resolutions will lead to different posteriors. Therefore, she may rationally prefer not to gather evidence that would force her to confront the catch-all. This is a perverse consequence: *awareness of a structural problem in Bayesian epistemology makes the Bayesian agent avoid the very evidence that might help resolve it*.

---

## 9. Novelty Assessment

### What is well-established in the literature:
- Sleeping Beauty as a problem for Bayesian conditionalization
- Dutch Book arguments have limitations and require idealizing assumptions
- EDT vs. CDT is unresolved
- Information can have negative value under non-EU theories

### What is recent but established:
- Neth (2023) on rational information aversion under modesty
- Gallow (2019) and Rescorla (2023) on the fragility of diachronic Dutch Books
- Nielsen (2021) on the unsoundness of accuracy arguments for conditionalization
- Fusco (2026) on imaging as a Dutch-Book-resistant alternative to conditionalization

### What would be novel from us:
1. **Connecting our structural results (catch-all, individuation, winner reversal) to downstream decision-theoretic paradoxes.** Nobody has shown that catch-all indeterminacy generates information aversion via the Neth mechanism. Nobody has framed evidence individuation as a decision-theoretic problem with opposite treatment recommendations.
2. **Showing that Dutch Book arguments fail precisely in the cases where our critiques apply.** The idealizing assumptions that Dutch Books require (known evidence partition, certainty of future conditionalization) are exactly what catch-all indeterminacy and evidence individuation undermine.
3. **Constructing a unified "double underdetermination" argument:** beliefs are underdetermined (our existing results) *and* the belief-to-action mapping is underdetermined (EDT/CDT), so Bayesian rationality massively underdetermines action.

---

## 10. Proposal: What Paper Could We Write?

### Title (working): "From Indeterminate Beliefs to Paradoxical Decisions: Decision-Theoretic Consequences of Bayesian Structural Problems"

### Structure

1. **Introduction:** Bayesianism is presented as a complete package---from evidence to beliefs to action. Our previous papers showed the evidence-to-beliefs pipeline is broken. This paper shows the breakage propagates to decisions.

2. **Three decision-theoretic consequences:**
   - Catch-all indeterminacy reverses decisions (concrete pharmaceutical/investment scenario with full numbers)
   - Evidence individuation reverses treatment recommendations (medical diagnosis scenario)
   - Winner reversal generates diachronic decision-inconsistency (technology investment scenario)

3. **Information aversion as a meta-consequence:** Catch-all-aware agents are rationally information-averse (connecting our catch-all paper to Neth 2023).

4. **Dutch Book failure in our cases:** The standard justifications for Bayesian norms (Dutch Books, accuracy dominance) fail precisely in the cases where our structural problems arise, because they assume known evidence partitions and certain conditionalization.

5. **EDT/CDT as compounding underdetermination:** Even if we could fix the belief-level problems, the action level is independently underdetermined.

6. **Conclusion:** Bayesianism underdetermines rational action at every level---prior selection, evidence individuation, hypothesis-space management, updating, and decision rule. It is a useful consistency constraint within a fixed model, not a general theory of rational action.

### Why this paper is strong:
- It builds on three already-completed papers, amplifying their results
- It connects our abstract structural critiques to *concrete decisions with real stakes*
- It engages with the best recent literature (Neth, Gallow, Rescorla, Fusco, Nielsen)
- The scenarios are intuitive and don't require advanced mathematics
- It provides a unified argument that Bayesianism fails as a *practical* guide to action, not just as an epistemology

### Estimated complexity:
Medium. Most of the philosophical heavy lifting is done by our existing papers. The new contribution is showing that the existing results propagate to decisions and connecting to the decision-theory literature. The scenarios need to be worked out with full numbers. A computational demo showing how catch-all indeterminacy maps onto expected-utility indeterminacy would be valuable. Estimated time: 1--2 weeks.

---

## 11. Connections and Next Steps

- **"Death by a Thousand Cuts" paper (Approach A):** The decision-theoretic consequences could serve as a powerful final section of a synthesis paper, showing that the accumulated problems are not merely theoretical curiosities but have practical consequences.
- **"Self-Undermining" paper (Approach C):** The information aversion result (Section 8, Scenario 4) is a form of self-undermining: Bayesianism, when applied to itself, generates reasons to avoid evidence.
- **Immediate follow-up:** Read Neth (2023) in full to verify the connection to catch-all indeterminacy. Read Gallow (2019) to confirm the Dutch Book failure conditions match our problem cases. Work out the pharmaceutical scenario (Scenario 1) with exact numbers from our catch-all paper.

---

## Sources Summary

### Primary Sources (read or to read in full)

- Neth, S. (2023). "Rational Aversion to Information." [arXiv:2309.12374](https://arxiv.org/abs/2309.12374)
- Gallow, J. D. (2019). "Diachronic Dutch Books and Evidential Import." *PPR* 99(1):49--80. [PhilArchive](https://philarchive.org/rec/GALDDB)
- Rescorla, M. (2023). "Reflecting on Diachronic Dutch Books." *Nous* 57(3):511--538. [Wiley](https://onlinelibrary.wiley.com/doi/10.1111/nous.12409)
- Nielsen, M. (2021). "Accuracy-Dominance and Conditionalization." *Phil. Studies* 178:3217--3236. [Springer](https://link.springer.com/article/10.1007/s11098-020-01598-6)
- Fusco, M. (2026). "Imaging and the Diachronic Dutch Book." *PPR*. [Wiley](https://onlinelibrary.wiley.com/doi/10.1111/phpr.70065)
- Briggs, R. (2009). "Distorted Reflection." *Phil. Review* 118(1):59--85. [PDF](https://pgrim.org/philosophersannual/29articles/briggsdistorted.pdf)

### Secondary Sources (for context and citation)

- Elga, A. (2000). "Self-Locating Belief and the Sleeping Beauty Problem." *Analysis* 60(2):143--147.
- Lewis, D. (2001). "Sleeping Beauty: Reply to Elga." *Analysis* 61(3):171--176.
- Good, I. J. (1967). "On the Principle of Total Evidence." *BJPS* 17(4):319--321.
- Hajek, A. (2005). "Scotching Dutch Books?" *Phil. Perspectives* 19:139--151.
- Bales, A. (2018). "Decision-Theoretic Pluralism." *Phil. Quarterly* 68(273):801--816.
- Van Fraassen, B. C. (1984). "Belief and the Will." *Journal of Philosophy* 81(5):235--256.
- Marcoci, A. (2020). "Bayesian Beauty." *Erkenntnis* 85:711--735.
- Titelbaum, M. G. (2022). *Fundamentals of Bayesian Epistemology*, 2 vols. OUP.
- De Bona, G. & Staffel, J. (2022). "Updating Incoherent Credences." *PPR* 105:435--460.
- Easwaran, K. & Stern, R. (forthcoming). "Diachronic and Interpersonal Coherence." [PhilArchive](https://philarchive.org/rec/EASDAI-3)
- Briggs, R. & Pettigrew, R. (2020). "An Accuracy-Dominance Argument for Conditionalization." *Nous* 54(1):162--181.
- Kment, B. (2023). "Decision, Causality, and Predetermination." *PPR*.
