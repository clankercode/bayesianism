# Bayesian Reviewer Report (Pass 2): "Computational Incoherence: The Impossibility of Tractable Bayesian Epistemology"

**Reviewer perspective:** Sophisticated Bayesian defender (in the tradition of Jaynes, Howson, Earman, Yudkowsky)
**Date:** 2026-04-03
**Purpose:** Second-pass review after revisions addressing 2 CRITICAL and 12 MODERATE issues from Pass 1
**Focus:** Verify critical fixes, assess Thorstad engagement, check residual moderate issues, flag new issues

---

## Executive Summary

The revisions have substantially improved the paper. Both CRITICAL issues from Pass 1 are adequately addressed: the Theorem 4.5 proof gap is closed by a well-constructed adversarial argument, and the resource-rationality critique now identifies the *specific* loss (the evidence-support relation becomes agent-indexed rather than agent-independent). The Thorstad (2025) engagement is well-placed and appropriately differentiates the paper's contribution. The title revision to "The Impossibility of Tractable Bayesian Epistemology" better reflects the paper's actual argument. Several of the 12 MODERATE issues from Pass 1 have been implicitly or explicitly addressed; a handful remain as live vulnerabilities that a sophisticated Bayesian could exploit. No new CRITICAL issues are introduced by the revisions. Three new MODERATE concerns emerge.

---

## Status of CRITICAL Issues from Pass 1

### CRITICAL-1 (Section 4): Theorem 4.5 proof gap --- RESOLVED

**Pass 1 issue:** The proof sketch did not establish that a globally coherent updater answering only polynomially many queries could not dodge the hard instances by maintaining coherence on a small set while avoiding the queries that would force it to solve hard problems.

**What was added:** A full adversarial reduction paragraph in the proof sketch (Section 4.3). The new text constructs an explicit adversary who:
1. Takes any Dagum-Luby hard instance $(D, E)$ with target node $X$.
2. Queries $U$ on $\varphi = X$ with threshold $t$.
3. Exploits responsiveness (gap $\gamma$) to force the updater to land on the correct side of $t$, thereby solving the decision version of the approximation problem.
4. Uses global coherence to block the escape where the updater returns an arbitrary value and "patches up" coherence elsewhere -- the adversary can query $\neg X$ and check whether values sum to 1, or query $X \wedge Y$ and $X \wedge \neg Y$ and check additivity.

**Assessment:** This closes the gap. The key insight -- that coherence prevents the updater from giving an arbitrary answer on $X$ because the adversary can probe complementary and conjunctive formulas to detect incoherence -- is sound. The argument correctly shows that the updater's response to a *single* query on $X$ already suffices for the hardness reduction, and that coherence is what prevents the updater from evading the hard instance by returning an inconsistent but locally plausible number.

One minor residual concern: the adversary's checking strategy (query $\neg X$, query $X \wedge Y$) requires the adversary to make *multiple* queries. The proof implicitly assumes the updater must be coherent across all queries it receives, even adversarially chosen ones. This is covered by Definition 4.1's requirement that coherence hold "for every fixed pair $(D, E)$" across all formulas, so the assumption is legitimate. But a pedantic reader might want a one-sentence note that the adversary's query sequence is itself polynomial in size, so no additional computational concern arises from the checking.

**Verdict: CLOSED. No further action required.** The proof is now at the right level of rigor for a philosophy paper with formal content.

---

### CRITICAL-2 (Section 7.4): Resource-rationality proves too much --- RESOLVED

**Pass 1 issue:** The paper argued that architecture-indexed norms are "merely engineering," but by that criterion no epistemology for bounded agents could be universal. The paper needed to identify what *specifically* is lost.

**What was added:** A "specific loss" paragraph in Section 7.4 that identifies exactly what is surrendered:

> "Classical Bayesian epistemology promises an account of what a given body of evidence *supports* -- a relation between evidence and hypothesis that holds independently of who is evaluating it. ... Resource-rational Bayesianism surrenders exactly this. If two agents with different architectures see the same evidence and the framework recommends different posteriors for each, then there is no fact of the matter, within resource-rational Bayesianism, about what the evidence *itself* supports."

This is followed by a sharp diagnosis distinguishing Bayesian epistemology from Bayesian decision theory: decision theory is "frankly agent-relative," while epistemology "aspires to say something about evidential bearing that is not indexed to the inquirer's hardware."

**Assessment:** This is exactly the right move. The argument now has a specific target: the agent-independence of the evidence-support relation. The physics analogy (general relativity) is then properly rebutted by noting that in GR, the mass of the object is a physical fact about the system, not about the theorist, whereas in resource-rational Bayesianism, the architecture belongs to the epistemic agent, not to the evidence.

