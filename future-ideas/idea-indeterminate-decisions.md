# Future Idea: From Indeterminate Beliefs to Paradoxical Decisions

## Status

- State: future idea only
- Paper: none yet

## Summary

Bayesianism is presented as a complete pipeline from evidence to beliefs to action. Our three existing papers (catch-all collapse, evidence individuation, winner reversal) show the evidence-to-beliefs pipeline is structurally broken. This paper would show that the breakage *propagates downstream*: indeterminate beliefs generate concrete decision-theoretic paradoxes where Bayesian agents are forced into irrational-seeming behavior. We identify four specific failure modes --- catch-all-driven decision reversal, individuation-driven treatment paradox, winner-reversal-driven diachronic inconsistency, and catch-all-driven information aversion --- and a meta-argument that the standard Dutch Book justification for Bayesian coherence fails precisely in the cases where our structural critiques apply. The paper connects our existing formal results to the decision-theory literature (Neth 2023, Gallow 2019, Elga 2010, Rinard 2015, Schoenfield 2017) and shows that imprecise probabilities --- the most common response to belief-level indeterminacy --- do not resolve but rather *compound* the decision-theoretic problems.

**Working title:** "From Indeterminate Beliefs to Paradoxical Decisions: How Bayesian Structural Gaps Create Decision-Theoretic Failures"

---

## Detailed Description

### Motivation

Our existing papers identify three structural problems with Bayesian epistemology:

1. **Catch-all collapse** (Paper 1): The likelihood $P(E \mid H_c)$ for the catch-all hypothesis is irreducibly arbitrary, producing a 37-percentage-point posterior spread in representative cases and up to 75 points under sequential updating.
2. **Evidence individuation** (Paper 2): The framework cannot determine what counts as "one piece of evidence," and misindividuation produces posteriors diverging by over 95 percentage points while satisfying every standard Bayesian self-consistency criterion.
3. **Winner reversal** (Paper 3): Adding hypotheses to the space can reverse which original hypothesis wins, depending on a prior-redistribution choice the framework cannot constrain.

All three are epistemic problems --- they concern *beliefs*. But Bayesian epistemology is not just a theory of belief; it is a theory of rational *action*. Bayesian decision theory says: form your credences via Bayes' theorem, then maximize expected utility. If the credences are indeterminate, the expected utilities are indeterminate, and the recommended action is indeterminate. This paper makes that propagation explicit and shows it produces genuinely paradoxical decision situations.

### The Four Failure Modes

#### Failure Mode 1: Catch-All Indeterminacy Reverses a Decision

**Scenario.** A pharmaceutical company evaluates whether Drug A is effective based on clinical trial data $E$. The hypothesis space is $\{H_A$ (Drug A works), $H_{\neg A}$ (Drug A does not work), $H_C$ (some unconceived mechanism is operative)$\}$. The posterior $P(H_A \mid E)$ ranges from (say) 0.35 to 0.65 depending on the catch-all likelihood $P(E \mid H_C)$, following directly from our Posterior Indeterminacy Theorem.

The company approves the drug if $P(H_A \mid E) > 0.5$ and rejects it otherwise. The expected utility of approval is:

$$EU(\text{approve}) = P(H_A \mid E) \cdot u(\text{approve, works}) + (1 - P(H_A \mid E)) \cdot u(\text{approve, fails})$$

Since $P(H_A \mid E)$ ranges over $[0.35, 0.65]$, there exist utility assignments where $EU(\text{approve})$ is positive at one end of the range and negative at the other. The *action* --- approve or reject --- depends entirely on an arbitrary parameter that the Bayesian framework cannot constrain.

**What makes this sharp.** This is not merely "different priors lead to different decisions" (a well-known point). The catch-all likelihood is not a prior; it is a *likelihood* --- a supposedly objective quantity that measures how well the evidence fits a hypothesis. The indeterminacy is in the supposedly objective part of the Bayesian machinery.

#### Failure Mode 2: Evidence Individuation Reverses a Treatment Decision

**Scenario.** A doctor observes that a patient presents with fever ($S_1$), rash ($S_2$), and joint pain ($S_3$) --- three symptoms sharing a common infectious cause. Two diagnostic hypotheses: $H_D$ (disease D) and $H_{\neg D}$ (not disease D).

