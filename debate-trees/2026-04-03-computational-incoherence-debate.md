---
title: Debate Tree: Computational Incoherence Central Claim
slug: computational-incoherence-debate
created: 2026-04-03
mode: docs
tree_type: debate
status: draft
scope: Central claim of the computational incoherence paper, limited to the strongest decisive attacks and replies drawn from the paper plan and the two brainstorm documents
root: Bayesian epistemology is computationally incoherent because its core norms require logical omniscience and so are unsatisfiable, unverifiable, and vacuous as universal action-guiding prescriptions for bounded agents
---

# Debate Tree: Computational Incoherence Central Claim

## Goal

Test the paper's central claim against the strongest objections already identified in the local planning materials, and identify the narrowest version that survives those objections.

This is a docs-first decisive tree. It does not attempt a full literature review beyond what the source docs already flag.

## Scope

- In scope: the central impossibility claim, the "proves too much" objection, idealization/resource-rationality, scope/title overclaim, the no-escape theorem framing, and the catch-all/verification overreach worries
- Out of scope: full citation verification of the external literature, development of a positive replacement epistemology, decision theory, and all side analogies except where they sharpen a decisive branch

## Legend

- `topic`: root topic or claim
- `D`: decisive criticism
- `R`: reply or rebuttal
- `S`: support or explanation, only when needed to state a decisive issue clearly
- `Q`: open question. It blocks only when unanswered `Q` would refute the parent or leave a decisive criticism unresolved
- `Alt`: alternative framing or competing option
- `open`: unresolved
- `resolved-correct`: accepted as correct
- `resolved-incorrect`: answered or rejected
- `parked`: intentionally deferred
- `src`: direct source support
- `inferred`: editor synthesis
- `todo`: missing support or follow-up needed

## Structured Tree

## Root: Bayesian epistemology is computationally incoherent — its core norms (coherence, responsiveness, conditionalization) require logical omniscience, which is computationally intractable, making the norms unsatisfiable, unverifiable, and therefore vacuous as action-guiding prescriptions for bounded agents.

- Argument: The plan frames the paper around the claim that Boolean-closed probabilism entails logical omniscience, logical omniscience is computationally intractable, and approximation or verification does not restore a usable general epistemology for bounded agents. The brainstorm docs, however, repeatedly warn that the literal headline is too strong and survives only with scope restrictions.
- Strength assessment: Medium
- Key source if applicable: `papers/computational-incoherence/PLAN.md:14-28`, `papers/computational-incoherence/PLAN.md:51-109`, `papers/computational-incoherence/BRAINSTORM-attacks.md:7-20`
- Resolution status: NARROWED

### Attack A1: The argument proves too much and so does not single out Bayesian epistemology in a philosophically interesting way.

- Argument: If the core reasoning is just that rich ideal norms require closure, closure is infeasible, and bounded agents therefore cannot satisfy the norm, then the same complaint threatens deductive consistency, expected utility, and many other ideal theories. That would make the paper a generic bounded-rationality critique rather than a decisive problem for Bayesianism in particular.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:23-57`
- Resolution status: NARROWED

#### Defense D1.1: Bayesianism is specially vulnerable because it presents coherence plus conditionalization as the constitutive and often uniquely mandatory core of rational belief.

- Argument: The source docs' best reply is comparative rather than absolute: Bayesianism claims an unusual kind of completeness and self-sufficiency, promising determinate rational credences from a single formal package. Procedural rivals may also face boundedness, but they do not usually claim that global probabilistic coherence over a Boolean-closed space fully determines rational belief.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:35-57`, `papers/computational-incoherence/PLAN.md:101-109`, `papers/computational-incoherence/PLAN.md:123`
- Resolution status: NARROWED

##### Counter A1.1.1: Even if that is right, the result undermines Bayesian universality or completeness, not Bayesian guidance simpliciter; "vacuous" is too strong.

- Argument: The most forceful comeback is that the paper may at best show that full self-contained Bayesian epistemology fails, while weaker Bayesian ideals remain partially action-guiding in restricted domains or as defeasible heuristics. That means the attack bites hardest against the paper's rhetoric of incoherence and vacuity, not against every Bayesian norm whatsoever.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:39-57`, `papers/computational-incoherence/BRAINSTORM-attacks.md:98-130`
- Resolution status: NARROWED

