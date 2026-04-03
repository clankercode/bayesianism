#import "../../../shared/templates/academic-paper.typ": *

#show: paper-template.with(
  title: "Hypothesis Space for What?",
  subtitle: "Bayesianism and the Scoping Problem",
  author: "Max Kaye, Claude Opus 4.6 (Anthropic), GPT-5.4 (OpenAI)",
  date: "2026",
  abstract: [
    Bayesian epistemology is usually presented as a theory of how to update on evidence once a hypothesis space, prior, and likelihood structure are in place. This paper targets an earlier question that open-world inquiry cannot avoid: what is the evidence evidence for? A persistent cough is obviously evidence about disease, but it may also be evidence about housing, medication, workplace exposure, or public-health conditions. Bayesian updating begins only after a live problem-space has already been selected. We argue that this scoping step is not supplied by the thin Bayesian core of priors, likelihoods, and conditionalization itself. The framework can be supplemented with causal, model-selection, or awareness-growth machinery, but then the distinctively Bayesian part functions inside a broader epistemic package rather than constituting a complete epistemology of inquiry on its own.

We develop this argument in two stages. First, we show that once a neighboring-domain hypothesis is made explicit by refining a local catch-all, no nontrivial strong locality guarantee survives uniformly under standard Bayesian updating if later evidence is sufficiently diagnostic for the new hypothesis. The cleanest surviving Bayesian escape preserves only ratios among the old local hypotheses, not robust local confidence. Second, we show that modular local posteriors need not determine a unique globally coherent epistemic state once overlapping hidden residual structure is admitted. Uniqueness can be restored only by adding disjointness assumptions, richer global structure, completion principles, or new coupling evidence.

The resulting picture is neither that Bayesian reasoning is useless nor that every update infects every belief. The conclusion is narrower and more structural. In open-world inquiry, Bayesian updating is not self-applying. It presupposes a scoping structure that determines what the evidence bears on, when neighboring domains become live, and when apparently separate local models must be coupled. Once this is conceded, the framework looks less like a complete epistemology of inquiry and more like one disciplined component within a larger epistemic system.
  ],
  show-toc: true,
)

== 1. Introduction

Suppose a person has had a persistent cough for six weeks. What should a rational inquirer update about? The obvious answer is: respiratory disease. The live hypotheses might include infection, asthma, reflux, or lung cancer. But the same observation may also bear on mold in the house, a recently changed medication, workplace irritants, wildfire smoke exposure, or a building-wide environmental problem. And once those wider possibilities become live, they can feed back into the earlier, narrower medical assessment. The question is not merely which hypothesis gets the highest posterior within a fixed space. It is why that space was the right space in the first place.

This paper studies that upstream problem. Bayesian epistemology is often presented as a theory of rational belief revision: specify a hypothesis space, assign priors and likelihoods, and conditionalize on the evidence. In one strong self-presentation of the view, Bayesian conditionalization "offers itself as the complete story as to how to take evidence into account" (Strevens 2006, p. 44). Our claim is that open-world inquiry requires an earlier epistemic act that the thin Bayesian formalism does not itself supply. An inquirer must determine what the evidence is evidence for, which neighboring domains are live, and when apparently local reasoning must widen or couple with other domains. Bayesianism can operate only after those scoping decisions have already been made.

The point is easy to miss because, in textbook applications, the scoping work is already done. A clinical test is interpreted inside a medical model. A coin flip is interpreted inside a small hypothesis space. A model comparison exercise is interpreted inside a fixed family of candidate models. In those settings the inputs to Bayes' theorem look clean. But open-world inquiry is precisely what matters philosophically, and there the live problem-space is rarely given for free. A scientist encountering an anomaly must decide whether to remain inside the current theory, expand the local model, or treat the anomaly as evidence that a different domain or causal structure has become relevant. A doctor deciding how to reason from a persistent cough must decide whether the case stays inside a narrow disease frame or widens into housing, toxicology, or epidemiology. These are not peripheral implementation details. They are load-bearing epistemic decisions.

The paper's core claim is therefore modest in formulation but ambitious in consequence:

#quote[In open-world inquiry, Bayesian updating is not self-applying. It requires a prior scoping structure that determines what the evidence is evidence for, when neighboring domains become live, and when local models must be widened. Bayesianism can be supplemented with such structure, but then the distinctively Bayesian machinery functions inside a broader epistemic package rather than constituting a complete epistemology on its own.]

This claim should be read in layers. The base claim is one of incompleteness: bare Bayesianism does not itself generate the scoping structure it needs. The main philosophical payoff is a retreat-to-modesty result: once that is conceded, Bayesianism looks less like a complete epistemology of inquiry and more like a coherence-preserving update engine inside a larger system. A stronger self-undermining reading is available, but only conditionally, against ambitious Bayesian self-presentations that treat probabilistic discipline plus conditionalization as sufficient to guide inquiry in general.

Throughout, the target is the stronger inquiry-guiding conception of Bayesianism: the idea that probabilistic representation plus Bayesian updating can substantially direct rational inquiry in open-world settings. That target is not fictional. Canonical presentations of Bayesian orthodoxy model the ideal epistemic agent in terms of probabilism plus conditionalization (Greaves and Wallace 2006, p. 607), and survey treatments describe the probability calculus as containing "everything that an agent's rational degrees of belief have to satisfy" (Hartmann and Sprenger 2010, p. 610). The paper does not deny that one can build broader Bayesian packages containing causal graphs, structured model search, feature selection, awareness-growth machinery, or completion principles. It argues instead that once those additions do the load-bearing work, the distinctively Bayesian core no longer constitutes a complete epistemology on its own.

The paper develops two concrete payoffs from this general scoping point. The first concerns locality. When a neighboring-domain hypothesis is made explicit by refining a local catch-all, later evidence about that new domain can destroy any nontrivial strong locality guarantee for the old local hypotheses. The cleanest surviving Bayesian escape preserves only ratios among the old hypotheses, not robust local confidence. The second concerns modularity. Local posteriors over different partitions can be perfectly reasonable taken one at a time, yet fail to determine a unique globally coherent epistemic state once overlapping hidden residual structure is admitted. Uniqueness can be restored only by adding richer global structure, completion principles, or new coupling evidence.

