# Consistency Review Pass 7 — Post-Cut (29k to 19.5k)

**Date:** 2026-04-03
**Scope:** Sections 00–08. Cross-references, numerical claims, orphaned content, citation/reference matching.

---

## 1. Verification Scripts

All three scripts pass:

| Script | Result |
|:---|:---:|
| `check_divergence_theorem.py` | PASS (all 4 checks) |
| `check_examples.py` | PASS (all 3 checks) |
| `check_undetectability.py` | PASS (all 5 checks) |

No numerical claims in the paper are contradicted by the verification scripts.

---

## 2. Cross-Reference Audit

### All section numbers that exist

| Section | Title | File |
|:---|:---|:---|
| 1.1–1.5 | The Evidence Individuation Problem | 01-setup.md |
| 2.1–2.6 | The Foundational Incompleteness | 02-the-gap.md |
| 3.1–3.6 | Unbounded Posterior Divergence | 03-the-fragility.md |
| 4.1–4.5 | Evidence Individuation in Practice | 04-examples.md |
| 5.1–5.5 | Bayesian Defenses and Why They Fail | 05-rebuttals.md |
| 6.1–6.5 | Both Inputs Are Underdetermined | 06-connections.md |
| 7.1–7.3 | Computational Demonstrations | 07-computational-demos.md |
| 8.1–8.5 | Conclusion | 08-conclusion.md |

### Cross-references found — all valid

Every `Section X.Y` reference in the text points to a section that exists. No stale references to removed section numbers were found.

### Demo references — all valid

Only "Demo 1" and "Demo 2" are referenced in the paper body (06-connections.md line 15, 08-conclusion.md line 7, 06-connections.md line 72). Both exist as Sections 7.1 and 7.2 respectively. No references to "Demo 3" or "Demo 4" appear in the paper text (the supplementary demos 3 and 4 are mentioned only in 07-computational-demos.md Section 7.3 as supplementary code, not by "Demo N" naming).

### Roadmap (01-setup.md line 111) — valid

> "Section 2 develops the Gap argument. Section 3 develops the Fragility argument with formal results. Section 4 presents worked examples. Section 5 considers Bayesian defenses. Section 6 connects to the catch-all collapse. Section 7 presents computational demonstrations. Section 8 concludes."

All eight sections exist and match this description.

---

## 3. Issues Found

### ISSUE 1 (Medium): Broken forward reference in Section 3.5

**Location:** 03-the-fragility.md, lines 153 and 161

Section 3.5 opens with "We present three examples" but only one example (Medical Diagnosis) appears in this section. The closing paragraph says:

> "Further quantitative examples — news cascades (19pp gap) and meta-analysis with overlapping cohorts (precision inflated 3.4x) — are developed in Section 4."

**Problem:** The meta-analysis example is NOT developed in Section 4. Section 4 contains Medical Diagnosis (4.1), News Cascades (4.2), Gravitational Lensing (4.3), Electromagnetism (4.4), and Summary (4.5). The meta-analysis is only mentioned in the Section 4 transition paragraph (line 29) as being in "supplementary materials."

**Fix options:**
- (a) Change "three examples" to "one example" and revise the forward reference to say "news cascades (19pp gap, developed in Section 4) and meta-analysis with overlapping cohorts (precision inflated 3.4x, in supplementary materials)."
- (b) Or simply: "We present one example here; further examples are developed in Section 4 and the supplementary materials."

### ISSUE 2 (Low): Missing citation — Stegenga and Menon (2017) in Section 1 references

**Location:** 01-setup.md, line 92 (in-text citation) vs. lines 113–131 (references)

Stegenga and Menon (2017) is cited in Section 1.4 body text but is absent from the Section 1 references list. (It is correctly listed in the Section 5 references.)

**Fix:** Add to 01-setup.md references:
```
- Stegenga, Jacob, and Tarun Menon (2017). "Robustness and Independent Evidence." *Philosophy of Science* 84(3): 414--435. DOI: [10.1086/692145](https://doi.org/10.1086/692145)
```

### ISSUE 3 (Low): Orphaned references — listed but never cited in section body