The section also adds the further move that "expected-cost optimization under uncertainty is not uniquely Bayesian" -- if a non-Bayesian heuristic outperforms approximate Bayesian updating for a given architecture, resource-rationality must recommend the heuristic, making Bayesian structure optional rather than constitutive.

**Verdict: CLOSED. The argument is now substantially more compelling.** A sophisticated Bayesian could still push back (see Residual Concerns below), but the paper has identified the right loss and argued for it clearly.

---

## Thorstad (2025) Engagement

**What was added:** Three citation points:

1. **Section 1.4:** Differentiates the paper from Thorstad's complexity-coherence trade-off. States that the present paper targets "probabilistic coherence specifically (not preference-theoretic coherence)," establishes "impossibility results rather than trade-offs," and shows that "compliance with the norm is not merely costly but unverifiable."

2. **Section 3.6:** Positions Thorstad's trade-off framing as treating "coherence as one desideratum among several that bounded agents must balance," while the paper's claim is "stronger: the ideal cannot straightforwardly function as a universal rule for bounded agents."

3. **Section 4.6:** Notes that Thorstad's framing "presupposes that agents can at least measure or compare their distance from coherence," while the PSAT result "removes that presupposition."

**Assessment:** The engagement is adequate and well-differentiated. The three points build a clear narrative: Thorstad documents trade-offs; this paper establishes impossibility. Thorstad presupposes measurable distance from coherence; this paper shows the distance is itself hard to measure. The differentiation is substantive rather than merely nominal.

**One concern:** The paper does not engage with the *details* of Thorstad's argument -- his specific formal framework, his notion of "cognitive complexity," or his examples. The citations are positioning claims rather than substantive engagement with Thorstad's machinery. For a *Mind* paper, this might be considered thin. However, since the paper's argument does not depend on Thorstad's framework and the differentiation is clear, this is not a significant vulnerability.

**Verdict: ADEQUATE.** A reviewer familiar with Thorstad might want slightly more engagement, but the current treatment is defensible.

---

## Status of 12 MODERATE Issues from Pass 1

### M1. Abstract: Target characterization ("universal, self-sufficient") may not be held by sophisticated Bayesians --- PARTIALLY ADDRESSED

The title change from "Why No Tractable Agent Can Be Bayesian" to "The Impossibility of Tractable Bayesian Epistemology" is a genuine improvement -- it targets the *theory*, not the *agent*. Section 1.1 now includes specific citations to Earman and Jaynes as defenders of the strong thesis, with language acknowledging that Earman is "careful and often critical." Section 1.4 adds the note that the paper does not "claim priority for noticing that logical omniscience is a problem."

**Residual concern:** The abstract still opens with "Bayesian epistemology claims to supply a universal, self-sufficient normative theory." A sophisticated Bayesian (e.g., Titelbaum, Halpern) would deny holding this in the exact form stated. The paper would benefit from a single sentence in the abstract or Section 1.1 acknowledging that some Bayesians have already retreated from this strong form, and that the paper's contribution is partly to show *why* the retreat was necessary.

**Verdict: Improved but still a live vulnerability.** Rating downgraded from MODERATE to MINOR.

### M2. Section 1: "Self-sufficient" is never formally defined --- PARTIALLY ADDRESSED

Section 1.1 now contains an explicit clarification paragraph:

> "A clarification is needed about what 'self-sufficient' means in this context. Every epistemological theory requires inputs -- a language, background knowledge, observations. That is trivially true and not the point. A self-sufficient epistemology is one whose own norms determine what rational credence should be, given those inputs, without requiring the agent to import substantive external parameters that the norms themselves cannot generate."

**Assessment:** This is a substantial improvement. The distinction between trivial inputs (language, observations) and substantive external parameters (fragmentation structure, cost profiles, enriched-language specifications) is now explicitly drawn. A Bayesian can still press the boundary -- "how do you distinguish trivial from substantive inputs?" -- but the paper has a defensible answer.

**Verdict: RESOLVED.** The definition is clear enough for the argument's purposes.

### M3. Section 2: Pi-digit example may concede too much --- NOT ADDRESSED

The text remains unchanged. The paper still acknowledges that the pi-digit case is not a propositional tautology and says it illustrates a "more general moral." A Bayesian who restricts the proposition algebra to avoid encoding unsettled mathematical facts can still dodge this example.

**Residual concern:** The example is pedagogical rather than load-bearing, so this is not a serious vulnerability. The paper's main argument runs through propositional (not mathematical) logical omniscience. But the passage as written could distract a careful reader.

