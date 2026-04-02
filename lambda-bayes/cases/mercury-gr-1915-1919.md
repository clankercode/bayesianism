# Mercury / GR Late-1915 Dossier

## Status

Historical dossier `v0.1`.

This note is no longer just a blank scaffold. It now fixes a provisional historical slice and records a small source-backed hypothesis roster.

What is checked already:

- the threshold algebra
- the sample interval arithmetic carried over from prior work
- the late-1915 time-slice choice against source material
- the distinction between sourced historical claims and current modeling inferences

What is not yet checked:

- sourced numerical priors
- the domain-constrained catch-all band for gravity theories
- whether the first-pass relativistic competitor bucket should be only `Nordstrom` or a broader family
- full-envelope scans rather than only representative-point checks

## Time Slice

Working default: `late November 1915`.

More precisely:

- after Einstein's Mercury paper had been submitted and published
- before the 1919 eclipse results transformed the public and scientific standing of GR

Why this is the best first slice:

- it isolates the old-evidence structure cleanly
- it avoids contaminating Mercury with later GR prestige
- it still allows nonzero weight on live relativistic competitors

Source-backed reason:

- the Einstein Papers Project notes that Einstein's Mercury paper was published on `25 November 1915`, after being submitted a week earlier, and before the final field equations paper of the same date
- this makes late November 1915 the cleanest first update point for a historically informed agent who has just learned that Einstein's theory explains the already-known anomaly

Expected later refinement:

- split the broader Mercury story into:
  - `late-1915 Mercury as old evidence`
  - `post-1919 Mercury in the shadow of eclipse confirmation`

## Root Question

How robust was Mercury's anomalous perihelion precession as confirmation for General Relativity once unconceived alternatives are represented explicitly?

## Formal Setup

Let:

- `H_GR`: General Relativity
- `H_NM`: Newtonian astronomical-repair family
- `H_IL`: inverse-law modification family
- `H_NR`: Nordstrom-style relativistic competitor
- `H_c`: unconceived gravity theories outside the live conceived space

Let:

- `p_i = P(H_i)`
- `u = P(H_c)`
- `ell_i = P(E | H_i)`
- `q = P(E | H_c)`
- `D = sum_i ell_i p_i`

Then:

`P(H_i | E) = ell_i p_i / (D + u q)`

and robust confirmation of `H_GR` above threshold `t` requires:

`ell_GR p_GR / (D + u q) > t` for all admissible `q`.

For unconstrained `q in [0, 1]`, this becomes:

`ell_GR p_GR / (D + u) > t`

and for `t = 0.5`:

`u < 2 ell_GR p_GR - D`

## Why This Case Is High Yield

- canonical confirmation episode
- directly tied to old evidence
- historically rich enough to reconstruct prior constraints
- simple enough to compute transparently
- the strongest objection is already clear:
  unconceived gravity theories are not arbitrary, so the catch-all should be constrained

## Historical Baseline

Source-backed historical claims used in this note:

- by the mid-1890s, the unexplained Mercury discrepancy was already being discussed in terms of at least two broad explanation families:
  unknown intra-Mercurial matter and deviations from the inverse-square law
- the modern canonical residual is about `43 arcseconds per century`
- in late 1915, Einstein had produced a successful Mercury calculation but had not yet received the later empirical boost from the eclipse result
- relativistic competitors had not vanished: Nordstrom's theory had been treated by Einstein as the main competitor to his own theory in 1913, and Norton reports evidence that it still had sympathizers in 1915

This is enough to justify a first-pass historical roster without pretending we already have exact community credences.

## Provisional Historical Hypothesis Roster

This roster is specific to the late-1915 slice and is intentionally coarse-grained.

### `H_GR`: Einstein's General Relativity

Reason to include:

- by late November 1915 it had a concrete Mercury success and must be an explicit live option

### `H_NM`: Newtonian astronomical-repair family

This bucket includes:

- Vulcan-style explanations
- rings of planetoids or intra-Mercurial matter
- nearby matter-based astronomical repairs

