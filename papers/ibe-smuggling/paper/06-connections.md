## 6. Connections and Implications

This section connects the smuggling argument to the broader research programme and draws out its implications for the philosophy of science. We show that the smuggling problem, combined with the catch-all collapse (Kaye 2026a) and evidence individuation (Kaye 2026b), reveals that all three inputs to Bayesian inference in open-world settings --- the hypothesis space, the evidence, and the connection between them --- are underdetermined by explanatory judgments that the framework cannot produce. We then argue that the subsumption thesis (Bayesianism subsumes IBE) fails specifically in open-world scientific reasoning, and we state carefully what this does and does not show.

### 6.1 Three Inputs, Three Underdeterminations

Bayes' theorem in its standard form computes a posterior from structured inputs:

$$P(H_i \mid D) = \frac{P(D \mid H_i) \, P(H_i)}{\sum_j P(D \mid H_j) \, P(H_j) + P(D \mid H_c) \, P(H_c)}$$

This formula requires three categories of input: a hypothesis space $\{H_1, \ldots, H_n, H_c\}$, an evidence specification $D$, and the probabilistic connections between them (priors and likelihoods). The three papers in this research programme have shown that each category is underdetermined in open-world scientific reasoning.

**The hypothesis space.** The catch-all collapse (Kaye 2026a) showed that in open-world reasoning --- where the true theory may not yet have been conceived --- the hypothesis space includes a catch-all $H_c$ whose likelihood $P(D \mid H_c)$ is a free parameter. The posterior of the leading hypothesis ranges from 22% to 59% depending solely on this parameter, and agents who agree on everything except the catch-all assignment diverge to a 75-percentage-point gap under sequential updating. The free parameter cannot be eliminated: assigning it a definite value is arbitrary, leaving it unspecified makes posteriors indeterminate, and claiming exhaustiveness is historically falsified.

**The evidence.** The evidence individuation problem (Kaye 2026b) showed that $D$ is not a pre-given input. How observations are parsed into evidence items --- whether correlated observations are treated as one complex piece of evidence or multiple independent pieces --- is a substantive judgment that depends on theoretical commitments about the causal structure of the domain. Two agents with different individuations can diverge by more than 95 percentage points, with the divergence undetectable by all standard Bayesian self-consistency criteria.

**The connection between them.** The present paper has shown that the priors and likelihoods connecting hypotheses to evidence are not independently determined. When the prior encodes explanatory preferences (the compatibilist strategy), those preferences also determine the individuation, creating a double circularity. The prior shapes the evidence, the evidence shapes the likelihood, and the likelihood shapes the posterior. The independent constraining role of Bayes' theorem is therefore diminished across rival explanatory frameworks, even though the theorem still computes non-trivial updates within a fixed framework.

These three underdeterminations are not redundant. The catch-all collapse concerns the *completeness* of the hypothesis space. Evidence individuation concerns the *identity* of the evidence. The smuggling problem concerns the *independence* of the probabilistic connections. Each can be stated without reference to the others. But they compound each other. An agent facing all three simultaneously has a posterior that is a function of three sources of indeterminacy: the catch-all likelihood (what probability to assign to unconceived alternatives), the individuation (how to parse her observations), and the prior-individuation link (whether her prior has contaminated her evidence model). No amount of data can resolve these indeterminacies from within the framework, because the framework's diagnostics are blind to all three (the Undetectability Theorem of Kaye 2026b applies to the individuation; the catch-all collapse is unresolvable by construction; and the smuggling is undetectable because both agents in the construction satisfy all Bayesian norms).

### 6.2 Connection to Winner Reversal

The winner-reversal phenomenon (Kaye 2026c) showed that expanding the hypothesis space can reverse the ranking of existing hypotheses: the previous winner becomes the loser, even when the new hypothesis itself does not win. This reversal requires asymmetric redistribution of prior mass when new hypotheses enter the space, and Bayesianism provides no principled rule for such redistribution.

The smuggling problem creates a new mechanism for winner reversal. When prior-induced individuation changes --- because the introduction of a new hypothesis alters the agent's explanatory framework --- the individuation change affects the likelihoods of all hypotheses, not just the new one. An agent who adds a unifying hypothesis to her space may simultaneously (a) redistribute prior mass toward the new hypothesis and (b) shift to a more correlated evidence model that changes the likelihoods of all existing hypotheses. The likelihood change can reverse the ranking of the original hypotheses independently of the prior redistribution.

This is a more severe form of winner reversal than the one established in Kaye (2026c), because the original winner-reversal result required asymmetric prior redistribution --- a choice the agent makes at the point of hypothesis introduction. The smuggling-induced version can occur even under symmetric prior redistribution, because the individuation shift (which is an automatic consequence of the changed explanatory framework) provides the asymmetry. The reversal is driven not by a deliberate choice about priors but by the implicit connection between explanatory commitments and evidence structure.

### 6.3 The Subsumption Thesis in Open-World Reasoning

