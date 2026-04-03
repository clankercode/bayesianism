# Steelman Defenses Against "Computational Incoherence"

Working memo for Section 7 of the paper plan. This document aims to reconstruct the strongest Bayesian version of each defense before rebuttal. No quotations are used here. Source references are working references drawn from local project materials and should be page-checked before reuse in the paper.

## 1. The Idealization Defense

### Tier 1 (textbook)
Logical omniscience is an idealization. Bayesian epistemology, like mechanics with frictionless planes or economics with perfect rationality, states a clean normative standard that real agents only approximate. The fact that humans cannot literally satisfy the standard does not show the standard is defective.

This version is easy to attack because it often sounds like a vague appeal to ideal theory without saying what the ideal explains, how approximation is supposed to work, or why this ideal rather than some competitor deserves the privileged normative role.

### Tier 2 (sophisticated)
Bayesianism is not primarily a psychological theory of online cognition. It is a theory of evidential support and rational credal states. On that reading, computational infeasibility is not a direct objection. Normative theories routinely characterize correctness conditions that outrun ordinary agents' real-time capacities. What matters is whether the theory captures constitutive relations among evidence, credence, and choice.

The sophisticated version adds two claims. First, ideal Bayesian coherence unifies a large body of representation theorems, diachronic consistency constraints, and confirmation-theoretic results. Second, finite practice can still be guided by the ideal indirectly: through local approximations, decomposition, external calculation, restricted model classes, and comparative measures of improvement. The right question is not "Can any finite human compute the ideal exactly?" but "Does the ideal identify the correct target state, so that bounded methods can be evaluated by their relation to it?"

### Tier 3 (steelman)
The computational critique conflates a standard of correctness with an implementation procedure. Bayesian epistemology, at its strongest, should be read as a constitutive theory of what it is for a body of graded belief to fit evidence, not as a claim that unaided human agents can always execute the relevant computations in real time. The role of logical omniscience is therefore analogous not merely to a convenient simplification, but to the role of complete consequence relations in logic or equilibrium concepts in economics: it fixes the object of evaluation.

On this reading, the fact that exact satisfaction is computationally out of reach does not by itself threaten the norm. Many successful normative theories are action-guiding without being fully decidable or perfectly self-applying. What they provide is a hierarchy of partial surrogates, certificates, and improvement directions. Bayesianism can do the same. A bounded agent can improve by expanding recognized entailments, reducing internal inconsistency, using better approximate inference, adopting better structured priors, or outsourcing computation. None of that requires a tractable algorithm that decides exact global coherence for arbitrary inputs. It requires only that there be a well-defined standard toward which such improvements are intelligible.

The strongest version of the defense therefore retreats from an over-psychologized reading of Bayesianism and insists on a division of labor:

- Bayesian epistemology supplies the correctness conditions on belief and updating.
- Computational theory studies which bounded procedures can approximate or track those conditions in particular environments.
- Failures of exact tractability show that finite reasoning needs heuristics and external aids, not that the Bayesian norm is incoherent.

The steelman goes further. It argues that the paper's demand for tractable self-verification is misplaced. Normative force does not depend on an agent possessing a decision procedure for checking full compliance. Mathematicians are still governed by standards of proof they cannot mechanically survey in all cases; scientists are still governed by probabilistic norms they can satisfy only partially. If Bayesian coherence remains the uniquely best account of evidential fit, then computational hardness limits implementation, but does not dislodge the theory's normative status.

#### Strongest supporting case
The best support is abductive and structural rather than algorithmic: Bayesian norms still organize confirmation theory, representation theorems, convergence arguments, and successful statistical practice better than available rivals. The defense draws strength from the general pattern that normative theories often specify correctness before feasibility.

#### Claim from our paper threatened most
This most directly threatens `C4` and the transition from `P2`/`P3` to "computationally incoherent." If successful, the paper shows only that bounded agents cannot fully realize the Bayesian ideal, not that the ideal fails as a theory of rational belief.

#### Planned rebuttal and whether it is strong enough
Planned rebuttal: unlike frictionless planes, the distance from Bayesian ideality is unverifiable, and approximation is itself blocked in the general case by van Rooij/Kwisthout-style results.

Assessment: not yet fully strong enough against the steelman. It is a good reply only if the paper establishes that Bayesianism claims more than external correctness conditions, namely an internally usable and normatively action-guiding standard for bounded agents. Without that added step, the idealization defense can absorb infeasibility.

