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

### 2. Split timing does not matter only while descendants share a likelihood

There is one narrow harmless case:

- if a newly explicit child would receive exactly the same likelihood as its parent or residual bucket
- then splitting earlier or later is algebraically innocuous

This is not the interesting case.

The interesting case is when the child has become explicit enough to carry a distinct likelihood profile.

### 3. Split events must be event-based, not loop-based

The trigger for introducing a new explicit hypothesis must be something like:

- a historical date
- an explicitness threshold
- a decision-relevant change in the debate
- a point where the new hypothesis has a distinct likelihood profile

It must not be:

- "after every 20 iterations"
- "after this many samples regardless of what happened"

### 4. If a split point falls inside a coarse batch, subdivide the batch there

This is the key batching rule.

If evidence from observation `11` onward should be treated differently because `H_DM` has become explicit by then, then a `20`-observation batch must be split into:

- pre-split part
- split event
- post-split part

Otherwise the result becomes an artifact of loop size rather than of Bayesian content.

This yields the current sharp batching rule:

- if descendants have distinct likelihoods, coarse cycle-based splitting is safe only when the real split event already lies exactly on the batch boundary
- otherwise, the batch must be subdivided at the event

### 5. New explicit mass must come from the previous `H_c` or a parent bucket

For a genuine emergence-from-the-catch-all step:

- create `H_new`
- take its prior mass from the old `H_c`
- preserve unaffected explicit hypotheses unless there is a visible reason not to

This is what keeps the trace tied to one evolving prior state.

### 6. Residual uncertainty should remain unless there is a positive argument for exhausting it

After a split:

- `H_c` should usually stay positive

If a split consumes all of `H_c`, that needs explicit justification.

### 7. Avoid double counting

Once a possibility has been split into an explicit bucket, that same content should not also remain inside the residual `H_c` or an unchanged broad `H_SYS` bucket.

The residual bucket must mean:

- what is still not explicitly represented

not:

- the whole old bucket plus the explicit child on top of it

### 8. Case-level acceptability requires range overlap

For a specific case, discipline is not enough by itself.

You also need:

- a historically derived split range
- an acceptable explicit-trace range

If those ranges have no overlap, the Bayesian reconstruction fails for that case.

## Numerical Limits From The Current Galaxy Case

The current representative discipline checks are in [split_discipline_checks.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/split_discipline_checks.py).
The exact boundary sweep is in [split_discipline_sweep.py](/home/xertrov/src/bayesian-inconsistencies/lambda-bayes/checks/split_discipline_sweep.py).

Current results:

- pure evidence batching difference:
  about `4.07e-20`
- same-likelihood split timing difference:
  about `3.47e-18`
- disciplined distinct-likelihood split with `10 + 10` batching:
  also invariant up to numerical precision
- delayed distinct-likelihood split:
  changes the state by about `0.3272` in max norm in the representative galaxy setup

The broader sweep sharpens that:

- with batch size `2`, cycle-based splitting is harmless only at split points
  `[2, 4, 6, 8, 10, 12, 14, 16, 18]`
- with batch size `4`, only at `[4, 8, 12, 16]`
- with batch size `5`, only at `[5, 10, 15]`
- with batch size `10`, only at `[10]`
- with batch size `20`, there are no safe interior split points at all

And the size of the error can be very large:

- smallest positive error in the representative sweep:
  about `0.0043`
- largest error:
  about `0.9426`, for a `20`-observation batch with the split really occurring after observation `1`

That `0.3272` figure is the clearest current numerical limit on under-discipline:

- once descendants have distinct likelihoods, delaying the split past the event threshold is no longer an innocent approximation

The sweep shows the stronger universal rule:

- if descendants have distinct likelihoods, cycle-based splitting is harmless only when the real split event already lies on the batch boundary
- otherwise, the result is representation-dependent and so not a stable Bayesian verdict about the case itself

For the current finite-step setup that means:

- with batch size `m`, delayed cycle-based splitting is safe only when `split_obs` is a multiple of `m`

That is not just an empirical pattern in the sweep. It is the exact condition in this update architecture.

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

The project should also treat a trace as insufficiently disciplined if it:

- leaves split timing underdetermined in a way that lets different loop granularities change the verdict
- treats a distinct-likelihood child as if it could wait until the end of an arbitrary coarse cycle

## Present Verdict

The strongest current universal rule is not a full theory of rational concept formation.

It is a narrower standard:

> once a hypothesis becomes explicit enough to carry a distinct likelihood profile or to matter in the live scientific debate, a longitudinal Bayesian trace must represent that by an event-based split from the current `H_c` or from a visible parent bucket, and it must preserve batching invariance by subdividing any batch that crosses the split point.

That is the current best-supported meaning of "disciplined" in this project.

What discipline buys Bayesianism is now explicit too:

- a verdict that does not change merely because we processed evidence `1 x 20` or `20 x 1`
- one evolving prior state rather than silent resets
- a visible limit:
  if no historically defensible event-based split rule can be given, or if the derived split range loses overlap with the acceptable trace range, the Bayesian reconstruction fails on its own terms