These are not isolated mathematical curiosities. They are symptoms of the same upstream issue. The framework does not itself tell the inquirer when a neighboring domain should become live, when a local catch-all should be refined, or when two apparently separate model fragments should be treated as overlapping parts of a single problem. Once those scoping decisions are made explicitly, the intuitive picture of stable local updating and clean modular composition can break down.

The paper proceeds as follows. Section 2 formulates the scoping problem and distinguishes it from nearby issues such as evidence individuation, hypothesis-space refinement, and modular/global coupling. Section 3 develops the motivating cases, focusing on the persistent-cough example and a pair of `House, M.D.` cases that dramatize the widening problem vividly. Section 4 presents the first formal payoff: a locality-failure result under honest expansion. Section 5 presents the second: a non-unique global embedding result for modular local posteriors with overlapping residual structure. Section 6 pressure-tests Bayesian repairs by asking whether the enriched framework remains open, principled, and tractable. Section 7 returns to the paper's main philosophical conclusion: Bayesianism remains useful, but in open-world inquiry it is not self-sufficient.


== 2. The Scoping Problem

Bayes' theorem is not under attack here as a piece of mathematics. The theorem tells us how priors and likelihoods combine once a hypothesis space and an evidential proposition have already been specified. The problem is that open-world inquiry must determine those inputs before conditionalization can begin. In particular, it must determine what the evidence is evidence for.

This scoping problem is related to, but distinct from, several nearby issues.

First, it is not identical to evidence individuation. The evidence-individuation problem asks how raw observations are carved into discrete evidence items and how their dependency structure is determined. Pollock explicitly raises the prior question of what even counts as evidence for Bayesian conditionalization (Pollock unpublished manuscript, p. 14). Novack shows that probabilistic accounts of evidential variety can depend on how a body of evidence is described rather than on a stable evidential property of the body itself (Novack 2007, pp. 701-702). Jones shows, in a different setting, that inferential procedures can be structurally unstable because they require ad hoc individuation of items of evidence (Jones 2018, pp. 273-274). The present problem sits one level outward. Even if the observations are already individuated, an inquirer still has to decide which of them belong in the current update problem at all, which domains they bear on, and when apparently separate domains should be treated as part of a single inferential task. Scoping is therefore a level-outward problem: evidence individuation asks how a given evidential body is carved, whereas scoping asks what inferential task that body belongs to at all.

Second, it is not identical to ordinary hypothesis-space refinement. Refinement concerns what happens once an agent already knows that a new possibility belongs in the space. The scoping problem asks how the agent knows that a neighboring domain or explanatory family is live in the first place. Before the environmental hypothesis is named explicitly, the persistent cough may be treated as a medical problem. After enough structure is noticed, the same case may become partly about housing, toxicology, or public health. The question is what justifies that widening.

Third, it is not identical to global coherence in the abstract. The modular/global issue arises only after the inquirer has already decided that two local models overlap. The scoping problem asks when that overlap should be admitted and how the need for coupling is recognized.

The easiest way to see the pressure is to return to the persistent-cough case. Suppose the initial live hypotheses are infection, asthma, reflux, and lung cancer. That looks like an ordinary medical inference problem. But the same evidence might also bear on mold exposure, a shared ventilation problem, a medication side effect, or a local pollution event. If the inquirer already knows enough to recognize those as live neighboring domains, then the scoping judgment depends on substantial explanatory background knowledge. If the inquirer does not know enough, she is liable to run the wrong update problem. Either way, the Bayesian formalism itself has not yet done the crucial work.

This suggests a layered diagnosis.

=== 2.1 Incompleteness

The base claim is incompleteness. Bare Bayesianism does not itself generate the scoping/relevance structure it needs in open-world inquiry. It presupposes a space of live hypotheses, a relevance relation between evidence and domains, and a judgment about when local reasoning must widen. None of these follows from conditionalization alone.

A sophisticated Bayesian may object that this is unfairly narrow. On that broader view, Bayesian inquiry already includes causal modeling, feature selection, model search, and other forms of structural guidance. That reply matters, but it does not dissolve the present argument. Gelman and Shalizi, for example, explicitly argue that successful Bayesian practice depends on model checking and revision that go beyond confirmation-by-conditionalization alone (Gelman and Shalizi 2013, pp. 8-10). That strengthens rather than weakens the present diagnosis: it confirms that the thin update-centered core is not self-applying and pushes the debate onto whether the broader package should still count as a complete Bayesian epistemology or as a larger inquiry framework within which Bayesian updating plays one disciplined role.

This incompleteness claim is the scoping-side analogue of the evidence-individuation critique. In the individuation case, the framework needed prior structural knowledge to avoid double-counting. Here, it needs prior structural knowledge to know what update problem it is even solving. The two problems are distinct, but their underlying shape is similar: correct application requires structural input that the thin Bayesian core does not itself produce.

==== Objection: Every epistemology needs framing

A natural reply is that this proves too much. No epistemology determines its own application conditions from nowhere. Scientific inquiry always needs problem formulation, background theory, and domain knowledge. If Bayesianism needs scoping judgments, that may simply reflect the general human epistemic condition rather than a special weakness of Bayesian thought.

==== Response

That objection is partly right, and the paper should concede as much. The claim is not that only Bayesianism needs framing. The claim is narrower: Bayesianism is often presented as if probabilistic representation plus conditionalization substantially directs inquiry once evidence arrives, whereas in open-world settings the load-bearing work is still being done by prior scoping decisions. The point is therefore comparative and architectural, not metaphysical. Bayesianism can survive the objection, but only by retreating to the more modest claim that it is a disciplined update engine inside a larger epistemic practice.

=== 2.2 Retreat To Modesty

