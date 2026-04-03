# Bayesian Reviewer Report: "Computational Incoherence: Why No Tractable Agent Can Be Bayesian"

**Reviewer perspective:** Sophisticated Bayesian defender (in the tradition of Jaynes, Howson, Earman, Yudkowsky)
**Date:** 2026-04-03
**Purpose:** Identify weaknesses in the anti-Bayesian arguments before opponents do; assess whether the paper engages with the strongest Bayesian positions

---

## Executive Summary

This is a serious, well-researched paper that makes genuine contributions. The No-Escape Theorem framing is useful, the cascading-indeterminacy synthesis is novel, and the paper is notably more careful than most computational critiques of Bayesianism. However, from the perspective of a sophisticated Bayesian, there are several places where the paper either attacks a stronger target than the arguments establish, fails to engage with the best version of a Bayesian position, or mischaracterizes what the mainstream Bayesian commitment actually is. Below I catalog these by section, rated CRITICAL / MODERATE / MINOR.

---

## Section 0 (Abstract)

### MODERATE: The abstract's target characterization is subtly too strong

The abstract defines the target as "Bayesian epistemology claims to supply a universal, self-sufficient normative theory of rational belief." But who actually holds this in its strongest form? Earman (1992) is the paper's own most-cited Bayesian, and Earman's book is titled *Bayes or Bust?* -- he is explicitly worried about imperialistic ambitions and treats the framework as the best candidate, not as an established universal logic. Howson and Urbach (2006) are also explicit that the framework requires substantive prior constraints, not just coherence and conditionalization. The abstract risks constructing a target that sophisticated Bayesians have already qualified away from.

**Recommendation:** The abstract (and Section 1.1) should name specific defenders who hold the "universal, self-sufficient" thesis in the strong form attacked here. Jaynes (2003) comes close, and some Yudkowsky-adjacent writing in the rationalist community is arguably this strong. But if the strongest living Bayesian epistemologists (Howson, Halpern, Titelbaum) already concede that coherence + conditionalization are not the whole story, the paper is attacking a position that sophisticated Bayesians have partially vacated. That does not make the paper worthless -- showing *why* they had to retreat is valuable -- but the rhetoric needs to match.

---

## Section 1 (Introduction)

### MINOR: The opening example begs the question it is meant to illustrate

The two-scientists example (96% vs. 21%) is vivid, but it presupposes that a bounded agent working in an open-world domain must use Bayes' theorem in the specific form that includes a catch-all. A Bayesian who operates within a fixed model class (as Gelman advocates) would say this scenario is a modeling choice problem, not a Bayesian epistemology problem. The example conflates the universal-epistemology reading with the tool reading before the distinction has been drawn.

**Recommendation:** Flag explicitly that the example is designed to illustrate the universal-epistemology case, and that a Bayesian statistician would not recognize it as a fair representation of their practice.

### MODERATE: The "self-sufficient" criterion is never formally defined

The paper repeatedly targets Bayesianism as "self-sufficient," meaning it should not need to import structure from outside its own norms. But no epistemology is self-sufficient in that literal sense -- even deductive logic requires a language, axioms, and rules that must be chosen on extra-logical grounds. The paper needs a precise statement of what "self-sufficient" means and why that standard is appropriate. Without it, a Bayesian can always respond: "Of course we need a language and a model; that is not a defect of Bayesianism any more than needing axioms is a defect of logic."

**Recommendation:** Define "self-sufficiency" precisely, distinguishing it from the trivial observation that every theory needs some inputs.

---

## Section 2 (Logical Omniscience)

### MINOR: The section is technically sound but argumentatively overcautious

The derivation from probability axioms + Boolean closure to logical omniscience is correct and well-presented. No sophisticated Bayesian would deny this for the classical framework. The section does exactly what it needs to do.

### MODERATE: The pi-digit example may concede too much to the Bayesian

