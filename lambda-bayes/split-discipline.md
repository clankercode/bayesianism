# Split Discipline

## Purpose

This note states the strongest current rules the `lambda-bayes` project can defend for hypothesis splitting in longitudinal Bayesian traces.

The goal is to make "disciplined" explicit.

## Core Idea

In anomaly-driven science, later explicit hypotheses should not appear by silent prior reset.

They should become explicit by a visible transition from one of two places:

- from the old `H_c`
- or from a previously explicit coarse bucket that is being refined

That is the minimum bookkeeping discipline needed to keep a longitudinal Bayesian trace coherent.

## Current Minimum Discipline Standard

### 1. Pure evidence updates must be batch-invariant

If the explicit hypothesis set is unchanged, then:

- `20 x 1` updates
- `2 x 10` updates
- `1 x 20` updates

must agree up to numerical precision.

If they do not, the update rule itself is broken.

### 2. Split events must be event-based, not loop-based

The trigger for introducing a new explicit hypothesis must be something like:

- a historical date
- an explicitness threshold
- a decision-relevant change in the debate
- a point where the new hypothesis has a distinct likelihood profile

It must not be:

- "after every 20 iterations"
- "after this many samples regardless of what happened"

### 3. If a split point falls inside a coarse batch, subdivide the batch there

This is the key batching rule.

If evidence from observation `11` onward should be treated differently because `H_DM` has become explicit by then, then a `20`-observation batch must be split into:

- pre-split part
- split event
- post-split part

Otherwise the result becomes an artifact of loop size rather than of Bayesian content.

### 4. New explicit mass must come from the previous `H_c` or a parent bucket

For a genuine emergence-from-the-catch-all step:

- create `H_new`
- take its prior mass from the old `H_c`
- preserve unaffected explicit hypotheses unless there is a visible reason not to

This is what keeps the trace tied to one evolving prior state.

### 5. Residual uncertainty should remain unless there is a positive argument for exhausting it

After a split:

- `H_c` should usually stay positive

If a split consumes all of `H_c`, that needs explicit justification.

### 6. Avoid double counting

Once a possibility has been split into an explicit bucket, that same content should not also remain inside the residual `H_c` or an unchanged broad `H_SYS` bucket.

The residual bucket must mean:

- what is still not explicitly represented

not:

- the whole old bucket plus the explicit child on top of it

### 7. Case-level acceptability requires range overlap

For a specific case, discipline is not enough by itself.

You also need:

- a historically derived split range
- an acceptable explicit-trace range

If those ranges have no overlap, the Bayesian reconstruction fails for that case.

## Numerical Limits From The Current Galaxy Case

The current representative discipline checks are in [split_discipline_checks.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/split_discipline_checks.py).

Current results:

- pure evidence batching difference:
  about `4.07e-20`
- same-likelihood split timing difference:
  `0`
- disciplined distinct-likelihood split with `10 + 10` batching:
  also invariant up to numerical precision
- delayed distinct-likelihood split:
  changes the state by about `0.3272` in max norm in the representative galaxy setup

That `0.3272` figure is the clearest current numerical limit on under-discipline:

- once descendants have distinct likelihoods, delaying the split past the event threshold is no longer an innocent approximation

## Current Case-Level Limit

In the sourced galaxy case:

- acceptable `dm_split in [0.3333, 0.6961]`
- historically tightened derived `dm_split in [0.2770, 0.6293]`
- overlap:
  `[0.3333, 0.6293]`

So the case still survives.

But the relevant limit is now explicit:

- if later sourcing pushes the derived `dm_split` range wholly below `0.3333` or wholly above `0.6961`, the sourced galaxy Bayesian reconstruction fails on its own terms

## What "Less Disciplined" Means

The project should treat a trace as insufficiently disciplined if it does any of the following:

- ties split timing to loop count rather than to historical or evidential thresholds
- inserts new explicit hypotheses without subtracting their mass from `H_c`
- silently rewrites all priors when a new option becomes explicit
- keeps the same possibility both inside an explicit child and inside the residual parent bucket
- ignores a non-overlap between derived split ranges and acceptable split ranges

## Present Verdict

The strongest current universal rule is not a full theory of rational concept formation.

It is a narrower standard:

> once a hypothesis becomes explicit enough to carry a distinct likelihood profile or to matter in the live scientific debate, a longitudinal Bayesian trace must represent that by an event-based split from the current `H_c` or from a visible parent bucket, and it must preserve batching invariance by subdividing any batch that crosses the split point.

That is the current best-supported meaning of "disciplined" in this project.