A modest Bayesian can accept this without contradiction. She can say: of course Bayesianism is not a magical discovery machine. Model construction, feature selection, causal reasoning, and background theory are part of inquiry. Bayes tells you how to update once a model is in place.

This reply is coherent, but it is not philosophically costless. Once admitted, Bayesianism looks less like a complete epistemology of inquiry and more like one disciplined component inside a larger epistemic package. The package does the genuinely load-bearing work of deciding what the evidence is about, which domains are live, and when the model must expand or couple. Conditionalization then preserves coherence within the structure already supplied.

That is why the retreat matters. It is not a trivial clarification. It revises what kind of theory Bayesianism is being offered as.

=== 2.3 Conditional Self-Undermining

A stronger reading is available, but only conditionally. If Bayesianism is presented as a general and self-sufficient theory of rational belief revision, then the scoping problem becomes self-undermining. The framework needs prior relevance and domain-structuring judgments in order to know where and how to apply itself, yet those judgments often depend on the very explanatory understanding that successful inquiry is supposed to produce.

This stronger reading should not be made unconditional. A modest Bayesian can always deny that the framework was meant to discover relevance from scratch. But against ambitious formulations of Bayesianism, the point has bite. A framework that needs prior scoping structure in order to know where it applies cannot straightforwardly be the whole story about rational inquiry in open-world settings.

=== 2.4 Why The Formal Results Matter

By itself, the incompleteness claim might seem unsurprising. Every epistemology starts somewhere. What gives it force here are the formal payoffs developed later in the paper.

Once scoping is handled honestly by explicit widening, strong locality can fail. A previously local posterior can turn out to be highly non-robust once a neighboring-domain hypothesis is made explicit and later evidence strongly favors it. Once scoping is handled honestly by admitting overlapping modular structure, local summaries need not determine a unique global state. In both cases the intuitive picture of clean local Bayesian reasoning survives only because the scoping burden has been hidden upstream.

The paper's strategy is therefore not to claim that Bayesianism alone is uniquely flawed because it needs background structure. The strategy is to show that, in this setting, the missing scoping structure is doing enough work that the retreat to modesty becomes a real concession, not a harmless clarification.

=== 2.5 The Constraint Perspective

The scoping problem can also be expressed as a constraint problem. A satisfactory epistemic system appears to need several things at once:

- openness to unconceived alternatives,
- a non-arbitrary account of what domains and bridges are live,
- tractability for finite inquirers,
- locality in ordinary cases,
- nonlocal sensitivity when genuine cross-domain connections are discovered,
- and coherence across modular local models.

The trouble is that these desiderata pull against one another. The more open the system is, the harder principled scoping becomes. The more honestly it widens, the less robust ordinary locality becomes. The more seriously it treats cross-domain overlap, the less modular sufficiency survives. The toy results developed later should be read as concrete fragments of this larger constraint picture.

=== 2.6 What This Section Establishes

This section has not yet proved a theorem. It has done something prior to theorem-proving: it has identified the target. The target is not Bayes' rule as a formula. The target is the idea that Bayesianism, by its own lights, can guide inquiry once the evidence arrives. In open-world settings, the evidence does not simply arrive already tagged with the right domain, the right neighboring hypotheses, or the right coupling structure. Those are scoping judgments. The remainder of the paper shows what happens once that fact is taken seriously.


== 3. Motivating Cases

The scoping problem is easy to state abstractly and easy to underestimate abstractly. This section uses a mundane anchor case, a documented building-related illness case, and two diagnostic cases from `House, M.D.` to show why the issue is not a philosopher's invention. The point of the examples is not that television medicine is evidentially pristine, nor that the cough case already proves anything. The point is that in ordinary inquiry the main epistemic work is often deciding what domain has become live.

=== 3.1 Persistent Cough

Start with the simplest case. A person has had a persistent cough for six weeks. The narrow medical frame is immediately available. One might consider infection, asthma, reflux, allergies, or lung cancer. In that frame the cough is evidence for respiratory disease, and Bayesian reasoning can proceed in the familiar way once priors and likelihoods are supplied.

But the same observation may also bear on other domains. Perhaps the cough worsens at home but improves elsewhere. Perhaps a blood-pressure medication was changed recently. Perhaps others in the same building are also coughing. Perhaps the timing matches a local smoke event or workplace exposure. At that point the case is no longer purely medical. It is also about housing, toxicology, pharmacology, or public-health conditions.

The core question is not whether these wider hypotheses are possible in the abstract. It is whether the Bayesian framework itself tells the inquirer when to widen from the narrow medical frame into those neighboring domains. If the answer is yes, that answer needs to be stated. If the answer is no, then the widening judgment is being supplied elsewhere.

This case already shows why the issue cannot be dismissed as a merely bizarre "everything connects to everything" complaint. The wider hypotheses are mundane. They are precisely the sorts of hypotheses competent inquirers must sometimes entertain. The epistemic difficulty lies in deciding when they become live and how far the space should widen before inquiry proceeds.

=== 3.2 Why Not Everything At Once?

It might be said that the solution is simply to keep all possible domains live from the start. The cough could bear on medicine, housing, pharmacology, pollution, building design, social clustering, and more remote cross-domain possibilities. But this answer only relocates the problem. If every observation is treated as simultaneously live in every connected domain, then ordinary inquiry inherits a combinatorial burden it cannot realistically manage. The inquirer still needs a principled stopping rule or ranking rule for which bridges matter now.

This is why the scoping problem is not solved by invoking logical possibility. The question is not whether an explanatory bridge can be imagined. The question is which bridges are live enough, relevant enough, and well-motivated enough to deserve entry into the actual update problem. That is a scoping judgment, not a corollary of Bayes' theorem.

=== 3.3 A Real Building Case

