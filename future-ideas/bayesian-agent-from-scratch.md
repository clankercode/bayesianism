# Future Idea: The Impossibility of Consistent Bayesian Hypothesis Birth

## Status

- State: future idea only
- Paper: none yet

## Summary

Model a Bayesian agent starting from the only logically unchallengeable starting point: a single catch-all hypothesis with probability 1. Then investigate what rules could govern the "birth" of new hypotheses out of that catch-all. Conjecture: no consistent set of rules exists — every possible rule for introducing hypotheses from the catch-all leads to at least one of: logical contradictions, sensitivity to arbitrary choices (ordering, description), or incompleteness (cases the rules can't handle).

## Detailed Description

Standard Bayesian reasoning assumes you already have a hypothesis space {H1, ..., Hn, H_c}. But where did H1, ..., Hn come from? At some point, the agent had only the catch-all. Then someone "thought of" H1, and it had to get some probability mass — which must come from H_c (since probabilities sum to 1).

This idea makes that process explicit and formal. Start with:
- Time t=0: Hypothesis space = {H_c}, P(H_c) = 1
- Time t=1: Agent "conceives" H1. Now space = {H1, H_c'}. What determines P(H1) and P(H_c')?
- Time t=2: Agent conceives H2. Space = {H1, H2, H_c''}. How does this work?
- Also: agent receives evidence E at various times. How does updating interact with hypothesis birth?

The key question: what rules govern the splitting of probability from H_c to a new hypothesis? Can any such rules be:
1. **Internally consistent** — never produce P(X) > 0 and P(X) = 0 for the same X, or violate probability axioms
2. **Order-independent** — conceiving H1 then H2 gives the same result as conceiving H2 then H1
3. **Description-independent** — the probabilities assigned don't depend on how the hypothesis is described (only on its content)
4. **Complete** — can handle any hypothesis that might be conceived, not just special cases
5. **Non-trivial** — actually assign meaningful probabilities (not just: everything gets probability 0 or everything gets equal weight)

## Methodology

### Formal Analysis
- Define a formal framework: time steps, hypothesis birth events, evidence events, and rules governing each
- Attempt to construct rules satisfying all 5 desiderata above
- Prove impossibility results: show that satisfying any 3 of the 5 forces violation of the remaining 2 (or whatever the actual trade-off structure turns out to be)
- Explore the analogy with Arrow's impossibility theorem — a set of reasonable desiderata that are jointly unsatisfiable

### Computational Demonstrations
- Implement a simulated Bayesian agent with various hypothesis-birth rules
- Show concrete scenarios where each rule type breaks:
  - Order-dependent rules: conceive H1 then H2 vs. H2 then H1 → different posteriors
  - Description-dependent rules: same hypothesis described two ways → different probabilities
  - Rules that produce contradictions in specific edge cases
- Visualize the "impossibility landscape" — which combinations of desiderata are satisfiable

### Languages
- Python for the agent simulations
- Possibly a proof assistant for the impossibility result if it's clean enough

## Success Criteria

- A clear impossibility theorem (or set of impossibility results) showing that Bayesian hypothesis birth cannot satisfy basic rationality desiderata simultaneously
- Computational demonstrations making the impossibility tangible
- Connection to the catch-all collapse paper: this result shows the catch-all problem isn't just about assigning P(E|H_c), but about the entire lifecycle of hypotheses in a Bayesian framework

## Key Challenges / Open Questions

1. **Formalization:** How exactly to define "hypothesis birth"? Is it a primitive operation, or should it be reducible to conditioning on some meta-evidence?
2. **Bayesian response:** Bayesians may argue that hypothesis generation is outside the scope of Bayesian reasoning (it only governs updating, not hypothesis creation). Need to address why this retreat is problematic — if Bayesianism can't handle where hypotheses come from, it's incomplete as an epistemology.
3. **Arrow's theorem analogy:** Is the impossibility result genuinely analogous, or is the analogy superficial? Need to be honest about this.
4. **Solomonoff response:** Solomonoff induction claims to handle this by putting a prior over all computable hypotheses from the start. Need to address why this doesn't actually solve the problem (uncomputability, UTM dependence, the prior is still over a fixed space).
5. **What counts as a "rule"?** Need to be precise about the class of functions considered. Too narrow and the impossibility is trivial; too broad and it might not hold.

## Connections to Existing Work

- **Catch-All Collapse paper (Approach B):** This is the constructive/generative complement. The Collapse paper shows the catch-all is problematic in static analysis; this shows it's problematic dynamically.
- **Approach C (self-undermining):** A Bayesian agent that can't consistently introduce new hypotheses is self-undermining — it can't reason about its own model expansion.
- **Problem of new theories (Stanford):** Directly related to Stanford's "problem of unconceived alternatives" but formalized differently.

## Estimated Complexity

**Medium-High.** The formal impossibility result needs careful construction — the desiderata must be precise enough that the impossibility is non-trivial but honest. The computational demos are straightforward once the formalism is clear. Estimated 2-3 focused sessions for the formal work, 1-2 for demos.
