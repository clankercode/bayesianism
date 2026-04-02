# Mercury vs Eddington

## Purpose

This note compares the current state of the two leading static cases in `lambda-bayes`.

The point is not to collapse them into one average result. The point is to make the current contrast explicit.

## Current Best Reading

Mercury and Eddington are not pushing in the same direction.

Current best reading:

- Mercury is a case where Bayesian confirmation may survive reasonably well once the explicit hypothesis space is reconstructed more carefully.
- Eddington is a case where confirmation pressure is much more vulnerable because visible observational-systematic explanations remain live.

That is already a substantive project result.

## Structural Difference

### Mercury

Main live pressure:

- unconceived alternatives and the size/behavior of the catch-all

Secondary issues:

- which conceived rivals should be explicit
- how much prior mass late-1915 agents should still assign to those explicit rivals

### Eddington

Main live pressure:

- explicit `H_SYS` systematic-error explanations

Secondary issues:

- the residual catch-all
- the exact weight assigned to Newtonian-style deflection once the accepted reductions are known

So Mercury is mainly a:

- `open-theory-space` problem

while Eddington is mainly a:

- `fragile-data-plus-systematics` problem

## Representative-Point Comparison

These are not the whole cases. They are the current representative points used in the check scripts.

### Mercury: Envelope B representative point

- status: current baseline favorite
- posterior interval for GR: `(0.5813, 0.7136)`
- `u` threshold: `0.2252`
- `q` threshold: `1.8767`
- result: robust above `0.5`

Interpretation:

- Mercury does not currently look fragile by default
- domain-constrained catch-all work matters mainly if the history lands nearer Mercury Envelope A than B

### Eddington: exploratory Scenario A

- posterior interval for GR: `(0.3781, 0.7586)`
- `u` threshold: `0.0668`
- `q` threshold: `0.5140`
- result: not robust above `0.5`

Interpretation:

- a systematics-heavy reading keeps the 1919 confirmation fragile

### Eddington: exploratory Scenario B

- posterior interval for GR: `(0.4748, 0.8842)`
- `u` threshold: `0.1069`
- `q` threshold: `0.8911`
- result: still not robust above `0.5`

Interpretation:

- even a more trustful reading of the accepted reduction remains more fragile than Mercury

## Current Comparative Verdict

If forced to summarize the two cases now:

> Mercury currently leans robust, while Eddington currently leans fragile.

That is not because one case supports GR and the other does not.

It is because:

- Mercury's evidence is cleaner but open-world-theory-sensitive
- Eddington's evidence is noisier and explicitly systematics-sensitive

This makes the project stronger, not weaker.

Why:

- it avoids the impression that every famous confirmation story must come out the same way
- it supports a more credible mixed thesis
- it gives a principled explanation of variation across episodes

## Present Mixed Thesis

The current cross-case picture supports a thesis like this:

> Bayesian confirmation under open-world science is not uniformly fragile. Robustness varies with the structure of the case. Cleaner cases with manageable explicit rivals can remain robust, while high-systematics cases may remain fragile even when the headline theory is better supported than its classical rival.

That is a better project thesis than a blanket "Bayesian confirmation always collapses."

## What Still Needs Tightening

### Mercury

- narrow the prior dispute between Envelopes A and B
- narrow the current likelihood bands
- decide how aggressively domain-constrained `q` work should be pushed

### Eddington

- replace exploratory numbers with tighter historical bands
- decide whether to keep the bundled evidence treatment or model `E_P`, `E_S4`, and `E_S16` stage by stage
- decide how much of `H_SYS` should remain explicit rather than relegated to `H_c`

## Why This Comparison Matters For The Longitudinal Track

The longitudinal galaxy-rotation work should not assume that all confirmation episodes behave like Mercury or all behave like Eddington.

The current static comparison already suggests two distinct failure modes:

- catch-all fragility from open theory space
- fragility from explicit systematics and weak data

The longitudinal machinery should be able to represent both.

## Reproducible Summary

The current representative comparison is reproduced by:

- `lambda-bayes/checks/compare_cases.py`