#### Divergence note
This steelman is more modest than some triumphalist Bayesian rhetoric. It preserves Bayesianism as a constitutive ideal while conceding that the ideal need not be fully executable or self-verifiable by ordinary agents.

## 2. Fragmentation (Elga and Rayo 2022)

### Tier 1 (textbook)
People are not globally coherent because they reason in contexts. So instead of one credence function, give the agent different credence states in different situations. Bayesian rationality applies locally within each fragment.

This version is easy to attack because it sounds ad hoc. Without a formal story about contexts, salience, and transitions, "different beliefs in different contexts" risks collapsing into licensed inconsistency.

### Tier 2 (sophisticated)
Elga and Rayo's view is not a casual appeal to context-sensitivity. It is a formally articulated replacement for the single-credence-function model. An agent's state is an access table assigning a coherent probability function to each choice condition. Rationality requires local sentential coherence relative to salient sentences and locally Boolean obviousness conditions, not global omniscience over all propositions at once.

This avoids the chaining problem that destroys naive attempts to require respect only for "obvious" entailments within a single state. Different logical information can be accessible in different conditions, and reasoning is modeled as movement through conditions plus conditionalization on newly accessed logical information. The view preserves expected-utility theory and conditionalization, while explaining why a bounded reasoner can rationally look at a note containing the answer to a hard logic problem.

### Tier 3 (steelman)
The deepest Bayesian reply is that the computational critique targets the wrong representational unit. A finite agent's rational state is not a single globally unified credence function over all propositions she could in principle entertain. It is a structured family of coherent credence functions indexed by informational access, salience, and deliberative context. Once that is recognized, logical omniscience is no longer constitutive of Bayesian rationality. What is constitutive is a weaker but still genuinely Bayesian package:

- each active fragment is probabilistically coherent over the propositions available in that condition;
- transitions between fragments are governed by principled updating, including conditionalization on newly accessed logical information;
- rational deliberation includes metacognitive choices about which thoughts to pursue next, since reasoning itself is costly and selective;
- global rationality is not a single snapshot property but a dynamic profile of local coherence plus pressure toward unification where the stakes justify it.

This is a powerful move because it preserves the core Bayesian thought while rejecting the assumption that all evidentially relevant propositions must be simultaneously accessible to a bounded mind. The single-global-credence picture is then revealed as a modeling artifact inherited from idealized decision theory, not an essential feature of Bayesian epistemology itself.

The steelman also handles the charge of ad hoc fragmentation. Choice conditions and salience are not arbitrary knobs introduced to save a theory from refutation. They are the formal expression of a real fact about cognition: agents access different inferential resources in different contexts, and rational assessment must respect that. The point of the access-table formalism is precisely to keep this contextuality disciplined rather than merely intuitive. Local coherence is still a serious constraint. Reasoning still has a normative direction: increased unification, improved accessibility, and better coordination across fragments.

Most importantly, fragmentation undercuts the paper's central inference from probabilism to logical omniscience. The Bayesian can now say: yes, one row of the access table is not omniscient, but it need not be. Rationality does not require a single probability function that encodes every entailment at once. It requires a well-governed architecture of locally coherent states plus rational transitions between them. That is enough to preserve Bayesian decision theory in a form fit for bounded agents.

#### Strongest supporting case
The strongest support is that fragmentation directly addresses the classic absurdities generated by omniscient single-state models while preserving local coherence, conditionalization, and expected utility. The formal result connecting local Booleanism to local sentential coherence is the key technical support in the literature.

#### Claim from our paper threatened most
This most directly threatens `P2` and the paper's claim that logical omniscience is constitutive of Bayesian coherence. If fragmentation works, the move from probability axioms to global omniscience fails.

#### Planned rebuttal and whether it is strong enough
Planned rebuttal: fragmentation introduces new underdetermined parameters such as choice conditions, salience structure, and obviousness functions, and the adequacy of a fragmentation is itself computationally hard to assess.

Assessment: substantial, but not yet decisive. It is strong only if the paper can show that these parameters are not merely extra modeling structure, but framework-external determinants of what rationality requires for the very same evidence. Otherwise the fragmentarian can say that all realistic epistemologies must index norms to access conditions, and Bayesianism is improved rather than abandoned.

#### Divergence note
This steelman combines Elga-Rayo's formal framework with a more explicit architectural reading: the access table is treated as the proper Bayesian state for bounded agents, not merely a patch on standard Bayesian decision theory.

