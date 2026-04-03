# Future Idea: Hypothesis Space for What? Bayesianism and the Scoping Problem

## Status

- State: linked to active paper
- Paper: papers/scoping-problem/paper

## Summary

Bayesian epistemology tells us how to update once we have a hypothesis space, priors, likelihoods, and evidence. But in ordinary reasoning, an earlier question is often doing the real epistemic work: *what is this evidence evidence for?* This project investigates whether Bayesianism has an internal account of evidential scoping: how an agent determines which hypotheses are live, which observations are relevant to them, and how far the hypothesis space must extend before updating begins. The core suspicion is that Bayesianism presupposes, but does not itself supply, a relevance-scoping relation. If that is right, then Bayes' theorem operates only after explanatory, causal, and domain-selection judgments have already been made outside the formalism.

## Detailed Description

The motivating thought is simple. A Bayesian hears that a person has had a persistent cough for six weeks. What should she update *about*? The obvious local hypothesis space is medical: viral infection, allergies, asthma, reflux, lung cancer. But the same observation may also bear on mold in the house, workplace irritants, wildfire smoke, medication side effects, poor ventilation, or a local public-health cluster. And those wider hypotheses can feed back into the narrower medical ones. The question is not merely which hypothesis gets the highest posterior *within a fixed space*; it is why that space was the right space in the first place.

This suggests a structural gap upstream of the familiar Bayesian machinery. The standard picture begins with a hypothesis space already in hand, then assigns priors and likelihoods. But selecting the hypothesis space is itself an epistemic task. Likewise, determining which observations bear on which hypotheses is not trivial. A persistent cough is obviously relevant to respiratory disease, but it can also be relevant to housing conditions, medication history, occupational exposure, local air quality, or epidemiological hypotheses. Bare conditionalization does not appear to determine when to widen from one domain to another, when to stop widening, or which possible bridges are serious enough to include.

The project should explore three connected branches of this problem.

First: **live-hypothesis selection**. Given an observation, how does a Bayesian determine which hypothesis family is currently live? Is the cough to be treated as evidence in a medical space, an environmental space, a pharmacological space, or all of them at once? If the answer is "all of them," then the agent inherits a massive open-world burden. If the answer is "only the salient ones," then salience is doing non-Bayesian work.

Second: **evidential relevance to a fixed space**. Even after fixing a hypothesis family, how does the Bayesian determine which observations are relevant to that family? The evidence-individuation project already argued that Bayesianism is silent about how raw observations are carved into evidence items. This proposal moves one level outward: even if the observations are already individuated, Bayesianism may still be silent about which of them belong in the current update problem at all.

Third: **global closure and combination explosion**. In principle, any observation may bear on many distant hypotheses through sufficiently rich explanatory bridges. That does not mean every bizarre bridge is equally serious, but it does mean the framework needs some account of where reasonable scoping ends. Otherwise the agent seems forced into one of two unsatisfying positions: either she tries to update over an unmanageably wide space of hypothesis combinations, or she narrows the space by extra-formal judgment.

This interacts directly with the catch-all problem. If each scoped hypothesis space comes with its own catch-all --- a residual "something else in this vicinity is going on" term --- then widening or shifting domains is not free. The medical catch-all for the cough case may overlap with environmental, pharmacological, and social/public-health catch-alls, because what was previously treated as unconceived residual space in one domain may become a live named hypothesis in another. That suggests a further pressure: evidence that appears local may rationally force redistributions of confidence across several neighboring spaces, since the residual mass in each is partly a placeholder for possibilities not yet properly scoped. A tempting slogan would be "observing anything decreases certainty in everything else," but that is too strong as stated. The more careful conjecture is that open-world Bayesianism may have difficulty keeping confidence effects local, because catch-all interaction makes apparently unrelated domains less cleanly separable than the formalism suggests.

The persistent-cough case is a useful mundane anchor because it makes the problem vivid without contrivance. A doctor, patient, or layperson does not normally treat the cough as evidence about the CIA, Mars, or cosmic ray experiments. But why not, exactly? Some answers are sensible: lack of prior plausibility, lack of a credible causal bridge, pragmatic limits, domain expertise, or explanatory economy. The question is whether those answers can be delivered *from within Bayesianism* or whether they are the conditions under which Bayesianism is allowed to run.