| File | Orphaned Reference | Notes |
|:---|:---|:---|
| 01-setup.md | Bogen, James. "Theory and Observation in Science." | Not cited anywhere in Section 1 text. Likely from a removed paragraph about theory-ladenness. |
| 01-setup.md | Talbott, William (2008). "Bayesian Epistemology." | The SEP is referenced generically on line 15 but not by author name. If the generic "Stanford Encyclopedia of Philosophy" reference is intended to cite Talbott, it should say so explicitly. |
| 01-setup.md | Moretti, Luca, and Ken Akiba (2007). | Not cited in Section 1 text. Cited in Section 2 (02-the-gap.md) where it is also listed. |
| 02-the-gap.md | Garber, Daniel (1983). | Not cited in Section 2 text. Likely from a removed discussion of the old evidence problem. |
| 03-the-fragility.md | Fitelson, B. (2001). | Not cited in Section 3 text. (Cited in Sections 1, 2, and 5.) |
| 03-the-fragility.md | Senn, S. (2009). | Not cited in Section 3 text. Likely from a removed meta-analysis discussion. |
| 08-conclusion.md | Becker, B. J. (2000). | Not cited in Section 8 text. Likely from a removed meta-analysis discussion. |
| 08-conclusion.md | Hurlbert, S. H. (1984). | Not cited in Section 8 text. (Cited in Section 3.) |

**Fix:** Remove orphaned references from each section's reference list, or re-add the in-text citations if the references are still relevant.

### ISSUE 4 (Cosmetic): Supplementary materials do not exist yet

**Location:** 04-examples.md lines 29 and 48; 06-connections.md line 68; 07-computational-demos.md line 65

Four references to "supplementary materials" appear in the paper. No supplementary materials file exists in the paper directory. This is not a broken cross-reference (the references are to material to be written), but it should be tracked.

---

## 4. Numerical Claims Audit

All numerical claims match verification script output:

| Claim | Location | Verified Value | Match? |
|:---|:---|:---|:---:|
| >95pp divergence | Abstract, 1.1, 8.1 | 95.45pp | Yes |
| Alice 61%, Bob 94% (medical, pi=0.15) | 1.2 | 61.08%, 94.35% | Yes |
| 33pp gap (medical, pi=0.15) | 1.2 | 33.27pp | Yes |
| Alice 81%, Bob ~100% (news) | 1.2 | 80.95%, ~100% | Yes |
| 19pp gap (news) | 1.2, 4.2, 6.5 | 19.05pp | Yes |
| 496,060 configurations (CIC sweep) | 3.3 | 496,060 | Yes |
| Alice 22%, Bob 67% (medical, pi=0.05) | 3.5, 4.1, 7.2 | 21.79%, 66.70% | Yes |
| 45pp gap (medical, pi=0.05) | 3.5, 4.1, 7.2 | 44.9pp | Yes |
| Alice 48%, Bob 87% (medical, pi=0.15) | 3.5 | 48.30%, 87.04% | Yes |
| 39pp gap (medical, pi=0.15, p=0.80) | 3.5 | 38.7pp | Yes |
| Precision inflated 3.4x (meta-analysis) | 3.5 | 3.40x | Yes |
| 30pp Demo 1 gap | 7.1, 6.2, 8.1 | 30.0pp | Yes |
| 44.9pp Demo 2 gap | 7.2 | 44.9pp | Yes |
| Alice LLR = 0.8473 | 3.6 | 0.8473 | Yes |
| Bob LLR ratio n=500/n=10 = 50 | 3.2, 3.6 | 50.0000 | Yes |
| Calibration error < 0.15 | 3.4 | 0.078 | Yes |

---

## 5. Summary

| Category | Count |
|:---|:---:|
| Broken cross-references | 0 |
| Orphaned section/demo references | 0 |
| Broken forward references | 1 (Section 3.5 to Section 4 re meta-analysis) |
| Missing citations | 1 (Stegenga and Menon 2017 in Section 1) |
| Orphaned references (listed, never cited) | 8 across 4 files |
| Numerical mismatches | 0 |
| Missing supplementary materials | 1 (referenced but not yet written) |

**Verdict:** The cut was clean. No section numbers are broken, no demo references are orphaned, and all numerical claims match the verification scripts. The one substantive issue is the Section 3.5 claim of "three examples" with a forward reference to meta-analysis "in Section 4" when that example was apparently moved to supplementary materials during the cut. The citation and orphaned-reference issues are minor cleanup.