Reason to include:

- these are explicitly part of the historical problem background and should not be hidden in the catch-all

### `H_IL`: inverse-law modification family

This bucket includes:

- Hall/Newcomb-style departures from the inverse-square law
- other nearby modified-force-law repairs that were conceived well before Einstein's final theory

Reason to include:

- source material shows that modified-law proposals were treated as a distinct explanatory family, not merely as "unknown matter"

### `H_NR`: Nordstrom-style relativistic competitor

Reason to include:

- Einstein treated Nordstrom's theory as the main competitor to his own in 1913
- Norton reports that the theory still had sympathizers through 1915 and beyond
- it should therefore receive explicit prior mass in a late-1915 reconstruction instead of being buried in `H_c`

### Catch-all

`H_c` should be read narrowly, not as "all logically possible theories," but as:

> unconceived gravity theories outside the live late-1915 space, subject at least to weak background physical constraints.

That narrower reading is important because the strongest adversarial objection is exactly that an unconstrained catch-all overstates the problem.

## Evidence

First-pass evidence target:

- `E = Mercury's anomalous perihelion precession is approximately 43 arcseconds per century`

Later refinements should distinguish:

- anomaly existence
- anomaly magnitude
- exact-fit quality relative to rival explanations
- the meta-evidence that Einstein's theory yields the result non-ad hoc

## Historical Prior Constraints

These are not yet numerical priors. They are source-informed constraints on any later numerical reconstruction.

### Sourced constraints

- `p_GR` must be nonzero and significant in late 1915 because GR had just scored the relevant explanatory success
- `p_NM` must be nonzero because matter-based Newtonian repairs were part of the long-standing live landscape
- `p_IL` must be nonzero because modified-force-law options were explicitly discussed as explanations of the discrepancy
- `p_NR` must be nonzero because Nordstrom remained a recognized relativistic alternative rather than a purely retrospective curiosity

### Current inferences from those constraints

These are inferences from the sources, not direct quotations from them:

- `p_GR` should not be modeled as near-certainty in late 1915
- `p_NR` should not be collapsed to zero
- a very large catch-all prior such as `u = 0.4` should be treated as a stress test, not as a baseline historical prior, unless stronger historical evidence for it is found
- some prior mass that older sketches buried in `H_c` should instead be reassigned to explicit conceived buckets such as `H_NM`, `H_IL`, and `H_NR`

## Provisional Envelope Ranking

Based on the current source memo, the envelopes do not look equally plausible.

### Most plausible current candidates: Envelope A or B

Why:

- Norton shows that Nordstrom was still a genuine competitor and even had identifiable adherents in October 1915
- that pushes against a near-consensus GR reconstruction
- but Einstein's Mercury success was real and immediate, which pushes against a very weak-GR reconstruction

### Currently less plausible as a baseline: Envelope C

Why:

- even by 1917, Laue could still say there were no decisive grounds for accepting Einstein's theory, while treating Nordstrom's theory as underappreciated
- if that was still a live stance in 1917, then a strongly GR-favorable late-1915 baseline is hard to justify without more evidence

### Current working verdict

The most defensible present stance is now:

- treat `Envelope C` as a useful upper-end pro-GR sensitivity case
- treat `Envelope A` and `Envelope B` as the real historical contenders
- give `Envelope B` a mild edge over `Envelope A` on the current source base
- tighten `Envelope B` toward a lower-`u`, GR-led transition rather than a looser plurality compromise

Why `B` now gets a mild edge:

- Norton reports that by Laue's 1917 review Einstein's theory had "attracted the most adherents of any relativistic gravitation theory"
- Will's historical summary says the older ad hoc proposals were unsuccessful while GR explained the anomaly naturally
- that combination makes a fully cautious-plurality baseline somewhat less attractive than a GR-led transition baseline

Why `A` remains live:

- Norton also reports that Laue still found no decisive grounds for accepting Einstein's theory in 1917
- and Laue was still an adherent of Nordstrom's theory as late as October 10, 1915
- so the evidence still pushes strongly against anything like near-consensus GR uptake in late 1915

## First Prior Envelopes

These are the first disciplined prior envelopes for the late-1915 slice.

They are not claimed as exact historical credences. They are structured envelopes designed to respect the sourced constraints above while being narrow enough to test.

All envelope constraints are understood subject to normalization:

`p_GR + p_NM + p_IL + p_NR + u = 1`.

### Envelope A: cautious late-1915 plurality

Interpretation:

- GR has genuine momentum from the Mercury success
- older Newtonian-style repair families are still collectively very substantial
- Nordstrom remains live
- the catch-all is nontrivial but not dominant

Constraints:

- `u in [0.08, 0.15]`
- `p_GR in [0.20, 0.30]`
- `p_NR in [0.10, 0.18]`
- `p_NM + p_IL in [0.42, 0.62]`
- `p_NM >= p_IL`

Representative point:

- `p_GR = 0.25`
- `p_NM = 0.28`
- `p_IL = 0.22`
- `p_NR = 0.13`
- `u = 0.12`

### Envelope B: balanced late-1915 transition

Interpretation:

- Mercury gives GR a real edge
- the community is not yet close to consensus
- Newtonian-style families and Nordstrom still absorb large total mass

Constraints:

- `u in [0.05, 0.10]`
- `p_GR in [0.33, 0.45]`
- `p_NR in [0.08, 0.14]`
- `p_NM + p_IL in [0.30, 0.55]`
- `p_NM >= p_IL`

Representative point:

- `p_GR = 0.40`
- `p_NM = 0.22`
- `p_IL = 0.16`
- `p_NR = 0.12`
- `u = 0.10`

### Envelope C: GR-favorable upper-end sensitivity case

Interpretation:

- Mercury strongly shifts credence toward GR
- there is still meaningful mass on explicit alternatives and on the catch-all
- this is pro-GR, but still not retrospective near-certainty

Constraints:

- `u in [0.03, 0.08]`
- `p_GR in [0.45, 0.60]`
- `p_NR in [0.10, 0.18]`
- `p_NM + p_IL in [0.20, 0.40]`

Representative point:

- `p_GR = 0.48`
- `p_NM = 0.17`
- `p_IL = 0.10`
- `p_NR = 0.17`
- `u = 0.08`

## Envelope Probe Results

To avoid pretending we already have sourced likelihoods for every non-GR bucket, the first envelope probe uses a clearly labeled placeholder likelihood profile:

- `ell_GR = 0.99`
- `ell_NM = 0.40`
- `ell_IL = 0.25`
- `ell_NR = 0.20`

This profile is only a probe. It is not yet a historical claim.

Using that placeholder profile, the representative points give:

- Envelope A:
  `ell_GR p_GR = 0.2475`, `D = 0.4405`, robust-0.5 threshold `u < 0.0545`,
  posterior interval `(0.4416, 0.5619)`
- Envelope B:
  `ell_GR p_GR = 0.3960`, `D = 0.5480`, robust-0.5 threshold `u < 0.2440`,
  posterior interval `(0.6111, 0.7226)`
- Envelope C:
  `ell_GR p_GR = 0.4752`, `D = 0.6022`, robust-0.5 threshold `u < 0.3482`,
  posterior interval `(0.6966, 0.7891)`

What this already shows:

- once prior mass is redistributed into explicit conceived alternatives rather than hidden in `H_c`, Mercury does not automatically look fragile
- but a cautious late-1915 envelope can still leave GR below robust-majority status under a nontrivial catch-all
- the case is now sensitive in a historically interesting way, rather than only because of an obviously loaded `u = 0.4` toy setup
- because `Envelope C` is probably too favorable as a baseline, the real live comparison is now mostly `A` versus `B`
- on the current source base, `B` is now the provisional baseline favorite, though not decisively

## Envelope-Level Range Scan

