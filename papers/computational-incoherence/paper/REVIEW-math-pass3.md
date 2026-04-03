# Math/Proof Review (Pass 3): "Computational Incoherence"

**Reviewer role:** Math/proof checker (Round 3)  
**Date:** 2026-04-03  
**Sections reviewed:** 03 (changed paragraphs), 04 (adversarial paragraph changes in 4.3, new Thorstad paragraph in 4.6), 06 (changed paragraphs), 07 (changed paragraphs)  
**Prior reviews:** REVIEW-math.md (Round 1), REVIEW-math-pass2.md (Round 2)

---

## Summary

Pass 2 found 0 CRITICAL, 1 MODERATE (M6), 2 MINOR issues. The MODERATE issue concerned the adversarial construction in Section 4.3 not explicitly stating that the adversary's audit queries are polynomial in number. Two clarifications were added to the adversarial paragraph, and several other changes were made across Sections 03, 04, 06, and 07.

**Result: 0 CRITICAL, 0 MODERATE, 1 MINOR (new). The M6 fix is mathematically sound. No new formal claims require correction.**

---

## M6 Resolution: Adversarial Paragraph in Section 4.3

### What changed

Two insertions were made to the adversarial construction paragraph in the proof sketch of Theorem 4.5:

1. **New sentence:** "The adversary need not know the true posterior to enforce this. It suffices that the coherence constraint forces the updater to commit to a specific value for $P(X \mid E)$, and responsiveness then requires that value to be on the correct side of the threshold whenever the true posterior is sufficiently far from $t$."

2. **New parenthetical:** "(The adversary's checking sequence is polynomial in size, so no additional computational concern arises from the verification.)"

3. **Modified sentence:** "If the updater returned a value inconsistent with *its own committed posterior*" (changed from "inconsistent with the true posterior").

### Verification

#### Insertion 1: "The adversary need not know the true posterior to enforce this."

**Valid.** This is an important clarification of the reduction's logic. The adversarial construction works as an oracle reduction: the adversary poses queries, and the updater's own properties (coherence + responsiveness) do the work. Specifically:

- The adversary does not need to know $P_D(X \mid E)$ to pose the query $(D, E, X)$ with threshold $t$.
- Global coherence is a property the updater claims to satisfy by assumption. It constrains the updater's output deterministically: once $U(D,E,X)$ is committed, $U(D,E,\neg X) = 1 - U(D,E,X)$ is forced. The adversary merely exploits that constraint; it does not need to verify it against the true posterior.
- Responsiveness is also a property of $U$ by assumption. If $|P_D(X \mid E) - t| \ge \gamma$, the updater must land on the correct side. The adversary does not need to know which side that is -- the *existence* of the constraint suffices for the reduction to work. The reduction argument shows that *if* $U$ has all three properties, *then* the adversary can extract a solution to an NP-hard problem, yielding a contradiction.

The follow-up sentence ("It suffices that the coherence constraint forces the updater to commit to a specific value...") correctly identifies the mechanism: coherence pins $U(D,E,X)$ to a single value (because the map $\varphi \mapsto U(D,E,\varphi)$ must extend to a probability measure), and responsiveness then constrains where that value can fall relative to the true posterior.

**No issues.**

#### Insertion 2: "(The adversary's checking sequence is polynomial in size...)"

**Valid.** This directly addresses M6. The adversary's checking protocol consists of:

- One query on $X$ (the target query).
- One query on $\neg X$ (complementation check: does $U(D,E,X) + U(D,E,\neg X) = 1$?).
- Optionally, queries on $X \wedge Y$ and $X \wedge \neg Y$ for a suitable auxiliary $Y$ (additivity check: does $U(D,E,X) = U(D,E,X \wedge Y) + U(D,E,X \wedge \neg Y)$?).

This is O(1) queries -- a constant number per target node $X$. Each query is polynomial-size (the formulas $\neg X$, $X \wedge Y$, $X \wedge \neg Y$ are all polynomial in the size of $X$ and $Y$). So the total checking is polynomial in the input size. The parenthetical's claim is correct.

**No issues.**

#### Modification 3: "inconsistent with its own committed posterior"

**Valid.** This is a better formulation than the previous "inconsistent with the true posterior." The argument's logic is:

