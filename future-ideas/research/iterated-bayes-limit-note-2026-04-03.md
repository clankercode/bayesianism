# Research Note: Iterated Bayes on Fixed Evidence

## Summary

The cleanest formalization of the user's idea is: keep a fixed body of evidence `D`, a fixed hypothesis set `{H_i}`, and repeatedly apply the same Bayesian update rule to the same evidence. The resulting dynamic is mathematically simple: it is a *power-posterior* process. Repeating the same update does not produce a new kind of Bayesian object; it raises each likelihood to a higher power.

This matters because the limit exists in many cases, and it does produce a binary-ish result. But the limit is not "Bayesianism repaired." It is a hard selection rule over likelihoods: in the generic case, all posterior mass goes to the hypotheses with maximal likelihood for the fixed evidence. Priors wash out only by being overwhelmed. This makes the limiting procedure closer to likelihood maximization than to ordinary Bayesian epistemology, and only superficially similar to CF-style binary evaluation.

## The Core Dynamic

Let `p_i^(0)` be an initial prior over hypotheses `H_i`, and let `L_i = P(D | H_i)` be the likelihood of the *entire* evidence body `D` under `H_i`. Define the repeated-update dynamic:

```text
p_i^(t+1) = p_i^(t) L_i / Σ_j p_j^(t) L_j
```

This has the closed form:

```text
p_i^(t) = p_i^(0) L_i^t / Σ_j p_j^(0) L_j^t
```

So repeated updating on the same evidence is exactly equivalent to replacing `L_i` by `L_i^t`.

## Binary Case

For two hypotheses `H` and `~H`, let the Bayes factor be:

```text
BF = P(D | H) / P(D | ~H)
```

Then the odds after `t` repeated passes are:

```text
O_t = O_0 BF^t
```

where `O_0 = P(H) / P(~H)`.

So:

- If `BF > 1`, then `P_t(H) -> 1`
- If `BF < 1`, then `P_t(H) -> 0`
- If `BF = 1`, then the posterior stays constant forever

This is the first substantial result: repeated same-data updating *does* converge to a binary outcome in the generic binary case. But the binary verdict is just the sign of the log Bayes factor. It is not a new epistemology; it is a thresholded likelihood-ratio test obtained by repeatedly reusing the same evidence.

## Multi-Hypothesis Case

For finitely many hypotheses, let `L_* = max_i L_i`.

- If exactly one hypothesis has likelihood `L_*`, then repeated updating drives its posterior to `1`, and every other posterior to `0`.
- If several hypotheses tie for maximal likelihood, every non-maximal hypothesis goes to `0`, while the maximal tie set retains its *prior-renormalized* distribution.

So priors do not disappear completely in the tie case. They disappear only when there is a unique likelihood winner.

There is also a clean takeover-time formula. Hypothesis `H_i` overtakes `H_j` once:

```text
p_i^(0) L_i^t > p_j^(0) L_j^t
```

which is equivalent, when `L_i > L_j`, to:

```text
t > log(p_j^(0) / p_i^(0)) / log(L_i / L_j)
```

So even a tiny likelihood advantage eventually defeats a large prior disadvantage if the same evidence is reused often enough.

## What This Really Is

This repeated-update limit is best understood as a zero-temperature or infinite-power limit of Bayes:

```text
p_i^(t) ∝ p_i^(0) L_i^t
```

As `t -> infinity`, the procedure selects the argmax of `L_i`.

That means:

1. It is not ordinary Bayesian conditionalization anymore in any interesting epistemic sense.
2. It collapses Bayes toward likelihoodism or maximum-likelihood selection.
3. If one wants to "carry data and hypotheses but not priors," this limit is one mathematically coherent way to do that, but the result is no longer a nuanced posterior. It is a hard winner-selection rule.

## Relation to CF-Style Binary Evaluation

There is a superficial resemblance to CF or yes/no philosophy:

- repeated Bayes yields a `winner / loser` structure,
- CF yields a `non-refuted / refuted` structure.

But the underlying logic is very different.

Repeated Bayes says:

- keep reweighting by fit to the same data until one hypothesis dominates.

CF says:

- criticize ideas, eliminate errors, and treat non-refuted ideas as live without assigning support scores.

So the limiting Bayesian construction gives a binary partition, but it is still based on comparative likelihood fit, not criticism, explanation quality, or error correction.

## Why This Does Not Solve the Existing Bayesian Problems

### 1. Evidence Individuation

If `D` has already been mis-individuated, repeated updating makes the mistake *worse*. If a body of correlated evidence has been treated as if it were independent, then its likelihood has already been over-powered once. Repeating the same full-body update raises that mistaken likelihood ratio to a still higher power.

In odds form, if the mistaken Bayes factor is `BF_naive`, then after `t` passes:

```text
O_t = O_0 BF_naive^t
```

So a mild overcounting error becomes an extreme certainty error.

### 2. Catch-All Collapse

Suppose we include a catch-all hypothesis `H_c` with likelihood `lambda = P(D | H_c)`.

Then the limit does not remove the catch-all problem; it sharpens it:

- if `lambda` exceeds the named hypotheses' likelihoods, the catch-all wins in the limit;
- if it is smaller, the best named hypothesis wins;
- if it ties, the limit depends on priors restricted to the tie set.

So the entire limit depends on exactly the parameter the catch-all critique says is underdetermined.

### 3. Hypothesis-Space Expansion

If a new hypothesis is introduced later and assigned a high likelihood on the fixed data, the limit can flip immediately. So the procedure still depends on which hypotheses have been conceived and included. The unconceived-alternatives problem remains intact.

## What Might Be Salvageable

The most promising research direction here is not "Bayesianism works after infinite updating." That version looks false or at least misleading.

The stronger direction is:

> Repeated same-data updating reveals that the Bayesian machinery, when pushed to a limit, collapses into a hard likelihood-selection rule.

That can support several possible claims:

1. **Bayesian-to-likelihood collapse thesis**
   In the limit, Bayesianism discards most of what is distinctively Bayesian: priors matter only for ties, and the limiting rule is just likelihood maximization.

2. **Binary-from-Bayes thesis**
   If one wants a binary verdict out of Bayesian machinery, one gets it only by an illegitimate reuse of evidence that destroys the ordinary meaning of posterior probability.

3. **Reductio thesis**
   The fact that repeated self-application pushes Bayes to certainty on recycled evidence is evidence that the framework lacks an internal safeguard against self-amplification.

4. **Bridge-to-CF thesis**
   A Bayesian limit can mimic binary outputs, but only as a degenerate hard-thresholding process. This contrast may help clarify what is distinctive about CF's non-score-based binary epistemology.

## Best Current Verdict

There is real mathematical structure here. The idea is not empty.

But the merit is probably *critical* rather than *constructive*:

- constructive reading: weak;
- diagnostic/reductio reading: strong;
- bridge-to-CF reading: potentially interesting if framed carefully.

The cleanest paper-level claim would likely be:

> Repeated same-data Bayesian updating converges to a hard likelihood winner, not to a better posterior. The limit strips away priors only by converting Bayes into a winner-take-all rule, while leaving catch-all, evidence-individuation, and unconceived-alternatives problems untouched.

## Artifacts

- Demo: `demos/iterated-bayes/demo_iterated_bayes_limit.py`
