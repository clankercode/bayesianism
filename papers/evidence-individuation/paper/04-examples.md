## 4. Evidence Individuation in Practice

The formal model of Section 3 establishes that misindividuation can produce arbitrarily large posterior distortions that are not exposed by the standard internal criteria discussed there. This section shows that the problem is not confined to an abstract parameter regime. We present four examples --- two practical, two from the history of physics. The first two are direct illustrations of the formal problem: two agents observe the same phenomena, individuate the evidence differently, and arrive at substantially different posteriors. The latter two are **interaction cases**: they show how evidence individuation can become entangled with theory change, catch-all failure, and conceptual unification.

Throughout this section, **Alice** denotes the agent who correctly identifies the dependency structure among her observations and computes the appropriate joint likelihood. **Bob** denotes the agent who treats the same observations as conditionally independent and multiplies marginal likelihoods. Both apply Bayes' theorem without error. They disagree only on what constitutes "one piece of evidence."

### 4.1 Medical Diagnosis

Returning to the lupus example of Section 1.2, we now examine it through the Alice/Bob lens used throughout the paper. With the same parameters ($\pi = 0.05$, latent marker probabilities $p = 0.80$ and $q = 0.15$, symptom noise $\delta = 0.10$), Alice marginalises over the shared inflammatory marker and obtains a posterior of 22%, while Bob multiplies marginal likelihoods and obtains 67%.

<!-- Verified numerically: prior=0.05, p_marker_lupus=0.80, p_marker_no=0.15, p_sym_active=0.90, p_sym_inactive=0.10. Alice posterior = 0.2179, Bob posterior = 0.6670, gap = 44.9pp. See verification/check_examples.py, verify_medical_diagnosis() -->

The 45-percentage-point gap translates directly into divergent clinical decisions: Alice orders further testing; Bob begins treatment. Both doctors applied Bayes' theorem correctly given their respective evidence models. The difference is entirely in whether three symptoms driven by a single inflammatory process count as one complex observation or three independent ones. The background knowledge required to individuate correctly --- that lupus drives systemic inflammation, and that inflammation is the common cause of all three symptoms --- is medical theory. It is not supplied by the Bayesian framework.

### 4.2 News Cascades

The phenomenon of information cascades --- where rational agents ignore private information and follow predecessors --- was formalised by Bikhchandani, Hirshleifer, and Welch (1992). Our concern is related but distinct: we focus not on the rationality of following others but on the epistemic error of counting echoes as independent evidence.

An Associated Press wire report states that a major policy change is imminent. Ten news outlets republish the story. Under the event being true, the AP report has a reliability of 0.85. Under the event being false, AP would still report with probability 0.20 (editorial error or premature sourcing). Each outlet independently republishes an AP story with probability 0.95 if AP published and 0.02 if AP did not.

Alice knows the dependency structure: the ten outlets are echoes of a single AP report. She marginalises over whether the AP report was published and obtains a posterior of approximately 81%. She is fairly confident --- the AP report is genuine evidence --- but retains meaningful uncertainty (a 19% probability the event did not occur). Bob treats each of the ten outlets plus the AP original as independent confirmations. His posterior is approximately 100% --- virtual certainty.

<!-- Verified numerically: prior=0.50, n_echoes=10. Informed (Alice) posterior = 0.8095, naive (Bob) posterior ≈ 1.0000. See verification/check_examples.py, verify_news_cascade() -->

The gap is approximately 19 percentage points, but the qualitative difference is more consequential than the number suggests. Alice retains the capacity to be wrong; Bob does not. In a world where false information cascades are commonplace, Bob's epistemology provides no defence. He will be maximally confident in any claim reported by sufficiently many outlets, regardless of whether those outlets share a source. With 20 outlets instead of 10, Alice's posterior barely changes (the additional echoes carry almost no new information about the underlying event), while Bob's confidence --- already indistinguishable from certainty --- cannot rise further. The information content for Alice is $O(1)$; for Bob it is $O(n)$. This is the formal divergence of Section 3 instantiated in a domain where its consequences are measured in public credulity and institutional trust.

### Transition: From Practical to Foundational

The first two examples --- medical diagnosis and news cascades --- involve dependency structures that are, in principle, discoverable from data or institutional knowledge. (Further practical examples, including correlated datasets in meta-analysis and gravitational-wave detection, are discussed in the supplementary materials.) The remaining examples are different in kind. They are not offered as clean Section-3-style counterexamples in which a Bayesian uniquely fails while some rival framework straightforwardly succeeds. The point is narrower: once the relevant unifying theory is available, Bayesian machinery can represent the correct individuation. What conditionalization alone does **not** tell the agent is how to reach that representation in the first place. These historical cases therefore illustrate interaction between evidence individuation, theory-ladenness, and the catch-all problem.

### 4.3 Gravitational Lensing

