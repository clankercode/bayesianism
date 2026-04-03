# Final Honesty and Citation Check

**Date**: 2026-04-03 (final pass, post-reframing)

---

## 1. Point-of-Use Citations: Status

| Source | In Sec 1.4 survey? | In body at point of use? | Verdict |
|---|---|---|---|
| Pollock | Yes | **Yes** -- Sec 2 opening (line 3): "most directly by Pollock, who argues..." | FIXED |
| Novack | Yes | **Yes** -- Sec 2.1 (line 25): "Novack (2007) demonstrated a closely related point..." | FIXED |
| Jones | Yes | **Yes** -- Sec 2.3 (line 82): "Jones (2018) demonstrates that Analysis of Competing Hypotheses..." | FIXED |
| Gelman & Shalizi | Yes | **Yes** -- Sec 5.4 (line 69): "The strongest version of this defense appeals to the Bayesian workflow described by Gelman and Shalizi (2013)..." | FIXED |
| Stegenga & Menon | Yes | **Yes** -- Sec 5.1 (line 9): "Stegenga and Menon (2017) further complicate the picture..." | FIXED |
| Earman | Yes | **Yes** -- Sec 2.1 (line 9), Sec 2.4 (line 124 with pp. 132--133), **and** Sec 3.1 (line 42): "the formal counterpart of Earman's (1992, pp. 132--133) observation..." | FIXED |
| Bikhchandani et al. | N/A | **Yes** -- Sec 4.2 opening (line 23): "formalised by Bikhchandani, Hirshleifer, and Welch (1992)" | FIXED |

**All seven flagged citations are now present at point of use.** No remaining gaps among the HIGH-priority items from the previous review.

---

## 2. "We Show" / Overclaiming Audit

Every instance of strong novelty language in Sections 00--08, checked against whether the claim is actually novel:

| Location | Language | Already known? | Verdict |
|---|---|---|---|
| Abstract | "This paper unifies and formalises these scattered observations" | Synthesis claim | HONEST -- explicitly frames as unification, not discovery |
| Abstract | "adds new formal fragility results" | Novel | HONEST |
| Sec 1.4 | "Our contribution is threefold: (1) we unify...(2) we provide formal fragility results...(3) we connect" | Mixed | HONEST -- correctly delineates prior art from novel |
| Sec 2.5 | "we show that *evidence* individuation affects posterior probabilities" | The qualitative point is known (pseudoreplication); the formal Bayesian framing is new | HONEST -- preceded by "Where Moretti and Akiba showed..., we show..." which positions it as extension |
| Sec 2.6 | "We have argued for a single thesis: Bayesian epistemology...is foundationally incomplete" | Synthesis | BORDERLINE -- no predecessor names here. Sec 2 opening already cites Pollock, so the reader knows this builds on prior work, but a phrase like "Extending the observations surveyed in Section 1.4" would be cleaner. Minor. |
| Sec 3.6 | "Our contribution is to show that pseudoreplication is not merely a statistical pitfall..." | Extension of Hurlbert | HONEST -- explicitly says "extends" |
| Sec 8.1 | "This paper has developed two independent arguments" | Novel formal results + synthesis | HONEST |
| Sec 8.3 heading | "What This Paper Establishes --- And What It Does Not" | N/A | HONEST -- the "What It Does Not" half is unusually candid |

**No instance of claiming novelty for something already known.** The one borderline case (Sec 2.6) is minor and already mitigated by context.

---

## 3. "What This Paper Adds" Paragraph (Sec 1.4)

Current text: "Our contribution is threefold: (1) we unify these scattered observations into a single, named structural objection to orthodox Bayesian epistemology; (2) we provide formal fragility results showing that the posterior divergence from misindividuation is unbounded and undetectable by standard self-consistency criteria; and (3) we connect the individuation problem to the catch-all collapse (Kaye 2026), showing that both inputs to Bayes' theorem are underdetermined."

**Issue**: Item (1) says "orthodox Bayesian epistemology" but the target was reframed in Section 1.1 to "the normative core of Bayesian epistemology." The rest of the paper consistently uses "the normative core" or "precise-credence Bayesianism." This paragraph should match.

**Recommendation**: Change "orthodox Bayesian epistemology" to "the normative core of Bayesian epistemology" for consistency with the reframing.

Otherwise the paragraph is accurate: (1) is synthesis, (2) is novel, (3) is novel. All three claims are substantiated by the paper.

---

## 4. Abstract Honesty

The abstract opens by naming predecessors (Pollock, Novack, pseudoreplication), frames the paper as "unifies and formalises," and then describes the two arguments. It does not claim to discover the problem -- only to unify, formalise, and extend it.

The abstract claims a 95-percentage-point divergence. This is the asymptotic worst case at low base rate ($\pi = 0.02$, Section 3.2). The computational demos show 30pp (Demo 1) and 45pp (Demo 2) with representative parameters. Saying "more than 95 percentage points" is technically correct ("in low-base-rate scenarios; see Section 3.2" is the qualifier) but could mislead if read without the qualifier. The qualifier is present. **No dishonesty, but the abstract leads with the extreme case.**

---

## 5. Remaining Concerns

1. **Sec 1.4 "orthodox Bayesian epistemology" vs "normative core"**: As noted above, one stale instance of the pre-reframing target. Trivial fix.

2. **Hanson (1958) and Kuhn (1962) still cited only parenthetically** via the SEP entry in Sec 1.4 ("see Hanson 1961; Kuhn 1962"). They do not appear in any section's reference list. This was flagged as MEDIUM priority in the previous review and has not been fixed. The parenthetical date for Hanson says "1961" but *Patterns of Discovery* was published in 1958 -- this is either an error or refers to a different Hanson work. Should be checked and corrected.

3. **Sections 5.3 and 5.4 still attack partially unnamed positions.** Sec 5.4 now names Gelman & Shalizi (fixed). Sec 5.3 ("Use Hierarchical Bayesian Models") still does not attribute the defense to any specific author. This was flagged as LOW priority and remains unfixed. Not dishonest, but weaker than citing a named proponent.

4. **No other overclaiming found.** The paper is disciplined about what it claims. The "What we have not shown" subsection (Sec 8.3) explicitly disclaims five things, which is unusually thorough.

---

## Verdict

**Grade: A- for citation honesty (up from B+).** All HIGH-priority point-of-use citations have been added. The abstract and contribution paragraph are accurate. No instance of claiming novelty for known results. Two minor items remain: (a) one stale "orthodox" in 1.4, (b) Hanson/Kuhn still parenthetical-only with a possible date error. Neither is a honesty problem -- they are citation hygiene.