**Verdict: Still a MINOR issue.** Downgraded from MODERATE.

### M4. Section 3: Average-case / smoothed complexity not engaged --- NOT DIRECTLY ADDRESSED

The paper does not add discussion of average-case or smoothed complexity. However, the strengthened argument in Section 3.6 (with Thorstad engagement) and the repeated emphasis on the distinction between "worst-case hardness for a universal epistemology" vs. "typical-case difficulty for practitioners" partially mitigates this.

**Residual concern:** A sophisticated Bayesian familiar with smoothed analysis (Spielman and Teng 2004) could still press: "NP-hardness is a worst-case result; on natural instances, Bayesian inference may be typically easy." The paper's response -- that a universal epistemology must cover the worst case -- is stated but not tested against the Bayesian who accepts a universal epistemology with *exceptional* hard cases, analogous to a theory of motion that allows chaotic regimes.

**Verdict: Still MODERATE.** The paper's structural response is present but could be more explicit.

### M5. Section 4: Verification corollary philosophical significance overstated --- PARTIALLY ADDRESSED

The Thorstad differentiation in Section 4.6 helps: the paper now positions the verification corollary as going beyond Thorstad's trade-off framing by showing that compliance is *unverifiable*, not merely costly. This is a sharper and more defensible claim.

**Residual concern:** The paper still does not address whether *local* coherence monitoring (checking coherence over small neighborhoods) might suffice for practical purposes. A Bayesian who accepts that global verification is NP-complete but insists that local checks are tractable and sufficient has a coherent position the paper does not engage with.

**Verdict: Improved but still a live concern.** Downgraded from MODERATE to MINOR.

### M6. Section 5: Section title overpromises relative to disjunctive conclusion --- NOT ADDRESSED

The section is still titled "The Catch-All: Underdetermined or Uncomputable." However, this title actually *is* the disjunctive conclusion, so the Pass 1 concern may have been overstated. The original complaint was about the running header and abstract, which emphasize uncomputability. The section title itself is accurate.

**Verdict: RESOLVED by inspection.** The section title correctly states the disjunction. The abstract uses the phrase "computationally uncomputable" only for the universal-completion case. No further action needed.

### M7. Section 5: Solomonoff prior presented as "the" principled completion --- NOT DIRECTLY ADDRESSED

The text still refers to Solomonoff's universal prior as "the ideal open-world Bayesian completion" and "the most charitable and mathematically complete form." However, the surrounding text does frame this as one natural attempt: "under the strongest natural attempt to make it determinate" and "once that structure takes the natural form of a universal mixture."

**Residual concern:** The word "ideal" in "ideal open-world Bayesian completion" could be read as endorsing Solomonoff as the uniquely correct completion. A Bayesian (especially a Jaynesian) would contest this. The paper could use "one natural" or "a canonical" instead of "the ideal."

**Verdict: Still MINOR.** A small word change would close this entirely.

### M8. Section 6: Pragmatic objection (every epistemology needs extra-structural inputs) not adequately defeated --- PARTIALLY ADDRESSED

The paper's response in Section 6.4 still concedes that "real inquiry does rely on heuristics, background theory, and restricted model classes" and argues that the concession "sharpens rather than weakens" the thesis. The general argument that Bayesianism is *uniquely* vulnerable because it requires *quantitative* individuation is implicit (the 95-percentage-point divergence requires exact joint likelihoods) but not explicitly stated in the form recommended by Pass 1.

**Residual concern:** A Bayesian can still say: "Popperian critical rationalism also needs to know what counts as one test vs. many. If your demand is that epistemology must settle individuation without external input, every epistemology fails." The paper's implicit response -- that Bayesianism is uniquely sensitive because small individuation errors produce large quantitative divergence -- should be made explicit.

**Verdict: Still MODERATE.** The paper's strongest available response is present in the companion paper's results but not explicitly articulated in this section's rebuttal.

### M9. Section 7.1: Constitutive-ideal version of idealization defense not fully engaged --- NOT ADDRESSED

The paper's rebuttal still centers on the non-self-applying character of the norm. It does not develop the disanalogy between Bayesian coherence and other constitutive ideals (logical validity, mathematical truth) in the way Pass 1 recommended. The key missing argument: logical validity can be locally applied (check this inference step by step), whereas Bayesian coherence is holistic (the whole credence function must be jointly coherent). This distinction is implicit throughout the paper but never stated as the direct answer to the constitutive-ideal objection.

**Verdict: Still MODERATE.** The argument is present in the paper's structure but not deployed where it is needed.