This also makes room for a deliberately humorous stress test. Suppose a Bayesian is told a conspiracy theory: Martian lizards have infiltrated the CIA and are running atmospheric experiments that induce random respiratory symptoms in civilians. The point is not that this hypothesis is good. The point is that once one allows arbitrarily many low-prior, high-complexity explanatory bridges, the demand to update in the "space of all hypotheses" becomes unstable. The Bayesian needs a principled account of why the persistent cough updates strongly over ordinary medical and environmental causes but not over this bizarre cross-domain conspiracy, and why the bizarre hypothesis can be safely ignored except perhaps as an infinitesimal residue. If the only answer is "reasonable people know what to ignore," then the real normativity lies in reasonableness, explanatory filtering, or model construction, not in the Bayesian formalism alone.

The project should also exploit fictional but instructive diagnostic cases from *House, M.D.* because the show repeatedly dramatizes this scoping problem. In the ordinary cough case, the local medical differential may look enough. But in House-style cases the observation frequently forces an expansion of the live space.

- In `Detox`, coughing blood invites a narrow differential such as infection, cancer, or blood disorder, yet the final diagnosis is naphthalene poisoning linked to termites in the walls and toxin release after weight loss. The key move is a shift from "which disease?" to "what is true about the patient's house, metabolic history, and environment?".
- In `Airborne`, the eventual cause is methyl bromide poisoning due to a neighboring house being fumigated and an old shared service connection. Again, the relevant update problem is not exhausted by a disease taxonomy; the evidence spills into building structure, environmental contamination, and hidden causal pathways.

The `House` cases matter because they show the problem in action rather than as abstraction. The Bayesian difficulty is not merely assigning the wrong prior to a given disease. It is that the hard step is noticing that the observation is evidence in a different problem-space than the one you began with. If Bayesianism can respond only by saying "include those possibilities in the model," then the question simply returns at the level of model construction: how did the agent know those variables and causal paths belonged in the model?

The strongest version of the paper would not merely claim that Bayesianians often rely on informal scoping judgments in practice. It would argue something sharper: *bare Bayesianism cannot itself determine its own application conditions in open-ended inquiry*. It may be extendable by causal graphs, objective Bayesian constraints, model selection methods, or catch-all hypotheses. But then the burden shifts to those extensions, and the philosophical question becomes whether the Bayesian calculus is doing the substantive epistemic work or merely processing inputs that were already structured elsewhere.

One promising way to sharpen the project is to treat it as a search for **jointly unsatisfiable constraints** on an epistemic system. If Bayesianism is to handle scoping well, it seems to need several things at once: it should be open to unconceived alternatives, able to identify relevant domains, able to keep absurd bridges from overwhelming ordinary inquiry, able to widen the model when needed, able to keep updates reasonably local, and able to do all of this without infinite regress or combinatorial explosion. Those desiderata are individually plausible. The research question is whether they are jointly satisfiable inside a Bayesian framework, or whether any sufficiently ambitious Bayesian system is forced to violate at least one of them.

## Constraint Map / Candidate Impossibility Map

The constraint map and the candidate impossibility map are the same structure viewed at two levels. The **constraint map** lists the desiderata a satisfactory Bayesian scoping system would need to meet. The **candidate impossibility map** identifies the subsets that look hardest to satisfy together and therefore offer the best route to a theorem, dilemma, or trilemma.

### Core Constraints

- **Openness:** The system must leave room for unconceived alternatives rather than pretending the initial hypothesis space is exhaustive.
- **Principled scoping:** There should be a non-arbitrary rule for which hypothesis families are live for a given observation and which observations are relevant to which space.
- **Locality:** Ordinary evidence should usually update nearby claims without forcing wild revisions everywhere else.
- **Nonlocal sensitivity when warranted:** When a newly discovered explanatory bridge really does connect domains, the system should be able to transmit evidential impact across them.
- **Expandability:** The system must be able to widen or revise its hypothesis space when new theories, variables, or causal links are discovered.
- **Prior stability / diachronic coherence:** Expansion should not make previously reasonable credences collapse or swing unpredictably without a principled explanation.
- **Non-circularity:** The system should not require, as an input, the very explanatory or causal knowledge that inquiry is supposed to uncover.
- **Tractability:** The procedure must be usable by finite agents, at least in principle; it cannot demand exhaustive search over every remotely possible bridge.
- **Cross-domain coherence:** If separately scoped spaces interact through catch-alls, awareness growth, or higher-order uncertainty, the overall epistemic state should remain coherent rather than fragmenting into incompatible local posteriors.
- **Bare-Bayesian internality:** Ideally, these achievements would come from the Bayesian framework itself rather than from imported modeling judgment doing the real work.