1. Coherence forces $U(D,E,X)$ to be the marginal of some probability measure (the updater's committed posterior).
2. Responsiveness forces that committed value to be on the correct side of $t$ when $|P_D(X \mid E) - t| \ge \gamma$.
3. Therefore, the committed posterior must track the true posterior to within $\gamma$ accuracy in the relevant decision sense.

The old phrasing ("inconsistent with the true posterior") was slightly misleading because the adversary checks consistency with the updater's *own* committed distribution, not with the true posterior directly. The new phrasing correctly distinguishes between these two things. The argument then works because coherence forces internal consistency of the updater's answers, and responsiveness forces external accuracy relative to the true posterior. These are two separate constraints, and the new text correctly separates them.

**No issues.**

### M6 Verdict: RESOLVED

The two insertions and the modified sentence are all mathematically sound. The adversarial paragraph is now fully explicit about: (a) why the adversary does not need knowledge of the true posterior, (b) how coherence alone constrains the updater's commitments, (c) why the checking sequence is polynomial, and (d) how the responsiveness gap then inherits the Dagum-Luby hardness.

---

## New Material in Section 4.6: Thorstad Paragraph

### What was added

A new paragraph after the "frictionless-plane ideal" discussion:

> "This verification impossibility also distinguishes the present argument from the complexity-coherence trade-off documented by Thorstad (2025). Thorstad shows that bounded agents face trade-offs between cognitive complexity and coherence, and draws normative conclusions about how those trade-offs should be managed. But his framing presupposes that agents can at least measure or compare their distance from coherence. The PSAT result removes that presupposition. The claim is not merely that coherence is costly to achieve but that compliance with the norm is not generally verifiable by the agents to whom it is addressed."

### Verification

This paragraph makes one formal claim that needs checking: that the PSAT NP-completeness result (Theorem 4.10) implies that compliance with the coherence norm is "not generally verifiable by the agents to whom it is addressed."

**Assessment: Valid.** The inference chain is:

1. PSAT is NP-complete (Theorem 4.10, verified in Pass 1 and Pass 2).
2. An agent checking whether her own credence assignment is globally coherent is solving a PSAT instance.
3. Under P $\neq$ NP, there is no polynomial-time algorithm for PSAT in the worst case.
4. Therefore, bounded (polynomial-time) agents cannot generally verify their own coherence.

The claim that this "distinguishes the present argument from Thorstad" is a philosophical positioning claim, not a formal one. It is not within scope of a math review, but I note that the logical structure is clear: if Thorstad presupposes measurability of distance-from-coherence, and PSAT shows that even the binary question (coherent or not?) is NP-complete, then the present argument is strictly stronger in that specific dimension.

**No issues.**

---

## New Material in Section 3.6: Thorstad Paragraph and Average-Case Paragraph

### Changes

1. **New Thorstad paragraph** inserted into Section 3.6, referencing Thorstad (2025) and positioning the paper's claim as stronger than Thorstad's trade-off framing.

2. **New average-case paragraph** addressing the objection that worst-case hardness may not apply to "natural" instances, with a reference to Spielman and Teng (2004) on smoothed analysis.

### Verification

**Thorstad paragraph:** Contains no new formal claims. The paragraph correctly describes the relationship: Thorstad documents a trade-off; this paper argues for an impossibility. The distinction between "trade-off to be managed" and "impossibility to be confronted" is philosophical, not mathematical. No formal issues.

**Average-case paragraph:** The claim about smoothed analysis is stated carefully: "smoothed analysis has shown that some NP-hard problems become tractable under mild perturbation of the input (Spielman and Teng 2004)." This is correct. Spielman and Teng showed this for the simplex method (linear programming). The paragraph does not overclaim -- it concedes that average-case considerations "have genuine force in restricted domains" while arguing that worst-case is the right benchmark for a *universal* epistemology. This is an argument about which complexity measure is epistemologically appropriate, not a formal claim that could be mathematically wrong.

**No issues.**

---

## Changes in Section 6

### Changes

1. Citation key updated from "Kaye 2026a" to "Kaye 2026b" (two instances). This is a bibliographic change, not a formal one. No math impact.

2. Removed "see also the formal-claims review for this paper" from the co-NP-completeness discussion. This is a self-reference cleanup. No math impact.

3. **New paragraph in Section 6.4 (Response):** "Moreover, Bayesianism is uniquely sensitive to individuation errors in a way that not every epistemology is. Because Bayesian updating requires precise quantitative likelihoods, even small individuation mistakes -- treating two correlated observations as independent, or failing to recognize a redescription -- propagate into large posterior divergences. The companion paper demonstrated divergences exceeding 95 percentage points from exactly this kind of error. By contrast, an epistemology organized around qualitative hypothesis testing or refutation does not require precise likelihoods and so is not hostage to the same quantitative sensitivity."

4. Removed Earman (1992) from references. Bibliographic cleanup.

### Verification of new paragraph

The new paragraph in 6.4 makes one implicit formal claim worth checking: that Bayesian updating is more sensitive to individuation errors than qualitative epistemologies because it requires precise quantitative likelihoods.

**Assessment: Valid as a comparative claim.** The argument structure is:

- Bayesian updating computes $P(H \mid E) = P(H \wedge E)/P(E)$, which requires exact numerical likelihoods.
- Individuation errors (treating dependent evidence as independent, or double-counting) directly corrupt the likelihood computation.
- The companion paper demonstrated that this corruption can produce 95.5-percentage-point posterior divergences. This is a verified quantitative result (confirmed in Pass 2).
- By contrast, a qualitative epistemology that assesses hypotheses as "refuted" or "not yet refuted" does not compute likelihoods and so the same class of individuation error does not produce a quantitative divergence.

The comparative claim is carefully hedged ("is not hostage to the same quantitative sensitivity") rather than claiming qualitative epistemologies are immune to all individuation problems. That hedging is appropriate -- qualitative epistemologies face their own individuation questions, but the *specific* failure mode of quantitative posterior divergence is tied to the Bayesian machinery.

**No issues.**

---

## Changes in Section 7

### Changes

1. **Section 7.1 (Idealization Defense):** Two new paragraphs added about Dutch book arguments and the holistic nature of Bayesian coherence.

2. **Section 7.2 (Fragmentation):** Expanded the "second" point to address the local-tractability response. Also restructured the "third" point to explicitly answer the local-tractability response.

3. **Section 7.4 (Resource-Rational Analysis):** Page-number corrections (pp. 1-2 to pp. 171-172; pp. 7-8 to pp. 177-178). New clarification paragraph about within-model vs. cross-model agent-independence.

4. **Section 7.6:** Expanded the Critical Fallibilism comparison paragraph to acknowledge that non-Bayesian epistemologies face their own computational challenges.

5. **Citation updates:** Elga and Rayo DOI added; Icard DOI added; Popper citation standardized.

### Verification of new formal or semi-formal claims

**Section 7.1 (Dutch book paragraph):** The claim that "a pragmatic argument has action-guiding force only if the agent can identify the states she should avoid" is a philosophical claim about the structure of pragmatic justification, not a mathematical one. It correctly links to the PSAT result: if the agent cannot tractably check coherence (NP-complete), the Dutch book argument's pragmatic force is undermined. The logical connection is sound.

The claim about logical validity being "locally applied" (checking individual inference steps) while Bayesian coherence is "holistic" (requiring joint consistency) is a correct structural observation. Proof checking is in P (verify each step), while PSAT is NP-complete (verify global probabilistic consistency). This comparison is mathematically apt.

**Section 7.2 (Fragmentation expansion):** The expanded text adds: "A fragmentarian may respond that each active fragment is deliberately restricted to a small, tractable subclass of propositions, so that local coherence within a fragment is computationally easy even if global coherence is not. That is true as far as it goes: local coherence over a handful of salient propositions may well be polynomial."

This is correct. PSAT over $m$ propositions with $n$ atoms requires checking feasibility of a linear program with $2^n$ variables (one per world). When both $m$ and $n$ are small constants (a "handful"), this is polynomial (indeed constant). The text correctly concedes this and then argues that the meta-problem (assessing whether the *collection* of fragments is adequate) reintroduces computational difficulty. That meta-level argument is philosophical rather than formal, so it is outside the scope of strict math checking, but its logical structure is sound.

**Section 7.4 (Resource-rationality clarification):** The new paragraph distinguishes within-model inference (agent-independent) from cross-model selection (agent-dependent). The claim that "within a given model class, two statisticians with the same model, data, and prior will arrive at the same posterior" is mathematically correct -- Bayes' theorem is deterministic given the model, data, and prior. The claim that architecture-dependence arises at the model-selection level is a philosophical point, not a formal one.

**No issues with any of the Section 7 changes.**

---

## New Issue Found in Pass 3

### MINOR (1 new issue)

| ID | Section | Issue |
|----|---------|-------|
| m12 | 4.3 (Thm 4.5 adversarial paragraph) | The new text says "the coherence constraint forces the updater to commit to a specific value for $P(X \mid E)$." Strictly, this should be $U(D,E,X)$ -- the updater commits to a specific value for its *own* output on $X$, which coherence then constrains to behave as a probability. Writing $P(X \mid E)$ here conflates the updater's committed value with the true posterior. The rest of the paragraph correctly distinguishes these (the preceding sentence says "the adversary need not know the true posterior"), so the intent is clear, but the notation is slightly inconsistent with the careful convention established in Section 4.1 where $P_D(\varphi \mid E)$ denotes the true posterior and $U(D,E,\varphi)$ denotes the updater's output. |

---

## Pass 2 Issues: Status

| ID | Severity | Status | Notes |
|----|----------|--------|-------|
| M6 | MODERATE | **RESOLVED** | Polynomial-size checking sequence now explicitly stated. Adversary-knowledge clarification added. See detailed analysis above. |
| m10 | MINOR | OPEN | Low priority; cosmetic phrasing point about "checking" vs. definitional constraint. |
| m11 | MINOR | OPEN | Non-issue on re-examination (valid Python idiom). |

---

## Overall Verdict

**VALID WITH MINOR ISSUES.** All changes are mathematically sound. The M6 resolution is correct and complete. The new material in Sections 03, 04, 06, and 07 introduces no new formal claims that are incorrect. The one new MINOR issue (m12) is a notation inconsistency that does not affect the argument's validity. The paper's formal apparatus remains sound throughout.