The same pattern appears outside fiction. Kramer et al. report a family whose water-damaged home developed severe mold infestation after drainage and moisture problems. The children presented with nocturnal cough, sleep disturbance, and recurrent respiratory infections; the mother developed nocturnal irritable cough, chronic rhinitis, and dyspnea; the father, who was less exposed, had a milder pattern of nocturnal irritable cough, rhinitis, and fatigue (Kramer et al. 2021, Abstract; Results). The investigators trace the case through building moisture intrusion, mold growth, and the distribution of dampness-related contamination from the basement into sleeping areas on the upper floor (Kramer et al. 2021, Abstract; Results).

This is exactly the kind of case the paper needs. The point is not that every chronic cough is environmental. It is that an apparently local respiratory problem can turn out to be partly a problem about drainage, insulation, crawl spaces, room-to-room transport, and exposure intensity across family members. A competent inquiry widens from symptom-to-disease reasoning into house-level causal structure.

=== 3.4 `House, M.D.` as Diagnostic Theatre

`House, M.D.` is useful here because it dramatizes the exact epistemic act the formalism leaves unarticulated. The show is less about calculating posteriors within a fixed model than about deciding that the current model is too narrow.

In `Detox`, coughing blood initially invites an ordinary differential, and the episode explicitly frames the patient as seeming to worsen even in the hospital. The eventual diagnosis is naphthalene poisoning; the recap ties the diagnosis to a dead cat, termite activity in the walls, and toxin release from the patient's fat stores as he loses weight in hospital (House Wiki, `Detox`, lines 240-243).

In `Airborne`, the eventual cause is methyl bromide poisoning. The recap traces it to a neighboring house being fumigated and to an old electrical service linking the houses, which "was once joined as a single estate" (House Wiki, `Airborne`, lines 254-257). Again, the relevant update problem is not exhausted by disease taxonomy. The inquiry must widen into building structure, environmental contamination, and hidden coupling across locations. The key move is recognizing that the case is no longer solely about what disease the patient has.

These examples should not be treated as evidence in their own right for the paper's philosophical claims. They serve a different purpose. They make visible what ordinary Bayesian presentation tends to hide: the hard epistemic work often lies in deciding that the case is no longer the case you first thought it was.

=== 3.5 What The Cases Show

The cough case, the documented building case, and the `House` cases together illustrate three connected points.

First, apparently local evidence often has neighboring-domain implications. A symptom, anomaly, or observation can begin inside one conceptual frame and later force inquiry into another.

Second, the widening judgment is itself epistemically substantial. It depends on background explanatory understanding, causal imagination, and domain competence. It is not simply the mechanical output of conditionalization.

Third, once the widening occurs, the earlier local posterior may turn out not to be robust. That is the bridge to the formal sections. The point is not merely that the agent had the wrong hypothesis in mind. It is that the agent may have been solving the wrong update problem.

=== 3.6 Transition To The Formal Results

The next two sections make these pressures precise.

Section 4 considers what happens when a neighboring-domain hypothesis is made explicit by refining a local catch-all. The result is a locality failure: strong locality cannot be preserved uniformly once later evidence strongly favors the newly explicit hypothesis.

Section 5 considers what happens when apparently separate local models are allowed to overlap through shared hidden residual structure. The result is a modularity failure: the local summaries do not determine a unique globally coherent state.

The cases in the present section are therefore not window dressing. They motivate exactly why those two formal results should be read as philosophically significant rather than as isolated features of toy models.


== 4. Locality Failure Under Honest Expansion

This section develops the first formal payoff of the scoping problem. The guiding thought is intuitive: if later evidence primarily concerns a newly explicit neighboring domain, then previously local hypotheses should remain approximately stable. The toy model shows that this natural locality thought cannot be maintained in any strong form once model expansion is handled honestly.

=== 4.1 Setup

Suppose the agent begins in a local medical space with three hypotheses:

- `M1`: one ordinary medical cause,
- `M2`: another ordinary medical cause,
- `C`: a local catch-all covering "some other medically framed cause."

After observing cough evidence `c`, the agent has posterior:

$ P(M_1  |  c) = p_1,quad
P(M_2  |  c) = p_2,quad
P(C  |  c) = p_c $

with all three values positive and summing to one.

The agent later recognizes that part of the catch-all should be refined into a newly explicit neighboring-domain hypothesis:

- `E`: an environmental cause such as mold, shared toxin, or HVAC contamination,
- `R`: the residual remainder of the old catch-all.

So the refinement satisfies:

$ P(E  |  c) = alpha p_c,wide
P(R  |  c) = (1-alpha)p_c $

for some $alpha  in  (0,1]$.

This captures honest expansion while preserving stability under pure refinement: simply refining the catch-all does not itself change the already-formed posteriors for `M1` and `M2`.

=== 4.2 New-Domain Evidence

Now suppose the agent receives a new piece of evidence `h` that is strongly diagnostic for the newly explicit environmental hypothesis. For simplicity:

$ P(h  |  E) = 1,wide
P(h  |  M_1) = P(h  |  M_2) = P(h  |  R) = delta, $

where $delta$ is small and positive.

Intuitively, `h` is something like:

- symptoms worsen only at home,
- multiple residents are affected,
- mold is directly discovered in the walls.

The crucial point is that `h` is not just more of the original medical evidence. It is evidence about the neighboring domain that has now been made explicit.

=== 4.3 The Locality Lemma

Under this setup:

$ P(M_i  |  c,h)
=
(p_i   delta)/(alpha p_c + delta(1-alpha p_c)) $

for each old local hypothesis `M_i`. Hence, as $delta  ->  0$,

$ P(M_i  |  c,h)  ->  0 $

and therefore

$ |P(M_i  |  c,h) - P(M_i  |  c)|  ->  p_i. $

So no nontrivial strong locality bound can hold uniformly for the old local hypotheses once the refinement assigns positive mass to the newly explicit neighboring-domain hypothesis and the later evidence strongly favors it.

=== 4.4 What The Lemma Does And Does Not Show

The lemma does not show that Bayesianism is incoherent. It shows something narrower and more useful.

If we require:

+ stability under pure refinement,
+ genuine expandability, so that the neighboring-domain hypothesis gets positive mass,
+ ordinary Bayesian updating in the refined space,

