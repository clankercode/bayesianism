# Math Review: *The Smuggling Theorem*

## Scope Checked

Read all section files in `papers/ibe-smuggling/paper/`:

- `00-abstract.md`
- `01-introduction.md`
- `02-henderson-lipton.md`
- `03-smuggling-theorem.md`
- `04-transparency.md`
- `05-defense-inverted.md`
- `06-connections.md`
- `07-conclusion.md`

Checked demo scripts in `papers/ibe-smuggling/demos/`:

- `smuggling_paper_numbers.py`
- `smuggling_construction.py`
- `smuggling_construction_v2.py`

## Overall Verdict

**INVALID — FIXABLE.**

The worked numerical example in Section 3 is mostly correct, and theorem parts (i) and (ii) are basically salvageable once the parameter assumptions are tightened. The main problem is theorem part (iii): as written and proved, it does **not** establish a smuggling-specific result. It is mathematically trivial once the prior is allowed to vary, so the paper's strongest conclusion ("the posterior is a free parameter", "the data do not constrain the conclusion") is not currently supported by the proof.

## What Checked Out

- The core Section 3.3 example is numerically correct for `pi = 0.20`, `p_D = 0.75`, `p_notD = 0.25`, `delta = 0.10`, `n = 5`.
- Alice: likelihood ratio `~3.000`, posterior `42.9%`.
- Bob: likelihood ratio `~69.1646`, posterior `94.5%`.
- Gap: `51.7` percentage points.
- Opposite-conclusion prior thresholds at `n = 5` are correct: Bob crosses `0.5` at `pi ~= 0.0143`, Alice at `pi = 0.2500`.
- The asymptotic gap for `pi = 0.20` is correctly `57.1` percentage points.
- Section 3.4's quoted decomposition numbers for the chosen `0.15` vs `0.25` prior comparison are correct:
  - full gap `61.2pp`
  - individuation-only gap `51.7pp`
  - prior-only gap with Alice's individuation `15.4pp`
  - prior-only gap with Bob's individuation `3.4pp`
  - ratios `3.4x` and `15.2x`
- The LLR growth claims in Section 3.2 are correct for the stated parameterization:
  - Bob/Alice LLR ratio at `n=5`: `3.86`
  - at `n=10`: `7.71`
  - at `n=50`: `38.56`
- `papers/ibe-smuggling/demos/smuggling_paper_numbers.py` reproduces the headline arithmetic correctly.

## Issues

### CRITICAL

#### 1. Theorem part (iii) is mathematically trivial and does not prove the paper's headline claim

- **Location:** `papers/ibe-smuggling/paper/03-smuggling-theorem.md:119-147`, especially `:131-139`
- **Problem:** Part (iii) says that for any target posterior `T in (0,1)` there exists a prior and a choice of individuation giving a posterior within `epsilon` of `T`, and concludes that the posterior is a "free parameter" not constrained by the data. But once the prior is allowed to vary, this is true in ordinary one-model Bayesianism with no smuggling at all. For any fixed likelihood ratio `LR > 0`, the posterior

  `T = LR*pi / (LR*pi + 1 - pi)`

  is solved exactly by

  `pi = T / (LR*(1 - T) + T)`.

  So part (iii) does not show anything distinctive about explanatory framework choice or evidence individuation. It only shows the standard fact that varying the prior lets you hit any posterior in `(0,1)`.
- **Impact:** The strongest theorem claim and the paper's strongest mathematical rhetoric do not follow. In particular, "the posterior is a free parameter controlled by the explanatory framework" and "the data do not constrain the conclusion" are not established by the proof as written.
- **Fix:** Drop part (iii), or replace it with a genuinely smuggling-specific claim. The natural stronger target would hold **with prior fixed** (or with priors restricted to a narrow justified class), showing how much posterior movement is attributable solely to individuation/model choice.

### MODERATE

#### 2. The theorem statement is missing a needed nondegeneracy assumption

- **Location:** `papers/ibe-smuggling/paper/03-smuggling-theorem.md:121-139`
- **Problem:** The proof of part (i) uses `log(p_D / p_notD)` and part (ii) uses the limit `p_notD / (p_D + p_notD)`, but the theorem assumes only `p_D > p_notD` and `delta in (0, 0.5)`. This still allows `p_notD = 0`, where the proof becomes undefined and the asymptotic argument changes.
- **Impact:** The theorem is not correctly stated on its advertised parameter space.
- **Fix:** State explicit conditions such as `0 < p_notD < p_D <= 1` (or `0 < p_notD < p_D < 1` if you want full nondegeneracy).

#### 3. Cross-section summaries misdescribe the formal setup of Section 3