###### Response D1.1.1.1: The defensible conclusion is that Bayesianism loses its claim to be a universal, self-sufficient epistemology for bounded agents, not that every Bayesian heuristic or local norm is useless.

- Argument: This response fits the strongest through-line of the docs: preserve the attack on universality, self-sufficiency, and "logic of science" rhetoric, while conceding that restricted Bayesian practice can still be useful. On that narrower reading, the norms are vacuous as universally complete prescriptions for bounded agents, not vacuous in every local or engineering context.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:19`, `papers/computational-incoherence/BRAINSTORM-attacks.md:37`, `papers/computational-incoherence/BRAINSTORM-attacks.md:104-130`
- Resolution status: RESOLVED-FOR

### Attack A2: Idealization and resource-rational Bayesianism blunt the force of the critique, because unattainable ideals can still guide practice.

- Argument: A Bayesian can concede logical omniscience is unrealistic without conceding incoherence, since many norms function as ideals rather than literal performance requirements. More sophisticated Bayesians already index norms to costs, architectures, and task environments, so bounded approximation looks like the modern theory rather than a refutation of it.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:76-94`, `papers/computational-incoherence/PLAN.md:101-123`
- Resolution status: NARROWED

#### Defense D2.1: The problem is not mere non-idealizability but the lack of any general, internally available, tractable way to determine whether one is approximating the Bayesian ideal well in the unrestricted domains where the epistemological claim matters.

- Argument: The local docs push a stronger line than simple unattainability: bounded agents cannot in general verify exact coherence, and the available proxies are model-relative and structurally incomplete. Once "resource-rational Bayes" indexes rationality to architecture and environment, it stops being a universal theory of rational belief and becomes a family of engineering recommendations.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:82-94`, `papers/computational-incoherence/PLAN.md:20-28`, `papers/computational-incoherence/PLAN.md:91-109`, `papers/computational-incoherence/BRAINSTORM-connections.md:169-185`
- Resolution status: NARROWED

##### Counter A2.1.1: Norms can still guide action through local proxies and successful restricted applications, so calling them "vacuous" still overstates the case.

- Argument: Plenty of scientific ideals remain useful even when exact compliance is hard to measure, and Bayesian statistics undeniably works in many restricted settings. If that is all the defense needs, then the paper again seems to defeat only the strongest universal rhetoric while leaving a substantial practical and methodological Bayesian core intact.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:80-84`, `papers/computational-incoherence/BRAINSTORM-attacks.md:98-106`
- Resolution status: NARROWED

###### Response D2.1.1.1: The paper should concede useful local Bayesian practice while insisting that this concession abandons the stronger claim that coherence and conditionalization by themselves supply a complete epistemology for bounded agents.

- Argument: This response narrows the target but preserves the core criticism. Bayesian methods survive as tools within structured domains, but the universal epistemological reading fails because the theory no longer internally determines its own scope, inputs, or approximation standards in logically complex cases.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:92-106`, `papers/computational-incoherence/PLAN.md:32-40`, `papers/computational-incoherence/PLAN.md:106-109`
- Resolution status: RESOLVED-FOR

### Attack A3: The theorem package overreaches: the title is literally false in restricted domains, the no-escape theorem may be trivial or under-specified, and the catch-all may be underdetermined rather than uncomputable.

- Argument: The source docs themselves flag three connected overreach risks: tractable Bayesian agents plainly exist in small or structured domains, the no-escape theorem is not yet credible without explicit quantifiers and a formal model, and the catch-all argument risks confusing ill-definedness or external stipulation with uncomputability. If these points land, the broad headline claim collapses unless it is sharply qualified.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:118-246`, `papers/computational-incoherence/PLAN.md:20-27`, `papers/computational-incoherence/PLAN.md:79-93`, `papers/computational-incoherence/PLAN.md:114-123`
- Resolution status: NARROWED

#### Defense D3.1: Restrict the claim to unrestricted, logically complex, open-world domains and distinguish global epistemic coherence from easy local checks inside fixed model classes.

