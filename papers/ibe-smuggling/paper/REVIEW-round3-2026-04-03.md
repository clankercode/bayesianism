# Paper Review: The Smuggling Theorem

### Summary
This rerun was performed after the round-2 fixes. The draft is now substantially cleaner: the theorem no longer overclaims, the same-prior framing is consistent, and the exploratory demo is clearly segregated from the final paper evidence. Only two minor-but-real vulnerabilities remained on this pass. Both are presentation issues rather than structural problems with the argument.

### Major Issues
None.

### Minor Issues

#### 1. The `3.4x` comparison still reads slightly more general than it is
- **Phase:** Scope Calibration
- **Location:** Abstract, Section 3.7
- **Problem:** The paper now makes clear that `3.4x` comes from a matched moderate-prior comparison, but one or two summary sentences still let the number sound like the theorem's general asymptotic content rather than the worked-case decomposition figure.
- **Suggestion:** Tie each use of `3.4x` explicitly to the matched `0.15` vs `0.25` comparison or speak more generally of individuation being the dominant component in the worked case.

#### 2. The model-comparison response should describe rival dependence assumptions over the same raw observations more carefully
- **Phase:** Bayesian Steelmanning
- **Location:** Section 3.6 response to Bayesian model comparison
- **Problem:** One sentence can be read as if the models are literally using different data rather than assigning different dependence structures to the same raw observation profile.
- **Suggestion:** Rephrase in terms of the same raw observations evaluated under rival causal/dependence models.

### Strengths
- The scope discipline is now much better than in earlier versions.
- The theorem, worked example, and decomposition are aligned.
- The paper now distinguishes sharply between within-framework updating and cross-framework constraint.

### Recommendation
**Accept (with minor polish).**

The current draft no longer has substantive theorem or architecture problems on this pass. The remaining issues are small wording improvements.
