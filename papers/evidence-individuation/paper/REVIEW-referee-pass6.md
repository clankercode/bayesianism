# Referee Report: "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology"

**Journal:** Philosophy of Science
**Recommendation:** Major Revision

---

## Summary

The paper argues that Bayesian epistemology is structurally incomplete because it presupposes pre-individuated evidence but provides no internal procedure for individuation. Two arguments are developed: a "gap" argument (the framework cannot determine how to parse observations into evidence items or fix their dependency structure) and a "fragility" argument (misindividuation produces arbitrarily large, undetectable posterior distortions). The paper connects this to the author's companion "catch-all collapse" result, arguing that both inputs to Bayes' theorem are underdetermined. Eight worked examples, formal results (a Divergence Theorem, an Undetectability Theorem), and computational demonstrations are presented.

The paper is ambitious, well-written, and engages seriously with the literature. The core observation --- that evidence individuation matters and is not addressed by the normative theory --- is correct and worth stating clearly. The formal results are sound. However, I have several concerns about the paper's dialectical framing, the strength of its conclusions relative to what the formal results actually establish, and certain gaps in engagement with the existing literature.

---

## Major Concerns

**1. The target is underspecified in a way that loads the argument.** The paper claims to target the "normative core" of Bayesian epistemology --- conditionalization, coherence, Dutch book immunity --- while acknowledging that practicing Bayesians use model checking, posterior predictive checks, and other tools. But it then draws conclusions about "Bayesian epistemology" as such. This oscillation is problematic. If the target is only the bare normative core (probability axioms + conditionalization), then the Undetectability Theorem is nearly trivial: of course an internally coherent probability function cannot detect whether its inputs are correct. The paper intermittently acknowledges this (Section 3.4: "properties (i)--(iii) are satisfied trivially by any application of Bayes' theorem to any model, correct or not") but then treats undetectability as a substantive and alarming discovery. The paper needs to decide: is the target the thin normative core, or the broader Bayesian epistemological programme including its standard toolkit? Against the thin target, the results are clear but the conclusion ("Bayesian epistemology is incomplete") is unsurprising. Against the broad target, the conclusion would be interesting but the results do not support it, since Bayesian model-checking tools *can* detect individuation errors.

**2. The asymmetry claim with other frameworks is overstated.** Section 2.3 argues that Bayesianism is distinctively vulnerable because it demands precise posteriors. Critical rationalism and likelihoodism are described as able to "hold assessments tentatively" or "report a range." But this comparison is unfair. A Bayesian who reports posteriors under multiple individuation schemes (sensitivity analysis) is doing exactly what the likelihoodist does. And a critical rationalist who cannot determine whether she has one independent test or three faces the same substantive problem --- her corroboration assessment is as underdetermined as the Bayesian's posterior, she just does not assign it a number. Not assigning a number is not the same as solving the problem. The paper concedes this partially ("the individuation problem does not vanish") but the rhetorical framing consistently presents non-Bayesian frameworks as handling the issue more gracefully, when they are really just refusing to quantify their ignorance. This asymmetry needs to be argued more carefully or substantially weakened.

**3. The "undetectability" result proves less than advertised.** The Undetectability Theorem shows that Bob's posteriors pass five checks: probability axioms, conditionalization, Dutch book immunity, self-calibration under own model. The paper acknowledges that posterior predictive checks against external data could detect the error. But this acknowledgment is buried in qualifications. In practice, any competent Bayesian who fits an independence model and then examines residual correlations would detect the misindividuation in the medical and meta-analysis examples. The paper's response --- that such checks go "beyond what the normative theory prescribes" --- is question-begging if the normative theory is understood to include standard Bayesian methodology (as Gelman and Shalizi argue it should). The paper should either engage more seriously with the view that model checking is part of Bayesian epistemology (not an ad hoc addition to it) or explicitly restrict its target and temper the rhetoric accordingly.

---

## Minor Concerns