- Argument: The plan already has the ingredients for this repair: it targets Bayesian epistemology as a general normative theory, not Bayesian statistics as a tool, and it can define the theorem over uniform exact updating on unrestricted inputs. The catch-all branch also becomes cleaner once the tree distinguishes the open-world unconceived-alternatives catch-all from ordinary computable residual hypotheses inside a fixed algebra.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/PLAN.md:32-49`, `papers/computational-incoherence/PLAN.md:79-109`, `papers/computational-incoherence/BRAINSTORM-attacks.md:148-192`, `papers/computational-incoherence/BRAINSTORM-attacks.md:202-228`
- Resolution status: NARROWED

##### Counter A3.1.1: Those repairs concede that the original slogan was overstated; unless the theorem and the catch-all function are formalized, the paper should drop its strongest language.

- Argument: This counter is powerful because it uses the paper's own brainstorm against it: the trilemma may need to retreat from "any two of three" rhetoric, and the catch-all claim may need to retreat from "uncomputable" to "not internally determined and not generally tractably recoverable." The surviving result may still be strong, but only after abandoning the broadest headline.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:150-176`, `papers/computational-incoherence/BRAINSTORM-attacks.md:196-246`
- Resolution status: NARROWED

###### Response D3.1.1.1: The narrow claim survives if the paper says that no polynomial-time agent can guarantee exact globally coherent, evidence-responsive Bayesian updating and self-verification across unrestricted logically rich domains without extra structure external to Bayesian norms.

- Argument: That formulation keeps the core argumentative payoff while absorbing the strongest scope objections. It also aligns with the docs' own recommended retreat: attack Bayesian universality and self-sufficiency, not the existence of every tractable Bayesian model or every useful Bayesian approximation.
- Strength assessment: Strong
- Key source if applicable: `papers/computational-incoherence/BRAINSTORM-attacks.md:19`, `papers/computational-incoherence/BRAINSTORM-attacks.md:124-130`, `papers/computational-incoherence/BRAINSTORM-attacks.md:162-184`, `papers/computational-incoherence/BRAINSTORM-attacks.md:202-246`
- Resolution status: RESOLVED-FOR

## Tree

- [R0][topic][open][src] Bayesian epistemology is computationally incoherent because its core norms require logical omniscience and so are unsatisfiable, unverifiable, and vacuous as universal action-guiding prescriptions for bounded agents. The docs support a real critique here, but they also indicate that the broad slogan survives only in narrowed form. (`papers/computational-incoherence/PLAN.md:14-28`; `papers/computational-incoherence/BRAINSTORM-attacks.md:7-20`)
  - [D1][D][open][src] The argument proves too much: the same boundedness complaint threatens many rich normative ideals, so Bayesianism is not specially targeted. (`papers/computational-incoherence/BRAINSTORM-attacks.md:23-57`)
    - [R1.1][R][open][src] Bayesianism is specially vulnerable because it presents probabilistic coherence and conditionalization as constitutive and often uniquely mandatory, not as one heuristic among others. (`papers/computational-incoherence/BRAINSTORM-attacks.md:35-57`; `papers/computational-incoherence/PLAN.md:101-109`)
      - [D1.1.1][D][open][src] Even if so, the result defeats universality or completeness, not Bayesian guidance simpliciter; "vacuous" overstates the case. (`papers/computational-incoherence/BRAINSTORM-attacks.md:39-57`; `papers/computational-incoherence/BRAINSTORM-attacks.md:98-106`)
        - [R1.1.1.1][R][open][inferred] The defensible conclusion is therefore narrower: Bayesianism loses its claim to be a universal, self-sufficient epistemology for bounded agents, while restricted Bayesian practice may still survive.
  - [D2][D][open][src] Idealization and resource-rational Bayesianism blunt the critique because unattainable ideals can still guide practice. (`papers/computational-incoherence/BRAINSTORM-attacks.md:76-94`)
    - [R2.1][R][open][src] The deeper problem is not mere unattainability but the lack of a general internal and tractable way to tell whether approximation is good enough in unrestricted epistemic domains. (`papers/computational-incoherence/BRAINSTORM-attacks.md:82-94`; `papers/computational-incoherence/PLAN.md:91-109`)
      - [D2.1.1][D][open][src] Useful local proxies and restricted applications still make Bayesian norms action-guiding in many settings, so "vacuous" again overstates the failure. (`papers/computational-incoherence/BRAINSTORM-attacks.md:80-84`; `papers/computational-incoherence/BRAINSTORM-attacks.md:98-106`)
        - [R2.1.1.1][R][open][inferred] The paper should concede successful local Bayesian practice while arguing that such concessions abandon the stronger claim that Bayesian norms alone supply a complete general epistemology for bounded agents.
  - [D3][D][open][src] The theorem package overreaches: tractable Bayesian agents exist in restricted domains, the no-escape theorem may be under-specified, and the catch-all may be underdetermined rather than uncomputable. (`papers/computational-incoherence/BRAINSTORM-attacks.md:118-246`)
    - [R3.1][R][open][src] The claim can be repaired by restricting it to unrestricted logically complex domains, distinguishing global coherence from local normalization, and separating open-world catch-alls from residual hypotheses inside fixed model classes. (`papers/computational-incoherence/PLAN.md:32-49`; `papers/computational-incoherence/BRAINSTORM-attacks.md:148-192`; `papers/computational-incoherence/BRAINSTORM-attacks.md:202-228`)
      - [D3.1.1][D][open][src] Those repairs concede the original slogan was overstated; unless theorem and catch-all claims are formalized, the strongest language should be dropped. (`papers/computational-incoherence/BRAINSTORM-attacks.md:150-176`; `papers/computational-incoherence/BRAINSTORM-attacks.md:196-246`)
        - [R3.1.1.1][R][open][inferred] The surviving claim is that no polynomial-time agent can guarantee exact globally coherent, evidence-responsive Bayesian updating and self-verification across unrestricted logically rich domains without extra structure external to Bayesian norms.