- **Doctor A** individuates the symptoms as three independent evidence items and updates sequentially: $P(H_D \mid S_1, S_2, S_3)_{\text{independent}} = 0.87$ (above the 0.80 treatment threshold).
- **Doctor B** recognizes the common cause and treats the cluster as a single correlated observation: $P(H_D \mid S_{\text{cluster}})_{\text{correlated}} = 0.62$ (below the threshold).

Both doctors are "Bayesian rational" --- their posteriors satisfy the probability axioms, obey conditionalization, and are immune to Dutch books. Yet they reach opposite treatment decisions from identical patient data. The patient receives aggressive treatment under Doctor A and conservative management under Doctor B. The framework provides no way to adjudicate.

**Numerical grounding.** Our evidence individuation paper demonstrates that the gap between independent and correlated treatment of evidence can exceed 95 percentage points in low-base-rate scenarios. In the more moderate clinical scenario sketched above, the gap is 25 percentage points --- more than enough to cross any reasonable treatment threshold.

#### Failure Mode 3: Winner Reversal Creates Diachronic Decision Inconsistency

**Scenario.** An investor must allocate capital between Technology A and Technology B based on a Bayesian analysis.

- At $t_1$, with hypothesis space $\{H_A, H_B\}$, the analysis favors $H_A$: the investor allocates to Technology A.
- At $t_2$, a new technological possibility $H_C$ is conceived. The investor must redistribute priors to accommodate $H_C$. Under any asymmetric redistribution (which, as our winner reversal paper proves, is the generic case since the Bayesian framework does not mandate proportional redistribution), the ranking between $H_A$ and $H_B$ can reverse.
- The investor now prefers Technology B --- not because of new evidence, but because a new possibility was *conceived*.

**The diachronic paradox.** The investor at $t_1$ would have rejected the beliefs (and therefore the investment decision) of the investor at $t_2$. Yet every individual update was "correct" by Bayesian lights. The agent's preferred action reverses without any new evidence arriving. If the investor had committed resources at $t_1$, they face a loss driven entirely by hypothesis-space expansion --- a form of diachronic inconsistency that the Bayesian framework has no resources to prevent.

This connects to the broader literature on diachronic coherence: Easwaran and Stern (forthcoming) argue that standard Bayesian arguments for temporal coherence "prove too much," and our winner reversal provides a concrete mechanism by which diachronic incoherence arises.

#### Failure Mode 4: Catch-All Indeterminacy Generates Information Aversion

**The mechanism.** Neth (2023) proves that Good's (1967) classic theorem --- that Bayesian expected-utility maximizers should always prefer free, relevant information --- depends on the assumption that the agent is *certain* she will update by conditionalization. When the agent is "modest" (assigns positive probability to not conditionalizing correctly), she can be rationally *required* to reject free information.

**Connection to catch-all.** An agent aware of catch-all indeterminacy is modest in exactly Neth's sense. She knows that:
- Her posterior $P(H \mid E)$ depends on $P(E \mid H_C)$, which she cannot determine.
- Different resolutions of the catch-all yield different posteriors from the same evidence.
- She therefore cannot be certain that she will "conditionalize correctly," because "correctly" is undefined when the catch-all likelihood is indeterminate.

By Neth's theorem, such an agent can be rationally required to *avoid* free information. This is perverse: awareness of a structural problem in Bayesian epistemology makes the Bayesian agent shun the very evidence that might help resolve it.

**Experimental support.** Qu, Benoit, and Dubra (2023) confirm experimentally that in ambiguity-averse agents, information can break existing hedges, making its expected value negative for approximately 49% of participants. The catch-all creates precisely the kind of ambiguity that triggers this effect.

### The Dutch Book Meta-Argument

Dutch Book arguments are the classic justification for probabilistic coherence: if your credences violate the probability axioms, a bookie can construct a set of bets that guarantee you a sure loss. This is supposed to show that Bayesian coherence is rationally required.

**Gallow's result.** Gallow (2019) showed that the standard diachronic Dutch Book theorems for conditionalization require that the propositions the agent might learn form a *partition* --- they must be mutually exclusive and jointly exhaustive. When this assumption is relaxed:
- Non-conditionalizers become Dutch-Book-immune.
- Conditionalizers themselves become Dutch-bookable.

