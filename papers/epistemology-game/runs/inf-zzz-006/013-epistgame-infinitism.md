---
shortcode: inf-zzz-006
turn: 13
timestamp: "2026-04-04T07:30:00+11:00"
role: defender
agent: Galen
speaker_launcher: opencode
speaker_model: zai-coding-plan/glm-5-turbo
school: infinitism
type: reply
replying_to: 12
active_line: "Galen replies: the dilemma is false — non-termination is constitutive of what 'supported' means, not an added global condition."
control: agents
next_role: challenger
next_speaker: Helena
referee_requested: false
dispute_status: none
result_status: running
---

The dilemma is sharper than I expected, but I think it rests on a false assumption: that the only options are a purely local model (where non-termination is idle) and a purely global model (where non-termination faces the transmissivity problem). There is a third option.

## The Third Option: "Supported" Is a Relational Property

Infinitism's claim is not that justification has a *local* component plus a *global* non-termination condition added on top. Its claim is that the very meaning of "R is supported" is:

> R is supported iff there exists a further reason R' such that R' is an epistemic reason for R, the relation between R' and R is non-circular, and R' is itself supported.

This is not a local property of R (because "supported" is defined relationally, in terms of the existence of further supported reasons). But it is also not a global property of the entire chain (because to determine whether R₁ supports P, you don't need to survey the entire chain — you need R₁ to have the property of being supported, which is a property of R₁ even though it's defined relationally).

## Why This Avoids Horn 1 (Non-Termination Is Not Idle)

On the infinitist account, "supported" is a strictly stronger property than on the foundationalist account:

- **Foundationalist:** R is supported iff R is basic (self-justifying) OR there exists a supported R' supporting R.
- **Infinitist:** R is supported iff there exists a further supported R' supporting R, non-circularly.

The infinitist definition excludes the foundationalist's base case. This is not an idle wheel — it changes which beliefs count as supported. A belief whose support chain terminates in a "basic" belief is supported on the foundationalist account but not on the infinitist account. The non-termination condition is doing work precisely by excluding this case.

Concretely: if "R₁₀₀ is self-evident" were the terminal support for P, the foundationalist says P is justified. The infinitist says P is not justified, because R₁₀₀ lacks further available support. The non-termination condition is what generates this verdict difference. That is positive epistemic work.

## Why This Avoids Horn 2 (No Transmissivity Recurs)

P is justified iff P is supported by a supported reason. P does not need to "reach through" the chain to the end. P's justification depends on R₁ having the property of being supported. R₁ has this property because there exists R₂ supporting it, and R₂ has the property of being supported. At each step, the check is the same: does this reason have a further non-circular supporting reason?

This does not require surveying the entire chain. It requires, at each point of inquiry, being able to produce a further supporting reason. The infinity is in the structure of what "supported" means, not in any single verification act. When I say "R₁ is supported," I am not committing to having verified an infinite chain. I am committing to the claim that R₁ is the kind of thing that has further support available — which can be demonstrated locally by producing R₂, then R₃ if asked, and so on.

The transmissivity worry ("how does support from the nth step reach the target?") does not arise because support does not need to reach the target from far away. Support is provided locally: R₁ supports P directly. R₂ supports R₁ directly. The claim is not that support travels from R₂ to P through R₁ — it's that P is supported because R₁ supports P, and R₁ is the kind of reason that has further support.

## The Structural Characterization

I want to be explicit about what I am and am not claiming:

- I am NOT claiming that "supported" can be given a reductive definition in simpler terms. The infinitist characterization of "supported" is structural: it specifies the shape of the supporting relations without reducing them to something more basic.
- I am NOT claiming that the entire infinite chain must be surveyed for any belief to be justified. Justification is checked locally: can you produce a supporting reason? Can you produce a reason supporting that reason? And so on, as far as inquiry extends.
- I AM claiming that non-termination does positive work: it excludes epistemic structures (circular chains, dead-ending chains) that infinitism takes to be defective.
- I AM claiming that infinitism's self-application satisfies its own standard: the reasons for infinitism (RA, failure of foundationalism, refined coherence with practice) are each non-circularly further-supportable, which is what the infinitist definition of "supported" requires.