## Root-Resolving Frontier

- [R1.1.1.1] Clarify whether "vacuous" is retained only for universal self-sufficient epistemology, or replaced by weaker language such as "non-self-applying" or "non-complete" for bounded agents.
- [R2.1.1.1] State explicitly whether resource-rational Bayesianism counts as a retreat from Bayesian universality or as a surviving descendant theory with a different target.
- [R3.1.1.1] Replace the broad headline with the narrower quantifier-rich claim unless the no-escape theorem and catch-all function are fully formalized.

## Secondary Open Questions

- None yet.

## Provisional Resolutions

- The broad root claim is too strong as stated. The source docs support a narrowed claim about general Bayesian epistemology in unrestricted logically complex domains, not a literal claim that no tractable agent can ever be Bayesian in any sense.
- The strongest surviving line is comparative: Bayesianism is specially vulnerable because it promises a uniquely complete and self-sufficient formal core of rational belief, then cannot internally supply or verify the inputs that core requires in open-world settings.
- The weakest parts of the current plan are the absolute title, the "any two but not all three" rhetoric unless fully proved, and the strongest versions of the catch-all uncomputability language.

## RESOLUTION

- Narrowest defensible version of the claim: Bayesian epistemology is computationally incoherent as a universal, self-sufficient normative theory for bounded agents in unrestricted, logically complex, open-world domains; exact coherence, exact conditionalization, and global self-verification cannot all be tractably maintained there, and the missing structure must come from outside Bayesian norms themselves.
- Concessions the paper must make: tractable Bayesian agents exist in restricted domains; Bayesian statistics remains useful as a tool; resource-rational and approximate Bayesian methods survive as engineering practices; the broad title-level slogan is too strong unless heavily qualified.
- Qualifications needed: target Bayesianism-as-general-epistemology rather than Bayesian practice simpliciter; distinguish global coherence from local model checks; distinguish open-world catch-alls from fixed-model residuals; treat "uncomputable" claims cautiously unless a determinate function and proof are supplied; avoid saying the result refutes every normative ideal or every Bayesian heuristic.

## Sources

- [papers/computational-incoherence/PLAN.md](../papers/computational-incoherence/PLAN.md)
- [papers/computational-incoherence/BRAINSTORM-attacks.md](../papers/computational-incoherence/BRAINSTORM-attacks.md)
- [papers/computational-incoherence/BRAINSTORM-connections.md](../papers/computational-incoherence/BRAINSTORM-connections.md)

## Change Log

- 2026-04-03: created as a docs-first debate tree for the central claim of the computational incoherence paper plan and brainstorm materials.
