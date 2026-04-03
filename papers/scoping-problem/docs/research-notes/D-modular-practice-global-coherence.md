# D: Modular Bayesian Practice vs Global Coherence

## Tension

Practical Bayesian reasoning is often modular:

- medical model here
- housing model there
- pharmacology model elsewhere

But a sufficiently ambitious epistemic system also wants **global coherence**: the agent's total beliefs should fit together, especially when local spaces overlap through catch-alls, awareness growth, or higher-order uncertainty.

The tension is that modular local updating is manageable and realistic, while global coherence may require tracking interactions among domains that are usually treated as separate.

## Why This Matters

This is the branch most directly connected to the catch-all interaction idea. If each local space has its own residual "something else is going on" term, and these residuals overlap, then local posteriors are not obviously independent modules. The same later discovery may simultaneously decompose multiple local catch-alls.

## Toy Example

Start with three local models around a persistent cough:

- medical model
- home-environment model
- workplace-exposure model

Each carries a catch-all. Later, a newly discovered cause such as mold in the building or an HVAC-related toxin cuts across at least two of the models. If the models were updated independently, their local posteriors may now fail to compose into a coherent total view. If they were treated globally from the start, the agent faced a much larger and harder problem.

## Strongest Bayesian Reply

The strongest reply is to deny the contrast:

- there is really one global Bayesian model in principle
- local models are just approximations, heuristics, or marginalizations
- coherence is restored at the highest level even if practice is modular

This is a serious response. The pressure point is whether the "one true global model" is available in any principled and tractable sense, especially in open-world settings with unconceived alternatives.

## Theorem-Friendly?

This branch looks promising for a **dilemma with a toy formalization**.

Possible shape:

- prove or illustrate that independently updated local models with overlapping catch-alls need not embed uniquely into a single coherent global posterior
- show that forcing a global embedding requires exactly the scoping and coupling judgments that the local practice was meant to avoid

This also connects naturally to the existing `idea-babel-bayesians.md` thread about heterogeneous spaces and incompatible catch-alls.

## Best Near-Term Deliverable

- a toy global/local embedding problem
- one example where two local posteriors look fine separately but cannot be combined without additional arbitrary assumptions
- explicit connection to catch-all overlap and awareness growth

## Key Questions

- Is modular Bayesian practice merely heuristic, or is it implicitly committed to a global model that is never actually specified?
- Can overlapping catch-alls be represented in a stable way without building a single large model from the outset?
- Does this branch produce genuine nonlocality, or only a weaker warning about the fragility of modular decomposition?