### Candidate Tensions

These are the most promising fault lines.

1. **Openness vs Tractability**

If the agent must remain genuinely open to unconceived alternatives and distant explanatory bridges, the live space threatens to explode. If she restricts the space to keep reasoning tractable, then some non-Bayesian salience filter appears to decide what gets excluded.

2. **Principled Scoping vs Non-Circularity**

A principled scoping rule needs to know which domains and causal pathways are relevant. But in many cases, discovering those pathways is the point of inquiry. If the rule already knows enough explanatory structure to scope correctly, it risks presupposing the result of the investigation.

3. **Locality vs Nonlocal Sensitivity**

Ordinary reasoning needs evidence to stay mostly local. But open-world reasoning also needs the ability to propagate effects across domains when a new bridge is discovered. The framework therefore needs a principled answer to when to keep updates local and when to let them spill over. If that answer comes from outside the formalism, the local/nonlocal boundary is not being set by Bayesianism itself.

4. **Expandability vs Prior Stability**

When new hypotheses or new domain links are introduced, the agent should be able to expand the space. But expansion also threatens the stability of earlier credences, because probability mass must be redistributed and formerly residual catch-all space becomes explicit. If the old credences remain fixed, the framework may be too rigid to learn; if they shift too freely, the system becomes unstable under conceptual change.

5. **Cross-Domain Coherence vs Modular Reasoning**

Practical reasoners often work in modular local spaces: medicine here, housing there, pharmacology elsewhere. But if the catch-alls or higher-order uncertainties of those spaces overlap, the modules are not independent. The more the system respects this overlap, the harder it is to preserve simple local updating. The more it ignores the overlap, the less coherent the total epistemic state becomes.

6. **Bare-Bayesian Internality vs Adequate Structure**

The strongest Bayesian replies typically add causal graphs, objective Bayesian constraints, awareness-growth rules, or model-selection machinery. These may help. But the more structure is added, the more plausible it becomes that Bayesian conditionalization is functioning as a coherence-preserving back end while the substantive epistemic labor is being done by the added machinery.

### Candidate Dilemmas and Trilemmas

These are not yet theorems. They are the best current targets.

#### Trilemma A: Openness, Principled Scoping, Tractability

An open-world Bayesian scoping system appears to want all three:

- openness to unconceived alternatives,
- a principled non-arbitrary rule of evidential scoping,
- tractable finite reasoning.

The suspicion is that at most two can be had at once. If the system is open and principled, it becomes intractable. If it is open and tractable, it must use heuristic salience filters. If it is principled and tractable, it must sharply limit openness.

#### Trilemma B: Locality, Expandability, Prior Stability

A rational epistemic system appears to need:

- local updates in ordinary cases,
- the capacity to expand when new explanatory bridges are discovered,
- stability of previously justified credences.

But expansion tends to create nonlocal reallocation, especially when catch-all space is made explicit. The project should test whether these three can be jointly maintained in a Bayesian setting.

#### Dilemma C: Non-Circularity vs Accurate Scoping

Either the scoping system uses rich background explanatory knowledge to decide what is relevant, in which case it risks circularity, or it does not, in which case it risks chronic mis-scoping. The Bayesian may reply that all epistemic systems face this. That is fine; the argument here would then become a constraint on any adequate epistemology, with special force against Bayesianism where the formalism is often advertised as self-sufficient.

#### Dilemma D: Modular Bayesian Practice vs Global Coherence

Either we allow local Bayesian models to operate semi-independently for practical purposes, in which case cross-domain residual interactions are hidden or ignored, or we insist on full global coherence, in which case the model space becomes unmanageably wide and dynamically unstable. This may be the cleanest route to a catch-all-based nonlocality result.

### What Would Count as a Contradiction

The strongest payoff would be a result of the form:

- no Bayesian scoping procedure can satisfy constraints `X, Y, Z` simultaneously;
- any procedure that restores `X` sacrifices `Y` or imports extra-formal structure `S`;
- hierarchical or open-minded Bayesian repairs preserve coherence only by abandoning bare-Bayesian internality.

Even if the final product is not a strict contradiction theorem, a disciplined map of which desiderata cannot plausibly coexist would already strengthen the project substantially. It would shift the debate from "can Bayes be patched here?" to "which epistemic virtue is the patch giving up?".

## Methodology

The work should proceed in stages, with each branch pushed both positively and negatively.

