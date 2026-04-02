# Review: Additions Check (April 2026)

Date: 2026-04-02

## Scope

Verification pass on ~700 words added in three locations:
- `paper/04-failed-defenses.md` — rescue/retreat criterion subsection (§4.15) and addition to §4.7
- `paper/07-conclusion.md` — structural over-promising argument and likelihoodism comparison (§7.3)

---

## Check 1: Royall (1997) and Sober (2008) Citations

**04-failed-defenses.md**
- Both cited in text at lines 212 (§4.7 Partial Validity addition) and 417 (§4.15 rescue/retreat criterion).
- Sober (2008) was present in the references list.
- **Issue found and fixed**: Royall (1997) was missing from the references list. Added entry: `Royall, R. M. (1997). *Statistical Evidence: A Likelihood Paradigm*. London: Chapman and Hall.`

**07-conclusion.md**
- Both cited in §7.3 text.
- Both present in the references list (lines 54–55). No action needed.

---

## Check 2: Rescue/Retreat Criterion (§4.15)

The criterion is stated explicitly and clearly: a response counts as a *rescue* (not merely a retreat) if it delivers "epistemically actionable guidance not achievable by simpler means — specifically, not achievable by likelihoodism." This is a functional/distinctiveness criterion, not a taxonomic one.

Consistency with debate tree resolution: the criterion correctly focuses on whether the distinctively Bayesian apparatus (priors over exhaustive partition, catch-all likelihoods, absolute posteriors, conditionalization) produces usable outputs *beyond* what likelihood ratios already provide. Corollary 4 is cited as the key structural constraint. The criterion is clearly operationalized and the fourteen defenses are assessed against it. Two objections (nuisance parameters; likelihoodism's incompleteness) are addressed inline. **No issues.**

---

## Check 3: Likelihoodism Description (§4.7 and §7.3)

Both locations describe likelihoodism accurately:
- Delivers relative evidential rankings via likelihood ratios $P(E \mid H_1)/P(E \mid H_2)$
- Requires no priors, no catch-all likelihoods, no exhaustive partitions
- Explicitly noted as intentionally incomplete: addresses evidence, not belief or action
- Used diagnostically (minimum surviving epistemic output), not prescriptively

The §4.7 addition correctly notes that imprecise Bayesianism converges on the same usable output as likelihoodism in open-world settings (determinate likelihood ratios plus indeterminate absolute credences). The §7.3 addition makes the same point from the conclusion side. The two passages are consistent with each other. **No issues.**

---

## Check 4: Structural Over-Promising Argument (§7.3)

The argument is clear and correctly located in the formalism rather than in the behavior of advocates. Key moves:

1. The over-promising is "built into the formalism itself" — not attributed solely to Jaynes or Yudkowsky.
2. Bayes' theorem structurally commits to delivering determinate credences from its inputs; in open-world settings the required inputs (catch-all likelihoods) do not exist.
3. A modest Bayesian who never makes ambitious claims still inherits this gap when she applies the formalism to open-world theory choice.

This correctly captures that the critique is of the structural commitment of the formalism, not of any individual advocate's claims. **No issues.**

---

## Check 5: Verification Scripts

Both scripts pass cleanly:

```
.venv/bin/python demos/shared/test_engine.py
→ All tests passed.

.venv/bin/python verification/check_propagation_formal.py
→ ALL THEOREMS AND COROLLARIES VERIFIED SUCCESSFULLY
```

Posterior Indeterminacy Theorem, Corollaries 1–4, normalization, and Lipschitz continuity all verified. Nothing broke. **No issues.**

---

## Summary of Actions

| Item | Status |
|------|--------|
| Royall (1997) in 04-failed-defenses.md references | **Fixed** (was missing, now added) |
| Sober (2008) in 04-failed-defenses.md references | OK (already present) |
| Royall (1997) and Sober (2008) in 07-conclusion.md references | OK |
| Rescue/retreat criterion clarity and consistency | OK |
| Likelihoodism description accuracy | OK |
| Structural over-promising argument clarity | OK |
| Verification scripts | Both pass |