- **Location:** `papers/ibe-smuggling/paper/02-henderson-lipton.md:104`, `papers/ibe-smuggling/paper/07-conclusion.md:9`
- **Problem:** These summaries say Section 3 is a case where the agents have "different IBE-inspired priors" and then reach opposite conclusions. But the main construction in Section 3 explicitly fixes the same prior and introduces different priors only later as a decomposition exercise.
- **Impact:** This blurs the actual argumentative structure. The reader is told the theorem establishes a prior-plus-individuation result, but the formal centerpiece is really a same-prior individuation result plus a later parameter-specific decomposition.
- **Fix:** Rewrite the summaries to say: Section 3 first proves a same-prior divergence from different individuations, then adds a separate decomposition with modest prior differences.

#### 4. Notation is not consistent across sections

- **Location:** `papers/ibe-smuggling/paper/01-introduction.md:3,27`, `papers/ibe-smuggling/paper/02-henderson-lipton.md:9-17,74`, `papers/ibe-smuggling/paper/03-smuggling-theorem.md:9,121`, `papers/ibe-smuggling/paper/07-conclusion.md:3`
- **Problem:** In Sections 1, 2, and 7, `D` denotes the **data/evidence** in Bayes' theorem. In Section 3, `D` is reused for the **disease hypothesis**. Since Section 3 is supposed to formalize the earlier discussion, this reuse is confusing.
- **Impact:** The cross-sectional argument is harder to follow than it needs to be, especially around formulas of the form `P(D | H)` versus `P(H | D)`.
- **Fix:** Rename the disease hypothesis in Section 3 to something else, e.g. `H_dis`, and reserve `D` or `E` for evidence/data throughout.

#### 5. The demo directory is not cleanly aligned with the paper

- **Location:** `papers/ibe-smuggling/demos/smuggling_construction.py`, `papers/ibe-smuggling/demos/smuggling_construction_v2.py:106-120,230-240`
- **Problem:** `smuggling_construction.py` is an older setup whose own output does **not** support the current paper's central line; in its primary scenario, prior-only effects exceed individuation-only effects. `smuggling_construction_v2.py` is closer to the current paper, but still contains scratch comments such as "Wait this is wrong" and "Hmm need to think about this", plus a full-smuggling example that sets Alice's prior to `0.00`, which falls on the boundary rather than staying inside the open interval used in the theorem.
- **Impact:** A reader checking the demos will find stale and partially exploratory scripts rather than a clean computational appendix for the published argument.
- **Fix:** Keep `smuggling_paper_numbers.py` as the authoritative replication script, and either delete/archive the older exploratory scripts or relabel them clearly as exploratory notebooks rather than paper support.

### MINOR

#### 6. Section 3.5's prose overstates what parts (i) and (ii) actually prove

- **Location:** `papers/ibe-smuggling/paper/03-smuggling-theorem.md:147,185`
- **Problem:** Even if parts (i) and (ii) are repaired, they prove asymptotic divergence and opposite-conclusion intervals under model disagreement. They do not by themselves prove the stronger prose claim that "the data do not constrain the conclusion."
- **Impact:** The rhetoric currently outruns the mathematics.
- **Fix:** Weaken to something like: the posterior is highly model-sensitive because the explanatory framework fixes the likelihood channel through individuation.

#### 7. The wording "more extreme posterior" is imprecise

- **Location:** `papers/ibe-smuggling/paper/03-smuggling-theorem.md:127`
- **Problem:** Part (i) proves `P_fact > P_joint` for all-positive data, not a general notion of "more extreme" in every sense.
- **Impact:** Minor ambiguity.
- **Fix:** Say explicitly: "For all-positive data, the factored model yields a strictly larger posterior for disease."

#### 8. `smuggling_paper_numbers.py` contains a weak "sensitivity" diagnostic

- **Location:** `papers/ibe-smuggling/demos/smuggling_paper_numbers.py:260-281`
- **Problem:** The block labeled as a search for a prior gap matching the individuation gap immediately returns the full interval `[0.001, 0.999]`, so it is not really estimating a meaningful minimum prior spread.
- **Impact:** This does not affect the paper's quoted numbers, but it weakens the demo as documentation.
- **Fix:** Replace it with an actual optimization/search, or remove that block.

## Bottom Line

- **Question 1:** Is the Smuggling Theorem correctly stated and proved?
  - **Answer:** Not as written. Parts (i) and (ii) are mostly correct once assumptions are tightened; part (iii) is not a nontrivial theorem about smuggling.
- **Question 2:** Are the probability calculations correct?
  - **Answer:** Yes, for the Section 3 worked example and the quoted decomposition numbers.
- **Question 3:** Is notation consistent across sections?
  - **Answer:** No. `D` is overloaded in a way that should be cleaned up.
- **Question 4:** Are the numerical claims correctly computed?
  - **Answer:** Yes, the headline numbers I checked are correct.
- **Question 5:** Are the demos okay?
  - **Answer:** `smuggling_paper_numbers.py` is good; the other two scripts are exploratory/stale and should not be treated as clean support for the paper in their current state.
- **Question 6:** Are there hidden assumptions or edge cases?
  - **Answer:** Yes. The theorem needs an explicit `p_notD > 0` assumption, and several of the strongest prose claims need to be weakened unless a stronger fixed-prior result is proved.