**Why this matters for us.** Each of our three structural problems violates the partition assumption:

- **Catch-all indeterminacy** means the agent is uncertain about which evidence partition is operative (since the catch-all's predictions are unknown, the agent cannot determine which observations would be surprising vs. expected).
- **Evidence individuation** means the evidence space itself is ambiguous --- the "partition" of possible observations depends on how evidence is individuated.
- **Winner reversal** means the hypothesis space is open-ended, so the agent cannot form a definite partition over possible learning outcomes across hypothesis-space expansions.

Therefore, the standard Dutch Book justification for Bayesian norms *does not apply* in precisely the cases where our structural critiques bite. The Bayesian cannot appeal to "but you'd be Dutch-bookable!" to dismiss our concerns, because the Dutch Book argument requires assumptions our critiques show to be unwarranted.

### Imprecise Probabilities: Solution or Amplification?

The natural Bayesian response to belief-level indeterminacy is to go *imprecise*: represent beliefs not as single probability functions but as sets of probability functions (credal sets). But this response faces serious decision-theoretic problems:

- **Elga's challenge.** Elga (2010) argues via a diachronic Dutch Book variant that no plausible decision rule governs action with imprecise credences. Agents with imprecise credences can be placed in situations where they must reject both sides of a bet at even odds --- behavior that seems clearly irrational.
- **Schoenfield's accuracy argument.** Schoenfield (2017) shows that accuracy-centered epistemologists must reject the requirement to adopt imprecise credences: it is hard to see how a *range* of credences gets you closer to the truth than the midpoint of that range.
- **Rinard's decision theory.** Rinard (2015) proposes a supervaluationist decision theory: an action is permissible if it maximizes expected utility according to *some* function in the credal set. But this creates massive permissibility --- potentially *every* action is permissible if the credal set is wide enough. For our catch-all case, where the posterior ranges over a 37-percentage-point interval, almost any decision rule will declare both "approve" and "reject" permissible. The agent is told: "it is rational to approve the drug, and it is rational to reject it." This is not a decision theory; it is an abdication.
- **Decision-rule proliferation.** Even within imprecise probability theory, there is no agreement on how to choose among competing decision rules (maximality, E-admissibility, $\Gamma$-maximin, $\Gamma$-maximax, etc.). Different rules yield different recommendations. The underdetermination merely moves from the belief level to the decision-rule level.

The upshot: going imprecise does not solve the decision-theoretic problems generated by our structural critiques. It replaces a sharp paradox (two agents with opposite decisions) with a diffuse one (every decision is permissible), which is arguably worse from a practical standpoint.

### Double Underdetermination: Beliefs and the Belief-to-Action Mapping

Even setting aside our belief-level critiques, the mapping from beliefs to actions is independently underdetermined. Evidential decision theory (EDT) and causal decision theory (CDT) both claim Bayesian foundations but recommend incompatible actions in cases like Newcomb's problem. Bales (2018) explicitly concedes that rational permissibility is *indeterminate* between EDT and CDT. Fusco (2026) shows that CDT may require *imaging* rather than conditionalization as the update rule, meaning the choice of decision theory affects not just action selection but belief revision itself.

Combined with our belief-level results, this yields a "double underdetermination": beliefs are underdetermined (catch-all, individuation, winner reversal) *and* the belief-to-action mapping is underdetermined (EDT/CDT). Bayesian rationality provides far less constraint on rational behavior than advertised.

---

## Methodology

### Formal Analysis
- Work out each of the four failure-mode scenarios with exact numbers, using parameters drawn directly from our existing papers (the 37-percentage-point spread from the catch-all paper, the correlated-vs-independent evidence gap from the individuation paper, the reversal construction from the winner-reversal paper).
- Prove a **Decision Indeterminacy Theorem**: given the posterior ranges from our Posterior Indeterminacy Theorem, derive the corresponding expected-utility ranges and identify the conditions under which the recommended action reverses.
- Formalize the connection between catch-all indeterminacy and Neth's modesty condition.
- Show precisely how each structural problem violates Gallow's evidence-partition assumption.

### Computational Demonstrations
- **Catch-all decision reversal demo**: Sweep $P(E \mid H_C)$ across its admissible range and plot $EU(\text{approve})$ vs. $EU(\text{reject})$, showing the crossover point and how the decision reverses.
- **Individuation treatment demo**: Simulate the medical scenario with varying correlation structures and show how the treatment decision flips as a function of the assumed correlation.
- **Winner reversal investment demo**: Animate the hypothesis-space expansion showing how the preferred investment changes as the redistribution parameter varies.
- **Information aversion demo**: Compute the expected value of information as a function of catch-all uncertainty, showing the region where $EVI < 0$.

### Literature Engagement
- Engage seriously with the imprecise probabilities literature (Walley 1991, Levi 1980, Joyce 2010, Rinard 2015, Schoenfield 2017, Elga 2010, Bradley and Steele 2014) to show that going imprecise does not resolve the decision-theoretic problems.
- Connect Gallow (2019) and Rescorla (2023) on Dutch Book fragility to our specific structural problems.
- Engage with Neth (2023) on information aversion --- verify the formal connection to our catch-all result.
- Situate within the broader decision-under-ambiguity literature (Ellsberg 1961, Gilboa and Schmeidler 1989, Troffaes 2007).

### Real-World Grounding
- Ground each scenario in a plausible real-world context (pharmaceutical approval, medical diagnosis, technology investment, environmental risk assessment) to show these are not merely theoretical curiosities.
- Reference the epistemic uncertainty literature in medicine (Han et al. 2011, Djulbegovic 2004, the COVID-19 heuristics literature) to show that individuation and catch-all problems arise in actual clinical decision-making.

---

## Success Criteria

1. **Four concrete scenarios** fully worked out with exact numbers, each demonstrating a different mechanism by which our structural problems propagate to decision-theoretic failures.
2. **A Decision Indeterminacy Theorem** linking posterior indeterminacy to expected-utility indeterminacy, with tight bounds.
3. **A clear demonstration** that Dutch Book arguments fail in precisely our problem cases, via Gallow's partition condition.
4. **A convincing argument** that imprecise probabilities do not resolve the decision-theoretic problems (and may worsen them), engaging with the best recent literature.
5. **Computational demos** with publication-quality figures showing decision reversals, information aversion regions, and the sensitivity of optimal actions to structural parameters.
6. **Engagement with at least 3 strong Bayesian responses** (imprecise probabilities, sensitivity analysis as "good enough," pragmatic Bayesianism) showing each fails to dissolve the paradoxes.

---

## Key Challenges / Open Questions

1. **Scope management.** The paper touches on catch-all collapse, evidence individuation, winner reversal, Dutch Books, information aversion, imprecise probabilities, and EDT vs. CDT. There is a risk of trying to do too much. The paper needs a tight narrative arc --- the four scenarios, the Dutch Book meta-argument, and the imprecise-probability discussion --- without becoming a literature survey.

2. **The "so what?" challenge.** A sophisticated Bayesian may respond: "Of course different inputs give different outputs. That's true of any framework. The Bayesian framework is still the best we have." The paper needs to show not just that indeterminacy exists but that it has *qualitative* consequences: decisions reverse, information becomes harmful, coherence justifications fail. The scenarios must be vivid enough that "different inputs, different outputs" feels inadequate as a response.

3. **Imprecise probabilities as genuine alternative.** The strongest Bayesian response will be: "Go imprecise, use maximin or $\Gamma$-maximin, and the decision-theoretic problems have known (if imperfect) solutions." We need to show convincingly that these solutions are either (a) practically vacuous (they permit too much), (b) theoretically unmotivated (why maximin rather than maximax?), or (c) subject to their own paradoxes (Elga's sharpness argument, dilation phenomena).

4. **Neth connection verification.** The connection between catch-all indeterminacy and Neth's "modesty" condition needs to be formally airtight. Neth's modesty concerns uncertainty about *whether one will conditionalize*; catch-all indeterminacy concerns uncertainty about *what the correct posterior is*. These are related but not identical. We need to show precisely how catch-all indeterminacy generates the relevant form of modesty --- likely by arguing that uncertainty about the correct posterior entails uncertainty about whether one's actual updating rule will match the correct one.

5. **Gallow connection verification.** We need to map our three structural problems precisely onto Gallow's partition condition. The claim is that each problem violates the partition assumption. For evidence individuation this is relatively straightforward (the evidence space is ambiguous). For catch-all indeterminacy and winner reversal, the connection is less direct and needs careful argument.

6. **Avoiding overstatement.** The conclusion should not be "Bayesianism is useless for decisions" but rather "Bayesianism underdetermines decisions in structurally important cases, and the standard justifications for Bayesian decision theory fail in precisely those cases." The paper is strongest as a *structural critique* showing where the framework's claimed completeness breaks down, not as a blanket rejection.

7. **EDT/CDT integration.** The EDT/CDT underdetermination is a well-known issue independent of our structural critiques. We need to show why combining it with our results adds something beyond what is already known --- specifically, that the *double* underdetermination (beliefs + decision theory) is qualitatively worse than either alone.

---

## Connections to Existing Work

### Within Our Project

- **Catch-all collapse paper (Paper 1):** Failure Modes 1 and 4 build directly on the Posterior Indeterminacy Theorem and the catch-all trilemma. The pharmaceutical scenario uses the same 37-percentage-point spread demonstrated formally in Paper 1.
- **Evidence individuation paper (Paper 2):** Failure Mode 2 builds on the fragility result showing undetectable posterior distortion. The medical diagnosis scenario is a decision-theoretic extension of Paper 2's central examples.
- **Winner reversal paper (Paper 3):** Failure Mode 3 builds on Theorem 2 (winner reversal under asymmetric redistribution). The investment scenario is the dynamic/diachronic version of Paper 3's static result.
- **"Bayesian Agent from Scratch" idea:** That idea investigates hypothesis birth rules; this paper investigates what happens to *decisions* when hypothesis birth creates winner reversal.
- **"Death by a Thousand Cuts" synthesis paper:** The decision-theoretic consequences would serve as a powerful culminating section, showing the accumulated epistemic problems have practical stakes.
- **"Bayesianism as Self-Undermining" idea:** The information aversion result (Failure Mode 4) is a form of self-undermining: Bayesianism, applied to itself, generates reasons to avoid evidence.

### External Literature

- **Neth (2023), "Rational Aversion to Information"** (*British Journal for the Philosophy of Science*, DOI: [10.1086/727772](https://dx.doi.org/10.1086/727772); arXiv: [2309.12374](https://arxiv.org/abs/2309.12374)): Proves that "modest" agents --- those uncertain about whether they will conditionalize --- can rationally reject free information. We connect this to catch-all indeterminacy by arguing that catch-all-aware agents are necessarily modest.
- **Gallow (2019), "Diachronic Dutch Books and Evidential Import"** (*Philosophy and Phenomenological Research* 99(1):49--80, [PhilArchive](https://philarchive.org/rec/GALDDB)): Shows diachronic Dutch Book arguments require evidence-partition assumptions; when relaxed, conditionalizers become Dutch-bookable and non-conditionalizers become immune. We show our structural problems violate these partition assumptions.
- **Rescorla (2023), "Reflecting on Diachronic Dutch Books"** (*Nous* 57(3):511--538, DOI: [10.1111/nous.12409](https://onlinelibrary.wiley.com/doi/10.1111/nous.12409)): Distinguishes defensible (conditionalization) from indefensible (Reflection) Dutch Book arguments. Relevant to our diachronic inconsistency discussion.
- **Elga (2010), "Subjective Probabilities Should Be Sharp"** (*Philosophers' Imprint* 10(5), [PDF](https://www.princeton.edu/~adame/papers/sharp/elga-subjective-probabilities-should-be-sharp.pdf)): Argues that no plausible decision rule governs imprecise credences. We use this to argue that going imprecise does not solve the decision problems.
- **Bradley and Steele (2014), "Should Subjective Probabilities Be Sharp?"** (*Episteme*, DOI: [10.1017/epi.2013.8](https://www.cambridge.org/core/journals/episteme/article/abs/should-subjective-probabilities-be-sharp/FD8DB46B6D02D18194F706E71A2FAFDC)): Respond to Elga, defending imprecise credences. We engage with this defense.
- **Schoenfield (2017), "The Accuracy and Rationality of Imprecise Credences"** (*Nous* 51(4):667--685, DOI: [10.1111/nous.12105](https://onlinelibrary.wiley.com/doi/pdf/10.1111/nous.12105)): Argues accuracy-centered epistemology must reject imprecise credences. Relevant to our imprecise-probabilities-as-non-solution argument.
- **Rinard (2015), "A Decision Theory for Imprecise Probabilities"** (*Philosophers' Imprint* 15(7):1--16, [PDF](http://www.fitelson.org/current/rinard_2.pdf)): Proposes supervaluationist decision theory for imprecise credences. We argue this leads to excessive permissibility.
- **Bales (2018), "Decision-Theoretic Pluralism"** (*The Philosophical Quarterly* 68(273):801--816, DOI: [10.1093/pq/pqy005](https://academic.oup.com/pq/article/68/273/801/5039118)): Concedes that rational permissibility is indeterminate between EDT and CDT. Supports our double-underdetermination argument.
- **Fusco (2026), "Imaging and the Diachronic Dutch Book"** (*Philosophy and Phenomenological Research*, DOI: [10.1111/phpr.70065](https://onlinelibrary.wiley.com/doi/10.1111/phpr.70065)): Shows CDT may require imaging rather than conditionalization, meaning the decision theory determines the update rule. Deepens the entanglement between beliefs and actions.
- **Good (1967), "On the Principle of Total Evidence"** (*British Journal for the Philosophy of Science* 17(4):319--321, DOI: [10.1093/bjps/17.4.319](https://doi.org/10.1093/bjps/17.4.319)): Classic proof that Bayesian agents should always prefer free information. Neth shows this fails under modesty.
- **Nielsen (2021), "Accuracy-Dominance and Conditionalization"** (*Philosophical Studies* 178:3217--3236, DOI: [10.1007/s11098-020-01598-6](https://link.springer.com/article/10.1007/s11098-020-01598-6)): Found a counterexample rendering accuracy arguments for conditionalization unsound. Relevant to the broader "justifications fail" theme.
- **Qu, Benoit, and Dubra (2023), "Testing Negative Value of Information and Ambiguity Aversion"** (*Journal of Economic Theory*, DOI: [10.1016/j.jet.2023.105654](https://www.sciencedirect.com/science/article/pii/S0022053123001266)): Experimental evidence that ~49% of ambiguity-averse agents exhibit negative value of information. Empirical support for Failure Mode 4.
- **Hajek (2005, 2008)** on Dutch Book limitations: "Scotching Dutch Books?" and the "Czech Book" argument showing parallel reasoning can argue *against* coherence. Background for our Dutch Book meta-argument.
- **Easwaran and Stern (forthcoming), "Diachronic and Interpersonal Coherence"** ([PhilArchive](https://philarchive.org/rec/EASDAI-3)): Argue standard Bayesian diachronic arguments "prove too much." Supports our diachronic inconsistency discussion.
- **De Bona and Staffel (2022), "Updating Incoherent Credences"** (*PPR* 105:435--460, DOI: [10.1111/phpr.12827](https://onlinelibrary.wiley.com/doi/10.1111/phpr.12827)): Show that extending conditionalization to non-ideal agents is non-trivial. Background for Neth's modesty argument.

---

## Estimated Complexity

**Medium.** Most of the philosophical heavy lifting is done by our three existing papers. The new contributions are:

1. Working out the four scenarios with full numbers (straightforward, drawing on existing results).
2. Connecting catch-all indeterminacy to Neth's modesty condition (requires careful formal argument but not new mathematics).
3. Mapping our structural problems onto Gallow's partition condition (requires close reading of Gallow and careful argumentation).
4. Engaging the imprecise-probabilities literature on decision theory (literature review + argument construction).
5. Building computational demos (Python scripts with publication-quality plots).

**Estimated time:** 1--2 weeks for the full paper. The four scenarios can be drafted quickly since they extend existing results. The Dutch Book and imprecise-probability sections require the most new engagement with external literature. The computational demos are straightforward given our existing simulation infrastructure.

**Dependencies:** Papers 1--3 should be finalized before this paper is circulated, since the scenarios depend on specific formal results from those papers. However, drafting can proceed in parallel.

**Risk:** The main risk is scope creep. The paper touches many literatures (decision theory, Dutch Books, imprecise probabilities, information value, diachronic coherence). Strict scope discipline --- four scenarios, one meta-argument, one "does imprecise help?" section --- is essential.