1. **Conceptual mapping.**
   Formulate the scoping problem precisely. Distinguish:
   - choosing a hypothesis space,
   - deciding which observations are relevant to that space,
   - deciding how far closure over connected hypotheses must extend.
   The persistent-cough case should be formalized as the running example.

2. **Constraint mining.**
   Extract the desiderata that a satisfactory Bayesian scoping system would need to meet. Candidate constraints include:
   - **Openness:** the system must leave room for unconceived alternatives.
   - **Relevance sensitivity:** it must track when observations genuinely bear on a domain.
   - **Locality:** ordinary observations should not trigger wild global confidence cascades without good reason.
   - **Expandability:** the system must be able to widen its hypothesis space when new explanatory bridges are discovered.
   - **Non-arbitrariness:** widening and narrowing should not depend on unexplained salience judgments.
   - **Computability / tractability:** the procedure must be usable by finite agents, at least in principle.
   - **Non-circularity:** it should not require the very explanatory knowledge that inquiry is meant to produce.
   - **Cross-domain coherence:** separately scoped spaces and their catch-alls should not produce contradictory or unstable overall credences.
   Once stated clearly, these can be tested for joint satisfiability.

3. **Tree-of-possibilities analysis.**
   For each branch, explicitly explore three outcomes:
   - Bayesianism has a genuine internal solution.
   - Bayesianism has only an extended solution that imports causal/modeling machinery.
   - Bayesianism cannot, in principle, solve the problem without circularity, regress, or combinatorial explosion.
   This should be done honestly; if one branch supports the Bayesian better than expected, the document should say so.

4. **Literature synthesis.**
   Engage prior art on:
   - hypothesis-space change and unconceived alternatives,
   - evidential relevance and irrelevant conjunction,
   - Bayesian networks and causal-model replies,
   - objective Bayesian complexity and open-minded Bayesianism.
   Current leads include Williamson (2003), Wenmackers and Romeijn (2016), Glymour on relevant evidence, Fitelson on relevance/confirmation issues, Claveau and Grenier on variety of evidence, and Williamson (2011) on epistemic complexity.

5. **Case analysis.**
   Work through:
   - the mundane persistent-cough case,
   - one or two `House` cases,
   - the Martian-lizard reductio case.
   The point is to show how the scoping burden changes across normal, diagnostically difficult, and absurdly open-ended settings.
   Each case should also ask what happens to the surrounding catch-alls when the problem-space is widened: what was residual in one frame may become explicit in another.

6. **Contradiction search / impossibility framing.**
   After the constraints are explicit, test whether they can all be met together. Candidate argumentative forms:
   - a **dilemma**: any Bayesian scoping rule must choose between openness and tractability, or between locality and non-arbitrariness;
   - a **trilemma**: e.g. openness, principled scoping, and tractability cannot all be had simultaneously;
   - a **regress result**: attempts to restore one constraint by adding priors over spaces, relevance maps, or graph structures simply move the problem upward;
   - a **non-locality result**: once catch-all interaction is admitted, ordinary update locality becomes hard to preserve.
   Even if no strict theorem emerges, the paper may still produce a strong impossibility-style map of which constraints can and cannot coexist.

7. **Possible formal component.**
   A theorem may or may not be available, but several candidate directions should be tested:
   - proving that any complete scoping rule over an open-world space either trivializes into global closure or relies on external salience constraints,
   - showing a regress result for "put a prior over hypothesis spaces" or "put a prior over relevance mappings",
   - showing that a catch-all or open-minded Bayesian solution relocates rather than removes the problem,
   - testing whether cross-domain catch-all interaction yields a principled non-locality result for updates, or whether that stronger claim collapses into a weaker but still important point about residual-mass reallocation.
   If no theorem survives scrutiny, the project can still succeed as a sharp structural dilemma paper.

8. **Computational or toy-model illustration.**
   A small simulation may help. One option is to build a toy domain where the same symptom can be generated by local disease causes, environmental causes, and rare conspiracy-style causes, then show that posteriors are highly sensitive to the pre-Bayesian scoping rule that decides which families are live.

## Success Criteria