The dossier now also treats the full current envelopes as objects of analysis rather than relying only on representative points.

Across the current envelope corners and the first likelihood-band corners:

- Envelope A full box:
  - `u in [0.08, 0.15]`
  - `u-threshold in [-0.1740, 0.2260]`
  - posterior interval for `GR in [0.2849, 0.8046]`
- Envelope B full box:
  - `u in [0.05, 0.10]`
  - `u-threshold in [-0.0005, 0.3927]`
  - posterior interval for `GR in [0.4482, 0.8906]`

Interpretation:

- the tightened `Envelope B` is still clearly less fragile than `A`
- but the full `B` box still contains near-boundary subregions, so the Mercury case is not yet a settled clean win
- this keeps the project honest:
  Mercury is robust-leaning, not immune to all reasonable historical reconstruction

## First Likelihood Bands

These are the first provisional likelihood bands for the late-1915 buckets.

They are more tentative than the prior envelopes. They should be read as historically constrained inferences, not source-reported numbers.

### `ell_GR`

Provisional band:

- `ell_GR in [0.95, 0.995]`

Reason:

- Will's review says GR accounted for the anomalous shift in a natural way without spoiling agreement with other planetary observations
- so GR should be assigned a very high likelihood for the Mercury evidence in this slice
- it should still be slightly below `1` in the working model to leave room for measurement noise and model idealization

### `ell_NM`

Provisional band:

- `ell_NM in [0.20, 0.60]`

Reason:

- matter-style repairs were live and could target the anomaly
- but Will's summary treats these proposals as unsuccessful overall
- that supports a moderate band: not negligible, but clearly below the GR band

### `ell_IL`

Provisional band:

- `ell_IL in [0.10, 0.45]`

Reason:

- inverse-law modification was a live conceived family
- but again the standard historical summary is that such proposals were not successful
- this suggests a lower middle band rather than a high-likelihood rival

### `ell_NR`

Provisional band:

- `ell_NR in [0.05, 0.25]`

Reason:

- Nordstrom remained a serious conceived relativistic competitor and so should not be assigned near-zero likelihood by default
- but it did not secure the same Mercury success as GR, and later discussion emphasized its failure on perihelion behavior
- that supports a nonzero but relatively low band

## Threshold Bands On `u`

Using the representative prior points and the first likelihood bands above, the robust-majority threshold

`u < 2 ell_GR p_GR - D`

becomes a band rather than a single number.

For each representative point:

- `u_threshold_min` uses `ell_GR` at its low end and the rival likelihoods at their high ends
- `u_threshold_max` uses `ell_GR` at its high end and the rival likelihoods at their low ends

Checked results:

- Envelope A:
  `u_threshold in [-0.0620, 0.1643]`
- Envelope B:
  `u_threshold in [0.1310, 0.3131]`
- Envelope C:
  `u_threshold in [0.2665, 0.4251]`

Interpretation:

- Envelope A remains fragile under a pessimistic rival-likelihood reading and only becomes robust if the rival buckets are given substantially weaker Mercury likelihoods
- Envelope B is robust across the whole first banded calculation
- Envelope C is comfortably robust across the whole first banded calculation

Given the current source base, this shifts the practical research question to:

> is late November 1915 better modeled as a cautious plurality (`A`) or as a GR-led transition (`B`)?

This is the first point where the Mercury case starts to look genuinely informative:

- the late-1915 conclusion is no longer driven mainly by the toy `u = 0.4` assumption
- instead it depends on a historically meaningful fork between a cautious-plurality reconstruction and a GR-led transition reconstruction

## Thresholds On `q`

For fixed representative prior points, we can also ask:

> how small does the catch-all likelihood `q = P(E | H_c)` need to be for GR to remain above `0.5`?

The condition is:

`q < (2 ell_GR p_GR - D) / u`

Using the placeholder likelihood profile and the representative points:

- Envelope A:
  `q < 0.4542`
- Envelope B:
  `q < 1.8767`
- Envelope C:
  `q < 4.3525`