### M10. Section 7.2: Fragmentation rebuttal is weak; does not address tractability of local coherence --- NOT DIRECTLY ADDRESSED

The three-part rebuttal remains the same. The paper still does not address whether local coherence within small fragments is computationally tractable. A fragmentarian can respond: "The No-Escape Theorem applies to unrestricted inputs, but each fragment is deliberately restricted. Local coherence over a small set of salient propositions is easy."

**Residual concern:** This is arguably the paper's weakest remaining point. If fragmentation genuinely restricts each active fragment to a tractable subclass, then the No-Escape Theorem does not directly apply to fragmented agents. The paper's response -- that the *meta-problem* of assessing fragmentation adequacy is hard -- is valid but does not address the local-tractability point.

**Verdict: Still MODERATE.** The fragmentation rebuttal remains the softest part of Section 7.

### M11. Section 7.5: "Not Bayesian" criterion for logical induction introduced too late --- NOT DIRECTLY ADDRESSED

The paper still introduces the specific criterion ("represents rational belief by a single credence function over propositions and governs belief change by conditionalization") only in Section 7.5. However, the introduction (Section 1.1) does define the target as "coherence and conditionalization" and the abstract refers to "credences should satisfy the probability axioms, and she should update by conditionalization." So the criterion is implicitly present from the start.

**Residual concern:** A careful reader could still argue that the criterion is sharpened retroactively to exclude logical induction. The paper would benefit from stating explicitly in Section 1.1 or 1.3 that the target is epistemology organized around a *single credence function* updated by *conditionalization*, and that frameworks departing from this structure are successor theories rather than rescues.

**Verdict: Still MINOR.** The implicit criterion is present throughout; the explicit statement in 7.5 is not surprising.

### M12. Section 8: "Compounding" claim informal and undemonstrated --- PARTIALLY ADDRESSED

The paper still uses language like "do not merely coexist; they compound" and describes a narrative scenario (extracting a theory from catch-all space, revealing misdescribed evidence). However, the word "compound" is now softened in context: the passage describes how the failures "do not merely coexist" and gives a concrete narrative of interaction rather than claiming multiplicative formal compounding.

**Residual concern:** No formal example of genuine compounding is provided. A Bayesian can still respond: "In principle, a careful agent handles these one at a time." The paper's narrative is plausible but not demonstrated.

**Verdict: Still MINOR.** The softened language reduces the vulnerability. Downgraded from MODERATE.

---

## New Issues Introduced by Revisions

### NEW-MODERATE-1: The adversarial paragraph in Theorem 4.5 may overstate what the adversary can do

The new adversarial argument states: "If the updater returned a value inconsistent with the true posterior, the adversary could expose the inconsistency by querying $\neg X$ and checking whether the two values sum to $1$."

This is correct but subtly stronger than needed. The adversary does not need the *true posterior* -- the adversary only needs to check internal consistency (do the values on $X$ and $\neg X$ sum to 1?). The text could be read as requiring the adversary to know the true posterior, which would beg the question. The intended reading is that the coherence constraint (values on $X$ and $\neg X$ must sum to 1) forces the updater's value on $X$ to be its genuine posterior credence, and then responsiveness forces that credence to be on the correct side of the threshold.

**Recommendation:** Add a clarifying sentence: "The adversary need not know the true posterior. It suffices that the coherence constraint forces the updater to commit to a specific value for $P(X \mid E)$, and responsiveness then requires that value to be on the correct side of the threshold whenever the true posterior is sufficiently far from $t$." This is a minor clarification, not a structural problem.

### NEW-MODERATE-2: The "specific loss" paragraph in 7.4 may create a tension with the paper's own claims about Bayesian statistics

The new paragraph argues that resource-rational Bayesianism surrenders the agent-independence of evidential support. But in Section 9.2, the paper concedes that Bayesian statistics works well inside restricted model classes. If Bayesian statistics produces agent-independent conclusions within those classes (as it typically does -- two statisticians with the same model, data, and prior get the same posterior), then the "loss" identified in 7.4 applies only to the universal-epistemology case, not to Bayesian statistics.

This is consistent with the paper's overall argument but creates a rhetorical tension: the paper says resource-rationality loses something important, while also saying Bayesian statistics (which is agent-independent within its domain) survives. A Bayesian could exploit this: "Within any given model class, evidential support is agent-independent. The architecture-dependence arises only when choosing *which* model class to use, which is a modeling decision, not an epistemological failure."

**Recommendation:** Acknowledge this explicitly: the specific loss applies to the universal-epistemology case, where the framework must cover model-class selection and not just inference within a fixed model. This is already implicit but would benefit from a sentence making it explicit.

