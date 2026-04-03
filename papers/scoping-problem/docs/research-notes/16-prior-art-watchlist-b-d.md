# Prior-Art Watchlist for B and D

This note is a provisional source-disciplined watchlist for the two most theorem-adjacent current results:

- `B`: the locality-failure lemma and its escape map
- `D`: the non-unique global embedding result and coupling-constraint analysis

It is not yet a full literature review. The aim is to record the strongest nearby sources currently identified, indicate how close they actually are, and flag what still needs verification.

## B: Awareness Growth, Refinement, and Conservative Change

### Closest Adjacent Cluster

The strongest nearby literature for `B` appears to be the **awareness-growth / Reverse Bayesianism** literature rather than standard confirmation theory.

These sources are close because they directly address:

- refinement and expansion of possibility spaces,
- conservative change under awareness growth,
- preservation of old ratios under expansion,
- and the limits of orthodox Bayesian updating when the space changes.

### Key Sources

#### Katie Steele & H. Orri Stefánsson (2021), *Belief Revision for Growing Awareness*

- **Work type:** Journal article
- **Available at:** [PhilPapers PDF](https://philpapers.org/archive/STEBRF-6.pdf)
- **Relevance:** Very close. The accessible opening pages explicitly frame Bayesian learning as a conservative-change maxim and then argue that there is no general notion of conservative change under awareness growth.
- **Confidence:** VERIFIED for the high-level characterization from the accessible PDF opening pages.

What the source actually says, based on the accessible PDF opening pages:

- It describes Bayesian learning as conservative change: hold fixed what is not directly affected by the learning experience.
- It argues that awareness growth changes the possibility space itself.
- It explicitly distinguishes **refinement** and **expansion** of awareness states.
- It argues there is no general notion of conservative change for awareness growth.

Why it matters for us:

- This is probably the closest existing source to the *spirit* of `B`.
- But our current `B` note is more specific: it targets locality failure after positive-mass refinement plus later strongly diagnostic neighboring-domain evidence.
- So the likely novelty is not "space refinement causes trouble" but the particular **locality-failure lemma** and its connection to neighboring-domain spillover.

#### Joe Roussos (2024/2025), *Awareness Revision and Belief Extension*

- **Work type:** Journal article
- **Available at:** [PhilPapers](https://philpapers.org/rec/ROUARA)
- **Relevance:** Very close background. The abstract says orthodox Bayesianism has no answer to encountering a completely new possibility, and that Reverse Bayesianism needs a prior theory of awareness revision.
- **Confidence:** VERIFIED for the abstract-level claims.

What the source actually says, from the abstract:

- Orthodox Bayesianism has no answer because it takes all learning to involve updating prior beliefs.
- Reverse Bayesianism preserves old ratios but faces counterexamples from Mahtani.
- Awareness revision has to be theorized before belief extension can be defined.
- The model leaves open how propositions are identified across awareness states.

Why it matters for us:

- This looks highly relevant to the **ratio-locality escape** in `B`.
- It suggests the likely Bayesian retreat is already known in the awareness-growth literature.
- But our result remains narrower and more concrete: even if ratio-preservation survives, stronger locality notions fail under later evidence after refinement.

#### Anna Mahtani (2021), *Awareness Growth and Dispositional Attitudes*

- **Work type:** Journal article
- **Available at:** [PhilPapers](https://philpapers.org/rec/MAHAGA-2)
- **Relevance:** Strongly adjacent. Mahtani argues Reverse Bayesianism faces problems and that awareness growth must be modeled differently.
- **Confidence:** VERIFIED for the abstract-level claims.

What the source actually says, from the abstract:

- Bradley and others endorse Reverse Bayesianism for awareness growth.
- Mahtani raises a problem for that account and argues there is no plausible restriction that gives the right results.
- To model awareness growth properly, one must attend to dispositional attitudes toward propositions of which the agent was previously unaware.

Why it matters for us:

- This is another sign that conservative or ratio-preserving refinement rules are already contested.
- It does not, as far as the accessible summary shows, give our specific locality-collapse result.

#### Edi Karni & Marie-Louise Vierø (working paper), *“Reverse Bayesianism”: A Choice-Based Theory of Growing Awareness*

- **Work type:** Working paper
- **Available at:** [Queen’s Economics Department](https://www.econ.queensu.ca/research/working-papers/1258)
- **Relevance:** Foundational adjacent source for the conservative-change side of the debate.
- **Confidence:** VERIFIED for the working-paper summary page.

What the source actually says, from the summary page:

- It models growing awareness as an expanding universe.
- It links the evolving preference relations across expanding act sets.
- Its main results provide representation theorems and updating rules with the flavor of Reverse Bayesianism.

Why it matters for us:

- This is an important ancestor source for any refinement / expansion / conservative-change discussion.
- It appears more general and axiomatic than our toy `B` result, but not obviously focused on locality failure under later strongly diagnostic neighboring-domain evidence.

### Current B Novelty Assessment

**Provisional assessment:** adjacent, not obviously preempted.

What seems already covered:

- orthodox Bayesianism is silent about awareness growth
- Reverse Bayesianism / ratio preservation is a central proposed repair
- conservative change under refinement/expansion is problematic

What may still be ours:

- the specific **locality-failure lemma**
- the distinction between strong locality and surviving ratio-locality
- the argumentative use of that distinction inside a broader scoping critique

## D: Local/Global Problems, Modularity, and Globalization Failure

### Closest Adjacent Cluster

The strongest nearby literature for `D` appears to be the **local/global coherence / globalization** literature rather than mainstream Bayesian confirmation theory.

### Key Sources

#### Lorand Bruhacs (2026), *Local Bayes Charts: Descent, Obstruction and Global Non-Affine Order*

- **Work type:** Preprint
- **Available at:** [PhilArchive PDF](https://philarchive.org/archive/BRULBC)
- **DOI:** [10.5281/zenodo.19057746](https://doi.org/10.5281/zenodo.19057746)
- **Relevance:** Very close in architectural shape. The preprint explicitly asks when local Bayesian charts "glue" into one global affine evidence space and when globalization fails by genuine obstruction.
- **Confidence:** VERIFIED for the accessible preprint text and for the claim that the setup is structurally adjacent but formally different from our current `D` result.

What the source actually says, from the abstract and introduction:

- local public Bayesian calculi may fail to yield one global affine evidence space,
- global Bayes exists exactly when local data form effective descent data,
- and inquiry can remain locally Bayesian yet globally non-affine.

Why it matters for us:

- This is the closest source found so far to the *shape* of `D`.
- It does **not** appear to subsume our exact toy result, because it studies gluing of local public evidence charts and descent obstruction rather than underdetermination from overlapping residual mass in modular posterior summaries.
- But it does mean that `D` should not be sold as the first local/global problem for Bayesianism.

#### Luc Bovens & Stephan Hartmann (2004), *Bayesian Epistemology*

- **Work type:** Book
- **Available at:** [PhilPapers](https://philpapers.org/rec/BOVBED)
- **Relevance:** Background adjacent source on coherence, Bayesian networks, and structured probabilistic models.
- **Confidence:** VERIFIED for the bibliographic identification; `[LIKELY]` for direct relevance to our specific `D` claim.

Why it matters for us:

- It is an important general source on Bayesian networks, coherence, and the reliability/coherence literature.
- It likely does not by itself preempt the specific overlapping-residual embedding result, but it may contain useful nearby vocabulary for talking about local versus global structure.

### Current D Novelty Assessment

**Provisional assessment:** adjacent and now more clearly distinguishable, but still not a branch to oversell.

Why still cautious:

- Bruhacs now gives a real local/global Bayesian obstruction source that should be acknowledged in the paper,
- but the accessible preprint text suggests a different formal object and mechanism than our overlapping-catch-all toy result.

So the honest status is:

- `D` looks promising,
- but its novelty claim is currently riskier than `B` until Bruhacs-style local/global obstruction work is checked more carefully.

## Overall Working Judgment

- `B`: likely safer novelty claim, because the awareness-growth literature is clearly adjacent but not obviously identical to the current locality lemma.
- `D`: more exposed to prior-art risk from local/global obstruction work; needs careful checking before being sold as novel.

## Immediate Follow-Up

1. Read Bruhacs more carefully before making a strong novelty claim for `D`.
2. Read Steele & Stefánsson, Roussos, and Mahtani more carefully before making a strong novelty claim for `B`.
3. Treat the current novelty stance as:
   - `B`: adjacent but plausibly new in this exact form
   - `D`: adjacent, usable, and now better positioned, but best kept explicitly secondary