The paper introduces the case of $D$ = "the $10^{10}$th digit of pi is 7" and then notes (correctly) that this is not a propositional tautology. But the paper then says the example illustrates that "as soon as the background logical space is rich enough to encode such mathematical facts as logically settled, coherence forces extreme credences." A Bayesian can respond: *exactly, so don't encode mathematical facts that way*. Christensen (2004, Ch. 2) and Garber (1983) both argue that the proposition space should not treat unsettled mathematical questions as logically settled. The paper acknowledges this but does not press the point hard enough. If the Bayesian restricts the proposition algebra to avoid encoding unresolved mathematical facts as logical truths, the omniscience charge weakens for that restricted algebra.

**Recommendation:** Either strengthen the argument that such restriction is itself a retreat from classical probabilism (the paper gestures at this but could be more forceful), or note that the pi-digit case is a pedagogical illustration, not a load-bearing part of the argument.

---

## Section 3 (Intractability)

### MINOR: The section is a competent survey but contains no new results

This is acknowledged. The section assembles known results for a philosophy audience. No complaints from a Bayesian reviewer about accuracy.

### MODERATE: Worst-case vs. average-case distinction deserves more engagement

The paper concedes (Section 3.5, 3.6) that tractable cases exist and that worst-case hardness does not doom every application. But a sophisticated Bayesian would press harder here: the relevant question for epistemology is not "does there exist an intractable instance?" but "are the instances encountered in actual scientific reasoning typically intractable?" Smoothed analysis (Spielman and Teng 2004) and average-case complexity results are relevant. Many NP-hard problems are easy on average or on "natural" instances. The paper's response that "worst-case results are exactly what matter when a theory is presented as a *general* epistemology" (Section 3.5) is the right move, but it needs to be tested against the Bayesian who says: "A general epistemology can have exceptions, just as a general theory of motion can have chaotic regimes. Universality does not require that every instance be easy."

**Recommendation:** Add a paragraph engaging with average-case or smoothed complexity. The paper's response should be that even if most instances are easy, the theory offers no *internal* way to distinguish easy from hard instances, and the hard instances include scientifically important ones (open-ended theory choice, unconceived alternatives).

---

## Section 4 (No-Escape Theorem)

### CRITICAL: The proof sketch of Theorem 4.5 has a gap regarding the role of global coherence

The proof sketch argues that a globally coherent, responsive, polytime updater would "provide a tractable route to posterior threshold judgments across a class of instances that the cited results rule out in general." But the cited results (Cooper, Roth, Dagum-Luby) concern *computing* posterior probabilities in Bayesian networks. The No-Escape Theorem asks for something weaker: threshold responsiveness with an inverse-polynomial gap. The proof sketch claims that global coherence forces the outputs to "arise from a single coherent posterior state" and therefore inherits the hardness.

The gap is this: the hardness results concern computing $P(X \mid E)$ for *arbitrary* queries against *arbitrary* networks. But a globally coherent updater that satisfies Definition 4.1 only needs coherence across the formulas *on which it answers*. The proof does not establish that a clever updater could not maintain coherence on a polynomially-sized set of queries while dodging the hard instances. A Bayesian could argue: "The updater is coherent on the queries it fields, not on all possible queries. Since it only answers polynomially many queries per instance, the coherence constraint is only polynomially costly."

This is not necessarily a fatal objection -- the reduction may still work because the hard instances can be embedded in the answered queries -- but the proof sketch as written does not close this gap explicitly. The claim "once the answers are required to arise from a single coherent posterior state, that discrimination task inherits the hard instances rather than bypassing them by local inconsistency" needs a formal argument, not an assertion.

**Recommendation:** Either tighten the proof to make the reduction explicit (show that an adversary can force the updater to answer queries whose joint coherence requires solving a hard problem), or weaken the theorem statement to match what the proof actually establishes. This is the most important technical issue in the paper.

### MODERATE: The verification corollary (Theorem 4.10) is correctly attributed but its philosophical significance is overstated

The PSAT result (Georgakopoulos et al. 1988) is real and the reduction from SAT is valid. But a Bayesian can respond: the NP-completeness of coherence checking means checking coherence is *hard in the worst case*, not that it is hard in *typical* cases. More importantly, the relevant philosophical question is not "can the agent verify full global coherence?" but "can the agent detect and correct local incoherences when they arise?" The latter is often tractable. The paper's claim that "the agent cannot in general determine how far she is from the ideal" (Section 4.6) is too strong as stated -- the agent may be able to determine this for local neighborhoods of her credence function even if global verification is hard.