- **Strong result:** We show that Bayesianism lacks an internal account of evidential scoping, and that leading Bayesian repairs either relocate the burden into extra-formal modeling judgments or generate regress / explosion problems. The result is criticism-resistant because the strongest replies were built in from the start.
- **Very strong result:** In addition to the conceptual case, we obtain a clean formal dilemma, impossibility result, or regress theorem showing that a fully general scoping rule cannot be supplied from within bare Bayesianism.
- **Best-case result:** We identify a set of individually compelling constraints on a Bayesian epistemic system and show that they are jointly inconsistent, or at least jointly unattainable without weakening Bayesianism into a mere coherence constraint plus extra-formal modeling judgment.
- **Partial result:** The project does not prove impossibility, but it still shows that Bayesian practice depends essentially on causal, explanatory, or domain-selection judgments that the formal update rule does not itself generate.
- **Failure condition:** If the literature already contains a satisfactory Bayesian solution that non-trivially determines live hypothesis spaces and evidential relevance without merely shifting the burden to model construction, then the novelty claim weakens. In that case the project should pivot to a careful exposition of that solution or be dropped.
- **Honesty condition:** If, after steelmanning the best Bayesian answers, nothing genuinely new or strong remains, the project should not be pushed toward publication.

## Key Challenges and Open Questions

- Is the target best formulated as an incompleteness claim, a regress claim, an impossibility claim, or a pragmatic-dilemma claim?
- Which candidate constraints are genuinely mandatory, and which are merely attractive? The contradiction hunt only works if the constraint set is intellectually fair.
- How sharply can we distinguish the new "scoping" problem from the existing evidence-individuation and catch-all problems without losing the structural link between them?
- Can Bayesian networks or objective-Bayesian approaches be shown to solve only part of the problem by presupposing graph structure, language, or modeling boundaries?
- Is there a principled Bayesian answer to the mundane-vs-bizarre contrast, or does that contrast inevitably rely on explanatory salience and judgment?
- Does the global-closure branch collapse into the unconceived-alternatives / catch-all literature, or is there a distinct contribution here about relevance propagation across domains?
- Is there a defensible theorem or dilemma about **catch-all interaction across neighboring hypothesis spaces**, or is the strongest honest claim only that such interaction threatens the locality of updates?
- Can the constraints be made precise enough to support a real impossibility theorem, or will the result remain a disciplined but informal trilemma?
- Can a formal result be proved, or is the right product a powerful dilemma paper anchored by worked cases?
- How much weight should the `House` examples carry? They are vivid, but they should illustrate the structure rather than substitute for argument.
- Does the humorous Martian-lizard case clarify the reductio, or does it risk weakening the paper's tone? It may belong in a short subsection or footnote rather than the main line.

## Connections to Existing Work

- **Approach D (Evidence Individuation):** This is the closest internal connection. That project asks "what counts as one evidence item?". This one asks the upstream question "evidence for which problem-space?" The two could form a pair: Bayesianism may fail to determine both the grain of evidence and the scope of relevance.
- **Catch-All Collapse / hypothesis-space work:** The catch-all problem already targets incomplete hypothesis spaces. The present idea may extend that line by arguing that the framework also lacks a principled answer to which hypothesis families should even be considered live for a given observation, and by asking whether catch-alls from neighboring spaces interact in a way that makes updates less local than they appear.
- **Bayesian Regress:** A likely connection is that "put a prior over relevance mappings" or "put a prior over hypothesis spaces" simply reproduces the hierarchical regress noted elsewhere in the project.
- **Williamson (2003), _Bayesianism and Language Change_:** important for the fixed-language / changing-space issue.
- **Wenmackers and Romeijn (2016), _New Theory About Old Evidence. A Framework for Open-Minded Bayesianism_:** likely the strongest open-minded Bayesian reply on hypothesis-space expansion.
- **Glymour, _Relevant Evidence_:** likely a key touchpoint on the problem of which observations matter to which parts of a theory.
- **Fitelson on confirmation and irrelevance; Crupi and Tentori on irrelevant conjunction; Claveau and Grenier on variety of evidence:** relevant for the narrower relevance branch.
- **Williamson (2011), _Epistemic Complexity from an Objective Bayesian Perspective_, and Bayesian-network literature:** likely the strongest repair strategy, because it tries to encode relevance structurally rather than leaving it implicit.

## Estimated Complexity

**Multi-week effort, possibly a multi-month research program if a formal result is pursued.** The basic intuition is easy to state, but the hard part is making the argument precise without overclaiming. The project needs careful separation of branches, honest treatment of the strongest Bayesian replies, and probably a decision about whether the final product is a dilemma paper or a theorem-driven one. The persistent-cough and `House` cases make the issue intuitive; the real difficulty is turning that intuition into a structurally strong and publication-worthy argument.