**1.** The Confidence Inflation result is presented as a "conjecture" for finite n, supported by a numerical sweep of ~500,000 configurations. Either prove it or label it more carefully as an empirical observation. Calling it a "conjecture" while relying on it throughout the paper for substantive claims (e.g., "misindividuation always inflates confidence") is awkward.

**2.** The historical examples in Section 4 (electromagnetism, dark matter, wave-particle duality) are suggestive but do not do the formal work the paper implies. The formal model involves a known latent variable Z with specified parameters. The historical cases involve genuinely unconceived theoretical frameworks. These are different problems. The formal model shows what happens when you know there *is* a common cause but ignore it. The historical examples concern cases where the common cause is inconceivable. The paper should be more explicit about where the formal results apply and where the argument shifts to informal, historical reasoning.

**3.** The companion paper (Kaye 2026, "The Catch-All Collapse") is cited extensively, and Section 6 builds heavily on the "two-input" compounding argument. Since that paper is an unpublished manuscript by the same author, the present paper should be more self-contained. As written, a reader who has not seen the companion cannot fully evaluate Section 6.

**4.** The paper is too long for its argumentative content. The core argument (Sections 1--3) is clear and well-developed. Sections 4--7 are largely elaboration. The eight examples could be reduced to three or four without loss. The computational demonstrations section (7) recapitulates what is already established formally. For a journal submission, the paper would benefit from cutting roughly 30--40%.

**5.** The treatment of Jaynes is fair but incomplete. Jaynes (2003, Ch. 15--17) discusses model comparison and the role of prior information in specifying models at length. The paper quotes Jaynes's preface about the "exploratory phase" but does not engage with Jaynes's own account of how prior information constrains model structure. Jaynes would likely reply that correct individuation is part of the "prior information" that any analysis must specify, and that this is not a deficiency of the probability calculus but a feature of any rational inference.

**6.** The Moretti and Akiba parallel (Section 2.5) is interesting but the analogy is imperfect. Coherence measures are auxiliary tools; the posterior is the framework's central output. The paper notes this but could develop the disanalogy more.

---

## Questions for the Authors

1. You acknowledge that posterior predictive checks can detect individuation errors. How do you respond to the position (Gelman and Shalizi 2013) that these checks are constitutive of Bayesian epistemology, not external supplements? If model checking is internal to the framework, does the "undetectability" claim survive?

2. The Divergence Theorem assumes all-positive observations (X = 1 for all i). How sensitive are the quantitative results to mixed observations? If some observations are positive and some negative, does the divergence persist or does it collapse?

3. You argue that Bayesianism "demands a definite posterior" while critical rationalism can "hold assessments tentatively." But imprecise Bayesians (Walley, Joyce) also report sets of posteriors. You concede this is "a genuine response" (Section 2.3). Does this not undermine the paper's central dialectical move? If imprecise Bayesianism handles the problem, is the target really just precise-credence Bayesianism?

4. The formal model (Section 3.1) uses a specific generative structure (binary latent variable, XOR noise). Have you verified that the qualitative results (unbounded divergence, undetectability) hold under alternative generative models, e.g., continuous latent variables or non-binary observations?

5. What is the paper's stance on the question of whether evidence individuation is a *philosophical* problem or a *statistical/methodological* one? The paper oscillates: sometimes the individuation problem is presented as a deep epistemological gap, other times as a practical challenge that statisticians handle routinely. Which is it?

---

## Overall Assessment

The paper identifies a genuine structural feature of Bayesian epistemology and formalises it carefully. The formal results are correct. The writing is clear and the engagement with the literature is generally thorough. However, the paper oversells its conclusions relative to what the formal results establish, the claimed asymmetry with other frameworks is tendentious, and the paper is substantially longer than it needs to be. With significant revision --- a tighter focus on the formal results, a more honest assessment of what "undetectability" means, a fairer treatment of the alternatives, and a substantial cut in length --- this could be a strong contribution to the literature on Bayesian epistemology.
