# Research Note: Creative Variants on Iterated Bayes

## Summary

The literal "update on the same evidence forever" idea is mathematically clean but epistemically unstable. It produces a power-posterior limit that selects maximum-likelihood survivors, but it does so by reusing the same evidence over and over. That makes it more useful as a diagnostic than as a repair.

This note explores more interesting variants that preserve the useful part of the construction while dropping the least plausible part. The basic strategy is to reinterpret the infinite-pass limit as a **selector over viable hypotheses** rather than a genuine posterior, and then test whether that selector survives two project-specific pressures: **evidence-individuation ambiguity** and **open-world hypothesis birth**.

## Variant 1: Zero-Temperature Bayes as a Live-Set Operator

Instead of literally imagining infinitely many repeated updates, define a one-parameter family:

```text
p_i^(tau) ∝ p_i^(0) L_i^tau
```

where `tau` is not the number of times evidence is recycled, but a mathematical "decisiveness" or "temperature" parameter. The limit `tau -> infinity` then produces a clean selector:

```text
Live(D) = argmax_i L_i
```

interpreted as the set of hypotheses that remain viable under arbitrarily strict likelihood comparison.

This makes the structure cleaner:

- `Live(D) = {H}` means one live hypothesis
- `|Live(D)| > 1` means unresolved underdetermination
- `H not in Live(D)` means eliminated by the selector

This is the closest Bayes-derived analogue of a yes/no semantics. It is no longer an ordinary posterior over belief-strengths. It is a viability filter.

## Variant 2: Time-to-Elimination Semantics

The power-posterior family gives a natural elimination time. For two hypotheses `H_i` and `H_j`:

```text
p_i^(tau) / p_j^(tau) = (p_i^(0) / p_j^(0)) (L_i / L_j)^tau
```

If `L_i > L_j`, then `H_i` eventually overtakes `H_j`, with crossover time:

```text
tau_* = log(p_j^(0) / p_i^(0)) / log(L_i / L_j)
```

This is useful because it turns comparative fit into a phase-transition picture:

- large prior disadvantage delays elimination;
- tiny likelihood advantages still eventually matter;
- equal likelihoods never settle the dispute.

So one could define a finite-`tau` notion of "still live at scrutiny level `tau`." That produces a graded **difficulty-of-elimination** interpretation instead of a graded belief interpretation.

## Variant 3: Carving-Robust Survivor Semantics

The most interesting constructive move is to stop pretending there is a single correct evidence carving from the start.

Let `C` be a set of admissible evidence carvings or individuations. Each carving `c in C` induces a likelihood `L_i(c)` for hypothesis `H_i`.

Rather than multiplying across incompatible carvings, define **uniform domination**:

```text
H_j ≻ H_i  iff  for every c in C, L_j(c) > L_i(c)
```

Then define the live set:

```text
Live_C(D) = { H_i : there is no H_j such that H_j ≻ H_i }
```

This yields a genuinely binary rule:

- if a hypothesis loses under **every** admissible carving, eliminate it;
- if it wins under some carvings and loses under others, keep it live;
- if exactly one hypothesis is undominated, it is the current survivor.

This is much closer to CF in spirit than the raw power-posterior limit:

- it is eliminative rather than support-accumulating;
- it respects ambiguity in evidence carving;
- it refuses to manufacture a single winner from unresolved structural choices.

The cost is that it is no longer standard Bayesianism in any interesting sense. It uses likelihood comparisons, but not a single posterior.

## Variant 4: Open-World Instability Under Hypothesis Birth

Any fixed-space live-set semantics faces an immediate open-world problem.

Suppose `H*` is currently the unique live hypothesis under the limit. Now a new hypothesis `H_new` is conceived later with tiny initial mass `epsilon > 0` but slightly better likelihood:

```text
L_new > L_*
```

Then under the same power-posterior logic, `H_new` eventually overtakes `H*`:

```text
epsilon L_new^tau > p_*(0) L_*^tau
```

which happens once:

```text
tau > log(p_*(0) / epsilon) / log(L_new / L_*)
```

So any finite-space binary verdict remains provisional unless one can guarantee that no unconceived better-fitting hypothesis will ever be introduced.

This is not a side issue. It means the live-set construction is only stable in a **closed-world** or temporarily frozen hypothesis space. In the project's own terms, the unconceived-alternatives problem comes straight back.

## Variant 5: Best-Current-Hypothesis, Not Final Belief

Putting the previous points together suggests a more modest interpretation:

The power-posterior limit may be useful as a formalization of:

> Which currently conceived hypothesis would survive increasingly strict fit-based competition?

That is a narrower and more defensible question than:

> What should I finally believe?

So the best constructive reading may be:

- not a theory of belief,
- not a replacement for CF,
- but a formal way to extract a **best-current survivor set** from Bayesian ingredients.

This may still be philosophically useful because it turns Bayes into a tool for generating a binary candidate set, after which genuinely non-Bayesian criticism could do the rest.

## Candidate Future-Idea Framing

The strongest paper-level direction from these variants is probably:

### Option A: Bayesianism Collapses to Survivor Semantics in the Infinite-Power Limit

Thesis:

> If one pushes Bayesian updating toward a binary yes/no verdict by taking the infinite-power limit, the result is not a repaired posterior but a survivor rule over likelihoods. This rule can be sharpened into carving-robust elimination, but then Bayesianism has already ceded its distinctive probabilistic character.

### Option B: Open-World Instability of Binary Bayesian Limits

Thesis:

> Any attempt to extract final binary verdicts from Bayesian machinery is unstable in an open world. The limit can produce a unique survivor only relative to a frozen hypothesis space and a fixed evidence carving; relaxing either assumption reintroduces underdetermination.

### Option C: A Bayes-to-CF Bridge

Thesis:

> The only plausible route from Bayesian gradationalism to a binary output is via survivor semantics rather than posterior semantics. This clarifies both the attraction and the inadequacy of Bayesian limit constructions as approximations to CF-style yes/no epistemology.

Of these, **Option B** currently looks strongest for the project, because it ties directly into the catch-all, evidence-individuation, and hypothesis-birth themes already established elsewhere.

## Best Current Verdict

The literal infinite-update idea is too naive to serve as a constructive repair.

But it can be transformed into two worthwhile directions:

1. a **survivor semantics** that yields a binary live/eliminated partition; and
2. an **instability theorem** showing that such partitions remain hostage to evidence carving and unconceived alternatives.

That combination is interesting enough to keep developing.

## Artifacts

- Demo: `demos/iterated-bayes/demo_iterated_bayes_limit.py`
- Prior note: `future-ideas/research/iterated-bayes-limit-note-2026-04-03.md`