**Recommendation:** Qualify the philosophical conclusion. The verification corollary shows that *global* self-certification is hard; it does not show that *all* self-monitoring is impossible. A Bayesian who accepts local coherence checks while conceding global unverifiability has a coherent position the paper should address.

### MINOR: Comparison to Arrow and CAP (Section 4.7) is helpful but should note the disanalogy more sharply

Arrow's theorem is a *theorem*, not a conditional result. The No-Escape Theorem is conditional on standard complexity assumptions (P != NP). This is not a weakness of the paper -- essentially all non-trivial complexity lower bounds are conditional -- but the paper should be more explicit that the result would be vacated if P = NP, and that this makes it epistemologically different from Arrow.

---

## Section 5 (Uncomputable Catch-All)

### MODERATE: The disjunctive conclusion undermines the section title

The section's own careful conclusion (Section 5.4, response to objection) is that the open-world catch-all is *either* underdetermined *or*, under universal completion, uncomputable. The section title "The Uncomputable Catch-All" advertises the stronger horn of the disjunction. But a sophisticated Bayesian will take the weaker horn: the catch-all is underdetermined, and that is fine, because priors are always somewhat subjective. Earman (1992, p. 57) already worried about this. The Bayesian says: "The catch-all is a place where subjective judgment enters. That is a feature of Bayesian epistemology, not a bug. We never claimed the prior was uniquely determined by evidence alone."

The uncomputability result applies only to the *universal completion* move (Solomonoff), which is a very specific proposal that most working Bayesians do not endorse as a practical prior. The paper should not conflate "the catch-all is problematic" (which most Bayesians would concede) with "the catch-all is uncomputable" (which holds only for a specific formalization).

**Recommendation:** Retitle or reframe to emphasize the disjunctive conclusion. The philosophical force is already substantial: either the catch-all is externally stipulated (undermining self-sufficiency) or it is uncomputable (undermining tractability). But the paper should not let the uncomputability horn do more work than it earns.

### MODERATE: Solomonoff's prior is not the "most principled" completion -- it is one particular completion

The paper presents the Solomonoff prior as "the ideal open-world Bayesian completion" and "the most charitable and mathematically complete form" of the catch-all. But many Bayesians would reject this. The Solomonoff prior is a proposal from algorithmic information theory, not from Bayesian epistemology. Jaynes would likely object that the Solomonoff prior does not arise from a maximum-entropy argument and is tied to an arbitrary choice of universal Turing machine. Earman does not discuss it. The identification of "open-world Bayesian completion" with "Solomonoff prior" is the paper's own move, not a consensus Bayesian position.

**Recommendation:** Frame the Solomonoff argument as showing what happens under *one natural attempt* at completion, not as the uniquely principled or canonical Bayesian completion. Note that different completions may have different computability profiles.

---

## Section 6 (Evidence Individuation)

### MINOR: The section is well-argued and the connection to logical omniscience is genuine

The claim that evidence individuation requires equivalence recognition (co-NP-complete) and dependence detection (NP-hard) is correct. The link to the companion paper's 95-percentage-point divergence result is appropriately described.

### MODERATE: The paper underestimates the force of the pragmatic objection it raises and dismisses

The objection in Section 6.4 says that real individuation uses heuristics, domain knowledge, and approximate causal models. The paper's response concedes this but says the concession "sharpens rather than weakens" the thesis because it shows dependence on extra-Bayesian structure. But a Bayesian can push back harder: *every* epistemology requires extra-structural inputs for evidence individuation. Popperian critical rationalism also needs to know what counts as one test vs. many tests. If the demand for "self-sufficiency" means the epistemology must settle individuation without any external input, then every epistemology fails, and the objection is vacuous.

**Recommendation:** Address this directly. Explain what it would mean for an epistemology to handle individuation "better" than Bayesianism does. The key claim should be that Bayesianism is *uniquely* vulnerable because it requires *quantitative* individuation (exact joint likelihoods, exact dependency structures) where other frameworks may tolerate qualitative or approximate individuation.

---

## Section 7 (Bayesian Defenses)