The compatibilist thesis --- that Bayesianism subsumes IBE --- has been the default position in much of the philosophy of science literature since the work of Lipton (2004), Weisberg (2009), and Henderson (2014). The thesis claims that explanatory inference is fully captured by Bayesian conditionalization with appropriate priors: anything IBE can do, Bayesianism can do, and Bayesianism also provides the formal precision and self-consistency guarantees that IBE lacks.

The smuggling argument does not refute this thesis in its weakest form. In closed-world settings --- where the hypothesis space is genuinely exhaustive and the evidence is pre-individuated --- the subsumption may hold. The Bayesian can encode explanatory preferences in the prior, conditionalize on pre-parsed evidence, and produce posteriors that track explanatory structure. Nothing in our argument challenges this.

But the subsumption thesis is typically advanced as a claim about scientific reasoning in general, not just about reasoning within well-specified models. Henderson (2014, p. 712) argues that IBE and Bayesianism "capture substantially similar epistemic considerations"; Weisberg (2009, p. 136) proposes locating IBE within "the powerful and well-studied formal framework" of Bayesianism. These are claims about the general relationship between the two modes of inference, not claims restricted to closed-world settings.

In open-world settings, the subsumption fails. The smuggling argument shows that Bayesian encoding of IBE does not preserve the content of the explanatory inference. When explanatory commitments are translated into priors, information is lost (Section 4): the structured judgment about which theory provides the best explanation, why, and how the evidence should be parsed is compressed into a number. When the prior implicitly determines the individuation, the formal machinery no longer supplies an independent cross-framework constraint (Section 5): the posterior is a function of the explanatory judgment twice over, and Bayes' theorem mainly computes consequences internal to a framework whose evidential structure has already been fixed. The subsumption of IBE into Bayesianism is not a neutral embedding that preserves content; it is a lossy compression that conceals commitments and weakens the independence of the evidential check that the evidence was supposed to provide.

This does not mean that IBE should replace Bayesianism. IBE has its own well-known difficulties --- the underdetermination of explanatory virtues, the lack of formal precision, the problem of choosing among competing explanations. Our claim is narrower: the specific thesis that Bayesianism *subsumes* IBE fails in open-world reasoning, because the subsumption requires that evidence individuation be independent of explanatory commitments, and it is not.

### 6.4 What This Does Not Show

We conclude by stating carefully what this paper's argument does not establish.

**Not an argument that IBE is correct.** We have shown that Bayesian encoding of IBE is lossy and circular, but this does not vindicate IBE as a mode of inference. IBE may have its own fatal problems. Our argument is about the *relationship* between two frameworks, not a verdict on either.

**Not an argument that Bayesianism is useless.** The catch-all collapse (Paper 1), the evidence individuation problem (Paper 2), and the smuggling theorem (this paper) concern Bayesianism *as a general epistemology of science* --- as "the logic of science," in Jaynes's (2003) phrase. They do not concern Bayesianism as a statistical tool for inference within well-specified models. Model comparison, parameter estimation, prediction, and decision-making under uncertainty all remain domains where Bayesian methods are powerful and well-justified. The critique is about foundations, not about practice.

**Not an argument that the problems are insoluble.** We have shown that the current compatibilist positions (constraint-based and emergent) do not handle hypothesis-dependent evidence individuation. It remains possible that a future version of the compatibilist thesis could address this problem --- perhaps by requiring that individuation be specified independently of the prior and subjected to its own justificatory standards. We have identified the problem; we have not shown it is unfixable.

**Not an argument from ignorance.** Our argument does not depend on the Bayesian being ignorant of the individuation problem. Even a Bayesian who is fully aware that her prior influences her individuation faces the double circularity: awareness does not break the link between explanatory commitments and evidence structure. The circularity is structural, not psychological.

### References

- Henderson, Leah (2014). "Bayesianism and Inference to the Best Explanation." *British Journal for the Philosophy of Science* 65(4): 687--715. DOI: [10.1093/bjps/axt020](https://doi.org/10.1093/bjps/axt020)
- Jaynes, Edwin T. (2003). *Probability Theory: The Logic of Science*. Cambridge: Cambridge University Press.
- Kaye, Max (2026a). "The Catch-All Collapse: How Unconceived Alternatives Undermine Bayesian Confirmation." Manuscript.
- Kaye, Max (2026b). "The Evidence Individuation Problem: A Structural Objection to Bayesian Epistemology." Manuscript.
- Kaye, Max (2026c). "Hypothesis-Space Winner Reversal: How Expanding the Hypothesis Space Can Reverse Bayesian Conclusions." Manuscript.
- Lipton, Peter (2004). *Inference to the Best Explanation* (2nd ed.). London: Routledge.
- Weisberg, Jonathan (2009). "Locating IBE in the Bayesian Framework." *Synthese* 167(1): 125--143. DOI: [10.1007/s11229-008-9305-y](https://doi.org/10.1007/s11229-008-9305-y)