then any strong absolute locality principle fails. Later evidence about the newly explicit neighboring domain can drive the old local hypotheses arbitrarily close to zero.

So the old local posterior was not robust in the intuitive everyday sense. It was provisional on the neighboring domain remaining hidden inside the catch-all.

The algebra reported in this section was also checked numerically in [check_b_toy_model.py](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/checks/check_b_toy_model.py), which reproduces the collapse of old local mass as the new-domain evidence becomes more diagnostic.

=== 4.5 The Surviving Escape

The cleanest Bayesian escape is ratio-locality. In the toy model, because the old local hypotheses receive the same likelihood for the new-domain evidence, their ratio is preserved even as their total mass collapses:

$ (P(M_1  |  c,h))/(P(M_2  |  c,h))

=
(p_1)/(p_2). $

This is a real survival result, and it matters because it marks the strongest sophisticated retreat currently visible in the model. But it is also much weaker than the locality intuition that motivated the problem. Ratio-locality preserves only comparative internal structure among the old local hypotheses. It does not preserve robust local confidence, substantial retained old-block mass, or anything like the idea that neighboring-domain evidence should leave the earlier local posterior largely intact.

==== Objection: Ratio-locality is the only locality Bayesians need

A defender may reply that the section targets the wrong notion of locality. What matters, on this reply, is preserving comparative judgment among the old local hypotheses. If $M_1$ remains twice as plausible as $M_2$ after the new-domain evidence, then the local structure has been preserved in the only sense Bayesian rationality requires.

==== Response

That reply identifies a genuine escape, but it changes the subject. The motivating locality thought was not merely that old hypotheses preserve their internal ranking. It was that evidence primarily about a newly explicit neighboring domain should not automatically drain almost all confidence from the old local block. Ratio-locality is therefore a real but weaker notion of locality. It saves comparative order inside the old block while conceding the failure of robust local confidence.

=== 4.6 Philosophical Significance

Taken in isolation, the lemma might look like a technical fact about refinement. Its importance comes from the scoping problem. The agent had to decide that the environmental domain had become live. Bayesianism did not itself determine that widening. Once the widening was performed honestly, the localist picture many Bayesians rely on turned out not to be secure in any strong sense.

The moral is not that every observation globally erodes every belief. The moral is narrower: when open-world inquiry requires neighboring-domain expansion, strong locality can fail, and the surviving Bayesian notion of locality is substantially weaker than ordinary practice often suggests.


== 5. Modularity and Global Embedding

The second formal payoff concerns modular reasoning. In practice, inquiry is often partitioned into local models: one for medical causes, another for environmental causes, perhaps another for pharmacological mechanisms. This modular structure is attractive because it makes reasoning manageable. The question is whether apparently reasonable local posteriors determine a unique globally coherent epistemic state once cross-domain residual overlap is admitted.

=== 5.1 A Minimal Overlap Model

Consider six mutually exclusive global states:

- `M1`, `M2`: ordinary medical causes,
- `H1`, `H2`: ordinary housing/environmental causes,
- `X`: a shared hidden cross-domain cause,
- `R`: a residual remainder.

Now form two local partitions.

The medical model uses:

- `M1`,
- `M2`,
- $C_M = H_1  union  H_2  union  X  union  R$.

The housing model uses:

- `H1`,
- `H2`,
- $C_H = M_1  union  M_2  union  X  union  R$.

Suppose the local posteriors are:

$ P_M(M_1)=0.35,quad P_M(M_2)=0.25,quad P_M(C_M)=0.40, $

and

$ P_H(H_1)=0.20,quad P_H(H_2)=0.10,quad P_H(C_H)=0.70. $

Each local posterior is perfectly coherent on its own.

=== 5.2 Non-Unique Global Embedding

The global distribution must satisfy:

$ H_1 + H_2 + X + R = 0.40 $

and

$ M_1 + M_2 + X + R = 0.70. $

Given the fixed local masses on `M1`, `M2`, `H1`, and `H2`, both equations reduce to:

$ X + R = 0.10. $

So the local posteriors do not determine the values of `X` and `R` separately. There are infinitely many global embeddings consistent with the same local summaries.

For example:

- Embedding A: $X = 0.10$, $R = 0.00$
- Embedding B: $X = 0.02$, $R = 0.08$

Both reproduce exactly the same local posteriors, yet they differ materially in how much mass is assigned to the shared hidden cross-domain cause.

=== 5.3 Why This Matters

Now suppose the agent receives new evidence `h` that is strongly diagnostic for the shared hidden mechanism `X`. Then the posterior of `X` differs sharply across the two embeddings, even though the pre-update local posteriors were identical. So the local modular summaries are not enough to determine a unique globally coherent update once overlapping hidden residual structure is admitted.

This is not a theorem that everything updates everything else. It is a narrower non-uniqueness result. Modular local posteriors can underdetermine the global state when the local catch-alls overlap through hidden cross-domain structure.

The numerical illustrations behind this toy result were checked in [check_d_overlapping_residual.py](/home/xertrov/src/bayesian-inconsistencies/papers/scoping-problem/checks/check_d_overlapping_residual.py).

=== 5.4 The Obvious Reply

The immediate Bayesian reply is that uniqueness can be restored by adding more structure. That is correct. One can:

- deny overlap by fiat,
- specify the full global ontology from the start,
- add a completion rule such as an equal split or maximum-entropy allocation,
- introduce a coupling parameter,
- or gather new cross-domain evidence that constrains the overlap directly.

But this reply concedes the central point. The local modular posteriors themselves do not determine the unique global state. Uniqueness, if it is restored, comes from added ontological structure, completion principles, or new empirical constraints. In other words, the apparent sufficiency of modular local reasoning depends on hidden upstream decisions about how domains overlap.

==== Objection: There was always a single global model in the background

A natural Bayesian reply is that the section attacks an artifact of modular exposition. Strictly speaking, there is always one richer global model in the background; local models are only summaries, marginals, or practical approximations. If so, the failure of local summaries to determine a unique embedding is not a defect in Bayesianism. It is just a reminder not to confuse fragments with the whole.