## 3. Garber-Style Metalinguistic Enrichment

### Tier 1 (textbook)
The agent can learn not only ordinary empirical facts, but also facts about logical relations, such as that a hypothesis entails some evidence. So old evidence can still confirm a theory once the agent discovers the entailment.

This version is easy to attack because it can sound like a technical trick for the old evidence problem rather than a general account of logical uncertainty.

### Tier 2 (sophisticated)
Garber's idea is to enrich the Bayesian language so that propositions about entailment, derivability, explanatory connection, or evidential relevance are themselves objects of uncertainty. The agent need not be logically omniscient, because propositions like "H entails E" or "T has derivation D" are not treated as antecedently certain. When the agent learns one of these facts, ordinary conditionalization can rationally change her credence in `H` even if `E` was already known.

More recent Garber-style work extends the point beyond strict entailment to inductive and explanatory relations. The sophisticated moral is that logical discovery can be represented within Bayesian confirmation theory rather than treated as an external embarrassment to it.

### Tier 3 (steelman)
The strongest version of this defense says that Bayesianism already has the resources to model logical non-omniscience without abandoning the single-credence framework. The mistake is to identify the agent's proposition space with only first-order empirical hypotheses and observations. Real inquiry also involves uncertainty about semantic, mathematical, and metatheoretic structure: whether one theory entails another claim, whether a derivation exists, whether two evidence descriptions are equivalent, whether a model class subsumes another, and so on. These are exactly the sorts of propositions a bounded scientist learns over time.

Once those metalinguistic propositions are explicitly represented, logical discovery becomes an ordinary species of evidential updating. The Bayesian is no longer committed to knowing all entailments in advance. She can assign uncertainty to them, gather proof-theoretic or explanatory evidence, and conditionalize when the relevant dependence is discovered. That move is not an ad hoc rescue. It mirrors actual scientific reasoning, where agents learn what their theories imply only through calculation, simulation, and theorem-proving.

The steelman becomes especially strong when generalized. The point is not merely that one can solve the old evidence problem. It is that a bounded Bayesian can represent a layered epistemic situation:

- object-level uncertainty about the world;
- model-level uncertainty about which structures or laws generate the data;
- meta-level uncertainty about what follows from which model descriptions and under which idealizations.

In such a framework, failure of logical omniscience is expected and perfectly compatible with Bayesian rationality. Conditionalization remains the engine of rational change; the agent simply has a richer evidence space. The single-state Bayesian picture survives, but it becomes reflexive enough to represent uncertainty about its own inferential map.

The strongest version also rejects the complaint that enrichment merely "relocates" the problem. Relocation is exactly what should happen if the original complaint was based on a poorly specified language. Once logical relations are moved inside the space of uncertainty, the agent can be assessed by ordinary Bayesian standards over that enlarged space. She need not have certainty about all possible logical discoveries, any more than she needs certainty about all unconceived empirical hypotheses. She needs only a principled distribution over the epistemically live metalinguistic possibilities generated by her current theories, proof methods, and inquiry context.

#### Strongest supporting case
The best support is that Garber-style enrichment gives a recognizable Bayesian treatment of old evidence and logical discovery without requiring omniscience at the start. Its appeal increases when extended to proof search, explanatory relations, and model-comparison contexts actually encountered in science.

#### Claim from our paper threatened most
This most directly threatens `P2` and, downstream, the claim that logical omniscience is built into Bayesian conditionalization itself. It also puts pressure on `P6` and `P7`, because some alleged failures of catch-all treatment or evidence individuation can be redescribed as uncertainty over metalinguistic structure.

#### Planned rebuttal and whether it is strong enough
Planned rebuttal: enrichment relocates rather than solves the problem, because the space of possible logical discoveries is unbounded, and it creates a second-order catch-all problem concerning undiscovered logical relations.

Assessment: moderately strong, but only if the paper sharply distinguishes a tractable set of epistemically live meta-hypotheses from the full unbounded space. Without that distinction, the Bayesian can reply that no epistemology represents every possibility explicitly, and what matters is whether the enriched language can model the relevant logical discoveries in practice.

#### Divergence note
This steelman extends Garber beyond the old evidence case into a general reflexive Bayesianism about theories, derivations, and evidential structure. That is stronger than Garber's original target, but it is a natural extension already suggested by later literature.

## 4. Resource-Rational Analysis (Icard 2018; Lieder and Griffiths 2020)