### 7.1 Idealization Defense

#### MODERATE: The paper does not adequately engage with the constitutive-ideal version

The STEELMAN-defenses.md document identified a Tier 3 version of the idealization defense: Bayesianism is a *constitutive* theory of what it is for credence to fit evidence, not an implementation procedure. The paper's rebuttal (that the distance from the ideal is not internally assessable) is good but does not fully address the constitutive reading. A constitutive ideal need not be self-certifiable. Logical validity is a constitutive ideal for deductive reasoning, and no bounded agent can verify all instances of logical validity. That does not make logic non-normative.

The paper needs a sharper argument for why Bayesian coherence is different from logical validity in the relevant respect. One possible argument: logical validity can be *locally applied* (check this inference step-by-step), whereas Bayesian coherence is *holistic* (the whole credence function must be jointly coherent). But this argument is only sketched, not developed.

**Recommendation:** Develop the disanalogy between Bayesian coherence and other constitutive ideals (logical validity, mathematical truth). The key point should be that Bayesian epistemology asks the ideal to do *action-guiding* work (determining what to believe, not just what would be correct) in a way that logical validity does not.

### 7.2 Fragmentation

#### MODERATE: The rebuttal of fragmentation is the weakest part of Section 7

The STEELMAN-defenses.md flagged fragmentation as "the most dangerous" defense, and the paper agrees ("most sophisticated and, in my view, the most dangerous"). The paper's three-part rebuttal is:
1. The fragmentation structure is not determined by Bayesian norms.
2. Fragmentation redistributes rather than eliminates logical omniscience.
3. The meta-problem (assessing adequacy of a fragmentation) is itself hard.

Points 1 and 3 are solid. Point 2 is weaker than it looks. A fragmentarian can respond: "Of course each fragment requires local coherence, but local coherence over a small set of salient propositions is *computationally easy*. The whole point of fragmentation is that the active fragment is small enough for tractable coherence." The paper cites Bjerring and Tang (2023) but with a CITATION_NEEDED marker, suggesting the engagement with their specific argument is incomplete.

More fundamentally, the paper's response to the objection in Section 7.2 ("Fragmentation Was Never Meant To Be Self-Generating") is too quick. The fragmentarian's point is not just about descriptive adequacy. It is that *no* epistemology generates its own application conditions from first principles. The paper says the issue is normative universality, but never explains why fragmentation's need for exogenous parameters is worse than, say, critical rationalism's need for an exogenous criterion of what counts as a "severe test."

**Recommendation:** Strengthen the engagement with fragmentation in two ways. First, address the computational cost of local coherence within fragments -- is it actually tractable? If so, the No-Escape Theorem may not apply to fragmented agents. Second, provide a principled criterion for what counts as "importing external structure" that does not equally indict every epistemology.

### 7.3 Garber Enrichment

#### MINOR: Adequately handled

The "relocation" rebuttal is effective. The second-order catch-all problem is a genuine difficulty for the enrichment strategy. No major complaints.

### 7.4 Resource-Rationality

#### CRITICAL: The paper's central claim against resource-rationality proves too much

The paper argues that once norms are indexed to architecture, costs, and environment, "Bayesianism ceases to be a universal epistemology and becomes a family of engineering recommendations." But by this standard, *every* theory of bounded rationality is merely engineering. If the paper's criterion for a universal epistemology is that it must deliver the same advice regardless of the agent's computational architecture, then no possible epistemology for bounded agents can be universal -- including any replacement the paper might propose.

The resource-rationalist Bayesian has a sharp response: "Universality means that the *principle* is universal (maximize expected value under uncertainty), not that the *output* is architecture-independent. General relativity is universal even though the predicted trajectory depends on the mass of the object. Similarly, rational inference principles are universal even though the optimal policy depends on the agent's resources."

The paper does not adequately address this response. The claim that "expected-cost optimization under uncertainty is not uniquely Bayesian" is correct but insufficient. The resource-rationalist can say: "Fine, we are using a broader decision-theoretic framework, but Bayesian principles specify the probabilistic structure within which the optimization occurs. That is the Bayesian contribution."