==== Response

That reply is coherent, but it yields exactly the conclusion this section needs. If a unique global state exists only because a richer background model was already supplied, then modular local posteriors were never epistemically sufficient on their own. The section therefore does not show that Bayesian global modeling is impossible. It shows that modular sufficiency depends on prior coupling and overlap decisions not encoded in the local posteriors themselves.

=== 5.5 Connection Back To Scoping

This is where the result joins the paper's main line. The reasoner must decide whether the medical and housing models are genuinely separate modules or whether they share hidden structure. That is a scoping/coupling judgment. Bayesianism does not by itself determine when that judgment should be made. Once the overlap is admitted, modular sufficiency disappears.

So the point of the section is not merely that local partitions can fail to glue uniquely. It is that open-world inquiry cannot assume that modular local posteriors compose cleanly unless a scoping decision has already been made about overlap, coupling, and shared residual structure.


== 6. Pressure-Test On Bayesian Repairs

The toy results do not show that Bayesian reasoning is unusable. They show that once scoping is handled honestly, the framework faces pressures that are easy to hide if one begins only after the relevant structure has already been fixed. The natural Bayesian response is therefore not surrender, but repair. This section asks what those repairs buy and what they cost.

Our organizing pressure-test is simple. Any successful repair should still answer three questions:

+ Is it open to unconceived alternatives and newly discovered bridges?
+ Is its scoping principled rather than ad hoc?
+ Is it tractable for finite inquirers?

Those questions are the force of branch `A`. They are not meant to prove that every repair fails. They are meant to reveal what the repair has to give up.

=== 6.1 Fixed-Space Bayesianism

The simplest reply is to deny that the scoping problem is a problem for Bayesianism as such. On this view, Bayesian rationality is always relative to a fixed model. If a model is too narrow, that is a defect in model choice, not in Bayes' rule.

This reply is formally clean, but philosophically limited. It preserves locality and tractability only by declining openness and refusing to explain how the right model is chosen. It therefore does not answer the paper's target. It simply narrows Bayesianism into a theory that begins after the most important open-world decisions have already been made.

=== 6.2 Open-Minded Bayesianism and Awareness Growth

The next reply is more serious. Instead of pretending the initial space is exhaustive, the Bayesian can introduce a catch-all, allow later refinement, and use awareness-growth or Reverse Bayesianism style machinery to preserve some continuity across expansions. This is the spirit of open-minded Bayesianism and related attempts to accommodate newly entertained hypotheses within a probabilistic framework. Wenmackers and Romeijn present open-minded Bayesianism as a conservative extension of Bayesian confirmation theory that introduces a catch-all and preserves probability ratios among the old hypotheses when a new theory is introduced (Wenmackers and Romeijn 2016, pp. 1-3). Sterkenburg and de Heide then sharpen the limit of that repair: they explicitly note that such proposals address how to incorporate externally proposed new hypotheses, not when those hypotheses should be entertained or how they are conceived (Sterkenburg and de Heide 2022, pp. 64-65).

This reply is strongest against the crude objection that space change is impossible within Bayesian thought. It shows that refinement and expansion can be handled more carefully than a naive fixed-space picture allows. But the toy results from this paper still create pressure.

First, branch `B` shows that strong locality does not survive once refinement assigns positive mass to a newly explicit neighboring-domain hypothesis and later evidence strongly favors it. The cleanest surviving escape is ratio-locality, but that preserves only comparative internal structure among the old hypotheses, not robust local confidence.

Second, awareness-growth machinery does not by itself decide when widening is warranted. It helps once a new possibility is already live. The scoping problem concerns how it became live in the first place.

So open-minded Bayesianism is best understood as a partial repair. It handles expansion more honestly, but it does not eliminate the need for a prior scoping structure.

=== 6.3 Objective Bayes, Causal Graphs, and Structured Search

Another reply is to enrich the framework with causal or model-structural machinery. Bayesian networks, causal graphs, feature-selection methods, and objective-Bayesian completion principles can all make scoping less arbitrary.

This is the strongest family of replies in the paper. It avoids the weakest version of our critique, because it does not claim that Bayes alone discovers relevance from nothing. It says instead that rational inquiry requires a structured probabilistic model, and that the structure itself can be principled.

But the structured reply succeeds only by conceding our central point in a more sophisticated form. Once the admissible model class, graph vocabulary, bridge schema, or completion principle is fixed, the distinctively Bayesian part is doing its work inside a structure already carrying major explanatory commitments. That is not a trivial cost. It means the real epistemic labor is being distributed across a broader package rather than delivered by conditionalization alone. That broader package may still deserve the label "Bayesian" in a loose methodological sense. The paper's claim is simply that, once we reach that point, the update-centered core is no longer the whole epistemology.

The pressure from `A` can now be stated cleanly. The more the repair succeeds at principled scoping, the more it seems to rely on extra structure. The more it keeps reasoning tractable, the more it appears to hard-code relevance restrictions. The more it stays open, the harder principled scoping becomes.

==== Objection: Once causal structure is allowed, this is just ordinary scientific modeling

The strongest response in the vicinity says that the paper has merely rediscovered a banal point. Inquiry needs causal structure, model criticism, and theory revision; Bayes then updates within that structure. Nothing especially threatening to Bayesianism follows from that.

==== Response

That response is powerful against any attempt to sell the paper as a refutation of all Bayesian practice. But it does not neutralize the argument actually made here. The paper's central claim is precisely that once causal structure, model criticism, and expansion rules do the decisive work, the update-centered Bayesian core no longer constitutes a complete epistemology of inquiry. The objection therefore marks the retreat-to-modesty endpoint rather than defeating it.

=== 6.4 Global Models As The Final Retreat

The strongest reply to `D` is to deny that modular local posteriors were ever meant to be sufficient on their own. In principle there is one richer global model; local models are only approximations, marginalizations, or practical fragments.