When light from a distant quasar passes near a massive foreground galaxy, general relativity predicts that the light will be bent, producing multiple images of the same source. In the most dramatic cases --- Einstein crosses and Einstein rings --- a single quasar appears as four distinct point sources arranged symmetrically around the lensing galaxy. The first such system, the "Twin Quasar" Q0957+561, was discovered by Walsh, Carswell, and Weymann in 1979, and its identification as a gravitational lens rather than two distinct objects required spectroscopic confirmation that both images had identical redshifts and spectral features.
The individuation problem here is stark. An astronomer who does not know about gravitational lensing sees four point sources in a quad-lensed system and counts four quasars --- four independent observations of active galactic nuclei at that redshift. An astronomer who understands general relativity and lensing geometry sees one quasar observed four times through four different light paths. The evidence for the existence of a quasar at that position and redshift is one observation, not four. If the four images are naively treated as independent detections, the inferred population density of high-redshift quasars is inflated by a factor of four, and the confidence in the existence of this particular object is overcounted.

What makes this example philosophically relevant is not that Bayesianism could never accommodate the correct individuation once lensing theory is in hand. Of course it can. The point is that conditionalization alone does not tell a pre-theoretic agent whether the four points should count as four independent detections or one multiply imaged source. That determination depends on optical and gravitational theory. Historically, lensing observations were never the sole support for general relativity, and they should not be presented as if they were. The case is best read as illustrating theory-laden individuation: what counts as one observation already depends on a theoretical representation of the phenomenon.

### 4.4 Electromagnetism (Maxwell)

Before Maxwell's unification in the 1860s, electrical and magnetic phenomena were studied as separate domains of physics. Coulomb's law described the force between charges; Ampere's force law described the interaction between current-carrying wires; Faraday's law described electromagnetic induction. These were treated as bodies of evidence for *different* theories in *different* hypothesis spaces. A Bayesian agent in 1850 would reasonably run two separate inferences: one about the nature of electrical forces, using electrical evidence, and one about the nature of magnetic forces, using magnetic evidence. The evidence from each domain would be treated as independent because the agent had no theoretical reason to connect them.

Maxwell's equations revealed that the two domains are one phenomenon. Electric fields and magnetic fields are components of a single electromagnetic field tensor. Oersted's 1820 observation that a current-carrying wire deflects a compass needle is simultaneously electrical evidence and magnetic evidence, because the distinction between the two categories is an artifact of the pre-unification conceptual framework. The "independent" bodies of evidence were correlated all along --- correlated through the shared underlying electromagnetic field that neither domain's theories acknowledged.

This case is best read as an interaction between the evidence individuation problem and the catch-all collapse developed in Kaye (2026), not as a pure Section-3-style double-counting theorem. **First**, the unified theory lived in the *catch-all of both* hypothesis spaces: Maxwell's electromagnetism was an unconceived alternative for the electrical inference and for the magnetic inference simultaneously. **Second**, once the unified theory is available, it reveals that the two bodies of evidence are not independent bodies of support for two separate domains but manifestations of one underlying electromagnetic structure. **Third**, the pre-unification framing fragments what should eventually become one inference problem into two. A Bayesian in 1850 could update coherently within the electrical and magnetic models then available; the point is that conditionalization alone does not generate the shift to the unified representation in which the evidence is correctly organised.

### 4.5 Summary

(Further examples --- including dark matter, wave-particle duality, and LIGO gravitational-wave detection --- are discussed in the supplementary materials. Those cases, like electromagnetism, are best read as interaction cases rather than as clean formal counterparts of Section 3.)

| Domain | Obs. | Alice | Bob | Gap | Key dependency |
|:---|:---:|:---:|:---:|:---:|:---|
| Medical diagnosis | 3 | 22% | 67% | 45pp | Shared inflammation |
| News cascade | 10 | 81% | ~100% | 19pp | Shared wire source |
| Gravitational lensing | 4 | 1 quasar | 4 quasars | 4x count | Shared source via GR |
| Electromagnetism | many | 1 force | 2 forces | --- | Shared EM field |

The examples progress from cases where the dependency structure can, in principle, be learned from the data (medical diagnosis, news cascades) to cases where the relevant evidential partition is itself theory-laden (gravitational lensing, electromagnetism). In the first group, the individuation problem appears in its cleanest and most directly formalised form. In the second group, the point is more exploratory: correct evidence structure depends on theoretical representation and can interact with unconceived alternatives.

Three patterns emerge. First, the practical examples instantiate the confidence-inflation pattern established analytically in Section 3.3's proved regime and numerically in the examples studied here. Second, in the practical cases, the error is not exposed by the internal criteria discussed in Section 3.4. Third, the historical cases suggest that evidence individuation can interact with catch-all collapse and hypothesis-space fragmentation, a connection developed more explicitly in Section 6.

### References

- Bikhchandani, S., Hirshleifer, D., and Welch, I. (1992). "A Theory of Fads, Fashion, Custom, and Cultural Change as Informational Cascades." *Journal of Political Economy* 100(5): 992--1026. DOI: [10.1086/261849](https://doi.org/10.1086/261849)
- Kaye, Max (2026). "Catch-All Collapse." Manuscript.
- Walsh, D., Carswell, R.F., and Weymann, R.J. (1979). "0957+561 A, B: Twin Quasistellar Objects or Gravitational Lens?" *Nature* 279: 381--384. DOI: [10.1038/279381a0](https://doi.org/10.1038/279381a0)
