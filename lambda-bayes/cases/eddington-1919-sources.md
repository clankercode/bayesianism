# Eddington / 1919 Eclipse Source Memo

This memo records the first source base for the 1919 eclipse case.

The immediate goal is not full historical coverage. It is to anchor the case in a few facts that matter for modeling:

- timing
- data quality
- explicit systematic-error worries
- the case's role in the public and scientific reception of GR

## Timing and Historical Role

### ESA, "Relativity and the 1919 eclipse"

- **Work type:** Institutional historical overview
- **Available at:** https://www.esa.int/Our_Activities/Space_Science/Relativity_and_the_1919_eclipse
- **Key relevance:** fixes the broad event sequence and public significance
- **Confidence:** VERIFIED

### What the source says

The page states that:

- the eclipse occurred on `29 May 1919`
- favorable results were announced in London on `8 November 1919`
- the event was widely treated as marking the replacement of Newton's theory by GR

### What the dossier infers

- a November 1919 slice is a natural first modeling point
- the case needs to distinguish evidence itself from the rapid prestige effect that followed the announcement

## Data Quality and Measurement Difficulty

### Dyson, Eddington and Davidson, "A determination of the deflection of light by the Sun's gravitational field" (1920)

- **Work type:** Primary paper
- **Available at:** https://zenodo.org/records/1432106
- **Key relevance:** original result paper for the Principe and Sobral plate reductions
- **Confidence:** VERIFIED

### NASA Eclipse 2017 page, "Testing General Relativity"

- **Work type:** Institutional educational overview
- **Available at:** https://eclipse2017.nasa.gov/testing-general-relativity
- **Key relevance:** concise statement of why the measurement was difficult
- **Confidence:** VERIFIED

### What the source says

The page says:

- only a few stars were visible on the 1919 plates
- the measurement was at the very limit of what could be done
- atmospheric distortion and image scale made the task difficult

### What the dossier infers

- this case should probably assign substantial mass to an explicit systematic-error bucket
- even before introducing a catch-all, this confirmation episode may be less robust than Mercury

### Longair, "Bending space-time" (2015)

- **Work type:** historical commentary on the 1920 paper
- **Available at:** https://pmc.ncbi.nlm.nih.gov/articles/PMC4360090/
- **Key relevance:** gives the clearest concise summary of the actual 1919 result structure
- **Confidence:** VERIFIED

### What the source says

Longair reports that:

- at Principe, most plates were unusable because of cloud cover; only a few stars were usable, with most weight on two stars, producing `1.61 +/- 0.31 arcsec`
- at Sobral, the 16-inch instrument suffered focus/scale problems and was considered too unreliable to carry much weight
- the Sobral 4-inch backup instrument yielded seven usable stars and a result of `1.98 +/- 0.12 arcsec`
- the controversial 16-inch reductions could give `0.93 arcsec` if scale change was fitted or `1.52 arcsec` if no real scale change was assumed

### What the dossier infers

- the case should not be modeled as one homogeneous observation
- the accepted 1919 evidence is really a mixed bundle:
  one sparse-but-supportive Principe result, one stronger Sobral 4-inch result, and one unreliable controversial Sobral 16-inch result
- `H_SYS` is not just a generic skeptic bucket; it is directly motivated by the actual structure of the dataset

### Main systematic worries now source-backed

Across the original paper, Longair's commentary, NASA's overview, and the immediate Nature correspondence, the main systematic worries are:

- Principe cloud cover and very small effective star count
- Sobral astrographic / 16-inch focus problems
- possible scale change from solar heating
- atmospheric-refraction style objections raised immediately after the announcement

This is enough to justify keeping `H_SYS` explicit rather than burying it inside `H_c`.

## Why 1919 Was Seen as the Right Eclipse

### Eclipse1919 / Royal Observatory Greenwich historical overview

- **Work type:** historical overview
- **Available at:** https://eclipse1919.org/index.php/the-expeditions/6-solar-eclipses-and-the-hunt-for-evidence
- **Key relevance:** explains why Dyson expected 1919 to be better than earlier eclipse attempts
- **Confidence:** VERIFIED

### What the source says

The page states that:

- Dyson had reported failure to measure a significant displacement from the few stars visible on 1905 eclipse plates
- the 1919 eclipse promised a better opportunity because the Sun would be in the richer Hyades star field
- many astronomers remained skeptical, so the results mattered for acceptance

### What the dossier infers

- the 1919 case should not be modeled as overwhelmingly decisive from the start
- the observational setup was better than earlier attempts, but still not clean enough to remove skepticism

## Source-Constrained Modeling Lessons

The current source base now supports five stronger modeling claims than the first scaffold had.

### 1. Sobral 4-inch should carry the most pro-GR weight

Why:

- it had the clearest images
- it used seven stars
- both Longair and the original paper treat it as the most reliable subset

Modeling consequence:

- `P(E_S4 | H_GR)` should be high
- `P(E_S4 | H_SYS)` should be lower than it was in the first exploratory bands
- `P(E_S4 | H_N)` should stay materially below `P(E_S4 | H_GR)`

### 2. Principe should help GR, but less strongly

Why:

- the result points toward GR
- but most plates were unusable and most weight fell on only two stars

Modeling consequence:

- `P(E_P | H_GR)` should still exceed `P(E_P | H_N)`
- but `P(E_P | H_SYS)` must remain substantial

### 3. Sobral astrographic / 16-inch should strongly sustain `H_SYS`

Why:

- focus and scale-change worries were central to the dispute
- the same plates could yield a near-Newtonian or intermediate result depending on reduction assumptions

Modeling consequence:

- `P(E_S16 | H_SYS)` should be high
- `P(E_S16 | H_N)` should be nontrivial
- `P(E_S16 | H_GR)` should be clearly lower than for the accepted Sobral 4-inch subset

### 4. `H_SYS` must stay explicit in the priors

Why:

- the case was publicly contested in technically specific ways immediately after the announcement
- the accepted result did not erase the systematic issue; it won despite it

Modeling consequence:

- a source-constrained prior should not drive `p_SYS` down to a negligible value

### 5. A heroic pro-GR envelope is not currently justified

Why:

- the source base supports a strong accepted result, not a measurement beyond serious methodological criticism

Modeling consequence:

- the current source base supports a cautious and a trust-accepted envelope
- it does not yet support a Mercury-style aggressive `Envelope C`

## Immediate Systematic-Error Debate

### Nature correspondence, December 1919 to January 1920

- Eddington response:
  https://www.nature.com/articles/104372c0
- Dines letter:
  https://www.nature.com/articles/104393c0
- Cave letter:
  https://www.nature.com/articles/104413c0
- Anderson letter:
  https://www.nature.com/articles/104436b0
- Schuster reply:
  https://www.nature.com/articles/104468a0

- **Work type:** contemporary correspondence
- **Key relevance:** shows that potential atmospheric refraction/systematic explanations were actively discussed immediately after the result
- **Confidence:** VERIFIED

### What the source set says

Even without full-text access to all letters here, the publication sequence itself shows:

- systematic-error challenges were not a retrospective invention
- the eclipse result was publicly contested in technically specific ways almost immediately
- the 1919 announcement did not instantly close the measurement discussion

### What the dossier infers

- `H_SYS` must be explicit in the case model
- this episode may be a better place than Mercury to study how measurement unreliability interacts with catch-all reasoning

## Current Modeling Standard

This case should distinguish:

1. source-backed historical claims
2. current structural inferences for modeling
3. placeholder numerical assumptions

At the moment the Eddington case only has levels 1 and 2. No numerical modeling should be treated as serious until the source base gets a bit deeper.

## What the First Eddington Envelopes Mean

The Eddington envelopes are not direct historical measurements.

They are structured interpretations of the current source base:

- `Envelope A`: announced pro-GR result, but still heavy explicit weight on systematics
- `Envelope B`: trust in the accepted reduction is higher, but systematics still remain important

The current source base is not yet strong enough to justify a more aggressive pro-GR envelope analogous to Mercury's Envelope C.

## Strongest Current Narrowing Recommendation

The current best non-overclaiming narrowing is:

- keep only two envelopes
- keep `u` moderate rather than large
- keep `p_SYS` explicitly substantial
- make `E_S4` clearly the strongest pro-GR component
- make `E_S16` clearly the strongest pro-`H_SYS` component

Current suggested envelope shift:

- `Envelope A`
  - `u in [0.10, 0.14]`
  - `p_GR in [0.48, 0.56]`
  - `p_N in [0.07, 0.12]`
  - `p_SYS in [0.22, 0.30]`
- `Envelope B`
  - `u in [0.09, 0.12]`
  - `p_GR in [0.58, 0.66]`
  - `p_N in [0.05, 0.10]`
  - `p_SYS in [0.15, 0.22]`

And current suggested likelihood bands:

- `H_GR`
  - `E_P in [0.60, 0.78]`
  - `E_S4 in [0.80, 0.92]`
  - `E_S16 in [0.22, 0.40]`
- `H_N`
  - `E_P in [0.18, 0.35]`
  - `E_S4 in [0.05, 0.14]`
  - `E_S16 in [0.45, 0.70]`
- `H_SYS`
  - `E_P in [0.25, 0.45]`
  - `E_S4 in [0.12, 0.28]`
  - `E_S16 in [0.70, 0.90]`

These are still not direct measurements, but they are now much more tightly constrained by the source base than the original exploratory bands.

## What the First Likelihood Bands Mean

The first likelihood bands are driven by the mixed-evidence structure:

- supportive but sparse Principe data
- stronger Sobral 4-inch support
- controversial Sobral 16-inch behavior

So they should be read mainly as:

- historically structured sensitivity bands
- not final historical estimates