This reply has force. It restores uniqueness if the richer global structure is actually supplied. But it also gives away much of the practical picture many Bayesian discussions rely on. If the global structure has to be fixed in advance in order for modular reasoning to be legitimate, then modular reasoning was never foundational. It was heuristic all along.

This is not a knock-down objection to global Bayesian modeling. It is a clarification of what follows from adopting it. The more the Bayesian appeal to global structure succeeds, the more clearly Bayesian updating becomes one component in a larger system whose decisive epistemic work lies in model construction, coupling, and scope management.

=== 6.5 What Survives The Pressure-Test

The most charitable conclusion is not that every Bayesian repair fails. The right conclusion is that every serious repair pays a price:

- fixed-space Bayesianism pays in openness,
- awareness-growth approaches pay in upstream scoping dependence,
- structured search pays in extra-formal model commitments,
- global modeling pays in tractability and in the practical sufficiency of modular local reasoning.

That is enough for the paper's purpose. The repairs do not show that the scoping problem dissolves. They show which epistemic virtue must be weakened, outsourced, or relocated in order to manage it.


== 7. Discussion

The argument of the paper is now in view. The scoping problem is the shared core. Branch `C` states it philosophically: Bayesianism does not itself determine what the evidence is evidence for in open-world inquiry. Branch `B` shows one cost of handling the problem honestly by explicit widening: strong locality can fail. Branch `D` shows another cost of handling it honestly by admitting overlap among local models: modular summaries need not determine a unique global state. Branch `A` asks what any repair must sacrifice in order to avoid these pressures.

=== 7.1 What The Paper Does Not Claim

The paper does not claim that Bayesian reasoning is useless. It does not claim that every observation rationally updates every belief. It does not claim that no globally coherent model can ever be constructed. It does not claim that every use of modular local Bayesian models is illegitimate.

Those stronger claims would be false or at least poorly supported by the arguments developed here. The paper's claims are more structural and more targeted.

What the paper does claim is that the thin Bayesian update core does not itself determine the scoping structure required for its own successful application in open-world inquiry. Once that is taken seriously, the intuitive pictures of stable local updating and clean modular composition become conditional on upstream scoping decisions that are not supplied by Bayes' rule itself.

=== 7.2 Why Retreat-To-Modesty Is Substantive

The modest Bayesian can accept much of this and say that there is no embarrassment in it. Scientific inquiry always requires model construction, causal judgment, and problem framing. Bayes was never supposed to do everything.

That reply is coherent. But it is philosophically substantive, not deflationary. It means that Bayesianism should no longer be presented as a complete account of rational inquiry. It should be presented as one disciplined component within a larger epistemic system. The core normative burden then shifts to the very scoping and coupling judgments that the framework does not itself generate.

This is why the paper's main payoff is not a dramatic inconsistency theorem. It is a redistribution of explanatory credit. Once open-world inquiry is in view, the central epistemic work is not exhausted by conditionalization. The load-bearing work includes deciding what problem-space is live, what neighboring domains matter, and when local models must be coupled. Bayesianism may still be valuable within that package, but it is no longer the whole package.

=== 7.3 The Role Of The Formal Results

The formal sections matter because they prevent the modesty reply from collapsing into a harmless "of course models matter" truism.

Branch `B` shows that the consequences of honest expansion are not mild. Once a neighboring-domain hypothesis is given positive explicit mass, later evidence can drive the old local hypotheses arbitrarily close to zero. The surviving ratio-locality escape preserves only comparative internal structure among the old hypotheses, not the robust local confidence that ordinary localist intuitions often presume.

Branch `D` shows that modular underdetermination is not just a sociological worry. Two perfectly coherent local summaries can fail to determine a unique global state once overlapping hidden residual structure is admitted. Uniqueness can be restored, but only by adding more global structure, completion rules, or empirical coupling information. Again, the load-bearing work has shifted upstream.

=== 7.4 Relation To Existing Work

The argumentative architecture of the paper does not require every component to be equally novel. The scoping diagnosis in branch `C` is primarily a synthesis and reframing of pressures already visible in work on evidence description, evidential variety, model dependence, and open-minded Bayesian repair (Pollock unpublished manuscript, p. 14; Novack 2007, pp. 701-702; Gelman and Shalizi 2013, pp. 8-10; Wenmackers and Romeijn 2016, pp. 1-3). The `B` result is the closest thing in the paper to a new formal payoff: it isolates a sharp distinction between strong locality failure and the surviving ratio-locality escape. The `D` result is presented more cautiously. Its role is to make vivid the dependence of modular sufficiency on prior coupling structure, not to carry the full burden of novelty by itself. Recent local/global obstruction work by Bruhacs (2026) is structurally adjacent, but it studies when locally Bayesian public evidence charts glue into a single global affine evidence space rather than the underdetermination created by overlapping residual mass in modular posterior summaries.

=== 7.5 Where This Leaves Bayesianism

The most defensible overall picture is therefore this:

- Bayesian updating remains a powerful coherence discipline.
- It remains highly useful in well-scoped, fixed-structure domains.
- But in open-world inquiry it is not self-applying.
- Its successful application depends on a scoping structure that tells the reasoner what the evidence bears on, when local models must widen, and when modular summaries must be coupled.

Once that dependence is admitted, Bayesianism no longer looks like a complete epistemology of inquiry. It looks like one rigorous part of a larger epistemic ecology.


== 8. Conclusion

The question that opened the paper was simple: hypothesis space for what? Bayesianism is usually presented as if the hard part begins once the evidence arrives and the update rule is applied. Open-world inquiry does not permit that simplification. Before conditionalization can begin, an inquirer must determine what the evidence is evidence for, what neighboring domains are live, and when apparently local reasoning must widen or couple with other local models.

That is the scoping problem.