### Tier 1 (textbook)
Bayesian norms still matter, but real agents have limited time and memory. So rationality means doing the best Bayesian-style reasoning you can under those limits.

This version is easy to attack because it can sound like an undefined compromise: keep Bayes, add "constraints," and declare the problem solved.

### Tier 2 (sophisticated)
Resource-rational analysis does not merely excuse departures from Bayesian norms. It treats cognition as an optimization problem in which inference quality, decision quality, and computational costs are jointly evaluated. The relevant norm is not exact posterior computation regardless of cost, but the policy that maximizes expected utility once cognitive costs and architectural constraints are included.

In this framework, approximate inference is not a regrettable deviation from rationality. It can itself be rational if it is optimal given stakes, time pressure, memory limits, and environmental structure. Bayesian models remain central because they specify the probabilistic structure relative to which inference quality is assessed.

### Tier 3 (steelman)
The strongest resource-rational defense argues that the paper attacks a straw version of Bayesian normativity: one that treats exact posterior calculation in isolation from the cost of cognition. But no mature theory of rational action should do that. Rationality is always a matter of optimizing under constraints. For finite agents, computational cost is itself one of the relevant facts. Once that is recognized, the right Bayesian norm is not "compute the exact omniscient posterior no matter what," but "deploy the inference-and-deliberation strategy that maximizes expected epistemic and practical value net of computational cost."

That is not a retreat from Bayesianism. It is the correct completion of Bayesian decision theory. Standard Bayesianism already says rational action maximizes expected utility given beliefs. Resource rationality simply extends that logic one level up, treating computation as an action with costs and benefits. The result is a normatively unified picture:

- beliefs are still probabilistic;
- updating is still assessed relative to probabilistic models and decision consequences;
- approximations, heuristics, and stopping rules are rational when they are optimal responses to bounded resources.

On this view, the paper's impossibility theorem would show at most that exact omniscient updating is not the right level of analysis for finite minds. That is unsurprising. It does not follow that Bayesian epistemology fails. Instead, the theorem would motivate a richer Bayesianism that evaluates inference policies rather than isolated end-state credences.

The steelman's strongest move concerns universality. The paper plans to argue that once rationality is indexed to architecture and cost, universality is gone. The resource-rational Bayesian replies: universality was never the claim that every possible agent must share one numerically identical credence state. The universal claim is structural: for any agent, environment, evidence stream, and cost profile, there is a fact of the matter about which inference policy best trades off accuracy, calibration, speed, and computation. Bayesian principles remain universal at that higher level because they still define the space of optimal policies under uncertainty.

This lets the Bayesian absorb the computational critique instead of resisting it. Complexity theory becomes evidence for resource-rational Bayesianism, not against it. Hardness results show why ideal exact inference is often suboptimal for finite agents. They do not show that probabilistic-coherence-based optimization ceases to be the right normative framework.

#### Strongest supporting case
The strongest support is that resource-rational analysis converts boundedness from an embarrassment into an explicit part of the optimization problem. It also has empirical force: in cognitive science, resource-rational models often explain why heuristic or approximate strategies are sensible rather than irrational.

#### Claim from our paper threatened most
This most directly threatens the paper's planned claim that resource-rationality abandons Bayesianism's universality and therefore concedes the central thesis. It also pressures `C4`, because it offers a bounded-agent notion of Bayesian rationality that is computationally realistic by construction.

#### Planned rebuttal and whether it is strong enough
Planned rebuttal: once norms are indexed to architecture, costs, and task environment, Bayesianism ceases to be a universal epistemology and becomes a family of engineering recommendations.

Assessment: currently not strong enough on its own. The steelman can happily redefine universality at the level of optimal policies under constraints. To defeat it, the paper needs to show that the move abandons a specifically Bayesian claim about what evidence itself supports, replacing it with an externally parameterized design problem whose answer is underdetermined by evidence alone.

#### Divergence note
This steelman is more ambitious than some resource-rational work, because it treats resource rationality as the natural completion of Bayesian epistemology rather than a partial retreat from it.

## 5. Logical Induction (Garrabrant et al. 2016)

### Tier 1 (textbook)
Logical induction gives a computable way to have uncertainty about logical truths. So Bayesians can handle logical uncertainty without assuming omniscience.

This version is easy to attack because it slides too quickly from "computable uncertainty over logic exists" to "Bayesianism is saved," without clarifying what exactly is preserved.

