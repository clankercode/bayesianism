# Mercury / GR Source Memo

This memo records the small source base currently used by the Mercury late-1915 dossier.

It is intentionally narrow. The goal is not full coverage yet. The goal is to distinguish:

- what the sources actually support
- what the current dossier infers from them
- what still needs deeper historical verification

## Time Slice Choice

### Einstein Papers Project (2015)

- **Work type:** Project news note
- **Available at:** https://www.einstein.caltech.edu/news/one-hundred-years-of-einsteins-field-equations-and-of-the-explanation-of-mercurys-perihelion
- **Key relevance:** Fixes the late-November-1915 chronology for Einstein's Mercury paper and the final field equations paper
- **Confidence:** VERIFIED

### What the source actually says

The note says Einstein's field-equations paper was submitted on `25 November 1915`, and that his Mercury paper was published the same day after being submitted a week earlier.

### What the dossier infers

- late November 1915 is the cleanest first historical slice
- Mercury should be treated as old evidence in this slice
- 1919 eclipse prestige should be excluded from the first prior reconstruction

### What still needs verification

- whether the most faithful Bayesian reconstruction should be "immediately after submission", "immediately after publication", or some broader late-1915 community uptake window

## Pre-Einstein Explanation Families

### Nature, "Our Astronomical Column" (1894)

- **Work type:** Contemporary science news summary
- **Available at:** https://www.nature.com/articles/051183a0
- **Key relevance:** Shows that the anomaly was explicitly discussed in terms of two broad explanatory families before Einstein
- **Confidence:** VERIFIED

### What the source actually says

The note reports that two explanations were open:

- Asaph Hall's suggestion that the gravitational law was not exactly inverse-square
- the influence of unknown masses of matter

### What the dossier infers

- the late-1915 hypothesis space should not put all non-GR live options into one bucket
- at minimum, matter-based repairs and law-modification repairs deserve separate conceived families

### What still needs verification

- whether the final case should split the matter bucket further into `Vulcan` versus `ring/intra-Mercurial matter`

## Canonical Residual and Standard Historical Menu

### Will, *The Confrontation between General Relativity and Experiment* (2014 living review / PMC mirror)

- **Work type:** Review article
- **Available at:** https://pmc.ncbi.nlm.nih.gov/articles/PMC5255900/
- **Key relevance:** Gives a compact modern summary of the anomaly and the standard menu of historical proposals
- **Confidence:** VERIFIED

### What the source actually says

The review states that after known perturbations and precession effects were accounted for, the modern discrepancy is `43 arcseconds per century`, and lists ad hoc proposals including:

- Vulcan
- a ring of planetoids
- a solar quadrupole moment
- deviation from the inverse-square law

### What the dossier infers

- `43 arcseconds per century` is a safe first-pass target for the evidence statement
- the first-pass Newtonian-family roster should include both matter-style and law-style repairs

### What still needs verification

- what exactly the best late-1915 value and uncertainty would have been, as opposed to the modern retrospective number

## Relativistic Competitor Status

### Norton, "Einstein, Nordstrom and the Early Demise of Scalar, Lorentz Covariant Theories of Gravitation" (1992/2005 online PDF)

- **Work type:** History of physics chapter/article
- **Available at:** https://sites.pitt.edu/~jdnorton/papers/Nordstroem.pdf
- **Key relevance:** Supports treating Nordstrom as a genuine conceived competitor rather than a retrospective footnote
- **Confidence:** VERIFIED

### What the source actually says

Norton reports that:

- in Einstein's 1913 Vienna lecture, Nordstrom's theory was the only competitor to Einstein's own satisfying four stated requirements, and Einstein preferred it over Abraham's and Mie's theories at that point
- by the late-1915 and 1917 period, Nordstrom's theory still had sympathizers, especially Laue
- the theory later failed empirically in part because it gave Mercury's perihelion displacement with the wrong sign

### What the dossier infers

- a late-1915 Mercury reconstruction should give nonzero prior mass to a relativistic competitor bucket
- collapsing Nordstrom into `H_c` would distort the live option set
- a first-pass bucket `H_NR` is justified even before we decide whether to include other relativistic theories with it

### What still needs verification

- whether `H_NR` should include only Nordstrom in the first numerical model
- whether Abraham or Mie deserve non-negligible explicit mass in the late-1915 slice

## Envelope Ranking Pressure

The current source base already bears on the envelope ranking.

### Pressure against treating Envelope C as baseline

Norton reports that:

- Nordstrom had identifiable sympathizers through the 1915 period
- Laue's 1917 review still held that there were no decisive grounds for accepting Einstein's theory, even while acknowledging its influence

This does not refute a GR-favorable reconstruction outright. But it does make a strongly pro-GR late-1915 baseline look harder to defend.