### NEW-MODERATE-3: Thorstad differentiation may understate Thorstad's ambitions

The paper describes Thorstad (2025) as documenting a "complexity-coherence trade-off" and framing coherence as "one desideratum among several." This is accurate for the paper's abstract and main result, but Thorstad's argument is also directed at normative questions about whether coherence norms are appropriate for bounded agents. The paper's characterization might be read as positioning Thorstad as purely descriptive, which would be unfair.

**Recommendation:** Add a qualifier: "Thorstad also draws normative conclusions from his trade-off results, but his framing treats the trade-off as a tension to be managed rather than an impossibility to be confronted." This is a minor accuracy concern.

---

## Remaining Issues Summary (Post-Revision)

### CRITICAL: None

Both critical issues from Pass 1 are resolved.

### MODERATE (5 remaining + 3 new = 8 total)

| # | Location | Issue | Status |
|---|----------|-------|--------|
| M4 | Section 3 | Average-case / smoothed complexity not engaged | Carried from Pass 1 |
| M8 | Section 6 | Pragmatic objection (every epistemology needs external input) not explicitly defeated | Carried from Pass 1 |
| M9 | Section 7.1 | Constitutive-ideal defense disanalogy not developed | Carried from Pass 1 |
| M10 | Section 7.2 | Fragmentation rebuttal does not address local-coherence tractability | Carried from Pass 1 |
| M11 | Section 7.5 | "Not Bayesian" criterion introduced late | Carried from Pass 1 (downgraded to borderline) |
| N1 | Section 4.3 | Adversarial paragraph could be read as requiring adversary to know true posterior | New |
| N2 | Section 7.4 | Tension between specific-loss argument and Bayesian-statistics concession | New |
| N3 | Section 3.6 / 4.6 | Thorstad characterization slightly understates his normative ambitions | New |

### MINOR (5 remaining)

| # | Location | Issue | Status |
|---|----------|-------|--------|
| M1 | Abstract | Target characterization still strong for sophisticated Bayesians | Downgraded from MODERATE |
| M3 | Section 2 | Pi-digit example pedagogical but potentially distracting | Downgraded from MODERATE |
| M5 | Section 4.6 | Local coherence monitoring not addressed | Downgraded from MODERATE |
| M7 | Section 5 | Solomonoff as "ideal" completion could use softer framing | Carried from Pass 1 (was already minor) |
| M12 | Section 8 | "Compounding" claim still informal | Downgraded from MODERATE |

---

## Overall Assessment (Pass 2)

The paper has materially improved since Pass 1. The two most serious technical vulnerabilities have been closed:

1. **Theorem 4.5** now has a properly constructed adversarial reduction that makes explicit how global coherence prevents the updater from dodging hard instances. The proof is at the right level of rigor.

2. **Resource-rationality** is now rebutted with a specific and philosophically significant loss: the agent-independence of evidential support. The physics disanalogy is well-handled.

3. **Thorstad engagement** is well-placed and appropriately differentiated. The paper no longer risks appearing unaware of the most relevant recent work.

4. **Title revision** is an improvement -- it targets the theory rather than the agent, which better matches the paper's actual argument.

The remaining vulnerabilities are real but not devastating. The most significant are:

- **Fragmentation** (M10): The paper still does not convincingly show that the No-Escape Theorem applies to fragmented agents operating within deliberately restricted fragments. This is the strongest remaining Bayesian escape route.

- **Average-case complexity** (M4): The paper's structural response (worst case is the right benchmark for a universal epistemology) is correct but could be tested more rigorously against a Bayesian who accepts exceptions.

- **Constitutive-ideal disanalogy** (M9): The paper's answer to "logical validity is also unverifiable" is present in the structure but never stated explicitly as a response to this specific objection.

- **Evidence individuation uniqueness** (M8): The paper's strongest response (Bayesianism is uniquely sensitive because of quantitative individuation requirements) is available but not deployed at the point where it is needed.

None of these are paper-breaking. A sophisticated Bayesian will find things to push back on, but the paper's core argument -- that logical omniscience is constitutive of coherence, that coherence is computationally intractable in unrestricted domains, and that this intractability propagates through every input to Bayes' theorem -- is now well-supported and difficult to deflect.

**Bottom line:** The paper is ready for external review, with the caveat that the fragmentation rebuttal (Section 7.2) remains the most likely target of serious Bayesian pushback. The remaining moderate issues are the kind that sharpening would improve but their absence would not constitute a reviewer-identified fatal flaw.