The paper has argued that this problem is not an incidental practical nuisance. It is structurally upstream of the Bayesian machinery. Branch `C` identified the philosophical shape of the problem: Bayesianism does not itself generate the scoping structure it needs. Branch `B` showed one consequence of handling the problem honestly by explicit widening: strong locality can fail once a neighboring-domain hypothesis is made explicit and later evidence strongly favors it. Branch `D` showed another consequence of handling it honestly by admitting cross-domain overlap: modular local posteriors need not determine a unique global state once hidden residual structure is shared. Branch `A` then pressure-tested the available repairs by asking whether they remain open, principled, and tractable.

The conclusion is not that Bayesian reasoning is useless. The conclusion is that in open-world inquiry it is not self-sufficient. The framework presupposes a scoping structure that tells the inquirer what counts as a live domain, what the evidence bears on, and when apparently local questions must be widened. Once that structure is admitted, Bayesianism looks less like a complete epistemology of inquiry and more like one disciplined component within a larger epistemic system.

That is already a substantial philosophical result. It means that the most consequential epistemic work in open-world reasoning cannot simply be identified with conditionalization itself. The decisive work often lies in the prior act of deciding what the problem is a problem about.

== References

=== Academic References

- Brössel, Peter (2023). "Learning from Experience and Conditionalization." _Philosophical Studies_ 180(9): 2797-2823. DOI: #link("https://doi.org/10.1007/s11098-022-01995-3")[10.1007/s11098-022-01995-3]
- Bruhacs, Lorand (2026). _Local Bayes Charts: Descent, Obstruction and Global Non-Affine Order_. Preprint. DOI: #link("https://doi.org/10.5281/zenodo.19057746")[10.5281/zenodo.19057746]. PhilArchive version: #link("https://philarchive.org/archive/BRULBC")[https://philarchive.org/archive/BRULBC]
- Gelman, Andrew, and Cosma Rohilla Shalizi (2013). "Philosophy and the Practice of Bayesian Statistics." _British Journal of Mathematical and Statistical Psychology_ 66(1): 8-38. DOI: #link("https://doi.org/10.1111/j.2044-8317.2011.02037.x")[10.1111/j.2044-8317.2011.02037.x]
- Kramer, Axel, Thomas A. Wichelhaus, Volkhard Kempf, Michael Hogardt, and Kai Zacharowski (2021). "Building-related illness (BRI) in all family members caused by mold infestation after dampness damage of the building." _GMS Hygiene and Infection Control_ 16: Doc32. DOI: #link("https://doi.org/10.3205/dgkh000403")[10.3205/dgkh000403]. PMC: #link("https://pmc.ncbi.nlm.nih.gov/articles/PMC8662741/")[https://pmc.ncbi.nlm.nih.gov/articles/PMC8662741/]
- Greaves, Hilary, and David Wallace (2006). "Justifying Conditionalization: Conditionalization Maximizes Expected Epistemic Utility." _Mind_ 115(459): 607-632. DOI: #link("https://doi.org/10.1093/mind/fzl607")[10.1093/mind/fzl607]
- Hartmann, Stephan, and Jan Sprenger (2010). "Bayesian Epistemology." In _The Routledge Companion to Epistemology_, edited by Sven Bernecker and Duncan Pritchard, 609-620. London: Routledge. Author-hosted version: #link("https://www.laeuferpaar.de/Papers/BayesianEpistemology.pdf")[https://www.laeuferpaar.de/Papers/BayesianEpistemology.pdf]
- Jones, Nicholaos (2018). "Critical Epistemology for Analysis of Competing Hypotheses." _Intelligence and National Security_ 33(2): 273-289. DOI: #link("https://doi.org/10.1080/02684527.2017.1395948")[10.1080/02684527.2017.1395948]
- Moretti, Luca, and Ken Akiba (2007). "Probabilistic Measures of Coherence and the Problem of Belief Individuation." _Synthese_ 154(1): 73-95. DOI: #link("https://doi.org/10.1007/s11229-005-0193-0")[10.1007/s11229-005-0193-0]
- Novack, Greg (2007). "Does Evidential Variety Depend on How the Evidence Is Described?" _Philosophy of Science_ 74(5): 701-711. DOI: #link("https://doi.org/10.1086/525615")[10.1086/525615]
- Pollock, John L. "Problems for Bayesian Epistemology." Unpublished manuscript. #link("https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf")[https://johnpollock.us/ftp/PAPERS/Problems%20for%20Bayesian%20Epistemology.pdf]
- Sterkenburg, Tom F., and Rianne de Heide (2022). "On the Truth-Convergence of Open-Minded Bayesianism." _Review of Symbolic Logic_ 15(4): 1144-1172. DOI: #link("https://doi.org/10.1017/S1755020321000022")[10.1017/S1755020321000022]
- Strevens, Michael (2006). "The Bayesian Approach to the Philosophy of Science." In Donald M. Borchert (ed.), _Encyclopedia of Philosophy_, 2nd ed. Detroit: Macmillan Reference USA. Author-hosted version: #link("https://strevens.org/research/simplexuality/Bayes.pdf")[https://strevens.org/research/simplexuality/Bayes.pdf]
- Wenmackers, Sylvia, and Jan-Willem Romeijn (2016). "New Theory about Old Evidence: A Framework for Open-Minded Bayesianism." _Synthese_ 193(4): 1225-1250. DOI: #link("https://doi.org/10.1007/s11229-014-0632-x")[10.1007/s11229-014-0632-x]. Author manuscript: #link("https://romeijn.web.rug.nl/paper/2015_wenmackers_romeijn_-_old_evidence_new_theory.pdf")[https://romeijn.web.rug.nl/paper/2015_wenmackers_romeijn_-_old_evidence_new_theory.pdf]

=== Illustrative Web Sources

- House Wiki (2005). "`Detox`." _House Wiki | Fandom_. Episode page first aired February 15, 2005. #link("https://house.fandom.com/wiki/Detox")[https://house.fandom.com/wiki/Detox]
- House Wiki (2007). "`Airborne`." _House Wiki | Fandom_. Episode page first aired April 10, 2007. #link("https://house.fandom.com/wiki/Airborne")[https://house.fandom.com/wiki/Airborne]