**Recommendation:** The paper needs to identify what *specifically* is lost when resource-rationality is adopted, beyond the complaint that it is "not uniquely Bayesian." The strongest line would be: resource-rational Bayesianism cannot determine what a given body of evidence supports *independently of* the agent's architecture and cost profile. If two agents with different architectures see the same evidence and resource-rationality recommends different posteriors, then there is no fact of the matter (within the framework) about what the evidence itself supports. That is a real loss for Bayesian *epistemology* as distinct from Bayesian *decision theory*. But this argument needs to be made explicitly.

### 7.5 Logical Induction

#### MODERATE: The "not Bayesian" objection needs a clearer criterion

The paper says logical induction "is not Bayesian in the sense at issue here" and defines that sense as: "represents rational belief by a single credence function over propositions and governs belief change by conditionalization or close probabilistic analogues grounded in coherence." But this criterion was never stated earlier in the paper as the official definition of the target. The paper's target in the abstract and introduction is "Bayesian epistemology" defined by coherence + conditionalization. Logical induction preserves coherence (in the limit) and is grounded in anti-exploitation (a generalization of Dutch-book coherence). If the paper retroactively adds "single credence function" and "conditionalization" as essential criteria, it should do so in the introduction.

A Yudkowsky-style Bayesian would likely respond: "Logical induction is what Bayesianism looks like once you take logical uncertainty seriously. You are defining 'Bayesian' narrowly enough to exclude the best Bayesian response, and then declaring victory." The paper's objection-response in Section 7.5 addresses this, but the response ("the rescue works only by conceding that the original Bayesian framework had to be replaced") is more assertion than argument.

**Recommendation:** State the essential criteria for "Bayesian epistemology" clearly in the introduction, and explain why those criteria are not gerrymandered to exclude successful responses. The strongest approach would be to argue that conditionalization on a single credence function is what gives Bayesian epistemology its distinctive *normative* content -- without it, one has a generic probabilistic framework, not Bayesian epistemology specifically.

---

## Section 8 (Cascading Indeterminacy)

### MODERATE: The "compounding" claim needs more formal support

The paper claims that the three failures "do not merely coexist; they compound." The informal story (extracting a theory from catch-all space simultaneously changes the residual, reveals misdescribed evidence, etc.) is plausible but not formally demonstrated. A Bayesian can respond: "In principle, a sufficiently careful agent could handle these one at a time. The fact that they can co-occur does not show that they interact multiplicatively."

**Recommendation:** Either provide a formal example showing genuine compounding (where the combined effect is worse than the sum of individual effects) or soften the compounding language to "co-occur and interact."

### MINOR: The table in Section 8 is a useful summary

No objections to the table. It accurately represents the paper's arguments.

---

## Section 9 (Conclusion)

### MODERATE: The Popper/CF comparison (Section 9.4) is too quick and potentially undermining

The paper says critical rationalism "avoids the no-escape theorem" because it "does not require degrees of belief over Boolean-closed proposition spaces." This is correct as stated but opens a large vulnerability. A Bayesian will immediately ask: "And what does critical rationalism offer instead? Does it have any positive theory of evidential support, or merely a negative theory of refutation? If Bayesianism fails because it is computationally demanding, and critical rationalism succeeds only because it demands nothing quantitative, then the comparison is between a theory that tries to do something hard and a theory that avoids the difficulty by not trying."

The paper explicitly disclaims that it is defending critical rationalism as a replacement. But the mere mention of Popper/CF as "immune" to the theorem invites this response and may distract from the paper's core contribution.

**Recommendation:** Either develop the comparison seriously (showing that CR/CF can handle the relevant epistemic tasks without triggering analogous impossibility results) or remove it. A one-paragraph mention is the worst of both worlds: it invites attack without providing defense.

---

## Assessment of Engagement with STEELMAN-defenses.md

The STEELMAN document identified two defenses as "most dangerous": fragmentation and logical induction. The paper agrees and gives them extended treatment. However:

1. **Fragmentation steelman (Tier 3):** The steelman argues that fragmentation reveals the single-credence picture as a "modeling artifact." The paper's rebuttal does not adequately address this claim. If fragmentation is the *correct* Bayesian model of bounded agents, and the single-credence picture was always a simplification, then the paper's argument against "Bayesian epistemology" may be targeting the simplification rather than the theory.