### Pressure against collapsing back to the old toy fragility result

Will's historical summary says the older ad hoc proposals were unsuccessful while GR explained the anomaly naturally.

Combined with the explicit conceived buckets in the dossier, this supports two constraints:

- a very large `u` like `0.4` is unlikely to be a good historical baseline
- some version of a GR-led transition case like Envelope B is a serious live possibility

### Mild positive pressure for Envelope B over A

Norton also reports that Laue's 1917 review conceded that Einstein's theory had attracted the most adherents of any relativistic gravitation theory.

Combined with:

- Einstein's late-1915 Mercury success
- Will's summary that the older ad hoc proposals were unsuccessful

this gives a modest reason to prefer a GR-led transition baseline over a fully cautious plurality baseline.

It still falls well short of supporting a consensus-victory reconstruction.

This is not decisive, because the same Norton discussion also stresses that Laue still saw no decisive grounds for accepting Einstein's theory. But it is enough to make `B` the current working favorite over `A`.

## Current Research Standard

The Mercury dossier should distinguish three levels of claim:

1. **Source-backed**
   The source directly supports the claim.

2. **Inference**
   The dossier draws a reasonable conclusion from several sources.

3. **Placeholder modeling**
   A numerical or structural assumption is only there to support checked calculations and should not be mistaken for history.

The current note is now mostly good on levels 1 and 2, but still weak on sourced level-3 priors.

## What the New Envelopes Are

The dossier's Envelope A/B/C priors are:

- not direct historical measurements
- not claims that the sources literally report those numbers
- structured inferences intended to respect the source-backed qualitative constraints

So they should be treated as:

- `Envelope A`: cautious but still source-respecting
- `Envelope B`: balanced transition case
- `Envelope C`: GR-favorable but still non-retrospective

The next sourcing pass should try to eliminate at least one of these envelopes or tighten their overlap.

## Strongest Current Narrowing Recommendation

The current best non-overclaiming tightening is:

- keep `Envelope B` as the working favorite
- keep `Envelope A` as the conservative stress case
- demote `Envelope C` to upper-end sensitivity only

Current suggested working-baseline shift:

- `u in [0.05, 0.10]`
- `p_GR in [0.33, 0.45]`
- `p_NR in [0.08, 0.14]`
- `p_NM + p_IL in [0.28, 0.48]`
- `p_NM >= p_IL`

Why:

- late November 1915 supports a real GR-favorable update
- but the source base still keeps Nordstrom live and still leaves nontrivial weight on Newtonian repair families
- the evidence moves mass out of `H_c` into explicit rivals and into `H_GR`, but not enough to justify a heroic GR prior

So the present best reading is:

- GR-led transition, not settled victory

## Latest Tightening Pass

The latest Mercury pass supports two clarifications.

### `Envelope B` should stay the working favorite

Why:

- Einstein's Mercury success was real and immediate
- Nordstrom remained live enough that late November `1915` should not be modeled as near-consensus GR
- the ad hoc Newtonian repair families were still explicit, but no longer the best current story

So the best current reading is:

- `Envelope B` stays the working favorite
- but only mildly over `Envelope A`

### `Envelope A` should tighten, not disappear

The strongest current no-overclaiming tightening is:

- keep `Envelope A` as the conservative stress case
- narrow its catch-all and GR bands slightly
- avoid letting it drift back toward the older high-`u`, weak-GR toy setup

Current best A/B comparison:

- `Envelope A`
  - `u in [0.08, 0.12]`
  - `p_GR in [0.25, 0.33]`
  - `p_NR in [0.10, 0.16]`
  - `p_NM + p_IL in [0.35, 0.55]`
- `Envelope B`
  - `u in [0.05, 0.10]`
  - `p_GR in [0.33, 0.45]`
  - `p_NR in [0.08, 0.14]`
  - `p_NM + p_IL in [0.28, 0.48]`

That is a cleaner historical fork than the earlier wider boxes.

## Likelihood-Ordering Constraint

The strongest current source-backed ordering remains:

- `ell_GR` should be highest
- `ell_NR` should stay nonzero and explicit
- `ell_NM` and `ell_IL` should remain substantial enough to matter, but below `ell_GR`

This is enough to justify keeping Nordstrom explicit and to keep the Newtonian repair families separate in the first-pass numerical model.

## What the First Likelihood Bands Are

The dossier's first likelihood bands are even more tentative than the prior envelopes.

They are justified by a combination of:

- Will's summary that the older ad hoc proposals were not successful while GR explained the anomaly naturally
- Norton's evidence that Nordstrom remained a live alternative, so its likelihood should not simply be set to zero

They are therefore best treated as:

- structured provisional bands
- good enough for sensitivity analysis
- not yet tight enough for a final paper draft