### Tier 2 (sophisticated)
Logical induction constructs a computable sequence of market prices for logical sentences that cannot be exploited by any efficiently computable trader. The prices improve over time, learn statistical patterns in deductive processes, and converge toward coherence in the limit. This is a rigorous response to logical uncertainty: it shows that a bounded reasoner can assign nontrivial probabilities to mathematical and logical claims before proof.

The sophisticated version admits that logical induction is not ordinary conditionalization on a fixed prior, but argues that it captures the operational heart of Bayesian rationality: probabilistic belief management constrained by anti-exploitability and self-correction.

### Tier 3 (steelman)
The strongest version says that logical induction reveals what the computationally serious core of Bayesian rationality always was. The key normative insight behind Bayesian epistemology is not exact omniscient conditionalization over a fully closed proposition algebra. It is that rational degrees of belief should be probabilistic, non-dogmatic where proof is unavailable, responsive to incoming information, and disciplined by an anti-exploitation criterion that generalizes Dutch-book reasoning to bounded settings.

Logical induction provides the first mathematically rigorous framework that does this for logical uncertainty. A logical inductor:

- assigns evolving probabilities to logical claims before proof;
- avoids exploitation by all efficiently computable traders, which is the bounded analogue of immunity to sure-loss strategies;
- learns patterns in theorem sequences and pseudorandom-looking domains faster than raw deduction;
- converges toward coherence and correct limiting beliefs without requiring omniscience at finite times.

From the steelman's perspective, this is exactly the right reply to the paper's trilemma. The paper demands finite-time exact coherence, responsiveness, and tractability. Logical induction replies that bounded rationality should instead require feasible inexploitability plus improving probabilistic judgment over time. That is not a betrayal of Bayesianism but a refinement of it under logical uncertainty. If the paper's complaint is that no polynomial-time agent can already know every consequence of her theories, logical induction answers: of course not, and no serious modern Bayesian should require that. What matters is whether there exists a computable discipline of probabilistic belief revision that tracks logical truth well enough, avoids feasible Dutch books, and becomes more coherent as reasoning proceeds. Logical induction shows that there is.

The strongest version of the defense also exploits the paper's own dialectical vulnerability. If the target is "Bayesianism as the logic of science," then showing that the best bounded-agent successor to omniscient Bayesianism is not literally classical conditionalization may not hurt the Bayesian. It may instead show that the Bayesian research program has matured: exact conditionalization was the idealized first pass, and logical induction is the deeper bounded generalization. The anti-exploitation lineage remains continuous even if the mechanics differ.

#### Strongest supporting case
The strongest support is the theorem package around logical induction: no efficiently computable trader exploits the market, logical inductors learn many efficiently recognizable patterns before proof, and coherence is approached in the limit. Among existing formal responses to logical omniscience, this is the most technically impressive.

#### Claim from our paper threatened most
This most directly threatens the paper's "no escape" conclusion in `P9`/`C4`, especially the suggestion that no computable broadly Bayesian treatment of logical uncertainty is available.

#### Planned rebuttal and whether it is strong enough
Planned rebuttal: logical induction is wildly inefficient, only yields good credences in the limit, and is not genuinely Bayesian because it replaces conditionalization with a market-based criterion.

Assessment: partly strong, but it must be handled carefully. The inefficiency and finite-time weakness are real. The "not Bayesian" objection is stronger only if the paper has already fixed a principled boundary around Bayesianism that includes conditionalization and a single credence function as essential. If that boundary is not defended, the steelman can reinterpret logical induction as the best bounded extension of the Bayesian project rather than an abandonment of it.

#### Divergence note
This steelman treats logical induction as continuous with the Bayesian tradition at the level of normative spirit rather than literal update rule. That is broader than what many Bayesians explicitly claim, but it captures the strongest available line of defense.

## Overall Take

Two defenses currently look most dangerous after steelmanning:

- `Fragmentation`, because it directly attacks the paper's move from probabilism to global logical omniscience.
- `Logical induction`, because it offers a rigorous bounded-agent probabilistic framework and can recast the target standard.

The paper's rebuttals to `Idealization` and `Resource-rationality` need sharpening in a similar way. In both cases, the current plan is strongest if the paper argues not merely that exact Bayes is infeasible, but that these moves abandon a distinctive Bayesian claim: that there is a framework-internal, evidence-determined answer to what rational credence should be for bounded agents in logically complex domains.