2. **Logical induction steelman (Tier 3):** The steelman argues that logical induction reveals "what the computationally serious core of Bayesian rationality always was." The paper's response is essentially definitional: logical induction is not Bayesian because it does not use conditionalization. This is the weakest possible response to a steelman that explicitly argues for a broader conception of Bayesianism.

3. **Resource-rationality steelman (Tier 3):** The steelman's strongest move (redefining universality at the policy level) is not adequately addressed. The paper says this makes Bayesianism "engineering," but does not explain why policy-level universality is insufficient for epistemology.

4. **Idealization steelman (Tier 3):** The steelman's comparison to "complete consequence relations in logic" is addressed only indirectly. The paper says the Bayesian ideal is "non-self-applying," but does not explain why this is a worse problem for Bayesianism than for logic.

---

## Summary of Issues by Severity

### CRITICAL (2)
1. **Section 4:** The proof sketch of Theorem 4.5 has a gap regarding how global coherence forces inheritance of hardness results when the updater answers only polynomially many queries. The reduction needs to be made explicit.
2. **Section 7.4:** The argument against resource-rationality proves too much -- by the paper's criterion, no epistemology for bounded agents can be universal. The paper needs to identify what *specifically* is lost, not just that it is "not uniquely Bayesian."

### MODERATE (12)
1. **Abstract:** Target characterization ("universal, self-sufficient") may not be held by sophisticated Bayesians in the strong form attacked.
2. **Section 1:** "Self-sufficient" is never formally defined; risks being trivially false for every theory.
3. **Section 2:** The pi-digit example may concede too much to the Bayesian who restricts the proposition algebra.
4. **Section 3:** Average-case / smoothed complexity not engaged with.
5. **Section 4:** Philosophical significance of verification corollary overstated (local monitoring may suffice).
6. **Section 5:** Section title overpromises relative to the disjunctive conclusion.
7. **Section 5:** Solomonoff prior presented as "the" principled completion rather than one possible completion.
8. **Section 6:** The pragmatic objection (every epistemology needs extra-structural inputs) is not adequately defeated.
9. **Section 7.1:** The constitutive-ideal version of the idealization defense is not fully engaged.
10. **Section 7.2:** Fragmentation rebuttal is the weakest part; does not address whether local coherence in fragments is tractable.
11. **Section 7.5:** The "not Bayesian" criterion for logical induction is introduced too late and may appear gerrymandered.
12. **Section 8:** "Compounding" claim is informal and undemonstrated.

### MINOR (5)
1. **Section 1:** Opening example begs the question before the distinction has been drawn.
2. **Section 2:** Section is technically sound; no substantive complaints.
3. **Section 3:** No new results, as acknowledged.
4. **Section 4:** Arrow/CAP comparison should note the conditional nature of the result more explicitly.
5. **Section 9:** Popper/CF mention is too brief; invites attack without defense.

---

## Overall Assessment

The paper makes a genuine contribution. The No-Escape Theorem framing, the connection between catch-all/individuation/reversal and logical omniscience, and the systematic engagement with Bayesian defenses are all valuable. The paper is more careful and more honest about scope than most anti-Bayesian polemics.

However, from a sophisticated Bayesian perspective, the paper has two structural vulnerabilities:

1. **The target may be partially vacant.** The strongest Bayesian epistemologists (Earman, Howson, Titelbaum) may already concede much of what the paper argues. If so, the paper's contribution is showing *why* they had to retreat -- but the rhetoric of "refuting Bayesian epistemology" may overstate what is actually being defeated.

2. **The "self-sufficiency" criterion may be unsatisfiable.** If no epistemology can determine its own hypothesis spaces, evidence individuation, and application conditions without external input, then the paper's central demand is a standard no theory can meet. The paper needs to show either that (a) some epistemologies meet it, or (b) Bayesianism fails it in a *distinctive* way that other frameworks do not share.

Addressing the two CRITICAL issues and the strongest MODERATE issues would significantly strengthen the paper's argumentative force and make it much harder for a sophisticated Bayesian to deflect.