Since `q` is always in `[0, 1]`, this means:

- Envelope A is the only representative point that still needs a meaningful upper bound on `q`
- Envelope B and C are already robust even if the catch-all is allowed the full unconstrained range

Under the first likelihood bands, the corresponding `q`-threshold bands are:

- Envelope A:
  `q-threshold in [-0.5167, 1.3688]`
- Envelope B:
  `q-threshold in [1.0917, 2.6092]`
- Envelope C:
  `q-threshold in [3.3313, 5.3138]`

Interpretation:

- for Envelope B and C, domain-constraining `q` is not doing the main work
- for Envelope A, domain constraints on `q` could be decisive, because a sufficiently low `q` can rescue robustness even when unconstrained `q` cannot
- importantly, the representative-point requirement for `A` is only `q < 0.4542`, which is a moderate bound rather than an extreme one

So the catch-all-likelihood program now has a much clearer target:

- it matters primarily if the historical prior reconstruction lands near Envelope A
- and in that case it may not need a very aggressive bound to matter

## Numerical Scenarios

These are still modeling scenarios, not yet historically sourced priors.

They remain useful because they already show what kind of historical work matters.

They do **not** yet implement the full late-1915 bucket scheme above. They are inherited toy calculations used to verify the arithmetic and to show why the historical reconstruction matters.

### Scenario A: stress test from prior work

- `p_GR = 0.2`
- `p_N = 0.3`
- `p_V = 0.1`
- `u = 0.4`
- `ell_GR = 0.99`
- `ell_N = 0.01`
- `ell_V = 0.5`

Checked quantities:

- `ell_GR p_GR = 0.198`
- `D = 0.198 + 0.003 + 0.05 = 0.251`
- robust-0.5 threshold on `u` is `u < 0.145`

So with `u = 0.4`, robust confirmation above `0.5` fails.

Posterior interval for unconstrained `q in [0, 1]`:

- best case for `GR`: `0.198 / 0.251 = 0.7888446`
- worst case for `GR`: `0.198 / (0.251 + 0.4) = 0.3041475`

This reproduces the prior-work claim that the interval spans `0.5`.

Interpretation:

- this should now be read as a `stress test`, not as a historical baseline

### Scenario B: illustrative lower-catch-all scenario

- `p_GR = 0.2`
- `p_N = 0.65`
- `p_V = 0.05`
- `u = 0.1`
- `ell_GR = 0.99`
- `ell_N = 0.01`
- `ell_V = 0.5`

Checked quantities:

- `ell_GR p_GR = 0.198`
- `D = 0.198 + 0.0065 + 0.025 = 0.2295`
- robust-0.5 threshold on `u` is `u < 0.1665`

So with `u = 0.1`, robust confirmation above `0.5` survives even under unconstrained `q`.

Posterior interval:

- best case for `GR`: `0.198 / 0.2295 = 0.8627451`
- worst case for `GR`: `0.198 / (0.2295 + 0.1) = 0.6009105`

This supports the adversarial-review complaint that the original example may have used a loaded catch-all prior.

Interpretation:

- this is still illustrative, but it is closer to the kind of lower-`u` scenario the historical reconstruction may eventually support

## Immediate Modeling Lessons

Already checked:

- the result is highly sensitive to `u`
- this sensitivity is not a mathematical error; it is the point of the case
- a single stylized example is not enough because bucket choice and prior selection can dominate the conclusion
- late-1915 modeling should not collapse all non-GR alternatives into one Newtonian bucket or into `H_c`

Expected but not yet established:

- a constrained catch-all band `q in [q-, q+]` should narrow the interval materially
- Mercury may still remain fragile or robust depending on how tight those constraints really are

## Domain-Constrained Catch-All Sketch

The next version should replace unconstrained `q in [0, 1]` with a constrained band.

Candidate sources of constraint:

- weak-field recovery near Newtonian predictions
- compatibility with already established celestial mechanics
- rough physical admissibility of a gravity theory in the early 20th century
- any historical reason to think unconceived alternatives should cluster near, or far from, the observed anomaly

