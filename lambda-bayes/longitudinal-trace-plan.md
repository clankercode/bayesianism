# Longitudinal Trace Plan

This note records how the `lambda-bayes` project should handle cases that unfold over time instead of appearing as one-shot confirmation episodes.

The motivating example is galaxy rotation evidence, where:

- the evidential situation changes step by step
- the hypothesis space changes step by step
- some uncertainty should remain in the catch-all for a long time

The goal is to keep the project consistent about priors, catch-alls, and hypothesis splitting across time.

The current explicit split standard is summarized in [split-discipline.md](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/split-discipline.md).

## Why This Matters

The current Mercury and Eddington notes mostly take a **time slice** and ask:

> given the live hypotheses at that moment, how robust is the confirmation?

That is useful, but incomplete for cases like galaxy rotation:

- the anomaly becomes clearer gradually
- new hypotheses are introduced gradually
- some hypotheses only become explicit after substantial data accumulation
- Bayesian claims about "what a rational agent should have believed" are easiest to test in a sequential rather than a one-shot reconstruction

So the project should eventually include **longitudinal traces** in addition to static time-slice dossiers.

## Core Rule

For a longitudinal trace, each stage must specify:

1. the explicit hypothesis set at that stage
2. the catch-all at that stage
3. how prior mass moves from stage `t` to stage `t+1`
4. what new evidence arrives at stage `t+1`
5. whether any new explicit hypothesis is split off from the catch-all

This prevents a common error:

- silently replacing the entire hypothesis space between stages

If the explicit space changes, the trace must say how.

The current minimum admissible discipline for doing this is recorded in [split-discipline.md](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/split-discipline.md).

## Working State Variables

At each stage `t`, record:

- explicit hypotheses `H_1^(t), ..., H_n^(t)`
- catch-all `H_c^(t)`
- explicit prior masses `p_i^(t)`
- catch-all mass `u^(t)`
- evidence batch `E_t`
- catch-all likelihood band or value for that batch

And require normalization:

`sum_i p_i^(t) + u^(t) = 1`

## Three Kinds of Transition

Each step in the trace should be one of these:

### 1. Pure evidence update

The explicit hypothesis space stays fixed.

Use ordinary update plus the current catch-all treatment.

### 2. Hypothesis split

A previously unconceived or unmodeled option becomes explicit.

Then:

- create a new explicit hypothesis `H_new`
- subtract its prior mass from the previous catch-all
- preserve ratios among unaffected explicit hypotheses unless there is a reason not to
- record the rule used for the split

This is where the old `mu` problem lives. The trace must make the split rule visible instead of hiding it.

### 3. Regrouping / refinement

A coarse explicit hypothesis gets split into finer explicit subcases.

Example:

- a broad "systematics" bucket later separates into atmospheric refraction, plate distortion, and calibration error

This is not the same as introducing something from the catch-all. It is refining an already explicit bucket.

## When To Split From The Catch-All

A hypothesis should move from `H_c` to explicit status when at least one of these is true:

- it is actively discussed in the community as a live option
- it has enough structure to support nontrivial likelihood assignments
- it becomes decision-relevant in the debate

Until then, it stays in the catch-all.

This keeps the model historically disciplined.

## Minimum Discipline For Batch Invariance

If a longitudinal model is going to claim that `1 x 20` and `20 x 1` are equivalent presentations of the same evidence, it must satisfy all of these:

- one posterior state is carried forward
- new explicit mass is taken from the currently evolved `H_c`
- any batch that crosses a split event is subdivided at that event
- distinct post-split likelihoods are applied only after the split event

If those conditions fail, batching can change the answer.

The current explicit demonstration is in [split_discipline_demo.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/split_discipline_demo.py).

## Failure Boundary

Less discipline is still safe only when:

- there is no split
- the split lands exactly on every batch boundary being compared
- or the new explicit hypothesis inherits the same likelihood as its parent residual bucket

Once a new explicit hypothesis gets a distinct likelihood and the split event sits inside a batch, undisciplined cycle-based splitting fails.

## How To Track Priors Across Time

Default rule:

- preserve ratios among surviving explicit hypotheses
- take new explicit mass from the old catch-all

This is the same basic discipline already motivating the `lambda-bayes` work:

- do not pretend the old explicit priors were never there
- do not silently rewrite the whole prior state when a new option is conceived

## Current Discipline Standard

The project's current minimum discipline standard is:

1. pure evidence updates must be batch-invariant
2. split events must be tied to historical or evidential thresholds, not loop counts
3. if a split falls inside a large batch, the batch must be subdivided there
4. new explicit mass must come from the previous `H_c` or a visible parent bucket
5. residual uncertainty should remain unless there is a positive argument for exhausting it
6. derived split ranges must overlap the acceptable explicit-trace range for the case

This is the strongest current rule set the project can defend without pretending to have a full theory of concept formation.

## Limit Of Under-Discipline

The current numerical limit is already visible in the galaxy checks.

When descendants have distinct post-split likelihoods:

- a disciplined event-based split remains batch-invariant
- a delayed split tied to coarse loop structure can change the state by about `0.3272` in max norm in the representative galaxy setup

So "less disciplined than that" is not a harmless simplification. It can materially change the result.

## Longitudinal Output Targets

A proper longitudinal case should produce:

1. a stage-by-stage hypothesis ledger
2. a stage-by-stage evidence ledger
3. prior envelopes at each stage
4. `u` thresholds at each stage
5. when relevant, `q` thresholds at each stage
6. explicit notes about which hypotheses are still inside the catch-all

That lets us ask:

- did fragility increase or decrease over time?
- did the main uncertainty come from priors, from likelihoods, or from the catch-all?
- when did a later explicit hypothesis stop being merely part of `H_c`?

## Why Galaxy Rotation Is A Good Longitudinal Case

Galaxy rotation is a strong candidate because:

- there is a genuine pre-anomaly stage
- the anomalous pattern emerges over many observations
- multiple response families become explicit over time
- the catch-all stays important for a long time
- it is a clear test of whether Bayesian reasoning can be traced coherently from start to finish

## Relationship To Current Case Work

Mercury and Eddington should remain as static dossier cases.

The longitudinal work should be added as a second layer:

- static dossiers answer: "was this confirmation robust at time `t`?"
- longitudinal traces answer: "how should Bayesian belief have evolved from `t0` to `tn`?"

Both are useful, and the second should reuse the same notation and update discipline as the first.

## Immediate Recommendation

Do not interrupt the Mercury/Eddington section to build the full longitudinal machinery now.

Instead:

- finish the current section enough to have one relatively robust case and one relatively fragile case
- then build a galaxy-rotation longitudinal trace as the first full dynamic case

That will make the project's static and dynamic parts fit together cleanly.