Important caution:

We should not smuggle in GR by making the constraint class so narrow that only GR-like theories survive.

## Source Memo

A structured source memo for this note lives in:

- `lambda-bayes/cases/mercury-gr-sources.md`

That file distinguishes:

- what the sources actually say
- what this note infers from them
- what still needs verification

## Open Historical Tasks

- Verify whether `H_NM` should remain one family or be split into `Vulcan` and `ring/intra-Mercurial matter`
- Verify whether the late-1915 relativistic competitor bucket should include only `Nordstrom` or also `Mie` / related theories
- Reconstruct what prior support GR had independently of Mercury by late November 1915
- Find stronger historical evidence bearing on whether `u` should be closer to `0.05`, `0.1`, or something materially larger
- Decide whether the final paper should keep the late-1915 slice or move to an even tighter pre-publication/post-calculation slice

## Numerical Checks

Reproducible arithmetic for the scenarios in this note lives in:

- `lambda-bayes/checks/mercury_case_checks.py`

That script now checks both:

- the inherited toy scenarios
- the new prior-envelope representative points under the placeholder likelihood profile
- the `u`-threshold bands for the representative points under the first likelihood bands
- the `q` thresholds for the representative points

The note should not carry unchecked numerical claims.

## Validation Gates

Before this case is treated as draft-quality rather than scaffold-quality, it should pass these checks:

1. historical scope check
   The exact time slice is fixed and the live hypothesis roster is defended from sources.

2. prior check
   Every prior scenario is labeled `historical`, `illustrative`, or `stress test`.

3. arithmetic check
   Every numerical claim in the note is reproduced by the companion check script.

4. constrained-catch-all check
   Any nontrivial `q` band is backed by explicit scientific or historical reasoning rather than intuition alone.

5. expectation check
   The note states in advance what result would count as:
   - Bayesian robustness
   - Bayesian fragility
   - inconclusive mixed evidence

## Working Expectations

Current expectation, to be tested rather than assumed:

- unconstrained analysis will make Mercury look more fragile than it should
- moving conceived alternatives out of `H_c` and into explicit buckets may already reduce apparent fragility
- historically defensible lower `u` values may further restore robust confirmation
- the new envelope probe suggests the main live issue is likely to be the boundary between Envelope A and Envelope B style reconstructions
- the first likelihood-band pass suggests Envelope B and C are already fairly stable, while Envelope A remains the real stress point
- the current sources tentatively demote Envelope C from baseline candidate to upper-end sensitivity case
- the current sources now give Envelope B a mild lead over Envelope A as the best working baseline
- the first `q` thresholds suggest the future domain-constrained catch-all project is mainly relevant if the historical priors land near Envelope A
- the most important remaining question will then be whether realistic domain constraints strengthen that robustness further or still leave meaningful fragility

## Interim Verdict

If forced to give a present best reading of the Mercury case:

- the old toy-fragility result is not the best current reading
- `Envelope B` is the best current baseline
- under that baseline, Mercury already looks robust above `0.5` before any special domain-constrained catch-all rescue is added
- `Envelope A` remains a serious alternative, but it now looks more like the stress point than the default

So the present state of the case is:

> Mercury is no longer best understood as a demonstration that Bayesian confirmation was obviously catch-all-fragile in late 1915. It is better understood as a case where fragility remains live only under a relatively cautious historical reconstruction, while a slightly favored GR-led transition reconstruction already makes the confirmation fairly robust.

## Next Steps

1. Tighten the historical argument for whether the real late-1915 reconstruction lands closer to Envelope A or B.
2. Decide whether `H_NM` and `H_IL` stay as coarse families or need finer splitting.
3. Replace the first provisional likelihood bands with narrower, better-sourced bands.
4. Add a first constrained-catch-all band with explicit scientific justification.
5. Expand to a second case only after the Mercury dossier is no longer carrying obviously loose likelihood bands.
